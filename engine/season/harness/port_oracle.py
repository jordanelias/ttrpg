"""`harness.port_oracle` -- THE BEHAVIOUR PINS A PORT IS CHECKED AGAINST, RUN (GO-08, B41.06).

    python -m engine.season.harness.port_oracle --slice {1,2} --seed S [--part {run,surface}] [--json]

A *behaviour pin* is a value a port is checked against that moves with the game; `tools/export_oracle_pins.py --build` writes them
to `engine/engine_params/oracle_pins.json` and `--check` re-derives them. This module is the half that RUNS the oracle: the exporter
calls it once per (slice, seed), each in a fresh process, and the command line prints the one line a port's parity job compares.

  * SLICE 1 -- what a port must reproduce first: `build_realm(seed)`, its hash and its size by store (`initial_world`), then
    TWO SEASONS WITH NO ACT (a chooser that returns nothing: CALENDAR, MATTER, WITNESS and CENSUS run, no person acts). It pins the
    hash after them, the length of the Event log, the STEP and BARRIER rows of the trace channel in order (`trace_log.py`), and the
    list of functions the run executed (`sys.settrace`, calls only). That list FIXES the slice: a function not on it is not needed
    to play it. A name is `<path>::<qualname>`; a lambda, comprehension or module body is not a name (`<...>`), because CPython 3.12
    inlines a comprehension into its caller and a list that depended on that would read differently on 3.11 and 3.13.
  * SLICE 2 -- the computed run: `build_realm(seed)` played two seasons by the shipped chooser (`harness/probes.py::chooser`, the one
    `harness/populated.py::run` plays), recording per LAP the acts handed to RESOLVE (a count and the blake2b-128 of their canonical
    encoding), the hash after each season and the Event count.
  * THE SURFACE (B41.07, `--slice 2`'s second part) -- what the seated persons were OFFERED on that run: `play_surface.surface_trace` seats
    `surface_seats(w)` (the first six named persons by id, then the first two cohorts by id: a rule, not a choice) on the control pick, so the
    run is the automated run and its `content_hash` is slice 2's; each deliberation is one row. The hash cannot see an offer, the rows can.

A port's number is the oracle's number at the commit it syncs to; the port records that SHA on its side. Nothing here writes game
state: both slices only read the world they build.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

from ..boot.realm import COHORT_PREFIX, build_realm
from ..loop.driver import SeasonDriver, resolvable_verbs
from ..state.world import World, canonical
from ..trace_log import TRACE
from . import probes as P
from .play_surface import surface_trace

SURFACE_NAMED = 6      # [GROUNDED: B41.07's rule, `16_PESSIMIST_GO_surface_pins` section 2: the first six named persons by id]
SURFACE_COHORTS = 2    # [GROUNDED: the same rule: the first two cohorts by id]

REPO = Path(__file__).resolve().parents[3]
PINS = REPO / "engine" / "engine_params" / "oracle_pins.json"
SEASONS = 2            # [GROUNDED: A-114, the two-season cap on every instrument run here; four in the source]
TRACED_ROOTS = ("engine/", "modules/")


def digest(b: bytes) -> str:
    """The blake2b-128 hex of `b`: the width `World.content_hash` reads."""
    return hashlib.blake2b(b, digest_size=16).hexdigest()    # [JUSTIFIED: 16 bytes = the 128-bit digest `content_hash` compares as]


def list_digest(items) -> str:
    """The digest of a list of plain values, by its compact JSON."""
    return digest(json.dumps(items, separators=(",", ":")).encode())


def _tracer(root: str, called: set):
    """A `sys.settrace` function that records each call into a repo file under `TRACED_ROOTS`, never a test, and returns None (no line events)."""
    prefixes = tuple(root + r for r in TRACED_ROOTS)
    n = len(root)

    def trace(frame, event, arg):
        co = frame.f_code
        name = co.co_name
        if name[0] != "<" and co.co_filename.startswith(prefixes) and "/tests/" not in co.co_filename:
            called.add(f"{co.co_filename[n:]}::{co.co_qualname}")
        return None

    return trace


def initial_world(w: World) -> dict:
    """The built world's size by store: how many entities each state collection and sequence holds. The world's GO-07 digest is `build_hash`
    (the frames `content_hash` folds, sorted by key). `state/world.py::encode`'s snapshot is NOT pinned: it keeps mappings in INSERTION
    order (`ordered=True`), and a builder's insertion order read from a set moves with `PYTHONHASHSEED` (measured: three seeds, three digests,
    one `content_hash`)."""
    return {name: len(getattr(w, name) or ()) for name in (*w._STATE_COLLECTIONS, *w._STATE_SEQUENCES)}


def slice1(seed: int, trace_functions: bool = True) -> dict:
    """Slice 1 at `seed` (see the module docstring). `trace_functions=False` skips the function list (the run is the same run)."""
    w = build_realm(seed)
    build_hash = w.content_hash()
    d = SeasonDriver(w)
    called: set = set()
    depth = w.fixtures.get("contest_max_depth")
    with TRACE.recording():
        start = len(TRACE.rows)
        if trace_functions:
            sys.settrace(_tracer(str(REPO) + "/", called))
        try:
            for _ in range(SEASONS):
                d.season(lambda p, v, s, ask_budget: [], None, contest_max_depth=depth)
        finally:
            sys.settrace(None)
        steps = [r.what for r in TRACE.rows[start:] if r.channel in ("STEP", "BARRIER")]
        del TRACE.rows[start:]
    out = {"build_hash": build_hash,
           "initial": initial_world(w),
           "noact": {"seasons": SEASONS, "hash": w.content_hash(), "events": len(w.log), "steps": steps}}
    if trace_functions:
        out["functions"] = sorted(called)
    return out


def slice2(seed: int) -> dict:
    """Slice 2 at `seed`: two seasons by the shipped chooser, one row per lap `[tick, lap, acts handed to RESOLVE, their digest]`."""
    w = build_realm(seed)
    d = SeasonDriver(w)
    laps: list = []
    resolve = d.resolve

    def recording_resolve(token, acts, *args, **kwargs):
        laps.append([w.tick, d.lap, len(acts), digest(canonical(tuple(acts)))])
        return resolve(token, acts, *args, **kwargs)

    d.resolve = recording_resolve
    choose = P.chooser(w, verbs=resolvable_verbs())
    depth = w.fixtures.get("contest_max_depth")
    hashes = [d.season(choose, None, contest_max_depth=depth)["hash"] for _ in range(SEASONS)]
    return {"seasons": SEASONS, "season_hashes": hashes, "hash": hashes[-1], "events": len(w.log),
            "acts": sum(row[2] for row in laps), "laps": laps}


def surface_seats(w: World) -> tuple:
    """The declared seats: the first `SURFACE_NAMED` persons that are not cohorts, then the first `SURFACE_COHORTS` that are
    (`boot/realm.py::COHORT_PREFIX`), each sorted by id."""
    ids = sorted(w.persons)
    return (tuple([p for p in ids if not p.startswith(COHORT_PREFIX)][:SURFACE_NAMED])
            + tuple([p for p in ids if p.startswith(COHORT_PREFIX)][:SURFACE_COHORTS]))


def surface(seed: int) -> dict:
    """The surface block at `seed`: the seats, one row `[tick, lap, person, budget, [question ids], rows, digest]` per deliberation of a seat
    (`SurfaceRow`, in the order they happened), and the hash of the run."""
    seats = surface_seats(build_realm(seed))
    built: list = []
    rows = surface_trace(seed, SEASONS, seats, on_build=built.append)
    return {"seats": list(seats),
            "rows": [[r.tick, r.lap, r.person, r.budget, list(r.questions), r.rows, r.digest] for r in rows],
            "content_hash": built[0].content_hash()}


def surface_lines(seed: int, block: dict) -> list:
    """One line per declared seat: how many deliberations it had and the digest of its rows."""
    return [f"surface seed {seed} seat {pid} rows={len(mine)} digest={list_digest(mine)}"
            for pid in block["seats"] for mine in [[r for r in block["rows"] if r[2] == pid]]]


def line(slice_no: int, seed: int, block: dict) -> str:
    """The one line a port compares for a (slice, seed): its values and the digests of its lists, in the order the artifact holds them."""
    if slice_no == 1:
        n = block["noact"]
        fx = block["functions"]
        return (f"slice 1 seed {seed} build={block['build_hash']} initial={list_digest(block['initial'])} "
                f"noact={n['hash']} events={n['events']} steps={len(n['steps'])}:{list_digest(n['steps'])} "
                f"functions={len(fx)}:{list_digest(fx)}")
    return (f"slice 2 seed {seed} hash={block['hash']} events={block['events']} acts={block['acts']} "
            f"laps={len(block['laps'])}:{list_digest(block['laps'])}")


def lines(name: str, seed: int, block: dict) -> list:
    """The lines a port compares for the block `name` (`slice1`, `slice2` or `surface`) at `seed`."""
    if name == "surface":
        return surface_lines(seed, block)
    return [line(1 if name == "slice1" else 2, seed, block)]


def pinned(name: str, seed: int, pins_path: Path = PINS):
    """The artifact's block `name` at `seed`, or None where there is no artifact or no such block."""
    if not pins_path.exists():
        return None
    return json.loads(pins_path.read_text(encoding="utf-8")).get(name, {}).get("seeds", {}).get(str(seed))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Run one behaviour-pin slice of the oracle and print its lines (GO-08).")
    ap.add_argument("--slice", type=int, choices=(1, 2), required=True)
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--part", choices=("run", "surface"), help="slice 2 only: its run line, or its surface (default: the run line, then a line per seat)")
    ap.add_argument("--json", action="store_true", help="print the one block as JSON (what tools/export_oracle_pins.py reads) and compare nothing")
    args = ap.parse_args(argv)
    if args.part and args.slice != 2:
        ap.error("--part belongs to --slice 2")
    if args.json and args.slice == 2 and not args.part:
        ap.error("--json with --slice 2 takes one --part")
    if args.slice == 1:
        blocks = {"slice1": slice1(args.seed)}
    else:
        blocks = {}
        if args.part in (None, "run"):
            blocks["slice2"] = slice2(args.seed)
        if args.part in (None, "surface"):
            blocks["surface"] = surface(args.seed)
    if args.json:
        print(json.dumps(next(iter(blocks.values())), separators=(",", ":")))
        return 0
    status = 0
    for name, block in blocks.items():
        pin = pinned(name, args.seed)
        got = lines(name, args.seed, block)
        print("\n".join(got))
        if pin is None:                 # nothing to compare with: a parity run with no pin proves nothing, so it does not pass
            print(f"no pin for {name} at seed {args.seed} in engine/engine_params/oracle_pins.json", file=sys.stderr)
            status = 1
            continue
        want = lines(name, args.seed, pin)
        if got != want:
            print("\n".join("pin " + w for w in want), file=sys.stderr)
            status = 1
    return status


if __name__ == "__main__":
    sys.exit(main())

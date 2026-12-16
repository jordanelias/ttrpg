"""THE PLAY SURFACE'S DISPATCH SEAM — a `choose` that hands named persons to a callback and everyone
else to the chooser the caller already built. v9 PC-06 `S-1`.

    from engine.season.harness.play_surface import dispatching_chooser
    choose = dispatching_chooser(make_chooser(fx, mint, verbs, draw), {"p_carin": my_callback})
    driver.season(choose, None, contest_max_depth=...)

**This is the whole single-player hook, and it edits no engine file.** `SeasonDriver.season` already
RECEIVES its chooser (`loop/driver.py`, `season(self, choose, ...)`) and DELIBERATE calls it once per
person as `choose(p, v, s, ask_budget)` (`loop/deliberate.py`). So a client that wants to decide for
one person needs no engine change: it passes a `choose` that dispatches on `p.id`. That is all this
module is.

⚠ **THE CALLBACK SEES WHAT `choose` SEES AND NOTHING MORE.** It is called as
`callback(p, v, s, ask_budget, auto)`: the same four person-side arguments DELIBERATE passes (a
`Person`, a `View`, a `Sensation`, the budget QUERY), plus `auto`, the delegate chooser itself. No
`World` reaches it through this seam; what a callback closes over is the client's own, and no scan
reaches it (CONVENTION, `04:246`'s MECHANICAL path scan covers `make_chooser`, not a callback). `auto` is passed so a client can show
or replay what the shipped policy would have done; calling it is the caller's choice.

⚠ **THE SEAM ADDS NO RULE.** It does not validate what the callback returns: DELIBERATE already
refuses a return over the person's budget (S26.3), a scene over the interaction bound, and an Act
whose actor is not the person deciding (L1). Re-checking here would be a second owner of those
rules. Nor does it build the delegate: the caller constructs `auto` exactly as it would have passed
it to `season` (`headless.run`, `populated.run`), so with no overrides the run is the shipped run.

**THE LINE CONTINUES, OR ENDS (v10 CP-T02-06)** is `carry_on`, the client's re-bind on this same seam, below.

The control (no file of that name exists; the seam is covered by `test_g2_token.py`, `test_rem30_character_sheet.py` and
`test_rem31_grid_suspension.py`): a callback that returns `auto`'s own pick leaves
`World.content_hash()` equal to the plain run on the same seed; a planted deviation for one person
moves it.

THE TRANSCRIPT (B34.04, `proposals/11_GO_player_surface_contract_B.md` §8) -- ONE RUNNER FOR EVERY PLAYABLE SCENARIO:

    python -m engine.season.harness.play_surface --seed S --person P --seasons K [--scenario NAME]

seats `P` with `take_ranked` and prints, per deliberation, the `Situation` (the asked rows), the `Offer` (each row with its terms and odds,
then the withheld rows) and the pick; then, at his next deliberation and once more when the run ends, the `account` of what he has learned
since. `--scenario NAME` resolves through `scenarios.SCENARIOS` and the run is `scenarios.run` -- the runner has no season loop of its own;
with no `--scenario` the row is `life`, the realm as built. The line `content_hash <hash>` is the hash of the plain run on the same seed (the transcript reads and writes nothing); where the run ended on a realm ending it is followed by
`ENDING <name> <kind>`, the last line.

THE STDIO ENTRY POINT (GO.07e, `evidence/2026-12-14-state-of-the-union/godot_decision.md` §7 step 7) -- the same loop as a process a client that is not Python can drive:

    python -m engine.season.harness.play_surface --stdio --seed S --seasons K --seat P [--seat Q ...]

is `serve`: JSON lines on stdout, one per deliberation of a seated person (`deliberation_message`: the `Situation` and `Offer` as `wire` of the dataclasses, each row with its `index`, and
`canonical`'s digest of both), and one line back on stdin, `{"pick": [index, ...]}`; the last line out is `{"end": true, "content_hash": ...}`. It is `surface_trace`'s loop with the pick on the pipe.

THE SEAT'S IMPACT (v16 S-R04.c1.01) is `seat_impact(base, seat, control)`: two pick policies at one seat, the other persons' later acts compared on
`storybar`'s `--remove` multiset, against a same-policy arm (must read 0) and a seatless arm (the same two policies at a person who holds no Office);
`seat_pair` names the two persons. B34's two unmet gate arms (S-R04.c1.02) are `outside_closure` (gate 1) and `holder_news` (gate 3's 'learns later').
Readers over runs of forks; none is wired into a gate.

⚠ **A PLAYER-FACING PRESENTATION IS TRIGGERED BY AN `AccountRow` OF THE SEATED PERSON, NEVER BY A LOG EVENT.** The log is the whole world; his
ledger is what he is entitled to. A port that hangs a cutscene on `scar.taken` in the log shows the player a scar he has not heard of (GO-B §7).

⚠ THE FACTION LINE IS THE HOST'S, NOT HIS. Once a season the transcript prints the seated person's faction's `faction_q.standing` at the
realm rung, labelled resolver-side: the world's reading, never his belief (AX-2). It is not a row of the `Situation` or of the `account`
and is never handed to `decision/`; it defines no footprint, density or provinces reading of its own.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from dataclasses import dataclass, fields, is_dataclass
from enum import Enum
from typing import Any, Callable, MutableMapping, Mapping, Optional, Sequence

from ..boot.chooser import chooser
from ..boot.realm import build_realm
from ..data import goals as goals_data
from ..data.geography import geography
from ..decision.choose import TERM_NAMES
from ..decision.options import seat_of
from ..decision.sheet import account, chronicle, creation_sheet, development_space, offer, situation, take_ranked
from ..gaps import Forbidden
from ..loop.driver import SeasonDriver, resolvable_verbs
from ..queries import faction_q, world_q
from ..queries.person_q import content_kind, content_said, deed_doer_claims, deed_doers, dossier
from ..queries.world_q import continuations
from ..state.carriers import interior_of
from ..state.ids import H, draw_factory
from ..state.world import canonical

# `(p, v, s, ask_budget) -> list[Act | Scene]` — DELIBERATE's call, the delegate's shape.
Chooser = Callable[..., list]
# `(p, v, s, ask_budget, auto) -> list[Act | Scene]` — the same four arguments, plus the delegate.
Callback = Callable[..., list]


def dispatching_chooser(auto: Chooser, overrides: Mapping[str, Callback]) -> Chooser:
    """A `choose(p, v, s, ask_budget)` for `SeasonDriver.season`: person ids in `overrides` go to
    their callback as `callback(p, v, s, ask_budget, auto)`; every other person goes to `auto`.

    `overrides` is read at each call, not copied, so a client may add or remove a person between
    seasons. With an empty mapping the returned chooser is `auto` behind one dictionary lookup."""
    def choose(p: Any, v: Any, s: Any, ask_budget: Callable[[], int]) -> list:
        cb = overrides.get(p.id)
        if cb is None:
            return auto(p, v, s, ask_budget)
        return cb(p, v, s, ask_budget, auto)
    return choose


def carry_on(w: Any, overrides: MutableMapping[str, Callback], pid: str, last: Sequence,
             pick: Callable[[Sequence], Any]) -> tuple:
    """CP-T02-06, THE RE-BIND: called by the client BETWEEN SEASONS for the seated person `pid`, with `last`
    the reading it took the season before (`()` at the first call). Returns `(pid_now, reading)`: the person
    the callback is bound to (`None` once the line is extinct) and `world_q.continuations`' reading of him.

      * `pid` lives: the reading is refreshed and nothing is rebound. A season with no death is the shipped
        run (`overrides` is not touched).
      * `pid` is dead: the OFFER is `last` filtered to those still in `w.persons`, in the order the Query gave
        it, which is `rosters.yaml: continuation_ties` order. `pick(offer)` is the PLAYER's choice (a
        `Continuation` of the offer); `overrides[pid]` is moved to him. An empty offer is the line extinct,
        exactly as an empty last reading: the callback is dropped and `(None, ())` returned.

    ⚠ THE CLIENT HOLDS NO ROSTER: which persons may be chosen, and in what order, is `world_q.continuations`'
    answer (a game fact); this only filters it to the living and binds. A choice outside the offer is
    REFUSED, not coerced. [ASSUMPTION; medium; Jordan to correct; revert: bind to `offer[0]` without calling
    `pick`.] Writes nothing to the world; `overrides` is read at each call by `dispatching_chooser`, so the
    rebind is seen by the next season's DELIBERATE."""
    if pid in w.persons:
        return pid, continuations(w, w.persons[pid])
    offer = tuple(c for c in last if c.person in w.persons)
    if not offer:
        overrides.pop(pid, None)
        return None, ()
    chosen = pick(offer)
    if chosen not in offer:
        # REFUSED before anything moves: the callback stays bound to `pid`, so a caller that catches this and asks again
        # still has the player's binding to move
        raise Forbidden(f"{chosen!r} is not in the offer {list(offer)!r}", "harness/play_surface.py::carry_on",
                        needs="a member of the offer, in `continuation_ties` order",
                        law="CP-T02-06 -- the client binds to one of the living ties the Query offered, no other")
    callback = overrides.pop(pid, None)
    if callback is not None:
        overrides[chosen.person] = callback
    return chosen.person, continuations(w, w.persons[chosen.person])


def has_continuation(w: Any, pid: Optional[str]) -> bool:
    """THE TRANSCRIPT'S STOP TEST (B34.19, `U5a_CORE_owed_edits` §F rules 1-2): does the seated person `pid` have a living continuation, `world_q.continuations`' answer and no
    roster of this file's own? `False` for `None` (his line is extinct) and for a person the world no longer holds. The scenario rows that name a realm ending
    (`scenarios.season_ending`, `life_ending`) end the run on it only where this is `False`; with a continuation the run plays on and the ending stays in `endings_reached`.
    Reads `w`, writes nothing."""
    return pid in w.persons and bool(continuations(w, w.persons[pid]))


def creation_lines(w: Any) -> list:
    """THE CREATION SHEET AS PRINTED LINES, one per person (`decision/sheet.py::creation_sheet`): the pick list `main` prints, here and in
    `scenarios.main`, for a scenario with no default seat. Reads `w`, writes nothing."""
    return [f"   {c.id} · {c.name} · holds {list(c.holdings)} · pursuits {dict(c.pursuits)}" for c in creation_sheet(w.persons.values())]


def board(p: Any, fixtures: Any) -> list:
    """THE CASE BOARD: what `p` holds, laid out for a player to read (B11.77, `IS-B2-FI-04`, `08_FI_07` §3). A PRINT, NOT A READER: `person_q.dossier` is the one owner of what a row is and
    how it is weighed (`fixtures` is the `fx` it weighs under, as clause 4 does), and this groups nothing itself. A list of dicts, in order:

      * `{"kind": "claim", "row": DossierRow}` -- one per `dossier` row, a group's rows together;
      * `{"kind": "suspects", "goal", "doers", "by"}` -- one per goal of his that is a `deed_doers` case (a live `commit` Tenure on a goal row whose `object:` names one form of
        `rosters.yaml: goal_object_kinds.forms.deed_doers` and no `against`, which names another goal's referents and is a World read): `doers` is `person_q.deed_doers` over his own
        ledger, `by` the ids of the claims that name each; `()` and `{}` until his ledger names someone;
      * `{"kind": "document", "id", "of", "about"}` -- one per `dossier` row that is the content of a document on his live `hold`: its kind and what it says (`content_said`).

    Reads `p` alone: no World, no state written, no token."""
    out: list = [{"kind": "claim", "row": row} for row in dossier(p, None, fixtures)]
    for t in p.tenures:
        goal = goals_data.goal(t.object) if t.kind == "commit" and t.live else None
        if goal is not None and goal.object["kind"] == "deed_doers" and "against" not in goal.object:
            out.append({"kind": "suspects", "goal": goal.id, "doers": deed_doers(p.ledger, goal.object, p.id),
                        "by": deed_doer_claims(p.ledger, goal.object, p.id)})
    out += [{"kind": "document", "id": x["row"].record, "of": content_kind(x["row"].claim), "about": content_said(x["row"].claim)}
            for x in out if x["kind"] == "claim" and x["row"].record is not None]
    return out


# ---------------------------------------------------------------------------------------------------
# THE TRANSCRIPT (B34.04) -- printers of what `decision/sheet.py` reads, and the command that runs a scenario through `scenarios.run`.
# ---------------------------------------------------------------------------------------------------

def account_lines(p: Any, since: tuple, known: frozenset = frozenset()) -> list:
    """The `account` of `p` since `since` without the claims whose ids are in `known`, one line a row: the claim as he holds it, whether it echoes his own deed, who told him, and
    what changed. Reads `p`'s own ledger only."""
    out = []
    for r in (r for r in account(p, since) if r.claim.id not in known):
        c = r.claim
        via = f" told by {c.teller} ({c.hops} hops)" if getattr(c, "teller", None) else ""
        out.append(f"   learned {c.subject} · {c.predicate} = {str(c.value)} · {c.source} · when {c.when}.{c.lap}{via}"
                   + (" · his own deed" if r.own else "")
                   + (f" · before: {str(r.prior.value)}" if r.prior is not None else "")
                   + (" · nobody is named as the doer" if r.unattributed else ""))
    return out


def seen_at(w: Any, sheet: Any, verbs: Optional[frozenset] = None) -> tuple:
    """`(p, s, off)` of one deliberation: the person as the chooser ranked him (`loop/deliberate.py`: a stored `Person` reads his claims unfaded, so `interior_of` at the
    tick), his `Situation` and his `Offer` over the `fx` and `draw` the chooser was built with, rows in the sheet's own order (`DevelopmentSheet.asked_index`). The one place
    the transcript and `surface_trace` read the two readers, so they cannot show different things. Reads `w`, writes nothing."""
    p = interior_of(w.persons[sheet.person_id], w.tick, w.fixtures.claim_decay())
    v = sheet.view
    return (p, situation(p, v, lambda: sheet.budget),
            offer(p, v, w.fixtures, resolvable_verbs() if verbs is None else verbs, draw_factory(w.world_seed, lambda: w.tick), sheet.asked_index))


def deliberation_lines(w: Any, sheet: Any, verbs: Optional[frozenset] = None) -> list:
    """The `Situation` and the `Offer` of the seated person at one deliberation, as printed lines. `sheet` is the `DevelopmentSheet` `development_space` hands `pick`
    (its `view` and `budget` are the deliberation's own); `w` is read only to find the person's own record (`w.persons[...]`) and the `fx` and `draw` the chooser was
    built with. The offer rows are the sheet's own order (`make_ranker`'s, the picked question's occasions first when he picked a later one, B34.16), so `[i]` is the
    index a pick names."""
    p, s, off = seen_at(w, sheet, verbs)
    lines = [f"   situation · body {s.body} · budget {s.budget} · holds {list(s.holdings)} · pursuits {dict(s.pursuits)} · stance {list(s.stance)}"]
    for a in s.asked:
        lines.append(f"   asked {a.question.id} · {a.question.source} · about {a.question.about}"
                     + (f" · his claim: {a.claim.predicate} = {str(a.claim.value)}" if a.claim is not None else "")
                     + (" · asked for" if a is s.asked[sheet.asked_index] and sheet.asked_index > 0 else ""))
    for i, r in enumerate(off.rows):
        c = r.candidate
        terms = " ".join(f"{n} {t:+.2f}" for n, t in zip(TERM_NAMES, r.terms))
        said = " ".join(f"{k}={x}" for k, x in sorted(c.operands.items()) if isinstance(x, str) and k != "via")      # the string operands: `to=` tells two rows of one verb and subject apart
        seat = seat_of(p, c)                                                                                          # and the seat the act is exercised through (`Act.via`)
        lines.append(f"   [{i}] " + " ".join(x for x in (c.verb, c.subject or "", said, f"through {seat}" if seat else "") if x)
                     + (f" · for {r.occasion}" if r.occasion else "") + f" · {terms}"
                     + (f" · believes {r.odds:.2f}" if r.odds is not None else "") + f" · cost {r.cost}")
    for x in off.withheld:
        lines.append(f"   withheld {x.verb} {x.subject if x.subject is not None else ''}".rstrip() + f" · unmet {x.unmet}")
    return lines


# ---------------------------------------------------------------------------------------------------
# THE SURFACE TRACE (B41.05, `16_PESSIMIST_GO_surface_pins` §1) -- what a seated person was offered, as a value a port can be checked against.
# ---------------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class SurfaceRow:
    """One deliberation of one seated person (a harness record: never in `World`, never hashed). `tick` and `lap` are the driver's (`SeasonDriver.lap`); `budget` his season
    remainder; `questions` the ids of `View.questions` in the order carried (`attention_key`'s); `rows` the length of the offer he was handed; `digest` the blake2b-128 hex of
    `canonical` (GO-07's encoding) over `(asked, kept)`: `asked` is `Situation.asked` as `(question id, source, about, his claim's id or None)` per row, and `kept` is, for
    each row of the `Offer` the pick took in the order it took them, `(verb, subject, sorted operands, occasion, terms, odds)`. With the control pick (`take_ranked`) `kept` is
    the whole offer in `make_ranker`'s order."""
    tick: int
    lap: int
    person: str
    budget: int
    questions: tuple
    rows: int
    digest: str


def seat_space(w: Any, pick: Callable[[Any], Sequence[int]], verbs: Optional[frozenset] = None) -> Callable:
    """`development_space` over `w` with `boot/chooser.py::chooser`'s own mint, draw and geography, so a seat on `take_ranked` decides as the automated chooser
    does (same scenes, same hash). The one place this module builds a seat's space (`surface_trace`, `seat_impact`)."""
    mint = lambda who, verb, subj: H(w.world_seed, w.tick, who, f"act:{verb}:{subj}")
    return development_space(w.fixtures, mint, pick, verbs=resolvable_verbs() if verbs is None else verbs,
                             draw=draw_factory(w.world_seed, lambda: w.tick), geo=geography())


def surface_trace(seed: int, seasons: int, seats: Sequence[str], pick: Callable[[Any], Sequence[int]] = take_ranked,
                  on_build: Optional[Callable[[Any], None]] = None) -> tuple:
    """Seat each of `seats` on `development_space(..., pick)` (default `take_ranked`, the control: the run is then the automated run, its hash the plain run's) over
    `build_realm(seed)` for `seasons` seasons, and record one `SurfaceRow` per deliberation of a seated person, in the order they happened. It forms nothing and ranks
    nothing: the rows are the `Offer` and `Situation` `seen_at` reads (`decision/sheet.py`'s readers) and the encoder is `state/world.py::canonical`, the one the world hash uses.
    `pick` is what a seated person takes; it sees the sheet only, and the digest is of the rows it keeps, so a pick that keeps fewer rows than `take_ranked` moves the
    digest and not the hash (`World.content_hash` folds no offer). `on_build(w)` is handed the built world before any season, as `scenarios.run`'s is, for the caller that reads
    `w.content_hash()` afterwards. A seat the world does not hold is refused (`Forbidden`)."""
    w = build_realm(seed)
    if on_build is not None:
        on_build(w)
    missing = [pid for pid in seats if pid not in w.persons]
    if missing:
        raise Forbidden(f"{missing!r} are not persons the realm built", "harness/play_surface.py::surface_trace",
                        needs="seats among `w.persons`", law="IN-47 C1 -- a seat is a person the builder already seated")
    verbs = resolvable_verbs()
    d = SeasonDriver(w)
    rows: list = []

    def seated(sheet: Any) -> Sequence[int]:
        taken = pick(sheet)
        p, s, off = seen_at(w, sheet, verbs)
        asked = tuple((a.question.id, a.question.source, a.question.about, None if a.claim is None else a.claim.id) for a in s.asked)
        kept = tuple((r.candidate.verb, r.candidate.subject, tuple(sorted(r.candidate.operands.items())), r.occasion, tuple(r.terms), r.odds)
                     for r in (off.rows[i] for i in taken))
        rows.append(SurfaceRow(w.tick, d.lap, sheet.person_id, sheet.budget, tuple(q.id for q in sheet.view.questions), len(sheet.candidates),
                               hashlib.blake2b(canonical((asked, kept)), digest_size=16).hexdigest()))
        return taken

    space = seat_space(w, seated, verbs)
    choose = dispatching_chooser(chooser(w, verbs=verbs), {pid: space for pid in seats})
    for _ in range(seasons):
        d.season(choose, None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    return tuple(rows)


# ---------------------------------------------------------------------------------------------------
# THE STDIO ENTRY POINT (GO.07e, `godot_decision` §7 step 7) -- the loop's own way in, for a client that is not Python.
# ---------------------------------------------------------------------------------------------------

def wire(v: Any) -> Any:
    """`v` as JSON-able values, derived from the dataclasses and no field list of its own: a dataclass is a mapping of its declared fields, a mapping with string keys is an object (any
    other keys, a list of `[key, value]` pairs), a sequence or a set (sorted by `canonical`, as the hash sorts it) a list, an `Enum` its value. The type table is `state/world.py::canonical`'s
    and a type that has no row in it is refused as it is (`TypeError`), so a new carrier field reaches the wire by being declared and nowhere else."""
    if v is None or isinstance(v, (str, bool, int, float)):
        return v
    if is_dataclass(v) and not isinstance(v, type):
        return {f.name: wire(getattr(v, f.name)) for f in fields(v)}
    if isinstance(v, Mapping):
        return ({k: wire(x) for k, x in v.items()} if all(isinstance(k, str) for k in v)
                else [[wire(k), wire(x)] for k, x in v.items()])
    if isinstance(v, Enum):
        return wire(v.value)
    if isinstance(v, (set, frozenset)):
        return [wire(x) for x in sorted(v, key=canonical)]
    if isinstance(v, (list, tuple)):
        return [wire(x) for x in v]
    raise TypeError(f"no wire encoding for a {type(v).__module__}.{type(v).__qualname__} ({v!r}); `wire` follows `state/world.py::canonical`'s table")


def deliberation_message(n: int, w: Any, sheet: Any, verbs: Optional[frozenset] = None) -> dict:
    """The line the process writes at one deliberation of a seated person: `{"deliberation": n, "tick", "person", "situation", "offer", "digest"}`. `situation` and `offer` are `wire` of the
    `Situation` and `Offer` `seen_at` reads (the transcript's and `surface_trace`'s one pair of readers); each `offer.rows` entry also carries its `index`, the number a pick names (the
    sheet's own order). `digest` is the blake2b-128 hex of `canonical` over the wired pair, so a client that re-encodes what it received can see it is the offer the oracle formed."""
    _, s, off = seen_at(w, sheet, verbs)
    pair = wire((s, off))
    offered = dict(pair[1], rows=[{"index": i, **r} for i, r in enumerate(pair[1]["rows"])])
    return {"deliberation": n, "tick": w.tick, "person": sheet.person_id, "situation": pair[0], "offer": offered,
            "digest": hashlib.blake2b(canonical(pair), digest_size=16).hexdigest()}


def serve(seed: int, seasons: int, seats: Sequence[str], rin: Any = None, wout: Any = None) -> Optional[str]:
    """Run `surface_trace(seed, seasons, seats, pick)` with the pick on a pipe: for each deliberation of a seated person write one JSON line (`deliberation_message`) to `wout` and read one
    from `rin`, `{"pick": [row index, ...]}` in the order he would spend his budget (`[]` takes nothing), the `pick(sheet)` of `development_space`, which refuses an index outside the offer or
    repeated as it always does. The run ends with `{"end": true, "content_hash", "seasons", "tick", "deliberations"}`; `content_hash` is the realm's, so a client that always sends every
    index in order reaches `take_ranked`'s. A refusal (`Forbidden`, an index past the offer, a reply that is no pick, or an input that ends first) ends the run with `{"refused": reason}` and returns `None`;
    nothing here validates a pick itself. Returns the hash."""
    rin, wout = sys.stdin if rin is None else rin, sys.stdout if wout is None else wout
    built: list = []
    count = [0]

    def emit(msg: dict) -> None:
        wout.write(json.dumps(msg, separators=(",", ":"), allow_nan=False) + "\n")
        wout.flush()

    def pick(sheet: Any) -> Sequence[int]:
        count[0] += 1
        emit(deliberation_message(count[0], built[0], sheet))
        line = rin.readline()
        try:
            reply = json.loads(line)
            chosen = reply["pick"]
            if not isinstance(chosen, list) or not all(type(i) is int for i in chosen):
                raise ValueError(f"`pick` is not a list of row indices: {chosen!r}")
        except (ValueError, KeyError, TypeError) as e:
            raise Forbidden(f"deliberation {count[0]}: no pick came back ({line.strip()!r}: {e})", "harness/play_surface.py::serve",
                            needs='one JSON line `{"pick": [row index, ...]}` per deliberation', law="GO.07e -- one pick in for each deliberation out") from None
        return chosen

    try:
        surface_trace(seed, seasons, seats, pick=pick, on_build=built.append)
    except Forbidden as e:
        emit({"refused": str(e)})
        return None
    except IndexError:             # `surface_trace` reads the kept rows before `development_space` checks the indices: the same refusal, from the other side
        emit({"refused": f"deliberation {count[0]}: the pick names a row the offer does not hold"})
        return None
    h = built[0].content_hash()
    emit({"end": True, "content_hash": h, "seasons": seasons, "tick": built[0].tick, "deliberations": count[0]})
    return h


# ---------------------------------------------------------------------------------------------------
# THE SEAT'S IMPACT (v16 S-R04.c1.01) -- does what the seated person picks change what OTHER people do in a later season, by more than the
# same two picks at a person holding no seat? Composed on `storybar`'s `--remove` reading (`_removal_run`'s act multiset, `_others`); no instrument of its own.
# ---------------------------------------------------------------------------------------------------

def take_reversed(sheet: Any) -> list:
    """The second pick policy: the shipped ranking taken from its last row first. A whole policy, not a perturbation of one row, so the seat's season is
    another player's season; it reads the sheet only (no entity, no outcome is named) [ASSUMPTION; medium; revert: any other pick over the sheet]."""
    return list(reversed(range(len(sheet.candidates))))


def for_turns(policy: Callable[[Any], Sequence[int]], turns: int, w: Any) -> Callable[[Any], Sequence[int]]:
    """`policy` while `w.tick < turns` (his turn), `take_ranked` after it, so two arms differ only in the turn and a later season's differences are its consequences."""
    return lambda sheet: (policy if w.tick < turns else take_ranked)(sheet)


def seat_pair(base: Any, seasons: int = 1) -> tuple:
    """`(seat, control)` for `seat_impact` on the built world `base`: the person who holds an Office (`corpus_run.seats`) and the person who holds none,
    each the actor of the most cross-person antecedents of other persons' acts in `seasons` unperturbed season(s) (`storybar.citation_counts`, the
    `--remove` default's reading), cohorts skipped as `most_cited` skips them. So the seatless control is the strongest seatless person, not a quiet one.
    `None` where a class is empty. `base` is never run."""
    from . import storybar as SB                        # lazy: storybar reads the corpus runner
    from .corpus_run import seats
    w, d, bounds = SB.drive(base.world_seed, seasons, "off", world=SB.fork(base))
    counts = SB.citation_counts(SB.read(w.log, d.act_of, bounds)["acts"])
    held = seats(base)
    best = lambda keep: min((p for p in counts if keep(p) and not base.persons[p].is_cohort), key=lambda p: (-counts[p], p), default=None)
    return best(lambda p: p in held), best(lambda p: p in base.persons and p not in held)


def seat_impact(base: Any, seat: str, control: str, seasons: int = 2, turns: int = 1,
                policies: tuple = (take_ranked, take_reversed)) -> dict:
    """THE SEAT-IMPACT READING. On ONE built world `base` (never run: every arm is a `storybar.fork`), four runs of `seasons` seasons, each read as
    `storybar._removal_run`'s multiset of every person's attempted acts `(actor, tick, lap, verb, opportunity, executed | refused)`:
      * `plain` -- nobody seated, the shipped chooser;
      * `same` -- `seat` seated (`seat_space`) on `policies[0]` (`take_ranked`): the same policy as `plain`, so it MUST read 0 and an equal hash;
      * `seat` -- `seat` on `policies[1]` for his first `turns` season(s) (`for_turns`), `take_ranked` after;
      * `seatless` -- the same at `control`, a person who holds no Office (the control arm: any person's other choice moves others' acts).
    Each arm against `plain`: `differing` the OTHER persons' acts that differ (its seated person's own cut from both sides, `storybar._others`), `later`
    those chosen at a tick `>= turns` (a season after his turn: consequences, not the turn's own same-season order), `own` his own acts that differ
    (0 means the policy changed nothing he did, and the arm is a replay), and its end `hash`. Writes nothing to `base`."""
    from . import storybar as SB
    runs = {"plain": (None, None)}
    runs.update({"same": (seat, policies[0]), "seat": (seat, policies[1]), "seatless": (control, policies[1])})
    got: dict = {}
    for name, (who, policy) in runs.items():
        inner = None
        if who is not None:
            def inner(ch, who=who, policy=policy):
                w = ch.driver.w
                return dispatching_chooser(ch, {who: seat_space(w, for_turns(policy, turns, w))})
        got[name] = SB._removal_run(base, seasons, None, None, inner=inner)
    ref, _f, ref_hash = got["plain"]
    out = {"seat": seat, "control": control, "seasons": seasons, "turns": turns, "hash": ref_hash, "arms": {}}
    for name, (who, _p) in runs.items():
        if who is None:
            continue
        acts, _f, h = got[name]
        a, b = SB._others(ref, who), SB._others(acts, who)
        diff = {k: abs(a[k] - b[k]) for k in set(a) | set(b) if a[k] != b[k]}
        own = sum(abs(ref[k] - acts[k]) for k in set(ref) | set(acts) if k[0] == who and ref[k] != acts[k])
        out["arms"][name] = {"who": who, "differing": sum(diff.values()), "later": sum(n for k, n in diff.items() if k[1] >= turns),
                             "persons": len({k[0] for k in diff}), "own": own, "hash": h}
    return out


# ---------------------------------------------------------------------------------------------------
# B34's TWO GATE ARMS (v16 S-R04.c1.02; `16_PESSIMIST_GO_the_offer_names_what_is_held` gates 1 and 3, H-758's cite) as readings: what an offer names
# that its person could not know, and whether a person unheard of a goal-named seat's holder at build learns it later. Readers over the shipped run.
# ---------------------------------------------------------------------------------------------------

def _ids_named(c: Any) -> set:
    """The ids a candidate names: its `subject` and every string among its operands (a list's members too)."""
    out = {c.subject} if c.subject else set()
    for x in c.operands.values():
        if isinstance(x, str):
            out.add(x)
        elif isinstance(x, (list, tuple, frozenset, set)):
            out |= {y for y in x if isinstance(y, str)}
    return out


def closure(w: Any, p: Any) -> frozenset:
    """GATE 1's GENEROUS CLOSURE of what `p` could know (the source's): every id his own claims name (`person_q.ledger_names`, plus a claim's
    string `value`), both ends of every Tenure he is party to, and both ends of every Tenure on a thing he is party to a Tenure on (his household, his
    settlement). Closed Tenures included (generous). Observer-side: it reads `w.tenures`, which no person may."""
    from ..queries.person_q import ledger_names
    out = set(ledger_names(p.ledger)) | {c.value for c in p.ledger if isinstance(c.value, str)}
    things = {t.object for t in w.tenures if t.subject == p.id}
    out |= {x for t in w.tenures if p.id in (t.subject, t.object) or t.object in things for x in (t.subject, t.object)}
    return frozenset(out)


def outside_closure(seed: int, seasons: int = 2) -> dict:
    """GATE 1: over the shipped run of `build_realm(seed)` (`storybar.drive`, observed through `make_chooser`'s `watch`, which changes nothing packed),
    every offered row (the ranked candidates) naming a PERSON carried among its question's classed referents (`Question.classes`) who is outside the
    deliberating person's `closure`. Returns `{"rows", "deliberations", "occurrences", "askers", "named", "sources", "hash"}`: `occurrences` the
    gate's count (it asks 0), `askers`/`named` the distinct persons on each side, `sources` the occurrences by the question's `source`."""
    from collections import Counter
    from . import storybar as SB
    w = build_realm(seed)
    tally = {"rows": 0, "deliberations": 0, "occurrences": 0}
    askers, named, sources = set(), set(), Counter()

    def watch(p, q, ranked, _terms, _sampled):
        tally["deliberations"] += 1
        tally["rows"] += len(ranked)
        classed = {i for i, _c in getattr(q, "classes", ()) if i in w.persons and i != p.id}
        hits = [i for c in ranked for i in _ids_named(c) & classed]
        if not hits:
            return
        known = closure(w, p)
        for i in hits:
            if i not in known:
                tally["occurrences"] += 1
                askers.add(p.id)
                named.add(i)
                sources[q.source] += 1
    SB.drive(seed, seasons, "off", world=w, watch=watch)
    return {**tally, "askers": sorted(askers), "named": sorted(named), "sources": dict(sources), "hash": w.content_hash()}


def holder_news(seed: int, seasons: int = 2) -> dict:
    """GATE 3's 'LEARNS LATER' HALF: over the shipped run of `build_realm(seed)` (`storybar.drive`), the (person, seat) pairs over every seat a loaded
    goal's `seat_holders` lists (`boot/realm.py::goal_named_seats`) whose person holds no claim naming a holder (`person_q.holders_named`, the reader
    the goal's referents are) at build, and how many of those whose person still lives hold one after `seasons`; the goal-named seats' `hold`s opened
    or closed in the run; and the gate's own form, the persons with a live `commit` to a `seat_holders` goal unheard on every seat of it at build,
    and how many of them have heard by the end."""
    from . import storybar as SB
    from ..boot.realm import goal_named_seats
    from ..queries.person_q import holders_named
    w = build_realm(seed)
    named = goal_named_seats(w)
    heard = lambda pid, seat: bool(holders_named(w.persons[pid].ledger, seat))
    goals: dict = {}
    for seat, gids in named.items():
        for g in gids:
            goals.setdefault(g, set()).add(seat)
    askers = lambda: {(t.subject, t.object) for t in w.tenures if t.kind == "commit" and t.live and t.object in goals and t.subject in w.persons}
    unheard = {(pid, s) for pid in w.persons for s in named if not heard(pid, s)}
    gate = {(pid, g) for pid, g in askers() if not any(heard(pid, s) for s in goals[g])}
    holds = {t.id for t in w.tenures if t.kind == "hold" and t.live and t.object in named}
    pairs = len(w.persons) * len(named)
    SB.drive(seed, seasons, "off", world=w)
    living = {(pid, s) for pid, s in unheard if pid in w.persons}
    now = {t.id for t in w.tenures if t.kind == "hold" and t.live and t.object in named}
    return {"pairs": pairs, "seats": len(named), "unheard": len(unheard), "living": len(living),
            "learned": sum(heard(pid, s) for pid, s in living),
            "opened": len(now - holds), "closed": len(holds - now),
            "gate_unheard": len(gate), "gate_learned": sum(any(heard(pid, s) for s in goals[g]) for pid, g in gate if pid in w.persons),
            "hash": w.content_hash()}


def faction_line(w: Any, pid: Optional[str]) -> Optional[str]:
    """THE HOST'S LINE (resolver-side, never his belief): where the faction `pid` coheres under stands at the realm rung, `faction_q.standing`'s record and no reading of
    this file's own. `None` for a person the world no longer holds or a world with no realm rung."""
    from .governance_spine import _top_rung            # lazy: governance_spine imports this module
    top = _top_rung(w)
    if top is None or pid not in w.persons:
        return None
    prop = world_q.faction_of(w, pid)
    if prop is None:
        return f"host (resolver-side, not his belief) · {pid} coheres under no single faction"
    s = faction_q.standing(w, prop, top)
    return (f"host (resolver-side, not his belief) · faction {prop}: footprint {len(s.footprint)} rungs, {s.present} of {s.persons} present, "
            f"largest holder's share {s.sovereign_share:.2f}, {len(s.provinces)} provinces")


def transcript(name: str, seed: int, seasons: int, person: Optional[str] = None, out: Callable[[str], None] = print,
               ask: Optional[Callable[[Any], int]] = None) -> dict:
    """Play `scenarios.SCENARIOS[name]` through `scenarios.run` with `person` seated on `take_ranked`, printing each deliberation (`deliberation_lines`), the pick, the
    `account` since his last deliberation, and once a season the host's faction line. `ask(situation) -> int` is his pick of one of the questions asked of him
    (`development_space`'s), the first where `None`. Prints `content_hash` and, last, `ENDING <name> <kind>` where the run ended on one (B34.20, `IS-B3-GO-02`: the kind is the row's `kinds`, from the seat's side; before it,
    his `chronicle` and his whole `account`, and nothing of the antecedents `endings_reached` computes, which stay host-side until `reveal`, B38).
    THE STOPS (B34.19, `U5a_CORE_owed_edits` §F): the run's own, read through `scenarios.run`'s `ending`: a reached realm ending stops it only where the seat has no continuation
    (`has_continuation`; with one the ending is recorded, printed as `realm ending reached`, and the run plays on); a dead seat with no continuation stops it (`line_extinct`),
    with one the line says `re-seated`; and `seasons` stops it. No reveal is printed (B38). Returns `scenarios.run`'s dict, with `recorded`, the realm endings reached. Nothing here writes the world: the readers are `decision/sheet.py`'s."""
    from . import scenarios as SC                      # lazy: scenarios imports this module
    row = SC.SCENARIOS[name]
    built: list = []
    last: dict = {}                                    # person id -> the ids of the claims he held at his last deliberation
    state = {"n": 0, "tick": None, "seat": None}
    recorded: list = []                                # the realm endings reached while the run went on (`endings_reached`'s ids, in the order first seen)

    def note_endings(w: Any, pid: Optional[str]) -> None:
        for e in world_q.endings_reached(w):
            if e.ending not in recorded:
                recorded.append(e.ending)
                out(f"   realm ending reached: {e.ending}" + (" · he has a continuation" if has_continuation(w, pid) else " · he has none"))

    def host_line(pid: Optional[str]) -> None:
        text = faction_line(built[0], pid)
        if text is not None:
            out(f"   {text}")

    def learned(pid: Optional[str]) -> None:
        w = built[0]
        if pid in last and pid in w.persons:
            rows = account_lines(w.persons[pid], (), last[pid])
            out(f"   he has learned {len(rows)} thing(s) since his last deliberation")
            for line in rows:
                out(line)

    def pick(sheet):
        w = built[0]
        state["n"] += 1
        pid = sheet.person_id
        was = state["seat"] or (person if person is not None else row.seat(w))   # the one he was, where he never deliberated before dying
        if pid != was:
            out(f"-- re-seated: {was} is dead, the line continues under {pid}")
        out(f"-- deliberation {state['n']} · tick {w.tick} · {pid}")
        learned(pid)
        if state["tick"] != w.tick:
            host_line(pid)
            note_endings(w, pid)
            state["tick"] = w.tick
        for line in deliberation_lines(w, sheet, row.verbs):
            out(line)
        chosen = list(take_ranked(sheet))
        out(f"   pick {chosen}")
        # What he holds now is what he knew when he chose; the next `account` is the claims he holds then that he did not hold now. (A claim carries the stamp of the lap it
        # landed in, and WITNESS runs after DELIBERATE, so no `since` stamp read here can tell the lap just played from the ones before: the driver's `(tick, lap)` is a local, D-21.)
        last[pid] = frozenset(c.id for c in w.persons[pid].ledger)
        state["seat"] = pid
        return chosen

    r = SC.run(name, seed, seasons, pick=pick, person=person, on_build=built.append, ask=ask)
    w = built[0]
    note_endings(w, r["seat"])                         # an ending reached after his last deliberation is the one the run stopped on
    r["recorded"] = recorded
    if r["seat"] is not None and r["seat"] == state["seat"]:
        out("-- the run ended")
        learned(r["seat"])
        host_line(r["seat"])
    if r["ending"] is not None and r["seat"] in w.persons:      # AT AN ENDING (B34.20, `IS-B3-GO-02` (3)) his own chronicle and his whole account, and nothing of the world's truth
        held = w.persons[r["seat"]]
        c = chronicle(held, w.fixtures)
        out(f"-- the ending · {held.id} · chronicle {len(c.ledger)} claim(s) on {len(c.beliefs)} subject(s), {len(c.threads)} thread(s) · conviction {dict(c.conviction)}"
            f" · scar {dict(c.scar_pursuits)} · held {dict(c.scar_affiliations_held)} · history {dict(c.scar_affiliations_history)}")
        for line in account_lines(held, ()):
            out(line)
    out(f"{name} · seed {seed} · {r['seasons']} season(s) · tick {r['tick']} · seat {' > '.join(r['passed'])}")
    out(f"content_hash {r['hash']}")
    if r["ending"] is not None:                        # the last line, where the run ended on one (the batch gate reads it so)
        out(f"ENDING {r['ending']} {r['kind']}")
    return r


def _parse(argv: Sequence[str]) -> argparse.Namespace:
    ap = argparse.ArgumentParser(prog="python -m engine.season.harness.play_surface", description=__doc__.split("\n\n")[0])
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--person", help="the seated person's id (default: the scenario's own seat; the realm has none, so it prints its creation sheet)")
    ap.add_argument("--seasons", type=int, default=1)
    ap.add_argument("--question", type=int, default=0, help="which of the questions asked of him he answers (an index in attention order; 0, the default, is the shipped ranking)")
    ap.add_argument("--scenario", default="life", help="a name in `scenarios.SCENARIOS` (default `life`: the realm as built)")
    ap.add_argument("--stdio", action="store_true", help="the loop as a process on JSON lines: one deliberation out, one pick in (`serve`); needs --seat, and reads --seed and --seasons")
    ap.add_argument("--seat", action="append", default=[], help="with --stdio, a person id to seat on the pipe (repeat for more)")
    return ap.parse_args(argv)


def main(argv: Optional[Sequence[str]] = None) -> int:
    a = _parse(sys.argv[1:] if argv is None else argv)
    if a.stdio:
        if not a.seat:
            raise SystemExit("--stdio needs at least one --seat")
        return 0 if serve(a.seed, a.seasons, a.seat) is not None else 2
    from . import scenarios as SC                      # lazy: scenarios imports this module
    if a.scenario not in SC.SCENARIOS:
        raise SystemExit(f"no scenario {a.scenario!r}; registered: {sorted(SC.SCENARIOS)}")
    row = SC.SCENARIOS[a.scenario]
    if row.seat is None and a.person is None:          # no default seat: the creation sheet is the pick list, and the run does not start
        print(f"{a.scenario} has no default seat; pass --person with one of:")
        w = row.build(a.seed)
        for line in creation_lines(w):
            print(line)
        return 2
    transcript(a.scenario, a.seed, a.seasons, a.person, ask=None if a.question == 0 else (lambda s: min(a.question, len(s.asked) - 1)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

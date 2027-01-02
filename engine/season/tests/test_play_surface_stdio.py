"""GO.07e -- `play_surface --stdio`: the loop's entry point, JSON lines on stdio (one deliberation out, one pick in).

A real child process, driven through its pipes by a scripted client. Two tests, each observing a run:

  * the gate -- a client that answers every deliberation with the rows `take_ranked` would take reaches the realm hash `surface_trace`'s in-process `take_ranked` run
    reaches, having been asked once per deliberation `surface_trace` recorded, over the same persons, budgets and offer lengths.
  * the control -- a client that answers one seat's deliberations with the last row of the offer instead reaches another hash.

Sized to one short season (`STRETCHES`) at seed 0 and three seats: a seat's offer is what the pipe carries, and the seed-1 and
seed-2 realms are the same code on other data, so a longer or wider run observes nothing the first does not.
"""
import io
import json
import subprocess
import sys

import pytest

from engine.season import decision
from engine.season.boot.realm import build_realm
from engine.season.data.fixtures import DEFAULT_FIXTURES, REALM_FIXTURES
from engine.season.harness import play_surface
from engine.season.harness.play_surface import serve, surface_trace
from engine.season.state.carriers import Claim

SEED, SEASONS, SEAT_COUNT = 0, 1, 3
STRETCHES = 2                  # of the shipped 5 (`Fixtures season_laps`): the second round of choosing answers what the first did, and every line of the pipe is crossed in both

#: What the child runs: the module as `python -m` runs it, in a process whose season has `STRETCHES` rounds.
_CHILD = ("import runpy, sys; from engine.season.data import fixtures as F; "
          f"[f._v.__setitem__('season_laps', {STRETCHES}) for f in (F.DEFAULT_FIXTURES, F.REALM_FIXTURES)]; "
          "sys.argv[0] = 'play_surface'; runpy.run_module('engine.season.harness.play_surface', run_name='__main__')")


@pytest.fixture(scope="module")
def reference():
    """The in-process `take_ranked` run: the seats, the realm hash and one `SurfaceRow` per deliberation."""
    with pytest.MonkeyPatch.context() as mp:
        for fixtures in (DEFAULT_FIXTURES, REALM_FIXTURES):
            mp.setitem(fixtures._v, "season_laps", STRETCHES)
        return _taken_whole()


def _taken_whole():
    w = build_realm(SEED)
    seats = tuple(sorted(p.id for p in w.persons.values() if not p.is_cohort))[:SEAT_COUNT]
    built: list = []
    rows = surface_trace(SEED, SEASONS, seats, on_build=built.append)
    return {"seats": seats, "rows": rows, "hash": built[0].content_hash()}


def _drive(seats, answer):
    """Run the child at `seats` and answer each deliberation line with `answer(message) -> list[int]`; returns `(deliberations, the closing message)`."""
    cmd = [sys.executable, "-c", _CHILD, "--stdio", "--seed", str(SEED), "--seasons", str(SEASONS)]
    for s in seats:
        cmd += ["--seat", s]
    asked: list = []
    with subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, bufsize=1) as child:
        for line in child.stdout:
            msg = json.loads(line)
            if "approach" in msg:                       # v17 M.D3, M.D10: somebody comes to ask for a day: what they would say of themselves
                reply = {"answer": None}
            elif "asked" in msg:                        # FIELDWORK: a question put to them: what they would say of themselves
                reply = {"say": None}
            elif "follow_up" in msg:
                reply = {"ask": None}
            elif "deliberation" in msg:                 # `halt`: stopped at every opening, as the in-process run asks at every one
                asked.append(msg)
                reply = {"pick": answer(msg), "halt": True}
            else:
                end = msg
                break
            child.stdin.write(json.dumps(reply) + "\n")
            child.stdin.flush()
        child.stdin.close()
        assert child.wait(timeout=60) == 0
    return asked, end


def _ranked(msg) -> list:
    """What `take_ranked` takes, as a client can read it: every row in order but the last ones marked `line`, which a line of the person's holds back (`ED-IN-0606` D)."""
    rows = msg["offer"]["rows"]
    n = len(rows)
    while n and rows[n - 1]["line"]:
        n -= 1
    return list(range(n))


def test_scripted_client_over_the_pipe_reaches_the_in_process_hash(reference):
    asked, end = _drive(reference["seats"], _ranked)
    assert end["content_hash"] == reference["hash"]
    assert [(m["person"], m["situation"]["budget"], len(m["offer"]["rows"])) for m in asked] == \
           [(r.person, r.budget, r.rows) for r in reference["rows"]]
    assert asked and any(m["offer"]["rows"] for m in asked), "no deliberation carried a row to pick"
    assert all(r["index"] == i for m in asked for i, r in enumerate(m["offer"]["rows"]))


def test_a_client_taking_another_row_reaches_another_hash(reference):
    last = lambda m: [len(m["offer"]["rows"]) - 1] if m["offer"]["rows"] else []
    _, end = _drive(reference["seats"][:1], last)
    assert end["content_hash"] != reference["hash"]


def test_the_others_have_chosen_before_the_seats_reply_is_read(monkeypatch):
    """v19 MEANWHILE (D11 step 1): the seat's line goes out, everyone else chooses, and only then is the reply read. The reply here is none, so the run ends at the first
    deliberation; the order's moving nothing is the gate test's hash above."""
    chosen: list = []
    real = decision.assemble
    monkeypatch.setattr(decision, "assemble", lambda me, *a, **k: chosen.append(me.id) or real(me, *a, **k))
    w = build_realm(SEED)
    persons = [p.id for p in w.persons.values()]
    seat = persons[len(persons) // 2]           # not first in the store's order, or the old order would pass too
    at_read: list = []

    class Silent:
        def readline(self):
            at_read.extend(chosen)
            return ""

    assert serve(SEED, SEASONS, (seat,), Silent(), io.StringIO()) is None
    assert at_read and at_read[0] == seat, "the seat was not asked first"
    assert sorted(at_read) == sorted(persons), "somebody had not chosen when the reply was read"


def test_a_row_done_or_turned_away_this_season_is_marked_spent(monkeypatch):
    """v19 REFUSALS: after a first stretch in which the seat takes every row, the next page marks rows it has already done or been turned away from; the first marks none."""
    w = build_realm(SEED)
    seat = next(t.subject for t in w.tenures if t.object == "off_king" and t.kind == "hold")      # the one with most to be refused

    def misled(*a, **k):      # who has heard that a post of his own, which is held, stands empty: naming somebody to it is refused
        world = build_realm(*a, **k)
        world.persons[seat].ledger.append(Claim("c_misled", seat, "off_spymaster", "tenure.closed", True, 0, "firsthand", 100, "own", lap=1))
        return world
    monkeypatch.setattr(play_surface, "build_realm", misled)
    pages: list = []

    class Takes:
        def __init__(self, out):
            self.out = out

        def readline(self):
            msg = json.loads(self.out.getvalue().splitlines()[-1])
            if "approach" in msg:
                return json.dumps({"answer": None}) + "\n"
            if "asked" in msg:
                return json.dumps({"say": None}) + "\n"
            if "follow_up" in msg:
                return json.dumps({"ask": None}) + "\n"
            pages.append(msg)
            rows = msg["offer"]["rows"]
            sure = [i for i, r in enumerate(rows) if (r["candidate"]["verb"], r["candidate"]["subject"]) == ("confer", "off_spymaster")]      # first: the post is held
            return "" if len(pages) > 1 else json.dumps({"pick": [*sure, *(i for i in range(len(rows)) if i not in sure)], "halt": True}) + "\n"

    out = io.StringIO()
    serve(SEED, SEASONS, (seat,), Takes(out), out)
    assert pages[0]["spent"] == [] and pages[1]["spent"], "nothing was done or turned away in the first stretch"
    assert set(pages[1]["spent"]) <= set(range(len(pages[1]["offer"]["rows"])))
    assert pages[1]["refused"] and {i for i, _ in pages[1]["refused"]} <= set(pages[1]["spent"]), "no row he was refused says what was short"

"""GO.07e -- `play_surface --stdio`: the loop's entry point, JSON lines on stdio (one deliberation out, one pick in).

A real child process, driven through its pipes by a scripted client. Two tests, each observing a run:

  * the gate -- a client that answers every deliberation with the rows `take_ranked` would take reaches the realm hash `surface_trace`'s in-process `take_ranked` run
    reaches, having been asked once per deliberation `surface_trace` recorded, over the same persons, budgets and offer lengths.
  * the control -- a client that answers one seat's deliberations with the last row of the offer instead reaches another hash.

Sized to one season at seed 0 and three seats (the horizon `test_surface_trace.py` reads the same way): a seat's offer is what the pipe carries, and the seed-1 and
seed-2 realms are the same code on other data, so a longer or wider run observes nothing the first does not.
"""
import json
import subprocess
import sys

import pytest

from engine.season.boot.realm import build_realm
from engine.season.harness.play_surface import surface_trace

SEED, SEASONS, SEAT_COUNT = 0, 1, 3


@pytest.fixture(scope="module")
def reference():
    """The in-process `take_ranked` run: the seats, the realm hash and one `SurfaceRow` per deliberation."""
    w = build_realm(SEED)
    seats = tuple(sorted(p.id for p in w.persons.values() if not p.is_cohort))[:SEAT_COUNT]
    built: list = []
    rows = surface_trace(SEED, SEASONS, seats, on_build=built.append)
    return {"seats": seats, "rows": rows, "hash": built[0].content_hash()}


def _drive(seats, answer):
    """Run the child at `seats` and answer each deliberation line with `answer(message) -> list[int]`; returns `(deliberations, the closing message)`."""
    cmd = [sys.executable, "-m", "engine.season.harness.play_surface", "--stdio", "--seed", str(SEED), "--seasons", str(SEASONS)]
    for s in seats:
        cmd += ["--seat", s]
    asked: list = []
    with subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, bufsize=1) as child:
        for line in child.stdout:
            msg = json.loads(line)
            if "approach" in msg:                       # v17 M.D3, M.D10: somebody comes to ask for a day: what they would say of themselves
                reply = {"answer": None}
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


def test_scripted_client_over_the_pipe_reaches_the_in_process_hash(reference):
    asked, end = _drive(reference["seats"], lambda m: list(range(len(m["offer"]["rows"]))))
    assert end["content_hash"] == reference["hash"]
    assert [(m["person"], m["situation"]["budget"], len(m["offer"]["rows"])) for m in asked] == \
           [(r.person, r.budget, r.rows) for r in reference["rows"]]
    assert asked and any(m["offer"]["rows"] for m in asked), "no deliberation carried a row to pick"
    assert all(r["index"] == i for m in asked for i, r in enumerate(m["offer"]["rows"]))


def test_a_client_taking_another_row_reaches_another_hash(reference):
    last = lambda m: [len(m["offer"]["rows"]) - 1] if m["offer"]["rows"] else []
    _, end = _drive(reference["seats"][:1], last)
    assert end["content_hash"] != reference["hash"]

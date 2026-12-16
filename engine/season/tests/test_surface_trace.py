"""B41.05 -- `play_surface.surface_trace`: the offer a seated person sees, digested per deliberation (`16_PESSIMIST_GO_surface_pins` §1).

`World.content_hash()` folds the state and the log and no `Offer`, `Situation` or ranking, so a ranker that formed the wrong set for a seated person
leaves it equal. Three tests, each observing a run:

  * gate 1 -- the trace is a reader: the run it seats persons in has the plain run's hash. (Hash-seed independence is read by running this test under `PYTHONHASHSEED` 0, 1 and 2 by hand; nothing here sets it.)
  * gate 2 -- a pick that keeps only the first `budget x interactions_per_scene` rows of each offer leaves the hash equal and moves every seated person's digest.
  * the control -- one seat taking one different row (the last, not the first) moves the hash, so the instrument can see a difference in a run.
"""
import pytest

from engine.season.boot.realm import build_realm
from engine.season.harness.play_surface import surface_trace
from engine.season.harness.populated import run as plain_run

SEED, SEASONS, SEAT_COUNT = 0, 2, 3


@pytest.fixture(scope="module")
def plain():
    """The plain run at seed 0 and the persons to seat: the first `SEAT_COUNT` non-cohort persons by id, read off the world before it runs."""
    w = build_realm(SEED)
    seats = tuple(sorted(p.id for p in w.persons.values() if not p.is_cohort))[:SEAT_COUNT]
    per = w.fixtures.get("interactions_per_scene")
    plain_run(SEASONS, SEED, w=w)
    return {"hash": w.content_hash(), "seats": seats, "per": per}


def _trace(seats, **kw):
    built: list = []
    rows = surface_trace(SEED, SEASONS, seats, on_build=built.append, **kw)
    return rows, built[0].content_hash()


@pytest.fixture(scope="module")
def traced(plain):
    return _trace(plain["seats"])


def test_trace_run_hash_equals_plain_run(plain, traced):
    rows, h = traced
    assert h == plain["hash"]
    assert len(plain["seats"]) == SEAT_COUNT
    for pid in plain["seats"]:
        assert any(r.person == pid for r in rows), f"{pid} was never recorded deliberating"
    assert all(r.digest and r.rows >= 0 for r in rows)
    assert all(len(r.digest) == 32 for r in rows)


def test_truncating_pick_changes_every_digest_and_not_the_hash(plain, traced):
    base_rows, _ = traced
    per = plain["per"]
    trunc_rows, h = _trace(plain["seats"], pick=lambda sheet: range(min(len(sheet.candidates), sheet.budget * per)))
    assert h == plain["hash"]
    assert [(r.tick, r.lap, r.person) for r in trunc_rows] == [(r.tick, r.lap, r.person) for r in base_rows]
    moved = {pid: False for pid in plain["seats"]}
    cut = 0
    for a, b in zip(base_rows, trunc_rows):
        if a.rows > a.budget * per:
            cut += 1
        if a.digest != b.digest:
            moved[a.person] = True
    assert cut > 0, "no offer was long enough for the truncation to cut it"
    assert all(moved.values()), moved


def test_one_seat_one_different_row_moves_the_hash(plain, traced):
    last = lambda sheet: [len(sheet.candidates) - 1] if sheet.candidates else []
    _, h = _trace(plain["seats"][:1], pick=last)
    assert h != plain["hash"]

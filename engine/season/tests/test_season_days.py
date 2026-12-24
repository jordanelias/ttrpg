"""v17 M.C (DAYS-CORE): THE SEASON IN DAYS. One fact read in several places: the day of an act is the day of its Event, of every claim the Event deposits, and the place it is folded in.

The worlds are `probes.tiny_world` and a handful of hand-built acts; nothing here needs more than one season."""

from __future__ import annotations

import pytest

from ..data import days as D
from ..data.fixtures import DEFAULT_FIXTURES
from ..harness import probes as P
from ..loop.driver import SeasonDriver
from ..loop.resolve import _canonical_order, stratum_of
from ..queries.world_q import FIRED_KIND
from ..state.carriers import Act, Scene


def _season(w, choose=P.NOCHOOSE):
    d = SeasonDriver(w)
    d.season(choose, None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    return d


def test_every_day_is_in_one_stretch_and_a_season_is_ninety():
    fx = DEFAULT_FIXTURES
    got = [day for n in range(fx.get("season_laps")) for day in range(D.stretch_days(fx, n)[0], D.stretch_days(fx, n)[1] + 1)]
    assert got == list(range(1, 91))
    assert D.stretch_days(fx, 2) == (37, 54), "five stretches of eighteen days"
    assert D.stretch_days(fx.sweep("season_laps", 1), 0) == (1, 90)
    assert D.day_after(fx, (3, 85), 10) == (4, 5), "ten days after day 85 is day 5 of the next season"


@pytest.mark.parametrize("due,stretch", [(1, 0), (18, 0), (19, 1), (40, 2), (90, 4)])
def test_a_date_fires_in_the_stretch_that_holds_its_day(due, stretch):
    w = P.tiny_world()
    w.dates["d_x"] = dict(id="d_x", venue="S", due_at=w.tick, due_day=due, holder="off_duke", fired=False)
    seen = {}

    def choose(p, v, s, ask):
        seen.setdefault(d.lap, w.dates["d_x"]["fired"])
        return []
    d = SeasonDriver(w)
    d.season(choose, None, contest_max_depth=1)
    assert seen == {n: n >= stretch for n in range(5)}, seen
    fired = [e for e in w.log if e.kind in (FIRED_KIND, "docket.formed")]
    assert [e.day for e in fired] == [due, due]
    heard = [c for p in w.persons.values() for c in p.ledger if c.predicate == FIRED_KIND]
    assert heard and {c.lap for c in heard} == {due}, "who hears of it holds the day it fell"


def test_an_overdue_date_fires_at_the_season_opening_and_a_later_season_waits():
    w = P.tiny_world()
    w.tick = 2
    for name, at in (("late", 1), ("next", 3)):
        w.dates[name] = dict(id=name, venue="S", due_at=at, due_day=70, holder=None, fired=False)
    _season(w)
    assert w.dates["late"]["fired"] and not w.dates["next"]["fired"]
    assert [e.day for e in w.log if e.kind == FIRED_KIND] == [1]


def test_every_event_has_a_day_and_its_claims_carry_it():
    w = P.tiny_world()
    _season(w, lambda p, v, s, ask: [Act(f"a_{p.id}_{d_of(w)}", p.id, "utter", payload={"subject": "S"})][:max(0, ask())])
    assert all(1 <= e.day <= 90 for e in w.log), [e.kind for e in w.log if not e.day]
    by_id = {c.id: c for p in w.persons.values() for c in p.ledger}
    checked = 0
    for e in w.log:
        for pid in w.persons:
            for n in range(3):
                c = by_id.get(P.H(w.world_seed, e.emitted_at, pid, f"claim:{e.id}:{n}"))
                if c is not None:
                    checked += 1
                    assert c.lap == e.day
    assert checked >= 5, checked


def d_of(w):
    return len(w.log)


def test_the_day_comes_before_the_stratum_in_the_fold():
    """An act of day 15 of an earlier stratum, handed over first, folds after one of day 3."""
    w = P.tiny_world()
    late = Act("a_late", "p_low", "move", payload={"subject": "S"}, day=15)
    early = Act("a_early", "p_mid", "utter", payload={"subject": "S"}, day=3)
    assert stratum_of(late) < stratum_of(early), "the fixture must set the stratum against the day"
    assert [a.id for a in _canonical_order(w, [late, early])] == ["a_early", "a_late"]


def test_a_stretch_is_folded_day_by_day_and_the_log_of_day_three_is_there_on_day_fifteen():
    """Two scenes of one stretch, handed over in reverse: day 3 is resolved, fought and logged before day 15 is resolved. WITNESS runs once, after both."""
    w = P.tiny_world()
    d = SeasonDriver(w)
    sc = {n: Scene(f"sc_{n}", pid, [Act(f"a_{n}", pid, "utter", payload={"subject": "S"}, scene=f"sc_{n}", day=n)], day=n)
          for n, pid in ((15, "p_low"), (3, "p_mid"))}
    d.deliberate = lambda *_: {x.id: x for x in sc.values()} if d.lap == 0 else {}
    calls = []
    resolve, witness = d.resolve, d.witness
    d.resolve = lambda t, acts, depth, scenes=None: (calls.append((d.day, [a.id for a in acts], [e.day for e in w.log if e.causes[0].startswith("a_")])),
                                                     resolve(t, acts, depth, scenes=scenes))[1]
    d.witness = lambda t, events: (calls.append("witness"), witness(t, events))[1]
    d.season(P.NOCHOOSE, None, contest_max_depth=1)
    first = calls[:calls.index("witness")]
    assert [(day, ids) for day, ids, _ in first] == [(3, ["a_3"]), (15, ["a_15"])], first
    assert first[0][2] == [] and first[1][2] and set(first[1][2]) == {3}, first

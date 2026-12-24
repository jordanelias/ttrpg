"""DTH-1 (workplan v17, card K02) -- `world_q.failed_harvest_at(w, rung)`: this season's harvest draw over a settlement's ground landed Failure AND
its stores last fewer than `Fixtures dearth_store_seasons` seasons of its own need.

The two halves are planted apart on `harness/scarce.build`: the year's SPELL is swept to a term no roll can clear (every draw Failure) or none can
miss (every draw Overwhelming), and the stores are written by hand. A Query: it writes nothing."""

from __future__ import annotations

from ..data.fixtures import DEFAULT_FIXTURES
from ..harness import scarce as S
from ..queries import world_q

BAD = DEFAULT_FIXTURES.sweep("season_spell_draw", (100,))       # an obstacle no net clears: every draw is Failure
GOOD = DEFAULT_FIXTURES.sweep("season_spell_draw", (-100,))     # an obstacle every net clears: every draw is Overwhelming


def _town(fixtures, seasons_held):
    """The hungry settlement, its stores set to `seasons_held` seasons of its cohort's need."""
    w = S.build(fixtures=fixtures)
    need = world_q.demanded(w, S.HUNGRY)
    assert sum(need.values()) > 0, "vacuous: nobody eats here"
    w.rungs[S.HUNGRY].stores = {kind: int(units * seasons_held) for kind, units in need.items()}
    return w


def test_a_failed_harvest_with_thin_stores_is_the_fact():
    w = _town(BAD, 1)
    assert world_q.season_band_of(w, world_q.enclosing_territory(w, S.HUNGRY)) == "Failure"
    assert world_q.failed_harvest_at(w, S.HUNGRY) is True


def test_a_failed_harvest_with_full_stores_is_not():
    assert world_q.failed_harvest_at(_town(BAD, 3), S.HUNGRY) is False


def test_empty_stores_after_a_good_harvest_are_not():
    w = _town(GOOD, 0)
    assert world_q.season_band_of(w, world_q.enclosing_territory(w, S.HUNGRY)) != "Failure"
    assert world_q.failed_harvest_at(w, S.HUNGRY) is False


def test_the_line_is_the_fixtures_number_of_seasons_and_exactly_that_many_is_enough():
    assert DEFAULT_FIXTURES.get("dearth_store_seasons") == 2
    w = _town(BAD, 2)
    assert world_q.failed_harvest_at(w, S.HUNGRY) is False
    kind = next(k for k, v in w.rungs[S.HUNGRY].stores.items() if v)
    w.rungs[S.HUNGRY].stores[kind] -= 1
    assert world_q.failed_harvest_at(w, S.HUNGRY) is True
    assert world_q.failed_harvest_at(_town(BAD.sweep("dearth_store_seasons", 1), 1), S.HUNGRY) is False


def test_a_place_with_nobody_to_feed_has_none_and_nothing_is_written():
    """`hunger`'s `cover` reads 0 where nobody eats, so without the need test an empty settlement would hold the fact."""
    w = S.build(fixtures=BAD)
    w.rungs[S.GRANARY].stores = {}
    before = w.content_hash()
    assert sum(world_q.demanded(w, S.GRANARY).values()) == 0
    assert world_q.failed_harvest_at(w, S.GRANARY) is False
    assert world_q.failed_harvest_at(w, S.HUNGRY) is True       # the control: the hungry town beside it holds it
    assert w.content_hash() == before

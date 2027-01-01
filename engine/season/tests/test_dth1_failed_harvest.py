"""DTH-1 (workplan v17, card K02) -- `world_q.failed_harvest_at(w, rung)`: this season's harvest draw over a settlement's ground landed Failure AND
its stores of some grown kind it eats last fewer than `Fixtures dearth_store_seasons` seasons.

The two halves are planted apart on `harness/scarce.build`: the year's SPELL is swept to a term no roll can clear (every draw Failure) or none can
miss (every draw Overwhelming), and the stores are written by hand. A Query: it writes nothing."""

from __future__ import annotations

import pytest

from ..data.fixtures import DEFAULT_FIXTURES
from ..harness import scarce as S
from ..queries import world_q

BAD = DEFAULT_FIXTURES.sweep("season_spell_draw", (100,))       # an obstacle no net clears: every draw is Failure
GOOD = DEFAULT_FIXTURES.sweep("season_spell_draw", (-100,))     # an obstacle every net clears: every draw is Overwhelming


def _town(fixtures, seasons_held):
    """The hungry settlement, its stores set to `seasons_held` seasons of its cohort's need."""
    w = S.build(fixtures=fixtures)
    w.tick = 2          # the harvest season (v19 FIELDS): before the first one, no harvest has failed
    need = world_q.demanded(w, S.HUNGRY)
    assert sum(need.values()) > 0, "vacuous: nobody eats here"
    w.rungs[S.HUNGRY].stores = {kind: int(units * seasons_held) for kind, units in need.items()}
    return w


def _check_a_failed_harvest_with_thin_stores_is_the_fact():
    w = _town(BAD, 1)
    assert world_q.season_band_of(w, world_q.enclosing_territory(w, S.HUNGRY)) == "bad"
    assert world_q.failed_harvest_at(w, S.HUNGRY) is True


def _check_a_failed_harvest_with_full_stores_is_not():
    assert world_q.failed_harvest_at(_town(BAD, 3), S.HUNGRY) is False


def _check_empty_stores_after_a_good_harvest_are_not():
    w = _town(GOOD, 0)
    assert world_q.season_band_of(w, world_q.enclosing_territory(w, S.HUNGRY)) != "bad"
    assert world_q.failed_harvest_at(w, S.HUNGRY) is False


def test_the_fact_needs_a_failed_draw_and_thin_stores():
    failures = []
    for check in (_check_a_failed_harvest_with_thin_stores_is_the_fact, _check_a_failed_harvest_with_full_stores_is_not, _check_empty_stores_after_a_good_harvest_are_not):
        try:
            check()
        except (AssertionError, pytest.fail.Exception) as e:
            failures.append(f"{check.__name__}: {e}")
    assert not failures, "\n".join(failures)


def test_the_line_is_the_fixtures_number_of_seasons_and_exactly_that_many_is_enough():
    assert DEFAULT_FIXTURES.get("dearth_store_seasons") == 2
    w = _town(BAD, 2)
    assert world_q.failed_harvest_at(w, S.HUNGRY) is False
    w.rungs[S.HUNGRY].stores["grain"] -= 1
    assert world_q.failed_harvest_at(w, S.HUNGRY) is True
    assert world_q.failed_harvest_at(_town(BAD.sweep("dearth_store_seasons", 1), 1), S.HUNGRY) is False


def _check_grain_running_out_is_enough_however_much_salt_is_held():
    w = _town(BAD, 3)
    need = world_q.demanded(w, S.HUNGRY)
    w.rungs[S.HUNGRY].stores["grain"] = 0
    w.rungs[S.HUNGRY].stores["salt"] = 100 * sum(need.values())     # counted as food, this would feed them a hundred seasons
    assert world_q.hunger(w, S.HUNGRY)[1] == 0                      # it is not counted (ED-SE-0122)
    assert world_q.failed_harvest_at(w, S.HUNGRY) is True


def _check_a_kind_no_harvest_grows_running_out_is_not_a_failed_harvest():
    """A Failure draw scales grain alone (`grown_kinds`): a town with a full granary and no salt is not short through its harvest."""
    w = _town(BAD, 3)
    assert world_q.demanded(w, S.HUNGRY)["salt"] > 0, "vacuous: nobody eats salt"
    w.rungs[S.HUNGRY].stores["salt"] = 0
    assert world_q.failed_harvest_at(w, S.HUNGRY) is False


def test_only_a_grown_kind_running_out_counts():
    failures = []
    for check in (_check_grain_running_out_is_enough_however_much_salt_is_held, _check_a_kind_no_harvest_grows_running_out_is_not_a_failed_harvest):
        try:
            check()
        except (AssertionError, pytest.fail.Exception) as e:
            failures.append(f"{check.__name__}: {e}")
    assert not failures, "\n".join(failures)


def test_it_reads_this_seasons_draw_over_this_settlements_territory():
    """The shipped spread: a seed and tick where this territory's draw is a Failure, and neither the realm-wide key's nor the season before's is."""
    for seed in range(400):
        w = S.build(seed)
        w.tick = 2
        territory = world_q.enclosing_territory(w, S.HUNGRY)
        here = world_q.season_band_of(w, territory)
        others = (world_q.season_band_of(w), world_q.season_band_of(w, territory, 1))          # a town's own key reads its land's weather
        if here == "bad" and "bad" not in others:
            break
    else:
        raise AssertionError("no seed separates this territory's draw from the others")
    w.rungs[S.HUNGRY].stores = {}
    assert world_q.failed_harvest_at(w, S.HUNGRY) is True


def test_a_place_with_nobody_to_feed_has_none_and_nothing_is_written():
    """Empty stores, a failed harvest, and no mouths."""
    w = S.build(fixtures=BAD)
    w.tick = 2          # the harvest season
    w.rungs[S.GRANARY].stores = {}
    before = w.content_hash()
    assert sum(world_q.demanded(w, S.GRANARY).values()) == 0
    assert world_q.failed_harvest_at(w, S.GRANARY) is False
    assert world_q.failed_harvest_at(w, S.HUNGRY) is True       # the control: the hungry town beside it holds it
    assert w.content_hash() == before

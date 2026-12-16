"""B21s.01 (CR-73) -- the strife instrument's SH reading: a natural shock is a LOW DRAW THAT BITES.

`harness.strife.natural_shocks` reads the log and the draw after the run: a `(territory, tick)` at which the larder pass logged a `shortfall:<kind>` at a
settlement of the territory AND whose draw of the season BEFORE (`world_q.season_band_of(w, territory, tick - 1)`, asked again) landed in the lowest band.
The lag is MATTER's order (a season's larder is drawn against last season's stores, the yield replenishes after), so the bite is a season behind the draw.
The worlds are hand-built one-territory towns (`test_season_weather._town`), two MATTER barriers each, and differ in one thing:

  * a lowest draw at tick 0 and a shortfall at tick 1             -> one shock, at tick 1 (the lag);
  * the same draw and a full larder (no shortfall is logged)      -> none (weather alone, a bad season at worst);
  * a shortfall at tick 1 after a draw that is not the lowest     -> none (a shortfall without a shock is not SH).

The draw is keyed `(world_seed, tick, territory)`, so the seed picks the band; the tests find a seed by asking the draw, never by hard-coding one.
Run once and not kept: dropping the draw condition makes the third world read a shock.
"""

from __future__ import annotations

from ..data.requires import SHORTFALL_PREDICATE
from ..harness import strife as H
from ..queries import world_q
from .test_season_weather import TOWN, UNIT, _matter, _no_spoilage, _town  # noqa: F401  (`_no_spoilage` is the file's autouse fixture)

TERRITORY = "terr_town"
FULL = {"grain": 10_000, "salt": 10_000}


def _lowest_bands() -> set:
    f = world_q.SEASON_BAND_FACTORS
    return {b for b, v in f.items() if v == min(f.values())}


def _two_barriers(seed: int, stores=None):
    """Two MATTER barriers (ticks 0 and 1) over the town, its larder `stores` where given; returns (world, the ticks a shortfall was logged at)."""
    w = _town(UNIT, seed)
    if stores is not None:
        w.rungs[TOWN].stores = dict(stores)
    ticks = []
    for _ in range(2):
        evs = _matter(w)
        if any(str(o.predicate).partition(":")[0] == SHORTFALL_PREDICATE for e in evs for o in e.observed):
            ticks.append(w.tick)
        w.tick += 1
    return w, ticks


def _seed_where(low: bool, stores=None) -> int:
    """A seed whose tick-0 draw is (or is not) in the lowest band and whose town logs a shortfall at tick 1."""
    for seed in range(200):
        w = _town(UNIT, seed)
        if (world_q.season_band_of(w, TERRITORY, 0) in _lowest_bands()) == low and 1 in _two_barriers(seed, stores)[1]:
            return seed
    raise AssertionError("no seed in 200 draws the wanted band with a tick-1 shortfall")


def test_a_lowest_member_draw_then_a_shortfall_reads_one_sh_a_season_later():
    w, ticks = _two_barriers(_seed_where(low=True))
    assert 1 in ticks, "the town must log a shortfall at tick 1, or this reads nothing"
    assert H.natural_shocks(w) == {(TERRITORY, 1)}


def test_the_same_draw_with_a_full_larder_reads_none():
    w, ticks = _two_barriers(_seed_where(low=True), FULL)    # FULL never runs short, so this seed is read for its draw alone
    assert not ticks
    assert H.natural_shocks(w) == frozenset()


def test_a_shortfall_at_a_middle_or_high_draw_reads_none():
    seed = _seed_where(low=False, stores={})
    w, ticks = _two_barriers(seed, {})
    assert 1 in ticks
    assert world_q.season_band_of(w, TERRITORY, 0) not in _lowest_bands()
    assert H.natural_shocks(w) == frozenset()


def test_season_factor_of_with_no_tick_is_todays_value():
    """The optional `tick` defaults to `w.tick`, and a past tick recomputes that season's draw from its key."""
    w = _town(UNIT, 4)
    now = world_q.season_factor_of(w, TERRITORY)
    assert world_q.season_factor_of(w, TERRITORY, w.tick) == now
    before = w.content_hash()
    w.tick = 1
    assert world_q.season_factor_of(w, TERRITORY, 0) == now        # tick 0 asked from tick 1: the draw of the past season
    w.tick = 0
    assert w.content_hash() == before                              # reading draws advances no state

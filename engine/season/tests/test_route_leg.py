"""B12b.02 (CP-T10-01) -- `world_q.route` / `road_days`: a journey's path and its days over the settlement graph.

WHAT IS ASKED: on the built realm, how long a journey between two settlements is (the card's two worked roads), that a journey out of the
realm is still a blocked travel, and that the ground of a settlement is read through the one owner of terrain at a point
(`mass_battle.terrain_type_at`): a settlement planted in a pass nested in the mountain costs the pass's 2.0, one planted in the mountain's
interior may not be entered.
"""

from __future__ import annotations

import copy

import pytest

from ..boot.realm import build_realm
from ..data import geography as geo_data
from ..data.rosters import settlement_rung_id
from ..loop.effects_migration import _eff_move
from ..queries import world_q
from ..state.carriers import Act
from ..state.gate import NO_CHANGE

S = settlement_rung_id


@pytest.fixture(scope="module")
def realm():
    return build_realm(0)


@pytest.fixture
def planted(monkeypatch):
    """`plant(sid, point)`: the geography the route reads, with settlement `sid`'s coords moved to `point` (a deep copy; the shared mapping is
    never written, and `monkeypatch` puts the cache back)."""
    geo = copy.deepcopy(geo_data.geography())
    monkeypatch.setattr(geo_data, "_CACHE", geo)

    def plant(sid, point):
        geo["settlements"][sid]["coords"] = list(point)
    return plant


def _check_an_adjacent_pair_is_one_leg_apart(realm):
    path, cost = world_q.route(realm, S("S-001"), S("S-003"))
    assert path == (S("S-001"), S("S-003")) and cost == 1.0
    assert world_q.road_days(realm, S("S-001"), S("S-003")) == 7


def _check_five_edges_are_four_legs(realm):
    """S-003 -> S-101 is five edges at cost 8.0, `ceil(8.0 / 2.0)` = 4 legs of seven days. (The card's own probe, S-013, is a place of S-012 since v19 PROVINCES: below.)"""
    path, cost = world_q.route(realm, S("S-003"), S("S-101"))
    assert len(path) == 6 and path[0] == S("S-003") and path[-1] == S("S-101") and cost == 8.0
    assert world_q.road_days(realm, S("S-003"), S("S-101")) == 28


def _check_a_places_roads_are_its_towns(realm):
    """v19 PROVINCES: Aschenbach (S-013) is a place on Stillhelm's land (S-012): the road to it and from it is Stillhelm's, and between the two there is none to go."""
    path, cost = world_q.route(realm, S("S-001"), S("S-013"))
    assert (path, cost) == world_q.route(realm, S("S-001"), S("S-012")) and path[-1] == S("S-012") and cost == 3.0
    assert world_q.road_days(realm, S("S-001"), S("S-013")) == world_q.road_days(realm, S("S-001"), S("S-012")) == 14
    assert world_q.road_days(realm, S("S-013"), S("S-001")) == world_q.road_days(realm, S("S-012"), S("S-001")) == 7        # the ground entered is what is priced, so the way back is shorter
    assert world_q.route(realm, S("S-013"), S("S-012")) == ((), 0.0) and world_q.road_days(realm, S("S-013"), S("S-012")) == 0


def _check_a_journey_inside_one_settlement_has_no_road_and_one_from_no_settlement_is_a_leg(realm):
    assert world_q.route(realm, S("S-001"), S("S-001")) == ((), 0.0)
    assert world_q.route(realm, "terr_T1", S("S-003")) == ((), 0.0)
    assert world_q.road_days(realm, S("S-001"), S("S-001")) == 0 and world_q.road_days(realm, "terr_T1", S("S-003")) == 7


def test_road_days_count_legs_between_settlements(realm):
    failures = []
    for check in (_check_an_adjacent_pair_is_one_leg_apart, _check_five_edges_are_four_legs, _check_a_places_roads_are_its_towns, _check_a_journey_inside_one_settlement_has_no_road_and_one_from_no_settlement_is_a_leg):
        try:
            check(realm)
        except (AssertionError, pytest.fail.Exception) as e:
            failures.append(f"{check.__name__}: {e}")
    assert not failures, "\n".join(failures)


def test_journey_into_t16_is_still_travel_blocked(realm):
    """Schoenland's root is a territory, a rung only an arriving army is placed at (`rosters.yaml: arrival_only_kinds`): `_eff_move` declines
    the journey, which the fold publishes as `travel.blocked`. A road there does not lift it."""
    mover = next(p for p in sorted(realm.persons) if world_q.home_of(realm).get(p) is not None)
    act = Act("a_t16", mover, "move", payload={"to": "terr_T16"})
    assert realm.rungs["terr_T16"].kind == "territory"
    assert _eff_move(realm, act) is NO_CHANGE


def _check_nested_mountain_pass_costs_two_not_999(realm, planted):
    """A settlement inside a `mountain_pass` polygon nested in a `mountain` reads the smaller polygon (`terrain_type_at`'s smallest-area
    match), so entering it costs the matrix's 2.0 and the journey is not blocked."""
    planted("S-003", (1400, 150))
    path, cost = world_q.route(realm, S("S-001"), S("S-003"))
    assert path == (S("S-001"), S("S-003")) and cost == 2.0


def _check_route_through_mountain_interior_is_none(realm, planted):
    """Inside the mountain and outside both passes the ground costs the matrix's `mountain` entry: the settlement may not be entered, so
    the route is `None` (and `road_days` with it)."""
    planted("S-003", (800, 150))
    assert world_q.route(realm, S("S-001"), S("S-003")) is None
    assert world_q.road_days(realm, S("S-001"), S("S-003")) is None


def test_a_mountain_blocks_the_road_except_through_its_pass(realm, planted):
    failures = []
    for check in (_check_nested_mountain_pass_costs_two_not_999, _check_route_through_mountain_interior_is_none):
        try:
            check(realm, planted)
        except (AssertionError, pytest.fail.Exception) as e:
            failures.append(f"{check.__name__}: {e}")
    assert not failures, "\n".join(failures)


def test_days_on_a_road_go_by_the_leg_and_by_who_travels():
    """M.B3 (v17 DAYS-DATA/2): a two-leg road takes 14 days on foot, 6 for a rider or letter and 20 for an army; the same place takes none, and a road
    no settlement may be entered on reads `None`."""
    from ..data.fixtures import DEFAULT_FIXTURES
    geo = geo_data.geography()
    before = copy.deepcopy(geo)
    days = lambda a, b, kind, on=geo: geo_data.days_between(a, b, kind, on, fixtures=DEFAULT_FIXTURES)
    assert [days("S-001", "S-006", k) for k in ("traveller", "rider", "army")] == [14, 6, 20]
    assert days("S-001", "S-001", "army") == 0
    shut = copy.deepcopy(geo)
    shut["terrain_cost_matrix"] = {t: shut["terrain_cost_matrix"]["mountain"] for t in shut["terrain_cost_matrix"]}
    assert days("S-001", "S-006", "rider", shut) is None
    assert geo == before, "a route wrote into the one shared map"

"""MAP-1 (workplan v17 part 4, E05a): three unpeopled ruins inside T15, reached from Oastad and Stillhelm alone.

An `unpeopled` row is built as a settlement rung with no quarter, building, garrison or person, and no Site but the ground SIT-1 gives it (`arms_at_build` still arms it, as every settlement). The control is S-034, a peopled settlement in the same build.
"""
from __future__ import annotations

from ..boot.realm import build_realm, settlement_rung_id
from ..data.matrix import WriteClass
from ..data.geography import geography, route_over, settlement_neighbours
from ..harness.scenarios import roads_end
from ..loop.driver import SeasonDriver, mint_token
from ..queries.world_q import ancestry, enclosing_territory, home_of, place_of
from ..state.carriers import Act

RUINS = ("S-101", "S-102", "S-103")
GROUND = dict(zip(RUINS, ("locked_ground", "snapped_ground", "oscillating_ground")))


def _within(w, sid):
    """The rungs, sites and residents at or under a settlement."""
    here = settlement_rung_id(sid)
    rungs = {r for r in w.rungs if here in (r, *ancestry(w, r))}
    return (rungs, [s for s in w.sites.values() if s.rung in rungs],
            [t.subject for t in w.tenures if t.kind in ("reside", "hold") and t.object in rungs])


def test_a_ruin_is_a_place_with_its_ground_and_nobody_in_it():
    w = build_realm(0)
    for sid in RUINS:
        rungs, sites, people = _within(w, sid)
        assert rungs == {settlement_rung_id(sid)} and not people, sid
        assert [s.kind for s in sites] == [GROUND[sid]], sid          # SIT-1 (b): its ground, and no other Site
        assert not {"grain", "salt"} & set(w.rungs[settlement_rung_id(sid)].stores or {}), sid      # no harvest; `arms_at_build` still arms every settlement rung
        assert enclosing_territory(w, settlement_rung_id(sid)) == "terr_T15", sid
    rungs, sites, people = _within(w, "S-034")                 # a peopled place keeps its buildings, sites and residents
    assert len(rungs) > 1 and {"dwelling", "garrison"} <= {s.kind for s in sites} and people


def test_the_locked_city_is_reached_from_oastad_and_the_ruins_from_the_two_gates_only():
    assert route_over("S-034", "S-101") is not None
    outside = {n for sid in RUINS for n in settlement_neighbours()[sid] if n not in RUINS}
    assert outside == {"S-012", "S-034"}
    assert all(geography()["settlements"][sid]["unpeopled"] for sid in RUINS)


def test_a_move_from_oastad_ends_in_the_locked_city():
    """A hand-built `move` folds. No offer proposes one yet: nothing anybody holds names a ruin."""
    w = build_realm(0)
    d = SeasonDriver(w)
    pid = min(p for p, home in home_of(w).items() if settlement_rung_id("S-034") in (home, *ancestry(w, home)))
    out = d.resolve(mint_token(w, WriteClass.ACTS), [Act(id="map1_go", actor=pid, verb="move", payload={"to": settlement_rung_id("S-101")})],
                    contest_max_depth=w.fixtures.get("contest_max_depth"))
    assert [e.kind for e in out] == ["travel.set_out"], [e.kind for e in out]
    assert [e.kind for e in roads_end(w, d)] == ["travel.moved"], "and he is there when the road is done (v17 M.D1)"
    assert settlement_rung_id("S-101") in (place_of(w, pid), *ancestry(w, place_of(w, pid)))

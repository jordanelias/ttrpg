"""ED-SE-0097, ED-SE-0098: a town is fed or it is not, and nobody need feed it. MATTER alone is run in every test here, so nobody acts."""
from __future__ import annotations

import pytest

from ..boot.realm import build_realm
from ..data.fixtures import DEFAULT_FIXTURES
from ..data.matrix import WriteClass
from ..harness import scarce as S
from ..harness.probes import about
from ..loop.driver import SeasonDriver, mint_token
from ..queries import world_q
from ..state.carriers import Event
from ..state.ids import ROOT
from .test_cp_t09_declare import FOE, OWN, _crown_war
from .test_in34_bodies_clock import SURE, _growing

FAILED = DEFAULT_FIXTURES.sweep("season_spell_draw", (100,))        # no harvest clears it: every territory's is a Failure


def _barrier(w, d) -> None:
    d.matter(mint_token(w, WriteClass.MATTER))
    w.tick += 1


def _starving(w) -> dict:
    draw = world_q.subsistence_draw(w)
    return {r: world_q.hunger_cause(w, r, draw) for r in sorted(w.rungs)
            if w.rungs[r].kind == world_q.HUNGER_KIND and world_q.hunger(w, r, draw)[0] == world_q.HUNGER_STARVING}


def _enough(w) -> bool:
    need = world_q.demanded(w, "r_valoria")
    return all(sum((r.stores or {}).get(kind, 0) for r in w.rungs.values()) >= units for kind, units in need.items())


def _grainless(w) -> list:
    """The peopled towns that hold no grain of their own, sorted: the towns of seams and quays."""
    return [r for r in sorted(w.rungs) if w.rungs[r].kind == world_q.HUNGER_KIND
            and world_q.demanded(w, r).get("grain") and not (w.rungs[r].stores or {}).get("grain")]


@pytest.mark.parametrize("seed", (0, 1, 2))
def test_with_nobody_acting_a_town_starves_only_when_the_realm_holds_too_little(seed):
    w = build_realm(seed)
    d = SeasonDriver(w)
    assert len(_grainless(w)) >= 10, "premise: towns that grow nothing they eat"
    plenty = 0
    for _ in range(8):
        _barrier(w, d)
        hungry = _starving(w)
        assert bool(hungry) == (not _enough(w)), (w.tick, hungry)
        plenty += not hungry
    assert plenty >= 4, "the realm was short from the start: the loop observed no plenty"


def test_a_realm_that_grows_too_little_goes_hungry_and_says_the_harvest_failed():
    w = build_realm(0, fixtures=FAILED)
    for r in w.rungs.values():
        r.stores = {k: n // 4 for k, n in (r.stores or {}).items()}
    _barrier(w, SeasonDriver(w))
    assert len(_starving(w)) >= 5 and set(_starving(w).values()) == {world_q.HARVEST_FAILED}
    began = [e for e in w.log if e.kind == "hunger.began"]
    assert began and all([(o.predicate, o.value) for o in e.observed] == [("hunger", world_q.HUNGER_STARVING), ("hunger_cause", world_q.HARVEST_FAILED)] for e in began)


def test_a_town_cut_off_by_war_goes_hungry_beside_full_farms_and_says_so():
    w = build_realm(0)
    d = SeasonDriver(w)
    town = _grainless(w)[0]
    ground = world_q.enclosing_territory(w, town)
    assert _starving(w) == {}, "the control: at peace the same town is fed"
    fighter = next(p for p in sorted(w.persons) if world_q.enclosing_territory(w, world_q.place_of(w, p)) == ground)
    w.log.append(Event("ev_field", "field.won", [about(w, fighter)], [ROOT], w.tick))
    hungry = _starving(w)
    assert hungry.get(town) == world_q.CUT_OFF
    assert all(world_q.enclosing_territory(w, r) == ground and why == world_q.CUT_OFF for r, why in hungry.items()), hungry
    body = {p: w.persons[p].body for p, home in world_q.home_of(w).items() if home == town and w.persons[p].is_cohort}
    _barrier(w, d)
    assert body and all(w.persons[p].body < was for p, was in body.items()), "a town cut off lost nothing by it"
    _barrier(w, d)
    assert town not in _starving(w), "the fighting is over and the roads are still shut"


def test_no_food_reaches_a_town_from_land_its_holder_is_at_war_with():
    w = build_realm(0)
    d = SeasonDriver(w)
    held = {f: {r for r in w.rungs if w.rungs[r].kind == world_q.HUNGER_KIND and world_q.holder_faction_of(w, r) == f} for f in (OWN, FOE, "fac_varfell")}

    def reached(by, of) -> set:
        reach = world_q._beyond_towns(w)
        return {r for t in held[by] for r in reach[t] or ()} & held[of]
    assert reached(OWN, FOE) and reached(FOE, OWN), "the control: at peace each land's surplus reaches the other's towns"
    _crown_war(w, d)
    assert world_q.at_war(w, OWN, FOE)
    assert not reached(OWN, FOE) and not reached(FOE, OWN)
    assert reached(OWN, "fac_varfell") and reached(FOE, "fac_varfell"), "a land at peace with both feeds both"


def test_a_crowd_past_its_food_goes_hungry_and_loses_people_until_it_is_fed():
    """What reaches the town is held at twenty people's food a season. Forty go short; their bodies fail, then a quarter of them go each season, and it stops once the town is fed."""
    w = _growing(0.0, 40, 99, famine_loss=DEFAULT_FIXTURES.get("famine_loss"))
    d, crowd = SeasonDriver(w), w.persons[S.POPULACE]
    each = {k: n // crowd.weight for k, n in world_q.demanded(w, S.HUNGRY).items()}

    def season():
        for r in w.rungs.values():
            r.stores = {}
        w.rungs[S.HUNGRY].stores = {k: 20 * n for k, n in each.items()}
        band = world_q.hunger(w, S.HUNGRY)[0]
        _barrier(w, d)
        return band, crowd.weight
    seen = [season() for _ in range(30)]
    assert S.POPULACE in w.persons, "the crowd died whole"
    heads = [n for _band, n in seen]
    assert seen[0][0] == world_q.HUNGER_STARVING and heads == sorted(heads, reverse=True) and len(set(heads)) >= 3, seen
    assert 10 <= heads[-1] <= 20 and [band for band, _n in seen[-3:]] == [world_q.HUNGER_FED] * 3, seen


def test_a_fed_crowd_that_grows_can_outgrow_its_food():
    w = _growing(SURE, 10, 99)
    crowd = w.persons[S.POPULACE]
    for r in w.rungs.values():
        r.stores = {}
    w.rungs[S.HUNGRY].stores = {k: 3 * n for k, n in world_q.demanded(w, S.HUNGRY).items()}
    assert world_q.hunger(w, S.HUNGRY)[0] == world_q.HUNGER_FED
    _barrier(w, SeasonDriver(w))
    assert crowd.weight == 20
    _barrier(w, SeasonDriver(w))
    assert world_q.hunger(w, S.HUNGRY)[0] == world_q.HUNGER_STARVING

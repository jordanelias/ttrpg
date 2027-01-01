"""ED-SE-0097, ED-SE-0098: a town is fed or it is not, and nobody need feed it. MATTER alone is run in every test here, so nobody acts."""
from __future__ import annotations

import pytest

from ..boot.realm import build_realm
from ..data.fixtures import DEFAULT_FIXTURES
from ..data.matrix import WriteClass
from ..harness import scarce as S
from ..loop.driver import SeasonDriver, mint_token
from ..queries import world_q
from .test_b23_08_09_18_won_fold import FIELD, MARCHER, MARCHER_SEAT
from .test_cp_t09_declare import FOE, OWN, _crown_war
from .test_in34_bodies_clock import SURE, _growing
from .test_march import _contested, _fold_one, _march_act, _patch_lost, _patch_won, build_realm as march_realm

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
    # v19 PROVINCES: five of twenty towns, where it was eleven of thirty-seven entries: a place on a town's land is no larder of its own, and these are the towns of the five territories the map gives no field or harbour.
    assert len(_grainless(w)) >= 5, "premise: towns that grow nothing they eat"
    plenty = 0
    for _ in range(8):
        _barrier(w, d)
        hungry = _starving(w)
        assert bool(hungry) == (not _enough(w)), (w.tick, hungry)
        plenty += not hungry
    assert plenty >= 4, "the realm was short from the start: the loop observed no plenty"


@pytest.mark.parametrize("twentieths, why, fixtures", ((6, world_q.HARVEST_FAILED, FAILED), (1, world_q.TOO_MANY_MOUTHS, DEFAULT_FIXTURES.sweep("season_spell_draw", (-100,)))))
def test_a_realm_that_grows_too_little_goes_hungry_and_says_why(twentieths, why, fixtures):
    """The last harvest failed and six twentieths of the opening stock is put by: what it lost would have fed everyone. It did not fail and one twentieth is put by: the mouths are too many."""
    w = build_realm(0, fixtures=fixtures)
    w.tick = 3          # the season after a harvest (v19 FIELDS: the year's grain comes in at autumn)
    for r in w.rungs.values():
        r.stores = {k: n * twentieths // 20 for k, n in (r.stores or {}).items()}       # the realm opens holding a year's, so a fifth of a season's share of it
    _barrier(w, SeasonDriver(w))
    assert len(_starving(w)) >= 5 and set(_starving(w).values()) == {why}
    began = [e for e in w.log if e.kind == "hunger.began"]
    assert began and all([(o.predicate, o.value) for o in e.observed] == [("hunger", world_q.HUNGER_STARVING), (world_q.HUNGER_CAUSE, why)] for e in began)


def test_a_town_attacked_is_cut_off_beside_full_farms_and_says_so(monkeypatch):
    """A real march on a Church town, lost by the Crown force that marched: the town attacked is shut to food, and the land the marchers set out from is not."""
    _patch_lost(monkeypatch)
    w = _contested(march_realm(0))
    d, home = SeasonDriver(w), "set_s_014"
    ground = world_q.enclosing_territory(w, FIELD)
    assert world_q._beyond_towns(w)[FIELD] and FIELD not in _starving(w), "the control: before the attack food reaches the same town"
    for e in _fold_one(w, _march_act(MARCHER, FIELD, MARCHER_SEAT)):
        w.log.append(e)
    assert "field.lost" in {e.kind for e in w.log}
    assert world_q._beyond_towns(w)[FIELD] is None and world_q._beyond_towns(w)[home]
    assert (world_q.CUT_FIELD, ground, None) in world_q.cut_off_by(w, FIELD), "the field that shut the town is not named"
    for kind in world_q.demanded(w, FIELD):
        w.rungs[FIELD].stores[kind] = 0
    assert _starving(w).get(FIELD) == world_q.CUT_OFF
    assert all(world_q.enclosing_territory(w, r) == ground for r in _starving(w))
    body = {p: w.persons[p].body for p, at in world_q.home_of(w).items() if at == FIELD and w.persons[p].is_cohort}
    monkeypatch.setattr(world_q, "SITE_YIELD", {})                              # its own harvest would end the hunger before it was recorded
    _barrier(w, d)
    assert body and all(w.persons[p].body < was for p, was in body.items()), "a town cut off lost nothing by it"
    assert all(o.subject == FIELD for e in w.log for o in e.observed if str(o.predicate).startswith("shortfall:") and e.kind == "body.changed"), "short at a store that is full"
    assert world_q._recorded_cause(w, FIELD) == world_q.CUT_OFF, "the record of the town's hunger does not say why"
    assert world_q._beyond_towns(w)[FIELD], "the beaten host went home and the roads are still shut"
    assert not world_q.cut_off_by(w, FIELD)


def test_no_food_reaches_a_town_from_land_its_holder_is_at_war_with():
    w = build_realm(0)
    d = SeasonDriver(w)
    held = {f: {r for r in w.rungs if w.rungs[r].kind == world_q.HUNGER_KIND and world_q.holder_faction_of(w, r) == f} for f in (OWN, FOE, "fac_varfell")}

    def reached(by, of) -> set:
        reach = world_q._beyond_towns(w)
        return {r for t in held[by] for r in reach[t] or ()} & held[of]
    assert any("r_valoria" in world_q._beyond_towns(w)[t] for t in held[FOE])
    assert reached(OWN, FOE) and reached(FOE, OWN), "the control: at peace each land's surplus reaches the other's towns"
    assert not [t for t in held[OWN] | held[FOE] if world_q.cut_off_by(w, t)]
    _crown_war(w, d)
    assert world_q.at_war(w, OWN, FOE)
    assert not reached(OWN, FOE) and not reached(FOE, OWN)
    assert not any("r_valoria" in (world_q._beyond_towns(w)[t] or ()) for t in held[FOE]), "a town fed from its enemy's treasury"
    assert reached(OWN, "fac_varfell") and reached(FOE, "fac_varfell"), "a land at peace with both feeds both"
    cuts = {c for t in held[FOE] for c in world_q.cut_off_by(w, t)}
    assert (world_q.CUT_ENEMY, "r_valoria", OWN) in cuts and {(c.how, c.who) for c in cuts} == {(world_q.CUT_ENEMY, OWN)}, cuts


def test_a_declaration_shuts_no_town_and_an_army_that_marches_in_does(monkeypatch):
    w = build_realm(0)
    _crown_war(w, SeasonDriver(w))
    assert None not in world_q._beyond_towns(w).values(), "a town was cut off by a declaration alone"
    _patch_won(monkeypatch)
    w = _contested(march_realm(0))
    for e in _fold_one(w, _march_act(MARCHER, FIELD, MARCHER_SEAT)):
        w.log.append(e)
    w.tick += 5                                                                  # long after the field: the army still holds the town
    assert world_q._beyond_towns(w)[FIELD] is None and world_q.cut_off_by(w, FIELD) == ((world_q.CUT_OCCUPIER, FIELD, OWN),)


def test_a_crowd_past_its_food_goes_hungry_and_loses_people_until_it_is_fed():
    """What reaches the town is held at twenty people's food a season. Forty, already weakened, go short; their bodies fail, then a quarter of them go each season, and it stops once the town is fed."""
    w = _growing(0.0, 40, 99, famine_loss=DEFAULT_FIXTURES.get("famine_loss"))
    d, crowd = SeasonDriver(w), w.persons[S.POPULACE]
    each = {k: n // crowd.weight for k, n in world_q.demanded(w, S.HUNGRY).items()}
    crowd.body = 400      # already weakened: a want of bread alone (ED-SE-0122) takes longer to bring a sound crowd so low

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


def test_a_crowd_of_two_is_never_left_as_one_person_nobody_feeds():
    w = _growing(0.0, 2, 99, stores={}, famine_loss=DEFAULT_FIXTURES.get("famine_loss"), hunger_severity_draw=False)
    d, seen = SeasonDriver(w), []
    while S.POPULACE in w.persons and len(seen) < 12:
        for r in w.rungs.values():
            r.stores = {}
        _barrier(w, d)
        seen.append(w.persons[S.POPULACE].weight if S.POPULACE in w.persons else 0)
    assert len(seen) >= 3 and seen[-1] == 0 and set(seen[:-1]) == {2}, seen


def test_a_fed_crowd_that_grows_can_outgrow_its_food():
    w = _growing(SURE, 10, 99)
    crowd = w.persons[S.POPULACE]
    for r in w.rungs.values():
        r.stores = {}
    w.tick = 2          # a town grows only in the harvest season, and only on a year's food (v19 FIELDS)
    w.rungs[S.HUNGRY].stores = {k: 5 * n for k, n in world_q.demanded(w, S.HUNGRY).items()}
    assert world_q.hunger(w, S.HUNGRY)[0] == world_q.HUNGER_FED
    d = SeasonDriver(w)
    _barrier(w, d)
    assert crowd.weight == 20
    for _ in range(3):
        _barrier(w, d)
    assert world_q.hunger(w, S.HUNGRY)[0] == world_q.HUNGER_STARVING

"""v17 DRW-2 (K11 and the card effects): `data/tensions.py::PLACE_EFFECTS`, `loop/matter.py::CARD_EFFECTS`, `world_q.season_spell`'s drought and the
grievance drawn at the world's making. The decks here are PLANTED on the real realm. THE FALSIFIERS:
  * an effect off the list, or on a kind of place it cannot fall on, loads;
  * a card's effect does not change its place, or changes another;
  * a drought changes another territory's year, or lasts into the next;
  * a territory card's news stops short of the people in its settlements;
  * a world with a grievance card gives the claim to nobody, or MATTER draws one.
"""
from __future__ import annotations

import pytest

from ..boot.realm import build_realm
from ..data import tensions
from ..gaps import Forbidden, Unspecified
from ..loop import matter
from ..loop.driver import SeasonDriver, mint_token
from ..queries import world_q
from ..data.matrix import Step
from ..state.ids import ROOT
from ..state.world import WriteClass
from .test_drw1_draw import _card, _deck, _draws, _matter
from .test_drw3_arrival import _move
from .test_tensions import _goal


def _with(cid, effects, **kw) -> dict:
    return {**_card(cid, **kw), "effects": effects}


def _falls(w, row) -> str:
    """Draw the one planted card once, at the world's own tick; the place it fell on."""
    d = SeasonDriver(w)
    with tensions.deck_replaced(_deck(row)):
        d.matter(mint_token(w, WriteClass.MATTER))
    (_, place, _), = _draws(w)
    return place


def test_an_effect_off_the_list_or_on_the_wrong_place_or_with_a_wrong_value_is_refused():
    with pytest.raises(Unspecified, match=r"not rostered"):
        _deck(_with("c_a", [{"kind": "curse"}]))
    with pytest.raises(Forbidden, match=r"on a card that falls on 'territory'"):
        _deck(_with("c_b", [{"kind": "garrison_loss", "per_mille": 100}]))
    with pytest.raises(Unspecified, match=r"per_mille"):
        _deck(_with("c_c", [{"kind": "garrison_loss", "per_mille": 0}], kind="garrison", scale="settlement"))
    with pytest.raises(Unspecified, match=r"a drought is the poorest year"):
        _deck(_with("c_d", [{"kind": "set_spell", "spell": 0}]))
    with pytest.raises(Unspecified, match=r"`harbour`"):
        _deck(_with("c_e", [{"kind": "site_share", "site": "dwelling", "per_mille": 200}], kind="harbour_town", scale="settlement"))
    with pytest.raises(Forbidden, match=r"a poor year is felt"):
        _deck(_with("c_quiet", [{"kind": "set_spell", "spell": 1}], learns="addressee"))
    with pytest.raises(Unspecified, match=r"`harbour`"):
        _deck(_with("c_f", [{"kind": "site_share", "site": "body", "per_mille": 200}], kind="harbour_town", scale="settlement"))
    with pytest.raises(Forbidden, match=r"goal id"):
        _deck({"id": "c_1", "family": "grievance", "text": "t", "source": "s", "effects": [{"kind": "goal", "goal": _goal("goal_twice")}]},
              {"id": "c_2", "family": "grievance", "text": "t", "source": "s", "effects": [{"kind": "goal", "goal": _goal("goal_twice")}]})
    with pytest.raises(Forbidden, match=r"grievance card"):
        _deck({"id": "c_g", "family": "grievance", "text": "t", "source": "s", "effects": [{"kind": "yield_scale", "territory": "T1", "scale": 0.5}]})


def test_rot_takes_a_share_of_the_grain_and_a_storm_a_share_of_the_harbour():
    w = build_realm(0, tensions=False)
    place = next(r for r in matter.PLACE_FINDERS["settlement"](w) if world_q.demanded(w, r).get("grain"))
    for r in matter.PLACE_FINDERS["settlement"](w):
        w.rungs[r].stores = {**(w.rungs[r].stores or {}), "grain": 0}
    w.rungs[place].stores["grain"] = full = 100 * world_q.demanded(w, place)["grain"]
    card = _with("c_rot", [{"kind": "store_share", "store": "grain", "per_mille": 200}], kind="settlement",
                 condition="stores_above_two_seasons", scale="settlement")
    assert _falls(w, card) == place
    taken = [e for e in w.log if e.kind == "stores.changed" and e.changes[0].subject == place]
    assert taken, "the loss is on the record"
    assert w.rungs[place].stores["grain"] <= full - full // 5

    w = build_realm(0, tensions=False)
    before = {s.id: s.condition for s in w.sites.values() if s.kind == "harbour"}
    place = _falls(w, _with("c_quay", [{"kind": "site_share", "site": "harbour", "per_mille": 200}], kind="harbour_town", scale="settlement"))
    hit = matter._sites_of(w, place, "harbour")[0]
    assert hit.condition == before[hit.id] * 4 // 5, (before[hit.id], hit.condition)
    assert [c for c in w.log if c.kind == "condition.worn" and c.changes[0].subject == hit.id]


def test_fever_lowers_the_household_and_flux_thins_the_garrison():
    w = build_realm(0, tensions=False)
    homes = world_q.residence_of(w)
    hearth = next(r for r in sorted(set(homes.values())) if w.rungs[r].kind == "hearth")
    sick = [p for p, h in homes.items() if h == hearth]
    was = {p: w.persons[p].body for p in sick}
    w.fixtures = w.fixtures.sweep("illness_rate", 0.0).sweep("age_step", 0.0)       # nothing else touches a body
    SeasonDriver(w)
    token = mint_token(w, WriteClass.MATTER)
    w.step = Step.MATTER
    matter.CARD_EFFECTS["body_step"](w, token, hearth, {}, ROOT)
    assert all(w.persons[p].body == max(1, was[p] - w.fixtures.get("spell_step")) for p in sick) and sick
    # an empty house: its one tenant has gone to another town and still lives here, so no fever is offered it and none finds him there
    for r in w.rungs.values():
        r.stores = {}                                                                # every peopled town is short, so a lived-in house is hungry
    tenant, house = next((p, h) for p, h in sorted(homes.items()) if list(homes.values()).count(h) == 1 and matter._hungry_and_lived_in(w, h, {}))
    _move(w, tenant, next(r for r in matter.PLACE_FINDERS["settlement"](w) if r not in world_q.ancestry(w, house)))
    assert world_q.residence_of(w)[tenant] == house and not matter._hungry_and_lived_in(w, house, {})
    was = w.persons[tenant].body
    matter.CARD_EFFECTS["body_step"](w, token, house, {}, ROOT)
    assert w.persons[tenant].body == was

    w = build_realm(0, tensions=False)
    posts = {r: matter._guard_cohorts(w, r) for r in matter.PLACE_FINDERS["garrison"](w)}
    for p in (p for men in posts.values() for p in men):
        w.persons[p].weight = 8                                  # heads enough to lose some and stay a garrison
    before = {p: (w.persons[p].weight, w.persons[p].body) for men in posts.values() for p in men}
    w.fixtures = w.fixtures.sweep("illness_rate", 0.0).sweep("age_step", 0.0)
    place = _falls(w, _with("c_flux", [{"kind": "body_step"}, {"kind": "garrison_loss", "per_mille": 250}], family="sickness",
                            kind="garrison", scale="settlement"))
    men = posts[place]
    assert men
    assert all(w.persons[p].weight == 6 for p in men) and all(w.persons[p].body < before[p][1] for p in men)
    assert all(w.persons[p].weight == before[p][0] for r, rest in posts.items() if r != place for p in rest), "no other post"
    fell = [e for e in w.log if e.kind == "card.drawn"]
    first = {}                                                # each man's first body write; a later mend chains to it
    for e in w.log:
        if e.kind == "body.changed" and e.changes[0].subject in men:
            first.setdefault(e.changes[0].subject, e)
    assert set(first) == set(men) and all(fell[0].id in e.causes for e in first.values()), "the sickness cites its card"
    loses = _card("c_h", family="sickness", kind="garrison", scale="settlement")
    loses["effects"] = [{"kind": "garrison_loss", "per_mille": 250}]
    card, = _deck(loses)
    for m in (m for r in posts for m in matter._guard_cohorts(w, r)):
        w.persons[m].weight = 2
    assert matter._places_for(w, card, {}) == [], "no heads to lose, no such card"
    w.persons[men[0]].weight = 2
    matter.CARD_EFFECTS["garrison_loss"](w, mint_token(w, WriteClass.MATTER), place, {"per_mille": 250}, ROOT)
    assert w.persons[men[0]].weight == 2, "never below a cohort of two"


def test_a_drought_is_the_territorys_poorest_year_from_its_day_to_the_next_harvest():
    card = _with("c_drought", [{"kind": "set_spell", "spell": 1}], kind="farming_territory", condition="not_poor_year")
    for seed in range(8):                                   # a seed whose first year has a farming territory not already poor
        w = build_realm(seed, tensions=False)
        with tensions.deck_replaced(_deck(card)):
            if matter._places_for(w, tensions.deck()[0], {}):
                break
    territories = matter.PLACE_FINDERS["territory"](w)
    w.tick = 3                                              # the card falls in winter, after the harvest (v19 FIELDS)
    was = {(t, tick): world_q.season_spell(w, t, tick) for t in territories for tick in range(0, 12)}
    place = _falls(w, card)
    top = max(w.fixtures.get("season_spell_draw"))
    assert all(world_q.season_spell(w, place, tick) == top for tick in range(3, 7)), "from its day to the next harvest"
    assert all(world_q.season_spell(w, place, tick) == was[(place, tick)] for tick in range(0, 3)), "not before its day"
    assert all(world_q.season_spell(w, place, tick) == was[(place, tick)] for tick in range(7, 12)), "the year after that harvest is its own"
    assert all(world_q.season_spell(w, t, tick) == was[(t, tick)] for t in territories if t != place for tick in range(0, 12))


def test_a_territory_cards_news_reaches_the_people_in_its_settlements():
    w = build_realm(1, tensions=False)          # a seed whose card falls on peopled land (a ruins' land hears nothing)
    d = SeasonDriver(w)
    with tensions.deck_replaced(_deck(_card("c_wide"))):
        d.season(lambda *a, **k: [], question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    (_, place, _), = _draws(w)
    homes = world_q.home_of(w)
    under = [p for p in w.persons.values() if homes.get(p.id) not in (None, place) and place in world_q.ancestry(w, homes[p.id])]
    assert under, "people live in the territory's settlements"
    assert all(any(c.predicate == "card:c_wide" and c.subject == place for c in p.ledger) for p in under)


def test_the_old_wrong_is_drawn_at_the_worlds_making_and_never_after():
    w0 = build_realm(0, tensions=True)
    case, holder = "NPC-083", "p_npc_083"
    assert holder in w0.persons
    row = {"id": "c_wrong", "family": "grievance", "text": "t", "source": "s",
           "effects": [{"kind": "seed_fact", "holders": [case], "subject": "r_valoria", "predicate": "wronged", "value": "a forged charter"},
                       {"kind": "goal", "goal": _goal("goal_wrong")}]}
    with tensions.deck_replaced(_deck(row)):
        w = build_realm(0, tensions=True)
        assert "goal_wrong" in {g.id for g in w.fixtures.get("tension_goals")}, "its aim rides with the tension's"
        assert [c.value for c in w.persons[holder].ledger if c.predicate == "wronged"] == ["a forged charter"]
        assert not any(c.predicate == "wronged" for p in build_realm(0, tensions=False).persons.values() for c in p.ledger)
        _matter(w, SeasonDriver(w), 2)
        assert not _draws(w), "no card of this family is drawn in play"


def test_a_harvest_a_drought_made_poorer_names_the_card_among_its_causes():
    """FALSIFIERS: the drought is in the log and no `yield.taken` of the struck territory cites it; or one outside it does; or the grain that season is what
    it is in the same world without the card. THE SCENE IS SET HERE: the drought is planted on Feldmark province's harvest (no other territory keeps a field, in either world, so a
    card can name no other), where at seed 3 one harder step turns the harvest season's draw."""
    w, without = build_realm(3), build_realm(3)
    w.tick = without.tick = 2          # the harvest season, when a year's grain comes in (v19 FIELDS)
    for v in (w, without):
        for s in [s for s in v.sites.values() if s.kind == "field" and world_q.enclosing_territory(v, s.rung) != "terr_T6"]:
            del v.sites[s.id]
    place = _falls(w, _with("c_dry", [{"kind": "set_spell", "spell": 1}], kind="farming_territory", condition="not_poor_year"))
    assert place == "prov_P3"                               # Feldmark's province: Stillhelm's land (T6) keeps the only fields
    card = next(e.id for e in w.log if e.kind == "card.spell")
    by_id = {e.id: e for e in w.log}
    struck = spared = 0
    for rid, rung in w.rungs.items():
        last = w.last_emission_of("yield.taken", rid)
        if last is None:
            continue
        if world_q.enclosing_province(w, rid) == place and world_q.GROWN_KINDS & dict(getattr(rung, "yield")).keys():
            assert card in by_id[last].causes, rid
            struck += 1
        else:
            assert card not in by_id[last].causes, rid
            spared += 1
    assert struck and spared
    with tensions.deck_replaced(()):
        SeasonDriver(without).matter(mint_token(without, WriteClass.MATTER))
    grain = [{r: dict(getattr(x, "yield") or {}).get("grain", 0) for r, x in v.rungs.items()} for v in (w, without)]
    moved = {r for r in grain[0] if grain[0][r] != grain[1][r]}
    assert moved and all(grain[0][r] < grain[1][r] and world_q.enclosing_province(w, r) == place for r in moved)

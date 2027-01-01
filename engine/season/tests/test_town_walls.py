"""Workplan v19 TOWN WALLS (decision A1): every held town is defended by its own people, a person of name is one fighter, and a march needs men.

Lane: the mass-battle suite (`references/season_test_suites.yaml`).
"""
from __future__ import annotations

from engine.season.boot.realm import build_realm
from engine.season.data.geography import geography
from engine.season.data.rosters import settlement_rung_id
from engine.season.loop.sides import sides_of
from engine.season.queries import world_q
from engine.season.seam.wrappers import mass_battle
from engine.season.state.carriers import Act

from .test_march import _fold_one, _march_act

NOBLE, NOBLE_SEAT = "p_npc_089", "off_katepano"        # an Altonian noble, no soldiers
CROWN, KING, KING_SEAT = "fac_valorsmark", "p_npc_020", "off_king"
TOWN = "set_s_016"                                     # Hafenmark-held, nobody of Hafenmark at home


def _host(w, actor, seat, town=TOWN):
    return sides_of(w, Act(id="x", actor=actor, verb="march", payload={"subject": town}, via=seat), town, "a field")


def _with_the_noble_at_home_in(town):
    """The realm with the noble living in `town`. ED-IN-0609: from beyond the border a march goes first to a pass, so a test of a march on `TOWN` stands him inside it."""
    w = build_realm(0)
    for t in w.persons[NOBLE].tenures:
        if t.live and t.kind in ("contain", "reside"):
            t.object = town
    w.discard_caches()
    return w


def test_every_held_town_is_defended():
    """game-state. A town nobody of name is home in is defended by the people who live in it. Control: with its people gone it is not.
    v19 PROVINCES: the map's thirty-six held entries were each a settlement; seventeen are now places on a town's land, and each one's own people are among its town's defenders."""
    w = build_realm(0)
    held = [r.id for r in w.rungs.values() if r.kind == "settlement" and world_q.holder_faction_of(w, r.id)]
    entries = [r for r in map(settlement_rung_id, geography()["settlements"]) if world_q.holder_faction_of(w, r)]
    towns = {world_q.settlement_at(w, r) for r in entries}
    assert len(entries) == 36 and len(towns) == 19 and towns == set(held)
    assert len(held) == 19 and [t for t in held if not world_q.defenders(w, t, world_q.holder_faction_of(w, t))] == []
    lives = world_q.residence_of(w)
    for r in entries:
        town = world_q.settlement_at(w, r)
        folk = {p for p, home in lives.items() if w.persons[p].is_cohort and r in world_q.ancestry(w, home)}
        assert folk and folk <= set(world_q.defenders(w, town, world_q.holder_faction_of(w, town))), r
    assert world_q.mustered(w, TOWN, "fac_hafenmark") == []
    for p in world_q.townsfolk(w, TOWN):
        w.persons[p].weight = 1                        # no longer a cohort
    assert world_q.defenders(w, TOWN, "fac_hafenmark") == []


def test_nobody_without_men_marches():
    """game-state (WAR/4). A noble with no guard and no army is offered no march and, made to march, musters nobody: the march is refused. Control: the King, with his army, musters."""
    w = _with_the_noble_at_home_in("set_s_001")
    assert not any(world_q.has_soldiers(w, "fac_altonia", [p]) for p in world_q.members(w, "fac_altonia"))
    assert _host(w, NOBLE, NOBLE_SEAT)[0] == [] and world_q.fields_in_reach(w, w.persons[NOBLE]) == ()
    assert [e.kind for e in _fold_one(w, _march_act(NOBLE, TOWN, NOBLE_SEAT))] == ["march.declared", "march.refused"]
    assert KING in _host(w, KING, KING_SEAT)[0]


def test_a_person_of_name_adds_no_troops_where_there_are_soldiers():
    """game-state. In a field between soldiers only cohorts and armies are counted; a member of a house standing among them is commander or officer, not a thousand men."""
    w = build_realm(0)
    w.fixtures = w.fixtures.sweep("entry_draw", "off")
    claimants, subject, rung = _host(w, KING, KING_SEAT, "set_s_018")
    other = world_q.defenders(w, rung, subject)
    named = [p for p in other if not w.persons[p].is_cohort]
    assert named, "the premise: a person of name is home"
    inp = mass_battle.field_input(w, claimants, other, rung, factions=(CROWN, subject))
    assert not set(inp.members[0] + inp.members[1]) & set(named) and inp.members[1], inp.members


def test_the_townspeoples_dead_are_written():
    """game-state (ED-MB-0171). A field fought at a town cuts the bodies of the people who defended it."""
    w = build_realm(0)
    w.fixtures = w.fixtures.sweep("entry_draw", "off")
    folk = world_q.townsfolk(w, TOWN)
    before = [w.persons[p].body for p in folk]
    kinds = [e.kind for e in _fold_one(w, _march_act(KING, TOWN, KING_SEAT))]
    assert {"field.won", "field.lost", "field.drawn"} & set(kinds), kinds
    assert [w.persons[p].body for p in folk if p in w.persons] < before


def test_a_refused_march_uses_up_nothing():
    """game-state (WAR-011). The one march a season into a province: a march refused as it is given does not take it. Control: a march that sets out does."""
    w = _with_the_noble_at_home_in("set_s_001")
    _logged(w, _march_act(NOBLE, TOWN, NOBLE_SEAT, act_id="m_refused"))
    assert world_q.marches_into(w, TOWN, KING)[0] == 1, "the refused march was counted"
    _logged(w, _march_act(KING, TOWN, KING_SEAT, act_id="m_king"))
    assert world_q.marches_into(w, TOWN, KING)[0] == 2


def test_a_march_on_the_land_is_a_march_on_its_towns():
    """game-state. A territory's towns are held through it, so a march onto the territory meets their people."""
    w = build_realm(0)
    terr = world_q.governing_hold(w, TOWN).object
    assert terr != TOWN and set(world_q.townsfolk(w, TOWN)) <= set(world_q.defenders(w, terr, "fac_hafenmark"))


def test_the_entry_is_judged_before_anyone_fights():
    """game-state (A-68). Not at war, the same march is let in unfought when the entry draw reads a visit, and fought when it reads aggression. Both happen across act ids."""
    seen = set()
    for i in range(12):
        w = build_realm(0)
        kinds = {e.kind for e in _fold_one(w, _march_act(KING, TOWN, KING_SEAT, act_id=f"m{i}"))}
        seen.add("unfought" if "field.unopposed" in kinds else "fought")
        if len(seen) == 2:
            return
    raise AssertionError(f"every act id read the same: {seen}")


def _logged(w, act):
    """ONE march through the real driver, its Events in the log as the day's end puts them there."""
    if act.id not in w.acts.ids():
        w.acts.append(act)
    w.log.extend(_fold_one(w, act))

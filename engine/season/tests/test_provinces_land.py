"""Workplan v19 PROVINCES part 3 (ED-SE-0112, ED-SE-0118): a town and its land are one hold and one march target; a province is whole only while one faction holds all its
towns; a town is cut off only by what stands against it."""
from __future__ import annotations

from collections import Counter

from engine.season import epistemic
from engine.season.boot.realm import build_realm
from engine.season.data.geography import area_of
from engine.season.data.matrix import Step, WriteClass
from engine.season.loop import matter
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.seam.wrappers import mass_battle
from engine.season.seam.contest import Resolution
from engine.season.queries import world_q
from engine.season.state import gate
from engine.season.state.carriers import Act, Tenure

from .test_in12_raze import ACTOR, SEAT, TOWN, _occupy

VALORSMARK, HAFENMARK = "fac_valorsmark", "fac_hafenmark"
P_VALORSPLATZ = "prov_P1"          # Valorsplatz (T1), Königsbrück (T18), Ehrenfeld (T14)


def _hold(w, land):
    return next(t for t in w.tenures if t.kind == "hold" and t.live and t.object == land)


def test_one_town_taken_breaks_its_province_and_given_back_makes_it_whole():
    """game-state."""
    w = build_realm(0)

    def count() -> int:
        return sum(len(places) for f, places in world_q.endings_near(w)[0].places if f == "Valorsmark")
    held = _hold(w, "terr_T18")
    mine, before = held.subject, count()
    assert P_VALORSPLATZ in world_q.provinces_of(w, "r_valoria")[VALORSMARK]
    held.subject = _hold(w, "terr_T8").subject
    assert P_VALORSPLATZ not in world_q.provinces_of(w, "r_valoria")[VALORSMARK]
    assert [world_q.holder_faction_of(w, t) for t in ("set_s_001", "set_s_014")] == [VALORSMARK] * 2, "the other towns went with it"
    assert count() == before - 1
    held.subject = mine
    assert P_VALORSPLATZ in world_q.provinces_of(w, "r_valoria")[VALORSMARK] and count() == before


def test_a_duke_dismisses_a_lord_over_a_province_nobody_sits_in():
    """game-state."""
    w = build_realm(0)
    duke, lord = w.offices["off_duke_valorsmark"], w.offices["off_lord_terr_T2"]
    assert world_q.parent_of(w, lord.rung).startswith("prov_")
    assert gate.seat_on_parent_of(w, duke, lord.rung)
    w.offices["off_count"] = type(lord)("off_count", "Count", "prov_P2", (), faction=lord.faction)
    w.add_tenure(Tenure("t_count", "p_npc_009", "off_count", "hold", 0))
    w.discard_caches()
    assert not gate.seat_on_parent_of(w, duke, lord.rung), "a sitting Count was stepped over"


def test_a_split_town_keeps_its_old_areas_values_and_a_land_under_no_province_is_its_own():
    """game-state."""
    w = build_realm(0)
    assert area_of("terr_T18") == "T1" and area_of("prov_P1") is None
    assert world_q.area_rung(w, "set_s_003") == "terr_T1"
    assert mass_battle._territory_of(w, "set_s_003") == "T1", "a split town is fought on its old area's ground"
    assert world_q.enclosing_territory(w, "set_s_003") == "terr_T18" and world_q.enclosing_province(w, "set_s_003") == P_VALORSPLATZ
    assert world_q.town_reading(w, "set_s_003")["wood"] == world_q.town_reading(w, "set_s_001")["wood"]
    assert world_q.enclosing_province(w, "set_s_036") == "terr_T9"
    found = matter.PLACE_FINDERS["territory"](w)
    assert P_VALORSPLATZ in found and "terr_T9" in found and "terr_T18" not in found
    assert epistemic._within(w, "province", P_VALORSPLATZ, "set_s_003")
    assert epistemic._within(w, "province", "terr_T9", "set_s_036") and not epistemic._within(w, "province", "terr_T9", "set_s_001")


def test_a_town_is_marched_on_and_taken_with_its_land_on_one_hold():
    """game-state."""
    w = _occupy(build_realm(0))
    land = world_q.enclosing_territory(w, TOWN)
    assert world_q.is_field_kind(w, TOWN) and not world_q.is_field_kind(w, land) and world_q.march_place(w, land) == TOWN
    w.step, w.frozen = Step.RESOLVE, False          # a PLANTED band: the row is drawn, and this asks where the hold is written
    took = SeasonDriver(w)._fold(w, mint_token(w, WriteClass.ACTS), Act(id="take", actor=ACTOR, verb="seize_place", payload={"subject": TOWN}, via=SEAT), Resolution("Success", {}))
    w.log.extend(took)
    assert _hold(w, land).subject == ACTOR
    assert world_q.keeps_store(w, ACTOR, None, TOWN), "the taker cannot give out of the town he took"
    assert (TOWN, ACTOR) in [n for e in took for n in epistemic.hold_holder_news(w, e)], "who saw it taken still names the old lord of the town"
    assert not [t for t in w.tenures if t.kind == "hold" and t.live and t.object == TOWN]


def test_only_a_host_as_large_as_a_unit_shuts_a_town(monkeypatch):
    """game-state. ED-SE-0118 (b): the army that marched in shuts the town's food; under a unit's strength it shuts nothing."""
    w = _occupy(build_realm(0))
    w.tick += 3
    assert world_q._beyond_towns(w)[TOWN] is None
    monkeypatch.setattr(world_q, "host_men", lambda *_a: 79)
    assert world_q._beyond_towns(w)[TOWN] is not None


def test_a_split_towns_seat_levies_no_further_than_its_own_land():
    """game-state."""
    w = build_realm(0)
    assert gate._same_area(w, "terr_T1", "set_s_003") and not gate._same_area(w, "terr_T18", "set_s_001")


def test_a_host_there_by_leave_keeps_no_field_open(monkeypatch):
    """game-state. ED-SE-0118 (c): an ENEMY host keeps last season's field open. (A guest marched in still shuts the town as an occupation, as before this change.)"""
    w = _occupy(build_realm(0))
    land = world_q.enclosing_territory(w, TOWN)
    assert world_q.enemy_stands(w, land)
    monkeypatch.setattr(world_q, "_not_by_leave_or_trespass", lambda *_a: False)
    assert not world_q.enemy_stands(w, land)


def test_halvardshelm_is_hafenmarks_and_the_dukes_first_province_is_broken_without_it():
    """game-state. ED-SE-0119: held, governed and voted for by Hafenmark, southern Einhir two to one, a priest the Duchess raised in its church; the Duke has the province whole only with it."""
    w = build_realm(0)
    town, land, duchess, duke = "set_s_028", "terr_T11", "p_npc_050", "p_npc_052"
    assert world_q.holder_faction_of(w, town) == HAFENMARK and world_q.town_votes(w)[town][0] == duchess
    assert gate.may_fill(w, duchess, "off_duchess_hafenmark", w.offices["off_lord_terr_T11"])
    assert not gate.may_fill(w, duke, "off_duke_varfell", w.offices["off_lord_terr_T11"])
    priest_post = "off_priest_terr_T11"
    priest = next(t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == priest_post)
    assert not gate.may_fill(w, priest, priest_post, w.offices["off_lord_terr_T11"]), "a priest names no lord"
    people = Counter()
    for p in world_q.townspeople(w, town):
        people[p.heritage] += p.weight
    assert people == {"southern_einhir": 8, "northern_einhir": 4}
    assert world_q.flock(w, priest) and any(row[0] == duchess and row[1] > 0 for row in w.persons[priest].stance)
    assert not any(c.id.startswith("c_vacant_") and (c.subject == priest_post or p.id == priest) for p in w.persons.values() for c in p.ledger), "the filled post was told of as empty, or the priest told of a post"
    whole = world_q.provinces_of(w, "r_valoria")
    assert whole["fac_varfell"] == ["prov_P7"] and whole[HAFENMARK] == ["prov_P4", "prov_P5"]
    _hold(w, land).subject = duke
    assert "prov_P6" in world_q.provinces_of(w, "r_valoria")["fac_varfell"]

"""Workplan v19 OCCUPATION (decision A1): only soldiers who marched in occupy a town, and the town's own people are on the town's side.

Lane: the faction-actions suite (`references/season_test_suites.yaml`).
"""
from __future__ import annotations

from engine.season.boot.realm import build_realm
from engine.season.data.requires import Observation
from engine.season.queries import world_q
from engine.season.state.carriers import Act, Event, Tenure

from .test_b23_04_seize_place import _copy
from .test_in12_raze import ACTOR, CROWN, SEAT, TOWN, _fold, _occupy
import pytest
from ._before_walls import before_the_walls  # noqa: F401  (workplan v19 TOWN WALLS; its reason is in its module)

pytestmark = pytest.mark.usefixtures("before_the_walls")

HOME = "set_s_001"          # the Crown town the army marched from


def _licensed(w):
    towns = [r.id for r in w.rungs.values() if world_q.is_field_kind(w, r.id)]
    return [(o, t) for o in w.offices for t in towns
            if world_q.may_ruin(w, o, t) or (world_q.holder_faction_of(w, t) is not None and world_q.place_seizable_by(w, o, t))]


def test_nobody_occupies_a_town_by_living_in_it():
    """game-state. As built, with no march made: no faction occupies another's town and no seat may seize or burn one. Members of other factions do live in such towns (the control:
    the world holds them)."""
    w = build_realm(0)
    guests = [(t, f) for t in w.rungs for f in world_q.faction_props(w)
              if world_q.is_field_kind(w, t) and world_q.holder_faction_of(w, t) not in (None, f) and world_q.mustered(w, t, f)]
    assert guests, "the control: nobody of another faction lives anywhere, so nothing was tested"
    assert [g for g in guests if world_q.occupies(w, *g)] == []
    assert _licensed(w) == []


def test_an_army_that_marched_in_occupies_until_it_has_gone():
    """game-state. A march onto a Hafenmark town: the Crown occupies it and its marshal may burn it. The same army marching home leaves it, and occupies nothing there."""
    w = _occupy(build_realm(0))
    assert world_q.occupies(w, TOWN, CROWN) and world_q.occupying_faction(w, SEAT, TOWN) == CROWN
    assert world_q.may_ruin(w, SEAT, TOWN)
    assert "army.arrived" in _fold(w, Act(id="m2", actor=ACTOR, verb="march", payload={"subject": HOME}, via=SEAT), encounter=True)
    assert not world_q.occupies(w, TOWN, CROWN) and world_q.occupying_faction(w, SEAT, TOWN) is None


def test_a_soldier_who_settles_is_a_resident():
    """game-state. The soldiers who marched into the town stop occupying it once they settle there (`residence.changed`, planted as `migrate` logs it)."""
    w = _occupy(build_realm(0))
    there = world_q.mustered(w, TOWN, CROWN)
    assert world_q.occupies(w, TOWN, CROWN)
    w.log.append(Event("ev_settled", "residence.changed", [], [w.log[-1].id], w.tick, observed=tuple(Observation(p, "at", TOWN) for p in there)))
    assert not world_q.occupies(w, TOWN, CROWN)


def test_the_towns_own_people_stand_against_an_army():
    """game-state. The army that may take a town of a few people may not take the same town once more of its people live and stand there than marched in: a weight of townsfolk counts as a weight of soldiers does."""
    w = _occupy(build_realm(0))
    army = sum(w.persons[p].weight for p in world_q.seat_people_at(w, SEAT, TOWN))
    assert world_q.occupying_faction(w, SEAT, TOWN) == CROWN and world_q.population(w, TOWN) < army, (army, world_q.population(w, TOWN))
    townsfolk = next(p for p, home in world_q.residence_of(w).items() if TOWN in world_q.ancestry(w, home) and w.persons[p].is_cohort and p in world_q._present_in(w, world_q._subtree(w, TOWN)))
    w.persons[townsfolk].weight += 100          # far more than the soldiers and the army on the commander's paper
    assert world_q.occupies(w, TOWN, CROWN), "the soldiers are still there"
    assert world_q.occupying_faction(w, SEAT, TOWN) is None


def test_marching_home_occupies_nothing_when_the_town_later_changes_hands():
    """game-state. An army that marches back to a town its own faction holds is coming home: the town given to another lord afterwards is not thereby occupied."""
    w = _occupy(build_realm(0))
    assert "army.arrived" in _fold(w, Act(id="m2", actor=ACTOR, verb="march", payload={"subject": HOME}, via=SEAT), encounter=True)
    lord = world_q.hold_force(w, "off_duchess_hafenmark").subject
    w.add_tenure(Tenure("t_ceded_home", lord, HOME, "hold", since=w.tick))
    for t in w.tenures:
        if t.kind == "hold" and t.object == HOME and t.live and t.subject != lord:
            t.until = w.tick
    assert world_q.holder_faction_of(w, HOME) != CROWN and world_q.mustered(w, HOME, CROWN), "the premise: Crown people stand in a town now another's"
    assert not world_q.occupies(w, HOME, CROWN)


def test_a_lone_travellers_draw_neither_cancels_nor_grants_an_armys_occupation():
    """game-state. An armed man of the same house walks in after the army: whatever the entry draw reads of him, the army's occupation is as its own march left it. Both ways, at seeds where the walk reads each way."""
    base = _occupy(build_realm(0))
    for army_reads in (world_q.ENTRY_AGGRESSION, world_q.ENTRY_TRESPASS):
        walker_reads = world_q.ENTRY_TRESPASS if army_reads == world_q.ENTRY_AGGRESSION else world_q.ENTRY_AGGRESSION
        w = _copy(base)
        _log_entry(w, "e_army", "army.arrived", "march", army_reads, via=SEAT)
        assert world_q.occupies(w, TOWN, CROWN) == (army_reads == world_q.ENTRY_AGGRESSION)
        _log_entry(w, "e_walk", "travel.moved", "move", walker_reads)
        assert world_q.entry_reading(w, TOWN, CROWN) == walker_reads, "the control: the walk is the latest arrival read"
        assert world_q.occupies(w, TOWN, CROWN) == (army_reads == world_q.ENTRY_AGGRESSION), army_reads


def _log_entry(w, eid, kind, verb, reading, via=None):
    """FIXTURE EDIT, NAMED: the arrival Event a march or a walk logs, carrying the entry draw's `reading`."""
    w.acts.append(Act(id=f"a_{eid}", actor=ACTOR, verb=verb, payload={"subject": TOWN} if verb == "march" else {"to": TOWN}, via=via))
    w.log.append(Event(eid, kind, [], [f"a_{eid}"], w.tick, ending=((world_q.ENTRY_TAG, reading),)))

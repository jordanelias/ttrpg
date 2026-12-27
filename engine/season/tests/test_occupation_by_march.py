"""Workplan v19 OCCUPATION (decision A1): only soldiers who marched in occupy a town, and the town's own people are on the town's side.

Lane: the faction-actions suite (`references/season_test_suites.yaml`).
"""
from __future__ import annotations

from engine.season.boot.realm import build_realm
from engine.season.data.requires import Observation
from engine.season.queries import world_q
from engine.season.state.carriers import Act, Event

from .test_in12_raze import ACTOR, CROWN, SEAT, TOWN, _fold, _occupy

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
    """game-state. The army that may take a town of a few people may not take the same town grown past ten times its number: one in ten of those living there is on the town's side."""
    w = _occupy(build_realm(0))
    army = sum(w.persons[p].weight for p in world_q.seat_people_at(w, SEAT, TOWN))
    living = world_q.population(w, TOWN)
    assert world_q.occupying_faction(w, SEAT, TOWN) == CROWN and living < army * world_q.TOWN_ON_WALLS, (army, living)
    townsman = next(p for p, home in world_q.residence_of(w).items() if TOWN in world_q.ancestry(w, home) and w.persons[p].is_cohort)
    w.persons[townsman].weight += army * world_q.TOWN_ON_WALLS
    assert world_q.occupies(w, TOWN, CROWN), "the soldiers are still there"
    assert world_q.occupying_faction(w, SEAT, TOWN) is None

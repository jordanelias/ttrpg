"""Workplan v19 ROADS: a hard winter and a river up lengthen the season's journeys, and a person is told why on arriving."""
from __future__ import annotations

from dataclasses import replace

from engine.season.boot.realm import build_realm
from engine.season.data import tensions
from engine.season.data.days import day_after
from engine.season.data.geography import geography, settlement_by_rung
from engine.season.data.matrix import WriteClass
from engine.season.data.rosters import SEASONS_OF_YEAR
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.queries import world_q as W
from engine.season.state.carriers import Act, Underway

KINDS = ("traveller", "rider", "army")
_TOWN = {sid: rung for rung, sid in settlement_by_rung(geography()).items()}
FIRST, SECOND = _TOWN["S-001"], _TOWN["S-002"]


def _card(cid: str):
    return next(c for c in tensions.deck() if c.id == cid)


def _fall(cid: str, season: str):
    """A realm in `season` of the first year, the one card drawn at MATTER."""
    w = build_realm(0, tensions=False)
    w.tick = SEASONS_OF_YEAR.index(season)
    with tensions.deck_replaced((_card(cid),)):
        SeasonDriver(w).matter(mint_token(w, WriteClass.MATTER))
    return w


def _fallen_at(w) -> str:
    return next(o.subject for _, e in w.log.of_kinds(tensions.CARD_KINDS) for o in e.observed)


def test_a_hard_winter_doubles_the_roads_of_the_land_it_falls_on():
    """game-state. Traveller, letter and army alike; a road that does not touch the land, and the next season, are as they were."""
    w = _fall("card_hard_winter", "winter")
    land = _fallen_at(w)
    town = W._towns_of(w, land)[0]
    calm = build_realm(0, tensions=False)
    other = next(t for t in _TOWN.values() if t != town and W.road_days(calm, town, t) is not None)
    for kind in KINDS:
        assert W.road_days(w, town, other, kind) == 2 * W.road_days(calm, town, other, kind)
    far = next((a, b) for a in _TOWN.values() for b in _TOWN.values()
               if a != b and (r := W.route(calm, a, b)) is not None and all(land not in W.ancestry(calm, t) for t in r[0]) and r[0])
    assert W.road_days(w, *far) == W.road_days(calm, *far)
    w.tick += 1
    assert W.road_days(w, town, other) == W.road_days(calm, town, other)


def test_the_river_adds_a_leg_to_a_road_through_the_town():
    """game-state."""
    w = _fall("card_river_up", "spring")
    town, calm = _fallen_at(w), build_realm(0, tensions=False)
    other = next(t for t in _TOWN.values() if t != town and W.road_days(calm, town, t) is not None)
    for kind in KINDS:
        assert W.road_days(w, town, other, kind) == W.road_days(calm, town, other, kind) + w.fixtures.get(f"days_per_leg_{kind}")


def test_a_person_who_has_not_heard_of_a_card_is_shown_the_road_without_it():
    """game-state. What one is offered counts only the cards one has heard of; the road itself takes them."""
    w = _fall("card_hard_winter", "winter")
    town = W._towns_of(w, _fallen_at(w))[0]
    other = next(t for t in _TOWN.values() if t != town and W.road_days(w, town, t) is not None)
    real = W.road_days(w, town, other)
    somebody = next(iter(sorted(w.persons)))
    assert not w.persons[somebody].ledger or all(not c.predicate.startswith(tensions.CARD_PREDICATE) for c in w.persons[somebody].ledger)
    assert W.road_days(w, town, other, knower=somebody) == real // 2
    place, mine = _fallen_at(w), w.persons[somebody]
    said = f"{tensions.CARD_PREDICATE}:card_hard_winter"
    any_claim = next(c for q in w.persons.values() for c in q.ledger)
    mine.ledger.append(replace(any_claim, id="c_old", subject=place, predicate=said, value=True, when=w.tick - 4))
    assert W.road_days(w, town, other, knower=somebody) == real // 2, "last winter's is not this one's"
    mine.ledger.append(replace(any_claim, id="c_new", subject=place, predicate=said, value=True, when=w.tick))
    assert W.road_days(w, town, other, knower=somebody) == real


def test_one_on_a_road_expects_the_day_they_know_of():
    """game-state. The day shown to one on a road leaves out a card they have not heard of; the season's journeys take it all the same."""
    w = _fall("card_hard_winter", "winter")
    town = W._towns_of(w, _fallen_at(w))[0]
    other = next(t for t in _TOWN.values() if t != town and W.road_days(w, town, t) is not None)
    somebody = next(iter(sorted(w.persons)))
    real = W.road_days(w, town, other)
    going = Underway(Act("mv", somebody, "move", payload={"to": other}), None, town, (w.tick, 1), day_after(w.fixtures, (w.tick, 1), real), to=other)
    assert W.expected_until(w, somebody, going) == day_after(w.fixtures, (w.tick, 1), real // 2)

"""v17 M.D7 (DAYS-WORK/2): WAR BY DAY. A march takes ten days a leg and is fought the day the army comes up; a siege stands until it is lifted; a won field is read by day.

The Crown's Spymaster marches from his own town (`_dispatch_realm`, `test_march.py`'s world) by the driver's own steps, on the days the season would take them."""

from __future__ import annotations

from dataclasses import replace

import pytest

from ..boot.realm import build_realm as shipped_realm
from ..data import tensions
from ..data.days import NO_END, season_days
from ..data.matrix import Step, WriteClass
from ..decision.budget import Allowance
from ..decision.choose import pack_scenes
from ..loop import matter
from ..loop.calendar import due_days
from ..loop.driver import SeasonDriver, mint_token
from ..loop.effects_migration import LATE_STEM
from ..loop.sides import sides_of
from ..queries import world_q
from ..state.carriers import Act, Candidate, Event, Scene, Tenure, Underway
from ..state.gate import seat_faction
from ..state.world import decode, encode
from ._dispatch_realm import armyless_fixtures, realm_seating_dispatch as build_realm
from .test_cp_t09_declare import _war
from ._before_walls import before_the_walls, give_men  # noqa: F401  (workplan v19 TOWN WALLS; its reason is in its module)

pytestmark = pytest.mark.usefixtures("before_the_walls")

SPY, SEAT, TARGET = "p_npc_033", "off_spymaster", "set_s_036"
AWAY = "set_s_018"        # two legs from where his army stands; `TARGET` is one (v19 PROVINCES: Nordhain, between the two, is a place of his own town)


def _realm():
    """`build_realm(0)` with men for the two seats that march here (WAR/4)."""
    w = build_realm(0)
    give_men(w, SPY, SEAT)
    give_men(w, "p_npc_013", "off_cardinal_prudence")
    return w


def _on(d, day, *acts) -> list:
    """What the driver does on `day` with these acts: whoever arrives, RESOLVE, ENCOUNTER, the log."""
    w, d.day = d.w, day
    out = list(d.happen(d.arrivals(mint_token(w, WriteClass.ACTS))))
    w.step, w.frozen = Step.RESOLVE, False
    events = d.resolve(mint_token(w, WriteClass.ACTS), list(acts), 2)
    events = events + d.encounter(mint_token(w, WriteClass.ACTS), events, 2)
    out += d.happen(events)
    for e in out:
        e.day = e.day or day
    d.keep_day(day)
    w.discard_caches()
    return [e.kind for e in out]


def _march(day, target=TARGET, name="m1", **payload):
    return Act(name, SPY, "march", payload={"subject": target, **payload}, via=SEAT, day=day)


def _road(w, target=TARGET):
    return world_q.road_days(w, world_q.march_origin(w, SPY), target, "army")


def _army(w):
    return {p.id for p in w.persons.values() if world_q.marching(p) is not None}


def test_an_army_is_on_its_road_ten_days_a_leg_and_fights_the_day_it_comes_up():
    w = _realm()
    d, days, home = SeasonDriver(w), _road(w, AWAY), world_q.place_of(w, SPY)
    town = world_q.march_origin(w, SPY)
    host = set(world_q.seat_people_at(w, SEAT, town))
    assert days >= 20 and days % 10 == 0 and len(host) >= 2, (days, host)
    assert _on(d, 1, _march(1, AWAY)) == ["march.declared"]
    assert _army(w) == host and all(world_q.place_of(w, p) is None for p in host), "all of them are on it, and in no place"
    late = next(p for p in world_q.members(w, "fac_valorsmark") if p not in host and world_q.place_of(w, p) is not None)
    for t in w.persons[late].tenures:
        if t.kind == "contain" and t.live:
            t.object = home                                      # one who comes to the old station while they are gone
    assert _on(d, days) == [], "the day before, nothing is fought"
    seen = {}
    contest = d._contest
    d._contest = lambda w_, t, a, *rest: (seen.update(who=sides_of(w_, a, AWAY, "a field")[0]), contest(w_, t, a, *rest))[1]
    fought = _on(d, days + 1)
    assert [k for k in fought if k.startswith("field.")], fought
    assert set(seen["who"]) == host, "those who set out fight, and nobody else"
    assert _army(w) == set() and all(world_q.place_of(w, p) is not None for p in host if p in w.persons)
    assert world_q.place_of(w, SPY) == (AWAY if "army.arrived" in fought else home), "the winner stands in the place, and everyone else where he set out from"


def test_those_in_a_town_on_the_road_see_the_army_go_by_and_about_how_many():
    """game-state (v19 A TOWN CAN FALL). Two legs from home there is a town between: on the day the army comes to it, and on no other, whoever is in it, in the street or in a house, learns who led soldiers past it and about how
    many, to one figure; nobody off the road does, sworn to the seat the march went through or not; and neither end of the road is passed. Once, however often the day is folded, and though its commander has died on the road."""
    w = _realm()
    d = SeasonDriver(w)
    _on(d, 1, _march(1, AWAY))
    (day, town, _act), = world_q.passes(w)
    assert town not in (world_q.march_origin(w, SPY), AWAY) and day == 11 and day in due_days(w, 1, 90)
    host = _army(w)
    far, housed, sworn = [p for p in w.persons.values() if not p.is_cohort and p.id not in host and world_q.place_of(w, p.id) is not None and world_q.settlement_at(w, world_q.place_of(w, p.id)) != town][:3]
    post = world_q.settlement_at(w, w.offices[SEAT].rung) or w.offices[SEAT].rung
    assert post != town
    for who, at in ((housed, next(r for r in w.rungs if r != town and town in world_q.ancestry(w, r))), (sworn, post)):
        for t in who.tenures:
            if t.kind == "contain" and t.live:
                t.object = at
    w.add_tenure(Tenure("t_sworn", sworn.id, SEAT, "oblige", w.tick))
    w.discard_caches()
    here = [p.id for p in w.persons.values() if world_q.place_of(w, p.id) is not None and world_q.settlement_at(w, world_q.place_of(w, p.id)) == town]
    men = world_q.host_men(w, host, "fac_valorsmark")
    assert housed.id in here and len(here) > 1 and _on(d, day - 1) == []
    w.persons[SPY].under_way = None                              # FIXTURE EDIT, NAMED: the army goes on without who led it
    assert _on(d, day) == ["army.passed"] and _on(d, day) == [] == _on(d, day + 1)
    seen, = [e for e in w.log if e.kind == "army.passed"]
    assert seen.causes == ["m1"] and seen.day == day and world_q.event_place(w, seen) == town
    d.witness(mint_token(w, WriteClass.INTERIOR), [seen])
    told = lambda p: {c.value for c in w.persons[p].ledger if c.subject == town and str(c.predicate).partition(":")[0] == world_q.PASSING_STEM}
    knows = lambda p: (SPY, "army.passed", town) in {(c.subject, c.predicate, c.touched) for c in w.persons[p].ledger}
    assert all(knows(p) for p in here) and not any(knows(p.id) or told(p.id) for p in (far, sworn))
    about, = told(housed.id)
    assert abs(about - men) <= 10 ** (len(str(men)) - 1) / 2


def test_the_season_brings_an_army_up_on_its_day(monkeypatch):
    """The real loop: declared in the first stretch, fought in a later one, by `SeasonDriver.season` and no hand. v19 ROADS: a hard winter doubles the road, and each of them is told why
    (one taken in the field is not: he learns nothing of that day)."""
    for snow in (False, True):
        w = _realm()
        d, days, home = SeasonDriver(w), _road(w, AWAY) * (2 if snow else 1), world_q.march_origin(w, SPY)
        host, land = world_q.seat_people_at(w, SEAT, home), world_q.enclosing_territory(w, home)
        monkeypatch.setattr(matter, "_places_for", lambda *a, land=land: [land])
        with tensions.deck_replaced(tuple(c for c in tensions.deck() if snow and c.id == "card_hard_winter")):
            d.season(lambda p, v, s, ask: [_march(0, AWAY)] if p.id == SPY and d.lap == 0 else [], None, contest_max_depth=2)
        got = {e.kind: e.day for e in w.log if e.causes and e.causes[0] in {a.id for a in w.acts if a.verb == "march"} and e.kind.split(".")[0] in ("march", "field")}
        assert got.pop("march.declared") == 1 and set(got.values()) == {days + 1} and not _army(w), got
        told = {p.id for p in w.persons.values() if any((c.subject, c.predicate, c.value) == (p.id, LATE_STEM, "snow") for c in p.ledger)}
        assert told == ({p for p in host if not world_q.in_custody(w.persons[p].tenures)} if snow else set())


def test_an_army_leaving_a_duchy_seat_is_told_what_lay_on_the_road_it_took(monkeypatch):
    """game-state. Who orders it lives at the duchy's seat; the army musters in a town of theirs, and it is that road's snow each is told of, not a nearer town's clear one."""
    w = build_realm(0)
    duchy = next(r for r in world_q.ancestry(w, world_q.march_origin(w, SPY)) if w.rungs[r].kind == "duchy")
    for t in w.persons[SPY].tenures:
        if t.kind == "contain" and t.live:
            t.object = duchy
    w.discard_caches()
    give_men(w, SPY, SEAT)
    town = world_q.march_origin(w, SPY)
    assert min(world_q.army_roads(w, duchy, TARGET))[1] != town, "a nearer town of the duchy, or this shows nothing"
    land = world_q.enclosing_territory(w, town)
    monkeypatch.setattr(matter, "_places_for", lambda *a: [land])
    with tensions.deck_replaced(tuple(c for c in tensions.deck() if c.id == "card_hard_winter")):
        d = SeasonDriver(w)
        d.season(lambda p, v, s, ask: [_march(0)] if p.id == SPY and d.lap == 0 else [], None, contest_max_depth=2)
    got = [e.kind for e in w.log if e.kind.startswith(("march.", "field."))]
    assert "march.refused" not in got and not _army(w), ("the march set out and arrived", got)
    assert any((c.subject, c.predicate, c.value) == (SPY, LATE_STEM, "snow") for c in w.persons[SPY].ledger), got


def test_a_march_on_a_land_takes_the_road_to_its_nearest_town():
    w = _realm()
    home, land = world_q.march_origin(w, SPY), world_q.enclosing_territory(w, TARGET)
    roads = [world_q.road_days(w, home, r, "army") for r in w.rungs if w.rungs[r].kind == "settlement" and world_q.enclosing_territory(w, r) == land]
    assert world_q.army_days(w, home, land) == min(roads) >= 10
    assert world_q.army_days(w, home, world_q.enclosing_territory(w, home)) == 0, "his own land is where he stands"


def test_a_town_razed_behind_an_army_does_not_lose_it_its_battle():
    w = _realm()
    d, days = SeasonDriver(w), _road(w)
    _on(d, 1, _march(1))
    host = _army(w)
    for p in host:                                           # they had stood in the town itself, and it is gone
        w.persons[p].under_way = replace(w.persons[p].under_way, origin="gone")
    fought = _on(d, days + 1)
    assert [k for k in fought if k.startswith("field.")] and all(world_q.place_of(w, p) for p in host if p in w.persons), fought


def test_a_man_who_marches_does_nothing_here_after_he_leaves():
    w = _realm()
    p = w.persons[SPY]
    reach = world_q.reach_query(w, p, {})
    assert reach("march", {"subject": TARGET}, SEAT).leaves and not reach("march", {"subject": world_q.march_origin(w, SPY)}, SEAT).leaves
    allow = Allowance(5, wrote=5, day=1, last=18, end=90, reach=reach)
    got = pack_scenes(p, [Candidate("march", TARGET), Candidate("survey", "x")], allow, w.fixtures, lambda *a: ":".join(a))
    assert [[a.verb for a in sc.acts] for sc in got] == [["march"]] and got[0].met == 1


def test_an_unseated_commander_fights_no_battle_and_loses_no_men():
    w = _realm()
    d, days = SeasonDriver(w), _road(w)
    _on(d, 1, _march(1))
    host = _army(w)
    for t in w.persons[SPY].tenures:
        if t.kind == "hold" and t.object == SEAT:
            t.until = 0
    w.discard_caches()
    d._contest = lambda *a: (_ for _ in ()).throw(AssertionError("a field was fought"))
    assert _on(d, days + 1) == ["march.refused"] and all(world_q.place_of(w, p) for p in host)


def test_a_watch_ends_the_day_its_watcher_is_mustered():
    w = _realm()
    d = SeasonDriver(w)
    man = next(p for p in world_q.seat_people_at(w, SEAT, world_q.march_origin(w, SPY)) if p != SPY)
    here = world_q.place_of(w, man)
    w.persons[man].under_way = Underway(Act("sv", man, "surveil", payload={"subject": here}), here, here, (0, 1), (0, 10))
    _on(d, 3, _march(3))
    assert [u.until for pid, u in w._ended if pid == man] == [(0, 3)]


def test_whoever_orders_a_march_goes_with_it():
    """His own commitment to the faction ended, he still holds the seat: the army takes its road, and he is on it."""
    w = _realm()
    for t in w.persons[SPY].tenures:
        if t.kind == "commit":
            t.until = 0
    w.discard_caches()
    d = SeasonDriver(w)
    assert SPY not in world_q.seat_people_at(w, SEAT, world_q.march_origin(w, SPY)), "the fixture must leave him out of the muster"
    assert _on(d, 1, _march(1)) == ["march.declared"] and SPY in _army(w) and len(_army(w)) >= 2


def test_a_road_that_runs_over_the_season_end_is_kept_by_a_save():
    w = _realm()
    d, days = SeasonDriver(w), _road(w)
    act = replace(_march(85), scene="sc_1")
    w.acts.add_scene(Scene("sc_1", SPY, [act]))             # one Scene, which every man of the host is on the road for
    _on(d, 85, act)
    until = w.persons[SPY].under_way.until
    assert until == (1, 85 + days - season_days(w.fixtures))
    host = _army(w)
    w2 = decode(encode(w, None), w.fixtures).world
    assert _army(w2) == host and len(host) > 1 and w2.acts.scene("sc_1") is not None
    w2.tick, d2 = 1, SeasonDriver(w2)
    assert _on(d2, until[1] - 1) == [] and [k for k in _on(d2, until[1]) if k.startswith("field.")]


def test_a_march_counts_once_in_its_territory_and_its_own_fight_is_not_refused_for_it():
    w = _realm()
    d, days = SeasonDriver(w), _road(w)
    assert _on(d, 1, _march(1)) == ["march.declared"]
    other = Act("m2", "p_npc_013", "march", payload={"subject": TARGET}, via="off_cardinal_prudence", day=5)
    assert _on(d, 5, other) == ["march.refused"], "a second march into one territory on another day of the season"
    assert world_q.marches_into(w, TARGET)[0] == 2 
    fought = _on(d, days + 1)
    assert [k for k in fought if k.startswith("field.")] and "march.refused" not in fought, fought


def _besieged():
    w = _realm()
    w.persons[SPY].weight = 10          # a siege wants more men than stand on the walls
    d = SeasonDriver(w)
    _on(d, 1, _march(1, posture="besiege"))
    got = _on(d, 1 + _road_from(w))
    return w, d, got


def _road_from(w):
    u = w.persons[SPY].under_way
    return u.until[1] - u.begun[1]


def test_a_siege_stands_into_the_next_season_and_ends_when_its_commander_goes():
    w, d, got = _besieged()
    assert got == ["siege.pressed"], got
    assert w.persons[SPY].under_way.until == NO_END and world_q.siege_pressed_by(w, TARGET).id == "m1"
    assert world_q.held_until(w, w.persons[SPY]) == 0, "it bars him from nothing"
    w.tick += 1
    assert _on(d, 40) == [] and world_q.siege_pressed_by(w, TARGET).id == "m1"
    for t in w.persons[SPY].tenures:
        if t.kind == "contain" and t.live:
            t.object = "set_s_002"
    w.discard_caches()
    assert world_q.siege_pressed_by(w, TARGET) is None


def test_a_won_field_is_read_for_ninety_days_and_not_for_a_season():
    w = _realm()
    a = _march(80)
    w.acts.append(a)
    w.log.append(Event("e_won", "field.won", [], causes=["m1"], emitted_at=0, day=80))

    def won(season, day):
        w.tick = season
        w.acts.append(Act(f"a_{season}_{day}", SPY, "utter", payload={"subject": TARGET}))
        w.log.append(Event(f"e_{season}_{day}", "proposition.uttered", [], causes=[f"a_{season}_{day}"], emitted_at=season, day=day))
        return any(place == TARGET for _, place in world_q._march_acts_lately(w, "Won"))
    assert [won(*x) for x in ((0, 90), (1, 5), (1, 79), (1, 80))] == [True, True, True, False]


# -- TWO ARMIES ON ONE ROAD (v18 DAYS/1) ------------------------------------------------------------------------------------------------------------------------------------

HEAD, HIS_SEAT, HIS_TOWN, CAPITAL = "p_npc_089", "off_katepano", "set_s_004", "set_s_001"     # as far apart as before, in two provinces (one march a season into each)


def _facing(declarer, foe, second_day=1):
    """The empire's host, already in the realm at `HIS_TOWN`, marches on the capital and the Crown's on `HIS_TOWN`, one leg apart, `declarer` having declared the war (`None`: nobody has). The world, its driver, and the Crown's general."""
    w = shipped_realm(0, fixtures=armyless_fixtures())
    d = SeasonDriver(w)
    if declarer:
        _war(w, d, declarer, foe)
    for t in w.persons[HEAD].tenures:                       # ED-IN-0609: the empire has no town, so its army is stood in one it has come to
        if t.live and t.kind in ("contain", "reside"):
            t.object = HIS_TOWN
    w.discard_caches()
    crown = next(p for p in _generals(w) if world_q.march_origin(w, p) == CAPITAL)
    seat = _generals(w)[crown]
    give_men(w, HEAD, HIS_SEAT)
    give_men(w, crown, seat)
    assert _on(d, 1, Act("east", HEAD, "march", payload={"subject": CAPITAL}, via=HIS_SEAT, day=1)) == ["march.declared"]
    assert _on(d, second_day, Act("west", crown, "march", payload={"subject": HIS_TOWN}, via=seat, day=second_day))[0] == "march.declared"
    return w, d, crown


def _generals(w):
    """`{person: his seat}` of the Crown's commanders."""
    return {t.subject: t.object for t in w.tenures if t.kind == "hold" and t.live and t.object in w.offices and "dispatch" in t.granted_acts
            and seat_faction(w, t.object) == "fac_valorsmark"}


def _hosts(w):
    return {act: {p.id for p in w.persons.values() if (on := world_q.marching(p)) is not None and on.id == act} for act in ("east", "west")}


@pytest.mark.parametrize("declarer, foe, goes_on, goes_home, home", [
    ("fac_altonia", "fac_valorsmark", "east", "west", CAPITAL), ("fac_valorsmark", "fac_altonia", "west", "east", HIS_TOWN)])
def test_two_armies_at_war_do_not_pass_each_other_on_the_road(declarer, foe, goes_on, goes_home, home):
    w, d, _crown = _facing(declarer, foe)
    hosts = _hosts(w)
    assert all(hosts.values())
    assert _on(d, 5) == [] and _hosts(w) == hosts, "the day before they meet, both are on the road"
    assert due_days(w, 1, 18) == {6, 11}, "the day they meet is folded though nobody acts on it"
    assert _on(d, 6) == ["travel.turned_back"] * len(hosts[goes_home]) + ["army.passed"] * 2, "they meet in the town half way, which sees both"
    assert _hosts(w) == {goes_on: hosts[goes_on], goes_home: set()}
    assert {world_q.settlement_at(w, world_q.place_of(w, p)) for p in hosts[goes_home]} == {home}, "it is home, to hold the place it left"
    fought = _on(d, 11)
    assert [k for k in fought if k.startswith("field.") and k != "field.unopposed"], fought


def test_armies_that_are_not_at_war_pass_and_so_does_one_that_left_too_late_to_meet():
    w, d, _crown = _facing(None, None)
    assert _on(d, 6) == ["army.passed"] * 2 and all(_hosts(w).values())
    w, d, _crown = _facing("fac_altonia", "fac_valorsmark", second_day=12)       # the empire's host is at the capital by then
    assert not any(world_q.gives_way(w, p) for p in w.persons.values())


def test_two_hosts_already_past_each_other_do_not_turn_home():
    """They meet on day 6 or not at all: a war that opens when they are past each other (here, day 6 is never folded) turns nobody back."""
    w, d, _crown = _facing("fac_altonia", "fac_valorsmark")
    assert _on(d, 8) == [] and all(_hosts(w).values())


def test_a_road_is_the_same_road_whichever_way_it_is_gone():
    """Two towns joined by two roads of one price: both travellers take one of them, so those who come toward each other meet."""
    from ..data.geography import geography, route_over
    towns = sorted(geography()["settlements"])
    pairs = [(a, b) for a in towns for b in towns if a < b and route_over(a, b) and route_over(b, a)]
    assert len(pairs) > 100 and all(route_over(a, b)[0] == route_over(b, a)[0][::-1] for a, b in pairs)


def test_the_day_two_armies_meet_is_the_day_their_places_on_the_road_are_one():
    """Leaving on days 1 and 5 to cross one leg of ten days, they are face to face on day 8: seven days' road from the one end and three from the other."""
    w, _d, crown = _facing("fac_altonia", "fac_valorsmark", second_day=5)
    assert world_q.gives_way(w, w.persons[crown]) == {8} and not world_q.gives_way(w, w.persons[HEAD])

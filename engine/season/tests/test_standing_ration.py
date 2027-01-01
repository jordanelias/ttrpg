"""B22.14 to B22.17 (`07_SE_campaign_supply_and_muster` (a) to (f)) -- A SOLDIER IS NOT A FARMER, AND AN ARMY ABROAD EATS FROM ITS HOLDER'S TREASURY.

`mass_battle.under_arms` (the army module's one query entry) says how many weight units of each cohort stand under arms; `world_q.under_arms` and
`world_q.away` read it off the army Records and the log; `labour` drops the hands under arms (B22.15); `_larder_parts` drops the away heads from the
cohort's own larder draw and MATTER debits their ration from the treasury of the march that took them (`standing_ration`, B22.16).

THE WORLD (each fact re-asserted where used): `build_realm(0)`, the shipped arms, plus one cohort of weight 6 at `set_s_014` (the Crown's, under `terr_T14`, whose
larder chain does not reach the treasury `off_spymaster` fills, `terr_T1`), 300 levy raised from it into the Crown's army, which is ONE weight unit under arms
(`TROOPS_PER_WEIGHT` 10000, rounded up). The Crown's commander `p_npc_033` is stationed at the Church's `set_s_036` with an `army.arrived` in the log caused by his
`march` through `off_spymaster`: the army is away on another faction's land. FIXTURE EDITS, NAMED: the cohort, the Record and its hold, the station and the log row are
planted (the march that brings an army there is `test_march.py`'s; this file reads what it left).
"""
from __future__ import annotations

import importlib

import pytest

from engine.season.boot.realm import build_realm
from engine.season.tests._dispatch_realm import armyless_fixtures
from engine.season.data import fixtures as FX
from engine.season.data import rosters
from engine.season.data.fixtures import REALM_FIXTURES
from engine.season.gaps import Forbidden
from engine.season.queries.inputs import ArmyOptionsQuery
from engine.season.data.matrix import WriteClass, Step
from engine.season.harness import probes as P
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.queries import world_q
from engine.season.state.carriers import Act, Event, Record, Tenure
from engine.substrate import composition


# by name and inside the call: `engine/` imports no module code, and `test_engine_does_not_import_systems` imports every file here
def _army():
    return importlib.import_module("modules.mass_battle.armyrecord")


def _config():
    return importlib.import_module("modules.mass_battle.config")


def _recruitment():
    return importlib.import_module("modules.mass_battle.troop_types.recruitment")


CROWN, COMMANDER, SEAT, TREASURY = "fac_valorsmark", "p_npc_033", "off_spymaster", "terr_T1"
HOME, OCCUPIED, OWN = "set_s_014", "set_s_036", "set_s_002"        # the cohort's town; the Church's town the army stands in; another Crown town
COHORT, ARMY = "c_home", "army_crown"


@pytest.fixture(autouse=True)
def _no_spoilage(monkeypatch):
    """FIXTURE EDIT, NAMED: stores do not spoil here (`loop/matter.py::_spoilage`, shipped 50 per-mille on grain), so a treasury's fall is the ration and the larder alone and two
    worlds that differ by one weight unit's ration differ by exactly it, not by the spoilage's `ceil` of the rest."""
    from engine.season.loop import matter
    monkeypatch.setattr(matter, "_spoilage", lambda: {})


def _station(w, pid, town, tid):
    """FIXTURE EDIT, NAMED: `pid` re-housed to stand AT `town` (a live `contain` there, the old one closed), outside any write."""
    for t in w.persons[pid].tenures:
        if t.kind == "contain" and t.live:
            t.until = w.tick
    w.add_tenure(Tenure(tid, pid, town, "contain", w.tick))


def _arrived(w, at, n):
    """The log row the march left: `army.arrived`, caused by the commander's `march` act through the seat (`away` reads the treasury off it)."""
    act = w.acts.append(Act(id=f"m_{n}", actor=COMMANDER, verb="march", payload={"subject": at}, via=SEAT))
    w.log.append(Event(f"e_{n}", "army.arrived", [], [act.id], w.tick))


def _world(*, standing=True, at=OCCUPIED, troops=300, raised=True):
    w = build_realm(0, fixtures=armyless_fixtures())      # B22.33: the realm holds armies; this world plants the one it asks of
    SeasonDriver(w)                                     # registers the module entries the composition rows resolve to
    w.fixtures = w.fixtures.sweep("standing_ration", standing)
    P.plant_cohort(w, COHORT, HOME, weight=6)
    assert world_q.holder_faction_of(w, OCCUPIED) != CROWN == world_q.holder_faction_of(w, OWN) == world_q.holder_faction_of(w, HOME)
    if raised:
        first = min(troops, _config().MAX_TROOPS_PER_UNIT)             # W6: no unit passes the ceiling; the rest stand in a second
        r = _army().assign(_army().form(_army().raised(_army().new(CROWN), COHORT, "levy", troops), "wall", "levy"), "wall", COHORT, first)
        if troops > first:
            r = _army().assign(_army().form(r, "reserve", "levy"), "reserve", COHORT, troops - first)
        w.records[ARMY] = Record(ARMY, OCCUPIED, "army", subject_matter=r)
        w.add_tenure(Tenure("t_army_hold", COMMANDER, ARMY, "hold", since=0))
    _station(w, COMMANDER, at, "t_station_0")
    _arrived(w, at, 0)
    w.rungs[TREASURY].stores = {"grain": 1000}
    return w


def _eats(w) -> int:
    """The weight the larder draw feeds for the cohort (`_larder_parts`' eaters)."""
    return next(e.weight for e in world_q.larder_input(w).eaters if e.pid == COHORT)


def _matter(w):
    d = SeasonDriver(w)
    w.step = Step.MATTER
    return d.matter(mint_token(w, WriteClass.MATTER), [])


def _grain(w) -> int:
    return w.rungs[TREASURY].stores["grain"]


def test_under_arms_counts_the_raised_troops_in_weight_units():
    """B22.14: 300 levy of a weight-6 cohort are ONE weight unit (`under_arms` rounds the module's figure UP); one man past the unit is two; men the field wrote
    off are not counted (the Record's present strength). FALSIFIER: troops no army Record holds -- a world with no Record reports nobody under arms."""
    per = _recruitment().TROOPS_PER_WEIGHT
    assert world_q.under_arms(_world()) == {COHORT: 1}
    assert world_q.under_arms(_world(raised=False)) == {}, "no army Record holds troops: nobody is under arms"
    assert world_q.under_arms(_world(troops=per)) == {COHORT: 1} and world_q.under_arms(_world(troops=per + 1)) == {COHORT: 2}
    w = _world(troops=per + 1)                                          # a battle kills all but 300 of them: the dead are no one's
    w.records[ARMY].subject_matter = _army().lose(w.records[ARMY].subject_matter, "wall", ((COHORT, per - 299, 0, 0, 0),), tick=0)
    assert world_q.under_arms(w) == {COHORT: 1}


def test_away_names_the_treasury_of_the_march():
    """B22.14: the part of the army standing on another faction's land is away, with the treasury of the march that brought it (`off_spymaster`'s rung); the same
    army on its own faction's land, or home, is away from nowhere."""
    assert world_q.away(_world()) == {COHORT: (1, TREASURY)}
    assert world_q.away(_world(at=OWN)) == {}, "on its own faction's land an army is not abroad"
    assert world_q.away(_world(at=HOME)) == {}
    assert world_q.away(_world(raised=False)) == {}


def test_the_home_rung_labour_falls_by_the_hands_under_arms():
    """B22.15, v19 HEADCOUNT: a town loses to its fields the men it sent and no more. 300 of a weight-6 cohort's 60,000 are 0.03 of a hand, not a whole one;
    the control is the same rung with the Record gone. Whole units stay what `under_arms` answers."""
    w, per = _world(), _recruitment().TROOPS_PER_WEIGHT
    assert w.persons[COHORT].body == w.fixtures.get("condition_scale"), "fixture: the cohort stands at full body"
    w.fixtures = w.fixtures.sweep("hands_at_founding", ((HOME, 100),))      # FIXTURE EDIT, NAMED: the town was made with more heads than it has, so the ratio MATTER reads is below 1
    raised_labour = world_q.labour(w, HOME)
    assert dict(world_q.labour_ratios(w))[HOME] == raised_labour / 100
    assert world_q.under_arms(w) == {COHORT: 1}
    del w.records[ARMY]
    assert raised_labour == world_q.labour(w, HOME) - w.persons[COHORT].weight + (w.persons[COHORT].weight - 300 / per)


def test_an_army_away_eats_from_its_treasury_and_not_at_home():
    """B22.16: marched to a settlement another faction holds and left there two seasons, each MATTER the treasury falls by one weight unit's ration more than the control's
    (the same world at `standing_ration` False) and the home cohort's larder want is five units; marched home, the treasury stops falling relative to it and the want returns to six."""
    ration = world_q.field_ration(_world())["grain"]
    on, off = _world(), _world(standing=False)
    assert (_eats(on), _eats(off)) == (5, 6)
    for season in (1, 2):
        _matter(on), _matter(off)
        assert _grain(off) - _grain(on) == season * ration, f"season {season}: the treasury pays one weight unit's ration, once"
    _station(on, COMMANDER, HOME, "t_station_home")
    _arrived(on, HOME, 9)
    assert _eats(on) == 6
    owed = _grain(off) - _grain(on)
    _matter(on), _matter(off)
    assert _grain(off) - _grain(on) == owed, "marched home the army is fed by its own cohort's larder, and the treasury stops paying"
    # v19 SUPPLY: an unfed army is news where the store is already empty, and the report says what the store is asked for (the army's ration among it)
    starved = _world()
    for r in starved.rungs.values():                # nothing anywhere in reach: an army is fed as its town is (`army_larder`)
        r.stores = {**(r.stores or {}), "grain": 0}
    seen = {o.predicate: o.value for e in _matter(starved) for o in (e.observed or ()) if o.subject == TREASURY}
    assert seen.get("stores:grain") == 0 and seen.get("shortfall:grain", 0) > 0 and seen.get("need:grain", 0) >= ration, seen


def test_a_head_eats_once():
    """B22.16 conservation: with both stocked, the grain the home larder no longer wants equals the grain the treasury pays -- a head eats once. FALSIFIER: a head eating
    twice (the weight left whole at home while the treasury pays) reads a drop of 0 against a payment; one eating nowhere, a drop against no payment."""
    on, at_home = _world(), _world(at=HOME)
    wanted = lambda w: world_q.demanded(w, HOME)["grain"]
    drop = wanted(at_home) - wanted(on)
    control = _world(standing=False)
    _matter(on), _matter(control)
    paid = _grain(control) - _grain(on)
    assert drop > 0 and paid > 0 and paid == drop, (drop, paid)


def test_no_debit_from_the_occupied_settlement_or_on_own_land():
    """B22.16 falsifiers: the occupied settlement's stores are the same with the arm on as off (the army eats its holder's treasury, never the town it stands in), and an army
    on its own faction's land debits nothing."""
    on, off = _world(), _world(standing=False)
    _matter(on), _matter(off)
    assert dict(on.rungs[OCCUPIED].stores) == dict(off.rungs[OCCUPIED].stores), "the occupied town's stores are not the army's larder"
    own, own_off = _world(at=OWN), _world(at=OWN, standing=False)
    _matter(own), _matter(own_off)
    assert _grain(own) == _grain(own_off), "an army on its own faction's land debits no treasury"


# ---- B22.17: a fortress trains foot; the training Site stands where the realm's venue names it ----------------------------------------------------------------------------

FORTRESS, FORTRESS_VENUE, TOWN = "set_s_014", "b_s_014_barracks", "set_s_001"      # the Crown's Fortress-City and its barracks venue; one of its Seat towns


def _trained(w, rung):
    """`(training Sites of a cohort housed at `rung`, what `recruit_limit` lets it raise of `spearmen`)` -- the readers `recruit` itself calls."""
    recruit_limit = _recruitment().recruit_limit
    cohort = next(p for p, home in world_q.residence_of(w).items() if home == rung and w.persons[p].is_cohort)
    sites = world_q.training_sites(w, cohort)
    return sites, recruit_limit("spearmen", w.persons[cohort].weight, sites, {}, w.fixtures.get("condition_scale"))


def test_ground_plants_a_barracks_at_each_fortress():
    """B22.17: under `ground` the cohort at S-014 has a `barracks` at scale, standing at the venue building that already carries the name (one place is one thing), and
    `spearmen` can be raised there while a town's cohort can raise none; `armyrecord.options` then offers a trained kind beside levy. Under `uniform` nothing is planted
    and both limits are 0. FALSIFIERS: a barracks minted under `uniform`; a second Site where the venue already names one (the Site count at the settlement)."""
    scale = REALM_FIXTURES.get("condition_scale")
    uniform, ground = build_realm(0, fixtures=REALM_FIXTURES.sweep("training_mode", "uniform")), build_realm(0, fixtures=REALM_FIXTURES)
    assert not [s for s in uniform.sites.values() if s.kind == "barracks"], "a barracks was minted under the control"
    assert _trained(uniform, FORTRESS)[1] == _trained(uniform, TOWN)[1] == 0
    sites, room = _trained(ground, FORTRESS)
    assert sites.get("barracks") == scale and room > 0, (sites, room)
    assert _trained(ground, TOWN) == ({k: v for k, v in _trained(ground, TOWN)[0].items() if k != "barracks"}, 0)
    barracks = sorted(s.rung for s in ground.sites.values() if s.kind == "barracks")
    assert barracks == ["b_s_007_barracks", "b_s_014_barracks", "b_s_021_barracks"], "one barracks at each fortress's venue, none elsewhere, none twice"
    assert FORTRESS_VENUE in barracks and ground.sites["s_s_014_barracks_barracks"].rung == FORTRESS_VENUE
    cohort = next(p for p, home in world_q.residence_of(ground).items() if home == FORTRESS and ground.persons[p].is_cohort)
    offered = composition.require("mass_battle.army_options")(ArmyOptionsQuery(
        _army().new(CROWN), ((cohort, ground.persons[cohort].weight, world_q.training_sites(ground, cohort)),), scale, ()))
    assert {t for _c, t, _n in offered["raise"]} > {"levy"}, "armyrecord.options offers a trained kind beside levy"


def test_training_endowment_refuses_an_unknown_type_and_kind():
    """B22.17: the loader refuses a settlement type the geography file does not use and a site kind outside `site_kinds`; the shipped table loads and `uniform` is empty."""
    kinds, types = set(FX.roster("site_kinds")), {"Fortress", "Town"}
    assert FX._check_training_endowment({"uniform": {}, "ground": {"Fortress": ["barracks"]}}, kinds, types)["ground"] == {"Fortress": ("barracks",)}
    for arms in ({"ground": {"Castle": ["barracks"]}}, {"ground": {"Fortress": ["moat"]}}, {"ground": {"Fortress": "barracks"}}):
        with pytest.raises(Forbidden):
            FX._check_training_endowment(arms, kinds, types)
    assert FX.TRAINING_ENDOWMENT["uniform"] == {} and FX.TRAINING_ENDOWMENT["ground"] == {"Fortress": ("barracks",), "Fortress-City": ("barracks",)}

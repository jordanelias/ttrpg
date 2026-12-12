"""ED-IN-0306 phase 3 -- THE ARMY RECORD FIGHTS: `field_input` reads each side's army Record into the battle.

What the position built: a side whose faction holds an `army` Record fights as that Record's order of battle
(`seam/wrappers/mass_battle.py::_order_of_battle`, through the `mass_battle.army_order` composition row), the
cohorts present on the field at their body fraction. Casualties need no write of their own: `march` already scales a
losing side's bodies, so the next field is smaller by exactly that. THIS file asks what only the season can: who is
on the field, how fit, which side's faction, and that a field with no army Record is the field it always was.

Fixture: `test_levy_feed.py`'s realm (`build_realm(0)`), the Crown (its Royal Marshal, whose seat grants `dispatch`; the Spymaster no longer does, B21) marching `set_s_001` -> `set_s_036` where the
Church of Solmund stands, plus one cohort of weight 12 planted on each side and committed to its faction, and an
army Record for each whose one unit holds that cohort's whole 120.
"""

from __future__ import annotations

import random
from engine.dice_engine import draw
from types import SimpleNamespace

import pytest

from engine.season.data.matrix import Step, WriteClass
from engine.season.harness import probes as P
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.manifest.registrar import MODULE_ENTRIES
from engine.season.queries import world_q
from engine.season.seam.wrappers.mass_battle import field_input, resolve
from engine.season.state.carriers import Act, Record, Tenure

ACTOR, SEAT, ORIGIN, TARGET = "p_npc_036", "off_royal_marshal", "set_s_001", "set_s_036"
ATTACKER, DEFENDER = "fac_valorsmark", "fac_church_of_solmund"
CA, CD = "c_att", "c_def"


@pytest.fixture(autouse=True, scope="module")
def _module_entries_registered():
    SeasonDriver(build_realm(0))


def _army(faction, cohort, troop_type="heavy_infantry", n=120, role=None, **order):
    from modules.mass_battle import armyrecord as A
    r = A.raised(A.new(faction), cohort, troop_type, n)
    r = A.assign(A.form(r, "wall", troop_type, role=role), "wall", cohort, n)
    return A.order(r, "wall", **order) if order else r


def _world(attacker_army=True, defender_army=True, defender_role="ShieldWall"):
    w = build_realm(0)
    for cid, rung, fac in ((CA, ORIGIN, ATTACKER), (CD, TARGET, DEFENDER)):
        P.plant_cohort(w, cid, rung, weight=12)
        w.add_tenure(Tenure(f"t_{cid}_commit", cid, fac, "commit", since=0))
    scale = w.fixtures.get("condition_scale")
    assert world_q.mustered(w, ORIGIN, ATTACKER).count(CA) == 1 and CD in world_q.mustered(w, TARGET, DEFENDER)
    for flag, rid, fac, cid in ((attacker_army, "army_a", ATTACKER, CA), (defender_army, "army_d", DEFENDER, CD)):
        if flag:
            w.records[rid] = Record(rid, TARGET, "army", subject_matter=_army(fac, cid, role=None if fac == ATTACKER else defender_role))
            # an army is its faction's only while somebody holds it (`world_q.army_of`)
            w.add_tenure(Tenure(f"t_{rid}_hold", world_q.members(w, fac)[0], rid, "hold", since=0))
    return w, scale


def _input(w):
    attackers = world_q.mustered(w, ORIGIN, ATTACKER)
    defenders = world_q.mustered(w, TARGET, DEFENDER)
    return field_input(w, attackers, defenders, TARGET, factions=(ATTACKER, DEFENDER))


def _troops(oob):
    return sum(sf.troops for sf in oob.units)


# --------------------------------------------------------------------------------------------- who fights as what
def test_a_world_with_no_army_record_builds_the_field_it_always_did():
    w, _ = _world(attacker_army=False, defender_army=False)
    assert _input(w).orders_of_battle is None, "no army Record anywhere must leave the record exactly as it was"
    assert world_q.army_of(w, ATTACKER) is None and world_q.army_of(w, DEFENDER) is None


def test_each_side_with_an_army_record_fights_as_that_records_order_of_battle():
    w, _ = _world()
    oob_a, oob_d = _input(w).orders_of_battle
    assert [s.name for s in oob_a.units] == ["wall"] and [s.name for s in oob_d.units] == ["wall"]
    assert (_troops(oob_a), _troops(oob_d)) == (120, 120)
    # the defender holds its ground behind a shield wall and the attacker does not: two held lines never close
    assert oob_a.units[0].role is None and oob_d.units[0].role == "ShieldWall"
    assert oob_a.units[0].troop_type == "heavy_infantry"


def test_a_side_without_an_army_record_is_none_while_the_other_fights_its_own():
    w, _ = _world(defender_army=False)
    oob_a, oob_d = _input(w).orders_of_battle
    assert oob_a is not None and oob_d is None
    # the control: the same world with the attacker's Record gone is the old field (both None -> record None)
    w2, _ = _world(attacker_army=False, defender_army=False)
    assert _input(w2).orders_of_battle is None


def test_the_orders_a_faction_sets_reach_the_battle():
    from modules.mass_battle import armyrecord as A
    w, _ = _world()
    base = _input(w).orders_of_battle[0]
    rec = w.records["army_a"]
    rec.subject_matter = A.set_strategy(A.order(rec.subject_matter, "wall", posture="hold", standing_orders=(("own_strength:0.4", {"stance": "retreat"}),)), "envelopment")
    oob = _input(w).orders_of_battle[0]
    sf = oob.units[0]
    assert (oob.strategy, sf.posture, sf.standing_orders) == ("envelopment", "hold", (("own_strength:0.4", {"stance": "retreat"}),))
    assert (base.strategy, base.units[0].posture) == ("line", None), "vacuous if the base already had the orders"


# ------------------------------------------------------------------------------------- who is there, and how fit
def test_a_cohort_not_on_the_field_fights_with_nobody():
    w, _ = _world()
    # the cohort is not among those mustered at the origin (it marched elsewhere): the side is everybody else
    attackers = [p for p in world_q.mustered(w, ORIGIN, ATTACKER) if p != CA]
    assert attackers, "vacuous without other attackers"
    inp = field_input(w, attackers, world_q.mustered(w, TARGET, DEFENDER), TARGET, factions=(ATTACKER, DEFENDER))
    oob_a, oob_d = inp.orders_of_battle
    assert oob_a is None and oob_d is not None, "an army with nobody present must read as absent, not crash"


def test_troops_on_the_field_are_the_cohorts_body_fraction_of_its_assignment():
    w, scale = _world()
    full = _troops(_input(w).orders_of_battle[0])
    w.persons[CA].body = scale // 2
    half = _troops(_input(w).orders_of_battle[0])
    assert full == 120 and half == 60, (full, half)
    w.persons[CA].body = 0
    assert _input(w).orders_of_battle[0] is None, "a cohort with no body left fights with nobody"


# -------------------------------------------------------------------------------------------- the scale of the rest
def test_a_side_without_an_order_of_battle_is_scaled_to_the_troops_it_could_raise():
    """A headcount side meeting an order of battle counts households against troops unless scaled: weight 12 must
    field what a weight-12 cohort can put under arms, not twelve."""
    from modules.mass_battle import massbattle as MBT
    from modules.mass_battle.troop_types.recruitment import under_arms_cap
    unit = MBT._oob_unit(None, 12, "B", 5)
    assert unit.total_troops() == under_arms_cap(12) > 12, unit.total_troops()
    assert MBT._oob_unit(None, 0, "B", 5).total_troops() >= 1, "an empty side keeps the crash floor"


# ----------------------------------------------------------------------------------------- the provider, end to end
def _march_act(act_id="m1"):
    return Act(id=act_id, actor=ACTOR, verb="march", payload={"subject": TARGET}, via=SEAT)


def test_the_provider_names_each_sides_faction_and_the_entry_receives_both_orders(monkeypatch):
    from engine.season.seam.wrappers import mass_battle as MB
    seen = []
    real = MODULE_ENTRIES["mass_battle.resolve_field"]

    def fn(inp, rng, **kw):
        seen.append(inp.orders_of_battle)
        return real.fn(inp, rng, **kw)
    monkeypatch.setattr(MB, "entry_for", lambda prize, module: (SimpleNamespace(fn=fn), None))
    w, _ = _world()
    act = _march_act()
    w.acts.append(act)
    attackers = world_q.mustered(w, ORIGIN, ATTACKER)
    r = resolve(w, attackers, [act.id], "a field", subject=DEFENDER, rung=TARGET, rng=draw.seeded(draw.H2("test_army_battle", 11)))
    assert r["status"] == "RESOLVED" and r["unopposed"] is False, r
    (oobs,) = seen
    assert oobs[0] is not None and oobs[1] is not None, "the provider did not find both factions' armies"
    assert (_troops(oobs[0]), _troops(oobs[1])) == (120, 120)


def _fold(w, *acts):
    d = SeasonDriver(w)
    w.step = Step.RESOLVE
    w.frozen = False
    events = d.resolve(mint_token(w, WriteClass.ACTS), list(acts), 2)
    events = events + d.encounter(mint_token(w, WriteClass.ACTS), events, 2)
    w.log.extend(events)
    return events


def test_a_fought_field_costs_the_loser_its_bodies_and_so_its_next_army():
    """THE CASUALTY LOOP, through the real fold: no write of the army Record, yet the side that lost fields fewer
    troops next time, by exactly its cohort's body fraction. The winner's cohort is untouched."""
    # two plain lines: a held shield wall against a balanced line can end with nobody having closed (no casualties)
    w, scale = _world(defender_role=None)
    others = {p: w.persons[p].body for p in set(world_q.mustered(w, ORIGIN, ATTACKER) + world_q.mustered(w, TARGET, DEFENDER))
              if p not in (CA, CD)}
    assert len(others) >= 3, "vacuous without bystanders mustered beside the two cohorts"
    events = _fold(w, _march_act())
    kinds = {e.kind for e in events}
    assert kinds & {"field.won", "field.lost", "field.drawn"}, sorted(kinds)
    bodies = {CA: w.persons[CA].body if CA in w.persons else 0, CD: w.persons[CD].body if CD in w.persons else 0}
    hurt = [c for c, b in bodies.items() if b < scale]
    # B17.01: two plain lines of 120 that neither routed nor conceded are a `Drawn` field, which costs BOTH sides their own share
    # (a won or lost one costs the loser, and the winner its own share too); the claim is per side that bled
    assert hurt, ("somebody bleeds", bodies)
    for loser, rid in ((c, "army_a" if c == CA else "army_d") for c in hurt):
        assert w.records[rid].subject_matter == _army(ATTACKER if loser == CA else DEFENDER, loser,
                                                             role=None), (
            "the fight must not rewrite the Record")
        if bodies[loser] > 0:
            oob = _input(w).orders_of_battle[0 if loser == CA else 1]
            assert abs(_troops(oob) - 120 * bodies[loser] / scale) < 1e-6, (_troops(oob), bodies)
        else:
            assert _input(w).orders_of_battle[0 if loser == CA else 1] is None

    # WHO BLEEDS IS WHO FOUGHT: the people mustered beside the cohorts, in neither army, are not scaled by a fight
    # they were not in. (They were, before `parties["fielded"]`: the headcount path writes every mustered loser.)
    assert {p: w.persons[p].body for p in others if p in w.persons} == others, "a bystander was hurt by the fight"


# ─── B19.06 (27C-1): every named draw that exists is traced ──────────────────────────────────────────────────

def _obeying_army():
    from modules.mass_battle.hierarchy.units import Army, Unit
    from systems.mass_battle.sim.engine import Order
    unit = Unit(shape="Line", troop_type="infantry", tier=2, starting_position=(25, 5), advance_dir=1, stance="balanced",
                unit_type="melee", orders=(Order(trigger="tick:3", behavior={"stance": "hold"}),))
    unit.name = "post"
    return Army(name="obey", faction="A", power=4, command=4, discipline=5, discipline_start=5, morale=6, morale_start=6,
                units=[unit])


def test_draw_trace_names_each_draw_site_that_fired(monkeypatch):
    """Inside `tracing()` each draw the field makes at a site the fiction names leaves one `cat == 'draw'` event carrying a unit,
    a kind and a band: the obedience draw (`obey`), the recall (`recall`), the feint's recognition (`feint`), the pursuit blow
    (`pursuit`). A draw with no unit or no kind is the failure (27_MB_C gate 2); outside `tracing()` nothing is recorded."""
    from modules.mass_battle import config as mb_config, rngsource
    from modules.mass_battle import orchestration as orch
    from modules.mass_battle.core.contact import check_orders
    from modules.mass_battle.resolution import tracing

    monkeypatch.setitem(mb_config.ORDER_OBEY, "arm", "on")
    monkeypatch.setattr(orch, "MB_FEIGNED_RETREAT", True)
    pursuer = SimpleNamespace(name="chasers", faction="B", speed="Fast", routed=False, disordered=False, power=2, command=4,
                              discipline=4, overextended=False, commander=None, obey_pool_add=0, obey_pool_floor=0, obey_task=0.0)
    routing = SimpleNamespace(name="fleers", faction="A", speed="Slow", routed=True, dr=0, feigned=True)
    # B19.58: the chase is the contact draw of a built mounted unit on a built routed army (it reads their cells, not a stub's)
    from modules.mass_battle.armies import build_army
    chaser = build_army([{"troop_type": "cavalry", "shape": "Line", "tier": 2}], "chasers", "B")
    fleers = build_army([{"troop_type": "levy", "shape": "Line", "tier": 2}], "fleers", "A")
    fleers.routed = True

    def fire():
        with rngsource.using(draw.seeded(draw.H2("b19_06", 1))):
            check_orders(_obeying_army(), 3, [])
            orch.recall_check(pursuer)
            orch.resolve_feigned_retreat(pursuer, routing)
            orch.pursuit_damage(chaser, chaser.units[0], fleers)

    with tracing() as events:
        fire()
    draws = [e for e in events if e["cat"] == "draw"]
    assert {e["kind"] for e in draws} >= {"obey", "recall", "feint", "pursuit"}, draws
    for e in draws:
        assert e.get("unit") and e.get("kind") and e.get("band") and "side" in e and "tick" in e, e
    assert next(e for e in draws if e["kind"] == "obey")["unit"] == "post"
    fire()   # outside tracing(): the call is a no-op, nothing is recorded anywhere
    assert [e for e in events if e["cat"] == "draw"] == draws


# ─── B20.03 (MGR §4): A COMMANDER'S ACTION AT EACH WINDOW OF THE SAME CALL ────────────────────────────────────

def _window_record():
    """A hand-built field of two one-person headcount sides on open ground, the smallest that reaches a window (the first phase
    boundary of its one bout): `resolve_field` called as the module's entry is, with no `World` built."""
    import yaml
    from engine.season.data import files
    from engine.season.queries.inputs import MassBattleInput
    with open(files.GEOGRAPHY_YAML, encoding="utf-8") as f:
        geo = yaml.safe_load(f)
    return MassBattleInput(weights=((1.0,), (1.0,)), territory=None, fort_level=0.0, stances=(0.0, 0.0), walls_dr=None,
                           origin=None, loyalties=(0.0, 0.0), loyalty_gain=0, geography=geo, condition_scale=100,
                           members=(("a",), ("b",)))


def test_none_decider_equals_no_decider():
    """MGR gate 1: seeds 0 to 199 on a field, `decide=None` and a decider that always returns `none` give an equal outcome AND an equal
    count of draws from `rng` (`Draw.n`: a decider that drew from the field's stream would move it). The decider is handed a view at
    every window it is reached at, so the loop asserts that a window was reached, and that it asserted."""
    from modules.mass_battle.massbattle import CommanderAction, FieldWindowView, resolve_field
    inp, checked, windows = _window_record(), 0, 0
    for seed in range(200):
        base_rng = draw.seeded(draw.H2("b20_03", seed))
        base = resolve_field(inp, base_rng)
        seen = []

        def decide(view, seen=seen):
            seen.append(view)
            return CommanderAction("none")

        rng = draw.seeded(draw.H2("b20_03", seed))
        got = resolve_field(inp, rng, decide=decide)
        assert got == base, f"seed {seed}: a decider answering `none` moved the outcome"
        assert rng.n == base_rng.n, f"seed {seed}: a decider answering `none` changed the draws taken from rng"
        assert all(isinstance(v, FieldWindowView) for v in seen)
        windows += len(seen)
        checked += 1
    assert checked >= 200
    assert windows >= 200, f"the decider was handed {windows} views in 200 fields: no window was reached"


def test_a_window_view_holds_no_unit_object():
    """MGR §4 / gate 7's spirit at the view: what a decider is handed is plain values. Every element of `FieldWindowView.units` is a tuple of
    str / int / float / bool / None, `signals_fired` a tuple of str, and the view names the side it is for and the window it is at (1-based);
    the decider is called once for each side at each window, each handed its own side's units only."""
    from modules.mass_battle.massbattle import CommanderAction, resolve_field
    plain = (str, int, float, bool, type(None))
    views = []

    def decide(view):
        views.append(view)
        return CommanderAction("none")

    resolve_field(_window_record(), draw.seeded(draw.H2("b20_03", 0)), decide=decide)
    assert views and {v.side for v in views} == {"A", "B"}
    assert sorted({v.window for v in views}) == list(range(1, max(v.window for v in views) + 1)) and views[0].window == 1
    checked = 0
    for view in views:
        assert isinstance(view.signals_fired, tuple) and all(isinstance(s, str) for s in view.signals_fired)
        assert view.units and isinstance(view.units, tuple)
        for row in view.units:
            assert type(row) is tuple and len(row) == 6, row
            assert all(type(v) in plain for v in row), f"a view row holds a non-plain value: {row!r}"
            checked += 1
    assert checked >= 2


# ─── B20.04 (MGR §5): THE INTERVENTIONS LIST -- THE COMMANDED BATTLE REPLAYED WITH NO DECIDER ─────────────────

def test_replay_from_interventions_is_identical():
    """MGR gate 2: a scripted decider (side A fires a signal at window 1; side B orders its unit to `hold` at window 2) gives an outcome that differs
    from the delegated control at some seed, and feeding the `interventions` it returned back with no decider gives an outcome equal field by field
    (and an equal count of draws from `rng`) at every one of the 200 seeds. The loop asserts that it asserted: every replay compares all of
    `FieldOutcome`'s fields, and the scripted actions were taken."""
    import dataclasses
    from dataclasses import replace
    from modules.mass_battle.massbattle import CommanderAction, resolve_field
    inp, checked, differed, taken = _window_record(), 0, 0, 0

    def decide(view):
        if view.side == "A" and view.window == 1:
            return CommanderAction("signal", arg="go")
        if view.side == "B" and view.window == 2:
            return CommanderAction("order", unit=view.units[0][0], arg={"stance": "hold"})
        return CommanderAction("none")

    for seed in range(200):
        key = draw.H2("b20_04", seed)
        control = resolve_field(inp, draw.seeded(key))
        assert control.interventions == (), f"seed {seed}: the delegated field reported an intervention"
        cmd_rng = draw.seeded(key)
        cmd = resolve_field(inp, cmd_rng, decide=decide)
        assert [(s, w, a.kind) for s, w, a in cmd.interventions] == [("A", 1, "signal"), ("B", 2, "order")], cmd.interventions
        rep_rng = draw.seeded(key)
        rep = resolve_field(replace(inp, interventions=cmd.interventions), rep_rng)
        for f in dataclasses.fields(cmd):
            assert getattr(rep, f.name) == getattr(cmd, f.name), f"seed {seed}: replay differs in FieldOutcome.{f.name}"
        assert rep_rng.n == cmd_rng.n, f"seed {seed}: replay took {rep_rng.n} draws, the commanded field {cmd_rng.n}"
        differed += cmd != control
        taken += len(cmd.interventions)
        checked += 1
    assert checked >= 200
    assert taken >= 400, f"the scripted decider took {taken} actions in 200 fields"
    assert differed > 0, "the scripted decider's outcome never differed from the delegated control: the replay compared two equal fields"

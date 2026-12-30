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
from engine.season.tests._dispatch_realm import armyless_fixtures
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.loop.effects_combat import marked_ceiling
from engine.season.manifest.registrar import MODULE_ENTRIES
from engine.season.queries import world_q
from engine.season.seam.wrappers.mass_battle import field_input, resolve
from engine.season.state.carriers import Act, Record, Tenure
from engine.season.tests._before_walls import before_the_walls, rest_away  # noqa: F401 -- a march from before the town's people held its walls (v19 TOWN WALLS)
from engine.season.tests._march_road import comes_up

ACTOR, SEAT, ORIGIN, TARGET = "p_npc_036", "off_royal_marshal", "set_s_001", "set_s_036"
ATTACKER, DEFENDER = "fac_valorsmark", "fac_church_of_solmund"
CA, CD = "c_att", "c_def"


@pytest.fixture(autouse=True)
def _body_loop_arm(monkeypatch):
    """This file reads the BODY loop (`march` scales the losers' bodies and the next field is smaller by it, ED-IN-0306 phase 3), which is the `aftermath.recuperation: off` control: shipped on (B98.53) the loss is
    written on the army row instead (`test_march.py` reads that arm)."""
    from engine.substrate import troops
    monkeypatch.setattr(troops, "AFTERMATH", {**troops.AFTERMATH, "recuperation": "off"})


@pytest.fixture(autouse=True, scope="module")
def _module_entries_registered():
    SeasonDriver(build_realm(0))


def _army(faction, cohort, troop_type="heavy_infantry", n=120, role=None, **order):
    from modules.mass_battle import armyrecord as A
    r = A.raised(A.new(faction), cohort, troop_type, n)
    r = A.assign(A.form(r, "wall", troop_type, role=role), "wall", cohort, n)
    return A.order(r, "wall", **order) if order else r


def _world(attacker_army=True, defender_army=True, defender_role="ShieldWall"):
    w = build_realm(0, fixtures=armyless_fixtures())     # B22.33: the realm holds armies; this world plants its own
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


@pytest.mark.usefixtures("before_the_walls")
def test_each_side_with_an_army_record_fights_as_that_records_order_of_battle():
    w, _ = _world()
    rest_away(w, CA, CD)          # v19: a cohort's men left at home stand beside its army; these read the army's own unit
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


@pytest.mark.usefixtures("before_the_walls")
def test_troops_on_the_field_are_the_cohorts_body_fraction_of_its_assignment():
    w, scale = _world()
    rest_away(w, CA, CD)          # v19: only the army's own men are on the field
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


@pytest.mark.usefixtures("before_the_walls")
def test_the_provider_names_each_sides_faction_and_the_entry_receives_both_orders(monkeypatch):
    from engine.season.seam.wrappers import mass_battle as MB
    seen = []
    real = MODULE_ENTRIES["mass_battle.resolve_field"]

    def fn(inp, rng, **kw):
        seen.append(inp.orders_of_battle)
        return real.fn(inp, rng, **kw)
    monkeypatch.setattr(MB, "entry_for", lambda prize, module: (SimpleNamespace(fn=fn), None))
    w, _ = _world()
    rest_away(w, CA, CD)          # v19: only the army's own men are on the field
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
    events = events + comes_up(w, d)
    w.log.extend(events)
    return events


@pytest.mark.usefixtures("before_the_walls")
def test_a_fought_field_costs_the_loser_its_bodies_and_so_its_next_army():
    """THE CASUALTY LOOP, through the real fold: no write of the army Record, yet the side that lost fields fewer
    troops next time, by exactly its cohort's body fraction. The winner's cohort is untouched."""
    # two plain lines: a held shield wall against a balanced line can end with nobody having closed (no casualties)
    w, scale = _world(defender_role=None)
    rest_away(w, CA, CD)          # v19: only the army's own men are on the field
    beside = {side: set(world_q.mustered(w, *where)) - {CA, CD} for side, where in (("field.lost", (ORIGIN, ATTACKER)), ("field.won", (TARGET, DEFENDER)))}
    others = {p: w.persons[p].body for people in beside.values() for p in people}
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
        # but for what every unit that fought carries away: the day, how tired it ended, and that it is raw no longer (v19 DRILL, TIRED AND HUNGRY)
        now, was = w.records[rid].subject_matter, _army(ATTACKER if loser == CA else DEFENDER, loser, role=None)
        assert all(u["last_field"][0] == w.tick and u.get("drill", 0) == 0 for u in now["units"]) and all(u["drill"] == -1 for u in was["units"])
        bare = lambda r: {**r, "units": tuple({k: v for k, v in u.items() if k not in ("last_field", "drill", "drilled")} for u in r["units"])}
        assert bare(now) == bare(was), (
            "the fight must not rewrite the Record")
        if bodies[loser] > 0:
            oob = _input(w).orders_of_battle[0 if loser == CA else 1]
            assert abs(_troops(oob) - 120 * bodies[loser] / scale) < 1e-6, (_troops(oob), bodies)
        else:
            assert _input(w).orders_of_battle[0 if loser == CA else 1] is None

    # WHO BLEEDS IS WHO FOUGHT: the people mustered beside the cohorts, in neither army, are not scaled by a fight
    # they were not in. (They were, before `parties["fielded"]`: the headcount path writes every mustered loser.) A person of name on the
    # beaten side makes his own roll to get away (`effects_combat`, WOUNDS) and may come off one step worse, never cut by the troops' share.
    beaten = {p for kind, people in beside.items() if kind in kinds for p in people}
    floors = w.fixtures.get("band_floors")["body"].values()
    after = {p: w.persons[p].body for p in others if p in w.persons}
    assert after.keys() == others.keys() and all(
        b == others[p] or (p in beaten and b == marked_ceiling(others[p], floors)) for p, b in after.items()), ("a bystander was hurt by the fight", after)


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


# ─── B20.23 (27C-1, the report half): the field's report lists the named draws ───────────────────────────────

def test_report_draws_lists_every_named_draw_that_fired(monkeypatch):
    """GAME STATE · lane mass_battle. 27C-1: `FieldOutcome.report.draws` is every `draw` event the field's own trace holds, in the order
    it fell, `(bout, tick, side, unit, kind, band)` (the bout the draw fell in, then the five of the trace event). The field is one person
    a side on open ground at four bouts, seeds 0 to 23 (0.1 s each): panic, tired men asked to stand and the rally fall in it, some in a bout after the
    first. Read against an enclosing `tracing()` block, which the field's own block hands its events to on close (B20.05), so the report
    is compared with the engine's trace and not with itself. Control: with the stand's draws off, some of the same fields for one bout draw nothing, and report `()`.
    `report.minutes` is `bouts x deployment.scale.bout_minutes` (26 §3's duration line)."""
    import dataclasses
    from modules.mass_battle.massbattle import resolve_field
    from modules.mass_battle.resolution import tracing
    from modules.mass_battle.troop_types import table
    inp, minutes = dataclasses.replace(_window_record(), max_bouts=4), table.deployment()["scale"]["bout_minutes"]
    kinds, later, listed = set(), 0, 0
    for seed in range(24):
        with tracing() as events:
            out = resolve_field(inp, draw.seeded(draw.H2("b20_23", seed)))
        fired = [(e["tick"], e["side"], e["unit"], e["kind"], e["band"]) for e in events if e["cat"] == "draw"]
        assert [d[1:] for d in out.report.draws] == fired, (seed, out.report.draws, fired)
        bouts = [d[0] for d in out.report.draws]
        assert bouts == sorted(bouts) and all(1 <= b <= out.bouts for b in bouts), (seed, out.bouts, bouts)
        assert out.report.minutes == out.bouts * minutes, (seed, out.bouts, out.report.minutes)
        kinds |= {d[4] for d in out.report.draws}
        later += sum(b > 1 for b in bouts)
        listed += len(fired)
    assert listed >= 15 and later >= 3 and kinds >= {"panic", "spent", "rally"}, (listed, later, kinds)
    from modules.mass_battle import config
    monkeypatch.setitem(config.STAND, "arm", "off")
    quiet = [resolve_field(_window_record(), draw.seeded(draw.H2("b20_23", seed))).report.draws for seed in range(24)]
    assert () in quiet, "control: no field drew nothing"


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
                           origin=None, geography=geo, condition_scale=100,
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
            assert type(row) is tuple and len(row) == 9, row    # B20.16: + reach_steps, steady, officer_pool
            assert all(type(v) in plain for v in row), f"a view row holds a non-plain value: {row!r}"
            checked += 1
    assert checked >= 2


# ─── B20.04 (MGR §5): THE INTERVENTIONS LIST -- THE COMMANDED BATTLE REPLAYED WITH NO DECIDER ─────────────────

def test_replay_from_interventions_is_identical():
    """MGR gate 2: a scripted decider (side A fires a signal at window 1; side B orders its unit to `hold` at window 2) gives an outcome that differs
    from the delegated control at some seed, and feeding the `interventions` it returned back with no decider gives an outcome equal field by field
    (and an equal count of draws from `rng`) at every one of 200 seeds whose field reaches window 2, which at least 190 must. The loop asserts that it asserted: every replay compares all of
    `FieldOutcome`'s fields, and the scripted actions were taken."""
    import dataclasses
    from dataclasses import replace
    from modules.mass_battle.massbattle import CommanderAction, resolve_field
    inp, checked, differed, taken = _wing_field(), 0, 0, 0       # heavy foot, three units a side: nearly every field lasts to window 2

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
        if len(cmd.interventions) < 2:
            continue                                             # over before its second pause: nothing was ordered there to replay
        assert [(s, w, a.kind) for s, w, a in cmd.interventions] == [("A", 1, "signal"), ("B", 2, "order")], cmd.interventions
        rep_rng = draw.seeded(key)
        rep = resolve_field(replace(inp, interventions=cmd.interventions), rep_rng)
        for f in dataclasses.fields(cmd):
            assert getattr(rep, f.name) == getattr(cmd, f.name), f"seed {seed}: replay differs in FieldOutcome.{f.name}"
        assert rep_rng.n == cmd_rng.n, f"seed {seed}: replay took {rep_rng.n} draws, the commanded field {cmd_rng.n}"
        differed += cmd != control
        taken += len(cmd.interventions)
        checked += 1
    assert checked >= 190, f"only {checked} of 200 fields reached their second pause"
    assert taken == 2 * checked, f"the scripted decider took {taken} actions in 200 fields"
    assert differed > 0, "the scripted decider's outcome never differed from the delegated control: the replay compared two equal fields"


# ─── B20.16 (27D-2): WHAT A COMMANDER IS SHOWN AT A WINDOW ───────────────────────────────────────────────────
# Lane: mass_battle (this file, the field's own entry `resolve_field`, and `field_input` for the host half). Class: game state throughout:
# each test reads the view a decider is handed, or the outcome the field returns, off a field the module runs.

_A_NAMES, _B_NAMES = ("van", "centre", "reserve"), ("b_left", "b_right", "b_rear")


def _wing_field(officer_pools=((), ()), officers=(), bouts=1):
    """Two three-unit orders of battle on open ground (side A's `van`, `centre`, `reserve`, side B's `b_left`, `b_right`, `b_rear`: the names are
    distinct so a view that held an enemy unit could be told by its name), the module's entry called as the host calls it. `officers` names the
    units of side A that carry an officer's `CommandRecord` (true score 3); `officer_pools` is the input's believed pools."""
    from dataclasses import replace
    import yaml
    from engine.season.data import files
    from engine.season.queries.inputs import CommandRecord, MassBattleInput
    from modules.mass_battle.massbattle import OrderOfBattle, UnitRow
    with open(files.GEOGRAPHY_YAML, encoding="utf-8") as f:
        geo = yaml.safe_load(f)
    inp = MassBattleInput(weights=((1.0,), (1.0,)), territory=None, fort_level=0.0, stances=(0.0, 0.0), walls_dr=None, origin=None,
                          geography=geo, condition_scale=100, members=(("a",), ("b",)),
                          max_bouts=bouts, officer_pools=officer_pools)
    rec = CommandRecord("p_officer", 3, 0, 0.0, None, ())
    posts = ("centre", "left", "reserve"), ("left", "right", "reserve")      # the third of each stands two rows back, out of the first clash
    held = {"reserve": "hold"}      # and is told to stand there: a unit that waits behind friends goes round them
    rows = tuple(UnitRow(n, "heavy_infantry", 300.0, officer=rec if n in officers else None, post=p, posture=held.get(p)) for n, p in zip(_A_NAMES, posts[0]))
    return replace(inp, orders_of_battle=(OrderOfBattle(rows),
                                          OrderOfBattle(tuple(UnitRow(n, "heavy_infantry", 300.0, post=p, posture=held.get(p)) for n, p in zip(_B_NAMES, posts[1])))))


def test_the_window_view_shows_no_enemy_unit_out_of_contact(monkeypatch):
    """Gate 5 (27D). Every view a decider is handed holds the nine fields of exactly its own side's units, in unit order, and no enemy unit's name
    anywhere; `in_contact` is the contact the engine found at that window (`find_contacts`, read off the call the window made), no more and no less.
    The loop asserts that it asserted: some window has an enemy unit out of contact (so the claim has something to exclude) and some own unit in
    contact (so `in_contact` is not all False). FALSIFIER, run once: a view that held the enemy's units adds rows named `b_*` to side A's and the
    first assertion fails on the first view. 200 fields, about 12 s."""
    from modules.mass_battle import massbattle as MBT
    from modules.mass_battle.massbattle import CommanderAction, resolve_field
    inp = _wing_field()
    truth, armies = {}, {}
    real = MBT.find_contacts

    def spy(unit_a, unit_b):
        pairs = real(unit_a, unit_b)
        for side, army, key in (("A", unit_a, "atom_a"), ("B", unit_b, "atom_b")):
            hit = {id(p[key]) for p in pairs}
            truth[side] = {label for label, u in zip(MBT._unit_labels(army), army.units) if id(u) in hit}
        armies["A"], armies["B"] = unit_a, unit_b
        return pairs

    monkeypatch.setattr(MBT, "find_contacts", spy)
    own, foe = {"A": set(_A_NAMES), "B": set(_B_NAMES)}, {"A": set(_B_NAMES), "B": set(_A_NAMES)}
    stats = dict(views=0, in_contact=0, foe_out_of_contact=0)

    def decide(view):
        assert [row[0] for row in view.units] == [n for n in (_A_NAMES if view.side == "A" else _B_NAMES)], view.units
        assert all(len(row) == 9 for row in view.units), view.units
        shown = repr(view)
        assert not any(name in shown for name in foe[view.side]), f"an enemy unit is in {view.side}'s view: {view}"
        assert {row[0] for row in view.units if row[3]} == truth[view.side], (view.units, truth[view.side])
        stats["views"] += 1
        stats["in_contact"] += sum(1 for row in view.units if row[3])
        stats["foe_out_of_contact"] += len(foe[view.side] - truth["B" if view.side == "A" else "A"])
        return CommanderAction("none")

    for seed in range(200):
        resolve_field(inp, draw.seeded(draw.H2("b20_16_view", seed)), decide=decide)
    assert stats["views"] >= 400, stats
    assert stats["in_contact"] > 0 and stats["foe_out_of_contact"] > 0, stats


def test_no_decider_and_no_orders_is_todays_field():
    """Gate 6 (27D), the control. `test_none_decider_equals_no_decider` holds a decider answering `none` equal to none at 200 seeds on a field with
    no believed pool; this holds what B20.16 adds to that. The same three-unit field with believed officer pools on its input and officers on the
    units: with NO decider the outcome and the draws taken from the field's stream equal those of the field without the pools (the pools are read
    only to build a view, which is built only for a decider); with a decider that reads them and answers `none`, equal again, and the decider WAS
    handed a non-None pool (so the pools were there to move something). A `signal` carrying `reasons` comes back in `FieldOutcome.interventions` with
    those reasons untouched and takes the same draws as the same signal without them. 60 seeds (each of the five fields a seed runs costs about 0.06 s)."""
    from dataclasses import replace
    from modules.mass_battle.massbattle import CommanderAction, resolve_field
    bare = _wing_field(officers=("van", "centre"))
    pooled = replace(bare, officer_pools=((("van", 7), ("centre", None)), ()))
    why = ("the line is not yet closed", ("odds", 0.4))
    seen, signals = [], 0

    def reads(view):
        seen.extend(row[8] for row in view.units if view.side == "A")
        return CommanderAction("none")

    def signal(reasons):
        return lambda view: CommanderAction("signal", arg="go", reasons=reasons) if view.side == "A" and view.window == 1 else None

    for seed in range(60):
        key = draw.H2("b20_16_control", seed)
        rng_bare, rng_pooled, rng_read = (draw.seeded(key) for _ in range(3))
        base = resolve_field(bare, rng_bare)
        assert resolve_field(pooled, rng_pooled) == base and rng_pooled.n == rng_bare.n, f"seed {seed}: a believed pool moved a field with no decider"
        assert resolve_field(pooled, rng_read, decide=reads) == base and rng_read.n == rng_bare.n, f"seed {seed}: reading the pools moved the field"
        rng_with, rng_without = draw.seeded(key), draw.seeded(key)
        with_why = resolve_field(pooled, rng_with, decide=signal(why))
        without = resolve_field(pooled, rng_without, decide=signal(()))
        assert [a.reasons for _s, _w, a in with_why.interventions] == [why] and [a.reasons for _s, _w, a in without.interventions] == [()], seed
        assert replace(with_why, interventions=()) == replace(without, interventions=()) and rng_with.n == rng_without.n, f"seed {seed}: reasons moved the field"
        signals += 1
    assert signals >= 60 and 7 in seen, "no decider was handed the believed pool"


@pytest.mark.usefixtures("before_the_walls")
def test_officer_pool_is_believed_or_unknown():
    """D-42 / 7b-16. The view's `officer_pool` is the value the host handed in beside the officer's `CommandRecord`: a unit whose officer the commander
    holds no claim of shows `None`, a unit with a claim shows the claim's value (a false one included), and the officer's TRUE score (3 here, on the
    record the module holds) is shown nowhere. Then the host half, `field_input` on a built world: the commander's own claim about his officer (a
    `capability:command` claim in HIS ledger) becomes the pool the rule `pool_of` gives it on the field's own addition and floor; no claim reads `None`;
    a claim another person holds reads `None`; a side with no officer hands nothing. Last, the whole chain: a field run on that input shows the
    decider the believed pool of the officer, not his true one."""
    from engine.dice_engine.sigma_leverage import pool_of
    from engine.season.queries.person_q import CAPABILITY_CLAIM
    from engine.season.seam.wrappers import mass_battle as MB
    from engine.season.state.carriers import Claim
    from modules.mass_battle import armyrecord as A
    from modules.mass_battle.massbattle import CommanderAction, resolve_field
    # the module's half: it copies what it is handed
    views = {}

    def decide(view):
        views.setdefault(view.side, {r[0]: r[8] for r in view.units})
        return CommanderAction("none")

    for pools in (((("van", 7),), ()), ((), ())):
        views.clear()
        resolve_field(_wing_field(officer_pools=pools, officers=("van", "centre")), draw.seeded(draw.H2("b20_16_pool", 1)), decide=decide)
        assert views["A"] == {"van": 7 if pools[0] else None, "centre": None, "reserve": None}, views
        assert set(views["B"].values()) == {None}, "side A's believed pools reached side B's view"
    # the host's half
    w, _ = _world()
    rest_away(w, CA, CD)          # v19: only the army's own unit is shown
    commander = world_q.hold_force(w, "army_a").subject
    officer = next(p for p in world_q.members(w, ATTACKER) if p != commander and p in w.persons and p != CA)
    bystander = next(p for p in world_q.members(w, DEFENDER) if p in w.persons)
    w.records["army_a"].subject_matter = A.order(w.records["army_a"].subject_matter, "wall", officer=officer)
    row = w.records["army_a"].subject_matter                                         # ten times the men at the wall: the field outlasts its first window
    row["units"] = tuple({**u, "assigned": tuple((c, 10 * n) for c, n in u["assigned"])} for u in row["units"])
    true = MB.command_record(w, officer).score

    def claim(holder, value):
        w.persons[holder].ledger.append(Claim("c_" + holder, holder, officer, CAPABILITY_CLAIM + "command", value, w.tick, "firsthand", 3, "own"))

    inp = _input(w)
    assert inp.officer_pools == ((("wall", None),), ()), "no claim held: the officer is unknown to him"
    false = true + 3
    claim(bystander, false)                                                         # a claim the commander does not hold is not his
    assert _input(w).officer_pools == ((("wall", None),), ()), "another person's claim reached the commander's view"
    claim(commander, false)
    inp = _input(w)
    assert inp.officer_pools == ((("wall", pool_of(false, 0, inp.pool_add, inp.pool_floor)),), ()), inp.officer_pools
    assert pool_of(false, 0, inp.pool_add, inp.pool_floor) != pool_of(true, 0, inp.pool_add, inp.pool_floor), "vacuous: the false claim is the true score"
    shown = []
    resolve_field(inp, draw.seeded(draw.H2("b20_16_chain", 1)),
                  decide=lambda v: shown.extend(r[8] for r in v.units if v.side == "A") or CommanderAction("none"))
    assert shown and set(shown) == {pool_of(false, 0, inp.pool_add, inp.pool_floor)}, shown


# ─── B20.19 (`IS-MB-03`): A COMMANDER NOBODY PLAYS, SERVED BY THE CHOOSER WITH NOTHING AUTHORED ───────────────

@pytest.mark.usefixtures("before_the_walls")
def test_a_chooser_served_commander_with_no_cell_is_the_delegated_battle(monkeypatch):
    """IS-MB-03's control: with `npc_decider_roles` naming the field's role and NOTHING authored (no `window_responses` row, no `commander_action` cell: the shipped state) each
    commander is the chooser's `make_decider` over his own interior, handed every window, and he answers `none` at all of them -- the battle is the delegated battle, field for
    field AND draw for draw, at 200 seeds (the one real march of this file's realm, drawn on 200 streams; 0.06 s a field, 25 s the two arms). The 200 is the plan's, and it is
    wider than the claim: one legal value draws nothing by construction (`test_a_single_legal_value_draws_nothing`), so the seeds are what let a decider that DID draw from the
    battle's stream (or answered anything but `none`) move some field's count or result. The loop asserts that it asserted, that the served arm was handed a decider and the
    delegated arm none, and that the served commanders were asked at every seed. The falsifier's other half (a row and a cell that DO move the battle) is
    `engine/season/tests/test_field_scene.py::test_two_commanders_opposed_on_one_axis_act_differently_at_a_window`. Game state: the provider's whole return and the stream's count.
    Lane: mass battle (`tests/valoria`)."""
    from engine.season.data import rosters
    from engine.season.seam.wrappers import mass_battle as MB
    assert rosters.WINDOW_RESPONSES == (), "the shipped table is empty: the control is the shipped state"
    role = "mass_battle.resolve_field"
    real = MODULE_ENTRIES[role]
    handed, asked = [], []

    def fn(inp, rng, **kw):
        handed.append("decide" in kw)
        if "decide" in kw:
            inner = kw["decide"]
            kw = dict(kw, decide=lambda view: asked.append(inner(view)) or asked[-1])
        return real.fn(inp, rng, **kw)
    monkeypatch.setattr(MB, "entry_for", lambda prize, module: (SimpleNamespace(fn=fn), None))
    w, _ = _world()
    act = _march_act()
    w.acts.append(act)
    attackers = world_q.mustered(w, ORIGIN, ATTACKER)
    shipped, served = w.fixtures, w.fixtures.sweep("npc_decider_roles", (role,))
    checked, windows = 0, 0
    for seed in range(200):
        key = draw.H2("b20_19", seed)
        rng_delegated, rng_served = draw.seeded(key), draw.seeded(key)
        w.fixtures = shipped
        delegated = resolve(w, attackers, [act.id], "a field", subject=DEFENDER, rung=TARGET, rng=rng_delegated)
        before = len(asked)
        w.fixtures = served
        auto = resolve(w, attackers, [act.id], "a field", subject=DEFENDER, rung=TARGET, rng=rng_served)
        assert delegated["status"] == "RESOLVED" and not delegated["result"].interventions
        assert auto == delegated, f"seed {seed}: a served commander with nothing authored moved the field"
        assert rng_served.n == rng_delegated.n, f"seed {seed}: the decider took {rng_served.n - rng_delegated.n} draws from the battle's stream"
        assert handed[-2:] == [False, True], f"seed {seed}: the delegated arm was handed a decider, or the served arm none"
        assert len(asked) > before and all(a is None for a in asked[before:]), f"seed {seed}: a served commander was not asked, or acted"
        windows += len(asked) - before
        checked += 1
    assert checked >= 200 and windows >= 200, (checked, windows)

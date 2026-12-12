"""Wires the mass-battle maneuver acceptance validators (envelop/sweep) into CI on BOTH movement
paths — the measurement instrument for the movement/pathing audit's fix plan (ED-1096/1097,
finding 1.4, fix-plan step 6).

Before this file: `validators.py`'s `Run:` docstring pinned only PER_CELL, leaving
FIELD_MOVEMENT/MB_NODE_COHESION at the ambient default. Since ED-1089 flipped that default ON,
every bare invocation of V-ENVELOP/V-SWEEP silently measured the DEAD node-path arm — the two
maneuver instructions ('envelop'/'sweep') were confirmed (this session) to exist only on the
legacy grid path — so past "Stage C.4 passed" / "the maneuver works" claims were true only of a
path nothing runs by default anymore. This file makes both arms explicit and checked:

  - test_*_grid: the LEGACY path, where the underlying mechanism is real. A genuine regression
    test — if this goes red, a real mechanic broke.
  - test_*_node: the LIVE default path Jordan actually watches (the workbench, traced battles).
    Landed RED first (xfail(strict=True), commit 50247b1) as the acceptance target for fix-plan
    step 7 (the waypoint primitive, hierarchy/units.py Unit._resolve_maneuver_goal). Step 7
    landed the same session and both flipped GREEN for real (not just "no longer erroring" --
    verified the xfail was hiding a real bug in v_envelop/v_sweep's own seeds/turns forwarding
    before trusting the green). Now real regression tests, same standing as the grid arm.

Toggled via validators._set_movement_path, which mutates the already-imported module-level
FIELD_MOVEMENT/MB_NODE_COHESION on hierarchy.units and orchestration at runtime (not the
import-time env-var read bat.py relies on) — no subprocess isolation needed, but the toggles ARE
real process-wide globals, so every test here restores them in a `finally` to avoid leaking node/
grid state into whatever test runs next in the same pytest session."""
import os
import sys


import pytest  # noqa: E402

from systems.mass_battle.sim import validators as _val  # noqa: E402
import modules.mass_battle.hierarchy.units as _hu  # noqa: E402
import modules.mass_battle.orchestration as _orch  # noqa: E402

# Lighter seed count than validators.py's own _SEEDS=20 default -- this is a CI acceptance gate
# (does the maneuver reach its goal at all), not the full aggregate-confidence battery a manual
# `python3 -m systems.mass_battle.sim.validators` run performs; keeps this file's runtime well inside
# tests/valoria's shared 5-minute CI budget (measured ~7s per path per validator locally).
_CI_SEEDS = 8


@pytest.fixture(autouse=True)
def _movement_toggles():
    # PER_CELL is a SEPARATE, additional gate the legacy advance_cells requires for 'envelop'/
    # 'sweep' to be reachable at all (hierarchy/units.py:897,925: `if PER_CELL and MB_ENVELOP_PATH
    # ...` / `if PER_CELL and MB_SWEEP ...`) -- distinct from FIELD_MOVEMENT/MB_NODE_COHESION
    # (which path), and read from the ambient process env at import time like they are, so it is
    # NOT set just by validators._set_movement_path('grid'). This test process's own pytest
    # environment does not set PER_CELL=1 (unlike validators.py's documented `Run:` line for a
    # manual script invocation), so force it here for the duration of every test in this file.
    #
    # [2026-07-02 adversarial-review finding, ED-MB-0001] MB_ENVELOP_PATH/MB_SWEEP were missing from
    # this save/restore set even though every test here (via v_envelop/v_sweep's on/off comparison)
    # mutates hierarchy.units' copies directly and always leaves them at False when a test function
    # returns (the off-arm runs last) -- contradicting this docstring's own claim to restore
    # everything. Added here so a future in-process test added later in this suite that constructs
    # a Unit with an 'envelop'/'sweep' instruction doesn't silently inherit a disabled maneuver
    # from whatever ran before it in the same pytest session -- exactly the class of silent-failure
    # this whole audit exists to catch.
    saved = {(mod, name): getattr(mod, name) for mod in (_hu, _orch)
             for name in ('FIELD_MOVEMENT', 'MB_NODE_COHESION', 'PER_CELL', 'MB_ENVELOP_PATH', 'MB_SWEEP')}
    _hu.PER_CELL = True
    try:
        yield
    finally:
        for (mod, name), val in saved.items():
            setattr(mod, name, val)


def test_envelop_reaches_rear_grid():
    """Regression: the legacy path's 'envelop' instruction still wraps a wide-placed detachment
    to the enemy's rear (V-ENVELOP, validators.py) -- the mechanism fix-plan step 7 ported to the
    live path, so this must keep working alongside it."""
    r = _val.v_envelop(path='grid')
    assert r.passed, f"V-ENVELOP (grid) regressed: measured={r.measured} expected={r.expected}"


def test_sweep_displaces_laterally_grid():
    """Regression: the legacy path's 'sweep' instruction still displaces a unit toward the enemy
    flank (V-SWEEP, validators.py)."""
    r = _val.v_sweep(path='grid')
    assert r.passed, f"V-SWEEP (grid) regressed: measured={r.measured} expected={r.expected}"


def test_sweep_displaces_laterally_node():
    """Acceptance: V-SWEEP on the LIVE default (node/field) path -- Unit._resolve_maneuver_goal/
    _sweep_goal (fix-plan step 7), same mechanism as the retired test_envelop_reaches_rear_node."""
    r = _val.v_sweep(path='node', seeds=_CI_SEEDS)
    assert r.passed, f"V-SWEEP (node) measured={r.measured} expected={r.expected}"


def test_hold_order_keeps_horse_in_hand_in_some_fields():
    """B19.59 gate 4 (`26_MASS_BATTLE_rout_pursuit_and_giving_ground` section 3), `stand.arm` as shipped (`on`): a wing of horse whose opposite
    unit breaks while the field goes on, with the standing order `enemy_broken: hold`, is in the fight at the next tick in some fields and has
    left it in others (the Discipline draw Ob 1: Success keeps it, Failure sends it after the runners); with `enemy_broken: pursue` it has
    left in ALL of them and the unit it chased shows `pursuit_lost` above zero (in most fields: the felling is a draw). Controls (the falsifier): horse with no order chases in all
    fields with no draw, foot with no order chases in none with no draw. Game state: the armies after `run_battle` and the dict it returns.
    Lane: mass_battle. Class: state and runtime."""
    from engine.dice_engine import draw
    from modules.mass_battle import rngsource
    from modules.mass_battle.armies import build_army
    from modules.mass_battle.resolution import tracing

    def field(k, tt, order=None):
        """The wing (A unit 0, Discipline 2) faces B unit 0 square (two units a side, so the columns coincide: with three on one side the wing
        straddled two of them once the deployment mirrored), which is broken from the first tick; B's army stands."""
        wing = {'troop_type': tt, 'shape': 'Line', 'tier': 3, 'discipline': 2}
        if order is not None:
            wing['orders'] = (_hu.Order('enemy_broken', order),)
        a = build_army([wing, {'troop_type': 'heavy_infantry', 'shape': 'Line', 'tier': 3}], 'A', 'A')
        b = build_army([{'troop_type': 'heavy_infantry', 'shape': 'Line', 'tier': 3} for _ in range(2)], 'B', 'B')
        b.units[0].set_morale(0.0)
        with rngsource.using(draw.seeded(draw.H2('b19_59', k))), tracing() as tr:
            ran = _orch.run_battle(a, b, max_ticks=3)
        return ran, a, b, [e for e in tr if e.get('cat') == 'draw' and e.get('kind') == 'chase']

    n = 60
    hold = [field(k, 'cavalry', {'stance': 'hold'}) for k in range(n)]
    pursue = [field(k, 'cavalry', {'instructions': ('pursue',)}) for k in range(n)]
    horse = [field(k, 'cavalry') for k in range(n)]
    foot = [field(k, 'heavy_infantry') for k in range(n)]
    left = lambda rows: sum(1 for ran, *_ in rows if ('A', 0) in ran['chased'])
    print(f"\nB19.59 wing left the fight, of {n} fields: hold {left(hold)}, pursue {left(pursue)}, horse no order {left(horse)}, foot no order {left(foot)}"
          f"; pursuit_lost on the chased unit (pursue): {sum(1 for _r, _a, b, _d in pursue if b.units[0].pursuit_lost > 0)} fields above zero, "
          f"mean {sum(b.units[0].pursuit_lost for _r, _a, b, _d in pursue) / n:.3f} men")
    assert sum(1 for ran, *_ in hold if ran['broke']) >= n, 'every field had the opposite unit break'
    assert 0 < left(hold) < n, 'hold: in hand in some fields, off after the runners in some'
    assert left(pursue) == n, 'pursue: gone in all'
    assert any(b.units[0].pursuit_lost > 0 for _r, _a, b, _d in pursue), 'the unit it chased lost men to the chase (a draw: zero in some fields)'
    assert all(b.units[1].pursuit_lost == 0 for _r, _a, b, _d in pursue), 'and only the unit it chased'
    assert left(horse) == n and left(foot) == 0, 'no order: horse chases, foot holds'
    assert all(not d for *_x, d in pursue + horse + foot), 'a chase with no draw to take: order pursue, or no order'
    assert all(len(d) >= 1 for *_x, d in hold), 'an order of hold is drawn'


# ─── B20.09 (MNV §2): TWO TRIGGERS, THREE BEHAVIOURS, THREE LULL ACTIONS ─────────────────────────────────────────
# `enemy_broken` and `in_lull` are the engine's trigger kinds; `pursue`, `reform` and `feign` the behaviours a unit row's standing order may name;
# `relieve`, `reform` and `commit` what a commander may do in a lull, the pause between two bouts of one field, each drawn as an order
# (`contact.give_order`) and legal in a lull only (`massbattle._apply_window_action`). Each block runs the module's own field (`resolve_field`) or the
# engine's own functions over armies it built; nothing reads a document. Lane: mass_battle (the file name); class: game state.

def _lull_field(a_rows, b_rows, bouts=2, entry=(1.0, 1.0), interventions=(), scale=100000):
    """Two orders of battle on open ground, at most `bouts` bouts, the module's entry called as the host calls it (`MassBattleInput` built by hand)."""
    from dataclasses import replace
    import yaml
    from engine.season.data import files
    from engine.season.queries.inputs import MassBattleInput
    from modules.mass_battle.massbattle import OrderOfBattle
    with open(files.GEOGRAPHY_YAML, encoding='utf-8') as f:
        geo = yaml.safe_load(f)
    inp = MassBattleInput(weights=((1.0,), (1.0,)), territory=None, fort_level=0.0, stances=(0.0, 0.0), walls_dr=None, origin=None, loyalties=(0.0, 0.0),
                          loyalty_gain=0, geography=geo, condition_scale=scale, members=(('a',), ('b',)), max_bouts=bouts, entry_stamina=entry,
                          interventions=interventions)
    return replace(inp, orders_of_battle=(OrderOfBattle(tuple(a_rows)), OrderOfBattle(tuple(b_rows))))


def _watch_lull_actions(monkeypatch, kinds):
    """Wrap `massbattle._apply_window_action` to record, for each action of `kinds` taken at a window, `(action, army, snapshot before, snapshot after)`,
    a snapshot being `{unit name: (centroid, column stamina share, eff_stance, instructions)}` read off the engine's own army."""
    from modules.mass_battle import massbattle as mb
    from modules.mass_battle.core.contact import _stamina_of
    seen, real = [], mb._apply_window_action

    def snap(army):
        return {u.name: (u.centroid(), _stamina_of(army, u), u.eff_stance, tuple(u.instructions)) for u in army.units}

    def watching(action, army, t, foe=None, lull=False):
        before = snap(army) if action.kind in kinds else None
        real(action, army, t, foe, lull)
        if before is not None:
            seen.append((action, army, before, snap(army)))

    monkeypatch.setattr(mb, '_apply_window_action', watching)
    return seen


_VAN_AND_SECOND = (('van', 'centre'), ('second', 'rear'))


def test_relieve_brings_the_fresher_unit_forward(monkeypatch):
    """MNV gate 5. A two-bout field whose van enters at a tenth of full stamina and whose second line enters fresh, side A holding both against one larger body:
    at the lull A's commander relieves the van by the second line. Read off the engine's own army at that call, in every field: the unit that comes forward
    reads higher column stamina than the one it replaced (the ledger is the men's, so neither reading moves), and the two have exchanged lines. Over the same
    40 seeds the next bout's loss on the post (side A's share, bout 1 being the same draws in both arms) differs from the unrelieved control by more than the
    control's spread (the control is the unrelieved field, same seeds). Lane: mass_battle. Class: game state. Runtime: about 11 s."""
    import statistics
    from engine.dice_engine import draw
    from modules.mass_battle.massbattle import CommanderAction, UnitRow, resolve_field
    seen = _watch_lull_actions(monkeypatch, ('relieve',))
    rows_a = tuple(UnitRow(n, 'heavy_infantry', 300.0, post=p) for n, p in _VAN_AND_SECOND)
    rows_b = (UnitRow('foe', 'heavy_infantry', 900.0),)
    relieve = ('A', 3, CommanderAction('relieve', unit='second', arg='van'))     # window 3: the two inside bout 1 are 1 and 2, the lull is the third
    relieved, control = [], []
    for seed in range(40):
        key = draw.H2('b20_09_relieve', seed)
        got = resolve_field(_lull_field(rows_a, rows_b, entry=((0.1, 1.0), 1.0), interventions=(relieve,)), draw.seeded(key))
        ctrl = resolve_field(_lull_field(rows_a, rows_b, entry=((0.1, 1.0), 1.0)), draw.seeded(key))
        assert got.bouts == ctrl.bouts == 2 and got.interventions == (relieve,) and ctrl.interventions == (), (seed, got.bouts, ctrl.bouts)
        relieved.append(got.attacker.share)
        control.append(ctrl.attacker.share)
    assert len(seen) == 40, f"the relief was taken in {len(seen)} of 40 fields"
    checked = 0
    for _action, _army, before, after in seen:
        (van_pos, van_sta, *_v), (second_pos, second_sta, *_s) = before['van'], before['second']
        assert second_sta > van_sta, "the second line was the fresher"
        assert after['van'][0] == pytest.approx(second_pos) and after['second'][0] == pytest.approx(van_pos), "the two exchanged lines"
        assert after['van'][1] == van_sta and after['second'][1] == second_sta, "a relief moves the men and nothing else: stamina is theirs wherever they stand"
        checked += 1
    assert checked >= 40
    spread = statistics.pstdev(control)
    gap = abs(statistics.mean(relieved) - statistics.mean(control))
    assert gap > spread > 0, f"relief moved side A's share by {gap:.1f} of 100000, the control's spread is {spread:.1f}"
    print(f"B20.09 gate 5, n 40: relieved {statistics.mean(relieved):.1f}, control {statistics.mean(control):.1f}, control spread {spread:.1f}")


def test_enemy_broken_and_in_lull_fire():
    """The two triggers fire where they are tested. `in_lull`: a unit row `(in_lull, {stance: hold})` fires in the lull of a two-bout field (the report names it
    at tick 0, once) and never in a field of one bout, which has no lull; and in the lull's own call to `check_orders` only an `in_lull` order is read (a unit
    whose queue starts with an `immediate` order keeps it). `enemy_broken`: the behaviour `pursue: false` is the hold the instruction spelled `stance: hold`
    and `pursue: true` the pursuit the instruction `pursue` spelled, field for field over 20 fields (the units that left the fight, the draws taken), and a
    wing ordered `pursue: false` stays in hand in some of them and leaves in others; `pursue` on any other trigger is refused by name."""
    from engine.dice_engine import draw
    from modules.mass_battle import rngsource
    from modules.mass_battle.armies import build_army
    from modules.mass_battle.core.contact import check_orders
    from modules.mass_battle.hierarchy.units import Order
    from modules.mass_battle.massbattle import UnitRow, resolve_field
    from modules.mass_battle.orderofbattle import OrderOfBattle, build_unit, validate_standing_orders
    from modules.mass_battle.resolution import tracing
    rows = (UnitRow('van', 'heavy_infantry', 300.0, standing_orders=(('in_lull', {'stance': 'hold'}),)),)
    foe = (UnitRow('foe', 'heavy_infantry', 400.0),)
    fired = {n: [e for e in resolve_field(_lull_field(rows, foe, bouts=n), draw.seeded(draw.H2('b20_09_lull', 0))).report.orders_fired] for n in (1, 2)}
    assert fired[1] == [] and fired[2] == [(0, 'van', 'in_lull')], fired
    army = build_unit(OrderOfBattle((UnitRow('w', 'heavy_infantry', 300.0, standing_orders=(('immediate', {'stance': 'hold'}),)),)), 'A', 'A', morale_start=5)
    check_orders(army, 0, (), lull=True)
    assert army.units[0]._order_idx == 0 and army.units[0].stance != 'hold', "the lull reads `in_lull` orders only: an `immediate` order waits for a bout"
    army = build_unit(OrderOfBattle((UnitRow('w', 'heavy_infantry', 300.0, standing_orders=(('in_lull', {'stance': 'hold'}),)),)), 'A', 'A', morale_start=5)
    check_orders(army, 1, ())
    assert army.units[0]._order_idx == 0, "inside a bout `in_lull` never holds"
    check_orders(army, 0, (), lull=True)
    assert army.units[0]._order_idx == 1 and army.units[0].stance == 'hold'

    def field(k, order):
        """The wing of horse (A unit 0, Discipline 2) faces B unit 0, broken from the first tick while B's army stands: the units that left the fight and the chase draws."""
        wing = {'troop_type': 'cavalry', 'shape': 'Line', 'tier': 3, 'discipline': 2, 'orders': (Order('enemy_broken', order),)}
        a = build_army([wing, {'troop_type': 'heavy_infantry', 'shape': 'Line', 'tier': 3}], 'A', 'A')
        b = build_army([{'troop_type': 'heavy_infantry', 'shape': 'Line', 'tier': 3} for _ in range(2)], 'B', 'B')
        b.units[0].set_morale(0.0)
        from modules.mass_battle import orchestration as orch
        with rngsource.using(draw.seeded(draw.H2('b20_09_broken', k))), tracing() as tr:
            ran = orch.run_battle(a, b, max_ticks=3)
        return tuple(ran['chased']), sum(1 for e in tr if e.get('cat') == 'draw' and e.get('kind') == 'chase')

    n = 20
    for plain, old in (({'pursue': False}, {'stance': 'hold'}), ({'pursue': True}, {'instructions': ('pursue',)})):
        new_rows, old_rows = [field(k, plain) for k in range(n)], [field(k, old) for k in range(n)]
        assert new_rows == old_rows, f"{plain} is not the order {old} spelled differently"
    held = [field(k, {'pursue': False}) for k in range(n)]
    gone = [field(k, {'pursue': True}) for k in range(n)]
    assert all(d >= 1 for _c, d in held) and all(d == 0 and ('A', 0) in c for c, d in gone), "the hold is drawn, the pursuit is not and always leaves"
    assert 0 < sum(1 for c, _d in held if ('A', 0) in c) < n, "`pursue: false`: in hand in some fields, off after the runners in others"
    with pytest.raises(ValueError, match='pursue'):
        validate_standing_orders((('tick:3', {'pursue': True}),))
    with pytest.raises(ValueError, match='pursue'):
        Order('enemy_broken', {'pursue': 'yes'})
    for ok in (('enemy_broken', {'pursue': False}), ('tick:3', {'feign': True}), ('in_lull', {'reform': {'depth': 2}})):
        assert validate_standing_orders((ok,)) == (ok,), ok          # control: the three are admitted where they are legal


def test_lull_actions_are_drawn_and_legal_only_in_a_lull(monkeypatch):
    """`commit` releases a unit held in reserve, `reform` is accepted and applied as no change of shape (B31 owns its reader), `relieve` exchanges lines; each is
    drawn as an order through `contact.give_order` (the obedience draw on: one `obey` call over the order's own behaviour). FALSIFIER: each of the three, taken
    at a window inside a bout (window 1), is refused by name and the field is not fought on; the same action at the lull (window 3) is taken. A `commit` of a
    unit nobody holds back, and a `reform` that names no shape, depth or width, are refused by name too. Lane: mass_battle. Class: game state."""
    from engine.dice_engine import draw
    from modules.mass_battle import config as mbc
    from modules.mass_battle.core import contact
    from modules.mass_battle.massbattle import CommanderAction, UnitRow, resolve_field
    rows = (UnitRow('van', 'heavy_infantry', 300.0, post='centre'), UnitRow('reserve', 'heavy_infantry', 300.0, post='reserve', posture='hold'))
    foe = (UnitRow('foe', 'heavy_infantry', 400.0),)
    actions = (CommanderAction('commit', unit='reserve'), CommanderAction('reform', unit='van', arg={'depth': 3}),
               CommanderAction('relieve', unit='reserve', arg='van'))

    def run(action, window, arm):
        monkeypatch.setitem(mbc.ORDER_OBEY, 'arm', arm)
        return resolve_field(_lull_field(rows, foe, interventions=(('A', window, action),)), draw.seeded(draw.H2('b20_09_legal', 0)))

    for action in actions:
        with pytest.raises(ValueError, match=action.kind):
            run(action, 1, 'off')
    asked = []
    real = contact.obey
    monkeypatch.setattr(contact, 'obey', lambda order, *a, **k: (asked.append(tuple(order.behavior)), real(order, *a, **k))[1])
    for action in actions:
        asked.clear()
        seen = _watch_lull_actions(monkeypatch, (action.kind,))
        got = run(action, 3, 'on')
        assert got.interventions == (('A', 3, action),) and len(seen) == 1 and len(asked) >= 1, (action.kind, asked)
        assert asked[0] == {'commit': ('instructions', 'stance'), 'reform': ('reform',), 'relieve': ('relieve',)}[action.kind], asked
    for action in actions:                                                    # the effect, with the draw off (every order obeyed)
        seen = _watch_lull_actions(monkeypatch, (action.kind,))
        run(action, 3, 'off')
        _a, _army, before, after = seen[0]
        if action.kind == 'commit':
            assert before['reserve'][2] == 'hold' and after['reserve'][2] == 'balanced' and 'reserve' not in after['reserve'][3], (before, after)
        elif action.kind == 'reform':
            assert after == before, "reform is no change of shape until its reader lands"
        else:
            assert before['reserve'][1] > before['van'][1], "the van fought bout 1 and the held reserve did not"
            assert after['van'][0] == pytest.approx(before['reserve'][0]) and after['reserve'][0] == pytest.approx(before['van'][0]), "so the reserve comes forward"
    for bad, why in ((CommanderAction('commit', unit='van'), 'not held in reserve'), (CommanderAction('reform', unit='van', arg={}), 'reform')):
        with pytest.raises(ValueError, match=why):
            run(bad, 3, 'off')


# ─── B20.10 (MNV §3, §4): THE MANOEUVRES AS DOCTRINE ROWS; THE BAIT'S OWN DRAW ──────────────────────────────────
# A doctrine row (`troops.yaml: doctrines`) is data that writes orders; the unit rows below are built from it by `orderofbattle.doctrine_orders`, the one function
# `presets.plan` calls, so what these fields read is what a faction's planner gives. Each field is the module's own (`resolve_field`).

def _doctrine_rows(doctrine, units):
    """`units`: `((name, troop type, troops), ...)` as unit rows carrying what `doctrine` gives a unit of that type: its post and its standing orders."""
    from modules.mass_battle.massbattle import UnitRow
    from modules.mass_battle.orderofbattle import doctrine_orders
    rows = []
    for name, troop_type, troops in units:
        post, orders = doctrine_orders(doctrine, troop_type)
        rows.append(UnitRow(name, troop_type, float(troops), post=post, standing_orders=orders))
    return tuple(rows)


def test_feigned_flight_three_outcomes(monkeypatch):
    """MNV gate 3. A side of a light-horse bait and one held line of foot carrying the `feigned_flight` row's orders, against an enemy whose horse carries the
    `pursue_to_destruction` row (`enemy_broken: pursue true`): over 200 fields the bait's army routs and its pursuer, when it reaches the feint, is overextended in
    some fields, recognises the feint in some, and in some the bait's own draw fails and the flight is real. All three counts above zero. Falsifier: the same fields
    with the bait's row removed resolve no feint (the control: the three counts are the row's, not the field's). Game state: what `resolve_feigned_retreat`
    returned in each field the module fought. Lane: mass_battle. Class: game state. Runtime: see the commit."""
    from engine.dice_engine import draw
    from modules.mass_battle import orchestration as orch
    from modules.mass_battle.massbattle import UnitRow, resolve_field
    seen = []
    real = orch.resolve_feigned_retreat
    monkeypatch.setattr(orch, 'resolve_feigned_retreat', lambda *a, **k: (seen.append(real(*a, **k)), seen[-1])[1])
    foe = _doctrine_rows('pursue_to_destruction', (('foot', 'heavy_infantry', 200), ('horse', 'cavalry', 200)))

    def fields(bait_rows, n):
        counts, checked = {'overextended': 0, 'recognised': 0, 'real': 0, 'deceived_held': 0, 'no_feint': 0, 'no_chase': 0}, 0
        for seed in range(n):
            seen.clear()
            got = resolve_field(_lull_field(bait_rows, foe, bouts=1), draw.seeded(draw.H2('b20_10_feint', seed)))
            assert got.ended in ('rout', 'concession', 'time')
            checked += 1
            assert len(seen) <= 1, "the feint is resolved at most once, at the rout's exit"
            counts['no_chase'] += not seen                      # no routed side, a rally, or no pursuer to reach the feint
            for r in seen:
                key = 'no_feint' if r is None else 'real' if r['real'] else 'recognised' if r['recognized'] else 'overextended' if r['overextended'] else 'deceived_held'
                counts[key] += 1
        return counts, checked

    bait = _doctrine_rows('feigned_flight', (('bait', 'light_cavalry', 200), ('foot', 'heavy_infantry', 100)))
    counts, checked = fields(bait, 200)
    print(f"\nB20.10 gate 3, n 200: {counts}")
    assert checked >= 200
    assert counts['overextended'] > 0 and counts['recognised'] > 0 and counts['real'] > 0, counts
    control, checked_c = fields(tuple(UnitRow(r.name, r.troop_type, r.troops, post=r.post) for r in bait), 200)
    assert checked_c >= 200 and sum(v for k, v in control.items() if k not in ('no_feint', 'no_chase')) == 0, control
    print(f"B20.10 gate 3 control (the bait's row removed): {control}")


def test_envelopment_wings_sometimes_never_close(monkeypatch):
    """MNV gate 4. The `envelopment` doctrine (heavy foot in the centre, horse on the wings held until the signal `close`, which the commander fires at the first window)
    against the `balanced` doctrine, equal armies, the draw on (`orders.obey.arm` on), over 200 fields, against the same-run mirror (`balanced` against `balanced`,
    the same seeds): its win share (side A's survivors above side B's) and the share of fields in which the wings never closed (no unit of the side fired
    `signal:close`) are both reported; the second is above zero. No target. Falsifier: the mirror has no `close` order to fire, so its share is zero by
    construction and the first test line shows the row is what moved it. Game state: `FieldOutcome` and its report. Lane: mass_battle. Class: game state. Runtime: see the commit."""
    from engine.dice_engine import draw
    from modules.mass_battle import config as mbc
    from modules.mass_battle.massbattle import CommanderAction, resolve_field
    monkeypatch.setitem(mbc.ORDER_OBEY, 'arm', 'on')
    army = (('centre', 'heavy_infantry', 300), ('wing_a', 'cavalry', 100), ('wing_b', 'cavalry', 100))
    close = (('A', 1, CommanderAction('signal', arg='close')),)

    def fields(doctrine, n):
        wins = never = closed = checked = 0
        for seed in range(n):
            got = resolve_field(_lull_field(_doctrine_rows(doctrine, army), _doctrine_rows('balanced', army), bouts=1, interventions=close),
                                draw.seeded(draw.H2('b20_10_envelop', seed)))
            checked += 1
            fired = sum(1 for _t, _u, trig in got.report.orders_fired if trig == 'signal:close')
            wins += got.attacker.share > got.defender.share
            never += fired == 0
            closed += fired == 2
        return wins, never, closed, checked

    wins, never, closed, checked = fields('envelopment', 200)
    m_wins, m_never, m_closed, m_checked = fields('balanced', 200)
    print(f"\nB20.10 gate 4, n 200: envelopment wins {wins}, wings never closed {never}, both closed {closed}; mirror wins {m_wins}, no close fired {m_never}")
    assert checked >= 200 and m_checked >= 200
    assert never > 0, "the wings never closed in some field"
    assert m_never == m_checked, "the mirror has nothing to close: the share is the row's"

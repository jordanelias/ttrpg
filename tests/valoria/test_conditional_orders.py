"""Conditional stance/withdraw orders (Jordan directive 2026-07-23: "a unit only starts retreating
when the opponent is within X distance" / "advancing forward only to start withdrawing when X").

These codify + regression-guard the EXISTING Order primitive (trigger='enemy_range:D' +
behavior={'stance'/'yielding'}), reachable via the build_army spec `orders` key. No new engine
mechanism — the composable primitive already covers the directive; this pins the behaviour so it
cannot silently regress and documents the canonical usage.
"""
import math
import os
import sys

import pytest

_SIM = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'sim'))
if _SIM not in sys.path:
    sys.path.insert(0, _SIM)

from systems.mass_battle.sim.engine import build_army, Order, resolve_battle, SIDE_A_START_ROW, SIDE_B_START_ROW  # noqa: E402
from engine.dice_engine import draw  # noqa: E402
from modules.mass_battle import rngsource  # noqa: E402


def _adv_then_withdraw(faction, trigger_range):
    """A subunit that ADVANCES (balanced), ordered to fighting-withdraw (yield + retreat) once the
    nearest enemy comes within `trigger_range` — the conditional Cannae bait."""
    sr = SIDE_A_START_ROW if faction == 'A' else SIDE_B_START_ROW
    orders = (Order(trigger=f'enemy_range:{trigger_range}',
                    behavior={'yielding': True, 'stance': 'retreat'}),)
    return build_army([{'shape': 'Line', 'troop_type': 'infantry', 'unit_type': 'melee',
                        'stance': 'balanced', 'width': 6, 'depth': 2, 'troops': 1200,
                        'starting_position': (sr, 25), 'orders': orders}], faction, faction)


def _plain(faction, stance='aggressive'):
    sr = SIDE_A_START_ROW if faction == 'A' else SIDE_B_START_ROW
    return build_army([{'shape': 'Line', 'troop_type': 'infantry', 'unit_type': 'melee',
                        'stance': stance, 'width': 6, 'depth': 2, 'troops': 1200,
                        'starting_position': (sr, 25)}], faction, faction)


def test_order_trigger_validates():
    # enemy_range is a recognized trigger; a typo fails loudly at construction
    Order(trigger='enemy_range:5', behavior={'stance': 'retreat'})
    with pytest.raises(ValueError):
        Order(trigger='enemy_rnge:5', behavior={'stance': 'retreat'})


def test_safe_fields_allow_stance_and_yielding():
    # both switches the directive needs must be settable by an order
    Order(trigger='enemy_range:5', behavior={'stance': 'retreat'})
    Order(trigger='enemy_range:5', behavior={'yielding': True})


def test_conditional_withdraw_fires_when_enemy_closes(monkeypatch):
    # The order fires (idx 1, stance retreat); the lull's rally (`between_turn_recovery`, MB_YIELD_RALLY) then clears `yielding`
    # as it does any yielding unit above the rally fraction. The rally has its own tests (test_dg2_yield_residuals), so it is off here.
    import modules.mass_battle.orchestration as orch
    monkeypatch.setattr(orch, 'MB_YIELD_RALLY', False)
    ua = _adv_then_withdraw('A', 5)
    ub = _plain('B', 'aggressive')
    su = ua.units[0]
    assert su.stance == 'balanced' and su.yielding is False and su._order_idx == 0
    with rngsource.using(draw.seeded(draw.H2("test_conditional_orders", 2_000_555))):
        resolve_battle(ua, ub, 'Line', 'Line', {}, kind='multi', max_battle_turns=40)
        # the enemy closed in -> the order fired -> the subunit flipped to a fighting withdrawal
        assert su._order_idx == 1, "the enemy_range order must fire once the enemy closes"
        assert su.stance == 'retreat' and su.yielding is True


def test_conditional_order_does_not_fire_out_of_range():
    # trigger range 0.5 (sub-cell): the centroids never come that close (min contact ~1 cell),
    # so the order must stay pending — a condition correctly never met stays unfired (by design).
    ua = _adv_then_withdraw('A', 0.5)
    ub = _plain('B', 'balanced')
    su = ua.units[0]
    with rngsource.using(draw.seeded(draw.H2("test_conditional_orders", 2_000_556))):
        resolve_battle(ua, ub, 'Line', 'Line', {}, kind='multi', max_battle_turns=6)
        assert su._order_idx == 0, "an enemy_range order must NOT fire while the enemy stays outside the range"
        assert su.stance == 'balanced' and su.yielding is False


def test_own_strength_trigger_validates():
    # ED-MB-0030: own_strength is a recognized trigger
    Order(trigger='own_strength:0.5', behavior={'stance': 'retreat'})
    with pytest.raises(ValueError):
        Order(trigger='own_strenght:0.5', behavior={'stance': 'retreat'})


def test_own_strength_fires_when_attrited():
    """A unit ordered to withdraw once it drops to <= 90% of spawn strength flips after taking losses."""
    sr = SIDE_A_START_ROW
    ua = build_army([{'shape': 'Line', 'troop_type': 'infantry', 'unit_type': 'melee', 'stance': 'balanced',
                      'width': 6, 'depth': 2, 'troops': 1200, 'starting_position': (sr, 25),
                      'orders': (Order(trigger='own_strength:0.9',
                                       behavior={'yielding': True, 'stance': 'retreat'}),)}], 'A', 'A')
    ub = _plain('B', 'aggressive')
    su = ua.units[0]
    assert su._order_idx == 0 and su.troop_total() == pytest.approx(su._start_troops)
    with rngsource.using(draw.seeded(draw.H2("test_conditional_orders", 2_000_999))):
        resolve_battle(ua, ub, 'Line', 'Line', {}, kind='multi', max_battle_turns=40)
        assert su._order_idx == 1, "own_strength order must fire once the subunit is attrited past the threshold"
        assert su.yielding is True and su.stance == 'retreat'


def test_own_strength_does_not_fire_at_full_strength():
    """own_strength:0.5 must NOT fire before the subunit is actually down to half — checked pre-battle."""
    sr = SIDE_A_START_ROW
    from modules.mass_battle.core.contact import check_orders
    ua = build_army([{'shape': 'Line', 'troop_type': 'infantry', 'unit_type': 'melee', 'stance': 'balanced',
                      'width': 6, 'depth': 2, 'troops': 1200, 'starting_position': (sr, 25),
                      'orders': (Order(trigger='own_strength:0.5', behavior={'stance': 'retreat'}),)}], 'A', 'A')
    su = ua.units[0]
    check_orders(ua, 0, [(0, 25)])  # a tick with the subunit at full strength
    assert su._order_idx == 0 and su.stance == 'balanced', "must not fire at full strength"


def test_retreat_only_when_within_range_via_stance():
    # the plainest form of the directive: hold/advance, then RETREAT (no yield) when enemy within X
    sr = SIDE_A_START_ROW
    ua = build_army([{'shape': 'Line', 'troop_type': 'infantry', 'unit_type': 'melee', 'stance': 'balanced',
                      'width': 6, 'depth': 2, 'troops': 1200, 'starting_position': (sr, 25),
                      'orders': (Order(trigger='enemy_range:6', behavior={'stance': 'retreat'}),)}], 'A', 'A')
    ub = _plain('B', 'aggressive')
    su = ua.units[0]
    with rngsource.using(draw.seeded(draw.H2("test_conditional_orders", 2_000_557))):
        resolve_battle(ua, ub, 'Line', 'Line', {}, kind='multi', max_battle_turns=40)
        assert su._order_idx == 1 and su.stance == 'retreat'


# ─── B19.05 (27A-4): an order takes effect by a draw -- the obedience draw at check_orders ───────────────────
# `arm: off` is today's certainty: an order that fires is applied and no draw is taken (no `rngsource` is scoped in the control, so a
# draw would raise). The draws below are made on a hand-built Army with one pending order, checked at its trigger tick.

from engine.dice_engine.sigma_leverage import LEVEL_SIGMA  # noqa: E402
from engine.season.queries.inputs import CommandRecord  # noqa: E402
from modules.mass_battle import config as _mb_config  # noqa: E402
from modules.mass_battle.core.contact import check_orders  # noqa: E402
from modules.mass_battle.hierarchy.units import Army, Unit  # noqa: E402

_MINOR = LEVEL_SIGMA['minor']


def _rec(person='p', score=4, addends=0, levels=0.0, post=None):
    return CommandRecord(person, score, addends, levels, post, ())


def _army_with(order, n_units=1, officer=None, commander=None, post_name=None, gap=0):
    """An Army of `n_units` Units, each holding `order`; unit 0 (named `post`) carries `officer`, the army `commander`. `gap` is
    how far (in columns) each later unit stands from the first."""
    units = [Unit(shape='Line', troop_type='infantry', tier=2, starting_position=(25, 5 + gap * i), advance_dir=1,
                  stance='balanced', unit_type='melee', orders=(order,),
                  officer_record=officer if i == 0 else None) for i in range(n_units)]
    for i, u in enumerate(units):
        u.name = f'u{i}' if i else 'post'
    return Army(name='obey', faction='A', power=4, command=4, discipline=5, discipline_start=5, morale=6, morale_start=6,
                units=units, commander=commander, commander_post=post_name)


def _hold_at_3():
    return Order(trigger='tick:3', behavior={'stance': 'hold'})


def _outcome(army, seed, t=3, slot=0):
    """What the draw did to unit `slot`'s one pending order at tick `t`: 'obeyed', 'late' or 'not'."""
    su = army.units[slot]
    with rngsource.using(draw.seeded(draw.H2("b19_05", seed))):
        check_orders(army, t, [])
    if su._order_idx == 1:
        return 'obeyed'
    return 'late' if su._order_due else 'not'


def _on(monkeypatch, **terms):
    monkeypatch.setitem(_mb_config.ORDER_OBEY, 'arm', 'on')
    for k, v in terms.items():
        monkeypatch.setitem(_mb_config.ORDER_OBEY, k, v)


def _share(make, seeds=400, want='obeyed', **kw):
    return sum(1 for s in range(seeds) if _outcome(make(), s, **kw) == want) / seeds


def test_obey_off_applies_every_order_at_its_trigger():
    """CONTROL (gate 1): at `arm: off` every order is applied at its trigger and no draw is taken -- no source is scoped here,
    so a draw would raise LookupError."""
    assert _mb_config.ORDER_OBEY['arm'] == 'off'
    checked = 0
    for _ in range(50):
        army = _army_with(_hold_at_3(), commander=_rec(score=0))
        su = army.units[0]
        check_orders(army, 2, [])
        assert su._order_idx == 0 and su.stance == 'balanced'
        check_orders(army, 3, [])
        assert su._order_idx == 1 and su.stance == 'hold' and su._order_due == 0
        checked += 1
    assert checked >= 50


def test_with_the_draw_on_an_order_is_obeyed_late_or_not(monkeypatch):
    """Gate 2: with `arm: on` a unit with `(tick:3, {stance: hold})` has its order obeyed, late, or not carried out, across 400 fields."""
    _on(monkeypatch)
    counts = {'obeyed': 0, 'late': 0, 'not': 0}
    checked = 0
    for seed in range(400):
        counts[_outcome(_army_with(_hold_at_3()), seed)] += 1
        checked += 1
    assert checked >= 400
    assert all(n > 0 for n in counts.values()), counts


def test_command_score_and_each_attribute_move_the_obeyed_share(monkeypatch):
    """Gate 3: the officer's `command` score gives dice and each attribute gives signed levels; none is folded into the other. The
    host builder that turns Presence and Reason into `levels` is not in this tree, so the attribute halves stand in with signed
    `minor` steps from the mid-point 4 (the size U1 section 4 gives a governing attribute), each attribute alone and both together."""
    _on(monkeypatch)

    def share(**rec):
        return _share(lambda: _army_with(_hold_at_3(), officer=_rec(**rec)))

    def lv(presence=4, reason=4):
        return _MINOR * ((presence - 4) + (reason - 4))

    assert share(score=5) > share(score=0) + 0.2
    assert share(levels=lv(presence=6)) > share(levels=lv(presence=2)) + 0.05          # Presence alone
    assert share(levels=lv(reason=6)) > share(levels=lv(reason=2)) + 0.05              # Reason alone
    assert share(levels=lv(6, 6)) > share(levels=lv(2, 2)) + 0.1                       # both, at equal score


def test_distance_from_the_commanders_post_lowers_the_obeyed_share(monkeypatch):
    """Gate 4: a unit with no officer is rolled on its commander, and the farther it stands from his post (the unit named
    `post`), the lower the obeyed share; with `distance: 0` the near and far fields are equal field for field."""
    _on(monkeypatch, reach=2)

    def build(gap):
        a = _army_with(_hold_at_3(), n_units=2, commander=_rec(score=5), post_name='post', gap=gap)
        a.units[0].orders = ()                      # unit 0 is the post; the order under test is unit 1's
        return a

    near = _share(lambda: build(2), slot=1)
    far = _share(lambda: build(30), slot=1)
    assert near > far + 0.2, (near, far)
    monkeypatch.setitem(_mb_config.ORDER_OBEY, 'distance', 0)
    checked = 0
    for seed in range(100):
        assert _outcome(build(2), seed, slot=1) == _outcome(build(30), seed, slot=1)
        checked += 1
    assert checked >= 100


def test_a_late_order_held_at_a_late_tick_does_not_freeze_the_queue_across_a_lull(monkeypatch):
    """A late order draws `due = t + 1 + steps` in the bout's own ticks; `t` restarts next bout, so a due tick carried over the lull would
    never pass and `check_orders` would hold the unit's whole queue. The lull (`between_turn_recovery`) clears it: bout 2 draws the order afresh."""
    from modules.mass_battle.orchestration import between_turn_recovery
    _on(monkeypatch)
    seed = next((s for s in range(400) if _outcome(_army_with(_hold_at_3()), s, t=40) == 'late'), None)
    assert seed is not None
    army = _army_with(_hold_at_3())
    su = army.units[0]
    with rngsource.using(draw.seeded(draw.H2("b19_05", seed))):
        check_orders(army, 40, [])
    assert su._order_idx == 0 and su._order_due > 40            # held, due next bout's tick scale
    between_turn_recovery(army)
    assert su._order_due == 0 and su._obey_block == 0
    applied_at = None
    with rngsource.using(draw.seeded(draw.H2("b19_05", seed + 1))):
        for t in range(1, 41):                                   # bout 2: ticks restart
            check_orders(army, t, [])
            if su._order_idx == 1:
                applied_at = t
                break
    assert applied_at is not None and su.stance == 'hold'


# ─── B20.01 (MGR §2): standing orders on the unit row, from closed sets ─────────────────────────────────────
# A unit row carries `standing_orders: ((trigger, behaviour), ...)`: the triggers and behaviours are the closed sets
# `battle_orders.json` exports, at most `STANDING_ORDER_CAP` rows, `immediate` only as the last. `orderofbattle._spec_for` builds one
# `Order` per row, and the row `(own_strength:F, {stance: retreat})` is what `fall_back_at` was.

from engine.season.queries.inputs import ArmyCommand  # noqa: E402
from modules.mass_battle import armyrecord as _A  # noqa: E402
from modules.mass_battle.orderofbattle import STANDING_ORDER_CAP, OrderOfBattle, UnitRow, build_unit  # noqa: E402

_HOLD_THEN_RETREAT = (('enemy_range:4', {'stance': 'hold'}), ('own_strength:0.6', {'stance': 'retreat'}))


def _unit_army(side, troops, standing_orders=(), posture=None):
    oob = OrderOfBattle((UnitRow('w', 'heavy_infantry', troops, posture=posture, standing_orders=standing_orders),))
    return build_unit(oob, side, side, morale_start=5)


def _fight(rows, seed, turns, enemy=3000):
    """Side A (1200 heavy infantry, `rows` its standing orders) against an aggressive B of `enemy` troops; returns A's unit."""
    ua, ub = _unit_army('A', 1200, rows), _unit_army('B', enemy, posture='aggressive')
    su = ua.units[0]
    with rngsource.using(draw.seeded(draw.H2("test_conditional_orders", seed))):
        resolve_battle(ua, ub, 'Line', 'Line', {}, kind='multi', max_battle_turns=turns)
    return su


def test_standing_orders_fire_and_report():
    """MGR gate 3: a unit with `((enemy_range:4, {stance: hold}), (own_strength:0.6, {stance: retreat}))` holds when the enemy comes
    within four and retreats at 60%. Its `orders_fired` half (B20.06: the report names them) is the last block; before it the Order queue's
    own cursor is what reports. The rows are built through the unit row (`build_unit`) and checked at `check_orders`, with the enemy
    placed by hand and the unit's strength cut to 55% by hand (a fight's own attrition is a draw, not a given). Control: the same unit
    with no rows keeps its posture and fires nothing; and one whole fight shows the first row reaching the engine's field."""
    def unit(rows):
        army = _unit_army('A', 1200, rows)
        return army, army.units[0]

    army, su = unit(_HOLD_THEN_RETREAT)
    r0, c0 = su.centroid()
    check_orders(army, 1, [(r0 - 40, c0)])                       # an enemy 40 off: neither row holds
    assert su._order_idx == 0 and su.stance == 'balanced'
    check_orders(army, 2, [(r0 - 3, c0)])                        # within four: the first row fires, the second waits on strength
    assert su._order_idx == 1 and su.stance == 'hold', (su._order_idx, su.stance)
    su.cell_troops = {k: v * 0.55 for k, v in su.cell_troops.items()}   # down to 55% of its start
    check_orders(army, 3, [(r0 - 3, c0)])
    assert su._order_idx == 2 and su.stance == 'retreat', (su._order_idx, su.stance)
    ctrl_army, ctrl = unit(())
    ctrl.cell_troops = {k: v * 0.55 for k, v in ctrl.cell_troops.items()}
    check_orders(ctrl_army, 3, [(r0 - 3, c0)])
    assert ctrl._order_idx == 0 and ctrl.stance == 'balanced', "control: no rows, no order"
    held = _fight(_HOLD_THEN_RETREAT[:1], 7, 40)
    assert held._order_idx == 1 and held.stance == 'hold', "a whole fight: the row reaches the field and fires there"
    # B20.06 (MGR gate 3, second half): the same two firings, read back off the report. `orders_fired` is `((tick, unit, trigger), ...)`
    # in the order the engine applied them, from the one `order` trace event at the point `check_orders` applies a behaviour.
    from modules.mass_battle import massbattle as _mb
    from modules.mass_battle.resolution import tracing
    army, su = unit(_HOLD_THEN_RETREAT)
    r0, c0 = su.centroid()
    with tracing() as trace:
        check_orders(army, 1, [(r0 - 40, c0)])
        check_orders(army, 2, [(r0 - 3, c0)])
        su.cell_troops = {k: v * 0.55 for k, v in su.cell_troops.items()}
        check_orders(army, 3, [(r0 - 3, c0)])
    report = _mb._report(trace, army, _unit_army('B', 1200, posture='aggressive'), 1000)
    assert report.orders_fired == ((2, 'w', 'enemy_range:4'), (3, 'w', 'own_strength:0.6')), report.orders_fired


def test_orders_fired_is_empty_with_no_orders():
    """MGR falsifier/control: a field with no orders reports `orders_fired == ()`, and a unit whose order never comes due reports none
    either (the report names what fired, not what was queued). The same calls as the firing test, over a unit with no rows and one whose
    rows' triggers never hold."""
    from modules.mass_battle import massbattle as _mb
    from modules.mass_battle.resolution import tracing
    for rows in ((), _HOLD_THEN_RETREAT):
        army = _unit_army('A', 1200, rows)
        r0, c0 = army.units[0].centroid()
        with tracing() as trace:
            for t in (1, 2, 3):
                check_orders(army, t, [(r0 - 40, c0)])        # the enemy stays 40 off, the strength stays whole
        report = _mb._report(trace, army, _unit_army('B', 1200, posture='aggressive'), 1000)
        assert report.orders_fired == (), (rows, report.orders_fired)


def test_unknown_trigger_refused_by_name():
    """MGR gate 3: a row with an unknown trigger (or a behaviour outside the set) is refused by name at `order_unit` (the command it
    runs, `armyrecord.apply`), and the refusal names what was wrong."""
    rec = _A.form(_A.new('f'), 'wall', 'heavy_infantry')
    refused = 0
    for bad, name in ((('tickk:4', {'stance': 'hold'}), 'tickk'), (('wheel:3', {'stance': 'hold'}), 'wheel'),
                      (('tick:4', {'shape': 'Line'}), 'shape'), (('tick:4', {}), 'behaviour')):
        with pytest.raises(ValueError, match=name):
            _A.apply(ArmyCommand(rec, 'order', {'name': 'wall', 'standing_orders': (bad,)}))
        refused += 1
    assert refused == 4
    ok = _A.apply(ArmyCommand(rec, 'order', {'name': 'wall', 'standing_orders': (('tick:4', {'stance': 'hold'}),)}))
    assert ok['units'][0]['standing_orders'] == (('tick:4', {'stance': 'hold'}),), "control: a row of the closed sets is admitted"


def test_more_than_standing_order_cap_rows_refused():
    rec = _A.form(_A.new('f'), 'wall', 'heavy_infantry')
    rows = tuple((f'tick:{i + 1}', {'stance': 'hold'}) for i in range(STANDING_ORDER_CAP + 1))
    assert STANDING_ORDER_CAP >= 1
    assert len(_A.order(rec, 'wall', standing_orders=rows[:STANDING_ORDER_CAP])['units'][0]['standing_orders']) == STANDING_ORDER_CAP
    with pytest.raises(ValueError, match='standing_order_cap'):
        _A.order(rec, 'wall', standing_orders=rows)


def test_immediate_only_as_the_last_row():
    rec = _A.form(_A.new('f'), 'wall', 'heavy_infantry')
    now, later = ('immediate', {'stance': 'hold'}), ('tick:4', {'stance': 'retreat'})
    with pytest.raises(ValueError, match='immediate'):
        _A.order(rec, 'wall', standing_orders=(now, later))
    assert _A.order(rec, 'wall', standing_orders=(later, now))['units'][0]['standing_orders'] == (later, now)


# ─── B20.08 (MNV §1): THE OBEDIENCE DRAW ON A WHOLE FIELD, AND WHOEVER ISSUED THE ORDER ───────────────────────

def _headcount_field(standing_orders=()):
    """The smallest field that reaches a window: side A one 300-man unit named `line` holding `standing_orders`, side B a one-person headcount
    side, open ground, one bout; `resolve_field` called as the module's entry is."""
    from dataclasses import replace
    import yaml
    from engine.season.data import files
    from engine.season.queries.inputs import MassBattleInput
    from modules.mass_battle.massbattle import OrderOfBattle, UnitRow
    with open(files.GEOGRAPHY_YAML, encoding='utf-8') as f:
        geo = yaml.safe_load(f)
    inp = MassBattleInput(weights=((1.0,), (1.0,)), territory=None, fort_level=0.0, stances=(0.0, 0.0), walls_dr=None, origin=None,
                          loyalties=(0.0, 0.0), loyalty_gain=0, geography=geo, condition_scale=100, members=(("a",), ("b",)))
    oob = OrderOfBattle((UnitRow('line', 'heavy_infantry', 300.0, standing_orders=standing_orders),))
    return replace(inp, orders_of_battle=(oob, None))


def test_obey_on_spreads_the_applied_tick(monkeypatch):
    """MNV gate 1: `obey: on`, an army with one order `(tick:3, {stance: hold})`, n 200 fields: the order is applied at tick 3 in some, at tick 4
    in some, and later or never in some; `report.orders_fired` records which. Game state: the module's own field, read off its report.
    Control: `obey: off` applies it at tick 3 in every field (200 of 200)."""
    from engine.season.data import files  # noqa: F401  (the field builder reads the geography)
    from modules.mass_battle.massbattle import resolve_field
    inp = _headcount_field((('tick:3', {'stance': 'hold'}),))

    def first_tick(seed):
        fired = resolve_field(inp, draw.seeded(draw.H2("b20_08_spread", seed))).report.orders_fired
        return fired[0][0] if fired else None

    off = [first_tick(s) for s in range(200)]
    assert off == [3] * 200, "control: `obey: off` is today's certainty, the order applied at its trigger in every field"
    monkeypatch.setitem(_mb_config.ORDER_OBEY, 'arm', 'on')
    ticks = [first_tick(s) for s in range(200)]
    checked = len(ticks)
    assert checked >= 200
    at3, at4 = ticks.count(3), ticks.count(4)
    later = sum(1 for t in ticks if t is None or t > 4)
    assert at3 > 0 and at4 > 0 and later > 0, (at3, at4, later)
    print(f"B20.08 gate-1 spread, n {checked}: tick 3 {at3}, tick 4 {at4}, later or never {later} (never {ticks.count(None)})")


def test_three_issuers_equal_outcomes(monkeypatch):
    """MNV gate 2: the same 200 seeds, one order `{stance: hold}` for the one unit, issued (1) as a standing order `tick:7`, (2) by a decider at
    window 1 (the end of tick 6, so it first takes effect at tick 7), (3) from the interventions list the decider returned, replayed with no
    decider: equal outcomes (the report's `orders_fired` and `interventions`, which name who issued it, set aside) and an equal count of obedience
    draws and of draws from the field's stream. The draw is keyed on the tick the order first takes effect, so a verdict (obeyed, late, not
    carried out and drawn again a phase later) is the same whoever decided; the unit has no officer, so the commander is the one link of each."""
    import dataclasses
    from dataclasses import replace
    from modules.mass_battle.massbattle import CommanderAction, resolve_field
    monkeypatch.setitem(_mb_config.ORDER_OBEY, 'arm', 'on')
    from modules.mass_battle.core import contact
    calls = [0]
    real = contact.roll_net_continuous

    def counting(*a, **kw):
        calls[0] += 1
        return real(*a, **kw)

    monkeypatch.setattr(contact, 'roll_net_continuous', counting)
    standing = _headcount_field((('tick:7', {'stance': 'hold'}),))
    bare = _headcount_field()

    def decide(view):
        if view.side == 'A' and view.window == 1:
            return CommanderAction('order', unit='line', arg={'stance': 'hold'})
        return CommanderAction('none')

    def run(inp, key, **kw):
        calls[0] = 0
        rng = draw.seeded(key)
        out = resolve_field(inp, rng, **kw)
        return out, calls[0], rng.n

    def issuer_free(out):
        return replace(out, interventions=(), report=replace(out.report, orders_fired=()))

    checked = obey_draws = late_or_not = 0
    for seed in range(200):
        key = draw.H2("b20_08_issuers", seed)
        a, n_a, rng_a = run(standing, key)
        b, n_b, rng_b = run(bare, key, decide=decide)
        assert [(s, w, x.kind) for s, w, x in b.interventions] == [('A', 1, 'order')], b.interventions
        c, n_c, rng_c = run(replace(bare, interventions=b.interventions), key)
        assert issuer_free(a) == issuer_free(b), f"seed {seed}: a standing order and a decider's order ended differently"
        for f in dataclasses.fields(b):
            assert getattr(c, f.name) == getattr(b, f.name), f"seed {seed}: replay differs in FieldOutcome.{f.name}"
        assert n_a == n_b == n_c and rng_a == rng_b == rng_c, (seed, (n_a, n_b, n_c), (rng_a, rng_b, rng_c))
        obey_draws += n_a
        late_or_not += bool(a.report.orders_fired) and a.report.orders_fired[0][0] != 7
        checked += 1
    assert checked >= 200 and obey_draws >= 200, (checked, obey_draws)
    assert late_or_not > 0, "no field made the order late or not carried out: the comparison never reached the draw's other two bands"


# ─── B20.15 (27D-1): the odds of one improvised order, the closed form of the one draw `obey` takes ────────────────────────────────────
# `obey_odds(army, sub, behaviour, me, foe)` is `band_odds` over the terms `obey` composes (`_obey_terms`), link by link. It draws nothing.
# The sampled side below is `_verdict` at `source: improvised` -- the very call `give_order` makes -- over 2,000 keyed draws, one per tick.

_OBEY_DRAWS = 2000


def _odds_world(commander=4, officer=None, gap=0, discipline=3, obey_task=0.0, pool_add=0, foe_near=False, slot=1):
    """A two-unit army (`post`, then `u1` `gap` columns away) and the unit `slot` an order is given; `foe` is a one-unit army touching `u1`."""
    army = _army_with(_hold_at_3(), n_units=2, officer=officer, commander=_rec(score=commander), post_name='post', gap=gap)
    army.units[1].officer_record = officer if slot == 1 else None
    army.units[0].officer_record = officer if slot == 0 else None
    for u in army.units:
        u.discipline = discipline
    army.obey_task, army.obey_pool_add = obey_task, pool_add
    foe = None
    if foe_near:
        sub = army.units[slot]
        r, c = sub.centroid()
        foe = Army(name='foe', faction='B', power=4, command=4, discipline=5, discipline_start=5, morale=6, morale_start=6,
                   units=[Unit(shape='Line', troop_type='infantry', tier=2, starting_position=(round(r) + 1, round(c)), advance_dir=-1,
                               stance='balanced', unit_type='melee')])
    return army, army.units[slot], foe


# (name, world kwargs): twenty situations that cross a one-link and a two-link order with the terms that move the obstacle and the pool.
_SITUATIONS = [
    ('lone commander, strong', dict(commander=6)),
    ('lone commander, weak', dict(commander=1)),
    ('lone commander, task 2', dict(commander=4, obey_task=2.0)),
    ('lone commander, task 4', dict(commander=4, obey_task=4.0)),
    ('lone commander, near the post, task 3', dict(commander=5, obey_task=3.0, gap=2)),
    ('lone commander, far from the post, task 3', dict(commander=5, obey_task=3.0, gap=30)),
    ('lone commander, unsteady unit, task 2', dict(commander=4, obey_task=2.0, discipline=1)),
    ('lone commander, disciplined unit, task 3', dict(commander=4, obey_task=3.0, discipline=5)),
    ('lone commander, pool added, task 3', dict(commander=3, obey_task=3.0, pool_add=2)),
    ('lone commander, foe in contact, task 2', dict(commander=4, obey_task=2.0, foe_near=True)),
    ('officered, both strong', dict(commander=6, officer=_rec(score=6))),
    ('officered, weak officer, task 2', dict(commander=5, officer=_rec(score=1), obey_task=2.0)),
    ('officered, weak commander, task 2', dict(commander=1, officer=_rec(score=5), obey_task=2.0)),
    ('officered, both middling, task 3', dict(commander=4, officer=_rec(score=4), obey_task=3.0)),
    ('officered, far, task 3', dict(commander=4, officer=_rec(score=4), obey_task=3.0, gap=30)),
    ('officered, officer with levels, task 3', dict(commander=4, officer=_rec(score=4, levels=2 * _MINOR), obey_task=3.0)),
    ('officered, officer with bad levels, task 3', dict(commander=4, officer=_rec(score=4, levels=-2 * _MINOR), obey_task=3.0)),
    ('officered, unsteady, foe in contact, task 2', dict(commander=4, officer=_rec(score=4), obey_task=2.0, discipline=1, foe_near=True)),
    ('officered, post unit, task 2', dict(commander=3, officer=_rec(score=3), obey_task=2.0, slot=0)),
    ('officered, no command at all, task 1', dict(commander=0, officer=_rec(score=0), obey_task=1.0)),
]


def test_obey_odds_agrees_with_two_thousand_draws_of_obey(monkeypatch):
    """CHO gate 1: for 20 hand-built situations the three shares `obey_odds` returns lie within the sampling band of 2,000 draws of `obey` (through
    `_verdict`, the call `give_order` makes, source `improvised`, one draw per tick) on the same inputs. The band is 4.5 standard errors of a share and one
    draw. Two controls: the situations reach all three verdicts and a two-link order, so a function that returned one band or ignored the officer would fail;
    and `arm: off` and an order that asks nothing (`keep`) read (1, 0, 0), as `obey` returns them with no draw."""
    from modules.mass_battle.core import contact
    _on(monkeypatch, in_contact=1)
    behaviour = {'stance': 'hold'}
    checked = 0
    reached = {'late': 0, 'not': 0, 'two_link': 0}
    for name, kw in _SITUATIONS:
        army, sub, foe = _odds_world(**kw)
        odds = contact.obey_odds(army, sub, behaviour, army.commander, foe)
        assert len(odds) == 3 and abs(sum(odds) - 1.0) < 1e-9, (name, odds)
        cells = {c for u in foe.units for c in u.cells()} if foe is not None else ()
        order = contact._Given('immediate', behaviour)
        seen = {'obeyed': 0, 'late': 0, 'not carried out': 0}
        with rngsource.using(draw.seeded(draw.H2("b20_15", name))):
            for t in range(1, _OBEY_DRAWS + 1):
                seen[contact._verdict(order, sub, army, t, cells, 'improvised')[0]] += 1
        for share, p, label in zip((seen['obeyed'], seen['late'], seen['not carried out']), odds, ('at once', 'late', 'not')):
            band = 4.5 * math.sqrt(p * (1.0 - p) / _OBEY_DRAWS) + 1.0 / _OBEY_DRAWS
            assert abs(share / _OBEY_DRAWS - p) <= band, f"{name}: {label} drew {share / _OBEY_DRAWS:.4f}, odds said {p:.4f} (band {band:.4f})"
        reached['late'] += odds[1] > 0.05
        reached['not'] += odds[2] > 0.05
        reached['two_link'] += sub.officer_record is not None
        checked += 1
    assert checked >= 20, checked
    assert reached['late'] >= 5 and reached['not'] >= 5 and reached['two_link'] >= 8, reached
    army, sub, foe = _odds_world(commander=0, obey_task=4.0)
    assert contact.obey_odds(army, sub, {'stance': 'balanced'}, army.commander, foe) == (1.0, 0.0, 0.0)          # `keep`: nothing is asked
    monkeypatch.setitem(_mb_config.ORDER_OBEY, 'arm', 'off')
    assert contact.obey_odds(army, sub, behaviour, army.commander, foe) == (1.0, 0.0, 0.0)                         # `arm: off` is certainty


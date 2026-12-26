"""A3 + C5 (ED-MB-0067 Part A / Part C, ED-MB-0073) — subordinate-officer Cmd / span-of-control.

ED-1090 (2026-07-02) left this open: the ratified Command formula clamps to 1..7, so
`UNIT_CAP=11` (`engine.py`) implies "a future Command-exceeding mechanism (e.g. subordinate
officers/lieutenancy) -- a future ED, not silently invented in the constructor." This is that ED.

`Officer` (`hierarchy/units.py`) holds its own Command, derived the SAME way a general's is
(`link_span`, 27A-5) -- no second formula one echelon down. `build_army`'s new `officers=`
parameter (default `()`, zero behavior change for every existing caller) replaces the flat
`UNIT_CAP` ceiling with C5's ruled span-of-control ladder (ED-MB-0067 Part C, ruled 2026-09-25:
"one ladder... max commanded = Command... at every echelon, including the new officer post") checked
at TWO levels: each officer's own subunit count <= that officer's own Command, and the general's own
direct reports (distinct officers used + any un-officered units) <= the general's own Command.
"""
import pytest

from systems.mass_battle.sim.engine import build_army, UNIT_CAP


def _line_spec(officer=None):
    sp = {'shape': 'Line', 'troop_type': 'infantry', 'tier': 3}
    if officer is not None:
        sp['officer'] = officer
    return sp


def test_officers_default_is_backward_compatible_with_the_flat_cap():
    """officers=() (the default) must reproduce ED-1090's exact flat UNIT_CAP check, unchanged --
    every existing caller of build_army never passes officers, so this must be byte-exact."""
    u = build_army([_line_spec() for _ in range(UNIT_CAP)], 'Army', 'A', command=4)
    assert u.officers == ()
    assert all(s.officer is None for s in u.units)

    with pytest.raises(ValueError, match='exceeds the videogame cap'):
        build_army([_line_spec() for _ in range(UNIT_CAP + 1)], 'TooMany', 'A', command=4)


# ─── B19.05 (27A-4): who rolls the obedience draw ────────────────────────────────────────────────────────────

from engine.dice_engine import draw  # noqa: E402
from engine.season.queries.inputs import CommandRecord  # noqa: E402
from modules.mass_battle import config as _mb_config, rngsource  # noqa: E402
from modules.mass_battle.core import contact  # noqa: E402
from modules.mass_battle.hierarchy.units import Army, Order, Unit  # noqa: E402


def _rec(person, score=4):
    return CommandRecord(person, score, 0, 0.0, None, ())


def _army(officer=None, commander=None):
    su = Unit(shape='Line', troop_type='infantry', tier=2, starting_position=(25, 25), advance_dir=1, stance='balanced',
              unit_type='melee', orders=(Order('tick:3', {'stance': 'hold'}),), officer_record=officer)
    return Army(name='off', faction='A', power=4, command=4, discipline=5, discipline_start=5, morale=6, morale_start=6,
                units=[su], commander=commander)


def test_a_standing_order_is_rolled_by_the_units_officer(monkeypatch):
    """A standing order with a local trigger is drawn once, on the unit's officer; a unit with none, on the commander."""
    monkeypatch.setitem(_mb_config.ORDER_OBEY, 'arm', 'on')
    seen = []
    real = contact.obey

    def spy(order, roller, *a, **kw):
        seen.append(roller.person)
        return real(order, roller, *a, **kw)

    monkeypatch.setattr(contact, 'obey', spy)
    for army, expect in ((_army(officer=_rec('officer'), commander=_rec('commander')), ['officer']),
                         (_army(commander=_rec('commander')), ['commander'])):
        seen.clear()
        with rngsource.using(draw.seeded(draw.H2("b19_05_officers", 1))):
            contact.check_orders(army, 3, [])
        assert seen == expect, seen


def test_an_improvised_order_to_an_officered_unit_draws_twice(monkeypatch):
    """B19.52 / 27A gate 6, B20.08: an order drawn once for each person who has to pass it on. A window's `order` (the commander's improvised
    order, `massbattle._apply_window_action`) to an officered unit draws twice, the commander and then the officer, each on its own key; to an
    unofficered unit once; a standing order to the officered unit once (the officer). Read from the draw trace, `kind == 'obey'` events."""
    from modules.mass_battle.massbattle import CommanderAction, _apply_window_action
    from modules.mass_battle.resolution import tracing
    monkeypatch.setitem(_mb_config.ORDER_OBEY, 'arm', 'on')
    keys = []
    real = contact.roll_net_continuous

    def counting(pool, *a, rng, **kw):
        keys.append(rng.key)
        return real(pool, *a, rng=rng, **kw)

    monkeypatch.setattr(contact, 'roll_net_continuous', counting)

    def obey_events(army, act):
        keys.clear()
        with rngsource.using(draw.seeded(draw.H2("b19_05_officers", 2))), tracing() as trace:
            act(army)
        return [e for e in trace if e['cat'] == 'draw' and e['kind'] == 'obey']

    def improvised(army):
        _apply_window_action(CommanderAction('order', unit='line', arg={'stance': 'hold'}), army, 6)

    for army, want in ((_army(officer=_rec('officer'), commander=_rec('commander')), 2), (_army(commander=_rec('commander')), 1)):
        events = obey_events(army, improvised)
        assert len(events) == want and len(keys) == want and len(set(keys)) == want, (want, events, keys)
        assert all(e['tick'] == 7 for e in events), "keyed at the tick the order first takes effect (the window's tick + 1)"
    officered = _army(officer=_rec('officer'), commander=_rec('commander'))
    assert len(obey_events(officered, lambda a: contact.check_orders(a, 3, []))) == 1, "a standing order to the officered unit: one link"


# ─── B19.55 (27A-5): the other Command reads go through the link that covers the unit ────────────────────────

def test_erosion_divisor_reads_the_covering_links_span(monkeypatch):
    """The exhaustion erosion's divisor is the span value of the link that covers the unit: an officered unit at score 6 and an
    unofficered one under a commander at score 2 lose morale by `1 / (discipline x span)` of their own, in ONE field (one army,
    one phase). Read off the morale each loses; the exhaustion reading is forced on for both so the divisor is the only
    difference between them. CONTROL: with no record on either, the two lose the same."""
    from modules.mass_battle.core import state

    def field(officer, commander):
        units = [Unit(shape='Line', troop_type='infantry', tier=2, starting_position=(25, 20 + 8 * i), advance_dir=1,
                      stance='balanced', unit_type='melee', officer_record=officer if i == 0 else None) for i in range(2)]
        a = Army(name='erode', faction='A', power=4, command=4, discipline=5, discipline_start=5, morale=6, morale_start=6,
                 units=units, commander=commander)
        gone = _army()
        gone.routed = True
        monkeypatch.setattr(state, 'column_exhausted', lambda unit, atom=None: True)
        before = [u.eff_morale for u in a.units]
        with rngsource.using(draw.seeded(draw.H2("b19_55_erosion", 1))):
            state.morale_check_phase(a, gone, 1)
        return [b - u.eff_morale for b, u in zip(before, a.units)]

    officered, bare = field(_rec('officer', 6), _rec('commander', 2))
    assert officered > 0 and bare > 0, (officered, bare)
    assert abs(bare / officered - 3.0) < 1e-9, (officered, bare)       # divisors 5 x 6 and 5 x 2
    same = field(None, None)
    assert same[0] > 0 and same[0] == same[1], same


# ─── B20.17 (27D-3): WHERE THE COMMANDER RIDES, AND HOW MANY SIGNALS A PLAN RISKS ─────────────────────────────────────
# Lane: mass_battle. Class: game state throughout: each test reads what a field the module fought did (a verdict the obedience draw returned, a part's
# loss, a misread order, a report's orders fired). Both turn the draw's `arm` on inside the test, which restores it.

def _field_input(a_oob, b_oob, bouts=1, scale=100, interventions=()):
    """Two orders of battle on open ground, the module's entry called as the host calls it (`MassBattleInput` built by hand)."""
    from dataclasses import replace
    import yaml
    from engine.season.data import files
    from engine.season.queries.inputs import MassBattleInput
    with open(files.GEOGRAPHY_YAML, encoding='utf-8') as f:
        geo = yaml.safe_load(f)
    inp = MassBattleInput(weights=((1.0,), (1.0,)), territory=None, fort_level=0.0, stances=(0.0, 0.0), walls_dr=None, origin=None,
                          geography=geo, condition_scale=scale, members=(('a',), ('b',)), max_bouts=bouts,
                          interventions=interventions)
    return replace(inp, orders_of_battle=(a_oob, b_oob))


def test_three_signals_can_be_misread_and_one_cannot(monkeypatch):
    """27D gate 4. The same plan carried with one signal against with three, the same 200 seeds, the draw on: each of two wings waits on `close`, which the
    commander fires at the first window; in the three-signal plan each wing also holds an order on two signals (`hold_on`, `fall_back`) he does not fire.
    Misreadings (`contact._misread` answering another signal's order) occur in the three-signal plan and never in the one-signal plan, and the share of
    fields in which BOTH wings closed (each fired its `signal:close` order, read off the report) is lower in the three-signal plan. The share is
    compared on the same seeds, as the two plans are the same field to the first misread."""
    from engine.dice_engine import draw
    from modules.mass_battle.core import contact
    from modules.mass_battle.massbattle import CommanderAction, OrderOfBattle, UnitRow, resolve_field
    monkeypatch.setitem(_mb_config.ORDER_OBEY, 'arm', 'on')
    misreads = []
    real = contact._misread

    def spy(sub, order):
        answered = real(sub, order)
        if answered is not None:
            misreads.append(answered.trigger)
        return answered

    monkeypatch.setattr(contact, '_misread', spy)
    foe = OrderOfBattle((UnitRow('b_centre', 'heavy_infantry', 300.0, post='centre'), UnitRow('b_left', 'cavalry', 100.0, post='left'),
                         UnitRow('b_right', 'cavalry', 100.0, post='right')))
    close = (('A', 1, CommanderAction('signal', arg='close')),)

    def plan(signals):
        orders = (('signal:close', {'stance': 'aggressive'}),
                  *((('signal:hold_on', {'stance': 'hold'}), ('signal:fall_back', {'stance': 'retreat'})) if signals == 3 else ()))
        return OrderOfBattle((UnitRow('centre', 'heavy_infantry', 300.0, post='centre'),
                              UnitRow('wing_a', 'cavalry', 100.0, post='left', standing_orders=orders),
                              UnitRow('wing_b', 'cavalry', 100.0, post='right', standing_orders=orders)))

    def fields(signals, n=200):
        inp = _field_input(plan(signals), foe, scale=100000, interventions=close)
        closed, checked = [], 0
        for seed in range(n):
            got = resolve_field(inp, draw.seeded(draw.H2('b20_17_signals', seed)))
            closed.append(sum(1 for _t, _u, trigger in got.report.orders_fired if trigger == 'signal:close') == 2)
            checked += 1
        return closed, checked

    misreads.clear()
    three, checked_three = fields(3)
    seen_three = list(misreads)
    misreads.clear()
    one, checked_one = fields(1)
    assert checked_three >= 200 and checked_one >= 200
    assert seen_three and set(seen_three) <= {'signal:hold_on', 'signal:fall_back'}, "no misreading in the three-signal plan, or one that is no other signal's order"
    assert not misreads, f"a misreading in the one-signal plan: {misreads}"
    print(f"\nB20.17 gate 4, n 200: misreads three {len(seen_three)}, one {len(misreads)}; both wings closed three {sum(three)}, one {sum(one)}")
    assert sum(three) < sum(one), "the three-signal plan closed both wings no less often than the one-signal plan"


def test_a_forward_post_buys_obedience_and_costs_exposure(monkeypatch):
    """27D gate 3: "The same commander posted forward against in reserve, n 400: forward, improvised orders are obeyed at once more often; forward, the share
    of fields in which his unit was struck is higher. Both differences beyond two standard errors." One army, the commander riding with `front` (the unit at the
    centre post) against with `back` (a unit behind it), the same 400 seeds, the draw on; at the first window he orders `wing` to hold. OBEDIENCE is the share of
    the fields in which the first `obey` draw on `wing` (`report.draws`: the order's own draw, not a later re-draw of it) graded Success or Overwhelming (at once),
    over the fields that drew; EXPOSURE is the share of fields in which the unit he rides with lost men (its cohort's `fight_loss`). Each difference is compared on the
    pooled two-proportion standard error.
    ⚠ THE OBEDIENCE HALF RUNS AT A PLANTED `reach` OF 1 CELL, NOT THE SHIPPED ONE: `ORDER_OBEY['reach']` ships at a quarter of the field (96 cells), and the posts of
    a test field stand within four cells of one another, so at the shipped figure the distance term is 0 steps from either post and the two arms read alike
    (measured at the close of B20, `H-943`); the form (a step per `reach` cells between the post and the unit) is what is decided and every number is a seed
    (`config.ORDER_OBEY`'s own words), so the test plants the one at which a post's displacement is a step. A ruling on `reach` that moved it would not move this
    test; one that made the term read nothing at a post's displacement would. THE FIELD was re-staged at `ED-MB-0165`, because on the old one
    the foe's unopposed right horse now reaches the centre's flank at tick 1 and in 368 of 400 fields the order is never drawn on: side A has a right wing of its own
    to meet it, `front` stands three deep, and (`ED-MB-0166`: with foot at a cell a tick the two arms read alike again) `back` holds as a reserve,
    so it is farther from `wing` (the gap comes from `wing` marching away from a standing unit; with both marching, a forward post bought nothing on this field). Measured, at once forward 70 of 189 draws, reserve 7 of 189 (z 8.0).
    FALSIFIER: a forward post that buys nothing, the obedience arm (at the shipped
    `reach` it reads z 0). ⚠ THE EXPOSURE ARM IS NOT A FALSIFIER OF THE POST: `commander_post`'s only readers are the distance term and the window view's
    `reach_steps`, so nothing turns the commander's post into a cost; the arm records where he stands (the front unit is struck in more fields than the one behind it
    whichever unit he rides with; since `ED-MB-0166` the rear unit also holds: the unit he rides with lost men in 252 of 400 fields forward, 5 in reserve). The gate's own wording is met by it; the cost the
    gate stands for, his unit struck and every unit then drawing to stand (`27_MB_D` section 3), is not built, and is `H-943`'s."""
    from math import sqrt
    from engine.dice_engine import draw
    from modules.mass_battle.massbattle import CommanderAction, OrderOfBattle, UnitRow, resolve_field
    monkeypatch.setitem(_mb_config.ORDER_OBEY, 'arm', 'on')
    monkeypatch.setitem(_mb_config.ORDER_OBEY, 'reach', 1)
    foe = OrderOfBattle((UnitRow('b_centre', 'heavy_infantry', 300.0, post='centre'), UnitRow('b_left', 'cavalry', 100.0, post='left'),
                         UnitRow('b_right', 'cavalry', 100.0, post='right')))
    hold = (('A', 1, CommanderAction('order', unit='wing', arg={'stance': 'hold'})),)

    def plan(rides):
        return OrderOfBattle((UnitRow('front', 'heavy_infantry', 300.0, post='centre', depth=3), UnitRow('wing', 'cavalry', 100.0, post='left'),
                              UnitRow('wing_right', 'cavalry', 100.0, post='right'), UnitRow('back', 'heavy_infantry', 100.0, post='reserve', posture='hold')), commander_post=rides,
                             drawn=(('front', 'cf', 300.0), ('wing', 'cw', 100.0), ('wing_right', 'cr', 100.0), ('back', 'cb', 100.0)))

    def fields(rides, n=400):
        inp = _field_input(plan(rides), foe, scale=100000, interventions=hold)
        cohort = {'front': 'cf', 'back': 'cb'}[rides]
        draws = once = struck = 0
        for seed in range(n):
            got = resolve_field(inp, draw.seeded(draw.H2('b20_17_post', seed)))
            graded = [band for _b, _t, side, unit, kind, band in got.report.draws if side == 'A' and unit == 'wing' and kind == 'obey'][:1]
            draws += len(graded)
            once += graded[0] in ('Success', 'Overwhelming') if graded else 0
            struck += next(p for p in got.attacker.parts if p.id == cohort).fight_loss > 0
        return draws, once, struck

    def z(x1, n1, x2, n2):
        pooled = (x1 + x2) / (n1 + n2)
        se = sqrt(pooled * (1 - pooled) * (1 / n1 + 1 / n2))
        return (x1 / n1 - x2 / n2) / se if se else 0.0

    (fd, fo, fs), (rd, ro, rs) = fields('front'), fields('back')
    assert fd >= 100 and rd >= 100, (fd, rd)          # the draws the obedience half is read over: an arm that drew nothing would pass a comparison of nothing
    obey_z, exposed_z = z(fo, fd, ro, rd), z(fs, 400, rs, 400)
    print(f"\nB20.17 gate 3, n 400: at once forward {fo}/{fd}, reserve {ro}/{rd} (z {obey_z:.1f}); struck forward {fs}/400, reserve {rs}/400 (z {exposed_z:.1f})")
    assert obey_z > 2, f"forward orders were not obeyed at once more often, beyond two standard errors: z {obey_z:.2f}"
    assert exposed_z > 2, f"the forward commander's unit was not struck in more fields, beyond two standard errors: z {exposed_z:.2f}"


# ─── B30.03 (MGR §7): an officer felled or yielded erodes HIS unit's morale, by that unit's own discipline ────────────────────────────
# Lane: mass_battle. Class: game state (the morale each unit holds after a window's duel contact).

def _duel_stub(felled=None, yielded=None):
    """A `duel` callable of the module's own shape, `(DuelRoundInput, rng) -> DuelRoundOutcome`: it resolves nothing, it answers that the person
    `felled` (or `yielded`) fell if he is one of the round's two, and nobody otherwise."""
    from engine.season.queries.inputs import DuelRoundOutcome

    def duel(inp, _rng):
        pick = lambda who: who if who in inp.fighters.claimants else None
        return DuelRoundOutcome(states=inp.states, wounds={}, felled=pick(felled), yielded=pick(yielded), closed=False, trace=(),
                                ended_by="engagement", exchanges=0, attempts={})
    return duel


def _duel_armies():
    """Side A's two units are officered ('oa', 'ob'), side B's first is ('oc'), its second is not; the units stand in contact."""
    def army(faction, y, adv, officers, names):
        units = [Unit(shape='Line', troop_type='infantry', tier=2, starting_position=(25, y + 8 * i), advance_dir=adv, stance='balanced',
                      unit_type='melee', officer_record=_rec(o) if o else None, name=n, discipline=2 if n == 'a1' else None)
                 for i, (o, n) in enumerate(zip(officers, names))]
        return Army(name=faction, faction=faction, power=4, command=4, discipline=5, discipline_start=5, morale=6, morale_start=6, units=units)
    return army('A', 20, 1, ('oa', 'ob'), ('a1', 'a2')), army('B', 22, -1, ('oc', None), ('b1', 'b2'))


def _duel_inputs(a, b):
    from engine.season.queries.inputs import PersonalCombatInput
    return tuple(((ua.name, ub.name), PersonalCombatInput(claimants=(ua.officer_record.person, ub.officer_record.person), ends=(4, 4), wound_quantities=("felled",)))
                 for ua in a.units for ub in b.units if ua.officer_record and ub.officer_record)


def test_officer_duel_moves_only_his_units_morale():
    """MGR §7 / gate 6: at a window the officers of two units in contact fight one round; the officer felled (then: yielded) erodes HIS unit's morale by
    `ROUT_CONTAGION_MORALE_HIT / his unit's own discipline` (a1's is 2, its army's 5) and no other unit's, his army's or the foe's. CONTROL: the same window with a round that fells nobody moves
    no unit's morale (so the erosion is the felling's, not the window's). The windows asked are counted (`checked`): a window with no contact would pass vacuously."""
    from modules.mass_battle.massbattle import _window_hook
    from modules.mass_battle.orchestration import ROUT_CONTAGION_MORALE_HIT
    checked = 0
    for kind, duel in (('felled', _duel_stub(felled='oa')), ('yielded', _duel_stub(yielded='oa')), ('control', _duel_stub())):
        a, b = _duel_armies()
        before = {u.name: u.eff_morale for u in (*a.units, *b.units)}
        on_window, _taken, _unresolved = _window_hook(None, (), a, b, 100, duel=duel, duel_inputs=_duel_inputs(a, b))
        assert on_window is not None, "a duel with inputs opens a window"
        with rngsource.using(draw.seeded(draw.H2("b30_03_officer_morale", 1))):
            on_window(6)
        moved = {u.name: before[u.name] - u.eff_morale for u in (*a.units, *b.units)}
        checked += 1
        if kind == 'control':
            assert not any(moved.values()), moved
        else:
            assert [n for n, m in moved.items() if m] == ['a1'], moved
            assert abs(moved['a1'] - ROUT_CONTAGION_MORALE_HIT / 2) < 1e-9, moved      # his unit's discipline (2), not the army's (5)
    assert checked == 3


def test_a_felled_officer_falls_once_though_his_unit_is_in_contact_with_two_officered_foes():
    """One officer, one fall: a1 (officer 'oa') touches two officered foes, b1 and b2 (both checked in contact below); the stub fells 'oa' in whichever round he fights, and a1's
    morale is eroded once, not once a pair, and no other unit moves. The contacts are asserted, so a field without the second pair cannot pass this vacuously."""
    from modules.mass_battle.core.contact import find_contacts
    from modules.mass_battle.massbattle import _window_hook
    from modules.mass_battle.orchestration import ROUT_CONTAGION_MORALE_HIT

    def army(faction, ys, adv, officers, names):
        units = [Unit(shape='Line', troop_type='infantry', tier=2, starting_position=(25, y), advance_dir=adv, stance='balanced', unit_type='melee',
                      officer_record=_rec(o), name=n, discipline=2 if n == 'a1' else None) for y, o, n in zip(ys, officers, names)]
        return Army(name=faction, faction=faction, power=4, command=4, discipline=5, discipline_start=5, morale=6, morale_start=6, units=units)
    a, b = army('A', (20,), 1, ('oa',), ('a1',)), army('B', (22, 24), -1, ('oc', 'od'), ('b1', 'b2'))
    assert sorted((c['atom_a'].name, c['atom_b'].name) for c in find_contacts(a, b)) == [('a1', 'b1'), ('a1', 'b2')]
    before = {u.name: u.eff_morale for u in (*a.units, *b.units)}
    on_window, _t, _u = _window_hook(None, (), a, b, 100, duel=_duel_stub(felled='oa'), duel_inputs=_duel_inputs(a, b))
    with rngsource.using(draw.seeded(draw.H2("b30_03_officer_once", 1))):
        on_window(6)
    moved = {u.name: before[u.name] - u.eff_morale for u in (*a.units, *b.units)}
    assert abs(moved['a1'] - ROUT_CONTAGION_MORALE_HIT / 2) < 1e-9, moved
    assert not any(m for n, m in moved.items() if n != 'a1'), moved


def test_a_fall_is_kept_by_person_since_unit_names_repeat_and_one_officer_may_command_two_units():
    """The fall is kept by officer, not by unit name: unit names repeat across armies (`line`, `line_2`, ...), and one officer may command two units. A's `u` officer falls in his pair with B's `u`; A's other unit `w` is in contact with that same B `u`, whose officer has NOT
    fallen, so that pair still fights its round. Both pairs are asked of the `duel` (counted), and only A's `u` loses morale."""
    from modules.mass_battle.core.contact import find_contacts
    from modules.mass_battle.massbattle import _window_hook
    from engine.season.queries.inputs import PersonalCombatInput

    def army(faction, spec, adv):
        units = [Unit(shape='Line', troop_type='infantry', tier=2, starting_position=(25, y), advance_dir=adv, stance='balanced', unit_type='melee',
                      officer_record=_rec(o), name=n, discipline=2) for y, o, n in spec]
        return Army(name=faction, faction=faction, power=4, command=4, discipline=5, discipline_start=5, morale=6, morale_start=6, units=units)
    a = army('A', ((20, 'oa', 'u'), (24, 'ow', 'w')), 1)
    b = army('B', ((22, 'oc', 'u'),), -1)
    assert sorted((c['atom_a'].name, c['atom_b'].name) for c in find_contacts(a, b)) == [('u', 'u'), ('w', 'u')]
    asked, real = [], _duel_stub(felled='oa')
    duel = lambda inp, rng: asked.append(inp.fighters.claimants) or real(inp, rng)
    inputs = tuple(((ua.name, ub.name), PersonalCombatInput(claimants=(ua.officer_record.person, ub.officer_record.person), ends=(4, 4), wound_quantities=("felled",)))
                   for ua in a.units for ub in b.units)
    before = {(0, 'u'): a.units[0].eff_morale, (0, 'w'): a.units[1].eff_morale, (1, 'u'): b.units[0].eff_morale}
    on_window, _t, _u = _window_hook(None, (), a, b, 100, duel=duel, duel_inputs=inputs)
    with rngsource.using(draw.seeded(draw.H2("b30_03_fell_by_side", 1))):
        on_window(6)
    assert sorted(asked) == [('oa', 'oc'), ('ow', 'oc')], asked
    assert a.units[0].eff_morale < before[(0, 'u')] and a.units[1].eff_morale == before[(0, 'w')] and b.units[0].eff_morale == before[(1, 'u')]
    # one person officering BOTH of A's units: he falls in his first pair and fights no second pair, and his second unit loses nothing
    a2 = army('A', ((20, 'oa', 'u'), (24, 'oa', 'w')), 1)
    b2 = army('B', ((22, 'oc', 'u'),), -1)
    asked.clear()
    inputs2 = tuple(((ua.name, ub.name), PersonalCombatInput(claimants=(ua.officer_record.person, ub.officer_record.person), ends=(4, 4), wound_quantities=("felled",)))
                    for ua in a2.units for ub in b2.units)
    w_before = a2.units[1].eff_morale
    on_window2, _t2, _u2 = _window_hook(None, (), a2, b2, 100, duel=duel, duel_inputs=inputs2)
    with rngsource.using(draw.seeded(draw.H2("b30_03_one_officer_two_units", 1))):
        on_window2(6)
    assert asked == [('oa', 'oc')], asked
    assert a2.units[1].eff_morale == w_before

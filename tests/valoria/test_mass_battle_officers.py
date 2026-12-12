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
                          loyalties=(0.0, 0.0), loyalty_gain=0, geography=geo, condition_scale=scale, members=(('a',), ('b',)), max_bouts=bouts,
                          interventions=interventions)
    return replace(inp, orders_of_battle=(a_oob, b_oob))


def _standing_record(posts, riding):
    """A three-unit army RECORD built through the record's own verbs (`van`, `centre`, `reserve`: 300 men of one cohort each, the posts `posts` names),
    the commander riding with unit `riding`. Returns its order of battle, the one reader the battle uses."""
    from modules.mass_battle import armyrecord as A
    rec = A.new('fac_a')
    for name, post in zip(('van', 'centre', 'reserve'), posts):
        rec = A.assign(A.raised(A.form(rec, name, 'heavy_infantry'), 'c_' + name, 'heavy_infantry', 300), name, 'c_' + name, 300)
        rec = A.order(rec, name, post=post)
    return A.to_order_of_battle(A.set_commander_post(rec, riding))


def test_a_forward_post_buys_obedience_and_costs_exposure(monkeypatch):
    """27D gate 3. The same army and the same commander, riding with the van (forward) against riding with the unit at the `reserve` post, n 400, the
    draw on, a decider that gives one improvised order at each window: forward, the orders are obeyed at once more often, and the share of fields in which
    his own unit lost men is higher; each difference beyond two standard errors of the difference of two shares. FALSIFIER (the item's): a forward post
    that costs nothing, or buys nothing. Obedience is read off `give_order`'s verdict for side A's orders (the one draw); the exposure off the part
    the commander's unit fed (`fight_loss` above 0), its cohort named by the record's `drawn`.
    READING at B20.17 (n 400, 48 s): exposure holds, 397 of 400 fields forward against 1 of 400 in reserve, by where the unit stands. Obedience does NOT: 578 of 800 either
    way, because a distance step is `ORDER_OBEY['reach']` (a quarter of the 387-cell field) and a window finds every unit of an army within about 5 cells of every other, so
    `reach_steps` is 0 whichever post he rides at. The assertion on it is RED, as the falsifier says it would be. Control, run once and not kept: with `reach` planted at half a
    cell the same orders to the van are obeyed at once 220 of 300 riding with the van and 79 of 300 riding in reserve, so the instrument sees a post where a distance exists."""
    from engine.dice_engine import draw
    from modules.mass_battle import massbattle as MB
    from modules.mass_battle.massbattle import CommanderAction, resolve_field
    monkeypatch.setitem(_mb_config.ORDER_OBEY, 'arm', 'on')
    verdicts = []
    real = MB.give_order

    def spy(army, sub, behaviour, t, foe=None):
        verdict = real(army, sub, behaviour, t, foe)
        if army.faction == 'A':
            verdicts.append(verdict)
        return verdict

    monkeypatch.setattr(MB, 'give_order', spy)

    def decide(view):
        if view.side != 'A':
            return CommanderAction('none')
        names = [row[0] for row in view.units]
        return CommanderAction('order', unit=names[view.window % len(names)], arg={'stance': 'hold' if view.window % 2 else 'aggressive'})

    posts = ('centre', 'left', 'reserve')
    foe = MB.OrderOfBattle(tuple(MB.UnitRow(n, 'heavy_infantry', 300.0, post=p) for n, p in zip(('b_left', 'b_right', 'b_rear'), ('left', 'right', 'reserve'))))

    def fields(riding, n=400):
        inp = _field_input(_standing_record(posts, riding), foe)
        obeyed = orders = struck = 0
        for seed in range(n):
            verdicts.clear()
            got = resolve_field(inp, draw.seeded(draw.H2('b20_17_post', seed)), decide=decide)
            orders += len(verdicts)
            obeyed += verdicts.count('obeyed')
            struck += next(p for p in got.attacker.parts if p.id == 'c_' + riding).fight_loss > 0
        return obeyed, orders, struck, n

    def margin(a, na, b, nb):
        """`a`'s share less `b`'s, and two standard errors of that difference (the two shares' binomial variances summed)."""
        pa, pb = a / na, b / nb
        return pa - pb, 2 * ((pa * (1 - pa) / na + pb * (1 - pb) / nb) ** 0.5)

    f_obeyed, f_orders, f_struck, n = fields('van')
    r_obeyed, r_orders, r_struck, _n = fields('reserve')
    assert f_orders >= 400 and r_orders >= 400, (f_orders, r_orders)
    d_obey, e_obey = margin(f_obeyed, f_orders, r_obeyed, r_orders)
    d_hit, e_hit = margin(f_struck, n, r_struck, n)
    print(f"\nB20.17 gate 3, n {n}: obeyed at once forward {f_obeyed}/{f_orders}, reserve {r_obeyed}/{r_orders} (diff {d_obey:+.4f}, 2 SE {e_obey:.4f}); "
          f"his unit struck forward {f_struck}/{n}, reserve {r_struck}/{n} (diff {d_hit:+.4f}, 2 SE {e_hit:.4f})")
    assert d_obey > e_obey > 0, "a forward post bought no obedience beyond two standard errors"
    assert d_hit > e_hit > 0, "a forward post cost no exposure beyond two standard errors"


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

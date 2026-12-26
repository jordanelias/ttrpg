"""A second weapon carried by a unit (`references/troops.yaml`: A SECOND WEAPON; `proposals/2026-12-25-unit-roster.md`, section 8): it slows and tires the men who carry it by the rule a person's kit is charged by, and it gives
them something to fight with where the first weapon does not serve. Each row that carries two is read beside the row it is named for, on the same seeds, so the second weapon is the one thing changed."""
import copy

import pytest

from engine.dice_engine import draw as _draw
from engine.season.queries.inputs import MassBattleInput
from engine.season.seam.ladder import field_degree
from engine.season.data.fixtures import DEFAULT_FIXTURES
from engine.season.data.rosters import LOST, WON
from modules.combat import combat_systems
from modules.combat.combatant import Combatant
from modules.combat.config import CFG
from modules.mass_battle import massbattle, rngsource
from modules.mass_battle.core.contact_draw import fighter
from modules.mass_battle.hierarchy.units import Army, Unit
from modules.mass_battle.orchestration import run_battle
from modules.mass_battle.orderofbattle import OrderOfBattle, UnitRow
from modules.mass_battle.troop_types import table

_SCALE = DEFAULT_FIXTURES.get('condition_scale')
PAIRS = (('pike', 'pikes_with_swords'), ('archers', 'archers_with_spears'), ('archers', 'archers_with_swords'))       # one weapon, and the same men with two


def _march(troop_type):
    """`(cells marched in the open in 6 ticks, mean stamina after 18 ticks of melee)` of a body of `troop_type`."""
    def army(name, unit):
        return Army(name=name, faction=name, power=4, command=4, discipline=5, discipline_start=5, morale=6, morale_start=6, units=[unit], dr=1)

    def body(tt, row, way, ut='melee'):
        return Unit.of_type(tt, 'Line', 2, (row, 190), troops=600, width=3, depth=4, advance_dir=way, unit_type=ut, stance='balanced')
    with rngsource.using(_draw.seeded(_draw.H2('second_weapon', 1))):
        walker = body(troop_type, 300, -1)
        start = walker.centroid()[0]
        run_battle(army('A', walker), army('B', body('levy', 60, 1)), max_ticks=6)
        fighter = body(troop_type, 200, -1)
        ours = army('A', fighter)
        run_battle(ours, army('B', body('pike', 194, 1)), max_ticks=18)
    return start - walker.centroid()[0], sum(b.stamina for b in ours.col_grid) / len(ours.col_grid)


def test_a_second_weapon_slows_and_tires_the_men_who_carry_it(monkeypatch):
    """Game-state, lane mass_battle, ~2 s. The same men with a second weapon march fewer cells in the same ticks and end the same melee with less stamina than with one. Control: with strength enough to carry both
    they march and tire exactly as with one, so it is the load and not the row. The price is a person's: the two factors the unit is charged by are the ratios of `combat_systems.act_cost` and `close_rate` with the same shortfall
    and without it. Falsifier: a second weapon that costs nothing, or costs a unit what it would not cost a man."""
    from engine.substrate import combat_kit
    from tools import export_troops
    checked = 0
    for one, two in PAIRS:
        (far, fresh), (near, tired) = _march(one), _march(two)
        assert near < far and tired < fresh, f'{two} marched {near:.2f} of {far:.2f} cells and kept {tired:.1f} of {fresh:.1f} stamina'
        doc = copy.deepcopy(table._data())
        doc['troops'][two]['strength'] = 10
        doc['carry'] = export_troops.carry(doc)
        with monkeypatch.context() as m:
            m.setattr(table, '_data', lambda: doc)
            assert _march(two) == (far, fresh), f'{two}, strong enough for both, is still slowed or tired'
        checked += 1
    assert checked == 3
    row = table.row_of('pikes_with_swords')
    short = combat_kit.carry_demand_of((table._data()['arms'][row['secondary']]['mass_kg'],), row['armour']) - row['strength']
    loaded, light = (combat_systems.act_cost(Combatant('p', weapon='spear', armor=row['armour'], short=s), 0, CFG) for s in (short, 0.0))
    slow, quick = (combat_systems.close_rate(Combatant('p', weapon='spear', armor=row['armour'], short=s), 0, 0, 1.0, CFG) for s in (short, 0.0))
    assert short > 0 and table.carry_factors_of('pikes_with_swords') == pytest.approx((loaded / light, slow / quick), abs=1e-4)


def _field(attackers, defender, seed, orders=()):
    rows = tuple(UnitRow(t, t, float(n), role=r) for t, n, r in attackers)
    t, n, r = defender
    sides = (OrderOfBattle(rows, drawn=tuple((u.name, u.name, u.troops) for u in rows)), OrderOfBattle((UnitRow(t, t, float(n), role=r, standing_orders=orders),), drawn=((t, t, float(n)),)))
    inp = MassBattleInput(weights=((1.0,), (1.0,)), territory=None, fort_level=0.0, stances=(0.0, 0.0), walls_dr=None, origin=None, geography={}, condition_scale=_SCALE, orders_of_battle=sides,
                          max_bouts=table.deployment()['max_bouts'])
    return massbattle.resolve_field(inp, _draw.seeded(_draw.H2('second_weapon', seed)))


def test_a_second_weapon_serves_where_the_first_does_not(monkeypatch):
    """Game-state, lane mass_battle, ~10 s. ARCHERS WITH SPEARS, reached by as many heavy foot: ordered to take up their spears they win most of the fields, and with no order (the control: the same men, the bow in hand)
    they lose most. The change costs the tick it is made in: in a melee already joined they fell no one that tick, where the same men who keep the bow do. PIKES WITH SWORDS, struck at the side by light foot while heavy foot holds their front: the men who came round
    lose more of their number than to the same men under the same load with a dagger there (the control: a change of load moves the pace, and the pace alone moves this loss more than the sword does). n 40. The order that waits on being struck there (`flanked`) is taken. An order to take up a second weapon is refused by name for a kind that carries none, a standing order and a commander's alike.
    Falsifier: the order changes nothing, the change is free, or the sword at the side does no more than the dagger."""
    n, heavy, take_up = 40, ('heavy_infantry', 600, None), (('enemy_range:3', {'in_hand': 'secondary'}),)

    def archers(orders):
        """`(won, lost)` of the archers with spears, the defenders."""
        bands = [field_degree(_field([heavy], ('archers_with_spears', 600, 'VolleyLine'), s, orders)) for s in range(n)]
        return sum(b == LOST for b in bands), sum(b == WON for b in bands)

    def lost_round_the_side(pikes):
        """The mean share of the light foot sent round the side that falls."""
        fields = [_field([heavy, ('light_infantry', 300, 'Flanker')], (pikes, 600, None), s) for s in range(n)]
        return sum(next(p.fight_loss for p in f.attacker.parts if p.id == 'light_infantry') for f in fields) / n
    ordered, unordered = archers(take_up), archers(())
    swords = lost_round_the_side('pikes_with_swords')

    def forget():                                                                   # the loader's cached views, which would not know the control's name
        for view in (table._stats, table._mounted, table._menus, table._sites):
            view.cache_clear()
    doc = copy.deepcopy(table._data())
    doc['troops']['pikes_swordless'], doc['carry']['pikes_swordless'] = dict(doc['troops']['pikes_with_swords'], secondary=None), doc['carry']['pikes_with_swords']
    try:
        with monkeypatch.context() as m:
            m.setattr(table, '_data', lambda: doc)
            forget()
            daggers = lost_round_the_side('pikes_swordless')
    finally:
        forget()
    print(f'\nsecond weapon, n={n}: archers with spears (won, lost) ordered {ordered}, not ordered {unordered}; light foot lost at the side of pikes with swords {swords:.3f}, with daggers and the same load {daggers:.3f}')
    assert ordered[0] > n / 2 and unordered[1] > n / 2
    assert swords > daggers
    fired = [o for s in range(n) for o in _field([heavy, ('light_infantry', 300, 'Flanker')], ('pikes_with_swords', 600, None), s, (("flanked", {"in_hand": "secondary"}),)).report.orders_fired]
    assert any(trigger == 'flanked' for *_, trigger in fired), f'pikes struck at the side never took the order that waits on it: {fired}'

    def felled(change):
        """The heavy foot that archers with spears fell in one tick of a melee already joined, and in the tick after it; `change`: they take up their spears before the first."""
        men = Unit.of_type('archers_with_spears', 'Line', 2, (200, 190), troops=600, width=6, depth=2, advance_dir=-1, unit_type='ranged', stance='balanced')
        foe = Unit.of_type('heavy_infantry', 'Line', 2, (194, 190), troops=600, width=6, depth=2, advance_dir=1, stance='balanced')
        ours, theirs = (Army(name=k, faction=k, power=4, command=4, discipline=5, discipline_start=5, morale=6, morale_start=6, units=[u], dr=1) for k, u in (('A', men), ('B', foe)))
        with rngsource.using(_draw.seeded(_draw.H2('second_weapon', 1))):
            run_battle(ours, theirs, max_ticks=4)
            if change:
                men.rearm('secondary')
            left = [foe.cur_troops]
            for _ in range(2):
                run_battle(ours, theirs, max_ticks=1)
                left.append(foe.cur_troops)
        return left[0] - left[1], left[1] - left[2], men.unit_type, fighter(men)[0]
    kept, changed = felled(False), felled(True)
    print(f'heavy foot felled in the tick of the change and the tick after: bow kept {kept}, spears taken up {changed}')
    assert kept[0] > 0 and kept[2:] == ('ranged', 'dagger')
    assert changed[0] == 0, 'the change of weapon is free'
    assert changed[1] > 0 and changed[2:] == ('melee', 'spear'), 'the change of weapon never ends, or the spears are not in hand'
    with pytest.raises(ValueError, match='no second weapon'):
        _field([heavy], ('pike', 600, None), 0, take_up)
    pikes = Army(name='A', faction='A', power=4, command=4, discipline=5, discipline_start=5, morale=6, morale_start=6, units=[Unit.of_type('pike', 'Line', 2, (200, 190), troops=600, width=3, depth=4, name='pike')], dr=1)
    with pytest.raises(ValueError, match='no second weapon'):
        massbattle._action_order(massbattle.CommanderAction('order', 'pike', {'in_hand': 'secondary'}), pikes)

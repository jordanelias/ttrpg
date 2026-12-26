"""Losses drawn on a unit that has not that many men fell only the men it has: the army's strength stays the sum of its cells."""
from engine.dice_engine import draw
from modules.mass_battle import rngsource
from modules.mass_battle.battle_loop import run_battle
from modules.mass_battle.hierarchy.units import Army, Unit

from ._conservation import assert_troop_conservation

TARGET = 100   # fewer men than either volley drawn at it would fell, so the second volley finds nobody left


def _army(faction, bodies):
    return Army(name=faction, faction=faction, power=4, command=4, discipline=5, discipline_start=5, morale=6,
                morale_start=6, units=bodies, dr=1)


def test_two_volleys_on_one_small_unit_charge_the_army_for_the_men_it_had():
    shooters = [Unit.of_type('archers', 'Line', 2, (20, col), troops=3000.0, width=10, depth=3, advance_dir=1, unit_type='ranged')
                for col in (10, 24)]
    target = Unit.of_type('skirmishers', 'Line', 2, (30, 18), troops=float(TARGET), width=1, depth=1, advance_dir=-1)
    reserve = Unit.of_type('heavy_infantry', 'Line', 2, (45, 18), troops=2000.0, width=10, depth=2, advance_dir=-1)
    a, b = _army('A', shooters), _army('B', [target, reserve])
    with rngsource.using(draw.seeded(draw.H2('test_mass_battle_volley_overkill', 1))):
        run_battle(a, b, max_ticks=1)
    assert target.troop_total() == 0, "the fixture no longer overkills the target"
    assert assert_troop_conservation(a, b, context='after one tick') == 2


def test_melee_on_a_near_empty_front_charges_the_army_for_the_men_it_had():
    attacker = Unit.of_type('heavy_infantry', 'Line', 2, (30, 18), troops=3000.0, width=10, depth=3, advance_dir=1)
    remnant = Unit.of_type('skirmishers', 'Line', 2, (33, 22), troops=1.0, width=1, depth=1, advance_dir=-1)
    reserve = Unit.of_type('heavy_infantry', 'Line', 2, (60, 18), troops=2000.0, width=10, depth=2, advance_dir=-1)
    a, b = _army('A', [attacker]), _army('B', [remnant, reserve])
    with rngsource.using(draw.seeded(draw.H2('test_mass_battle_volley_overkill', 2))):
        run_battle(a, b, max_ticks=3)
    assert remnant.troop_total() == 0, "the fixture no longer empties the front"
    assert assert_troop_conservation(a, b, context='after the front is emptied') == 2

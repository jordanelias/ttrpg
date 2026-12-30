"""[ED-MB-0041 Tier-2] The atomized fixing-force relation is read over the FULL tick.

`_front_fixers` answers "is this defender pinned frontally by some enemy OTHER than the one currently
hitting it?" — the fixing-force half of envelopment (the centre holds them, the wings take them in the
flank). Read off part of the tick, a defender fixed by one body and flanked by another looks free to wheel.
"""
import os, sys
_SIM = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'sim'))
if _SIM not in sys.path:
    sys.path.insert(0, _SIM)

from modules.mass_battle.orchestration import _compute_front_fixers
from systems.mass_battle.sim.engine import build_army, SIDE_A_START_ROW, SIDE_B_START_ROW


def _sub(faction, row, col, advance_dir):
    """One Line subunit at (row, col) advancing along `advance_dir` (+1 = increasing row)."""
    army = build_army([{'shape': 'Line', 'troop_type': 'infantry', 'troops': 300.0,
                        'concentration': 100.0, 'starting_position': (row, col)}],
                      faction, faction)
    su = army.units[0]
    su.advance_dir, su._facing = advance_dir, (float(advance_dir), 0.0)
    return su


def _pair(a, b):
    return {'atom_a': a, 'atom_b': b,
            'a_cells': a.cell_ids(), 'b_cells': b.cell_ids()}   # a contact names its cells by id


def _scenario():
    """Defender D faces +row. E_front sits ahead of it (GREEN arc); E_flank sits to its side.

    That is the minimal Cannae shape: one body fixes the front, a second takes the flank.
    """
    D = _sub('A', SIDE_A_START_ROW, 20, +1)
    dr, dc = D.centroid()
    E_front = _sub('B', int(round(dr)) + 6, int(round(dc)), -1)     # dead ahead of D
    E_flank = _sub('B', int(round(dr)), int(round(dc)) + 12, -1)    # off D's shoulder
    E_flank._facing = (0.0, -1.0)                                    # and looking at him: its front, the one facing a unit has
    return D, E_front, E_flank


def test_frontal_contact_registers_a_fixer_and_a_flank_contact_does_not():
    """The relation itself: only an enemy in the defender's GREEN (front) arc fixes it."""
    D, E_front, E_flank = _scenario()
    ff_front = _compute_front_fixers([_pair(E_front, D)])
    ff_flank = _compute_front_fixers([_pair(E_flank, D)])
    assert id(E_front) in ff_front.get(id(D), set()), \
        "an enemy dead ahead of the defender must register as a frontal fixer"
    assert id(E_flank) not in ff_flank.get(id(D), set()), \
        "an enemy off the defender's shoulder is not in its front arc and must not fix it"


def test_fixed_by_other_is_partition_dependent_so_scope_must_be_the_whole_tick():
    """The defect: evaluate the flank pair ALONE and the defender reads as unfixed.

    `a_fixed_other` is `fixers[D] - {the atom currently hitting D}`. With only the flank pair in scope
    that set is empty (D is 'free to wheel'); with the whole tick in scope the frontal fixer is present
    and the flank hit lands with the zone penalty. Same defender, same tick — different answer purely
    from how the pairs were partitioned.
    """
    D, E_front, E_flank = _scenario()
    flank_only = _compute_front_fixers([_pair(E_flank, D)])
    whole_tick = _compute_front_fixers([_pair(E_front, D), _pair(E_flank, D)])

    fixed_group_scoped = bool(flank_only.get(id(D), set()) - {id(E_flank)})
    fixed_tick_scoped = bool(whole_tick.get(id(D), set()) - {id(E_flank)})

    assert not fixed_group_scoped, "one pair's view loses the frontal fixer"
    assert fixed_tick_scoped, "tick-scoped view must retain the frontal fixer"

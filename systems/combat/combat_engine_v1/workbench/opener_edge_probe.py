"""Opener-edge probe -- what an unexpected attack is worth to the man who opens it (B37.15, UPR §6 edit 0; D-41 B).

Two arms over the same fights: the MIRROR CONTROL, the host's `fight.py::fight` between two Combatants at the class's
own defaults with `PersonalCombatInput.opener_edge` at `None`; and the PROBE ARM, the same input with `opener_edge` at a
named level of `sigma_leverage.LEVEL_SIGMA`. The opener is the input's first party (`claimants[0]`, the actor
`seam/wrappers/combat.py::combat_input` puts first). Fight `i` of either arm is drawn on the one keyed `Draw`
`H2("opener_edge_probe", i)`, and the edge adds no draw and moves none, so the two arms differ only where the edge
changed a roll.

Prints, per arm, the opener's felled share over `n` fights with its 95% interval (normal approximation), and the
difference (control minus probe) with the 95% interval of a difference of two independent shares (conservative
for these paired fights). At `None` the arms are the same fights and the difference is 0 exactly.

The caller is workplan item B37.15 (`opener_edge_probe.py` at `None`, arms equal; at `moderate`, the probe arm's
felled share below the control by more than the interval), the UPR §6 live gate; B98's flip of
`Fixtures surprise_level` reads it again. No CI step runs it.

CLI:
    PYTHONHASHSEED=0 python systems/combat/combat_engine_v1/workbench/opener_edge_probe.py [level|None] [n]
"""
import math
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..')))  # the repository root
from engine.dice_engine import draw
from engine.season.queries.inputs import PersonalCombatInput
from modules.combat import attributes, fight

N_DEFAULT = 6000
END = attributes.DEFAULT['end']     # the class's own endurance: both parties at every default


def _input(level):
    kw = {} if level is None else dict(opener_edge=level)
    return PersonalCombatInput(claimants=('A', 'B'), ends=(END, END), wound_quantities=(), **kw)


def felled_count(level, n):
    """How many of `n` fights felled the opener `A`, at `opener_edge=level` (`None`: the mirror control)."""
    inp = _input(level)
    return sum(1 for i in range(n)
               if fight.fight(inp, draw.seeded(draw.H2("opener_edge_probe", i))).wounds['A'].felled)


def _half(p, n):
    return 1.96 * math.sqrt(p * (1 - p) / n)


def main(argv):
    level = None if len(argv) < 2 or argv[1] == 'None' else argv[1]
    n = int(argv[2]) if len(argv) > 2 else N_DEFAULT
    k0, k1 = felled_count(None, n), felled_count(level, n)
    p0, p1 = k0 / n, k1 / n
    diff, half = p0 - p1, 1.96 * math.sqrt(p0 * (1 - p0) / n + p1 * (1 - p1) / n)
    print(f"n={n} per arm")
    print(f"mirror control (None): opener felled {k0} = {p0:.4f} +/- {_half(p0, n):.4f}")
    print(f"probe arm ({level}): opener felled {k1} = {p1:.4f} +/- {_half(p1, n):.4f}")
    print(f"control - probe = {diff:+.4f} +/- {half:.4f}  ->  {'BELOW by more than the interval' if diff > half else 'not separated'}")
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))

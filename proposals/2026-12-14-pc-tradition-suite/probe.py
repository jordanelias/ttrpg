"""probe.py — the instrument behind the per-lever table and the heavy-lever sweep in 00_head.md. Read-only against `modules/combat/`.

One synthetic level-1 ability on a lever, held by A against an untrained B on the same weapon, paired seeds: the control is the
same A with no ability. It reports dScore (A's mean result, -1/0/+1, times 100, probe minus control), flip (share of seeds whose
result differs) and texture (share whose event trace differs at all, so any lever that moves a sigma reads 100%). The probe
ability lives in this process's copy of the ability tables; nothing is written to disk.

    python -I probe.py --levers [n]    every live lever, eight weapons, factor x1.25 (mitigators x0.75 / x0.4, bonuses +0.15 / +0.25)
    python -I probe.py --sweep [n]     the five heavy levers at x1.03, 1.05, 1.08, 1.12 on longsword, spear, mace

The head's figures came from the same logic run at n = 300 (--levers) and n = 400 (--sweep). Re-running reproduces them to
within sampling error (about +-4 points on a difference); the seeds are the same, so a re-run at the same n is exact.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, 'systems', 'combat', 'combat_engine_v1', 'workbench'))

from modules.combat import ability_primitives as AP, attributes as AT     # noqa: E402
from modules.combat.combatant import Combatant                              # noqa: E402
from modules.combat.config import CFG                                       # noqa: E402
from fight_trace import run_traced_fight                                    # noqa: E402

BONUS = {'counter_success': 0.15, 'anti_overcommit': 0.25}
MITIGATOR = {'choke_control': 0.75, 'edge_grab': 0.4}
HEAVY = ('visual', 'precommit', 'tempo', 'balance', 'measure')


def cell(lever, op, value, weapon, n):
    AP.ABILITIES['_probe'] = dict(tradition='german', grade='PROBE', lever=lever, op=op, value=value, desc='probe')
    AP.TRADITION_KIT['german'] = [a for a in AP.TRADITION_KIT['german'] if a != '_probe'] + ['_probe']
    on, off, tex = [], [], 0
    for s in range(n):
        r1, e1 = run_traced_fight(Combatant('A', weapon=weapon, tradition='german', equipped={'_probe': 1}), Combatant('B', weapon=weapon, tradition='german'), cfg=CFG, seed=s)
        r0, e0 = run_traced_fight(Combatant('A', weapon=weapon, tradition='german'), Combatant('B', weapon=weapon, tradition='german'), cfg=CFG, seed=s)
        on.append(r1); off.append(r0); tex += repr(e1) != repr(e0)
    return ((sum(on) - sum(off)) / n * 100, sum(a != b for a, b in zip(on, off)) / n * 100, tex / n * 100)


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else '--levers'
    n = int(sys.argv[2]) if len(sys.argv) > 2 else (400 if mode == '--sweep' else 300)
    print("| lever | factor | weapon | dScore | flip % | texture % |\n|---|---|---|---|---|---|")
    if mode == '--sweep':
        jobs = [(lv, '*', f, w) for lv in HEAVY for f in (1.03, 1.05, 1.08, 1.12) for w in ('longsword', 'spear', 'mace')]
    else:
        jobs = [(s.key, '+' if s.key in BONUS else '*', BONUS.get(s.key, MITIGATOR.get(s.key, 1.25)), w)
                for s in AT.LEVERS for w in ('longsword', 'rapier', 'spear', 'glaive', 'mace', 'bec_de_corbin', 'dagger', 'unarmed')]
    for lv, op, v, w in jobs:
        d, fl, tx = cell(lv, op, v, w, n)
        print(f"| {lv} | {op}{v} | {w} | {d:+.1f} | {fl:.1f} | {tx:.1f} |", flush=True)

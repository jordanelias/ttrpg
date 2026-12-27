#!/usr/bin/env python3
"""stress_matrix.py -- write the synthetic stress scenarios as case files `run_cases.py` reads.

    python systems/mass_battle/sim/stress_matrix.py OUTDIR      # OUTDIR/{ladder,boundary,matchup,field,templates,orders,headcount}.json

What is varied is in `stress_matrix.json`. No predicates: these fields are read by the count ledger and the anomaly
detectors. Reference only (CLAUDE.md section 0.05).
"""
from __future__ import annotations

import json
import math
import os
import sys

import yaml

def army(spec: dict, template: dict, total: float, label: str, max_units: int = 11) -> dict:  # [JUSTIFIED: stress-scenario size or seed count, varied on purpose, no game value]
    """A side of `total` men on a sourced template (`cases/compositions.json`): each row's share, cut under the unit ceiling.
    Where the cuts pass the army's unit cap, the largest unit types keep their posts and the whole is cut into the fewest
    lines the ceiling allows, so the headcount is exact at every size."""
    units = []
    for row in template['units']:
        troops = total * row['share']
        cuts = max(1, math.ceil(troops / spec['max_unit']))
        units += [{'name': f"{row['name']}_{i + 1}" if cuts > 1 else row['name'], 'troop_type': row['troop_type'],
                   'troops': troops / cuts, 'post': row['post']} for i in range(cuts)]
    if len(units) > max_units:
        cuts = math.ceil(total / spec['max_unit'])
        units = [{'name': f'line{i + 1}', 'troop_type': 'heavy_infantry', 'troops': total / cuts, 'post': 'centre'}
                 for i in range(cuts)]
    return {'label': label, 'units': units, 'strategy': template['strategy'], 'formation': template['formation']}


ACROSS = {'left': 'right', 'right': 'left', 'wide_left': 'wide_right', 'wide_right': 'wide_left'}


def own_hands(side: dict) -> dict:
    """A defender's posts, swapped across. The engine's `left` is the lower field column for both sides and the defender
    faces the other way, so its own left hand is the column side the engine calls `right` (`orderofbattle.place_posts`)."""
    units = [dict(u, post=ACROSS.get(u['post'], u['post'])) if 'post' in u else u for u in side.get('units', [])]
    return dict(side, units=units) if units else side


def one_unit(kind: str, troops: float, label: str, **extra) -> dict:
    return {'label': label, 'units': [dict({'name': 'body', 'troop_type': kind, 'troops': troops}, **extra)]}


def case(cid: str, attacker: dict, defender: dict, **extra) -> dict:
    return dict({'id': cid, 'title': cid, 'arms': {'field': {'attacker': attacker, 'defender': own_hands(defender)}}}, **extra)


def build(spec: dict, templates: dict, kinds: tuple) -> dict:
    groups = {}
    mixed = lambda s, total, label: army(s, templates[s['ladder_template']], total, label)
    groups['ladder'] = [case(f'ladder_{n}', mixed(spec, n, 'A'), mixed(spec, n, 'B'), seeds=spec['ladder_seeds'][str(n)])
                        for n in spec['ladder']]
    groups['ladder'] += [case(f'asym_{a}_v_{b}', mixed(spec, a, 'A'), mixed(spec, b, 'B'), seeds=4)  # [JUSTIFIED: stress-scenario size or seed count, varied on purpose, no game value]
                         for a, b in spec['asymmetry']]
    groups['boundary'] = [case(f'bound_{kind}_{n}', one_unit(kind, n, 'A'), one_unit(kind, n, 'B'), seeds=3)  # [JUSTIFIED: stress-scenario size or seed count, varied on purpose, no game value]
                          for kind, sizes in spec['boundary_troops'].items() for n in sizes]
    for count in spec['unit_counts']:
        side = lambda label: {'label': label, 'units': [{'name': f'u{i}', 'troop_type': 'heavy_infantry', 'troops': 500}  # [JUSTIFIED: stress-scenario size or seed count, varied on purpose, no game value]
                                                          for i in range(count)]}
        groups['boundary'].append(case(f'units_{count}', side('A'), side('B'), seeds=3))  # [JUSTIFIED: stress-scenario size or seed count, varied on purpose, no game value]
    n = spec['matchup_troops']
    groups['matchup'] = []
    for kind in kinds:
        groups['matchup'].append(case(f'vs_{kind}_attacks', one_unit(kind, n, kind), one_unit('heavy_infantry', n, 'heavy'), seeds=10))
        groups['matchup'].append(case(f'vs_{kind}_defends', one_unit('heavy_infantry', n, 'heavy'), one_unit(kind, n, kind), seeds=10))
    n = spec['terrain_troops']
    groups['field'] = [case(f'terrain_{t}', mixed(spec, n, 'A'), mixed(spec, n, 'B'), terrain=t, seeds=20, draw_label='terrain')  # [JUSTIFIED: stress-scenario size or seed count, varied on purpose, no game value]
                       for t in spec['terrains']]
    groups['field'] += [
        case('long_field', mixed(spec, n, 'A'), mixed(spec, n, 'B'), max_bouts=spec['long_bouts'], seeds=10),
        case('tired_attacker', mixed(spec, n, 'A'), mixed(spec, n, 'B'), entry_stamina=[0.2, 1.0], seeds=10),
        case('missile_duel', one_unit('archers', n, 'A'), one_unit('archers', n, 'B'), max_bouts=spec['long_bouts'], seeds=10),
        case('horse_runs_down_levy', one_unit('cavalry', n, 'A'), one_unit('levy', n, 'B'), max_bouts=spec['long_bouts'], seeds=10),
        case('horse_archers_v_foot', one_unit('mounted_archers', n, 'A'), one_unit('heavy_infantry', n, 'B'), max_bouts=spec['long_bouts'], seeds=10),
    ]
    n, other = spec['template_troops'], spec['template_pairs_vs']
    groups['templates'] = [case(f'tpl_{tid}', army(spec, t, n, tid), army(spec, templates[other], n, other), seeds=10)
                           for tid, t in templates.items()]
    groups['orders'] = []
    for name, row in spec['order_rows'].items():
        kind = 'pikes_with_swords' if name == 'rearm' else 'cavalry' if 'pursu' in name else 'heavy_infantry'
        groups['orders'].append(case(f'order_{name}', one_unit('heavy_infantry' if 'pursu' not in name else 'levy', 2000, 'A'),  # [JUSTIFIED: stress-scenario size or seed count, varied on purpose, no game value]
                                     one_unit(kind, 2000, 'B', standing_orders=[row]), seeds=10, max_bouts=10))  # [JUSTIFIED: stress-scenario size or seed count, varied on purpose, no game value]
    groups['headcount'] = [case(f'headcount_{a}_v_{b}', {'weight': a, 'label': f'weight {a}'}, {'weight': b, 'label': f'weight {b}'}, seeds=10)
                           for a, b in spec['headcount_weights']]
    return groups


def main(argv) -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, 'stress_matrix.json'), encoding='utf-8') as f:
        spec = json.load(f)
    with open(os.path.join(here, spec['compositions']), encoding='utf-8') as f:
        templates = {t['id']: t for t in json.load(f)['templates']}
    with open(os.path.join(here, spec['troop_roster']), encoding='utf-8') as f:
        roster = yaml.safe_load(f)['troops']
    kinds = tuple(k for k, row in roster.items() if row['morale'] is not None)   # no morale: no stat preset, not fieldable
    os.makedirs(argv[1], exist_ok=True)
    for name, cases in build(spec, templates, kinds).items():
        with open(os.path.join(argv[1], f'{name}.json'), 'w', encoding='utf-8') as f:
            json.dump(cases, f, indent=1)
        print(name, len(cases))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))

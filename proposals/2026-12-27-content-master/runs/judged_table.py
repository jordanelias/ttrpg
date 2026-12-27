"""Tabulates judged_results.jsonl (one row per run of judged.py on the AIMS branch, ab2a97ab)."""
import json, os
from collections import defaultdict
C = defaultdict(list); H = {'challenge', 'fight', 'open_case', 'warrant', 'arrest'}
for line in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'judged_results.jsonl')):
    d = json.loads(line); ok = [x.split(' ', 1) for x in d['four'] if '(refused)' not in x]
    church = [v for who, v in ok if who in ('Himlensendt', 'Klapp') and v in H]
    C[d['arm']].append((d['regard'], sum(o == 'heresy' for _, o in map(tuple, d['cases'])) or any('heresy' in c for c in d['cases']), len(church), church.count('fight')))
for arm, v in sorted(C.items()):
    print(f"{arm:11} runs {len(v)}  opinion of her after the speech", {n.split()[-1]: round(sum(x[0][n] for x in v) / len(v), 1) for n in v[0][0]},
          f" seasons with a heresy case {sum(bool(x[1]) for x in v)}  hostile acts by the two churchmen {sorted(x[2] for x in v)}  seasons with a fight {sum(x[3] > 0 for x in v)}")

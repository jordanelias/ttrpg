"""Tabulates judged_results.jsonl: one row per season of judged.py on the AIMS branch (ab2a97ab)."""
import json, os
from collections import defaultdict
C = defaultdict(list); her = 'p_npc_003'
for line in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'judged_results.jsonl')):
    d = json.loads(line); C[(d['arm'], d['gain'])].append(d)
def did(d, who, *verbs): return any(x == f'{who} {v}' for x in d['four'] for v in verbs)
print('seasons out of n in which ...  | opinion after: Church head, cardinal, sympathiser | heresy case | any case against her | cardinal fights her | cardinal challenges | sympathiser challenges | sympathiser offers a tie | words held at start>end')
for (arm, g), v in sorted(C.items()):
    m = lambda n: round(sum(d['regard'][n] for d in v) / len(v), 1)
    n = lambda f: sum(bool(f(d)) for d in v)
    print(f"{arm:10} weight {g}  n {len(v)} |", m('Arne Himlensendt'), m('Magnus Klapp'), m('Maret Uln'), '|', n(lambda d: any(c[0] == her and c[1] == 'heresy' for c in d['cases'])), '|',
          n(lambda d: any(c[0] == her for c in d['cases'])), '|', n(lambda d: did(d, 'Klapp', 'fight')), '|', n(lambda d: did(d, 'Klapp', 'challenge')), '|', n(lambda d: did(d, 'Uln', 'challenge')), '|',
          n(lambda d: did(d, 'Uln', 'tie')), '|', sorted({(d['words_start'], len(d['words'])) for d in v}))

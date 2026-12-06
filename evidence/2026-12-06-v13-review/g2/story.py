"""Play-back helper (scratch): the strongest in-play relationships of a long.py run, with the acts between the pair."""
import sys, pickle
from collections import Counter, defaultdict
r = pickle.load(open(sys.argv[1], 'rb')); S = len(r['snap']); persons = set(r['snap'][0]['persons'])
last = r['snap'][-1]['reg']
dyn = lambda v: v[1] + v[2]
def traj(a, b):
    return [round(sum(s['reg'].get((a, b), (0, 0, 0, 0))), 2) for s in r['snap']], [round(dyn(s['reg'].get((a, b), (0, 0, 0, 0))), 2) for s in r['snap']]
between = defaultdict(list)
for s, acts in enumerate(r['acts']):
    for (_, actor, verb, subj, to) in acts:
        for x in (subj, to):
            if x in persons and x != actor:
                between[frozenset((actor, x))].append((s, actor, verb, x))
def show(a, b, why):
    print(f"--- {why}: {a} -> {b}")
    t, d = traj(a, b); t2, d2 = traj(b, a)
    print(f"  regard {a}->{b} total {t}\n         dynamic {d}\n  regard {b}->{a} total {t2}\n         dynamic {d2}")
    print(f"  stored rows {a}: {[x for x in r['snap'][-1]['stance'].get(a, []) if x[0]==b]}  {b}: {[x for x in r['snap'][-1]['stance'].get(b, []) if x[0]==a]}")
    print(f"  acts between them: {between.get(frozenset((a, b)), [])[:30]}")
neg = sorted(last.items(), key=lambda kv: dyn(kv[1]))[:3]
pos = sorted(last.items(), key=lambda kv: -dyn(kv[1]))[:2]
for (a, b), v in neg: show(a, b, f'most negative dynamic regard at the end ({dyn(v):.2f})')
for (a, b), v in pos: show(a, b, f'most positive dynamic regard at the end ({dyn(v):.2f})')
top = sorted(between.items(), key=lambda kv: -len({s for s, *_ in kv[1]}))[:3]
for pair, acts in top:
    a, b = sorted(pair); show(a, b, f'pair with acts in the most seasons ({len({s for s,*_ in acts})})')

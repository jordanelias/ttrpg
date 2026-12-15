"""v16 merge order: DEPENDS ON edges (xcheck/edges.json) + v16 track map + plan pairs; SCC check and layering.
Run from scratchpad/xcheck (reads placed_raw.json, census.json, edges.json). Read-only on the repo."""
import collections, json, os, sys
os.chdir(os.path.join(os.path.dirname(__file__), '..', '..', 'xcheck'))
src = open('edges.py').read().split("edges=[]")[0]
exec(src)
edges = [tuple(e) for e in json.load(open('edges.json'))]
T = dict(track)
# v16 row moves (Jordan's seven, plus v16's placements)
MOVES = {'B51.21': 'R01.motion', 'B38.71': 'R01.motion', 'B51.13': 'R01.motion', 'B51.14': 'R01.motion',
         'B41.06': 'R04.c1', 'B37p.01': 'R04.c2', 'B28.03': 'R04.c3',
         'B98.14': 'R02.ch',                       # H053
         'B26.05': 'R04.c7', 'B26.07': 'R04.c7', 'B26.09': 'R04.c7',   # H134, §6.1
         'B23.05': 'R04.c4w', 'B28.08': 'R04.c3', 'B28.13': 'R04.c3', 'B32.22': 'R04.c3',
         'B36.13': 'R01.readers', 'B38.02': 'R01.readers'}
OUT = {'B32.21', 'B98.32', 'B11F2.10', 'B11F2.11'}   # deferred / held for Jordan
for h, t in MOVES.items(): T[h] = t
for h in OUT: T.pop(h, None)
# edges dropped by v16 decisions (§6.1): soft edges
DROP = {('B28.34', 'B28.10'), ('B28.34', 'B28.11'), ('B28.35', 'B28.10'), ('B32.14', 'B32.13'), ('B38.88', 'B38.85'),
        ('B39.11', 'B39.10'), ('B39.20', 'B39.17'), ('B47.04', 'B47.03'), ('B51.07', 'B38.53'), ('B51.07', 'B38.22'),
        ('B51.07', 'B38.23'), ('B51.15', 'B51.19'), ('B51.51', 'B38.23'), ('B98.36', 'B33.30'), ('B98.60', 'B39.32')}
CHO = ['R01.motion', 'R02.ch', 'R03.in', 'R04.c2', 'R04.c3', 'R04.c4', 'R04.c4w', 'R04.c5', 'R04.c6', 'R04.c7', 'R06.ch', 'R07.ch']
P = collections.defaultdict(set); why = collections.defaultdict(list)
def pair(a, b, w):
    P[a].add(b); why[(a, b)].append(w)
for t in CHO: pair('R08.in', t, 'slate repair (choose/options/questions_for)')
for a, d in edges:
    if (a, d) in DROP: continue
    if a in T and d in T and T[a] != T[d] and T[a] != 'COUNT':
        pair(T[d], T[a], f'{a}->{d}')
# v15 pairs kept, and v16 same-file / finding pairs
PAIRS = [('R01.readers', 'R01.motion', 'storybar/strife/arc'), ('R01.readers', 'R04.c1', 'chronicle/arc; H019 journal'),
         ('R01.readers', 'R04.c2d', 'aperture'), ('R01.readers', 'R04.c3', 'chronicle case_thread'),
         ('R01.motion', 'R07.ch', 'person_q believed_holder'), ('R01.motion', 'R04.c1', 'View'),
         ('R04.c2', 'R04.c4w', 'gate.py'), ('R04.c4', 'R04.c4w', 'marshal/surrender/mass_battle.py'),
         ('R09.mb', 'R04.c4', 'troops.yaml'), ('R04.c4', 'R07.ch', 'field fold B23.18'), ('R04.c4w', 'R07.ch', 'B23.18'),
         ('R04.c3', 'R01.motion', 'BR-2 / X-04; sigma.py same file (SCPC-2)'),
         ('R04.c2', 'R07.ch', 'H099 _eff_succeed'), ('R04.c6', 'R04.c4', 'H110 _eff_march (c6, c4, c4w)'),
         ('R04.c4', 'R04.c4w', 'H110 _eff_march'), ('R04.c3', 'R04.c6', 'H161 B50 licence before relief'),
         ('R04.c3', 'R04.c7', 'H118 B44.02 after S-R04.c3.01; effects_information.py'),
         ('R04.c4', 'R04.c7', 'H134 effects_information.py same file'),
         ('R04.c3', 'R07.ch', 'H204 B98.48 after S-R04.c3.01'), ('R04.c3', 'R04.c5', 'H150/H152 B28.06/.07 on B28.02/.05'),
         ('R04.c5', 'R04.c2d', 'H104 matter() same function; B37.16->B37.14'),
         ('R04.c2d', 'R07.ch', 'H201 B32.33 after deaths'), ('R02.ch', 'R06.ch', 'H027 B98.12 after R02.ch'),
         ('R04.c1', 'R06.ch', 'H196 B39.37 after B39.12'), ('R06.ch', 'R07.ch', 'H198 npc_registry.yaml same file'),
         ('R04.c3', 'R04.c2', 'contest_input, legitimacy, reception: c3 first (same functions)'),
         ('R04.c3', 'R04.c4w', 'H109 _eff_give: c3 first'), ('R04.c6', 'R04.c7', 'surveil row: c6 first'),
         ('R03.in', 'R05.del', 'Date.fired (S-R05.06 only)')]
for a, b, w in PAIRS: pair(a, b, w)
nodes = set(P) | {y for v in P.values() for y in v}
# Tarjan
idx, low, st, on, sccs, c = {}, {}, [], set(), [], [0]
sys.setrecursionlimit(10000)
def sc(v):
    idx[v] = low[v] = c[0]; c[0] += 1; st.append(v); on.add(v)
    for w in P[v]:
        if w not in idx: sc(w); low[v] = min(low[v], low[w])
        elif w in on: low[v] = min(low[v], idx[w])
    if low[v] == idx[v]:
        comp = []
        while True:
            w = st.pop(); on.discard(w); comp.append(w)
            if w == v: break
        if len(comp) > 1: sccs.append(comp)
for v in sorted(nodes):
    if v not in idx: sc(v)
print('CYCLES:', sccs if sccs else 'NONE')
for comp in sccs:
    for a in comp:
        for b in comp:
            if (a, b) in why: print('  ', a, '->', b, why[(a, b)][:3])
# layering (longest path)
indeg = {v: 0 for v in nodes}
for v in nodes:
    for w in P[v]: indeg[w] += 1
layer = {}; q = [v for v in nodes if indeg[v] == 0]; L = {v: 0 for v in q}
order = []
while q:
    v = q.pop(0); order.append(v)
    for w in sorted(P[v]):
        L[w] = max(L.get(w, 0), L[v] + 1); indeg[w] -= 1
        if indeg[w] == 0: q.append(w)
bylayer = collections.defaultdict(list)
for v in order: bylayer[L[v]].append(v)
for k in sorted(bylayer): print('layer', k, sorted(bylayer[k]))
# transitive reduction for printing
def reach(a, b, skip):
    seen = set(); stk = [x for x in P[a] if (a, x) != skip]
    while stk:
        x = stk.pop()
        if x == b: return True
        if x in seen: continue
        seen.add(x); stk += list(P[x])
    return False
red = sorted((a, b) for a in nodes for b in P[a] if not reach(a, b, (a, b)))
print('REDUCED EDGES:', len(red))
for a, b in red: print(f'  {a} -> {b}   ({"; ".join(why[(a, b)][:3])})')
json.dump({'red': red, 'layers': {k: sorted(v) for k, v in bylayer.items()}}, open('/tmp/claude-0/s/289966943522/scratchpad/harmonise/v16build/order.json', 'w'))
# remaining cross-track edges and how each is enforced
print('CROSS-TRACK DEPENDS EDGES (v16 map):')
for a, d in edges:
    if (a, d) in DROP: continue
    if a in T and d in T and T[a] != T[d]:
        print(f'  {a} ({T[a]}) needs {d} ({T[d]})')

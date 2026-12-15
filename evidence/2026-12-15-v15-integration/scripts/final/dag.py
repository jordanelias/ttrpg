"""Landing-level DAG: cycle check (Tarjan), layers, critical path, width."""
import collections
from final_map import *
def build(kinds=('HARD',)):
    G = collections.defaultdict(set); why = collections.defaultdict(list)
    nodes = {node(h) for h in TRACK if h not in HELD and TRACK[h] not in ('COUNT', 'R04.closer') and node(h) != 'R05.del/2'}
    for a, d, k, w in all_edges():
        if k not in kinds: continue
        na, nd = node(a), node(d)
        if TRACK[a] in ('COUNT', 'R04.closer') or TRACK[d] in ('COUNT', 'R04.closer') or 'R05.del/2' in (na, nd): continue
        if na != nd:
            G[nd].add(na); why[(nd, na)].append(f'{a} needs {d}')
    # landings of one track merge in order
    for t, last in LAST.items():
        for i in range(1, last):
            if f'{t}/{i}' in nodes and f'{t}/{i+1}' in nodes and t != 'R05.del':
                G[f'{t}/{i}'].add(f'{t}/{i+1}'); why[(f'{t}/{i}', f'{t}/{i+1}')].append('same track, in order')
    return nodes, G, why
def sccs(nodes, G):
    idx = {}; low = {}; st = []; on = set(); out = []; c = [0]
    def sc(v):
        idx[v] = low[v] = c[0]; c[0] += 1; st.append(v); on.add(v)
        for w in G[v]:
            if w not in idx: sc(w); low[v] = min(low[v], low[w])
            elif w in on: low[v] = min(low[v], idx[w])
        if low[v] == idx[v]:
            comp = []
            while True:
                w = st.pop(); on.discard(w); comp.append(w)
                if w == v: break
            if len(comp) > 1: out.append(comp)
    for v in sorted(nodes):
        if v not in idx: sc(v)
    return out
if __name__ == '__main__':
    nodes, G, why = build()
    cy = sccs(nodes, G)
    print('landings:', len(nodes)); print('cycles:', cy if cy else 'NONE')
    for comp in cy:
        for a in comp:
            for b in comp:
                if (a, b) in why: print('   ', a, 'before', b, ':', '; '.join(why[(a, b)][:4]))
    for (a, b), v in sorted(why.items()): print(f'{a:14} -> {b:14} {"; ".join(v[:3])}{" (+%d)" % (len(v)-3) if len(v) > 3 else ""}')

# ---- the one rule edge: `T0.in/1` (the marker, the one base re-record of the stored pins, the named-reds list) before any PR that moves a hash
EQUAL = {'T0.obs', 'R01.readers', 'R09.engine', 'R04.c1/1', 'T0.in/1', 'T0.in/2', 'R09.kernel', 'R04.c1g'}
NO_SLATE = set()
def build_full():
    nodes, G, why = build()
    nodes = set(nodes)
    for n in sorted(nodes):
        if n in EQUAL: continue
        G['T0.in/1'].add(n); why[('T0.in/1', n)].append('rule: a PR that moves a hash merges after the marker and the one base re-record')
    return nodes, G, why
def layers(nodes, G):
    indeg = collections.Counter(); 
    for u in G:
        for v in G[u]: indeg[v] += 1
    lay = {}; pred = {}
    order = [n for n in sorted(nodes) if indeg[n] == 0]
    for n in order: lay[n] = 0
    q = list(order)
    while q:
        u = q.pop(0)
        for v in sorted(G[u]):
            if lay.get(v, -1) < lay[u] + 1: lay[v] = lay[u] + 1; pred[v] = u
            indeg[v] -= 1
            if indeg[v] == 0: q.append(v)
    return lay, pred
def report():
    nodes, G, why = build_full()
    cy = sccs(nodes, G)
    lay, pred = layers(nodes, G)
    out = []
    out.append(f'PRs {len(nodes)}; cycles: {"NONE" if not cy else cy}')
    by = collections.defaultdict(list)
    for n, l in lay.items(): by[l].append(n)
    for l in sorted(by): out.append(f'layer {l} (width {len(by[l])}): ' + ', '.join(sorted(by[l])))
    end = max(lay, key=lambda n: (lay[n], n)); path = [end]
    while path[-1] in pred: path.append(pred[path[-1]])
    out.append('one longest chain: ' + ' -> '.join(reversed(path)) + f'  ({len(path)} landings)')
    ends = [n for n in lay if lay[n] == max(lay.values())]
    out.append('landings on the last layer: ' + ', '.join(sorted(ends)))
    return '\n'.join(out), lay, G, why
if __name__ == '__main__':
    print(); print(report()[0])

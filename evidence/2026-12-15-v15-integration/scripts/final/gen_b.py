"""Sections 2 to 4: the full view, the parallelism analysis, orchestration."""
from gen_a import *
import rows as _rows
T = _rows.elib.T['t']
SLICES = ['S-R01', 'S-R02', 'S-R03', 'S-R04', 'S-R05', 'S-R06', 'S-R07', 'S-R08', 'S-R09']
TITLE = {m.group(1): m.group(2) for m in re.finditer(r'### (S-R0\d)\. (.*)', T)}
def para(sl, label):
    a = T.index(f'### {sl}.'); b = T.find('\n### S-R0', a + 5)
    if b < 0: b = T.index('## 5. After the nine')
    sec = T[a:b]
    m = re.search(r'^\*\*' + re.escape(label) + r'.*$', sec, re.M)
    return m.group(0) if m else ''
SERVE_OVR = {'B52.03': 'S-R04', 'T0.06': 'T0', 'AUD-L09b-01': 'S-R04', 'AUD-L09b-05': 'S-R04', 'B38.01': 'S-R06', 'B38.02': 'S-R06', 'B98.14': 'S-R06', 'B37p.01': 'S-R07', 'B38.71': 'S-R05', 'T0.05': 'T0', 'S-R01.motion.04': 'S-R01', 'S-R04.c2.06': 'S-R04', 'S-R04.c5.06': 'S-R04'}
SERVES = {}
for r in FINAL:
    for h in r['handles']:
        SERVES[h] = SERVE_OVR.get(h, r['slice'])
for h in ('B44.08', 'B47.01', 'B45.03'): SERVES[h] = 'T0'
OWN_SLICE = {t: SLICE.get(t) for t in LANE}
FEED = collections.defaultdict(lambda: collections.defaultdict(list))   # slice -> track -> handles
for h, sl in SERVES.items():
    if h in TRACK: FEED[sl][TRACK[h]].append(h)
CLOSER = {'S-R01': 'R01.motion', 'S-R02': 'R02.ch', 'S-R03': 'R03.in', 'S-R04': 'R04.c2d', 'S-R05': 'R05.del', 'S-R06': 'R06.ch', 'S-R07': 'R07.ch', 'S-R08': 'R08.in', 'S-R09': 'R09.engine'}
def close_needs(sl):
    """PR nodes a slice's close waits on: every PR holding a row that serves it (HELD and external left out)."""
    ns = set()
    for t, hs in FEED[sl].items():
        if t in ('R05.thread', 'COUNT', 'R04.closer') or t in EXTERNAL: continue
        for h in hs:
            if h not in HELD and node(h) != 'R05.del/2': ns.add(node(h))
    if sl == 'S-R07': ns |= {'R04.c4/2', 'R04.c3j/1'}
    if sl == 'S-R01': ns |= set()
    return sorted(ns, key=lambda n: (LAY.get(n, 99), n))
def sec2():
    L = ['## 2. The full view', '',
         'Three tables: what each requirement needs and who feeds it; every track by lane; and the counts. §10 lists every finding with its owner and status; §9 every v14 row.', '',
         '### 2.1 The nine requirements and the tracks that feed them', '',
         'A track is named for the requirement most of its rows serve. A row on another track that serves the requirement is listed under *also read here*: that requirement\'s closer reads its line (§1.2 pt 7). **Closers read the union on `main`** (§1.4.2 (c)); a closer writes its own row and re-records the stored realm pins (§1.3).', '',
         '| requirement | row today (`requirements.yaml`) | tracks that feed it (lane) | also read here (rows on other tracks) | closer | the close reading waits on |', '|---|---|---|---|---|---|']
    for sl in SLICES:
        rt = clean(para(sl, 'Row today:')).replace('**Row today:**', '').split('**Outcome')[0].strip()
        own = [t for t in TRACK_ORDER if SLICE.get(t) == sl]
        feed = ', '.join(f'`{t}` ({LANE[t]}){" HELD" if t == "R05.thread" else ""}' for t in own)
        also = []
        for t in TRACK_ORDER:
            if t in FEED[sl] and SLICE.get(t) != sl:
                also.append(f'{fmt_handles(sorted(FEED[sl][t]))} (`{t}`)')
        L.append(f'| **R-{sl[3:]}** {TITLE[sl]} | {rt} | {feed} | {"; ".join(also) or "—"} | {CLOSER[sl]} | {", ".join("`"+n+"`" for n in close_needs(sl))} |')
    L += ['', 'THE COUNT (§8) reads all nine after the last close commit. The trunk (§4.2) feeds every requirement: `T0.obs`\'s base reading is what each closer quotes its delta against. Close readings run side by side (§1.4.3); only S-R05\'s commit is ordered, last.', '',
          '### 2.2 The nine lanes and their tracks', '',
          '| lane | track | what it is | serves | rows (HELD) | PRs | hash class | layer of its first and last PR (§3) |', '|---|---|---|---|---|---|---|---|']
    for ln in LANE_ORDER:
        for t in TRACK_ORDER:
            if LANE[t] != ln: continue
            hs = [h for h in TRACK if TRACK[h] == t]
            held = len([h for h in hs if h in HELD])
            ns = sorted({node(h) for h in hs if h not in HELD and node(h) in LAY}, key=lambda n: LAY.get(n, 99))
            lay = '—' if not ns or t in EXTERNAL or t == 'R05.thread' else (str(LAY[ns[0]]) if len(ns) == 1 else f'{LAY[ns[0]]} to {LAY[ns[-1]]}')
            if t in EXTERNAL: lay = 'other repository'
            sv = SLICE.get(t, '')
            sv = 'every lane (trunk)' if sv == 'T0' else sv.replace('S-R', 'R-')
            L.append(f'| {ln} | `{t}` | {TRK[t]["title"]} | {sv} | {len(hs)}{" (%d)" % held if held else ""} | {len(TRK[t]["prs"]) if t != "R05.thread" else 0} | {TRK[t]["hash"].split(" (")[0] if t not in EXTERNAL else "n/a"} | {lay} |')
    L += ['', 'S-R04\'s close is R04.c2d\'s (one row, S-R04.c4.03, sits with that closer); THE COUNT (§8: 13 rows) is lane IN\'s.', '']
    return L
def position_depth():
    """Longest chain of rows over HARD edges (in-track and cross-track)."""
    succ = collections.defaultdict(set); indeg = collections.Counter()
    hs = [h for h in TRACK if h not in HELD and TRACK[h] not in ('COUNT', 'R04.closer') and h != 'S-R05.06']
    for a, d, k, w in EDGES:
        if k == 'HARD' and a in hs and d in hs and a not in succ[d]:
            succ[d].add(a); indeg[a] += 1
    depth = {h: 1 for h in hs}; prev = {}
    q = [h for h in hs if indeg[h] == 0]
    seen = 0
    while q:
        u = q.pop(); seen += 1
        for v in succ[u]:
            if depth[u] + 1 > depth[v]: depth[v] = depth[u] + 1; prev[v] = u
            indeg[v] -= 1
            if indeg[v] == 0: q.append(v)
    assert seen == len(hs), ('row-level cycle', seen, len(hs))
    end = max(depth, key=lambda h: (depth[h], h)); chain = [end]
    while chain[-1] in prev: chain.append(prev[chain[-1]])
    cnt = collections.Counter(depth.values())
    return depth, list(reversed(chain)), cnt
DEPTH, CHAIN, DCNT = position_depth()
def longest_pr_chains():
    """All chains of maximal length in the PR graph (by layers)."""
    out = []
    def back(n, acc):
        ps = [p for p in preds(n) if LAY[p] == LAY[n] - 1]
        if not ps: out.append([n] + acc); return
        for p in ps: back(p, [n] + acc)
    for n in NODES:
        if LAY[n] == max(LAY.values()): back(n, [])
    return out

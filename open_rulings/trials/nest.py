"""How the chooser's draw treats many near-alike options. Args: mode(today|kind|matter) seed seasons out.
kind: draw the kind of act first (worth = its best instance), then which one. matter: draw the occasion or subject first, then the way."""
import os, sys, math, heapq, pickle, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import simlib as S
import engine.season.decision.choose as C
from collections import Counter, defaultdict
mode, seed, n, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
orig = C._sample_order; rows = []; Q = [None]
orig_rank_occ = C.occasion_of
def matter_of(p, c, fx):
    h = orig_rank_occ(p, c, Q[0], fx) if Q[0] is not None else None
    return ("occ",) + tuple(h[:2]) if h else ("sub", c.subject or c.verb)
def nested(ranked, score, p, fx, draw, key):
    tau = C.own_temperature(p, fx)
    if tau == 0 or len(ranked) < 2: return ranked
    inner = [c for c in orig(ranked, score, p, fx, draw)]            # today's order, used only inside a group
    groups = {}
    for c in inner: groups.setdefault(key(c), []).append(c)
    heap = []; suf = {}
    for k, g in groups.items():
        m, a = -1e18, [0.0] * len(g)
        for i in range(len(g) - 1, -1, -1): m = max(m, score(g[i])); a[i] = m
        suf[k] = a
    def push(k, j):
        g = groups[k]
        if j < len(g):
            best = suf[k][j]
            heapq.heappush(heap, (-(best / tau + C._gumbel(draw, p.id, f"nest:{k}:{j}")), str(k), j, k))
    for k in groups: push(k, 0)
    res = []
    while heap:
        _, _, j, k = heapq.heappop(heap); res.append(groups[k][j]); push(k, j + 1)
    return res
DROP = [0, 0]
def one_way(ranked, score, p, fx, draw):
    """of the ways of doing one act to one person about one thing, keep the worthiest; an even choice is drawn"""
    g = {}
    for c in ranked: g.setdefault((c.verb, c.subject, C.counterparty_of(c.verb, c.operands), (c.operands or {}).get("on")), []).append(c)
    keep = []
    for k, l in g.items():
        if len(l) == 1 or k[0] in ("issue", "tell", "lie", "confer"): keep += l; continue
        m = max(score(c) for c in l); best = [c for c in l if score(c) >= m - 0.05]
        keep.append(max(best, key=lambda c: C._gumbel(draw, p.id, f"way:{k}:{sorted((a, str(b)) for a, b in (c.operands or {}).items())}")))
    DROP[0] += len(ranked); DROP[1] += len(keep)
    ids = {id(c) for c in keep}
    return [c for c in ranked if id(c) in ids]
def sample(ranked, score, p, fx, draw):
    if mode == "way": ranked = one_way(ranked, score, p, fx, draw)
    if mode in ("today", "way"): o = orig(ranked, score, p, fx, draw)
    elif mode == "kind": o = nested(ranked, score, p, fx, draw, lambda c: c.verb)
    else: o = nested(ranked, score, p, fx, draw, lambda c: matter_of(p, c, fx))
    if ranked:
        tau = C.own_temperature(p, fx); v = defaultdict(lambda: [0, set(), -1e9])
        for c in ranked:
            r = v[c.verb]; r[0] += 1; r[1].add(c.subject); r[2] = max(r[2], score(c))
        best = max(ranked, key=score)
        rows.append(dict(lap=RUN.d.lap, p=p.id, tau=tau, n=len(ranked), verbs={k: (a, len(b), m) for k, (a, b, m) in v.items()}, matters=len({matter_of(p, c, fx) for c in ranked}),
            pick=(o[0].verb, o[0].subject, score(o[0])), top=(best.verb, score(best)), picks=[(c.verb, round(score(c), 3)) for c in o[:12]]))
    return o
C._sample_order = sample
oq = C.score_terms
def st(p, c, fx, memo, odds=None, q=None, *a, **k):
    Q[0] = q; return oq(p, c, fx, memo, odds, q, *a, **k)
C.score_terms = st
r = RUN = S.Run(seed)
for k in range(n):
    t = time.process_time(); rows.clear(); d = r.season(); cpu = time.process_time() - t
    acts = [(a.actor, a.verb, a.form) for a in r.w.acts if a.day]; ways = Counter((a.verb, str((a.payload or {}).get("form") or (a.payload or {}).get("questioning") or (a.payload or {}).get("kind"))) for a in r.w.acts if a.day)
    ev = Counter(e.kind for e in list(r.w.log)[r.log_mark:] if e.kind != "claim.deposited")
    pay = [(a.actor, a.verb, (a.payload or {}).get('subject'), (a.payload or {}).get('to'), str((a.payload or {}).get('on')), a.day, str({k: str(v) for k, v in (a.payload or {}).items()})) for a in r.w.acts if a.day]
    pickle.dump(dict(pay=pay, rows=list(rows), ways=ways, acts=acts, ev=ev, hash=d["hash"], cpu=cpu, decided=[(s["actor"], s["decided"]) for s in r.scenes]), open(f"{out}_{k+1}.pkl", "wb"))
    print(mode, seed, k + 1, round(cpu), d["hash"], len(acts), len(rows), DROP, flush=True)

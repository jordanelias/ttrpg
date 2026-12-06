"""X1 Instrument I: the chooser's dials re-asked on the SAME interiors. usage: rerank.py SEED OUT.json
build_realm(seed) (shipped REALM_FIXTURES); season 1 played by the shipped chooser; in season 2, at each person's FIRST
deliberation with a question, the real ranker (make_ranker, same verbs, same keyed draw) is re-asked under each arm's Fixtures
(w.fixtures swapped for the call, so View.odds/obstacle reads the arm too, then restored). Per arm: pre-draw top, sampled first,
decider label (choose.deciding_term), tied-at-top size, nonzero counts per term. Control = the base arm re-asked (must equal)."""
import sys, json, time
from collections import Counter
sys.path.insert(0, '/home/user/ttrpg'); sys.path.insert(0, '/tmp/claude-0/s/820534643000/scratchpad/x1')
from arms import SINGLE
import rr_arms
from engine.season.boot.realm import build_realm
from engine.season.boot.chooser import chooser
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.decision.choose import make_ranker, deciding_term, own_temperature, TERM_NAMES, score_total
from engine.season.state.ids import draw_factory
seed = int(sys.argv[1]); out = sys.argv[2]
t0 = time.time()
w = build_realm(seed)
base_fx = w.fixtures
d = SeasonDriver(w); verbs = resolvable_verbs()
ch = chooser(w, verbs=verbs)
d.season(ch, question=None, contest_max_depth=base_fx.get("contest_max_depth"))
print('season1', round(time.time() - t0), flush=True)
ARMS = {'base': {}, 'base_again': {}}
ARMS.update({k: v for k, v in SINGLE.items() if k in rr_arms.SINGLE_IN_RR})
ARMS.update(rr_arms.EXTRA)
FX = {}
for name, ov in ARMS.items():
    f = base_fx
    for k, v in ov.items():
        f = f.sweep(k, v)
    FX[name] = f
draw = draw_factory(w.world_seed, lambda: w.tick)
cap = {}
def watch(p, q, ranked, terms, sampled): cap.update(ranked=ranked, terms=terms, sampled=sampled)
RK = {n: make_ranker(f, verbs, draw, watch) for n, f in FX.items()}
def key(c): return (c.verb, c.subject or '', tuple(sorted((k, str(v)) for k, v in (c.operands or {}).items())))
done = set(); rows = []
def wrapped(me, v, s, ab):
    if me.id not in done and getattr(v, 'question', None) is not None:
        done.add(me.id)
        row = dict(pid=me.id, qsource=getattr(v.question, 'source', None))
        for n, rk in RK.items():
            cap.clear()
            w.fixtures = FX[n]
            try:
                rk(me, v)
            finally:
                w.fixtures = base_fx
            if not cap.get('ranked'):
                row[n] = None; continue
            ranked, terms, sampled = cap['ranked'], cap['terms'], cap['sampled']
            tot = [score_total(t) for t in terms]
            tied = sum(1 for x in tot if abs(x - tot[0]) <= 1e-9)
            dd = deciding_term(ranked, terms, sampled[0], own_temperature(me, FX[n]))
            nz = Counter()
            for t in terms:
                for i, x in enumerate(t):
                    if x: nz[TERM_NAMES[i]] += 1
            ti = ranked.index(sampled[0]) if sampled[0] in ranked else -1
            row[n] = dict(top=key(ranked[0]), first=key(sampled[0]), first_verb=sampled[0].verb, top_verb=ranked[0].verb,
                          tied=tied, n=len(ranked), decider=dd['decider'], draw_kind=dd['draw_kind'], margin=dd['margin'],
                          first_terms=[round(x, 4) for x in terms[ti]] if ti >= 0 else None, nz=dict(nz))
        rows.append(row)
    return ch(me, v, s, ab)
d.season(wrapped, question=None, contest_max_depth=base_fx.get("contest_max_depth"))
print('season2', round(time.time() - t0), 'rows', len(rows), flush=True)
# summary
summ = {}
B = [r for r in rows if r.get('base')]
def isdraw(x): return x['decider'] == 'draw'
for n in ARMS:
    xs = [(r['base'], r[n]) for r in B if r.get(n)]
    nzt = Counter()
    for b, a in xs: nzt.update({k: 1 for k in a['nz']})
    summ[n] = dict(
        n=len(xs),
        top_diff=sum(b['top'] != a['top'] for b, a in xs),
        first_diff=sum(b['first'] != a['first'] for b, a in xs),
        first_verb_diff=sum(b['first_verb'] != a['first_verb'] for b, a in xs),
        draw_decided=sum(isdraw(a) for b, a in xs),
        draw_tie=sum(a['draw_kind'] == 'tie' for b, a in xs),
        tied_top=sum(a['tied'] >= 2 for b, a in xs),
        base_draw_now_scored=sum(isdraw(b) and not isdraw(a) for b, a in xs),
        base_drawtie_first_changed=sum(b['draw_kind'] == 'tie' and b['first'] != a['first'] for b, a in xs),
        deciders=dict(Counter(a['decider'] for b, a in xs).most_common(8)),
        delibs_with_term_nonzero=dict(nzt),
        first_verbs_new=dict(Counter(a['first_verb'] for b, a in xs if a['first_verb'] != b['first_verb']).most_common(8)),
    )
json.dump(dict(seed=seed, summary=summ, rows=rows, secs=round(time.time() - t0)), open(out, 'w'), default=str, indent=0)
for n, s_ in summ.items():
    print(n, json.dumps({k: s_[k] for k in ('n', 'top_diff', 'first_diff', 'draw_decided', 'draw_tie', 'tied_top', 'base_draw_now_scored', 'base_drawtie_first_changed')}), s_['deciders'], s_['delibs_with_term_nonzero'], flush=True)
print('secs', round(time.time() - t0))

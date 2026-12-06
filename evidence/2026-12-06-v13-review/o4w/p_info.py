"""O4 probe: does what a person KNOWS change what he DOES? build_realm(seed), season 1 plays normally (ledgers fill);
in season 2, at each person's FIRST deliberation, the real ranker (make_ranker, same fx, verbs, draw) is asked again on
ablated interiors. Measured: formed set, pre-draw top, sampled first pick. Control A0 = same interior re-ranked."""
import sys, json, time, dataclasses
from collections import Counter, defaultdict
sys.path.insert(0, '/home/user/ttrpg')
from engine.season.harness.populated import build_realm
from engine.season.harness import probes as P
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.decision.choose import make_ranker, score_terms, deliberation_memo, TERM_NAMES
from engine.season.state.ids import draw_factory
from engine.season.data.fixtures import Fixtures
from engine.season.queries.person_q import regard_parts

seed = int(sys.argv[1]); out = sys.argv[2]
t0 = time.time()
w = build_realm(seed)
d = SeasonDriver(w)
verbs = resolvable_verbs()
ch = P.chooser(w, verbs=verbs)
d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
print('season1 done', round(time.time()-t0), 's', flush=True)
fx = w.fixtures
fx_noregard = Fixtures(**{**fx._v, 'judged_gain': 0.0, 'told_valence_gain': 0.0})
fx_notold = Fixtures(**{**fx._v, 'told_valence_gain': 0.0})
fx_noher = Fixtures(**{**fx._v, 'heritage_gain': 0.0})
draw = draw_factory(w.world_seed, lambda: w.tick)
cap = {}
def mk(f):
    def watch(p, q, ranked, terms, sampled):
        cap['ranked'] = ranked; cap['terms'] = terms; cap['sampled'] = sampled
    return make_ranker(f, verbs, draw, watch)
R = {'base': mk(fx), 'noregard': mk(fx_noregard), 'notold_gain': mk(fx_notold), 'noheritage': mk(fx_noher)}
def key(c): return (c.verb, c.subject or '')
def run(name, me, v):
    cap.clear()
    R[name](me, v)
    if 'ranked' not in cap: return None
    ranked, terms, sampled = cap['ranked'], cap['terms'], cap['sampled']
    return dict(formed=frozenset(key(c) for c in ranked), top=key(ranked[0]) if ranked else None,
                first=key(sampled[0]) if sampled else None, top_terms=terms[0] if terms else None,
                ranked=ranked, terms=terms)
def is_told(c): return bool(c.chain) or c.source == 'told_by'
done = set(); rows = []
def wrapped(me, v, s, ab):
    if me.id not in done and getattr(v, 'question', None) is not None:
        done.add(me.id)
        res = {}
        res['base'] = run('base', me, v)
        res['A0_control'] = run('base', me, v)
        res['A1_no_hearsay'] = run('base', dataclasses.replace(me, ledger=tuple(c for c in me.ledger if not is_told(c))), v)
        res['A2_empty_ledger'] = run('base', dataclasses.replace(me, ledger=()), v)
        res['A3_regard_gains0'] = run('noregard', me, v)
        res['A4_told_gain0'] = run('notold_gain', me, v)
        res['A5_heritage0'] = run('noheritage', me, v)
        res['A6_no_stance_rows'] = run('base', dataclasses.replace(me, stance=()), v)
        b = res['base']
        if b is not None:
            row = dict(pid=me.id, n_ledger=len(me.ledger), n_told=sum(1 for c in me.ledger if is_told(c)),
                       n_named_teller=sum(1 for c in me.ledger if c.chain), n_formed=len(b['formed']), top=b['top'], first=b['first'],
                       top_terms=b['top_terms'], q=getattr(v.question, 'about', None), qkind=getattr(v.question, 'kind', None))
            # regard parts of the top candidate's subject
            top = b['ranked'][0] if b['ranked'] else None
            if top is not None and top.subject:
                row['top_regard_parts'] = tuple(regard_parts(me, top.subject, fx))
            # count of candidates whose stance term is nonzero and pursuit nonzero
            row['n_stance_nz'] = sum(1 for t in b['terms'] if t[1] != 0.0)
            row['n_pursuit_nz'] = sum(1 for t in b['terms'] if t[0] != 0.0)
            # ties at top
            tot = [sum(t) for t in b['terms']]
            row['tied_top'] = sum(1 for x in tot if abs(x - tot[0]) < 1e-12) if tot else 0
            for k, r in res.items():
                if k == 'base' or r is None: continue
                row[k] = dict(formed_same=r['formed'] == b['formed'], top_same=r['top'] == b['top'], first_same=r['first'] == b['first'],
                              n_formed=len(r['formed']), lost=len(b['formed'] - r['formed']), gained=len(r['formed'] - b['formed']))
            rows.append(row)
    return ch(me, v, s, ab)
d.season(wrapped, question=None, contest_max_depth=fx.get("contest_max_depth"))
print('season2 done', round(time.time()-t0), 's', 'rows', len(rows), flush=True)
json.dump(rows, open(out, 'w'), default=str, indent=0)
# summary
summ = {}
for k in ('A0_control', 'A1_no_hearsay', 'A2_empty_ledger', 'A3_regard_gains0', 'A4_told_gain0', 'A5_heritage0', 'A6_no_stance_rows'):
    xs = [r[k] for r in rows if k in r]
    summ[k] = dict(n=len(xs), formed_diff=sum(not x['formed_same'] for x in xs), top_diff=sum(not x['top_same'] for x in xs),
                   first_diff=sum(not x['first_same'] for x in xs), mean_lost=round(sum(x['lost'] for x in xs)/max(1,len(xs)),2),
                   mean_gained=round(sum(x['gained'] for x in xs)/max(1,len(xs)),2))
print(json.dumps(summ, indent=1))
print('top verbs', Counter(r['top'][0] for r in rows if r['top']).most_common(12))
print('qkinds', Counter(str(r['qkind']) for r in rows).most_common(10))

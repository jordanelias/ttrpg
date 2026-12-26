"""Scratch measurement: python land.py <arm> <seed> <seasons> <who: none|crowd|all> <opts...>
opts: yield=1.25  mend  worked  nostorm  stormpt=200  riot=<rule>"""
import sys, json, time, os
from collections import Counter
sys.path.insert(0, os.environ['TREE'])
SC=os.environ.get('OUT','.')
tag, seed, seasons, who = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
opts = dict(o.split('=') if '=' in o else (o, True) for o in sys.argv[5:])
import patches
patches.apply(opts)
from engine.season.boot.realm import build_realm
from engine.season.boot.chooser import chooser
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.queries import world_q as Q
from engine.season.data.fixtures import SITE_YIELD
from engine.season.queries.world_q import questions_for
from engine.season.queries import world_q as _wq
def _qs(self):
    if who == 'all': return _orig(self)
    ws = self.w
    if who == 'crowd':
        flows = _wq.flows_in(ws) if ws.fixtures.get('stamp_flow_within') else None
        _wq.practice_index(ws); _wq.keep_strife(ws)
        extra = () if flows is None else (flows,)
        return {p.id: (questions_for(ws, p, self._deliberated_at.get(p.id), *extra) if p.is_cohort else []) for p in ws.persons.values()}
    return {p.id: [] for p in ws.persons.values()}
_orig = SeasonDriver._questions_at_barrier; SeasonDriver._questions_at_barrier = _qs
w = build_realm(seed); patches.world(w, opts)
d = SeasonDriver(w); inner = chooser(w, verbs=resolvable_verbs())
crowd = lambda p: p.is_cohort and p.weight > 0
def ch(p, v, s, b):
    if who == 'all' or (who == 'crowd' and p.is_cohort): return inner(p, v, s, b)
    return []
ch.answer = inner.answer
out = open(f'{SC}/runs/{tag}_s{seed}.jsonl', 'w')
seen = 0
def snap(n, t):
    global seen
    new = w.log[seen:]; seen = len(w.log)
    k = Counter(e.kind for e in new)
    draw = Q.subsistence_draw(w)
    towns = [r.id for r in w.rungs.values() if r.kind == 'settlement']
    bands = Counter(Q.hunger(w, r, draw)[0] for r in towns)
    cond = {}
    for s in w.sites.values():
        if SITE_YIELD.get(s.kind): cond.setdefault(s.kind, []).append(s.condition)
    coh = [p for p in w.persons.values() if p.is_cohort]
    st = Counter()
    for r in w.rungs.values():
        for a, b in (r.stores or {}).items(): st[a] += b
    acts = {a.id: a for a in w.acts} if any(e.kind.startswith('riot') for e in new) else {}
    fed = sum(1 for e in new if e.kind in ('riot.made','riot.put_down') and any(c in acts and acts[c].actor not in w._subsistence_shortfall for c in e.causes))
    row = dict(riot_fed=fed, season=n, sec=round(t,1), heads=sum(p.weight for p in coh), cohorts=len(coh), named=sum(1 for p in w.persons.values() if not p.is_cohort),
        body=round(sum(p.body*p.weight for p in coh)/max(1,sum(p.weight for p in coh))), bands=dict(bands), cond={a: round(sum(c)/len(c)) for a, c in cond.items()},
        nsites={a: len(c) for a,c in cond.items()}, grain=st['grain'], salt=st['salt'], timber=st['timber'], hands=round(sum(min(1,x) for _,x in Q.labour_ratios(w))/max(1,len(Q.labour_ratios(w))),3),
        ev={a: k[a] for a in sorted(k) if any(a.startswith(x) for x in ('riot','petition','person.died','weight','restore','condition','card','site','migrate','person.moved','work','condition.restored','tend','cohort','war','rung','march.decl','field.','grant','determine','season'))})
    out.write(json.dumps(row)+'\n'); out.flush()
    if who == 'all':
        import pickle
        try: pickle.dump(w, open(f'{SC}/runs/{tag}_s{seed}.pkl','wb'))
        except Exception as e: print('pickle', repr(e)[:200])
snap(0, 0)
for n in range(1, seasons+1):
    t = time.time(); d.season(ch, question=None, contest_max_depth=w.fixtures.get('contest_max_depth')); snap(n, time.time()-t)

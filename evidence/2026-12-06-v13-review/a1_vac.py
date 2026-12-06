import sys
from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.boot.chooser import chooser
from engine.season.state.attribution import causing_act
seed=int(sys.argv[1]); n=int(sys.argv[2])
w=build_realm(seed,None); d=SeasonDriver(w); ch=chooser(w,verbs=resolvable_verbs())
def held():
    return {o for t in w.tenures if t.kind=='hold' and t.live for o in [t.object] if o in w.offices}
seats=set(w.offices); h0=held(); print('seats',len(seats),'held at start',len(h0),'vacant at start',sorted(seats-h0)[:40])
for s in range(n):
    d.season(ch,question=None,contest_max_depth=w.fixtures.get('contest_max_depth'))
    h=held(); print('season',s,'held',len(h),'newly vacant',sorted(h0-h),'newly filled',sorted(h-h0)); h0=h
rel=[(a.actor,a.verb,a.payload) for a in d.resolved if a.verb in('release','confer','succeed','revoke','establish')]
print('seat-turnover acts',rel)
died=[e for e in w.log if e.kind in('person.died',)]
print('deaths',len(died),'tenure.closed',[(e.kind,e.degree) for e in w.log if e.kind=='tenure.closed'][:10])
for e in w.log:
    if e.kind=='tenure.closed':
        a=causing_act(w,e) if True else None
        print(' closed by',getattr(a,'verb',None),getattr(a,'actor',None),getattr(a,'payload',None))

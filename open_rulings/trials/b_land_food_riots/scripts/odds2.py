import sys; sys.path.insert(0,os.environ['TREE'])
from engine.season.boot.realm import build_realm
from engine.season.state.carriers import Act
import engine.season.seam.wrappers.sigma as S
from engine.season.queries import world_q as Q
from collections import Counter
import dataclasses
w=build_realm(0)
coh=[p for p in w.persons.values() if p.is_cohort]
def F(p,town):
    return S.odds_of(w,Act(id='a',actor=p.id,verb='riot',payload={'subject':town}))[0]
def towns():
    for p in coh:
        t=next((r for r in Q.ancestry(w,Q.containing_rung_of(p) or '') if r in w.rungs and w.rungs[r].kind=='settlement'),None)
        if t: yield p,t
base=w.fixtures
rows={}
for lab,diff in (('demanding',1.6),('routine',.8),('plain',0)):
    d=dict(base.get('difficulty_ob')); d['demanding']=diff
    for fort in (1.0,0.0):
        w.fixtures=base.sweep('difficulty_ob',d).sweep('garrison_step',fort)
        v=sorted(F(p,t) for p,t in towns())
        rows[(lab,fort)]=v; print(lab,'walls count' if fort else 'walls ignored','fail: min %.2f median %.2f max %.2f'%(v[0],v[len(v)//2],v[-1]), 'over .80:',sum(x>.8 for x in v),'of',len(v))
w.fixtures=base

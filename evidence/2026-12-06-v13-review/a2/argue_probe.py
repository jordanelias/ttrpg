import sys
sys.path.insert(0,'/home/user/ttrpg')
from collections import Counter
from engine.season.tests.test_in12_step9 import _world,_argue_world,_argue,_resolve,ARGUER,HEARER
from engine.season.harness import probes as P
from engine.season.state.carriers import Act
def trial(i, arg_skill=None, hear_skill=None, swap=False):
    w,d,pid,keys=_argue_world()
    if arg_skill is not None: w.persons[ARGUER].capability={'argue':arg_skill}
    if hear_skill is not None: w.persons[HEARER].capability={'argue':hear_skill}
    a,b = (HEARER,ARGUER) if swap else (ARGUER,HEARER)
    if swap:
        # swap roles: hearer speaks
        out=_resolve(w,d,Act(id=f"x{i}",actor=a,verb='argue',payload={'subject':pid,'to':b}))
    else:
        out=_resolve(w,d,_argue(pid,f"ar_{i}"))
    return out
import yaml
print('capability key for argue:', end=' ')
from engine.season.seam.wrappers import pool
print(pool._capability(P.tiny_world().persons['p_low'],'argue'))
for label,kw in [('equal-default',{}),('arguer0 hearer0',dict(arg_skill=0,hear_skill=0)),
                 ('arguer 2 vs 0',dict(arg_skill=2,hear_skill=0)),('arguer 4 vs 0',dict(arg_skill=4,hear_skill=0)),('arguer 6 vs 0',dict(arg_skill=6,hear_skill=0)),
                 ('arguer 0 vs hearer 4',dict(arg_skill=0,hear_skill=4))]:
    c=Counter(); kinds=Counter()
    n=120
    for i in range(n):
        try:
            out=trial(i,**kw)
        except Exception as e:
            c['EXC '+type(e).__name__+str(e)[:60]]+=1; continue
        c[out[0].degree]+=1; kinds[tuple(e.kind for e in out)]+=1
    print(label,dict(c)); print('   ',dict(kinds))

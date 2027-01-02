import sys,pickle; from proto import *; import proto
from collections import Counter
w,rec,start=pickle.load(open(f'w{sys.argv[1]}.pkl','rb')); proto.SEATS=set(w.offices)
def wg(p,o):
    pr=w.propositions.get(o)
    return () if pr is None else [x for x in Q.goal_referents(w,p,pr) if x not in w.rungs or w.rungs[x].kind not in('realm','world')]
near={p.id:first(p,wg,w.tick) for p in w.persons.values() if not p.is_cohort}
by={i:{c.id:c for c in w.persons[i].ledger} for i in near}; Z=Counter(); m={}
for t,pid,qs in rec:
    if pid not in near: continue
    for q in qs:
        c=by[pid].get(q[1]); ids=set(q[2])|({c.touched,c.doer,getattr(c.value,'who',None)} if c else set()); ids.discard(None); k=(pid,q[1],frozenset(ids))
        if k not in m: m[k]=max((concern(w.persons[pid],near[pid],x)[0] for x in ids),default=0)
        Z['all']+=1; Z['none']+=m[k]==0; Z['own deed']+=c is not None and c.doer==pid
print(Z)
deg=Counter((w.persons[p.id].name.split()[-1]==w.persons[t.object].name.split()[-1]) for p in w.persons.values() for t in p.tenures if t.kind=='kin' and t.object in w.persons); print('kin same surname',deg, {t.degree for p in w.persons.values() for t in p.tenures if t.kind=='kin'}, {str(t.payload) for p in w.persons.values() for t in p.tenures if t.kind=='kin'})

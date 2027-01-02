import sys,pickle,json,random
from collections import Counter,defaultdict
from proto import *
import proto
w,rec,start=pickle.load(open(f'w{sys.argv[1]}.pkl','rb')); proto.SEATS=set(w.offices)
def wg(p,o):
    pr=w.propositions.get(o)
    return () if pr is None else [x for x in Q.goal_referents(w,p,pr) if x not in w.rungs or w.rungs[x].kind not in('realm','world')]
near={p.id:first(p,wg,w.tick) for p in w.persons.values() if not p.is_cohort}
by={i:{c.id:c for c in w.persons[i].ledger} for i in near}
ACTS=list(w.acts._by_id.values()) if hasattr(w.acts,'_by_id') else list(w.acts)
SMALL={'bond.refused','confidence.broken','wrong.told','warning.given','lie.called','commitment.ended'}
prompted={(a.actor,a.prompt) for a in ACTS if a.prompt}
claim_ev={}
for e in w.log:
    if e.kind=='claim.deposited':
        for c in e.changes:
            for k in e.causes: claim_ev.setdefault(c.subject,k)
S=Counter()
CL={'self','kin','friend','home','post','mine','lord','sworn','liked'}
pairs={}
for tick,pid,qs in rec:
    if pid not in near or not qs: continue
    for i,q in enumerate(qs):
        c=by[pid].get(q[1])
        if c is None or c.predicate not in HARM_GRADES or c.doer==pid or c.touched is None: continue
        v=near[pid].get(c.touched)
        if not v: continue
        t=v[1][0] if isinstance(v[1][0],str) else v[1][0][0]
        if t not in CL or v[0]<2: continue
        k=(pid,claim_ev.get(q[1]),'small' if c.predicate in SMALL else 'grave',t)
        d=pairs.setdefault(k,[False,False]); d[0]|=i==0; d[1]|=(pid,claim_ev.get(q[1])) in prompted
for (pid,ev,g,t),(f,a) in pairs.items():
    for kk in((g,'all'),(g,'self' if t=='self' else 'theirs')): S[kk+('known',)]+=1; S[kk+('taken up first',)]+=f; S[kk+('acted on it',)]+=a
print('harms to them or theirs (aims and house left out):',dict(S))
occ=Counter(); occ0=Counter()
for a in ACTS:
    d=a.decided or ''
    if a.actor not in near or not d.startswith('occasion'): continue
    pl=a.payload if isinstance(a.payload,dict) else {}
    b=max((concern(w.persons[a.actor],near[a.actor],x) for x in (pl.get('subject'),pl.get('to')) if isinstance(x,str)),key=lambda z:z[0],default=(0,()))
    n=d.split('+')[0]; occ[n]+=1; occ0[n]+=b[0]==0
print('acts whose loudest reason was the prompt',sum(occ.values()),'about nobody and nothing of theirs',sum(occ0.values())); print([(k,n,occ0[k]) for k,n in occ.most_common(14)])

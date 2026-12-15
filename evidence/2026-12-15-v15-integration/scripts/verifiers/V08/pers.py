import sys, math, itertools
sys.path.insert(0, "/home/user/ttrpg")
from engine.season.boot.realm import build_realm
from engine.season.queries import person_q as PQ
w = build_realm(0)
cast = [p for p in w.persons.values() if not p.is_cohort]
def vec(p): return [p.pursuits.get(k,0.0) for k in sorted(p.pursuits)]
keys = sorted(cast[0].pursuits)
def cos(a,b):
    A=[a.get(k,0.0) for k in keys]; B=[b.get(k,0.0) for k in keys]
    na=math.sqrt(sum(x*x for x in A)); nb=math.sqrt(sum(x*x for x in B))
    return sum(x*y for x,y in zip(A,B))/(na*nb)
gain = w.fixtures.get("pursuit_shift"); print("pursuit_shift", gain)
import copy
STEPS=float(sys.argv[1])
res=[]
for m in cast:
    for t in cast:
        if m is t: continue
        c0=cos(m.pursuits,t.pursuits)
        if 0.15<=c0<=0.17:
            cur=dict(m.pursuits); out=[round(c0,2)]
            for step in range(4):
                class X: pass
                x=X(); x.pursuits=cur
                new=PQ.argued_pursuits(x,t,STEPS,gain)
                cur=new or cur
                out.append(round(cos(cur,t.pursuits),2))
            res.append((m.id,t.id,out))
print(len(res)); 
for r in res[:8]: print(r)

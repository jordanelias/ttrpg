import sys, math
sys.path.insert(0, "/home/user/ttrpg")
from engine.season.boot.realm import build_realm
from engine.season.queries import person_q as PQ
w = build_realm(0)
cast = [p for p in w.persons.values() if not p.is_cohort]
keys = sorted(cast[0].pursuits)
def cos(a,b):
    A=[a.get(k,0.0) for k in keys]; B=[b.get(k,0.0) for k in keys]
    return sum(x*y for x,y in zip(A,B))/math.sqrt(sum(x*x for x in A)*sum(x*x for x in B))
gain = w.fixtures.get("pursuit_shift")
class X: pass
best=None
rows=[]
for m in cast:
    for t in cast:
        if m is t: continue
        c0=cos(m.pursuits,t.pursuits)
        if 0.155<=c0<=0.165:
            out=[round(c0,2)]
            for s in (1,2,4):
                x=X(); x.pursuits=dict(m.pursuits)
                new=PQ.argued_pursuits(x,t,s,gain) or x.pursuits
                out.append(round(cos(new,t.pursuits),2))
            rows.append((m.id,t.id,out))
print(len(rows)); 
for r in sorted(rows, key=lambda r: abs(r[2][3]-0.75))[:5]: print(r)

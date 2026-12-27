import collections
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q as Q, person_q as PQ
w=build_realm(0)
ps=[p for p in w.persons.values() if not p.is_cohort]; cs=[p for p in w.persons.values() if p.is_cohort]
C=collections.Counter
print('named',len(ps),'cohorts',len(cs))
print('named with empty conviction',sum(1 for p in ps if not p.conviction),'cohorts with empty',sum(1 for p in cs if not p.conviction))
print('named max creed>=3',sum(1 for p in ps if p.conviction and max(p.conviction.values())>=3))
import json
for p in ps[:46]:
    print(p.id,p.name,p.conviction,[ (t.object,t.payload) for t in p.tenures if t.kind=='kin'],[w.offices[t.object].post for t in p.tenures if t.kind=='hold' and t.object in w.offices])
print('kin edges',sum(1 for t in w.tenures if t.kind=='kin'))
for p in cs[:4]: print(p.id,p.name,p.heritage,p.conviction)
n=C(); 
allp=list(w.persons.values())
print('fertile posts',C(o.post for o in w.offices.values()).most_common(80))

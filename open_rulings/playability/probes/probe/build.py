from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q
w=build_realm(0)
print("field_provisioning",w.fixtures.get("field_provisioning"),"standing_ration",w.fixtures.get("standing_ration"),"labour",w.fixtures.get("labour_mode"),"upkeep",w.fixtures.get("default_upkeep"))
c=Counter(); byk={}
for r in w.rungs.values():
    for k,v in (r.stores or {}).items():
        c[k]+=v; byk.setdefault(k,Counter())[r.kind]+=v
print(dict(c))
for k,v in byk.items(): print(k,dict(v))
print(Counter(s.kind for s in w.sites.values()))
# territory food: fields+harbours vs cohort want
land=Counter()
for s in w.sites.values():
    if s.kind in('field','harbour','seam'):
        land[(world_q.enclosing_territory(w,s.rung),s.kind)]+=1
print(sorted(land.items())[:60])

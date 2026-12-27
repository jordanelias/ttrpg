import sys, json
from collections import Counter
from engine.season.harness import populated as POP
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q
seed=int(sys.argv[1]) if len(sys.argv)>1 else 0
n=int(sys.argv[2]) if len(sys.argv)>2 else 3
w=build_realm(seed)
def stock(w):
    c=Counter()
    for r in w.rungs.values():
        for k,v in (r.stores or {}).items(): c[k]+=v
    return dict(sorted(c.items()))
def sites(w):
    return dict(sorted(Counter(s.kind for s in w.sites.values()).items()))
print("sites",sites(w))
print("stock0",stock(w))
print("persons",len(w.persons),"cohorts",sum(p.is_cohort for p in w.persons.values()),"rungs",len(w.rungs))
log0=len(w.log)
from engine.season.loop.driver import SeasonDriver
acts=Counter(); 
def on(w):
    print(" tick",w.tick,"stock",stock(w))
    hb=Counter(world_q.hunger(w,r.id) for r in w.rungs.values() if r.kind=="settlement")
    print("  hunger",dict(hb))
d=SeasonDriver(w)
from engine.season.harness import populated
ch=populated.P.chooser(w,verbs=populated.resolvable_verbs())
for i in range(n):
    d.season(ch,question=None,contest_max_depth=w.fixtures.get("contest_max_depth"))
    on(w)
acts=Counter(a.verb for a in d.resolved)
ev=Counter(e.kind for e in w.log[log0:])
econ_v=['work','restore','sabotage','craft','transfer','exchange','requisition','found','build','levy','march','muster','recruit','raze','riot','seize_place','move','migrate','besiege','equip','tend','give']
print("acts total",sum(acts.values()))
print("econ acts",{k:acts.get(k,0) for k in econ_v})
print("econ events",{k:v for k,v in sorted(ev.items()) if any(s in k for s in ('site','goods','stores','transfer','exchange','requisition','found','built','build','yield','condition','craft','riot','raze','sabot','work','restore','hunger','dearth','famine','starv','died','levy','march','rupture','shortfall'))})
print("sites end",sites(w))
conds=Counter()
for s in w.sites.values():
    if s.kind in ('seam','field','harbour'): conds[(s.kind,min(s.condition for s in w.sites.values() if s.kind==s.kind))]+=0
for k in ('seam','field','harbour','smithy','mint','garrison','dwelling','barracks'):
    cs=[s.condition for s in w.sites.values() if s.kind==k]
    if cs: print(k,len(cs),min(cs),max(cs),sum(cs)//len(cs))

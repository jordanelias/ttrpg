import sys, math
repo, tag = sys.argv[1:3]; sys.path.insert(0, repo)
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q as Q
from engine.season.data.fixtures import SITE_YIELD
from engine.season.data.rosters import roster_map
import importlib
AR=importlib.import_module("modules.mass_battle.armyrecord")
N=120; short=tot=0; lone=0; true=0
for sd in range(6):
    w=build_realm(sd); reads=[r for _,r in Q._armies(w)]
    men=sum(n for r in reads for c in w.persons if w.persons[c].is_cohort for n in AR.by_type(r,c).values())
    heads=sum(p.weight for p in w.persons.values() if p.is_cohort); per=Q._module_of_role(Q.ARMY_ORDER).under_arms_cap(1)
    lab=dict(Q.labour_ratios(w)); old=dict(lab)
    import types
    # hands with and without soldiers, summed over working rungs' presence
    rungs={h for h in w.rungs}
    un=getattr(Q,"under_arms_exact",Q.under_arms)
    full=sum(Q.labour(w,r,{}) for r in rungs if not any(x!=r and r in Q.ancestry(w,x) and False for x in ()))
    now=sum(Q.labour(w,r,un(w)) for r in rungs)
    nosol=dict()
    f=Q.under_arms_exact if hasattr(Q,"under_arms_exact") else Q.under_arms
    nm="under_arms_exact" if hasattr(Q,"under_arms_exact") else "under_arms"
    setattr(Q,nm,lambda w,*a,**k:{}); w.discard_caches() if hasattr(w,"discard_caches") else None
    nosol=dict(Q.labour_ratios(w)); setattr(Q,nm,f)
    work=[r for r in lab]
    s1=sum(lab[r]<0.95 for r in lab); s0=sum(nosol[r]<0.95 for r in nosol)
    # store sum
    for name,L in (("shipped",lab),("none",nosol)):
        sites=[(s.kind,Q.enclosing_territory(w,s.rung),L.get(s.rung,1)) for s in w.sites.values() if SITE_YIELD.get(s.kind,{}).get('grain')]
        terr=sorted({t for _,t,_l in sites},key=str); St=2400
        for n in range(N):
            fa={r:Q.season_factor_of(w,r,n) for r in terr}; need=heads*10; take=min(St,need)
            if name=="shipped": short+=take<need; tot+=1
            else: lone+=take<need
            St-=take; St-=math.ceil(St*.05); St+=sum((0.95 if k=='harbour' else 1.0)*40*fa[t]*l for k,t,l in sites)
    print(tag,"world",sd,"soldiers",men,"of",heads*per,f"under arms {100*men/(heads*per):.2f}%",f"hands off the work {100*(1-now/full):.2f}%","towns short >5%:",s1,"of",len(lab),"| with no soldiers:",s0,flush=True)
print(tag,f"store sum: short in {100*short/tot:.1f}% of seasons; {100*lone/tot:.1f}% with soldiers taken as none")

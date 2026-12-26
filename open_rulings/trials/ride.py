import os,sys; sys.path.insert(0,os.environ.get("VTREE","."))
import statistics as st
from engine.season.boot.realm import build_realm
from engine.season.seam.wrappers import sigma as SG
from engine.season.state.carriers import Act
from engine.season.queries import world_q as Q
for seed in (0,1):
    w=build_realm(seed); sizes=dict(w.fixtures.get("difficulty_ob")); 
    towns=[r for r in w.rungs if w.rungs[r].kind=="settlement"]
    named=[p for p in w.persons.values() if not p.is_cohort]
    for lvl in ("routine","plain"):
        w.fixtures=w.fixtures.sweep("difficulty_ob",{**sizes,"routine":sizes[lvl]}); late=[]
        for p in named:
            here=Q.settlement_at(w,Q.place_of(w,p.id)); to=next(t for t in towns if t!=here)
            o=SG.odds_of(w,Act(f"t{p.id}",p.id,"move",payload={"subject":p.id,"to":to}))
            if o: late.append(o[0])
        print(seed,lvl,sizes[lvl],"people",len(late),"mean chance late",round(st.mean(late),2),"lowest",round(min(late),2),"highest",round(max(late),2),"more likely late than not:",sum(x>.5 for x in late))
    w.fixtures=w.fixtures.sweep("difficulty_ob",sizes)
    d=[Q.road_days(w,a,b) for i,a in enumerate(towns) for b in towns[i+1:]]; d=[x for x in d if x]
    print("  days between towns: median",st.median(d),"min",min(d),"max",max(d), "rider median", st.median([x for i,a in enumerate(towns) for b in towns[i+1:] if (x:=Q.road_days(w,a,b,'rider'))]))

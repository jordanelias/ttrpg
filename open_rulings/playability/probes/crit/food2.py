# food only: nobody acts; world step runs. arms: base year (winter .25) yearmean (winter 0, autumn 2 mean 1) nocrew nowear
import sys; sys.path.insert(0,'/home/user/ttrpg')
from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver
from engine.season.queries import world_q as Q
import engine.season.data.rosters as R
arm,seed,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
Y={'year':(1,1,1,.25),'yearNC':(1,1,1,.25),'yearmeanNC':(.5,1,2,.5),'yearmean':(.5,1,2,.5),'harvest':(0,1,3,0)}.get(arm)
if Y:
    st=R.SEASON_TERMS; new={k:{**v,'yield':y} for (k,v),y in zip(st.items(),Y)}
    for m in list(sys.modules.values()):
        if getattr(m,'SEASON_TERMS',None) is st: m.SEASON_TERMS=new
w=build_realm(seed)
if arm=='nocrew' or arm.endswith('NC'): w.fixtures=w.fixtures.sweep('labour_mode','off')
d=SeasonDriver(w); sets=[r.id for r in w.rungs.values() if r.kind=='settlement']
out=[]
for i in range(n):
    d.season(lambda *a,**k:[],question=None,contest_max_depth=w.fixtures.get('contest_max_depth'))
    h=Counter(Q.hunger(w,s)[0] if s in w.rungs else 'GONE' for s in sets)
    out.append((h['starving'],sum(p.weight for p in w.persons.values() if p.is_cohort))); print(arm,seed,i+1,out[-1],flush=True)
print(arm,seed,'(starving towns, crowd weight) by season',out, 'grain',sum(r.stores.get('grain',0) for r in w.rungs.values()))

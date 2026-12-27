# arms: python run.py <arm> <seed> <seasons>
import sys; sys.path.insert(0,'/home/user/ttrpg')
from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.boot.chooser import chooser
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.queries import world_q as Q
import engine.season.data.rosters as R
arm,seed,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
if arm=='year':
    st=R.SEASON_TERMS
    new={k:dict(v) for k,v in st.items()}; new['winter']['yield']=0.25
    for m in list(sys.modules.values()):
        if getattr(m,'SEASON_TERMS',None) is st: m.SEASON_TERMS=new
w=build_realm(seed)
if arm=='local': w.fixtures=w.fixtures.sweep('seat_news','local')
if arm=='nocrew': w.fixtures=w.fixtures.sweep('labour_mode','off')
fx=w.fixtures
d=SeasonDriver(w); c=chooser(w,verbs=resolvable_verbs())
sets=[r.id for r in w.rungs.values() if r.kind=='settlement']
off0=set(w.offices)
for i in range(n):
    d.season(c,question=None,contest_max_depth=fx.get('contest_max_depth'))
    print(arm,seed,'tick',w.tick,'hunger',dict(Counter(Q.hunger(w,s)[0] if s in w.rungs else 'GONE' for s in sets)),'nocrowd',sum(1 for s in sets if s not in w.rungs or not any(p.is_cohort and t.live and t.kind=='reside' and (s==t.object or s in Q.ancestry(w,t.object)) for p in w.persons.values() for t in p.tenures)),'cohort wt',sum(p.weight for p in w.persons.values() if p.is_cohort),'persons',len(w.persons),'claims',sum(len(p.ledger) for p in w.persons.values()),flush=True)
ev=w.log
k=Counter(getattr(e,'kind',None) for e in ev)
print({x:k[x] for x in k if any(s in str(x) for s in('petition','matter','lapse','confer','succession','tenure.','docket','hunger','made'))})
print('new seats',[(o,w.offices[o].rung,[t.subject for t in w.tenures if t.kind=='hold' and t.object==o and t.live]) for o in w.offices if o not in off0])
print('sworn',Counter(t.object for t in w.tenures if t.kind=='oblige' and t.live and t.object in w.offices))
print('vacant',[o for o in w.offices if not any(t.kind=='hold' and t.object==o and t.live for t in w.tenures)])

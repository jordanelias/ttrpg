import sys, json, time
sys.path.insert(0,'/home/user/ttrpg')
from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.harness import probes as P
from engine.season.queries import world_q
seed=int(sys.argv[1]); n=int(sys.argv[2]); out=sys.argv[3]
t0=time.time()
w=build_realm(seed)
d=SeasonDriver(w)
ch=P.chooser(w, verbs=resolvable_verbs())
rows=[]
def snap():
    stores=Counter()
    for r in w.rungs.values():
        for k,v in (r.stores or {}).items(): stores[k]+=v
    coh=[p for p in w.persons.values() if p.is_cohort]
    sites=[s.condition for s in w.sites.values()]
    return dict(tick=w.tick, season=world_q.SEASONS_OF_YEAR[world_q.season_of_year(w)], persons=len(w.persons),
                cohorts=len(coh), cohort_w=sum(p.weight for p in coh), min_body=min((p.body for p in coh),default=None),
                grain=stores.get('grain',0), salt=stores.get('salt',0), n_sites=len(sites), site_mean=round(sum(sites)/max(1,len(sites)),1),
                site_min=min(sites) if sites else None, short=len(getattr(w,'_subsistence_shortfall',{})))
rows.append(dict(snap(),ev={}))
prev=len(w.log)
for i in range(n):
    d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    ev=Counter(e.kind for e in w.log[prev:]); prev=len(w.log)
    rows.append(dict(snap(), ev=dict(ev)))
    json.dump(rows, open(out,'w'))
print('done',time.time()-t0)

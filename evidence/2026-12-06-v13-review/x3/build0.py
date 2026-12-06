import sys,pickle,time,collections
sys.path.insert(0,'/home/user/ttrpg')
seed=int(sys.argv[1])
t=time.time()
from engine.season.boot.realm import build_realm
w=build_realm(seed)
print('built',round(time.time()-t,1)); sys.stdout.flush()
pass
pass
from engine.season.seam.wrappers.mass_battle import command_record
from engine.season.seam.wrappers import pool
print('pool_pair field', pool.pool_pair(w.fixtures,'field'), 'untrained', pool.untrained(w.fixtures), 'opp', w.fixtures.get('opposition_rate'))
recs=[]
for pid,p in w.persons.items():
    if p.is_cohort: continue
    r=command_record(w,pid)
    recs.append((r.score,r.addends,round(r.levels,3),pid))
recs.sort()
print('n',len(recs),'score dist',sorted(collections.Counter(x[0] for x in recs).items()))
print('levels dist',collections.Counter(x[2] for x in recs).most_common(8))
print('top',recs[-5:]); print('bottom',recs[:3])
print('offices with modifier', [(o,of.modifier) for o,of in w.offices.items() if getattr(of,'modifier',None)][:12])
print('weights person', collections.Counter(p.weight for p in w.persons.values() if not p.is_cohort).most_common(6), 'cohort', collections.Counter(p.weight for p in w.persons.values() if p.is_cohort).most_common(6))

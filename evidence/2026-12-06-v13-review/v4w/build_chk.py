from engine.season.boot.realm import build_realm
from engine.season.queries import person_q
w=build_realm(0,None)
for pid,p in sorted(w.persons.items()):
    if 'guard' in pid:
        print(pid, 'pursuits=',p.pursuits, 'is_cohort=',getattr(p,'is_cohort',None))
import collections
co=[p for p in w.persons.values() if getattr(p,'is_cohort',False)]
print('cohorts',len(co),'persons',len(w.persons))
print('nonguard cohort pursuits n:',collections.Counter(len(p.pursuits) for p in co))
# lord steward
for o,off in w.offices.items():
    if 'steward' in o:
        from engine.season.queries.world_q import hold_force
        t=hold_force(w,o); print(o, t.subject if t else None)

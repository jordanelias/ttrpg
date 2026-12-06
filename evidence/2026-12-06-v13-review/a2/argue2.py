import sys
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.tests.test_in12_step9 import _argue_world,_argue,_resolve,ARGUER,HEARER
from engine.season.data.fixtures import DEFAULT_FIXTURES
print('pursuit_shift', DEFAULT_FIXTURES.get('pursuit_shift'))
seen={}
for i in range(60):
    w,d,pid,keys=_argue_world()
    b=dict(w.persons[HEARER].pursuits)
    out=_resolve(w,d,_argue(pid,f"ar_{i}"))
    seen.setdefault(out[0].degree,[]).append((b,dict(w.persons[HEARER].pursuits), [(e.kind,e.degree) for e in out], [ (c.field if hasattr(c,'field') else c) for c in out[0].changes][:2]))
for k,v in seen.items(): print(k,len(v),v[0][:3])
# every event's causes
w,d,pid,keys=_argue_world()
out=_resolve(w,d,_argue(pid,"ar_1"))
for e in out: print(e.kind,e.degree,e.causes,getattr(e,'ending',None) and str(e.ending)[:300])

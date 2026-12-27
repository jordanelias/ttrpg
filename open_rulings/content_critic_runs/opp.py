import collections,itertools
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q as Q
C=collections.Counter
w=build_realm(0)
def count(ids):
    c=C()
    for a,b in itertools.combinations(ids,2): c[Q.commensurate(w,a,b)]+=1
    return dict(c)
ids=sorted(w.persons); named=[i for i in ids if not w.persons[i].is_cohort]
for arm in ('any','stands'):
    w.fixtures._v['held_reading']=arm
    print(arm,'all',count(ids),'named',count(named))

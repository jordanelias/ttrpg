import sys, collections, time
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q
from engine.season.tests.test_march import _fold_one, _march_act, _weigh
from engine.season.tests import test_cr_24_winner_casualties as T
def run(seed, wa, wd, units="person", target="set_s_036", fac="fac_church_of_solmund"):
    w=build_realm(seed)
    _weigh(w, T.MARCHERS, wa)
    _weigh(w, world_q.mustered(w, target, fac), wd)
    w.fixtures=(w.fixtures.sweep("field_units", units).sweep("field_winner_casualties","engine"))
    before={pid:w.persons[pid].body for pid in w.persons}
    ev=_fold_one(w, _march_act(T.ACTOR, target, T.SEAT), contest_max_depth=2)
    k=[e.kind for e in ev if e.kind.startswith("field.")]
    att=sum(before[p]-w.persons[p].body for p in T.MARCHERS if p in w.persons)
    de=sum(before[p]-(w.persons[p].body if p in w.persons else 0) for p in world_q.mustered(w, target, fac) if p in before)
    return (k[0] if k else "none"), att, de
w=build_realm(1)
print("fort at target:", world_q.fortification_of(w,"set_s_036"), "defenders n:",len(world_q.mustered(w,"set_s_036","fac_church_of_solmund")))
sys.stdout.flush()
S=int(sys.argv[1])
for (wa,wd) in [(6,2),(20,2),(2,6),(6,6),(1,1),(12,12)]:
    c=collections.Counter(); A=0;D=0; t=time.time()
    for s in range(S):
        r,a,d=run(s,wa,wd); c[r]+=1; A+=a; D+=d
    print(f"marchers {wa} vs defenders {wd} (weight each):",dict(c),"mean body lost att %.0f def %.0f"%(A/S,D/S),"%.0fs"%(time.time()-t)); sys.stdout.flush()

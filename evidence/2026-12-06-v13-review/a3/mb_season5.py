import sys, collections, time
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q
from engine.season.tests.test_march import _fold_one, _march_act, _weigh
from engine.season.tests import test_cr_24_winner_casualties as T
def run(seed, wa, wd, target="set_s_036", fac="fac_church_of_solmund", rich=True, fort=None):
    w=build_realm(seed)
    if rich:
        for r in w.rungs.values():
            if r.stores is not None and "grain" in r.stores: r.stores["grain"]=10**7
    if fort is not None:
        for s in w.sites.values(): s.condition=fort
    _weigh(w, T.MARCHERS, wa); _weigh(w, world_q.mustered(w, target, fac), wd)
    w.fixtures=w.fixtures.sweep("field_units","person")
    before={pid:w.persons[pid].body for pid in w.persons}
    ev=_fold_one(w, _march_act(T.ACTOR, target, T.SEAT), contest_max_depth=2)
    k=[e.kind for e in ev if e.kind.startswith("field.")]
    att=sum(before[p]-w.persons[p].body for p in T.MARCHERS if p in w.persons)
    de=sum(before[p]-(w.persons[p].body if p in w.persons else 0) for p in world_q.mustered(w, target, fac) if p in before)
    return (k[0] if k else "none"), att, de
S=int(sys.argv[1])
for rich,wa,wd,ft in [(True,6,2,0),(True,20,2,None),(True,2,6,0)]:
    c=collections.Counter(); A=0;D=0; t=time.time()
    for s in range(S):
        r,a,d=run(s,wa,wd,rich=rich,fort=ft); c[r]+=1; A+=a; D+=d; print("  run",s,r,flush=True)
    print(f"fort={ft} rich={rich} marchers {wa} vs defenders {wd}:",dict(c),"mean body lost att %.0f def %.0f"%(A/S,D/S),"%.0fs"%(time.time()-t)); sys.stdout.flush()

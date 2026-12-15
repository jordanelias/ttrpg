import sys, collections
sys.path.insert(0, '/home/user/ttrpg')
from engine.season.harness.populated import build_realm
from engine.season.queries import world_q as Q
print("ARMS_KINDS", dict(Q.ARMS_KINDS))
OLD = {"arms_dagger":1,"arms_spear":2,"arms_sword":3,"arms_longsword":4}
tot=0; diff=0
for seed in (0,1,2,3):
    w = build_realm(seed)
    pids=[p for p,x in w.persons.items() if not x.is_cohort]
    new = {p:Q.kit_of(w,p) for p in pids}
    saved = dict(Q.ARMS_KINDS)
    for k,r in OLD.items():
        f,key,_ = Q.ARMS_KINDS[k]; Q.ARMS_KINDS[k]=(f,key,r)
    old = {p:Q.kit_of(w,p) for p in pids}
    Q.ARMS_KINDS.clear(); Q.ARMS_KINDS.update(saved)
    d = [p for p in pids if old[p]!=new[p]]
    tot+=len(pids); diff+=len(d)
    print("seed",seed,"persons",len(w.persons),"noncohort",len(pids),dict(collections.Counter(new.values())),"old-vs-new differ",len(d),d)
    if seed==0:
        print("p_npc_089", new.get("p_npc_089"), "old", old.get("p_npc_089"))
print("TOTAL",tot,"DIFF",diff)

import sys, collections
sys.path.insert(0, '/home/user/ttrpg')
from engine.season.harness.populated import build_realm
from engine.season.queries import world_q as Q
from engine.season.state.gate import holdings_of
OLD = {"arms_dagger":1,"arms_spear":2,"arms_sword":3,"arms_longsword":4}
tot=diff=0
for seed in (0,1,2,3):
    w = build_realm(seed)
    pids=list(w.persons)
    new = {p:Q.kit_of(w,p) for p in pids}
    saved = dict(Q.ARMS_KINDS)
    for k,r in OLD.items():
        f,key,_ = Q.ARMS_KINDS[k]; Q.ARMS_KINDS[k]=(f,key,r)
    old = {p:Q.kit_of(w,p) for p in pids}
    Q.ARMS_KINDS.clear(); Q.ARMS_KINDS.update(saved)
    d=[p for p in pids if old[p]!=new[p]]
    tot+=len(pids); diff+=len(d)
    if seed==0:
        p=w.persons["p_npc_089"]
        print("089 holdings", holdings_of(w,"p_npc_089"), "lives_in", Q.lives_in(p))
        for r in list(holdings_of(w,"p_npc_089"))+[Q.lives_in(p)]:
            print(" ", r, w.rungs[r].stores)
        # kit census distinct over multi-source
        # how many persons hold on both sources w/ two weapon kinds
print("ALL persons", tot, "differ", diff)
# control: hand-built single-source
import engine.season.tests.test_cp_t03_03_kit as K
print([n for n in dir(K) if n.startswith('_')][:20])
a=K._holders(("arms_spear","arms_sword"), ())
print("new", Q.kit_of(a, K.ACTOR))
for k,r in OLD.items():
    f,key,_ = Q.ARMS_KINDS[k]; Q.ARMS_KINDS[k]=(f,key,r)
print("old", Q.kit_of(a, K.ACTOR))

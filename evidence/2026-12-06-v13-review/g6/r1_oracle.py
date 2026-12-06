# R1: the threadwork oracle hand-called at season scale for the four TS>=30 persons of build_realm(0)
# (spirit = attr.spirit.will, ts = Person.thread_sensitivity, read off the R3 run). Module scale; no season loop.
import sys, collections, hashlib
sys.path.insert(0,'/home/user/ttrpg')
from systems.threadwork.sim import operations as O, coherence as C
from systems.threadwork.sim.params import DEPTH_TS_MINIMUM
from engine.dice_engine.draw import Draw
class Pr:
    def __init__(s,aid,spirit,ts): s.actor_id=aid; s.spirit=spirit; s.ts=ts; s.focus=3
PEOPLE=[Pr("p_npc_001",6,75),Pr("p_npc_075",3,60),Pr("p_npc_002",4,50),Pr("p_npc_005",1,35)]
CTRL=[Pr("ctl_ts29",4,29),Pr("ctl_ts0",4,0)]
def rng(*k): return Draw(hashlib.blake2b("|".join(map(str,k)).encode(),digest_size=8).hexdigest())
N=400
print("== (a) pools and band odds, n=%d per cell (oracle roll_pool, integer)"%N)
for p in PEOPLE+CTRL:
    print(p.actor_id,"spirit",p.spirit,"ts",p.ts,"pool",O._actor_pool(p))
    lp=collections.Counter(O.attempt_leap(p,{},rng=rng("leap",p.actor_id,i)).degree for i in range(N))
    print("   Leap:",dict(lp))
    for scale in ("Personal","Relational","Field","Structural"):
        C.reset_all()
        res=[O.attempt_weaving(p,{"scale":scale},rng=rng("w",p.actor_id,scale,i)) for i in range(N)]
        deg=collections.Counter(r.degree for r in res)
        cost=sum(r.coherence_delta for r in res)/N
        print("   weave %-10s Ob %d  F %.2f P %.2f S %.2f O %.2f  mean cost %.2f  (DEPTH_TS_MINIMUM %d -> %s)"%(
            scale,O.DEPTH_OB[scale],deg["Failure"]/N,deg["Partial"]/N,deg["Success"]/N,deg["Overwhelming"]/N,cost,
            DEPTH_TS_MINIMUM[scale],"eligible" if p.ts>=DEPTH_TS_MINIMUM[scale] else "BELOW, not enforced"))
print()
print("== (b) C-2 'must bite': k Relational weavings per season, 8 seasons, one season's rest at equilibrium between (recover seasons=1)")
for p in (PEOPLE[1],PEOPLE[3]):
    for k in (1,2,3,4,6,8):
        C.reset_all()
        for s in range(8):
            for j in range(k):
                O.attempt_weaving(p,{"scale":"Relational"},rng=rng("spam",p.actor_id,k,s,j))
            st=C.get_state(p.actor_id)
            peak=(st.resting_point,st.elastic_displacement,st.band) if st else (0,0,"Stable")
            C.recover(p.actor_id,seasons=1,environment_in_equilibrium=True,source="rest")
        st=C.get_state(p.actor_id)
        f=C.check_coherence_failure_transition(p.actor_id)
        print("  %s pool %d k=%d/season: after 8 seasons resting_point %d (permanent set), last in-season peak band %s, crossed=%s"%(
            p.actor_id,O._actor_pool(p),k,st.resting_point,peak[2],f.failed))
print()
print("== (c) control: no rest at all (environment not in equilibrium), 1 Relational weaving a season, 8 seasons")
for p in (PEOPLE[1],):
    C.reset_all()
    for s in range(8):
        O.attempt_weaving(p,{"scale":"Relational"},rng=rng("norest",p.actor_id,s))
        C.recover(p.actor_id,seasons=1,environment_in_equilibrium=False,source="rest")
    st=C.get_state(p.actor_id); print("  ",p.actor_id,"resting_point",st.resting_point,"elastic",st.elastic_displacement,"band",st.band,"crossed",st.crossed)
print()
print("== (d) Leap charge (C-TW-3): Leap cost by degree, p_npc_005 (pool 8, Ob 2), n=%d"%N)
C.reset_all(); cc=collections.Counter()
for i in range(N):
    r=O.attempt_leap(PEOPLE[3],{},rng=rng("lc",i)); cc[(r.degree,r.coherence_delta)]+=1
print("  ",dict(cc))
print("== (e) ts<30: attempt_leap result for ctl_ts29:",O.attempt_leap(CTRL[0],{},rng=rng("x")).degree,O.attempt_leap(CTRL[0],{},rng=rng("x")).notes)

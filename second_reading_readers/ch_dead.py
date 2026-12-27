"""usage: ch_dead.py SEED OUT : kill the Duke of Varfell and the Duchess of Hafenmark at the opening of season 1; wound two people of name near death; two seasons; who hears, who acts."""
import sys; S="/tmp/claude-0/s/442496415335/scratchpad"; repo=S+"/after"; sys.path.insert(0,repo); sys.path.append(S+"/pylib"); sys.setrecursionlimit(100000)
import cloudpickle as pickle, time; from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.harness import probes as P
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
import engine.season.loop.matter as M
from engine.season.queries import world_q as Q, person_q as PQ
seed=int(sys.argv[1]); w=build_realm(seed); w.fixtures=w.fixtures.sweep("question_aggregation_rule","first")
seats=["off_duke_varfell","off_duchess_hafenmark"]; dead=[Q.hold_force(w,s).subject for s in seats]
lands={d:[t.object for t in w.tenures if t.kind=="hold" and t.live and t.subject==d] for d in dead}
hurt=[p for p in ("p_npc_020","p_npc_036") if p in w.persons]; KILL=list(dead); orig=SeasonDriver.matter
def matter(self,token,actorless=None):
    global KILL
    out=list(orig(self,token,actorless)); m=len(self.w.log)
    for d in KILL: M._die(self.w,token,d)
    if KILL:
        for h in hurt: self.w.persons[h].body=60
    KILL=[]; return out+list(self.w.log)[m:]
SeasonDriver.matter=matter
d=SeasonDriver(w); ch=P.chooser(w,verbs=resolvable_verbs()); print("dead",dead,lands,"hurt",hurt,flush=True)
for n in (1,2):
    d.season(ch,question=None,contest_max_depth=w.fixtures.get("contest_max_depth"))
    print("season",n,"dead gone",[x not in w.persons for x in dead],"body of the hurt",[(h,w.persons[h].body if h in w.persons else "dead") for h in hurt],flush=True)
    for x in dead:
        kn=[p.id for p in w.persons.values() if not p.is_cohort and any(c.subject==x and "died" in str(c.predicate) for c in p.ledger)]
        print("  know of the death of",x,len(kn),kn[:14])
    for s in seats:
        h=Q.hold_force(w,s); print("  seat",s,"held by",h and h.subject,"| know it is empty",sum(PQ.vacant_named(p.ledger,s) for p in w.persons.values() if not p.is_cohort))
    print("  lands with no holder",sum(not any(t.kind=="hold" and t.live and t.object==o for t in w.tenures) for x in dead for o in lands[x]),"of",sum(map(len,lands.values())))
    for a in d.resolved:
        if a.verb in("succeed","confer","establish","claim","appoint"): print("   try",a.verb,a.actor,a.via,{k:str(v)[:40] for k,v in (a.payload or {}).items()},"day",a.day,[e.kind for e in w.log if a.id in e.causes][:3])
    for h in hurt: print("  hurt",h,Counter((a.verb) for a in d.resolved if a.actor==h))
pickle.dump((w,list(d.resolved)),open(S+f"/out/dead_s{seed}.pkl","wb"))

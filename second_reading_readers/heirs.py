import sys
repo, tag, seed, n = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
S="/tmp/claude-0/s/442496415335/scratchpad"
sys.path.insert(0, repo); sys.path.append(S+"/pylib"); sys.setrecursionlimit(100000)
import pickle
import engine.season.boot.realm
from engine.season.queries import world_q as Q
from engine.season.state.carriers import Tenure
def load(): return pickle.load(open(f"{S}/out/{tag}_s{seed}_t{n}.pkl","rb"))[0]
def wars(w): return [p for p in w.propositions.values() if p.mood==Q.WAR_MOOD and Q.minting_verb(w,p.id)=="declare"]
def show(w,label):
    if hasattr(w,"discard_caches"): w.discard_caches()
    ts=[t for t in Q.troubles(w) if "war" in t.kind]
    print(f"  {label}: ", [(p.subject[4:],p.value[4:],"AT WAR" if Q.at_war(w,p.subject,p.value) else "no war") for p in wars(w)], "| list open:", sum(t.closed is None for t in ts), "closed:", sum(t.closed is not None for t in ts))
w=load(); print(tag,seed,"after season",n); show(w,"as played")
act={p.id:Q._creating_act(w,p.id) for p in wars(w)}
print("  declared via", [(a.actor,a.via) for a in act.values()])
# arm 1: every waging seat empty
for heir in (False,True):
    w=load(); seats=set()
    for p in wars(w):
        for t in w.tenures:
            if t.kind=="commit" and t.object==p.id and t.live:
                for h in w.seat_holds(t.subject):
                    if h.live and Q.MUSTER_ACT in h.granted_acts: seats.add((h.object,h.subject,h.id))
    for o,s,i in seats:
        t=next(t for t in w.persons[s].tenures if t.id==i); t.until=w.tick
        if heir:
            new=next(p.id for p in sorted(w.persons.values(),key=lambda p:p.id) if not p.is_cohort and p.id!=s and not any(h.live for h in w.seat_holds(p.id)) and (Q.faction_of(w,p.id) in (w.offices[o].faction,)))if any(not p.is_cohort and p.id!=s and not any(h.live for h in w.seat_holds(p.id)) and Q.faction_of(w,p.id)==w.offices[o].faction for p in w.persons.values()) else next(p.id for p in sorted(w.persons.values(),key=lambda p:p.id) if not p.is_cohort and p.id!=s and not any(h.live for h in w.seat_holds(p.id)))
            kw={}
            w.add_tenure(Tenure(f"t_heir_{o}",new,o,"hold",since=w.tick,granted_acts=t.granted_acts) if "granted_acts" in Tenure.__dataclass_fields__ else Tenure(f"t_heir_{o}",new,o,"hold",since=w.tick))
    show(w,"heir seated " if heir else "seats empty ")

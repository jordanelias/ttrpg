"""usage: occ.py REPO TAG SEED SEASONS : occupation at the build, and every seizure/burning in the seasons with whether the seizer's army marched in before."""
import sys
repo, tag, seed, n = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
S="/tmp/claude-0/s/442496415335/scratchpad"
sys.path.insert(0, repo); sys.path.append(S+"/pylib"); sys.setrecursionlimit(100000)
import pickle
import engine.season.boot.realm
from engine.season.queries import world_q as Q
from engine.season.state.carriers import subject_of
def load(k): return pickle.load(open(f"{S}/out/{tag}_s{seed}_t{k}.pkl","rb"))[0]
w=load(0)
towns=[r.id for r in w.rungs.values() if Q.is_field_kind(w,r.id)]
facs=list(Q.faction_props(w))
pairs=[(t,f) for t in towns for f in facs if Q.holder_faction_of(w,t) not in (None,f) and Q.occupies(w,t,f)]
seize={o for o in w.offices for t in towns if Q.holder_faction_of(w,t) is not None and Q.place_seizable_by(w,o,t)}
raze={o for o in w.offices for t in towns if Q.may_ruin(w,o,t)}
war=[(a,b) for a in facs for b in facs if a<b and Q.at_war(w,a,b)]
print(tag,seed,"BUILD pairs",len(pairs),"seats seize",len(seize),"raze",len(raze),"wars",war)
w=load(n)
log=list(w.log)
arr={}
for i,e in enumerate(log):
    a=Q.causing_act(w,e)
    f=(Q.seat_faction(w,a.via) or Q.faction_of(w,a.actor)) if a is not None else None
    if e.kind in ("army.arrived","field.won","field.unopposed") and a is not None and a.verb=="march": arr.setdefault((subject_of(a),f),(i,e.kind,a.day))
    if e.kind in ("rung.seized","rung.razed","site.razed","site.seized"):
        sub=subject_of(a); place=sub if sub in w.rungs else getattr(w.sites.get(sub),"rung",None)
        came=[(k,v) for k,v in arr.items() if k[1]==f and v[0]<=i and (k[0] in Q.ancestry(w,place) or place in Q.ancestry(w,k[0]))]
        print("  ",e.kind,"by",f,a.actor,a.verb,"via",a.via,"place",sub,"season",e.emitted_at,"day",a.day,"MARCHED" if came else "NO MARCH",came[:1])
print(tag,seed,"END pairs",[(t,f) for t in towns for f in facs if Q.holder_faction_of(w,t) not in (None,f) and Q.occupies(w,t,f)][:8])

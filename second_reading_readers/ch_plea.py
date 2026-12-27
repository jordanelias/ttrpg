import sys; S="/tmp/claude-0/s/442496415335/scratchpad"; repo=S+"/after"; sys.path.insert(0,repo); sys.path.append(S+"/pylib"); sys.setrecursionlimit(100000)
import pickle; from collections import Counter
import engine.season.boot.realm
from engine.season.queries import world_q as Q, person_q as PQ
w,res,_=pickle.load(open(S+"/out/after_s0_t2.pkl","rb")); w.discard_caches() if hasattr(w,"discard_caches") else 0
nm=lambda i:(w.persons[i].name if isinstance(i,str) and i in w.persons else str(i))
print("HUNGER",[(e.kind,e.emitted_at,[(o.subject,o.predicate,o.value) for o in e.observed][:2]) for e in w.log if e.kind.startswith("hunger")])
P=[]
for r in w.records.values():
    if r.kind!="petition": continue
    sm=r.subject_matter; mk=Q.issuer_of(w,r.id); a=Q._creating_act(w,r.id); terms=sm.get("terms")
    after=[(b.verb,nm(b.actor),e.kind) for e in w.log for b in [Q.causing_act(w,e)] if b is not None and isinstance(b.payload,dict) and b.id!=a.id and (b.payload.get("subject")==r.id or b.payload.get("petition")==r.id)]
    P.append((a.actor.startswith("cohort"),nm(mk),dict(sm),a.day,a.season if hasattr(a,"season") else None,Q.petition_ignored_by(w,r.id),[nm(t.subject) for t in Q.edges_to(w,"hold",r.id) if t.live],after[:4]))
print("petitions",len(P),"by crowds",sum(p[0] for p in P),"to",Counter(nm(x) for p in P for x in Q.addressees_of(p[2])))
for p in P:
    if p[0]: print("  CROWD",p[1:])
print("named sample"); 
for p in [p for p in P if not p[0]][:8]: print("  ",p[1:])
print("kinds",{k:v for k,v in Counter(e.kind for e in w.log).items() if "petition" in k or "matter" in k or "riot" in k or "relief" in k or "transfer" in k})
hungry=[p for p in w.persons.values() if p.is_cohort and p.id in w._subsistence_shortfall]
print("hungry crowds at end",[(p.id,Q.short_here(w,p),Q.riot_place(w,p)) for p in hungry])
print("riot acts",[(a.actor,a.payload,a.day) for a in res if a.verb=="riot"])

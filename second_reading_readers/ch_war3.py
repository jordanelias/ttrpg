import sys; S="/tmp/claude-0/s/442496415335/scratchpad"; sys.path.insert(0,S+"/after"); sys.path.append(S+"/pylib"); sys.setrecursionlimit(100000)
import pickle
from engine.season.queries import world_q as Q
w=pickle.load(open(S+"/out/war_mid.pkl","rb"))
for k in("war.declared","rung.seized","army.arrived"):
    h=[p for p in w.persons.values() if any(c.predicate==k for c in p.ledger)]; e=next(e for e in w.log if e.kind==k)
    print(k,"held by",len(h),"named",[p.name for p in h if not p.is_cohort][:12],"at",Q.place_of(w,Q.causing_act(w,e).actor),"observed",[(o.subject,o.predicate) for o in e.observed][:5])

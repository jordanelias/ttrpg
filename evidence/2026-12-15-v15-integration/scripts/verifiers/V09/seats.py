import statistics as st
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q as WQ
w=build_realm(0)
ps=[p for p in w.persons.values()]
print("persons",len(ps))
sets=[]; ns=[]
for p in ps:
    s=WQ.seats_named(w,p)
    ns.append(len(s)); sets.append(tuple(s))
print("with >0 seats",sum(1 for n in ns if n),"median among those",st.median([n for n in ns if n]), "median all",st.median(ns),"distinct sets",len({s for s in sets if s}))

import sys; sys.path.insert(0,"/tmp/claude-0/s/442496415335/scratchpad/after")
from engine.season.boot.realm import build_realm
from engine.season import epistemic as E
w=build_realm(0)
for k in("war.declared","rung.seized","person.died","tenure.closed","field.won","hunger.began","matter.determined","dispensation.issued","peace.accepted","covenant.offered","army.arrived"): print(k,E._reach_of(w,k))

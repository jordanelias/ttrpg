from engine.season.boot.realm import build_realm
from engine.season.queries import world_q
w=build_realm(0)
for s in w.sites.values():
    if s.kind=="smithy":
        print(s.id,s.rung,w.rungs[s.rung].kind,s.condition,"stores",w.rungs[s.rung].stores,"makeable",world_q.makeable(w,s.id,"arms"),"present",len(world_q.presence(w,s.rung)))
kits={}
for pid in w.persons:
    k=world_q.kit_of(w,pid); kits[k]=kits.get(k,0)+1
print(kits)

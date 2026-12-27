from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q
w=build_realm(0)
c=Counter()
for r in w.rungs.values():
    if r.kind!="settlement": continue
    d=dict(world_q.demanded(w,r.id)); g=dict(world_q.delivered(w,r.id))
    short={k:d[k]-g.get(k,0) for k in d if d[k]>g.get(k,0)}
    if not d: c['nobody']+=1; continue
    key=tuple(sorted(short)) or ('fed',)
    c[key]+=1
    if short: print(r.id,"want",d,"got",g,"cover",world_q.hunger(w,r.id)[1])
print(c)

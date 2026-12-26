import sys; sys.path.insert(0,'@WORK@/main')
import pickle
from collections import Counter,defaultdict
from engine.season.queries import world_q as q
from engine.season.state.gate import seat_faction
def nm(w,x):
    for c in ('persons','rungs','propositions','offices'):
        o=getattr(w,c).get(x)
        if o is not None: return getattr(o,'name',None) or getattr(o,'value',None) or x
    return x
f=sys.argv[1]
w=pickle.load(open(f,'rb'))
K=Counter(e.kind for e in w.log)
want=['war.declared','declare.refused','march.declared','march.refused','field.won','field.lost','field.drawn','field.unopposed','army.arrived','siege.pressed','rung.seized','person.died','place.surrendered','capture.made','person.captured','seize.refused']
print(f,{k:K[k] for k in want if K[k]})
for e in w.log:
    if e.kind in ('war.declared','field.won','field.lost','field.drawn','field.unopposed','rung.seized','person.died','march.declared','place.surrendered'):
        a=next((w.acts.get(c) for c in (e.causes or []) if w.acts.get(c)),None)
        if a is not None:
            t=(a.payload or {}).get('subject')
            print(e.emitted_at,getattr(e,'day',''),e.kind,'| by',nm(w,a.actor),'|',a.verb,'on',nm(w,t),t if t in w.rungs else '','| for',seat_faction(w,a.via) if a.via else None,'| holder now',q.holder_faction_of(w,t) if t in w.rungs else '')
        else: print(e.emitted_at,e.kind,[c.subject for c in e.changes][:3])
low=[(nm(w,p.id),p.body,getattr(p,'body_ceiling',None)) for p in w.persons.values() if not p.is_cohort and p.body<600]
print('hurt named',low)

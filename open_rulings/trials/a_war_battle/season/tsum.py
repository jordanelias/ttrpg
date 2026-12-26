import sys; sys.path.insert(0,'@WORK@/main')
import pickle
from collections import Counter
from engine.season.queries import world_q as q
from engine.season.state.gate import seat_faction
for tag in ('w','g'):
  for s in (0,1,2):
    try: w=pickle.load(open(f'{tag}_s{s}_t3.pkl','rb'))
    except Exception as e: print(tag,s,'missing'); continue
    c=Counter(); t=Counter(); seized=Counter()
    for e in w.log:
        a=next((w.acts.get(x) for x in (e.causes or []) if w.acts.get(x)),None)
        if e.kind in('field.won','field.lost','field.drawn','field.unopposed'): c[e.kind]+=1
        if e.kind=='rung.seized': seized[seat_faction(w,a.via) if a and a.via else '?']+=1
        if e.kind in('march.declared','person.died','war.declared'): t[e.kind]+=1
    h=Counter(q.holder_faction_of(w,r.id) for r in w.rungs.values() if r.kind=='settlement')
    named=[p for p in w.persons.values() if not p.is_cohort]
    print({'w':'today','g':'trial'}[tag],s,dict(c),dict(t),'seized by',dict(seized),'| towns',{str(k)[4:]:v for k,v in h.items()},'| near death',sum(p.body<100 for p in named),flush=True)

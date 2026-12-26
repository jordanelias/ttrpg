import sys; sys.path.insert(0,'@WORK@/main')
import pickle
from engine.season.queries import world_q as q
from engine.season.state.gate import seat_faction
for f in sys.argv[1:]:
    w=pickle.load(open(f,'rb')); print(f)
    lands={}
    for r in w.rungs.values():
        if r.kind=='settlement':
            h=q.holder_faction_of(w,r.id); lands[h]=lands.get(h,0)+1
    print('  towns held now',lands)
    for e in w.log:
        a=next((w.acts.get(c) for c in (e.causes or []) if w.acts.get(c)),None)
        if e.kind=='war.declared':
            own=seat_faction(w,a.via); t=a.payload['subject']; p=f'prop:{a.id}'
            print('  s',e.emitted_at,'declared',own,'on',t,'| live now',q.at_war(w,own,t),'| payload',{k:str(v)[:60] for k,v in a.payload.items()},'| q',str(getattr(a,'question',None) or getattr(a,'cause',None) or '')[:120])

import sys; sys.path.insert(0,'@WORK@/main')
import pickle
from collections import Counter
from engine.season.queries import world_q as q
from engine.season.state.gate import seat_faction,may_wage,may_declare
from engine.season.data.rosters import FACTION_BY_PROP
def nm(w,x): 
    o=w.persons.get(x) or w.propositions.get(x) or w.rungs.get(x); return (getattr(o,'name',None) or x) if o else x
for s in (0,1,2):
    w=pickle.load(open(f'@WORK@/w_s{s}_t3.pkl','rb'))
    w0=pickle.load(open(f'@WORK@/w_s{s}_t0.pkl','rb'))
    act=lambda e:next((w.acts.get(c) for c in (e.causes or []) if w.acts.get(c)),None)
    print('seed',s,'may declare at start',{f:[nm(w0,p) for p in w0.persons if may_declare(w0,p,f)] for f in FACTION_BY_PROP if any(may_declare(w0,p,f) for p in w0.persons)})
    print('  may wage at start',{f:[nm(w0,p) for p in w0.persons if may_wage(w0,p,f)] for f in FACTION_BY_PROP if any(may_wage(w0,p,f) for p in w0.persons)})
    c=Counter()
    for e in w.log:
        a=act(e)
        if e.kind=='war.declared': print('  war',e.emitted_at,nm(w,a.actor),'for',seat_faction(w,a.via),'on',a.payload.get('subject'))
        if e.kind=='march.declared':
            f=seat_faction(w,a.via); t=a.payload.get('subject'); h=q.holder_faction_of(w,t) if t in w.rungs else None
            from engine.season.queries import faction_q
            wr=bool(f and h and faction_q.at_war(w,'prop:'+f[4:] if False else f,h)) if f and h else None
            c[(nm(w,a.actor),f,'may declare' if may_declare(w,a.actor,f) else 'not head')]+=1
    print('  marches by',dict(c))

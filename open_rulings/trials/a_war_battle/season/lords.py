import sys; sys.path.insert(0,'@WORK@/main')
import pickle
from collections import Counter
from engine.season.queries import world_q as q, faction_q
from engine.season.state.gate import seat_faction,may_declare,may_wage
P='@WORK@/'
tot=Counter()
for s in (0,1,2):
    W=[pickle.load(open(f'{P}w_s{s}_t{t}.pkl','rb')) for t in range(4)]; w=W[3]
    act=lambda e:next((w.acts.get(c) for c in (e.causes or []) if w.acts.get(c)),None)
    wars=[]
    for e in w.log:
        a=act(e)
        if e.kind=='war.declared': wars.append((e.emitted_at,getattr(e,'day',0) or 0,{seat_faction(w,a.via),a.payload.get('subject')}))
    for e in w.log:
        if e.kind!='march.declared': continue
        a=act(e); f=seat_faction(w,a.via); t=a.payload.get('subject'); w1=W[min(e.emitted_at,3)]
        h=q.holder_faction_of(w1,t) if t in w1.rungs else None
        head=may_declare(w1,a.actor,f); d=getattr(e,'day',0) or 0
        war=any({f,h}==p and (x,y)<=(e.emitted_at,d) for x,y,p in wars)
        tot[('head' if head else 'lord','own land' if h==f else 'nobody holds' if h is None else 'war' if war else 'no war')]+=1
for k,v in sorted(tot.items()): print(k,v)

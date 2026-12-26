"""After one season: for each act whose news goes to the whole realm, who holds a claim of it and from which day; does the one it concerns hear before strangers do."""
import os,sys,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import simlib as S
from collections import Counter,defaultdict
from engine.season.queries import world_q as Q
from engine.season.state.attribution import causing_act
from engine.season.epistemic import EVENT_REACH
seed=int(sys.argv[1]); r=S.Run(seed); w=r.w
town=lambda pl: None if pl is None else Q.settlement_at(w,pl)
t=time.process_time(); dg=r.season(); print('cpu',round(time.process_time()-t),'hash',dg['hash'],'deposits',dg['res']['deposits'],'still on the way',len(w.under_way), flush=True)
wide={e.id:e for e in w.log if e.kind in EVENT_REACH and EVENT_REACH[e.kind]!='settlement'}
dep=defaultdict(dict); kinds=Counter(); allk=Counter()
led={c.id:c for p in w.persons.values() for c in p.ledger}
for e in w.log:
    if e.kind!='claim.deposited' or not e.causes: continue
    for s in e.changes:
        c=led.get(s.subject)
        if c is None: continue
        src=next((x for x in w.log if x.id==e.causes[0]),None) if False else None
        if e.causes[0] in wide:
            d=dep[e.causes[0]]; d[c.holder]=min(d.get(c.holder,(99,99)),(c.when,c.lap)); kinds[wide[e.causes[0]].kind]+=1
        allk[(c.predicate.split(':')[0])]+=1
print('claims held now by predicate',allk.most_common(14))
w.tick-=1
late=0; pairs=0; same=Counter(); gap=[]; n=Counter(); hold=Counter()
for eid,d in dep.items():
    e=wide[eid]; a=causing_act(w,e); n[e.kind]+=1; hold[e.kind]+=len(d)
    if a is None: continue
    pl=w.places_on(e) or {}
    ten={t.id:t.subject for t in w.tenures} if 'ten' not in globals() else ten
    who={x for x in (a.sent_to,(a.payload or {}).get('to'),*(ten.get(c.subject) for c in e.changes)) if x in w.persons and x!=a.actor}
    for x in who:
        if town(pl.get(x))==town(pl.get(a.actor)): continue
        far=lambda q: Q.road_days(w,pl.get(a.actor),pl.get(q),'rider') if pl.get(q) else None
        dx=far(x)
        strangers=[v for p,v in d.items() if p not in who and p!=a.actor and dx is not None and (y:=far(p)) is not None and y>=dx]
        if not strangers: continue
        pairs+=1; mine=d.get(x)
        if mine is None or min(strangers)<mine: late+=1; gap.append(None if mine is None else mine[1]-min(strangers)[1])
print('events of realm-wide news',dict(n)); print('mean holders each',{k:round(hold[k]/n[k],1) for k in n})
print('person concerned, in another town:',pairs,'cases; strangers elsewhere knew first in',late,'days earlier',Counter(gap).most_common(8))

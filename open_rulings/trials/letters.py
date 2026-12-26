"""When does the writer of a letter learn what came of it at the far end? Reads one automatic season."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import simlib as S
from collections import Counter,defaultdict
from engine.season.queries import world_q as Q
from engine.season.state.attribution import causing_act
r=S.Run(0); w=r.w; r.season(); w.tick-=1
ev={e.id:e for e in w.log if e.kind!='claim.deposited'}; led={c.id:c for p in w.persons.values() for c in p.ledger}; knows=defaultdict(list)
for e in w.log:
    if e.kind=='claim.deposited' and e.causes and e.causes[0] in ev:
        for s in e.changes:
            c=led.get(s.subject)
            if c is not None and c.predicate!='seen': knows[e.causes[0],c.holder].append(c.lap)
C=Counter()
for i,e in ev.items():
    a=causing_act(w,e)
    if a is None or a.form not in('wrote','order','reply') or e.degree is None or e.kind.startswith(('scar','capab')): continue
    pl=w.places_on(e) or {}; far=a.sent_to in w.persons and Q.settlement_at(w,pl.get(a.sent_to))!=Q.settlement_at(w,pl.get(a.actor))
    k=knows.get((i,a.actor)); C[(a.verb,e.kind,'far' if far else 'near or nobody','writer knows '+('the same day' if k and min(k)<=e.day else 'later' if k else 'nothing'))]+=1
for k,v in C.most_common(30): print(v,k)

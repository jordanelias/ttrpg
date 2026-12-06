import sys, collections, time
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.harness import probes as P
from engine.season.queries import person_q, world_q
t=time.time()
w=build_realm(0); d=SeasonDriver(w); ch=P.chooser(w, verbs=resolvable_verbs())
fx=w.fixtures
def disp(p,r):
    return person_q.holds_dispute(w.persons[p], r, fx.get("scar_weight_shift"), fx.get("sworn_bond"), fx.get("deed_counterparty"), fx.get("scar_hold"), fx.get("scar_primary_mass"))
print("before: dispute 007->010",disp('p_npc_007','p_npc_010'),"010->007",disp('p_npc_010','p_npc_007'))
d.season(ch, question=None, contest_max_depth=fx.get("contest_max_depth"))
print("season done",round(time.time()-t,1))
acc=[a for a in d.resolved if a.verb=='accept']
print("accepts",[(a.id[:10],a.actor,(a.payload or {}).get('to')) for a in acc])
ev=[e for e in w.log if acc and acc[0].id in e.causes]
for e in ev: print("EV",e.kind,"ending",getattr(e,'ending',None),"changes",[getattr(c,'subject',None) for c in e.changes][:3],"observed",[ (o.subject,o.predicate,o.value) for o in (getattr(e,'observed',None) or ())][:6])
evids={e.id for e in ev}
place=world_q.event_place(w, ev[0]) if ev else None
from engine.season.queries import cache
pres=cache.presence_index(w).get(place,()) if place else ()
print("event place",place,"persons present there now",len(pres))
hold=collections.Counter()
for pid,p in w.persons.items():
    for c in p.ledger:
        if c.predicate in ('duel.yielded','accept.declared'):
            hold[(c.predicate, 'party' if pid in ('p_npc_007','p_npc_010') else 'other', c.source)]+=1
print("claims of the duel events by predicate/holder/source:",dict(hold))
print("after: dispute 007->010",disp('p_npc_007','p_npc_010'),"010->007",disp('p_npc_010','p_npc_007'))
print("regard 007->010",round(person_q.regard(w.persons['p_npc_007'],'p_npc_010',fx),3) if hasattr(person_q,'regard') else None)

import sys; sys.path.insert(0,'@WORK@/main')
import pickle
from engine.season.queries import world_q as q
from engine.season.state.gate import seat_faction
w=pickle.load(open('w_s0_t0.pkl','rb'))
for rid,rec in w.records.items():
    if rec.kind=='army':
        print(rid,q.hold_force(w,rid).subject if q.hold_force(w,rid) else None)
        for u in rec.subject_matter['units']: print('   ',u)
homes=q.home_of(w)
for p in w.persons.values():
    seats=[(t.object,seat_faction(w,t.object)) for t in p.tenures if t.kind=='hold' and t.live and t.object in w.offices and 'dispatch' in t.granted_acts]
    if seats: print(p.id,p.name if hasattr(p,'name') else '',seats,'origin',q.march_origin(w,p.id),'place',q.place_of(w,p.id), [r for r in q.ancestry(w,q.place_of(w,p.id))][:4])
for r in w.rungs.values():
    if r.kind=='settlement': 
        f=q.holder_faction_of(w,r.id)
        co=[p for p in w.persons.values() if p.is_cohort and any(t.kind=='contain' and t.live and t.object in q._subtree(w,r.id) for t in p.tenures)]
        print(r.id,r.name if hasattr(r,'name') else '',f,'crowd',sum(c.weight for c in co),'members',q.mustered(w,r.id,f) if f else None)

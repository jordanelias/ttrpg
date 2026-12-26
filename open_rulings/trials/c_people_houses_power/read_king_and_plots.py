"""Questions 3, 4 and 5. Who may judge the King; petitions naming the King; whether any plotter could strip or claim the post; empty posts. <world> [season, 2 if left out]"""
from common import *
from engine.season.state import gate as G
from engine.season.state.gate import *
s=int(sys.argv[1]); w=load(s,int(sys.argv[2]) if len(sys.argv)>2 else 2)
P={p.name:p.id for p in w.persons.values()}
H=lambda o: next((t.subject for t in w.tenures if t.kind=='hold' and t.live and t.object==o),None)
king=H('off_king')
print('seed',s,'WHO MAY JUDGE THE KING')
for o in w.offices.values():
    h=H(o.id)
    if h and 'determine' in o.remit_acts:
        try: ok=G.may_determine(w,h,o.id,king)
        except Exception as e: ok=repr(e)[:80]
        print('  ',o.id,nm(w,h),'scope',o.scope_rung,'->',ok)
print('  who may revoke the throne',[(o.id,nm(w,H(o.id))) for o in w.offices.values() if H(o.id) and G.may_revoke(w,H(o.id),o.id,w.offices['off_king'])])
print('petition subjects',Counter((w.class_of(str((r.subject_matter or {}).get('terms'))) ) for r in w.records.values() if r.kind=='petition'), 'naming the King', sum((r.subject_matter or {}).get('terms')==king for r in w.records.values() if r.kind=='petition'))
# plots: can anybody in the plot end it by the ruled ways?
from engine.season.data.rosters import SUCCESSIONS
props=w.propositions; c=Counter()
for pid,q in props.items():
    if str(q.predicate).startswith('plot:'):
        seat=str(q.predicate)[5:]; back=[t.subject for t in w.tenures if t.kind=='commit' and t.live and t.object==pid]
        if not back or seat not in w.offices: c['no live backer']+=1; continue
        strip=any(G.may_revoke(w,b,t.object,w.offices[seat]) for b in back for t in w.seat_holds(b) if t.object!=seat)
        claim=any(t.object in SUCCESSIONS.get(seat,()) for b in back for t in w.seat_holds(b))
        c[(len(back),'may strip' if strip else '-', 'has title to claim' if claim else '-')]+=1
print('plots (backers, can strip, can claim)',dict(c))
# seats
vac=[o.id for o in w.offices.values() if H(o.id) is None]; print('vacant',len(vac),'of',len(w.offices),vac)
print('seats per person',sorted(Counter(H(o) for o in w.offices if H(o)).values(),reverse=True)[:12],'named people with no seat',sum(1 for p in w.persons.values() if not p.is_cohort and not w.seat_holds(p.id)))

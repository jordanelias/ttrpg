"""Question 1. Who holds what after both dukes die. <season>"""
from common import *
w=load(0,int(sys.argv[1]),'dk')
print('season',w.tick,'estates',{k:v['objects'] for k,v in w.estates.items()})
hold={r:next((nm(w,t.subject) for t in w.tenures if t.kind=='hold' and t.live and t.object==r),None) for r in w.rungs if w.rungs[r].kind in('territory','settlement')}
print('territories with no holder',sorted(r for r,h in hold.items() if h is None and w.rungs[r].kind=='territory'))
nofac=Counter()
for r in hold:
    f=Q.holder_faction_of(w,r) if hasattr(Q,'holder_faction_of') else None
    nofac[(w.rungs[r].kind,str(f))]+=1
print(nofac)
for f in ('Varfell','Hafenmark'):
    print(f,'members',[nm(w,t.subject) for t in w.tenures if t.kind=='commit' and t.live and t.object==FQ.faction_prop_id(f)] if hasattr(FQ,'faction_prop_id') else '')
    print('  seats',[(o.id,next((nm(w,t.subject) for t in w.tenures if t.kind=='hold' and t.live and t.object==o.id),None)) for o in w.offices.values() if o.faction==f])
print('claims',[(nm(w,a.actor),subject_of(a),a.day,r or 'made') for a,m,r in attempts(w,w.tick) if a.verb=='succeed'])
print('marches',[(nm(w,a.actor),subject_of(a),a.day,'refused' if r else 'made') for a,m,r in attempts(w,w.tick) if a.verb in('march','seize','seize_place')][:20])

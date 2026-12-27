import collections, sys
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q
w=build_realm(seed=1)
K='p_npc_020'; k=w.persons[K]
# household / establishment
for seat in ['off_king','off_duke_valorsmark','off_archbishops_rep']:
    o=w.offices.get(seat)
    print(seat, 'rung', o.rung if o else None, 'body', o.body if o else None)
obl=[(t.subject if hasattr(t,'subject') else None) for t in []]
print('kin/ties', [(t.kind,t.object) for t in k.tenures if t.live])
res={t.object for t in k.tenures if t.live and t.kind=='reside'}
for pid,p in w.persons.items():
    rel=[(t.kind,t.object) for t in p.tenures if t.live]
    ob=[o for kk,o in rel if kk=='oblige' and o in ('off_king','off_duke_valorsmark')]
    live_at=[o for kk,o in rel if kk=='reside' and o in res]
    if pid!=K and (ob or live_at):
        print(' ',pid,p.name,'oblige',ob,'lives_with',bool(live_at),'holds',[o for kk,o in rel if kk=='hold' and o.startswith('off_')])
# remit holders under crown
for pid,p in w.persons.items():
    hs=[t for t in p.tenures if t.live and t.kind=='hold' and t.object.startswith('off_')]
    for t in hs:
        o=w.offices[t.object]
        if o.faction=='Valorsmark' or (o.body and 'Ministr' in o.body) or o.id in ('off_confessor',):
            print('seat',o.id,pid,p.name,sorted(t.granted_acts),o.rung, o.faction, o.body)
qs=world_q.questions_for(w,k,None)
print('questions at build',len(qs))

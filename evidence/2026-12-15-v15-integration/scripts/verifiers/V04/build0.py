import sys
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q
w=build_realm(0)
p=w.persons['p_npc_052']
print('052', getattr(p,'name',None), 'place', world_q.place_of(w,'p_npc_052'))
for o in ('off_skald_chief','off_senior_jarl_west'):
    off=w.offices.get(o)
    holders=[t.subject for t in w.tenures if t.kind=='hold' and t.live and t.object==o]
    print(o, 'rung', getattr(off,'rung',None), 'scope_rung', getattr(off,'scope_rung',None), 'holders', holders, 'holder places', [world_q.place_of(w,h) for h in holders],
          'scope_reaches 052:', world_q.scope_reaches(w, off, world_q.place_of(w,'p_npc_052')))
print('020', world_q.place_of(w,'p_npc_020'), getattr(w.persons['p_npc_020'],'name',None))
print([ (t.object) for t in w.tenures if t.subject=='p_npc_052' and t.live])
print('place parent chain', [ (k, getattr(v,'parent',None)) for k,v in list(w.places.items())[:0]])
try:
    print(world_q.rung_of(w,'b_s_003_inn'))
except Exception as e: print('err',e)
import re
for o in w.offices.values():
    if 'varfell' in str(o.id).lower() or 'duke' in str(o.id).lower(): print(o.id, o.rung)

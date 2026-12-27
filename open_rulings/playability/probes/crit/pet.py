import sys; sys.path.insert(0,'/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q as Q
w=build_realm(0)
for o in w.offices.values():
    h=[t for t in w.tenures if t.kind=='hold' and t.live and t.object==o.id]
    print(o.id,o.rung,o.scope_rung,o.faction,[ (t.subject,sorted(t.granted_acts)) for t in h])
hold={}
for t in w.tenures:
    if t.kind=='hold' and t.live and t.object in w.rungs: hold.setdefault(t.object,[]).append(t.subject)
print({k:v for k,v in hold.items() if w.rungs[k].kind in('territory','settlement')})
print([ (s,Q.ancestry(w,s)) for s in ('set_s_101','set_s_102','set_s_103','set_alt_1')])

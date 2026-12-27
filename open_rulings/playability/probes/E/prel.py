from engine.season.boot.realm import build_realm
w=build_realm(seed=1)
for K,seat in [('p_npc_021','off_confessor')]:
    k=w.persons[K]; res={t.object for t in k.tenures if t.live and t.kind=='reside'}
    print(K,k.name,'resides',res,'kin/ties',[(t.kind,t.object) for t in k.tenures if t.live and t.kind in('kin','tie','knot','hold')])
    for pid,p in w.persons.items():
        rel=[(t.kind,t.object) for t in p.tenures if t.live]
        ob=[o for kk,o in rel if kk=='oblige' and o==seat]
        lw=any(kk=='reside' and o in res for kk,o in rel)
        if pid!=K and (ob or lw): print(' ',pid,p.name,'oblige' if ob else '','with' if lw else '',[o for kk,o in rel if kk=='hold' and o.startswith('off_')])
    for o in w.offices.values():
        if o.faction=='Church of Solmund' or (o.body or '').startswith(('Cardinal','Holy')): print(' church seat',o.id,o.body)

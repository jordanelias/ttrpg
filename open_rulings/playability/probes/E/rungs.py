import collections
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q
w=build_realm(seed=1)
rk=collections.Counter(r.kind for r in w.rungs.values()); print('rungs',dict(rk))
held={}
for p in w.persons.values():
    for t in p.tenures:
        if t.live and t.kind=='hold' and t.object in w.offices: held.setdefault(t.object,[]).append(p.id)
tab=collections.defaultdict(lambda:[0,0])
for o in w.offices.values():
    r=w.rungs.get(o.rung); k=r.kind if r else str(o.rung)
    f=o.faction
    if not f and o.id in held:
        ff=[t.object for t in w.persons[held[o.id][0]].tenures if t.live and t.kind=='commit' and t.object.startswith('fac_')]
        f='('+(ff[0][4:] if ff else 'none')+')'
    tab[(k,str(f))][0]+=1; tab[(k,str(f))][1]+= o.id in held
tot=collections.defaultdict(lambda:[0,0])
for (k,f),(n,h) in sorted(tab.items()): print(k,f,n,h); tot[k][0]+=n; tot[k][1]+=h
print('total',dict(tot),len(w.offices))
# rungs with a seat / holding per kind
seatr=collections.Counter(); 
for o in w.offices.values(): 
    if o.rung in w.rungs: seatr[o.rung]+=1
hr=collections.Counter(); 
for p in w.persons.values():
    for t in p.tenures:
        if t.live and t.kind=='hold' and t.object in w.rungs: hr[t.object]+=1
for kind in rk:
    ids=[i for i,r in w.rungs.items() if r.kind==kind]
    print(kind,'n',len(ids),'with seat',sum(1 for i in ids if seatr[i]),'governed(hold)',sum(1 for i in ids if hr[i]))
# oblige establishments
est=collections.Counter()
for p in w.persons.values():
    for t in p.tenures:
        if t.live and t.kind=='oblige' and t.object in w.offices: est[t.object]+=1
print('seats with anyone sworn',len(est),'sworn edges',sum(est.values()),est.most_common(8))
posts=collections.Counter()
for p in w.persons.values():
    for t in p.tenures:
        if t.live and t.kind=='hold' and getattr(t,'post',None): posts[t.post]+=1
print('persons',len(w.persons),'holding a seat',len({x for v in held.values() for x in v}),'ladder posts held',dict(posts))
ids=sorted(o for o in w.offices if not o.startswith('off_lord_terr'))
print(len(ids), [o for o in ids if 'mayor' in o or 'count' in o or 'head' in o][:10])

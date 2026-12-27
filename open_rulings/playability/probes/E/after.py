import collections
from engine.season.boot.realm import build_realm
from engine.season.harness import populated
w=build_realm(seed=1)
r=populated.run(seasons=1,seed=1,w=w)
held=collections.Counter()
for p in w.persons.values():
    for t in p.tenures:
        if t.live and t.kind=='hold' and t.object in w.offices: held[t.object]+=1
tot=collections.defaultdict(lambda:[0,0])
for o in w.offices.values():
    k=w.rungs[o.rung].kind if o.rung in w.rungs else str(o.rung); tot[k][0]+=1; tot[k][1]+=o.id in held
print('after 1 season',dict(tot),len(w.offices))
ob=sum(1 for p in w.persons.values() for t in p.tenures if t.live and t.kind=='oblige' and t.object in w.offices)
print('sworn edges',ob, 'emitted office.established', sum(1 for e in w.log if getattr(e,'kind','')=='office.established'))
for k in ['petition.filed','petition.carried','petition.ignored','matter.docketed','matter.determined','order.given','dispensation.issued','dispensation.ignored','compliance.given','compliance.withheld','dispatch.refused','case.opened','date.scheduled']:
    print(k, sum(1 for e in w.log if getattr(e,'kind','')==k))

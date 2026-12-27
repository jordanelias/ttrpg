from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q
from engine.season.loop.driver import SeasonDriver
from engine.season.harness import populated as POP
w=build_realm(0); d=SeasonDriver(w); ch=POP.P.chooser(w,verbs=POP.resolvable_verbs())
for i in range(3):
    d.season(ch,question=None,contest_max_depth=w.fixtures.get("contest_max_depth"))
    c=Counter()
    for r in w.rungs.values():
        if r.kind!="settlement": continue
        want=dict(world_q.demanded(w,r.id)); got=dict(world_q.delivered(w,r.id))
        if not want: c['nobody']+=1; continue
        c[tuple(sorted(k for k in want if want[k]>got.get(k,0))) or ('fed',)]+=1
    print("season",i+1,dict(c),flush=True)
    ev=Counter(e.kind for e in w.log if e.kind in ('transfer.made','exchange.made','rung.founded','site.built','requisition.taken','goods.made'))
    print(" made",dict(ev),flush=True)

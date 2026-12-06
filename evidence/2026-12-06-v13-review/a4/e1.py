import sys
sys.path.insert(0,'/home/user/ttrpg')
from collections import Counter
from engine.season.data.fixtures import DEFAULT_FIXTURES as F
from engine.season.state.world import World
from engine.season.state.carriers import Rung, Site, Tenure
from engine.season.boot.realm import place_person
from engine.season.loop.driver import SeasonDriver
from engine.season.harness import probes as P
from engine.season.queries import world_q

def mk(stock, fx=F, sites=(), weight=2, seed=0):
    w=World(seed,fx)
    scale=w.fixtures.get("condition_scale")
    for rid,k,st in (("r","realm",None),("t","territory",None),("s","settlement",dict(stock)),("h","hearth",None)):
        w.rungs[rid]=Rung(rid,k,stores=st)
    for i,(a,b) in enumerate((("t","r"),("s","t"),("h","s"))):
        w.add_tenure(Tenure(f"c{i}",a,b,"contain",0))
    for i,kind in enumerate(sites):
        w.sites[f"x{i}"]=Site(f"x{i}","s",kind,condition=scale)
    place_person(w,"pop","the people","h",weight=weight)
    return w

def run(w,n):
    d=SeasonDriver(w); out=[]
    for i in range(n):
        d.season(P.NOCHOOSE,question=None,contest_max_depth=w.fixtures.get("contest_max_depth"))
        pop=w.persons.get("pop")
        out.append((w.tick-1, world_q.SEASONS_OF_YEAR[(w.tick-1)%4], dict(w.rungs["s"].stores or {}), pop.body if pop else 'DEAD', pop.weight if pop else None))
    return out,w
if __name__=="__main__":
    print("E1 hungry: stock grain30 salt15, no producer, cohort weight2, 7 seasons")
    o,w=run(mk({'grain':30,'salt':15}),7)
    for r in o: print(r)
    print("kinds:",dict(Counter(e.kind for e in w.log)))
    print("CONTROL stock plentiful")
    o,w=run(mk({'grain':3000,'salt':1500}),7)
    for r in o[:3]+o[-1:]: print(r)
    print("CONTROL body_step=0")
    o,w=run(mk({'grain':30,'salt':15}, F.sweep('body_step',0)),7)
    for r in o[-3:]: print(r)

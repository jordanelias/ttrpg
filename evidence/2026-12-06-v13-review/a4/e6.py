import sys
sys.path.insert(0,'/home/user/ttrpg')
from collections import Counter
from engine.season.harness import scarce, probes as P
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.queries import world_q
for label,stock in (('HUNGRY',None),('CONTROL fed',{'grain':5000,'salt':2500})):
    w=scarce.build(0)
    if stock: w.rungs[scarce.HUNGRY].stores=dict(stock)
    d=SeasonDriver(w); ch=P.chooser(w,verbs=resolvable_verbs())
    verbs=Counter(); attempts=Counter(); home=[]
    for i in range(8):
        n=len(d.resolved)
        d.season(ch,question=None,contest_max_depth=w.fixtures.get("contest_max_depth"))
        for a in d.resolved[n:]:
            if a.actor==scarce.POPULACE: verbs[a.verb]+=1
        p=w.persons.get(scarce.POPULACE)
        home.append((p.body if p else 'DEAD', world_q.residence_of(w).get(scarce.POPULACE) if p else None))
    evk=Counter(e.kind for e in w.log)
    print(label,'populace acts',dict(verbs),'| body/residence trail',home)
    print('   events:',{k:v for k,v in evk.items() if any(s in k for s in ('migrat','travel','move','died','transfer','body','stores'))})

import sys
sys.path.insert(0,'/home/user/ttrpg')
from collections import Counter
from engine.season.harness import scarce, probes as P
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
for label,cond in (('WORN harbour 300',300),('CONTROL harbour 1000',1000)):
    w=scarce.build(0); w.sites['s_granary_harbour'].condition=cond
    w.rungs[scarce.HUNGRY].stores={'grain':5000,'salt':2500}
    d=SeasonDriver(w); ch=P.chooser(w,verbs=resolvable_verbs())
    v=Counter(); trail=[]
    for i in range(8):
        n=len(d.resolved)
        d.season(ch,question=None,contest_max_depth=w.fixtures.get("contest_max_depth"))
        for a in d.resolved[n:]:
            if a.verb in('work','restore','build','found','sabotage'): v[(a.actor,a.verb)]+=1
        trail.append(w.sites['s_granary_harbour'].condition)
    print(label,'upkeep acts resolved:',dict(v),'| harbour condition per season',trail)
    print('  refusals:',{k:c for k,c in Counter(e.kind for e in w.log).items() if k.startswith(('work','restore','build'))})

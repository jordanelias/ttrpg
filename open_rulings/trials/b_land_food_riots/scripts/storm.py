import sys; sys.path.insert(0,os.environ['TREE'])
from engine.season.boot.realm import build_realm
from engine.season.loop import matter as M
from engine.season.queries import world_q as Q
from collections import Counter
# frequency: what cards fall over 48 seasons, nobody acting, from the saved runs' logs is not kept; read the card kinds by re-drawing on a fast world
import json
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.boot.chooser import chooser
for seed in (0,1,2):
    w=build_realm(seed); d=SeasonDriver(w); inner=chooser(w,verbs=resolvable_verbs())
    SeasonDriver._questions_at_barrier=lambda self:{p.id:[] for p in self.w.persons.values()}
    ch=lambda p,v,s,b:[]
    ch.answer=inner.answer
    drops=[]; cards=Counter()
    n0=0
    for n in range(24):
        before={s.id:s.condition for s in w.sites.values() if s.kind=='harbour'}
        d.season(ch,question=None,contest_max_depth=w.fixtures.get('contest_max_depth'))
        for e in w.log[n0:]:
            if e.kind.startswith('card'):
                for o in e.observed: cards[o.predicate]+=1
        n0=len(w.log)
        for s,c in before.items():
            if s in w.sites and c-w.sites[s].condition>10: drops.append((n+1,s,c,w.sites[s].condition))
    print(seed,'cards in 24 seasons',dict(cards)); print('   storm drops',drops)

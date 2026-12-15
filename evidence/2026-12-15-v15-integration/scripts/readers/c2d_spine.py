import sys, os
from collections import Counter
sys.path.insert(0, "/home/user/ttrpg")
from engine.season.harness import governance_spine as G
from engine.season.harness import probes as P
from engine.season.loop.driver import SeasonDriver
from engine.season.harness.populated import resolvable_verbs

def run(seed, seasons, ill, age):
    w = G.build(seed)
    w.fixtures = w.fixtures.sweep("illness_rate", ill).sweep("age_step", age)
    d = SeasonDriver(w)
    ch = P.chooser(w, verbs=resolvable_verbs())
    for _ in range(seasons):
        d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    kinds = Counter(e.kind for e in w.log)
    acts = Counter(a.verb for a in w.acts)
    return w, kinds, acts, d

for seed in (0,1,2):
  for ill in (0.15,):
    w, kinds, acts, d = run(seed, 4, ill, 0.0)
    print(f"seed {seed} ill {ill}: persons {len([p for p in w.persons.values() if not p.is_cohort])} died {kinds['person.died']} tenure.closed {kinds['tenure.closed']} tenure.opened {kinds['tenure.opened']} succession.claimed {kinds['succession.claimed']} succession.contested {kinds['succession.contested']}")
    if acts is not None:
        print("   acts:", {k:v for k,v in acts.items() if k in ('succeed','confer','establish','revoke','issue')})

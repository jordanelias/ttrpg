import sys, collections
sys.path.insert(0, "/home/user/ttrpg")
from engine.season.harness import probes as P
from engine.season.harness.populated import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
w = build_realm(0); d = SeasonDriver(w); ch = P.chooser(w, verbs=resolvable_verbs())
d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
below = [p for p in w.persons.values() if p.body < p.body_ceiling]
for p in below:
    ev = [(e.kind, getattr(e,'subject',None)) for e in w.log if getattr(e,'subject',None)==p.id or p.id in (getattr(e,'actor',None),)]
    print(p.id, "name", p.name, "body", p.body, "ceiling", p.body_ceiling, "weight", p.weight, "cohort", p.is_cohort, "events", ev[:12], flush=True)
print("persons with weight>1:", sum(1 for p in w.persons.values() if p.weight>1), "named weight1:", sum(1 for p in w.persons.values() if p.weight==1))

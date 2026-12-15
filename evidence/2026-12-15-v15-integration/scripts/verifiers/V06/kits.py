import sys, collections
sys.path.insert(0, "/home/user/ttrpg")
from engine.season.harness.populated import build_realm
from engine.season.queries import world_q
w = build_realm(0)
c = collections.Counter(world_q.kit_of(w, pid) for pid,p in w.persons.items() if not p.is_cohort)
print(sum(c.values()), dict(c))

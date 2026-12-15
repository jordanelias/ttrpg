import sys
sys.path.insert(0, "/home/user/ttrpg")
from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.decision import options as O
axis = "deontological_instrumental"
for seed in (0,1,2):
    w = build_realm(seed)
    cast = [p for p in w.persons.values() if not p.is_cohort]
    c = Counter(); allp = Counter()
    for p in cast:
        tol = O.refusal_tolerance(p, axis)
        for v in ("forge","lie","evade / defy","construe","conceal","sabotage"):
            if O.scruple(v, axis, tol) > 0: c[v]+=1
    print(seed, len(cast), dict(c))

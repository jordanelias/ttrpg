import sys
sys.path.insert(0, "/home/user/ttrpg")
from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season import decision
from engine.season.data.matrix import Step
from engine.season.decision import options as O
from engine.season.queries.world_q import questions_for
from engine.season.loop.driver import resolvable_verbs
axis = "deontological_instrumental"
seed = int(sys.argv[1]); w = build_realm(seed); w.step = Step.DELIBERATE; res = resolvable_verbs()
cast = [p for p in w.persons.values() if not p.is_cohort]
refused_persons = set(); by_verb = Counter(); formed_ref = Counter()
for p in cast:
    qs = questions_for(w, p)
    if not qs: continue
    tol = O.refusal_tolerance(p, axis)
    seen = set()
    for q in qs:   # every question, not only the first
        vw = decision.assemble(p, q, w.fixtures.get("view_k"))
        for c in decision.opening_set(p, vw, q, w.fixtures):
            if c.verb in res and O.scruple(c.verb, axis, tol) > 0:
                seen.add(c.verb)
    for v in seen: by_verb[v] += 1
    if seen: refused_persons.add(p.id)
print("seed", seed, "cast", len(cast), "persons with any formed refusable candidate refused:", len(refused_persons), dict(by_verb))

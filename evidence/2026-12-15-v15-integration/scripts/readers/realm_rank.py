import sys
sys.path.insert(0, "/home/user/ttrpg")
from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season import decision
from engine.season.data.matrix import Step
from engine.season.data.rosters import PURSUIT_AXES
from engine.season.data.verbs import align, celled_verbs
from engine.season.queries.world_q import questions_for
from engine.season.loop.driver import resolvable_verbs
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
w = build_realm(seed); w.step = Step.DELIBERATE
celled = celled_verbs(); res = resolvable_verbs()
tot = Counter(); persons = 0; persons_any_zero = 0; persons_with_cands = 0
by_verb_zero = Counter(); by_verb_all = Counter(); unc_verbs = Counter()
for p in w.persons.values():
    qs = questions_for(w, p)
    if not qs: continue
    q = qs[0]
    vw = decision.assemble(p, q, w.fixtures.get("view_k"))
    cd = [c for c in decision.opening_set(p, vw, q, w.fixtures) if c.verb in res]
    if not cd: continue
    persons += 1
    axis_w = decision.project(p, w.fixtures.get("scar_weight_shift"), hold=w.fixtures.get("scar_hold"), mass=w.fixtures.get("scar_primary_mass"))
    anyzero = False
    for c in cd:
        nz = any(axis_w[a] * align(c.verb, a) for a in PURSUIT_AXES)
        tot["cands"] += 1
        by_verb_all[c.verb] += 1
        if nz: tot["nonzero"] += 1
        else:
            tot["zero"] += 1; by_verb_zero[c.verb] += 1; anyzero = True
            if c.verb not in celled: tot["zero_uncelled"] += 1
            else: tot["zero_celled"] += 1
    persons_any_zero += anyzero
print("seed", seed, "persons with a question and candidates:", persons, "of", len(w.persons))
print("candidates", dict(tot))
print("persons with at least one zero-pursuit candidate:", persons_any_zero)
print("zero by verb (top):", by_verb_zero.most_common(12))
print("all by verb (top):", by_verb_all.most_common(12))

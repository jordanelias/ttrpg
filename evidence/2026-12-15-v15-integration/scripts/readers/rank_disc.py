# Replicates corpus_run.main()'s RANKING DISCRIMINATION loop (lines ~1150-1177), nothing else (no run_case).
import sys, time
sys.path.insert(0, "/home/user/ttrpg")
from engine.season.harness import corpus_run as C
from engine.season.harness import run_cases as R
from engine.season import decision
from engine.season.data.matrix import Step
from engine.season.data.rosters import PURSUIT_AXES, RUNG_KINDS
from engine.season.data.verbs import align, celled_verbs
from engine.season.queries.world_q import questions_for
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
t0 = time.time()
sep = []; excluded = set(); celled = celled_verbs()
rows = []
for c in R.load_cases("NPC") + R.load_cases("ARC"):
    if str(c.get("scale")) not in set(RUNG_KINDS):
        continue
    w2 = C.build_at(c, seed); w2.step = Step.DELIBERATE
    pr = w2.persons["p_a"]
    qs = questions_for(w2, pr)
    vw = decision.assemble(pr, qs[0] if qs else None, w2.fixtures.get("view_k"))
    cd = decision.opening_set(pr, vw, qs[0], w2.fixtures) if qs else []
    axis_w = decision.project(pr, w2.fixtures.get("scar_weight_shift"), hold=w2.fixtures.get("scar_hold"), mass=w2.fixtures.get("scar_primary_mass"))
    cc = [x for x in cd if x.verb in celled]
    zero = [x.verb for x in cc if not any(axis_w[a] * align(x.verb, a) for a in PURSUIT_AXES)]
    nz = len(cc) - len(zero)
    sep.append((nz, len(cc), len(cd)))
    rows.append((c.get("id"), nz, len(cc), len(cd), zero, bool(pr.pursuits), len(pr.conviction or {})))
    excluded.update(x.verb for x in cd if x.verb not in celled)
print("cases scored", len(sep), "elapsed", round(time.time()-t0))
print(f"RANKING DISCRIMINATION {min(s[0] for s in sep)}..{max(s[0] for s in sep)} of {min(s[1] for s in sep)}..{max(s[1] for s in sep)} ({min(s[2] for s in sep)}..{max(s[2] for s in sep)} cands)")
print("RANKING EXCLUDES", sorted(excluded))
full = sum(1 for s in sep if s[0] == s[1])
print("cases with nz == len(celled cands):", full, "of", len(sep))
from collections import Counter
zc = Counter(v for r in rows for v in r[4])
print("celled verbs scoring zero (count over cases):", dict(zc))
print("cases where p_a has no pursuits:", sum(1 for r in rows if not r[5]))
print("cases where p_a has no conviction:", sum(1 for r in rows if r[6] == 0))
for r in rows[:6]: print(r)
print("---- cases with a zero-scoring celled candidate")
for r in rows:
    if r[4]:
        print(r[0], r[1], r[2], r[4])
from engine.season.data.verbs import align
for v in ["surveil","create_record","release","conceal","interview","train","sabotage","tend"]:
    print(v, {a: align(v,a) for a in PURSUIT_AXES if align(v,a)})

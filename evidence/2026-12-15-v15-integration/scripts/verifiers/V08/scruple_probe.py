import sys, math
sys.path.insert(0, "/home/user/ttrpg")
from engine.season.boot.realm import build_realm
from engine.season.decision import options as O
from engine.season.data.rosters import refusable, PURSUIT_AXES
from engine.season.data.verbs import align
axis = "deontological_instrumental"
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
w = build_realm(seed)
cast = [p for p in w.persons.values() if not p.is_cohort]
allp = list(w.persons.values())
print("persons", len(allp), "cast(non-cohort)", len(cast))
print("refusable", refusable(axis), "cells", {v: align(v, axis) for v in refusable(axis)})
tol = {p.id: O.refusal_tolerance(p, axis) for p in cast}
import statistics
print("tolerance min/med/max", min(tol.values()), statistics.median(tol.values()), max(tol.values()))
print("tolerance==0 (zero vector or zero share):", sum(1 for t in tol.values() if t == 0))
for v in sorted(refusable(axis)):
    n = sum(1 for p in cast if O.scruple(v, axis, tol[p.id]) > 0)
    ms = [O.scruple(v, axis, tol[p.id]) for p in cast if O.scruple(v, axis, tol[p.id]) > 0]
    print(f"  {v:14} refused (margin>0) by {n} of {len(cast)}; margin min/max {min(ms) if ms else None} {max(ms) if ms else None}")
anyp = sum(1 for p in cast if any(O.scruple(v, axis, tol[p.id]) > 0 for v in refusable(axis)))
print("persons with any refusal:", anyp, "of", len(cast))
# probability of strike at T=0.2 per person for the first strike verb: 1-exp(-m/T)
for T in (0.1, 0.2, 0.4):
    ps = [1 - math.exp(-O.scruple(v, axis, tol[p.id]) / T) for p in cast for v in refusable(axis) if O.scruple(v, axis, tol[p.id]) > 0]
    print(f"T={T}: strike prob over (person,verb) refusals: n={len(ps)} min={min(ps):.3f} med={statistics.median(ps):.3f} max={max(ps):.3f}")
# the cohorts: do they carry vectors?
print("cohort pursuits nonempty:", sum(1 for p in allp if p.is_cohort and p.pursuits), "of", sum(1 for p in allp if p.is_cohort))

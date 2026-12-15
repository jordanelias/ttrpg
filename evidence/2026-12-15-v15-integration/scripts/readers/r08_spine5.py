from engine.season.state.carriers import subject_of
import sys
from engine.season.harness import governance_spine as G
from engine.season.data import rosters as R
R.OCCASION_ANSWERS["writ"]["answered_by"] = ("comply",)
for seed in (5, 0):
    r = G.play(seed, 2, "order", out=lambda s: None)
    w = r["world"]
    print("seed", seed)
    for a in w.acts:
        if a.verb in ("comply", "evade / defy"):
            ev = [e.kind for e in w.log if a.id in e.causes and e.kind.startswith(("compliance","comply","evade"))]
            print("  ", a.id, a.actor, a.verb, subject_of(a), ev, getattr(a, "tick", None))

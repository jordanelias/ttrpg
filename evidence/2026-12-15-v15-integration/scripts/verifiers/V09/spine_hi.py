"""B43.11 falsifier (i): spine 'order' worlds, seeds 0..N-1, 2 seasons; per man, which compliance.* answers he gave to writs. 
arm 'shipped' = rosters writ row [comply, evade / defy]; arm 'b4311' = [comply] only (the plan's edit, applied in-memory)."""
import os, sys
from collections import defaultdict
from engine.season.harness import governance_spine as G
from engine.season.data import rosters as R
arm = sys.argv[1]; n = int(sys.argv[2]); seasons = int(sys.argv[3]) if len(sys.argv) > 3 else 2
if arm == "b4311":
    R.OCCASION_ANSWERS["writ"]["answered_by"] = ("comply",)
elif arm != "shipped":
    raise SystemExit("arm")
both_worlds = 0; any_worlds = 0; tot = defaultdict(int)
for seed in range(8, n):
    r = G.play(seed, seasons, "order", out=lambda s: None)
    w = r["world"]
    byid = {a.id: a for a in w.acts}
    men = defaultdict(set); per_writ = defaultdict(lambda: defaultdict(set))
    for e in w.log:
        if e.kind in ("compliance.given", "compliance.withheld"):
            who = [byid[c] for c in e.causes if c in byid]
            for a in who:
                men[a.actor].add(e.kind)
                per_writ[a.actor][getattr(a, "subject", None)].add(e.kind)
    anyans = len(men)
    both = [m for m, ks in men.items() if len(ks) == 2]
    bothwrit = [m for m in per_writ for s, ks in per_writ[m].items() if len(ks) == 2]
    for k in ("compliance.given", "compliance.withheld"):
        tot[k] += sum(1 for m in men.values() if k in m)
    print(f"seed {seed}: men answering {anyans}; given-only {sum(1 for m in men.values() if m=={'compliance.given'})}; withheld-only {sum(1 for m in men.values() if m=={'compliance.withheld'})}; BOTH (any writ) {len(both)}; BOTH on one writ {len(bothwrit)}")
    both_worlds += bool(both); any_worlds += bool(anyans)
print(f"ARM {arm}: worlds {n}; worlds with any answer {any_worlds}; worlds with a man giving both {both_worlds}; men given {tot['compliance.given']} withheld {tot['compliance.withheld']}")

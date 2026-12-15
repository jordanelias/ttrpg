import sys
sys.path.insert(0, "/home/user/ttrpg")
from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q
from engine.season.harness import decision_spread as DS
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
w = build_realm(seed)
cast = [p for p in w.persons.values() if not p.is_cohort]
print("cast", len(cast))
amb = {p.id: world_q.ambitions(w, p) for p in cast}
print("cast with >=1 ambition:", sum(1 for v in amb.values() if v), "of", len(cast), "; ambitions per person dist", sorted(Counter(len(v) for v in amb.values()).items()))
cls = Counter()
for pid, v in amb.items():
    for a in v:
        try: cls[DS.goal_class(w, a)] += 1
        except Exception as e: cls["err:"+type(e).__name__] += 1
print("ambition classes", dict(cls))
print("distinct ambition sets among cast:", len({tuple(sorted(v)) for v in amb.values()}))
print("cast with conviction map non-empty:", sum(1 for p in cast if p.conviction), "; distinct conviction maps", len({tuple(sorted((p.conviction or {}).items())) for p in cast}))
conv_vals = Counter(v for p in cast for v in (p.conviction or {}).values())
print("conviction intensity values", sorted(conv_vals.items()))
print("cast pursuits: distinct vectors", len({tuple(sorted(p.pursuits.items())) for p in cast}), "; pursuits per person", sorted(Counter(len(p.pursuits) for p in cast).items()))
print("cast with manner_offset:", sum(1 for p in cast if p.manner_offset), "of", len(cast))
print("cast with traits:", sum(1 for p in cast if p.traits))
print("cast with scar at build:", sum(1 for p in cast if p.scar))
print("cast stance rows at build (any):", sum(1 for p in cast if p.stance))
# conviction roster
from engine.season.data.affiliations import AFFILIATIONS
print("affiliation roster", sorted(AFFILIATIONS))
print("cast whose top conviction differs:", Counter(max((p.conviction or {"-":0}).items(), key=lambda kv: kv[1])[0] for p in cast))

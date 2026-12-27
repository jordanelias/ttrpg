import sys; sys.path.insert(0, "/home/user/ttrpg")
from engine.season.boot.realm import build_realm
from collections import Counter
w = build_realm(0)
ind = [p for p in w.persons.values() if p.weight == 1]
tot = Counter()
for p in ind:
    tot["pursuits"] += len(p.pursuits); tot["pursuits>=0.1"] += sum(float(v) >= 0.1 for v in p.pursuits.values())
    tot["attributes"] += len(p.attributes); tot["skills"] += len(p.capability); tot["affiliations"] += len(p.conviction)
    tot["stance rows"] += len(p.stance); tot["traits"] += len(p.traits); tot["manner"] += len(p.manner_offset)
    tot["ts"] += p.thread_sensitivity is not None; tot["heritage"] += p.heritage is not None
    tot["ledger claims"] += len(p.ledger); tot["tenures"] += len(p.tenures)
n = len(ind)
print("individuals", n, "total persons", len(w.persons))
for k, v in tot.items(): print(f"{k:16s} mean {v/n:.1f}")
# distinct top-2 pursuit profiles
prof = Counter(tuple(k for k, _ in sorted(p.pursuits.items(), key=lambda kv: -float(kv[1]))[:2]) for p in ind if p.pursuits)
print("distinct top-2 pursuit pairs", len(prof), "of", sum(prof.values()))
prim = Counter(max(p.pursuits, key=lambda k: float(p.pursuits[k])) for p in ind if p.pursuits)
print("primary pursuit counts", prim.most_common())
print("skills held", Counter(k for p in ind for k in p.capability).most_common())
from engine.season.decision import choose as CH

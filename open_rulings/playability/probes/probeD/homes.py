import sys; sys.path.insert(0, "/home/user/ttrpg")
from collections import Counter
from engine.season.boot.realm import build_realm
w = build_realm(0)
h = {r.id for r in w.rungs.values() if r.kind == "hearth"}
res = Counter(t.object for t in w.tenures if t.live and t.kind == "reside" and t.object in h)
print("hearths", len(h), "with a resident", len(res), "residents/occupied", sorted(Counter(res.values()).items()))
dw = [s for s in w.sites.values() if s.kind == "dwelling" and s.rung in h]
print("dwelling sites on hearths", len(dw), "total sites", len(w.sites))

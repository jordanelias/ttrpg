import os, sys
os.environ.setdefault("PYTHONHASHSEED","0")
from engine.season.harness import governance_spine as G
r = G.play(0, 2, "order", out=lambda s: None)
w = r["world"]
print([a for a in dir(w) if "act" in a.lower()][:20])
ks = [e for e in w.log if e.kind.startswith("compliance")]
print(len(ks), ks[:2])
e = ks[0] if ks else None
if e: print(e.__dict__ if hasattr(e,'__dict__') else e)

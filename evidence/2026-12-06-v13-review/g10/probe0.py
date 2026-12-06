import sys, time
sys.path.insert(0, "/home/user/ttrpg")
from collections import Counter
t=time.time()
from engine.season.boot.realm import build_realm
w = build_realm(0)
print("build", round(time.time()-t,1))
keys = Counter(); kinds=Counter()
for r in w.rungs.values():
    for k,v in (r.stores or {}).items(): keys[(r.kind,k)] += v
print("stores", dict(keys))
print("persons", len(w.persons), "offices", len(w.offices), "factions", len(getattr(w,'factions',{}) or {}))
p = next(iter(w.persons.values()))
print("person attrs", [a for a in dir(p) if not a.startswith('_')][:80])
o = next(iter(w.offices.values()))
print("office attrs", [a for a in dir(o) if not a.startswith('_')])
print("world attrs", [a for a in dir(w) if not a.startswith('__')][:200])
t=time.time(); h=w.content_hash(); print("hash", h[:16], round(time.time()-t,2))

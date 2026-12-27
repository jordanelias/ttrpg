import sys; sys.path.insert(0,'/home/user/ttrpg')
from collections import Counter,defaultdict
from engine.season.boot.realm import build_realm
w=build_realm(0)
print([a for a in dir(w) if not a.startswith('_')][:80])
print(type(next(iter(w.persons.values()))).__dataclass_fields__.keys())
r=next(iter(w.rungs.values())); print(r)
t=next(iter(w.tenures.values())) if hasattr(w.tenures,'values') else w.tenures[0]; print(t)
s=next(iter(w.sites.values())); print(s)

import sys, time, json, collections
sys.path.insert(0,'/home/user/ttrpg')
seed=int(sys.argv[1]); seasons=int(sys.argv[2]); cap=None if sys.argv[3]=="None" else int(sys.argv[3])
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.harness import probes as P
t=time.time()
w=build_realm(seed,cap)
print("built",time.time()-t, "persons",len(w.persons)); sys.stdout.flush()
# census of kits / attributes
attrs=collections.Counter(); 
for p in w.persons.values():
    attrs[tuple(sorted((p.attributes or {}).items()))]+=1
print("distinct attribute sheets", len(attrs), "persons with any attrs", sum(1 for p in w.persons.values() if p.attributes))
print("body values", collections.Counter(p.body for p in w.persons.values()).most_common(5))
d=SeasonDriver(w); ch=P.chooser(w, verbs=resolvable_verbs())
verbs=collections.Counter(); 
for s in range(seasons):
    d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    print("season",s,"done",time.time()-t); sys.stdout.flush()
for a in d.resolved: verbs[a.verb]+=1
print("resolved acts",len(d.resolved))
mil=[v for v in verbs if any(k in v for k in ("fight","accept","challenge","capture","march","muster","recruit","marshal","form_unit","assign","tend","train","forgive","duel","raid","siege","kill"))]
print({v:verbs[v] for v in mil})
print("top verbs",verbs.most_common(12))
print("persons now",len(w.persons))
# events
ev=getattr(w,'events',None) or getattr(d,'events',None)
print("event store type",type(ev), None if ev is None else len(ev))

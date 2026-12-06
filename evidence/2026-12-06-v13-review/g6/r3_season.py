# R3: season scale. build_realm(seed); who is thread-sensitive; knot tenures at build; one season with the real chooser;
# thread-related acts/events; which systems.* oracle modules get imported/called.
import sys, time, collections, json
sys.path.insert(0,'/home/user/ttrpg')
seed=int(sys.argv[1]); seasons=int(sys.argv[2])
t0=time.time()
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.harness import probes as P
w=build_realm(seed)
print("built %.1fs persons %d"%(time.time()-t0,len(w.persons)))
ts=[(pid,p.thread_sensitivity) for pid,p in w.persons.items() if p.thread_sensitivity is not None]
print("persons with any ts:",len(ts)," ts>=30:",sorted([x for x in ts if x[1]>=30],key=lambda x:-x[1]))
print("ts distribution:",collections.Counter(v for _,v in ts))
for pid,v in ts:
    if v>=30:
        p=w.persons[pid]
        print("  ",pid,"ts",v,"attrs",dict(p.attributes or {}),"cap",dict(p.capability or {}) if isinstance(p.capability,dict) else p.capability, "tenures",len(p.tenures))
kinds=collections.Counter(t.kind for t in w.tenures.values()) if isinstance(w.tenures,dict) else collections.Counter(t.kind for t in w.tenures)
print("tenure kinds at build:",dict(kinds))
print("resolvable has thread_read:", "thread_read" in resolvable_verbs(), " tie / knot:", "tie / knot" in resolvable_verbs())
called=collections.Counter()
def prof(frame,event,arg):
    if event=="call":
        f=frame.f_code.co_filename
        if "/systems/" in f: called["systems:"+f.split("/systems/")[1]+":"+frame.f_code.co_name]+=1
        if f.endswith("modules/fieldwork/find.py"): called["find:"+frame.f_code.co_name]+=1
d=SeasonDriver(w); ch=P.chooser(w, verbs=resolvable_verbs())
log0=len(w.log)
sys.setprofile(prof)
for s in range(seasons):
    d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
sys.setprofile(None)
print("seasons done %.1fs"%(time.time()-t0))
vc=collections.Counter(a.verb for a in d.resolved)
print("resolved acts",len(d.resolved)," thread_read:",vc.get("thread_read",0)," tie / knot:",vc.get("tie / knot",0))
for a in d.resolved:
    if a.verb in ("thread_read","tie / knot"):
        print("  act",a.verb,a.actor,a.payload)
ek=collections.Counter(e.kind for e in w.log[log0:])
print("events this run:",len(w.log)-log0)
print("thread/knot/finding/bond kinds:",{k:n for k,n in ek.items() if any(x in k for x in ("thread","knot","bond","finding","inquiry","coherence","working"))})
print("calls into systems/ or find:",dict(called) if called else "NONE")
print("sys.modules systems.*:",sorted(m for m in sys.modules if m.startswith("systems.")))
# thread-sensitive persons: what did they do?
sens={pid for pid,v in ts if v>=30}
print("acts by sensitive persons:",collections.Counter((a.actor,a.verb) for a in d.resolved if a.actor in sens).most_common(20))
print("hash",w.content_hash())

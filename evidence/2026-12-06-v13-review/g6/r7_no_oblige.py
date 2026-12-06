# R7: counterfactual for TW-D link 3 — is thread_read crowded out by the `oblige` flood (H-493)?
# Arm: build_realm(seed), chooser over resolvable_verbs() minus {'oblige'}, ONE season. Count thread_read attempts by the 4 sensitive persons.
import sys, time, collections
sys.path.insert(0,'/home/user/ttrpg')
seed=int(sys.argv[1])
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.harness import probes as P
t=time.time(); w=build_realm(seed)
verbs=tuple(v for v in resolvable_verbs() if v!="oblige")
d=SeasonDriver(w); ch=P.chooser(w, verbs=verbs)
d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
sens={pid for pid,p in w.persons.items() if (p.thread_sensitivity or 0)>=30}
vc=collections.Counter(a.verb for a in d.resolved)
print("seed",seed,"wall %.0fs"%(time.time()-t),"resolved",len(d.resolved),"oblige",vc.get("oblige",0),"thread_read",vc.get("thread_read",0))
print("acts by sensitive:",collections.Counter((a.actor,a.verb) for a in d.resolved if a.actor in sens).most_common())

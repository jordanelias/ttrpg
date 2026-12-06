"""O7 probe: does the shipped realm reach famine once the seeded treasuries (granary_seasons 4) run dry? build_realm(0), real chooser
(boot.chooser, resolvable_verbs), N seasons, one line per season, flushed. Reads: treasury stocks, eaters short (World._subsistence_shortfall),
cohorts alive, deaths by cause kind, transfer/exchange/requisition/migrate counts. Seed from argv."""
import sys, time
sys.path.insert(0, "/home/user/ttrpg")
from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.boot.chooser import chooser
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
seed = int(sys.argv[1]); N = int(sys.argv[2])
w = build_realm(seed)
T = ["duchy_hafenmark", "duchy_valorsmark", "duchy_varfell", "terr_T1", "terr_T9"]
d = SeasonDriver(w); ch = chooser(w, verbs=resolvable_verbs())
t0 = time.time()
for s in range(N):
    n = len(w.log)
    d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    new = w.log[n:]
    k = Counter(e.kind for e in new)
    tre = {t: {kk: (w.rungs[t].stores or {}).get(kk, 0) for kk in ("grain", "salt")} for t in T if t in w.rungs}
    allgrain = sum((r.stores or {}).get("grain", 0) for r in w.rungs.values())
    print(f"season {s} ({time.time()-t0:.0f}s) cohorts {sum(1 for p in w.persons.values() if p.is_cohort)} persons {len(w.persons)} short {len(w._subsistence_shortfall)} "
          f"died {k['person.died']} body.changed {k['body.changed']} transfer.made {k['transfer.made']} exchange.made {k['exchange.made']} requisition.taken {k['requisition.taken']} "
          f"residence.changed {k['residence.changed']} travel.moved {k['travel.moved']} petition.filed {k['petition.filed']} realm grain {allgrain} treasuries {tre}", flush=True)

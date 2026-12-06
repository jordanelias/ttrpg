"""G4 R6: the shipped realm's store dynamics over N seasons with NOBODY ACTING (P.NOCHOOSE): MATTER only.
Question: does the larder walk drain the duchy treasuries while producing towns pile up surplus, and does a
salt famine then arise beside full granaries? Proxy check: season-2 duchy totals against the chooser run (R4 SHIPPED: salt 420, grain 440)."""
import sys, time; sys.path.insert(0, '/home/user/ttrpg')
from collections import Counter
t0 = time.time()
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver
from engine.season.harness import probes as P
seed, n = int(sys.argv[1]), int(sys.argv[2])
w = build_realm(seed, None); d = SeasonDriver(w)
def tot(kind, good): return sum((r.stores or {}).get(good, 0) for r in w.rungs.values() if r.kind == kind)
setts = [r for r in w.rungs.values() if r.kind == 'settlement']
print('build', {k: (tot(k, 'grain'), tot(k, 'salt')) for k in ('duchy', 'territory', 'settlement')}, 'salt-holding settlements', sum(1 for r in setts if (r.stores or {}).get('salt')), flush=True)
for i in range(n):
    e0 = len(w.log)
    d.season(P.NOCHOOSE, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    ev = Counter(e.kind for e in w.log[e0:])
    short = Counter(str(getattr(o, 'predicate', '')) for e in w.log[e0:] for o in (e.observed or ()) if 'shortfall' in str(getattr(o, 'predicate', '')))
    coh = [p for p in w.persons.values() if p.is_cohort]
    print(f"s{i} t={round(time.time()-t0)}s duchy(g,s)=({tot('duchy','grain')},{tot('duchy','salt')}) terr=({tot('territory','grain')},{tot('territory','salt')}) sett=({tot('settlement','grain')},{tot('settlement','salt')}) salt-holding setts={sum(1 for r in setts if (r.stores or {}).get('salt'))} shortfall={dict(short)} bands={ev.get('condition.band_crossed',0)} body.changed={ev.get('body.changed',0)} died={ev.get('person.died',0)} cohorts={len(coh)} cohort_bodies<1000={sum(1 for p in coh if p.body<1000)}", flush=True)
print('hash', w.content_hash()[:16], 'wall', round(time.time()-t0))

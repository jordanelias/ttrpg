"""G4 R7: is the famine-amid-plenty (R6) caused by the missing LATERAL link? Realm seed 0, NOCHOOSE, N seasons, two arms:
BASE (as shipped) | PROXY: a LABELLED PROXY for the missing lateral flow (premise-check STEP 4: a hand-planted state standing in for a
mechanism that does not exist; NOT a proposal): before each season, every settlement short of its own cohorts' season want of a kind
receives the gap from the settlement holding the most of that kind (conserved, settlement to settlement only). Reports deaths and,
for BASE, where the dead lived and what their settlement produces."""
import sys, time; sys.path.insert(0, '/home/user/ttrpg')
from collections import Counter, defaultdict
t0 = time.time()
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver
from engine.season.harness import probes as P
from engine.season.queries import world_q
seed, n, arm = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
w = build_realm(seed, None); d = SeasonDriver(w)
sw = w.fixtures.get('subsistence_weight')
setts = {r.id: r for r in w.rungs.values() if r.kind == 'settlement'}
home0 = {p.id: world_q.place_of(w, p.id) for p in w.persons.values() if p.is_cohort}
def sett_of(rid):
    seen = 0
    while rid is not None and rid not in setts and seen < 10:
        par = [t.object for t in w.tenures if t.kind == 'contain' and t.live and t.subject == rid]
        rid = par[0] if par else None; seen += 1
    return rid
cohort_sett = {pid: sett_of(h) for pid, h in home0.items()}
prod = defaultdict(set)
for s in w.sites.values():
    if s.rung in setts: prod[s.rung].add(s.kind)
moved = Counter()
for i in range(n):
    if arm == 'PROXY':
        want = defaultdict(Counter)
        for pid, sid in cohort_sett.items():
            p = w.persons.get(pid)
            if p is None or sid is None: continue
            for k, v in sw.items(): want[sid][k] += v * p.weight
        for sid, wk in want.items():
            for k, need in wk.items():
                have = (setts[sid].stores or {}).get(k, 0)
                if have >= need: continue
                donor = max(setts.values(), key=lambda r: ((r.stores or {}).get(k, 0), r.id))
                if donor.id == sid: continue
                g = min(need - have, (donor.stores or {}).get(k, 0))
                if g <= 0: continue
                donor.stores[k] -= g
                setts[sid].stores = dict(setts[sid].stores or {}); setts[sid].stores[k] = have + g
                moved[k] += g
    e0 = len(w.log)
    d.season(P.NOCHOOSE, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    ev = Counter(e.kind for e in w.log[e0:])
    coh = [p for p in w.persons.values() if p.is_cohort]
    print(f"{arm} s{i} died={ev.get('person.died',0)} cohorts={len(coh)} short_bodies={sum(1 for p in coh if p.body<1000)} bands={ev.get('condition.band_crossed',0)} proxy_moved={dict(moved)}", flush=True)
dead = [pid for pid in cohort_sett if pid not in w.persons]
print(arm, 'dead cohorts', len(dead), 'their settlements produce:', Counter(tuple(sorted(prod.get(cohort_sett[p], ()))) for p in dead))
alive = [pid for pid in cohort_sett if pid in w.persons]
print(arm, 'living cohorts', len(alive), 'their settlements produce:', Counter(tuple(sorted(prod.get(cohort_sett[p], ()))) for p in alive))
print(arm, 'total stores conserved check: settlement', {k: sum((r.stores or {}).get(k, 0) for r in setts.values()) for k in sw}, 'hash', w.content_hash()[:16], 'wall', round(time.time()-t0))

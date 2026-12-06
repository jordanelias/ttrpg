"""G4 R8: why is `tend` refused? Realm seed 0, stores x0.05 at build (the SCARCE arm of R4: a stand-in for the shipped realm's
season 3-4 state, when R6 shows the treasuries empty and cohorts short), 1 season; wrap `SeasonDriver._admits` and classify every
`tend` admission by its refusal clause, whether the patient stood with the tender at that moment, and whether the patient is a cohort."""
import sys, time; sys.path.insert(0, '/home/user/ttrpg')
from collections import Counter
t0 = time.time()
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.harness import probes as P
from engine.season.queries import world_q
w = build_realm(0, None)
for r in w.rungs.values():
    if r.stores: r.stores = {k: int(v * 0.05) for k, v in r.stores.items()}
cls = Counter(); pairs = Counter()
orig = SeasonDriver._admits
def wrapped(self, w_, a, row):
    r = orig(self, w_, a, row)
    if a.verb == 'tend' and isinstance(a.payload, dict):
        sj = a.payload.get('subject')
        here = world_q.place_of(w_, a.actor); there = world_q.place_of(w_, sj) if sj in w_.persons else None
        p = w_.persons.get(sj)
        cls[(('ADMIT' if r[0] else 'REFUSE:' + ','.join(map(str, r[1] or ()))),
             'self' if sj == a.actor else ('with' if here == there else 'elsewhere' if there else 'not-a-person'),
             'patient-cohort' if (p and p.is_cohort) else 'patient-individual' if p else 'none',
             'patient-hurt' if (p and p.body < w_.fixtures.get('condition_scale')) else 'patient-whole')] += 1
        pairs[(a.actor, sj)] += 1
    return r
SeasonDriver._admits = wrapped
d = SeasonDriver(w); ch = P.chooser(w, verbs=resolvable_verbs())
d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
ev = Counter(e.kind for e in w.log)
print('tend admissions', sum(cls.values()), 'events tend.refused', ev.get('tend.refused', 0), 'body.tended', ev.get('body.tended', 0), 'tend.failed', ev.get('tend.failed', 0))
for k, v in cls.most_common(): print(' ', v, k)
print('distinct (tender, patient)', len(pairs), 'max per pair', max(pairs.values()) if pairs else 0)
print('wall', round(time.time() - t0))

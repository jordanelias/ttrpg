"""G8: seed 0, one season, control (shipped) vs all four CI switches ON with PROXY bands 24..28. Diff the resolved acts and the act levels."""
import sys, time
from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.harness import probes as P
from engine.season.data.fixtures import DEFAULT_FIXTURES
from engine.season.data import rosters as R
from engine.season.decision import choose as C
on = DEFAULT_FIXTURES
for k, v in dict(ci_assertive=24, ci_reach=25, ci_mass_seizure=26, ci_dominant=27, ci_ascendant=28, ci_pursuit_gain_on=True, ci_mu_shift_on=True,
                 ci_theocratic_occasion_on=True, ci_church_decline_on=True).items():
    on = on.sweep(k, v)
out = {}
for label, fx in (("control", DEFAULT_FIXTURES), ("on", on)):
    t = time.time(); w = build_realm(0, fixtures=fx); d = SeasonDriver(w); ch = P.chooser(w, verbs=resolvable_verbs())
    r = d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    church = {p.id for p in w.persons.values() if C._of_church(p)}
    acts = Counter((a.actor, a.verb, str((a.payload or {}).get("subject")) if isinstance(a.payload, dict) else None) for a in d.resolved)
    lv = Counter()
    for e in w.log:
        for x in (getattr(e, 'levels', None) or ()):
            lv[str(x)[:60]] += 1
    out[label] = (acts, church, r['hash'], w)
    print(label, 'hash', r['hash'][:12], 'acts', len(d.resolved), 'secs', round(time.time() - t, 1), flush=True)
a0, ch0, h0, w0 = out["control"]; a1, ch1, h1, w1 = out["on"]
diff_plus = a1 - a0; diff_minus = a0 - a1
print('acts only in ON', sum(diff_plus.values()), list(diff_plus.items())[:15])
print('acts only in CONTROL', sum(diff_minus.values()), list(diff_minus.items())[:15])
actors = {k[0] for k in list(diff_plus) + list(diff_minus)}
print('actors whose acts differ', len(actors), 'of whom Church', len(actors & ch1), sorted(actors)[:12])
print('verbs differing ON+', Counter(k[1] for k in diff_plus.elements()), 'CONTROL+', Counter(k[1] for k in diff_minus.elements()))
# do any records/events carry a church_reach level
cr = sum(1 for e in w1.log if 'church_reach' in repr(e))
cr0 = sum(1 for e in w0.log if 'church_reach' in repr(e))
print('events mentioning church_reach: on', cr, 'control', cr0)

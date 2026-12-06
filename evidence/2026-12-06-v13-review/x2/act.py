"""X2 activation harness. Builds the shipped realm with scratch Fixtures overrides, runs N seasons with the
populated harness's chooser (the m1 row-4 path), and reports fires/emergence/invariants/hash as JSON.
usage: python act.py SEED SEASONS OUT.json [--set key=pyliteral]... [--tensions] [--plant NAME]
No repo file is written."""
import sys, json, ast, time, os
sys.path.insert(0, '/home/user/ttrpg')
from collections import Counter

t0 = time.time()
args = sys.argv[1:]
seed, seasons, out = int(args[0]), int(args[1]), args[2]
sets, tensions, plants = [], False, []
i = 3
while i < len(args):
    if args[i] == '--set':
        k, v = args[i + 1].split('=', 1); sets.append((k, ast.literal_eval(v))); i += 2
    elif args[i] == '--tensions':
        tensions = True; i += 1
    elif args[i] == '--plant':
        plants.append(args[i + 1]); i += 2
    else:
        raise SystemExit(f'bad arg {args[i]}')

from engine.season.data import fixtures as FX
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.harness import probes as P, invariants as INV, strife as ST
from engine.season.harness.corpus_run import attempts
from engine.season.queries import world_q, person_q

import engine.season.loop.resolve as RS
RIVALS = {'calls': 0, 'groups': 0, 'keys': Counter()}
_orig_rg = RS._rival_groups
def _rg(w_, scenes):
    out = _orig_rg(w_, scenes)
    RIVALS['calls'] += 1; RIVALS['groups'] += len(out)
    for keys, _idx in out:
        for k in keys:
            RIVALS['keys'][str(k[0])] += 1
    return out
RS._rival_groups = _rg
F = FX.DEFAULT_FIXTURES.sweep(*FX.REALM_SWEEP)          # == REALM_FIXTURES, rebuilt at call time as build_realm does
for k, v in sets:
    F = F.sweep(k, v)
if 'force_none' in plants:
    import engine.season.loop.effects_information as EI
    _orig = EI._mint_dispensation
    EI._mint_dispensation = lambda w_, a_, force: _orig(w_, a_, None)
for pl in plants:
    if pl.startswith('age_build='):
        # Person.born's default reads carriers.DEFAULT_FIXTURES (state/carriers.py:30,872), NOT the world's fixtures:
        # a swept age_at_build never reaches the build, so the scratch arm patches the module binding as well.
        import engine.season.state.carriers as _C
        _C.DEFAULT_FIXTURES = _C.DEFAULT_FIXTURES.sweep('age_at_build', int(pl.split('=')[1]))
w = build_realm(seed, fixtures=F, tensions=tensions)
rec_born = dict(Counter(p.born for p in w.persons.values() if not p.is_cohort))
build_hash = w.content_hash()
build_pids = set(w.persons)

def office_snapshot(w):
    snap = {o: None for o in w.offices}
    for t in w.tenures:
        if t.kind == 'hold' and t.object in w.offices and t.live and t.subject in w.persons:
            snap[t.object] = t.subject
    return snap

import hashlib
def digests(w):
    beh = hashlib.sha256(repr([(e.kind, e.emitted_at, e.degree) for e in w.log]).encode()).hexdigest()[:16]
    actd = hashlib.sha256(repr([(a.verb, a.actor, str((a.payload or {}).get('subject') if isinstance(a.payload, dict) else None)) for a in w.acts]).encode()).hexdigest()[:16]
    return beh, actd

def alive(w):
    return sum(1 for p in w.persons.values() if not p.is_cohort)

rec = {'seed': seed, 'seasons': seasons, 'sets': [[k, repr(v)] for k, v in sets], 'tensions': tensions,
       'plants': plants, 'build_hash': build_hash, 'per_season': []}
snap0 = office_snapshot(w)
rec['born_at_build'] = {str(k): v for k, v in rec_born.items()}
rec['offices'] = len(snap0); rec['held_at_build'] = sum(1 for v in snap0.values() if v)
rec['alive_at_build'] = alive(w)
d = SeasonDriver(w)
ch = P.chooser(w, verbs=resolvable_verbs())
prev = snap0
nlog = 0
for s in range(seasons):
    tick = w.tick
    d.season(ch, question=None, contest_max_depth=w.fixtures.get('contest_max_depth'))
    new = list(w.log)[nlog:]; nlog = len(w.log)
    kinds = Counter(e.kind for e in new)
    died = [e for e in new if e.kind == 'person.died']
    by_act = sum(1 for e in died if any(w.acts.get(c) is not None for c in (e.causes or ())))
    snap = office_snapshot(w)
    vacated = sum(1 for o in snap if prev.get(o) and not snap[o])
    turned = sum(1 for o in snap if prev.get(o) and snap[o] and snap[o] != prev[o])
    refilled = sum(1 for o in snap if not prev.get(o) and snap[o])
    rec['per_season'].append({
        'tick': tick, 'events': len(new), 'alive_end': alive(w), 'deaths': len(died), 'deaths_by_act': by_act,
        'deaths_matter': len(died) - by_act,
        'tenure.closed': kinds.get('tenure.closed', 0), 'tenure.opened': kinds.get('tenure.opened', 0),
        'succession.claimed': kinds.get('succession.claimed', 0), 'succession.refused': kinds.get('succession.refused', 0),
        'seats_held_end': sum(1 for v in snap.values() if v), 'seats_vacated(held->empty)': vacated,
        'seats_turned(held->other)': turned, 'seats_refilled(empty->held)': refilled,
        'clock_true': {n: world_q.clock(w, n) for n in ('church_influence', 'turmoil')},
        'digest_beh_act': digests(w), 'hash': w.content_hash()[:16], 'acts_store': len(w.acts),
        'folded_cum': len(d.resolved),
    })
    prev = snap

kinds = Counter(e.kind for e in w.log)
rec['events'] = len(w.log)
rec['acts_folded'] = len(d.resolved)
rec['verbs_folded'] = dict(Counter(a.verb for a in d.resolved).most_common())
att = attempts(w, seasons)
attempted = sorted({a.verb for a, _m, _r in att})
rec['acts_attempted'] = len(att)
rec['verbs_attempted'] = attempted
rec['never_attempted'] = sorted(set(resolvable_verbs()) - set(attempted))
rec['event_kinds'] = dict(sorted(kinds.items()))
rd = ST.readers_for(w)
codes = Counter()
for e in w.log:
    for c in ST.move_codes(e, rd):
        codes[c] += 1
rec['strife_codes'] = dict(sorted(codes.items()))
# believed clocks: max over persons, and how many persons believe each band reached
try:
    from engine.season.data.rosters import clocks
    ofc = world_q.clock_events_by_claim(w)
    bc = {}
    for name, row in clocks().items():
        vals = [person_q.believed_clock(p, name, ofc) for p in w.persons.values() if not p.is_cohort]
        bands = {}
        for b in row.bands:
            thr = w.fixtures.get(b.at)
            bands[b.name] = sum(1 for v in vals if v >= thr)
        bc[name] = {'max': max(vals) if vals else None, 'persons_at_band': bands}
    rec['believed_clocks'] = bc
except Exception as ex:
    rec['believed_clocks'] = f'ERR {type(ex).__name__}: {ex}'
viol = INV.violations(w)
rec['invariant_violations'] = [str(v)[:200] for v in viol]
rec['carrier_census'] = INV.carrier_census(w)
rec['behaviour_digest'], rec['act_digest'] = digests(w)
rec['persons_new'] = sorted(set(w.persons) - build_pids)
rec['persons_gone'] = len(build_pids - set(w.persons))
GOV = ('confer', 'succeed', 'revoke', 'establish', 'declare', 'convene', 'comply', 'evade / defy', 'construe', 'seize', 'usurp', 'determine')
gov = []
for a, made, refused in att:
    if a.verb in GOV:
        pl = a.payload if isinstance(a.payload, dict) else {}
        gov.append([a.verb, a.actor, str(pl.get('subject')), str(pl.get('seat') or pl.get('office') or pl.get('to') or ''), list(made), list(refused)])
rec['gov_acts'] = gov
rec['deaths_detail'] = []
for e in w.log:
    if e.kind == 'person.died':
        subj = [c.subject for c in e.changes] if e.changes else []
        rec['deaths_detail'].append([e.emitted_at, subj[:3], [c for c in (e.causes or []) if w.acts.get(c) is not None][:1]])
end = office_snapshot(w)
rec['vacant_end'] = sorted(o for o, h in end.items() if not h)
rec['rival_groups'] = {'calls': RIVALS['calls'], 'groups': RIVALS['groups'], 'keys': dict(RIVALS['keys'])}
rec['hash'] = w.content_hash()
rec['secs'] = round(time.time() - t0, 1)
json.dump(rec, open(out, 'w'), indent=1, default=str)
print('DONE', out, rec['hash'][:16], 'acts', rec['acts_folded'], 'secs', rec['secs'])

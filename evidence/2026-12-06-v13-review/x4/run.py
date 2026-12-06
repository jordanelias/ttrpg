"""X4 activation runner (scratch; never edits the repo).

usage: python run.py TAG SEED SEASONS BASE SPEC_JSON [twice]
  BASE  ship  -> build_realm(seed) (REALM_FIXTURES), cached pickle x4/b_ship_<seed>.pkl
        gs0   -> build_realm(seed, fixtures=REALM_FIXTURES.sweep('granary_seasons', 0))  (H-527 control arm: treasuries empty)
        gs8   -> granary_seasons 8
        walk_first -> larder_walk first (runtime, but kept as base for symmetry)  [not used]
        tens  -> build_realm(seed, tensions=True)
        wound -> build_realm(seed, wound=True)
  SPEC  JSON: {"fixture_name": value, ...} runtime sweeps on w.fixtures; special keys:
        "__terms": {"spring": {"yield":..,"want":..,"illness":..,"hardship":..}, ...}  patch SEASON_TERMS in place
        "__wear": {"dwelling": n, "garrison": n}   merged into wear_per_season
        "__need": weight   scratch prototype of a 'need' score term (see need.py)
Writes x4/out_TAG_SEED.json; prints a summary.
"""
import sys, json, time, pickle, os, copy
sys.path.insert(0, '/home/user/ttrpg')
from collections import Counter
HERE = '/tmp/claude-0/s/820534643000/scratchpad/x4'
t0 = time.time()
tag, seed, n, base, spec = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], json.loads(sys.argv[5])
twice = len(sys.argv) > 6 and sys.argv[6] == 'twice'

from engine.season.boot.realm import build_realm
from engine.season.data.fixtures import REALM_FIXTURES
from engine.season.data import rosters as R
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.harness import probes as P
from engine.season.harness import invariants as INV
from engine.season.harness.corpus_run import attempts
from engine.season.queries import world_q


def build(seed):
    p = f'{HERE}/b_{base}_{seed}.snap'
    if os.path.exists(p) and not os.environ.get('X4_FRESH'):
        from engine.season.state.world import decode
        fx = REALM_FIXTURES.sweep('granary_seasons', 0) if base == 'gs0' else (REALM_FIXTURES.sweep('granary_seasons', 8) if base == 'gs8' else REALM_FIXTURES)
        got = decode(open(p, 'rb').read(), fx)
        assert not hasattr(got, 'reason'), got
        return got.world
    if base == 'ship':
        w = build_realm(seed)
    elif base == 'gs0':
        w = build_realm(seed, fixtures=REALM_FIXTURES.sweep('granary_seasons', 0))
    elif base == 'gs8':
        w = build_realm(seed, fixtures=REALM_FIXTURES.sweep('granary_seasons', 8))
    elif base == 'full':
        w = build_realm(seed, wound=True, tensions=True)
    elif base == 'gs1':
        w = build_realm(seed, fixtures=REALM_FIXTURES.sweep('granary_seasons', 1))
    elif base == 'tens':
        w = build_realm(seed, tensions=True)
    elif base == 'wound':
        w = build_realm(seed, wound=True)
    else:
        raise SystemExit('bad base')
    return w


def apply(w):
    f = w.fixtures
    for k, v in spec.items():
        if k.startswith('__'):
            continue
        if isinstance(v, list):
            v = tuple(tuple(x) if isinstance(x, list) else x for x in v)
        f = f.sweep(k, v)
    if '__wear' in spec:
        table = dict(f.get('wear_per_season'))
        table.update(spec['__wear'])
        f = f.sweep('wear_per_season', table)
    w.fixtures = f


saved_terms = copy.deepcopy(R.SEASON_TERMS)
if '__terms' in spec:
    for s, row in spec['__terms'].items():
        R.SEASON_TERMS[s].update(row)        # in place: world_q holds the same dict object
assert world_q.SEASON_TERMS is R.SEASON_TERMS
if '__need' in spec:
    sys.path.insert(0, HERE)
    import need
    need.install(float(spec['__need']))


def stores_tot(w):
    c = Counter()
    for r in w.rungs.values():
        for k, v in (r.stores or {}).items():
            c[(r.kind, k)] += v
    return c


def run_once():
    w = build(seed)
    apply(w)
    d = SeasonDriver(w)
    ch = P.chooser(w, verbs=resolvable_verbs())
    per = []
    persons0 = set(w.persons)
    seats0 = {t.object: t.subject for t in w.tenures if t.kind == 'hold' and t.live and t.object in w.offices}
    for i in range(n):
        e0, k0 = len(w.log), len(w.acts)
        d.season(ch, question=None, contest_max_depth=w.fixtures.get('contest_max_depth'))
        ev = Counter(e.kind for e in w.log[e0:])
        short = sum(1 for e in w.log[e0:] for o in (e.observed or ()) if str(getattr(o, 'predicate', '')).startswith('shortfall:'))
        coh = [p for p in w.persons.values() if p.is_cohort]
        st = stores_tot(w)
        per.append(dict(season=i, tick=w.tick - 1, events=len(w.log) - e0, short_obs=short,
                        cohorts=len(coh), cohort_w=sum(p.weight for p in coh),
                        min_cbody=min((p.body for p in coh), default=None),
                        low_cbody=sum(1 for p in coh if p.body < 800),
                        grain=sum(v for (rk, k), v in st.items() if k == 'grain'),
                        salt=sum(v for (rk, k), v in st.items() if k == 'salt'),
                        treas_grain=sum(v for (rk, k), v in st.items() if k == 'grain' and rk in ('territory', 'duchy', 'realm')),
                        site_mean=round(sum(s.condition for s in w.sites.values()) / max(1, len(w.sites)), 1),
                        kinds=dict(ev)))
        json.dump(dict(partial=True, tag=tag, seed=seed, per=per, deaths_so_far=sum(p['kinds'].get('person.died', 0) for p in per)),
                  open(f'{HERE}/partial_{tag}_{seed}.json', 'w'), default=str)
    rows = attempts(w, n)
    att, exe, ref = Counter(), Counter(), Counter()
    for a, made, no in rows:
        att[a.verb] += 1
        if made:
            exe[a.verb] += 1
        if no:
            ref[a.verb] += 1
    seats1 = {t.object: t.subject for t in w.tenures if t.kind == 'hold' and t.live and t.object in w.offices}
    turnover = sum(1 for o in set(seats0) | set(seats1) if seats0.get(o) != seats1.get(o))
    viol = INV.violations(w)
    kinds_all = Counter(e.kind for e in w.log)
    return w, dict(tag=tag, seed=seed, seasons=n, base=base, spec=spec, per=per,
                   attempted=dict(att), executed=dict(exe), refused=dict(ref),
                   deaths=kinds_all.get('person.died', 0), persons_end=len(w.persons), persons_start=len(persons0),
                   seat_turnover=turnover, invariant_violations=viol[:20], n_viol=len(viol),
                   kinds_all=dict(kinds_all), hash=w.content_hash(),
                   fixture_reads={k: w.fixtures.reads.get(k, 0) for k in spec if not k.startswith('__')})


try:
    w, out = run_once()
    if twice:
        w2, out2 = run_once()
        out['hash_twice'] = out2['hash']
        out['deterministic'] = out2['hash'] == out['hash']
finally:
    for s in R.SEASON_TERMS:
        R.SEASON_TERMS[s].clear(); R.SEASON_TERMS[s].update(saved_terms[s])
out['wall'] = round(time.time() - t0)
if '__need' in spec:
    out['need_stats'] = dict(need.STATS)
json.dump(out, open(f'{HERE}/out_{tag}_{seed}.json', 'w'), indent=1, default=str)
print(tag, seed, 'wall', out['wall'], 'hash', out['hash'][:12], 'det', out.get('deterministic'), 'viol', out['n_viol'], 'deaths', out['deaths'])
for p in out['per']:
    print('  s', p['season'], {k: p[k] for k in ('events', 'short_obs', 'cohort_w', 'min_cbody', 'low_cbody', 'grain', 'salt', 'treas_grain', 'site_mean')})
print('  attempted', dict(sorted(out['attempted'].items())))
print('  executed', dict(sorted(out['executed'].items())))
print('  reads', out['fixture_reads'])

"""X4: does scarcity produce a decision, with switches ON and with the scratch `need` term? scarce.build / scarce.governed
(the harness's scarce fixtures), REAL chooser, shipped question rule (no override), seeds 0-1, 6 seasons.
usage: python scarce_need.py WORLD NEED HUNGERSET  (WORLD build|governed; NEED float, 0 = no term; HUNGERSET 0|1)"""
import sys, json
sys.path.insert(0, '/home/user/ttrpg'); sys.path.insert(0, '/tmp/claude-0/s/820534643000/scratchpad/x4')
from collections import Counter
from engine.season.harness import scarce as S
from engine.season.harness import probes as P
from engine.season.harness import invariants as INV
from engine.season.harness.corpus_run import attempts
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.data.fixtures import DEFAULT_FIXTURES

world, needw, hs = sys.argv[1], float(sys.argv[2]), int(sys.argv[3])
if needw:
    import need
    need.install(needw)
fx = DEFAULT_FIXTURES
if hs:
    for k, v in (('hunger_loss', 'per_head'), ('famine_loss', 250), ('body_mend', True), ('regrow_seasons', 1)):
        fx = fx.sweep(k, v)
out = []
for seed in (0, 1):
    w = (S.build if world == 'build' else S.governed)(seed, fx)
    if world == 'governed' and hs:   # governed pins two arms to control for its own chain; re-apply the hunger set on top
        f = w.fixtures
        for k, v in (('hunger_loss', 'per_head'), ('famine_loss', 250), ('body_mend', True), ('regrow_seasons', 1)):
            f = f.sweep(k, v)
        w.fixtures = f
    w.persons[S.POPULACE].weight = 4
    d = SeasonDriver(w)
    ch = P.chooser(w, verbs=resolvable_verbs())
    trail = []
    for i in range(6):
        d.season(ch, question=None, contest_max_depth=w.fixtures.get('contest_max_depth'))
        pop = w.persons.get(S.POPULACE)
        trail.append((pop.body, pop.weight) if pop else ('DEAD', 0))
    rows = attempts(w, 6)
    att = Counter(a.verb for a, m, n in rows)
    made = Counter(a.verb for a, m, n in rows if m)
    to_hungry = [(a.actor, a.verb, dict(a.payload or {}).get('from'), dict(a.payload or {}).get('amount'), bool(m))
                 for a, m, n in rows if dict(a.payload or {}).get('to') == S.HUNGRY or dict(a.payload or {}).get('subject') == S.HUNGRY]
    k = Counter(e.kind for e in w.log)
    out.append(dict(seed=seed, trail=trail, att=dict(att), made=dict(made), to_hungry=to_hungry[:12], n_to_hungry=len(to_hungry),
                    made_to_hungry=sum(1 for x in to_hungry if x[-1] and x[1] in ('transfer', 'exchange')),
                    kinds={kk: v for kk, v in k.items() if kk.split('.')[0] in ('transfer', 'exchange', 'requisition', 'migrate', 'petition', 'travel', 'person', 'weight', 'body', 'seize', 'raze', 'march')},
                    hungry_stores=dict(w.rungs[S.HUNGRY].stores or {}), viol=len(INV.violations(w)), hash=w.content_hash()[:12],
                    need_stats=dict(need.STATS) if needw else {}))
    if needw:
        need.STATS.clear()
tag = f'{world}_n{needw:g}_h{hs}'
json.dump(out, open(f'/tmp/claude-0/s/820534643000/scratchpad/x4/sn_{tag}.json', 'w'), default=str, indent=1)
for r in out:
    print(tag, 'seed', r['seed'], 'trail', r['trail'])
    print('   att', r['att'])
    print('   made', r['made'])
    print('   to_hungry', r['n_to_hungry'], 'made_to_hungry', r['made_to_hungry'], r['to_hungry'][:6])
    print('   kinds', r['kinds'], 'hungry stores', r['hungry_stores'], 'viol', r['viol'], 'need', r['need_stats'])

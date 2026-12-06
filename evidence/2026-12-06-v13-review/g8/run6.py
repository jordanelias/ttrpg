import sys, time, json
from collections import Counter
sys.path.insert(0, '/tmp/claude-0/s/820534643000/scratchpad/g8')
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.harness import probes as P
from engine.season.data.fixtures import DEFAULT_FIXTURES
from engine.season.queries import world_q
from analyze_fn import analyze
seed=int(sys.argv[1]); n=int(sys.argv[2])
fx=DEFAULT_FIXTURES
for kv in (sys.argv[3].split(',') if len(sys.argv)>3 and sys.argv[3]!='none' else []):
    k,v=kv.split('='); v={'True':True,'False':False,'None':None}.get(v, v)
    try: v=int(v)
    except Exception: pass
    fx=fx.sweep(k,v)
t=time.time(); w=build_realm(seed, fixtures=fx); d=SeasonDriver(w); ch=P.chooser(w, verbs=resolvable_verbs())
rows=[]; prev=0
for i in range(n):
    r=d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth")); tk=w.tick-1
    kinds=Counter(e.kind for e in w.log[prev:]); prev=len(w.log)
    rows.append(dict(season=i+1, tick=tk, ci=world_q.clock(w,'church_influence',tk), turmoil=world_q.clock(w,'turmoil',tk), endings=[e.ending for e in r['endings']], near=[e.ending for e in r['near']], acts=r['acts'], events=r['events'], hash=r['hash'][:12], secs=round(time.time()-t,1)))
    print(json.dumps(rows[-1]), flush=True)
    print('   kinds this season:', {k: kinds[k] for k in ('scar.taken','conviction.moved','commitment.made','commitment.ended','case.opened','matter.determined','rung.seized','war.declared','person.died','field.won','march.declared') if kinds[k]}, flush=True)
analyze(w, d.resolved, rows, seed)
print('done', round(time.time()-t,1), flush=True)

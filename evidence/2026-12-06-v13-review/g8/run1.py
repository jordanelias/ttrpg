"""G8 one-season (or n) realm run with fixture sweeps: args seed n out key=val[,key=val]. Records church-member acts."""
import sys, pickle, time, json
from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.harness import probes as P
from engine.season.data.fixtures import DEFAULT_FIXTURES
from engine.season.queries import world_q
seed=int(sys.argv[1]); n=int(sys.argv[2]); out=sys.argv[3]
fx=DEFAULT_FIXTURES
for kv in (sys.argv[4].split(',') if len(sys.argv)>4 and sys.argv[4]!='none' else []):
    k,v=kv.split('='); v={'True':True,'False':False,'None':None}.get(v, v)
    try: v=int(v)
    except Exception: pass
    fx=fx.sweep(k,v)
t=time.time()
w=build_realm(seed, fixtures=fx)
d=SeasonDriver(w); ch=P.chooser(w, verbs=resolvable_verbs())
rows=[]; prev=0
for i in range(n):
    r=d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    tk=w.tick-1
    kinds=Counter(e.kind for e in w.log[prev:]); prev=len(w.log)
    rows.append(dict(season=i+1, tick=tk, ci=world_q.clock(w,'church_influence',tk), turmoil=world_q.clock(w,'turmoil',tk),
             endings=[e.ending for e in r['endings']], near=[e.ending for e in r['near']], acts=r['acts'], events=r['events'], kinds=dict(kinds), hash=r['hash'], secs=round(time.time()-t,1)))
    print(json.dumps({k:v for k,v in rows[-1].items() if k!='kinds'}), flush=True)
pickle.dump((w, d.resolved, rows), open(out,'wb'))
print('done', round(time.time()-t,1), flush=True)

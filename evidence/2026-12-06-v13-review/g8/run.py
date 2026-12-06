"""G8 realm run: build_realm(seed, fixtures=armed), one SeasonDriver, real chooser, N seasons.
Per season: CI/turmoil true fold, endings/near, kind counts; pickle (w, resolved) at end."""
import sys, pickle, time, json
from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.harness import probes as P
from engine.season.harness.clocks import armed
from engine.season.queries import world_q
seed=int(sys.argv[1]); n=int(sys.argv[2]); arm=[a for a in sys.argv[3].split(',') if a and a!='none']; out=sys.argv[4]
t=time.time()
fx=armed(arm)
w=build_realm(seed, fixtures=fx)
print('built', round(time.time()-t,1), 'persons', len(w.persons), 'tick', w.tick, flush=True)
d=SeasonDriver(w); ch=P.chooser(w, verbs=resolvable_verbs())
rows=[]
prev=0
for i in range(n):
    r=d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    tk=w.tick-1
    kinds=Counter(e.kind for e in w.log[prev:]); prev=len(w.log)
    row=dict(season=i+1, tick=tk, ci=world_q.clock(w,'church_influence',tk), turmoil=world_q.clock(w,'turmoil',tk),
             endings=[e.ending for e in r['endings']], near=[e.ending for e in r['near']], acts=r['acts'], events=r['events'],
             kinds=dict(kinds), secs=round(time.time()-t,1), persons=len(w.persons))
    rows.append(row)
    print(json.dumps({k:v for k,v in row.items() if k!='kinds'}), flush=True)
pickle.dump((w, d.resolved, rows), open(out,'wb'))
json.dump(rows, open(out.replace('.pkl','.json'),'w'), indent=0, default=str)
print('done', round(time.time()-t,1), flush=True)

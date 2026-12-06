"""G3 P1b: feldmark_famine vs control, seed 15, lock-step per season; prints as it goes (flush)."""
import sys, time
from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.boot.chooser import chooser
seed=int(sys.argv[1]); n=int(sys.argv[2]); t0=time.time()
def mk(tn):
    w=build_realm(seed,None,tensions=tn); return w,SeasonDriver(w),chooser(w,verbs=resolvable_verbs())
A=mk(False); B=mk(True); marks=[0,0]
def stores(w): return {r:dict(g.stores) if isinstance(getattr(g,'stores',None),dict) else (tuple(g.stores) if getattr(g,'stores',None) else None) for r,g in w.rungs.items()}
for i in range(n):
    per=[]
    for j,(w,d,ch) in enumerate((A,B)):
        d.season(ch,question=None,contest_max_depth=w.fixtures.get('contest_max_depth'))
        per.append(Counter(e.kind for e in w.log[marks[j]:])); marks[j]=len(w.log)
    sa,sb=stores(A[0]),stores(B[0]); diff=[r for r in sa if sa[r]!=sb.get(r)]
    a,b=per
    print(f'season {i}: events {sum(a.values())} vs {sum(b.values())}; famine-only/more {dict((b-a).most_common(8))}; control-only/more {dict((a-b).most_common(8))}; rungs whose stores differ {len(diff)}: '+'; '.join(f'{r} {sa[r]} -> {sb[r]}' for r in diff[:4]),flush=True)
key=lambda a:(a.actor,a.verb)
c0=Counter(key(a) for a in A[1].resolved); c1=Counter(key(a) for a in B[1].resolved)
print('acts',sum(c0.values()),sum(c1.values()),'differing',sum((c1-c0).values()),sum((c0-c1).values()),'famine-only verbs',Counter(k[1] for k in (c1-c0).elements()).most_common(6),flush=True)
print('hash equal?',A[0].content_hash()==B[0].content_hash(),'wall',round(time.time()-t0,1),flush=True)

"""G3 P1b: feldmark_famine (yield_scale 0.75 on terr_T5) over n seasons vs control (tensions=False), seed 15. Per-season event-kind diff."""
import sys, time
from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.boot.chooser import chooser
from engine.season.queries import world_q
seed=int(sys.argv[1]); n=int(sys.argv[2]); t0=time.time()
def run(tn):
    w=build_realm(seed,None,tensions=tn); d=SeasonDriver(w); ch=chooser(w,verbs=resolvable_verbs())
    per=[]; mark=0; facs=[]
    for _ in range(n):
        facs.append(round(world_q.season_factor_of(w,'terr_T5'),3))
        d.season(ch,question=None,contest_max_depth=w.fixtures.get('contest_max_depth'))
        per.append(Counter(e.kind for e in w.log[mark:])); mark=len(w.log)
    return w,d,per,facs
w0,d0,p0,f0=run(False); w1,d1,p1,f1=run(True)
print('T5 factor per season control',f0,'famine',f1)
for i in range(n):
    a,b=p0[i],p1[i]
    print(f'season {i}: events {sum(a.values())} vs {sum(b.values())}; more in famine {dict((b-a).most_common(8))}; more in control {dict((a-b).most_common(8))}')
key=lambda a:(a.actor,a.verb)
c0=Counter(key(a) for a in d0.resolved); c1=Counter(key(a) for a in d1.resolved)
print('acts',sum(c0.values()),sum(c1.values()),'differing',sum((c1-c0).values()),sum((c0-c1).values()), 'verbs famine-only',Counter(k[1] for k in (c1-c0).elements()).most_common(6))
dead0=[p for p,x in w0.persons.items() if not getattr(x,'alive',True)]; dead1=[p for p,x in w1.persons.items() if not getattr(x,'alive',True)]
print('hash equal?',w0.content_hash()==w1.content_hash(),'wall',round(time.time()-t0,1))

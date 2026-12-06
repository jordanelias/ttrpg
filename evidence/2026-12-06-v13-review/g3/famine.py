"""G3: the yield_scale tension (feldmark_famine) A1 left UNMEASURED. seed 15 draws it. Control: tensions=False, same seed."""
import sys, time
from collections import Counter
from engine.season.boot.realm import build_realm, draw_tension
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.boot.chooser import chooser
from engine.season.queries import world_q
seed=int(sys.argv[1]); n=int(sys.argv[2])
t0=time.time()
def run(tn):
    w=build_realm(seed,None,tensions=tn)
    f0={r: world_q.season_factor_of(w, r) for r in ('terr_T5','terr_T1','terr_T4')}
    d=SeasonDriver(w); ch=chooser(w,verbs=resolvable_verbs())
    for _ in range(n): d.season(ch,question=None,contest_max_depth=w.fixtures.get('contest_max_depth'))
    return w,d,f0
t=draw_tension(seed); print('card',t.card,t.yield_scale)
w0,d0,f00=run(False); w1,d1,f01=run(True)
print('season_factor at build control',f00,'tension',f01)
def sites(w): return {k:(getattr(s,'stores',None) or getattr(s,'store',None), getattr(s,'condition',None)) for k,s in w.sites.items()}
s0=sites(w0); s1=sites(w1)
diff=[k for k in s0 if s0[k]!=s1.get(k)]
print('sites differing',len(diff),'of',len(s0)); 
for k in diff[:12]: print(' ',k,s0[k],'->',s1[k])
ek0=Counter(e.kind for e in w0.log); ek1=Counter(e.kind for e in w1.log)
print('events control',sum(ek0.values()),'tension',sum(ek1.values()))
print('kinds only/more in tension',dict((ek1-ek0).most_common(12)))
print('kinds only/more in control',dict((ek0-ek1).most_common(12)))
key=lambda a:(a.actor,a.verb)
c0=Counter(key(a) for a in d0.resolved); c1=Counter(key(a) for a in d1.resolved)
print('acts',sum(c0.values()),sum(c1.values()),'differing act keys',sum((c1-c0).values()),sum((c0-c1).values()))
print('hash equal?',w0.content_hash()==w1.content_hash())
print('wall',round(time.time()-t0,1),'s')

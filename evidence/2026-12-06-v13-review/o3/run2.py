# terms census: every social-provider return in one realm season; per verb class, how often each advantage source / obstacle term is nonzero
import sys, json, time
from collections import Counter, defaultdict
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.harness import probes as P
from engine.season.harness.populated import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
import engine.season.seam.contest as C
from engine.season.data.rosters import GRADED_TASKS
seed=int(sys.argv[1]); out=sys.argv[2]
w=build_realm(seed)
rec=defaultdict(lambda: dict(n=0, status=Counter(), lev_nz=Counter(), term_nz=Counter(), term_sum=Counter(), path=Counter(), deg=Counter()))
_orig=C._returned
def _ret(o, what, called):
    f=sys._getframe(1); verb=f.f_locals.get('verb','?')
    if o.get('module')=='social_contest':
        cls=(GRADED_TASKS.get(verb) or {}).get('form','contest')
        r=rec[(cls,verb)]; r['n']+=1; r['status'][o.get('status')]+=1
        r['path']['proceeding' if 'proceeding' in o else 'roll']+=1
        for src,a,b in (o.get('levels') or ()):
            if a or b: r['lev_nz'][src]+=1
        for name,val in (o.get('terms') or ()):
            if val: r['term_nz'][name]+=1; r['term_sum'][name]+=float(val)
        if 'settled_margin' in o:
            from engine.dice_engine.dice_engine import degree_from_net
    return _orig(o, what, called)
C._returned=_ret
d=SeasonDriver(w); ch=P.chooser(w, verbs=resolvable_verbs())
t0=time.time()
d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
res={str(k):{kk:(dict(vv) if isinstance(vv,Counter) else vv) for kk,vv in v.items()} for k,v in rec.items()}
json.dump(dict(seed=seed,secs=round(time.time()-t0,1),rows=res),open(out,'w'),indent=1,default=str)
print('done')

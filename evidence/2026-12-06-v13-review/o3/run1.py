import sys, json, pickle, time, traceback
from collections import Counter, defaultdict
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.harness import probes as P
from engine.season.harness.populated import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
import engine.season.loop.resolve as R
import engine.season.loop.witness as WT
import importlib; C=importlib.import_module("engine.season.seam.contest")
from engine.season.data.rosters import GRADED_TASKS
seed=int(sys.argv[1]); arm=sys.argv[2]; out=sys.argv[3]
t0=time.time()
w=build_realm(seed)
if arm!='ship':
    k,v=arm.split('=')
    cur=w.fixtures.get(k)
    w.fixtures=w.fixtures.sweep(k, type(cur)(v) if cur is not None else v)
    assert w.fixtures.get(k)==(type(cur)(v) if cur is not None else v)
FOUNDN=Counter()
_ofc=WT._found_claims
def _fc(self,w_,e,*a,**k):
    for x in _ofc(self,w_,e,*a,**k):
        FOUNDN[e.kind]+=1; yield x
WT._found_claims=_fc
calls=Counter(); nonempty=Counter(); items=Counter(); bands=Counter()
_orig=R.find_trail
def ft(w_,a,e):
    r=_orig(w_,a,e)
    if e.kind in ('finding.made','conclusion.reached','finding.none'):
        calls[(a.verb,e.kind)]+=1; bands[(a.verb,e.kind,e.degree)]+=1
        if r: nonempty[(a.verb,e.kind)]+=1; items[(a.verb,e.kind)]+=len(r)
    return r
R.find_trail=ft
rec=defaultdict(lambda: dict(n=0, status=Counter(), lev_nz=Counter(), term_nz=Counter(), term_sum=Counter(), path=Counter()))
_oret=C._returned
def _ret(o, what, called):
    try:
        f=sys._getframe(1); verb=f.f_locals.get('verb','?')
        if o.get('module')=='social_contest':
            cls=(GRADED_TASKS.get(verb) or {}).get('form','contest')
            r=rec[cls+':'+str(verb)]; r['n']+=1; r['status'][str(o.get('status'))]+=1
            r['path']['proceeding' if 'proceeding' in o else 'roll']+=1
            for src,a,b in (o.get('levels') or ()):
                if a or b: r['lev_nz'][src]+=1
            for name,val in (o.get('terms') or ()):
                if val: r['term_nz'][name]+=1; r['term_sum'][name]+=float(val)
    except Exception as ex:
        rec['ERR']['status'][repr(ex)[:80]]+=1
    return _oret(o, what, called)
C._returned=_ret
d=SeasonDriver(w); ch=P.chooser(w, verbs=resolvable_verbs())
d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
secs=round(time.time()-t0,1)
acts=[(a.id,a.actor,a.verb,tuple(sorted((k,str(v)) for k,v in (a.payload or {}).items()))) for a in d.resolved]
pickle.dump(dict(acts=acts,pursuits={pid:dict(p.pursuits or {}) for pid,p in w.persons.items()},
                 log=[(e.id,e.kind,e.degree,getattr(e,'emitted_at',None),tuple(e.causes or ())) for e in w.log]),open(out+'.pkl','wb'))
res=dict(seed=seed,arm=arm,secs=secs)
try:
    kinds=Counter(e.kind for e in w.log)
    res.update(events=len(w.log), kinds=dict(kinds),
      find_calls={str(k):v for k,v in calls.items()}, find_nonempty={str(k):v for k,v in nonempty.items()}, find_items={str(k):v for k,v in items.items()},
      bands={str(k):v for k,v in bands.items()}, found_claims=dict(FOUNDN),
      verbs=dict(Counter(a.verb for a in d.resolved)),
      census={k:{kk:(dict(vv) if isinstance(vv,Counter) else vv) for kk,vv in v.items()} for k,v in rec.items()},
      hash=w.content_hash())
except Exception:
    res['post_error']=traceback.format_exc()
json.dump(res,open(out+'.json','w'),indent=1,default=str)
print('done',secs)

import sys, json, time
from collections import Counter
t0=time.time()
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.harness import probes as P
from engine.season.data.fixtures import DEFAULT_FIXTURES, REALM_FIXTURES
seed=0
w=build_realm(seed, None)
build_reads=dict(w.fixtures.reads)
d=SeasonDriver(w)
ch=P.chooser(w, verbs=resolvable_verbs())
r=d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
reads=dict(w.fixtures.reads)
vals=w.fixtures._v
def off(v):
    if v is None or v is False: return True
    if isinstance(v,(int,float)) and not isinstance(v,bool) and v==0: return True
    if isinstance(v,str) and v in ('off','none','draw'): return True
    if isinstance(v,(list,tuple,dict,set,frozenset)) and len(v)==0: return True
    return False
out=dict(n_keys=len(vals), season=dict((k,v) for k,v in r.items() if k!='endings' and k!='near'),
  unread=[k for k in vals if reads.get(k,0)==0],
  off=[(k,repr(vals[k])[:40],reads.get(k,0)-build_reads.get(k,0),build_reads.get(k,0)) for k in vals if off(vals[k])],
  diff_realm=[(k,repr(DEFAULT_FIXTURES._v.get(k))[:30],repr(vals[k])[:30]) for k in vals if repr(DEFAULT_FIXTURES._v.get(k))!=repr(vals[k])],
  secs=time.time()-t0, events=len(w.log))
json.dump(out,open('/tmp/claude-0/s/820534643000/scratchpad/o8w/fx_reads.json','w'),indent=0,default=str)
print(len(vals), 'unread', len(out['unread']), 'off', len(out['off']), 'events', len(w.log), r['acts'], out['secs'])

"""One seeded realm season: hand-off traffic across subsystems (module entries, providers, event kinds, verbs)."""
import sys, json, dataclasses, collections, pickle
from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.harness import probes as P
from engine.season import manifest
from engine.season.manifest import providers as PV
from engine.substrate import composition as _C
_orig_req=_C.require
qcalls=__import__('collections').Counter()
def _req(role, _o=_orig_req):
    fn=_o(role)
    if not callable(fn): return fn
    import functools
    @functools.wraps(fn)
    def w(*a, _fn=fn, _r=role, **k):
        qcalls['req:'+_r]+=1
        return _fn(*a, **k)
    return w
_C.require=_req
seed=int(sys.argv[1]) if len(sys.argv)>1 else 0
w=build_realm(seed, None)
d=SeasonDriver(w)
calls=Counter()
for role, ent in list(manifest.MODULE_ENTRIES.items()):
    fn=ent.fn
    def wrap(*a, _fn=fn, _r=role, **k):
        calls['entry:'+_r]+=1
        return _fn(*a, **k)
    try:
        manifest.MODULE_ENTRIES[role]=dataclasses.replace(ent, fn=wrap)
    except Exception as e:
        object.__setattr__(ent,'fn',wrap)
for key, fn in list(PV.PROVIDERS.items()):
    def wrapp(*a, _fn=fn, _k=key, **k):
        calls['provider:'+':'.join(_k)]+=1
        return _fn(*a, **k)
    PV.PROVIDERS[key]=wrapp
ch=P.chooser(w, verbs=resolvable_verbs())
r=d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
kinds=Counter(e.kind for e in w.log)
verbs=Counter(a.verb for a in d.resolved) if hasattr(d,'resolved') else {}
out=dict(seed=seed, season={k:v for k,v in r.items() if k not in('endings','near')}, endings=str(r.get('endings'))[:300], near=str(r.get('near'))[:300],
         calls=dict(calls), qcalls=dict(qcalls), kinds=dict(kinds), verbs=dict(verbs), persons=len(w.persons))
json.dump(out, open(f'/tmp/claude-0/s/820534643000/scratchpad/o8w/traffic2_{seed}.json','w'), indent=0, default=str)
print('done', r['acts'], len(w.log), dict(calls))

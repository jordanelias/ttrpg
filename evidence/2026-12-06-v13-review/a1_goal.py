import sys, json
from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.boot.chooser import chooser
arm=sys.argv[1]
w=build_realm(0,None)
if arm=='duty0': w.fixtures=w.fixtures.sweep('duty_weight',0.0)
if arm=='aim1': w.fixtures=w.fixtures.sweep('aim_gain',1.0)
d=SeasonDriver(w); ch=chooser(w,verbs=resolvable_verbs())
d.season(ch,question=None,contest_max_depth=w.fixtures.get('contest_max_depth'))
key=lambda a:(a.actor,a.verb,str((a.payload or {}).get('subject')) if isinstance(a.payload,dict) else None)
json.dump([list(key(a)) for a in d.resolved],open(f'{sys.argv[2]}','w'))
print(arm,len(d.resolved),Counter(a.verb for a in d.resolved).most_common(6))

import sys
from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.boot.chooser import chooser
from engine.season.data import tensions as T
seed=int(sys.argv[1]); tn=sys.argv[2]=='1'
w=build_realm(seed,None,tensions=tn)
print('seed',seed,'tensions',tn,'card:',[g for g in w.__dict__ if 'tension' in g.lower()][:3])
goals=[g for g in getattr(w,'goals',{}).values()] if isinstance(getattr(w,'goals',None),dict) else getattr(w,'goals',[])
tg=[g for g in goals if 'tension' in getattr(g,'id','')]
print('n goals',len(goals),'tension goals',[g.id for g in tg])
d=SeasonDriver(w); ch=chooser(w,verbs=resolvable_verbs())
d.season(ch,question=None,contest_max_depth=w.fixtures.get('contest_max_depth'))
print('acts',len(d.resolved),Counter(a.verb for a in d.resolved).most_common(8))
print('hash',w.content_hash())

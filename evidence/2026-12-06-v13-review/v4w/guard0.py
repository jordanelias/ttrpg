import sys
from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.boot.chooser import chooser
w=build_realm(0,None); d=SeasonDriver(w)
c=Counter(); nz=Counter()
def watch(p,q,ranked,terms,sampled):
    if 'guard' in p.id:
        c['delibs']+=1; c['cands']+=len(ranked)
        n=sum(1 for t in terms if any(x!=0.0 for x in t)); nz['nonzero_cands']+=n
        if n: nz['delibs_with_nonzero']+=1
ch=chooser(w,verbs=resolvable_verbs(),watch=watch)
d.season(ch,question=None,contest_max_depth=w.fixtures.get('contest_max_depth'))
print(dict(c),dict(nz))

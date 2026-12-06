import sys, json
from collections import Counter, defaultdict
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.boot.chooser import chooser
seed=int(sys.argv[1]); n=int(sys.argv[2])
GOV={'issue','comply','evade / defy','construe','succeed','confer','establish','revoke','requisition','dispatch','convene','petition','retain','conspire','declare','open_case','determine','pardon','carry','oblige','covenant'}
w=build_realm(seed,None); d=SeasonDriver(w)
rows=[]
def watch(p,q,ranked,terms,sampled):
    top=ranked[0] if ranked else None
    tt=terms[0] if terms else None
    seen=set()
    for i,(c,t) in enumerate(zip(ranked,terms)):
        if c.verb in GOV and c.verb not in seen:
            seen.add(c.verb)
            rows.append(dict(t=w.tick,p=p.id,src=q.source,verb=c.verb,subj=c.subject,rank=i,n=len(ranked),terms=[round(x,3) for x in t],
                             top=(top.verb,top.subject,[round(x,3) for x in tt]),chosen=sampled[0].verb if sampled else None))
ch=chooser(w,verbs=resolvable_verbs(),watch=watch)
for s in range(n):
    d.season(ch,question=None,contest_max_depth=w.fixtures.get('contest_max_depth'))
json.dump(rows,open(sys.argv[3],'w'),default=str)
print('done',len(rows))

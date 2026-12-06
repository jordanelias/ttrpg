import sys, json
from collections import Counter
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.harness import populated as POP
from engine.season.harness import probes as P
from engine.season.harness.populated import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
seed=int(sys.argv[1]); seasons=int(sys.argv[2]); out=sys.argv[3]
w=build_realm(seed)
d=SeasonDriver(w); ch=P.chooser(w, verbs=resolvable_verbs())
rec=[]
for s in range(seasons):
    d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    kinds=Counter(e.kind for e in w.log)
    rec.append(dict(season=s, events=len(w.log), kinds=dict(kinds)))
res=dict(seed=seed,seasons=seasons,rec=rec)
verbs=Counter(a.verb for a in d.resolved)
res['resolved_verbs']=dict(verbs)
res['claim_sources']=dict(Counter(c.source for p in w.persons.values() for c in p.ledger))
res['claims_total']=sum(len(p.ledger) for p in w.persons.values())
res['persons']=len(w.persons)
res['stance_rows']=sum(len(p.stance) for p in w.persons.values())
res['hash']=w.content_hash()
# sample causal chain for tell/finding/argue events
ev={e.id:e for e in w.log}
def chain(e,depth=0,maxd=8):
    out=[]
    cur=e
    while cur is not None and depth<maxd:
        out.append((cur.kind,getattr(cur,'subject',None)))
        cs=[c for c in (cur.causes or []) if c in ev]
        cur=ev[cs[0]] if cs else None; depth+=1
    return out
samples={}
for k in ('news.told','finding.made','argument.won','pursuit.moved','confidence.broken','conclusion.reached'):
    es=[e for e in w.log if e.kind==k]
    if es: samples[k]=dict(n=len(es), chain=chain(es[-1]))
res['samples']=samples
json.dump(res,open(out,'w'),indent=1,default=str)
print('done')

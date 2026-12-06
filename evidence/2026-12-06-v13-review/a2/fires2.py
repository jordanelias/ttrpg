import sys, json, pickle
from collections import Counter, defaultdict
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.harness import probes as P
from engine.season.harness.populated import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
seed=int(sys.argv[1]); seasons=int(sys.argv[2]); out=sys.argv[3]
w=build_realm(seed)
d=SeasonDriver(w); ch=P.chooser(w, verbs=resolvable_verbs())
for s in range(seasons):
    d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
res={}
ev={e.id:e for e in w.log}
res['events']=len(w.log)
# refusal reasons
ref=defaultdict(Counter)
for e in w.log:
    if e.kind.endswith('.refused'):
        ref[e.kind][str(e.ending)[:140]]+=1
res['refusals']={k:dict(v.most_common(6)) for k,v in ref.items()}
# per person verb mix (resolved acts)
mix=defaultdict(Counter)
for a in d.resolved: mix[a.actor][a.verb]+=1
res['actors']=len(mix); res['persons']=len(w.persons)
tops=Counter()
for pid,c in mix.items(): tops[c.most_common(1)[0][0]]+=1
res['top_verb_by_person']=dict(tops)
import math
def ent(c):
    n=sum(c.values()); return -sum(v/n*math.log(v/n) for v in c.values())
res['mean_entropy']=sum(ent(c) for c in mix.values())/max(1,len(mix))
# depth of causal chains
depth={}
def dep(e):
    if e.id in depth: return depth[e.id]
    ds=[dep(ev[c])+1 for c in (e.causes or []) if c in ev]
    depth[e.id]=max(ds) if ds else 0
    return depth[e.id]
for e in w.log: dep(e)
res['depth_hist']=dict(Counter(depth.values()))
# longest chain story
longest=max(w.log,key=lambda e:depth[e.id])
chain=[];cur=longest
while cur is not None:
    chain.append((cur.kind,str(getattr(cur,'actor',None)),str(cur.subject if hasattr(cur,'subject') else None)))
    cs=[c for c in (cur.causes or []) if c in ev]
    cur=ev[cs[0]] if cs else None
res['longest_chain']=chain[::-1]
# stance / memory
res['stance_rows']=sum(len(p.stance) for p in w.persons.values())
res['stance_kinds']=dict(Counter(e.kind for e in w.log if 'stance' in e.kind or 'scruple' in e.kind or 'grudge' in e.kind or 'forgiv' in e.kind))
res['claims_by_source']=dict(Counter(c.source for p in w.persons.values() for c in p.ledger))
# told-by chain length
res['chain_len']=dict(Counter(len(c.chain) for p in w.persons.values() for c in p.ledger if c.source=='told_by'))
# tell/lie acts: who, what
tl=[a for a in d.resolved if a.verb in('tell','lie')]
res['tells']=[(a.actor,a.verb,str(a.payload)[:100]) for a in tl[:12]]
# findings
res['finding_kinds']=dict(Counter(e.kind for e in w.log if e.kind.startswith(('finding','conclusion','confession'))))
res['finding_degree']={str(k):v for k,v in Counter((e.kind,e.degree) for e in w.log if e.kind.startswith(('finding','conclusion','confession'))).most_common(12)}
json.dump(res,open(out,'w'),indent=1,default=str)
print('done')

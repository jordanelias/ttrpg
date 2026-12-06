import sys, time, json, pickle
from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.boot.chooser import chooser
from engine.season.queries import world_q
seed=int(sys.argv[1]); n=int(sys.argv[2]); out=sys.argv[3]
t0=time.time()
from engine.season.data.fixtures import REALM_FIXTURES
import os
fx=REALM_FIXTURES
for kv in os.environ.get("SWEEP","").split(","):
    if kv:
        k,v=kv.split("=",1); fx=fx.sweep(k,eval(v))
w=build_realm(seed,None,fixtures=fx); d=SeasonDriver(w)
print("sweep",os.environ.get("SWEEP"),flush=True)
rec=[]
def watch(p,q,ranked,terms,sampled):
    top=[]
    for c,t in list(zip(ranked,terms))[:6]:
        top.append((c.verb,c.subject,{k:v for k,v in (c.operands or {}).items() if isinstance(v,(str,int,float))} ,[round(x,3) for x in t]))
    pos={}
    for i,c in enumerate(ranked):
        pos.setdefault(c.verb,i)
    rec.append(dict(t=w.tick,p=p.id,src=q.source,about=q.about,n=len(ranked),top=top,
                    chosen=(sampled[0].verb,sampled[0].subject,{k:v for k,v in (sampled[0].operands or {}).items() if isinstance(v,(str,int,float))}) if sampled else None,
                    pos=pos))
ch=chooser(w,verbs=resolvable_verbs(),watch=watch)
print('built',round(time.time()-t0,1),flush=True)
for s in range(n):
    d.season(ch,question=None,contest_max_depth=w.fixtures.get('contest_max_depth'))
    print('season',s,'t',round(time.time()-t0,1),'acts',len(d.resolved),flush=True)
acts=[dict(id=a.id,actor=a.actor,verb=a.verb,payload={k:v for k,v in (a.payload or {}).items() if isinstance(v,(str,int,float))} if isinstance(a.payload,dict) else None) for a in w.acts.values()] if isinstance(w.acts,dict) else [dict(id=a.id,actor=a.actor,verb=a.verb,payload={k:v for k,v in (a.payload or {}).items() if isinstance(v,(str,int,float))} if isinstance(a.payload,dict) else None) for a in w.acts]
resolved=[a.id for a in d.resolved]
from engine.season.state.attribution import causing_act
ev=[]
for e in w.log:
    if e.kind=='claim.deposited': continue
    a=causing_act(w,e)
    ev.append((e.id,e.kind,getattr(e,'degree',None),a.id if a else None,a.verb if a else None, a.actor if a else None))
# strands
try:
    fl=world_q.flows_in(w)
    strands=[]
    for s_ in fl.strands:
        strands.append(dict(id=s_.id,rung=s_.rung,parties=list(s_.parties) if s_.parties else [],moves=[m.event for m in s_.moves]))
except Exception as ex:
    strands=str(ex)
json.dump(dict(rec=rec,acts=acts,resolved=resolved,ev=ev,strands=strands),open(out,'w'),default=str)
print('done',round(time.time()-t0,1),flush=True)

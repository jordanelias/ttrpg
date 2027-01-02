"""Plays one world and pickles it with every deliberation's question list. argv: seed seasons out"""
import sys,time,pickle
from engine.season.harness import populated as H
from engine.season.queries import world_q
from engine.season.loop import deliberate as D, driver as DR
import engine.season.decision as dec
seed,n,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
rec=[]; qf=world_q.questions_for; asm=dec.assemble
def q2(w,p,since=None,_f=qf):
    r=_f(w,p,since)
    if not p.is_cohort: rec.append((w.tick,p.id,[(q.source,q.about,tuple(q.asked_about()),tuple(getattr(q,'occasions',()))) for q in r]))
    return r
import gc
for n_,m in list(sys.modules.items()):
    if n_=='__main__': continue
    for k,v in list(getattr(m,'__dict__',{}).items()):
        if v is qf: setattr(m,k,q2)
t=time.time(); seasons=[]
def on(w):
    seasons.append(time.time()-t); print(w.tick,round(seasons[-1]),len(w.log),flush=True)
w=H.build_realm(seed)
start={p.id:(list(p.ledger),list(p.tenures)) for p in w.persons.values()}
n and H.run(n,seed,w=w,on_season=on)
sys.setrecursionlimit(100000)

import types
class PK(pickle.Pickler):
    def reducer_override(self,o):
        if isinstance(o,types.FunctionType) and '<' in o.__qualname__: return (eval,("dict",))
        return NotImplemented
with open(out,'wb') as f: PK(f).dump((w,rec,start))
print('saved',len(rec))

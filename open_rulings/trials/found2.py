import sys,json; sys.path.insert(0,__import__('os').environ.get('VTREE','.'))
from engine.season.harness import play_surface as PS
from engine.season.loop import effects_founding as F, resolve as R, driver as D
from engine.season.queries import world_q as Q
from engine.season.data.verbs import VERB_TABLE
oc=F._cost
def cost(w,rec,plan,res,verb,**k):
    x=oc(w,rec,plan,res,verb,**k); at=rec.subject_matter['at']; print('  _cost',rec.id,verb,'stores',dict(w.rungs[at].stores),'->',None if x is None else x[1:],flush=True); return x
F._cost=cost
of=R.resolve
def res(self,token,acts,*a,**k):
    ev=of(self,token,acts,*a,**k)
    for e in ev:
        x=self.act_of.get(e.id)
        if x is not None and x.actor=='p_npc_020': print('  day',self.day,x.verb,x.payload,'form',repr(x.form),'->',e.kind,e.degree,[(str(o.predicate),o.value) for o in e.observed],'under way',self.w.persons['p_npc_020'].under_way,flush=True)
    if self.day>=3: raise SystemExit
    return ev
D.SeasonDriver.resolve=res
class Pipe:
    def write(s,t): s.last=json.loads(t)
    def flush(s): pass
    def readline(s):
        if 'approach' in s.last: return '{"answer":"no"}\n'
        rows=s.last['offer']['rows']; i=next(r['index'] for r in rows if r['candidate']['verb']=='found'); print(rows[i]); return json.dumps({"pick":[i]})+'\n'
p=Pipe(); PS.serve(0,1,['p_npc_020'],rin=p,wout=p)

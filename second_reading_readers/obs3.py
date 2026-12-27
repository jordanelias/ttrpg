import sys,json; sys.path.append("/tmp/claude-0/s/442496415335/scratchpad/pylib"); sys.setrecursionlimit(100000); repo,tag,seed,part=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4]; sys.path.insert(0,repo)
from engine.season.harness import port_oracle as O
from engine.season.loop.driver import SeasonDriver
f=open(f"/tmp/claude-0/s/442496415335/scratchpad/out/obs_{tag}_{seed}_{part}.jsonl","w")
o1,o2=SeasonDriver.resolve,SeasonDriver.season
def resolve(self,token,acts,*a,**k):
    for x in acts: f.write(json.dumps([self.w.tick,self.lap,self.day,x.actor,x.verb,x.id,str(sorted((x.payload or {}).items(),key=str)),str(getattr(x,"form",None))])+"\n")
    return o1(self,token,acts,*a,**k)
def season(self,*a,**k):
    r=o2(self,*a,**k); print(tag,seed,part,"tick",self.w.tick,r["hash"],"acts",r["acts"],flush=True); f.flush(); (__import__("cloudpickle").dump(self.w,open(f"/tmp/claude-0/s/442496415335/scratchpad/out/obs_{tag}_{seed}_{part}_{self.w.tick}.pkl","wb")) if self.w.tick==2 else None); return r
SeasonDriver.resolve=resolve; SeasonDriver.season=season
O.slice2(seed) if part=="run" else O.surface(seed)

"""usage: obs.py REPO TAG SEED run|surface N : hash after each season, plain or with the offers recorded."""
import sys; repo,tag,seed,part,n=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4],int(sys.argv[5]); sys.path.insert(0,repo)
from engine.season.harness import port_oracle as O
from engine.season.loop.driver import SeasonDriver
orig=SeasonDriver.season
def season(self,*a,**k):
    r=orig(self,*a,**k); print(tag,seed,part,"tick",self.w.tick,r["hash"],"acts",r["acts"],flush=True); return r
SeasonDriver.season=season; O.SEASONS=n
O.slice2(seed) if part=="run" else O.surface(seed)

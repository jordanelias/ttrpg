# R2: is the threadwork oracle's draw the SAME engine as the season's? Exact band probabilities:
#  (a) discrete: roll_pool's face rule convolved exactly (no sampling), bands by degree_from_net
#  (b) the one sampler's closed form: sigma_leverage.band_odds (Normal(0.4N, 0.8 sqrt N))
#  (c) sampled roll_pool and continuous_engine_sample through the real functions, n=20000, as a check the closed forms are the code's.
import sys; sys.path.insert(0,'/home/user/ttrpg')
from engine.dice_engine import dice_engine as D
from engine.dice_engine import sigma_leverage as S
from engine.dice_engine.draw import seeded
import collections
FACE=D.FACE_NET
def disc(pool):
    dist={0:1.0}
    for _ in range(pool):
        nd=collections.defaultdict(float)
        for n,p in dist.items():
            for f,v in FACE.items(): nd[n+v]+=p/10
        dist=nd
    return dist
def bands_disc(pool,ob):
    out=collections.Counter()
    for n,p in disc(pool).items(): out[D.degree_label(n,ob)]+=p
    return tuple(out[k] for k in ("Failure","Partial","Success","Overwhelming"))
print("pool ob | discrete exact F/P/S/O | closed-form(one sampler) F/P/S/O | max abs diff")
rows=[]
for pool in (7,10,15,21):
    for ob in (1,2,3,5,8):
        a=bands_disc(pool,ob); b=S.band_odds(pool,ob)
        dmax=max(abs(x-y) for x,y in zip(a,b))
        rows.append(dmax)
        print("%2d %2d | %s | %s | %.3f"%(pool,ob," ".join("%.3f"%x for x in a)," ".join("%.3f"%x for x in b),dmax))
print("max over grid: %.3f"%max(rows))
# sampled check that the code paths are what the closed forms say (pool 15, ob 5)
import inspect
print("draw.seeded signature:", inspect.signature(seeded))

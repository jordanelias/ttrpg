# R2 check: the two real code paths, sampled (n=20000), at pool 15 / Ob 5 and pool 7 / Ob 3.
import sys, hashlib, collections; sys.path.insert(0,'/home/user/ttrpg')
from engine.dice_engine import dice_engine as D
from engine.dice_engine.draw import Draw
def rng(*k): return Draw(hashlib.blake2b("|".join(map(str,k)).encode(),digest_size=8).hexdigest())
N=20000
for pool,ob in ((15,5),(7,3)):
    a=collections.Counter(D.degree_label(D.roll_pool(pool,rng=rng("d",pool,i)).net,ob) for i in range(N))
    b=collections.Counter(D.degree_label(D.continuous_engine_sample(pool,rng=rng("c",pool,i)),ob) for i in range(N))
    f=lambda c:" ".join("%.3f"%(c[k]/N) for k in ("Failure","Partial","Success","Overwhelming"))
    print("pool %d ob %d | roll_pool sampled %s | continuous_engine_sample sampled %s  (2-sigma band at p~.4: +-%.3f)"%(pool,ob,f(a),f(b),2*(0.24/N)**.5))

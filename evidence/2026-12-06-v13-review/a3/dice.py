import sys
sys.path.insert(0,'/home/user/ttrpg')
from engine.dice_engine import sigma_leverage as SL, dice_engine as DE, draw
from modules.combat import core
import collections
N=20000
def emp(pool, ob, ns):
    c=collections.Counter()
    for i in range(N):
        deg,_=core.resolve(pool, ns, draw.seeded(draw.H2("d",i)), ob)
        c[deg]+=1
    return c
print("closed form F,P,S,O vs empirical (core.resolve), N=",N)
for pool,ob,ns in [(3,3,0),(3,3,0.5),(3,3,1.0),(3,3,3.0),(3,3,-1.0),(6,3,0),(6,6,0),(1.5,3,0),(0.5,2,0),(0,2,0)]:
    cf=SL.band_odds(pool,ob,SL.net_boost(ns,pool))
    c=emp(pool,ob,ns)
    print(pool,ob,ns,"closed",[round(x,3) for x in cf],"emp",{k:round(v/N,3) for k,v in sorted(c.items())})
print("monotone in leverage (P(success or better)) pool 3 ob 3:")
print([ (ns, round(1-SL.band_odds(3,3,SL.net_boost(ns,3))[0],3)) for ns in (-3,-1.5,-1,-0.5,0,0.5,1,1.5,2,3,6)])
print("soft-cap: net_boost saturates:",[ (ns, round(SL.net_boost(ns,3),3)) for ns in (0.5,1,1.5,3,10)])
print("monotone in pool at ob 3, ns0:",[(p, round(1-SL.band_odds(p,3,0)[0],3)) for p in (0.5,1,2,3,4,6,10)])
print("monotone in ob at pool 3:",[(o, round(1-SL.band_odds(3,o,0)[0],3)) for o in (1,2,3,4,5,6,8,10)])
print("p_success mu-shift: advantage leaves ob untouched? eff_ob display only:", SL.eff_ob(3,3,1.0))
print("top band at pool3 ob3 ns0:",SL.band_odds(3,3,0)[3], "pool 2 ob 6:",SL.band_odds(2,6,0))

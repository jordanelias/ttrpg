import sys, collections, statistics as S
sys.path.insert(0,'/home/user/ttrpg')
from modules.combat import core
from engine.dice_engine.sigma_leverage import levels_to_net_sigma, band_odds
from engine.dice_engine.draw import seeded, H2
from engine.dice_engine.dice_engine import degree_from_net
for lv in ((),('minor',)):
    ns=levels_to_net_sigma([],list(lv))
    for ob in (3.0,2.0,1.0):
        nets=[]; degs=collections.Counter()
        for i in range(4000):
            dg,net=core.resolve(8,ns,seeded(H2("m2",i)),ob); nets.append(net); degs[dg]+=1
        print("levels_against",lv,"net_sigma",round(ns,3),"ob",ob,"net mean/sd",round(S.mean(nets),3),round(S.pstdev(nets),3),"degrees",dict(degs))
import inspect
print(inspect.getsource(core.resolve)[:1500])

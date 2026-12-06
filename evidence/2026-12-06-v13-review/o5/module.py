import sys, time, collections, statistics as S
sys.path.insert(0,'/home/user/ttrpg')
from types import SimpleNamespace
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver
import engine.season.seam.wrappers.combat as CW
from engine.season.loop import effects_combat as EC
from engine.dice_engine.draw import seeded, H2
from engine.substrate import composition
w=build_realm(0)
d=SeasonDriver(w)   # registers entries
pids=sorted(w.persons)
# (a) what the season hands the module
inps=[CW.combat_input(w,[pids[i],pids[i+1]],'fight',context='war') for i in range(0,40,2)]
print("traditions",collections.Counter(i.traditions for i in inps),"techniques",collections.Counter(i.techniques for i in inps),"axes",collections.Counter(i.axes for i in inps),"disp",collections.Counter(i.dispositions for i in inps))
print("terms",collections.Counter(i.terms for i in inps),"opposition_rate",collections.Counter(i.opposition_rate for i in inps))
print("scores",collections.Counter(s for i in inps for s in i.scores),"addends",collections.Counter(s for i in inps for s in i.addends))
print("kits",collections.Counter(k for i in inps for k in i.kits))
dec=[x for i in inps for x in i.decisiveness]; print("decisiveness min/mean/max",round(min(dec),3),round(S.mean(dec),3),round(max(dec),3))
print("carried",collections.Counter(c for i in inps for c in i.carried))
print("mortal ops sample",inps[0].mortal[0][:4])
# (b) war fights: felled-and-spared ending
fight=composition.require("combat.fight")
a,b=pids[0],pids[1]
inp=CW.combat_input(w,[a,b],'fight',context='war')
tal=collections.Counter(); spared_end=collections.Counter()
for i in range(400):
    got=fight(inp, seeded(H2("o5war",i)))
    ws={pid:CW._wound_state(got.wounds.get(pid),got.mortal.get(pid)) for pid in (a,b)}
    res=SimpleNamespace(result=dict(wound_state=ws,surrender=None if got.surrender is None else dict(by=got.surrender.by)))
    end=EC.fight_ending(w,(a,b),res,None)
    felled_tr={pid:got.wounds[pid].felled for pid in (a,b)}
    spared=[pid for pid in (a,b) if felled_tr[pid] and pid in got.mortal and not got.mortal[pid].mortal]
    if spared:
        tal['spared_scene']+=1; spared_end[end]+=1
    if any(felled_tr.values()): tal['tracker_felled_scene']+=1
    if got.surrender: tal['yield']+=1
print("war fights 400:",dict(tal))
print("ending tuples on spared scenes (top):",[(tuple(e for _,e in k),v) for k,v in spared_end.most_common(4)])
# (c) cost of one believed estimate
t=time.time(); 
for i in range(5): CW.fight_estimate(w,a,None,b,'accept',believed=True)
print("believed estimate secs/call",round((time.time()-t)/5,3))

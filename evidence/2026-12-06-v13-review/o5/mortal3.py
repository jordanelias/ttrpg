import sys, collections
sys.path.insert(0,'/home/user/ttrpg')
from types import SimpleNamespace
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver
import engine.season.seam.wrappers.combat as CW
from engine.season.loop import effects_combat as EC
from engine.dice_engine.draw import seeded, H2
from engine.substrate import composition
w=build_realm(0); SeasonDriver(w)
fight=composition.require("combat.fight")
pids=sorted(w.persons); a,b=pids[0],pids[1]
for ctx,verb in (("war","fight"),(None,"accept")):
    tal=collections.Counter(); ends=collections.Counter()
    for i in range(400):
        inp=CW.combat_input(w,[a,b],verb,cause=f"x{i}",context=ctx)
        got=fight(inp, seeded(H2("o5w3"+verb,i)))
        ws={pid:CW._wound_state(got.wounds.get(pid),got.mortal.get(pid)) for pid in (a,b)}
        res=SimpleNamespace(result=dict(wound_state=ws,surrender=None if got.surrender is None else dict(by=got.surrender.by)))
        end=tuple(e for _,e in EC.fight_ending(w,(a,b),res,None))
        ends[end]+=1
        for pid,m in got.mortal.items(): tal[m.degree]+=1
    print(verb,ctx,"terms",inp.terms,"mortal degrees:",dict(tal),"endings:",dict(ends))

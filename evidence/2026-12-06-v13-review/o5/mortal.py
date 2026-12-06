import sys, collections
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver
import engine.season.seam.wrappers.combat as CW
from engine.dice_engine.draw import seeded, H2
from engine.substrate import composition
from engine.season.queries.world_q import mortal_terms
w=build_realm(0); SeasonDriver(w)
fx=w.fixtures
print("mortal_wound_ob",fx.get("mortal_wound_ob"))
pids=sorted(w.persons); a,b=pids[0],pids[1]
for terms in ("death","blood","yield"):
    print(terms, "mortal_terms a:",mortal_terms(w,a,terms,CW.party_end(w.persons[a],fx)))
fight=composition.require("combat.fight")
for ctx,verb in (("war","fight"),(None,"accept"),("crime","fight")):
    inp=CW.combat_input(w,[a,b],verb,context=ctx)
    deg=collections.Counter(); n=0
    for i in range(400):
        got=fight(inp, seeded(H2("o5m"+str(ctx),i)))
        for pid,m in got.mortal.items(): deg[m.degree]+=1
    print(verb,ctx,"terms",inp.terms,"mortal degrees over felled parties:",dict(deg))
# realm-wide: mortal pool/ob distribution at death terms
import statistics as S
pools=[]; 
for pid in pids:
    p,o=mortal_terms(w,pid,"death",CW.party_end(w.persons[pid],fx)); pools.append((p,o))
print("death-terms mortal (pool,ob) over realm:",collections.Counter(pools).most_common(6))

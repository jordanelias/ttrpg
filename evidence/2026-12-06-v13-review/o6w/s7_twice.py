# S7: two consecutive marches from the same seat on the same target (shipped realm): what the first field eats, what the second fields.
import sys, importlib
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q
from engine.season.tests.test_march import _fold_one, _march_act, _weigh
from engine.season.tests import test_cr_24_winner_casualties as T
mb=importlib.import_module("modules.mass_battle.massbattle"); real=mb.resolve_field; cap={}
def tap(inp,*a,**k):
    cap["troops"]=(k.get("troops_a"),k.get("troops_b")); o=real(inp,*a,**k); cap["o"]=o; return o
mb.resolve_field=tap
w=build_realm(0)
_weigh(w,T.MARCHERS,6); _weigh(w, world_q.mustered(w,"set_s_036","fac_church_of_solmund"), 2)
for i in (1,2):
    g=(w.rungs["terr_T1"].stores or {}).get("grain"), (w.rungs["terr_T9"].stores or {}).get("grain")
    cap.clear()
    if i==2: w.tick += 1
    ev=_fold_one(w,_march_act(T.ACTOR,"set_s_036",T.SEAT,f"m{i}"))
    for e in ev: w.log.append(e)
    o=cap.get("o")
    print(f"field {i}: grain before (T1,T9)={g} troops_fed={cap.get('troops')} ->",[e.kind for e in ev if not e.kind.startswith(("scar","claim"))][:6],
          None if o is None or isinstance(o,dict) else (o.ended,o.attacker.share,o.defender.share), "grain after", (w.rungs['terr_T1'].stores or {}).get('grain'), (w.rungs['terr_T9'].stores or {}).get('grain'))

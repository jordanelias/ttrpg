import sys, importlib
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q
from engine.season.tests.test_march import _fold_one, _march_act, _weigh
from engine.season.tests import test_cr_24_winner_casualties as T
mb=importlib.import_module("modules.mass_battle.massbattle")
real=mb.resolve_field
cap={}
def tap(inp,*a,**k):
    cap["kw"]={kk:v for kk,v in k.items() if kk in ("troops_a","troops_b")}
    cap['inp']=inp; return real(inp,*a,**k)
# the registrar caches the entry at driver construction, so patch the module attr before the driver is built (fold_one builds it)
mb.resolve_field=tap
for wa,wd in [(6,2),(20,2),(2,6)]:
    w=build_realm(0)
    _weigh(w,T.MARCHERS,wa); _weigh(w, world_q.mustered(w,"set_s_036","fac_church_of_solmund"), wd)
    w.fixtures=w.fixtures.sweep("field_units","person")
    cap.clear()
    ev=_fold_one(w,_march_act(T.ACTOR,"set_s_036",T.SEAT),contest_max_depth=2)
    i=cap.get('inp')
    print(wa,wd,[e.kind for e in ev], None if i is None else ("weights",[sum(x) for x in i.weights],[len(x) for x in i.weights],"fort",i.fort_level,"terr",i.territory,"stances",i.stances,"kw",cap.get("kw")))
print("--- rich treasuries (every rung's grain store = 10**7) ---")
for wa,wd in [(6,2),(20,2),(2,6),(6,6)]:
    w=build_realm(0)
    for r in w.rungs.values():
        if r.stores is not None and "grain" in r.stores: r.stores["grain"]=10**7
    _weigh(w,T.MARCHERS,wa); _weigh(w, world_q.mustered(w,"set_s_036","fac_church_of_solmund"), wd)
    w.fixtures=w.fixtures.sweep("field_units","person")
    cap.clear()
    ev=_fold_one(w,_march_act(T.ACTOR,"set_s_036",T.SEAT),contest_max_depth=2)
    print(wa,wd,[e.kind for e in ev],cap.get("kw"))

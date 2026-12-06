# S1: isolate the 8v8 cause. build_realm(0) once, deepcopy per arm, fold ONE march (test_cr_24's Crown marshal on set_s_036),
# tapping the provider's _fed (treasuries, per-side provision input/output) and the module's troops_a/b.
import sys, copy, time, importlib, pickle, os
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q
from engine.season.tests.test_march import _fold_one, _march_act, _weigh
from engine.season.tests import test_cr_24_winner_casualties as T
import engine.season.seam.wrappers.mass_battle as W
mb=importlib.import_module("modules.mass_battle.massbattle")
cap={}
real_rf=mb.resolve_field
def tap_rf(inp,*a,**k):
    cap["troops"]=(k.get("troops_a"),k.get("troops_b")); cap["w"]=[sum(x) for x in inp.weights]; cap["n"]=[len(x) for x in inp.weights]
    cap["stances"]=inp.stances; cap["fort"]=inp.fort_level; cap["terr"]=inp.territory; cap["units"]=inp.units; cap["bouts"]=inp.max_bouts
    o=real_rf(inp,*a,**k); cap["out"]=o; return o
mb.resolve_field=tap_rf
real_pi=W.provision_input
def tap_pi(w, weight, treasury, eaten=()):
    p=real_pi(w,weight,treasury,eaten)
    cap.setdefault("pi",[]).append(dict(weight=weight,treasury=treasury,eaten=eaten,grain=dict(p.stores).get("grain"),ration=p.ration,on=p.on))
    return p
W.provision_input=tap_pi
PK="/tmp/claude-0/s/820534643000/scratchpad/o6w/realm0.pkl"
t=time.time()
base=build_realm(0)
print("realm built %.0fs"%(time.time()-t)); sys.stdout.flush()
TGT="set_s_036"
def run(label, wa, wd, arm=None):
    w=build_realm(0)
    _weigh(w,T.MARCHERS,wa); _weigh(w, world_q.mustered(w,TGT,"fac_church_of_solmund"), wd)
    if arm: arm(w)
    cap.clear()
    ev=_fold_one(w,_march_act(T.ACTOR,TGT,T.SEAT),contest_max_depth=2)
    o=cap.get("out")
    print(label, f"wa={wa} wd={wd}", [e.kind for e in ev if not e.kind.startswith(("scar","witness"))][:6],
          "| sumW",cap.get("w"),"n",cap.get("n"),"troops_fed",cap.get("troops"),"units",cap.get("units"),"bouts",cap.get("bouts"),"fort",cap.get("fort"),"terr",cap.get("terr"),
          "| prov",[(d["treasury"],d["weight"],d["grain"],d["ration"],d["eaten"]) for d in cap.get("pi",[])],
          "| out", None if o is None or isinstance(o,dict) else (o.ended,o.attacker.share,o.defender.share,o.bouts))
    sys.stdout.flush()
    return w
off=lambda w: setattr(w,"fixtures",w.fixtures.sweep("field_provisioning",False))
def rich(rid):
    def f(w):
        w.rungs[rid].stores["grain"]=10**7
    return f
for wa,wd in [(6,2),(20,2),(2,6)]:
    run("SHIPPED", wa, wd)
for wa,wd in [(6,2),(2,6)]:
    run("CONTROL prov=off", wa, wd, off)

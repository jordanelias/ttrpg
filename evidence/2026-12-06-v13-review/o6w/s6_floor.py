# S6: a march on a settlement whose defending treasury holds no grain (33 of 38 in the shipped realm). Shipped vs provisioning-off control.
import sys, importlib
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q
from engine.season.seam.wrappers.mass_battle import _defender_treasury
from engine.season.loop.sides import sides_of
from engine.season.state.carriers import Act
from engine.season.tests.test_march import _fold_one, _march_act
mb=importlib.import_module("modules.mass_battle.massbattle"); real=mb.resolve_field; cap={}
def tap(inp,*a,**k):
    cap.update(troops=(k.get("troops_a"),k.get("troops_b")), w=[sum(x) for x in inp.weights], n=[len(x) for x in inp.weights]); o=real(inp,*a,**k); cap["o"]=o; return o
mb.resolve_field=tap
ACTOR,SEAT="p_npc_036","off_royal_marshal"
w=build_realm(0)
cands=[]
for rid,r in w.rungs.items():
    if r.kind!="settlement": continue
    d=_defender_treasury(w,rid)
    if d and (w.rungs[d].stores or {}).get("grain"): continue
    cl,subj,rung=sides_of(w, Act(id="x",actor=ACTOR,verb="march",via=SEAT), rid, "a field")
    if not cl or subj is None: continue
    if world_q.mustered(w,rung,subj): cands.append((rid,subj,len(world_q.mustered(w,rung,subj)),len(cl)))
print("grainless-defence targets with defenders:",len(cands),cands[:6])
for rid,subj,nd,na in cands[:4]:
    for prov in (True,False):
        w=build_realm(0); w.fixtures=w.fixtures.sweep("field_provisioning",prov); cap.clear()
        ev=_fold_one(w,_march_act(ACTOR,rid,SEAT,"m_"+rid))
        o=cap.get("o")
        print(rid,"def",subj,"prov",prov,"| sumW",cap.get("w"),"n",cap.get("n"),"troops_fed",cap.get("troops"),"|",[e.kind for e in ev if e.kind.startswith(("field","army","march"))],
              None if o is None or isinstance(o,dict) else (o.ended,o.attacker.share,o.defender.share))
        sys.stdout.flush()

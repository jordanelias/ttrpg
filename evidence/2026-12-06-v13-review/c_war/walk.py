# C-WAR WALK: the war chain on build_realm(0), one link at a time, planting each missing precondition and recording the next break.
# Hand-built acts through the real fold (test_march._fold_one: RESOLVE + ENCOUNTER), events appended to w.log as the driver's S19.5 does.
# arg1: prov = "ship" (field_provisioning as shipped) | "off" (provisioning off: the levy decides), arg2: target faction
import sys, importlib, collections, copy
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q, faction_q, person_q
from engine.season.state.carriers import Act, Claim
from engine.season.state.gate import seat_faction
from engine.season.tests.test_march import _fold_one
PROV=sys.argv[1] if len(sys.argv)>1 else "ship"; TF=sys.argv[2] if len(sys.argv)>2 else "fac_church_of_solmund"
OWN="fac_valorsmark"; KING="p_npc_020"; KSEAT="off_king"
mb=importlib.import_module("modules.mass_battle.massbattle"); real=mb.resolve_field; cap={}
def tap(inp,*a,**k):
    cap["troops"]=(k.get("troops_a"),k.get("troops_b")); cap["n"]=[len(x) for x in inp.weights]; cap["wsum"]=[sum(x) for x in inp.weights]
    o=real(inp,*a,**k); cap["o"]=o; return o
mb.resolve_field=tap
def fold(w,act):
    ev=_fold_one(w,act)
    for e in ev: w.log.append(e)
    return [e.kind for e in ev if not e.kind.startswith(("scar","claim"))]
w=build_realm(0)
if PROV=="off": w.fixtures=w.fixtures.sweep("field_provisioning", False)
K=w.persons[KING]
head=faction_q.head(w,TF) if hasattr(faction_q,"head") else world_q.head(w,TF)
print("STAGE 0 (shipped control): war_targets(king)",world_q.war_targets(w,K,world_q.propositions_heard(w,K)),"opinion_of(king,TF)",round(world_q.opinion_of(w,K,TF),3),"TF head",head, "TF members",faction_q.members(w,TF))
# L1 MOTIVE plant: a grievance against the rival's head (one stance row), L2 KNOWLEDGE plant: a claim naming the rival creed, told by one of its members
def plant_motive(w,v=-10.0):
    w.persons[KING].stance=list(w.persons[KING].stance or [])+[(head,v,1.0)]
def plant_know(w):
    doer=[m for m in faction_q.members(w,TF) if m!=KING][0]
    w.persons[KING].ledger.append(Claim("cw_k1",KING,TF,"creed",TF,0,"told",100,"own",doer=doer))
for lab,fns in (("motive only",[plant_motive]),("knowledge only",[plant_know]),("both",[plant_motive,plant_know])):
    w2=build_realm(0)
    for f in fns: f(w2)
    K2=w2.persons[KING]; h=world_q.propositions_heard(w2,K2)
    print(f"  plant {lab}: heard faction props {[x for x in h if x.startswith('fac_')]} opinion_of {round(world_q.opinion_of(w2,K2,TF),3)} war_targets {world_q.war_targets(w2,K2,h)}")
# smallest motive that opens the gate
for v in (-3.0,-5.0,-8.0,-10.0,-15.0,-25.0):
    w2=build_realm(0); plant_motive(w2,v); plant_know(w2); K2=w2.persons[KING]
    print(f"  grievance valence {v}: opinion_of {round(world_q.opinion_of(w2,K2,TF),3)} war_targets {world_q.war_targets(w2,K2,world_q.propositions_heard(w2,K2))}")
plant_motive(w); plant_know(w)
print("  PLANTED (grievance -10 on head + creed heard): opinion_of", round(world_q.opinion_of(w,K,TF),3), "war_targets", world_q.war_targets(w,K,world_q.propositions_heard(w,K)))
AW=float(sys.argv[3]) if len(sys.argv)>3 else 0
if AW:
    for x in world_q.seat_people_at(w,KSEAT,world_q.march_origin(w,KING)): w.persons[x].weight=int(AW)
    print("  PLANTED attacker weight", AW)
# L5 DECLARATION (hand-built: the decision link is tested by the season run, w1.py)
print("STAGE 5 declare:", fold(w, Act(id="cw_decl", actor=KING, verb="declare", payload={"subject":TF}, via=KSEAT)), "at_war", faction_q.at_war(w,OWN,TF))
WARP=[p for p in w.propositions.values() if p.mood=="WAR"]; print("  WAR props", [(p.id,p.subject,p.value) for p in WARP])
# negative control: an unseated Valorsmark member declares -> refused
print("  N-control (unseated member p_npc_009 via off_king):", fold(copy.deepcopy(w) if False else build_realm(0), Act(id="cw_declN", actor="p_npc_009", verb="declare", payload={"subject":TF}, via=KSEAT)))
# L6 TARGETS
wf=world_q.war_fields(w,K); print("STAGE 6 war_fields(king)",wf)
for t in wf: print("   ",t,"holder",world_q.holder_faction_of(w,t),"defenders",world_q.mustered(w,t,TF))
# L7 CALL TO ARMS: who answers. Sworn men of each Valorsmark war seat, where they are; who the king's own army is
for pid in faction_q.members(w,OWN):
    P=w.persons[pid]; seats=[t.object for t in P.tenures if t.kind=="hold" and t.live and t.object in w.offices]
    if seats: print(f"   valorsmark seated {pid} seats {seats} war_fields {len(world_q.war_fields(w,P))} origin {world_q.march_origin(w,pid)}")
sworn=[t.subject for t in w.tenures if t.kind=="oblige" and t.object==KSEAT and t.live]
print("  king's sworn men", [(s, world_q.place_of(w,s), world_q.faction_holding(w,s)) for s in sworn])
print("  commits to the WAR prop", [(t.subject) for t in w.tenures if t.kind=="commit" and t.live and t.object in {p.id for p in WARP}])
print("  side_in for every person:", collections.Counter(world_q.side_in(w,P,WARP[0].id) for P in w.persons.values()))
o=world_q.march_origin(w,KING); army=world_q.seat_people_at(w,KSEAT,o); print("  king's army at origin",o,army,"weights",[w.persons[x].weight for x in army])
# choose the target with the most defenders (a fought field), else the first
tgt=max(wf,key=lambda t:len(world_q.mustered(w,t,TF))) if wf else None
print("  target", tgt)
if not tgt: sys.exit("NO TARGET: chain breaks at L6")
defs=world_q.mustered(w,tgt,TF)
def snap(w):
    return dict(persons=len(w.persons), body={p:w.persons[p].body for p in army+defs if p in w.persons}, weight={p:w.persons[p].weight for p in army+defs if p in w.persons},
                holder=world_q.holder_faction_of(w,tgt), treas={r:dict(w.rungs[r].stores or {}).get("grain") for r in w.rungs if w.rungs[r].kind in ("territory","duchy","realm") and (w.rungs[r].stores or {}).get("grain")},
                target_stores=dict(w.rungs[tgt].stores or {}),
                stance_vs_own={p:person_q.stance_toward(w.persons[p],OWN) for p in defs}, stance_vs_tf={p:person_q.stance_toward(w.persons[p],TF) for p in army if p in w.persons},
                op_def_own={p:round(world_q.opinion_of(w,w.persons[p],OWN),3) for p in defs}, op_att_tf={p:round(world_q.opinion_of(w,w.persons[p],TF),3) for p in army if not p.startswith("cohort")},
                stance_def_king={p:person_q.stance_toward(w.persons[p],KING) for p in defs},
                king_seats=[t.object for t in w.persons[KING].tenures if t.kind=="hold" and t.live])
b=snap(w); print("BEFORE", b)
# L8-L11 MUSTER, MARCH, SUPPLY, BATTLE
cap.clear(); k1=fold(w, Act(id="cw_m1", actor=KING, verb="march", payload={"subject":tgt}, via=KSEAT))
O=cap.get("o"); print("STAGE 8-11 march 1:", k1, "troops fed", cap.get("troops"), "n units", cap.get("n"), "Σweight", cap.get("wsum"), "outcome", None if O is None or isinstance(O,dict) else (O.ended, getattr(O,'winner',None), O.attacker.share, O.defender.share))
a=snap(w); print("AFTER 1", a)
cap.clear(); w.tick+=1; k2=fold(w, Act(id="cw_m2", actor=KING, verb="march", payload={"subject":tgt}, via=KSEAT))
print("  march 2 (next tick):", k2, "troops fed", cap.get("troops"))
print("AFTER 2", snap(w))
print("  occupying_faction / occupies after field 1+2:", end=" ")
try:
    from engine.season.loop.effects_shared import occupying_faction
    print(occupying_faction(w,tgt))
except Exception as ex: print("n/a",ex)
# L13 ENDING: conquest by seize (King's warrant seat), raze, surrender; peace by release
print("STAGE 13 seize:", fold(w, Act(id="cw_s1", actor=KING, verb="seize", payload={"subject":tgt}, via=KSEAT)), "holder now", world_q.holder_faction_of(w,tgt))
print("  raze:", fold(w, Act(id="cw_rz", actor=KING, verb="raze", payload={"subject":tgt}, via=KSEAT)), "target exists", tgt in w.rungs)
print("  surrender by TF seat-holder:", [ (h, fold(w, Act(id=f"cw_su_{h}", actor=h, verb="surrender", payload={"subject":tgt}, via=s))) for h,s in [(t.subject,t.object) for t in w.tenures if t.kind=="hold" and t.live and t.object in w.offices and seat_faction(w,t.object)==TF][:2]])
mine=[t for t in K.tenures if t.kind=="commit" and t.live and t.object in {p.id for p in WARP}]
print("  release of the king's war commit:", fold(w, Act(id="cw_rel", actor=KING, verb="release", payload={"subject":WARP[0].id}, via=None)), "at_war", faction_q.at_war(w,OWN,TF), "war_fields", world_q.war_fields(w,K))
# L14 MEMORY: the defenders' view of the victor, revenge gate, defection gate
for p in defs:
    if p not in w.persons: print("   ",p,"GONE"); continue
    P=w.persons[p]; h=world_q.propositions_heard(w,P)
    seats=[t.object for t in P.tenures if t.kind=="hold" and t.live and t.object in w.offices]
    print(f"   grievance_creeds(doers=attackers) {world_q.grievance_creeds(w,P,tuple(army))} body.changed claims held {sum(1 for c in P.ledger if 'body' in str(c.predicate))}")
    print(f"   defender {p} seats {seats} stance->OWN {person_q.stance_toward(P,OWN)} stance->KING {person_q.stance_toward(P,KING)} opinion_of(OWN) {round(world_q.opinion_of(w,P,OWN),3)} heard {[x for x in h if x.startswith('fac_')]} war_targets {world_q.war_targets(w,P,h)} joinable-has-OWN {OWN in world_q.joinable(w,P,h+(OWN,))}")
    P.ledger.append(Claim(f"cw_k_{p}",p,OWN,"creed",OWN,0,"told",100,"own",doer=KING))
    h=world_q.propositions_heard(w,P); print(f"      +knowledge of {OWN}: war_targets {world_q.war_targets(w,P,h)} joinable-keeps-OWN {OWN in world_q.joinable(w,P,h)}")
print("events", {k:v for k,v in collections.Counter(e.kind for e in w.log).items() if k.split('.')[0] in ('field','army','march','war','declare','siege','rung','raze','seize','place','tenure','commitment','person','surrender','release')})
print("hash", w.content_hash())

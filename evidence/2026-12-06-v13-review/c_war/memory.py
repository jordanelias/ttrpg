# MEMORY: after the King wins two fields at set_s_036 (prov off, King's army weight 12) and seizes it, then releases the war:
# (1) each beaten defender's score for a revenge `declare` on the victor's creed (score_terms on a synthetic Candidate, before and after),
# (2) whether it can FORM (war_targets with the victor's creed planted as heard), (3) the King-as-loser case (prov off, weight as shipped).
import sys, importlib
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q, faction_q, person_q
from engine.season.state.carriers import Act, Claim, Candidate
from engine.season.decision.choose import score_terms, deliberation_memo, score_total
from engine.season.tests.test_march import _fold_one
TF="fac_church_of_solmund"; OWN="fac_valorsmark"; KING="p_npc_020"
def fold(w,act):
    ev=_fold_one(w,act); [w.log.append(e) for e in ev]; return [e.kind for e in ev if not e.kind.startswith(("scar","claim"))]
def dscore(w,pid,creed):
    P=w.persons[pid]; t=score_terms(P, Candidate(verb="declare", subject=creed), w.fixtures, deliberation_memo(P,w.fixtures)); return [round(x,3) for x in t], round(score_total(t),3)
for arm,aw in (("king wins",12),("king loses",0)):
    w=build_realm(0); w.fixtures=w.fixtures.sweep("field_provisioning", False)
    head=faction_q.head(w,TF); w.persons[KING].stance=list(w.persons[KING].stance)+[(head,-10.0,1.0)]
    if aw:
        for x in world_q.seat_people_at(w,"off_king","set_s_002"): w.persons[x].weight=aw
    defs=world_q.mustered(w,"set_s_036",TF)
    before={p:dscore(w,p,OWN) for p in defs}; kb=dscore(w,KING,TF)
    print(arm, "declare:", fold(w, Act(id="cw_decl", actor=KING, verb="declare", payload={"subject":TF}, via="off_king")))
    for i in (1,2):
        w.tick+=1; print("  march",i, fold(w, Act(id=f"cw_m{i}", actor=KING, verb="march", payload={"subject":"set_s_036"}, via="off_king")))
    if aw: print("  seize", fold(w, Act(id="cw_s", actor=KING, verb="seize", payload={"subject":"set_s_036"}, via="off_king")), "holder", world_q.holder_faction_of(w,"set_s_036"))
    print("  release", fold(w, Act(id="cw_r", actor=KING, verb="release", payload={"subject":"prop:cw_decl"})), "at_war", faction_q.at_war(w,OWN,TF))
    for p in defs:
        P=w.persons[p]; P.ledger.append(Claim(f"k_{p}",p,OWN,"creed",OWN,0,"told",100,"own",doer=KING)); h=world_q.propositions_heard(w,P)
        print(f"  defender {p}: stance->{OWN} {person_q.stance_toward(P,OWN)} opinion {round(world_q.opinion_of(w,P,OWN),3)} | declare-on-victor score before {before[p]} after {dscore(w,p,OWN)} | war_targets(+heard) {world_q.war_targets(w,P,h)}")
    K=w.persons[KING]; print(f"  KING: stance->{TF} {person_q.stance_toward(K,TF)} opinion {round(world_q.opinion_of(w,K,TF),3)} | declare score before {kb} after {dscore(w,KING,TF)} | war_targets {world_q.war_targets(w,K,world_q.propositions_heard(w,K)+(TF,))}")

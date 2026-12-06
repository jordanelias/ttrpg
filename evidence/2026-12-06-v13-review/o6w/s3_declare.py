# S3: who may declare war in the shipped realm, on whom (war_targets), and does a hand-built declare EXECUTE? Which _eff_declare conjunct refuses?
import sys
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q, faction_q
from engine.season.state.gate import seat_faction, may_wage, _seat_grants, MUSTER_ACT
from engine.season.data.rosters import FACTION_BY_PROP
from engine.season.state.carriers import Act
from engine.season.tests.test_march import _fold_one
w=build_realm(0)
rows=[]
for pid,p in w.persons.items():
    for t in p.tenures:
        if t.kind=="hold" and t.live and t.object in w.offices and _seat_grants(w,pid,t.object,MUSTER_ACT):
            own=seat_faction(w,t.object)
            heard=world_q.propositions_heard(w,p)
            wt=world_q.war_targets(w,p,heard)
            ops={f:round(world_q.opinion_of(w,p,f),2) for f in FACTION_BY_PROP if f!=own}
            rows.append((pid,t.object,own,a:=may_wage(w,pid,own), pid in faction_q.members(w,own) if own else None, wt, ops, len([h for h in heard if h in FACTION_BY_PROP])))
print("muster-seat holders:",len(rows))
for r in rows: print(" ",r[0],r[1],"own",r[2],"may_wage",r[3],"member_of_own",r[4],"war_targets",r[5],"heard_faction_props",r[7]); print("     opinion_of",r[6])
sys.stdout.flush()
# EXECUTE: one declare per (holder, rival) with members; record outcome
for pid,seat,own,mw,mem,wt,ops,nh in rows[:6]:
    for tgt in [f for f in FACTION_BY_PROP if f!=own][:2]:
        w2=build_realm(0)
        reasons=dict(own_none=own is None, tgt_is_own=tgt==own, tgt_not_prop=tgt not in w2.propositions, at_war=faction_q.at_war(w2,own,tgt) if own else None,
                     actor_not_member=pid not in faction_q.members(w2,own) if own else None, tgt_no_members=not faction_q.members(w2,tgt), not_may_wage=not may_wage(w2,pid,own))
        ev=_fold_one(w2, Act(id=f"d_{pid}_{tgt}", actor=pid, verb="declare", payload={"subject":tgt}, via=seat))
        print("DECLARE",pid,seat,"->",tgt,[e.kind for e in ev if "declare" in e.kind or "war" in e.kind],"| failing conjuncts",[k for k,v in reasons.items() if v]); sys.stdout.flush()

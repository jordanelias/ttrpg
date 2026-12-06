# CALL TO ARMS by hand: (a) a vassal summoned: King dispatches his sworn man (Duke of Varfell p_npc_052, at set_s_003) to his origin set_s_002;
# the man learns it (WITNESS) and complies; is he then in the King's army? (b) an ally invited: King covenants the WAR to the Duke of Varfell;
# does side_in / war_fields give him the war? (c) control: the King's army with no summons.
import sys, collections
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.season.data.matrix import WriteClass
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.queries import world_q, faction_q
from engine.season.state.carriers import Act
TF="fac_church_of_solmund"; OWN="fac_valorsmark"; KING="p_npc_020"; VASSAL=sys.argv[1] if len(sys.argv)>1 else "p_npc_052"
w=build_realm(0); d=SeasonDriver(w)
d.matter(mint_token(w, WriteClass.MATTER), [])
def res(*acts):
    out=d.resolve(mint_token(w, WriteClass.ACTS), list(acts), contest_max_depth=w.fixtures.get("contest_max_depth")); w.log.extend(out)
    d.witness(mint_token(w, WriteClass.INTERIOR), out); return [e.kind for e in out if not e.kind.startswith(("scar","claim"))]
o=world_q.march_origin(w,KING)
print("control: king's army at", o, world_q.seat_people_at(w,"off_king",o), "vassal at", world_q.place_of(w,VASSAL), "sworn to off_king", any(t.kind=="oblige" and t.object=="off_king" and t.subject==VASSAL and t.live for t in w.tenures))
print("declare:", res(Act(id="cw_decl", actor=KING, verb="declare", payload={"subject":TF}, via="off_king")), "at_war", faction_q.at_war(w,OWN,TF))
W="prop:cw_decl"
print("(a) dispatch:", res(Act(id="cw_d1", actor=KING, verb="dispatch", via="off_king", payload={"subject":VASSAL, "dest":o})))
rid=[r for r in w.records if r.endswith("cw_d1")]
print("   order record", rid, "vassal learned it", any(c.subject in rid for c in w.persons[VASSAL].ledger), "writs_addressed", world_q.writs_addressed(w,w.persons[VASSAL]))
if rid:
    print("   comply:", res(Act(id="cw_c1", actor=VASSAL, verb="comply", payload={"subject":rid[0]})), "vassal now at", world_q.place_of(w,VASSAL))
    print("   king's army now", world_q.seat_people_at(w,"off_king",o))
print("(b) covenant WAR to vassal:", res(Act(id="cw_cov", actor=KING, verb="covenant", via="off_king", payload={"subject":W, "to":VASSAL})))
crid=[r for r in w.records if r.endswith("cw_cov")]
print("   covenant record", crid, "holder", [ (t.subject) for t in w.tenures if t.kind=="hold" and t.live and t.object in crid])
print("   'with' at set_s_002?", world_q.place_of(w,KING), world_q.place_of(w,VASSAL))
for t in w.persons[VASSAL].tenures:
    if t.live and t.kind in ("contain",): t.object=world_q.place_of(w,KING)
print("   PLANT: vassal stands in the King's house", world_q.place_of(w,VASSAL))
print("   give it to the vassal:", res(Act(id="cw_give", actor=KING, verb="give", payload={"subject":crid[0], "to":VASSAL})) if crid else None)
print("   side_in(vassal)", world_q.side_in(w,w.persons[VASSAL],W), "war_fields(vassal) before commit", world_q.war_fields(w,w.persons[VASSAL]))
print("   vassal commits to the WAR:", res(Act(id="cw_vc", actor=VASSAL, verb="commit", payload={"subject":W})), "war_fields(vassal)", world_q.war_fields(w,w.persons[VASSAL]))
print("   vassal's own army at his origin", world_q.march_origin(w,VASSAL), [ (s, world_q.seat_people_at(w,s,world_q.march_origin(w,VASSAL))) for s in [t.object for t in w.persons[VASSAL].tenures if t.kind=="hold" and t.live and t.object in w.offices]])
print("events", dict(collections.Counter(e.kind for e in w.log)))

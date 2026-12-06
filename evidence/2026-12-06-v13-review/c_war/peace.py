# PEACE by hand: can the DEFENDER end the war? (a) a Church member releases the war (he holds no commit) -> ? (b) a Church seat offers peace:
# covenant (terms = the WAR) to the King, give (co-presence planted), the King releases -> at_war? (c) control: nothing -> at_war stays.
import sys, collections
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.season.data.matrix import WriteClass
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.queries import world_q, faction_q
from engine.season.state.gate import seat_faction
from engine.season.state.carriers import Act
TF="fac_church_of_solmund"; OWN="fac_valorsmark"; KING="p_npc_020"
w=build_realm(0); d=SeasonDriver(w); d.matter(mint_token(w, WriteClass.MATTER), [])
def res(*acts):
    out=d.resolve(mint_token(w, WriteClass.ACTS), list(acts), contest_max_depth=w.fixtures.get("contest_max_depth")); w.log.extend(out)
    d.witness(mint_token(w, WriteClass.INTERIOR), out); return [e.kind for e in out if not e.kind.startswith(("scar","claim"))]
print("declare:", res(Act(id="cw_decl", actor=KING, verb="declare", payload={"subject":TF}, via="off_king")), "at_war", faction_q.at_war(w,OWN,TF)); W="prop:cw_decl"
cs=[(t.subject,t.object,sorted(t.granted_acts or ())) for t in w.tenures if t.kind=="hold" and t.live and t.object in w.offices and seat_faction(w,t.object)==TF]
print("church seats", cs)
print("(a) church member releases the war:", res(Act(id="cw_rel_c", actor="p_npc_004", verb="release", payload={"subject":W})), "at_war", faction_q.at_war(w,OWN,TF))
issuer=next(((p,s) for p,s,g in cs if "issue" in g), None); print("issuer", issuer)
if issuer:
    p,s=issuer
    print("(b) covenant WAR -> King:", res(Act(id="cw_peace", actor=p, verb="covenant", via=s, payload={"subject":W, "to":KING})))
    rid=[r for r in w.records if r.endswith("cw_peace")]
    for t in w.persons[p].tenures:
        if t.live and t.kind=="contain": t.object=world_q.place_of(w,KING)
    print("   PLANT co-presence; give:", res(Act(id="cw_pg", actor=p, verb="give", payload={"subject":rid[0], "to":KING})) if rid else None, "King holds", [r for r in world_q.writs_addressed(w,w.persons[KING],held=True)])
    print("   at_war before the King's answer", faction_q.at_war(w,OWN,TF), "side_in(King)", world_q.side_in(w,w.persons[KING],W))
    print("   King releases:", res(Act(id="cw_rel_k", actor=KING, verb="release", payload={"subject":W})), "at_war", faction_q.at_war(w,OWN,TF))
print("events", {k:v for k,v in collections.Counter(e.kind for e in w.log).items() if k.split('.')[0] in ('war','covenant','record','commitment','tenure','release','give')})

import sys
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q, faction_q
from engine.season.state.carriers import Act
from engine.season.tests.test_march import _fold_one
w=build_realm(0)
ev=_fold_one(w, Act(id="cw_decl", actor="p_npc_020", verb="declare", payload={"subject":"fac_hafenmark"}, via="off_king"))
for e in ev: w.log.append(e)
print("declare ->",[e.kind for e in ev], "at_war", faction_q.at_war(w,"fac_valorsmark","fac_hafenmark"))
for pid in ("p_npc_020","p_npc_036","p_npc_035"):
    wf=world_q.war_fields(w,w.persons[pid]); print(pid,"war_fields",len(wf),wf)
H=faction_q.members(w,"fac_hafenmark"); V=faction_q.members(w,"fac_valorsmark")
print("hafenmark members", H, [(m, world_q.place_of(w,m)) for m in H])
print("valorsmark members", [(m, world_q.place_of(w,m)) for m in V])
for t in world_q.war_fields(w,w.persons["p_npc_020"]):
    d=world_q.mustered(w,t,"fac_hafenmark")
    print("target",t,"holder",world_q.holder_faction_of(w,t),"defenders",d, "stores", dict(w.rungs[t].stores or {}))
for pid,seat in (("p_npc_020","off_king"),("p_npc_036","off_royal_marshal"),("p_npc_035","off_guard_captain")):
    o=world_q.march_origin(w,pid); print(pid,seat,"origin",o,"seat_people_at",world_q.seat_people_at(w,seat,o))
# sworn men of the king's seats
for seat in ("off_king","off_duke_valorsmark","off_royal_marshal"):
    sworn=[t.subject for t in w.tenures if t.kind=="oblige" and t.object==seat and t.live]
    print(seat,"sworn (oblige) men",len(sworn), [(s, world_q.place_of(w,s)) for s in sworn][:12])
print("set_s_001 holder", world_q.holder_faction_of(w,"set_s_001"), "set_s_014 holder", world_q.holder_faction_of(w,"set_s_014"), "set_s_002 holder", world_q.holder_faction_of(w,"set_s_002"))

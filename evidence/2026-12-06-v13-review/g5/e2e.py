import sys, json
sys.path.insert(0, "/home/user/ttrpg")
exec(open("/tmp/claude-0/s/820534643000/scratchpad/g5/e2.py").read().split("# 1. a rising")[0])
from engine.season.queries import world_q as Q
from engine.season.state import gate
for decl, seat, tgt in ((KATE, "off_katepano", "fac_valorsmark"), (VARF, "off_duke_varfell", "fac_valorsmark")):
    w, d = world()
    ev = fold(w, d, Act(id=f"g5_decl_{decl}", actor=decl, verb="declare", payload={"subject": tgt}, via=seat), encounter=False)
    own = gate.seat_faction(w, seat)
    print(json.dumps({"declarer": decl, "kinds": [e.kind for e in ev], "at_war": Q.at_war(w, own, tgt),
        "war_fields_declarer": list(Q.war_fields(w, w.persons[decl]))[:8],
        "war_fields_king": list(Q.war_fields(w, w.persons[KING]))[:8],
        "set_alt_1_ancestry": list(Q.ancestry(w, "set_alt_1")),
        "king_purview_reaches_set_alt_1": gate.purview_reaches(w, w.offices["off_king"], "set_alt_1"),
        "katepano_purview_reaches_set_s_001": gate.purview_reaches(w, w.offices["off_katepano"], "set_s_001")}))

import sys, json
sys.path.insert(0, "/home/user/ttrpg")
exec(open("/tmp/claude-0/s/820534643000/scratchpad/g5/e2.py").read().split("# 1. a rising")[0])
from engine.season.queries import world_q as Q
for tgt in ("p_npc_020", "set_s_001", "set_s_016", "terr_T1"):
    w, d = world(); h0 = Q.holder_faction_of(w, tgt) if tgt.startswith("set") else None
    ev = fold(w, d, Act(id=f"g5_rz_{tgt}", actor=VARF, verb="raze", payload={"subject": tgt}, via="off_duke_varfell"), encounter=False)
    ex = tgt in w.rungs
    print(json.dumps({"case": f"raze by Varfell duke on {tgt} (holder {h0})", "kinds": [e.kind for e in ev], "degree": [str(e.degree) for e in ev],
                      "rung_still_exists": ex, "persons_at_risk": tgt in w.persons}))
# fight / arrest / capture by Varfell duke on the King with and without co-location
for verb in ("arrest", "capture", "fight"):
    w, d = world()
    ev = fold(w, d, Act(id=f"g5_{verb}_k", actor=VARF, verb=verb, payload={"subject": KING}, via="off_duke_varfell"), encounter=True)
    print(json.dumps({"case": f"{verb} by Varfell duke on the King (not co-located: duke at {Q.place_of(w, VARF)}, king at {Q.place_of(w, KING)})", "kinds": [e.kind for e in ev]}))

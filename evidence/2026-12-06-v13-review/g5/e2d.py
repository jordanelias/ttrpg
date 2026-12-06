import sys, json
sys.path.insert(0, "/home/user/ttrpg")
exec(open("/tmp/claude-0/s/820534643000/scratchpad/g5/e2.py").read().split("# 1. a rising")[0])
from engine.season.queries import world_q as Q
for i in range(12):
    w, d = world()
    ev = fold(w, d, Act(id=f"g5_mR_set_s_001_{i}", actor=VARF, verb="march", payload={"subject": "set_s_001"}, via="off_duke_varfell"))
    if any(e.kind == "field.won" for e in ev):
        mus = Q.mustered(w, "set_s_001", "fac_varfell")
        out = fold(w, d, Act(id=f"g5_sz_{i}", actor=VARF, verb="seize", payload={"subject": "set_s_001"}, via="off_duke_varfell"), encounter=False)
        out2 = fold(w, d, Act(id=f"g5_rz_{i}", actor=VARF, verb="raze", payload={"subject": "set_s_001"}, via="off_duke_varfell"), encounter=False)
        print(json.dumps({"won_at_id": i, "varfell_mustered_at_set_s_001": len(mus), "seize": [e.kind for e in out],
                          "raze_after": [e.kind for e in out2], "holder": Q.holder_faction_of(w, "set_s_001"), "exists": "set_s_001" in w.rungs}))
        break
else:
    print("no won field in 12 ids")

import sys, json
from collections import Counter
sys.path.insert(0, "/home/user/ttrpg")
exec(open("/tmp/claude-0/s/820534643000/scratchpad/g5/e2.py").read().split("# 1. a rising")[0])
from engine.season.queries import world_q as Q
from engine.season.data.rosters import DETAIN_KIND
rz, ar = Counter(), Counter()
for i in range(12):
    w, d = world()
    ev = fold(w, d, Act(id=f"g5_rzk_{i}", actor=VARF, verb="raze", payload={"subject": KING}, via="off_duke_varfell"), encounter=False)
    rz[(tuple(e.kind for e in ev), KING in w.rungs, KING in w.persons)] += 1
    w, d = world()
    ev = fold(w, d, Act(id=f"g5_ark_{i}", actor=KING, verb="arrest", payload={"subject": "p_npc_003"}, via="off_king"), encounter=False)
    det = [t for t in w.tenures if t.kind == DETAIN_KIND and t.subject == "p_npc_003" and t.live]
    ar[(tuple(e.kind for e in ev), len(det), det[0].object if det else None)] += 1
    if det and i < 12:
        rd = S.readers_for(w)
        codes = [c for e in ev for c in S.classify(e, rd)]
        # does the King keep his seats while held?
        seats = [t.object for t in w.tenures if t.kind == "hold" and t.subject == "p_npc_003" and t.live]
        ar[("seats_while_held", tuple(seats))] += 1
print("raze on the King's person rung, 12 ids:", dict(rz))
print("arrest of the Restoration leader by the King, 12 ids:", {str(k): v for k, v in ar.items()})

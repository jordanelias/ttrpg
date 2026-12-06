"""O7 probe: the realm's treasury countdown. Per treasury (world_q.treasury_above of each settlement): opening stock per eaten kind vs the summed
structural deficit (want - base yield at factor 1, >0) of the settlements under it -> seasons until dry. Then RUN 1 realm season? no: arithmetic from
build state only (labelled). Also: which loop writer can ever credit a treasury rung? grep is separate. Seed 0."""
import sys
sys.path.insert(0, "/home/user/ttrpg")
from engine.season.boot.realm import build_realm
from engine.season.queries.world_q import subsistence_draw, demanded, treasury_above
from engine.season.data.fixtures import SITE_YIELD
w = build_realm(0)
print("granary_seasons", w.fixtures.get("granary_seasons"), "larder_walk", w.fixtures.get("larder_walk"))
draw = subsistence_draw(w); scale = w.fixtures.get("condition_scale")
need = {}
for rid, r in sorted(w.rungs.items()):
    if r.kind != "settlement": continue
    want = demanded(w, rid, draw); made = {}
    for s in w.sites.values():
        if s.rung == rid:
            for k, n in (SITE_YIELD.get(s.kind) or {}).items(): made[k] = made.get(k, 0) + int(n * s.condition / scale)
    t = treasury_above(w, rid)
    for k, v in want.items():
        d = v - made.get(k, 0)
        if d > 0: need.setdefault(t, {}).setdefault(k, 0); need[t][k] += d
for t, ks in sorted(need.items(), key=lambda x: str(x[0])):
    st = dict((w.rungs[t].stores or {}) if t else {})
    print(t, "deficit/season", ks, "stock", {k: st.get(k, 0) for k in ks}, "seasons-to-dry", {k: (st.get(k, 0) // v if v else None) for k, v in ks.items()})

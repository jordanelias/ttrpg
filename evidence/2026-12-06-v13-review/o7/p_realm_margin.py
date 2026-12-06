"""O7 probe: per-settlement structural margin in the shipped realm at build (no season run): base yield of its Sites
(SITE_YIELD at condition, factor 1) vs its cohorts' want (world_q.demanded), plus opening stock and treasury above. Seed 0."""
import sys, time
sys.path.insert(0, "/home/user/ttrpg")
t = time.time()
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q
from engine.season.data.rosters import roster_map
w = build_realm(0)
print("built", round(time.time()-t,1), "s; persons", len(w.persons), "cohorts", sum(1 for p in w.persons.values() if p.is_cohort))
from engine.season.queries.world_q import subsistence_draw, demanded, treasury_above
SITE_YIELD = None
try:
    from engine.season.data.rosters import SITE_YIELD
except Exception:
    from engine.season.boot.realm import SITE_YIELD
draw = subsistence_draw(w)
scale = w.fixtures.get("condition_scale")
deficit = 0; rows = []
for rid, r in sorted(w.rungs.items()):
    if r.kind != "settlement": continue
    want = demanded(w, rid, draw)
    made = {}
    for s in w.sites.values():
        if s.rung == rid:
            for k, n in (SITE_YIELD.get(s.kind) or {}).items():
                made[k] = made.get(k, 0) + int(n * s.condition / scale)
    margin = {k: made.get(k, 0) - want.get(k, 0) for k in set(want) | set(made)}
    short = {k: v for k, v in margin.items() if v < 0 and k in want}
    deficit += bool(short)
    rows.append((rid, dict(want), made, dict(r.stores or {}), treasury_above(w, rid), short))
print("settlements", len(rows), "with a structural deficit in an eaten kind at factor 1:", deficit)
for row in rows[:40]: print(" ", row)
tw = sum(v for p in w.persons.values() if p.is_cohort for v in [p.weight]); print("cohort weight total", tw)

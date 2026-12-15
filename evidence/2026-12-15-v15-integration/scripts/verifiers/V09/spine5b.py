from engine.season.harness import governance_spine as G
from engine.season.data import rosters as R
R.OCCASION_ANSWERS["writ"]["answered_by"] = ("comply",)
r = G.play(5, 2, "order", out=lambda s: None); w = r["world"]
for a in w.acts:
    if a.verb in ("comply","evade / defy"):
        sc = w.acts.scene_of(a.id)
        print(a.verb, a.id[:6], "scene", None if sc is None else (sc.id if hasattr(sc,'id') else id(sc)), "tick", [e.emitted_at for e in w.log if a.id in e.causes and e.kind.startswith("compliance")])

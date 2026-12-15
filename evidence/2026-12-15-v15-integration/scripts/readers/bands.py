import sys
sys.path.insert(0, "/home/user/ttrpg")
from engine.season.harness import probes as P
from engine.season.harness.populated import build_realm, census
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
w = build_realm(0); d = SeasonDriver(w); ch = P.chooser(w, verbs=resolvable_verbs())
def show(tag):
    c = census(w)
    print(tag, {k: c[k] for k in c if "hunger" in k or "short" in k or "empty" in k or k in ("cohorts","stores_by_rung_kind")}, flush=True)
show("build")
for s in range(2):
    d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    show(f"season{s+1}")

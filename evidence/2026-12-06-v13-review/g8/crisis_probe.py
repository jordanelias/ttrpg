"""G8 CV: hand-built crisis at the SHIPPED rule arm vs the drawn arm. tiny_world; `fight` rebound to violate the shared column (test_crisis_draw's recipe).
Planted (PROXY): every person's conviction and scar count at 2 stand in for two prior witnessed violations."""
import sys
from collections import Counter
from engine.season.data import affiliations as A
from engine.season.data.fixtures import DEFAULT_FIXTURES
from engine.season.data.matrix import Step
from engine.season.harness import probes as P
from engine.season.tests._scar_helpers import fight, rebound
A.ENGAGEMENT = rebound(**{A.SHARED_COLUMN: {"fight": -0.3}})
def run(label, conv, scar, fx):
    w = P.tiny_world(fx.sweep("fan_out_mode","total"))
    for p in w.persons.values():
        p.pursuits, p.conviction, p.scar = {}, dict(conv), dict(scar)
    w.step = Step.RESOLVE
    before = {pid: dict(p.conviction) for pid,p in w.persons.items()}
    n0=len(w.log)
    ev = fight(w, "g8_fight_1")
    after = {pid: dict(p.conviction) for pid,p in w.persons.items()}
    moved = {pid for pid in after if after[pid]!=before[pid]}
    kinds = Counter(e.kind for e in ev)
    logk = Counter(e.kind for e in w.log[n0:])
    print(f"{label}: persons={len(w.persons)} moved={len(moved)} sample_after={ {k:after[k] for k in sorted(moved)[:2]} } scar_sample={ {k:dict(w.persons[k].scar) for k in sorted(w.persons)[:2]} } returned_kinds={dict(kinds)} log_kinds={dict(logk)}")
    return w
inc = ("einhir_restoration","solmund_orthodoxy"); comp=("inner_tradition","thread_truth")
for arm, fx in (("rule(SHIPPED)", DEFAULT_FIXTURES), ("drawn", DEFAULT_FIXTURES.sweep("crisis_arm","drawn").sweep("crisis_obstacle","demanding"))):
    run(f"[{arm}] DESTROY one creed held", {"solmund_orthodoxy":3}, {"solmund_orthodoxy":2}, fx)
    run(f"[{arm}] FOLD incompatible pair", {inc[1]:4, inc[0]:2}, {inc[1]:2, inc[0]:2}, fx)
    run(f"[{arm}] RESTABILISE compatible pair", {comp[0]:3, comp[1]:2}, {comp[0]:2, comp[1]:2}, fx)
    run(f"[{arm}] CONTROL scar 0 (no crisis)", {"solmund_orthodoxy":3}, {}, fx)

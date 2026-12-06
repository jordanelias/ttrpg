"""G4 R3: supply chain across rungs (E7) on a hand-built 4-rung ladder (TEST WORLD, not canon). One season, NOCHOOSE.
realm r > territory t > settlement s > hearth h; cohort `pop` (weight 2: wants grain 20, salt 10) lives at h; a seated
`lord` holds an office at t. Arms: (A) s empty, t 15 grain, r 100 grain, walk=through; (B) same, walk=first (control);
(C) everything empty (shortage at the top); (D) s holds the whole want (the walk stops at home)."""
import sys; sys.path.insert(0, '/home/user/ttrpg')
from collections import Counter
from engine.season.data.fixtures import DEFAULT_FIXTURES as F
from engine.season.state.world import World
from engine.season.state.carriers import Rung, Tenure, Office
from engine.season.boot.realm import place_person
from engine.season.loop.driver import SeasonDriver
from engine.season.harness import probes as P

def mk(stocks, fx=F):
    w = World(0, fx)
    for rid, k in (("r", "realm"), ("t", "territory"), ("s", "settlement"), ("h", "hearth")):
        w.rungs[rid] = Rung(rid, k, stores=dict(stocks.get(rid, {})))
    for i, (a, b) in enumerate((("t", "r"), ("s", "t"), ("h", "s"))):
        w.add_tenure(Tenure(f"c{i}", a, b, "contain", 0))
    place_person(w, "pop", "the people", "h", weight=2)
    place_person(w, "lord", "the lord", "t")
    return w

def run(label, stocks, fx=F):
    w = mk(stocks, fx)
    b = {r: dict(w.rungs[r].stores) for r in w.rungs if r in 'rtsh'}
    d = SeasonDriver(w)
    d.season(P.NOCHOOSE, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    a = {r: dict(w.rungs[r].stores) for r in w.rungs if r in 'rtsh'}
    kinds = Counter(e.kind for e in w.log)
    sc = [e for e in w.log if e.kind == 'stores.changed']
    obs = [[o for o in (e.observed or ()) if 'shortfall' in str(o)] for e in sc]
    led = lambda pid: sorted({(c.subject, c.predicate if hasattr(c,'predicate') else c.key if hasattr(c,'key') else '?') for c in (w.persons[pid].ledger or []) if 'shortfall' in str(c) or 'stores' in str(c)}) if pid in w.persons else 'DEAD'
    print(f"{label}\n  before {b}\n  after  {a}\n  stores.changed {len(sc)} rungs {[ [str(s)[:60] for s in e.subjects] if hasattr(e,'subjects') else '' for e in sc][:4]}\n  shortfall observed {obs}\n  kinds {dict(kinds)}")
    print("  pop ledger stores/shortfall:", str(led('pop'))[:300])
    print("  lord ledger stores/shortfall:", str(led('lord'))[:300])
    return w
run("(A) s empty, t 15, r 100, through", {"t": {"grain": 15}, "r": {"grain": 100}})
run("(B) control walk=first", {"t": {"grain": 15}, "r": {"grain": 100}}, F.sweep("larder_walk", "first"))
run("(C) all empty", {})
run("(D) s holds all", {"s": {"grain": 50, "salt": 50}, "t": {"grain": 15}, "r": {"grain": 100}})

print("\n== (C') all empty, 4 seasons; (A') salt absent everywhere, grain plentiful at r, 4 seasons; (E) control: grain+salt plentiful at r")
for label, stocks in (("C'", {}), ("A'", {"r": {"grain": 1000}}), ("E", {"r": {"grain": 1000, "salt": 1000}})):
    w = mk(stocks); d = SeasonDriver(w); trail = []
    for i in range(4):
        n0 = len(w.log)
        d.season(P.NOCHOOSE, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
        p = w.persons.get("pop")
        trail.append((p.body if p else 'DEAD', dict(Counter(e.kind for e in w.log[n0:]))))
    print(label, trail)
    print("   lord ledger:", sorted({str(getattr(c, 'predicate', '?')) for c in w.persons['lord'].ledger})[:12])

import sys, statistics
sys.path.insert(0, "/home/user/ttrpg")
from engine.season.data.fixtures import DEFAULT_FIXTURES as B
from engine.season.harness import scarce as S
from engine.season.harness import probes as P
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
def body(walk, g, seed, sevdraw):
    w = S.governed(seed, B)
    w.fixtures = w.fixtures.sweep("larder_walk", walk).sweep("hunger_severity_draw", sevdraw)
    w.rungs[S.HUNGRY].stores = {"grain": g, "salt": 0} if g else {}
    d = SeasonDriver(w)
    d.season(lambda p, v, s, a: [], question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    p = w.persons.get(S.POPULACE)
    return None if p is None else p.body
for sev in (False,):
  for walk in ("first", "through"):
    row = {}
    for g in (0, 1, 2, 5, 10, 20):
        bs = [body(walk, g, s, sev) for s in range(20)]
        bs = [1000 if b is None else b for b in bs]   # None = died
        row[g] = round(statistics.mean(bs), 1)
    print("sev_draw", sev, walk, row, flush=True)

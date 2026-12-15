import sys, statistics
sys.path.insert(0, "/home/user/ttrpg")
from engine.season.data.fixtures import DEFAULT_FIXTURES as B
from engine.season.harness import scarce as S
from engine.season.loop.driver import SeasonDriver
def body(walk, g, seed, sev, cw, gov):
    w = (S.governed if gov else S.build)(seed, B)
    w.fixtures = w.fixtures.sweep("larder_walk", walk).sweep("hunger_severity_draw", sev)
    w.persons[S.POPULACE].weight = cw
    w.rungs[S.HUNGRY].stores = {"grain": g} if g else {}
    d = SeasonDriver(w)
    d.season(lambda p, v, s, a: [], question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    p = w.persons.get(S.POPULACE)
    return -1 if p is None else p.body
for gov in (True, False):
  for cw in (2, 20):
    for sev in (False, True):
      for walk in ("first", "through"):
        row = {g: round(statistics.mean([body(walk, g, s, sev, cw, gov) for s in range(10)]),0) for g in (0, 1, 2, 5)}
        print("gov", gov, "cw", cw, "sevdraw", sev, walk, row, flush=True)

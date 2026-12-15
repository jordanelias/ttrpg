import sys, statistics
sys.path.insert(0, "/home/user/ttrpg")
from engine.season.data.fixtures import DEFAULT_FIXTURES as B
from engine.season.harness import scarce as S
from engine.season.queries import world_q
from engine.season.loop.driver import SeasonDriver
def run(cw, seed, sev):
    w = S.build(seed, B.sweep("hunger_severity_draw", sev))
    w.persons[S.POPULACE].weight = cw
    need = world_q.demanded(w, S.HUNGRY)
    w.rungs[S.HUNGRY].stores = {k: v // 2 for k, v in need.items()}
    d = SeasonDriver(w)
    d.season(lambda p, v, s, a: [], question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    p = w.persons.get(S.POPULACE)
    return None if p is None else p.body, need
for sev in (False, True):
    for cw in (2, 10, 20, 100):
        rs = [run(cw, s, sev) for s in range(20)]
        bodies = [r[0] for r in rs]
        alive = [b for b in bodies if b is not None]
        print("sevdraw", sev, "weight", cw, "need", rs[0][1], "mean body (alive)", round(statistics.mean(alive),0) if alive else None, "deaths", sum(b is None for b in bodies), "of 20", flush=True)

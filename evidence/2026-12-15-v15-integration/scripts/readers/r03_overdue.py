from engine.season.harness import probes as P
from engine.season.loop.driver import SeasonDriver
from engine.season.data.fixtures import DEFAULT_FIXTURES
def run(due_at, tick_start, seasons=1):
    w = P.tiny_world()
    w.dates["d_t"] = dict(due_at=due_at, holder="D", fired=False, venue="D")
    w.tick = tick_start
    d = SeasonDriver(w)
    for _ in range(seasons):
        d.season(lambda p, v, s, b: [], question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    fired = [e for e in w.log if e.kind == "date.fired"]
    return len(fired), w.dates["d_t"].get("fired"), w.tick
print("control P: due_at == tick (1,1):          (n date.fired, Date.fired flag, tick) =", run(1, 1))
print("overdue by one tick: due_at 0, tick 1:    ", run(0, 1))
print("overdue by three ticks over 3 seasons: due_at 0, tick 3, 3 seasons:", run(0, 3, 3))
print("future: due_at 5, tick 1, 1 season:      ", run(5, 1))
print("future then reached: due_at 3, tick 1, 3 seasons:", run(3, 1, 3))

"""O7 probe: time-to-death of a fully unfed cohort vs its weight, shipped hunger_loss per_cohort vs per_head arm. No acts (null chooser).
Scarce world, hungry larder emptied, granary irrelevant. seeds 0-4, cap 12 seasons."""
import sys
sys.path.insert(0, "/home/user/ttrpg")
from engine.season.harness import scarce as S
from engine.season.loop.driver import SeasonDriver
from engine.season.data.fixtures import DEFAULT_FIXTURES
null = lambda p, v, s, b: []
def ttd(weight, loss, seed):
    fx = DEFAULT_FIXTURES.sweep("hunger_loss", loss)
    w = S.build(seed, fx)
    w.rungs[S.HUNGRY].stores = {"grain": 0, "salt": 0}
    w.persons[S.POPULACE].weight = weight
    d = SeasonDriver(w)
    for t in range(12):
        d.season(null, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
        if S.POPULACE not in w.persons:
            return t + 1
    return ">12"
print("subsistence want per head:", dict(DEFAULT_FIXTURES.get("subsistence_weight")), "body_step", DEFAULT_FIXTURES.get("body_step"))
for loss in ("per_cohort", "per_head"):
    for weight in (2, 5, 10, 40):
        print(loss, "weight", weight, "seasons-to-death seeds0-4:", [ttd(weight, loss, s) for s in range(5)])

import sys, collections
sys.path.insert(0, "/home/user/ttrpg")
from engine.season.tests.test_b11a_duel_reach import _grievance, A, B
from engine.season.tests.test_in12_step9 import _world
from engine.season.harness import probes as P
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.data.fixtures import DEFAULT_FIXTURES as FX
from engine.season.state.carriers import Tenure
def arm(label, fx, seat):
    acc = ch = 0
    for seed in range(12):
        w, d = _world(fx); w.world_seed = seed
        _grievance(w)
        if seat: w.add_tenure(Tenure("t_seatB", B, "off_duke", "hold", since=0))
        chs = P.chooser(w, verbs=resolvable_verbs())
        n0 = len(w.log)
        for _ in range(3):
            d.season(chs, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
        k = collections.Counter(e.kind for e in w.log[n0:])
        acc += k["accept.declared"] > 0; ch += k["challenge.issued"] > 0
    print(f"{label:46s} seeds with challenge.issued {ch}/12  seeds with accept.declared {acc}/12")
arm("challenged man seatless (shipped duty 1.0)", FX, False)
arm("challenged man holds Duke seat (duty 1.0)", FX, True)
arm("challenged man holds Duke seat (duty_weight 0)", FX.sweep("duty_weight", 0.0), True)

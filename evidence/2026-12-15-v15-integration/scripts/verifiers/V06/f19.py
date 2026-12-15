import sys, collections
sys.path.insert(0, "/home/user/ttrpg")
from engine.season.data.fixtures import DEFAULT_FIXTURES as B
from engine.season.harness import scarce as S
from engine.season.harness import probes as P
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
walk = sys.argv[1]; cohw = int(sys.argv[2]); seasons = int(sys.argv[3]); seeds = int(sys.argv[4])
def one(seed, arm):
    w = S.governed(seed, B)
    w.fixtures = w.fixtures.sweep("larder_walk", walk)
    w.persons[S.POPULACE].weight = cohw
    if arm == "vacated":
        n = 0
        for pid in (S.REEVE, S.FAR_REEVE):
            for t in w.persons[pid].tenures:
                if t.kind == "hold" and t.object in (S.REEVE_SEAT, S.FAR_SEAT):
                    t.until = 0; n += 1
        assert n == 2, n
    d = SeasonDriver(w)
    inner = P.chooser(w, verbs=resolvable_verbs())
    if arm == "passive":
        ch = lambda p, v, s, a: [] if p.id in (S.REEVE, S.FAR_REEVE) else inner(p, v, s, a)
    else:
        ch = inner
    died = None; made = 0
    for k in range(seasons):
        n0 = len(w.log)
        d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
        ks = collections.Counter(e.kind for e in w.log[n0:])
        made += ks.get("transfer.made", 0)
        if died is None and ks.get("person.died", 0): died = k
        if died is not None: break
    return died, made
print("walk", walk, "cohort weight", cohw)
for arm in ("governed", "passive", "vacated"):
    res = [one(s, arm) for s in range(seeds)]
    print(arm, "death tick", [r[0] for r in res], "transfer.made", [r[1] for r in res], flush=True)

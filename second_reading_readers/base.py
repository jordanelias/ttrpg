"""usage: base.py REPO TAG SEED SEASONS : plays the shipped realm, pickles the world after each season."""
import sys, time, os
repo, tag, seed, n = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
sys.path.insert(0, repo); sys.setrecursionlimit(100000)
sys.path.append(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"pylib"))
import cloudpickle as pickle
from engine.season.boot.realm import build_realm
from engine.season.harness import probes as P
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out")
def save(k):
    try:
        with open(f"{out}/{tag}_s{seed}_t{k}.pkl", "wb") as f: pickle.dump((w, d.resolved, {k: getattr(v,"id",v) for k, v in d.act_of.items()}), f)
        print("saved", k, flush=True)
    except Exception as e: print("PICKLE", type(e), e, flush=True)
w = build_realm(seed); d = SeasonDriver(w); w.fixtures = w.fixtures.sweep("question_aggregation_rule", "first")
d = SeasonDriver(w); ch = P.chooser(w, verbs=resolvable_verbs())
print("build", w.content_hash(), flush=True); save(0)
for k in range(1, n + 1):
    t = time.time(); r = d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    print(tag, seed, "season", k, "acts", r["acts"], "hash", r["hash"], w.content_hash(), round(time.time() - t), flush=True); save(k)

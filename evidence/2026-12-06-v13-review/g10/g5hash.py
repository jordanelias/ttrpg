import sys, pickle, time
sys.path.insert(0, "/home/user/ttrpg")
import engine.season.boot.realm  # noqa: classes importable
for s in (0, 1):
    t = time.time()
    w = pickle.load(open(f"/tmp/claude-0/s/820534643000/scratchpad/g5/long_s{s}_w4.pkl", "rb"))
    print(s, "tick", w.tick, "log", len(w.log), "persons", len(w.persons), "hash", w.content_hash(), f"{time.time()-t:.0f}s", flush=True)

import sys, time
sys.path.insert(0, "/home/user/ttrpg")
from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.harness import populated as PO
mode = sys.argv[1]   # control | armed
seed = int(sys.argv[2]); seasons = int(sys.argv[3])
t0 = time.time()
w = build_realm(seed)
if mode == "armed":
    w.fixtures = w.fixtures.sweep("refusal_axis", "deontological_instrumental").sweep("scruple_temperature", 0.2)
out = PO.run(seasons=seasons, seed=seed, w=w)
kinds = Counter(e.kind for e in w.log)
scenes = w.acts.scenes()
forg = [(sc, f) for sc in scenes for f in getattr(sc, "forgone", ())]
persons_struck = set()
for sc in scenes:
    if getattr(sc, "forgone", ()):
        a = None
print(mode, "seed", seed, "seasons", seasons, "elapsed", round(time.time()-t0))
print("acts", out.get("acts"), "actors", out.get("actors"))
print("scenes", len(scenes), "scenes with forgone", sum(1 for sc in scenes if getattr(sc, 'forgone', ())), "forgone entries", len(forg))
print("scruple.overridden", kinds.get("scruple.overridden", 0), "conviction.moved", kinds.get("conviction.moved", 0), "stance.moved", kinds.get("stance.moved", 0), "pursuit.moved", kinds.get("pursuit.moved", 0), "scar.taken", kinds.get("scar.taken", 0))
# forgone by verb
fv = Counter(v for sc in scenes for (v, s, m) in getattr(sc, "forgone", ()))
print("forgone by verb", dict(fv))
# executed acts of refusable verbs
refv = {"forge", "lie", "evade / defy", "construe"}
print("resolved acts of refusable verbs:", Counter(e.kind for e in w.log if e.kind.split('.')[0] in {"record","proposition","argument"} )  and "", )
print("content_hash", w.content_hash())

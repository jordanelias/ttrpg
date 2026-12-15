# Does what lap r does reach lap r+1's slate, with the realised-filter and its own effect separated out? (spine fixture, not canon)
import sys
from collections import defaultdict, Counter
from engine.season.harness import governance_spine as GS, probes as P
from engine.season.loop import deliberate as DL
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
def run(seed, filt, seasons=3):
    orig = DL._drop_what_was_already_done
    if not filt: DL._drop_what_was_already_done = lambda scenes, taken: scenes
    try:
        w = GS.build(seed); d = SeasonDriver(w)
        sig = defaultdict(dict); cur = {"s": 0}
        def watch(p, q, ranked, terms, sampled):
            sig[(cur["s"], p.id)][d.lap] = tuple(sorted((c.verb, str(c.subject)) for c in ranked))
        ch = P.chooser(w, verbs=resolvable_verbs(), watch=watch)
        for s in range(seasons):
            cur["s"] = s
            d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
        diff = same = 0
        for k, laps in sig.items():
            for l in laps:
                if l + 1 in laps:
                    if laps[l] != laps[l+1]: diff += 1
                    else: same += 1
        return diff, same, len(d.resolved), w.content_hash()[:8]
    finally:
        DL._drop_what_was_already_done = orig
for seed in (0, 1):
    print(f"seed {seed} filter ON : next-lap slate differs / identical / acts / hash:", run(seed, True))
    print(f"seed {seed} filter OFF: next-lap slate differs / identical / acts / hash:", run(seed, False))

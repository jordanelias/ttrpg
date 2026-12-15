import sys
sys.path.insert(0, "/home/user/ttrpg")
from collections import Counter
from engine.season.harness import governance_spine as G
from engine.season.harness import storybar as S
for seed in (0,1,2):
    base = G.build(seed)
    duke = G.default_player(base)
    sov = None
    for who in (duke,):
        for when in ((0,0),(0,1),(1,0)):
            ref, f0, h0 = S._removal_run(base, 3, None, when)
            got, f1, h1 = S._removal_run(base, 3, who, when)
            ref2, f2, h2 = S._removal_run(base, 3, None, when)
            a, b = S._others(ref, who), S._others(got, who)
            diff = {k: abs(a.get(k,0)-b.get(k,0)) for k in set(a)|set(b) if a.get(k,0)!=b.get(k,0)}
            later = sum(v for k,v in diff.items() if (k[1],k[2]) > when)
            ctrl = S._others(ref2, who)
            cdiff = sum(abs(a.get(k,0)-ctrl.get(k,0)) for k in set(a)|set(ctrl))
            print(f"spine seed {seed} who {who} when {when}: fired {f1} others-differing {sum(diff.values())} later-than-when {later} | replay-control differing {cdiff} | hash equal ref/removed {h0==h1} ref/ref {h0==h2}", flush=True)

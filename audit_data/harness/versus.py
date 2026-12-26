"""versus.py -- a hand-played game beside the same seed with nobody seated. python versus.py GAMEDIR SEED RUNSDIR"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from simlib import load
g, seed, R = sys.argv[1:4]
for k in (1, 2):
    if not os.path.exists(f"{g}/s{k:02d}.pkl"): continue
    a, b = load(f"{g}/s{k:02d}.pkl"), load(f"{R}/seed{seed}/s{k:02d}.pkl"); A, B = a["state"], b["state"]
    n = lambda x: "nobody" if x is None else (a["names"].get(x) or b["names"].get(x) or x)
    war = lambda S: sorted(f"{n(w[1])} on {n(w[2])}{'' if w[3] else ' (over)'}" for w in S["wars"])
    print(f"{os.path.basename(g)} season {k}: wars played {war(A)}\n   unseated {war(B)}")
    print("   offices held by someone else (played / unseated):", [(n(o), n(A["offices"][o]), n(B["offices"].get(o))) for o in A["offices"] if A["offices"][o] != B["offices"].get(o)])
    print("   towns and provinces with another holder:", [(n(o), n(A["land"][o]["holder"]), n(B["land"][o]["holder"])) for o in A["land"] if o in B["land"] and A["land"][o]["holder"] != B["land"][o]["holder"]])
    P = [p for p in A["persons"] if p in B["persons"] and not A["persons"][p]["cohort"]]
    print("   named people standing somewhere else:", sum(A["persons"][p]["where"] != B["persons"][p]["where"] for p in P), "| hurt differently:", sum(A["persons"][p]["body"] != B["persons"][p]["body"] for p in P),
          "| in custody played/unseated:", [n(p) for p in P if A["persons"][p]["custody"]], [n(p) for p in P if B["persons"][p]["custody"]], "| starving towns", sum(v[0] == "starving" for v in A["hunger"].values()), sum(v[0] == "starving" for v in B["hunger"].values()))

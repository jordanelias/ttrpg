"""C-JUSTICE FIRES on the hand-built crime world: ONE season, the shipped chooser (instrumented_season), draws as
shipped; arms crime vs honest-record control; world_seed varied. What do the witnesses (and the judge-witness) DO
about the forger with no hand in it? usage: python fires.py SEED0 N"""
import sys, json
sys.path.insert(0, "/tmp/claude-0/s/820534643000/scratchpad/c_justice"); sys.path.insert(0, "/tmp/claude-0/s/820534643000/scratchpad/g1"); sys.path.insert(0, "/home/user/ttrpg")
import walk as W
import a_custody as A
from collections import Counter, defaultdict
from engine.season.harness.aperture import instrumented_season
from engine.season.harness.corpus_run import attempts
from engine.season.state.carriers import subject_of

s0, n = int(sys.argv[1]), int(sys.argv[2])
res = {}
for crime in (True, False):
    tot = Counter(); kinds = Counter(); per_seed = []
    for s in range(s0, s0 + n):
        w, d, _ = W.base(crime, seed=s)
        A.PIN["on"] = False
        r = instrumented_season(w, 1)
        A.PIN["on"] = True
        evs = defaultdict(list)
        for e in w.log:
            for c in (e.causes or ()):
                evs[c].append(e.kind)
        on = Counter()
        for a, made, no in attempts(w, 2):
            if a.id in ("dk_mv", "crime"):
                continue
            sub, to = subject_of(a), (a.payload or {}).get("to")
            if W.CLERK in (sub, to) and a.actor != W.CLERK:
                on[(a.actor, a.verb, "ex" if made else "no")] += 1
        tot.update(on)
        kinds.update(e.kind for e in w.log if e.kind.split(".")[0] in ("case", "matter", "petition", "challenge", "duel", "person", "arrest", "speech", "determine", "fight", "accept"))
        per_seed.append({"seed": s, "acts": r["acts"], "hash": r["hash"][:12], "on_clerk": {f"{k[0]}|{k[1]}|{k[2]}": v for k, v in on.items()}})
    res["crime" if crime else "control"] = {"total_on_clerk": {f"{k[0]}|{k[1]}|{k[2]}": v for k, v in sorted(tot.items())},
                                            "kinds": dict(sorted(kinds.items())), "per_seed": per_seed}
json.dump(res, open(f"/tmp/claude-0/s/820534643000/scratchpad/c_justice/fires_{s0}_{n}.json", "w"), indent=1)
for arm, v in res.items():
    print(arm, "acts by others ON the clerk:", v["total_on_clerk"])
    print("   kinds:", v["kinds"])

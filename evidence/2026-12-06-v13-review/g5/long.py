"""G5 long-horizon unattended run: build_realm(seed), tick season by season with the SAME chooser
populated.run uses, log per-season kind counts of strife-relevant kinds, and write the strife
report (strife.py's own classify/grade) at checkpoints. Writes nothing to the repo."""
import sys, time, pickle, json
from collections import Counter
sys.path.insert(0, "/home/user/ttrpg")
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.harness import populated as POP
from engine.season.harness import strife as S
from engine.season.harness.strife_data import MOVES, SIGNATURES

seasons, seed = int(sys.argv[1]), int(sys.argv[2])
out = f"/tmp/claude-0/s/820534643000/scratchpad/g5/long_s{seed}"
t0 = time.time()
w = build_realm(seed)
d = SeasonDriver(w)
ch = POP.P.chooser(w, verbs=resolvable_verbs())
log = open(out + ".log", "w")
print(f"built seed {seed} in {time.time()-t0:.0f}s persons={len(w.persons)}", file=log, flush=True)
KINDS = sorted({k for r in MOVES for k in r.get("kinds", [])})
prev = 0
def strife_report(n):
    seen, act, residue = Counter(), Counter(), Counter()
    rd = S.readers_for(w)
    for e in w.log:
        S.count_event(e, rd, seen, act, residue)
    sig_codes = {g["code"] for g in SIGNATURES}
    rows = []
    for r in MOVES:
        st, k = S.grade(r, seen, act, r["code"] in sig_codes)
        rows.append((r, st, k, S.route(r)))
    m = {"seasons": n, "seeds": (seed,), "seen": seen, "act": act, "residue": residue, "rows": rows}
    return S.report(m)
for i in range(seasons):
    ts = time.time()
    d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    new = w.log[prev:]; prev = len(w.log)
    c = Counter(e.kind for e in new if e.kind in KINDS)
    att = Counter(a.verb for a in d.resolved)  # cumulative fold set
    print(json.dumps({"season": i + 1, "secs": round(time.time() - ts), "events": len(new),
                      "alive": sum(1 for p in w.persons.values() if getattr(p, 'alive', True)),
                      "strife_kinds": dict(c)}), file=log, flush=True)
    if (i + 1) in (4, 8, seasons):
        open(out + f"_strife_{i+1}.txt", "w").write(strife_report(i + 1))
        with open(out + f"_w{i+1}.pkl", "wb") as f:
            pickle.dump(w, f)
        open(out + f"_verbs_{i+1}.json", "w").write(json.dumps(dict(att.most_common())))
print(f"done {time.time()-t0:.0f}s", file=log, flush=True)

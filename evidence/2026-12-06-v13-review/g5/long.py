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
from engine.season.state.attribution import causing_act
from engine.season.queries import world_q as Q
def chains():
    """deaths with their causing verb; faction leaves (release of a fac_ commit) and whether the leaver later commits to
    another faction (a defection), and the resolved strife-ladder verbs with their outcome kinds."""
    deaths = []
    for e in w.log:
        if e.kind == "person.died":
            a = causing_act(w, e)
            deaths.append({"tick": e.emitted_at, "verb": getattr(a, "verb", None), "actor": getattr(a, "actor", None),
                           "victims": sorted({c.subject for c in e.changes if c.field in ("exists", "body")})})
    leaves, joins = [], []
    for e in w.log:
        if e.kind in ("commitment.ended", "commitment.made"):
            a = causing_act(w, e)
            subj = (a.payload or {}).get("subject") if a is not None and isinstance(a.payload, dict) else None
            if subj and str(subj).startswith("fac_"):
                (leaves if e.kind == "commitment.ended" else joins).append((e.emitted_at, a.actor, subj))
    defect = [(t, who, f, [j for j in joins if j[1] == who and j[0] >= t and j[2] != f]) for (t, who, f) in leaves]
    strife_verbs = {"march","raze","seize","declare","arrest","capture","fight","accept","surrender","recruit","establish",
                    "found","evade / defy","sabotage","requisition","move","migrate","give","succeed","confer","dispatch"}
    acts = Counter()
    for e in w.log:
        a = causing_act(w, e)
        if a is not None and a.verb in strife_verbs:
            acts[(a.verb, e.kind)] += 1
    return {"deaths": deaths, "faction_leaves": len(leaves), "defections": [d for d in defect if d[3]],
            "leaves": leaves[:20], "strife_verb_events": {f"{v}|{k}": n for (v, k), n in acts.most_common()},
            "seats_held": sum(1 for o in w.offices if any(t.kind == "hold" and t.live and t.object == o for t in w.tenures)),
            "seats": len(w.offices), "persons": len(w.persons)}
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
        open(out + f"_chains_{i+1}.json", "w").write(json.dumps(chains(), default=str, indent=1))
        open(out + f"_verbs_{i+1}.json", "w").write(json.dumps(dict(att.most_common())))
print(f"done {time.time()-t0:.0f}s", file=log, flush=True)

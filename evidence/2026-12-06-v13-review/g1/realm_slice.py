"""G1 realm FIRES/FORMS reading for the justice/custody slice. Read-only scratch; never edits the repo.
usage: python -I realm_slice.py SEED SEASONS  (run from /home/user/ttrpg with sys.path insert)"""
import sys, time, json
sys.path.insert(0, "/home/user/ttrpg")
from collections import Counter, defaultdict
from engine.season.boot.realm import build_realm
from engine.season.harness.aperture import instrumented_season
from engine.season.harness.corpus_run import attempts
from engine.season.state.carriers import subject_of

SLICE = ["arrest", "capture", "interrogate", "pardon", "forgive", "open_case", "determine", "release",
         "create_record", "destroy_record", "forge", "carry", "petition", "revoke", "seize", "raze", "issue",
         "requisition", "exchange", "fight", "challenge", "accept"]
KINDS = ("arrest.", "person.captured", "detention.ended", "ban.ended", "case.", "matter.", "confession",
         "interrogation", "pardon", "forgive", "stance.moved", "determine", "tenure.opened", "tenure.closed",
         "rung.razed", "requisition.taken", "dispensation.issued", "person.died", "capture.")

seed, seasons = int(sys.argv[1]), int(sys.argv[2])
t0 = time.time()
w = build_realm(seed)
t1 = time.time()
r = instrumented_season(w, seasons)
t2 = time.time()
out = {"seed": seed, "seasons": seasons, "build_s": round(t1 - t0, 1), "run_s": round(t2 - t1, 1),
       "persons": len(w.persons), "acts": r["acts"], "hash": r["hash"]}
formed = Counter()
for pid, vs in r["formed"].items():
    for v in vs:
        formed[v] += 1
att = Counter(); ex = Counter(); ref = Counter()
for side, c in (("attempted", att), ("executed", ex), ("refused", ref)):
    for pid, cc in r[side].items():
        for v, n in cc.items():
            c[v] += n
out["verbs"] = {v: {"formed_persons": formed[v], "att": att[v], "ex": ex[v], "ref": ref[v],
                    "ref_kinds": r["refusal_kinds"].get(v, {})} for v in SLICE}
kc = Counter(e.kind for e in w.log if e.kind.startswith(KINDS))
out["kinds"] = dict(sorted(kc.items()))
# acts of the core slice with subject and outcome kinds
evs_by_act = defaultdict(list)
for e in w.log:
    for c in (e.causes or ()):
        evs_by_act[c].append(e.kind)
rows = []
for a, made, no in attempts(w, seasons):
    if a.verb in ("arrest", "capture", "interrogate", "pardon", "forgive", "open_case", "determine", "release",
                  "destroy_record"):
        rows.append({"verb": a.verb, "actor": a.actor, "via": a.via, "subject": subject_of(a),
                     "made": bool(made), "refused": list(no) if no else [], "kinds": evs_by_act.get(a.id, [])[:6]})
out["slice_acts"] = rows
out["restraints"] = [{"kind": t.kind, "subject": t.subject, "object": t.object, "since": t.since, "until": t.until}
                     for t in w.tenures if t.kind in ("detain", "ban")]
out["docket"] = [{k: (str(v) if not isinstance(v, (int, str, type(None))) else v) for k, v in it.items()}
                 for it in (w.docket or [])][:40]
out["docket_len"] = len(w.docket or [])
json.dump(out, open(f"/tmp/claude-0/s/820534643000/scratchpad/g1/realm_{seed}_{seasons}.json", "w"), indent=1, default=str)
print("done", out["build_s"], out["run_s"], out["acts"], out["hash"])

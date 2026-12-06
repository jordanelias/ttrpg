"""C-JUSTICE realm FIRES reading: does a computed crime ever meet a computed accusation/trial? Read-only scratch.
usage: python realm_chain.py SEED SEASONS"""
import sys, time, json
sys.path.insert(0, "/home/user/ttrpg")
from collections import Counter, defaultdict
from engine.season.boot.realm import build_realm
from engine.season.harness.aperture import instrumented_season
from engine.season.harness.corpus_run import attempts
from engine.season.state.carriers import subject_of
from engine.season.data.rosters import COVERT_KINDS

seed, seasons = int(sys.argv[1]), int(sys.argv[2])
t0 = time.time(); w = build_realm(seed); t1 = time.time()
r = instrumented_season(w, seasons); t2 = time.time()
out = {"seed": seed, "seasons": seasons, "run_s": round(t2 - t1, 1), "acts": r["acts"], "hash": r["hash"],
       "covert_kinds": sorted(COVERT_KINDS)}
act_of = {}
for a, made, no in attempts(w, seasons):
    act_of[a.id] = (a, bool(made), list(no) if no else [])
# covert deeds and who knows the hand
deeds = []
for e in w.log:
    if e.kind in COVERT_KINDS or e.kind in ("compliance.withheld",):
        doer = None
        for c in (e.causes or ()):
            if c in act_of:
                doer = act_of[c][0].actor; verb = act_of[c][0].verb; break
        else:
            verb = None
        knowers_hand = sorted({p.id for p in w.persons.values() for cl in p.ledger
                               if cl.predicate == e.kind and getattr(cl, "doer", None) == doer and doer and p.id != doer})
        knowers_any = sorted({p.id for p in w.persons.values() for cl in p.ledger if cl.predicate == e.kind and p.id != doer
                              and cl.when == e.emitted_at})
        deeds.append({"kind": e.kind, "tick": e.emitted_at, "doer": doer, "verb": verb, "knowers_hand": len(knowers_hand),
                      "knowers_kind_same_tick": len(knowers_any)})
out["deeds"] = deeds
doers = {d["doer"] for d in deeds if d["doer"]}
JUST = ("open_case", "petition", "carry", "determine", "arrest", "capture", "interrogate", "pardon", "speak", "issue",
        "research", "examine", "reconstruct", "surveil", "interview", "tell")
rows = Counter(); on_doer = Counter(); detail = []
for aid, (a, made, no) in act_of.items():
    if a.verb in JUST:
        s = subject_of(a); to = (a.payload or {}).get("to")
        rows[(a.verb, made)] += 1
        if s in doers or to in doers:
            on_doer[(a.verb, made)] += 1
            if a.verb in ("open_case", "petition", "carry", "determine", "arrest", "speak", "tell"):
                detail.append({"verb": a.verb, "actor": a.actor, "subject": s, "to": to, "made": made, "no": no[:2]})
out["justice_acts"] = {f"{v}|{'ex' if m else 'no'}": n for (v, m), n in sorted(rows.items())}
out["justice_acts_on_a_doer"] = {f"{v}|{'ex' if m else 'no'}": n for (v, m), n in sorted(on_doer.items())}
out["detail_on_doer"] = detail[:40]
kc = Counter(e.kind for e in w.log if e.kind.startswith(("case.", "matter.", "petition.", "finding.", "conclusion.",
             "speech.", "arrest", "detention", "confession", "record.forged", "person.died", "site.damaged", "news.told")))
out["kinds"] = dict(sorted(kc.items()))
out["docket"] = [{k: str(v) for k, v in it.items()} for it in (w.docket or [])][:20]
json.dump(out, open(f"/tmp/claude-0/s/820534643000/scratchpad/c_justice/realm_{seed}_{seasons}.json", "w"), indent=1, default=str)
print("done", out["run_s"], out["acts"], out["hash"])

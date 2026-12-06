"""C-JUSTICE: the repo's own crime->justice scenario (`harness/scenarios.py` inquiry row) played as shipped. Read-only.
usage: python inq.py SEED SEASONS"""
import sys, json
sys.path.insert(0, "/home/user/ttrpg")
from collections import Counter, defaultdict
from engine.season.harness import scenarios as SC
from engine.season.state.carriers import subject_of

import dataclasses
seed, seasons = int(sys.argv[1]), int(sys.argv[2])
ARM = sys.argv[3] if len(sys.argv) > 3 else "ship"
if ARM == "det":   # PROXY ARM: `determine` added to the Cut A verb set (H-497's diagnostic, re-run at 4 seasons)
    SC.SCENARIOS["inquiry"] = dataclasses.replace(SC.SCENARIOS["inquiry"], verbs=SC.CUT_A_VERBS | {"determine"})
res = SC.run("inquiry", seed, seasons)
w = res["world"]
premise = set(res["premise"])
evs = defaultdict(list)
for e in w.log:
    for c in (e.causes or ()):
        evs[c].append(e.kind)
acts = []
for a in w.acts:
    aid = a.id
    if aid in premise:
        continue
    acts.append((a.tick if hasattr(a, "tick") else None, a.actor, a.verb, subject_of(a), (a.payload or {}).get("to"), evs.get(aid, [])[:3]))
JUST = {"determine", "open_case", "petition", "carry", "determine", "tell", "lie", "research", "examine", "reconstruct", "surveil", "give", "speak", "create_record"}
byv = Counter((a[1], a[2]) for a in acts)
just_rows = [a for a in acts if a[2] in JUST]
def claims(pid, pred=None):
    p = w.persons.get(pid)
    if p is None: return []
    return [(c.subject, str(c.predicate), str(c.value)[:30], c.source, getattr(c, "doer", None)) for c in p.ledger
            if (pred is None or pred in str(c.predicate)) and ("forg" in str(c.predicate) or "concluded" in str(c.predicate) or "given" in str(c.predicate))]
out = {"seed": seed, "ending": res["ending"], "kind": res["kind"], "tick": res["tick"], "hash": res["hash"],
       "seasons": res["seasons"], "named_and_actor": SC.named_and_actor(w, SC.INVESTIGATOR_SEAT),
       "acts_by_person_verb": {f"{k[0]}|{k[1]}": n for k, n in sorted(byv.items())},
       "justice_acts": just_rows,
       "witness_claims": claims("p_witness"), "holder_claims": claims("p_holder"),
       "investigator_claims": claims("p_investigator"), "bench_a_claims": claims("p_bench_a"),
       "kinds": dict(Counter(e.kind for e in w.log if e.kind.split(".")[0] in
                     ("case", "matter", "petition", "finding", "conclusion", "speech", "record", "news", "determine", "inquiry", "carry", "tell"))),
       "docket": [{k: str(v) for k, v in it.items()} for it in (w.docket or [])],
       "disposed": SC.disposed(w)}
json.dump(out, open(f"/tmp/claude-0/s/820534643000/scratchpad/c_justice/inq_{seed}_{seasons}_{ARM}.json", "w"), indent=1, default=str)
print(seed, out["ending"], out["tick"], out["hash"][:12], "named:", out["named_and_actor"], "kinds:", out["kinds"])

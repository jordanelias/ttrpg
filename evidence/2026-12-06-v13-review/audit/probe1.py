"""One-season application probe (auditor's; not kept in the repo). Seed 0, shipped realm, shipped chooser
(same composition as trace/run_probe.py). Observes what the trace's static claims predict."""
import sys, time, json
from collections import Counter
sys.path.insert(0, "/home/user/ttrpg")
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.harness import probes as P
from engine.season.decision import standing_of
from engine.season.data.rosters import PERSON_PREDICATES

w = build_realm(0)
out = {}
out["offices_upkeep_nonNone"] = sum(1 for o in w.offices.values() if getattr(o, "upkeep", None) is not None) if hasattr(w, "offices") else "no w.offices"
out["offices_binds_nonNone"] = sum(1 for o in w.offices.values() if getattr(o, "binds", None) is not None) if hasattr(w, "offices") else "no w.offices"
out["n_offices"] = len(getattr(w, "offices", {}) or {})
out["rungs_with_sites_list"] = sum(1 for r in w.rungs.values() if getattr(r, "sites", None))
out["rungs_with_dates_list"] = sum(1 for r in w.rungs.values() if getattr(r, "dates", None))
out["boot_person_pred_claims"] = sum(1 for p in w.persons.values() for c in p.ledger if c.predicate in PERSON_PREDICATES)
d = SeasonDriver(w)
ch = P.chooser(w, verbs=resolvable_verbs())
t0 = time.time()
d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
out["elapsed"] = round(time.time() - t0, 1)
scale = w.fixtures.get("condition_scale")
st = Counter(standing_of(p, w.fixtures, w.tick) == scale for p in w.persons.values())
out["standing_eq_scale"] = dict(st)
out["person_pred_claims"] = sum(1 for p in w.persons.values() for c in p.ledger if c.predicate in PERSON_PREDICATES)
out["acts_stratum_non4"] = sum(1 for a in d.resolved if a.stratum != 4)
out["acts_contests_nonempty"] = sum(1 for a in d.resolved if a.contests)
out["acts_changes_nonempty"] = sum(1 for a in d.resolved if a.changes)
out["n_resolved"] = len(d.resolved)
short = getattr(w, "_subsistence_shortfall", {})
out["subsistence_shortfall_entries"] = len(short) if hasattr(short, "__len__") else str(short)
out["shortfall_claims"] = sum(1 for p in w.persons.values() for c in p.ledger if str(c.predicate).startswith("shortfall"))
kinds = Counter(e.kind for e in w.log)
out["scar_taken_events"] = kinds.get("scar.taken", 0)
out["scar_taken_claims"] = sum(1 for p in w.persons.values() for c in p.ledger if c.predicate == "scar.taken")
out["act_refused_events"] = kinds.get("act.refused", 0)
out["act_ineligible_events"] = kinds.get("act.ineligible", 0)
out["refusal_kinds"] = sum(v for k, v in kinds.items() if k.endswith((".refused", ".unauthorized")))
out["rung_yield_set"] = sum(1 for r in w.rungs.values() if getattr(r, "yield", None))
out["dates_fired"] = sum(1 for dd in w.dates.values() if dd.get("fired"))
print(json.dumps(out, indent=1, sort_keys=True, default=str))

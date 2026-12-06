"""run_probe.py -- the EXECUTION evidence for the trace (CLAUDE.md §0.2: done means it runs).

Builds the shipped realm (`engine/season/boot/realm.py::build_realm(seed)`), plays N seasons with the
shipped chooser (`harness/populated.py::run`, the same composition `tools/m1_acceptance.py`'s populated
rows use), and dumps what the run actually did:

  * every Event kind in `w.log`, with a count, the step that logged it (from the receipt's driver /
    `emitted_at`), and whether that Event was handed to WITNESS (an Event id that is a `causes[0]` of a
    `claim.deposited`, i.e. it produced at least one deposit);
  * every Claim predicate in every ledger (and its stem: the part before the first ':'), with sources;
  * every gate write `World.writes` recorded: (record_kind, fieldname, step) -> count;
  * the verbs the fold resolved (`d.resolved`) and the refusal kinds emitted per verb.

Usage:  python run_probe.py --seeds 0 --seasons 2 --out run_probe.json
Run from the repo root (it imports `engine.season`).
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from collections import Counter, defaultdict

sys.path.insert(0, ".")


def run_one(seed: int, seasons: int) -> dict:
    from engine.season.boot.realm import build_realm
    from engine.season.loop.driver import SeasonDriver, resolvable_verbs
    from engine.season.harness import probes as P

    w = build_realm(seed)
    d = SeasonDriver(w)
    ch = P.chooser(w, verbs=resolvable_verbs())
    t0 = time.time()
    for _ in range(seasons):
        d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    elapsed = time.time() - t0

    kinds = Counter(e.kind for e in w.log)
    # which logged Event ids caused a deposit (claim.deposited's causes[0] is the witnessed Event)
    deposited_from = set()
    for e in w.log:
        if e.kind == "claim.deposited" and e.causes:
            deposited_from.add(e.causes[0])
    kinds_witnessed = Counter(e.kind for e in w.log if e.id in deposited_from)
    # Event kinds that reached a ledger as an event-kind claim predicate
    preds = Counter()
    pred_sources = defaultdict(Counter)
    for p in w.persons.values():
        for c in p.ledger:
            preds[c.predicate] += 1
            pred_sources[c.predicate][c.source] += 1
    stems = Counter()
    for k, n in preds.items():
        stems[str(k).split(":")[0]] += n
    writes = Counter()
    for (thing, wclass, sname, rk, fld, driver) in w.writes:
        writes[f"{rk}.{fld}@{sname}"] += 1
    verbs = Counter(a.verb for a in d.resolved)
    by_verb_kind = defaultdict(Counter)
    for eid, a in d.act_of.items():
        pass
    for e in w.log:
        a = d.act_of.get(e.id)
        if a is not None:
            by_verb_kind[a.verb][e.kind] += 1
    return dict(seed=seed, seasons=seasons, elapsed_s=round(elapsed, 1), log_len=len(w.log),
                kinds=dict(sorted(kinds.items())), kinds_witnessed=dict(sorted(kinds_witnessed.items())),
                predicates=dict(sorted((str(k), v) for k, v in preds.items())),
                predicate_sources={str(k): dict(v) for k, v in sorted(pred_sources.items(), key=lambda x: str(x[0]))},
                predicate_stems=dict(sorted(stems.items())),
                writes=dict(sorted(writes.items())),
                verbs_resolved=dict(sorted(verbs.items())),
                verb_kinds={v: dict(sorted(c.items())) for v, c in sorted(by_verb_kind.items())},
                content_hash=w.content_hash())


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", default="0")
    ap.add_argument("--seasons", type=int, default=2)
    ap.add_argument("--out", default="run_probe.json")
    a = ap.parse_args()
    out = [run_one(int(s), a.seasons) for s in a.seeds.split(",")]
    with open(a.out, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    for r in out:
        print(f"seed {r['seed']}: {r['seasons']} seasons in {r['elapsed_s']}s, log {r['log_len']}, "
              f"{len(r['kinds'])} kinds, {len(r['predicates'])} predicates, hash {r['content_hash'][:16]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

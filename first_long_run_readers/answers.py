"""Reading 7, the second way: acts whose OCCASION is a claim of a great event. usage: python3 answers.py SCRATCH

Each act's `occasion.about` names the claim it answers; the claim's predicate is looked up in the actor's memory as `soak` wrote it
at the end of that season (or the season before). Great events as decision B7 lists them: a death, a defeat, a lost town, a plot found.
A death is a claim that a named person who really is gone does not exist (`exists:Person` = 0).
`plot` counts any `plot.*` predicate: no event means "a plot was found out", so that line is an over-count of it.
"""
import json, sys
from collections import Counter
from pathlib import Path

S = Path(sys.argv[1])
GROUPS = {"defeat": ("field.lost",), "lost town": ("rung.seized", "rung.razed", "place.surrendered"),
          "plot": ("plot.laid", "plot.joined", "plot.declined", "plot.refused")}
for arm in ("long", "crowd"):
    for seed in (0, 1, 2):
        d = S / arm / f"w{seed}" / f"seed{seed}_first"
        if not (d / "acts.jsonl").exists():
            continue
        by = {}
        for a in map(json.loads, open(d / "acts.jsonl")):
            by.setdefault(a["batch"], []).append(a)
        prev, out = {}, []
        named = [set(json.loads(l)["named"]) for l in open(d / "reader.jsonl")]
        dead = set().union(*named) - named[-1]     # named people who were there once and are gone
        for b in sorted(by):
            f = d / f"persons_b{b}.jsonl"
            if not f.exists():
                break
            wanted = {(a["actor"], (a["occasion"] or {}).get("about")) for a in by[b]}
            now = {}
            for p in map(json.loads, open(f)):
                for c in p["ledger"]:
                    if (p["id"], c["id"]) in wanted or c["predicate"].startswith(("field.", "rung.", "place.", "plot.")):
                        now[(p["id"], c["id"])] = (c["predicate"], c["subject"], c["value"])
            hit, asked, found = Counter(), 0, 0
            for a in by[b]:
                o = a["occasion"] or {}
                if o.get("source") != "claim_landed":
                    continue
                asked += 1
                k = (a["actor"], o.get("about"))
                pred = now.get(k, prev.get(k))
                if pred is None:
                    continue
                found += 1
                pred, subject, value = pred
                if pred == "exists:Person" and str(value) in ("0", "False") and subject in dead:
                    hit["death"] += 1
                for g, preds in GROUPS.items():
                    if pred.startswith(preds):
                        hit[g] += 1
            prev = now
            out.append((b + 1, dict(hit), f"{found}/{asked} traced of {len(by[b])} acts"))
        print(arm, seed)
        for row in out:
            print("   season", row[0], row[1], "|", row[2])

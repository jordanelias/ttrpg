"""The measures added for the second run: forging share, wars, meetings, fights and challenges by cause, seconds per season.

usage: python3 -I added.py RUNDIR [WORLD ...]     (RUNDIR/long/w{n}/seed{n}_first, as `long_run.py --who all` writes it)

A cause is what `soak` records as the act's occasion. `asked` = another person put it to the actor. `claim_landed` = news
reached the actor; the news is named by the claim's predicate, looked up in the actor's memory at the end of that season
(or the one before). Anything not found there is printed as `news, not traced`.
Meetings are counted only where the run's reader recorded them (`meetings` in reader.jsonl).
"""
import json, sys
from collections import Counter
from pathlib import Path

S = Path(sys.argv[1])
WARS = ("civil_war", "foreign_war")
FIGHTING = ("challenge", "fight", "march")


def lines(p):
    return [json.loads(l) for l in open(p)]


def table(seed):
    d = S / "long" / f"w{seed}" / f"seed{seed}_first"
    R, SS, A = lines(d / "reader.jsonl"), lines(d / "seasons.jsonl"), lines(d / "acts.jsonl")
    last = R[-1]["troubles"]
    out, prev = [], {}
    for i in range(1, len(R)):
        acts = [a for a in A if a["batch"] == i - 1]
        forge = sum(a["verb"] == "forge" for a in acts)
        f = d / f"persons_b{i - 1}.jsonl"
        now = {}
        if f.exists():
            wanted = {(a["actor"], (a["occasion"] or {}).get("about")) for a in acts if a["verb"] in FIGHTING}
            for p in lines(f):
                for c in p["ledger"]:
                    if (p["id"], c["id"]) in wanted:
                        now[(p["id"], c["id"])] = c["predicate"]
        causes = {v: Counter() for v in FIGHTING}
        for a in acts:
            if a["verb"] in FIGHTING:
                o = a["occasion"] or {}
                src = o.get("source")
                if src == "claim_landed":
                    k = (a["actor"], o.get("about"))
                    src = "news: " + now.get(k, prev.get(k, "not traced"))
                causes[a["verb"]][src] += 1
        prev = now
        r = R[i]
        out.append({"season": i, "wall_s": round(SS[i - 1]["wall_s"]), "acts": len(acts), "forge": forge,
                    "forge_share": round(forge / max(1, len(acts)), 3),
                    "wars_opened": sum(1 for t in last if t[0] in WARS and t[4] == i - 1),
                    "wars_ended": sum(1 for t in last if t[0] in WARS and t[6] == i - 1),
                    "war_declared": r["events"].get("war.declared", 0),
                    "meetings": r.get("meetings"), "meetings_by_named": r.get("meetings_by_named"), "written": r.get("written"),
                    "challenge": sum(causes["challenge"].values()), "fight": sum(causes["fight"].values()),
                    "march": sum(causes["march"].values()),
                    "battles": r["events"].get("field.won", 0) + r["events"].get("field.drawn", 0),
                    "causes": {k: dict(v) for k, v in causes.items() if v}})
    return out


for seed in (int(x) for x in (sys.argv[2:] or ("0", "1", "2"))):
    if not (S / "long" / f"w{seed}" / f"seed{seed}_first" / "acts.jsonl").exists():
        continue
    rows = table(seed)
    print(f"\n== world {seed}")
    keys = [k for k in rows[0] if k != "causes"]
    print(" | ".join(keys))
    for r in rows:
        print(" | ".join(str(r[k]) for k in keys))
    total = {v: Counter() for v in FIGHTING}
    for r in rows:
        for v, c in r["causes"].items():
            total[v].update(c)
    for v, c in total.items():
        print(f"{v}: {sum(c.values())} acts by cause:", dict(c.most_common()))
    print("challenges and fights by season and cause:")
    for r in rows:
        both = Counter()
        for v in ("challenge", "fight"):
            both.update(r["causes"].get(v, {}))
        print(f"   season {r['season']}:", dict(both.most_common()))

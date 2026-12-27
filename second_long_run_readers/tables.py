"""The side-by-side figures of second_long_run.md.

usage: python3 -I tables.py FIRST SECOND RERUN
  FIRST, SECOND: run directories as `analyse.py` reads them.  RERUN: the first tree run again with the meetings reader.
"""
import json, subprocess, sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent
FIRST, SECOND, RERUN = (Path(a) for a in sys.argv[1:4])
GROUPS = (("a hearing matter", "news: matter."), ("a date set or come due", "news: date."), ("something seen", "news: seen"),
          ("news told or left untold", "news: news."), ("own need", "need"), ("put to them by another", "asked"), ("other news", ""))


def lines(p):
    return [json.loads(l) for l in open(p)]


def added(run):
    """added.py's rows per world, re-read from its own functions."""
    src = (HERE / "added.py").read_text().split("\nfor seed in (int")[0]
    ns = {"__name__": "added"}
    argv, sys.argv = sys.argv, ["added.py", str(run)]
    exec(compile(src, "added.py", "exec"), ns)
    sys.argv = argv
    return [ns["table"](w) for w in (0, 1, 2)]


def group(cause):
    return next(name for name, start in GROUPS if cause.startswith(start))


a, b, m = added(FIRST), added(SECOND), added(RERUN)


def three(rows, i, key):
    return "/".join(str(r[i][key]) for r in rows)


print("| Season | Forging share, first | second | Wars opened/ended, first | second | Meetings, first | second | Battles, first | second | Seconds, first | second |")
print("|" + "---|" * 11)
for i in range(12):
    pct = lambda rows: "/".join(f"{100 * r[i]['forge_share']:.0f}" for r in rows) + "%"
    war = lambda rows: "/".join(f"{r[i]['wars_opened']}-{r[i]['wars_ended']}" for r in rows)
    print(f"| {i+1} | {pct(a)} | {pct(b)} | {war(a)} | {war(b)} | {three(m, i, 'meetings')} | {three(b, i, 'meetings')} "
          f"| {three(a, i, 'battles')} | {three(b, i, 'battles')} | {three(a, i, 'wall_s')} | {three(b, i, 'wall_s')} |")

print("\n| Season | " + " | ".join(g for g, _ in GROUPS) + " | All, second | All, first |")
print("|" + "---|" * (len(GROUPS) + 3))
tot_b, tot_a = Counter(), Counter()
for i in range(12):
    c, d = Counter(), Counter()
    for rows, into in ((b, c), (a, d)):
        for r in rows:
            for v in ("challenge", "fight"):
                for k, n in r[i]["causes"].get(v, {}).items():
                    into[group(k)] += n
    tot_b.update(c); tot_a.update(d)
    print(f"| {i+1} | " + " | ".join(str(c[g]) for g, _ in GROUPS) + f" | {sum(c.values())} | {sum(d.values())} |")
print("| all, second | " + " | ".join(str(tot_b[g]) for g, _ in GROUPS) + f" | {sum(tot_b.values())} | |")
print("| all, first | " + " | ".join(str(tot_a[g]) for g, _ in GROUPS) + f" | | {sum(tot_a.values())} |")

for name, run, rows in (("first", FIRST, a), ("second", SECOND, b), ("rerun", RERUN, m)):
    print("\n==", name)
    for w in range(3):
        d = run / "long" / f"w{w}" / f"seed{w}_first"
        A = lines(d / "acts.jsonl")
        R = lines(d / "reader.jsonl")
        fights = sum(x["verb"] == "fight" for x in A)
        print(f"w{w}: forge {sum(x['verb']=='forge' for x in A)}/{len(A)}={100*sum(x['verb']=='forge' for x in A)/len(A):.1f}%"
              f" challenges {sum(x['verb']=='challenge' for x in A)} fights {fights} marches {sum(x['verb']=='march' for x in A)}"
              f" battles {sum(r['battles'] for r in rows[w])} tenure.opened {sum(r['events'].get('tenure.opened',0) for r in R[1:])}"
              f" plot.laid {sum(r['events'].get('plot.laid',0) for r in R[1:])} war.declared {sum(r['events'].get('war.declared',0) for r in R[1:])}"
              f" written_s1 {rows[w][0]['written']} written_s12 {rows[w][11]['written']}")

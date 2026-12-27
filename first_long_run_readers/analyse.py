"""Reads what `long_run.py` and `harness/soak.py` wrote and prints the FIRST LONG RUN tables. Reads only; writes nothing.

usage: python3 analyse.py SCRATCH      (SCRATCH/long/w{0,1,2} and SCRATCH/crowd/w{0,1,2})

Definitions used, each the plain reading of decision B7 (`decisions_b.md` question 7):
- a season is one `d.season` call; four make a year.
- heads: summed weight of the town crowds. Hungry town: `world_q.hunger` reads `starving` at season end.
- fully manned: a producing place whose `labour_ratios` factor is 1.
- a great event (reading 7): an act whose `occasioned_by` (soak's own field) names one of GREAT.
"""
import json, statistics, sys
from collections import Counter, defaultdict
from pathlib import Path

S = Path(sys.argv[1])
GREAT = ("person.died", "field.lost", "rung.razed", "rung.seized", "place.surrendered")
MAJOR = ("contested", "civil_war", "foreign_war", "occupation", "dearth", "schism")


def lines(p):
    return [json.loads(l) for l in open(p)] if p.exists() else []


def load(arm, seed):
    d = S / arm / f"w{seed}" / f"seed{seed}_first"
    return lines(d / "reader.jsonl"), lines(d / "seasons.jsonl"), lines(d / "acts.jsonl"), lines(d / "EXCEPTIONS.jsonl"), d


def spells(series):
    """series: list of sets, one per snapshot. Returns (lengths of closed spells, lengths of open spells)."""
    since, closed = {}, []
    for t, now in enumerate(series):
        for k in now:
            since.setdefault(k, t)
        for k in list(since):
            if k not in now:
                closed.append(t - since.pop(k))
    return closed, [len(series) - t for t in since.values()]


for arm in ("long", "crowd"):
    for seed in (0, 1, 2):
        R, SS, A, X, d = load(arm, seed)
        if not R:
            continue
        n = len(R) - 1
        world = json.load(open(d / "WORLD.json"))
        print(f"\n===== {arm} world {seed}: {n} seasons, end_reason={world['end_reason']}, exceptions={len(X)}, head={world['git_head'][:9]}")
        print("-- per season")
        print("s | wall_s | acts | events | heads | named | hungry/towns | vacant/offices | major open | major closed | plots live | endings | rss_mb | hash")
        for i in range(1, n + 1):
            r, s = R[i], SS[i - 1]
            tr = r["troubles"]
            print(f"{i} | {s['wall_s']:.0f} | {s['acts']} | {s['events']} | {r['heads']} | {len(r['named'])} | "
                  f"{sum(b == 'starving' for b in r['bands'].values())}/{len(r['towns'])} | {len(r['vacant'])}/{r['offices']} | "
                  f"{sum(1 for t in tr if t[7] and t[5] is None)} | {sum(1 for t in tr if t[7] and t[5] is not None)} | "
                  f"{len(r['plots_live'])} | {r['endings_reached']} | {s['peak_rss_mb']} | {s['hash'][:12]}")
        print("B7.1 heads: start", R[0]["heads"], "lowest", min(r["heads"] for r in R), "end", R[-1]["heads"])
        print("B7.2 fully manned condition, by season (mean of 1000; n):")
        for k in ("field", "harbour", "seam"):
            print("  ", k, [(None if r["cond"].get(k, {}).get("full_mean") is None else round(r["cond"][k]["full_mean"]), r["cond"].get(k, {}).get("full_n")) for r in R])
        share = [sum(b == "starving" for b in r["bands"].values()) / len(r["towns"]) for r in R[1:]]
        print("B7.3 hungry share by season", [round(x, 3) for x in share], "mean", round(statistics.mean(share), 3))
        causes = Counter(c for r in R for _, c in r["hunger_began"])
        print("     hunger starts by recorded cause", dict(causes), "ends", sum(len(r["hunger_ended"]) for r in R))
        standing, series = set(), []
        for r in R:
            standing |= {t for t, _ in r["hunger_began"]}
            standing -= set(r["hunger_ended"])
            series.append(set(standing))
        c, o = spells(series)
        print(f"B7.4 hunger spells: ended {len(c)} (within 4 seasons {sum(x <= 4 for x in c)}), still open {len(o)} (open more than 4 seasons {sum(x > 4 for x in o)})")
        ec, eo = spells([set(r["empty_of_residents"]) & set(r["towns"]) for r in R])
        razed = sorted(set(R[0]["towns"]) - set(R[-1]["towns"]))
        founded = sorted(set(R[-1]["towns"]) - set(R[0]["towns"]))
        print(f"     towns: start {len(R[0]['towns'])} end {len(R[-1]['towns'])}, razed {len(razed)}, founded {len(founded)}; "
              f"emptied-of-residents spells: refilled {len(ec)}, still empty {len(eo)}")
        vc, vo = spells([set(r["vacant"]) for r in R])
        print(f"     offices: spells filled {len(vc)} (within 4 seasons {sum(x <= 4 for x in vc)}), still vacant {len(vo)} (vacant over 4 seasons {sum(x > 4 for x in vo)}); vacant at start {len(R[0]['vacant'])}, at end {len(R[-1]['vacant'])}")
        new = set().union(*(set(r["named"]) for r in R)) - set(R[0]["named"])
        print(f"B7.5 cast: start {len(R[0]['named'])} end {len(R[-1]['named'])} new ever {len(new)} gone {len(set(R[0]['named']) - set(R[-1]['named']))}")
        kinds = defaultdict(lambda: [0, 0, 0])
        for t in R[-1]["troubles"]:
            kinds[t[0]][0] += 1
            kinds[t[0]][1] += t[5] is not None
            kinds[t[0]][2] += t[4] == t[6]
        print("B7.6 troubles over the run {kind: [begun, ended, ended in the season it began]}", dict(kinds),
              "major kinds never begun:", [k for k in MAJOR if k not in kinds])
        print("     per season, majors (begun/ended) by opening/closing season:")
        for i in range(0, n + 1):
            tr = R[i]["troubles"] if i == n else R[-1]["troubles"]
            b = Counter(t[0] for t in R[-1]["troubles"] if t[4] == i)
            e = Counter(t[0] for t in R[-1]["troubles"] if t[6] == i)
            if i < n:
                print(f"       tick {i}: begun {dict(b)} ended {dict(e)}")
        print("     NB ticks are 0-based: tick 0 is the first season")
        print("new wars / plots / grants / forging, per season:")
        print("s | war troubles begun | war troubles ended | war.declared | plot.laid | plots gone | plot.joined | record.forged | forge acts | tenure.opened | new records by form")
        for i in range(1, n + 1):
            r, ev = R[i], R[i]["events"]
            wars = ("civil_war", "foreign_war")
            wb = sum(1 for t in R[-1]["troubles"] if t[0] in wars and t[4] == i - 1)
            we = sum(1 for t in R[-1]["troubles"] if t[0] in wars and t[6] == i - 1)
            gone = len(set(R[i - 1]["plots_live"]) - set(r["plots_live"]))
            forge = sum(1 for a in A if a["batch"] == i - 1 and a["verb"] == "forge")
            print(f"{i} | {wb} | {we} | {ev.get('war.declared', 0)} | {ev.get('plot.laid', 0)} | {gone} | {ev.get('plot.joined', 0)} | "
                  f"{ev.get('record.forged', 0)} | {forge} | {ev.get('tenure.opened', 0)} | {r['new_records']}")
        print("B7.7 acts answering a great event, per season:")
        great = []
        for i in range(n):
            great.append(sum(1 for a in A if a["batch"] == i and any(o["kind"] in GREAT for o in a["occasioned_by"])))
        print("  ", great, "first year", sum(great[:4]), "last year", sum(great[-4:]),
              "| great events per season", [sum(R[i]["events"].get(k, 0) for k in GREAT) for i in range(1, n + 1)])
        print("B7.8 top act by season (share of all acts):")
        tops = []
        for i in range(n):
            c = Counter(a["verb"] for a in A if a["batch"] == i)
            v, k = c.most_common(1)[0] if c else (None, 0)
            tops.append((v, round(k / max(1, sum(c.values())), 3), len(c)))
        print("  ", tops, "seasons after year 1 over a quarter:", sum(1 for _, s, _ in tops[4:] if s > 0.25), "of", len(tops[4:]))
        print("reactions: share of successful acts whose antecedents include another person's act, per season")
        rx = []
        for i in range(n):
            ok = [a for a in A if a["batch"] == i and a["made"] and not a["refused"]]
            other = [a for a in ok if any(o["antecedent_actor"] not in (None, a["actor"]) for o in a["occasioned_by"])]
            rx.append((len(other), len(ok), round(len(other) / max(1, len(ok)), 3)))
        print("  ", rx)
        print("refused acts per season:", [(sum(1 for a in A if a["batch"] == i and a["refused"]), sum(1 for a in A if a["batch"] == i)) for i in range(n)])
        refs = [x for r in R for x in r["refusals"]]
        print("refusal events", len(refs), "with any recorded condition", sum(1 for x in refs if x["observed"]))
        print("memory (items held per person) by season: named median/mean/max | crowds median/mean/max | added per named person")
        prev = None
        for i in range(0, n + 1):
            led, named = R[i]["ledger"], R[i]["named"]
            a_ = [v for k, v in led.items() if k in named]
            b_ = [v for k, v in led.items() if k not in named]
            m = statistics.mean(a_)
            print(f"  {i}: {statistics.median(a_):.0f}/{m:.0f}/{max(a_)} | {statistics.median(b_):.0f}/{statistics.mean(b_):.0f}/{max(b_)} | "
                  f"{'' if prev is None else round(m - prev)} | named at 3200: {sum(v >= 3200 for v in a_)}/{len(a_)}")
            prev = m
        print("endings reached:", sorted({e for r in R for e in r["endings_reached"]}), "| near at end:", R[-1]["endings_near"])
        print("act mix, whole run, top 8:", Counter(a["verb"] for a in A).most_common(8))

print("\n===== the three worlds side by side (everyone acting), world 0 / 1 / 2")
runs = [load("long", s) for s in (0, 1, 2)]
if all(len(r[0]) > 1 for r in runs):
    def cell(f, i):
        return "/".join(str(f(r, i)) for r in runs)

    def tr(kinds, col):
        return lambda r, i: sum(1 for t in r[0][-1]["troubles"] if t[0] in kinds and t[col] == i - 1)

    wars = ("civil_war", "foreign_war")
    cols = [("wars opened", tr(wars, 4)), ("wars closed", tr(wars, 6)),
            ("plots laid", lambda r, i: r[0][i]["events"].get("plot.laid", 0)),
            ("plots no longer live", lambda r, i: len(set(r[0][i - 1]["plots_live"]) - set(r[0][i]["plots_live"]))),
            ("other major opened", tr(("contested", "occupation", "dearth", "schism"), 4)),
            ("other major closed", tr(("contested", "occupation", "dearth", "schism"), 6)),
            ("hunger opened", tr(("hunger",), 4)), ("hunger closed", tr(("hunger",), 6)),
            ("grants", lambda r, i: r[0][i]["events"].get("tenure.opened", 0)),
            ("forgeries made", lambda r, i: r[0][i]["events"].get("record.forged", 0))]
    print("season | " + " | ".join(n for n, _ in cols) + " | wall_s")
    for i in range(1, 13):
        print(f"{i} | " + " | ".join(cell(f, i) for _, f in cols) + " | " + cell(lambda r, i: round(r[1][i - 1]["wall_s"]), i))
    print("hours per world:", [round(sum(x["wall_s"] for x in r[1]) / 3600, 1) for r in runs])

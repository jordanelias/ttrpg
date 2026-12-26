"""metrics.py -- writes metrics.md from runs/*. `PYTHONHASHSEED=0 python harness/metrics.py`"""
import os, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import simlib as S, render as R, analyze as A
from engine.season.data.verbs import VERB_TABLE

SIM = os.path.dirname(HERE)
ORDER = ["seed0", "seed1", "seed2", "seed3", "KingDies", "GreatOfficesVacated", "StoresEmptied", "DuchyStarved", "WarForced", "GrievanceFlood", "NobodyActs", "det_seed0_h12345"]


def main():
    rs = A.runs()
    names = [n for n in ORDER if n in rs] + [n for n in rs if n not in ORDER and not n.startswith("forced")]
    longs = {n: rs[n] for n in A.LONG if n in rs}
    T = A.Tally(longs)
    out = ["# Metrics", "", "Regenerate (from /home/user/ttrpg/audit_data): `PYTHONHASHSEED=0 python harness/metrics.py`",
           "Code: origin/claude/snapshot-sim-1798254000 at 99fcb21e. Long runs = " + ", ".join(f"{n} ({len(rs[n]) - 1} seasons)" for n in longs) + ". "
           "Acts written into the world at build (the armies' raising, day 0) are not counted as tries.", ""]
    formed = sum(sum(c.values()) for c in T.verb.values())
    ok = sum(c["done"] + c["partial"] for c in T.verb.values())
    tot = collections.Counter()
    for c in T.verb.values():
        tot.update(c)
    never_offered = sorted(v for v in VERB_TABLE if not T.offered.get(v))
    never_tried = sorted(v for v in VERB_TABLE if T.offered.get(v) and not T.verb.get(v))
    never_ok = sorted(v for v in VERB_TABLE if T.verb.get(v) and not (T.verb[v]["done"] + T.verb[v]["partial"]))
    out += ["## Verbs (long runs together)", "",
            f"{len(VERB_TABLE)} verbs in the table. {formed} acts in {T.seasons} season-runs: {tot['done']} done, {tot['partial']} partial, {tot['lost roll']} lost the roll, "
            f"{tot['refused']} refused, {tot['no event']} left no event. {100 * ok / max(formed, 1):.0f}% done or partial.",
            f"- never offered on any sheet ({len(never_offered)}): {', '.join(never_offered)}",
            f"- offered but never tried ({len(never_tried)}): {', '.join(never_tried)}",
            f"- tried and never once done or partial ({len(never_ok)}): " + ", ".join(f"{v} ({sum(T.verb[v].values())})" for v in never_ok),
            "- most tried: " + ", ".join(f"{v} {sum(c.values())} ({100 * (c['done'] + c['partial']) // max(sum(c.values()), 1)}% done/partial)" for v, c in sorted(T.verb.items(), key=lambda kv: -sum(kv[1].values()))[:12]), ""]
    out += ["## Per run, per season", "",
            "deaths | wars declared / wars still live at season end | fields fought (won+lost+drawn) / unopposed | cases opened / matters determined | councils convened (date.scheduled) | towns by hunger band at season end | persons | minutes",
            "", "| run | season | deaths | war decl / live | fields / unopposed | cases / determined | councils | starving / hungry / fed / empty | persons | min |", "|---|---|---|---|---|---|---|---|---|---|"]
    for n in names:
        for dg in rs[n][1:]:
            ek = collections.Counter(e["kind"] for e in dg["events"])
            st = dg["state"]
            bands = collections.Counter(v[0] for v in st["hunger"].values())
            live = sum(1 for w in st["wars"] if w[3])
            out.append(f"| {n} | {dg['season']} | {ek['person.died']} | {ek['war.declared']} / {live} | {ek['field.won'] + ek['field.lost'] + ek['field.drawn']} / {ek['field.unopposed']} | "
                       f"{ek['case.opened']} / {ek['matter.determined']} | {ek['date.scheduled']} | {bands['starving']} / {bands['hungry']} / {bands['fed']} / {bands['empty']} | {len(st['persons'])} | {dg['seconds'] / 60:.1f} |")
    out += ["", "Wars ended: " + (", ".join(f"{n}: {sum(1 for w in rs[n][-1]['state']['wars'] if not w[3])} of {len(rs[n][-1]['state']['wars'])}" for n in names if rs[n][-1]['state']['wars']) or "none"),
            "", "Event kinds `peace.*` seen in any run: " + (", ".join(sorted({e['kind'] for n in names for dg in rs[n][1:] for e in dg['events'] if e['kind'].startswith('peace')})) or "none")]
    open(os.path.join(SIM, "metrics.md"), "w").write("\n".join(out) + "\n")
    print("\n".join(out[:14]))
    print("\n".join(out[14:]))


main()

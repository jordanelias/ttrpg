"""by_slice.py -- writes by_slice.md: one section per slice of ../audit_plan/map.py, from runs/* plus the observations in
harness/notes_by_slice.md (hand-written after reading the runs). `PYTHONHASHSEED=0 python harness/by_slice.py`"""
import os, sys, re, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import simlib as S, render as R, analyze as A  # noqa: E402

SIM = os.path.dirname(HERE)
STRESS = ["KingDies", "GreatOfficesVacated", "StoresEmptied", "DuchyStarved", "WarForced", "GrievanceFlood", "NobodyActs"]
FORCED = ["forced_rare", "forced_army"]


def notes():
    out, name = {}, None
    p = os.path.join(HERE, "notes_by_slice.md")
    for line in open(p).read().splitlines() if os.path.exists(p) else []:
        if line.startswith("## "):
            name = line[3:].strip(); out[name] = []
        elif name is not None:
            out[name].append(line)
    return {k: "\n".join(v).strip() for k, v in out.items()}


def extras(name, longs, T):
    """The slices without verbs: what can be read about them from the runs."""
    out = []
    seasons = [(n, dg) for n, ds in longs.items() for dg in ds[1:]]
    names = {}
    for _n, dg in seasons:
        names.update(dg["names"])
    if name == "Mass battle":
        ek = collections.Counter(); lines = []
        for n, ds in longs.items():
            r = R.R(ds[-1], names)
            acts = {}
            for dg in ds[1:]:
                acts.update(dg["acts"])
            for dg in ds[1:]:
                for e in dg["events"]:
                    if e["kind"].startswith(("field.", "army.")):
                        ek[e["kind"]] += 1
                        if e["kind"] in ("field.won", "field.lost", "field.drawn") and len(lines) < 6:
                            lines.append(f"- [{n} s{dg['season']}] " + r.line(e, acts, why=False)[:380])
        out += ["### Fields and armies in the long runs", "", (", ".join(f"`{k}` {v}" for k, v in ek.most_common()) or "nothing observed"), ""] + lines + [
            "", "Controlled battles (equal, outnumbered, flanked, surrounded, one blow by blow) are in battles.md section 1.", ""]
    if name == "Dice, odds and shared foundations":
        d = collections.defaultdict(collections.Counter)
        for _n, dg in seasons:
            for e in dg["events"]:
                if e["degree"]:
                    a = dg["acts"].get(e["act"]) if e["act"] else None
                    d[a["verb"] if a else e["kind"]][e["degree"]] += 1
        cols = ["Overwhelming", "Success", "Partial", "Failure"]
        out += ["### Degrees the draws produced, by verb (long runs; verbs with 100 or more graded events)", "", "| verb | " + " | ".join(cols) + " | other |", "|---|---|---|---|---|---|"]
        for v, c in sorted(d.items(), key=lambda kv: -sum(kv[1].values())):
            if sum(c.values()) >= 100:
                out.append(f"| {v} | " + " | ".join(str(c[k]) for k in cols) + f" | {sum(n for k, n in c.items() if k not in cols)} |")
        out.append("")
    if name == "How characters choose":
        q = collections.Counter(s["q_source"] for _n, dg in seasons for s in dg["scenes"])
        offered = sum(sum(dg["offered"].values()) for _n, dg in seasons)
        rep = collections.Counter()
        for n, dg in seasons:
            for a in dg["acts"].values():
                if a.get("day") == 0 and not a.get("form"):
                    continue
                rep[n, a["actor"], a["verb"], str(a.get("subject"))] += 1
        r = R.R(seasons[-1][1], names)
        out += ["### Deliberations (long runs)", "",
                "What asked the question: " + ", ".join(f"{k} {v}" for k, v in q.most_common()) + f". Rows on the sheet per deliberation, mean: {offered / max(T.ndelib, 1):.0f}.",
                f"Acts that repeat the same (person, verb, object) within one run: {sum(c - 1 for c in rep.values() if c > 1)} of {sum(rep.values())} acts. The most repeated:"]
        for (n, p, v, sub), c in rep.most_common(10):
            out.append(f"- [{n}] {names.get(p, p)}: `{v}` on {r.n(sub)} — {c} times")
        out.append("")
    if name == "Time, turn order, world setup, ending":
        lag = collections.Counter(); day = collections.Counter()
        for _n, dg in seasons:
            for a in dg["acts"].values():
                if a.get("day"):
                    day[(a["day"] - 1) // 18 + 1] += 1
            for e in dg["events"]:
                a = dg["acts"].get(e["act"]) if e["act"] else None
                if a and a.get("day") and e["kind"] in ("travel.moved", "army.arrived"):
                    lag["later season" if e["day"] < a["day"] else e["day"] - a["day"]] += 1
        ek = collections.Counter(e["kind"] for _n, dg in seasons for e in dg["events"] if e["kind"].startswith(("travel.", "season.", "ending.", "approach.")))
        out += ["### Days, journeys and turn order (long runs)", "",
                "Acts by stretch of the season (1 to 5): " + ", ".join(f"{k}: {v}" for k, v in sorted(day.items())),
                "Days between an act and the arrival it caused: " + ", ".join(f"{k} days ×{v}" if k != "later season" else f"arrived in a later season ×{v}" for k, v in sorted(lag.items(), key=lambda kv: (isinstance(kv[0], str), kv[0] if not isinstance(kv[0], str) else 0))),
                "Journey events: " + ", ".join(f"`{k}` {v}" for k, v in ek.most_common()),
                "No `ending.*` event in any run." if not any(k.startswith("ending.") for k in ek) else "", ""]
    if name == "The player seat":
        import json, glob
        for f in sorted(glob.glob(os.path.join(SIM, "seat_data", "*_offers.jsonl"))):
            who = os.path.basename(f).split("_")[0]
            stops = [json.loads(x) for x in open(f)]
            verbs = collections.Counter()
            for s in stops:
                verbs.update({r["offer"].split(" ")[0] for r in s["rows"]})
            sizes = [len(s["rows"]) for s in stops]
            never = sorted(v for v in A.VERB_TABLE if v.split(" ")[0] not in verbs)
            out += [f"### Seat played: {who} (seat_{who}.md)", "",
                    f"{len(stops)} stops; rows offered per stop: smallest {min(sizes)}, largest {max(sizes)}. Verbs never offered to this seat ({len(never)}): {', '.join(never)}.", ""]
    return out


def main():
    rs = A.runs()
    longs = {n: rs[n] for n in A.LONG if n in rs}
    T = A.Tally(longs)
    ST = {n: A.Tally({n: rs[n]}) for n in STRESS if n in rs and len(rs[n]) > 1}
    FT = {n: A.Tally({n: rs[n]}) for n in FORCED if n in rs and len(rs[n]) > 1}
    ctl = {}
    for n, t in ST.items():
        k = len(rs[n]) - 1
        if "seed0" in rs:
            ctl[n] = A.Tally({"seed0": rs["seed0"]}, max_season=k)
    nt = notes()
    out = ["# The runs, slice by slice", "",
           "Regenerate (from /home/user/ttrpg/audit_data): `PYTHONHASHSEED=0 python harness/by_slice.py` (tables are computed from runs/; the direction notes are in harness/notes_by_slice.md).",
           "Code: origin/claude/snapshot-sim-1798254000 at 99fcb21e. Slices, their verbs and their code are from ../audit_plan/map.py. "
           "(map.py itself reports `engine/season/data/days.py` and `engine/season/loop/post.py`, journeys and letters, as belonging to no slice.)", "",
           "**Runs used.** Long (nobody seated, the realm as built): " + ", ".join(f"{n} {len(rs[n]) - 1} seasons" for n in longs) + f"; {T.seasons} season-runs, {T.ndelib} deliberations. "
           "Stress (see stress.md): " + ", ".join(f"{n} {len(rs[n]) - 1} seasons" for n in ST) + ". "
           "Forced (everyone takes only the named verbs whenever offered, else nothing): " + ", ".join(f"{n} {len(rs[n]) - 1} seasons" for n in FT) + ".", "",
           "**Reading the tables.** *rows offered* = lines on people's choice sheets (one deliberation can hold many rows of a verb); *tried* = acts made; *done / partial / lost the roll / refused / no event* = what the log holds for each act. "
           "Acts written into the world at build (day 0, the armies' raising) are not counted. In a stress cell, `a/b` = tried / done-or-partial.", "",
           "Event and write counts are attributed to the slice of the act's verb; an event with no act behind it goes by its kind's first word (table `KIND_SLICE` in harness/analyze.py).", ""]
    for name, verbs in A.SLICES.items():
        out += [f"## {name}", ""]
        if verbs:
            out += ["### Verbs, long runs", ""] + A.verb_rows(T, verbs) + [""]
            cols = list(ST) + list(FT)
            out += ["### The same verbs under stress and forcing (tried / done or partial)", "",
                    "| verb | " + " | ".join(cols) + " |", "|---|" + "---|" * len(cols)]
            for v in verbs:
                cells = []
                for n in cols:
                    c = (ST.get(n) or FT.get(n)).verb.get(v, collections.Counter())
                    cells.append(f"{sum(c.values())}/{c['done'] + c['partial']}")
                out.append(f"| {v} | " + " | ".join(cells) + " |")
            out.append("")
        else:
            out += ["This slice has no verbs.", ""]
        out += extras(name, longs, T)
        ek = T.ek.get(name, collections.Counter())
        out += ["### Events it produced, long runs", "", (", ".join(f"`{k}` {n}" for k, n in ek.most_common(30)) or "nothing observed"), ""]
        wr = T.writes.get(name, collections.Counter())
        out += ["### State it wrote, long runs (kind of thing . field, number of writes)", "", (", ".join(f"{a}.{b} {n}" for (a, b), n in wr.most_common(20)) or "nothing observed"), ""]
        out += ["### Cause chains that cross into or out of this slice, long runs", ""]
        for title, pick, other in (("Acts here prompted by something from another slice", lambda s, d: d == name, 0), ("Acts in another slice prompted by something from here", lambda s, d: s == name, 1)):
            rows = [(k, n) for k, n in T.cross.most_common() if pick(*k) and k[0] != k[1]]
            out.append(f"*{title}* ({sum(n for _k, n in rows)} acts): " + (", ".join(f"{k[other]} {n}" for k, n in rows[:8]) or "nothing observed"))
            for k, _n in rows[:3]:
                if T.cross_ex.get(k):
                    out.append(f"- e.g. {T.cross_ex[k][0]}")
            out.append("")
        ins = [(k[0], n) for k, n in T.ecross.most_common() if k[1] == name][:8]
        outs = [(k[1], n) for k, n in T.ecross.most_common() if k[0] == name][:8]
        out += ["*Events here whose recorded cause is in another slice*: " + (", ".join(f"{s} {n}" for s, n in ins) or "nothing observed"),
                "*Events elsewhere whose recorded cause is here*: " + (", ".join(f"{s} {n}" for s, n in outs) or "nothing observed"), ""]
        out += ["### What stress did to it (event counts, stress run / seed 0 over the same number of seasons)", ""]
        any_row = False
        for n, t in ST.items():
            a, b = t.ek.get(name, collections.Counter()), ctl[n].ek.get(name, collections.Counter()) if n in ctl else collections.Counter()
            diff = sorted(set(a) | set(b), key=lambda k: -abs(a[k] - b[k]))[:7]
            if diff:
                any_row = True
                out.append(f"- **{n}** ({len(rs[n]) - 1} seasons): " + ", ".join(f"`{k}` {a[k]}/{b[k]}" for k in diff))
        if not any_row:
            out.append("nothing observed")
        out += ["", "### Observed by direction", "", nt.get(name, "nothing observed"), ""]
    open(os.path.join(SIM, "by_slice.md"), "w").write("\n".join(out) + "\n")
    print("by_slice.md", len(out), "lines")


main()

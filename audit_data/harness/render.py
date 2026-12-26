"""Render per-season digests as plain English with the engine's own event lines.
    python render.py chronicle RUNDIR OUT.md "title" "command" [HEADNOTE_FILE]"""
import glob
import os
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import simlib as S  # noqa: E402
from engine.season.data.verbs import VERB_TABLE  # noqa: E402

COMMIT = "99fcb21e (origin/claude/snapshot-sim-1798254000)"
FOLD_REF = ("fold.refused", "fold.ineligible", "approach.refused", "approach.deferred", "approach.lapsed")


def digests(d):
    return [S.load(p) for p in sorted(glob.glob(os.path.join(d, "s[0-9][0-9].pkl")))]


def refusal_kinds(verb):
    row = VERB_TABLE.get(verb)
    return set(row.emits_on_refusal or ()) if row else set()


def outcomes(dgs):
    """{act id: (act row, season, outcome, [events])}. outcome: done / partial / lost-roll / refused / silent."""
    acts, evs, season = {}, defaultdict(list), {}
    for dg in dgs:
        for aid, a in dg.get("acts", {}).items():
            if a.get("day") == 0 and not a.get("form"):      # written into the world at build (the armies' raising), not chosen in play
                continue
            if aid not in acts or acts[aid].get("earlier"):
                acts[aid] = a
                season.setdefault(aid, dg["season"])
        for e in dg.get("events", []):
            if e["act"]:
                evs[e["act"]].append(e)
    out = {}
    for aid, a in acts.items():
        es = evs.get(aid, [])
        ref = refusal_kinds(a["verb"])
        kinds = [e["kind"] for e in es]
        if not es:
            o = "no event"
        elif any((e["kind"] in ref or e["kind"].startswith("fold.") or e["kind"].startswith("approach.")) and e["degree"] is None for e in es):
            o = "refused"
        elif any(e["degree"] == "Failure" for e in es) or any(k.endswith(".failed") for k in kinds):
            o = "lost roll"
        elif any(e["degree"] == "Partial" for e in es):
            o = "partial"
        else:
            o = "done"
        out[aid] = (a, season[aid], o, es)
    return out


class R:
    def __init__(self, dg, names=None):
        self.dg = dg
        self.N = S.Namer()
        self.N.names.update(names or dg["names"])

    def n(self, x):
        return self.N.n(x)

    def chg(self, c):
        subj, field, mode, delta = c
        if field == "body" and isinstance(delta, list) and len(delta) == 2 and all(isinstance(x, list) and len(x) > 1 for x in delta):
            return f"{self.n(subj)}.body {delta[0][1]}→{delta[1][1]}"
        d = "" if delta in (None, "", {}, []) else f" {self.N.val(delta)}"
        d = d if len(d) < 90 else d[:87] + "…"
        return f"{self.n(subj)}.{field} {mode}{d}"

    def cause(self, c):
        if c is None:
            return "nothing recorded"
        if c[0] == "act":
            return f"the act: {self.n(c[2])} {c[3]} {self.n(c[4]) if c[4] else ''}".strip()
        if c[0] == "event":
            who = f" from {self.n(c[2])}'s {c[3]}" if c[2] else ""
            about = f" about {', '.join(self.n(x) for x in c[4])}" if c[4] else ""
            return f"{c[1]}{who}{about} (season {c[5] + 1})"
        return "the start of the world" if "ROOT" in str(c[1]).upper() else self.n(c[1])

    def act(self, a):
        ops = a.get("operands") or {}
        extra = []
        for k in ("to", "amount", "kind", "form", "terms", "mood", "charge", "office", "seat", "said"):
            v = ops.get(k)
            if v not in (None, "", [], {}):
                t = self.N.val(v)
                extra.append(f"{k}={t if len(t) < 80 else t[:77] + '…'}")
        via = f" [as {self.n(a['via'])}]" if a.get("via") else ""
        return f"{self.n(a['actor'])} {a['verb']}{' ' + self.n(a['subject']) if a.get('subject') else ''}{' (' + ', '.join(extra) + ')' if extra else ''}{via}"

    def line(self, e, acts=None, why=True):
        """The engine's event line, ids replaced by names."""
        acts = acts if acts is not None else self.dg["acts"]
        a = acts.get(e["act"]) if e["act"] else None
        s = f"`s{e['tick'] + 1} d{e['day']} {e['kind']}{'[' + e['degree'] + ']' if e['degree'] else ''}"
        if a:
            s += f" | {self.act(a)}"
        if e["changes"]:
            s += " | writes: " + "; ".join(self.chg(c) for c in e["changes"][:4]) + (f"; +{len(e['changes']) - 4}" if len(e["changes"]) > 4 else "")
        if not a and e["causes"]:
            s += " | causes: " + "; ".join(self.cause(c) for c in e["causes"][:3])
        bad = e["kind"].split(".")[-1] not in ("declared",) and (e["degree"] is None or e["degree"] == "Failure")
        if e.get("observed") and bad:
            s += " | the check read: " + "; ".join(f"{self.n(o[0])} {o[1]}={self.N.val(o[2])}" for o in e["observed"][:4])[:200]
        s += "`"
        if why and a:
            w = self.why(e["act"], a)
            if w:
                s += f"  — why: {w}"
        return s

    def why(self, aid, a):
        bits = []
        if a.get("prompt"):
            bits.append("prompted by " + self.cause(a["prompt"]))
        sc = next((s for s in self.dg.get("scenes", []) if aid in s["acts"]), None)
        if sc:
            if sc["q_source"]:
                c = sc.get("q_claim")
                if c:
                    about = f" (holds '{self.n(c[0])} {c[1]} {self.N.val(c[2])[:60]}', {c[3]})"
                else:
                    about = f" about {self.n(sc['q_about'])}" if sc["q_about"] else ""
                bits.append(f"asked: {sc['q_source']}{about}")
            if sc["decided"]:
                bits.append(f"decided by {self.N.tr(sc['decided'])}")
        return "; ".join(bits)


CATS = [
    ("Deaths", ("person.died",)),
    ("Wars and fields", ("war.declared", "march.declared", "field.", "siege.", "army.arrived", "place.surrendered", "peace.", "rung.seized", "raze", "rung.razed", "site.ravaged", "site.razed")),
    ("Fights, captures, duels", ("fight.", "accept.", "capture.", "person.captured", "duel.", "contest.undecided", "challenge.")),
    ("Offices and seats", ("tenure.", "succession.", "appointment.", "confer.", "revocation.", "office.", "remit.", "duty.", "revoke.", "succeed", "establish.")),
    ("Courts and law", ("case.", "date.", "matter.determined", "matter.undetermined", "matter.dismissed", "matter.voided", "matter.lapsed", "matter.docketed", "determine.", "arrest.", "warrant.", "detention.", "ban.", "confession.", "interrogation.")),
    ("Councils, speeches, petitions", ("petition.", "matter.carried", "matter.advanced", "matter.held", "matter.turned", "impeachment", "argument.", "covenant.", "levy")),
    ("Orders and obedience", ("order.", "compliance.", "defiance", "unit.balked", "assign.balked", "discharge.balked", "scruple.", "travel.ordered", "riot.", "plot.")),
    ("Letters, records, news", ("record.", "dispensation.", "letter", "approach.", "forge", "news.", "confidence.broken", "cover.")),
    ("Bonds and factions", ("bond.", "commitment.", "stance.", "retain.", "proposition.", "faction.")),
    ("Goods, works, places", ("transfer.", "exchange.", "requisition.", "goods.", "site.", "rung.founded", "rung.ceded", "rung.razed", "found.", "build.", "work", "sabotage", "residence.", "travel.")),
]


def cat_of(kind):
    for name, keys in CATS:
        if any(kind.startswith(k) if k.endswith(".") else kind.startswith(k) for k in keys):
            return name
    return "Other"


def state_block(r, st, prev):
    out = []
    P = st["persons"]
    weight = sum(p["weight"] for p in P.values())
    out.append(f"**Population:** {len(P)} persons (total weight {weight}); died or removed this season: "
               f"{', '.join(r.n(x) for x in st['gone']) or 'none'}; new: {', '.join(r.n(x) for x in st['new_persons']) or 'none'}.")
    off_changes = []
    if prev:
        for o, h in st["offices"].items():
            if prev["offices"].get(o) != h:
                off_changes.append(f"{r.n(o)}: {r.n(prev['offices'].get(o))} → {r.n(h)}")
    empty = [r.n(o) for o, h in st["offices"].items() if h is None]
    out.append(f"**Offices:** changed hands: {'; '.join(off_changes) or 'none'}. Empty: {', '.join(empty) or 'none'}.")
    bands = Counter(v[0] for v in st["hunger"].values())
    starving = sorted(r.n(k) for k, v in st["hunger"].items() if v[0] == "starving")
    out.append(f"**Hunger (towns by band):** {dict(bands)}." + (f" Starving: {', '.join(starving)}." if starving else ""))
    tot = Counter()
    for v in st["land"].values():
        for k, q in v["stores"].items():
            tot[k] += q
    hg = sum(st["hearth_grain"].values())
    out.append(f"**Stores on settlement/territory/duchy/realm rungs:** {dict(sorted(tot.items()))}; grain in households under settlements: {hg}.")
    hold = Counter()
    for k, v in st["land"].items():
        if v["kind"] in ("settlement", "territory"):
            hold[(v["kind"], r.n(v["faction"]) if v["faction"] else "no faction")] += 1
    fac = defaultdict(dict)
    for (kind, f), n in hold.items():
        fac[f][kind] = n
    out.append("**What each faction held:** " + "; ".join(f"{f}: {d.get('territory', 0)} territories, {d.get('settlement', 0)} settlements" for f, d in sorted(fac.items())) + ".")
    holders = defaultdict(list)
    for k, v in st["land"].items():
        if v["own_holder"] and v["kind"] in ("territory", "duchy"):
            holders[v["own_holder"]].append(r.n(k).replace(" province", ""))
    out.append("**Territory holders:** " + "; ".join(f"{r.n(h)}: {', '.join(t)}" for h, t in holders.items()) + ".")
    wars = [f"{r.n(a)} on {r.n(b)} ({'live' if live else 'over'}, declared season {when + 1})" for _p, a, b, live, when in st["wars"]]
    out.append(f"**Wars on the books:** {'; '.join(wars) or 'none'}.")
    cust = [p["name"] for p in P.values() if p["custody"]]
    away = sum(1 for p in P.values() if p["under_way"])
    out.append(f"**In custody:** {', '.join(cust) or 'nobody'}. **On the road or at long work at season end:** {away}. **Papers in the world:** {dict(sorted(st['records'].items()))}.")
    bad = {k: st[k] for k in ("negative_stores", "twice_held", "two_places", "ghost_edges") if st[k]}
    if bad:
        out.append(f"**INVARIANT BREAKS:** {r.N.val(bad)}")
    return out


def season_block(dg, dgs_so_far, prev_state, cap=8):
    r = R(dg)
    k = dg["season"]
    oc = outcomes(dgs_so_far)
    mine = {aid: v for aid, v in oc.items() if aid in dg["acts"] and not dg["acts"][aid].get("earlier")}
    acts = {aid: v[0] for aid, v in oc.items()}
    out = [f"\n## Season {k}", "",
           f"{dg['seconds'] / 60:.1f} minutes to run. {len(mine)} acts formed by {len({v[0]['actor'] for v in mine.values()})} of the "
           f"{len(dg['state']['persons'])} persons; {len(dg['events'])} events logged (plus {dg['deposits']} claims entering someone's memory); "
           f"{dg['ndelib']} deliberations."]
    by = defaultdict(Counter)
    for aid, (a, s, o, es) in mine.items():
        by[a["verb"]][o] += 1
    out.append("")
    out.append("**What people did** (verb: acts; outcomes): " + "; ".join(
        f"{v} {sum(c.values())} ({', '.join(f'{n} {o}' for o, n in c.most_common())})" for v, c in sorted(by.items(), key=lambda x: -sum(x[1].values()))) + ".")
    rep = Counter((v[0]["actor"], v[0]["verb"], v[0]["subject"]) for v in mine.values())
    top = [f"{r.n(a)} {vb} {r.n(s) if s else ''} ×{n}" for (a, vb, s), n in rep.most_common(8) if n > 2]
    if top:
        out.append("")
        out.append("**Most repeated (same person, same verb, same object):** " + "; ".join(top) + f". In all, {sum(n - 1 for n in rep.values() if n > 1)} of {len(mine)} acts repeated an identical act of the same season.")
    ek = Counter(e["kind"] for e in dg["events"])
    out.append("")
    out.append("**Event kinds:** " + ", ".join(f"{kk} {n}" for kk, n in ek.most_common()) + ".")
    out.append("")
    out += [x + "\n" for x in state_block(r, dg["state"], prev_state)]
    groups = defaultdict(list)
    for e in dg["events"]:
        groups[cat_of(e["kind"])].append(e)
    for name, _keys in CATS:
        es = groups.get(name, [])
        out.append(f"### {name} ({len(es)} events)")
        if not es:
            out.append("Nothing.\n")
            continue
        counts = Counter(e["kind"] for e in es)
        out.append(", ".join(f"{kk} ×{n}" for kk, n in counts.most_common()) + ".")
        # a few of each kind, every death and war declaration
        shown = Counter()
        quota = max(1, cap // len(counts))
        seen_sig = set()
        for e in es:
            kk = e["kind"]
            a = acts.get(e["act"]) if e["act"] else None
            sig = (kk, a and (a["actor"], a["verb"], a["subject"]))
            if sig in seen_sig:
                continue
            seen_sig.add(sig)
            must = kk in ("person.died", "war.declared", "field.won", "field.lost", "rung.seized", "matter.determined", "succession.claimed", "peace.accepted")
            limit = 40 if must else quota
            if shown[kk] >= limit:
                continue
            shown[kk] += 1
            out.append("- " + r.line(e, acts))
        out.append("")
    if dg.get("endings"):
        out.append(f"**Endings reported reached:** {r.N.val(dg['endings'])}")
    if dg.get("hook_notes"):
        out.append(f"**Setup notes:** {dg['hook_notes']}")
    return "\n".join(out)


def chronicle(rundir, outpath, title, command, headnote=""):
    ds = digests(rundir)
    lo, hi = int(os.environ.get("FIRST", 1)), int(os.environ.get("LAST", len(ds) - 1))
    s0, seasons = ds[0], ds[lo:hi + 1]
    head = [f"# {title}", "", f"Regenerate: `{command}`", f"Code: {COMMIT}. {headnote}".strip(), ""]
    head.append(f"Seed {s0['seed']}. World build {s0['build_s']:.0f}s. Setup: {s0['setup_note'] or 'the realm as built, nobody seated, every person choosing for themselves'}.")
    if seasons:
        mins = [d["seconds"] / 60 for d in seasons]
        head.append(f"{len(seasons)} seasons run. Minutes per season: {', '.join(f'{m:.1f}' for m in mins)} (mean {sum(mins) / len(mins):.1f}); machine shared with other runs.")
    head.append("")
    head.append("How to read: lines in backticks are the engine's event records (season, day, event kind, [degree of the roll], the act, what it wrote), with ids replaced by names. "
                "`why` is what the log records: the event that prompted the act, the question the person was asked, and the term that decided it. "
                "'the check read' is shown on refusals and failures: the facts the rules looked at. Refused = the rules turned the act away; lost roll = the act was tried and the draw failed. Kinds are sampled, not all listed; counts are complete.")
    r = R(s0)
    head.append("")
    head.append("## At the start" if lo == 1 else f"## At the end of season {lo - 1}")
    before = s0["state"] if lo == 1 else ds[lo - 1]["state"]
    head += [x + "\n" for x in state_block(r if lo == 1 else R(ds[lo - 1], {k: v for d in ds[1:lo] for k, v in d["names"].items()}), before, None)]
    text = "\n".join(head)
    prev = before
    for i, dg in enumerate(seasons):
        text += season_block(dg, ds[1:lo + i + 1], prev) + "\n"
        prev = dg["state"]
    if os.path.exists(os.path.join(rundir, "crash.pkl")):
        c = S.load(os.path.join(rundir, "crash.pkl"))
        text += f"\n## CRASH in season {c['season']}\n```\n{c['traceback']}\n```\n"
    open(outpath, "w").write(text)
    return len(seasons)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "chronicle":
        print(chronicle(a[1], a[2], a[3], a[4], a[5] if len(a) > 5 else ""))

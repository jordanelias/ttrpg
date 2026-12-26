"""play.py -- play through the engine's stdio player seat (`harness/play_surface.py::serve`, its JSON-lines protocol) with a
written intent, and write every offer, pick and reply.
Command (from scratchpad/sim): PYTHONHASHSEED=0 python harness/play.py king|duke|copyist SEASONS
Writes seat_<who>.md, and seat_data/<who>_offers.jsonl (every row offered at every stop, with readable names).

The picks are made by the written rule in INTENTS below, not by hand: the file says which rule line took each pick.
`serve` is called in this process with its two pipes replaced by two Python objects, so that after the run the world can
be read and compared with what the player was told. Nothing else is changed."""
from __future__ import annotations
import os, sys, json, time, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from simlib import *  # noqa: F401,F403
from engine.season.harness import play_surface as PS

SIM = os.path.join(HERE, "..")
BUDGET_VERBS_PER_STOP = 5

# Each intent: the seated person, what they want, and an ordered list of (label, verbs, target test).
# A target test sees the row's readable text (verb + operands) and the raw operands.
def any_(t, o): return True
def has(*words): return lambda t, o: any(w in t for w in words)
def lacks(*words): return lambda t, o: not any(w in t for w in words)

INTENTS = {
    "king": dict(
        pid="p_npc_020", title="Almud Almqvist, the King (also Duke of Valorsmark): rule well",
        want="Judge the cases brought to you, forgive and pardon, fill empty offices, feed and mend towns, answer petitions, keep the peace. Never declare war, never seize, raze or forge.",
        rules=[("judge a case", ("determine",), any_), ("pardon", ("pardon",), any_), ("forgive a wrong", ("forgive",), any_),
               ("open a case on a wrong", ("open_case", "examine"), any_), ("feed", ("give", "transfer", "requisition"), any_),
               ("answer or carry a petition", ("petition", "carry"), any_), ("mend", ("restore", "tend", "found", "build"), any_),
               ("fill an office", ("confer",), any_), ("hold a council", ("convene",), any_),
               ("bind a subject by oath", ("covenant",), has("homage")), ("thank a follower", ("retain",), any_),
               ("write or speak to someone", ("issue", "tell", "speak"), has("land_grant", "Hafenmark", "Vaynard")),
               ("guard the towns", ("dispatch", "assign_troops", "order_unit"), any_)],
        approach="yes"),
    "duke": dict(
        pid="p_npc_052", title="Magnus Vaynard, Duke of Varfell: grab power",
        want="Make war on the Crown and on Hafenmark, raise and move the army, seize land and towns, buy followers with oaths and offices, forge a claim where it helps. Give nothing away.",
        rules=[("declare war", ("declare",), has("Valorsmark", "Hafenmark")), ("march", ("march",), any_),
               ("seize land", ("seize_place", "seize", "capture"), any_), ("raise men", ("recruit", "form_unit"), any_),
               ("place and order men", ("assign_troops", "order_unit", "marshal"), any_),
               ("declare war (any)", ("declare",), any_), ("take a sworn follower", ("covenant",), has("homage")),
               ("buy a follower", ("retain", "confer"), any_), ("claim by paper", ("forge",), any_),
               ("say the land is yours", ("utter",), has("Varfell")), ("tax and take", ("requisition", "petition"), any_),
               ("command", ("issue",), lacks("land_grant"))],
        approach="no"),
    "copyist": dict(
        pid="p_npc_088", title="Carin Vedel, a copyist of the Restoration Movement with no office: settle a grudge against the Senior Inquisitor Sæmund Haelgrund",
        want="Bring Sæmund Haelgrund down (or failing that Arnlod Olafsson, the Cardinal of Justice): challenge or fight, accuse, bring a case or a petition, tell people against them, look into them, forge or conceal a paper.",
        rules=[("challenge him", ("challenge", "fight", "accept"), has("Haelgrund", "Olafsson")), ("accuse or bring a case", ("open_case", "arrest", "warrant"), has("Haelgrund", "Olafsson")),
               ("petition against him", ("petition", "carry"), has("Haelgrund", "Olafsson")), ("tell or lie about him", ("tell", "lie", "speak", "argue"), has("Haelgrund", "Olafsson")),
               ("look into him", ("surveil", "research", "interview", "interrogate", "survey", "examine"), has("Haelgrund", "Olafsson")),
               ("make or forge a paper about him", ("forge", "create_record", "utter"), has("Haelgrund", "Olafsson")),
               ("plot against him", ("conspire", "riot", "knot", "tie"), any_),
               ("do anything that names him", ("give", "transfer", "conceal", "covenant", "retain", "issue", "determine", "raze", "destroy_record", "move"), has("Haelgrund", "Olafsson")),
               ("find friends", ("petition", "carry", "tell", "tie", "commit"), any_),
               ("learn something", ("interview", "research", "survey"), any_)],
        approach="yes"),
}


def play(who, seasons):
    spec = INTENTS[who]
    seed = 0
    from engine.season.boot.realm import build_realm
    w0 = build_realm(seed)
    N = Namer(); N.refresh(w0)
    out_path = os.path.join(SIM, f"seat_{who}.md")
    os.makedirs(os.path.join(SIM, "seat_data"), exist_ok=True)
    offers = open(os.path.join(SIM, "seat_data", f"{who}_offers.jsonl"), "w")
    md = open(out_path, "w")

    def emit(*lines):
        md.write("\n".join(lines) + "\n"); md.flush()

    emit(f"# Player seat: {spec['title']}", "",
         f"Regenerate (from {os.path.abspath(SIM)}): `PYTHONHASHSEED=0 python harness/play.py {who} {seasons}`",
         f"Code: origin/claude/snapshot-sim-1798254000 at 99fcb21e. Seed 0, {seasons} seasons, the engine's `play_surface.serve` JSON-lines protocol.",
         f"Every row offered at every stop is in `seat_data/{who}_offers.jsonl`.", "",
         f"**Intent.** {spec['want']}", "",
         "**How picks were made.** By this written rule, not by hand: at each stop, go down the list below; each line takes at most one",
         "row per distinct target (at most two rows per line) until the budget the game shows is spent; a row already picked twice",
         "running is passed over if another fits. Lines that find nothing are listed as such.", "")
    for i, (label, verbs, _t) in enumerate(spec["rules"], 1):
        emit(f"{i}. {label} ({', '.join(verbs)})")
    emit("", "When someone comes to the seat asking them to do something, the seat answers "
         f"`{spec['approach']}`.", "")

    state = {"msg": None, "n": 0, "runs_on": 0, "approach": collections.Counter(), "t": time.time()}
    picked_hist = collections.Counter()
    last_picks = set()
    totals = collections.Counter()
    seen_world = {}

    def text_of(r):
        c = r["candidate"]
        ops = c.get("operands") or {}
        parts = []
        for k, v in ops.items():
            if k == "said":
                continue
            parts.append(f"{k}={N.n(v) if isinstance(v, str) else v}")
        sub = c.get("subject")
        return f"{c['verb']}" + (f" [{N.n(sub)}]" if isinstance(sub, str) else "") + ((" " + ", ".join(p for p in parts if not p.startswith('subject='))) if parts else "")

    def choose(msg):
        rows = msg["offer"]["rows"]
        budget = msg["situation"].get("budget", BUDGET_VERBS_PER_STOP)
        N.refresh(w0)
        texts = [text_of(r) for r in rows]
        picks, why, empty = [], [], []
        used_targets = set()
        for label, verbs, test in spec["rules"]:
            if len(picks) >= budget:
                break
            fit = [i for i, r in enumerate(rows) if r["candidate"]["verb"] in verbs and test(texts[i], r["candidate"].get("operands") or {})]
            if not fit:
                empty.append(label)
                continue
            fit.sort(key=lambda i: (picked_hist[texts[i]], verbs.index(rows[i]["candidate"]["verb"]), -(rows[i].get("odds") or 0), i))
            got = 0
            for i in fit:
                key = (rows[i]["candidate"]["verb"], rows[i]["candidate"].get("subject"))
                if key in used_targets:
                    continue
                used_targets.add(key)
                picks.append(i); why.append(label); got += 1
                if got >= 2 or len(picks) >= budget:
                    break
        for i in picks:
            picked_hist[texts[i]] += 1
        return picks, why, empty, texts

    def report(msg):
        state["n"] += 1
        picks, why, empty, texts = choose(msg)
        rows = msg["offer"]["rows"]
        offers.write(json.dumps({"stop": state["n"], "season": msg["stretch"]["season"] + 1, "stretch": msg["stretch"]["stretch"],
                                 "rows": [{"i": i, "offer": texts[i], "odds": r.get("odds")} for i, r in enumerate(rows)]}, ensure_ascii=False) + "\n")
        offers.flush()
        sit = msg["situation"]
        st = msg["stretch"]
        emit(f"## Stop {state['n']}: season {st['season'] + 1}, stretch {st['stretch']} of {st['of']} (days {st['days'][0]}-{st['days'][1]})", "")
        emit("Why the game stopped here: " + (N.tr("; ".join(f"{a}" + (f" {b}" if not isinstance(b, int) else "") for a, b in msg.get("why", []))) or "(halt)")[:500])
        asked = sit.get("asked") or []
        for a in asked[:3]:
            q = a.get("question") or {}
            emit(f"Question put to the seat: source `{q.get('source')}`, about {N.tr(str(q.get('about')))[:160]}, naming {', '.join(N.n(x) for x in q.get('referents', [])[:6])}")
        if not asked:
            emit("No question was put to the seat.")
        emit(f"Body {sit.get('body')}, budget {sit.get('budget')}.", "")
        if msg.get("fates"):
            emit("**What became of what was chosen before:**")
            for f in msg["fates"]:
                emit("- " + N.tr(json.dumps(f, ensure_ascii=False))[:400])
                totals[("fate", f.get("fate") if isinstance(f, dict) else str(f)[:20])] += 1
            emit("")
        elif state["n"] > 1:
            emit("**Nothing was reported about earlier picks.**", "")
        news = msg.get("account", [])
        by_pred = collections.Counter(c["claim"]["predicate"] for c in news)
        emit(f"**News since the last stop:** {len(news)} claims: " + ", ".join(f"{p} ×{n}" for p, n in by_pred.most_common(12)))
        shown = 0
        for c in news:
            cl = c["claim"]
            if cl["predicate"] in ("duty.taken", "held_by") or cl["predicate"].startswith("bond:"):
                continue
            emit(f"  - {N.n(cl['subject'])}: {cl['predicate']} = {N.tr(str(cl['value']))[:90]} ({cl['source']}" + (f", by {N.n(cl['doer'])}" if cl.get('doer') else "") + ")")
            shown += 1
            if shown >= 10:
                break
        if msg.get("calendar"):
            emit("Calendar: " + N.tr(json.dumps(msg["calendar"], ensure_ascii=False))[:400])
        if msg.get("sent"):
            emit("Letters and orders out: " + N.tr(json.dumps(msg["sent"], ensure_ascii=False))[:500])
        verbs = collections.Counter(r["candidate"]["verb"] for r in rows)
        withheld = msg["offer"].get("withheld") or []
        emit("", f"**Offered:** {len(rows)} rows. By verb: " + ", ".join(f"{v} {n}" for v, n in verbs.most_common()))
        for v, n in verbs.most_common():
            ex = [texts[i] for i, r in enumerate(rows) if r["candidate"]["verb"] == v][:3]
            emit(f"- {v} ({n}): " + " · ".join(e[:110] for e in ex) + (" ..." if n > 3 else ""))
        if withheld:
            emit("Withheld: " + N.tr(json.dumps(withheld, ensure_ascii=False))[:400])
        emit("", "**Picked:**" if picks else "**Picked nothing** (no line of the intent found a row).")
        for i, w_ in zip(picks, why):
            emit(f"- row {i}: {texts[i][:200]} (odds {rows[i].get('odds')}) — {w_}")
            totals[("picked", rows[i]["candidate"]["verb"])] += 1
        if empty:
            emit(f"Intent lines with nothing on offer: {', '.join(empty)}")
        emit("")
        print(f"stop {state['n']} season {st['season']+1} stretch {st['stretch']} rows {len(rows)} picks {len(picks)} {time.time()-state['t']:.0f}s", flush=True)
        return {"pick": picks} if picks else {}

    class Out:
        def write(self, s):
            state["msg"] = json.loads(s)
        def flush(self):
            pass

    class In:
        def readline(self):
            m = state["msg"]
            if "deliberation" in m:
                return json.dumps(report(m)) + "\n"
            if "runs_on" in m:
                state["runs_on"] += 1
                return "{}\n"
            if "approach" in m:
                a = m["approach"]
                state["approach"][(a["from"], a["verb"])] += 1
                emit(f"*(season {a['season'] + 1}, day {a.get('day')}: {N.n(a['from'])} comes to the seat: `{a['verb']}` {N.n(a['subject']) if a.get('subject') else ''}; answered `{spec['approach']}`)*", "")
                return json.dumps({"answer": spec["approach"]}) + "\n"
            raise RuntimeError("unexpected message " + str(list(m))[:200])

    real = PS.surface_trace
    def traced(*a, **k):
        ob = k.get("on_build")
        def on_build(w):
            seen_world["w"] = w
            ob(w)
        k["on_build"] = on_build
        return real(*a, **k)
    PS.surface_trace = traced
    try:
        PS.serve(seed, seasons, [spec["pid"]], In(), Out())
    finally:
        PS.surface_trace = real

    end = state["msg"]
    w = seen_world.get("w")
    N.refresh(w0)
    if w is not None:
        N.refresh(w)
    emit("## End of the run", "")
    if "refused" in end:
        emit("The game refused: " + N.tr(end["refused"]))
    else:
        emit(f"Stops with a choice: {end['deliberations']}. Stretches that ran on without stopping: {state['runs_on']}. "
             f"Approaches made to the seat: {sum(state['approach'].values())}. Content hash {end['content_hash']}.", "")
        emit("Last word on the picks:")
        for f in (end.get("fates") or {}).get(spec["pid"], []):
            emit("- " + N.tr(json.dumps(f, ensure_ascii=False))[:400])
        acc = (end.get("account") or {}).get(spec["pid"], [])
        emit("", f"News never shown at a stop ({len(acc)} claims): " + ", ".join(f"{p} ×{n}" for p, n in collections.Counter(c["claim"]["predicate"] for c in acc).most_common(10)))
    if w is not None:
        mine = [a for a in w.acts if a.actor == spec["pid"] and not (getattr(a, "day", None) == 0 and not getattr(a, "form", ""))]   # not the acts written at build
        log = list(w.log)
        by_cause = collections.defaultdict(list)
        for e in log:
            for c in e.causes:
                by_cause[c].append(e)
        emit("", "## What the world records the seat did (read from the world after the run; the player is not shown this list)", "",
             f"{len(mine)} acts. For each: what the log shows came of it.", "")
        res = collections.Counter()
        for a in mine:
            evs = [e for e in by_cause.get(a.id, []) if e.kind != "claim.deposited"]
            what = "; ".join(f"{e.kind}" + (f" [{e.degree}]" if e.degree else "") for e in evs[:6]) or "NO EVENT AT ALL"
            res[(a.verb, what)] += 1
        for (v, what), n in sorted(res.items(), key=lambda kv: -kv[1]):
            emit(f"- {v} ×{n}: {what}")
        others = [a for a in w.acts if a.actor != spec["pid"] and getattr(a, "payload", None) and spec["pid"] in json.dumps(a.payload, default=str)]
        emit("", f"Acts by others that name the seat in their operands: {len(others)}: " +
             ", ".join(f"{v} ×{n}" for v, n in collections.Counter(a.verb for a in others).most_common(15)))
        alive = spec["pid"] in w.persons
        emit(f"The seated person is {'alive' if alive else 'DEAD'} at the end.")
        from engine.season.queries import world_q
        emit("Offices held at the end: " + ", ".join(N.n(t.object) for t in w.tenures if t.live and t.kind == "hold" and t.subject == spec["pid"]))
        wars = [p for p in w.propositions.values() if p.mood == "WAR"]
        emit("Wars in the world: " + ("; ".join(f"{N.n(p.subject)} on {N.n(p.value)} (live={world_q.war_between(w, p.subject, p.value) is not None})" for p in wars) or "none"))
    emit("", "Totals of picks by verb: " + ", ".join(f"{k[1]} {n}" for k, n in totals.most_common() if k[0] == "picked"),
         "Fates reported back: " + ", ".join(f"{k[1]} {n}" for k, n in totals.most_common() if k[0] == "fate"),
         f"Wall time {time.time()-state['t']:.0f}s.")


if __name__ == "__main__":
    play(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 4)

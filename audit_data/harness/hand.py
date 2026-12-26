"""hand.py -- a seat played by hand, one stop at a time, over the engine's own player pipe (`play_surface.serve`).
Command: PYTHONHASHSEED=0 python audit_data/harness/hand.py GAMEDIR SEED SEASONS PERSON
It writes GAMEDIR/stop_NN.json (the message the engine sent, with readable names) and waits for GAMEDIR/answer_NN.json,
`{"pick": [row, ...], "halt": false, "why": "..."}`, written by whoever plays. GAMEDIR/policy.json may say how to answer people who
come to the seat (`{"approach": {"verb": "yes"|"no"|"later"}, "default": "yes", "halt_when_quiet": true}`); it is read afresh each time.
After each season it saves the same state record the unseated runs hold (GAMEDIR/sNN.pkl), so the two can be compared."""
import collections, json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from simlib import *  # noqa: F401,F403
from engine.season.harness import play_surface as PS
from engine.season.loop.driver import SeasonDriver as SD

G, SEED, SEASONS, PID = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
os.makedirs(G, exist_ok=True)
state = {"msg": None, "n": 0, "w": None, "t": time.time(), "run": None}
N = Namer()
log = open(os.path.join(G, "play.log"), "w")


def say(*a):
    print(*a, file=log, flush=True)


def policy():
    p = os.path.join(G, "policy.json")
    return json.load(open(p)) if os.path.exists(p) else {}


def row_text(c):
    ops = c.get("operands") or {}
    out = [c["verb"]]
    if isinstance(c.get("subject"), str):
        out.append(f"[{N.n(c['subject'])}]")
    for k, v in ops.items():
        if k == "subject":
            continue
        if k == "said" and isinstance(v, dict):
            v = f"{N.n(v.get('subject'))} {v.get('predicate')} {N.tr(str(v.get('value')))}"
            out.append(f"said='{v}'")
            continue
        out.append(f"{k}={N.n(v) if isinstance(v, str) else N.tr(json.dumps(v, ensure_ascii=False))}")
    return " ".join(out)


def deep(v):
    if isinstance(v, str):
        return N.n(v)
    if isinstance(v, dict):
        return {k: deep(x) for k, x in v.items()}
    if isinstance(v, list):
        return [deep(x) for x in v]
    return v


def stop(m):
    state["n"] += 1
    n = state["n"]
    N.refresh(state["w"])
    rows = [{"i": i, "text": row_text(r["candidate"]), "verb": r["candidate"]["verb"], "subject": N.n(r["candidate"].get("subject")),
             "odds": r.get("odds"), "terms": r.get("terms"), "reach": deep(r.get("reach")), "occasion": deep(r.get("occasion"))}
            for i, r in enumerate(m["offer"]["rows"])]
    out = {k: deep(m[k]) for k in ("stretch", "why", "calendar", "sent", "kept", "fates", "account", "sheet", "situation") if k in m}
    out["answers"] = m["page"]["answers"]
    out["withheld"] = deep(m["offer"].get("withheld") or [])
    out["rows"] = rows
    path = os.path.join(G, f"stop_{n:02d}.json")
    json.dump(out, open(path + ".tmp", "w"), ensure_ascii=False, indent=0)
    os.replace(path + ".tmp", path)
    s = m["stretch"]
    say(f"STOP {n} season {s['season']+1} stretch {s['stretch']} days {s['days']} rows {len(rows)} at {time.time()-state['t']:.0f}s")
    ans = os.path.join(G, f"answer_{n:02d}.json")
    while not os.path.exists(ans):
        time.sleep(0.5)
    time.sleep(0.1)
    a = json.load(open(ans))
    for i in a.get("pick") or []:
        say(f"   PICK {rows[i]['text']}  (odds {rows[i]['odds']})")
    return {k: a[k] for k in ("pick", "halt") if k in a}


class Out:
    def write(self, s):
        state["msg"] = json.loads(s)
    def flush(self):
        pass


class In:
    def readline(self):
        m = state["msg"]
        if "deliberation" in m:
            return json.dumps(stop(m)) + "\n"
        if "runs_on" in m:
            h = bool(policy().get("halt_when_quiet"))
            s = m["runs_on"]
            say(f"RUNS ON season {s['season']+1} stretch {s['stretch']} (halt={h})")
            return json.dumps({"halt": True} if h else {}) + "\n"
        if "approach" in m:
            a = m["approach"]
            N.refresh(state["w"])
            p = policy()
            ans = (p.get("person") or {}).get(a["from"]) or (p.get("approach") or {}).get(a["verb"], p.get("default", "yes"))
            say(f"APPROACH season {a['season']+1} day {a.get('day')}: {N.n(a['from'])} comes: {a['verb']} [{N.n(a.get('subject'))}] -> {ans}")
            return json.dumps({"answer": ans}) + "\n"
        raise RuntimeError(str(list(m)))


class Rec(Run):
    def __init__(self, w):
        self.w, self.names = w, N


real_season = SD.season
def season(self, *a, **k):
    alive = set(self.w.persons)
    t = time.time()
    r = real_season(self, *a, **k)
    state["k"] = state.get("k", 0) + 1
    N.refresh(self.w)
    save({"season": state["k"], "state": Rec(self.w).snapshot(alive), "names": dict(N.names), "hash": r["hash"], "endings": _p(r.get("endings")), "near": _p(r.get("near"))},
         os.path.join(G, f"s{state['k']:02d}.pkl"))
    say(f"SEASON {state['k']} done in {time.time()-t:.0f}s endings {r.get('endings')}")
    return r
def _p(v):
    from simlib import _plain
    return _plain(v)
SD.season = season
PS.SeasonDriver.season = season

real = PS.surface_trace
def traced(*a, **k):
    ob = k.get("on_build")
    def on_build(w):
        state["w"] = w
        N.refresh(w)
        ob(w)
    k["on_build"] = on_build
    return real(*a, **k)
PS.surface_trace = traced
PS.serve(SEED, SEASONS, [PID], In(), Out())
end = state["msg"]
w = state["w"]
N.refresh(w)
if "refused" in end:
    say("REFUSED", N.tr(end["refused"]))
json.dump(deep(end), open(os.path.join(G, "end.json"), "w"), ensure_ascii=False, indent=0)
# what the world records of everything the seat did, and what followed from it (not shown to the player)
by_cause = collections.defaultdict(list)
for e in w.log:
    for c in e.causes:
        by_cause[c].append(e)
acts = []
for a in w.acts:
    if a.actor == PID and a.day:
        evs = [e for e in by_cause.get(a.id, []) if e.kind != "claim.deposited"]
        acts.append({"verb": a.verb, "subject": N.n(subject_of(a)), "payload": N.val(a.payload), "day": a.day, "tick": evs[0].emitted_at if evs else None,
                     "events": [(e.kind, e.degree, e.day, [(N.n(c.subject), c.field, N.val(c.delta)) for c in e.changes][:8]) for e in evs]})
json.dump(acts, open(os.path.join(G, "world_acts.json"), "w"), ensure_ascii=False, indent=0, default=str)
later = []
for a in w.acts:
    if a.actor != PID and a.day and a.payload and PID in json.dumps(a.payload, default=str):
        evs = [e for e in by_cause.get(a.id, []) if e.kind != "claim.deposited"]
        later.append({"actor": N.n(a.actor), "verb": a.verb, "subject": N.n(subject_of(a)), "events": [(e.kind, e.degree, e.emitted_at, e.day) for e in evs]})
json.dump(later, open(os.path.join(G, "others_acts.json"), "w"), ensure_ascii=False, indent=0, default=str)
by_id = {a.id: a for a in w.acts}
def who(e):
    a = next((by_id[c] for c in e.causes if c in by_id), None)
    return None if a is None else (N.n(a.actor), a.verb, N.n(subject_of(a)), a.day)
json.dump([(e.kind, e.degree, e.emitted_at, e.day, [(N.n(c.subject), c.field, N.val(c.delta)) for c in e.changes][:14], who(e)) for e in w.log if e.kind != "claim.deposited"],
          open(os.path.join(G, "events.json"), "w"), ensure_ascii=False, default=str)
say(f"END at {time.time()-state['t']:.0f}s hash {end.get('content_hash')}")

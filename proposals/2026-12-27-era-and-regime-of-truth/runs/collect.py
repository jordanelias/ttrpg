"""Run the shipped season loop on one seed and dump every act, event and the four leads' state."""
import sys, json, gzip, time
from engine.season.harness import storybar as SB
from engine.season.state.carriers import subject_of
from engine.season.state.attribution import causing_act

seed, seasons, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
LEADS = ["p_npc_020", "p_npc_050", "p_npc_052", "p_npc_021"]
snaps = []
t0 = time.time()

def snap(w, label):
    s = {"after_season": label, "leads": {}}
    for pid in LEADS:
        p = w.persons.get(pid)
        if p is None:
            s["leads"][pid] = None
            continue
        s["leads"][pid] = {
            "name": p.name, "body": getattr(p, "body", None),
            "pursuits": dict(p.pursuits), "conviction": {k: v for k, v in p.conviction.items() if v},
            "stance": [repr(r) for r in p.stance],
            "tenures": [(t.kind, t.object, t.degree) for t in w.tenures if t.subject == pid and t.live],
            "claims": len(p.ledger),
        }
    snaps.append(s)

def on_season(w, summary, n):
    snap(w, len(snaps))
    print(f"seed {seed} season {len(snaps)-1} done, {n} events, {time.time()-t0:.0f}s", flush=True)

w, d, bounds = SB.drive(seed, seasons, "off", on_season=on_season)
refused = SB.refusal_sets(w, max(w.tick, 0))[0]
acts, events = {}, []
for i, e in enumerate(w.log):
    season = sum(1 for b in bounds if b <= i) - 1
    a = d.act_of.get(e.id) or causing_act(w, e)
    events.append({"id": e.id, "kind": e.kind, "season": season, "day": e.day, "degree": e.degree,
                   "act": a.id if a else None, "causes": list(e.causes),
                   "changes": [(c.kind if hasattr(c, "kind") else None, getattr(c, "field", None), getattr(c, "subject", None)) for c in e.changes]})
    if a and a.id not in acts:
        sc = w.acts.scene_of(a.id)
        occ = getattr(sc, "occasion", None) if sc else None
        acts[a.id] = {"id": a.id, "actor": a.actor, "verb": a.verb, "subject": subject_of(a), "payload": {k: str(v)[:160] for k, v in (a.payload or {}).items()} if isinstance(a.payload, dict) else str(a.payload),
                      "via": a.via, "day": a.day, "season": season, "refused": a.id in refused,
                      "occasion": [getattr(occ, "source", None), str(getattr(occ, "about", None))] if occ else None,
                      "decided": str(getattr(sc, "decided", None)) if sc else None}
names = {pid: p.name for pid, p in w.persons.items()}
for pid, p in (getattr(w, "propositions", {}) or {}).items():
    names[pid] = f"PROP[{getattr(p,'mood','')}] {getattr(p,'content', getattr(p,'text', p))}"[:200]
for rid, r in w.rungs.items():
    names.setdefault(rid, getattr(r, "name", None) or rid)
gzip.open(out, "wt").write(json.dumps({"seed": seed, "seasons": seasons, "acts": list(acts.values()), "events": events,
                                        "names": names, "snaps": snaps}, default=str))
print("written", out, len(acts), len(events), f"{time.time()-t0:.0f}s")

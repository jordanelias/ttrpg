"""S-R08 probe: one realm season, seed S, the chooser WATCHED (never steered); dump per-deliberation candidates+scores+pick."""
import sys, json, os
os.environ.setdefault("PYTHONHASHSEED", "0")
from engine.season.boot.realm import build_realm
from engine.season.harness import probes as P
from engine.season.decision import choose as CH
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.state.carriers import subject_of

seed = int(sys.argv[1]); seasons = int(sys.argv[2]); out = sys.argv[3]
w = build_realm(seed)
d = SeasonDriver(w)
rows = []
tau = float(w.fixtures.get("choice_temperature"))
def watch(p, q, ranked, terms, sampled):
    scores = [CH.score_total(t) for t in terms]
    rows.append({"p": p.id, "tick": w.tick, "tau": CH.own_temperature(p, w.fixtures),
                 "c": [(c.verb, c.subject or "", round(s, 6)) for c, s in zip(ranked, scores)],
                 "pick": (sampled[0].verb, sampled[0].subject or "") if sampled else None,
                 "src": q.source})
real = P.chooser(w, verbs=resolvable_verbs(), watch=watch)
for _ in range(seasons):
    d.season(real, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
acts = [(a.actor, a.verb) for a in d.resolved]
json.dump({"seed": seed, "seasons": seasons, "tau": tau, "rows": rows, "resolved": acts, "hash": w.content_hash()}, open(out, "w"))
print("done", len(rows), len(acts))

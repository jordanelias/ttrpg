import sys, math
sys.path.insert(0, "/home/user/ttrpg")
from engine.season.boot.realm import build_realm
from engine.season.decision import options as O, choose as CH
from engine.season.state.carriers import Candidate
from engine.season.state.ids import draw_factory
axis = "deontological_instrumental"
w = build_realm(0)
cast = sorted((p for p in w.persons.values() if not p.is_cohort), key=lambda p: p.id)
fx = w.fixtures.sweep("refusal_axis", axis).sweep("scruple_temperature", 0.2)
tick = [0]
draw = draw_factory(w.world_seed, lambda: tick[0])
# pick: a person with the smallest positive 'lie' margin, one with the largest, and one with none
rows = []
for p in cast:
    tol = O.refusal_tolerance(p, axis)
    rows.append((O.scruple("lie", axis, tol), p, tol))
rows.sort(key=lambda r: r[0])
none = [r for r in rows if r[0] == 0]
pos = [r for r in rows if r[0] > 0]
picks = [("smallest margin", pos[0]), ("median margin", pos[len(pos)//2]), ("largest margin", pos[-1])] + ([("no margin", none[0])] if none else [])
N = 3000
for label, (m, p, tol) in picks:
    gave = 0
    for t in range(N):
        tick[0] = t
        kept, marked = CH.strike_scruples(p, [Candidate("lie", subject="x")], fx, draw, lambda c: 0.0)
        gave += bool(kept)
    print(f"{label:16} {p.id:28} tol {tol:+.3f} lie margin {m:.3f} -> gave way {gave}/{N} = {gave/N:.3f}; analytic exp(-m/T) = {math.exp(-m/0.2):.3f}")
# T = 0 control: threshold, deterministic
fx0 = w.fixtures.sweep("refusal_axis", axis)
for label, (m, p, tol) in picks:
    kept, marked = CH.strike_scruples(p, [Candidate("lie", subject="x")], fx0, draw, lambda c: 0.0)
    print(f"T=0 {label:16} kept={bool(kept)}")
# replay: same tick twice -> same result
tick[0] = 7
a = [bool(CH.strike_scruples(p, [Candidate("lie", subject="x")], fx, draw, lambda c: 0.0)[0]) for _, (m, p, t) in picks]
b = [bool(CH.strike_scruples(p, [Candidate("lie", subject="x")], fx, draw, lambda c: 0.0)[0]) for _, (m, p, t) in picks]
print("replay equal:", a == b)

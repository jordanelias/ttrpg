# S-R03: a slate where nothing has worth: does the lap's first pick follow the NUMBER OF COPIES of a verb?
from collections import Counter
from engine.season.decision import choose as CH
from engine.season.state.carriers import Candidate, Person
from engine.season.state.ids import draw_factory
from engine.season.data.fixtures import REALM_FIXTURES
fx = REALM_FIXTURES
p = Person("p_x", "x")
def slate(copies):  # verb -> n instances (distinct subjects)
    out = []
    for v, n in copies.items():
        out += [Candidate(v, f"s_{v}_{i}") for i in range(n)]
    return out
def share(copies, scoref, n=1500):
    first = Counter()
    for t in range(n):
        ticker = [t]
        draw = draw_factory(7, lambda t=t: t)
        c = slate(copies)
        order = CH._sample_order(c, scoref, p, fx, draw)
        first[order[0].verb] += 1
    return {k: round(v / n, 3) for k, v in first.most_common()}
zero = lambda c: 0.0
print("tau", fx.get("choice_temperature"))
for copies in ({"oblige": 30, "speak": 1, "tell": 1, "commit": 1}, {"oblige": 1, "speak": 1, "tell": 1, "commit": 1}, {"oblige": 8, "speak": 8, "tell": 8, "commit": 8}):
    print("ALL ZERO  copies", copies, "->", share(copies, zero))
# one real worth: a single candidate scores 0.5 above the rest, the 30 copies score 0
worth = lambda c: 0.5 if c.verb == "commit" else 0.0
print("ONE WORTH 0.5 on the single 'commit'; copies oblige 30:", share({"oblige": 30, "speak": 1, "tell": 1, "commit": 1}, worth))
tiny = lambda c: 0.04 if c.verb == "commit" else 0.0
print("tiny 0.04 on 'commit' (top <= 0.04):", share({"oblige": 30, "speak": 1, "tell": 1, "commit": 1}, tiny))

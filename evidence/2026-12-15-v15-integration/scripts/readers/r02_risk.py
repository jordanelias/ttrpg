from engine.season.decision import choose as CH
from engine.season.data.fixtures import REALM_FIXTURES
from engine.season.state.carriers import Candidate, Person
p = Person("p_x", "x"); p.pursuits = {"wealth": 1.0}
for gain in (0.0, 0.5):
    fx = REALM_FIXTURES.sweep("risk_gain", gain)
    row = {v: round(CH.risk_term(p, Candidate(v, "p_y"), fx, None), 3) for v in ("fight", "challenge", "accept", "march", "oblige", "speak")}
    print("risk_gain", gain, "->", row)

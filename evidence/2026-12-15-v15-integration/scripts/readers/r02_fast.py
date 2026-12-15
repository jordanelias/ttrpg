import sys, itertools
from engine.season.harness import probes as P
from engine.season.decision import choose as CH
from engine.season.data.fixtures import DEFAULT_FIXTURES, REALM_FIXTURES
from engine.season.data.verbs import VERB_TABLE
from engine.season.state.carriers import Candidate, Person
keys = ("scar_weight_shift","scar_season_cap","scar_lean_floor","scar_vindication","scar_hold","aim_gain","risk_gain","risk_unknown_chance","confliction_weight","refusal_memory","scene_budget","scenes_per_lap","choice_temperature")
print("REALM_FIXTURES:", {k: REALM_FIXTURES.get(k) for k in keys})
# ---- (1) SCAR -> CHOICE (EXECUTES): a person with two equal pursuits, a scar on one, shift 0 vs 0.5
w = P.tiny_world(REALM_FIXTURES)
def person(scar_a=0):
    p = Person("p_x", "x"); p.pursuits = {"wealth": 1.0, "honour": 1.0}; p.scar = {"wealth": scar_a} if scar_a else {}
    return p
verbs = [v for v in VERB_TABLE]
def top3(p, fx):
    memo = CH.deliberation_memo(p, fx)
    rows = []
    for v in verbs:
        t = CH.score_terms(p, Candidate(v), fx, memo, None, None)
        rows.append((CH.score_total(t), v))
    rows.sort(key=lambda x: (-x[0], x[1]))
    return rows[:3], rows
for shift in (0, 0.5, 1.0):
    fx = REALM_FIXTURES.sweep("scar_weight_shift", shift)
    for sc in (0, 1, 2, 3):
        p = person(sc)
        t3, allr = top3(p, fx)
        nz = sum(1 for s, _ in allr if abs(s) > 1e-9)
        print(f"scar_weight_shift={shift} scar(wealth)={sc}: weights={CH.deliberation_memo(p, fx)[CH._AXIS_W] if hasattr(CH,'_AXIS_W') else '?'} top3={[(v, round(s,3)) for s,v in t3]} nonzero={nz}")

import sys; sys.path.insert(0, "/home/user/ttrpg")
from engine.season.harness import probes as P
from engine.season.decision import choose as CH
from engine.season.state.carriers import Candidate
from engine.season.data.verbs import VERB_TABLE
w = P.tiny_world()
ids = list(w.persons)
A, B = ids[0], ids[1]
fx = w.fixtures.sweep("stance_polarity", "declared")
res = {}
for v in ["open_case","interview","surveil","sabotage","raze","seize","challenge","capture","arrest","requisition","forge","conceal","tell","lie","tend","give","accept","fight"]:
    if v not in VERB_TABLE: continue
    out = []
    for val in (-25, 25):
        p = w.persons[A]; p.stance = [(B, -1 if val < 0 else 1, 5)] * 5
        try: out.append(round(CH.stance_term(p, Candidate(v, B), fx), 3))
        except Exception as e: out.append(type(e).__name__)
    res[v] = (VERB_TABLE[v].regard_sign, out)
print("verb  regard_sign  [term at hated(-25), term at liked(+25)]")
for v, r in res.items(): print(f"{v:12s} {r[0]!s:5} {r[1]}")

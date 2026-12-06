"""R7 (L13): what causes[] links. A real wrong, then (planted past L2) B challenges A, A accepts: print each Event, its causes, its ending."""
import sys; sys.path.insert(0, '/tmp/claude-0/s/820534643000/scratchpad/c_feud')
from lib import *
w, d = world()
for pid in (A, B, C, D): w.persons[pid].pursuits = {'justice': 3.0}
o1 = run(w, d, Act(id="wrong0", actor=A, verb="fight", payload={"subject": B}))
p = w.persons[B]; p.ledger.append(Claim("c_feud_deed", B, A, "fight.declared", True, w.tick, "firsthand", 100, "own"))
o2 = run(w, d, Act(id="ch0", actor=B, verb="challenge", payload={"subject": A}))
o3 = run(w, d, Act(id="acc0", actor=A, verb="accept", payload={"subject": "rec:ch0", "to": B}))
for e in o1 + o2 + o3:
    print(e.kind, '| causes', list(e.causes), '| ending', getattr(e, 'ending', None))
print('Record content', w.records['rec:ch0'].subject_matter)

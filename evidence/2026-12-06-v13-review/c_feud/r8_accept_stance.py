"""R8 (L6): what accept's stance term reads. After B's challenge, A's regard of the Record vs of the challenger B."""
import sys; sys.path.insert(0, '/tmp/claude-0/s/820534643000/scratchpad/c_feud')
from lib import *
w, d = world()
for pid in (A, B, C): w.persons[pid].pursuits = {'justice': 3.0}
w.persons[B].ledger.append(Claim("c_feud_deed", B, A, "fight.declared", True, w.tick, "firsthand", 100, "own"))
run(w, d, Act(id="ch0", actor=B, verb="challenge", payload={"subject": A}))
print('regard(A, rec:ch0)', reg(w, A, 'rec:ch0'), '| regard(A, B)', reg(w, A, B))
print('attributed deeds of rec:ch0 in A', [(c.subject, c.predicate) for c in PQ.attributed_deeds(w.persons[A].ledger, 'rec:ch0')])
print('attributed deeds of B in A', [(c.subject, c.predicate) for c in PQ.attributed_deeds(w.persons[A].ledger, B)])
acc = [r for r in formed(w, A) if r[0] == 'accept']
print('accept candidate', acc[:1])
# control: A's regard of B planted strongly negative (-5 row): does accept's stance move?
w.persons[A].stance = list(w.persons[A].stance) + [(B, -5.0, 1.0)]
acc2 = [r for r in formed(w, A) if r[0] == 'accept']
print('accept with A hating B (row -5):', acc2[:1])

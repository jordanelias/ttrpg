"""R1 (L1-L3): a wrong (A fights B, hand-built, real fold + witness) -- who is 'the wronged'? who holds the grievance, how big, does it fade?
Sweep B's (and C's, identical) temperament over the 15 single pursuits; control: no act."""
import sys; sys.path.insert(0, '/tmp/claude-0/s/820534643000/scratchpad/c_feud')
from lib import *
import yaml
PURS = yaml.safe_load(open('/home/user/ttrpg/references/descriptor_registry.yaml'))['pursuit_roster']['names']
rows = []
for i, pur in enumerate(PURS):
    w, d = world()
    for pid in (B, C, D): w.persons[pid].pursuits = {pur: 3.0}
    # control readings before
    pre = (disp(w, B, A), disp(w, C, A))
    out = run(w, d, Act(id=f"wr{i}", actor=A, verb="fight", payload={"subject": B}))
    kinds = [e.kind for e in out]
    held = {pid: sorted({c.predicate for c in w.persons[pid].ledger if c.predicate in ('fight.declared','body.changed','person.died','duel.yielded') }) for pid in (B, C, D) if pid in w.persons}
    g = {pid: (disp(w, pid, A), round(griev(w, pid, A).deeds, 3) if pid in w.persons else None) for pid in (B, C, D)}
    # memory: advance tick 40 seasons with no MATTER (fade is computed when read)
    w.tick += 40
    g40 = {pid: (disp(w, pid, A), round(griev(w, pid, A).deeds, 3) if pid in w.persons else None, reg(w, pid, A)) for pid in (B, C)}
    rows.append((pur, pre, kinds, held, g, g40))
    print(pur, 'pre', pre, '| kinds', kinds, '| held', held, '| (dispute, grievance.deeds) B/C/D', g, '| +40 seasons', g40, flush=True)
nB = sum(1 for r in rows if r[4][B][0]); nC = sum(1 for r in rows if r[4][C][0]); nD = sum(1 for r in rows if r[4][D][0])
print('SUMMARY over', len(rows), 'temperaments: B (victim) holds dispute', nB, '| C (bystander, same temperament) holds dispute', nC, '| D (elsewhere)', nD)
print('B alive in', sum(1 for r in rows if B in [x for x in r[4] if r[4][x][0] is not None]), 'arms')

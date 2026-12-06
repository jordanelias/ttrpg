"""R1b (L1/L2): A (p_mid) attacks B (p_low) with a hand-built `fight`; C (p_other) watches. All three hold pursuits {justice: 3}
(which condemns fight.declared and body.changed: deed_steps < 0). n trials (act id varies). Who does each hold a dispute with afterwards?
Control: no act (all False)."""
import sys, collections; sys.path.insert(0, '/tmp/claude-0/s/820534643000/scratchpad/c_feud')
from lib import *
N = int(sys.argv[1]) if len(sys.argv) > 1 else 20
tally = collections.Counter(); ex = None
w0, d0 = world()
for pid in (A, B, C): w0.persons[pid].pursuits = {'justice': 3.0}
print('CONTROL no act:', {(x, y): disp(w0, x, y) for x in (A, B, C) for y in (A, B) if x != y})
for i in range(N):
    w, d = world()
    for pid in (A, B, C): w.persons[pid].pursuits = {'justice': 3.0}
    out = run(w, d, Act(id=f"bl{i}", actor=A, verb="fight", payload={"subject": B}))
    bc = [e for e in out if e.kind == 'body.changed']
    changed = sorted({getattr(ch, 'subject', None) for e in bc for ch in e.changes}) if bc else []
    a_hit = A in changed
    tally['A_also_wounded' if a_hit else 'A_untouched'] += 1
    for x in (A, B, C):
        for y in (A, B):
            if x != y and x in w.persons and y in w.persons:
                tally[(x, 'disputes', y, 'A_hit' if a_hit else 'A_clean', disp(w, x, y))] += 1
    if B in w.persons:
        fd = [(c.subject) for c in w.persons[B].ledger if c.predicate == 'fight.declared']
        sn = [(c.subject, getattr(c.value, 'who', None)) for c in w.persons[B].ledger if c.predicate == 'seen']
        tally[('B fight.declared subject', tuple(fd))] += 1
        tally[('B seen (subject,who)', tuple(sn))] += 1
    if C in w.persons:
        tally[('C fight.declared subject', tuple(c.subject for c in w.persons[C].ledger if c.predicate == 'fight.declared'))] += 1
    tally[('alive', A in w.persons, B in w.persons)] += 1
for k, v in sorted(tally.items(), key=lambda kv: str(kv[0])): print(k, v)

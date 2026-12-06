"""R4 (L9 values, L11, L12): a duel to the DEATH (challenge payload stakes='death'); B weak (End 1) so he often falls. C present, D absent.
Arms: (k0) control: no bond; (k1) C and D hold `bond:kin` claims of B; (k2) k1 + stored stance (B, +5, 1) in C and D (a friend's love).
After B dies: does C/D hold a dispute with the killer A? regard? does C form a challenge on A (revenge)? n trials per arm."""
import sys, collections; sys.path.insert(0, '/tmp/claude-0/s/820534643000/scratchpad/c_feud')
from lib import *
N = int(sys.argv[1]) if len(sys.argv) > 1 else 10
for arm in ('k0', 'k1', 'k2'):
    T = collections.Counter()
    for i in range(N):
        w, d = world()
        for pid in (A, B, C, D): w.persons[pid].pursuits = {'justice': 3.0}
        p = w.persons[B]
        p.ledger.append(Claim("c_feud_deed", B, A, "fight.declared", True, w.tick, "firsthand", 100, "own"))
        p.stance = list(p.stance) + [(A, -4.0, 1.0)]
        w.persons[A].attributes = {END: 6, STR: 4}; w.persons[B].attributes = {END: 1, STR: 4}
        for k in (C, D):
            if arm in ('k1', 'k2'): w.persons[k].ledger.append(Claim(f"c_kin_{k}", k, B, "bond:kin", True, w.tick, "firsthand", 100, "own"))
            if arm == 'k2': w.persons[k].stance = list(w.persons[k].stance) + [(B, 5.0, 1.0)]
        run(w, d, Act(id=f"kc{i}", actor=B, verb="challenge", payload={"subject": A, "stakes": "death"}))
        rec = w.records[f"rec:kc{i}"]
        out = run(w, d, Act(id=f"ka{i}", actor=A, verb="accept", payload={"subject": f"rec:kc{i}", "to": B}))
        died = B not in w.persons
        T[('stakes', rec.subject_matter.get('stakes'), 'B died', died, 'A died', A not in w.persons)] += 1
        if not died or A not in w.persons: continue
        for k in (C, D):
            seenB = [(getattr(c.value, 'who', None)) for c in w.persons[k].ledger if c.predicate == 'seen' and c.subject == B]
            T[(k, 'holds person.died of B', any(c.predicate == 'person.died' and c.subject == B for c in w.persons[k].ledger),
               'seen-on-B who', tuple(seenB), 'dispute with killer', disp(w, k, A), 'regard', reg(w, k, A))] += 1
        fc = [r for r in formed(w, C) if r[1] == A and r[0] in ('challenge', 'speak', 'fight', 'conspire')]
        T[('C forms on killer', tuple(sorted({r[0] for r in fc})))] += 1
    print('=== arm', arm)
    for k, v in sorted(T.items(), key=lambda kv: str(kv[0])): print('  ', k, v)

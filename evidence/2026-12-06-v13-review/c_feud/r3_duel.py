"""R3 (L5-L10 with L2 planted past): B (pursuits justice 3, planted correctly-attributed deed of A, stored grudge -4) challenges A
(hand-built act with payload {subject} only, as a computed challenge carries). Then: the Record; does A FORM accept, with which score terms,
weak vs strong (A End1 vs End6), fresh vs wounded; the duel (accept act); who knows the yield vs the wound; witness C's and D's regard of
victor/loser; disputes both ways; does accept form AGAIN on the same Record after the duel; can it be resolved again; does B form a
second challenge; forgive formed?  n trials over act ids for the duel outcome."""
import sys, collections; sys.path.insert(0, '/tmp/claude-0/s/820534643000/scratchpad/c_feud')
from lib import *
N = int(sys.argv[1]) if len(sys.argv) > 1 else 10
def setup(a_end=4, b_end=4):
    w, d = world()
    for pid in (A, B, C, D): w.persons[pid].pursuits = {'justice': 3.0}
    p = w.persons[B]
    p.ledger.append(Claim("c_feud_deed", B, A, "fight.declared", True, w.tick, "firsthand", 100, "own"))
    p.stance = list(p.stance) + [(A, -4.0, 1.0)]
    w.persons[A].attributes = {END: a_end, STR: 4}; w.persons[B].attributes = {END: b_end, STR: 4}
    return w, d
T = collections.Counter()
# --- the challenge and the Record (one world, shown once)
w, d = setup()
out = run(w, d, Act(id="ch0", actor=B, verb="challenge", payload={"subject": A}))
print('challenge events', [e.kind for e in out])
rec = w.records.get("rec:ch0")
print('Record', rec.kind if rec else None, rec.subject_matter if rec else None)
print('challenges_heard(A)', WQ.challenges_heard(w, w.persons[A]))
acc = [r for r in formed(w, A) if r[0] == 'accept']
print('A forms accept:', [(r[1], r[2], r[3], r[4]) for r in acc][:3], '| A top 3:', [(r[0], r[1], r[4]) for r in sorted(formed(w, A), key=lambda r: -r[4])[:3]])
print('challenge.issued claim holders/subject:', claims_of(w, 'challenge.issued'))
# --- accept score: weak vs strong vs wounded A
for label, ae, be, body in (('even', 4, 4, None), ('A weak End1 vs B End6', 1, 6, None), ('A strong End6 vs B End1', 6, 1, None), ('A even but body 200/1000', 4, 4, 200)):
    w, d = setup(ae, be)
    if body is not None: w.persons[A].body = body
    run(w, d, Act(id="ch0", actor=B, verb="challenge", payload={"subject": A}))
    acc = [r for r in formed(w, A) if r[0] == 'accept']
    print('ACCEPT SCORE', label, [(r[3], r[4]) for r in acc][:1], 'rank', [1 + sum(1 for x in formed(w, A) if x[4] > r[4]) for r in acc][:1])
# --- the duel, n trials
for i in range(N):
    w, d = setup()
    run(w, d, Act(id=f"ch{i}", actor=B, verb="challenge", payload={"subject": A}))
    pre = {'regC_A': reg(w, C, A), 'regC_B': reg(w, C, B), 'regD_A': reg(w, D, A), 'regD_B': reg(w, D, B), 'stanceC': len(w.persons[C].stance), 'stanceD': len(w.persons[D].stance)}
    pre_disp = (disp(w, B, A), disp(w, A, B))
    out = run(w, d, Act(id=f"acc{i}", actor=A, verb="accept", payload={"subject": f"rec:ch{i}", "to": B}))
    kinds = [e.kind for e in out]
    ending = next((e.ending for e in out if getattr(e, 'ending', None)), ())
    T[('ending', ending)] += 1
    T[('kinds', tuple(kinds))] += 1
    yh = claims_of(w, 'duel.yielded'); bh = claims_of(w, 'body.changed'); eh = claims_of(w, 'accept.declared')
    T[('who holds duel.yielded', tuple(sorted(yh)))] += 1
    T[('who holds body.changed', tuple(sorted(bh)))] += 1
    T[('accept.declared subjects', tuple(sorted({s for v in eh.values() for (s, _, _) in v})))] += 1
    post = {'regC_A': reg(w, C, A), 'regC_B': reg(w, C, B), 'regD_A': reg(w, D, A), 'regD_B': reg(w, D, B), 'stanceC': len(w.persons[C].stance) if C in w.persons else None, 'stanceD': len(w.persons[D].stance)}
    T[('witness regard moved (C,D toward A,B)', tuple(k for k in pre if pre[k] != post[k]))] += 1
    if A in w.persons and B in w.persons:
        T[('disputes before (B->A, A->B)', pre_disp, 'after', (disp(w, B, A), disp(w, A, B)))] += 1
        T[('challenges_heard(A) after duel', WQ.challenges_heard(w, w.persons[A]))] += 1
        acc2 = [r for r in formed(w, A) if r[0] == 'accept']
        T[('A forms accept AGAIN after duel', len(acc2) > 0)] += 1
        ch2 = [r for r in formed(w, B) if r[0] == 'challenge' and r[1] == A]
        T[('B (challenger) forms challenge on A again', len(ch2) > 0)] += 1
        chA = [r for r in formed(w, A) if r[0] == 'challenge' and r[1] == B]
        T[('A (challenged) forms challenge on B after', len(chA) > 0)] += 1
        fg = [r for r in formed(w, B) if r[0] == 'forgive']
        T[('B forms forgive on A', [(r[1], r[4]) for r in fg][:1].__repr__())] += 1
        out2 = run(w, d, Act(id=f"acc{i}b", actor=A, verb="accept", payload={"subject": f"rec:ch{i}", "to": B}))
        T[('second accept of SAME Record resolves', tuple(e.kind for e in out2)[:3])] += 1
for k, v in sorted(T.items(), key=lambda kv: str(kv[0])): print(k, v)

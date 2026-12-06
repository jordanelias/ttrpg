"""R2b (L4): plot and violence. (4) wrongdoer A holds a seat (off_dicastery) that B's ledger names: does `conspire` (plot) form?
(5) after a REAL attack (hand-built fight A->B, n trials), does B form `fight` (violence, `defence` context) or `challenge` on A?"""
import sys, collections; sys.path.insert(0, '/tmp/claude-0/s/820534643000/scratchpad/c_feud')
from lib import *
from engine.season.state.carriers import Tenure
# (4)
w, d = world()
p = w.persons[B]; p.pursuits = {'justice': 3.0}
p.ledger.append(Claim("c_feud_deed", B, A, "fight.declared", True, w.tick, "firsthand", 100, "own"))
p.stance = list(p.stance) + [(A, -4.0, 1.0)]
w.add_tenure(Tenure("t_feud_seat", A, "off_dicastery", "hold", since=0))
p.ledger.append(Claim("c_feud_seat", B, "off_dicastery", "hold", A, w.tick, "firsthand", 100, "own"))
print('(4) plot_targets(B)', WQ.plot_targets(w, p), '| legitimacy(B,A)', round(PQ.legitimacy(p, A, w.fixtures.get("estimate_window_seasons"), *fxargs(w)[:1], w.fixtures.get("scar_hold"), w.fixtures.get("scar_primary_mass")), 3) if hasattr(PQ,'legitimacy') else None)
f = formed(w, B)
for r in sorted(f, key=lambda r: -r[4])[:8]: print('   ', r[0], r[1], r[3], r[4], r[5])
print('   conspire formed:', [(r[1], r[4]) for r in f if r[0] == 'conspire'])
# (5)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 12
t = collections.Counter()
for i in range(N):
    w, d = world()
    for pid in (A, B, C): w.persons[pid].pursuits = {'justice': 3.0}
    out = run(w, d, Act(id=f"bl{i}", actor=A, verb="fight", payload={"subject": B}))
    if A not in w.persons or B not in w.persons: t['someone died'] += 1; continue
    a_hit = any(ch.subject == A for e in out if e.kind == 'body.changed' for ch in e.changes)
    f = formed(w, B)
    on_a = sorted({r[0] for r in f if r[1] == A})
    att = PQ.attackers_of(w.persons[B].ledger, B, __import__('engine.season.decision.options', fromlist=['x'])._OPPONENT_DEED_KINDS)
    t[('A_hit' if a_hit else 'A_clean', 'B attackers_of', tuple(att), 'B forms on A', tuple(v for v in on_a if v in ('fight', 'challenge', 'speak', 'conspire')))] += 1
    fa = formed(w, A)
    t[('A_hit' if a_hit else 'A_clean', 'A (attacker) forms on B', tuple(sorted({r[0] for r in fa if r[1] == B and r[0] in ('fight', 'challenge', 'speak')})))] += 1
for k, v in sorted(t.items(), key=lambda kv: str(kv[0])): print(k, v)

import sys; sys.path.insert(0, '/tmp/claude-0/s/820534643000/scratchpad/c_feud')
from lib import *
from engine.season.state.carriers import Tenure
print('HOLD_OPEN_KINDS', sorted(PQ.HOLD_OPEN_KINDS) if hasattr(PQ,'HOLD_OPEN_KINDS') else None)
k = sorted(PQ.HOLD_OPEN_KINDS)[0]
w, d = world()
p = w.persons[B]; p.pursuits = {'justice': 3.0}
p.ledger.append(Claim("c_feud_deed", B, A, "fight.declared", True, w.tick, "firsthand", 100, "own"))
p.stance = list(p.stance) + [(A, -4.0, 1.0)]
w.add_tenure(Tenure("t_feud_seat", A, "off_dicastery", "hold", since=0))
p.ledger.append(Claim("c_seat1", B, "off_dicastery", k, True, w.tick, "firsthand", 100, "own"))
p.ledger.append(Claim("c_seat2", B, A, k, True, w.tick, "firsthand", 100, "own"))
p.ledger.append(Claim("c_knowsC", B, C, "bond:oath", True, w.tick, "firsthand", 100, "own"))
print("holders_named", PQ.holders_named(p.ledger, "off_dicastery"), '| plot_targets(B)', WQ.plot_targets(w, p))
f = formed(w, B)
for r in sorted(f, key=lambda r: -r[4])[:6]: print('   ', r[0], r[1], r[3], r[4], r[5])
print('conspire formed:', [(r[1], r[3], r[4], 1 + sum(1 for x in f if x[4] > r[4]), len(f)) for r in f if r[0] == 'conspire'])

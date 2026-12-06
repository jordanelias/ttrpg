"""X5 compare: cmp.py ARMFILE CONTROLFILE [season_index]  -- prints the group's fire counters and deltas.
season_index 0 reads the control's per-season snapshot (when the control ran 2 seasons and the arm 1)."""
import json, sys
from collections import Counter
a = json.load(open(sys.argv[1])); c = json.load(open(sys.argv[2]))
si = int(sys.argv[3]) if len(sys.argv) > 3 else None
def view(r, snap):
    if snap is None or not r.get('per_season') or snap >= len(r['per_season']):
        return dict(kinds=r.get('kinds', {}), C=r.get('C', {}), told_chain=r.get('told_chain', {}), attempted=r.get('attempted', {}),
                    refused=r.get('refused', {}), made=r.get('made', {}), invariants=r.get('invariants', []), resolved=r.get('resolved'))
    return r['per_season'][snap]
A = view(a, None); Cc = view(c, si)
print('ARM', a['arm'], a['seed'], a['seasons'], 'ok' if a['ok'] else a.get('error'), 'secs', a['secs'])
print('hash arm', a.get('season_hash'), '\nhash ctl', c.get('season_hash'))
print('invariants arm', len(A['invariants']), A['invariants'][:3], '| ctl', len(Cc['invariants']))
print('resolved', A['resolved'], 'vs', Cc['resolved'])
ka, kc = Counter(A['kinds']), Counter(Cc['kinds'])
diff = {k: (ka[k], kc[k]) for k in set(ka) | set(kc) if ka[k] != kc[k]}
print('n events', sum(ka.values()), 'vs', sum(kc.values()))
big = sorted(diff.items(), key=lambda kv: -abs(kv[1][0] - kv[1][1]))[:30]
print('kind deltas (arm, ctl):', big)
new = sorted(k for k in ka if ka[k] and not kc[k]); gone = sorted(k for k in kc if kc[k] and not ka[k])
print('kinds new in arm:', new); print('kinds gone in arm:', gone)
for key in ('attempted', 'refused', 'made'):
    x, y = Counter(A[key]), Counter(Cc[key])
    dd = {k: (x[k], y[k]) for k in set(x) | set(y) if x[k] != y[k]}
    print(key, 'deltas', sorted(dd.items(), key=lambda kv: -abs(kv[1][0] - kv[1][1]))[:25])
print('told_chain arm', A['told_chain'], '| ctl', Cc['told_chain'])
for k in sorted(set(A['C']) | set(Cc['C'])):
    print('C', k, 'arm', A['C'].get(k), '| ctl', Cc['C'].get(k))
for k in ('strife_nonzero', 'deaths', 'turnover', 'conviction_changed_persons', 'scar_max', 'ledger_median', 'ledger_total', 'self_told',
          'concluded_told', 'circle_claims', 'sources', 'stats', 'deciders'):
    if si is None: print(k, 'arm', a.get(k), '| ctl', c.get(k))
    else: print(k, 'arm', a.get(k))

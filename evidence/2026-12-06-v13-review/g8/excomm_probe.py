"""G8 CH: hand-built excommunication (test_cr34's Church world: tiny_world + 3 Church seats on D, accused p_mid docketed under
excommunication_deliberation). Fold `determine` through the real driver at 12 world seeds; read what a sanction does.
Control: same world with the docket row `legal_trial` (secular, disposes detain)."""
import sys
from collections import Counter
from engine.season.tests.test_cr34_declared_disposal import _church_world, _determine_now, JUDGE_SEAT, PARTY, CHURCH
from engine.season.tests.test_u7_remit import _kinds
from engine.season.queries import world_q as Q
from engine.season.data import rosters as R
from engine.season.loop.driver import SeasonDriver
res = Counter(); eff = Counter(); kinds_seen = Counter(); ci_moves = Counter()
for row in ("excommunication_deliberation", "legal_trial"):
    for s in range(12):
        w, d = _church_world(row=row, world_seed=s) if False else _church_world(row=row)
        w.world_seed = s
        commits0 = [t for t in w.persons[PARTY].tenures if t.kind=='commit' and t.live]
        fac0 = Q.faction_holding(w, PARTY)
        ci0 = Q.clock(w, 'church_influence')
        out = _determine_now(w, d, key=f"dt{s}")
        k = _kinds(out)
        kinds_seen[(row, tuple(k))] += 1
        bans = [t for t in w.tenures if t.kind in ('ban','detain') and t.subject==PARTY and t.live]
        commits1 = [t for t in w.persons[PARTY].tenures if t.kind=='commit' and t.live]
        res[(row, k[0] if k else None)] += 1
        if bans:
            eff[(row, 'tenures', tuple(sorted(t.kind for t in bans)), 'commits before/after', len(commits0), len(commits1), 'faction same', Q.faction_holding(w, PARTY)==fac0)] += 1
        ci_moves[(row, Q.clock(w,'church_influence') - ci0)] += 1
print('outcome first kind', dict(res))
print('kinds per determine', dict(kinds_seen))
print('effects when disposed', dict(eff))
print('CI delta (true fold)', dict(ci_moves))
print('accused faction', Q.faction_holding(w, PARTY), 'church', R.faction_prop_id(R.church_faction()))

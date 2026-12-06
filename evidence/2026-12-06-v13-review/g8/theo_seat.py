from engine.season.boot.realm import build_realm
from engine.season.data import rosters as R
from engine.season.queries import world_q as Q
w = build_realm(0); ch = R.church_faction(); head = Q.head(w, ch)
for t in w.persons[head].tenures:
    if t.kind == 'hold' and t.live: print('head', head, 'holds', t.object, getattr(w.offices.get(t.object), 'post', None), 'granted', sorted(t.granted_acts))
disp = [(pid, t.object) for pid, p in w.persons.items() for t in p.tenures if t.kind == 'hold' and t.live and 'dispatch' in t.granted_acts]
print('persons holding a dispatch-granting seat', len(disp), [(pid, Q.faction_holding(w, pid)) for pid, _ in disp][:12])

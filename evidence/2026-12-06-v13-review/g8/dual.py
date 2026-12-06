from engine.season.boot.realm import build_realm
from engine.season.data import rosters as R
from engine.season.queries import world_q as Q
from engine.season.decision import choose as C
from engine.season.state.carriers import Tenure
w = build_realm(0); ch = R.church_faction(); crown = R.faction_prop_id("Valorsmark")
p = next(p for p in w.persons.values() if C._of_church(p))
print('before: _of_church', C._of_church(p), 'faction_holding', Q.faction_holding(w, p.id))
w.add_tenure(Tenure("g8_dual", p.id, crown, "commit", 0))
print('dual commit (Church + Valorsmark): _of_church', C._of_church(w.persons[p.id]), 'faction_holding', Q.faction_holding(w, p.id))

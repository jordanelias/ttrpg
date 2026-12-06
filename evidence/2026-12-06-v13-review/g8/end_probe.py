"""G8 VE: realm seed 0 as built. (1) distance to each ending at build; (2) P: the King's own release+commit reaches `theocracy` (test_in27 recipe);
(3) N: the same membership planted with no act reports nothing; (4) after reaching, the driver's step is a report: endings_reached is a pure read
(hash unchanged by calling it)."""
from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver
from engine.season.queries import world_q as Q
from engine.season.data import rosters as R
from engine.season.state.carriers import Act, Tenure
from engine.season.tests.test_in27_endings import _admit, _fold, _king, CHURCH, CROWN, _settled_territories
w = build_realm(0)
fac = {p: Q.faction_holding(w, p) for p in w.persons}
off, king = _king(w)
st = _settled_territories(w)
hf = Counter()
for r in st:
    h = Q.governing_hold(w, r); hf[fac.get(h.subject) if h else None] += 1
print('BUILD: King', king, fac[king], '| settled territories', len(st), 'holder factions', dict(hf), '| endings', Q.endings_reached(w))
print('church members at build', sum(1 for f in fac.values() if f == CHURCH), 'of', len(w.persons))
h0 = w.content_hash(); Q.endings_reached(w); print('pure read: hash unchanged', w.content_hash() == h0)
d = SeasonDriver(w)
_admit(w, king, CHURCH, "g8")
k = _fold(w, d, Act(id="g8_release", actor=king, verb="release", payload={"subject": CROWN}),
          Act(id="g8_commit", actor=king, verb="commit", payload={"subject": CHURCH}))
got = Q.endings_reached(w)
print('P: after the King converts by act ->', k, [(e.ending, e.victory, e.acts) for e in got])
# N: planted with no act
w2 = build_realm(0); off2, king2 = _king(w2)
for t in w2.persons[king2].tenures:
    if t.kind == 'commit' and t.live and t.object == CROWN: t.until = w2.tick
w2.add_tenure(Tenure("g8_planted", king2, CHURCH, "commit", 0))
print('N: same condition planted, no act -> faction', Q.faction_holding(w2, king2) == CHURCH, 'endings', Q.endings_reached(w2))

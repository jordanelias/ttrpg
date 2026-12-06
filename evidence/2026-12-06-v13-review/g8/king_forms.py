"""G8 VE: does any path to `theocracy` FORM at build? The King's questions: is `commit` to the Church (or `release` of the Crown) offered; the King's heir."""
from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.data import rosters as R
from engine.season.queries import world_q as Q
from engine.season.decision.questions import assemble
from engine.season.decision.options import opening_set
w = build_realm(0); ch = R.church_faction()
king = Q.hold_force(w, next(o for o in sorted(w.offices) if w.offices[o].post == "King")).subject
p = w.persons[king]; tot = Counter(); church_commit = 0; release = 0
for q in Q.questions_for(w, p):
    for c in opening_set(p, assemble(p, q, 12), q, w.fixtures):
        tot[c.verb] += 1
        if c.verb == 'commit' and c.subject == ch: church_commit += 1
        if c.verb == 'release': release += 1
print('King', king, 'candidates', sum(tot.values()), 'commit rows', tot['commit'], 'commit-to-Church rows', church_commit, 'release rows', release)
# whole realm: who is offered commit to the Church at build (first 3 questions each, bounded)
offered = 0; persons = 0
for pid, pp in sorted(w.persons.items()):
    qs = Q.questions_for(w, pp)[:3]; persons += 1
    if any(c.verb == 'commit' and c.subject == ch for q in qs for c in opening_set(pp, assemble(pp, q, 12), q, w.fixtures)): offered += 1
print('persons offered commit-to-Church on their first 3 questions at build:', offered, 'of', persons)

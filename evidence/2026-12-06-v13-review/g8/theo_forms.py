"""G8: the Church's arc toward theocracy at FORMS. build_realm(0), PROXY bands at the start (24..28), all four CI switches on.
Who heads the Church; does `declare_occasion` give him the sovereign's creed; is his first question mandatory; does `declare` form; its score vs the top."""
from engine.season.boot.realm import build_realm
from engine.season.data.fixtures import DEFAULT_FIXTURES
from engine.season.data import rosters as R
from engine.season.queries import world_q as Q
from engine.season.decision import choose as C
from engine.season.decision.questions import assemble
from engine.season.decision.options import opening_set
fx = DEFAULT_FIXTURES
for k, v in dict(ci_assertive=24, ci_reach=25, ci_mass_seizure=26, ci_dominant=27, ci_ascendant=28, ci_pursuit_gain_on=True, ci_mu_shift_on=True,
                 ci_theocratic_occasion_on=True, ci_church_decline_on=True).items():
    fx = fx.sweep(k, v)
for label, f in (("ON", fx), ("OFF(control)", DEFAULT_FIXTURES)):
    w = build_realm(0, fixtures=f)
    ch = R.church_faction(); head = Q.head(w, ch)
    print(label, 'church head', head, 'sovereign', getattr(__import__('engine.season.queries.person_q', fromlist=['x']), 'SOVEREIGN_FACTION', None))
    if head is None: continue
    p = w.persons[head]
    occ = Q.declare_occasion(w, p)
    qs = Q.questions_for(w, p)
    print('   declare_occasion', occ, '| questions', len(qs), '| first mandatory', qs[0].mandatory if qs else None, 'bands', qs[0].bands if qs else None)
    if qs:
        q = qs[0]; cands = opening_set(p, assemble(p, q, 12), q, w.fixtures); m = C.deliberation_memo(p, w.fixtures)
        sc = sorted(((C.score_total(C.score_terms(p, c, w.fixtures, m, None, q)), c.verb, c.subject) for c in cands), reverse=True)
        dec = [s for s in sc if s[1] == 'declare']
        print('   cands', len(cands), 'top3', [(round(s[0], 2), s[1], s[2]) for s in sc[:3]], '| declare rows', [(round(s[0], 3), s[2]) for s in dec][:3],
              'rank', (sc.index(dec[0]) + 1) if dec else None)
print('--- every question of the Church head (ON): does `declare` form anywhere; the declare row requirements')
w = build_realm(0, fixtures=fx); head = Q.head(w, R.church_faction()); p = w.persons[head]
from collections import Counter
tot = Counter()
for q in Q.questions_for(w, p):
    cands = opening_set(p, assemble(p, q, 12), q, w.fixtures)
    tot.update(c.verb for c in cands)
    print('  q', q.id[:50], 'declare' in {c.verb for c in cands})
print('  verbs formed over all questions', dict(tot.most_common(12)), 'declare', tot['declare'])
from engine.season.data.verbs import VERB_TABLE
row = VERB_TABLE['declare']
print('  declare row: eligibility', getattr(row, 'eligibility', None), '| requires_typed', getattr(row, 'requires_typed', None), '| referent_class', getattr(row, 'referent_class', None))

"""G8 B21d FORMS: build_realm(0) with ci_assertive=28 (PROXY: the band reached at start) and ci_pursuit_gain_on True.
For each Church member (`choose._of_church`): his questions (`questions_for`), whether the first carries the band, the candidates the opening set
forms (`assemble` -> `opening_set`), whether any is a CI_GAIN_VERBS row, and `band_pursuit_gain` on it."""
from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.data.fixtures import DEFAULT_FIXTURES
from engine.season.queries import world_q as Q
from engine.season.decision import choose as C
from engine.season.decision.questions import assemble
from engine.season.decision.options import opening_set
from engine.season.decision.options import project
fx = DEFAULT_FIXTURES.sweep("ci_assertive", 28).sweep("ci_pursuit_gain_on", True)
w = build_realm(0, fixtures=fx)
mem = [p for p in w.persons.values() if C._of_church(p)]
print('church members (_of_church)', len(mem), [p.id for p in mem])
print('CI_GAIN_VERBS', C.CI_GAIN_VERBS)
tot = Counter()
for p in mem:
    qs = Q.questions_for(w, p)
    bands = qs[0].bands if qs else None
    verbs = Counter(); gains = []
    for q in qs[:12]:
        try:
            cands = opening_set(p, assemble(p, q, 12), q, w.fixtures)
        except Exception as e:
            print('  opening_set error', p.id, type(e).__name__, str(e)[:120]); cands = []
        for c in cands:
            verbs[c.verb] += 1
            if c.verb in C.CI_GAIN_VERBS:
                tot['gain_rows'] += 1
                if q is qs[0]: tot['gain_rows_on_first_q'] += 1
    print(p.id, 'questions', len(qs), 'first.bands', bands, 'cand verbs', dict(verbs.most_common(8)), 'gain-verb rows', sum(verbs[v] for v in C.CI_GAIN_VERBS))
print(dict(tot))
# --- scores: the gain-verb rows vs the best row on the same question, gain on vs off (the same q; off = switch False)
fx_off = fx.sweep("ci_pursuit_gain_on", False)
for p in mem:
    qs = Q.questions_for(w, p)
    if not qs: continue
    q = qs[0]
    cands = opening_set(p, assemble(p, q, 12), q, w.fixtures)
    m_on, m_off = C.deliberation_memo(p, fx), C.deliberation_memo(p, fx_off)
    sc_on = [(C.score_total(C.score_terms(p, c, fx, m_on, None, q)), c.verb, c.subject) for c in cands]
    sc_off = [(C.score_total(C.score_terms(p, c, fx_off, m_off, None, q)), c.verb, c.subject) for c in cands]
    gain_rows = [(a, b) for a, b in zip(sc_on, sc_off) if a[1] in C.CI_GAIN_VERBS]
    if gain_rows:
        print(p.id, 'n cands', len(cands), 'best on', max(sc_on)[:2], 'best off', max(sc_off)[:2],
              'gain rows (on, off):', [(round(a[0],3), round(b[0],3), a[1], a[2]) for a, b in gain_rows],
              'rank on', sorted([s[0] for s in sc_on], reverse=True).index(gain_rows[0][0][0]) + 1)
print('--- term breakdown of the best row and the gain row (on)')
print('TERM NAMES', getattr(C, 'TERM_NAMES', None))
for p in mem[:3]:
    qs = Q.questions_for(w, p); q = qs[0]
    cands = opening_set(p, assemble(p, q, 12), q, w.fixtures)
    m_on = C.deliberation_memo(p, fx)
    rows = sorted(((C.score_total(C.score_terms(p, c, fx, m_on, None, q)), c) for c in cands), key=lambda x: -x[0])
    best = rows[0][1]; gr = [c for _, c in rows if c.verb in C.CI_GAIN_VERBS]
    print(p.id, 'q', q.id[:40], 'best', best.verb, best.subject, C.score_terms(p, best, fx, m_on, None, q))
    if gr: print('    gain row', gr[0].verb, gr[0].subject, C.score_terms(p, gr[0], fx, m_on, None, q))
    print('    top5', [(round(s,2), c.verb) for s, c in rows[:5]])

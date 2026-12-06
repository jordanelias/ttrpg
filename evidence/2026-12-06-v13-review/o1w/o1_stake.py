"""O1 SCRATCH EMULATION of a seventh score term `stake` (no repo file edited; installed in-process by anat.py).

stake(p, c, q) = (1 + stance_gain) * K * [c answers an occasion stamped on his question naming c.subject]
                 * odds_weight(p, c) * admission_weight(p, c)          -- the pursuit term's own two factors
K is in VALENCE STEPS (the regard ladder `stance` reads: one step = |MEMBER_BAND| = 1), read at the stance term's own gain,
so a stake is 'worth K steps of regard' -- one ladder for both (S).

The occasion's identity is what `questions_for` throws away when it stamps a CLASS (`_stamped`); here each producer is
wrapped to record (person -> occasion -> ids), emulating a `Question.stakes` field (B21d.06 `bands` precedent).
ANSWERS is the data a roster row would carry (occasion -> verbs that answer it). NEED-gated occasions (an option that is a
stake only under a need) are gated on a positive shortfall claim the person holds (`SHORTFALL_PREDICATE`).
`succeed` is read person-side: a seat whose title he holds (formation already filters) that his own ledger names vacant.
arm grammar: stake:K[:noodds][:needfree]
"""
from collections import defaultdict

ANSWERS = {   # occasion producer (world_q) -> verbs whose act answers it
    'vacancies': ('confer',), 'recalls': ('revoke',), 'writs_addressed': ('comply', 'evade / defy'),
    'challenges_heard': ('accept',), 'warrants_heard': ('arrest',), 'matters_awaiting': ('convene',),
    'works_sites': ('work',), 'crossed_sites': ('restore',), 'war_fields': ('march', 'seize'),
    'holdings_to_found': ('establish',), 'wounded_with': ('tend',), 'disputes_held': ('challenge',),
    'plot_targets': ('conspire',), 'war_targets': ('declare',), 'grievance_creeds': ('declare',), 'claim_creeds': ('declare',),
    'detainees_held': ('interrogate',), 'uncontrolled_in_purview': ('seize',),
}
NEED_GATED = {'places_named': ('migrate', 'move'), 'larders_in_purview': ('requisition',)}
STAKES = defaultdict(dict)       # pid -> occasion -> frozenset(ids)
COUNT = defaultdict(int)


def install(CH, w, arm):
    import engine.season.queries.world_q as WQ
    from engine.season.queries.person_q import vacant_named
    from engine.season.data.requires import SHORTFALL_PREDICATE
    parts = arm.split(':')
    K = float(parts[1]); noodds = 'noodds' in parts; needfree = 'needfree' in parts
    if 'nogriev' in parts:      # grievance occasions are already valued on the stance ladder (regard_sign -1): do not value them twice
        for g in ('disputes_held', 'plot_targets', 'wounded_with'):
            ANSWERS.pop(g, None)
    for name in list(ANSWERS) + list(NEED_GATED):
        orig = getattr(WQ, name)
        def wrap(*a, _orig=orig, _name=name, **k):
            out = _orig(*a, **k)
            p = a[1]
            ids = frozenset(x[0] if isinstance(x, tuple) else x for x in out)
            STAKES[p.id][_name] = ids
            return out
        setattr(WQ, name, wrap)
    orig_terms, orig_total = CH.score_terms, CH.score_total

    def short(p):
        for c in p.ledger:
            if str(c.predicate).partition(':')[0] == SHORTFALL_PREDICATE and isinstance(c.value, (int, float)) and not isinstance(c.value, bool) and c.value > 0:
                return True
        return False

    def stake(p, c, fx, odds):
        if not c.subject:
            return 0.0
        hit = None
        occ = STAKES.get(p.id, {})
        for name, verbs in ANSWERS.items():
            if c.verb in verbs and c.subject in occ.get(name, ()):
                hit = name; break
        if hit is None:
            for name, verbs in NEED_GATED.items():
                if c.verb in verbs and c.subject in occ.get(name, ()) and (needfree or short(p)):
                    hit = name; break
        if hit is None and c.verb == 'succeed' and vacant_named(p.ledger, c.subject):
            hit = 'succeed:vacant_named'
        if hit is None:
            return 0.0
        COUNT[hit] += 1
        s = (1.0 + fx.get('stance_gain')) * K
        if not noodds:
            s *= CH.odds_weight(p, c, fx, odds) * CH.admission_weight(p, c, fx)
        return s

    def score_terms(p, c, fx, memo, odds=None, q=None):
        return orig_terms(p, c, fx, memo, odds, q) + (stake(p, c, fx, odds),)

    def score_total(terms):
        s = orig_total(terms[:6])
        return s + terms[6] if terms[6] else s

    CH.score_terms = score_terms
    CH.score_total = score_total
    CH.TERM_NAMES = CH.TERM_NAMES + ('stake',)

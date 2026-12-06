"""SCRATCH PROTOTYPE of the licensed `need` score term (o7 D1/M1's proposal), installed by monkeypatching
`decision/choose.py::score_terms` in-process. NEVER a repo edit. Person-side only: reads the actor's own ledger
(shortfall claims, `data/requires.py::SHORTFALL_PREDICATE`), never the World.

need(p, c) = W * g(c), added onto the last element of the score tuple (so `score_total` sums it), where g is:
  transfer / exchange : 1 if `to` is a rung the actor believes short and `from` != `to`
  requisition         : 1 if the actor believes some rung short and the requisitioned subject is not one of them
  petition            : 0.5 if the actor is a cohort that believes its own place short (asks someone for relief)
  migrate / move      : 1 if the actor is a cohort that believes some rung short and `to` is not believed short
  seize / raze / march: 0 (left at the shipped scores: a raid term is not prototyped)
COUNTS: `STATS` tallies candidates touched, so a run can show the term was reached.
"""
from collections import Counter
from engine.season.decision import choose as C
from engine.season.data.requires import SHORTFALL_PREDICATE

STATS = Counter()
_KEY = ('x4', 'need')


def _short(p, memo):
    got = memo.get(_KEY)
    if got is None:
        got = {}
        for c in p.ledger:
            if str(c.predicate).partition(':')[0] == SHORTFALL_PREDICATE:
                try:
                    v = float(c.value)
                except (TypeError, ValueError):
                    v = 1.0
                got[c.subject] = got.get(c.subject, 0.0) + max(v, 0.0)
        memo[_KEY] = got
    return got


def install(weight: float):
    orig = C.score_terms

    def wrapped(p, c, fx, memo, odds=None, q=None):
        t = orig(p, c, fx, memo, odds, q)
        short = _short(p, memo)
        if not short:
            return t
        ops = c.operands or {}
        v = c.verb
        g = 0.0
        if v in ('transfer', 'exchange'):
            to, frm = ops.get('to'), ops.get('from')
            if to in short and frm != to:
                g = 1.0
        elif v == 'requisition':
            if (c.subject or ops.get('subject')) not in short:
                g = 1.0
        elif v == 'petition':
            if getattr(p, 'is_cohort', False):
                g = 0.5
        elif v in ('migrate', 'move'):
            to = ops.get('to') or c.subject
            if getattr(p, 'is_cohort', False) and to not in short:
                g = 1.0
        if g:
            STATS[v] += 1
            t = t[:5] + (t[5] + weight * g,)
        return t

    C.score_terms = wrapped

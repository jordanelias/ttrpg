"""A5: what scores the 8.0 tops (term tuples of top candidates with score >= 4), one season, scratch."""
import sys
from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.boot.chooser import chooser
from engine.season.decision import choose as CH
w = build_realm(0, None)
hi = Counter(); ex = {}; pv = Counter()
def watch(p, q, ranked, terms, sampled):
    for c, t in zip(ranked, terms):
        s = CH.score_total(t)
        if s >= 4:
            key = (c.verb, tuple(round(x, 2) for x in t))
            hi[key] += 1
            ex.setdefault(key, (p.id, q.source, c.subject))
        else:
            break
    if sampled: pv[(sampled[0].verb, CH.score_total(terms[ranked.index(sampled[0])]) >= 4)] += 1
d = SeasonDriver(w); ch = chooser(w, verbs=resolvable_verbs(), watch=watch)
d.season(ch, question=None, contest_max_depth=w.fixtures.get('contest_max_depth'))
print('TERMS (pursuit, stance, fit, aim, risk, duty) of candidates scoring >=4, count, example (person, source, subject)')
for k, v in hi.most_common(15): print(v, k, ex[k])
print('SAMPLED TOP verb, top>=4:', pv.most_common(20))

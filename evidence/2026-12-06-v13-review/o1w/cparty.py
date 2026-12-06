"""O1: is the COUNTERPARTY of a fanned candidate chosen by the draw or by formation (alphabetical) order? 1 season, scratch."""
import sys, json
from collections import Counter, defaultdict
sys.path.insert(0, '/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.boot.chooser import chooser
from engine.season.decision import choose as CH
from engine.season.data.verbs import VERB_TABLE
seed = int(sys.argv[1])
w = build_realm(seed, None)
pos = defaultdict(Counter); sorted_first = Counter(); groups = Counter()
def watch(p, q, ranked, terms, sampled):
    if not sampled: return
    sc = {id(c): CH.score_total(t) for c, t in zip(ranked, terms)}
    for c in sampled[:3]:                      # the head of the sampled order: what the first scene carries
        row = VERB_TABLE.get(c.verb)
        cp = row.counterparty if row else None
        if not cp or cp == 'subject': continue
        g = [x for x in ranked if x.verb == c.verb and x.subject == c.subject and abs(sc[id(x)] - sc[id(c)]) <= 1e-12
             and {k: v for k, v in (x.operands or {}).items() if k != cp} == {k: v for k, v in (c.operands or {}).items() if k != cp}]
        if len(g) < 2: continue
        groups[c.verb] += 1
        i = next(j for j, x in enumerate(g) if x is c)
        pos[c.verb][min(i, 3)] += 1
        tos = [str((x.operands or {}).get(cp)) for x in g]
        sorted_first[c.verb] += (str((c.operands or {}).get(cp)) == min(tos))
d = SeasonDriver(w); ch = chooser(w, verbs=resolvable_verbs(), watch=watch)
d.season(ch, question=None, contest_max_depth=w.fixtures.get('contest_max_depth'))
res = {v: {'groups': groups[v], 'chosen_index_in_tied_group': dict(pos[v]), 'chosen_is_alphabetical_min': sorted_first[v]} for v in groups}
print(json.dumps(res, indent=0))

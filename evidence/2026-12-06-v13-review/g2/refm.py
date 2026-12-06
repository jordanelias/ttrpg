"""FIRES: why a firsthand refusal claim stops being the operative memory - renewed by a newer refusal of the same (kind, subject), or superseded by other news of the subject."""
import sys
from collections import Counter
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.boot.chooser import chooser
from engine.season.queries.person_q import refusal_memory_claim
from engine.season.data.verbs import VERB_TABLE
seed, n = int(sys.argv[1]), int(sys.argv[2])
RK = set()
for r in VERB_TABLE.values():
    e = r.emits_on_refusal
    RK.update(e if not isinstance(e, dict) else [k for v in e.values() for k in (v if isinstance(v,(tuple,list)) else (v,))])
w = build_realm(seed, None); d = SeasonDriver(w); ch = chooser(w, verbs=resolvable_verbs())
for s in range(n): d.season(ch, question=None, contest_max_depth=w.fixtures.get('contest_max_depth'))
tick, decay = w.tick, w.fixtures.claim_decay()
out = Counter(); keys_live = 0; keys = 0
for pid, p in w.persons.items():
    groups = {}
    for c in p.ledger:
        if c.predicate in RK and c.doer == pid and c.firsthand:
            groups.setdefault((c.predicate, c.subject), []).append(c)
    for (pred, subj), cs in groups.items():
        keys += 1
        live = refusal_memory_claim(p, (pred,), subj, tick, decay)
        keys_live += live is not None
        for c in cs:
            age = min(tick - c.when, 9)
            if live is c: out[(age, 'operative')] += 1
            elif any((x.when, x.lap) > (c.when, c.lap) for x in cs): out[(age, 'renewed by a later refusal')] += 1
            else: out[(age, 'superseded by other news')] += 1
print(f"seed {seed} seasons {n} tick {tick}: (kind, subject) refusal memories {keys}, still operative {keys_live} ({keys_live/max(1,keys):.2f})")
for k in sorted(out): print(' ', k, out[k])

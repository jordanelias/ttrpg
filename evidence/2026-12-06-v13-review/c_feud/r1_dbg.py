import sys; sys.path.insert(0, '/tmp/claude-0/s/820534643000/scratchpad/c_feud')
from lib import *
from engine.season.data import verbs as V
w, d = world()
for pid in (B, C): w.persons[pid].pursuits = {'justice': 3.0}
out = run(w, d, Act(id="wr3", actor=A, verb="fight", payload={"subject": B}))
for e in out: print('EV', e.kind, 'subj', getattr(e,'subject',None), 'actor', getattr(e,'actor',None), 'ending', getattr(e,'ending',None))
p = w.persons[B]
axw = PQ.projected_axes(p, 0.0)
print('B projected axes', {k[:6]: round(v,3) for k,v in axw.items()})
print('B pursuits', p.pursuits)
seen = PQ._seen_index(p.ledger)
for c in p.ledger:
    if c.predicate in V.DEED_KINDS or c.predicate == 'seen':
        dd = PQ.deed_doer(c, seen) if c.predicate in PQ.PAIRED_KINDS else None
        print('CLAIM', c.subject, c.predicate, (c.value if c.predicate=='seen' else ''), c.source, 'doer', dd, 'steps', round(PQ.deed_steps(p, axw, c),3) if PQ.is_deed(c) else '-', 'attributed_to_A', c in list(PQ.attributed_deeds(p.ledger, A)))
print('attributed deeds of A in B ledger', [(c.subject,c.predicate) for c in PQ.attributed_deeds(p.ledger, A)])

import sys, dataclasses
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.harness import probes as P
from engine.season.state.carriers import Claim
from engine.season.queries.person_q import regard_parts, grievance_against, is_deed, attributed_deeds, PAIRED_KINDS
from engine.season.data.verbs import VERB_TABLE, EMITTED_KINDS
w = P.tiny_world()
ids = list(w.persons); print('persons', ids)
p = w.persons[ids[0]]; x = ids[1]
fx = w.fixtures
p.pursuits = {'justice': 1.0}
# find an unpaired deed kind that justice judges nonzero
from engine.season.queries.person_q import projected_axes, deed_valence
axis_w = projected_axes(p)
kind = None
for k in sorted(EMITTED_KINDS):
    if k in PAIRED_KINDS: continue
    c = Claim('t', p.id, x, k, True, 0, 'firsthand', 100, 'own')
    if is_deed(c) and deed_valence(axis_w, c) != 0:
        kind = k; break
print('kind', kind, 'valence', deed_valence(axis_w, Claim('t', p.id, x, kind, True, 0, 'firsthand', 100, 'own')))
base = list(p.ledger)
def told(i, conf=100, chain=()):
    return Claim(f'c{i}', p.id, x, kind, True, 0, 'told_by', conf, 'own', chain=chain)
for label, add in [('none', []), ('1 told anon', [told(1)]), ('3 told anon copies', [told(1), told(2), told(3)]),
                   ('1 told conf 5', [told(1, 5)]), ('1 told by teller', [told(1, chain=(ids[2] if len(ids)>2 else x,))]),
                   ('1 firsthand', [Claim('f1', p.id, x, kind, True, 0, 'firsthand', 100, 'own')]),
                   ('3 firsthand copies', [Claim(f'f{i}', p.id, x, kind, True, i, 'firsthand', 100, 'own') for i in range(3)])]:
    p.ledger = base + add
    r = regard_parts(p, x, fx); g = grievance_against(p, x, fx)
    print(f'{label:22s} regard parts stored={r.stored:.3f} judged={r.judged:.4f} told={r.told:.4f} | grievance deeds={g.deeds:.4f}')
p.ledger = base

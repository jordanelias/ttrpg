import sys; sys.path.insert(0,'proposals/2026-12-27-content-master/runs')
from probe import *
from engine.season.queries import person_q as pq
w=BASE
holds={}
for t in w.tenures:
    if t.kind=='hold' and t.live and t.object in w.offices: holds.setdefault(t.object,[]).append(t.subject)
king=holds['off_king'][0]
empty=[o for o in w.offices if o not in holds]
print('king',king,'empty',empty)
target='off_knight_of_the_peace'
def run(to, subj=target, verb='confer', knows=()):
    sc=Scene()
    for p in knows: sc.meet(p, king)
    r=sc.do(king,verb,subject=subj,via='off_king',to=to) if verb=='confer' else sc.do(king,verb,subject=subj,via='off_king')
    sc.d.witness(mint_token(sc.w, WriteClass.INTERIOR), sc.last) if r.get('ok') else None
    return sc,r
names={p:getattr(x,'name',p) for p,x in w.persons.items()}
watch=['p_npc_050','p_npc_052','p_npc_021','p_npc_070','p_npc_002','p_npc_003','p_npc_031','p_npc_032']
for to in ('p_npc_070','p_npc_003'):
    sc,r=run(to,knows=watch)
    show('confer '+to,r)
    fx=sc.w.fixtures
    for p in watch:
        P=sc.w.persons[p]
        new=[c for c in P.ledger if c.when==sc.w.tick and c.subject in (target,to,king)][-4:] if hasattr(P.ledger[0] if P.ledger else None,'when') else []
        cl=[(c.predicate,c.subject,c.value,getattr(c,'doer',None)) for c in P.ledger if c.subject in (target,) or c.doer==king][-3:]
        print('  ',p,'regard king %.3f'%pq.regard(P,king,fx),'regard to %.3f'%pq.regard(P,to,fx),cl)

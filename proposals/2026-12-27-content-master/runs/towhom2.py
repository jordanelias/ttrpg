import sys; sys.path.insert(0,'proposals/2026-12-27-content-master/runs')
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from probe import *
from engine.season.queries import person_q as pq
from engine.season.data import verbs as V
print('kinds the switch covers:',sorted(pq.PERSON_SUBJECT_KINDS))
ax={p:pq.projected_axes(BASE.persons[p]) for p in BASE.persons if p.startswith('p_npc')}
print('of these, kinds anyone leans on:',[k for k in sorted(pq.PERSON_SUBJECT_KINDS) if any(abs(pq._lean(a,k))>1e-9 for a in ax.values())])
watch=['p_npc_021','p_npc_050','p_npc_052','p_npc_070','p_npc_032']
def go(arm,to,verb,**kw):
    sc=Scene(); w=sc.w; w.fixtures=w.fixtures.sweep('deed_counterparty',arm)
    for p in watch+[to]: sc.meet(p,A)
    sc.knows(A,to); b={p:pq.regard(w.persons[p],A,w.fixtures) for p in watch}
    for k in range(15):
        r=sc.do(A,verb,subject=to,_id=f'{verb}{k}',**kw)
        if r['ok']: break
    sc.d.witness(mint_token(w,WriteClass.INTERIOR),sc.last)
    return r['ok'],[e for e,_ in r.get('events',[])][:2],[round(pq.regard(w.persons[p],A,w.fixtures)-b[p],3) for p in watch]
for verb,kw in (('open_case',dict(via='off_king')),('warrant',dict(via='off_king',to='p_npc_070')),('tend',{}),('interview',{}),('surveil',{}),('interrogate',dict(via='off_king'))):
    for arm in ('paired_only','person_subject'):
        print(verb,arm,{BASE.persons[t].name.split()[-1]:go(arm,t,verb,**kw) for t in ('p_npc_003','p_npc_038')})

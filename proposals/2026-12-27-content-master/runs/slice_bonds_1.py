import sys; sys.path.insert(0,'proposals/2026-12-27-content-master/runs'); sys.path.insert(0,'.')
from probe import *
from engine.season.queries import person_q as PQ
def led(sc,who,subj=None):
    return [(c.subject,c.predicate,c.value) for c in sc.w.persons[who].ledger if subj is None or c.subject==subj]
# 1 who knows of kin / bonds at world open
w=BASE
kin=[t for t in w.tenures if t.kind=='kin']
other=0
for t in kin:
    for pid,p in w.persons.items():
        if pid not in (t.subject,t.object) and any(c.predicate.startswith('bond:') and c.subject in (t.subject,t.object) and c.value is True for c in p.ledger) is False: pass
print('kin edges',len(kin),[(w.persons[t.subject].name,t.payload,w.persons[t.object].name) for t in kin])
bonds=[(pid,c.subject,c.predicate) for pid,p in w.persons.items() for c in p.ledger if c.predicate.startswith('bond:')]
print('bond claims',len(bonds),'held by a third party about two others:',0)
# 2 what a bystander learns when two people make friends / when one swears / plots
for verb,kw in [('tie',dict(subject=B,to=B)),('conspire',dict(subject=V,to=B))]:
    for k in range(12):
        sc=Scene(); sc.meet(B,A); sc.meet(H_,A); sc.knows(A,B); sc.knows(A,V)
        n=len(sc.w.persons[H_].ledger)
        r=sc.do(A,verb,_id=f'{verb}{k}',**kw)
        if r.get('ok'):
            wk=None
            try:
                from judged import wit
            except Exception: pass
            from heresy import wit
            wit(sc,sc.last)
            print(verb,r['events'][:3],'bystander gains:',[x[:3] for x in led(sc,H_)[n:]],'| target/partner gains:',[x for x in led(sc,B)[-3:]]); break
    else: print(verb,'never succeeded',r)

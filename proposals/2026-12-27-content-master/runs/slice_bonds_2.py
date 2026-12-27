import sys,io,contextlib; sys.path.insert(0,'proposals/2026-12-27-content-master/runs'); sys.path.insert(0,'.')
with contextlib.redirect_stdout(io.StringIO()): from heresy import *
from engine.season.queries import person_q as PQ
for k in range(12):
    sc=Scene()
    for x in (A,B,H_): stand(sc,x,CHURCH)
    sc.knows(A,B); sc.knows(H_,A); sc.knows(H_,B)
    r=sc.do(A,'tie',B,to=B,_id=f'tie{k}')
    if r['ok']:
        got=wit(sc,sc.last)
        print('tie',r['events'],'witnesses:',{sc.w.persons[p].name:[(c.subject[:12],c.predicate) for c in cl if c.predicate!='seen'] for p,cl in got.items()})
        a=sc.w.persons[A]
        print('tied',PQ.tied(a,B),'stored stance to partner',PQ.stance_toward(a,B))
        # weight a deed done to B, as A judges it: friend vs stranger
        print('_bond friend (condemned deed)',PQ._bond(a,B,-1,0.0,0.5),'stranger',PQ._bond(a,H_,-1,0.0,0.5))
        break

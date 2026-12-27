exec(open('proposals/2026-12-27-content-master/runs/slice_offices_p1.py').read().split("target=")[0])
from engine.season.data import verbs as v
from engine.season.queries import person_q as pq
import engine.season.queries.person_q as m
fx=w.fixtures
from engine.season.state.carriers import Claim
def judged(pid,kind,doer):
    P=copy.deepcopy(w.persons[pid]); before=pq.grievance_against(P,doer,fx,w.tick).deeds; rb=pq.regard(P,doer,fx)
    P.ledger.append(Claim('cx',pid,doer,kind,True,w.tick,'firsthand',100,'own',doer=doer))
    return round(pq.grievance_against(P,doer,fx,w.tick).deeds-before,3), round(pq.regard(P,doer,fx)-rb,3)
for k in ('compliance.withheld','compliance.given','tenure.closed','succession.claimed'):
    res=[judged(p,k,'p_npc_052' if p!='p_npc_052' else 'p_npc_050') for p in w.persons if not w.persons[p].is_cohort]
    pos=sum(r[1]>0 for r in res);neg=sum(r[1]<0 for r in res)
    print(k,'people whose regard of doer rises',pos,'falls',neg,'none',len(res)-pos-neg)
for p in (king,'p_npc_050','p_npc_052','p_npc_021'):
    print(p,'on a defiance (grievance,regard):',judged(p,'compliance.withheld','p_npc_036'))

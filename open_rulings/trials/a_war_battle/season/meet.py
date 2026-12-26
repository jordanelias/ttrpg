import sys; sys.path.insert(0,'@WORK@/main')
import pickle
from engine.season.queries import world_q as q
from engine.season.loop.driver import SeasonDriver
from engine.season.state.carriers import Act
from engine.season.tests.test_war_by_day import _on
from engine.season.tests.test_cp_t09_declare import _war
import inspect
base=open('w_s0_t0.pkl','rb').read()
for decl in ('altonia','crown'):
  for tgt in ('set_s_001',):
    w=pickle.loads(base); d=SeasonDriver(w)
    if decl=='altonia': k=_on(d,1,Act('w1','p_npc_089','declare',payload={'subject':'fac_valorsmark','to':'fac_valorsmark'},via='off_katepano',day=1))
    else: k=_on(d,1,Act('w1','p_npc_020','declare',payload={'subject':'fac_altonia','to':'fac_altonia'},via='off_king',day=1))
    k2=_on(d,2,Act('mz','p_npc_089','march',payload={'subject':tgt},via='off_katepano',day=2),Act('mk','p_npc_020','march',payload={'subject':'set_alt_1'},via='off_king',day=2))
    P=w.persons; out={}
    for n,pid in (('Zoe',"p_npc_089"),('King','p_npc_020')):
        p=P[pid]; out[n]=(q.marching(p) is not None, sorted(q.gives_way(w,p)) if q.marching(p) else None, q.place_of(w,pid), p.under_way.until if p.under_way else None)
    host=[p.id for p in P.values() if q.marching(p) is not None and p.under_way.act.id=='mk']
    print(decl,'declared; Altonia marches on',tgt,k,k2,out,'king host',len(host),flush=True)

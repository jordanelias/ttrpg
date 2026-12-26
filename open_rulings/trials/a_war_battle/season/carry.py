import sys; sys.path.insert(0,'@WORK@/main')
import pickle
from engine.season.queries import world_q as q
from engine.season.loop.driver import SeasonDriver
from engine.season.state.carriers import Act
from engine.season.tests.test_war_by_day import _on
from engine.season.data.cast import *
import yaml
reg=yaml.safe_load(open('@WORK@/main/engine/season/npcs.yaml'))
rows=reg.get('npcs') or reg.get('persons') or reg
def info(i):
    for r in (rows if isinstance(rows,list) else rows.values()):
        if isinstance(r,dict) and (r.get('id')==i or r.get('pid')==i): return r.get('name'),r.get('role') or r.get('office') or r.get('title')
    return None
for s in (0,1,2):
    w=pickle.load(open(f'w_s{s}_t0.pkl','rb')); d=SeasonDriver(w)
    k=_on(d,1,Act('mk','p_npc_036','march',payload={'subject':'set_s_034'},via='off_royal_marshal',day=1))
    host=[p for p in w.persons.values() if q.marching(p) is not None]
    print(s,k,[(p.name if hasattr(p,'name') else p.id, 'sworn to him' if any(t.kind=='oblige' and t.live and t.object=='off_royal_marshal' for t in p.tenures) else '', [t.object for t in p.tenures if t.kind=='hold' and t.live and t.object in w.offices]) for p in host])

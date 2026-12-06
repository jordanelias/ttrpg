import sys
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q
from engine.season.tests.test_march import _fold_one, _march_act, _weigh
from engine.season.tests import test_cr_24_winner_casualties as T
w=build_realm(2)
_weigh(w,T.MARCHERS,6); defs=world_q.mustered(w,"set_s_036","fac_church_of_solmund"); _weigh(w,defs,2)
w.fixtures=w.fixtures.sweep("field_units","person")
wt0={p:w.persons[p].weight for p in list(T.MARCHERS)+list(defs)}
b0={p:w.persons[p].body for p in wt0}
ev=_fold_one(w,_march_act(T.ACTOR,"set_s_036",T.SEAT),contest_max_depth=2)
print([e.kind for e in ev])
print("weight unchanged for all fighters:", all(w.persons[p].weight==wt0[p] for p in wt0 if p in w.persons), "| persons removed:",[p for p in wt0 if p not in w.persons])
print("bodies after (mean lost):", sum(b0[p]-w.persons[p].body for p in wt0 if p in w.persons)/len(wt0))
print("sum weight before",sum(wt0.values()),"after",sum(w.persons[p].weight for p in wt0 if p in w.persons))

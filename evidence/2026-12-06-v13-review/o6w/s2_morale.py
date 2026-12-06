# S2: does a lost field's morale/grudge row move the NEXT field's morale-start, and what reads the grudge?
import sys, importlib
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q
from engine.season.queries.person_q import stance_toward
from engine.season.tests.test_march import _fold_one, _march_act, _weigh
from engine.season.tests import test_cr_24_winner_casualties as T
import engine.season.seam.wrappers.mass_battle as W
mb=importlib.import_module("modules.mass_battle.massbattle")
TGT="set_s_036"; DEF="fac_church_of_solmund"
def report(w, tag):
    att=list(T.MARCHERS); de=world_q.mustered(w,TGT,DEF)
    st=(W._side_stance(w,att), W._side_stance(w,de)); lo=(W._side_stance(w,att,W._creed_referent), W._side_stance(w,de,W._creed_referent))
    gain=w.fixtures.get("field_morale_loyalty_gain")
    ms=[mb._morale_start(s,l,gain) for s,l in zip(st,lo)]
    fa=world_q.faction_holding(w,T.ACTOR)
    ops=[round(world_q.opinion_of(w,w.persons[p],DEF),3) for p in att if p in w.persons]
    stc=[round(stance_toward(w.persons[p],DEF),2) for p in att if p in w.persons]
    bodies=[w.persons[p].body for p in att if p in w.persons]; wts=[w.persons[p].weight for p in att if p in w.persons]
    print(tag,"stances",[round(x,2) for x in st],"loyalties",lo,"gain",gain,"morale_start",ms,"| attacker faction",fa,
          "| marchers' stance_toward(DEF)",stc,"opinion_of(DEF)",ops,"| bodies",bodies,"weights",wts); sys.stdout.flush()
for prov in (False,):
    w=build_realm(0)
    w.fixtures=w.fixtures.sweep("field_provisioning",prov)
    _weigh(w,T.MARCHERS,2); _weigh(w, world_q.mustered(w,TGT,DEF), 6)
    report(w,"BEFORE")
    ev=_fold_one(w,_march_act(T.ACTOR,TGT,T.SEAT,"mA"),contest_max_depth=2)
    print("fold1",[e.kind for e in ev if e.kind.startswith(("field","army","march","person"))])
    report(w,"AFTER LOSS 1")
    ev=_fold_one(w,_march_act(T.ACTOR,TGT,T.SEAT,"mB"),contest_max_depth=2)
    print("fold2",[e.kind for e in ev if e.kind.startswith(("field","army","march","person"))])
    report(w,"AFTER LOSS 2")

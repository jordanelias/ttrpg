import sys; sys.path.insert(0,os.environ['TREE'])
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q as Q
from modules.mass_battle.troop_types.recruitment import TROOPS_PER_WEIGHT
for sd in range(6):
    w=build_realm(sd); t=0
    for _r,read in Q._armies(w):
        t+=sum(n for *_x,n in read['trained'])+sum(n for u in read['units'] for _c,n in u['assigned'])
    u=Q.under_arms(w); l=dict(Q.labour_ratios(w))
    print(sd,'soldiers',t,'=',round(t/TROOPS_PER_WEIGHT,2),'heads; taken off the fields',sum(u.values()),'heads of',sum(p.weight for p in w.persons.values() if p.is_cohort),'; working places short of hands',sum(v<1 for v in l.values()))

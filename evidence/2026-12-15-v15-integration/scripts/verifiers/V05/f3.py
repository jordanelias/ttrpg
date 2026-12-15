import sys, collections
sys.path.insert(0,'/home/user/ttrpg')
import yaml
from engine.dice_engine import draw
from engine.season.data import files
from engine.season.queries.inputs import MassBattleInput
from engine.season.data.rosters import WON
from engine.season.seam.ladder import field_degree
from modules.mass_battle import orchestration as orch
from modules.mass_battle.massbattle import resolve_field
from modules.mass_battle.troop_types.recruitment import under_arms_cap
GEO=yaml.safe_load(open(files.GEOGRAPHY_YAML,encoding='utf-8'))
def field(wa,wb,seed,units='person',territory=None,fort=0.0,tag='v05',max_bouts=6):
    ma=tuple(f'a{i}' for i in range(len(wa))); mb=tuple(f'b{i}' for i in range(len(wb)))
    inp=MassBattleInput(weights=(tuple(wa),tuple(wb)),territory=territory,fort_level=fort,stances=(0.0,0.0),walls_dr=None,origin=None,
        loyalties=(0.0,0.0),loyalty_gain=0,geography=GEO,condition_scale=100,members=(ma,mb),units=units,max_bouts=max_bouts)
    return resolve_field(inp, draw.seeded(draw.H2(tag,seed)))
def run(wa,wb,n,**kw):
    c=collections.Counter()
    for s in range(n):
        o=field(wa,wb,s,**kw)
        if isinstance(o,dict): c['refused']+=1; continue
        c[field_degree(o)]+=1
    return dict(c)
if __name__=='__main__':
    print('troops of weight 12, 2:', under_arms_cap(12), under_arms_cap(2))
    import time; t=time.time()
    print('1x12 vs 6x2 person arm n=20', run((12,),(2,)*6,20), time.time()-t)

import sys, time, argparse
sys.path.insert(0, '/home/user/ttrpg')
from engine.dice_engine import draw
from engine.season.queries.inputs import MassBattleInput
from modules.mass_battle import massbattle
from modules.mass_battle.troop_types import table
from modules.mass_battle.orderofbattle import OrderOfBattle, UnitRow, doctrine_orders
from modules.mass_battle.troop_types.registry import ROLE_OF

def oob(mix, orders=None, strategy='line', formation='line', roles=True):
    units=[]
    for t,n in mix:
        k=0
        while n>0:
            m=min(n,2000)
            units.append(UnitRow(name=f'{t}-{k}', troop_type=t, troops=m, role=ROLE_OF.get(t) if roles else None)); n-=m; k+=1
    return OrderOfBattle(units=tuple(units), strategy=strategy, formation=formation)

def field(a,b,seed,bouts=6):
    inp=MassBattleInput(weights=((1,),(1,)), territory=None, fort_level=0.0, stances=(0.0,0.0),
        walls_dr=None, origin=None, geography={}, condition_scale=1000, orders_of_battle=(a,b), max_bouts=bouts)
    return massbattle.resolve_field(inp, draw.seeded(draw.H2('probe',seed)))

def tally(a,b,n):
    w=l=d=0; sa=sb=0; t=time.perf_counter()
    for s in range(n):
        o=field(a,b,s)
        ar,br=o.attacker.routed or o.attacker.conceded, o.defender.routed or o.defender.conceded
        if br and not ar: w+=1
        elif ar and not br: l+=1
        else: d+=1
        sa+=o.attacker.share; sb+=o.defender.share
    return f'A wins {w:3d}  B wins {l:3d}  neither {d:3d}  | A left {sa/n:5.0f}  B left {sb/n:5.0f} /1000 | {(time.perf_counter()-t)/n:.3f}s'

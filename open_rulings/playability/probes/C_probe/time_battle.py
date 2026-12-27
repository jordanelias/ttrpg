import sys, time, statistics, os
sys.path.insert(0, '/home/user/ttrpg')
from engine.dice_engine import draw
from engine.season.queries.inputs import MassBattleInput
from modules.mass_battle import massbattle
from modules.mass_battle.orderofbattle import OrderOfBattle, UnitRow

def oob(per_type):
    units=[]
    for t,n in per_type:
        k=0
        while n>0:
            m=min(n,2000); units.append(UnitRow(name=f'{t}-{k}', troop_type=t, troops=m)); n-=m; k+=1
    return OrderOfBattle(units=tuple(units), strategy='line', formation='line')

def run(total, seed, bouts=6, cell=None):
    mix=[('heavy_infantry',int(total*.45)),('archers',int(total*.25)),('cavalry',int(total*.2)),('levy',int(total*.1))]
    inp=MassBattleInput(weights=((1,),(1,)), territory=None, fort_level=0.0, stances=(0.0,0.0),
        walls_dr=None, origin=None, geography={}, condition_scale=1000, orders_of_battle=(oob(mix),oob(mix)), max_bouts=bouts)
    t=time.perf_counter()
    out=massbattle.resolve_field(inp, draw.seeded(draw.H2('probe',seed)))
    return time.perf_counter()-t, out

for total in (1000,3000,10000):
    ts=[]; res=[]
    for s in range(3):
        dt,out=run(total,s); ts.append(dt); res.append(out)
    o=res[0]
    print(total,'per side: secs',[round(x,2) for x in ts],'sample', str(o)[:600])

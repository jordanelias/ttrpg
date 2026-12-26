import sys,os
ROOT=os.environ['ROOT']; sys.path.insert(0,ROOT)
from engine.season.queries.inputs import MassBattleInput
from modules.mass_battle import massbattle as mb
from modules.mass_battle.orderofbattle import OrderOfBattle,UnitRow
from modules.mass_battle.resolution import tracing
from engine.dice_engine import draw
def inp(a,b): return MassBattleInput(weights=((10,),(10,)),territory=None,fort_level=0.0,stances=(0.0,0.0),walls_dr=None,origin=None,geography={},condition_scale=1000,orders_of_battle=(a,b),max_bouts=6)
L=lambda *u: OrderOfBattle(tuple(u),strategy='line',formation='line')
U=lambda n,t,**k:UnitRow(n,'heavy_infantry',t,**k)
from collections import Counter
def run(a,b,n=10,trace=False):
    c=Counter();tk=[];why=Counter()
    for s in range(n):
        with tracing(spatial=False) as rec: o=mb.resolve_field(inp(a,b),draw.seeded(draw.H2('sp',s)))
        A,B=o.attacker,o.defender
        c['A' if B.routed and not A.routed else 'B' if A.routed and not B.routed else 'none' if not A.routed else 'both']+=1; tk.append(o.ticks)
        for d in o.report.draws:
            if d[4]=='stand': why[(d[2],d[5])]+=1
    return dict(c),'ticks',sorted(tk)[n//2],dict(why)
for d in (2,4):
    print('depth',d,'one of 2000 v one of 2000',run(L(U('a',2000,depth=d)),L(U('b',2000,depth=d))),flush=True)
    print('depth',d,'two of 1000 v one of 2000',run(L(U('a1',1000,depth=d),U('a2',1000,depth=d)),L(U('b',2000,depth=d))),flush=True)

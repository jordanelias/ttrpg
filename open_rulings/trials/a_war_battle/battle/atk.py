import sys,os
ROOT=os.environ['ROOT']; sys.path.insert(0,ROOT)
from engine.season.queries.inputs import MassBattleInput
from modules.mass_battle import massbattle as mb
from modules.mass_battle.orderofbattle import OrderOfBattle,UnitRow
from engine.dice_engine import draw
def inp(a,b,fort=0.0): return MassBattleInput(weights=((10,),(10,)),territory=None,fort_level=fort,stances=(0.0,0.0),walls_dr=None,origin=None,geography={},condition_scale=1000,orders_of_battle=(a,b),max_bouts=6)
T=sys.argv[1]; n=int(sys.argv[2])
def side(total,unit=1000): 
    k=max(1,round(total/unit)); return OrderOfBattle(tuple(UnitRow(f'u{i}',T,total/k) for i in range(k)),strategy='line',formation='line')
for a,b in [tuple(map(int,x.split("v"))) for x in (sys.argv[3].split(",") if len(sys.argv)>3 else "3000v3000,4500v3000,6000v3000,3000v6000".split(","))]:
    w=l=x=d=0; tk=[]
    for s in range(n):
        o=mb.resolve_field(inp(side(a,1500 if a==4500 else 1000),side(b)),draw.seeded(draw.H2('atk',s))); A,B=o.attacker,o.defender
        ra,rb=A.routed or A.conceded,B.routed or B.conceded
        w+=rb and not ra; l+=ra and not rb; x+=ra and rb; d+=not ra and not rb; tk.append(o.ticks)
    print(f"{os.environ.get('TAG')} {T}: attacker {a} v defender {b}: won {w} lost {l} both {x} undecided {d} of {n}, median {sorted(tk)[n//2]} steps",flush=True)

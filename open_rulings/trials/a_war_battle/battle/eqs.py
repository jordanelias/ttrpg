import sys,os
ROOT=os.environ['ROOT']; sys.path.insert(0,ROOT)
from engine.season.queries.inputs import MassBattleInput
from modules.mass_battle import massbattle as mb
from modules.mass_battle.orderofbattle import OrderOfBattle,UnitRow
from engine.dice_engine import draw
def inp(a,b): return MassBattleInput(weights=((10,),(10,)),territory=None,fort_level=0.0,stances=(0.0,0.0),walls_dr=None,origin=None,geography={},condition_scale=1000,orders_of_battle=(a,b),max_bouts=6)
T,k,m,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
S=lambda: OrderOfBattle(tuple(UnitRow(f'u{i}',T,m) for i in range(k)),strategy='line',formation='line')
w=l=x=d=0; tk=[]; ls=[]
for s in range(n):
    o=mb.resolve_field(inp(S(),S()),draw.seeded(draw.H2('eqs',s))); A,B=o.attacker,o.defender
    ra,rb=A.routed or A.conceded,B.routed or B.conceded
    w+=rb and not ra; l+=ra and not rb; x+=ra and rb; d+=not ra and not rb; tk.append(o.ticks); ls.append((2000-A.share-B.share)/20)
print(f"{os.environ['TAG']:6s} {k} x {m} {T}, equal: {w}/{l}/both {x}/undecided {d} of {n}; steps median {sorted(tk)[n//2]} ({min(tk)}-{max(tk)}); mean loss {sum(ls)/n:.1f}%",flush=True)

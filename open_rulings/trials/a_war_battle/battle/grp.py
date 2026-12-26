import sys,os
ROOT=os.environ['ROOT']; sys.path.insert(0,ROOT); sys.path.append(ROOT+'/systems/mass_battle/sim')
from engine.season.queries.inputs import MassBattleInput
from modules.mass_battle import massbattle as mb
from modules.mass_battle.orderofbattle import OrderOfBattle,UnitRow
from engine.dice_engine import draw
def inp(a,b): return MassBattleInput(weights=((10,),(10,)),territory=None,fort_level=0.0,stances=(0.0,0.0),walls_dr=None,origin=None,geography={},condition_scale=1000,orders_of_battle=(a,b),max_bouts=6)
# side spec: comma list type*k*men ; optional @strategy
def side(sp):
    sp,_,st=sp.partition('@'); rows=[]
    for part in sp.split(','):
        t,k,m,*ro=part.split('*')
        rows+= [UnitRow(f'{t[:3]}{i}{len(rows)}',t,float(m),role=(ro[0] or None) if ro else None, post=ro[1] if len(ro)>1 else None) for i in range(int(k))]
    return OrderOfBattle(tuple(rows),strategy=st or 'line',formation='line')
A,B,n=sys.argv[1],sys.argv[2],int(sys.argv[3]); s0=int(sys.argv[4]) if len(sys.argv)>4 else 0
def go(a,b):
    r=[0,0,0,0]; tk=[]; la=[]; lb=[]
    for s in range(s0,s0+n):
        o=mb.resolve_field(inp(side(a),side(b)),draw.seeded(draw.H2('grp',s))); x,y=o.attacker,o.defender
        ra,rb=x.routed or x.conceded,y.routed or y.conceded
        r[0 if rb and not ra else 1 if ra and not rb else 2 if ra else 3]+=1; tk.append(o.ticks); la.append(100-x.share/10); lb.append(100-y.share/10)
    return r,sorted(tk)[n//2],sum(la)/n,sum(lb)/n
r,t,l1,l2=go(A,B); q,u,m2,m1=go(B,A)
import json; print("G",json.dumps([os.environ["TAG"],A,B,r,q,t,u,l1,l2,m1,m2,n]),flush=True)

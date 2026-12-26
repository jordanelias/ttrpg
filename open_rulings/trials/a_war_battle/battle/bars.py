import sys,os
ROOT=os.environ['ROOT']; sys.path.insert(0,ROOT); sys.path.append(ROOT+'/systems/mass_battle/sim')
from engine.season.queries.inputs import MassBattleInput
from modules.mass_battle import massbattle as mb
from modules.mass_battle.orderofbattle import OrderOfBattle,UnitRow
from engine.dice_engine import draw
import cannae_probe as C
def inp(a,b): return MassBattleInput(weights=((10,),(10,)),territory=None,fort_level=0.0,stances=(0.0,0.0),walls_dr=None,origin=None,geography={},condition_scale=1000,orders_of_battle=(a,b),max_bouts=6)
L=lambda *u: OrderOfBattle(tuple(u),strategy='line',formation='line')
H=lambda n,t=1000,**k:[UnitRow(f'h{i}','heavy_infantry',t,**k) for i in range(n)]
S={'equal':(L(*H(3)),L(*H(3))),
 'two':(L(*H(6)),L(*H(3))),
 'levy':(L(*[UnitRow(f'l{i}','levy',1000) for i in range(3)]),L(*H(3))),
 'horse':(L(*H(3),UnitRow('c1','cavalry',300),UnitRow('c2','cavalry',300)),L(*H(3))),
 'cannae':None, 'deep4':(L(*H(3,1000,depth=4)),L(*H(3,1000,depth=2))),
 'lossless':None,
 'c43':(L(*H(4)),L(*H(3))), 'c53':(L(*H(5)),L(*H(3))),
 'res':(L(*H(3),UnitRow('r','heavy_infantry',1000,post='reserve')),L(*H(4))),
 'res3':(L(*H(2),UnitRow('r','heavy_infantry',1000,post='reserve')),L(*H(3)))}
name,n=sys.argv[1],int(sys.argv[2]); r=[]
for s in range(n):
    i=C.record('plan',4,False) if name=='cannae' else inp(*S[name])
    o=mb.resolve_field(i,draw.seeded(draw.H2('bar'+name,s)))
    A,B=o.attacker,o.defender
    r.append((A.routed or A.conceded,B.routed or B.conceded,o.ticks,1-A.share/1000,1-B.share/1000))
aw=sum(b and not a for a,b,*_ in r); bw=sum(a and not b for a,b,*_ in r); both=sum(a and b for a,b,*_ in r); none=n-aw-bw-both
t=sorted(x[2] for x in r)
wl=[(x[4] if x[1] else x[3], x[3] if x[1] else x[4]) for x in r if x[0]!=x[1]]
print(f"{name:7s} n={n} A wins {aw} B wins {bw} both break {both} neither {none} | ticks median {t[n//2]} (min {t[0]} max {t[-1]}) | loser lost {100*sum(w[0] for w in wl)/max(1,len(wl)):.1f}% winner lost {100*sum(w[1] for w in wl)/max(1,len(wl)):.1f}%",flush=True)

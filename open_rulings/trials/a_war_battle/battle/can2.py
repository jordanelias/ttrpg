import sys,os
ROOT=os.environ['ROOT']; sys.path.insert(0,ROOT); sys.path.append(ROOT+'/systems/mass_battle/sim')
import cannae_probe as C, dataclasses
from modules.mass_battle import massbattle as mb
from engine.dice_engine import draw
r={'as recorded':[0,0,0],'swapped':[0,0,0]}; L={'as recorded':[0,0],'swapped':[0,0]}
n,s0=int(sys.argv[1]),int(sys.argv[2]); tk=[]
for sw in r:
    for s in range(s0,s0+n):
        i=C.record('plan',4,False)
        if sw=='swapped': i=dataclasses.replace(i,orders_of_battle=i.orders_of_battle[::-1]) if dataclasses.is_dataclass(i) else i._replace(orders_of_battle=i.orders_of_battle[::-1])
        o=mb.resolve_field(i,draw.seeded(draw.H2('barcannae',s))); x,y=o.attacker,o.defender
        if sw=='swapped': x,y=y,x
        a,b=x.routed or x.conceded,y.routed or y.conceded
        r[sw][0 if b and not a else 1 if a and not b else 2]+=1; L[sw][0]+=(1000-x.share)/10/n; L[sw][1]+=(1000-y.share)/10/n; tk.append(o.ticks)
print('CAN',os.environ['TAG'],{k:(f'Rome {v[0]} Carthage {v[1]} other {v[2]}',f'lost {L[k][0]:.1f}/{L[k][1]:.1f}') for k,v in r.items()},'steps',sorted(tk),flush=True)

# Module-level fields: who wins, men left. weights in persons' weight (1 = 1000 men).
import sys; sys.path.insert(0,'@WORK@/main')
from engine.season.queries.inputs import MassBattleInput
from engine.season.data.geography import geography
from engine.season.seam.ladder import field_degree
from modules.mass_battle import massbattle as mb
from engine.dice_engine.draw import seeded,H2
from engine.substrate import troops as T
g=geography()
def fld(wa,wb,fort,n=20,stance=(0,0),**k):
    from collections import Counter
    c=Counter();sa=sb=0;tk=[];bt=[]
    for i in range(n):
        inp=MassBattleInput(weights=(tuple(wa),tuple(wb)),territory='T1',fort_level=fort,stances=stance,walls_dr=None,origin=None,geography=g,condition_scale=1000,
            members=(tuple(f'a{j}' for j in range(len(wa))),tuple(f'b{j}' for j in range(len(wb)))),units='person',max_bouts=T.MAX_BOUTS,**k)
        o=mb.resolve_field(inp,seeded(H2('x',f'{i}|{wa}|{wb}|{fort}')))
        if isinstance(o,dict): return o
        c[field_degree(o)]+=1; sa+=o.attacker.share; sb+=o.defender.share; tk.append(o.ticks); bt.append(getattr(o,'bouts',None))
    return dict(c),'left',round(sa/n/10,1),round(sb/n/10,1),'ticks',sorted(tk)[len(tk)//2],'bouts',sorted(b for b in bt if b)[len(bt)//2] if bt[0] else None
if __name__=='__main__':
    for wa,wb,f in [((2,),(2,),0),((2,),(2,),1),((4,),(2,),0),((4,),(2,),1),((2,2,2),(2,),0),((2,2,2),(2,),1),((4,4),(2,),1),((4,4),(2,),0),((1,1,1),(2,),1),((1,),(2,),1),((2,2),(2,2),0),((2,2),(2,2),1),((0.0001,),(2,),1)]:
        print(wa,'v',wb,'walls' if f else 'open',fld(wa,wb,f),flush=True)

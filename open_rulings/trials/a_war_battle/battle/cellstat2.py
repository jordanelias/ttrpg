import sys,os
ROOT=os.environ['ROOT']; sys.path.insert(0,ROOT); sys.path.append(ROOT+'/systems/mass_battle/sim')
src=open('grp.py').read().split('A,B,n=')[0].split('sys.path.append(ROOT+\'/systems/mass_battle/sim\')')[1]
exec(src)
from collections import Counter,defaultdict
import modules.mass_battle.orchestration as O, modules.mass_battle.battle_loop as BL
c=Counter(); ob=defaultdict(float); sd=O.stand_draw; who={}
def wrap(unit,atom,shock,cell):
    r=sd(unit,atom,shock,cell); k=(who.get(unit.faction,unit.faction),shock.kind,shock.arc); c[k+(r,)]+=1; return r
O.stand_draw=wrap
sa=O.stand_apply; yl=Counter()
def wa(atom,rolls,drives=True):
    y0=atom.yielding; x=sa(atom,rolls,drives); 
    if atom.yielding and not y0: yl[str(len(atom.cell_troops))]+=1
    return x
O.stand_apply=wa
A,B,n=sys.argv[1],sys.argv[2],int(sys.argv[3]); S0=int(sys.argv[4]); res=Counter()
for sw in (0,1):
    a,b=(A,B) if not sw else (B,A)
    who.clear(); who.update({'A':'first','B':'second'} if not sw else {'A':'second','B':'first'})
    for s in range(S0,S0+n):
        o=mb.resolve_field(inp(side(a),side(b)),draw.seeded(draw.H2('grp',s))); x,y=o.attacker,o.defender
        if sw: x,y=y,x
        res['first' if y.routed and not x.routed else 'second' if x.routed and not y.routed else 'other']+=1
print(dict(res))
import json; print('K',json.dumps([dict(res),[[*k,v] for k,v in c.items()],[[k,v] for k,v in yl.items()]]))

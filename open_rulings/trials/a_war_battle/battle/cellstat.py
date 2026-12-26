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
    if atom.yielding and not y0: yl[len(atom.units if hasattr(atom,'units') else [])]+=1
    return x
O.stand_apply=wa
A,B,n=sys.argv[1],sys.argv[2],int(sys.argv[3]); res=Counter()
for sw in (0,1):
    a,b=(A,B) if not sw else (B,A)
    who.clear(); who.update({'A':'first','B':'second'} if not sw else {'A':'second','B':'first'})
    for s in range(n):
        o=mb.resolve_field(inp(side(a),side(b)),draw.seeded(draw.H2('grp',s))); x,y=o.attacker,o.defender
        if sw: x,y=y,x
        res['first' if y.routed and not x.routed else 'second' if x.routed and not y.routed else 'other']+=1
print(dict(res))
ks=sorted({k[:3] for k in c}, key=lambda k:(k[1],k[2],k[0]))
for k in ks:
    t=sum(c[k+(r,)] for r in ('stands','gives_ground','breaks')); vals={r:c[q] for q in c if q[:3]==k for r in [q[3]]}
    print(k,sum(vals.values()),vals)

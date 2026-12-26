import sys,os,time
ROOT=os.environ['ROOT']; sys.path.insert(0,ROOT); sys.path.append(ROOT+'/systems/mass_battle/sim')
exec(open('grp.py').read().split('A,B,n=')[0].split("sys.path.append(ROOT+'/systems/mass_battle/sim')")[1])
import modules.mass_battle.battle_loop as BL
def flip2(name,mod=BL):
    f=getattr(mod,name)
    def g(a,b,*r,**k): return f(b,a,*r,**k)
    setattr(mod,name,g)
M=os.environ.get('ARMY') or "heavy_infantry*1*2400,spearmen*1*1200,archers*1*1000*VolleyLine,light_cavalry*1*600*Flanker"
EV=[]
if os.environ.get('EV'):
    import modules.mass_battle.orchestration as O
    from collections import Counter
    C=Counter(); te=O.trace_event
    sd=O.stand_draw
    def w(unit,atom,shock,*k):
        r=sd(unit,atom,shock,*k); C[(shock.kind,shock.arc,atom.troop_type,unit.faction,r)]+=1; return r
    O.stand_draw=w
s0,n=int(sys.argv[1]),int(sys.argv[2]); r=[0,0,0,0]; tk=[]; fb=[]
for s in range(s0,s0+n):
    o=mb.resolve_field(inp(side(M),side(M)),draw.seeded(draw.H2('ord',s))); x,y=o.attacker,o.defender
    ra,rb=x.routed or x.conceded,y.routed or y.conceded
    r[0 if rb and not ra else 1 if ra and not rb else 2 if ra else 3]+=1; tk.append(o.ticks)
print('OUT',*r,sorted(tk)[n//2],flush=True)

if os.environ.get('EV'):
    import json; print('EV',json.dumps([[*k,v] for k,v in C.items()]))

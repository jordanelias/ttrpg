import sys
sys.path.insert(0,'/home/user/ttrpg')
from f3 import *
from modules.mass_battle.hierarchy import units as U
import modules.mass_battle.orchestration as orch
log=[]
cls=[c for c in vars(U).values() if isinstance(c,type) and 'cascade_morale_hit' in vars(c)]
print([c.__name__ for c in cls])
for c in cls:
    o=c.cascade_morale_hit
    def mk(o,c):
        def f(self,amount):
            before=getattr(self,'morale',None)
            r=o(self,amount); log.append((c.__name__,getattr(self,'faction',None),round(amount,3),before,getattr(self,'morale',None))); return r
        return f
    c.cascade_morale_hit=mk(o,c)
orch.STAND['arm']='off'
o=field((12,),(2,)*6,0,max_bouts=6,tag='shock')
print(type(o).__name__)
for l in log: print(l)
print('attacker share',o.attacker.share,'defender share',o.defender.share, 'ended',getattr(o,'ended',None))
print([ (p.id,p.share,p.routed) for p in o.attacker.parts][:6] if hasattr(o.attacker,'parts') else '')
print([ (p.id,p.share,p.routed) for p in o.defender.parts][:8] if hasattr(o.defender,'parts') else '')

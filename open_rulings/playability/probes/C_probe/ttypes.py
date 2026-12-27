import sys; sys.path.insert(0,'/tmp/claude-0/s/236039572914/scratchpad/C_probe')
from paired import *
import modules.mass_battle.orchestration as orch
def split(t,n=1000,k=2): return [(f'{t}',n)]
def mk(t,k=3,n=700): 
    return OrderOfBattle(units=tuple(UnitRow(name=f'{t}-{i}',troop_type=t,troops=n,role=ROLE_OF.get(t)) for i in range(k)))
ref=lambda: mk('heavy_infantry')
for t in ['heavy_infantry','armoured_foot','hammermen','spearmen','light_infantry','pike','pikes_with_swords','archers','archers_with_swords','archers_with_spears','levy','knights_templar','cavalry']:
    print('%-22s v heavy_infantry '%t, tally(mk(t), ref(), 40), flush=True)

import sys; sys.path.insert(0,'/tmp/claude-0/s/236039572914/scratchpad/C_probe')
from paired import *
def mk(t,k=3,n=700,roles=True): 
    return OrderOfBattle(units=tuple(UnitRow(name=f'{t}-{i}',troop_type=t,troops=n,role=ROLE_OF.get(t) if roles else None) for i in range(k)))
for t in ['spearmen','armoured_foot','levy']:
    print('heavy (A) v %-14s'%t, tally(mk('heavy_infantry'), mk(t), 40), flush=True)
    print('no roles: %-14s v heavy'%t, tally(mk(t,roles=False), mk('heavy_infantry',roles=False), 40), flush=True)

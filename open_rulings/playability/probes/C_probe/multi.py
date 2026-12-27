import sys; sys.path.insert(0,'/tmp/claude-0/s/236039572914/scratchpad/C_probe')
from paired import *
import modules.mass_battle.orchestration as orch
def mk(t,k,n): return OrderOfBattle(units=tuple(UnitRow(name=f'{t}-{i}',troop_type=t,troops=n,role=ROLE_OF.get(t)) for i in range(k)))
for arm in ('on','off'):
    orch.STAND['arm']=arm
    for k in (1,3,6):
        print(arm,'heavy %d x %d v levy %d x %d'%(k,1500//k,k,3000//k), tally(mk('heavy_infantry',k,1500//k), mk('levy',k,3000//k), 40), flush=True)

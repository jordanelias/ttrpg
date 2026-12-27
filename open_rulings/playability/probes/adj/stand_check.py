import sys; sys.path.insert(0,'/tmp/claude-0/s/236039572914/scratchpad/C_probe')
from paired import *
import modules.mass_battle.orchestration as orch
M={'heavy 1500 v levy 2000+1000':([('heavy_infantry',1500)],[('levy',3000)]),
   'pike 2000 v cavalry 2000':([('pike',2000)],[('cavalry',2000)])}
base=orch.STAND['arm']
for arm in (base,'off'):
    orch.STAND['arm']=arm
    print('stand.arm',arm)
    for k,v in M.items():
        print('   %-28s'%k, tally(oob(v[0]),oob(v[1]),20))

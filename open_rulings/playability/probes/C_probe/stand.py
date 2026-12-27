import sys; sys.path.insert(0,'/tmp/claude-0/s/236039572914/scratchpad/C_probe')
from paired import *
import modules.mass_battle.orchestration as orch
M={'mirror mixed 2000':([('heavy_infantry',900),('archers',500),('cavalry',400),('levy',200)],)*2,
   'pike 2000 v cavalry 2000':([('pike',2000)],[('cavalry',2000)]),
   'cavalry 2000 v pike 2000':([('cavalry',2000)],[('pike',2000)]),
   'heavy 1500 v levy 3000':([('heavy_infantry',1500)],[('levy',3000)]),
   'levy 3000 v heavy 1500':([('levy',3000)],[('heavy_infantry',1500)]),
   'foot+horse v foot 1.2x':([('spearmen',1500),('cavalry',800)],[('heavy_infantry',2800)]),
   'heavy 2000 mirror':([('heavy_infantry',2000)],)*2}
base=orch.STAND['arm']
for arm in (base,'off'):
    orch.STAND['arm']=arm
    print('stand.arm',arm)
    for k,v in M.items():
        a,b=v[0],v[-1]
        print('   %-28s'%k, tally(oob(a),oob(b),60))

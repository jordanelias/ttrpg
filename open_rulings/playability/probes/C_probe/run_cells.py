import sys; sys.path.insert(0,'/tmp/claude-0/s/236039572914/scratchpad/C_probe')
from paired import *
real=table.deployment
N=60
M={'mirror mixed 2000':([('heavy_infantry',900),('archers',500),('cavalry',400),('levy',200)],)*2,
   'pike 2000 v cavalry 2000':([('pike',2000)],[('cavalry',2000)]),
   'heavy 1500 v levy 3000':([('heavy_infantry',1500)],[('levy',3000)]),
   'foot+horse v foot 1.2x':([('spearmen',1500),('cavalry',800)],[('heavy_infantry',2800)])}
for ct in (50,100,250):
    table.deployment=lambda ct=ct: dict(real(), cell_troops=ct)
    print('cell_troops',ct)
    for k,(a,b) in M.items():
        print('   %-28s'%k, tally(oob(a),oob(b),N))

import sys
sys.path.insert(0,'/home/user/ttrpg')
from f3 import *
from modules.mass_battle import terrain
which=sys.argv[1]; n=int(sys.argv[2])
if which=='f2':
    for ratio,(big,small) in (('2:1',(6,3)),('3:1',(6,2))):
        a=run((big,),(small,),n,tag='f2a'); b=run((small,),(big,),n,tag='f2b')
        print(ratio,'big attacks',a,'| big defends',b,flush=True)
if which=='f5':
    ups=[t for t in GEO['provinces'] if terrain.terrain_row_for_territory(t,0.0,geography=GEO)=='uphill']
    print('uphill territories',ups[:5],len(ups))
    t=ups[0]
    print('1:1 uphill',t, run((6,),(6,),n,territory=t,fort=0.0,tag='f5up'),flush=True)
    print('1:1 open', run((6,),(6,),n,tag='f5open'),flush=True)

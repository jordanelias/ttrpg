import sys
sys.path.insert(0,'/home/user/ttrpg')
from f3 import *
n=int(sys.argv[1])
print('12 v 12 person arm', run((12,),(12,),n,tag='f1a'),flush=True)
print('6 v 6 person arm (different tag)', run((6,),(6,),n,tag='f1b'),flush=True)

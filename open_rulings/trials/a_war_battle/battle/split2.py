exec(open('split.py').read().split('for d in (2,4)')[0])
import modules.mass_battle.orchestration as O
from modules.mass_battle.config import *
import math
old=O._contact_face
def face(dfd,atk,dc,ac):
    at,by=dfd.mean_position(dc),atk.mean_position(ac)
    f=old(dfd,atk,dc,ac)
    if f in('F','B') or at is None or by is None: return f
    fr=dfd.front(); ahead=(fr[0]*(by[0]-at[0])+fr[1]*(by[1]-at[1]))/math.hypot(*fr)
    return 'F' if ahead>=0.5 else f
if sys.argv[1]=='pos': O._contact_face=face
for d in (2,):
    print(sys.argv[1],'depth',d,'two of 1000 v one of 2000',run(L(U('a1',1000,depth=d),U('a2',1000,depth=d)),L(U('b',2000,depth=d))),flush=True)
    print(sys.argv[1],'depth',d,'three of 2000/3 v one of 2000',run(L(*[U(f'a{i}',667,depth=d) for i in range(3)]),L(U('b',2000,depth=d))),flush=True)
    print(sys.argv[1],'2:1 same bodies six v three of 1000',run(L(*[U(f'a{i}',1000,depth=d) for i in range(6)]),L(*[U(f'b{i}',1000,depth=d) for i in range(3)]),6),flush=True)

import sys,time
sys.path.insert(0,'/home/user/ttrpg')
import tests.valoria.test_mass_battle_partition as P
from modules.mass_battle import orchestration as orch
orch.MB_FRICTION=False
t=time.time()
w,ua,ub=P._fight(lambda:P._split(30,12,1,6,2,1200,3), lambda:[P._body(36,12,-1,6,2,1200)], 0,'x')
print(w, time.time()-t)

import sys, collections, contextlib
sys.path.insert(0,'/home/user/ttrpg')
from f3 import *
from modules.mass_battle import orchestration as orch
from modules.mass_battle import battle_loop
import modules.mass_battle.config as cfg
print('STAND',orch.STAND,'MB_ENVELOP_SHOCK',orch.MB_ENVELOP_SHOCK,'MB_FRICTION',orch.MB_FRICTION, 'SIGMA', orch.MB_FRICTION_SIGMA)
@contextlib.contextmanager
def patched(arm):
    saved={}
    def setp(mod,name,val):
        saved[(mod,name)]=getattr(mod,name); setattr(mod,name,val)
    if arm in ('standoff','standoff_shockres','all3','all4','noangle'):
        saved[('stand','arm')]=orch.STAND['arm']; orch.STAND['arm']='off'
    if arm=='standoff_shockres':
        setp(orch,'discipline_check_cascade',lambda u: True)
    if arm in ('all3','all4'):
        setp(orch,'_arc_of',lambda dfd,atk,dc,ac:'front')
        def faces(pairs):
            s={}
            for p in pairs:
                for d in (p['atom_a'],p['atom_b']): s.setdefault(id(d),set()).add('F')
            return s
        setp(orch,'_compute_atom_sides',faces)
        setp(orch,'MB_ENVELOP_SHOCK',False)
        if arm=='all4':
            setp(orch,'MB_ENVELOP_MOD',0)
            setp(orch,'MB_FIXING_FLANK',False)
    if arm=='noangle':
        setp(orch,'octagon_angle',lambda *a,**k:('GREEN',0.0))
        setp(orch,'MB_ENVELOP_SHOCK',False)
    try: yield
    finally:
        for (m,n),v in saved.items():
            if m=='stand': orch.STAND['arm']=v
            else: setattr(m,n,v)
def seats(arm,n):
    with patched(arm):
        a=run((12,),(2,)*6,n,tag='ctl|'+arm)      # 12k single vs six
        b=run((2,)*6,(12,),n,tag='ctl2|'+arm)     # six attacks the 12
    print(arm,'n=%d each seat'%n,'| 1x12 attacker:',a,'| 6x2 attacker:',b)
if __name__=='__main__':
    n=int(sys.argv[1]); 
    for arm in sys.argv[2:]: seats(arm,n)

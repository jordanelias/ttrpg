"""The stale fixtures, set as the build now reads a unit: its one front (`_facing`), a man's own turn off it (`cell_turn`), a wanted move committed by the resolver."""
import os,sys
ROOT=os.environ['ROOT']; sys.path.insert(0,ROOT); sys.path.insert(0,ROOT+'/tests/valoria'); os.chdir(ROOT)
from modules.mass_battle.hierarchy import units as hu
from modules.mass_battle.hierarchy.units import Unit
from modules.mass_battle import orchestration as orch
from modules.mass_battle.core.contact import find_contacts
def say(n,ok,x=''): print(('ok   ' if ok else 'FAIL ')+n,x)
# 1 contact at the touch
from systems.mass_battle.sim.engine import build_army, build_unit
thr=2*hu.CELL_RADIUS+hu.reach_for('infantry'); got=[]
a=build_unit('Line',3,'A','A',9)
for gap in (thr-.02,thr+.02,thr+.4):
    b=build_unit('Line',3,'B','B',9); u,v=a.units[0],b.units[0]
    u._node_pos[next(iter(u._node_pos))]=(0.,0.); v._node_pos[next(iter(v._node_pos))]=(gap,0.); u._facing,v._facing=(1.,0.),(-1.,0.)
    got.append(bool(find_contacts(a,b)))
say('contact at the touch',got==[True,False,False],got)
# 2 fixers: the enemy ahead fixes, the one off the shoulder who looks at him does not
import test_front_fixer_scope as FF
D,E1,E2=FF._scenario(); D._facing=(1.,0.); E1._facing=(-1.,0.); E2._facing=(0.,-1.)
f=orch._compute_front_fixers([FF._pair(E1,D)]); g=orch._compute_front_fixers([FF._pair(E2,D)])
say('ahead fixes, shoulder does not',id(E1) in f.get(id(D),()) and id(E2) not in g.get(id(D),()))
# 3 arcs
def body(r,c,adv,face=None):
    u=Unit.of_type('levy','Line',2,(r,c),troops=200,width=4,depth=2,advance_dir=adv)
    if face: u._facing=face
    return u
cells=lambda u: sorted(u.cell_positions()); pr=lambda atk,s: {'atom_a':atk,'a_cells':cells(atk),'atom_b':s,'b_cells':cells(s)}
s=body(40,40,1); L,R=body(40,48,-1,(0.,-1.)),body(40,32,-1,(0.,1.))
say('struck on both flanks is two faces',len(orch._compute_atom_sides([pr(L,s),pr(R,s)])[id(s)])==2)
arc=lambda s,x: orch._arc_of(s,x,cells(s),cells(x))
A,Bh=body(44,40,-1),body(34,40,-1); r=[arc(s,A),arc(s,L),arc(s,Bh)]; say('ahead, beside, behind',r==['front','flank','rear'],r)
s._facing=(0.,1.); r=[arc(s,A),arc(s,L)]; say('after a quarter turn',r==['flank','front'],r)
# 5 flank contact tires faster
import test_mass_battle_entry_stamina as ES
def six(face,seed):
    import importlib
    from modules.mass_battle import rngsource
    from modules.mass_battle.core import contact
    from modules.mass_battle.hierarchy.units import Army
    from modules.mass_battle.percell import update_stamina
    res=importlib.import_module('modules.mass_battle.resolution')
    def bd(pos,adv,fac):
        su=Unit(shape='Line',troop_type='infantry',tier=2,starting_position=pos,advance_dir=adv); return Army(name=fac,faction=fac,power=4,command=4,discipline=5,discipline_start=5,morale=6,morale_start=6,units=[su],dr=1),su
    with rngsource.using(ES.draw_seeded(seed)),res.tracing() as ev:
        ub,sb=bd((25,12),-1,'B'); sb.cell_turn={c:hu._turn_between(sb.front(),face) for c in sb.cell_troops}; ua,_=bd((22,12),1,'A'); p=contact.find_contacts(ua,ub)
        for _ in range(6): orch.resolve_engagements(ua,ub,p,t=5); update_stamina(ua,p); update_stamina(ub,p)
    return ub.agg_stamina(),[e for e in ev if e['cat']=='melee'][0]['exp_b']
import modules.mass_battle.config as cfg
cfg.STAND['arm']='off'; n=sum((lambda f,k: abs(k[1]-1.5*f[1])<1e-6 and k[0]<f[0])(six((-1.,0.),i),six(ES._FLANK,i)) for i in range(20)); cfg.STAND['arm']='on'
say('a flank contact tires faster',n==20,f'{n} of 20')
# 7 the chase, committed
from engine.dice_engine import draw
from modules.mass_battle import rngsource
from modules.mass_battle.armies import build_army as ba
from modules.mass_battle.battle_loop import chase_step
arm=lambda f,*sp: ba([dict({'shape':'Line','tier':3},**x) for x in sp],f,f)
h=arm('A',{'troop_type':'cavalry'}); q=arm('B',{'troop_type':'levy'},{'troop_type':'levy'}); ch,one,two=h.units[0],*q.units; ing={}
def chase(run,t):
    b=ch.centroid()[0],run.centroid()[0]; ch.target_atom=run; chase_step(h,q,t,ing); ch.target_atom=None; orch.resolve_toi_and_commit(h.units,q.units); return ch.centroid()[0]-b[0],run.centroid()[0]-b[1]
with rngsource.using(draw.seeded(draw.H2('ed_mb_0170',0))):
    one.routed=True; m=[chase(one,t) for t in (1,2,3)]; one.cell_troops={c:0. for c in one.cell_troops}; two.routed=True; m.append(chase(two,4))
say('the chaser follows the runner',all(abs(x-y)<1e-6 and y*one.advance_dir<0 for x,y in m),[(round(x,2),round(y,2)) for x,y in m])

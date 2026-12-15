import sys, collections
sys.path.insert(0,'/home/user/ttrpg')
import tests.valoria.test_mass_battle_partition as P
from engine.dice_engine import draw
from modules.mass_battle import orchestration as orch, rngsource
from modules.mass_battle.battle_loop import run_battle
orch.MB_FRICTION=False
cnt={'A':collections.Counter(),'B':collections.Counter()}
orig=orch._pair_reads
def wrapped(p,ua,ub,t):
    out=orig(p,ua,ub,t)
    for r in out:
        side=r[0]; struck='B' if side=='a' else 'A'
        cnt[struck][r[5]]+=1
    return out
orch._pair_reads=wrapped
def go(nA,nB,width=12,depth=2,men=2400,seeds=range(4),tag='arcs'):
    for k in cnt: cnt[k].clear()
    for s in seeds:
        A=P._army('A',P._split(30,12,1,width,depth,men,nA))
        B=P._army('B',P._split(36,12,-1,width,depth,men,nB))
        with rngsource.using(draw.seeded(draw.H2(tag,s))):
            run_battle(A,B,max_ticks=18)
    for k in 'AB':
        n=sum(cnt[k].values()); print(f'  struck army {k} ({nA if k=="A" else nB} units): n={n}', dict(cnt[k]))
if __name__=='__main__':
    for nA,nB in ((3,6),(6,3),(3,3),(6,6),(1,1),(1,3),(3,1)):
        print('A',nA,'units vs B',nB,'units, 12x2, 2400 men'); go(nA,nB)

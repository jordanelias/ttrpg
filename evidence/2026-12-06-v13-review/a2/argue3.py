import sys
sys.path.insert(0,'/home/user/ttrpg')
from collections import Counter
from engine.season.tests.test_in12_step9 import _argue_world,_argue,_resolve,ARGUER,HEARER
n=300
for a,h in [(0,0),(4,4),(4,0),(0,4),(8,8),(8,0),(0,8)]:
    won=moved=0
    for i in range(n):
        w,d,pid,keys=_argue_world()
        w.persons[ARGUER].capability={'argue':a}; w.persons[HEARER].capability={'argue':h}
        out=_resolve(w,d,_argue(pid,f"m{a}{h}_{i}"))
        k=[e.kind for e in out]
        won+= 'argument.won' in k; moved+='pursuit.moved' in k
    print(f"arguer {a} hearer {h}: won {won/n:.3f} moved {moved/n:.3f} (n={n}, +-{2*(0.25/n)**.5:.3f})")

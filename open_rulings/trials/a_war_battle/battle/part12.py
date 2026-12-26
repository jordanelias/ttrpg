import sys,os
ROOT=os.environ['ROOT']; sys.path.insert(0,ROOT); sys.path.insert(1,ROOT+'/tests/valoria')
import importlib.util
sp=importlib.util.spec_from_file_location('tp',ROOT+'/tests/valoria/test_mass_battle_partition.py'); T=importlib.util.module_from_spec(sp); sp.loader.exec_module(T)
from collections import Counter
N=12
for width,depth,men,parts in T.FOOTPRINTS:
    for k in (1,parts):
        c=Counter(); br=Counter(); first=Counter()
        for s in range(N):
            w,a,b=T._fight(lambda: T._split(T.A_ROW,12,1,width,depth,men,k),lambda:[T._body(T.B_ROW,12,-1,width,depth,men)],s,f'p1|attacker|{width}x{depth}|{k}')
            c[w]+=1; br[sum(u.routed for u in a.units)]+=1; first['A army broke' if a.routed else 'B broke' if b.routed else 'no one']+=1
        print(f'{width}x{depth} men {men} as {k}: wins {dict(c)} | ours broken units {dict(br)} | {dict(first)}',flush=True)

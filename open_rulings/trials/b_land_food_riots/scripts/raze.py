import sys; sys.path.insert(0,os.environ['TREE'])
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q as Q
from engine.season.data import rosters as R
w=build_realm(0)
row=R.ENDINGS['peninsular_sovereignty']
sel=Q._ending_selected(w,row); print('provinces the victory asks for at build',len(sel))
from collections import Counter
t=Counter(Q.enclosing_territory(w,r.id) for r in w.rungs.values() if r.kind=='settlement'); print(t)
small=min((k for k in t if k and k in [s[0] if isinstance(s,tuple) else s for s in sel]),key=lambda k:t[k]); print('smallest',small,t[small])
for r in [r.id for r in w.rungs.values() if r.kind=='settlement' and Q.enclosing_territory(w,r.id)==small]:
    w.rungs.pop(r)
print('after its towns are gone the victory asks for',len(Q._ending_selected(w,row)))

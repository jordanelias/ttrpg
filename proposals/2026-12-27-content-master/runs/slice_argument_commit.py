import sys
sys.path.insert(0,'proposals/2026-12-27-content-master/runs')
from probe import *
from engine.season.seam.wrappers import sigma as SG
from engine.season.state.carriers import Tenure
pid=[k for k,v in BASE.propositions.items() if v.mood=="OUGHT"][0]
print("proposition",pid,BASE.propositions[pid].predicate[:60] if isinstance(BASE.propositions[pid].predicate,str) else "")
rooms=[]; P=SG._present
def pr(*a,**k):
    x=P(*a,**k); rooms.append(x); return x
SG._present=pr
for arm in ("none","committed_to_it","owes_arguer"):
    s=Scene(); s.meet(H_,A)
    if arm=="committed_to_it": s.w.add_tenure(Tenure("t_probe_c",H_,pid,"commit",s.w.tick))
    if arm=="owes_arguer": s.w.add_tenure(Tenure("t_probe_o",H_,A,"oblige",s.w.tick,term=4))
    rooms.clear(); r=s.do(A,"argue",pid,to=H_,_id="pr_arg")
    h=[x for x in rooms if x.id==H_]
    print(arm,[k for k,_ in r.get("events",[])][:2],r.get("error"),"stake",h and [round(v,3) for v in h[-1].stake],"start",h and round(h[-1].start,3),"bonds",h and dict(h[-1].bonds).get(A),"items",h and len(h[-1].items))

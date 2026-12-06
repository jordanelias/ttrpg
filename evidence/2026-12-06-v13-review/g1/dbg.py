import sys; sys.path.insert(0, "/tmp/claude-0/s/820534643000/scratchpad/g1"); sys.path.insert(0,"/home/user/ttrpg")
import a_custody as A
w,d=A.world()
k=A.fold(w,d,A.act("w1","issue",A.KING,"off_king",subject=A.DUKE,to=A.DUKE))
print(k); print([ (e.kind, getattr(e,'observed',None)) for e in w.log[-3:]])
print(list(w.records)[:10])

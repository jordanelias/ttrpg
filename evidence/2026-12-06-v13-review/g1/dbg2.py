import sys; sys.path.insert(0, "/tmp/claude-0/s/820534643000/scratchpad/g1"); sys.path.insert(0,"/home/user/ttrpg")
import a_custody as A
from engine.season.data.verbs import VERB_TABLE
print("move contests:", VERB_TABLE["move"].contests)
for dest in ("D","Hh"):
    for mk in (A.free_world, A.held_world):
        w,d=mk(); A.PIN["on"]=False
        print(dest, mk.__name__, A.fold(w,d,A.act("mv","move",A.DUKE,None,to=dest)))
        A.PIN["on"]=True

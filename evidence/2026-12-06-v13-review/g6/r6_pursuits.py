# R6: what would make a sensitive person CHOOSE a thread act? their pursuits/affiliations vs thread_read's alignment cells.
import sys; sys.path.insert(0,'/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.season.data import rosters as R
w=build_realm(0)
for pid in ("p_npc_001","p_npc_075","p_npc_002","p_npc_005"):
    p=w.persons[pid]
    print(pid,"ts",p.thread_sensitivity,"pursuits",dict(p.pursuits) if isinstance(p.pursuits,dict) else p.pursuits)
    print("    conviction",getattr(p,'conviction',None))
# thread_read's cells in the alignment tables
import yaml
doc=yaml.safe_load(open('/home/user/ttrpg/engine/season/rosters.yaml'))
def find(o,path=""):
    if isinstance(o,dict):
        for k,v in o.items():
            if k=="thread_read": print("CELL at",path, "->", v)
            find(v,path+"/"+str(k))
    elif isinstance(o,list):
        for i,v in enumerate(o): find(v,path+"[%d]"%i)
find(doc)

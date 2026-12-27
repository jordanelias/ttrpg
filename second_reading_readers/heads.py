import sys; S="/tmp/claude-0/s/442496415335/scratchpad"; repo,tag=sys.argv[1:3]; sys.path.insert(0,repo); sys.path.append(S+"/pylib"); sys.setrecursionlimit(100000)
import pickle
import engine.season.boot.realm
from engine.season.queries import world_q as Q
from engine.season.data.rosters import FACTION_BY_PROP
for s in (0,1,2):
    w=pickle.load(open(f"{S}/out/{tag}_s{s}_t2.pkl","rb"))[0]; out=[]
    for f in sorted(Q.faction_props(w)):
        seat=Q.HEAD_SEAT.get(FACTION_BY_PROP.get(f)); h=Q.hold_force(w,seat).subject if seat and Q.hold_force(w,seat) else None; g=Q.head(w,f)
        if g!=h: out.append((f,"seat",h and w.persons[h].name,"read as head",g and w.persons[g].name))
    print(tag,s,out)

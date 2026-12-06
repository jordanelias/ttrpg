import sys, collections, os
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.tests import test_cr_24_winner_casualties as T
from engine.season.queries import world_q
w,events,before,stance,seen=T._fold("engine")
print("events kinds:",collections.Counter(e.kind for e in events))
mv=[(pid,before[pid],w.persons[pid].body if pid in w.persons else "REMOVED") for pid in before if (pid not in w.persons) or w.persons[pid].body!=before[pid]]
print("persons whose body changed:",len(mv)); print(mv[:12])
print("seen parts (share,routed):",dict(list(seen.items())[:8]))
chg=[(pid,stance[pid],list(w.persons[pid].stance or [])) for pid in stance if pid in w.persons and list(w.persons[pid].stance or [])!=stance[pid]]
print("stance changes:",len(chg)); print(chg[:4])
for e in events:
    if e.kind.startswith(("field.","army.","march.","person.","body.","scar","stance","grudge","morale")):
        print(" ",e.kind,e.degree,"causes",e.causes[:2],"changes",len(e.changes))
# where do the marchers stand
print("marcher homes:",{pid:world_q.home_of(w).get(pid) for pid in T.MARCHERS[:3]})

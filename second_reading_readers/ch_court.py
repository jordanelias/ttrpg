import sys; S="/tmp/claude-0/s/442496415335/scratchpad"; repo=S+"/after"; sys.path.insert(0,repo); sys.path.append(S+"/pylib"); sys.setrecursionlimit(100000)
import pickle; from collections import Counter
import engine.season.boot.realm
from engine.season.queries import world_q as Q, person_q as PQ
for s in (0,1):
    w,res,_=pickle.load(open(S+f"/out/after_s{s}_t2.pkl","rb"))
    nm=lambda i:(w.persons[i].name if i in w.persons else i)
    print("WORLD",s,{k:v for k,v in Counter(e.kind for e in w.log).items() if any(x in k for x in("case","matter","court","sitting","convene","summon","warrant","arrest","detent","proceeding","hearing"))})
    for r in w.records.values():
        if r.kind=="case": 
            sm=dict(r.subject_matter); sm["charge"]=str(sm.get("charge"))[:160]; print("  case",sm,"day",Q._creating_act(w,r.id).day,"docket",Q.docketed(w,sm["terms"]))
    for a in res:
        if a.verb in("open_case","convene","determine","warrant","arrest","argue_case","adjourn","interrogate"): print("   ",a.verb,nm(a.actor),a.via,{k:str(v)[:60] for k,v in (a.payload or {}).items()},"day",a.day,[e.kind for e in w.log if a.id in e.causes][:4])
    print("docket",[ (d.get("matter"),d.get("arrangement"),d.get("date"),d.get("venue")) for d in w.docket][:12])

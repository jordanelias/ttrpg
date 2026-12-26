import sys; sys.path.insert(0,__import__("os").environ.get("VTREE","."))
import pickle,yaml
from collections import defaultdict,Counter
reach=yaml.safe_load(open(__import__("os").environ.get("VTREE",".")+"/engine/season/verb_table.yaml"))["reach"]
miss=Counter(); tot=Counter(); how=Counter(); first=Counter(); prior=Counter(); nact=Counter()
for s in (0,1,2):
    d=pickle.load(open(f"out/n2/today{s}_1.pkl","rb")); did=defaultdict(set); ev=defaultdict(set)
    for who,v,*_,day,pl in d["pay"]: did[(who,(day-1)//18)].add(v); ev[who].add((v,(day-1)//18))
    for x in d["rows"]:
        t=x["top"][0]; tot[t]+=1; D=did[(x["p"],x["lap"])]
        if t not in D:
            miss[t]+=1; how[(reach.get(t) or {}).get("how")]+=1; first[x["pick"][0]==t]+=1; prior["already done in an earlier stretch" if any(v==t and l<x["lap"] for v,l in ev[x["p"]]) else "done in a later stretch" if any(v==t and l>x["lap"] for v,l in ev[x["p"]]) else "never done this season"]+=1; nact["did nothing at all" if not D else "did other things"]+=1
print("missed",sum(miss.values()),"of",sum(tot.values())); print([(k,v,tot[k]) for k,v in miss.most_common(14)]); print(how.most_common()); print("was first on the drawn list",first); print(prior); print(nact)

import sys; S="/tmp/claude-0/s/442496415335/scratchpad"; repo,tag,ks=sys.argv[1],sys.argv[2],[int(x) for x in sys.argv[3].split(",")]; sys.path.insert(0,repo); sys.path.append(S+"/pylib"); sys.setrecursionlimit(100000)
import pickle; from collections import Counter
import engine.season.boot.realm
from engine.season.queries import world_q as Q, person_q as PQ
for s in (0,1,2):
  for k in ks:
    try: w,res,_=pickle.load(open(f"{S}/out/{tag}_s{s}_t{k}.pkl","rb"))
    except FileNotFoundError: continue
    nam=[p for p in w.persons.values() if not p.is_cohort]
    disp=sum(PQ.holds_dispute(p,q.id) for p in nam for q in nam if p is not q)
    own=0
    for p in nam:
        for c in p.ledger:
            if c.doer==p.id and c.subject!=p.id and c.subject in w.persons and PQ.is_deed(c) and c.predicate not in PQ.PAIRED_KINDS: own+=1
    print(tag,"world",s,"season",k,"near death (<=100)",sum(p.body<=100 for p in nam),"hurt (<500)",sum(p.body<500 for p in nam),"of",len(nam),"disputes held",disp,"own deeds on others in memory",own,"duels",sum(e.kind=="duel.yielded" for e in w.log),"accepts",sum(a.verb=="accept" for a in res),flush=True)

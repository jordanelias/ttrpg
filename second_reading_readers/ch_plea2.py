import sys; S="/tmp/claude-0/s/442496415335/scratchpad"; repo=S+"/after"; sys.path.insert(0,repo); sys.path.append(S+"/pylib"); sys.setrecursionlimit(100000)
import pickle; from collections import Counter
import engine.season.boot.realm
from engine.season.queries import world_q as Q, person_q as PQ
w,res,_=pickle.load(open(S+"/out/after_s0_t2.pkl","rb"))
nm=lambda i:(w.persons[i].name if isinstance(i,str) and i in w.persons else str(i))
ev={}
for e in w.log:
    for c in e.causes: ev.setdefault(c,[]).append(e)
print("TRANSFERS"); 
for a in res:
    if a.verb in("transfer","send","requisition","restore","exchange") : print("  ",a.verb,nm(a.actor),a.via,{k:str(v)[:40] for k,v in (a.payload or {}).items()},"day",a.day,[(e.kind,[(o.predicate,str(o.value)[:80]) for o in e.observed][:3]) for e in ev.get(a.id,[]) if "transfer" in e.kind or "requis" in e.kind or "condition" in e.kind][:2])
for lord in ("p_npc_073","p_npc_052"):
    p=w.persons[lord]
    pet=[(c.subject,c.predicate,str(c.value)[:80],c.when,c.lap) for c in p.ledger if ("petition" in str(c.predicate) or "hunger" in str(c.predicate)) and any(x in str(c.value)+str(c.subject) for x in ("set_s_03",))]
    print("LORD",nm(lord),"seats",[t.object for t in p.tenures if t.kind=="hold" and t.live and t.object in w.offices],"holds/knows",pet[:10]); print("   petitions_held",getattr(Q,"petitions_held",lambda *a:"-")(w,p) if hasattr(Q,"petitions_held") else PQ.petitions_held(p) if hasattr(PQ,"petitions_held") else None)
    print("   did after season 0:",Counter(a.verb for a in res if a.actor==lord and a.id in ev and ev[a.id][0].emitted_at==1))
    seen=Counter()
    for q in Q.questions_for(w,p):
        seen[(q.source,str(q.about)[:30])]+=1
        if any(str(r).startswith("set_s_03") for r in (q.referents or ())) or "petition" in q.source: print("   asked:",q.source,q.about,str(q.referents)[:200])

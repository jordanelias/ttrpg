import sys; S="/tmp/claude-0/s/442496415335/scratchpad"; repo=S+"/after"; sys.path.insert(0,repo); sys.path.append(S+"/pylib"); sys.setrecursionlimit(100000)
import pickle; from collections import Counter
from engine.season.harness import probes as P
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.queries import world_q as Q
w=pickle.load(open(S+"/out/war_mid.pkl","rb")); d=SeasonDriver(w); w.fixtures=w.fixtures.sweep("question_aggregation_rule","first"); ch=P.chooser(w,verbs=resolvable_verbs()); n=len(w.log)
d.season(ch,question=None,contest_max_depth=w.fixtures.get("contest_max_depth"))
D="p_npc_050"; T="set_s_016"
for pid in (D,"p_npc_020"):
    p=w.persons[pid]; print(p.name,"hears of the fall",[(c.predicate,c.when,c.lap,c.source) for c in p.ledger if c.subject==T and ("seiz" in str(c.predicate) or "held_by" in str(c.predicate))][:4],"of the war",[(c.predicate,c.lap) for c in p.ledger if "war." in str(c.predicate)][:3]); print("  did",Counter((a.verb,(a.payload or {}).get("form")) for a in d.resolved if a.actor==pid))
print("know of the fall",sum(any(c.subject==T and "rung.seized"==c.predicate for c in p.ledger) for p in w.persons.values() if not p.is_cohort),"of",sum(not p.is_cohort for p in w.persons.values()))
print({k:v for k,v in Counter(e.kind for e in w.log[n:]).items() if any(x in k for x in("war","peace","field","seiz","army","captur","surrender"))}, "at war",Q.at_war(w,"fac_valorsmark","fac_hafenmark"))
print("answers citing the town",[(a.verb,w.persons[a.actor].name) for a in d.resolved if (a.payload or {}).get("subject")==T][:15])

import sys; S="/tmp/claude-0/s/442496415335/scratchpad"; repo=S+"/after"; sys.path.insert(0,repo); sys.path.append(S+"/pylib"); sys.setrecursionlimit(100000)
import pickle; from collections import Counter
import engine.season.boot.realm
from engine.season.queries import world_q as Q
w,res,_=pickle.load(open(S+"/out/after_s0_t2.pkl","rb"))
nm=lambda i:(w.persons[i].name if i in w.persons else str(i))
named=[p for p in w.persons.values() if not p.is_cohort]
print("named",len(named))
for e in w.log:
    if e.kind in("war.declared","rung.seized","rung.razed","person.died","field.won","field.unopposed","field.lost","appointment.made","office.founded","tenure.closed") or e.kind in("matter.determined","hunger.began"):
        a=Q.causing_act(w,e)
        subs={o.subject for o in e.observed}|{c.subject for c in e.changes}
        kn=[p for p in named if any(c.predicate==e.kind and c.subject in subs and (c.when>=e.emitted_at) for c in p.ledger)]
        extra=""
        if e.kind in("war.declared",): 
            pr=[x for x in subs if x in w.propositions]; pr=pr and w.propositions[pr[0]]; 
            if pr: 
                h=[p for p in named if Q.faction_of(w,p.id)==pr.value]; extra=f"{pr.subject}->{pr.value}: of its {len(h)} people {sum(p in kn for p in h)} know"
                kn2=[p.name for p in named if any(c.predicate=='war.declared' and c.subject==pr.id for c in p.ledger)]; extra+=f"; hold it {len(kn2)}"
        if e.kind in("rung.seized","hunger.began"):
            t=[x for x in subs if x in w.rungs]; lords=set()
            for r in (Q.ancestry(w,t[0]) if t else ()):
                hf=Q.governing_hold(w,r)
                if hf is not None and hf.subject in w.persons: lords.add(hf.subject)
            extra=str(t[:1])+" lords "+str([(nm(h),any(c.predicate==e.kind and c.subject==t[0] for c in w.persons[h].ledger)) for h in sorted(lords)])
        if e.kind in("tenure.closed",) : continue
        print(e.kind,"season",e.emitted_at,"by",a and nm(a.actor),"known to",len(kn),"of",len(named),extra)

from engine.season.tests.test_in10_record_operands import _formed
for lord,t in (("p_npc_073","set_s_031"),("p_npc_073","set_s_033"),("p_npc_052","set_s_030")):
    out=Counter()
    for q in Q.questions_for(w,w.persons[lord]):
        for c in _formed(w,lord,q):
            if t in (c.subject,(c.operands or {}).get("to"),(c.operands or {}).get("at")) or (str(c.subject).startswith("rec:") and t in str(getattr(w.records.get(c.subject),"subject_matter",""))): out[c.verb]+=1
    print("OFFERED to",nm(lord),"about",t,dict(out))

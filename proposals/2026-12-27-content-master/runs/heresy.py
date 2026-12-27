import sys; sys.path.insert(0,'proposals/2026-12-27-content-master/runs')
from probe import *
import dataclasses
from engine.season.state.carriers import Said, Act
from engine.season.queries import person_q as PQ, world_q as WQ
from engine.season.seam.wrappers import sigma as SG
CHURCH=home_of(BASE)["cohort_set_s_036"]
KLAPP="p_npc_039"
def stand(s,who,place):
    w=s.w
    for i,t in enumerate(list(w.tenures)):
        if t.subject==who and t.kind=="contain" and t.live:
            try: t.object=place
            except Exception: w.tenures[i]=dataclasses.replace(t,object=place)
    w.discard_caches()
def wit(s,evs):
    w=s.w; before={p:{c.id for c in q.ledger} for p,q in w.persons.items()}
    s.d.witness(mint_token(w,WriteClass.INTERIOR),list(evs))
    return {p:[c for c in q.ledger if c.id not in before[p]] for p,q in w.persons.items() if any(c.id not in before[p] for c in q.ledger)}
def rg(s,a,b): return round(PQ.regard(s.w.persons[a],b,s.w.fixtures),4)
print("=== 1 EXISTS: propositions that are a doctrine (not an aim or a house)"); 
aims=[p for p in BASE.propositions.values()]
print(len(aims),"propositions; predicates naming heresy:",[p.predicate for p in aims if 'heres' in p.predicate.lower()])
HERESY=dict(mood="OUGHT",predicate="Teach the forbidden Einhir schooling",value=True)
ORTHO=dict(mood="OUGHT",predicate="Obey the See in all teaching",value=True)
WHO=[H_,KLAPP,MARET,A]
def speech(c,k):
    s=Scene(); [stand(s,x,CHURCH) for x in [YRSA]+WHO]
    s.knows(YRSA,YRSA)
    b={x:rg(s,x,YRSA) for x in WHO}
    r=s.do(YRSA,"utter",YRSA,_id=f"sp{k}",**c); got=wit(s,s.last)
    return s,r,got,b
print("=== 2-4 KNOWN, TOLD, JUDGED: one speaker, one room, a heresy and an orthodoxy, same draw")
for nm,c in(("HERESY",HERESY),("ORTHODOX",ORTHO)):
    s,r,got,b=speech(c,"x")
    print(nm,r["ok"],r["events"]); 
    print("  proposition minted:",[ (p.mood,p.subject,p.predicate) for k,p in s.w.propositions.items() if k not in BASE.propositions])
    for x in WHO:
        print("  ",N(x) if 'N' in globals() else BASE.persons[x].name,"new claims:",[(q.subject,q.predicate,str(q.value)[:70],q.confidence) for q in got.get(x,[])],"regard",b[x],"->",rg(s,x,YRSA))
print("=== 5 USED: may the Confessor open a case on it?")
s,r,got,b=speech(HERESY,"x")
led=s.w.persons[H_].ledger
said=[c for c in got.get(H_,[]) if PQ.is_deed(c)]
for c in said: print("  charge on",c.subject,c.predicate,"->",PQ.charge_offence(led,YRSA,PQ.cited_said(c)))
r=s.do(H_,"open_case",YRSA,via="off_confessor",said=PQ.cited_said(said[0]) if said else None,arrangement="excommunication_deliberation"); show("case on the speech",r)
r=s.do(H_,"open_case",YRSA,via="off_confessor",_id="nocharge",arrangement="excommunication_deliberation"); show("case with NO charge at all, court named by hand",r)
for rec in s.w.records.values():
    if rec.kind=="case": print("   case file:",{k:v for k,v in rec.subject_matter.items()} if hasattr(rec,'subject_matter') else rec)

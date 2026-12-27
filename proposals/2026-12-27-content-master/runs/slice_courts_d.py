import sys,dataclasses; sys.path.insert(0,'proposals/2026-12-27-content-master/runs')
from probe import *
from engine.season.queries import person_q as PQ
from engine.season.loop.driver import mint_token
CHURCH=home_of(BASE)["cohort_set_s_036"]
K,P,S,L="p_npc_020","p_npc_030","p_npc_031","p_npc_032"  # king, a kinswoman/man of the king, torben, lenneth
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
def rg(s,a,b): return round(PQ.regard(s.w.persons[a],b,s.w.fixtures),3)


for acc,draw in (("p_npc_031",0),("p_npc_031",5),("p_npc_003",0)):
    s=Scene(); HERE=home_of(s.w)[K]
    for x in [L,S,P,"p_npc_003"]: stand(s,x,HERE)
    s.knows(K,acc)
    s.do(K,"open_case",acc,via="off_king",_id=f"oc{draw}",arrangement="legal_trial"); wit(s,s.last)
    s.do(K,"determine",acc,via="off_king",_id=f"det{draw}"); wit(s,s.last)
    for a,b in ((L,acc),(acc,K),("p_npc_003",K),(L,K)):
        if a==b: continue
        print(s.w.persons[a].name,"->",s.w.persons[b].name,PQ.regard_parts(s.w.persons[a],b,s.w.fixtures))
    print(" kin of acc see:",[(c.subject,c.predicate,c.value) for c in s.w.persons[L].ledger if c.predicate in("matter.determined",)][:6])
    print(" case file:",[r.subject_matter for r in s.w.records.values() if r.kind=="case"])

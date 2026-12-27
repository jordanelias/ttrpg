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


import collections
for label,st in (("judge hates accused",-5.0),("judge neutral",None),("judge loves accused",5.0)):
    c=collections.Counter()
    for k in range(20):
        s=Scene(); HERE=home_of(s.w)[K]
        for x in [S,P]: stand(s,x,HERE)
        acc="p_npc_003"; stand(s,acc,HERE); s.knows(K,acc)
        if st is not None:
            q=s.w.persons[K]; q.stance=[*q.stance,(acc,st,1.0)]
        s.do(K,"open_case",acc,via="off_king",_id=f"oc{k}",arrangement="legal_trial")
        r=s.do(K,"determine",acc,via="off_king",_id=f"det{k}")
        c[[e for e in r.get("events",[]) if e[0].startswith("matter")][0]]+=1
    print(label,dict(c))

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

from engine.season.queries import world_q as WQ
def run(acc,k,det=True,kingstance=None):
    s=Scene(); HERE=home_of(s.w)[K]
    for x in [L,S,P,"p_npc_003"]: stand(s,x,HERE)
    watch=[K,L,S,P,"p_npc_003","p_npc_039"]
    s.knows(K,acc)
    if kingstance is not None:
        q=s.w.persons[K]; q.stance=[*q.stance,(acc,kingstance,1.0)]
    r=s.do(K,"open_case",acc,via="off_king",_id=f"oc{k}",arrangement="legal_trial"); wit(s,s.last)
    before={(a,b):rg(s,a,b) for a in watch for b in (K,acc) if a!=b}
    if det:
        r=s.do(K,"determine",acc,via="off_king",_id=f"det{k}"); got=wit(s,s.last)
    else: got={}
    deg=[e for e in r.get("events",[])][-2:]
    nm=lambda i:s.w.persons[i].name.split()[0]
    held=[(t.kind,nm(t.subject) if t.subject in s.w.persons else t.subject,t.object) for t in s.w.tenures if t.live and t.subject==acc and t.kind in("detain","ban","oblige")]
    told=set(c.predicate for v in got.values() for c in v if any(z in str(c.predicate)+str(c.value) for z in("detain","held","oblige","ban","tenure","sentence","acquit","guilt")))
    ch={f"{nm(a)}->{nm(b)}":(v,rg(s,a,b)) for (a,b),v in before.items() if rg(s,a,b)!=v}
    print(acc[-3:],k,det,deg[1:] if len(deg)>1 else deg,"held:",held,"\n     claims naming a sentence:",told,"\n     regard:",ch)
for k in (0,1,2,5): run(S,k)
print("control: no determine"); run(S,0,det=False)
print("accused is no kin of the judge (Yrsa)")
for k in (0,1,2,5): run("p_npc_003",k)

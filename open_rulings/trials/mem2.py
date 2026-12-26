"""What fills a named person's memory after one season. State = how a thing stands (newer replaces older). Deed = something that happened (nothing replaces it). Args: seed"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import simlib as S
from collections import Counter
from engine.season.data.verbs import VERB_TABLE
kinds=set()
for r_ in VERB_TABLE.values(): kinds|=set(r_.emits)|set(getattr(r_,'emits_on_refusal',()) or ())
r=S.Run(int(sys.argv[1])); w=r.w; d=r.season(); print(d["hash"][:8])
C=Counter(); old=Counter(); near=Counter(); told=Counter()
for p in w.persons.values():
    if p.is_cohort: continue
    mine={p.id}|{t.object for t in p.tenures if t.live}|{t.subject for t in w.tenures if t.live and t.object==p.id}
    mine|={s[0] for s in p.stance} if p.stance and not isinstance(p.stance,dict) else set(p.stance or ())
    last={}
    for i,c in enumerate(p.ledger): last[(c.subject,c.predicate)]=i
    for i,c in enumerate(p.ledger):
        k=c.predicate; typ="deed" if k in kinds or k=="seen" or "." in k else "state"
        C[typ]+=1; old[typ]+= last[(c.subject,k)]!=i
        if typ=="deed":
            who={c.subject,getattr(c,"doer",None),getattr(c.value,"who",None) if k=="seen" else None}
            near["touches them or someone or something they are tied to"]+=bool(who&mine); near["touches nobody and nothing they are tied to"]+=not(who&mine)
n=sum(C.values()); print("all",n,dict(C),"state with newer word",old["state"],round(100*old["state"]/n,1),"% of all"); print({k:(v,round(100*v/n)) for k,v in near.items()})

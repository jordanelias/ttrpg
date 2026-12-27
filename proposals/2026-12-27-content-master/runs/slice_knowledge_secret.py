import sys, io, contextlib
sys.path.insert(0,'proposals/2026-12-27-content-master/runs')
from probe import *
from engine.season.queries import person_q as PQ
from engine.season.queries.world_q import LedgerReader
w=BASE; fx=w.fixtures
H="p_npc_021"  # Cardinal (holds charter_himmelenger)
T="p_npc_003"  # Yrsa
L="p_npc_050"
p=w.persons[H]
def newc(cid,holder,subj,pred,val,chain=(),src="firsthand",when=None):
    return Claim(cid,holder,subj,pred,val,w.tick if when is None else when,src,100,"own",**({"chain":chain} if chain else {}))
base=PQ.regard(p,T,fx)
def with_claim(c):
    p.ledger.append(c); r=(PQ.regard(p,T,fx), PQ.proof_kind(c), PQ.charge_offence(p.ledger,T,PQ.Said(c.subject,c.predicate,c.value,100) if hasattr(PQ,'Said') else None)); p.ledger.remove(c); return r
for pred,val in [("dealt_with_smugglers",True),("teaches_forbidden_schooling",True),("fathered_a_child_in_secret",True),("person.died",True),("record.forged",True),("tenure.opened",True)]:
    c=newc("sx",H,T,pred,val)
    print(pred,"regard",round(base,3),"->",with_claim(c))
# disputed history: the Cardinal holds the Church account; the southern account is then told to him once
def belief():
    cs=[c for c in p.ledger if c.subject=="r_valoria" and c.predicate=="calamity_blamed_on"]
    return [(c.value,c.when,c.chain) for c in cs], LedgerReader(p.ledger, weigh=PQ.ledger_weigh(p,fx,tick=w.tick), tick=w.tick) if False else None
cs=[c for c in p.ledger if c.subject=="r_valoria" and c.predicate=="calamity_blamed_on"]
print("holds",[(c.value,c.when,c.chain,c.source) for c in cs])
import inspect
print(inspect.signature(PQ.said_of), inspect.signature(PQ.ledger_weigh))
def says():
    return PQ.said_of(p.ledger,"r_valoria",fx,p,tick=w.tick,weigh=PQ.ledger_weigh(p,fx,w.tick)).value if True else None
def says_pred():
    pool=[c for c in p.ledger if c.subject=="r_valoria" and c.predicate=="calamity_blamed_on"]
    s=PQ.said_of(pool,"r_valoria",fx,p,tick=w.tick,weigh=PQ.ledger_weigh(p,fx,w.tick)); return s.value
print("before", says_pred())
for who in (T,L):
    c=Claim("tx",H,"r_valoria","calamity_blamed_on","the_whole_peninsula_that_wove_it",w.tick,"told_by",100,"own",chain=(who,))
    p.ledger.append(c); print("after one telling from",w.persons[who].name,"regard",round(PQ.regard(p,who,fx),2),"->",says_pred()); p.ledger.remove(c)
print("--- many tellers")
others=[x for x in w.persons if x not in (H,)][:12]
for n,who in enumerate(others):
    p.ledger.append(Claim(f"tm{n}",H,"r_valoria","calamity_blamed_on","the_whole_peninsula_that_wove_it",w.tick+2,"told_by",100,"own",chain=(who,)))
cs=[c for c in p.ledger if c.subject=="r_valoria" and c.predicate=="calamity_blamed_on"]
print("after 12 newer tellings:", PQ.said_of(cs,"r_valoria",fx,p,tick=w.tick+2,weigh=PQ.ledger_weigh(p,fx,w.tick+2)).value, "| conviction", p.conviction)
del p.ledger[-len(others):]
print("--- threshold")
for k in (1,2,3,4,5,8):
    add=[Claim(f"tk{n}",H,"r_valoria","calamity_blamed_on","the_whole_peninsula_that_wove_it",w.tick,"told_by",100,"own",chain=(who,)) for n,who in enumerate(others[:k])]
    p.ledger.extend(add)
    cs=[c for c in p.ledger if c.subject=="r_valoria" and c.predicate=="calamity_blamed_on"]
    print(k,PQ.said_of(cs,"r_valoria",fx,p,tick=w.tick,weigh=PQ.ledger_weigh(p,fx,w.tick)).value)
    del p.ledger[-k:]

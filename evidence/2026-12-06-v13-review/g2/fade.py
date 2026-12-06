"""EXECUTES: does judged/told regard fade with age, and does it grow with repeated copies of ONE deed? (tiny_world, hand-planted claims)"""
import sys
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.harness import probes as P
from engine.season.state.carriers import Claim
from engine.season.state.ledgers import present_confidence
from engine.season.queries.person_q import regard_parts, grievance_against, holds_dispute
from engine.season.data import verbs as V
A,B,T="p_mid","p_low","p_hi"
print('record.forged is deed kind:', 'record.forged' in V.DEED_KINDS)
def world(pursuits):
    w=P.tiny_world(); p=w.persons[A]; p.pursuits=dict(pursuits); p.ledger=[c for c in p.ledger if c.subject!=B]
    return w,p
for purs in ({'justice':3},{'wealth':3},{}):
    w,p=world(purs); fx=w.fixtures
    base=regard_parts(p,B,fx)
    p.ledger.append(Claim('d0',A,B,'record.forged',True,0,'firsthand',100,'own'))
    rows=[]
    for tick in (0,4,10,20,40):
        w.tick=tick
        rp=regard_parts(p,B,fx)
        rows.append((tick, present_confidence(100,0,tick,fx.claim_decay()), round(rp.judged,3)))
    print(purs,'baseline',tuple(round(x,3) for x in base),'| (tick, deed present conf, judged):',rows)
# multiplicity of one deed
w,p=world({'justice':3}); fx=w.fixtures
p.ledger.append(Claim('d0',A,B,'record.forged',True,0,'firsthand',100,'own'))
for k in (0,1,5,20):
    w2,p2=world({'justice':3})
    p2.ledger.append(Claim('d0',A,B,'record.forged',True,0,'firsthand',100,'own'))
    for i in range(k): p2.ledger.append(Claim(f't{i}',A,B,'record.forged',True,i%3,'told_by',80,'own',chain=(T,)))
    rp=regard_parts(p2,B,w2.fixtures); g=grievance_against(p2,B,w2.fixtures)
    print(f'told copies {k:2d}: judged {rp.judged:.3f} told {rp.told:.3f} regard {sum(rp):.3f} | grievance.deeds {g.deeds:.3f} holds_dispute {holds_dispute(p2,B)}')
for k in (1,2,5):
    w2,p2=world({'justice':3})
    for i in range(k): p2.ledger.append(Claim(f'f{i}',A,B,'record.forged',True,0,'firsthand',100,'own'))
    rp=regard_parts(p2,B,w2.fixtures); g=grievance_against(p2,B,w2.fixtures)
    print(f'firsthand copies of one deed {k}: judged {rp.judged:.3f} | grievance.deeds {g.deeds:.3f}')

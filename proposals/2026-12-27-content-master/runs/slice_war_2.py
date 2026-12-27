import sys; sys.path.insert(0,'proposals/2026-12-27-content-master/runs')
from probe import *
from engine.season.state.ledgers import present_confidence
d=BASE.fixtures.claim_decay()
cs=[(p.id,c) for p in BASE.persons.values() for c in p.ledger if c.predicate in ('calamity_blamed_on','conquest_was')]
print('seeded history claims',len(cs),'conf',{c.confidence for _,c in cs},'when',{c.when for _,c in cs},'tick',BASE.tick)
for t in (0,4,12,20):
    print('after',t,'seasons: still held above 0:',sum(present_confidence(c.confidence,c.when,BASE.tick+t,d)>0 for _,c in cs))

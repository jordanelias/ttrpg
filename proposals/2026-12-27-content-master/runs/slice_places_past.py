from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.queries.world_q import home_of
w=build_realm(0)
h=home_of(w)
past=[(i,k) for i,p in w.persons.items() for k in p.ledger if k.predicate in ('toll_raised','ford_drownings','calamity_blamed_on','dry_harvest','einhir_family_taken')]
print('holders',len(past), Counter(k.predicate for _,k in past))
# who at Goldenfurt holds the town's past
res=[i for i in w.persons if str(h.get(i,'')).find('s_006')>=0]
print('at s_006',len(res),[(i,w.persons[i].name,[k.predicate for k in w.persons[i].ledger if k.predicate in('toll_raised','ford_drownings')]) for i in res])
from engine.season.harness import chronicle

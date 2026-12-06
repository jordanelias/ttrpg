import sys, collections
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.harness import probes as P
from engine.season.decision.options import standing_of
from engine.season.queries.person_q import PERSON_PREDICATES
seed=int(sys.argv[1]); seasons=int(sys.argv[2])
w=build_realm(seed, None)
d=SeasonDriver(w)
ch=P.chooser(w, verbs=resolvable_verbs())
for _ in range(seasons):
    d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
scale=w.fixtures.get("condition_scale")
vals=collections.Counter()
npred=0
for pid,p in w.persons.items():
    vals[standing_of(p,w.fixtures,w.tick)==scale]+=1
    npred+=sum(1 for c in p.ledger if c.predicate in PERSON_PREDICATES)
print("seed",seed,"seasons",seasons,"persons",len(w.persons),"standing==scale:",dict(vals),"ledger claims with PERSON_PREDICATES:",npred,"band_crossed events:",sum(1 for e in w.log if e.kind=="standing.band_crossed"),"scar.taken in log:",sum(1 for e in w.log if e.kind=="scar.taken"), "person.individuated:",sum(1 for e in w.log if e.kind=="person.individuated"))

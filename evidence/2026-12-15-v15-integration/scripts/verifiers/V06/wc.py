import sys, collections
sys.path.insert(0, "/home/user/ttrpg")
from engine.season.data.fixtures import DEFAULT_FIXTURES as B
from engine.season.harness import scarce as S
w = S.governed(0, B.sweep("famine_loss",250))
print("start weights", [(p.id,p.weight,p.body) for p in w.persons.values() if p.is_cohort])
r = S.run(6, w=w, name_the_question=False)
c = collections.Counter(e.kind for e in w.log)
print({k:c[k] for k in ("weight.changed","body.changed","person.died","transfer.made")})
print([(p.id,p.body,p.weight) for p in w.persons.values() if p.is_cohort])

import sys
sys.path.insert(0, "/home/user/ttrpg")
from engine.season.data.fixtures import DEFAULT_FIXTURES as B
from engine.season.harness import scarce as S
for label, fx in (("shipped famine_loss 0", B), ("famine_loss 250", B.sweep("famine_loss",250))):
    w = S.governed(0, fx); r = S.run(6, w=w, name_the_question=False)
    print("==", label)
    for e in w.log:
        if e.kind in ("person.died","weight.changed","body.changed","transfer.made","transfer.refused","migrate.made","travel.blocked","stores.changed") and (e.kind!="stores.changed"):
            print("  tick", getattr(e,"tick",None), e.kind, getattr(e,"subject",None), getattr(e,"actor",None))
    for a in []: pass
    print("  transfers resolved:", [(s['tick'], t['actor'], {k:v for k,v in t.items() if k in ('to','from','kind','amount','outcome')}) for s in r['seasons'] for t in s['transfers']])
    print("  pop:", [(p.id,p.body,p.weight) for p in w.persons.values() if p.is_cohort])

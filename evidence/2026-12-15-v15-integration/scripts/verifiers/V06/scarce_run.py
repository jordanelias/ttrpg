import sys, collections
sys.path.insert(0, "/home/user/ttrpg")
from engine.season.data.fixtures import DEFAULT_FIXTURES
from engine.season.harness import scarce
S = scarce
def go(label, fx, named, seasons=5, builder="governed"):
    w = getattr(S, builder)(0, fx)
    r = S.run(seasons, w=w, name_the_question=named)
    k = r["kinds"]
    coh = [p for p in w.persons.values() if p.is_cohort]
    print(f"{label:34s} transfers {sum(len(s['transfers']) for s in r['seasons'])} made {k.get('transfer.made',0)} refused {k.get('transfer.refused',0)} "
          f"died {k.get('person.died',0)} weight.changed {k.get('weight.changed',0)} body.changed {k.get('body.changed',0)} "
          f"cohort(body,weight) {[(p.id,p.body,p.weight) for p in coh]} alive {[p.id for p in coh if p.id in w.persons]}")
    for s in r["seasons"]:
        print("    tick", s["tick"], "demanded", s["demanded"], "delivered", s["delivered"], "hungry stores", s["stores"].get(S.HUNGRY), "granary", s["stores"].get(S.GRANARY), "transfers", [(t['actor'], t['outcome'], t.get('amount')) for t in s['transfers']])
base = DEFAULT_FIXTURES
go("shipped, question not named", base, False)
go("shipped, question named (probe)", base, True)
go("famine_loss 250, not named", base.sweep("famine_loss",250), False)

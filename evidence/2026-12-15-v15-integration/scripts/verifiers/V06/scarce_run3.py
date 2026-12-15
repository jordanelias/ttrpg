import sys
sys.path.insert(0, "/home/user/ttrpg")
from engine.season.harness import scarce as S
for named in (True, False):
    r = S.run(4, name_the_question=named)
    k = r["kinds"]
    print("build() named" if named else "build() unnamed", "transfer.made", k.get("transfer.made",0), "refused", k.get("transfer.refused",0), "died", k.get("person.died",0))
    for s in r["seasons"]:
        print("   tick", s["tick"], "delivered", s["delivered"], "hungry", s["stores"][S.HUNGRY], "granary", s["stores"][S.GRANARY], [(t['outcome'], t.get('amount'), t.get('kind')) for t in s['transfers']])

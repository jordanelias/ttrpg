import sys
sys.path.insert(0,"/home/user/ttrpg")
from collections import Counter
from engine.season.harness import scarce
for named in (False, True):
    r = scarce.run(4, 0, name_the_question=named)
    w = r["world"]
    print("== named", named)
    for s in r["seasons"]:
        print(" tick", s["tick"], "demanded", s["demanded"], "delivered", s["delivered"], "transfers", len(s["transfers"]), "shortfalls", len(s["shortfalls"]))
    ks = r["kinds"]
    print(" kinds:", {k:v for k,v in ks.items()})
    # acts by the cohort
    print(" persons:", {pid:(p.weight if hasattr(p,'weight') else None) for pid,p in w.persons.items()})

import sys, time, json
sys.path.insert(0, "/home/user/ttrpg")
from engine.season.harness import scarce as S
from collections import Counter
t=time.time()
for named in (True, False):
    for holds in (True, False):
        w = S.build(0, steward_holds=holds)
        r = S.run(seasons=3, seed=0, w=w, name_the_question=named)
        print(f"== named={named} steward_holds={holds} hash={r['hash']}")
        for s in r["seasons"]:
            print("  t", s["tick"], "dem", s["demanded"], "del", s["delivered"], "asked", s["asked"], "short", s["shortfalls"],
                  "transfers", [(x["actor"], x.get("to"), x.get("kind"), x.get("amount"), x["outcome"], x["claim_sourced"]) for x in s["transfers"]], "stores", s["stores"])
        k = r["kinds"]
        print("  kinds:", {x:k[x] for x in k if any(s in x for s in ("transfer","migrate","travel","died","body","stores","residence"))})
        p = r["world"].persons
        print("  populace alive", S.POPULACE in p, "body", p[S.POPULACE].body if S.POPULACE in p else None)
print("secs", round(time.time()-t,1))

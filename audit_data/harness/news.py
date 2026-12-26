"""news.py -- what the seat was told at a stop. python news.py GAMEDIR N [predicate regex]"""
import json, sys, re
m = json.load(open(f"{sys.argv[1]}/stop_{int(sys.argv[2]):02d}.json"))
pat = sys.argv[3] if len(sys.argv) > 3 else "."
skip = re.compile(r"^(seen|self:|exists:)")
for a in m["account"]:
    c = a["claim"]
    if re.search(pat, c["predicate"]) and (pat != "." or not skip.match(c["predicate"])):
        print(str(c["subject"])[:80], "|", c["predicate"], "|", json.dumps(c["value"], ensure_ascii=False)[:230], "|", c["source"], "| by", c.get("doer"), "| own" if a.get("own") else "", "| was " + str(a["prior"]["value"])[:40] if a.get("prior") else "")

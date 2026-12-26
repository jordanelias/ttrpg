"""cov.py -- the offers of one verb at one stop, folded by who and what form. python cov.py GAMEDIR N verb"""
import json, sys, re, collections
g, n, v = sys.argv[1], int(sys.argv[2]), sys.argv[3]
m = json.load(open(f"{g}/stop_{n:02d}.json"))
d = collections.defaultdict(dict)
for r in m["rows"]:
    if r["verb"] != v: continue
    to = re.search(r" to=(.+?)(?= (?:form|via|said|effort|kind|questioning|on|dest|site)=|$)", r["text"])
    f = re.search(r"form=(\w+)", r["text"]); via = re.search(r"via=(.+)$", r["text"])
    d[((r["subject"] or "")[:70], to.group(1)[:50] if to else None)][(f.group(1) if f else "-", (via.group(1)[:22] if via else ""))] = r["i"]
for k, x in d.items():
    print(k[0], "| to", k[1], "|", " ".join(f"{a}{'/'+b if b else ''}:{i}" for (a, b), i in x.items())[:600])

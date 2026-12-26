"""look.py -- read one stop of a hand-played seat. python look.py GAMEDIR N [verb,verb|-] [text filter] [max]"""
import json, sys, collections, re
g, n = sys.argv[1], int(sys.argv[2])
m = json.load(open(f"{g}/stop_{n:02d}.json"))
verbs = sys.argv[3].split(",") if len(sys.argv) > 3 and sys.argv[3] != "-" else None
pat = sys.argv[4] if len(sys.argv) > 4 else None
mx = int(sys.argv[5]) if len(sys.argv) > 5 else 60
rows = m["rows"]
if verbs is None and pat is None:
    s = m["stretch"]; sit = m["situation"]
    print(f"== season {s['season']+1} stretch {s['stretch']}/{s['of']} days {s['days']}  body {sit['body']} budget {sit['budget']}")
    print("WHY", json.dumps(m["why"], ensure_ascii=False)[:1500])
    print("FATES"); [print("  -", json.dumps(f, ensure_ascii=False)[:500]) for f in m["fates"]]
    print("CALENDAR"); [print("  -", json.dumps(f, ensure_ascii=False)[:300]) for f in m["calendar"]]
    print("SENT"); [print("  -", json.dumps(f, ensure_ascii=False)[:300]) for f in m["sent"]]
    c = collections.Counter(a["claim"]["predicate"] for a in m["account"])
    print("NEWS", len(m["account"]), dict(c.most_common(60)))
    print("ASKED", len(sit["asked"]))
    for a in sit["asked"][:12]:
        q = a["question"]; print("  -", q["source"], "|", str(q["about"])[:100], "|", [str(x)[:50] for x in q["referents"]][:8])
    v = collections.Counter(r["verb"] for r in rows)
    print("ROWS", len(rows), dict(v.most_common()))
    print("ANSWERS", len(m["answers"])); [print("  ", rows[i]["i"], rows[i]["text"][:200]) for i in m["answers"][:15]]
    print("WITHHELD", len(m["withheld"])); [print("  ", json.dumps(x, ensure_ascii=False)[:200]) for x in m["withheld"][:12]]
else:
    k = 0
    for r in rows:
        if verbs and r["verb"] not in verbs: continue
        if pat and not re.search(pat, r["text"]): continue
        k += 1
        if k <= mx: print(r["i"], r["text"][:260], "| odds", None if r["odds"] is None else round(r["odds"], 2), "|", json.dumps(r["reach"], ensure_ascii=False))
    print("matching", k)

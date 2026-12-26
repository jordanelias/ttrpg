"""tally.py -- what became of every pick of a hand-played seat, by what the player was told. python tally.py GAMEDIR ..."""
import json, sys, glob, collections, os, re
tot = collections.Counter(); reasons = collections.Counter(); odds_ref = []; silent = []
for g in sys.argv[1:]:
    c = collections.Counter(); picked = {}
    stops = sorted(glob.glob(g + "/stop_*.json"))
    for f in stops:
        m = json.load(open(f)); a = json.load(open(f.replace("stop_", "answer_"))) if os.path.exists(f.replace("stop_", "answer_")) else {}
        for i in a.get("pick") or []:
            r = m["rows"][i]; picked.setdefault((r["verb"], r["subject"]), r)
        c["picks"] += len(a.get("pick") or [])
    fates = [x for f in stops[1:] for x in json.load(open(f))["fates"]]
    if os.path.exists(g + "/end.json"):
        fates += [x for v in (json.load(open(g + "/end.json")).get("fates") or {}).values() for x in v]
    last = {}
    for x in fates: last[(x["verb"], x["key"])] = x if x["fate"] != "waited" or (x["verb"], x["key"]) not in last or last[(x["verb"], x["key"])]["fate"] == "waited" else last[(x["verb"], x["key"])]
    for (v, k), x in last.items():
        out = (x.get("why") or {}).get("outcomes") or []
        kinds = [o["kind"] for o in out]
        if kinds == ["approach.refused"]: c["the other person said no"] += 1
        elif x["fate"] == "refused":
            c["turned away by a rule"] += 1; reasons.update(kinds)
            r = picked.get((v, x["about"][0] if x["about"] else None))
            if r and r["odds"] is not None: odds_ref.append((os.path.basename(g), v, x["about"][0][:40], round(r["odds"], 2), kinds))
        elif x["fate"] == "waited": c["never begun"] += 1
        elif x["fate"] == "gone": c["gone"] += 1
        elif not out: c["said to have run, nothing more said"] += 1; silent.append((os.path.basename(g), v, x["about"][0][:50] if x["about"] else ""))
        elif "travel.moved" not in kinds and all(o.get("degree") == "Failure" for o in out if o.get("degree")) and any(o.get("degree") for o in out): c["ran and lost the roll"] += 1
        else: c["ran and did something"] += 1
    print(os.path.basename(g), dict(c)); tot.update(c)
print("ALL", dict(tot)); print("refusal kinds", reasons.most_common()); print("refused though a chance was shown:"); [print("  ", x) for x in odds_ref]
print("said to have run with nothing more:"); [print("  ", x) for x in silent]

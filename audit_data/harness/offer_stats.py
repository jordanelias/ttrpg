"""offer_stats.py -- what the lists of the hand-played seats are made of. python offer_stats.py GAMEDIR ..."""
import json, sys, glob, collections, os, re
PERSON = {"tie", "interview", "train"}   # the acts the rules refuse when the other person is not there (`absent`)
for g in sys.argv[1:]:
    n = away = meet = dup = nochance = junk = gone_again = 0; sizes = []; verbs = collections.Counter(); stand = collections.Counter(); prev = set(); repeated = 0
    refused = set()
    for f in sorted(glob.glob(g + "/stop_*.json")):
        m = json.load(open(f)); rows = m["rows"]; sizes.append(len(rows)); n += len(rows)
        for x in m["fates"]:
            if x["fate"] == "refused": refused.add((x["verb"], x["about"][0] if x["about"] else None))
        seen = collections.Counter(re.sub(r" via=.*$", "", r["text"]) for r in rows); dup += sum(v - 1 for v in seen.values() if v > 1)
        for r in rows:
            verbs[r["verb"]] += 1; form, days, other, beside = r["reach"][:4]
            if r["odds"] is None: nochance += 1
            if r["verb"] in PERSON and form in ("met", "own", "small", "work"):
                meet += 1; away += not beside
            if r["verb"] in ("declare", "covenant", "commit") and ("HOLDS word" in r["text"] or (r["verb"] == "declare" and "war declared by" in r["text"])): junk += 1
        cur = {r["text"] for r in rows}; repeated += len(cur & prev); prev = cur
        gone_again += sum(1 for r in rows if (r["verb"], r["subject"]) in refused)
    print(f"{os.path.basename(g)}: stops {len(sizes)} sizes {sizes}\n   rows {n}; no chance shown {nochance/n:.0%}; same act through a second seat {dup/n:.0%}; seen word for word at the stop before {repeated/n:.0%}")
    print(f"   rows to befriend, question or teach somebody {meet}, of them with somebody who is not there {away/max(meet,1):.0%}; war, pledge or treaty about a stray remark or on a war itself {junk/n:.0%}; offered again after being refused {gone_again}")
    print("   ", verbs.most_common(8))

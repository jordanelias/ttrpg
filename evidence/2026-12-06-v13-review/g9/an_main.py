import json, sys
from collections import Counter, defaultdict
d = json.load(open(sys.argv[1]))
print("persons", d["persons"], "seats", d["seats"])
print("SEASONS", d["summ"])
# ---- budget / triage
bud = d["bud"]
for t in sorted({b["t"] for b in bud}):
    rows = [b for b in bud if b["t"] == t]
    first = {}
    for b in rows:
        if b["lap"] == 0 and b["p"] not in first:
            first[b["p"]] = b["b"]
    print(f"t{t}: choose calls {len(rows)}; budget at lap 0 distribution {sorted(Counter(first.values()).items())}")
    noq = sum(1 for b in rows if not b["q"])
    ret0 = sum(1 for b in rows if b["ret"] == 0)
    print(f"   calls with no question {noq}; calls returning nothing {ret0}; returned-scenes hist {sorted(Counter(b['ret'] for b in rows).items())}")
    sp = d["spent"][t]
    print(f"   spent per person hist {sorted(Counter(sp.values()).items())}; persons with spent 0 (absent from _spent): {d['persons'] - len(sp)}")
    # budget binding: persons whose spent == lap-0 budget, < budget
    eq = sum(1 for p, b in first.items() if sp.get(p, 0) >= min(b, 5))
    under = {p: (b, sp.get(p, 0)) for p, b in first.items() if sp.get(p, 0) < min(b, 5)}
    print(f"   spent == min(budget,5 laps): {eq}/{len(first)}; under: {len(under)} e.g. {list(under.items())[:6]}")
    over5 = {p: (b, sp.get(p, 0)) for p, b in first.items() if b > 5}
    print(f"   budget above the 5 releasable laps: {over5}")
    # did choose return more than it could release (triage pressure)?
    press = sum(1 for b in rows if b["ret"] > 1)
    print(f"   calls where choose returned >1 scene (more wanted than one lap releases): {press}/{len(rows)}")
# ---- framing
rec = d["rec"]
for t in sorted({r["t"] for r in rec}):
    R = [r for r in rec if r["t"] == t]
    srcs = Counter(r["src"] for r in R)
    mand = sum(r["mand"] for r in R)
    withst = [r for r in R if r["n_stamped"] > 0]
    cls = Counter()
    for r in R:
        for k, v in r["stamped_classes"].items():
            cls[k] += v
    print(f"t{t}: watched rankings {len(R)}; sources {dict(srcs)}; mandatory {mand}; with stamped occasions {len(withst)}; stamped ids by class (summed) {dict(cls)}")
    print(f"   mean stamped per ranking {sum(r['n_stamped'] for r in R)/len(R):.1f}; mean plain referents {sum(r['n_plain'] for r in R)/len(R):.1f}; mean candidates {sum(r['n'] for r in R)/len(R):.1f}")
    # chosen-where vs candidate share
    agg_c = Counter(); agg_ch = Counter(); n = 0
    by_cls_c = Counter(); by_cls_ch = Counter()
    for r in R:
        if not r["chosen"] or r["n"] == 0:
            continue
        n += 1
        tot = sum(r["cand_where"].values())
        for k, v in r["cand_where"].items():
            agg_c[k.split(":")[0]] += v / tot
            by_cls_c[k] += v / tot
        agg_ch[r["chosen"][2].split(":")[0]] += 1
        by_cls_ch[r["chosen"][2]] += 1
    print(f"   n={n}: chosen share vs mean candidate share, by where the candidate's subject/operands sit:")
    for k in sorted(set(agg_c) | set(agg_ch)):
        print(f"     {k:10s} chosen {agg_ch[k]/n:.2%}  candidates {agg_c[k]/n:.2%}")
    for k in sorted(set(by_cls_c) | set(by_cls_ch)):
        if k.startswith("stamped"):
            print(f"     {k:28s} chosen {by_cls_ch[k]/n:.2%}  candidates {by_cls_c[k]/n:.2%}")
    zero_top = sum(1 for r in R if r["top_score"] == 0)
    nonrank0 = sum(1 for r in R if r["chosen_rank"] not in (0, None))
    print(f"   rankings whose top score is exactly 0: {zero_top}; chosen not the rank-0 candidate: {nonrank0}/{len(R)}")
    vchosen = Counter(r["chosen"][0] for r in R if r["chosen"] and r["chosen"][2].startswith("stamped"))
    print(f"   verbs chosen on a stamped occasion: {vchosen.most_common(10)}")
# ---- interface
print("INTERFACE")
for row in d["iface"]:
    if row.get("lap") == 0 or "err" in row:
        print(json.dumps(row)[:1600])
# ---- instruments
print("NULL SCENES", {k: v for k, v in d["null_scenes"].items() if k in ("total", "null", "by_season", "pooled")} if isinstance(d["null_scenes"], dict) else d["null_scenes"])
print("null_scenes keys", list(d["null_scenes"].keys()) if isinstance(d["null_scenes"], dict) else None)
print("consequence acts", d["n_cons"], "depth hist (all acts)", sorted((int(k), v) for k, v in d["depth_hist"].items()))
print("chain_all len", len(d["chain_all"]), "chain_cons len", len(d["chain_cons"]))
print("CCHAINS", json.dumps(d["cchains"])[:2000])
print("MOVED vs nobody-acts", d["moved"])
print("TERMINALS played", d["term"]); print("TERMINALS null", d["term0"])
print("NULL-ARM event kinds", d["null_ev"])
print("RENDER (consequence acts)\n", d["render_cons"][:4000])

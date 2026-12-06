"""Cross-seed horizon tables from g10 run dirs. usage: python final.py"""
import json, glob, os, re
from collections import Counter

D = "/tmp/claude-0/s/820534643000/scratchpad/g10"
RUNS = {"s0": f"{D}/lite_s0", "s1": f"{D}/lite_s1", "s2": f"{D}/lite_s2"}
EIGHTEEN = ["arrest", "confer", "convene", "dispatch", "establish", "evade / defy", "fight", "forgive", "found", "march",
            "move", "requisition", "restore", "retain", "revoke", "sabotage", "succeed", "work"]


def rows(d):
    if not os.path.exists(f"{d}/seasons.jsonl"):
        return None, []
    a = [json.loads(l) for l in open(f"{d}/seasons.jsonl")]
    return next((r for r in a if r["season"] == 0), None), [r for r in a if r["season"] > 0]


print("## DETERMINISM (season-end content hash, first 12 hex)")
plain = [json.loads(l) for l in open(f"{D}/plain_s0_h12345/seasons.jsonl")] if os.path.exists(f"{D}/plain_s0_h12345/seasons.jsonl") else []
_, l0 = rows(RUNS["s0"])
others = {"smoke(inst,h0)": rows(f"{D}/smoke")[1], "abort2 inst_s0(h0)": rows(f"{D}/aborted2/inst_s0")[1]}
for p in plain:
    k = p["season"]
    a = next((r["hash"] for r in l0 if r["season"] == k), None)
    extra = {n: next((r["hash"][:12] for r in rs if r["season"] == k), "-") for n, rs in others.items()}
    print(f"  season {k}: plain(h12345) {p['hash'][:12]} chash-equal {p['hash'] == p['chash']} | lite_s0(h0) {a[:12] if a else '-'} "
          f"| equal {a == p['hash'] if a else 'n/a'} | {extra}")
for s in ("s1", "s2"):
    _, new = rows(RUNS[s])
    _, old = rows(f"{D}/aborted2/lite_{s}")
    for r in old:
        m = next((x for x in new if x["season"] == r["season"]), None)
        if m:
            print(f"  {s} season {r['season']}: aborted2 {r['hash'][:12]} vs R4 {m['hash'][:12]} equal {r['hash'] == m['hash']}")

for s, d in RUNS.items():
    r0, rs = rows(d)
    if not rs:
        continue
    print(f"\n## SEED {s[1]} — {len(rs)} seasons")
    print("  season | cpu_s wall_s | events log | fold attempts | persons cohort_w | deaths | seats held/vacant chg | grain salt ore | claims claims/person | top fold verb share | distinct fold verbs")
    g0 = r0["stores_total"]
    print(f"  build  | | | | {r0['persons']} {r0['census'].get('cohort_weight')} | | {r0['seats_held']}/{r0['offices']-r0['seats_held']} | "
          f"{g0.get('grain')} {g0.get('salt')} {g0.get('ore')} | {r0['claims_total']} {r0['claims_total']/r0['persons']:.0f} |")
    for r in rs:
        mix = r["fold_mix"]; tot = sum(mix.values()) or 1
        tv, tn = max(mix.items(), key=lambda kv: kv[1]) if mix else ("-", 0)
        st = r["stores_total"]
        print(f"  {r['season']:>6} | {r['cpu_s']:>6} {r['wall_s']:>6} | {r['events']:>6} {r['log_len']:>7} | {sum(mix.values()):>4} {sum(r['attempt_mix'].values()):>4} | "
              f"{r['persons']} {r['census'].get('cohort_weight')} | {r['deaths']} | {r['seats_held']}/{len(r['vacant'])} {r['seat_changes']} | "
              f"{st.get('grain')} {st.get('salt')} {st.get('ore')} | {r['claims_total']} {r['claims_total']/max(1,r['persons']):.0f} | {tv} {tn/tot:.2f} | {len(mix)}")
    print("  hunger bands by season:", [(r["season"], r["census"].get("hunger_by_settlement")) for r in rs])
    print("  eaters_short by season:", [r["census"].get("eaters_short") for r in rs])
    print("  settlement_motion last:", rs[-1]["census"].get("settlement_motion"))
    print("  tenures live build -> last:", r0["tenures_live"], "->", rs[-1]["tenures_live"])
    print("  removed:", [(r["season"], r["removed"]) for r in rs if r["removed"]], " added:", [(r["season"], r["added"]) for r in rs if r["added"]])
    print("  vacant by season:", [(r["season"], r["vacant"]) for r in rs if r["vacant"]])
    e18 = Counter()
    for r in rs:
        for v in EIGHTEEN:
            if r["attempt_mix"].get(v):
                e18[(v, r["season"])] += r["attempt_mix"][v]
    print("  the 18 'formed, never attempted at 4 seasons' verbs, attempts (verb, season): n ->", dict(sorted(e18.items())))
    kinds = Counter()
    for r in rs:
        kinds.update(r["kinds"])
    interest = ["person.died", "tenure.closed", "petition.filed", "petition.carried", "march.declared", "field.won", "field.lost",
                "field.drawn", "challenge.issued", "accept.declared", "duel.yielded", "plot.laid", "plot.joined", "case.opened",
                "dispensation.issued", "compliance.given", "covenant.offered", "covenant.accepted", "travel.moved", "transfer.made",
                "succession.claimed", "succession.contested", "appointment.resisted", "argument.won", "news.told", "claim.deposited"]
    print("  per-season counts:")
    for k in interest:
        ser = [r["kinds"].get(k, 0) for r in rs]
        if any(ser):
            print(f"    {k:<22} {ser} total {sum(ser)}")
    print("  kinds first seen after season 4:", sorted({k for r in rs if r["season"] > 4 for k in r["kinds"]} - {k for r in rs if r["season"] <= 4 for k in r["kinds"]}))
    for f in sorted(glob.glob(f"{d}/strife_*.txt"), key=lambda p: int(re.findall(r"_(\d+)\.txt", p)[0])):
        t = open(f).read().splitlines()
        k = re.findall(r"_(\d+)\.txt", f)[0]
        tally = t[2] if len(t) > 2 else ""
        nonzero = [l.split()[0] + ":" + l.split()[-6 if 'NONE' not in l else -6] for l in t[5:45] if len(l.split()) > 6 and l[:4].strip() and re.match(r"^[A-Z]{2}\s", l)]
        obs = []
        for l in t[5:45]:
            m = re.match(r"^([A-Z]{2})\s+(.{24})\s+(\S+)\s+(\d+)", l)
            if m and int(m.group(4)) > 0:
                obs.append(f"{m.group(1)} {m.group(3)} {m.group(4)}")
        strands = [l for l in t if l.startswith("STRANDS") or "concluded" in l and "of" in l and l.startswith("  concluded") or l.startswith("    ") and " moves " in l and "opening" in l]
        print(f"  strife@{k}: {tally} | n>0: {obs}")
        for l in strands[:8]:
            print(f"      {l[:170]}")
        for l in t:
            if "adjacent" in l or "PT->PT" in l or "leave and rejoin" in l or "strands that leave" in l or "study's own" in l:
                print(f"      {l.strip()[:200]}")
        pairs = [l.strip() for l in t if re.match(r"^\s+[A-Z]{2}->[A-Z]{2}", l)]
        print(f"      top pairs: {pairs[:4]}")
        links = [l.strip() for l in t if re.match(r"^\s+[A-Z]{2}(-[AR])?>[A-Z]{2}", l)]
        print(f"      links observed>0: {[x for x in links if not re.search(r'observed\s+0 ', x)]}")
    for f in sorted(glob.glob(f"{d}/chronicle_*.txt"), key=lambda p: int(re.findall(r"_(\d+)\.txt", p)[0])):
        k = re.findall(r"_(\d+)\.txt", f)[0]
        t = open(f).read().splitlines()
        head = t[0] if t else ""
        ch = [l for l in t if l.startswith("chains seed")]
        sb = [l for l in t if l.startswith("storybar")]
        print(f"  chronicle@{k}: {head[:150]}")
        for l in ch:
            print(f"      {l}")
        for l in sb:
            j = json.loads(l.split(": ", 1)[1])
            print(f"      {l.split(':')[0][:40]}: acts {j['acts']} cross_share {j['cross_share']:.3f} depth {j['depth']}")
    for f in sorted(glob.glob(f"{d}/soak_*.txt"), key=lambda p: int(re.findall(r"_(\d+)\.txt", p)[0]))[-1:]:
        print("  " + open(f).read().replace("\n", "\n  "))

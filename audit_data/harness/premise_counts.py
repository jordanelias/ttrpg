"""premise_counts.py -- the counts premises.md quotes, read from runs/. PYTHONHASHSEED=0 python harness/premise_counts.py"""
import os, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import simlib as S, render as R, analyze as A

rs = A.runs(A.LONG)
c = collections.Counter(); lag = collections.Counter(); deg = collections.Counter(); perp = collections.defaultdict(collections.Counter)
forgive = collections.Counter(); ex = collections.defaultdict(list); news = collections.Counter()
for n, ds in rs.items():
    oc = R.outcomes(ds[1:])
    names = {}
    for dg in ds[1:]:
        names.update(dg["names"])
    r = R.R(ds[-1], names)
    for aid, (a, k, o, es) in oc.items():
        c["acts"] += 1
        pr = a.get("prompt")
        if pr:
            who = pr[2]
            if who and who != a["actor"]:
                c["prompted by another person"] += 1
                if len(ex["cross"]) < 6 and pr[3] not in ("forge",):
                    ex["cross"].append(f"[{n} s{k}] {r.cause(pr)} → {r.act(a)} ({o})")
            elif who:
                c["prompted by own act"] += 1
            else:
                c["prompted by an event with no person"] += 1
        perp[a["actor"]][a["verb"]] += 1
        if a["verb"] == "forgive":
            forgive[o] += 1
            for e in es:
                if e["kind"] == "stance.moved" and len(ex["forgive"]) < 4:
                    ex["forgive"].append(f"[{n} s{k}] " + r.line(e, {aid: a}, why=False))
        if a["verb"] in ("open_case", "petition", "arrest", "challenge", "fight", "kill"):
            sub = a.get("subject")
    for dg in ds[1:]:
        acts = dg["acts"]
        sc = dg["scenes"]
        for s in sc:
            c["deliberations"] += 1
            if s["q_source"] == "claim_landed":
                c["deliberations asked by a claim that landed"] += 1
                q = s.get("q_claim")
                if q and q[4] and q[4] != s["actor"]:
                    c["...about another person's deed"] += 1
        for e in dg["events"]:
            if e["degree"]:
                deg[e["degree"]] += 1
            if e["kind"] in ("travel.moved", "army.arrived") and e["act"] in acts:
                a = acts[e["act"]]
                if a["day"]:
                    lag[min(e["day"] - a["day"], 30)] += 1
print("acts", dict(c))
print("travel: days between the act and the arrival", dict(sorted(lag.items())))
print("degrees", dict(deg))
print("forgive outcomes", dict(forgive))
for k, v in ex.items():
    print(k); print("\n".join(v))
# same verbs by different people
top = sorted(perp.items(), key=lambda kv: -sum(kv[1].values()))
print("people who acted", len(perp), "; the ten most active:", [(S.Namer and k, sum(v.values()), v.most_common(2)) for k, v in top[:10]])
nm = rs["seed0"][-1]["names"]
for pid in ("p_npc_020", "p_npc_052", "p_npc_050", "p_npc_021", "p_npc_088", "p_npc_035", "p_npc_089"):
    print(nm.get(pid), sum(perp[pid].values()), perp[pid].most_common(6))

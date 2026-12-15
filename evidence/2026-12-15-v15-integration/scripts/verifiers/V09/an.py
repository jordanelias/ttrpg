import json, random, math
from collections import Counter
D = json.load(open("/tmp/claude-0/s/289966943522/scratchpad/verify/scratch/V09/watch_s0_1.json"))
rows = D["rows"]; tau0 = D["tau"]
print("hash", D["hash"], "tau", tau0, "deliberations", len(rows), "resolved acts", len(D["resolved"]))
rc = Counter(v for _, v in D["resolved"]); n = sum(rc.values())
print("resolved acts by verb (top 8):", [(k, v, round(100*v/n,1)) for k, v in rc.most_common(8)], "distinct verbs", len(rc))
# picks
pk = Counter(r["pick"][0] for r in rows if r["pick"]); N = sum(pk.values())
print("deliberation top picks:", [(k, v, round(100*v/N,1)) for k, v in pk.most_common(8)], "distinct", len(pk))
# slate composition
sizes = [len(r["c"]) for r in rows if r["c"]]
print("slate size median", sorted(sizes)[len(sizes)//2], "max", max(sizes), "empty", sum(1 for r in rows if not r["c"]))
ob = [sum(1 for c in r["c"] if c[0]=="oblige") for r in rows if r["c"]]
print("oblige candidates per slate: mean", round(sum(ob)/len(ob),1), "median", sorted(ob)[len(ob)//2], "max", max(ob))
# scores: spread
zero = 0; tied_top = 0; best_ob = []
for r in rows:
    if not r["c"]: continue
    sc = [c[2] for c in r["c"]]
    top = max(sc)
    if abs(top) < 1e-9: zero += 1
    if sum(1 for s in sc if abs(s-top) < 1e-9) > 1: tied_top += 1
    o = [c[2] for c in r["c"] if c[0]=="oblige"]
    if o: best_ob.append(max(o))
print("slates whose best score is 0:", zero, "slates with a tied top:", tied_top, "of", len(rows))
if best_ob: print("best oblige score per slate: median", sorted(best_ob)[len(best_ob)//2], "mean", round(sum(best_ob)/len(best_ob),3), "n", len(best_ob))
# how often is the pick the strict top / how often the pick's score is within 0.05 of top
strict = 0; pickTop = 0; gap=[]
for r in rows:
    if not r["c"] or not r["pick"]: continue
    sc = {(c[0], c[1]): c[2] for c in r["c"]}
    top = max(sc.values()); ptop = sc[tuple(r["pick"])]
    gap.append(top-ptop)
    if sum(1 for s in sc.values() if abs(s-top)<1e-9)==1: strict += 1
    if abs(top-ptop) < 1e-9: pickTop += 1
print("picked a top-score candidate:", pickTop, "of", len(gap), "; strict top existed:", strict)
gs = sorted(gap); print("shortfall of pick vs top: median", gs[len(gs)//2], "p90", gs[int(len(gs)*.9)], "max", gs[-1])
# counterfactual: re-sample the slate with score/tau + Gumbel (the chooser's rule, fresh noise), with/without oblige
def sim(rows, tau, drop=None, reps=60, seed=1):
    rnd = random.Random(seed); cnt = Counter(); tot = 0; top_share=0
    for r in rows:
        cs = [c for c in r["c"] if not (drop and c[0]==drop)]
        if not cs: continue
        best = max(c[2] for c in cs)
        for _ in range(reps):
            bi = max(cs, key=lambda c: c[2]/tau - math.log(-math.log(rnd.random() or 1e-300)))
            cnt[bi[0]] += 1; tot += 1; top_share += (abs(bi[2]-best)<1e-9)
    return cnt, tot, top_share/tot
for label, kw in (("as is, tau %.2f" % tau0, dict(tau=tau0)), ("oblige removed, tau %.2f" % tau0, dict(tau=tau0, drop="oblige")),
                  ("as is, tau 0.5", dict(tau=0.5)), ("oblige removed, tau 0.5", dict(tau=0.5, drop="oblige")),
                  ("as is, tau 0.01", dict(tau=0.01)), ("oblige removed, tau 0.01", dict(tau=0.01, drop="oblige"))):
    cnt, tot, ts = sim(rows, **kw)
    print(f"{label:34s} oblige {100*cnt['oblige']/tot:5.1f}% ; top verbs {[(k, round(100*v/tot,1)) for k, v in cnt.most_common(5)]} ; distinct {len(cnt)} ; P(pick has the top score) {ts:.2f}")

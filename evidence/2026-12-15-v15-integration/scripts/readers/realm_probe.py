"""S-R02/S-R03 realm probe: one seed, N seasons, chooser WATCHED never steered (decision_spread.play_season's composition).
Per season prints: R02 first-pick largest term; R03 low-slate most-copied-verb share; oblige repeats; per-lap slate change; dates."""
import sys, json, math
from collections import Counter, defaultdict
from engine.season.boot.realm import build_realm
from engine.season.harness import probes as P
from engine.season.decision import choose as CH
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.state.carriers import subject_of
from engine.season.data.verbs import opportunity_key

seed = int(sys.argv[1]); seasons = int(sys.argv[2])
w = build_realm(seed)
d = SeasonDriver(w)
rec = []          # one per deliberation
cur = {"season": 0}
def watch(p, q, ranked, terms, sampled):
    totals = [CH.score_total(t) for t in terms]
    top = max(totals) if totals else None
    first = sampled[0] if sampled else None
    idx = {id(c): i for i, c in enumerate(ranked)}
    ft = terms[idx[id(first)]] if first is not None else None
    verbs = Counter(c.verb for c in ranked)
    mc = verbs.most_common(1)[0] if verbs else (None, 0)
    rec.append(dict(season=cur["season"], lap=d.lap, pid=p.id, n=len(ranked), top=top,
                    first_verb=getattr(first, "verb", None), first_terms=ft,
                    mc_verb=mc[0], mc_n=mc[1], nverbs=len(verbs),
                    sig=tuple(sorted((c.verb, str(getattr(c, "subject", ""))) for c in ranked))[:200]))
real = P.chooser(w, verbs=resolvable_verbs(), watch=watch)
for s in range(seasons):
    cur["season"] = s
    n0 = len(d.resolved)
    d.season(real, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    print(f"season {s}: acts resolved {len(d.resolved)-n0}", flush=True)
# ---- R02: largest term of the first pick
T = CH.TERM_NAMES
for s in range(seasons):
    rs = [r for r in rec if r["season"] == s and r["first_terms"] is not None]
    big = Counter()
    pos = 0
    for r in rs:
        t = r["first_terms"]
        m = max(range(len(t)), key=lambda i: abs(t[i]))
        if abs(t[m]) <= 1e-9: big["none(all zero)"] += 1
        else: big[T[m]] += 1
    print(f"R02 season {s}: first picks {len(rs)}; largest |term|:", dict(big), flush=True)
# ---- R03 (a): slates with top <= 0.04
for s in range(seasons):
    rs = [r for r in rec if r["season"] == s and r["top"] is not None and r["top"] <= 0.04]
    allr = [r for r in rec if r["season"] == s and r["top"] is not None]
    hit = sum(1 for r in rs if r["first_verb"] == r["mc_verb"])
    print(f"R03a season {s}: deliberations {len(allr)}; slates top<=0.04: {len(rs)}; picks taken by the most-copied verb: {hit} ({(100*hit/len(rs)) if rs else float('nan'):.1f}%)", flush=True)
    # also slates whose top is exactly <=0 and mean copies
    z = [r for r in rs if r["top"] <= 1e-9]
    print(f"   of which top<=0: {len(z)}, picks by most-copied: {sum(1 for r in z if r['first_verb']==r['mc_verb'])}", flush=True)
# ---- oblige repeats: resolved acts per (actor, verb, subject) opportunity, per season
by = defaultdict(Counter)
for a in d.resolved:
    by[a.verb][(a.actor, subject_of(a))] += 1
ob = by["oblige"]
print("oblige acts total (all seasons):", sum(ob.values()), "distinct opportunities:", len(ob), "repeats:", sum(v-1 for v in ob.values()), "max per opp:", max(ob.values(), default=0), flush=True)
# per-season split via act ids is hard; resolved is cumulative: recompute from rec? use scenes by tick if available
# ---- per-lap slate change (does lap r+1 differ from lap r for the same person?)
chg = same = 0
for s in range(seasons):
    bylap = defaultdict(dict)
    for r in rec:
        if r["season"] == s: bylap[r["pid"]][r["lap"]] = r["sig"]
    for pid, laps in bylap.items():
        for l in sorted(laps):
            if l+1 in laps:
                if laps[l] == laps[l+1]: same += 1
                else: chg += 1
print(f"per-lap slate (verb,subject) signature: next lap differs {chg}, identical {same}", flush=True)
print("laps seen:", sorted(set(r['lap'] for r in rec)), "deliberations per lap:", Counter(r['lap'] for r in rec), flush=True)
print("CONTENT HASH", w.content_hash(), flush=True)
json.dump([{k: v for k, v in r.items() if k != "sig"} for r in rec], open(f"/tmp/claude-0/s/289966943522/scratchpad/scratch/rec_{seed}.json", "w"), default=str)

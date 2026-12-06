"""Pacing and escalation over O2's 4-season realm run (seed 0, shipped chooser, HEAD engine 9dd9455b7).
Reads o2w/run4_s0.json only. Prints per-season measures."""
import json, sys
from collections import Counter, defaultdict
import math
d = json.load(open(sys.argv[1]))
rec, ev, resolved = d["rec"], d["ev"], d["resolved"]
cum = [457, 972, 1484, 1872]
season_of = {}
lo = 0
for s, hi in enumerate(cum):
    for a in resolved[lo:hi]:
        season_of[a] = s
    lo = hi
# --- events by season (log order, carried season for act-less events)
cur = 0
ev_s = defaultdict(Counter)
for (eid, kind, deg, aid, verb, actor) in ev:
    if aid in season_of:
        cur = season_of[aid]
    ev_s[cur][kind] += 1
print("EVENTS PER SEASON (excl claim.deposited)")
seen = set()
for s in range(4):
    c = ev_s[s]
    new = [k for k in c if k not in seen]
    seen |= set(c)
    print(f" s{s}: events={sum(c.values())} kinds={len(c)} new_kinds={len(new)} top={c.most_common(6)}")
    print(f"      new kinds: {sorted(new)[:30]}")
# --- resolved acts per season by verb
act_verb = {}
for (eid, kind, deg, aid, verb, actor) in ev:
    if aid:
        act_verb[aid] = (verb, actor)
print("RESOLVED ACTS PER SEASON BY VERB")
for s in range(4):
    vs = Counter(act_verb[a][0] for a in resolved if season_of.get(a) == s and a in act_verb)
    tot = sum(vs.values())
    H = -sum((n / tot) * math.log2(n / tot) for n in vs.values()) if tot else 0
    print(f" s{s}: acts={tot} verbs={len(vs)} entropy={H:.2f} top={vs.most_common(8)}")
# --- repetition: first-sampled choice per deliberation
by_t = defaultdict(list)
for r in rec:
    if r["chosen"]:
        v, subj, ops = r["chosen"]
        by_t[r["t"]].append((r["p"], v, subj))
done = set()
print("REPETITION OF FIRST-SAMPLED CHOICES (same person, verb, subject done at an earlier season)")
for t in sorted(by_t):
    xs = by_t[t]
    rep = sum(1 for x in xs if x in done)
    pv_done = {(p, v) for (p, v, s) in done}
    rep_pv = sum(1 for (p, v, s) in xs if (p, v) in pv_done)
    print(f" t{t}: choices={len(xs)} distinct={len(set(xs))} repeat_exact={rep} ({rep/len(xs):.0%}) repeat_person_verb={rep_pv} ({rep_pv/len(xs):.0%})")
    done |= set(xs)
# --- escalation ladder per (actor, subject) pair
TIER = {}
for v in ("tell", "speak", "argue", "petition", "lie", "utter", "oblige", "covenant", "exchange", "transfer", "tend"):
    TIER[v] = 0
for v in ("conspire", "open_case", "accuse", "surveil", "conceal", "forge", "revoke", "issue", "evade / defy"):
    TIER[v] = 1
for v in ("challenge", "accept", "fight", "capture", "arrest", "detain", "interrogate", "kill"):
    TIER[v] = 2
for v in ("declare", "march", "seize", "raze", "muster", "levy"):
    TIER[v] = 3
pair_t = defaultdict(dict)
for t in sorted(by_t):
    for (p, v, subj) in by_t[t]:
        if v in TIER and TIER[v] >= 1 and subj:
            pair_t[(p, subj)][t] = max(pair_t[(p, subj)].get(t, -1), TIER[v])
multi = {k: v for k, v in pair_t.items() if len(v) >= 2}
rose = sum(1 for v in multi.values() if max(v[t] for t in v) > v[min(v)])
fell_or_flat = len(multi) - rose
print(f"HOSTILE PAIRS (tier>=1): {len(pair_t)}; recurring in >=2 seasons: {len(multi)}; tier rose: {rose}; flat/fell: {fell_or_flat}")
tiers_by_t = {t: Counter(TIER[v] for (p, v, s) in by_t[t] if v in TIER and TIER[v] >= 1) for t in sorted(by_t)}
print("HOSTILE CHOICES BY TIER PER SEASON", tiers_by_t)
top_pairs = sorted(multi.items(), key=lambda kv: -len(kv[1]))[:8]
for k, v in top_pairs:
    print("  pair", k, v)

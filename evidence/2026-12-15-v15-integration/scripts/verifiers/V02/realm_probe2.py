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
ARM = sys.argv[3] if len(sys.argv) > 3 else "control"
if ARM == "on":
    for k, v in (("scar_season_cap", "element"), ("scar_lean_floor", 0.2), ("scar_vindication", "on"), ("scar_weight_shift", 0.5),
                 ("confliction_weight", 0.2), ("aim_gain", 1.0), ("risk_gain", 0.5)):
        w.fixtures = w.fixtures.sweep(k, v)
print("ARM", ARM, flush=True)
d = SeasonDriver(w)
rec = []          # one per deliberation
cur = {"season": 0}
cuts = [0]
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
    cuts.append(len(d.resolved))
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
json.dump([{k: v for k, v in r.items() if k != "sig"} for r in rec], open(f"/tmp/claude-0/s/289966943522/scratchpad/verify/scratch/V02/rec_{seed}.json", "w"), default=str)

# ---- extras: scars, refusal ledger, own line, dates
from engine.season.queries import person_q as PQ
kinds = Counter(e.kind for e in w.log)
print("scar.taken", kinds.get("scar.taken", 0), "scar.healed", kinds.get("scar.healed", 0), "stance.moved", kinds.get("stance.moved", 0), "conviction.moved", kinds.get("conviction.moved", 0), "pursuit.moved", kinds.get("pursuit.moved", 0), flush=True)
mx = Counter(max(p.scar.values(), default=0) for p in w.persons.values())
print("max scar count per person (persons):", sorted(mx.items()), "n persons", len(w.persons), flush=True)
nref = sum(1 for p in w.persons.values() if any(c.predicate == "duty.refused" and c.doer == p.id and c.firsthand for c in p.ledger))
print("persons holding a firsthand own duty.refused claim:", nref, flush=True)
# refused_before > 0 pairs
from engine.season.data.verbs import VERB_TABLE
ob = VERB_TABLE["oblige"]
tick = w.tick
pairs = 0
for p in w.persons.values():
    subs = {c.subject for c in p.ledger if c.predicate == "duty.refused" and c.doer == p.id and c.firsthand}
    for s in subs:
        if PQ.refused_before(p, ob.emits_on_refusal, s, tick, w.fixtures.claim_decay()):
            pairs += 1
print("oblige: (person,seat) pairs where refused_before>0 now:", pairs, flush=True)
# own line
ev_act = d.act_of
actor_of_event = {eid: a.actor for eid, a in ev_act.items()}
ans = tot = 0
for e in w.log:
    a = ev_act.get(e.id)
    if a is None: continue
    tot += 1
    if any(actor_of_event.get(c) == a.actor and ev_act[c].id != a.id for c in (e.causes or ()) if c in ev_act):
        ans += 1
print(f"own line: events by acts {tot}; answering the actor's own earlier act {ans} ({100*ans/max(tot,1):.1f}%)", flush=True)
print("dates:", {k: (v.get("due_at"), v.get("fired"), v.get("holder")) for k, v in list(w.dates.items())[:12]}, "n", len(w.dates), "tick", w.tick, flush=True)

# ---- oblige repeats per season and retry-after-refusal share (H-943's measure)
acts = list(d.resolved)
for s in range(seasons):
    seg = acts[cuts[s]:cuts[s+1]]
    ob = Counter((a.actor, subject_of(a)) for a in seg if a.verb == "oblige")
    n = sum(ob.values()); rep = sum(v-1 for v in ob.values())
    print(f"season {s}: acts {len(seg)}, oblige {n} ({100*n/max(len(seg),1):.1f}%), distinct opportunities {len(ob)}, repeats {rep}, max per opp {max(ob.values(), default=0)}", flush=True)
    # retry after refusal: an oblige attempt followed (later, same season) by another on the same (actor, seat) where the first ended duty.refused
    ev_by_act = defaultdict(list)
    for e in w.log:
        a = d.act_of.get(e.id)
        if a is not None and a.verb == "oblige": ev_by_act[a.id].append(e.kind)
    seq = defaultdict(list)
    for a in seg:
        if a.verb == "oblige": seq[(a.actor, subject_of(a))].append(a)
    refused = followed = 0
    for key, lst in seq.items():
        for i, a in enumerate(lst):
            ks = ev_by_act.get(a.id, [])
            if any(k.startswith("duty.refused") for k in ks):
                refused += 1
                if i + 1 < len(lst): followed += 1
    print(f"   oblige refusals (duty.refused) {refused}, followed by a later attempt on the same (actor, seat) this season: {followed}", flush=True)

"""C-FAMINE f1: scarce.governed (hand-built famine precondition: a hungry town under a reeve whose seat treasury
can pay), REAL chooser + watch, N seasons. Arms: hunger_loss shipped (per_cohort) vs per_head (keeps the cohort
alive long enough for the chain to run). Reads per season: populace body/weight, stores, who holds shortfall
claims, the populace's regard toward the reeve and opinion of the governing faction, stability, and every
relief/flight/petition/force candidate offered (rank) and resolved."""
import sys, time
sys.path.insert(0, "/home/user/ttrpg")
from collections import Counter, defaultdict
from engine.season.harness import scarce as S
from engine.season.boot.chooser import chooser
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.data.requires import SHORTFALL_PREDICATE
from engine.season.queries import world_q, person_q

arm = sys.argv[1]; N = int(sys.argv[2]); weight = int(sys.argv[3]); seed = int(sys.argv[4]) if len(sys.argv) > 4 else 0
fx = S.DEFAULT_FIXTURES
if arm == "per_head": fx = fx.sweep("hunger_loss", "per_head")
w = S.governed(seed, fx)
w.persons[S.POPULACE].weight = weight
REL = ("transfer", "give", "migrate", "move", "petition", "requisition", "exchange", "seize", "march", "arrest", "fight", "tend", "evade / defy", "comply", "issue", "dispatch", "raze", "sabotage", "conspire")
log = []
def watch(p, q, ranked, terms, sampled):
    about = None
    if q is not None and q.about:
        c = next((c for c in p.ledger if c.id == q.about), None)
        about = (c.subject, str(c.predicate)) if c else q.about
    rel = [(i, c.verb, {k: v for k, v in (c.operands or {}).items() if k in ("to", "from", "subject", "amount", "kind")}) for i, c in enumerate(ranked) if c.verb in REL]
    log.append(dict(t=w.tick, pid=p.id, about=about, n=len(ranked), verbs=sorted({c.verb for c in ranked}),
                    top=[(c.verb, (c.operands or {}).get("to") or c.subject) for c in sampled[:3]], rel=rel))
d = SeasonDriver(w)
ch = chooser(w, verbs=resolvable_verbs(), watch=watch)
t0 = time.time()
print(f"ARM {arm} weight {weight} seed {seed}")
for s in range(N):
    n_log, n_res = len(w.log), len(d.resolved)
    d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    new = w.log[n_log:]
    pop = w.persons.get(S.POPULACE)
    held = {pid: sorted({(c.subject, str(c.predicate), c.value) for c in pp.ledger if str(c.predicate).startswith(SHORTFALL_PREDICATE)}) for pid, pp in w.persons.items()}
    reg = opn = stab = None
    if pop:
        reg = {who: round(person_q.regard(pop, who, w.fixtures), 3) for who in (S.REEVE, S.STEWARD, S.FAR_REEVE)}
        try: opn = round(world_q.opinion_of(w, pop, S.GOVERNING_FACTION), 3)
        except Exception as ex: opn = f"ERR {ex}"
        win=w.fixtures.get("estimate_window_seasons"); stab = person_q.stability(pop, S.HUNGRY, win); leg = {who: round(person_q.legitimacy(pop, who, win, w.fixtures.get("scar_weight_shift"), w.fixtures.get("scar_hold"), w.fixtures.get("scar_primary_mass")),3) for who in (S.REEVE,)}; stab=(stab, "legit", leg, "steward_legit_reeve", round(person_q.legitimacy(w.persons[S.STEWARD], S.REEVE, win, w.fixtures.get("scar_weight_shift"), w.fixtures.get("scar_hold"), w.fixtures.get("scar_primary_mass")),3))
    k = Counter(e.kind for e in new)
    print(f"season {s} ({time.time()-t0:.1f}s) pop body {pop.body if pop else 'DEAD'} weight {pop.weight if pop else '-'} stores hungry {w.rungs[S.HUNGRY].stores} march {w.rungs[S.MARCH].stores} granary {w.rungs[S.GRANARY].stores}")
    print(f"   kinds {dict(sorted(k.items()))}")
    print(f"   shortfall claims held: { {k2: v for k2, v in held.items() if v} }")
    print(f"   populace regard {reg} opinion({S.GOVERNING_FACTION}) {opn} stability(set_hungry) {stab}")
    for a in d.resolved[n_res:]:
        if a.verb in REL:
            out = next((e.kind for e in new if a.id in (e.causes or ())), None)
            print(f"   RESOLVED {a.actor} {a.verb} {dict(a.payload or {})} -> {out}")
by = defaultdict(list)
for r in log: by[r["pid"]].append(r)
for pid, rows in by.items():
    print(f"== {pid}: {len(rows)} deliberations")
    for r in rows:
        print(f"   t{r['t']} about {r['about']} n {r['n']} top3 {r['top']} rel {r['rel'][:10]}")
print("hash", w.content_hash()[:16])
for pid, rows in by.items():
    u = Counter(v for r in rows for v in r["verbs"])
    print(f"UNION {pid}: {dict(sorted(u.items()))}")

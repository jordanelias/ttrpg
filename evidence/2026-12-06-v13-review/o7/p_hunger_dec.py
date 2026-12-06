"""O7 probe: does hunger reach a decision input? scarce world, cohort weight 2 (survives several seasons),
shipped question rule (no override), real chooser with a watch hook. Seed 0. Variants: build (steward holds hungry) / governed (reeve seat purview)."""
import sys, time
sys.path.insert(0, "/home/user/ttrpg")
from collections import Counter, defaultdict
from engine.season.harness import scarce as S
from engine.season.boot.chooser import chooser
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.data.requires import SHORTFALL_PREDICATE
from engine.season.queries import world_q

def run(variant, seasons=6, weight=2):
    w = (S.build if variant == "build" else S.governed)(0)
    w.persons[S.POPULACE].weight = weight
    log = []
    def watch(p, q, ranked, terms, sampled):
        about = None
        if q is not None and q.about:
            c = next((c for c in p.ledger if c.id == q.about), None)
            about = (c.subject, str(c.predicate)) if c else q.about
        tr = [(i, c.verb, (c.operands or {}).get("to"), (c.operands or {}).get("amount")) for i, c in enumerate(ranked) if c.verb in ("transfer", "migrate", "move", "petition", "requisition")]
        log.append(dict(t=w.tick, pid=p.id, src=getattr(q, "source", None), about=about, n=len(ranked),
                        top=[(c.verb, c.subject) for c in sampled[:3]], rel=tr[:8]))
    d = SeasonDriver(w)
    ch = chooser(w, verbs=resolvable_verbs(), watch=watch)
    trail = []
    for _ in range(seasons):
        d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
        pop = w.persons.get(S.POPULACE)
        held = {pid: sorted({(c.subject, str(c.predicate)) for c in pp.ledger if str(c.predicate).startswith(SHORTFALL_PREDICATE)}) for pid, pp in w.persons.items()}
        trail.append((w.tick - 1, pop.body if pop else "DEAD", dict(w.rungs[S.HUNGRY].stores or {}), {k: v for k, v in held.items() if v}))
    return w, d, log, trail

for variant in ("build", "governed"):
    t = time.time()
    w, d, log, trail = run(variant)
    print(f"===== {variant}  ({time.time()-t:.1f}s) hash {w.content_hash()}")
    for row in trail: print("  season", row)
    kinds = Counter(e.kind for e in w.log)
    print("  kinds", {k: v for k, v in sorted(kinds.items()) if any(s in k for s in ("transfer", "migrate", "travel", "died", "body", "residence", "petition", "requisition"))})
    by = defaultdict(list)
    for r in log: by[r["pid"]].append(r)
    for pid, rows in by.items():
        srcs = Counter((r["src"], (r["about"][1].split(":")[0] if isinstance(r["about"], tuple) else r["about"])) for r in rows)
        print(f"  {pid}: {len(rows)} deliberations; q (source, about-stem): {dict(srcs)}")
        for r in rows[:4]:
            print("     t", r["t"], "about", r["about"], "n", r["n"], "top3", r["top"], "rel", r["rel"])
    acts = Counter((a.actor, a.verb) for a in d.resolved)
    print("  resolved acts", dict(acts))
    tr = [(a.actor, dict(a.payload or {}).get("from"), dict(a.payload or {}).get("to"), dict(a.payload or {}).get("amount")) for a in d.resolved if a.verb in ("transfer", "migrate")]
    print("  transfer/migrate payloads", tr)

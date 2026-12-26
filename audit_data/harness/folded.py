"""folded.py -- hand-built acts put straight through the engine's fold (scenarios.step), for verbs no sheet offered.
Each verb is tried with actor/object pairs from the realm as built until one passes the rules (or the tries run out).
Command (from scratchpad/sim): PYTHONHASHSEED=0 python harness/folded.py"""
import os, sys, collections, itertools
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import simlib as S, render as R
from engine.season.harness import scenarios
from engine.season.state.carriers import Act
from engine.season.queries import world_q
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver

w = build_realm(0)
d = SeasonDriver(w)
d.day = 1
N = S.Namer(); N.refresh(w)
seats = [(t.subject, t.object) for t in w.tenures if t.live and t.kind == "hold" and t.object.startswith("off_")]
where = {t.subject: t.object for t in w.tenures if t.live and t.kind == "contain"}
together = collections.defaultdict(list)
for p in w.persons:
    together[where.get(p)].append(p)
sites = list(w.sites.values())
towns = [r for r, x in w.rungs.items() if x.kind == "settlement"]
n = itertools.count()


def attempt(verb, combos, cap=400):
    kinds = collections.Counter()
    first_ok = None
    for i, (actor, payload, via) in enumerate(combos):
        if i >= cap:
            break
        a = Act(id=f"forced{next(n)}", actor=actor, verb=verb, payload=payload, **({"via": via} if via else {}))
        try:
            out = scenarios.step(w, d, a)
        except Exception as e:
            kinds[f"EXCEPTION {type(e).__name__}: {str(e)[:200]}"] += 1
            continue
        ks = tuple(e.kind for e in out)
        kinds[ks] += 1
        if not any(k.endswith((".refused", ".unauthorized", ".unlicensed", ".ineligible")) for k in ks) and first_ok is None:
            first_ok = (a, out)
            break
    print(f"\n{verb}: {sum(kinds.values())} tries; results {dict(list(kinds.most_common(6)))}")
    if first_ok:
        a, out = first_ok
        print(f"    first that passed: {N.n(a.actor)} {verb} {N.tr(str(a.payload))[:200]}" + (f" as {N.n(a.via)}" if a.via else ""))
        for e in out:
            print(f"      {e.kind} degree={e.degree} writes {N.tr(str([(c.subject, c.field) for c in e.changes]))[:300]}")
    else:
        print("    nothing passed")


def sited(p):
    h = where.get(p)
    return [s for s in sites if getattr(s, "rung", None) == h]


attempt("sabotage", ((p, {"site": s.id, "subject": s.id}, None) for p in w.persons if not w.persons[p].is_cohort for s in sited(p)))
attempt("craft", ((p, {"site": s.id, "kind": k, "amount": 1}, None) for k in ("arms_spear", "arms_sword", "coin") for p in w.persons if not w.persons[p].is_cohort for s in sited(p)))
attempt("thread_read", ((p, {"subject": q}, None) for p in w.persons for q in together[where.get(p)] if q != p))
attempt("knot", ((p, {"subject": q, "to": q}, None) for p in w.persons for q in together[where.get(p)] if q != p), cap=20)
attempt("arrest", ((a, {"subject": q, "to": q}, o) for a, o in seats for q in together[where.get(a)] if q != a), cap=1500)
print("\n(arrest again, now that a warrant has been issued on one person)")
warranted = [q for q in w.persons if any(r.kind == "dispensation" or r.kind == "warrant" for r in w.records.values() if q in str(getattr(r, "subject_matter", "")))]
attempt("arrest", ((a, {"subject": q, "to": q}, o) for a, o in seats for q in (["p_npc_041"] + warranted[:5])), cap=600)
for a, o in seats:
    for q in together[where.get(a)]:
        pass
held = [t for t in w.tenures if t.live and t.kind == "detain"]
print("\npeople in detention after the arrests:", [N.n(t.subject) for p in w.persons.values() for t in p.tenures if t.kind == "detain" and t.live])
det = [t.subject for p in w.persons.values() for t in p.tenures if t.kind == "detain" and t.live]
held_ids = [p for p, x in w.persons.items() if any(t.kind == "detain" and t.live for t in x.tenures)] or det
attempt("interrogate", ((a, {"subject": q, "to": q}, o) for q in held_ids for a, o in seats), cap=300)
attempt("pardon", ((a, {"subject": q, "to": q}, o) for q in held_ids for a, o in seats), cap=300)
attempt("seize", ((a, {"subject": t, "to": t}, o) for a, o in seats for t in towns), cap=1500)
attempt("capture", ((a, {"subject": q, "to": q}, o) for a, o in seats for q in together[where.get(a)] if q != a and not w.persons[q].is_cohort), cap=600)
attempt("warrant", ((a, {"subject": q, "to": q}, o) for a, o in seats for q in together[where.get(a)] if q != a), cap=600)

"""C-FAMINE f5: the realm with its treasuries seeded at granary_seasons 1 (x4's in-repo scarce realm: H-527's swept arm,
shortages from season 1), REAL chooser, N seasons. FIRES/FORMS reads for the famine chain's middle links:
who petitions whom about what (is the petitioner a short cohort? is `to` a governor of its settlement?), transfers that reach a
short settlement, requisitions, migrate/move by short cohorts, deaths, and short cohorts' regard/legitimacy toward their governors."""
import sys, time
sys.path.insert(0, "/home/user/ttrpg")
from collections import Counter
t0 = time.time()
from engine.season.boot.realm import build_realm
from engine.season.boot.chooser import chooser
from engine.season.data.fixtures import REALM_FIXTURES
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.queries import world_q, person_q as PQ
seed, N, gs = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
w = build_realm(seed, fixtures=REALM_FIXTURES.sweep("granary_seasons", gs))
print("built", round(time.time()-t0), "s", flush=True)
offered = Counter(); cohort_offered = Counter()
def watch(p, q, ranked, terms, sampled):
    if p.is_cohort and p.id in short_now:
        for c in ranked: cohort_offered[c.verb] += 1
        cohort_offered["_deliberations"] += 1
d = SeasonDriver(w); ch = chooser(w, verbs=resolvable_verbs(), watch=watch)
fx = w.fixtures; win = fx.get("estimate_window_seasons"); sx = (fx.get("scar_weight_shift"), fx.get("scar_hold"), fx.get("scar_primary_mass"))
short_now = set()
for s in range(N):
    homes = world_q.home_of(w)
    short_now = {pid for pid in getattr(w, "_subsistence_shortfall", {}) if pid in w.persons}
    gov = {pid: set(world_q.governors_of(w, homes.get(pid))) for pid, p in w.persons.items() if p.is_cohort}
    n0, r0 = len(w.log), len(d.resolved)
    cohort_offered.clear()
    d.season(ch, question=None, contest_max_depth=fx.get("contest_max_depth"))
    new = w.log[n0:]; k = Counter(e.kind for e in new)
    outcome = {}
    for e in new:
        for c in (e.causes or ()): outcome.setdefault(c, e.kind)
    pet = [a for a in d.resolved[r0:] if a.verb == "petition"]
    pc = Counter()
    for a in pet:
        op = dict(a.payload or {}); actor = w.persons.get(a.actor)
        coh = bool(actor and actor.is_cohort)
        pc[("cohort" if coh else "named", "short" if a.actor in short_now else "fed",
            "to_own_governor" if op.get("to") in gov.get(a.actor, set()) else "to_other", "subject==to" if op.get("subject") == op.get("to") else "subject!=to")] += 1
    short_rungs = {homes.get(pid) for pid in short_now}
    tr = [(a.actor, dict(a.payload or {}).get("to"), outcome.get(a.id)) for a in d.resolved[r0:] if a.verb in ("transfer", "give")]
    tr_short = [t for t in tr if t[1] in short_rungs]
    mig = [(a.actor, a.verb, dict(a.payload or {}).get("to"), outcome.get(a.id)) for a in d.resolved[r0:] if a.verb in ("migrate", "move") and a.actor in short_now]
    req = [(a.actor, dict(a.payload or {}).get("subject"), outcome.get(a.id)) for a in d.resolved[r0:] if a.verb == "requisition"]
    regs = [PQ.legitimacy(w.persons[pid], g, win, *sx) for pid in short_now if pid in w.persons for g in gov.get(pid, ()) if g in w.persons]
    print(f"s{s} t={round(time.time()-t0)}s short-before {len(short_now)} short-after {len(getattr(w,'_subsistence_shortfall',{}))} died {k['person.died']} cohorts {sum(1 for p in w.persons.values() if p.is_cohort)} "
          f"petition.filed {k['petition.filed']} transfer.made {k['transfer.made']} requisition.taken {k['requisition.taken']} residence.changed {k['residence.changed']} travel.moved {k['travel.moved']}", flush=True)
    print(f"   petitions by (actor, fed?, addressee, subject): {dict(pc)}", flush=True)
    print(f"   transfers/gives resolved {len(tr)}; to a short settlement {len(tr_short)}: {tr_short[:6]}", flush=True)
    print(f"   short cohorts' migrate/move resolved: {mig[:8]}", flush=True)
    print(f"   requisitions resolved: {req[:6]}", flush=True)
    print(f"   short cohorts' legitimacy toward own governors: n {len(regs)} sum {round(sum(regs),3)} below0 {sum(1 for x in regs if x<0)}", flush=True)
    top = {v: n for v, n in cohort_offered.most_common(40) if v in ("petition", "migrate", "move", "transfer", "give", "requisition", "seize", "march", "tend", "evade / defy", "exchange", "_deliberations")}
    print(f"   offered to short cohorts (candidate counts): {top}", flush=True)
print("hash", w.content_hash()[:16], "wall", round(time.time()-t0), flush=True)

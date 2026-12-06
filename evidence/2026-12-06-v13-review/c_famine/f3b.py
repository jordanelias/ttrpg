"""C-FAMINE f3: the shipped realm (x4's encoded build_realm(seed) snapshot), NOBODY ACTING (P.NOCHOOSE; G4 R6 showed acts
move stores negligibly before season 5), N seasons. Question: when cohorts starve, what political state moves?
Per season: deaths (who, cohort?, home, tenures held at death), offices with no live holder, tenure.closed caused by a death,
holder faction of each dead cohort's settlement before/after, causes chain of each person.died."""
import sys, time, os
sys.path.insert(0, "/home/user/ttrpg")
from collections import Counter
t0 = time.time()
from engine.season.data.fixtures import REALM_FIXTURES
from engine.season.state.world import decode
from engine.season.loop.driver import SeasonDriver
from engine.season.harness import probes as P
from engine.season.queries import world_q
seed, N = int(sys.argv[1]), int(sys.argv[2])
from engine.season.boot.realm import build_realm
w = build_realm(seed)
print("built", round(time.time()-t0), "s persons", len(w.persons), "cohorts", sum(1 for p in w.persons.values() if p.is_cohort), "hash", w.content_hash()[:12], flush=True)
# cohort tenure census at build
ck = Counter((t.kind, type(w.rungs.get(t.object)).__name__ if t.object in w.rungs else ("Office" if t.object in w.offices else "other")) for p in w.persons.values() if p.is_cohort for t in p.tenures if t.live)
print("cohort live tenures by (kind, object class):", dict(ck), flush=True)
def vacant(): return sorted(o for o in w.offices if not any(t.object == o and t.kind == "hold" and t.live for t in w.tenures))
print("offices", len(w.offices), "vacant at build", len(vacant()), flush=True)
d = SeasonDriver(w)
for s in range(N):
    before = {pid: (p.is_cohort, p.weight, [(t.kind, t.object) for t in p.tenures if t.live]) for pid, p in w.persons.items()}
    homes = world_q.home_of(w)
    hf = {pid: world_q.holder_faction_of(w, homes.get(pid)) if homes.get(pid) else None for pid in before}
    n0 = len(w.log)
    d.season(P.NOCHOOSE, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    new = w.log[n0:]
    k = Counter(e.kind for e in new)
    byid = {e.id: e for e in w.log}
    dead = [pid for pid in before if pid not in w.persons]
    from engine.season.queries import person_q as PQ
    fxx = w.fixtures; win = fxx.get("estimate_window_seasons"); sx = (fxx.get("scar_weight_shift"), fxx.get("scar_hold"), fxx.get("scar_primary_mass"))
    holders = sorted({t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object in w.offices})
    named = [p for p in w.persons.values() if not p.is_cohort]
    leg = [PQ.legitimacy(p, h, win, *sx) for p in w.persons.values() for h in holders if h != p.id]
    died_claims = [(p.id, c.subject) for p in w.persons.values() for c in p.ledger if str(c.predicate) == "person.died"]
    seen = {p.id: PQ._seen_index(p.ledger) for p in w.persons.values()}
    with_doer = [(pid, subj) for p in w.persons.values() for c in p.ledger if str(c.predicate) == "person.died" for pid, subj in [(p.id, c.subject)] if PQ.deed_doer(c, seen[p.id]) is not None]
    print(f"   legitimacy pairs {len(leg)} sum {round(sum(leg),3)} below0 {sum(1 for x in leg if x < 0)} | person.died claims held {len(died_claims)} by {len({a for a,_ in died_claims})} persons, with a doer {len(with_doer)}", flush=True)
    print(f"s{s} t={round(time.time()-t0)}s died {len(dead)} person.died {k['person.died']} tenure.closed {k['tenure.closed']} body.changed {k['body.changed']} short {len(getattr(w, '_subsistence_shortfall', {}))} vacant offices {len(vacant())} cohorts {sum(1 for p in w.persons.values() if p.is_cohort)}", flush=True)
    for pid in dead:
        coh, wt, ten = before[pid]
        ev = next(e for e in new if e.kind == "person.died" and any(c.subject == pid for c in e.changes) or (e.kind == "person.died" and getattr(e, 'subject', None) == pid))
        chain = []; cur = ev
        for _ in range(4):
            if not cur.causes: break
            c = byid.get(cur.causes[0]);
            if c is None: chain.append(cur.causes[0]); break
            chain.append(c.kind); cur = c
        closed = [ (ch.subject) for e in new if e.kind == "tenure.closed" and pid in e.causes for ch in e.changes] if False else None
        print(f"   DEAD {pid} cohort={coh} weight={wt} home={homes.get(pid)} holder_faction_before={hf.get(pid)} after={world_q.holder_faction_of(w, homes.get(pid)) if homes.get(pid) in w.rungs else 'gone'} tenures_at_death={ten} cause_chain={chain}", flush=True)
print("hash", w.content_hash()[:16], "wall", round(time.time()-t0), flush=True)

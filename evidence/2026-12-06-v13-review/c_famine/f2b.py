"""C-FAMINE f2: hand-built lord/hungry acts in scarce.governed (per_head, cohort weight 2), injected through the REAL season
(the reeve's or populace's chooser output replaced by one hand-built Act in season INJ), so WITNESS deposits it like any act.
Then K more seasons on the real chooser. Reads the outcome kind, and the populace's and steward's regard/legitimacy toward
the reeve, stability, populace body, delivered at set_hungry, and the reeve's opening set after a petition (does anything answer it?)."""
import sys, time
sys.path.insert(0, "/home/user/ttrpg")
from collections import Counter
from engine.season.harness import scarce as S
from engine.season.boot.chooser import chooser
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.queries import world_q, person_q
from engine.season.state.carriers import Act

arm = sys.argv[1]; INJ = int(sys.argv[2]); K = int(sys.argv[3]); seed = int(sys.argv[4]) if len(sys.argv) > 4 else 0
fx = S.DEFAULT_FIXTURES.sweep("hunger_loss", "per_head")
w = S.governed(seed, fx); w.persons[S.POPULACE].weight = 2
import os
from engine.season.state.carriers import Site
if os.environ.get("PURSUE"):
    from engine.season.data.pursuits import temperament_pursuits
    for pid,(a,b) in ((S.POPULACE,(0.7,0.3)),(S.STEWARD,(0.3,0.7)),(S.FAR_REEVE,(0.5,0.5)),(S.REEVE,(0.5,0.5))):
        w.persons[pid].pursuits = temperament_pursuits(a,b)
for i in range(int(os.environ.get("DWELL","0"))):
    w.sites[f"s_dwell_{i}"] = Site(f"s_dwell_{i}", S.GRANARY, "dwelling", condition=w.fixtures.get("condition_scale"))
ARMS = {
  "none": None,
  "relief": (S.REEVE, "transfer", {"subject": S.HUNGRY, "from": S.MARCH, "to": S.HUNGRY, "kind": "grain", "amount": 20}, S.REEVE_SEAT),
  "relief_steward": (S.STEWARD, "transfer", {"subject": S.HUNGRY, "from": S.GRANARY, "to": S.HUNGRY, "kind": "grain", "amount": 20}, None),
  "tax": (S.REEVE, "requisition", {"subject": S.GRANARY, "kind": "grain", "amount": 20, "to": S.GRANARY}, S.REEVE_SEAT),
  "petition": (S.POPULACE, "petition", {"to": S.REEVE, "from": S.HUNGRY, "subject": S.HUNGRY}, None),
  "migrate": (S.POPULACE, "migrate", {"to": S.GRANARY, "subject": S.GRANARY}, None),
  "move": (S.POPULACE, "move", {"to": S.GRANARY, "subject": S.GRANARY}, None),
  "fight": (S.REEVE, "fight", {"to": S.POPULACE, "subject": S.POPULACE}, None),
  "arrest": (S.REEVE, "arrest", {"to": S.POPULACE, "subject": S.POPULACE}, S.REEVE_SEAT),
  "seize_granary": (S.POPULACE, "seize", {"subject": S.GRANARY}, None),
  "defy": (S.POPULACE, "evade / defy", {"subject": S.REEVE, "to": S.REEVE}, None),
}
spec = ARMS[arm]
inner = chooser(w, verbs=resolvable_verbs())
done = {"x": False, "id": None}
def ch(p, v, s, ask_budget):
    out = inner(p, v, s, ask_budget)
    if spec and not done["x"] and w.tick == INJ and p.id == spec[0]:
        done["x"] = True
        a = Act(id=f"hand_{arm}{os.environ.get('AID','')}", actor=spec[0], verb=spec[1], payload=dict(spec[2]), via=spec[3])
        done["id"] = a.id
        return [a]
    return out
d = SeasonDriver(w)
win = w.fixtures.get("estimate_window_seasons"); sx = (w.fixtures.get("scar_weight_shift"), w.fixtures.get("scar_hold"), w.fixtures.get("scar_primary_mass"))
def read():
    pop = w.persons.get(S.POPULACE); st = w.persons[S.STEWARD]
    r = {}
    for who, p in (("pop", pop), ("steward", st)):
        if p is None: r[who] = "DEAD"; continue
        r[who] = dict(regard=round(person_q.regard(p, S.REEVE, w.fixtures), 3), legit=round(person_q.legitimacy(p, S.REEVE, win, *sx), 3),
                      stab_hungry=person_q.stability(p, S.HUNGRY, win), stab_granary=person_q.stability(p, S.GRANARY, win))
    return r
print(f"ARM {arm} INJ {INJ} seed {seed}")
for s in range(INJ + 1 + K):
    n0 = len(w.log); deliv = world_q.delivered(w, S.HUNGRY); dem = world_q.demanded(w, S.HUNGRY)
    d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    new = w.log[n0:]
    pop = w.persons.get(S.POPULACE)
    line = f"season {s} demanded {dem} delivered {deliv} pop body {pop.body if pop else 'DEAD'} home {world_q.home_of(w).get(S.POPULACE)} stores hungry {w.rungs[S.HUNGRY].stores} march {w.rungs[S.MARCH].stores} granary {w.rungs[S.GRANARY].stores}"
    print(line)
    if s == INJ and spec:
        outs = [(e.kind, [(c.subject, c.field) for c in e.changes][:4]) for e in new if done["id"] in (e.causes or ())]
        print("   INJECTED", spec[:2], spec[2], "->", outs); print("   REFUSAL DETAIL", [(e.kind, e.degree, [(o.subject, str(o.predicate), o.value) for o in (e.observed or ())]) for e in new if done["id"] in (e.causes or ())])
        # who now holds a claim of the injected act's emitted kinds
        kinds = {o[0] for o in outs}
        holders = {pid: sorted({str(c.predicate) for c in p.ledger if str(c.predicate) in kinds}) for pid, p in w.persons.items()}
        print("   holders of its kinds:", {k: v for k, v in holders.items() if v})
        print("   claim subjects of its kinds:", sorted({(pid, c.subject, str(c.predicate)) for pid, p in w.persons.items() for c in p.ledger if str(c.predicate) in kinds}))
    print("   read", read())
    k = Counter(e.kind for e in new)
    print("   kinds", {kk: vv for kk, vv in sorted(k.items()) if any(x in kk for x in ("transfer", "requisition", "petition", "migrat", "travel", "residence", "died", "body", "arrest", "fight", "seize", "compliance", "stance", "denied", "granted"))})
print("hash", w.content_hash()[:16])

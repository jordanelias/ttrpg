import sys, collections
sys.path.insert(0, "/home/user/ttrpg")
from engine.season.tests.test_b11a_duel_reach import _grievance, A, B
from engine.season.tests.test_in12_step9 import _world
from engine.season.harness import probes as P
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.data.fixtures import DEFAULT_FIXTURES as FX
from engine.season.queries import world_q
import engine.season.tests.test_pc10b_challenge_record as PC
# tests monkeypatch holds_dispute True in pc10b; here use the real dispute reader (grievance planted)
tot = collections.Counter()
for seed in range(12):
    w, d = _world(FX)
    w.world_seed = seed
    _grievance(w)                      # A holds a deed claim against B
    ch = P.chooser(w, verbs=resolvable_verbs())
    n0 = len(w.log)
    for _ in range(3):
        d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    k = collections.Counter(e.kind for e in w.log[n0:])
    for key in ("challenge.issued","accept.declared","duel.yielded","body.changed","person.died","fight.declared"):
        tot[key] += k[key] > 0
    print(seed, {x: k[x] for x in ("challenge.issued","challenge.refused","accept.declared","duel.yielded","body.changed","person.died","fight.declared","body.tended") if k[x]}, "bodies", [(p, w.persons[p].body) for p in (A,B) if p in w.persons])
print("seeds with:", dict(tot), "of 12")

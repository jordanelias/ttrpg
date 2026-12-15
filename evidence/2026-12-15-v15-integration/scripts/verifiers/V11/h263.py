import sys, collections
sys.path.insert(0, '/home/user/ttrpg')
from engine.season.harness import probes as P
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.data.matrix import Step, WriteClass
from engine.season.state.carriers import Act
c = collections.Counter(); both = 0
for who in (("p_low","p_mid"),):
  for i in range(300):
    w = P.tiny_world(); d = SeasonDriver(w)
    w.step, w.frozen = Step.RESOLVE, False
    depth = w.fixtures.get("contest_max_depth")
    act = Act(id=f"h{i}", actor=who[0], verb="fight", payload={"subject": who[1]})
    out = d.resolve(mint_token(w, WriteClass.ACTS), [act], depth)
    out = out + d.encounter(mint_token(w, WriteClass.ACTS), out, depth)
    k = {e.kind for e in out}
    for x in ("duel.yielded","person.died","fight.declared","fight.refused","body.changed"): c[x]+= x in k
    absent = [p for p in ("p_low","p_mid") if p not in w.persons]
    c["someone_absent"] += bool(absent)
    c["yield_with_dead"] += ("duel.yielded" in k and bool(absent))
    c["yield_alive_both"] += ("duel.yielded" in k and not absent)
print(dict(c))

import sys, collections, json
sys.path.insert(0, "/home/user/ttrpg")
from engine.season.data.fixtures import DEFAULT_FIXTURES
from engine.season.harness import probes as P
from engine.season.harness.populated import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs

mend = sys.argv[1] == "1"; famine = int(sys.argv[2]); seasons = int(sys.argv[3]); seed = int(sys.argv[4])
fx = DEFAULT_FIXTURES.sweep("body_mend", mend).sweep("famine_loss", famine)
w = build_realm(seed, fixtures=fx)
d = SeasonDriver(w)
ch = P.chooser(w, verbs=resolvable_verbs())

def snap(tag):
    below = [p for p in w.persons.values() if p.body < p.body_ceiling]
    named = [p for p in below if not p.is_cohort]
    coh = [p for p in below if p.is_cohort]
    marked = [p for p in w.persons.values() if p.body_ceiling < 1000]
    print(tag, "persons", len(w.persons), "below_ceiling", len(below), "named", len(named), "cohorts", len(coh), "marked_ceiling", len(marked),
          "total_weight", sum(p.weight for p in w.persons.values() if p.is_cohort), flush=True)

snap("t0")
for s in range(seasons):
    n0 = len(w.log)
    d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    kinds = collections.Counter(e.kind for e in w.log[n0:])
    snap(f"season{s+1}")
    keys = ["person.died","weight.changed","body.changed","body.tended","transfer.made","transfer.refused","challenge.issued","accept.declared","duel.yielded","fight.declared","site.built","site.worked","migrate.refused","journey.made","stores.changed","yield.taken","condition.band_crossed","tend.refused","exchange.made"]
    print("  events", {k: kinds[k] for k in keys if kinds[k]}, flush=True)
acts = collections.Counter((a.verb) for a in d.resolved)
print("resolved verbs:", {k: acts[k] for k in ("challenge","accept","fight","capture","tend","transfer","exchange","move","migrate","found","build","work","restore","requisition") if acts[k]})
print("hash", w.content_hash())

# G7 FORMS probe: with the army verbs un-withheld, does any NPC FORM (and attempt) recruit/form_unit/assign_troops/order_unit/marshal in one
# realm season? python forms.py <arm: shipped|unwithheld> <seed>.  Control arm = shipped withheld list.
import sys, time, collections
sys.path.insert(0, '/home/user/ttrpg')
ARM, SEED = sys.argv[1], int(sys.argv[2])
from engine.season.data import fixtures as F
from engine.season.data.rosters import ARMY_VERBS
WATCH = set(ARMY_VERBS) | {"marshal", "surrender", "march", "declare", "retain"}
if ARM == "unwithheld":
    F.DEFAULT_FIXTURES = F.DEFAULT_FIXTURES.sweep("withheld_verbs", ("destroy_record",))
from engine.season.decision import options as O
formed = collections.Counter(); formers = collections.defaultdict(set)
real = O._opening_set
def tap(p, v, q, fx, declined):
    r = real(p, v, q, fx, declined)
    for c in r:
        if c.verb in WATCH:
            formed[c.verb] += 1; formers[c.verb].add(p.id)
    return r
O._opening_set = tap
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver
from engine.season.harness import probes as P
from engine.season.loop.driver import resolvable_verbs
t = time.time()
w = build_realm(SEED)
print("withheld:", w.fixtures.get("withheld_verbs"), "ARMY_VERBS:", ARMY_VERBS); sys.stdout.flush()
d = SeasonDriver(w)
ch = P.chooser(w, verbs=resolvable_verbs())
d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
att = collections.Counter(a.verb for a in w.acts if a.verb in WATCH)
kinds = collections.Counter(e.kind for e in w.log if e.kind.split(".")[0] in ("field", "army", "march", "siege", "unit", "troops", "war", "recruit")) if hasattr(w, "log") else None
print(f"ARM {ARM} seed {SEED}: formed {dict(formed)} | distinct formers { {k: len(v) for k, v in formers.items()} } | attempted {dict(att)} | in resolvable_verbs: {sorted(WATCH & set(resolvable_verbs()))}")
print("kinds:", kinds, f"({time.time()-t:.0f}s)")

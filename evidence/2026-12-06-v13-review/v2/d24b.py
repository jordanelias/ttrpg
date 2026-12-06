import sys, collections, json
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.boot.chooser import chooser
from engine.season.queries import world_q
import engine.season.seam.wrappers.mass_battle as MB
seed, n = int(sys.argv[1]), int(sys.argv[2])
log = []
orig = MB._order_of_battle
def spy(w, faction, side, actor=None, via=None):
    out = orig(w, faction, side, actor, via)
    if faction is None: why = "no faction"
    else:
        rid = world_q.army_of(w, faction)
        if rid is None: why = "faction has no army Record"
        else:
            held = world_q.hold_force(w, rid)
            if held is None or held.subject not in side: why = "army Record but commander not on this side"
            elif out is None: why = "army Record, commander here, but no troops/oob None"
            else: why = "army oob"
    log.append((w.tick, faction, len(side), why))
    return out
MB._order_of_battle = spy
w = build_realm(seed, None)
d = SeasonDriver(w); ch = chooser(w, verbs=resolvable_verbs())
for i in range(n):
    d.season(ch, question=None, contest_max_depth=w.fixtures.get('contest_max_depth'))
    print("season", i, "army records:", sum(1 for r in w.records.values() if r.kind == "army"), "march acts resolved:", sum(1 for a in d.resolved if a.verb == "march"), "oob calls so far:", len(log), flush=True)
print(collections.Counter(x[3] for x in log))
print("verbs create_record(kind=army) acts:", sum(1 for a in d.resolved if a.verb == "create_record" and isinstance(a.payload, dict) and a.payload.get("kind") == "army"))
print("fields fought:", sum(1 for e in w.log if e.kind.startswith("field.")))

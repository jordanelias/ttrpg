# G7 SU/WB: isolate the 8v8 cause by controlled arms (one variable per arm), plus shared-treasury census.
import sys, time
sys.path.insert(0, '/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q
from engine.season.tests.test_march import _fold_one, _march_act, _weigh
from engine.season.tests import test_cr_24_winner_casualties as T
import engine.season.seam.wrappers.mass_battle as W
import importlib
mb = importlib.import_module("modules.mass_battle.massbattle")
from modules.mass_battle.troop_types.recruitment import under_arms_cap, TROOPS_PER_WEIGHT, MUSTER_FRACTION
print("under_arms_cap: TROOPS_PER_WEIGHT", TROOPS_PER_WEIGHT, "MUSTER_FRACTION", MUSTER_FRACTION, "cap(1)", under_arms_cap(1), "cap(8)", under_arms_cap(8))
cap = {}
real_rf = mb.resolve_field
def tap_rf(inp, *a, **k):
    cap["troops"] = (k.get("troops_a"), k.get("troops_b")); cap["sumw"] = [sum(x) for x in inp.weights]
    o = real_rf(inp, *a, **k); cap["out"] = o; return o
mb.resolve_field = tap_rf
real_fed = W._fed
def tap_fed(w, inp, treasuries):
    r = real_fed(w, inp, treasuries); cap["treas"] = treasuries
    cap["grain"] = [None if t is None else (w.rungs[t].stores or {}).get("grain") for t in treasuries]
    return r
W._fed = tap_fed
TGT = "set_s_036"
def run(label, wa=6, wd=2, mod=None):
    w = build_realm(0)
    _weigh(w, T.MARCHERS, wa); _weigh(w, world_q.mustered(w, TGT, "fac_church_of_solmund"), wd)
    if mod: mod(w)
    cap.clear()
    ev = _fold_one(w, _march_act(T.ACTOR, TGT, T.SEAT), contest_max_depth=2)
    o = cap.get("out")
    print(f"{label:38s} wa={wa} wd={wd} sumW={cap.get('sumw')} treas={cap.get('treas')} grain={cap.get('grain')} -> troops_fed={cap.get('troops')} "
          f"ration={dict(world_q.field_ration(w))} | {[e.kind for e in ev if e.kind.startswith(('field','army'))]} "
          f"{None if o is None or isinstance(o, dict) else (o.ended, o.attacker.share, o.defender.share)}")
    sys.stdout.flush()
def scale_grain(which, f):
    def m(w):
        a = W._seat_treasury(w, T.SEAT); d = W._defender_treasury(w, TGT)
        for t in ([a] if which == "a" else [d] if which == "d" else [a, d]):
            w.rungs[t].stores["grain"] = int(w.rungs[t].stores["grain"] * f)
    return m
def ration(n):
    def m(w):
        sw = dict(w.fixtures.get("subsistence_weight")); sw["grain"] = n
        w.fixtures = w.fixtures.sweep("subsistence_weight", sw)
    return m
off = lambda w: setattr(w, "fixtures", w.fixtures.sweep("field_provisioning", False))
t0 = time.time()
run("BASE shipped")
run("BASE shipped, weights swapped", 2, 6)
run("A1 attacker treasury x10 only", mod=scale_grain("a", 10))
run("A2 defender treasury x10 only", mod=scale_grain("d", 10))
run("A3 both treasuries x0.5", mod=scale_grain("both", 0.5))
run("A4 ration grain 5 (half)", mod=ration(5))
run("A5 provisioning OFF", mod=off)
run("A6 tiny levy 1 v 1 (sumW 5 v 6)", 1, 1)
run("A7 big levy 40 v 40", 40, 40)
print("wall", round(time.time() - t0), "s")
# census: treasury grain at build, and how often an attacker seat rung == defender's governing hold over all (seat, foreign settlement) pairs
w = build_realm(0)
tg = {rid: (r.stores or {}).get("grain") for rid, r in w.rungs.items() if r.stores and "grain" in r.stores and r.kind != "settlement"}
print("non-settlement treasuries with grain:", tg)
from engine.season.state.gate import seat_faction
pairs = same = 0; examples = []
sets = [rid for rid, r in w.rungs.items() if r.kind == "settlement"]
for oid, off_ in w.offices.items():
    a = W._seat_treasury(w, oid)
    if a is None: continue
    fac = seat_faction(w, oid)
    for s in sets:
        hf = world_q.holder_faction_of(w, s)
        if hf is None or hf == fac: continue
        pairs += 1
        if W._defender_treasury(w, s) == a:
            same += 1; examples.append((oid, s))
print(f"seat x foreign-held settlement pairs: {pairs}; pairs whose treasuries coincide (LF-3 'one treasury for both'): {same}; e.g. {examples[:5]}")

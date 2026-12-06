# G7 SU follow-up: does the first field drain both treasuries, and what does the next field field? Two folds on one world.
import sys
sys.path.insert(0, '/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q
from engine.season.tests.test_march import _fold_one, _march_act, _weigh
from engine.season.tests import test_cr_24_winner_casualties as T
import engine.season.seam.wrappers.mass_battle as W
import importlib
mb = importlib.import_module("modules.mass_battle.massbattle")
cap = {}
real_rf = mb.resolve_field
def tap_rf(inp, *a, **k):
    cap["troops"] = (k.get("troops_a"), k.get("troops_b")); o = real_rf(inp, *a, **k); cap["out"] = o; return o
mb.resolve_field = tap_rf
TGT = "set_s_036"
for label, wa, wd in (("6v2", 6, 2), ("2v6", 2, 6)):
    w = build_realm(0)
    _weigh(w, T.MARCHERS, wa); _weigh(w, world_q.mustered(w, TGT, "fac_church_of_solmund"), wd)
    a, d = W._seat_treasury(w, T.SEAT), W._defender_treasury(w, TGT)
    for i in range(3):
        g0 = (w.rungs[a].stores.get("grain"), w.rungs[d].stores.get("grain"))
        cap.clear()
        ev = _fold_one(w, _march_act(T.ACTOR, TGT, T.SEAT, act_id=f"m{i}"), contest_max_depth=2)
        g1 = (w.rungs[a].stores.get("grain"), w.rungs[d].stores.get("grain"))
        o = cap.get("out")
        print(label, f"fold {i}: treasury grain before {g0} after {g1} troops_fed {cap.get('troops')} ->",
              [e.kind for e in ev if e.kind.startswith(("field", "army", "march.refused"))],
              None if o is None or isinstance(o, dict) else (o.ended, o.attacker.share, o.defender.share),
              "marchers body", [w.persons[p].body for p in T.MARCHERS][:3], "weight", [w.persons[p].weight for p in T.MARCHERS][:3])
        sys.stdout.flush()

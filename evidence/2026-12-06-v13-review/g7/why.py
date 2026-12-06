# G7 OUT link 1 cause: why does a realm field end at ~99% shares (nobody hurt) when a neutral module field ends near 80%?
# Realm-built input (field_input on build_realm(0), marchers w6 v Church w2, fed 8 v 8 as shipped), then ONE factor neutralised per arm.
import sys, time, collections, hashlib
sys.path.insert(0, '/home/user/ttrpg')
from dataclasses import replace
from engine.dice_engine import draw
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver
from engine.season.queries import world_q
from engine.season.seam.wrappers import mass_battle as MBW
from engine.season.seam.ladder import field_degree
from engine.season.tests.test_march import _weigh
from engine.season.tests import test_cr_24_winner_casualties as T
from modules.mass_battle import massbattle as MB
N = int(sys.argv[1]) if len(sys.argv) > 1 else 6
w = build_realm(0); SeasonDriver(w)
_weigh(w, T.MARCHERS, 6); defs_ = world_q.mustered(w, "set_s_036", "fac_church_of_solmund"); _weigh(w, defs_, 2)
inp = MBW.field_input(w, list(T.MARCHERS), defs_, "set_s_036", factions=("fac_valorsmark", "fac_church_of_solmund"),
                      actor=T.ACTOR, via=T.SEAT)
print("realm input: weights", inp.weights, "members", [len(m) for m in inp.members], "terr", inp.territory, "fort", inp.fort_level,
      "walls_dr", inp.walls_dr, "stances", inp.stances, "loyalties", inp.loyalties, "gain", inp.loyalty_gain, "units", inp.units,
      "orders", inp.orders, "cmd", [None if c is None else (c.score, c.levels) for c in inp.commanders], "obey_task", inp.obey_task,
      "bouts", inp.max_bouts, "entry_stamina", getattr(inp, "entry_stamina", None))
def cell(label, x, ta=8, tb=8):
    t = time.time(); tally = collections.Counter(); sa = sb = 0; ticks = 0
    for s in range(N):
        o = MB.resolve_field(x, draw.seeded(draw.H2("g7why", s)), troops_a=ta, troops_b=tb)
        tally[field_degree(o)] += 1; sa += o.attacker.share; sb += o.defender.share; ticks += o.ticks
    print(f"{label:50s} n={N} {dict(tally)} mean share A={sa/N:.0f} B={sb/N:.0f} mean ticks={ticks/N:.1f} ({time.time()-t:.0f}s)"); sys.stdout.flush()
cell("AS BUILT (realm, fed 8v8)", inp)
cell("stances+loyalties zeroed", replace(inp, stances=(0.0, 0.0), loyalties=(0.0, 0.0)))
cell("commanders None, obey 0", replace(inp, commanders=(None, None), pool_add=0, pool_floor=0, obey_task=0.0))
cell("open ground T1, no walls", replace(inp, territory="T1", fort_level=0.0, walls_dr=0))
cell("one member a side (8 v 8 weights)", replace(inp, weights=((8,), (8,)), members=(("pa",), ("pb",))), None, None)
cell("units=side", replace(inp, units="side"))
cell("ALL neutralised (T1, one member, no stance/cmd)", replace(inp, territory="T1", fort_level=0.0, walls_dr=0, stances=(0.0, 0.0), loyalties=(0.0, 0.0),
     commanders=(None, None), pool_add=0, pool_floor=0, obey_task=0.0, weights=((8,), (8,)), members=(("pa",), ("pb",))), None, None)

import sys
sys.path.insert(0, '/home/user/ttrpg')
import engine.season.tests.test_cp_t03_03_kit as K
from engine.season.loop.driver import SeasonDriver
from engine.season.harness import probes as P
SeasonDriver(P.tiny_world())
pairs=[("arms_spear","arms_longsword"),("arms_spear","arms_sword"),("arms_longsword","arms_sword"),("arms_sword","arms_dagger"),("arms_spear","arms_dagger"),("arms_longsword","arms_dagger")]
for a,b in pairs:
    w=K._holders((a,),(b,))
    x,y=K._felled_shares(w,600)
    print(f"{a} (first) vs {b}: first-felled-only {x:.3f}; second-felled-only {y:.3f}")
# two-weapon holder, OLD behaviour: sword used: holder with sword (primary) vs spear-only
w=K._holders(("arms_sword",),("arms_spear",))
print("sword vs spear-only (old behaviour of the spear+sword holder):", K._felled_shares(w,250))
w=K._holders(("arms_spear","arms_sword"),("arms_spear",))
print("spear+sword (new) vs spear-only:", K._felled_shares(w,250))

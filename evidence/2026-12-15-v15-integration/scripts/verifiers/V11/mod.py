import sys, collections
sys.path.insert(0, '/home/user/ttrpg')
from engine.dice_engine import draw
from engine.season.loop.driver import SeasonDriver
from engine.season.harness import probes as P
from engine.season.seam.wrappers import combat
from engine.season.seam.wrappers._entry import entry_for
w = P.tiny_world(); SeasonDriver(w)
entry,_ = entry_for(combat._PRIZE, combat._PROVIDER)
inp = combat.combat_input(w, ["p_low","p_mid"], "fight")
print("terms", getattr(inp,'terms',None) or [a for a in dir(inp) if 'term' in a])
rng = draw.seeded(draw.H2("v11","mod"))
c=collections.Counter(); acc=collections.Counter()
for _ in range(800):
    o = entry.fn(inp, rng)
    f = any(bool(v.felled) for v in o.wounds.values())
    y = o.surrender is not None
    c["yield" if y else "felled" if f else "undecided"] += 1
    if y: acc[repr(getattr(o.surrender,'accepted','NA'))]+=1
print(dict(c), dict(acc))

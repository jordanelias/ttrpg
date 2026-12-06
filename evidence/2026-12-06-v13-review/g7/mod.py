# G7 module-scale premise runs: python mod.py <experiment> [n]   (one output file per job)
import sys, time, hashlib, collections, pickle, os
sys.path.insert(0, '/home/user/ttrpg')
from dataclasses import replace
from engine.dice_engine import draw
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver
from engine.season.queries import world_q
from engine.season.queries.inputs import FieldOrder, CommandRecord
from engine.season.seam.wrappers import mass_battle as MBW
from engine.season.seam.ladder import field_degree
from engine.season.tests import test_cr_24_winner_casualties as T
from modules.mass_battle import massbattle as MB, orchestration as ORC
from modules.mass_battle.core import volley as VOL, contact_draw as CD
from modules.mass_battle.orderofbattle import OrderOfBattle, UnitRow

EXP = sys.argv[1]; N = int(sys.argv[2]) if len(sys.argv) > 2 else 12
BASE_PK = '/tmp/claude-0/s/820534643000/scratchpad/g7/base_inp.pkl'
if os.path.exists(BASE_PK):
    base = pickle.load(open(BASE_PK, 'rb'))
else:
    w = build_realm(0); SeasonDriver(w)
    defs_ = world_q.mustered(w, "set_s_036", "fac_church_of_solmund")
    base = MBW.field_input(w, list(T.MARCHERS), defs_, "set_s_036")
    pickle.dump(base, open(BASE_PK, 'wb'))
base = replace(base, commanders=(None, None), orders=None, orders_of_battle=None, pool_add=0, pool_floor=0, obey_task=0.0,
               stances=(0.0, 0.0), loyalties=(0.0, 0.0), origin=None)

counts = collections.Counter()
def tap(mod, name):
    real = getattr(mod, name)
    def f(*a, **k):
        r = real(*a, **k); counts[name] += 1
        if name == 'volley_casualties':
            try: counts['volley_felled'] += float(r if not isinstance(r, tuple) else r[0])
            except Exception: pass
        if name == 'resolve_feigned_retreat': counts['lure:' + str(r)[:40]] += 1
        return r
    setattr(mod, name, f)
for mod, name in ((VOL, 'volley_casualties'), (CD, 'pursuit_damage'), (CD, 'captured_share'),
                  (ORC, 'resolve_feigned_retreat'), (ORC, 'feigned_retreat_recognized'), (ORC, 'charge_closes')):
    tap(mod, name)
# the module imports some names directly; re-point any module-level alias of the tapped functions
import modules.mass_battle as pkg, importlib, pkgutil
for m in list(sys.modules.values()):
    if m and getattr(m, '__name__', '').startswith('modules.mass_battle'):
        for mod, name in ((VOL, 'volley_casualties'), (CD, 'pursuit_damage'), (CD, 'captured_share'),
                          (ORC, 'resolve_feigned_retreat'), (ORC, 'feigned_retreat_recognized'), (ORC, 'charge_closes')):
            if m is not mod and hasattr(m, name):
                setattr(m, name, getattr(mod, name))

def hc(wa, wb, terr="T1", fort=0.0, units='person', orders=None, commanders=(None, None), walls=None):
    dr = int(3 * fort) if walls is None else walls
    return replace(base, weights=((wa,), (wb,)), members=(("pa",), ("pb",)), territory=terr, fort_level=fort,
                   walls_dr=dr, units=units, orders=orders, commanders=commanders)

SC = float(os.environ.get('SC', '1'))
def oob(spec, strategy='line'):
    return OrderOfBattle(tuple(UnitRow(n if i == 0 else f"{n}_{i}", t, float(k) * SC, role=r) for i, (n, t, k, r) in enumerate(spec)), strategy=strategy,
                         formation=strategy if strategy in ('line', 'envelopment', 'refused_flank') else 'line')
def arm_inp(oa, ob, terr="T1"):
    return replace(base, weights=((6,), (6,)), members=(("pa",), ("pb",)), territory=terr, fort_level=0.0, walls_dr=0,
                   orders_of_battle=(oa, ob))

def fight(inp, seed, tag):
    o = MB.resolve_field(inp, draw.seeded(draw.H2("g7" + tag, seed)))
    if isinstance(o, dict): return ("REFUSED", o.get("status"), o.get("why", "")[:80]), "x"
    deg = field_degree(o)
    h = hashlib.sha1(repr(o).encode()).hexdigest()[:10]
    return (deg, o.ended, o.attacker.share, o.defender.share, o.bouts, o.ticks), h

def cell(label, inp, n, tag):
    t = time.time(); counts.clear()
    tally = collections.Counter(); hashes = []; ends = collections.Counter(); sa = sb = 0
    for s in range(n):
        r, h = fight(inp, s, tag)
        tally[r[0]] += 1; hashes.append(h)
        if r[0] != "REFUSED": ends[r[1]] += 1; sa += r[2]; sb += r[3]
        else: print("   refused:", r); break
    k = max(1, sum(ends.values()))
    print(f"{label:44s} n={n} {dict(tally)} ended={dict(ends)} meanshare A={sa/k:.0f} B={sb/k:.0f} taps={dict(counts)} "
          f"hash={hashlib.sha1(''.join(hashes).encode()).hexdigest()[:10]} ({time.time()-t:.0f}s)")
    sys.stdout.flush()

t0 = time.time()
if EXP == "walls":      # GF: graded garrison on the uphill territory of the realm's march target (T9) and open control
    for fort in (0.0, 0.2, 0.4, 0.7, 1.0):
        cell(f"T9 uphill fort={fort} walls_dr={int(3*fort)} 2v2", hc(2, 2, "T9", fort), N, "walls")
    cell("T1 open fort=0 2v2 (control)", hc(2, 2, "T1", 0.0), N, "walls")
elif EXP == "draws":    # TD: equal forces on open ground, shipped bouts
    for k in (1, 2, 5, 8):
        cell(f"T1 open {k}v{k} person", hc(k, k), N, "draws")
    cell("T1 open 2v2 units=side", hc(2, 2, units='side'), N, "draws")
    cell("T1 open 4v2 (control: 2:1)", hc(4, 2), N, "draws")
    cell("T1 open 2v4 (swap)", hc(2, 4), N, "draws")
elif EXP == "forest":   # TE: forest vs open, headcount
    cell("T6 forest 2v2", hc(2, 2, "T6"), N, "forest")
    cell("T1 open 2v2", hc(2, 2, "T1"), N, "forest")
    cell("T13 forest 2v2", hc(2, 2, "T13"), N, "forest")
elif EXP == "feint":    # FR: headcount line ordered Feint (lure) vs no order; and the defender ordered Pursue
    cell("no orders 2v2 (control)", hc(2, 2), N, "feint")
    cell("A Feint, B none", hc(2, 2, orders=(FieldOrder("Feint", "none"), None)), N, "feint")
    cell("A Feint, B Pursue", hc(2, 2, orders=(FieldOrder("Feint", "none"), FieldOrder("Pursue", "none"))), N, "feint")
    cell("A Push, B Hold", hc(2, 2, orders=(FieldOrder("Push", "none"), FieldOrder("Hold", "none"))), N, "feint")
elif EXP == "feint2":   # control for the feint: the defender's Pursue order alone, and Pursue v Pursue
    cell("A none, B Pursue (control for the feint)", hc(2, 2, orders=(None, FieldOrder("Pursue", "none"))), N, "feint")
    cell("A Feint, B Pursue (repeat)", hc(2, 2, orders=(FieldOrder("Feint", "none"), FieldOrder("Pursue", "none"))), N, "feint")
    cell("A Hold, B Pursue", hc(2, 2, orders=(FieldOrder("Hold", "none"), FieldOrder("Pursue", "none"))), N, "feint")
elif EXP == "command":  # AC: commander quality on a headcount side
    lo = CommandRecord(person="pa", score=1, addends=0, levels=-1.0, post=None, fed_by=())
    hi = CommandRecord(person="pa", score=7, addends=3, levels=2.0, post=None, fed_by=())
    cell("no commander (control)", hc(2, 2), N, "cmd")
    cell("A commander score 1, levels -1", replace(hc(2, 2, commanders=(lo, None)), pool_add=0, pool_floor=0, obey_task=2.0), N, "cmd")
    cell("A commander score 7, addends 3, levels +2", replace(hc(2, 2, commanders=(hi, None)), pool_add=0, pool_floor=0, obey_task=2.0), N, "cmd")
elif EXP == "arms":     # CA/RV/PU: combined arms vs single arm at equal troops (6,000), and the mirror
    MIX = [("hi", "heavy_infantry", 3000, None), ("xb", "crossbow", 1500, None), ("cav", "cavalry", 1500, None)]
    HI = [("hi", "heavy_infantry", 3000, None), ("hi", "heavy_infantry", 3000, None)]
    CAV = [("cav", "cavalry", 3000, None), ("cav", "cavalry", 3000, None)]
    XB = [("xb", "crossbow", 3000, None), ("xb", "crossbow", 3000, None)]
    for la, a, lb, b in (("MIX", MIX, "MIX", MIX), ("MIX", MIX, "HI", HI), ("HI", HI, "MIX", MIX), ("MIX", MIX, "CAV", CAV),
                         ("CAV", CAV, "MIX", MIX), ("MIX", MIX, "XB", XB), ("XB", XB, "MIX", MIX), ("HI", HI, "CAV", CAV),
                         ("CAV", CAV, "XB", XB), ("XB", XB, "HI", HI)):
        cell(f"{la} v {lb} (6000 each, open T1)", arm_inp(oob(a), oob(b)), N, "arms")
elif EXP == "arms2":    # control for unit count: single arms cut into THREE units like MIX
    MIX = [("hi", "heavy_infantry", 3000, None), ("xb", "crossbow", 1500, None), ("cav", "cavalry", 1500, None)]
    XB3 = [("xb", "crossbow", 2000, None)] * 3
    HI3 = [("hi", "heavy_infantry", 2000, None)] * 3
    CAV3 = [("cav", "cavalry", 2000, None)] * 3
    for la, a, lb, b in (("MIX", MIX, "XB3", XB3), ("XB3", XB3, "MIX", MIX), ("MIX", MIX, "CAV3", CAV3), ("CAV3", CAV3, "MIX", MIX),
                         ("HI3", HI3, "CAV3", CAV3), ("CAV3", CAV3, "HI3", HI3)):
        cell(f"{la} v {lb} (6000 each x SC, open T1)", arm_inp(oob(a), oob(b)), N, "arms2")
elif EXP == "strat":    # FM: attacker strategy sweep, MIX v MIX
    MIX = [("hi", "heavy_infantry", 3000, None), ("xb", "crossbow", 1500, None), ("cav", "cavalry", 1500, None)]
    for s in ('line', 'advance', 'defend', 'envelopment', 'refused_flank'):
        cell(f"A strategy {s} v B line", arm_inp(oob(MIX, s), oob(MIX)), N, "strat")
    cell("A roles Shock/Push v B line", arm_inp(oob([("hi", "heavy_infantry", 3000, "Push"), ("xb", "crossbow", 1500, None), ("cav", "cavalry", 1500, "Shock")]), oob(MIX)), N, "strat")
elif EXP == "armyforest":  # TE on the army path (cavalry present: forest's speed clause would matter here if anything read it)
    MIX = [("hi", "heavy_infantry", 3000, None), ("xb", "crossbow", 1500, None), ("cav", "cavalry", 1500, None)]
    HI = [("hi", "heavy_infantry", 3000, None), ("hi", "heavy_infantry", 3000, None)]
    for terr in ("T1", "T6", "T9"):
        cell(f"MIX v HI on {terr}", arm_inp(oob(MIX), oob(HI), terr), N, "af")
print("wall", round(time.time() - t0), "s")

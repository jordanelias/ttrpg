# G7 coverage trace over modules/mass_battle: which defs does each entry reach?
# sys.monitoring PY_START (Python 3.13), DISABLE per code object, restart_events() between arms.
import sys, os, ast, json, time, collections, copy
sys.path.insert(0, '/home/user/ttrpg')
ROOT = '/home/user/ttrpg/'
MB_DIR = ROOT + 'modules/mass_battle/'
mon = sys.monitoring
TOOL = 3
mon.use_tool_id(TOOL, "g7cov")
reached = set()
def on_start(code, off):
    f = code.co_filename
    if f.startswith(MB_DIR):
        reached.add((os.path.relpath(f, ROOT), code.co_name, code.co_firstlineno))
    return mon.DISABLE
mon.register_callback(TOOL, mon.events.PY_START, on_start)

# AST def list; key = (file, name, first line incl. decorators) to match co_firstlineno
defs = {}
for dp, _, fs in os.walk(MB_DIR):
    for fn in fs:
        if fn.endswith('.py'):
            p = os.path.join(dp, fn); rel = os.path.relpath(p, ROOT)
            t = ast.parse(open(p).read())
            for x in ast.walk(t):
                if isinstance(x, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    first = min([x.lineno] + [d.lineno for d in x.decorator_list])
                    defs[(rel, x.name, first)] = x.end_lineno - x.lineno + 1
print("defs", len(defs), "lines-in-defs", sum(defs.values())); sys.stdout.flush()

arms = {}
def arm(name, fn):
    reached.clear(); mon.restart_events()
    t = time.time()
    mon.set_events(TOOL, mon.events.PY_START)
    try:
        info = fn()
    finally:
        mon.set_events(TOOL, 0)
    got = {k for k in reached if k in defs}
    arms[name] = got
    print(f"ARM {name}: {len(got)} defs reached ({time.time()-t:.0f}s) info={info}"); sys.stdout.flush()

# import-time: what merely importing the package + building a realm + a driver reaches (C2's instrument class)
def a_import():
    from engine.season.boot.realm import build_realm
    from engine.season.loop.driver import SeasonDriver
    w = build_realm(0); SeasonDriver(w)
    return "import+build_realm(0)+driver"
arm("import", a_import)

from engine.season.boot.realm import build_realm
from engine.season.queries import world_q
from engine.season.tests.test_march import _fold_one, _march_act, _weigh
from engine.season.tests import test_cr_24_winner_casualties as T

def march(units=None, rich=False, wa=6, wd=2):
    def f():
        w = build_realm(0)
        if rich:
            for r in w.rungs.values():
                if r.stores is not None and "grain" in r.stores: r.stores["grain"] = 10**7
        _weigh(w, T.MARCHERS, wa); _weigh(w, world_q.mustered(w, "set_s_036", "fac_church_of_solmund"), wd)
        if units: w.fixtures = w.fixtures.sweep("field_units", units)
        ev = _fold_one(w, _march_act(T.ACTOR, "set_s_036", T.SEAT), contest_max_depth=2)
        return [e.kind for e in ev if e.kind.startswith(("field", "march", "army"))]
    return f
arm("march_shipped", march())
arm("march_person_rich", march("person", True))

# hand-built army-record battle (tests/valoria/test_army_menu_presets.py recipe), sites -> combined arms preset
from tests.valoria import test_army_menu_presets as TP
from engine.season.manifest.registrar import MODULE_ENTRIES
from engine.season.seam.ladder import field_degree
from engine.dice_engine import draw
def army(strategy="advance", sites=True, seed=17, orders=None):
    def f():
        w, got = TP._realm_crown_army(strategy, sites=sites)
        rid = world_q.army_of(w, TP.CROWN)
        if orders:
            from modules.mass_battle import armyrecord as A
            rec = w.records[rid].subject_matter
            for name, kw in orders.items():
                if any(u["name"] == name for u in rec["units"]):
                    rec = A.order(rec, name, **kw)
            w.records[rid].subject_matter = rec
        cmd = next(t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == rid)
        origin = next(r for r in world_q.ancestry(w, world_q.home_of(w)[cmd]) if w.rungs[r].kind == "settlement")
        att = world_q.mustered(w, origin, TP.CROWN)
        inp = TP.MB.field_input(w, att, world_q.mustered(w, TP.DEFENDED_TERR, TP.CHURCH), TP.DEFENDED_TERR, factions=(TP.CROWN, TP.CHURCH))
        fn = MODULE_ENTRIES["mass_battle.resolve_field"].fn
        o = fn(inp, draw.seeded(draw.H2("g7cov", seed)))
        units = [(u.name, u.troop_type, u.troops) for u in inp.orders_of_battle[0].units]
        return (field_degree(o), units)
    return f
arm("army_sites_advance", army())
arm("army_levy_only", army(sites=False))
arm("army_sites_envelop_roles", army("envelopment", orders={"cavalry": dict(role="Flanker", target="weakest"),
                                                             "heavy_infantry": dict(role="Push", posture="aggressive"),
                                                             "crossbow": dict(role="Support")}))
arm("army_sites_refused_shock", army("refused_flank", orders={"cavalry": dict(role="Shock"), "heavy_infantry": dict(role="ShieldWall")}))

# headcount line under a standing order with role Feint (lure) and Pursue -- module call with orders set
from dataclasses import replace
from engine.season.queries.inputs import FieldOrder
from engine.season.seam.wrappers import mass_battle as MBW
def feint(role="Feint", retreat="none"):
    def f():
        w = build_realm(0)
        _weigh(w, T.MARCHERS, 6); defs_ = world_q.mustered(w, "set_s_036", "fac_church_of_solmund"); _weigh(w, defs_, 2)
        inp = MBW.field_input(w, list(T.MARCHERS), defs_, "set_s_036")
        inp = replace(inp, orders=(FieldOrder(role, retreat), FieldOrder("Pursue", "none")), fort_level=0.0)
        fn = MODULE_ENTRIES["mass_battle.resolve_field"].fn
        o = fn(inp, draw.seeded(draw.H2("g7feint", 1)))
        return (o.ended, o.attacker.share, o.defender.share)
    return f
arm("headcount_feint_pursue", feint())

allr = set().union(*arms.values())
print("UNION reached", len(allr), "of", len(defs))
out = {"defs": [list(k) + [v] for k, v in defs.items()], "arms": {k: sorted(map(list, v)) for k, v in arms.items()}}
json.dump(out, open('/tmp/claude-0/s/820534643000/scratchpad/g7/cov.json', 'w'))
per = collections.defaultdict(lambda: [0, 0, 0, 0])
for k, n in defs.items():
    per[k[0]][0] += 1
    if k in allr: per[k[0]][1] += 1
    if k in arms["march_shipped"] | arms["march_person_rich"]: per[k[0]][2] += 1
    if k in arms["import"]: per[k[0]][3] += 1
print(f"{'file':52s} defs union march import")
for f, (d, u, m, i) in sorted(per.items(), key=lambda x: -x[1][0]):
    print(f"{f:52s} {d:4d} {u:5d} {m:5d} {i:5d}")

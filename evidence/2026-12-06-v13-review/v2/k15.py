import sys, importlib, time
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q
from engine.season.tests.test_march import _fold_one, _march_act, _weigh
from engine.season.tests import test_cr_24_winner_casualties as T
import engine.season.seam.wrappers.mass_battle as MB
mb = importlib.import_module("modules.mass_battle.massbattle")
real = mb.resolve_field
cap = {}
def tap(inp, *a, **k):
    cap["kw"] = {kk: v for kk, v in k.items() if kk in ("troops_a", "troops_b")}
    cap["w"] = [sum(x) for x in inp.weights]
    return real(inp, *a, **k)
mb.resolve_field = tap
TARGET, FAC = "set_s_036", "fac_church_of_solmund"
def case(seed, wa, wd, mode):
    w = build_realm(seed)
    ta = MB._seat_treasury(w, T.SEAT); td = MB._defender_treasury(w, TARGET)
    ration = dict(world_q.field_ration(w))
    note = ""
    if mode == "halved":
        for r in w.rungs.values():
            if r.stores and "grain" in r.stores: r.stores["grain"] //= 2
    elif mode == "perside_x10":      # attacker's and defender's treasuries distinct and each rich
        if ta != td:
            for rid in (ta, td):
                w.rungs[rid].stores["grain"] = 10**4
    sa = dict(w.rungs[ta].stores or {}) if ta else None
    sd = dict(w.rungs[td].stores or {}) if td else None
    _weigh(w, T.MARCHERS, wa); _weigh(w, world_q.mustered(w, TARGET, FAC), wd)
    w.fixtures = w.fixtures.sweep("field_units", "person")
    cap.clear()
    ev = _fold_one(w, _march_act(T.ACTOR, TARGET, T.SEAT), contest_max_depth=2)
    return dict(seed=seed, wa=wa, wd=wd, mode=mode, same_treasury=(ta == td), ta=ta, td=td, grain_a=(sa or {}).get("grain"), grain_d=(sd or {}).get("grain"),
                ration=ration, weights=cap.get("w"), troops=cap.get("kw"), ev=[e.kind for e in ev if e.kind.startswith("field.")])
for seed in (0, 1):
    for mode in ("shipped", "halved", "perside_x10"):
        for wa, wd in ((6, 2), (2, 6), (30, 12)):
            t = time.time()
            print(case(seed, wa, wd, mode), "%.0fs" % (time.time() - t), flush=True)

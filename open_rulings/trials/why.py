"""Which line of _eff_determine a ruling ends on, in tree VTREE. Args: seed seasons"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import simlib as S
from engine.season.loop.effects_shared import EFFECTS
import engine.season.loop.effects_information as EI
from engine.season.loop.effects_shared import NO_CHANGE
fn = EFFECTS["determine"]; src = open(EI.__file__).read().split("\n")
def wrapped(w, a, res=None):
    last = {}
    def tr(f, ev, arg):
        if f.f_code.co_name in ("_eff_determine", "_failed", "_voided"):
            def loc(f2, ev2, arg2):
                if ev2 == "line": last[f2.f_code.co_name] = f2.f_lineno
                return loc
            return loc
    old = sys.gettrace(); sys.settrace(tr)
    try: c = fn(w, a, res)
    finally: sys.settrace(old)
    no = c is NO_CHANGE or not c.subjects
    try:
        pn = S.world_q.docketed(w, EI._operand(a, "subject")); rows = EI.docketed_under(w, EI._operand(a, "subject"))
        live = [(t.kind, t.object) for t in w.tenures if t.subject == EI._operand(a, "subject") and t.live and t.object == a.via]
    except Exception as e: pn, rows, live = repr(e), None, None
    print("RULING", "NOTHING" if no else "ok", a.actor, EI._operand(a, "subject"), "via", a.via, res.degree if res else None, "rows", rows, "live ties to that seat", live,
          "| ends:", [(k, v, src[v-1].strip()[:110]) for k, v in last.items()], "| docket", str(pn)[:300], flush=True)
    return c
EFFECTS["determine"] = wrapped
r = S.Run(int(sys.argv[1]))
for k in range(int(sys.argv[2])):
    d = r.season(); print("season", k + 1, d["hash"], flush=True)

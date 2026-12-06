"""G1 probe B -- FORMS/attempted on the hand-built custody world, one season, the real chooser (P.chooser via
aperture.instrumented_season), draws as shipped (PIN off). Arms: free (warrant exists, no arrest) vs held (arrested).
Optional arm 'held+charge': a petition naming the Duke is docketed (the charge interrogate reads)."""
import sys
sys.path.insert(0, "/tmp/claude-0/s/820534643000/scratchpad/g1"); sys.path.insert(0, "/home/user/ttrpg")
import a_custody as A
from engine.season.harness.aperture import instrumented_season
from engine.season.state.carriers import Record, Tenure

VERBS = ("arrest", "pardon", "interrogate", "open_case", "determine", "release", "forgive", "issue", "convene",
         "petition", "carry", "move", "capture", "fight")

def charge(w):
    """Plant the charge `_req_interrogate` reads: a petition Record whose `terms` is the Duke, on the docket
    under DOCKET_PETITION (what `carry` leaves). LABELLED PROXY for the accusation chain."""
    from engine.season.queries.world_q import DOCKET_PETITION
    w.records["rec_pet"] = Record("rec_pet", "S", "petition", subject_matter={"terms": A.DUKE, "to": [A.KING], "from": "S"})
    w.add_tenure(Tenure("t_pet", A.KING, "rec_pet", "hold", since=w.tick))
    from engine.season.loop.effects_information import _docket_item
    w.docket.append(_docket_item(A.DUKE, None, "rec_pet"))

def arm(mk, extra=None, seasons=1):
    w, d = mk()
    if extra:
        extra(w)
    A.PIN["on"] = False
    r = instrumented_season(w, seasons)
    A.PIN["on"] = True
    out = {}
    for pid in (A.KING, A.DUKE, A.WATCHMAN):
        f = r["formed"].get(pid, set())
        at = r["attempted"].get(pid, {})
        ex = r["executed"].get(pid, {})
        out[pid] = {v: (int(v in f), at.get(v, 0), ex.get(v, 0)) for v in VERBS if v in f or at.get(v)}
    kinds = sorted({e.kind for e in w.log if e.kind.startswith(("arrest", "detention", "pardon", "confession",
                    "interrogation", "case.", "matter.", "dispensation", "date.", "travel"))})
    return out, kinds, r["acts"]

if __name__ == "__main__":
    for name, mk, extra in (("free", A.free_world, None), ("held", A.held_world, None),
                            ("held+charge", A.held_world, charge), ("free+charge", A.free_world, charge)):
        out, kinds, n = arm(mk, extra)
        print(f"=== {name}: acts resolved {n}")
        for pid, vs in out.items():
            print(f"  {pid:8} (formed, attempted, executed): {vs}")
        print("  kinds:", kinds)

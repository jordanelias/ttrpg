"""G1 probe C -- the case chain on the hand-built world: open_case -> docket -> determine (each band pinned),
and interrogate's confession -> does it reach determine's roll? (counterfactual pair, same act id).
TEST FIXTURE world (a_custody.world). Read-only scratch."""
import sys
sys.path.insert(0, "/tmp/claude-0/s/820534643000/scratchpad/g1"); sys.path.insert(0, "/home/user/ttrpg")
import a_custody as A
import b_forms as B
from engine.dice_engine.dice_engine import DEGREE_LABEL, Degree
from engine.season.loop.driver import SeasonDriver
from engine.season.seam import Resolution
from engine.season.loop import resolve as R
from engine.season.data.matrix import WriteClass
from engine.season.loop.driver import mint_token

RECS = []
_base_fold = SeasonDriver._fold
def _rec_fold(self, w, token, a, resolution=None):
    if a.verb == "determine":
        RECS.append((a.id, getattr(resolution, "degree", None), getattr(resolution, "result", None)))
    return _base_fold(self, w, token, a, resolution)
SeasonDriver._fold = _rec_fold

def edges(w, who):
    return sorted((t.kind, t.object, t.since, t.until, getattr(t, "degree", None), getattr(getattr(t, "term", None), "matures_at", None))
                  for t in w.tenures if t.subject == who and t.kind in ("oblige", "detain", "ban"))

def fold_enc(w, d, a):
    md = w.fixtures.get("contest_max_depth")
    out1 = d.resolve(mint_token(w, WriteClass.ACTS), [a], md)
    w.log.extend(out1)
    out2 = d.encounter(mint_token(w, WriteClass.ACTS), out1, md)
    w.log.extend(out2)
    return [e.kind for e in out1] + [e.kind for e in out2]

def fold_at(w, d, band, a):
    out = R._fold(d, w, mint_token(w, WriteClass.ACTS), a, Resolution(band, {}))
    w.log.extend(out)
    return [e.kind for e in out]

if __name__ == "__main__":
    print("=== C1 open_case (King on the clerk, via off_king) -> docket; then determine at each PINNED band")
    for band in ("Failure", "Partial", "Success", "Overwhelming"):
        w, d = A.world()
        k1 = A.fold(w, d, A.act("oc", "open_case", A.KING, "off_king", subject=A.CLERK))
        dock = [(it["matter"], it.get("case")) for it in w.docket]
        k2 = fold_at(w, d, band, A.act("dt", "determine", A.KING, "off_king", subject=A.CLERK))
        print(f"  {band:12} open_case={k1} docket={dock} determine={k2} clerk edges={edges(w, A.CLERK)} docket_after={[it['matter'] for it in w.docket]}")
    print("  N: determine with nothing docketed ->", end=" ")
    w, d = A.world(); print(fold_at(w, d, "Success", A.act("dt", "determine", A.KING, "off_king", subject=A.CLERK)))
    print("  N: determine by a seat with no determine (watchman) ->", end=" ")
    w, d = A.world(); A.fold(w, d, A.act("oc", "open_case", A.KING, "off_king", subject=A.CLERK))
    print(fold_at(w, d, "Success", A.act("dt", "determine", A.WATCHMAN, "off_watch", subject=A.CLERK)))
    print("  N: open_case by the watchman (no determine grant) ->", end=" ")
    w, d = A.world(); print(A.fold(w, d, A.act("oc", "open_case", A.WATCHMAN, "off_watch", subject=A.CLERK)))
    print("  open_case on oneself (King on King) ->", end=" ")
    w, d = A.world(); print(A.fold(w, d, A.act("oc", "open_case", A.KING, "off_king", subject=A.KING)), [it['matter'] for it in w.docket])

    print("\n=== C2 determine DRAWN (as shipped), 60 fresh worlds, act ids vary: band shares (one case each)")
    from collections import Counter
    c = Counter(); A.PIN["on"] = False
    for i in range(60):
        w, d = A.world()
        A.fold(w, d, A.act(f"oc{i}", "open_case", A.KING, "off_king", subject=A.CLERK))
        k = fold_enc(w, d, A.act(f"dt{i}", "determine", A.KING, "off_king", subject=A.CLERK))
        c[tuple(k)] += 1
    A.PIN["on"] = True
    print("  ", dict(c))

    print("\n=== C3 interrogate's confession -> determine (counterfactual pair, same determine act id, drawn)")
    from engine.season.queries.person_q import proof_kind
    for arm in ("no-interrogation", "interrogate@Success", "interrogate@Overwhelming"):
        bands = Counter()
        for i in range(30):
            RECS.clear()
            w, d = A.held_world()
            B.charge(w)                      # PROXY: docketed petition naming the Duke (labelled)
            if arm != "no-interrogation":
                band = arm.split("@")[1]
                kk = fold_at(w, d, band, A.act(f"iq{i}", "interrogate", A.KING, "off_king", subject=A.DUKE))
            A.PIN["on"] = False
            k = fold_enc(w, d, A.act(f"dt{i}", "determine", A.KING, "off_king", subject=A.DUKE))
            A.PIN["on"] = True
            bands[tuple(k)] += 1
            if i == 0:
                king = w.persons[A.KING]
                conf = [cl.predicate for cl in king.ledger if "confession" in str(cl.predicate)]
                res = RECS[0][2] if RECS else None
                keys = {kk_: res[kk_] for kk_ in ("pool", "ob", "levels", "proofs", "sigma", "mu") if isinstance(res, dict) and kk_ in res}
                print(f"  {arm}: interrogate={kk if arm!='no-interrogation' else '-'} King's confession claims={conf[:3]} determine record={keys} edges={edges(w, A.DUKE)}")
        print(f"  {arm}: determine outcomes over 30 = {dict(bands)}")

"""G5 E2 -- EXECUTES: hand-built acts for the rising-side rungs on the authored realm (seed 0), each on a fresh world,
folded RESOLVE -> ENCOUNTER through the shipped driver (test_march._fold_one's shape), events classified by
harness/strife.py's own signatures. Proxies are labelled. No repo edits."""
import sys, json
from collections import Counter
sys.path.insert(0, "/home/user/ttrpg")
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.data.matrix import Step, WriteClass
from engine.season.state.carriers import Act
from engine.season.queries import world_q as Q
from engine.season.harness import strife as S
from engine.season.data import rosters as R

KING, VARF, KATE = "p_npc_020", "p_npc_052", "p_npc_089"
def world(seed=0):
    w = build_realm(seed); return w, SeasonDriver(w)
def fold(w, d, act, encounter=True):
    w.step = Step.RESOLVE; w.frozen = False
    ev = d.resolve(mint_token(w, WriteClass.ACTS), [act], w.fixtures.get("contest_max_depth"))
    if encounter:
        ev = ev + d.encounter(mint_token(w, WriteClass.ACTS), ev, w.fixtures.get("contest_max_depth"))
    w.log.extend(ev)
    return ev
def report(tag, w, ev, extra=""):
    rd = S.readers_for(w)
    codes = [c for e in ev for c in S.classify(e, rd)]
    print(json.dumps({"case": tag, "kinds": [e.kind for e in ev], "degrees": sorted({str(e.degree) for e in ev}),
                      "codes": [f"{c}-{s}" if s else c for c, s in codes], "extra": extra}))

# 1. a rising: Varfell's duke marches on a Crown town with 5 defenders, n act ids (fresh world each), outcome census
for tgt in ("set_s_001", "set_s_003"):
    bands = Counter(); hold_moved = 0
    for i in range(6):
        w, d = world()
        h0 = Q.holder_faction_of(w, tgt)
        ev = fold(w, d, Act(id=f"g5_mR_{tgt}_{i}", actor=VARF, verb="march", payload={"subject": tgt}, via="off_duke_varfell"))
        bands[tuple(sorted({e.kind for e in ev}))] += 1
        hold_moved += Q.holder_faction_of(w, tgt) != h0
        if i == 0: report(f"march R (Varfell duke) on {tgt} [{h0}, defenders {len(Q.mustered(w, tgt, h0))}]", w, ev,
                          f"holder after {Q.holder_faction_of(w, tgt)}")
    print(json.dumps({"case": f"march R on {tgt}, 6 act ids", "outcomes": {str(k): v for k, v in bands.items()}, "holder_changed": hold_moved}))
# 2. outside power and authority
w, d = world(); ev = fold(w, d, Act(id="g5_mO", actor=KATE, verb="march", payload={"subject": "set_s_001"}, via="off_katepano"))
report("march O (Altonian katepano) on set_s_001", w, ev, f"holder after {Q.holder_faction_of(w, 'set_s_001')}")
w, d = world(); ev = fold(w, d, Act(id="g5_mA", actor=KING, verb="march", payload={"subject": "set_s_026"}, via="off_king"))
report("march A (King) on set_s_026 [Varfell]", w, ev, f"holder after {Q.holder_faction_of(w, 'set_s_026')}")
# 3. after an unopposed rising march, can the rising seize / raze the town?
w, d = world()
fold(w, d, Act(id="g5_mR2", actor=VARF, verb="march", payload={"subject": "set_s_003"}, via="off_duke_varfell"))
for verb, via in (("seize", "off_duke_varfell"), ("raze", "off_duke_varfell"), ("requisition", "off_duke_varfell")):
    pay = {"subject": "set_s_003"}
    if verb == "requisition": pay.update({"kind": "grain", "amount": 1})
    ev = fold(w, d, Act(id=f"g5_{verb}", actor=VARF, verb=verb, payload=pay, via=via), encounter=False)
    report(f"{verb} by Varfell duke on set_s_003 after occupying it", w, ev, f"holder {Q.holder_faction_of(w, 'set_s_003')}")
# 4. raze on a town with no march first
w, d = world(); ev = fold(w, d, Act(id="g5_raze0", actor=VARF, verb="raze", payload={"subject": "set_s_026"}, via="off_duke_varfell"), encounter=False)
report("raze by Varfell duke on his own set_s_026", w, ev)
# 5. surrender: PROXY (rosters.MARCH_POSTURES widened in-process to admit `besiege`; shipped [storm])
orig = R.MARCH_POSTURES
import engine.season.seam.wrappers.mass_battle as MB
try:
    R.MARCH_POSTURES = tuple(orig) + ("besiege",)
    w, d = world()
    ev = fold(w, d, Act(id="g5_siege", actor=VARF, verb="march", payload={"subject": "set_s_001", "posture": "besiege"}, via="off_duke_varfell"))
    report("PROXY march R posture=besiege on set_s_001", w, ev)
    ev = fold(w, d, Act(id="g5_surr", actor=KING, verb="surrender", payload={"subject": "set_s_001"}, via="off_king"), encounter=False)
    report("PROXY surrender by King of set_s_001", w, ev, f"holder after {Q.holder_faction_of(w, 'set_s_001')}")
except Exception as e:
    print(json.dumps({"case": "PROXY siege/surrender", "error": repr(e)[:300]}))
finally:
    R.MARCH_POSTURES = orig
# 5b. surrender with no siege (shipped): expect a refusal
w, d = world(); ev = fold(w, d, Act(id="g5_surr0", actor=KING, verb="surrender", payload={"subject": "set_s_001"}, via="off_king"), encounter=False)
report("surrender by King of set_s_001, no siege (shipped)", w, ev)

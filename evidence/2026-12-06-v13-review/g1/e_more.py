"""G1 probe E -- where an arrest happens and who sees it; regard after punishment; does destroying the case file
weaken a DRAWN determination (counterfactual pair, same act ids). Hand-built. Scratch."""
import sys
sys.path.insert(0, "/tmp/claude-0/s/820534643000/scratchpad/g1"); sys.path.insert(0, "/home/user/ttrpg")
import a_custody as A, d_more as D, c_case as C
from collections import Counter
from engine.season.queries.world_q import event_place, place_of
from engine.season.queries.person_q import regard

w, d = A.world()
A.warrant(w, d, A.DUKE)
ev = D.fold_at(w, d, "Success", A.act("a1", "arrest", A.WATCHMAN, "off_watch", subject=A.DUKE))
print("E1 arrest.made place:", event_place(w, ev[0]), "| watchman at", place_of(w, A.WATCHMAN), "| Duke at", place_of(w, A.DUKE))
r0 = {who: round(regard(w.persons[who], A.WATCHMAN, w.fixtures), 3) for who in ("p_low", A.CLERK, A.DUKE, A.KING)}
D.witness(w, d, ev)
r1 = {who: round(regard(w.persons[who], A.WATCHMAN, w.fixtures), 3) for who in ("p_low", A.CLERK, A.DUKE, A.KING)}
print("   regard toward the arrester before/after WITNESS:", r0, "->", r1)

w, d = A.world()
A.fold(w, d, A.act("oc", "open_case", A.KING, "off_king", subject=A.CLERK))
ev = D.fold_at(w, d, "Success", A.act("dt", "determine", A.KING, "off_king", subject=A.CLERK))
r0 = {who: round(regard(w.persons[who], A.KING, w.fixtures), 3) for who in ("p_low", A.CLERK, A.WATCHMAN)}
D.witness(w, d, ev)
r1 = {who: round(regard(w.persons[who], A.KING, w.fixtures), 3) for who in ("p_low", A.CLERK, A.WATCHMAN)}
print("E2 determine (clerk bound) place:", event_place(w, ev[0]), "| regard toward the judge before/after WITNESS:", r0, "->", r1)

print("E3 drawn determine, case file kept vs destroyed (same act ids, n=40 each)")
for arm in ("kept", "destroyed"):
    c = Counter(); A.PIN["on"] = False
    for i in range(40):
        w, d = A.world()
        A.fold(w, d, A.act(f"oc{i}", "open_case", A.KING, "off_king", subject=A.CLERK))
        if arm == "destroyed":
            A.PIN["on"] = True
            A.fold(w, d, A.act(f"dr{i}", "destroy_record", A.KING, None, subject=w.docket[0]["case"]))
            A.PIN["on"] = False
        k = C.fold_enc(w, d, A.act(f"dt{i}", "determine", A.KING, "off_king", subject=A.CLERK))
        c[k[-1]] += 1
    A.PIN["on"] = True
    print("  ", arm, dict(c))

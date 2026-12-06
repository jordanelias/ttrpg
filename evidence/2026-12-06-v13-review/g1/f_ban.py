"""G1 probe F -- a determination under a seeded arrangement that disposes `detain` (legal_trial) or `ban` (tribunal):
which edge opens, and what a ban bars (move, oblige to the banning seat). Docket item hand-planted with the arrangement
(LABELLED PROXY for a carried petition / calendar slot). Pinned Success. Scratch."""
import sys
sys.path.insert(0, "/tmp/claude-0/s/820534643000/scratchpad/g1"); sys.path.insert(0, "/home/user/ttrpg")
import a_custody as A, d_more as D, c_case as C
from engine.season.loop.effects_information import _docket_item

for arr in (None, "legal_trial", "tribunal", "excommunication_deliberation"):
    w, d = A.world()
    w.docket.append(_docket_item(A.CLERK, arr, None)); from engine.season.data.matrix import Step; w.step = Step.RESOLVE
    ev = D.fold_at(w, d, "Success", A.act("dt", "determine", A.KING, "off_king", subject=A.CLERK))
    print(f"F1 arrangement={arr}: determine -> {[e.kind for e in ev]} clerk edges={C.edges(w, A.CLERK)}")
    if arr == "tribunal":
        print("   banned clerk move to S ->", A.fold(w, d, A.act("mv", "move", A.CLERK, None, to="S")))
        print("   banned clerk oblige (swear to off_king) ->", A.fold(w, d, A.act("ob", "oblige", A.CLERK, None, subject="off_king")))
        print("   King pardons the ban ->", A.fold(w, d, A.act("pd", "pardon", A.KING, "off_king", subject=A.CLERK)), C.edges(w, A.CLERK))
    if arr == "legal_trial":
        print("   convicted clerk move to S ->", A.fold(w, d, A.act("mv", "move", A.CLERK, None, to="S")))
w, d = A.world()
print("F2 control: unbanned clerk oblige to off_king ->", A.fold(w, d, A.act("ob", "oblige", A.CLERK, None, subject="off_king")),
      "| move to S ->", A.fold(w, d, A.act("mv", "move", A.CLERK, None, to="S")))

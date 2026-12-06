"""G8 CH arm 2: the same Church world, with the bench holders and (arm M) the accused given a live `commit` to the Church faction Proposition
(PROXY for realm membership: test fixture). Arms: M = accused is a Church member; N = accused is a non-member (control). Read CI true fold delta,
the accused's membership after the ban, `_of_church`, seating."""
from collections import Counter
from engine.season.tests.test_cr34_declared_disposal import _church_world, _determine_now, SEATS, PARTY
from engine.season.tests.test_u7_remit import _kinds
from engine.season.queries import world_q as Q
from engine.season.data import rosters as R
from engine.season.state.carriers import Tenure
from engine.season.decision import choose as C
CHP = R.church_faction()
from engine.season.state.carriers import Proposition
out = Counter()
for arm in ("M_member_accused", "N_nonmember_accused"):
    for s in range(6):
        w, d = _church_world()
        w.propositions[CHP] = Proposition(CHP, "HOLDS", "Church of Solmund", "is a faction of this world", True, 0)   # PROXY: the realm's faction Proposition
        for i, who in enumerate(SEATS.values()):
            w.add_tenure(Tenure(f"t_c_{i}", who, CHP, "commit", 0))
        if arm.startswith("M"):
            w.add_tenure(Tenure("t_c_acc", PARTY, CHP, "commit", 0))
        ci0 = Q.clock(w, 'church_influence')
        o = _determine_now(w, d, key=f"dx{s}")
        k = _kinds(o)
        banned = any(t.kind=='ban' and t.subject==PARTY and t.live for t in w.tenures)
        member_after = Q.faction_holding(w, PARTY) == CHP
        ofch = C._of_church(w.persons[PARTY])
        out[(arm, k[0], 'banned', banned, 'CI delta', Q.clock(w,'church_influence')-ci0, 'still church member', member_after, '_of_church', ofch)] += 1
for k,v in out.items(): print(v, k)

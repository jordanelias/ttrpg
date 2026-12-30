"""v19 small offices (the coordinator's branch after MOTION): a dead commander's army goes with the post; no seat confers a duke's own territory seat."""
from __future__ import annotations

from ..boot.realm import build_realm
from ..data.matrix import WriteClass
from ..loop.driver import SeasonDriver, mint_token
from ..queries import world_q
from ..state.carriers import Act
from .test_cp_t02_06_continuations import _kill

CONFESSOR, CONFESSOR_SEAT, INQUISITOR_SEAT, HEIR = "p_npc_021", "off_confessor", "off_senior_inquisitor", "p_npc_013"


def _confer(w, x):
    d = SeasonDriver(w)
    act = Act(f"so{x}", CONFESSOR, "confer", payload={"subject": INQUISITOR_SEAT, "to": HEIR}, via=CONFESSOR_SEAT)
    w.log.extend(d.resolve(mint_token(w, WriteClass.ACTS), [act], contest_max_depth=w.fixtures.get("contest_max_depth")))


def test_a_dead_commanders_army_goes_to_whoever_is_given_the_post():
    """game-state. The army the Senior Inquisitor died holding is the next one's, in the write that seats him, and is his to command."""
    for x in range(8):                       # the conferral is drawn; a lost one seats nobody
        w = build_realm(0)
        army = world_q.army_of(w, "fac_church_of_solmund")
        dead = world_q.hold_force(w, army).subject
        assert dead not in (CONFESSOR, HEIR)
        _kill(w, dead)
        assert world_q.hold_force(w, army) is None and army in w.estates[dead]["objects"]
        assert all(world_q.inherited_from(w, p, army) is None for p in w.persons)      # nobody takes it before the post is filled
        _confer(w, x)
        if world_q.hold_force(w, INQUISITOR_SEAT) is not None:
            break
    assert world_q.hold_force(w, army).subject == HEIR
    assert world_q.army_of(w, "fac_church_of_solmund") == army


def test_a_dukes_own_seat_is_claimed_with_the_duchy_and_conferred_by_no_seat():
    """game-state. The territory seat each duke holds opens to the claim of the duchy's title and to no conferral."""
    w = build_realm(0)
    checked = 0
    for t, title in (("off_lord_terr_T1", "off_duchess_hafenmark"), ("off_lord_terr_T8", "off_duchess_hafenmark"), ("off_lord_terr_T12", "off_duke_varfell")):
        assert w.offices[t].conferral == "inheritance" and title in world_q.claim_titles(w, t)
        checked += 1
    assert checked == 3

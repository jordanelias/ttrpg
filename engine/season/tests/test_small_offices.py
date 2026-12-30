"""v19 small offices (the coordinator's branch after MOTION): a dead commander's army goes with the post; a duke hands their own lord seat to a deputy and it goes with the duchy when they die."""
from __future__ import annotations

from ..boot.realm import build_realm
from ..data.matrix import WriteClass
from ..loop.driver import SeasonDriver, mint_token
from ..queries import world_q
from ..state import gate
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


def test_a_duke_hands_a_town_to_a_deputy_and_takes_it_back():
    """game-state (DEPUTIES). A holder passes on the lord seat they hold themselves; the duchy seat stays theirs; the same seat takes it back."""
    w = build_realm(0)
    duke, deputy, seat = "p_npc_050", "p_npc_008", "off_lord_terr_T8"
    assert world_q.hold_force(w, seat).subject == duke and not gate.holds_a_town(w, deputy)
    w.log.extend(SeasonDriver(w).resolve(mint_token(w, WriteClass.ACTS), [Act("dep_second", duke, "confer", payload={"subject": seat, "to": "p_npc_071"}, via="off_duchess_hafenmark")],
                                         contest_max_depth=w.fixtures.get("contest_max_depth")))
    assert world_q.hold_force(w, seat).subject == duke, "one who already sits as lord of a town was handed another"
    for verb, payload in (("confer", {"subject": seat, "to": deputy}), ("revoke", {"subject": seat})):
        for x in range(8):                       # both are drawn
            if (world_q.hold_force(w, seat) is None) == (verb == "revoke") and (verb == "revoke" or world_q.hold_force(w, seat).subject == deputy):
                break
            d = SeasonDriver(w)
            act = Act(f"dep{verb}{x}", duke, verb, payload=dict(payload), via="off_duchess_hafenmark")
            w.log.extend(d.resolve(mint_token(w, WriteClass.ACTS), [act], contest_max_depth=w.fixtures.get("contest_max_depth")))
        held = world_q.hold_force(w, seat)
        assert (held is not None and held.subject == deputy) if verb == "confer" else held is None, verb
        assert world_q.hold_force(w, "off_duchess_hafenmark").subject == duke


def test_a_dead_dukes_own_seat_goes_with_the_duchy_claim_and_no_seat_confers_it_meanwhile():
    """game-state (DEPUTIES). The seat the dead duke held waits on the claim; whoever takes the duchy takes it."""
    w = build_realm(0)
    duke, seat = "p_npc_050", "off_lord_terr_T8"
    _kill(w, duke)
    assert gate.waits_on_claim(w, w.offices[seat])
    heir = next(p for p in sorted(world_q.members_of(w, world_q.PARLIAMENT)) if any(t.object in gate.claim_titles(w, "off_duchess_hafenmark") for t in w.seat_holds(p)))
    d = SeasonDriver(w)
    for x in range(8):
        if world_q.hold_force(w, "off_duchess_hafenmark") is not None:
            break
        act = Act(f"claim{x}", heir, "succeed", payload={"subject": "off_duchess_hafenmark"})
        w.log.extend(d.resolve(mint_token(w, WriteClass.ACTS), [act], contest_max_depth=w.fixtures.get("contest_max_depth")))
    assert world_q.hold_force(w, "off_duchess_hafenmark").subject == heir == world_q.hold_force(w, seat).subject
    assert not gate.waits_on_claim(w, w.offices[seat])

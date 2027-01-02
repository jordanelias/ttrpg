"""v19 small offices (the coordinator's branch after MOTION): a dead commander's army goes with the post; a duke hands their own lord seat to a deputy and it goes with the duchy when they die."""
from __future__ import annotations

from ..boot.realm import build_realm
from ..data.matrix import Step, WriteClass
from ..data.rosters import HEAD_SEAT, is_stand_in
from ..loop.driver import SeasonDriver, mint_token
from ..queries import world_q
from ..state import gate
from ..state.carriers import Act, Tenure
from .test_cp_t02_06_continuations import _kill

CONFESSOR, CONFESSOR_SEAT, INQUISITOR_SEAT, HEIR = "p_npc_021", "off_confessor", "off_senior_inquisitor", "p_npc_010"      # the heir sits on no bench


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
    duke, deputy, seat = "p_npc_050", "p_npc_010", "off_lord_terr_T8"
    assert world_q.hold_force(w, seat).subject == duke and not gate.holds_a_town(w, deputy)
    out = SeasonDriver(w).resolve(mint_token(w, WriteClass.ACTS), [Act("dep_second", duke, "confer", payload={"subject": seat, "to": "p_npc_072"}, via="off_duchess_hafenmark")],
                                  contest_max_depth=w.fixtures.get("contest_max_depth"))
    w.log.extend(out)
    assert [e.kind for e in out] == ["confer.held"] and world_q.hold_force(w, seat).subject == duke, "one who already sits as lord of a town was handed another"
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
    kings = SeasonDriver(w).resolve(mint_token(w, WriteClass.ACTS), [Act("kings", "p_npc_020", "confer", payload={"subject": seat, "to": "p_npc_010"}, via="off_king")],
                                    contest_max_depth=w.fixtures.get("contest_max_depth"))
    w.log.extend(kings)
    assert world_q.hold_force(w, seat) is None and [e.kind for e in kings] in (["confer.unauthorized"], ["confer.no_basis"]), [e.kind for e in kings]
    heir = next(p for p in sorted(w.persons) if any(t.object in gate.claim_titles(w, "off_duchess_hafenmark") for t in w.seat_holds(p)))
    d = SeasonDriver(w)
    for x in range(8):
        if world_q.hold_force(w, "off_duchess_hafenmark") is not None:
            break
        act = Act(f"claim{x}", heir, "succeed", payload={"subject": "off_duchess_hafenmark"})
        w.log.extend(d.resolve(mint_token(w, WriteClass.ACTS), [act], contest_max_depth=w.fixtures.get("contest_max_depth")))
    assert world_q.hold_force(w, "off_duchess_hafenmark").subject == heir == world_q.hold_force(w, seat).subject
    assert not gate.waits_on_claim(w, w.offices[seat])


def _move_to(w, who, rung):
    for t in w.persons[who].tenures:
        if t.kind == "contain" and t.live:
            t.until = w.tick
    w.add_tenure(Tenure(f"t_at_{who}", who, rung, "contain", since=w.tick))
    w.discard_caches()


def test_a_town_is_offered_from_away_to_one_person_who_has_none_and_is_not_barred():
    """game-state (DEPUTIES). Who stands in their town is offered no hand-over of it; away, they are. No town is offered to one barred, or who has one already; their own they may always take back."""
    w = build_realm(0)
    duke, free, seat = "p_npc_050", "p_npc_010", "off_lord_terr_T8"
    duchess = w.persons[duke]
    _move_to(w, duke, "terr_T8")
    assert seat not in world_q.vacancies(w, duchess)
    _move_to(w, duke, "terr_T1")
    assert seat in world_q.vacancies(w, duchess)
    shut = lambda to: world_q.reach_query(w, duchess, {})("confer", {"subject": seat, "to": to}, "off_duchess_hafenmark").shut
    assert not shut(free) and shut("p_npc_072") and not shut(duke)
    w.add_tenure(Tenure("t_barred", free, "off_duchess_hafenmark", "ban", since=w.tick))
    w.discard_caches()
    assert shut(free)


def test_a_dead_queen_who_was_duchess_leaves_each_house_its_own_town():
    """game-state (DEPUTIES). Whoever takes one head seat of hers takes that house's town and not the other's."""
    w = build_realm(0)
    queen, king = "p_npc_050", "p_npc_020"
    for t in w.tenures:
        if t.kind == "hold" and t.live and t.object in ("off_king", "off_lord_terr_T1") and t.subject == king:
            t.until = w.tick
    w.discard_caches()
    for seat in ("off_king", "off_lord_terr_T1"):
        w.add_tenure(Tenure(f"t_q_{seat}", queen, seat, "hold", since=w.tick))
    w.discard_caches()
    w.tick = 1       # the King's ended holds are older than this death
    _kill(w, queen)
    heir = next(p for p in sorted(w.persons) if any(t.object in gate.claim_titles(w, "off_duchess_hafenmark") for t in w.seat_holds(p))
                and not any(t.object in gate.claim_titles(w, "off_king") for t in w.seat_holds(p)))
    d = SeasonDriver(w)
    for x in range(8):
        if world_q.hold_force(w, "off_duchess_hafenmark") is not None:
            break
        act = Act(f"claim{x}", heir, "succeed", payload={"subject": "off_duchess_hafenmark"})
        w.log.extend(d.resolve(mint_token(w, WriteClass.ACTS), [act], contest_max_depth=w.fixtures.get("contest_max_depth")))
    assert world_q.hold_force(w, "off_lord_terr_T8").subject == heir
    assert world_q.hold_force(w, "off_lord_terr_T1") is None and gate.waits_on_claim(w, w.offices["off_lord_terr_T1"])


def test_a_post_emptied_by_a_death_waits_a_season_for_its_stand_in_who_takes_nothing_from_the_successor():
    """game-state (ED-FA-0126). Nobody sits the season the holder dies; a stand-in sits after a full empty one, in no great seat and with no vote; the successor still gets the army."""
    w = build_realm(0)
    d = SeasonDriver(w)
    army = world_q.army_of(w, "fac_church_of_solmund")
    _kill(w, world_q.hold_force(w, army).subject)
    census = lambda: (setattr(w, "step", Step.CENSUS), d.census(mint_token(w, WriteClass.MATTER)))
    census()
    assert world_q.hold_force(w, INQUISITOR_SEAT) is None, "filled the season the holder died"
    w.tick += 1
    census()
    assert is_stand_in(world_q.hold_force(w, INQUISITOR_SEAT).subject)
    assert not [p for p in world_q.members_of(w) if is_stand_in(p)]
    assert not [t.object for t in w.tenures if t.kind == "hold" and t.live and is_stand_in(t.subject) and t.object in HEAD_SEAT.values()]
    for x in range(8):                       # the conferral is drawn
        w.step, w.frozen = Step.RESOLVE, False
        _confer(w, x)
        if world_q.hold_force(w, INQUISITOR_SEAT).subject == HEIR:
            break
    assert world_q.hold_force(w, INQUISITOR_SEAT).subject == HEIR == world_q.hold_force(w, army).subject

"""CR-76 (workplan v11, batch B11-S3): THE WORLD READING -- `queries/world_q.py`'s `flows_in`, `concluded`,
`within`, `presented`, `commensurate`, and `harness/strife.py`'s opening-to-terminal route check.

Every falsifier runs on a HAND-BUILT world (P9): the shipped realm, before B10-11, holds no live `detain` beyond
`arrest`, no `at_war` pair and no docketed matter a strand names, so those arms are exercised only here.

  1. Two realm-wide events while an era is open read as ONE era (two strands, one era holding both).
  2. A terminal move at the realm rung with no open referent concludes the era and frees the realm slot; the
     terminal missing leaves it open; a live `detain`, a docketed matter or (through a stand-in for the owner) an
     `at_war` pair among its parties leaves it open; a strand never concludes on its own opening move.
  3. A person within the realm flow whose ledger holds none of its moves is listed as within; a person under a
     root outside the realm is not.
  4. Two petitions sharing a matter open a strand holding both; two on different matters open none. The move
     that content-opens is never terminal (a third keeps the strand open; a later `matter.determined` closes
     it); a linking content opener still takes its earlier same-matter move, and merges the strand that move
     links to.
  4a. The era: a move on the foreign root is within none; a terminal at a duchy, or a lone realm-wide
     terminal, leaves it open. Rule (b): a later linked non-terminal move reopens a concluded strand; two
     factions not at war (the real `at_war`) leave it concluded. `presented` types a duchy's two slots and
     groups the rest under the era (hand-built reading); `incompatible_span` reads a `true` pair.
  5. `commensurate`: +1 (a `false` pair; a shared affiliation), -1 (a `true` pair), 0 (only `null`; none held).
  6. The route check names a planted gap: a verb removed from the resolvable set loses its pairs. The pair
     profile pairs only adjacent single-code moves.

CR-77 (same batch): THE PERSON READING -- `flows_known`, `concluded_known`, `open_referents_known`, over a
ledger built by hand (the witness's claims minted by the real deposit rule, `epistemic.claim_subjects`).
  7. A witness and a hearsay holder of the same events read different flows; an empty ledger reads none; a
     person within the realm flow whose ledger holds none of its moves reads none.
  8. Lacking the terminal claim, or holding only a `field.won`, he reads the strand open while the world's
     `concluded` reads it closed.
  9. The person-side open-referent test (named gap (1)): an arrest of a custody edge with no later release
     keeps his strand on that edge open, and the arrester is never read as restrained; the docket and war arms
     have no ledger source and are dropped, so a world docketed or at war does not hold his strand open.
 10. Named gap (2): a succession's deposit names its seat and joins a strand of his own on the seat; a
     petition's names no matter and joins nothing on it; neither opens a strand.
 11. His own two deeds link; two strangers' deeds do not. NO ACT STORE IS READ: with the act store and the
     log replaced by stubs that raise, and their readers patched to raise, both functions still answer.
 12. CONTROL: after one season of `build_realm(0)`, `flows_in` (with `terminal_for`) and `presented` leave the
     hash and the log length where they were, and the reading of a few planted holders is the same read twice
     and leaves the hash where it was. His reading of a record claim does not move when the
     record changes hands, and a dead arrester is no phantom restraint.
 13. The study's 16 links (`strife_moves.yaml: links`): the loader reads 6 robust and 10 stable and refuses each
     bad document; the windowed count skips an uncoded move and stops at 3 coded moves; strands planted in a link's
     order read above the seeded shuffled-order control and the same strands scrambled read lower; the
     leave-and-rejoin profile is exact on hand-built strands; `strands_block` prints the lines on a real run.

CR-78 (batch B11-S4): THE STAMP -- `flow_stakes`, appended to `questions_for`'s splice behind `Fixtures
stamp_flow_stakes`, built off at commit (1) and SHIPPED ON at commit (2).
 14. EXIT (planted): a person aware of a rising at his settlement finds that rung and its holder among his occasions
     (classed on the question he answers, and verbs form on them) with the switch on, and not with it off; a strand
     he reads concluded stamps nothing; the opening kind does not change what is stamped.
 15. MUTATION: a stake of a class outside the closed set (`Enemy`, an unrostered class, or none) is refused; the
     same stake under the whole roster would have been stamped, so the refusal is the closed set's.
 16. CONTROL: the switch set off explicitly reproduces the base `build_realm(0)` hash and the one-season seed-0
     hash (EQUAL checks only: both are taken where the switch's effect is nil), with the term never computed and
     the switch read, which are what discriminate.
 17. `Strand.rung` is not a source of stakes: a strand naming only a person stamps that person, not the place where
     he lives now (the rung is stamped only when a strand names it as a referent).
 18. The closed set stamps an Office a strand names and refuses a Record it names.
Each loop asserts that it asserted (`CLAUDE.md` §0.1 pt 2).
"""
import pytest

from engine.season.data import affiliations as A
from engine.season.data.rosters import DETAIN_KIND
from engine.season.epistemic import act_refs, claim_subjects
from engine.season.harness import probes as P
from engine.season.harness import strife as H
from engine.season.queries import world_q as W
from engine.season.state.carriers import Act, Claim, Event, Person, Record, Rung, StateChange, Tenure
from engine.season.state.ids import ROOT


def _world():
    """`tiny_world` (R realm > D duchy > S settlement > Hh hearth) plus three more duchies, each with a settlement,
    so a move naming two settlements in two duchies is realm-wide; and a root `F` outside the realm with `p_far`."""
    w = P.tiny_world()
    n = [0]

    def edge(sub, obj, kind):
        n[0] += 1
        w.add_tenure(Tenure(f"t_cr76_{n[0]}", sub, obj, kind, 0))
    for d, s in (("D2", "S2"), ("D3", "S3"), ("D4", "S4")):
        w.rungs[d] = Rung(d, "duchy")
        w.rungs[s] = Rung(s, "settlement")
        edge(d, "R", "contain")
        edge(s, d, "contain")
    w.rungs["F"] = Rung("F", "territory")
    w.persons["p_far"] = Person("p_far", "a foreigner")
    w.rungs["p_far"] = Rung("p_far", "person")
    edge("p_far", "F", "contain")
    return w


_DRAWN = object()


def ev(w, eid, kind, subjects, actor=None, verb="tell", payload=None, tick=1, degree=_DRAWN):
    """An Event on the log. B38.60: a kind that may conclude a strand (`W.CONCLUDING_KINDS`) carries a drawn `Success` unless a test says otherwise
    (`degree=None` is a verb that resolved without a roll; a named degree is the roll's)."""
    if degree is _DRAWN:
        degree = "Success" if kind in W.CONCLUDING_KINDS else None
    causes = [ROOT]
    if actor is not None:
        aid = f"a_{eid}"
        w.acts.append(Act(id=aid, actor=actor, verb=verb, payload=payload or {}))
        causes = [aid]
    e = Event(eid, kind, [P.apparatus_receipt(w, s, "set", "Event", "exists") for s in subjects], causes, tick, degree)
    w.log.append(e)
    return e


def _ceded_world():
    """`_world()` with a realm-wide defeat and its cession, both naming two parties: `(w, e1, e2)`."""
    w = _world()
    e1 = ev(w, "e1", "field.lost", ["S", "S2", "p_low", "p_mid"])
    e2 = ev(w, "e2", "rung.ceded", ["S", "S2", "p_low", "p_mid"], tick=2)
    return w, e1, e2


def _fake_war(monkeypatch, war=True):
    """Stand-ins: `p_low` and `p_mid` of two factions and, with `war`, the two at war. `at_war` is False for every
    pair the tree can build, and its own falsifier drives the real fold (`test_faction_q.py`); here the arm's
    WIRING is read through stand-ins for the owners."""
    monkeypatch.setattr(W, "faction_of", lambda w_, x: {"p_low": "fac_a", "p_mid": "fac_b"}.get(x))
    if war:
        monkeypatch.setattr(W, "at_war", lambda w_, a, b: {a, b} == {"fac_a", "fac_b"})


def test_two_realm_wide_events_read_as_two_strands_inside_one_era():
    w = _world()
    ev(w, "e1", "field.lost", ["S", "S2"])
    ev(w, "e2", "field.lost", ["S3", "S4"], tick=2)
    fl = W.flows_in(w)
    assert len(fl.strands) == 2, fl.strands                         # they share no referent and no step
    assert all(s.rung == "R" and not W.concluded(w, s) for s in fl.strands)
    (era,) = fl.eras                                                # v17 S4: no strand cuts an era
    assert era.name == "peace" and not era.concluded
    assert set(era.strands) == {s.id for s in fl.strands} == {"e1", "e2"}
    assert W.open_era(fl) == era


def test_a_terminal_move_with_no_open_referent_concludes_the_strand_and_frees_the_slot():
    w = _world()
    ev(w, "e1", "field.lost", ["S", "S2"])
    (s,) = W.flows_in(w).strands
    assert not W.concluded(w, s)                                    # the terminal missing: open still
    ev(w, "e2", "rung.ceded", ["S", "S2"], tick=2)                  # `concludes` kind, realm-wide, links by S
    (s,) = W.flows_in(w).strands
    assert W.concluded(w, s) and len(W.flows_in(w).eras) == 1
    ev(w, "e3", "field.lost", ["S3", "S4"], tick=3)                 # a realm-wide event after: a new strand, open
    first, second = W.flows_in(w).strands
    assert W.concluded(w, first) and not W.concluded(w, second)


def test_a_strand_never_concludes_on_its_own_opening_move():
    w = _world()
    ev(w, "e1", "rung.seized", ["S"])
    fl = W.flows_in(w, terminal=lambda e, a: True)
    (s,) = fl.strands
    assert len(s.moves) == 1 and not s.moves[0].terminal and not W.concluded(w, s)   # B12a.04: opening is never terminal


def test_a_move_outside_the_realm_is_within_no_era():
    w = _world()
    ev(w, "e1", "field.lost", ["F"])                                # on the foreign root
    fl = W.flows_in(w)
    assert len(fl.strands) == 1 and fl.strands[0].rung == "F"       # a strand of its own
    assert [e.moves for e in fl.eras] == [()]                       # foreign is never within an era: the one era holds nothing
    ev(w, "e2", "field.lost", ["S", "S2"], tick=2)                  # control: a realm-wide move enters the era
    assert [m.event for m in W.flows_in(w).eras[-1].moves] == ["e2"]


def test_a_terminal_placed_under_the_realm_concludes_a_realm_strand():
    w = _world()
    ev(w, "e1", "field.lost", ["S", "S2"])
    ev(w, "e2", "rung.ceded", ["S"], tick=2)                        # terminal, links by S, placed under D
    fl = W.flows_in(w)
    (s,) = fl.strands
    assert s.moves[-1].terminal and s.moves[-1].place != "R" and W.concluded(w, s) and len(fl.eras) == 1


def test_a_one_move_realm_wide_terminal_leaves_the_strand_open():
    """B12a.04: the move that opens a strand is never terminal, so a one-move strand is never concluded, even
    where the stand-in reads every kind as terminal."""
    w = _world()
    ev(w, "e1", "field.lost", ["S", "S2"])
    fl = W.flows_in(w, terminal=lambda e, a: True)
    (s,) = fl.strands
    assert s.moves[0].opens and not s.moves[0].terminal and s.moves[0].place == "R" and not W.concluded(w, s)


def test_a_later_linked_move_reopens_a_concluded_strand():
    """Rule (b): the LATEST move decides. A terminal, then a linked non-terminal move: open again."""
    w = _world()
    ev(w, "e1", "field.lost", ["S"])
    ev(w, "e2", "rung.ceded", ["S"], tick=2)
    (s,) = W.flows_in(w).strands
    assert W.concluded(w, s)                                        # control: the terminal is latest
    ev(w, "e3", "field.lost", ["S"], tick=3)
    (s,) = W.flows_in(w).strands
    assert len(s.moves) == 3 and not s.moves[-1].terminal and not W.concluded(w, s)


def test_factions_not_at_war_leave_the_strand_concluded(monkeypatch):
    """The `at_war` arm's control: the parties have two factions, and the REAL owner finds them not at war."""
    w, _, _ = _ceded_world()
    _fake_war(monkeypatch, war=False)
    (s,) = W.flows_in(w).strands
    assert not W.at_war(w, "fac_a", "fac_b")
    assert W.open_referents(w, s.parties, s.referents) == [] and W.concluded(w, s)


def _mv(eid, ix, refs, place):
    return W.Move(eid, ix, "field.lost", None, frozenset(refs), place, True, False)


def _st(rung, *moves, parties=()):
    return W.Strand(moves[0].event, rung, tuple(moves), frozenset().union(*(m.referents for m in moves)),
                    frozenset(parties))


def test_a_restraint_its_own_acts_did_not_make_leaves_the_strand_concluded():
    """S3d (v17): a captive taken in an unrelated matter holds nothing open."""
    w, _, _ = _ceded_world()
    w.add_tenure(Tenure("t_other", "p_low", "off_duke", DETAIN_KIND, 2))
    ev(w, "e_other", "person.captured", ["t_other", "p_low"], actor="p_far", verb="capture", payload={"subject": "p_low"}, tick=2)      # a stranger to the quarrel took him
    (s,) = W.flows_in(w).strands
    assert "t_other" in W.restraint_openers(w) and W.open_referents(w, s.parties, s.referents, frozenset(m.event for m in s.moves)) == [] and W.concluded(w, s)


def _captured(w, captive, captor, tick):
    """A `person.captured` as `capture` writes it: the edge, and the act of the man who took them."""
    w.add_tenure(Tenure("t_cap", captive, "off_duke", DETAIN_KIND, tick))
    ev(w, "e_cap", "person.captured", ["t_cap", captive], actor=captor, verb="capture", payload={"subject": captive}, tick=tick)


def test_a_war_with_a_captive_of_it_still_held_reads_open_until_the_release():
    from engine.season.data.rosters import faction_prop_id
    foe = faction_prop_id("Hafenmark")
    w = _crowned()
    w.add_tenure(Tenure("t_haf", "p_low", "fac_hafenmark", "commit", 0))
    w.add_tenure(Tenure("t_val", "p_mid", "fac_valorsmark", "commit", 0))
    first = _war(w, "war_1", "fac_valorsmark", foe, tick=1)
    _captured(w, "p_low", "p_mid", 2)                                                  # taken between the two sides while it stands
    _release(w, "e_end", first, 3)
    assert [t.closed for t in W.troubles(w)] == [None]                                 # the commits have ended, the captive is held
    next(t for t in w.tenures if t.id == "t_cap").until = 5
    w.log.append(Event("e_free", "detention.ended", [P.apparatus_receipt(w, "t_cap", "set", "Tenure", "until")], [ROOT], 5))
    assert [(t.closed, t.closed_season) for t in W.troubles(w)] == [("e_free", 5)]


def test_a_captive_taken_in_an_unrelated_matter_does_not_hold_a_war_open():
    from engine.season.data.rosters import faction_prop_id
    w = _crowned()
    w.add_tenure(Tenure("t_haf", "p_low", "fac_hafenmark", "commit", 0))
    first = _war(w, "war_1", "fac_valorsmark", faction_prop_id("Hafenmark"), tick=1)
    _captured(w, "p_far", "p_mid", 2)                                                  # neither on a side of this war
    _release(w, "e_end", first, 3)
    assert [t.closed for t in W.troubles(w)] == ["e_end"]
    w = _crowned()
    w.add_tenure(Tenure("t_haf", "p_low", "fac_hafenmark", "commit", 0))
    w.add_tenure(Tenure("t_val", "p_mid", "fac_valorsmark", "commit", 0))
    first = _war(w, "war_1", "fac_valorsmark", faction_prop_id("Hafenmark"), tick=1)
    _release(w, "e_end", first, 3)
    _captured(w, "p_low", "p_mid", 3)                                                  # between the two sides, but after the peace of that season
    assert [t.closed for t in W.troubles(w)] == ["e_end"]


def test_a_quarrel_whose_other_side_is_wholly_dead_with_no_kin_is_over():
    for kin in (False, True):
        w = _world()
        if kin:
            w.add_tenure(Tenure("t_kin", "p_other", "p_mid", "kin", 0, payload="parent"))
        e = ev(w, "e1", "field.lost", ["S", "p_mid"], actor="p_low", verb="fight", tick=1)
        ev(w, "e_died", "person.died", ["p_mid"], tick=2)
        for t in w.tenures:
            if t.kind == "kin" and t.object == "p_mid":
                t.until = 2                                                             # the death cascade closes it
        w.persons.pop("p_mid")
        (s,) = [s for s in W.flows_in(w).strands if e.id in {m.event for m in s.moves}]
        assert W.concluded(w, s) is (not kin), kin


def _kill(w, eid, who, tick):
    ev(w, eid, "person.died", [who], tick=tick)
    for t in w.tenures:
        if t.object == who and t.live:
            t.until = tick
    w.persons.pop(who)


def test_retaliation_does_not_hide_that_the_other_side_is_gone_and_a_later_opening_reopens_it():
    w = _world()
    ev(w, "e1", "field.lost", ["S", "p_mid"], actor="p_low", verb="fight", tick=1)
    ev(w, "e2", "field.lost", ["S", "p_low"], actor="p_mid", verb="fight", tick=2)       # the other side strikes back
    _kill(w, "e_died", "p_mid", 3)
    (s,) = [s for s in W.flows_in(w).strands if "e1" in {m.event for m in s.moves}]
    assert W.concluded(w, s)
    ev(w, "e3", "field.lost", ["S", "p_low"], actor="p_high", verb="fight", tick=4)      # a new quarrel on the living side
    (s,) = [s for s in W.flows_in(w).strands if "e1" in {m.event for m in s.moves}]
    assert not W.concluded(w, s)


def test_the_instrument_classes_a_strand_that_ended_with_no_terminal_move():
    w = _world()
    ev(w, "e1", "field.lost", ["S", "p_mid"], actor="p_low", verb="fight", tick=1)
    _kill(w, "e_died", "p_mid", 2)
    (s,) = W.flows_in(w).strands
    assert H.closure_class(w, s) == "threshold"                                       # the death has no causing act


def test_a_death_that_leaves_a_side_with_nobody_ends_a_realm_quarrel():
    w = _crowned()
    ev(w, "e1", "field.lost", ["S", "S2"], actor="p_low", verb="fight", tick=1)
    (s,) = W.flows_in(w).strands
    assert not W.concluded(w, s)                                                       # control: it stands before the death
    _kill(w, "e_died", "p_low", 2)
    (s,) = W.flows_in(w).strands
    assert W.concluded(w, s)


def test_the_instrument_classes_the_death_that_ended_it_not_an_earlier_terminal_move():
    w = _world()
    ev(w, "e1", "field.lost", ["S", "p_mid"], actor="p_low", verb="fight", tick=1)
    ev(w, "e2", "rung.ceded", ["S", "p_mid"], actor="p_low", tick=2)
    (s,) = W.flows_in(w).strands
    assert H.closure_class(w, s) != "threshold"                                       # control: the act of the cession closed it
    _kill(w, "e_died", "p_mid", 3)
    (s,) = W.flows_in(w).strands
    assert s.moves[-1].event == "e_died" and H.closure_class(w, s) == "threshold"


def test_a_quarrel_holds_open_on_a_captive_taken_by_force_between_its_sides():
    w = _world()
    ev(w, "e1", "field.lost", ["S", "p_mid"], actor="p_low", verb="fight", tick=1)
    w.add_tenure(Tenure("t_cap", "p_mid", "off_duke", DETAIN_KIND, 2))
    ev(w, "e_cap", "person.captured", ["t_cap", "p_mid"], actor="p_low", verb="capture", payload={"subject": "p_mid"}, tick=2)
    ev(w, "e2", "rung.ceded", ["S", "p_mid"], tick=3)
    (s,) = [s for s in W.flows_in(w).strands if "e1" in {m.event for m in s.moves}]
    assert not W.concluded(w, s)
    next(t for t in w.tenures if t.id == "t_cap").until = 4
    assert W.concluded(w, s)                                                           # control: released, it closes


def test_a_contest_is_over_when_a_claimant_dies_without_kin():
    w = _crowned()
    ev(w, "e_close", "tenure.closed", [_SEAT], tick=1)
    ev(w, "c1", "succession.claimed", ["S"], actor="p_low", verb="claim", payload={"subject": _SEAT}, tick=2)
    ev(w, "c2", "succession.claimed", ["S"], actor="p_mid", verb="claim", payload={"subject": _SEAT}, tick=3)
    assert [t.closed for t in W.troubles(w) if t.kind == "contested"] == [None]
    _kill(w, "e_died", "p_mid", 4)
    assert [(t.closed, t.closed_season) for t in W.troubles(w) if t.kind == "contested"] == [("e_died", 4)]


def test_a_contest_whose_first_claimant_died_before_the_second_claim_does_not_close_before_it_opens():
    w = _crowned()
    ev(w, "e_close", "tenure.closed", [_SEAT], tick=1)
    ev(w, "c1", "succession.claimed", ["S"], actor="p_low", verb="claim", payload={"subject": _SEAT}, tick=2)
    _kill(w, "e_died", "p_low", 3)
    ev(w, "c2", "succession.claimed", ["S"], actor="p_mid", verb="claim", payload={"subject": _SEAT}, tick=4)
    assert [(t.closed, t.closed_season) for t in W.troubles(w) if t.kind == "contested"] == [("c2", 4)]


def test_his_restraint_arm_ignores_a_restraint_the_strand_did_not_make():
    w = _world()
    w.add_tenure(Tenure("t_cust", "p_other", "off_duke", DETAIN_KIND, 1))
    hold(w, "p_mid", "p_other", "arrest.made", when=1)
    p = w.persons["p_mid"]
    assert W.open_referents_known(w, p, {"p_other"}) == []
    assert W.open_referents_known(w, p, {"p_other"}, moves=frozenset(c.id for c in p.ledger)) == [("restrained", "p_other")]


def test_a_quarrel_ended_by_a_wipe_out_stays_over_though_later_moves_join_the_strand():
    w = _crowned()
    ev(w, "e1", "field.lost", ["S", "p_mid"], actor="p_low", verb="fight", tick=1)
    ev(w, "e2", "rung.ceded", ["S", "p_mid"], tick=2)
    _kill(w, "e_died", "p_low", 3)
    ev(w, "e3", "march.declared", ["S", "p_high"], actor="p_high", verb="march", tick=4)
    (s,) = W.flows_in(w).strands
    assert W.concluded(w, s)


def _quarrel(w):
    (s,) = [s for s in W.flows_in(w).strands if "e1" in {m.event for m in s.moves}]
    return s


def test_releasing_the_captive_does_not_reopen_a_settled_quarrel():
    w = _crowned()
    ev(w, "e1", "field.lost", ["S", "p_mid"], actor="p_low", verb="fight", tick=1)
    w.add_tenure(Tenure("t_cap", "p_mid", "off_duke", DETAIN_KIND, 1))
    ev(w, "e_cap", "arrest.made", ["t_cap", "p_mid"], actor="p_low", verb="arrest", payload={"subject": "p_mid"}, tick=1)
    ev(w, "e2", "rung.ceded", ["S", "p_mid"], tick=2)
    next(t for t in w.tenures if t.id == "t_cap").until = 3
    ev(w, "e_free", "detention.ended", ["t_cap", "p_mid"], actor="p_high", verb="pardon", tick=3)
    s = _quarrel(w)
    assert "e_free" in {m.event for m in s.moves} and W.concluded(w, s)


def test_a_quarrel_an_arrest_opened_ends_when_the_prisoner_dies_without_kin():
    w = _world()
    w.add_tenure(Tenure("t_cap", "p_mid", "off_duke", DETAIN_KIND, 1))
    ev(w, "e1", "arrest.made", ["t_cap"], actor="p_low", verb="arrest", payload={"subject": "p_mid"}, tick=1)
    _kill(w, "e_died", "p_mid", 2)
    assert W.concluded(w, _quarrel(w))                       # the dead Tenure's raw id is nobody, not a living man


def test_the_opposing_side_does_not_carry_the_dead_man_s_quarrel():
    w = _world()
    w.add_tenure(Tenure("t_kin", "p_low", "p_mid", "kin", 0, payload="sibling"))        # the killer is the dead man's brother
    ev(w, "e1", "field.lost", ["S", "p_mid"], actor="p_low", verb="fight", tick=1)
    _kill(w, "e_died", "p_mid", 2)
    assert W.concluded(w, _quarrel(w))


def test_a_second_side_wiped_out_after_a_reopening_ends_it_again():
    w = _world()
    ev(w, "e1", "field.lost", ["S", "p_mid"], actor="p_low", verb="fight", tick=1)
    _kill(w, "e_died1", "p_mid", 2)
    ev(w, "e3", "field.lost", ["S", "p_low"], actor="p_high", verb="fight", tick=3)     # reopened
    assert not W.concluded(w, _quarrel(w))
    _kill(w, "e_died2", "p_low", 4)
    assert W.concluded(w, _quarrel(w))


def test_a_quarrel_settled_first_is_dated_at_the_settlement_not_a_later_death():
    w = _world()
    ev(w, "e1", "field.lost", ["S", "p_mid"], actor="p_low", verb="fight", tick=1)
    ev(w, "e2", "rung.ceded", ["S", "p_mid"], tick=2)
    _kill(w, "e_died", "p_low", 30)
    assert W.strand_closing(w, _quarrel(w)).id == "e2"


def test_presented_types_a_duchy_s_two_slots_and_groups_the_rest_under_the_era():
    """A1, A2 on a hand-built reading (`flows_in` merges any strand sharing a referent with an era move into
    that move's strand, so a duchy tributary is built here by hand). At duchy D: a TRIBUTARY (shares S2 with
    the era's realm-rung move), an ISOLATE that outranks it on moves, and a third strand that outranks the
    tributary on recency. Untyped, the top two by rank would be the isolate and the third; typed, the
    tributary and the isolate are presented and the third is grouped under the open era."""
    w = _world()
    era_move = _mv("e0", 0, {"S2", "S3"}, "R")
    era_strand = _st("R", era_move)
    trib = _st("D", _mv("t1", 1, {"S2"}, "S"))
    iso = _st("D", _mv("i1", 2, {"Hh"}, "Hh"), _mv("i2", 3, {"Hh"}, "Hh"))
    third = _st("D", _mv("x1", 4, {"D"}, "S"))
    era = W.Era("e0", (era_move,), ("e0",), False)
    fl = W.Flows((era_strand, trib, iso, third), (era,))
    assert sorted((trib, iso, third), key=W.slot_rank) == [iso, third, trib]
    slots, grouped = W.presented(w, fl)
    assert set(slots["D"]) == {"t1", "i1"} and len(slots["D"]) == W.flow_capacity("duchy") == 2
    assert grouped["x1"] == "e0" and grouped["e0"] == "e0"
    assert W.flow_capacity(W.REALM_KIND) == 1 and "R" not in slots


def test_incompatible_span_reads_a_true_pair_among_the_living_parties():
    w = _world()
    w.persons["p_low"].conviction = {"solmund_orthodoxy": 3}
    w.persons["p_mid"].conviction = {"thread_truth": 3}
    s = _st("D", _mv("m1", 0, {"S"}, "S"), parties=("p_low", "p_mid"))
    assert W.incompatible_span(w, s)
    w.persons["p_mid"].conviction = {"solmund_orthodoxy": 2}        # control: a shared affiliation
    assert not W.incompatible_span(w, s)


def test_an_open_referent_keeps_the_era_open(monkeypatch):
    cases = ["detain", "docket", "at_war"]

    def check(arm, monkeypatch):
        w, _, _ = _ceded_world()
        assert W.concluded(w, W.flows_in(w).strands[0])                  # control: with nothing open it concludes
        if arm == "detain":
            w.add_tenure(Tenure("t_cr76_held", "p_low", "off_duke", DETAIN_KIND, 2))
            ev(w, "e_taken", "arrest.made", ["t_cr76_held", "p_low", "p_mid"], tick=2)      # the strand's own act made it
            ev(w, "e3", "rung.ceded", ["S", "S2", "p_low", "p_mid"], tick=3)                # and a terminal move lands after
        elif arm == "docket":
            w.docket.append({"date": None, "matter": "S2", W.DOCKET_ARRANGEMENT: None, W.DOCKET_PETITION: None})
        else:
            _fake_war(monkeypatch)
        fl = W.flows_in(w)
        s0 = fl.strands[0]
        assert not W.concluded(w, s0), arm
        assert W.open_referents(w, s0.parties, s0.referents, frozenset(m.event for m in s0.moves)), arm

    failures = []
    for case in cases:
        try:
            with monkeypatch.context() as m:
                check(case, m)
        except (AssertionError, pytest.fail.Exception) as exc:
            failures.append(f"{case!r}: {exc}")
    assert not failures, failures


def test_a_person_within_the_realm_flow_need_not_hold_any_of_its_moves():
    w = _world()
    ev(w, "e1", "field.lost", ["S", "S2"])
    era = W.open_era(W.flows_in(w))
    persons, offices, _ = W.within(w, "R")                          # the era's rung is the realm
    moves = {m.event for m in era.moves}
    assert "p_other" in persons and not any(c.subject in moves or c.subject in {"S", "S2"}
                                            for c in w.persons["p_other"].ledger)
    assert "p_far" not in persons                                   # control: outside the realm, never within
    assert "off_duke" in offices


def _petition(w, rid, actor, terms, tick):
    w.records[rid] = Record(rid, "S", "petition", subject_matter={"terms": terms, "to": "p_high", "from": "S"})
    ev(w, f"e_{rid}", "petition.filed", [rid], actor=actor, verb="petition", payload={"subject": terms}, tick=tick)


def test_two_petitions_on_one_matter_open_a_strand_and_on_two_matters_none():
    same = _world()
    _petition(same, "rec_1", "p_low", "S", 1)
    assert W.flows_in(same).strands == ()                           # a lone petition is civic life
    _petition(same, "rec_2", "p_mid", "S", 2)
    (s,) = W.flows_in(same).strands
    assert [m.event for m in s.moves] == ["e_rec_1", "e_rec_2"] and s.moves[1].opens
    other = _world()
    _petition(other, "rec_1", "p_low", "S", 1)
    _petition(other, "rec_2", "p_mid", "S2", 2)
    assert W.flows_in(other).strands == ()


def test_a_content_opened_strand_is_open_at_birth_and_closes_on_a_later_terminal():
    """The move that content-opens is an opening move and is never terminal, so the movement two petitions make is open, a third keeps it open, and a later
    `matter.determined` on the matter (a `concludes` kind) with nothing open concludes it (the control)."""
    w = _world()
    assert not set(W.CONTENT_OPENING_KINDS) & W.CONCLUDING_KINDS         # B12a.05: a content opener concludes nothing
    _petition(w, "rec_1", "p_low", "S", 1)
    _petition(w, "rec_2", "p_mid", "S", 2)
    (s,) = W.flows_in(w).strands
    assert len(s.moves) == 2 and not s.moves[-1].terminal and not W.concluded(w, s)
    _petition(w, "rec_3", "p_other", "S", 3)
    (s,) = W.flows_in(w).strands
    assert len(s.moves) == 3 and not W.concluded(w, s)
    ev(w, "e_det", "matter.determined", ["S"], tick=4)
    (s,) = W.flows_in(w).strands
    assert s.moves[-1].kind == "matter.determined" and W.concluded(w, s)


def test_a_linking_content_opener_still_takes_its_earlier_same_matter_move():
    """(i) The second petition links to a strand already open (same doer); the first petition, parked, is taken
    into that strand with it."""
    w = _world()
    ev(w, "e_seize", "rung.seized", ["S3"], actor="p_mid", verb="seize")
    _petition(w, "rec_1", "p_low", "S", 2)
    _petition(w, "rec_2", "p_mid", "S", 3)
    (s,) = W.flows_in(w).strands
    assert [m.event for m in s.moves] == ["e_seize", "e_rec_1", "e_rec_2"]


def test_a_taken_earlier_move_merges_the_strand_it_links_to():
    """(ii) The first petition (p_low) parks; p_low then seizes another rung (a strand of his); the second
    petition (p_mid) opens the movement and takes the first, which links to p_low's strand: ONE strand."""
    w = _world()
    _petition(w, "rec_1", "p_low", "S", 1)
    ev(w, "e_seize", "rung.seized", ["S3"], actor="p_low", verb="seize", tick=2)
    _petition(w, "rec_2", "p_mid", "S", 3)
    (s,) = W.flows_in(w).strands
    assert [m.event for m in s.moves] == ["e_rec_1", "e_seize", "e_rec_2"] and s.id == "e_rec_1"
    # The pulled prior is the earliest move but not the one the strand opened on: the harness prints the
    # first OPENING move's kind, on the strand's line and on its era's, never `moves[0]`'s.
    assert not s.moves[0].opens and s.moves[1].opens
    out = H.strands_block(w, 0, resolvable=frozenset())
    (line,) = [ln for ln in out if ln.startswith("    e_rec_1 ")]
    assert "opening rung.seized " in line, line
    era_line = [ln for ln in out if ln.startswith("  era ")][-1]
    assert era_line.endswith("opening kinds beneath: rung.seized"), era_line


def test_two_deeds_of_one_doer_whose_first_opened_the_strand_still_link():
    """B12a.06 (A-45), the clause that must hold: a person's later deed joins a strand he STARTED, though it shares
    no referent with it (S and S3 sit in two duchies, no step apart)."""
    w = _world()
    ev(w, "e_seize", "rung.seized", ["S"], actor="p_low", verb="seize")
    ev(w, "e_cede", "rung.ceded", ["S3"], actor="p_low", verb="tell", tick=2)
    (s,) = W.flows_in(w).strands
    assert [m.event for m in s.moves] == ["e_seize", "e_cede"]


def test_a_non_opening_doers_unrelated_deed_no_longer_links():
    """B12a.06 (A-45), the clause that must not: `p_low` joins p_mid's strand by a shared referent only (he did not
    open it), then does an unrelated deed (S3); the doer clause no longer pulls it in, and a joining kind opens
    nothing of its own."""
    w = _world()
    ev(w, "e_seize", "rung.seized", ["S"], actor="p_mid", verb="seize")
    ev(w, "e_cede1", "rung.ceded", ["S"], actor="p_low", tick=2)
    ev(w, "e_cede2", "rung.ceded", ["S3"], actor="p_low", tick=3)
    (s,) = W.flows_in(w).strands
    assert [m.event for m in s.moves] == ["e_seize", "e_cede1"]
    assert "p_low" in s.parties


def test_a_pulled_earlier_move_is_an_opening_move_and_is_never_terminal():
    """A content opener's pulled prior is one of the movement's opening moves, so it is never terminal, though
    its kind is in `concludes`. p1 is placed at the realm (its terms under D3, the petition at S4) and links to
    nothing while the strand `e1` is open; p2 on the same terms content-opens and pulls p1."""
    w = _world()
    ev(w, "e1", "field.lost", ["S", "S2"])
    w.records["rec_1"] = Record("rec_1", "S4", "petition", subject_matter={"terms": "S3", "to": "p_high", "from": "S4"})
    ev(w, "e_rec_1", "petition.filed", ["rec_1"], actor="p_low", verb="petition", payload={"subject": "S3"}, tick=2)
    assert [s.id for s in W.flows_in(w).strands] == ["e1"]                               # p1 parked
    _petition(w, "rec_2", "p_mid", "S3", 3)
    (s,) = [s for s in W.flows_in(w).strands if s.id == "e_rec_1"]
    assert [m.event for m in s.moves] == ["e_rec_1", "e_rec_2"] and s.moves[0].place == "R"   # at the realm
    assert not s.moves[0].terminal


def test_a_planted_petition_petition_march_r_strand_does_not_read_concluded(monkeypatch):
    """B12a.04: an OPENING move is never terminal by ANY route (by kind, side, death verb or content), not only a
    content opener. The march of a challenger (side R) opens, and at code level (`H.terminal_for`: WN, `ends` 1) it
    is terminal; the strand two petitions make and it joins must not read concluded on it."""
    w = _world()
    _petition(w, "rec_1", "p_low", "S", 1)
    _petition(w, "rec_2", "p_mid", "S", 2)
    monkeypatch.setattr(W, "march_side", lambda w_, a: "R" if a is not None and a.verb == "march" else None)
    ev(w, "e_march", "march.declared", ["S"], actor="p_low", verb="march", payload={"subject": "S"}, tick=3)
    fl = W.flows_in(w, H.terminal_for(w))
    (s,) = fl.strands
    march = s.moves[-1]
    assert [m.event for m in s.moves] == ["e_rec_1", "e_rec_2", "e_march"]
    assert march.opens and H.terminal_for(w)(w.log[-1], W.causing_act(w, w.log[-1]))      # the kind-and-side test says terminal
    assert not march.terminal and not W.concluded(w, s)


def test_a_planted_requisition_to_matter_determined_strand_with_no_open_referent_reads_concluded():
    """The control of the same edit: a strand an opening kind starts still concludes on a later non-opening
    terminal move (`matter.determined`) when no referent stands open."""
    w = _world()
    ev(w, "e_req", "requisition.taken", ["S"])
    (s,) = W.flows_in(w, H.terminal_for(w)).strands
    assert s.moves[0].opens and not s.moves[0].terminal and not W.concluded(w, s)
    ev(w, "e_det", "matter.determined", ["S"], tick=2)
    (s,) = W.flows_in(w, H.terminal_for(w)).strands
    assert s.moves[-1].kind == "matter.determined" and s.moves[-1].terminal and W.concluded(w, s)


def _release_event(w, eid, tid, actor, tick, kind):
    """An Event as `_eff_release` earns it: its act, and a receipt on the closed edge's `until`."""
    w.acts.append(Act(id=f"a_{eid}", actor=actor, verb="release", payload={}))
    e = Event(eid, kind, [P.apparatus_receipt(w, tid, "set", "Tenure", "until")], [f"a_{eid}"], tick)
    w.log.append(e)
    return e


def test_a_release_of_a_creed_commit_is_a_move_and_a_routine_release_is_not():
    """B12a.05 (A-46, read as UNDECIDED (2) takes it): a `commitment.ended` whose closed edge is a `commit` to a
    faction's creed Proposition joins the strand it links to; any other `commitment.ended` is no move, and the
    kind-level `tenure.closed` is untouched. The keying reads the closed edge's kind and object: the releaser is
    `p_low` in every row."""
    from engine.season.data.rosters import FACTION_BY_PROP
    creed = sorted(FACTION_BY_PROP)[0]
    assert creed not in {"prop_a_cause", "off_duke"}

    def strand_moves(edge_kind, obj, event_kind):
        w = _world()
        w.add_tenure(Tenure("t_rel", "p_low", obj, edge_kind, 0))
        ev(w, "e1", "rung.seized", ["S"], actor="p_low", verb="seize")        # a strand `p_low`'s next deed links to
        _release_event(w, "e2", "t_rel", "p_low", 2, event_kind)
        (s,) = W.flows_in(w).strands
        return [m.event for m in s.moves]

    assert strand_moves("commit", creed, "commitment.ended") == ["e1", "e2"]      # a creed's release is a move
    assert strand_moves("commit", "prop_a_cause", "commitment.ended") == ["e1"]   # a routine release is not
    assert strand_moves("hold", creed, "commitment.ended") == ["e1"]              # keyed on the edge's kind too
    assert strand_moves("hold", "off_duke", "tenure.closed") == ["e1", "e2"]      # `tenure.closed`: untouched
    assert "commitment.ended" not in W.MOVE_KINDS                                 # and the kind stays in `never`


def test_arrest_then_petition_on_one_referent_does_not_read_concluded_at_the_person_reading():
    """B12a.05 (A-45, the source's edit-2 falsifier): a person holding `arrest.made` then `petition.filed` on one
    referent reads the strand open -- a petition is the movement's content, not its end. Control: the same
    strand ended by `rung.ceded` (a concession) reads concluded."""
    checked = 0
    for latest, want in (("petition.filed", False), ("succession.claimed", False), ("rung.ceded", True)):
        w = _world()
        hold(w, "p_low", "S", "arrest.made", when=1)
        hold(w, "p_low", "S", latest, when=2)
        p = w.persons["p_low"]
        (s,) = W.flows_known(w, p)
        assert [m.kind for m in s.moves] == ["arrest.made", latest]
        assert W.concluded_known(w, p, s) is want, latest
        assert ("S" in W.flow_stakes(w, p)) is (not want), latest                  # held open: stamped
        checked += 1
    assert checked == 3


def test_commensurate():
    cases = [
        ({"inner_tradition": 3}, {"thread_truth": 3}, 1),              # a `false` pair
        ({"altonian_civics": 2}, {"altonian_civics": 4}, 1),           # a shared affiliation (its pairs all null)
        ({"solmund_orthodoxy": 3}, {"thread_truth": 1}, -1),           # a `true` pair
        ({"solmund_orthodoxy": 3, "inner_tradition": 3}, {"thread_truth": 2}, -1),   # a `true` pair beside a `false`
        ({"solmund_orthodoxy": 3, "thread_truth": 1}, {"thread_truth": 2}, -1),      # a `true` pair beside a shared one
        ({"inner_tradition": 3}, {"einhir_restoration": 3}, 0),        # only `null` pairs
        ({}, {"thread_truth": 3}, 0),                                  # one holds none
        ({"thread_truth": 0}, {"solmund_orthodoxy": 5}, 0),            # 0 is not held
    ]

    def check(a, b, want):
        w = _world()
        w.persons["p_low"].conviction, w.persons["p_mid"].conviction = a, b
        assert W.commensurate(w, "p_low", "p_mid") == want == W.commensurate(w, "p_mid", "p_low")

    failures = []
    for case in cases:
        try:
            check(*case)
        except (AssertionError, pytest.fail.Exception) as exc:
            failures.append(f"{case!r}: {exc}")
    assert not failures, failures


def test_incompatibility_keeps_every_cell_and_incompatible_is_its_true_half():
    vals = set(A.INCOMPATIBILITY.values())
    assert vals == {True, False, None}
    assert A._load_incompatible() == A.INCOMPATIBLE


def test_the_route_check_names_a_planted_gap():
    from engine.season.loop.driver import resolvable_verbs
    ok = resolvable_verbs()
    def bare(resolvable):
        return set(H.routeless_pairs(H.opening_routes(H.MOVES, resolvable)))
    base = bare(ok)
    checked = 0
    for r in H.MOVES:
        if r["code"] not in H.terminal_codes(H.MOVES):
            continue
        verbs = {v for v, _ in H.route(r, ok)}
        if not verbs:
            continue
        lost = bare(ok - verbs) - base
        named = {(k, r["code"]) for k in H.opening_kinds() if H.opening_producers(k, ok - verbs)}
        assert named and named <= lost, r["code"]                   # every opening that still exists loses it
        checked += 1
    assert checked >= 10
    lost = bare(ok - {"requisition"}) - base
    assert {k for k, _ in lost} == {"requisition.taken"}             # the opening side, removed


def test_the_pair_profile_pairs_only_adjacent_single_code_moves():
    """C9b: a move with no code or several breaks the run; the codes either side of it are not adjacent."""
    assert H.pair_profile([[["A"], ["B", "C"], ["D"]]], shuffles=5) == []
    got = {p for p, _, _ in H.pair_profile([[["A"], ["B"], [], ["C"], ["D"], ["E"]]], shuffles=5)}
    assert got == {("A", "B"), ("C", "D"), ("D", "E")}               # control: pairs within each run


# --- CR-76: the study's 16 links and the leave-and-rejoin profile -------------------------------------------

def _links_doc():
    from engine.season.data.rosters import load_yaml
    from engine.season.harness import strife_data as D
    return load_yaml(D.STRIFE_MOVES_YAML.read_text(encoding="utf-8"))


def test_the_link_loader_reads_sixteen_links_and_refuses_each_bad_document():
    from engine.season.harness import strife_data as D
    links, flow = D.load_links()
    assert len(links) == 16 == len(D.load_links(_links_doc())[0])
    assert [l["tier"] for l in links].count("robust") == 6 and [l["tier"] for l in links].count("stable") == 10
    assert flow["leave_and_rejoin"] == 74 and flow["cases"] == 102

    def drop_last(d):
        d["links"].pop()

    def dup(d):
        d["links"][1] = dict(d["links"][0])

    def put(i, key, val):
        return lambda d: d["links"][i].__setitem__(key, val)

    bad = [(put(0, "a", "ZZ"), "no row"),                         # a code with no row
           (put(0, "a", "WA-R"), "side suffix"),                   # WA is not split by side
           (put(0, "b", "CA-X"), "side suffix"),                   # a suffix outside A/R/O
           (dup, "twice"),
           (put(0, "tier", "weak"), "tier"),
           (put(0, "cases", 99), "not counts"),                    # cases above `of`
           (drop_last, "not the study's 16"),
           (lambda d: d["links"].append(dict(d["links"][0], b="XE")), "not the study's 16")]
    checked = 0
    for mutate, why in bad:
        d = _links_doc()
        mutate(d)
        with pytest.raises(ValueError, match=why):
            D.load_links(d)
        checked += 1
    assert checked == len(bad) == 8


def test_a_window_of_three_coded_moves_skips_an_uncoded_move_and_reads_a_suffixed_link_at_its_base():
    one = [{"a": "CA-R", "b": "XE-R", "tier": "robust"}]
    def seen(seq):
        return H.link_profile([seq], one, shuffles=1)[0][1]
    assert seen([["CA"], [], ["X"], ["X"], ["XE"]]) == 1             # the empty move is skipped: XE is 3 coded moves on
    assert seen([["CA"], ["X"], ["X"], ["X"], ["XE"]]) == 0          # 4 on: outside the window
    assert seen([["XE"], ["CA"]]) == 0                               # a follows b, not the link's order
    assert seen([["CA", "XE"]]) == 0                                 # one move is not a before b
    assert seen([["CA"], ["XE"], ["CA"], ["XE"]]) == 1               # a strand is counted once, however many instances it holds


def test_a_link_with_an_end_no_strand_move_can_carry_prints_unreachable_and_an_empty_pair_prints_no_strand_carries_both():
    """DR, DA and FA reach no strand move (`_REACHABLE`), so a link on them reads 0 whatever the order: that is not
    `does not beat its control`. A link whose ends are reachable but which no strand shows says so; one that is shown and
    beaten by its control keeps the old words."""
    assert not ({"DR", "DA", "FA"} & H._REACHABLE) and {"CA", "XE", "IN"} <= H._REACHABLE   # the roster's own reach
    links = [{"a": "DR", "b": "IN", "tier": "robust"}, {"a": "CA-R", "b": "XE-R", "tier": "robust"},
             {"a": "WA", "b": "SB", "tier": "stable"}]
    seqs = [[["CA"], ["XE"]], [["SB"], ["WA"]]]
    lines = {ln.split()[0]: ln for ln in H.link_lines(seqs, links, shuffles=20) if " observed " in ln}
    assert len(lines) == 3
    assert "UNREACHABLE: DR" in lines["DR>IN"] and "does not beat" not in lines["DR>IN"]
    assert "UNREACHABLE" not in lines["CA-R>XE-R"] and "does not beat" not in lines["CA-R>XE-R"]
    assert "does not beat its control" in lines["WA>SB"]               # b before a in the one strand: observed 0, control above 0
    assert "no strand shows a then b" in H.link_lines([[["Z"]]], [links[1]], shuffles=5)[1]


def test_a_planted_real_order_reads_a_higher_windowed_count_than_the_same_strands_scrambled():
    """The card's falsifier: for each of the 16 links, strands planted in the link's order read above the seeded
    shuffled-order control, and the same strands scrambled (the pair reversed) read lower."""
    checked = 0
    for l in H.LINKS:
        a, b = H.base_code(l["a"]), H.base_code(l["b"])
        fill = [["Z1"], ["Z2"], ["Z3"], ["Z4"]]
        real = [[[a], [b]] + fill for _ in range(10)]
        scrambled = [[[b], [a]] + fill for _ in range(10)]
        ((_, r_obs, r_ctl),) = H.link_profile(real, [l], shuffles=100)
        ((_, s_obs, s_ctl),) = H.link_profile(scrambled, [l], shuffles=100)
        assert r_obs == 10 and r_obs > r_ctl > 0, (l, r_obs, r_ctl)
        assert s_obs == 0 and s_obs < r_obs, (l, s_obs)
        checked += 1
    assert checked == 16
    # the control is seeded: the same strands read the same control twice
    assert H.link_profile(real, [l], shuffles=20, seed=3) == H.link_profile(real, [l], shuffles=20, seed=3)


def test_the_flow_profile_counts_a_strand_that_leaves_and_rejoins_one_that_never_leaves_and_one_ending_off():
    ab_bc = [{"a": "A", "b": "B"}, {"a": "B", "b": "C"}]
    seqs = [[["A"], ["B"], ["X"], [], ["X"], ["X"], ["A"], ["B"]],     # on, on, off x3, on, on: leaves and rejoins
            [["A"], [], ["B"], ["C"]],                                 # on throughout
            [["A"], ["B"], ["X"], ["X"]],                              # leaves and ends off
            [[], []]]                                                   # no coded move: not a strand of the reading
    f = H.flow_profile(seqs, ab_bc)
    assert (f["strands"], f["left"], f["rejoined"], f["end_off"]) == (3, 2, 1, 1)
    assert f["departures"] == {"B": 2} and f["rejoins"] == {"A": 1}
    assert f["share"] == pytest.approx((4 / 7 + 1.0 + 2 / 4) / 3)
    assert H.flow_profile([], ab_bc)["strands"] == 0


def test_the_strands_block_prints_the_links_and_the_flow_profile_and_no_longer_says_not_transcribed():
    from engine.season.harness import populated
    from engine.season.boot.realm import build_realm
    w = build_realm(0)
    populated.run(seasons=1, w=w)
    before = w.content_hash()
    out = H.strands_block(w, 0)
    text = "\n".join(out)
    assert "NOT TRANSCRIBED" not in text and w.content_hash() == before
    link_ln = [ln for ln in out if " robust observed " in ln or " stable observed " in ln]
    assert len(link_ln) == 16
    dead = [ln.split()[0] for ln in link_ln if "UNREACHABLE" in ln]
    assert sorted(dead) == ["DA>WA", "DR>IN", "WN>DA", "WN>FA"]      # exactly the links on DR, DA and FA
    assert any("strands that leave and rejoin the flow:" in ln for ln in out)
    assert any("the study's own figures (reference): 74 of 102" in ln for ln in out)


# --- CR-77: the person reading ------------------------------------------------------------------------------

_N = [0]


def hold(w, pid, subject, kind, when=1, chain=(), doer=None, value=True):
    """Deposit one claim in `pid`'s ledger in the event-kind shape WITNESS writes (`predicate = kind`)."""
    _N[0] += 1                  # zero-padded: question ids tie-break lexicographically, so deposit order must sort
    c = Claim(f"c_cr77_{_N[0]:06d}", pid, subject, kind, value, when, "told_by" if chain else "firsthand", 50,
              "own", chain=chain, doer=doer)
    w.persons[pid].ledger.append(c)
    return c


def witness(w, pid, e):
    """What a witness of `e` holds: one claim per subject of the real deposit rule (`claim_subjects`, the
    shipped `both`), each stamped `doer` only on his own act, as `loop/witness.py` does."""
    a = W.causing_act(w, e)
    subs = claim_subjects(w, e, "both", act_refs(a))
    for s in subs:
        hold(w, pid, s, e.kind, when=e.emitted_at, doer=pid if a is not None and a.actor == pid else None)
    return subs


def reading(w, pid):
    p = w.persons[pid]
    return [(s.referents, W.concluded_known(w, p, s)) for s in W.flows_known(w, p)]


def read_ids(w, p):
    """His reading by identity: each strand's id, its move ids, and whether he reads it concluded."""
    return [(s.id, tuple(m.event for m in s.moves), W.concluded_known(w, p, s)) for s in W.flows_known(w, p)]


def test_a_witness_and_a_hearsay_holder_of_the_same_events_read_different_flows():
    w = _world()
    e1 = ev(w, "e1", "field.lost", ["S", "S2"])
    e2 = ev(w, "e2", "rung.ceded", ["S", "S2"], tick=2)
    (world_strand,) = W.flows_in(w).strands
    assert W.concluded(w, world_strand)
    assert witness(w, "p_mid", e1) and witness(w, "p_mid", e2)
    hold(w, "p_low", "S", "field.lost", chain=("p_mid",))           # told one claim of the first event
    seen, heard = reading(w, "p_mid"), reading(w, "p_low")
    assert seen and all(done for _, done in seen), seen               # he saw the cession
    assert heard == [(frozenset({"S"}), False)], heard                # he heard only of the defeat
    assert seen != heard
    # the stated limit: the witness's claims of one Event are several moves, one per subject
    assert {r for r, _ in seen} == {frozenset({"S"}), frozenset({"S2"})}


def test_an_empty_ledger_reads_no_flow():
    w = _world()
    ev(w, "e1", "field.lost", ["S", "S2"])
    assert W.flows_in(w).strands                                      # the world holds one
    assert W.flows_known(w, w.persons["p_low"]) == ()
    hold(w, "p_low", "S", "field.lost")                               # control: one claim, one strand
    assert len(W.flows_known(w, w.persons["p_low"])) == 1


def test_a_person_within_the_realm_flow_who_holds_none_of_its_moves_reads_no_realm_flow():
    w = _world()
    ev(w, "e1", "field.lost", ["S", "S2"])
    assert W.open_era(W.flows_in(w)) is not None
    persons, _, _ = W.within(w, "R")
    assert "p_other" in persons                                      # CR-76 lists him as within
    hold(w, "p_other", "S", "travel.moved")                           # a `never` kind on the same rung
    hold(w, "p_other", "S", "field.lost", value=False)                # a told denial is no move
    assert W.flows_known(w, w.persons["p_other"]) == ()
    hold(w, "p_mid", "S2", "field.lost")                              # control: holding a move, he reads it
    assert [s.referents for s in W.flows_known(w, w.persons["p_mid"])] == [frozenset({"S2"})]


def test_lacking_the_terminal_claim_he_reads_the_strand_open_while_concluded_reads_it_closed():
    w = _world()
    ev(w, "e1", "field.lost", ["S"])
    e2 = ev(w, "e2", "rung.ceded", ["S"], tick=2)
    (s,) = W.flows_in(w).strands
    assert W.concluded(w, s)
    hold(w, "p_low", "S", "field.lost")
    assert reading(w, "p_low") == [(frozenset({"S"}), False)]
    witness(w, "p_low", e2)                                           # control: the terminal lands, it closes
    assert reading(w, "p_low") == [(frozenset({"S"}), True)]


def test_holding_only_a_non_concluding_kind_he_reads_the_strand_open_while_concluded_reads_it_closed():
    """B12a.04: `field.won` is an opening kind and so never terminal in the world reading; the stand-in for a
    code-level terminal is a joining kind outside `concludes` (`detention.ended`, a pardon's code)."""
    w = _world()
    ev(w, "e1", "field.lost", ["S"])
    ev(w, "e2", "detention.ended", ["S"], tick=2, degree="Success")      # B38.60: a drawn Success, the stand-in's terminal kind
    # the world's terminal test is code-level (`harness/strife.py::terminal_for`); a stand-in reads this kind as terminal
    (s,) = W.flows_in(w, terminal=lambda e, a: e.kind == "detention.ended").strands
    assert W.concluded(w, s)
    hold(w, "p_low", "S", "field.lost", when=1)
    assert reading(w, "p_low") == [(frozenset({"S"}), False)]
    hold(w, "p_low", "S", "detention.ended", when=2)                  # both held: still no `concludes` kind
    assert reading(w, "p_low") == [(frozenset({"S"}), False)]
    assert "detention.ended" not in W.CONCLUDING_KINDS


def test_his_restraint_arm_reads_the_prisoner_and_never_the_arrester():
    """Named gap (1), the restraint arm (B27.03: a restraint edge is read as its two ends): the arrest's deposit names the arrester, the PRISONER and the seat; a release names the prisoner too. A strand on the
    prisoner stays open until a release lands after the arrest; the arrester's strand is not held open by his own arrest. The terminal claims are planted: nothing that concludes names the prisoner in shipped play."""
    checked = 0
    for release_tick, want in ((None, False), (2, True), (0, False)):
        w = _world()
        w.add_tenure(Tenure("t_cust", "p_low", "off_duke", DETAIN_KIND, 1))
        arrest = ev(w, "e_arrest", "arrest.made", ["t_cust"], actor="p_mid", verb="arrest",
                    payload={"subject": "p_low"})
        subs = witness(w, "p_other", arrest)
        assert set(subs) == {"p_mid", "p_low", "off_duke"}, subs     # the prisoner is named, and the edge's own id is not
        if release_tick is not None:
            free = ev(w, "e_free", "detention.ended", ["t_cust"], actor="p_high", verb="pardon",
                      payload={"subject": "p_low"}, tick=release_tick)
            assert "p_low" in witness(w, "p_other", free)
        for x in ("p_low", "p_mid"):
            hold(w, "p_other", x, "transfer.made", when=3)
        got = {tuple(r): done for r, done in reading(w, "p_other")}
        assert got[("p_low",)] is want, release_tick
        assert got[("p_mid",)] is True, release_tick                 # the arrester is not restrained
        # C16: a prisoner is told by the Tenure kind of an edge he is the subject of, never by who still lives -- the arrester
        # dead (gone from the cast) is no phantom restraint, and the prisoner reads as before.
        w.persons.pop("p_mid")
        assert {tuple(r): done for r, done in reading(w, "p_other")} == got, release_tick
        checked += 1
    assert checked == 3


def test_an_arrester_once_a_prisoner_is_not_restrained_by_the_arrest_he_made():
    """The arrester who was himself the subject of a restraint edge once (the warden jailed before): he SAW the arrester act in that lap (a `seen` claim naming him), and the arm does not read it as a
    restraint of him; the prisoner of the same arrest, in the same ledger, is read as restrained."""
    from engine.season.epistemic import Seen
    w = _world()
    w.add_tenure(Tenure("t_old", "p_mid", "off_duke", DETAIN_KIND, 0))      # the arrester was a prisoner once
    w.add_tenure(Tenure("t_cust", "p_low", "off_duke", DETAIN_KIND, 1))
    arrest = ev(w, "e_arrest", "arrest.made", ["t_cust"], actor="p_mid", verb="arrest", payload={"subject": "p_low"})
    witness(w, "p_other", arrest)
    p = w.persons["p_other"]
    # the stratum of the `arrest` row (`contested_physical`): a sighting of the arrester at ANOTHER stratum (giving, speaking) is not a sighting of the arrest (B27 close, `_KIND_STRATA` as `person_q.deed_doer` reads it)
    p.ledger.append(Claim("c_seen_other", "p_other", "p_low", "seen", Seen("binding_decision", None, "p_mid", None), 1, "firsthand", 50, "own"))
    assert W.open_referents_known(w, p, {"p_low", "p_mid"}, moves=frozenset(c.id for c in p.ledger)) == [("restrained", "p_low"), ("restrained", "p_mid")]      # CONTROL: a sighting at another stratum exonerates no one
    p.ledger.append(Claim("c_seen_arrest", "p_other", "p_low", "seen", Seen("contested_physical", None, "p_mid", None), 1, "firsthand", 50, "own"))
    assert W.open_referents_known(w, p, {"p_low", "p_mid"}, moves=frozenset(c.id for c in p.ledger)) == [("restrained", "p_low")]


def test_his_reading_of_a_record_claim_does_not_move_when_the_record_changes_hands():
    """C17: the person reading places containment referents only. A record's place in the world is its live
    holder's (`place_of`), so moving the record's `hold` to a person under another root must not move his
    strand: no claim landed."""
    w = _world()
    w.records["rec_x"] = Record("rec_x", "S", "petition", subject_matter={"terms": "S", "to": "p_high", "from": "S"})
    hold(w, "p_low", "rec_x", "record.seized")
    before = [s.rung for s in W.flows_known(w, w.persons["p_low"])]
    assert W.place_of(w, "rec_x") == "S"                              # the world places it at its own rung
    w.add_tenure(Tenure("t_cr77_rec", "p_far", "rec_x", "hold", 1))
    assert W.place_of(w, "rec_x") == "F"                              # the world now places it with its holder
    assert [s.rung for s in W.flows_known(w, w.persons["p_low"])] == before == [None]


def test_his_reading_places_a_person_referent_by_the_live_containment_tree():
    """A STATED LIMIT (the CR-77 header, `_StrifeReading.place`), pinned so it is observed: a person referent is
    placed by his LIVE home (`home_map`), so when the arrester travels the holder's strand moves with him though
    no claim landed. The revert is named at the limit; this test fails when it is taken."""
    w = _world()
    hold(w, "p_other", "p_mid", "arrest.made")
    assert [s.rung for s in W.flows_known(w, w.persons["p_other"])] == ["Hh"]
    for t in w.tenures:
        if t.kind == "contain" and t.subject == "p_mid" and t.live:
            t.until = 2
    w.add_tenure(Tenure("t_cr77_travel", "p_mid", "S2", "contain", 2))
    assert [s.rung for s in W.flows_known(w, w.persons["p_other"])] == ["S2"]


def test_a_move_reads_each_record_s_about_key_and_no_other():
    """What a document is about is `person_q.ABOUT_KEYS[<kind>]` (`terms` for a dispensation or petition,
    `proposition` for a faction sheet), read by `_move_referents` and never `terms` off every kind: a faction
    sheet contributes its proposition, a `cover` (keyed `terms`, about nothing) contributes no terms, and a
    dispensation's terms are still read (the control)."""
    from engine.season.queries.person_q import ABOUT_KEYS
    w = _world()
    w.records["rec_sheet"] = Record("rec_sheet", "S", "faction_sheet", subject_matter={
        "proposition": "prop_x", "members": [], "holdings": [], "seats": [], "head": None})
    w.records["rec_cover"] = Record("rec_cover", "S", "cover", subject_matter={"terms": "S3", "as": None})
    w.records["rec_disp"] = Record("rec_disp", "S", "dispensation", subject_matter={"terms": "S2", "to": "p_low",
                                                                                     "at": "S", "force": None})
    assert ABOUT_KEYS["faction_sheet"] != "terms" and "cover" not in ABOUT_KEYS
    rd = W._StrifeReading(w)
    got = {rid: W._move_referents(rd, Event(f"e_{rid}", "record.seized",
                                            [P.apparatus_receipt(w, rid, "set", "Event", "exists")], [ROOT], 1), None)
           for rid in ("rec_sheet", "rec_cover", "rec_disp")}
    assert got == {"rec_sheet": {"rec_sheet", "prop_x"}, "rec_cover": {"rec_cover"},
                   "rec_disp": {"rec_disp", "S2"}}, got


def test_an_arm_with_no_ledger_source_does_not_hold_his_strand_open(monkeypatch):
    """The docket and war arms (named gap (1)): the world reads the strand open, a docketed matter or the parties
    at war; he concludes on the terminal claim alone."""
    cases = ["docket", "at_war"]

    def check(arm, monkeypatch):
        w, e1, e2 = _ceded_world()
        assert W.concluded(w, W.flows_in(w).strands[0])                   # control: with nothing open it concludes
        if arm == "docket":
            case = ev(w, "e_case", "case.opened", ["rec_case"], actor="p_high", verb="open_case",
                      payload={"subject": "p_low"}, tick=2)
            w.docket.append({"date": None, "matter": "p_low", W.DOCKET_ARRANGEMENT: None, W.DOCKET_PETITION: None})
        else:
            _fake_war(monkeypatch)
        (s,) = W.flows_in(w).strands
        assert not W.concluded(w, s), arm                                 # the world: open
        witness(w, "p_other", e1)
        witness(w, "p_other", e2)
        if arm == "docket":
            assert "p_low" not in witness(w, "p_other", case)            # the case's deposit names no matter
        seen = reading(w, "p_other")
        assert len(seen) >= 2 and all(done for _, done in seen), (arm, seen)

    failures = []
    for case in cases:
        try:
            with monkeypatch.context() as m:
                check(case, m)
        except (AssertionError, pytest.fail.Exception) as exc:
            failures.append(f"{case!r}: {exc}")
    assert not failures, failures


def test_a_petition_deposit_does_not_carry_its_matter_so_it_never_attaches_on_it():
    """Named gap (2), the petition half: the deposit names the filer and the minted Record, not the `terms`
    (`claim_subjects` adds the act's `subject` only for an Event that wrote nothing), so even with a strand of
    his own on the matter the petitions do not join it. He holds no strand the world opened by content."""
    w = _world()
    _petition(w, "rec_1", "p_low", "S", 1)
    _petition(w, "rec_2", "p_mid", "S", 2)
    assert len(W.flows_in(w).strands) == 1                            # the world opens the movement by content
    checked = 0
    for e in list(w.log):
        subs = witness(w, "p_other", e)
        assert "S" not in subs and any(r in subs for r in ("rec_1", "rec_2")), (e.id, subs)
        checked += 1
    assert checked == 2
    assert W.flows_known(w, w.persons["p_other"]) == ()               # two petitions open nothing for him
    hold(w, "p_other", "S", "compliance.withheld", when=0)            # an `opens` claim on the matter
    (s,) = W.flows_known(w, w.persons["p_other"])
    assert [m.kind for m in s.moves] == ["compliance.withheld"]      # the petitions stay outside it


def test_a_succession_deposit_carries_its_seat_and_attaches_only_to_a_strand_he_opened():
    """Named gap (2), the succession half: the deposit reads the `hold` it opens as its two ends, so it names
    the seat; it joins a strand of his own that names the seat, and opens none."""
    w = _world()
    w.add_tenure(Tenure("t_cr77_claim", "p_mid", "off_duke", "hold", 2))
    e = Event("e_succ", "succession.claimed", [P.apparatus_receipt(w, "t_cr77_claim", "set", "Tenure", "since")], [ROOT], 2)
    w.log.append(e)
    assert "off_duke" in witness(w, "p_other", e)                     # the deposit names the seat
    assert W.flows_known(w, w.persons["p_other"]) == ()               # a joining kind alone opens nothing
    hold(w, "p_other", "off_duke", "record.seized", when=1)           # an `opens` claim naming the seat
    (s,) = W.flows_known(w, w.persons["p_other"])
    assert [m.kind for m in s.moves] == ["record.seized", "succession.claimed"]


def test_his_own_two_deeds_link_and_no_one_elses_do():
    for doer, strands in (("p_low", 1), (None, 2), ("p_mid", 2)):
        w = _world()
        hold(w, "p_low", "S", "rung.seized", when=1, doer=doer)
        hold(w, "p_low", "S3", "record.seized", when=2, doer=doer)
        assert len(W.flows_known(w, w.persons["p_low"])) == strands, doer


class _NoStore:
    """An act store or a log that refuses every read."""

    def _boom(self, *a, **k):
        raise AssertionError("the person reading read the act store or the log")
    __getattr__ = __iter__ = __len__ = __getitem__ = __contains__ = __bool__ = _boom


def test_the_person_reading_reads_no_act_store(monkeypatch):
    w = _world()
    e1 = ev(w, "e1", "rung.seized", ["S"], actor="p_low", verb="seize")
    e2 = ev(w, "e2", "rung.ceded", ["S", "S3"], tick=2)
    witness(w, "p_low", e1)
    witness(w, "p_low", e2)
    hold(w, "p_low", "S4", "record.seized", when=3, doer="p_low")
    # a prisoner he holds an arrest of: his referent is the subject of a RESTRAINT edge, so `open_referents_known` runs its
    # ledger scan under the stubs (rung referents return before it)
    w.add_tenure(Tenure("t_cust", "p_other", "off_duke", DETAIN_KIND, 1))
    witness(w, "p_low", ev(w, "e_arrest", "arrest.made", ["t_cust"], actor="p_mid", verb="arrest",
                           payload={"subject": "p_other"}))
    hold(w, "p_low", "p_other", "transfer.made", when=3)
    p = w.persons["p_low"]
    want = read_ids(w, p)
    assert want and not all(done for _, _, done in want)              # the stubs below meet a real reading, one held open by the scan
    assert W.open_referents_known(w, p, {"p_other"}, moves=frozenset(c.id for c in p.ledger)) == [("restrained", "p_other")]
    monkeypatch.setattr(w, "acts", _NoStore())
    monkeypatch.setattr(w, "log", _NoStore())
    from engine.season.state import attribution
    for mod in (W, attribution):
        for name in ("causing_act", "actor_of", "event_by_id"):
            monkeypatch.setattr(mod, name, _NoStore()._boom, raising=False)
    assert read_ids(w, p) == want


def test_concluded_known_refuses_a_strand_of_the_world_reading():
    w = _world()
    ev(w, "e1", "field.lost", ["S"])
    (s,) = W.flows_in(w).strands
    with pytest.raises(W.InstrumentDefect):
        W.concluded_known(w, w.persons["p_low"], s)


def test_control_the_realm_hash_holds_and_the_reading_is_the_same_read_twice():
    """The two readings over a REAL season: a hand-built world would miss the real log, act store and witness
    pipeline (ledgers ordered by landing, evicted, told at second hand), and the harness's code-level terminal
    test on a real log. At seed 0, one season, a person's reading is `()` exactly when his ledger holds no `opens`
    claim (asserted both ways; the world opens its strands by side and content only, `strife-01` §3 item 3); the
    read-twice control plants one `opens` claim under the first move claim of a few holders, so their real
    joining claims attach, and reads those holders twice."""
    from engine.season.harness import populated
    from engine.season.boot.realm import build_realm
    # B25.24 RE-PICK (the B10.99 precedent below): a petition goes to one lord and is not filed twice, so seed 0's one season no longer holds the `requisition.taken`
    # it held (B10.72); swept at one season, seeds 0-11: no seed holds a `requisition.taken` or a person with an `opens` claim, and only seed 11 holds a world strand
    # (side/content: the read of a person with no `opens` claim is `()`, which `opened` == {} asserts), so seed 11 is the seed whose season has a strand to read
    # R08.in/1 RE-PICK (the slate repair moved every seed's season): swept at one season, seed 11 no longer holds a strand and seed 0 does, so seed 0 is the seed read
    w = build_realm(0)
    populated.run(seasons=1, w=w)
    before, n_log = w.content_hash(), len(w.log)
    # the world reading, with the harness's code-level terminal test, and its presentation write nothing
    fl = W.flows_in(w, H.terminal_for(w))
    W.presented(w, fl)
    assert fl.strands and w.content_hash() == before and len(w.log) == n_log
    # the measurement, asserted: a person's reading is `()` exactly when his ledger holds no `opens` claim (B10.99 re-read: since
    # B10.72 a season at seed 0 holds a real `requisition.taken`, an `opens` kind, so nine persons now know a strand; none did)
    opened = {pid for pid, p in w.persons.items() if any(c.predicate in W.OPENS_KINDS and c.value is True for c in p.ledger)}
    assert len(w.persons) > 10
    assert {pid for pid, p in w.persons.items() if W.flows_known(w, p) != ()} == opened
    holders = []
    for pid, p in sorted(w.persons.items()):
        first_move = next((c for c in p.ledger if c.predicate in W.MOVE_KINDS and c.value is True), None)
        if first_move is not None:                                    # landed first: same tick, round 0, front
            c = hold(w, pid, first_move.subject, "field.lost", when=first_move.when)
            p.ledger.remove(c)
            p.ledger.insert(0, c)
            holders.append(p)
        if len(holders) == 8:
            break
    planted, before = len(holders), w.content_hash()
    first = [read_ids(w, p) for p in holders]
    second = [read_ids(w, p) for p in holders]
    assert planted > 0 and any(len(m) > 1 for v in first for _, m, _ in v), planted
    assert first == second
    assert w.content_hash() == before                                 # the reading writes nothing


# --- CR-78: the stamp (commit (1) built it off; commit (2) ships it on) ------------------------------------------

STAMP = "stamp_flow_stakes"


def _switch(monkeypatch, w, on):
    monkeypatch.setitem(w.fixtures._v, STAMP, on)


def _rising(opening="rung.seized"):
    """`_world()` with a rising at `S`, the settlement over `p_low`'s hearth: `p_high`, who lives at `S`, holds it
    (a `hold` edge the stamp never reads), and `p_low` witnessed an opening move naming the rung and its holder
    (the real deposit rule, one claim per subject, linked into one strand by `p_high`'s place)."""
    w = _world()
    w.add_tenure(Tenure("t_hold_S", "p_high", "S", "hold", 0))
    assert witness(w, "p_low", ev(w, "e_rise", opening, ["S", "p_high"])) == ["S", "p_high"]
    return w


def _occasions(w, pid):
    """The classed referents of the question he answers, and the `(verb, subject)` pairs formed on it."""
    from engine.season.decision import assemble
    from engine.season.decision.options import opening_set
    p = w.persons[pid]
    q = W.questions_for(w, p)[0]
    return set(q.classes), {(c.verb, c.subject) for c in opening_set(p, assemble(p, q, 12), q, w.fixtures)}


def test_cr78_a_person_aware_of_a_rising_at_his_settlement_finds_that_rung_and_its_holder_only_with_the_switch_on(
        monkeypatch):
    w = _rising()
    p = w.persons["p_low"]
    (s,) = W.flows_known(w, p)
    assert s.rung == "S" and not W.concluded_known(w, p, s)          # he holds it open, at his settlement
    assert W.flow_stakes(w, p) == ("S", "p_high")
    stake = {("S", "Rung"), ("p_high", "Person")}
    _switch(monkeypatch, w, False)
    off_classes, off_formed = _occasions(w, "p_low")
    _switch(monkeypatch, w, True)
    on_classes, on_formed = _occasions(w, "p_low")
    assert not off_classes & stake, off_classes
    assert stake <= on_classes, on_classes
    # the stamp changes which verbs form for him: something forms on the holder, which nothing did before
    assert not any(subj == "p_high" for _, subj in off_formed), off_formed
    assert any(subj == "p_high" for _, subj in on_formed), on_formed
    assert off_formed < on_formed
    # nobody else: a person whose ledger holds no move is stamped nothing, the switch on
    assert W.flow_stakes(w, w.persons["p_other"]) == ()
    # the opening kind is never read: another `opens` kind stamps the same stakes
    checked = 0
    for kind in sorted(W.OPENS_KINDS - {"rung.seized"}):
        if kind in W.CONCLUDING_KINDS:
            continue
        wk = _rising(kind)
        assert W.flow_stakes(wk, wk.persons["p_low"]) == ("S", "p_high"), kind
        checked += 1
    assert checked >= 3, checked
    # a strand he reads concluded is not held open, so it stamps nothing
    witness(w, "p_low", ev(w, "e_cede", "rung.ceded", ["S"], tick=2))
    (s,) = W.flows_known(w, p)
    assert W.concluded_known(w, p, s)
    assert W.flow_stakes(w, p) == ()
    on_classes, _ = _occasions(w, "p_low")
    assert not on_classes & stake, on_classes


def test_cr78_a_stake_of_a_class_outside_the_closed_set_is_refused(monkeypatch):
    from engine.season.data.rosters import REFERENT_CLASSES
    from engine.season.data.verbs import ENEMY_CLASS
    assert W.FLOW_STAKE_CLASSES < REFERENT_CLASSES and ENEMY_CLASS not in W.FLOW_STAKE_CLASSES
    assert "Flow" not in REFERENT_CLASSES                             # no `Flow` class exists to be stamped
    w = _rising()
    p = w.persons["p_low"]
    _switch(monkeypatch, w, True)
    real = w.class_of
    checked = 0
    for planted in (ENEMY_CLASS, "Flow", None):
        monkeypatch.setattr(w, "class_of", lambda x, c=planted: c if x == "p_high" else real(x))
        # the same stake under the whole roster is stamped (the mutation the closed set excludes) ...
        if planted in REFERENT_CLASSES:
            assert "p_high" in W.flow_stakes(w, p, classes=REFERENT_CLASSES), planted
        # ... and under the closed set it is refused, and the rung beside it still stamped
        assert W.flow_stakes(w, p) == ("S",), planted
        classes, _ = _occasions(w, "p_low")
        assert ("S", "Rung") in classes and not any(o == "p_high" for o, _ in classes), (planted, classes)
        checked += 1
    assert checked == 3
    monkeypatch.setattr(w, "class_of", real)
    assert W.flow_stakes(w, p) == ("S", "p_high")                    # control: unplanted, the holder is stamped
    # a stake of no class at all: a custody edge's Tenure id, the only referent of an `arrest.made` strand
    w.add_tenure(Tenure("t_cust", "p_other", "off_duke", DETAIN_KIND, 1))
    hold(w, "p_mid", "t_cust", "arrest.made")
    pm = w.persons["p_mid"]
    assert [x.referents for x in W.flows_known(w, pm)] == [frozenset({"t_cust"})]
    assert w.class_of("t_cust") is None and W.flow_stakes(w, pm) == ()
    W.questions_for(w, pm)                                            # and the stamp site does not raise on it


def test_cr78_strand_rung_is_not_a_source_of_stakes(monkeypatch):
    """`Strand.rung` is computed from the live home of every person a strand names (and is the realm root for a
    realm-wide strand, which no test here plants); it is no stake of the person's own reading, so it is not stamped."""
    w = _world()
    p = w.persons["p_low"]
    witness(w, "p_low", ev(w, "e_arrest", "rung.seized", ["p_high"]))
    (s,) = W.flows_known(w, p)
    assert s.rung is not None and s.referents == frozenset({"p_high"}), (s.rung, s.referents)
    assert W.flow_stakes(w, p) == ("p_high",), W.flow_stakes(w, p)      # the place he lives is no stake of its own
    assert s.rung not in W.flow_stakes(w, p)


def test_cr78_the_closed_set_stamps_an_office_and_refuses_a_record_a_strand_names():
    """The exclusions play can reach (`class_of` answers Person, Rung, Office, Site, Record or Proposition): an Office
    a strand names is a stake; a Record it names is not, though `class_of` knows it, so a class added to or removed
    from `FLOW_STAKE_CLASSES` is seen here."""
    w = _world()
    p = w.persons["p_low"]
    w.records["rec_1"] = Record("rec_1", "S", "petition", subject_matter={"terms": "S", "to": "p_high", "from": "S"})
    witness(w, "p_low", ev(w, "e_o", "rung.seized", ["off_duke", "rec_1"]))
    named = set().union(*(x.referents for x in W.flows_known(w, p)))
    assert {"off_duke", "rec_1"} <= named, named                       # the strands name both ...
    assert w.class_of("off_duke") == "Office" and w.class_of("rec_1") == "Record"
    assert W.flow_stakes(w, p) == ("off_duke",), W.flow_stakes(w, p)  # ... and only the Office is a stake
    assert "rec_1" in W.flow_stakes(w, p, classes=W.FLOW_STAKE_CLASSES | {"Record"})


# --- B38.57: the era -- who rules, whether the realm is troubled, and the turn rule ------------------------------------
from engine.season.loop.effects_migration import at_observed
from engine.season.state.carriers import Office

_SEAT = "off_king"                 # `rosters.yaml: factions.head_seat` for Valorsmark: a roster id, never renamed below


def _crowned(holder="p_king", pre=""):
    """`_world()` with `holder` holding the realm rung, committed to Valorsmark and seated on its head seat. `pre` prefixes
    every id this builds that is not a roster's (the rename falsifier)."""
    w = _world()
    w.offices[_SEAT] = Office(_SEAT, "King", "R", ["issue"], faction="Valorsmark")
    w.add_tenure(Tenure(f"{pre}t_commit", holder, "fac_valorsmark", "commit", 0))
    w.add_tenure(Tenure(f"{pre}t_realm", holder, "R", "hold", 0))
    w.add_tenure(Tenure(f"{pre}t_seat", holder, _SEAT, "hold", 0))
    return w


def _eras(w):
    return W.flows_in(w).eras


def _shape(eras):
    return [(e.rule[0], e.conditions, len(e.moves), e.concluded) for e in eras]


def test_there_is_always_one_era():
    checked = 0
    bare = _world()                                   # nobody holds the realm: no head seat to read
    (era,) = _eras(bare)
    assert era.rule[0] == "vacant" and era.conditions == () and era.opened_by is None and era.closed_by is None
    assert not era.concluded and W.open_era(W.flows_in(bare)) == era
    checked += 1
    w = _crowned()
    (era,) = _eras(w)
    assert era.rule == ("held", "p_king") and era.opened_by is None
    checked += 1
    for n in range(1, 4):                              # control: a quiet log reads one era at every length
        ev(w, f"q{n}", "field.lost", ["S"], tick=n)    # a settlement strand: no realm-rung strand, so no trouble
        assert len(_eras(w)) == 1 and _eras(w)[0].conditions == (), n
        checked += 1
    assert checked >= 5


def test_a_change_of_ruler_alone_cuts_no_era_and_three_in_a_peace_name_it_change():
    """R18: a new ruler cuts nothing. A peace in which the head seat passed to a new holder three times is named `change`; the name decides nothing."""
    w = _crowned()
    ev(w, "e_close", "tenure.closed", [_SEAT], tick=2)
    (era,) = _eras(w)
    assert era.rule[0] == "vacant" and era.name == "peace" and not era.concluded
    checked = 0
    for n, who in enumerate(("p_other", "p_low", "p_mid"), 1):
        w.add_tenure(Tenure(f"t_new{n}", who, _SEAT, "hold", 2 + n))
        ev(w, f"e_open{n}", "tenure.opened", [f"t_new{n}"], tick=2 + n)
        (era,) = _eras(w)
        assert era.rule == ("held", who) and era.name == ("change" if n == 3 else "peace"), (n, era.name)
        checked += 1
    assert checked == 3


def test_a_war_of_one_season_inside_a_peace_cuts_nothing_and_one_of_two_cuts_at_its_outbreak():
    from engine.season.data.rosters import faction_prop_id
    foe = faction_prop_id("Hafenmark")
    for stood in (1, 2):
        w = _crowned()
        first = _war(w, "war_1", "fac_valorsmark", foe, tick=2)
        _release(w, "e_end", first, 2 + stood - 1)
        ev(w, "e_after", "field.lost", ["S"], tick=3)
        w.tick = 3
        eras = _eras(w)
        if stood == 1:
            assert [(e.name, e.conditions) for e in eras] == [("peace", ("civil_war",))]
        else:
            assert [(e.name, e.opened_by) for e in eras] == [("peace", None), ("war", "e_war_1")]
            assert eras[1].conditions == ("civil_war",) and eras[0].closed_by == "e_war_1"


def test_a_peace_is_dated_to_the_last_resolution_and_needs_two_quiet_seasons():
    from engine.season.data.rosters import faction_prop_id
    w = _crowned()
    first = _war(w, "war_1", "fac_valorsmark", faction_prop_id("Hafenmark"), tick=1)
    _release(w, "e_end", first, 3)
    w.tick = 4                                                              # one quiet season: still the war era
    assert [e.name for e in _eras(w)] == ["peace", "war"]
    w.tick = 5                                                              # two: the peace, dated to the resolution and not to today
    eras = _eras(w)
    assert [(e.name, e.opened_by) for e in eras] == [("peace", None), ("war", "e_war_1"), ("peace", "e_end")]
    assert eras[1].concluded and eras[1].closed_by == "e_end"


def test_two_petitions_do_not_trouble_the_realm():
    w = _crowned()
    _petition(w, "rec_1", "p_low", "S", 1)
    _petition(w, "rec_2", "p_mid", "S", 2)
    assert len(W.flows_in(w).strands) == 1                          # control: the movement exists
    (era,) = _eras(w)
    assert era.conditions == () and era.name == "peace" and not era.concluded


def test_a_trouble_that_opens_in_the_season_a_peace_is_recognised_does_not_undo_it():
    """Eras are read every lap: a peace read this season cannot vanish because something other than a war opened later in it."""
    from engine.season.data.rosters import faction_prop_id
    w = _crowned()
    first = _war(w, "war_1", "fac_valorsmark", faction_prop_id("Hafenmark"), tick=1)
    _release(w, "e_end", first, 3)
    w.tick = 5
    assert [e.name for e in _eras(w)] == ["peace", "war", "peace"]
    w.add_tenure(Tenure("t_haf", "p_other", "fac_hafenmark", "commit", 0))
    w.acts.append(Act(id="a_arr", actor="p_other", verb="march", payload={"subject": "D"}))
    w.log.append(Event("e_arr", "army.arrived", [P.apparatus_receipt(w, "D", "set", "Event", "exists")], ["a_arr"], 5))
    assert [e.name for e in _eras(w)] == ["peace", "war", "peace"]
    _seize(w, "D", "p_other", 5)                                                     # nor one that also ends in it
    assert [e.name for e in _eras(w)] == ["peace", "war", "peace"]
    _war(w, "war_2", "fac_valorsmark", faction_prop_id("Hafenmark"), tick=5)
    w.tick = 6
    assert [e.name for e in _eras(w)] == ["peace", "war", "peace", "war"]             # control: a war that stands two seasons does end it


def test_a_major_trouble_that_is_no_war_ends_no_peace_and_holds_off_the_next_one():
    """N4: only a war ends a peace. An occupation standing for years cuts nothing, but the realm does not return to peace while it stands."""
    from engine.season.data.rosters import faction_prop_id
    w = _crowned()
    w.add_tenure(Tenure("t_haf", "p_other", "fac_hafenmark", "commit", 0))
    w.acts.append(Act(id="a_arr", actor="p_other", verb="march", payload={"subject": "D"}))
    w.log.append(Event("e_arr", "army.arrived", [P.apparatus_receipt(w, "D", "set", "Event", "exists")], ["a_arr"], 1))
    w.tick = 9
    assert [(e.name, e.conditions) for e in _eras(w)] == [("peace", ("occupation",))]
    first = _war(w, "war_1", "fac_valorsmark", faction_prop_id("Hafenmark"), tick=2)
    _release(w, "e_end", first, 4)
    assert [e.name for e in _eras(w)] == ["peace", "war"]                    # the war ended long ago; the occupation keeps the peace away


def _act_ev(w, eid, kind, subjects, cause, tick):
    """An Event caused by one act `cause` (a real emitter's shape: the one act's Events share causes and tick)."""
    if not any(a.id == cause for a in w.acts):
        w.acts.append(Act(id=cause, actor="p_king", verb="confer", payload={}))
    e = Event(eid, kind, [P.apparatus_receipt(w, s, "set", "Event", "exists") for s in subjects], [cause], tick, None)
    w.log.append(e)
    return e


def test_a_conferral_onto_a_held_seat_hands_the_rule_to_the_new_holder_and_an_heirs_claim_seats_him():
    """`confer` emits `tenure.opened` (the new hold) THEN `tenure.closed` (the displaced one), as two Events of one act (`verb_table.yaml`, `resolve.py`); `succeed`
    opens its hold under `succession.claimed`. The rule reading takes the new holder in both and never reads the displaced closing as a vacancy."""
    w = _crowned()
    w.add_tenure(Tenure("t_new", "p_other", _SEAT, "hold", 3))
    _act_ev(w, "e_open", "tenure.opened", ["t_new"], "a_confer", 3)
    _act_ev(w, "e_close", "tenure.closed", ["t_seat"], "a_confer", 3)
    assert W.open_era(W.flows_in(w)).rule == ("held", "p_other")
    w2 = _crowned()
    _act_ev(w2, "e_death", "tenure.closed", ["t_seat"], "a_death", 2)
    w2.add_tenure(Tenure("t_heir", "p_heir", _SEAT, "hold", 3))
    _act_ev(w2, "e_claim", "succession.claimed", ["t_heir"], "a_succeed", 3)
    assert W.open_era(W.flows_in(w2)).rule == ("held", "p_heir")


def test_rename_falsifier_for_the_era():
    def build(holder, pre):
        from engine.season.data.rosters import faction_prop_id
        w = _crowned(holder, pre)
        _war(w, f"{pre}war", "fac_valorsmark", faction_prop_id("Hafenmark"), declarer=holder, tick=1)
        ev(w, f"{pre}e2", "tenure.closed", [_SEAT], tick=2)
        w.add_tenure(Tenure(f"{pre}t_new", "p_other", _SEAT, "hold", 3))
        ev(w, f"{pre}e3", "tenure.opened", [f"{pre}t_new"], tick=3)
        w.tick = 3
        return w
    a, b = build("p_king", ""), build("p_king", "zz_")
    assert [(e.name, e.conditions, e.rule) for e in _eras(a)] == [(e.name, e.conditions, e.rule) for e in _eras(b)] and len(_eras(a)) == 2
    assert [e.opened_by for e in _eras(b)] == [None, "e_zz_war"]                 # the war has stood two seasons
    moved = build("p_low", "")                                                   # the hold moves to another person
    assert _eras(moved)[0].rule == ("held", "p_low") and _eras(a)[0].rule == ("held", "p_king")
    assert _eras(moved)[-1].rule == _eras(a)[-1].rule == ("held", "p_other")


def test_the_strands_block_names_each_era_s_rule_holder_conditions_and_turns():
    from engine.season.data.rosters import faction_prop_id
    w = _crowned()
    ev(w, "e1", "field.lost", ["S", "S2"], tick=1)
    _war(w, "war_1", "fac_valorsmark", faction_prop_id("Hafenmark"), tick=1)
    w.tick = 2
    lines = [ln for ln in H.strands_block(w, 0, resolvable=frozenset()) if ln.startswith("  era ")]
    assert len(lines) == 2
    assert "conditions=none opened_by=None closed_by=war.declared/" in lines[0]
    assert "rule=held holder=p_king conditions=civil_war opened_by=war.declared/" in lines[1] and lines[1].count("closed_by=None") == 1


def test_a_regime_is_cut_only_when_another_faction_takes_the_realm_s_highest_office():
    """S5 (R5, R26): a successor of the same faction cuts none, an empty seat ends none, another faction taking the office cuts one."""
    w = _crowned()
    w.add_tenure(Tenure("t_heir_c", "p_low", "fac_valorsmark", "commit", 0))
    w.add_tenure(Tenure("t_foe_c", "p_mid", "fac_hafenmark", "commit", 0))
    start = W.regimes(w)
    assert [f for f, _, _ in start] == ["Valorsmark"]
    ev(w, "e_close", "tenure.closed", [_SEAT], tick=2)                        # the seat stands empty
    assert W.regimes(w) == start
    w.add_tenure(Tenure("t_heir", "p_low", _SEAT, "hold", 3))
    ev(w, "e_open", "tenure.opened", ["t_heir"], tick=3)                      # the same faction
    assert W.regimes(w) == start
    w.add_tenure(Tenure("t_usurp", "p_mid", _SEAT, "hold", 4))
    ev(w, "e_usurp", "tenure.opened", ["t_usurp"], tick=4)
    assert [(f, pos, season) for f, pos, season in W.regimes(w)] == [start[0], ("Hafenmark", 2, 4)]
    turned = _crowned()                                                       # the holder changes creed and is then arrested: nobody takes the office
    next(t for t in turned.tenures if t.id == "t_commit").until = 3
    turned.add_tenure(Tenure("t_turn", "p_king", "fac_hafenmark", "commit", 3))
    turned.add_tenure(Tenure("t_cap", "p_king", "off_duke", DETAIN_KIND, 4))
    ev(turned, "e_taken", "arrest.made", ["t_cap"], tick=4)
    ev(turned, "e_turn", "commitment.made", ["t_turn"], actor="p_king", verb="commit", tick=4)
    assert len(W.regimes(turned)) == 1                                        # Hafenmark rules by the crown's own form
    turned.add_tenure(Tenure("t_foe_c", "p_mid", "fac_hafenmark", "commit", 0))
    turned.add_tenure(Tenure("t_next", "p_mid", _SEAT, "hold", 5))
    ev(turned, "e_next", "tenure.opened", ["t_next"], tick=5)
    assert len(W.regimes(turned)) == 1                                        # and a successor of the faction the last holder had joined takes nothing from it
    church = _crowned()                                                       # a seated holder who joins the Church: the form of rule changes, though nobody takes the office
    next(t for t in church.tenures if t.id == "t_commit").until = 3
    church.add_tenure(Tenure("t_aim", "p_king", "prop_aim", "commit", 3))
    ev(church, "e_aim", "commitment.made", ["t_aim"], actor="p_king", verb="commit", tick=3)      # an aim taken up earlier that season is no conversion
    church.add_tenure(Tenure("t_turn", "p_king", "fac_church_of_solmund", "commit", 3))
    ev(church, "e_turn", "commitment.made", ["t_turn"], actor="p_king", verb="commit", tick=3)
    assert W.constitution_of("Church of Solmund") != W.constitution_of("Valorsmark") == W.constitution_of("Hafenmark"), "fixture"
    assert W.regimes(church) == [start[0], ("Church of Solmund", 1, 3)]
    under = _world()                                                          # a Church person holds the realm rung since the build: the king under them joins the crown's faction, and nothing changes hands
    under.offices[_SEAT] = Office(_SEAT, "King", "R", ["issue"], faction="Valorsmark")
    for tid, who, obj, kind, since in (("t_c1", "p_mid", "fac_church_of_solmund", "commit", 0), ("t_r", "p_mid", "R", "hold", 0), ("t_s", "p_king", _SEAT, "hold", 0),
                                       ("t_c2", "p_king", "fac_valorsmark", "commit", 2)):
        under.add_tenure(Tenure(tid, who, obj, kind, since))
    ev(under, "e_join", "commitment.made", ["t_c2"], actor="p_king", verb="commit", tick=2)
    assert W.regimes(under) == [("Church of Solmund", -1, 0)]


# --- B38.58: what a person believes the era to be ---------------------------------------------------------------------

def test_a_man_who_has_not_heard_still_serves_the_dead_king():
    from engine.season.queries import person_q as PQ
    import inspect
    w = _crowned()
    heard = lambda who, value: w.persons[who].ledger.append(Claim(f"c_{who}", who, _SEAT, PQ.HELD_BY_PREDICATE, value, 0, "firsthand", 50, "own"))
    heard("p_low", "p_king")                                          # he knows who holds the seat
    heard("p_mid", None)                                              # he has heard it is empty
    ev(w, "e_close", "tenure.closed", [_SEAT], tick=2)                # the King's seat closes; no claim lands in anyone's ledger
    assert W.flows_in(w).eras[-1].rule[0] == "vacant"
    checked = 0
    assert PQ.era_known(w.persons["p_low"], (_SEAT,)) == ("p_king", "held", ()); checked += 1
    assert PQ.era_known(w.persons["p_mid"], (_SEAT,)) == (None, "vacant", ()); checked += 1
    assert PQ.era_known(w.persons["p_other"], (_SEAT,)) == (None, "unknown", ()); checked += 1      # nothing heard: nothing believed
    assert PQ.era_known(w.persons["p_low"], (_SEAT,), ("field.lost",))[2] == ("troubled",); checked += 1
    assert PQ.era_known(w.persons["p_low"], (_SEAT,), ("petition.filed",))[2] == (); checked += 1    # a content opener troubles no one
    before = PQ.era_known(w.persons["p_low"], (_SEAT,))
    w.persons["p_king"].name = "someone else"                         # live state moves with no claim landing
    assert PQ.era_known(w.persons["p_low"], (_SEAT,)) == before; checked += 1
    assert "w" not in inspect.signature(PQ.era_known).parameters and checked >= 5


# --- B38.59: the era's named conditions, each read as its emitter exists --------------------------------------------------

def _war(w, pid, a, b, declarer="p_king", tick=1, kind="war.declared"):
    """A WAR Proposition between factions `a` and `b`, its `declare` act and the declarer's own commit edge, as `declare` writes them."""
    from engine.season.state.carriers import Proposition
    w.propositions[pid] = Proposition(pid, W.WAR_MOOD, a, "war", b, 0)
    tid = f"t_{pid}"
    w.add_tenure(Tenure(tid, declarer, pid, "commit", tick))
    w.acts.append(Act(id=f"a_{pid}", actor=declarer, verb="declare", payload={"subject": a, "value": b}))
    e = Event(f"e_{pid}", kind, [P.apparatus_receipt(w, pid, "set", "Event", "exists"), P.apparatus_receipt(w, tid, "set", "Event", "exists")],
              [f"a_{pid}"], tick)
    w.log.append(e)
    return tid


def test_a_condition_whose_event_kind_no_row_emits_reads_na(monkeypatch):
    na = W.era_condition_na()
    assert set(na) == {"schism"}, na                        # no reader row yet: no row reads a schism off `influence_rung`
    assert all(c in W.ERA_CONDITIONS for c in na) and "contested" not in na
    monkeypatch.setitem(W._ERA_EMITS, "contested", ("kind.no.row.emits",))
    assert "contested" in W.era_condition_na()               # control: a kind outside `EVENT_KINDS` reads n/a, never absent
    w = _crowned()
    text = "\n".join(H.strands_block(w, 0, resolvable=frozenset()))
    assert "conditions n/a (no reader or no emitting row): " in text and "contested" in text.split("conditions n/a")[1].split("\n")[0]


def test_two_heirs_seated_in_turn_never_leave_the_seat_contested():
    """`succeed` emits `succession.claimed` only when it OPENS a hold, so a claim that lands has seated its maker; a second heir years after the first is no contest and the condition does not stand."""
    w = _crowned()
    _act_ev(w, "e_death", "tenure.closed", ["t_seat"], "a_death", 2)
    w.add_tenure(Tenure("t_h1", "p_h1", _SEAT, "hold", 3))
    _act_ev(w, "e_h1", "succession.claimed", ["t_h1"], "a_h1", 3)
    _act_ev(w, "e_h1_end", "tenure.closed", ["t_h1"], "a_h1_end", 5)
    w.add_tenure(Tenure("t_h2", "p_h2", _SEAT, "hold", 6))
    _act_ev(w, "e_h2", "succession.claimed", ["t_h2"], "a_h2", 6)
    eras = _eras(w)
    assert eras[-1].rule == ("held", "p_h2") and "contested" not in eras[-1].conditions, [(e.rule, e.conditions) for e in eras]


def test_a_second_succession_claim_opens_contested_and_cuts_no_era():
    w = _crowned()
    ev(w, "e_close", "tenure.closed", [_SEAT], tick=1)
    ev(w, "c1", "succession.claimed", ["S"], actor="p_low", verb="claim", payload={"subject": _SEAT}, tick=2)
    assert [e.conditions for e in _eras(w)] == [()]                          # one claim is no contest
    ev(w, "c2", "succession.claimed", ["S"], actor="p_mid", verb="claim", payload={"subject": _SEAT}, tick=3)
    assert [e.conditions for e in _eras(w)] == [("contested",)]
    w.add_tenure(Tenure("t_new", "p_low", _SEAT, "hold", 4))
    ev(w, "e_open", "tenure.opened", ["t_new"], tick=4)                      # a holder seated, no claim standing: the contest closes
    assert [(t.kind, t.closed) for t in W.troubles(w)] == [("contested", "e_open")]
    other = _crowned()                                        # control: two claims on another seat contest nothing
    for n in (1, 2):
        ev(other, f"o{n}", "succession.claimed", ["S"], actor="p_low", verb="claim", payload={"subject": "off_duke"}, tick=n)
    assert W.troubles(other) == []


def test_a_foreign_march_with_no_claim_still_opens_foreign_war():
    """A-103's falsifier: a WAR commit by a mustering seat opens the war with no claim edge anywhere; side by `FOREIGN_FACTION_IDS`."""
    from engine.season.data.rosters import FOREIGN_FACTION_IDS, faction_prop_id
    foreign = sorted(FOREIGN_FACTION_IDS)[0]
    w = _crowned()
    tid = _war(w, "war_f", "fac_valorsmark", foreign)
    assert [(t.kind, t.closed) for t in W.troubles(w)] == [("foreign_war", None)]
    assert not [x for x in w.log if x.kind == "succession.claimed"]                       # no claim of any kind in the log
    ev(w, "e_end", "commitment.ended", [tid], actor="p_king", verb="release", tick=3)
    w.log[-1].changes[0] = P.apparatus_receipt(w, tid, "set", "Tenure", "until")
    assert [(t.kind, t.closed) for t in W.troubles(w)] == [("foreign_war", "e_end")]
    civil = _crowned()                                                                     # control: two domestic parties read civil_war
    _war(civil, "war_c", "fac_valorsmark", faction_prop_id("Hafenmark"))
    assert [t.kind for t in W.troubles(civil)] == ["civil_war"]


def test_a_war_ended_by_an_accepted_peace_stops_reading_as_war():
    """BONDS/4: `peace.accepted` closes the accepter's commit as `commitment.ended` does. CONTROL: the other war, still waged, goes on reading."""
    from engine.season.data.rosters import FOREIGN_FACTION_IDS, faction_prop_id
    w = _crowned()
    tid = _war(w, "war_f", "fac_valorsmark", sorted(FOREIGN_FACTION_IDS)[0])
    _war(w, "war_c", "fac_valorsmark", faction_prop_id("Hafenmark"))
    def standing():
        return sorted(t.kind for t in W.troubles(w) if t.closed is None)

    assert standing() == ["civil_war", "foreign_war"], "control failed -- both wars should be standing"
    ev(w, "e_peace", "peace.accepted", [tid], actor="p_king", verb="commit", tick=3)
    w.log[-1].changes[0] = P.apparatus_receipt(w, tid, "set", "Tenure", "until")
    assert standing() == ["civil_war"], "the war ended by peace still reads as war, or the other stopped"


def test_an_occupier_on_a_rung_it_does_not_hold_opens_occupation_until_it_seizes():
    w = _crowned()
    w.add_tenure(Tenure("t_haf", "p_other", "fac_hafenmark", "commit", 0))                 # the occupier's faction
    w.acts.append(Act(id="a_arr", actor="p_other", verb="march", payload={"subject": "D"}))
    w.log.append(Event("e_arr", "army.arrived", [P.apparatus_receipt(w, "D", "set", "Event", "exists")], ["a_arr"], 2))
    assert [(t.kind, t.closed) for t in W.troubles(w)] == [("occupation", None)]
    seized = _seize(w, "D", "p_other", 3)
    assert [(t.kind, t.closed) for t in W.troubles(w)] == [("occupation", seized)]
    own = _crowned()                                                                       # control: his own rung is no occupation
    own.add_tenure(Tenure("t_val", "p_other", "fac_valorsmark", "commit", 0))
    own.acts.append(Act(id="a_arr", actor="p_other", verb="march", payload={"subject": "D"}))
    own.log.append(Event("e_arr", "army.arrived", [P.apparatus_receipt(own, "D", "set", "Event", "exists")], ["a_arr"], 2))
    assert W.troubles(own) == []


# --- S3c: one reading of the troubles that stand ---------------------------------------------------------------------------------

def _release(w, eid, tid, tick):
    w.log.append(Event(eid, "commitment.ended", [P.apparatus_receipt(w, tid, "set", "Tenure", "until")], [ROOT], tick))


def test_troubles_reads_one_row_per_matter_and_a_court_reads_only_the_standing_ones():
    """S3c (v17): two wars between the same two sides are two matters with two lengths; a second commit to a standing war adds
    none, and it closes only when the last commit goes; a war closed two seasons ago gives a court no war row."""
    from engine.season.data.rosters import faction_prop_id
    foe = faction_prop_id("Hafenmark")
    w = _crowned()
    first = _war(w, "war_1", "fac_valorsmark", foe, tick=1)
    w.add_tenure(Tenure("t_second", "p_low", "war_1", "commit", 2))                 # a member who joins the same war
    joined = P.apparatus_receipt(w, "t_second", "set", "Tenure", "since")
    w.log.append(Event("e_join", "war.declared", [joined], [ROOT], 2))
    w.fixtures = w.fixtures.sweep("court_reads_strife", True)
    assert [(t.kind, t.opened, t.closed) for t in W.troubles(w)] == [("civil_war", "e_war_1", None)]
    assert W.strife_in_force(w) == "war"
    _release(w, "e_end_1", first, 3)
    assert [t.closed for t in W.troubles(w)] == [None]                              # one commit still wages it
    _release(w, "e_end_join", "t_second", 3)
    (t,) = W.troubles(w)
    assert (t.kind, t.opened_season, t.closed_season, t.sides, t.major) == ("civil_war", 1, 3, ("fac_valorsmark", foe), True)
    _war(w, "war_2", "fac_valorsmark", foe, tick=4)
    rows = W.troubles(w)
    assert [(t.opened, t.opened_season, t.closed_season) for t in rows] == [("e_war_1", 1, 3), ("e_war_2", 4, None)]
    _release(w, "e_end_2", "t_war_2", 5)
    w.tick = 7
    assert [t.closed for t in W.troubles(w)].count(None) == 0 and W.strife_in_force(w) is None


def _seize(w, rung, taker, tick):
    """A `rung.seized` as `_eff_seize` writes it: the `hold` on the rung closes, the seizer's opens, both named by the Event."""
    edges = [t for t in w.tenures if t.kind == "hold" and t.live and t.object == rung]
    for t in edges:
        t.until = tick
    w.add_tenure(Tenure(f"t_seize_{rung}_{tick}", taker, rung, "hold", tick))
    w.acts.append(Act(id=f"a_seize_{tick}", actor=taker, verb="seize", payload={"subject": rung}))
    receipts = [P.apparatus_receipt(w, f"t_seize_{rung}_{tick}", "set", "Tenure", "since")]
    receipts += [P.apparatus_receipt(w, t.id, "set", "Tenure", "until") for t in edges]
    w.log.append(Event(f"e_seize_{tick}", "rung.seized", receipts, [f"a_seize_{tick}"], tick))
    return f"e_seize_{tick}"


def test_troubles_names_the_matter_of_a_contest_and_of_an_occupation():
    w = _crowned()
    ev(w, "e_close", "tenure.closed", [_SEAT], tick=1)
    ev(w, "c1", "succession.claimed", ["S"], actor="p_low", verb="claim", payload={"subject": _SEAT}, tick=2)
    ev(w, "c2", "succession.claimed", ["S"], actor="p_mid", verb="claim", payload={"subject": _SEAT}, tick=3)
    w.add_tenure(Tenure("t_haf", "p_other", "fac_hafenmark", "commit", 0))
    w.acts.append(Act(id="a_arr", actor="p_other", verb="march", payload={"subject": "D"}))
    w.log.append(Event("e_arr", "army.arrived", [P.apparatus_receipt(w, "D", "set", "Event", "exists")], ["a_arr"], 3))
    got = [(t.kind, t.place, t.sides, t.opened) for t in W.troubles(w)]
    assert got == [("contested", w.offices[_SEAT].rung, ("p_low", "p_mid"), "c2"),
                   ("occupation", "D", (W.faction_of(w, "p_other"), W.holder_faction_of(w, "D")), "e_arr")], got
    w.add_tenure(Tenure("t_haf2", "p_mid", "fac_hafenmark", "commit", 0))            # a second occupier of the same rung
    w.acts.append(Act(id="a_arr2", actor="p_mid", verb="march", payload={"subject": "D"}))
    w.log.append(Event("e_arr2", "army.arrived", [P.apparatus_receipt(w, "D", "set", "Event", "exists")], ["a_arr2"], 4))
    before = W.holder_faction_of(w, "D")
    seized = _seize(w, "D", "p_other", 5)                                            # one seizure ends it for both commanders
    occupations = [t for t in W.troubles(w) if t.kind == "occupation"]
    assert [(t.opened, t.closed) for t in occupations] == [("e_arr", seized)]          # two commanders of one faction: one matter
    assert {t.sides for t in occupations} == {(W.faction_of(w, "p_other"), before)}  # against the holder as they stood, not today's
    assert W.holder_faction_of(w, "D") != before                                     # control: the rung did change hands


def test_a_war_whose_declarer_dies_is_closed_at_that_death_and_keeps_its_place():
    """A dead person's tenures leave the store; the war they declared stays in the record, over at the death."""
    from engine.season.data.rosters import faction_prop_id
    w = _crowned()
    _war(w, "war_1", "fac_valorsmark", faction_prop_id("Hafenmark"), tick=1)
    before = W.troubles(w)
    assert [t.closed for t in before] == [None]
    _kill(w, "e_died", "p_king", 4)
    assert W.troubles(w) == [before[0]._replace(closed="e_died", closed_season=4)]
    w = _crowned()
    _release(w, "e_end", _war(w, "war_1", "fac_valorsmark", faction_prop_id("Hafenmark"), tick=1), 3)
    _kill(w, "e_died", "p_king", 4)
    assert [t.closed for t in W.troubles(w)] == ["e_end"]                               # control: a peace made before the death stays its end
    w = _crowned()                                                                       # and a prisoner of the dead king's private quarrel is not the war's
    _war(w, "war_1", "fac_valorsmark", faction_prop_id("Hafenmark"), tick=1)
    ev(w, "e_feud", "field.lost", ["S", "p_low", "p_king"], actor="p_king", verb="fight", tick=2)
    w.add_tenure(Tenure("t_jail", "p_low", "off_duke", DETAIN_KIND, 2))
    ev(w, "e_jail", "arrest.made", ["t_jail", "p_low"], actor="p_mid", verb="arrest", payload={"subject": "p_low"}, tick=2)
    _kill(w, "e_died", "p_king", 4)
    assert any({"e_jail", "e_died"} <= {m.event for m in s.moves} for s in W.flows_in(w).strands), "fixture: the feud's strand holds the death"
    assert [t.closed for t in W.troubles(w)] == ["e_died"]


def test_two_commanders_of_one_faction_in_one_town_are_one_occupation_until_the_last_leaves():
    w = _crowned()
    def march(eid, who, to, tick):
        w.acts.append(Act(id=f"a_{eid}", actor=who, verb="march", payload={"subject": to}))
        w.log.append(Event(eid, "army.arrived", [P.apparatus_receipt(w, to, "set", "Event", "exists")], [f"a_{eid}"], tick))
    for who in ("p_other", "p_mid"):
        w.add_tenure(Tenure(f"t_haf_{who}", who, "fac_hafenmark", "commit", 0))
    march("m1", "p_other", "D", 2)
    march("m2", "p_mid", "D", 2)
    march("m3", "p_other", "S3", 3)                                                   # one commander leaves: it stands on
    assert [(t.opened, t.closed) for t in W.troubles(w) if t.place == "D"] == [("m1", None)]
    march("m4", "p_mid", "S3", 4)
    assert [(t.opened, t.closed) for t in W.troubles(w) if t.place == "D"] == [("m1", "m4")]


def _enters(w, eid, who, to, tick, *brings):
    """`who` marches into `to` with `brings`: the arrival Event as `march` writes it, observing where it put each man."""
    w.acts.append(Act(id=f"a_{eid}", actor=who, verb="march", payload={"subject": to}))
    w.log.append(Event(eid, "army.arrived", [P.apparatus_receipt(w, x, "set", "Event", "exists") for x in (who, *brings)], [f"a_{eid}"], tick,
                       observed=sum((at_observed(x, to) for x in (who, *brings)), ())))


def _goes(w, eid, who, to, tick=3):
    w.acts.append(Act(id=f"a_{eid}", actor=who, verb="move", payload={"to": to}))
    w.log.append(Event(eid, "travel.moved", [P.apparatus_receipt(w, who, "set", "Event", "exists")], [f"a_{eid}"], tick, "Success", observed=at_observed(who, to)))


def _occupied(w):
    return [(t.opened, t.closed) for t in W.troubles(w) if t.kind == "occupation"]


def test_an_occupied_town_changes_hands_with_the_land_above_it():
    """A town is mostly held through its duchy. The occupier's taking the duchy ends his occupation of a town in it, and a man who marched into his own faction's town is no occupier because the
    land was taken from it later. CONTROLS: a town with a hold of its own does not move with the duchy; anyone else's taking the duchy leaves the army standing in the town."""
    cases = [("p_other", False, True), ("p_other", True, False), ("p_king", False, False)]

    def check(taker, own_hold, ends):
        w = _crowned()
        w.add_tenure(Tenure("t_haf", "p_other", "fac_hafenmark", "commit", 0))
        w.add_tenure(Tenure("t_val", "p_mid", "fac_valorsmark", "commit", 0))
        if own_hold:
            w.add_tenure(Tenure("t_town", "p_king", "S", "hold", 0))
        _enters(w, "e_foe", "p_other", "S", 2)
        _enters(w, "e_own", "p_mid", "S", 2)
        assert _occupied(w) == [("e_foe", None)]
        seized = _seize(w, "D", taker, 5)
        assert _occupied(w) == [("e_foe", seized if ends else None)]

    failures = []
    for case in cases:
        try:
            check(*case)
        except (AssertionError, pytest.fail.Exception) as exc:
            failures.append(f"{case!r}: {exc}")
    assert not failures, failures


def test_an_occupation_the_occupiers_side_ended_stays_ended_when_the_taker_dies():
    """The seizure is read off the act and its seat, so the death of the lord who took the land does not stand the occupation up again."""
    w = _crowned()
    for who in ("p_other", "p_low"):
        w.add_tenure(Tenure(f"t_{who}", who, "fac_hafenmark", "commit", 0))
    w.offices["off_haf"] = Office("off_haf", "Duke", "D2", ["issue"], faction="Hafenmark")
    _enters(w, "e_arr", "p_other", "S", 2)
    seized = _seize(w, "D", "p_low", 5)
    next(x for x in w.acts if x.id == "a_seize_5").via = "off_haf"
    assert _occupied(w) == [("e_arr", seized)]
    del w.persons["p_low"]
    assert _occupied(w) == [("e_arr", seized)]


def test_an_occupation_ends_when_the_last_of_those_who_came_is_gone():
    """The commander's going home by himself leaves the man he brought in the town; that man's going, or his death, ends it. A hearth in the town is still the town, and a later razing does not
    move the end back to the day he went there."""
    def world():
        w = _crowned()
        w.add_tenure(Tenure("t_haf", "p_other", "fac_hafenmark", "commit", 0))
        _enters(w, "e_arr", "p_other", "S", 2, "p_low")
        _goes(w, "m1", "p_other", "S3")
        return w
    w = world()
    assert _occupied(w) == [("e_arr", None)]
    _goes(w, "m2", "p_low", "Hh", 4)
    assert _occupied(w) == [("e_arr", None)]
    _goes(w, "m3", "p_low", "S3", 5)
    assert _occupied(w) == [("e_arr", "m3")]
    w = world()
    ev(w, "e_dead", "person.died", ["p_low"], tick=4)
    assert _occupied(w) == [("e_arr", "e_dead")]
    w = world()
    _goes(w, "m2", "p_low", "Hh", 4)
    for t in w.tenures:                                                               # razed: the hearth's edge and the town's close, and the town is gone
        if t.kind == "contain" and t.live and (t.subject == "S" or t.object == "S"):
            t.until = 6
    del w.rungs["S"]
    w.acts.append(Act(id="a_raze", actor="p_other", verb="raze", payload={"subject": "S"}))
    w.log.append(Event("e_raze", "rung.razed", [P.apparatus_receipt(w, "D", "set", "Event", "exists")], ["a_raze"], 6))
    assert _occupied(w) == [("e_arr", "e_raze")]


def test_the_span_report_reads_each_war_off_troubles_with_its_own_opening_and_closing():
    from engine.season.data.rosters import faction_prop_id
    from engine.season.harness import spans as SPANS
    foe = faction_prop_id("Hafenmark")
    w = _crowned()
    first = _war(w, "war_1", "fac_valorsmark", foe, tick=1)
    _release(w, "e_end_1", first, 3)
    _war(w, "war_2", "fac_valorsmark", foe, tick=4)
    w.tick = 6
    wars = [(s.opened, s.closed, len(s.acts)) for s in SPANS.report(w).of("strife") if s.name.startswith("civil war")]
    assert wars == [(1, 3, 1), (4, None, 1)]


def test_one_seizure_ending_two_occupations_leaves_no_occupation_standing():
    w = _crowned()
    for n, who in enumerate(("p_other", "p_mid"), 2):
        w.add_tenure(Tenure(f"t_haf_{who}", who, "fac_hafenmark", "commit", 0))
        w.acts.append(Act(id=f"a_arr_{who}", actor=who, verb="march", payload={"subject": "D"}))
        w.log.append(Event(f"e_arr_{who}", "army.arrived", [P.apparatus_receipt(w, "D", "set", "Event", "exists")], [f"a_arr_{who}"], n))
    assert [t.closed for t in W.troubles(w)] == [None]                                  # control: it stands before the seizure
    _seize(w, "D", "p_other", 5)
    assert [t.closed for t in W.troubles(w)] != [None]


# --- B38.60: a strand concludes on its closing move's drawn degree ----------------------------------------------------------------

def _closing(degree, kind="matter.determined"):
    """A realm strand (`field.lost` on two settlements) and a terminal-eligible move on it carrying `degree`: `(w, strand)`."""
    w = _crowned()
    ev(w, "e1", "field.lost", ["S", "S2"], tick=1)
    ev(w, "e2", kind, ["S"], tick=2, degree=degree)
    (s,) = W.flows_in(w).strands
    return w, s


def test_a_strand_ending_on_matter_determined_at_partial_reads_open_and_at_success_concluded():
    checked = 0
    for degree, want in (("Success", True), ("Overwhelming", True), ("Partial", False), ("Failure", False)):
        w, s = _closing(degree)
        assert W.concluded(w, s) is want, degree
        assert s.moves[-1].terminal is want, degree
        checked += 1
    assert checked == 4 and set(W.CONCLUDING_DEGREES) == {"Success", "Overwhelming"}
    w, s = _closing("Partial")                                                    # a contested settlement a later act reopens: the move is recorded
    assert [m.kind for m in s.moves] == ["field.lost", "matter.determined"]
    ev(w, "e3", "matter.determined", ["S"], tick=3, degree="Success")             # a later drawn Success on it concludes
    (s,) = W.flows_in(w).strands
    assert W.concluded(w, s)
    assert not W.CONCLUDING_KINDS - W.MOVE_KINDS and W.CONCLUDING_DEGREES == ("Success", "Overwhelming")


def test_a_terminal_kind_with_no_degree_concludes_nothing():
    w, s = _closing(None)
    assert not s.moves[-1].terminal and not W.concluded(w, s)
    w2, s2 = _closing("Success")                                                  # control: the same strand, drawn, concludes exactly as before
    assert W.concluded(w2, s2)
    # eligibility still stands: an opening move is never terminal whatever its degree, and a kind outside `concludes` never is
    w3 = _crowned()
    ev(w3, "o1", "rung.seized", ["S", "S2"], tick=1, degree="Success")
    ev(w3, "o2", "field.lost", ["S", "S2"], tick=2, degree="Success")
    assert not any(m.terminal for m in W.flows_in(w3).strands[0].moves)


def test_a_covenant_offer_concludes_its_strand_only_while_both_parties_hold_their_word():
    """B38.60's eligibility clause, through the real covenant fold (drafted at Success) and the real `commit`: an opener on the terms' Proposition, then the offer. The strand reads concluded only while
    `covenant_in_force` is above 0 -- both parties committed; one uncommitted, or a party who has since released, leaves it open, the offer recorded as a move."""
    from engine.season.tests._commit_helpers import covenants_at
    from engine.season.tests.test_in10_record_operands import _resolve
    from engine.season.tests.test_in12_covenant import DUKE, OTHER, _covenant, _utter, _world as covenant_world
    from engine.season.tests.test_vm_s1_b_documents import SUCCESS, _give_word

    def read(w):
        (s,) = W.flows_in(w, H.terminal_for(w)).strands
        (offer,) = [m for m in s.moves if m.kind == "covenant.offered"]
        return W.concluded(w, s), offer.terminal

    checked = 0
    for who, want in (((), False), ((OTHER,), True)):      # BONDS/2: the maker's word is given by the drafting
        w, d = covenant_world()
        pid = _utter(w, d)
        w.log.append(Event("o1", "rung.seized", [P.apparatus_receipt(w, pid, "set", "Event", "exists")], [ROOT], 99, "Success"))
        with covenants_at(SUCCESS):
            _resolve(w, d, _covenant(pid))
        W.hold_force(w, "rec:cv_c").until = w.tick      # the paper handed to the other side (v19 AGREEMENTS: nobody is bound by one never in his hands)
        w.add_tenure(Tenure("t_paper", OTHER, "rec:cv_c", "hold", since=w.tick))
        for p in who:
            _give_word(w, d, p, pid)
        assert (W.covenant_in_force(w, "rec:cv_c") > 0) is want, who
        assert read(w) == (want, want), who
        checked += 1
    assert checked == 2
    assert read(w) == (True, True)
    _resolve(w, d, Act(id="b38_rel", actor=OTHER, verb="release", payload={"subject": pid}))      # the King, last read concluded, lets go of his word
    assert W.covenant_in_force(w, "rec:cv_c") == 0.0 and read(w) == (False, False)


# --- B38.62: a strand is about its subject and its recent moves ---------------------------------------------------------------

def _links(w, rule):
    w.fixtures = w.fixtures.sweep("strand_links", rule)
    return w


def _long_ago():
    """Strand Y on S3; strand X on S, which names `p_low` once (move 2) and then four more times names only S; then a Y move names `p_low`."""
    w = _world()
    ev(w, "y0", "field.lost", ["S3"], tick=1)
    ev(w, "x1", "field.lost", ["S"], tick=2)
    ev(w, "x2", "army.recruited", ["S", "p_low"], tick=3)
    for n in range(3, 7):
        ev(w, f"x{n}", "army.recruited", ["S"], tick=n + 1)
    ev(w, "y7", "army.recruited", ["S3", "p_low"], tick=8)
    return w


def _ids(w):
    fl = W.flows_in(w)
    return sorted(tuple(m.event for m in s.moves) for s in fl.strands)


def test_links_all_is_byte_identical():
    """The reading before the edit, captured from the tree at the parent commit (`3120d40ac`): one strand of all seven moves."""
    w = _links(_world(), "all")                                       # the arm read (B38.63 ships `subject_recent`; `all` is the control)
    ev(w, "e1", "field.lost", ["S", "S2"], tick=1)
    ev(w, "e2", "rung.seized", ["S3"], actor="p_low", verb="seize", tick=2)
    ev(w, "e3", "field.lost", ["S3", "Hh"], tick=3)
    ev(w, "e4", "rung.ceded", ["S2"], tick=4)
    ev(w, "e5", "field.lost", ["S4"], tick=5)
    ev(w, "e6", "rung.ceded", ["Hh", "S4"], tick=6)
    ev(w, "e7", "army.recruited", ["S", "p_low"], tick=7)
    assert _world().fixtures.get("strand_links") == "subject_recent"  # B38.63: shipped on
    fl = W.flows_in(w)
    assert [(s.id, s.rung, tuple(m.event for m in s.moves)) for s in fl.strands] == [("e1", "R", tuple(f"e{i}" for i in range(1, 8)))]
    assert fl.strands[0].subject == frozenset({"S", "S2", "S3", "Hh", "S4"})      # the referents of its opening moves (e1, e2, e3, e5)


def test_a_referent_named_long_ago_does_not_merge_two_strands():
    assert len(_ids(_links(_long_ago(), "all"))) == 1                  # `p_low` merges them at `all`, however long ago it was named
    two = _ids(_links(_long_ago(), "subject_recent"))
    assert two == [("x1", "x2", "x3", "x4", "x5", "x6"), ("y0", "y7")], two


def test_capture_then_execution_is_one_strand():
    checked = 0
    for rule in ("all", "subject_recent"):
        w = _links(_world(), rule)
        w.add_tenure(Tenure("t_det", "p_low", "off_duke", DETAIN_KIND, 0))
        ev(w, "arrest", "arrest.made", ["t_det"], actor="p_high", verb="arrest", payload={"subject": "p_low"}, tick=1)
        ev(w, "e2", "field.unopposed", ["S4"], tick=2)
        ev(w, "e3", "field.unopposed", ["S3"], tick=3)
        ev(w, "kill", "person.died", ["p_low"], actor="p_high", verb="fight", tick=4)     # a lethal fight on the held man, within three moves
        (s,) = [s for s in W.flows_in(w).strands if "arrest" in {m.event for m in s.moves}]
        assert [m.event for m in s.moves if m.event in ("arrest", "kill")] == ["arrest", "kill"], rule
        checked += 1
    assert checked == 2


def test_a_strand_travels():
    w = _links(_world(), "subject_recent")
    ev(w, "e1", "field.lost", ["S", "p_low"], tick=1)
    ev(w, "e2", "army.recruited", ["p_low", "p_mid"], tick=2)
    ev(w, "e3", "army.recruited", ["p_mid", "p_other"], tick=3)
    ev(w, "e4", "army.recruited", ["p_other", "p_high"], tick=4)       # each shares a referent only with the move before it
    (s,) = W.flows_in(w).strands
    assert [m.event for m in s.moves] == ["e1", "e2", "e3", "e4"]
    subject = s.subject
    ev(w, "e5", "army.recruited", ["p_high", "S3"], tick=5)           # a joining move leaves the subject where it was
    (s,) = W.flows_in(w).strands
    assert len(s.moves) == 5 and s.subject == subject == frozenset({"S", "p_low"})


def test_the_person_reading_uses_the_same_rule():
    from engine.season.queries import person_q as PQ
    checked = 0
    for rule, want in (("all", [8]), ("subject_recent", [7, 1])):
        w = _links(_world(), rule)
        for n, (kind, subject) in enumerate([("field.lost", "S"), ("army.recruited", "Hh"), ("army.recruited", "p_low")]
                                            + [("army.recruited", "S")] * 4 + [("field.lost", "p_low")], 1):
            hold(w, "p_other", subject, kind, when=n)
        got = [len(s.moves) for s in W.flows_known(w, w.persons["p_other"])]
        assert got == want, (rule, got)
        checked += 1
    assert checked == 2
    assert W.STRAND_RECENT == H.LINK_WINDOW == 3
    w = _links(_world(), "nonsense")
    try:
        W.flows_known(w, w.persons["p_other"])
    except Exception as ex:
        assert "strand link rule" in str(ex) or "nonsense" in str(ex)
    else:
        raise AssertionError("a rule outside `strand_link_rules` was read")


# --- CR-100 (B11F2.07): the unaware's field -- `flow_stakes_within`, behind `Fixtures stamp_flow_within`, shipped OFF ------------
#
#  1. Two persons at one settlement under an open strand's rung, one with an EMPTY ledger and one who witnessed every move,
#     receive the same within-stamped referents (his ledger is not read), through `questions_for` as well as the function.
#  2. A person outside the strand's rung receives none; a person placed inside it receives them.
#  3. A concluded strand stamps nothing; a strand `presented` does not hold (grouped under the flow above) stamps nothing.
#  4. `questions_for(w, p)` with `flows=None` never reads the within term and is byte-identical to the output with the term
#     present but empty; the driver reads `flows_in` only with the switch on.
#  5. The rename falsifier: every rung, person and event id renamed consistently reads the same; one seat moved to another rung
#     (structure) and the reading follows the seat.
# Each loop asserts that it asserted (`CLAUDE.md` §0.1 pt 2).

WITHIN = "stamp_flow_within"


def revert_cr100(monkeypatch, w):
    """THE REVERT: the within-stamp off, the `Fixtures stamp_flow_within` it ships at (`H-1593`'s False, the control)."""
    monkeypatch.setitem(w.fixtures._v, WITHIN, False)


def _within(monkeypatch, w, on=True):
    monkeypatch.setitem(w.fixtures._v, WITHIN, on)


def _at(w, pid, home, n):
    """`pid` a person living at `home`: the containment edge and the `reside` edge a built realm gives every person."""
    w.persons[pid] = Person(pid, "a planted person")
    w.rungs[pid] = Rung(pid, "person")
    w.add_tenure(Tenure(f"t_cr100_{n}a", pid, home, "contain", 0))
    w.add_tenure(Tenure(f"t_cr100_{n}b", pid, home, W.RESIDE_KIND, 0))


def _carried(q):
    """The ids a question carries as within- or own-ledger flow stakes, with their classes: the `flow_stake` occasion pairs."""
    return {i for i, name in q.occasions if name == "flow_stake"}


def test_cr100_arm_1_an_unaware_person_is_stamped_what_the_witness_is(monkeypatch):
    w = _rising()
    flows = W.flows_in(w)
    (s,) = flows.strands
    assert s.rung == "S" and not W.concluded(w, s)
    seen, bare, other = (w.persons[x] for x in ("p_low", "p_mid", "p_other"))
    assert W.flows_known(w, seen) and W.flows_known(w, bare) == () and W.flows_known(w, other) == ()   # his ledger holds none of it
    want = ("S", "p_high")
    assert [W.flow_stakes_within(w, p, flows) for p in (seen, bare, other)] == [want] * 3
    assert W.flow_stakes_within(w, w.persons["p_high"], flows) == ("S",)         # never himself
    # through the producer: the empty-ledger person's `need` question carries them, the old call carries none
    _switch(monkeypatch, w, False)
    assert W.questions_for(w, bare) == []
    (q,) = W.questions_for(w, bare, flows=flows)[:1]
    assert {("S", "Rung"), ("p_high", "Person")} <= set(q.classes) and _carried(q) == {"S", "p_high"}
    # one stamp carried by both stamps is kept once (the witness's own-ledger stamp and the within-stamp name the same ids)
    _switch(monkeypatch, w, True)
    both = W.questions_for(w, seen, flows=flows)[0]
    # S-R04.c6.01 (H-1347): a settlement is ALSO stamped `Haven` (`move`'s class), so `S` appears once PER CLASS; "kept once" is read per (id, class) pair
    pairs = [c for c in both.classes if c[0] in want]
    assert len(pairs) == len(set(pairs)) and pairs.count(("S", "Rung")) == 1 and _carried(both) == set(want), pairs
    revert_cr100(monkeypatch, w)


def test_cr100_arm_2_a_person_outside_the_rung_receives_none_and_one_inside_it_receives_them():
    w = _rising()
    _at(w, "p_s2", "S2", 1)                                      # a settlement of another duchy
    flows = W.flows_in(w)
    checked = 0
    for pid in ("p_far", "p_s2"):                                # a root outside the realm; a rung beside the strand's, not under it
        assert "S" not in W._StrifeReading(w).ancestry(pid)
        assert W.flow_stakes_within(w, w.persons[pid], flows) == (), pid
        checked += 1
    assert W.flow_stakes_within(w, w.persons["p_other"], flows) == ("S", "p_high")               # control: the one beside him, inside it
    _at(w, "p_in", "S", 2)                                                                      # and a person placed inside it is stamped
    assert W.flow_stakes_within(w, w.persons["p_in"], W.flows_in(w)) == ("S", "p_high")
    checked += 1
    assert checked == 3


def test_cr100_arm_3_a_concluded_strand_and_a_grouped_strand_stamp_nothing():
    w = _rising()
    flows = W.flows_in(w)
    other = w.persons["p_other"]
    assert W.flow_stakes_within(w, other, flows) == ("S", "p_high")                              # control: open, it stamps
    ev(w, "e_cede", "rung.ceded", ["S"], tick=2)
    flows = W.flows_in(w)
    (s,) = flows.strands
    assert W.concluded(w, s)
    assert W.flow_stakes_within(w, other, flows) == ()
    # grouped under the flow above: more open strands at one hearth than `flow_capacity` presents; the rest stamp nothing
    w = _world()
    cap = W.flow_capacity(w.rungs["Hh"].kind)
    k = cap + 2
    for n in range(k):
        _at(w, f"p_x{n}", "Hh", 10 + n)
        ev(w, f"e_x{n}", "rung.seized", [f"p_x{n}"], tick=1)
    flows = W.flows_in(w)
    slots, grouped = W.presented(w, flows)
    assert len([x for x in flows.strands if x.rung == "Hh"]) == k and len(slots["Hh"]) == cap and len(grouped) == k - cap
    seen = W.flow_stakes_within(w, w.persons["p_other"], flows)
    held = {x.id: x for x in flows.strands}
    assert set(seen) == {p for sid in slots["Hh"] for p in held[sid].parties}
    assert len(seen) == cap and not set(seen) & {p for sid in grouped for p in held[sid].parties}


def test_cr100_arm_4_the_switch_off_reads_no_flow_and_flows_none_changes_nothing(monkeypatch):
    w = _rising()
    flows = W.flows_in(w)

    def refused(*a, **k):
        raise AssertionError("the within term was read with no flows")
    monkeypatch.setattr(W, "flow_stakes_within", refused)
    checked = 0
    plain = {pid: W.questions_for(w, p) for pid, p in w.persons.items()}
    for pid, p in w.persons.items():
        assert W.questions_for(w, p, flows=None) == plain[pid], pid
        checked += 1
    monkeypatch.undo()
    # the term present but empty for a person outside every rung reads as no term at all
    for pid in ("p_far",):
        assert W.questions_for(w, w.persons[pid], flows=flows) == plain[pid]
        checked += 1
    assert checked == len(w.persons) + 1
    assert any(W.questions_for(w, p, flows=flows) != plain[pid] for pid, p in w.persons.items())  # control: it can differ
    # the driver: `flows_in` is read once per barrier and only with the switch on; the unaware person's question carries the stake
    from engine.season.loop.driver import SeasonDriver
    reads = []
    real = W.flows_in
    monkeypatch.setattr(W, "flows_in", lambda *a, **k: (reads.append(1), real(*a, **k))[1])
    w.frozen = True
    revert_cr100(monkeypatch, w)
    off = SeasonDriver(w)._questions_at_barrier()
    assert reads == [] and off == {pid: W.questions_for(w, p) for pid, p in w.persons.items()}
    _within(monkeypatch, w)
    on = SeasonDriver(w)._questions_at_barrier()
    assert len(reads) == 1
    assert _carried(on["p_mid"][0]) == {"S", "p_high"} and on["p_far"] == off["p_far"]


def _planted(pre="", away=()):
    """A realm built here and not from `_world()`, so every rung, person, tenure and event id can carry `pre` (the rename falsifier): a
    realm R over two duchies, each with a settlement, a hearth under the first, a holder at S, two persons at the hearth (`a` saw
    the rising, `b` heard nothing) and `c` at S2. `away` names persons placed at S2 instead of where they stand."""
    from engine.season.data.fixtures import DEFAULT_FIXTURES
    from engine.season.state.world import World
    w = World(world_seed=1, fixtures=DEFAULT_FIXTURES, event_kinds=P._PROBE_WORLD_KINDS)
    for rid, kind in (("R", "realm"), ("D", "duchy"), ("D2", "duchy"), ("S", "settlement"), ("S2", "settlement"), ("Hh", "hearth")):
        w.rungs[pre + rid] = Rung(pre + rid, kind)
    for n, (sub, obj) in enumerate((("D", "R"), ("D2", "R"), ("S", "D"), ("S2", "D2"), ("Hh", "S"))):
        w.add_tenure(Tenure(f"{pre}t{n}", pre + sub, pre + obj, "contain", 0))
    for pid, home in (("a", "Hh"), ("b", "Hh"), ("c", "S2"), ("h", "S")):
        home = "S2" if pid in away else home
        w.persons[pre + pid] = Person(pre + pid, "a planted person")
        w.rungs[pre + pid] = Rung(pre + pid, "person")
        w.add_tenure(Tenure(f"{pre}h_{pid}", pre + pid, pre + home, "contain", 0))
        w.add_tenure(Tenure(f"{pre}r_{pid}", pre + pid, pre + home, W.RESIDE_KIND, 0))
    assert witness(w, pre + "a", ev(w, pre + "e_rise", "rung.seized", [pre + "S", pre + "h"]))
    return w


def _field(w, pre):
    """Each person's within-stamp, by the id he carries with `pre` taken off."""
    flows = W.flows_in(w)
    return {pid[len(pre):]: tuple(i[len(pre):] for i in W.flow_stakes_within(w, p, flows)) for pid, p in sorted(w.persons.items())}


def test_cr100_arm_5_the_rename_falsifier_and_the_field_follows_the_seat():
    plain, renamed = _field(_planted(), ""), _field(_planted("zz_"), "zz_")
    assert plain == renamed
    assert plain == {"a": ("S", "h"), "b": ("S", "h"), "c": (), "h": ("S",)}                  # control: the planted world stamps
    moved = _field(_planted(away=("b",)), "")                                                  # one seat to another rung
    assert moved["b"] == () and moved["a"] == plain["a"] and moved != plain
    assert _field(_planted("zz_", away=("b",)), "zz_") == moved                                # and renaming that changes nothing


def test_cr100_arm_6_the_realm_rung_strands_of_the_open_era_are_stamped_whole_and_a_duchy_s_beyond_its_capacity_are_not():
    """`presented` shows no realm-kind strand (so its capacity of one reaches none), yet the within-stamp reads EVERY strand of the open era at the realm rung (`within_stamped`)."""
    w = _world()
    for i in range(6):                                           # six settlements under D: three disjoint duchy-rung strands
        w.rungs[f"X{i}"] = Rung(f"X{i}", "settlement")
        w.add_tenure(Tenure(f"t_cr100_x{i}", f"X{i}", "D", "contain", 0))
    ev(w, "e_r1", "rung.seized", ["S", "S2"], tick=1)            # two realm-rung strands: disjoint referent pairs, no step shared
    ev(w, "e_r2", "rung.seized", ["S3", "S4"], tick=2)
    for k, (a, b) in enumerate((("X0", "X1"), ("X2", "X3"), ("X4", "X5"))):
        ev(w, f"e_d{k}", "rung.seized", [a, b], tick=3 + k)
    flows = W.flows_in(w)
    by = {s.id: s for s in flows.strands}
    realm = {i for i, s in by.items() if s.rung == "R"}
    duchy = {i for i, s in by.items() if s.rung == "D"}
    assert realm == {"e_r1", "e_r2"} and duchy == {"e_d0", "e_d1", "e_d2"} and not any(W.concluded(w, s) for s in flows.strands)
    assert W.flow_capacity(W.REALM_KIND) == 1 and realm <= set(W.open_era(flows).strands)
    slots, grouped = W.presented(w, flows)
    assert "R" not in slots and realm <= set(grouped)                       # `presented` shows neither realm strand ...
    assert len(duchy) > W.flow_capacity("duchy") and len(slots["D"]) < len(duchy)
    got = set(W.flow_stakes_within(w, w.persons["p_other"], flows))
    assert {"S", "S2", "S3", "S4"} <= got                                   # ... and the stamp carries the referents of BOTH
    shown = {x for sid in slots["D"] for x in by[sid].referents}
    hidden = {x for sid in duchy - set(slots["D"]) for x in by[sid].referents}
    assert shown and hidden and got - {"S", "S2", "S3", "S4"} == shown      # a duchy strand `presented` does not show is still capped
    assert not got & hidden

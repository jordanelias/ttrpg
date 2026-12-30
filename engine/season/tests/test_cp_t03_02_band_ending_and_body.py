"""CP-T03-02 -- THE BAND'S EVENT SAYS HOW THE FIGHT ENDED, AND WHAT THE BODY NOW IS.

(i) Every success Event of a fight's Felled/Wounded band carries `Event.ending`: `(pid, felled | yielded |
prevailed | undecided)` per party, read off the scene's lifted `wound_state` and `surrender`
(`loop/effects_combat.py::fight_ending`). (ii) Each wounded party's `body.changed` carries the Observation
`(pid, "body", v)`, `v` the body the write LEAVES him with, on `Event.observed` -- deposited by WITNESS's
shipped `observation_deposit_mode` (`actor`), no new channel.
[ASSUMPTION; medium; Jordan to correct; revert: the field and the Observation]

  FALSIFIER: after a Wounded band, the observer the shipped mode deposits to (the act's ACTOR) holds
  `(subject, "body", v)` with `v` the WRITTEN body, and a non-witness holds none.
  MUTATION (executed below, not by hand): build the Observation off the body read before the write and
  `v` is the pre-fight body -- the falsifier's check goes red.
  ⚠ STATED LIMIT: under `actor` mode only the act's actor holds the body Observation; a bystander who saw
  the fight holds `body.changed` (the event-kind claim) but not the value. CP-T03-08's bystander input is
  not widened here.
"""
from __future__ import annotations

from ..data.matrix import Step, WriteClass
from ..data.rosters import FELLED, UNTOUCHED, WOUNDED
from ..harness import probes as P
from ..loop.driver import SeasonDriver, mint_token
from ..queries import person_q as PQ
from ..seam import Resolution, degree_of
from ..state.carriers import Act
from ._scar_helpers import party_state
from ._seat_at_success import challenge_at_success  # noqa: F401  (the fixture; its reason is in its module)

import pytest

pytestmark = pytest.mark.notice_off      # R07.fi B98.18: `notice_arm` ships `on`; this file reads what a bystander deposits

ACTOR, SUBJECT = "p_low", "p_mid"      # `tiny_world`: co-located, so a `fight` between them is admitted

_BAND_STATE = {FELLED: dict(felled=True, wounds=2, left=0),
               WOUNDED: dict(wounds=1, left=5),
               UNTOUCHED: dict()}


def _fight(actor_band, subject_band, yielder=None, fan=None, aid="cp302", beat=None, mortal=None):
    """`ACTOR` fights `SUBJECT` through the real fold and gate at RESOLVE, the band minted by `degree_of`
    as `resolve()`'s seam branch mints it; then WITNESS at the given `fan_out_mode` (the shipped one when
    `None`). `beat` is the scene's `DecisiveBeat` as the seam lifts it (a dict), or `None` (B14.03); `mortal` is the
    seam's `{pid: band}` lift of the mortal draw's band, or `None` (B42.01)."""
    w = P.tiny_world()
    if fan is not None:
        w.fixtures = w.fixtures.sweep("fan_out_mode", fan)
    before = {pid: w.persons[pid].body for pid in (ACTOR, SUBJECT)}
    d = SeasonDriver(w)
    w.step = Step.RESOLVE
    w.frozen = False
    raw = {"wound_state": {SUBJECT: party_state(**_BAND_STATE[subject_band]),
                           ACTOR: party_state(**_BAND_STATE[actor_band])}}
    if yielder is not None:
        raw["surrender"] = {"by": yielder, "turn": 1, "accepted": True}
    if beat is not None:
        raw["beat"] = beat
    if mortal is not None:
        raw["mortal"] = mortal
    res = Resolution(degree_of(raw, SUBJECT, w.fixtures), raw)
    act = Act(id=aid, actor=ACTOR, verb="fight", payload={"subject": SUBJECT})
    out = d._fold(w, mint_token(w, WriteClass.ACTS), act, res)
    for e in out:
        w.log.append(e)
        d.act_of[e.id] = act
    w.step = Step.WITNESS
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    return w, out, before


def _body_claims(w, pid) -> dict:
    """Each person's held `(subject, "body", v)` values about `pid`."""
    return {p.id: [c.value for c in p.ledger if c.subject == pid and c.predicate == "body"]
            for p in w.persons.values()}


def _falsifier_holds(w, before) -> list:
    """The home's falsifier as a check; returns its failures (empty = it holds)."""
    bad = []
    written = w.persons[SUBJECT].body
    if written == before[SUBJECT]:
        bad.append("setup: the subject was not bled")
    held = _body_claims(w, SUBJECT)
    if held.get(ACTOR) != [written]:
        bad.append(f"the actor holds {held.get(ACTOR)} for the subject's body, written {written}")
    witnesses = {p.id for p in w.persons.values()
                 if any(c.predicate == "body.changed" and c.subject == SUBJECT for c in p.ledger)}
    non = [pid for pid in w.persons if pid not in witnesses and pid != ACTOR]
    if not non:
        bad.append("setup: everyone witnessed, so the non-witness clause is vacuous")
    bad += [f"non-witness {pid} holds {held[pid]}" for pid in non if held[pid]]
    return bad


def test_falsifier_the_actor_holds_the_written_body_and_a_non_witness_holds_none():
    w, out, before = _fight(UNTOUCHED, WOUNDED)
    # B05.09: the fight's survivors are raised in `arms` (a non-holder minted a first rank), one `capability.raised` after the
    # body Event (B05.99 rewrite; was the body Event alone)
    assert [e.kind for e in out] == ["body.changed", "capability.raised"], [e.kind for e in out]
    assert _falsifier_holds(w, before) == []
    e = out[0]
    assert any(o.subject == SUBJECT and o.predicate == "body" and o.value == w.persons[SUBJECT].body
               for o in e.observed), e.observed


def test_under_actor_mode_a_bystander_witness_holds_the_wound_but_not_the_value():
    """The stated limit, observed: everyone witnesses (`total`), only the actor holds the value."""
    w, _out, _b = _fight(UNTOUCHED, WOUNDED, fan="total")
    held = _body_claims(w, SUBJECT)
    bystanders = [pid for pid in w.persons if pid not in (ACTOR, SUBJECT)]
    assert bystanders
    for pid in bystanders:
        assert any(c.predicate == "body.changed" for c in w.persons[pid].ledger), f"{pid} did not witness"
        assert held[pid] == [], f"bystander {pid} holds {held[pid]}"
    assert held[ACTOR] == [w.persons[SUBJECT].body]


def test_the_ending_per_party_on_every_band_event():
    checked = 0
    for (a, s, yielder), want in {
            (UNTOUCHED, WOUNDED, None): {ACTOR: "undecided", SUBJECT: "undecided"},
            (WOUNDED, FELLED, None): {ACTOR: "prevailed", SUBJECT: "felled"},               # B14.02: the one left standing
            (FELLED, WOUNDED, None): {ACTOR: "felled", SUBJECT: "prevailed"},
            (UNTOUCHED, WOUNDED, SUBJECT): {ACTOR: "prevailed", SUBJECT: "yielded"}}.items():
        _w, out, _b = _fight(a, s, yielder=yielder)
        assert out
        for e in out:
            assert dict(e.ending) == want, (a, s, yielder, e.kind, e.ending)
            assert [pid for pid, _ in e.ending] == [ACTOR, SUBJECT], e.ending
            checked += 1
    assert checked >= 4


def test_a_felled_party_the_draw_lets_live_reads_spared_or_left_for_dead_and_his_opponent_prevailed():
    """B42.01 (H-577): the seam has overwritten the spared man's `wound_state` with the draw (`felled=False`), so the band
    he stood up at, lifted as `result["mortal"]`, is what says he was felled and spared."""
    checked = 0
    for band, ending in (("success", "spared"), ("overwhelming", "spared"), ("partial", "left_for_dead")):
        _w, out, _b = _fight(WOUNDED, WOUNDED, mortal={SUBJECT: band})
        assert out
        for e in out:
            assert dict(e.ending) == {ACTOR: "prevailed", SUBJECT: ending}, (band, e.kind, e.ending)
            checked += 1
    assert checked >= 3
    # CONTROL, the band filter: a WOUNDED man (not felled) whose draw stood at Failure -- `combat/core.py::_COMBAT_LABEL`'s `'fail'` -- is not a man
    # the draw spared: neither `spared` nor `left_for_dead`, and with no one down, both parties read `undecided`. (The old control passed a FELLED
    # state with `"failure"`, so `felled` was read first and the filter was never observed.)
    _w, out, _b = _fight(WOUNDED, WOUNDED, mortal={SUBJECT: "fail"})
    assert out and all(dict(e.ending) == {ACTOR: "undecided", SUBJECT: "undecided"} for e in out), [e.ending for e in out]


def test_an_untouched_fight_carries_no_ending_and_no_body():
    _w, out, _b = _fight(UNTOUCHED, UNTOUCHED)
    assert [e.kind for e in out] == ["contest.undecided"], [e.kind for e in out]
    assert all(e.ending == () and not any(o.predicate == "body" for o in e.observed) for e in out)


def test_a_felled_party_carries_no_body_observation():
    """A felled man is removed and carries no body Observation; only the wounded party's body is observed, riding
    every kind the wounded body subject earns (here `body.changed`; a yielder's `duel.yielded` too --
    `loop/effects_combat.py`, the CP-T03-02 (ii) comment at the body subject)."""
    _w, out, _b = _fight(WOUNDED, FELLED)
    by_kind = {e.kind: [o for o in e.observed if o.predicate == "body"] for e in out}
    assert [o.subject for o in by_kind.get("body.changed", [])] == [ACTOR], by_kind
    assert "person.died" in by_kind, by_kind
    assert by_kind["person.died"] == [], by_kind


def test_a_capture_yielded_at_the_untouched_band_stamps_the_ending_on_person_captured():
    """`Event.ending` is NOT a Felled/Wounded-only field: `capture`'s Untouched band runs the effect (it declares
    `Tenure.since`), `_eff_capture` returns `_eff_kill`'s `ending` with the opened edge, and the fold stamps it on every
    success Event -- here `person.captured`, the captive `yielded`, the actor `prevailed` (B14.02), actor first."""
    from .test_cp_t03_09_capture import ACTOR as C_ACTOR, CAPTIVE, _capture, _fold_at, _scene, _world as _cworld
    w, d = _cworld()
    out = _fold_at(w, d, _capture(0), UNTOUCHED, _scene(surrender=dict(by=CAPTIVE, turn=1, accepted=True)))
    assert [e.kind for e in out] == ["person.captured"], [e.kind for e in out]
    (e,) = out
    assert e.ending, "the Untouched capture's Event carries no ending"
    assert e.ending == ((C_ACTOR, "prevailed"), (CAPTIVE, "yielded")), e.ending      # B14.02: the actor is left standing


BYSTANDER = "p_other"      # `tiny_world`: at the hearth with both, so he witnesses the blow


def _dispute(w, holder, referent) -> bool:
    fx = w.fixtures
    return PQ.holds_dispute(w.persons[holder], referent, fx.get("scar_weight_shift"), fx.get("sworn_bond"),
                            fx.get("scar_hold"), fx.get("scar_primary_mass"))


def test_a_blow_that_wrote_nothing_is_held_against_its_doer():
    """B42.09 (COMBAT-016): a `fight`'s Declared-band Event wrote nothing, and its deposit was about the act's REFERENT, which
    `person_q.attributed_deeds` then reads as the doer -- the beaten man was the one everyone blamed. Through the real RESOLVE,
    ENCOUNTER and WITNESS: over the trials where both live, the struck man and the bystander dispute the ACTOR in every one,
    and the bystander does not dispute the struck man; nor does the actor, unless he was himself wounded (B42.13, below)."""
    checked = both = 0
    for i in range(20):
        w = P.tiny_world()
        d = SeasonDriver(w)
        d.matter(mint_token(w, WriteClass.MATTER), [])
        for pid in (ACTOR, SUBJECT, BYSTANDER):
            w.persons[pid].pursuits = {"justice": 3.0}
        depth = w.fixtures.get("contest_max_depth")
        w.step, w.frozen = Step.RESOLVE, False
        out = d.resolve(mint_token(w, WriteClass.ACTS), [Act(id=f"bl{i}", actor=ACTOR, verb="fight", payload={"subject": SUBJECT})], depth)
        out = out + d.encounter(mint_token(w, WriteClass.ACTS), out, depth)
        w.log.extend(out)
        d.witness(mint_token(w, WriteClass.INTERIOR), out)
        if ACTOR not in w.persons or SUBJECT not in w.persons:
            continue
        assert any(e.kind == "fight.declared" for e in out), [e.kind for e in out]
        assert _dispute(w, SUBJECT, ACTOR) and _dispute(w, BYSTANDER, ACTOR), (i, "the doer is not held to account")
        assert not _dispute(w, BYSTANDER, SUBJECT), (i, "the struck man is blamed")
        # B42.13: an actor WOUNDED in the same fight holds the hand that names the man who struck him, so HE disputes the struck man
        # (a patient of his blow); an actor left unwounded, the one-way blow, does not.
        hurt = (ACTOR, ACTOR, SUBJECT) in {(p.id, c.subject, c.value) for p in w.persons.values() for c in p.ledger if c.predicate == PQ.HAND_PREDICATE}
        assert _dispute(w, ACTOR, SUBJECT) == hurt, (i, hurt, "the actor's grudge is not the hand's")
        both += hurt
        checked += 1
    assert checked >= 10 and 0 < both < checked, (checked, both)       # both halves of the clause were observed


def test_an_answered_challenge_is_no_aggression_against_the_accepter(challenge_at_success):   # B28.06: the issue's fold, not its draw
    """B42.09's derivation kept `accept` among the violent Declared kinds, so a bystander at a CONSENTED duel (a challenge, then
    `accept`) held `accept.declared` against the man who answered it: 38/38 disputed the accepter, 0/38 the challenger. A violent row
    deposits about its actor only where it is CONTESTED AGAINST its `subject` (`fight`, `capture`); `accept`'s opponent is `to`. Through
    the real challenge then accept walk (`test_b11a_duel_reach::_a_duel`), both alive: the bystander holds the `accept.declared` claim
    (so its absence about the accepter is not an absent claim) yet attributes it to no one; and where the duel's own wound is not
    held against the accepter either (the hand that wounds is a separate deed, B42.10), he does not dispute him.
    CONTROL: `test_a_blow_that_wrote_nothing_is_held_against_its_doer`, above, keeps `fight.declared` held against its doer."""
    from .test_b11a_duel_reach import A as ACCEPTER, B as CHALLENGER, ROOM, _a_duel
    checked = unmarked = 0
    for i in range(24):
        w, _ = _a_duel(i)
        if ACCEPTER not in w.persons or CHALLENGER not in w.persons:
            continue
        ledger = w.persons[ROOM].ledger
        assert any(c.predicate == "accept.declared" for c in ledger), (i, "the bystander holds no accept.declared claim")
        attributed = [c for c in PQ.attributed_deeds(ledger, ACCEPTER) if c.predicate != "duel.fought"]      # v19 DUELS: that he fought is his, and judged by nobody
        assert not any(c.predicate == "accept.declared" for c in attributed), (i, "held against the accepter")
        if not attributed:       # no wound of his making is held against him: nothing is left to dispute
            assert not _dispute(w, ROOM, ACCEPTER), (i, "the bystander disputes the man who answered the challenge")
            unmarked += 1
        checked += 1
    # B42.11: a yield is its yielder's deed now (`rosters.yaml: kinds_whose_subject_is_the_doer`), so the accepter who gave way holds an attributed
    # `duel.yielded` of his own and leaves the unmarked branch: 17 of 24 before, 8 now; the minimum is the 8 the walk observes.
    assert checked >= 10 and unmarked >= 8, (checked, unmarked)


def test_the_struck_man_names_who_struck_him():
    """B42.10 (COMBAT-017): in a real attack where BOTH parties are wounded, the victim's `seen` anchored on the first changed
    thing, which was the attacker's own body, so he never saw who struck him (`attackers_of` was empty). Through the real RESOLVE,
    ENCOUNTER and WITNESS: over the trials where both live and both are wounded, the struck man's `attackers_of` names the
    ACTOR in every one, and he forms `fight` on him in the `defence` context."""
    from ..decision.options import _OPPONENT_DEED_KINDS, opening_set
    from ..state.carriers import Question, View
    checked, too_hurt = 0, 0
    for i in range(40):
        w = P.tiny_world()
        d = SeasonDriver(w)
        d.matter(mint_token(w, WriteClass.MATTER), [])
        for pid in (ACTOR, SUBJECT, BYSTANDER):
            w.persons[pid].pursuits = {"justice": 3.0}
        depth = w.fixtures.get("contest_max_depth")
        w.step, w.frozen = Step.RESOLVE, False
        out = d.resolve(mint_token(w, WriteClass.ACTS), [Act(id=f"sk{i}", actor=ACTOR, verb="fight", payload={"subject": SUBJECT})], depth)
        out = out + d.encounter(mint_token(w, WriteClass.ACTS), out, depth)
        w.log.extend(out)
        d.witness(mint_token(w, WriteClass.INTERIOR), out)
        if ACTOR not in w.persons or SUBJECT not in w.persons:
            continue
        hurt = {o.subject for e in out if e.kind == "body.changed" for o in e.observed if o.predicate == "body"}
        if not {ACTOR, SUBJECT} <= hurt:
            continue
        assert PQ.attackers_of(w.persons[SUBJECT].ledger, SUBJECT, _OPPONENT_DEED_KINDS) == {ACTOR}, (i, "the struck man did not see who struck him")
        q = Question("q:sk", "need", (ACTOR,), ACTOR, classes=())
        opened = [c for c in opening_set(w.persons[SUBJECT], View(SUBJECT, [], w.fixtures.get("view_k"), q), q, w.fixtures)
                  if c.verb == "fight" and c.subject == ACTOR]
        # B51.10 (R-12, R-27; `Fixtures body_band_offers`): strictly under the lowest body band a person is offered no contest he would start, a `fight` back included
        floor = w.fixtures.get("band_floors")["body"]["withdrawal_only"]
        if w.persons[SUBJECT].body < floor:
            assert not opened, (i, w.persons[SUBJECT].body, "a man under the lowest band was offered a `fight`")
            too_hurt += 1
            continue
        assert opened, (i, "no `fight` on his attacker in the defence context")
        checked += 1
    assert checked >= 7 and too_hurt >= 1, (checked, too_hurt)


def _own_wound_doer(w, holder, pid):
    """`deed_doer` on `holder`'s own, untold `body.changed` claim about `pid` -- the claim the holder judges the wound by -- read as
    `suffered_deeds` and `attributed_deeds` ask it (`_seen_index` of the same ledger). Exactly one such claim, or the setup is wrong."""
    mine = [c for c in w.persons[holder].ledger if c.predicate == PQ.BODY_KIND and c.subject == pid and not c.chain]
    assert len(mine) == 1, (holder, pid, mine)
    return PQ.deed_doer(mine[0], PQ._seen_index(w.persons[holder].ledger))


def _hands(w):
    """Every `struck_by` claim any ledger holds, `{(holder, subject, value)}`."""
    return {(p.id, c.subject, c.value) for p in w.persons.values() for c in p.ledger if c.predicate == PQ.HAND_PREDICATE}


def test_a_wounded_actor_names_his_opponent():
    """B42.13 (B15.14 Stage 1, COMBAT-033): a two-party `fight` in which the ACTOR is the only wounded party. His own sighting names HIM as
    the `who` of his own wound, so the `seen.who` pairing named nobody (`deed_doer` was `None`, the 3 actor cases of the proposal's
    reading). Under the shipped `actor` mode the Event's `observed` reaches the actor, who holds `(actor, struck_by, opponent)`
    and `deed_doer` names the man who struck him. Nobody holds a hand naming the OPPONENT as struck (he is not wounded here), and the
    felled actor's `person.died` reading is `test_a_felled_actor_names_the_party_left_standing` in `tests/valoria/test_combat_scene_shape.py`."""
    w, out, _before = _fight(WOUNDED, UNTOUCHED)
    assert [e.kind for e in out][0] == "body.changed", [e.kind for e in out]
    assert _own_wound_doer(w, ACTOR, ACTOR) == SUBJECT          # red before the edit: `None`
    assert _hands(w) == {(ACTOR, ACTOR, SUBJECT)}, _hands(w)


def test_a_struck_and_struck_yielder_names_his_opponent():
    """B42.13 (B15.14 Stage 1): both parties wounded in one lap, the SUBJECT the yielder. The ACTOR half is the one the edit repairs
    (`deed_doer` on his own wound was `None`: the pairing names him `who` of it, and the struck-and-struck guard refuses a man seen
    acting); the NON-ACTOR half named the opponent before the edit and is held (asserted, so the file cannot go green on the half
    that never failed). No hand names a man as struck by himself or the non-actor as struck by the actor: the non-actor's wound
    reaches the actor's ledger only as the sighting, and he holds no hand."""
    w, _out, _before = _fight(WOUNDED, WOUNDED, yielder=SUBJECT)
    assert _own_wound_doer(w, ACTOR, ACTOR) == SUBJECT          # the actor half: red before the edit (`None`)
    assert _own_wound_doer(w, SUBJECT, SUBJECT) == ACTOR        # the non-actor half: held
    assert _hands(w) == {(ACTOR, ACTOR, SUBJECT)}, _hands(w)    # one hand, the actor's own: none minted on the non-actor


def test_a_kinsman_judges_a_killing_harder_than_a_stranger():
    """B42.12 (COMBAT-031, c_feud BS-7): a witness of a killing who holds a `bond:kin` claim of the dead man judged the killer exactly as a
    stranger did (`_bond` read the stored stance alone: -0.18 in both arms). Through the real fold and WITNESS: the bystander's ledger
    is copied into arm k0 (a stranger) and arm k1 (the same ledger plus `bond:kin` of the dead), at one seed. At `kin_bond` > 0 the kinsman's
    regard of the killer, and his grievance against him, are the harder; at the shipped 0.0 the arms read the same, to the bit."""
    import copy
    from ..state.carriers import Claim
    w, out, _before = _fight(UNTOUCHED, FELLED)
    assert "person.died" in [e.kind for e in out] and SUBJECT not in w.persons
    bystander = w.persons[BYSTANDER]
    bystander.pursuits = {"justice": 3.0}
    conf = w.fixtures.get("confidence_default")
    k0, k1, k_rival, k_told = (copy.deepcopy(bystander) for _ in range(4))
    k1.ledger.append(Claim("c_kin", BYSTANDER, SUBJECT, PQ.BOND_STEM + "kin", True, 0, "firsthand", conf, "own"))
    k_rival.ledger.append(Claim("c_rival", BYSTANDER, SUBJECT, PQ.BOND_STEM + "rivalry", True, 0, "firsthand", conf, "own"))
    k_told.ledger.append(Claim("c_told", BYSTANDER, SUBJECT, PQ.BOND_STEM + "kin", True, 0, "told_by", conf, "own", chain=(SUBJECT,)))   # a TOLD kinship is the teller's, not his

    def read(p, fx):
        return PQ.regard(p, ACTOR, fx), PQ.grievance_against(p, ACTOR, fx).deeds

    control = w.fixtures.sweep("kin_bond", 0.0)                   # B37p.02 ships 0.5: the control is swept, not shipped
    base = read(k0, control)
    assert base[0] < 0 and base[1] > 0, base                       # the stranger condemns the killer: the arm below has something to deepen
    assert read(k_rival, control) == base and read(k1, control)[1] == base[1] and read(k1, control)[0] < base[0] - 10      # CONTROL: at 0.0 kin adds nothing to the grievance (what a kinsman FEELS is `own_worth`'s, ED-IN-0606)
    checked = 0
    prev = base
    for b in (0.5, 1.0):
        fx = w.fixtures.sweep("kin_bond", b)
        assert read(k0, fx) == read(k_rival, fx) == read(k_told, fx) == base   # a stranger, a bond that is no kinship and a told kinship read nothing
        r, g = read(k1, fx)
        assert r < prev[0] and g > prev[1], (b, (r, g), prev)       # the kinsman's regard is lower and his grievance larger, more so as the dial rises
        prev = (r, g)
        checked += 1
    assert checked == 2


def test_a_holder_witnessing_his_own_conferral_keeps_the_office_not_himself():
    """B42.10 (R8.4): the struck man's own body is what HE holds, so his `seen` is about himself where the Event CHANGED him. A confer or give changes
    a `hold` Tenure's own id, which `_public_edge_ends` expands to `(holder, office)`; the holder it names was not changed, and he keeps the office he holds
    (R8.4's last row), as before B42.10 (the first held object). The RAW change subjects decide, not the expanded ones."""
    from .. import epistemic as EP
    from ..state.carriers import Event, Tenure
    w = P.tiny_world()
    w.add_tenure(Tenure("t_conf", ACTOR, "off_x", "hold", since=0))
    e = Event("e_conf", "office.conferred", [P.about(w, "t_conf")], ["ROOT"], 0)
    assert EP._public_edge_ends(w, "t_conf") == (ACTOR, "off_x")        # setup: the change names the edge, which expands to its holder
    checked = 0
    for mode in ("actor", "all_five"):
        assert EP.seen_subject(w, e, ACTOR, mode) == "off_x", mode         # the holder-witness keeps the office, not himself
        assert EP.seen_subject(w, e, SUBJECT, mode) == ACTOR, mode         # CONTROL: a witness who holds nothing named reads the first changed thing
        checked += 1
    assert checked == 2


def test_a_second_wound_in_the_lap_that_names_no_one_leaves_the_fights_wound_unnamed():
    """B42.13: `(subject, struck_by, opponent)` is keyed `(subject, when, lap)`, no Event id, so a wound of the same man in the same lap whose own sighting
    names no one (a hunger wound: MATTER's `body.changed` has no act, so no `who`) or a different `who` (a second blow) makes the pairing ambiguous:
    `deed_doer` is `None`, as before B42.13 widened the read. Real fight ledger for the actor, the second sighting hand-built as WITNESS deposits an actorless
    or other-handed one (same subject, `when`, `lap` and stratum). The claims share one key, so the fight's own wound claim reads `None` with it."""
    from ..epistemic import Seen
    from ..state.carriers import Claim
    w, _out, _before = _fight(WOUNDED, UNTOUCHED)
    led = list(w.persons[ACTOR].ledger)
    (wound,) = [c for c in led if c.predicate == PQ.BODY_KIND and c.subject == ACTOR and not c.chain]
    sg = next(c for c in led if c.predicate == PQ.SEEN_PREDICATE and c.subject == ACTOR and not c.chain)
    assert PQ.deed_doer(wound, PQ._seen_index(led)) == SUBJECT          # CONTROL: the fight's wound alone names the man who struck him
    checked = 0
    for who in (None, "p_high"):                                        # a hunger wound; a second blow by a third hand
        extra = Claim(f"c_second_{checked}", ACTOR, ACTOR, PQ.SEEN_PREDICATE, Seen(stratum=sg.value.stratum, who=who), sg.when, "firsthand", 100, "own", sg.lap)
        assert PQ.deed_doer(wound, PQ._seen_index(led + [extra])) is None, who
        checked += 1
    assert checked == 2
    # The hand is shared by both kinds (T-1): a later DEATH of the same man in the lap, seen by a third hand, is not the fight's either; his own hand's sighting is.
    died = Claim("c_died", ACTOR, ACTOR, PQ.PERSON_DIED, True, wound.when, "firsthand", 100, "own", wound.lap)
    assert PQ.deed_doer(died, PQ._seen_index(led + [died])) == SUBJECT                      # CONTROL: his death with no other hand named
    killer = Claim("c_killer", ACTOR, ACTOR, PQ.SEEN_PREDICATE, Seen(stratum=sg.value.stratum, who="p_high"), sg.when, "firsthand", 100, "own", sg.lap)
    assert PQ.deed_doer(died, PQ._seen_index(led + [died, killer])) is None


def _lap_wound_readings(i, strikers):
    """One real lap (RESOLVE, ENCOUNTER, WITNESS on `tiny_world` with a second bystander): each of `strikers` fights `SUBJECT`. Returns
    `{(role, answer): n}` over every untold `body.changed` claim any holder keeps of a man the lap wounded, `deed_doer` read as
    `suffered_deeds` reads it; `answer` is `right` (a man the lap's Events made his wounder: the actor of the Event, or for the wounded
    attacker his opponent), `none`, or `WRONG` (anyone else)."""
    from collections import Counter
    from ..state.attribution import causing_act
    w = P.tiny_world()
    P.place_person(w, "p_d", "a bystander", "Hh")
    d = SeasonDriver(w)
    d.matter(mint_token(w, WriteClass.MATTER), [])
    for pid in w.persons:
        w.persons[pid].pursuits = {"justice": 3.0}
    depth = w.fixtures.get("contest_max_depth")
    w.step, w.frozen = Step.RESOLVE, False
    acts = [Act(id=f"s{k}_{i}", actor=s, verb="fight", payload={"subject": SUBJECT}) for k, s in enumerate(strikers, 1)]
    out = d.resolve(mint_token(w, WriteClass.ACTS), acts, depth)
    out = out + d.encounter(mint_token(w, WriteClass.ACTS), out, depth)
    w.log.extend(out)
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    truth: dict = {}
    for e in out:
        a = causing_act(w, e) if e.kind == "body.changed" else None
        for o in e.observed if a is not None else ():
            if o.predicate == "body":
                truth.setdefault(o.subject, set()).add(a.payload["subject"] if o.subject == a.actor else a.actor)
    tally = Counter()
    for x, wounders in truth.items():
        if x not in w.persons:
            continue
        for p in w.persons.values():
            seen = PQ._seen_index(p.ledger)
            for c in p.ledger:
                if c.predicate == PQ.BODY_KIND and c.subject == x and not c.chain and c.value is True:
                    doer = PQ.deed_doer(c, seen)
                    role = "wounded" if p.id == x else ("fighter" if p.id in {ACTOR, SUBJECT, BYSTANDER} else "bystander")
                    tally[(role, "none" if doer is None else "right" if doer in wounders else "WRONG")] += 1
    return tally


def test_a_holder_who_struck_in_the_lap_does_not_name_another_hand_for_a_wound_he_may_have_dealt():
    """B42.13's pairing, the MEASURED EDGE (premise-check P3): ACTOR and BYSTANDER both fight SUBJECT in one lap. The striker's own sighting of
    his blow is anchored on HIMSELF (`seen_subject`, B42.10: he is among the changed), so on SUBJECT's key the striker holds only the OTHER
    striker's sighting, and `deed_doer` paired that one man as the doer of a wound the holder dealt himself (4 of 80 laps named the wrong man).
    A holder seen acting at the kind's strata in the lap is a second hand on a wound he holds of another: the pairing is ambiguous, `None`.
    n = 80 real laps: no holder names a man no Event made the wounder."""
    wrong = checked = 0
    for i in range(80):
        for (_role, answer), n in _lap_wound_readings(i, (ACTOR, BYSTANDER)).items():
            wrong += n if answer == "WRONG" else 0
            checked += n
    assert checked >= 500 and wrong == 0, (checked, wrong)         # 617 readings, 4 WRONG before the edit

"""Plan position `14` (U7-own) -- the unbuilt verb rows, and the binding they wait on.

What each block proves, and the control that stops it passing vacuously:

  1. THE FOLD'S COUNTERPARTY CLAUSE (`loop/resolve.py::_admits`, `COUNTERPARTY_CLAUSE`). For EVERY row
     naming a `counterparty:`, an act naming the ACTOR there -- or naming nobody -- is refused with the
     row's own `counterparty` refusal, with the precondition and eligibility stubbed open so the clause
     alone decides. Control: the same act naming another person is admitted. The loop asserts it
     checked every such row (`checked == len(rows) >= 1`).
  2. THE SELF-LOOP, END TO END: a `give` to oneself through the real fold opens nothing and leaves
     the giver's custody as it was -- a `handover` to oneself is the `Tenure(X, X)` fiat `ED-IN-0210`
     ruling 1 names. Control: the same Record to another person standing there is given.
  3. THE BARE-STRING OBLIGE (`ED-IN-0211`, the F7/F8 recurrence that reverted `_eff_oblige` once): an
     `oblige` whose object names no entity is `duty.refused` and opens no edge. Control: the same act
     on a real seat opens one.
  4. THE ALWAYS-REFUSED SET DOES NOT GROW BY THIS POSITION. Every row `14` declined stays out of
     `resolvable_verbs()` -- so it can never be formed, attempted and refused -- and the one untyped
     row that names a second party it cannot carry (`oblige`) forms no Candidate person-side. The
     corpus's always-refused set itself is pinned in `test_season_shape.py` and did not move.
  5. `destroy_record`'s HOLD IS AN ARM (`A-13` landed at v9 IN-26, RE-RECORDED as it flipped: until
     then this block asserted the row unformable, both eligibility alternatives being placeholders,
     `H-75`). v12 B26.10 shipped `H-156` option (b): the verb is no longer withheld, and forms only on a
     `Damning` paper (`world_q.papers_damning`: one he holds that names him), so a held petition naming
     another is no referent of it; the positive arm is `test_vm_mat_d_paper.py`'s.
     IN-26's corpus reading at the sink arm: the always-refused set did not move (`release` was not
     crowded out); `engine/season/tests/test_in26_record_sink.py` owns the rest.
  6. `give` IS FORMABLE: one Candidate per known receiver (`test_give.py` owns the fan's detail).
  7. CANDIDATE-WHY: `Candidate` carries no `why` -- it was written once and read nowhere.
"""
import dataclasses

import pytest

from engine.season.tests._gov_fixtures import see
from engine.season.data.verbs import COUNTERPARTY_CLAUSE, VERB_TABLE
from engine.season.decision.options import opening_set
from engine.season.harness import probes as P
from engine.season.data.matrix import Step, WriteClass
from engine.season.loop.driver import SeasonDriver, mint_token, resolvable_verbs
from engine.season.seam.contest import Resolution
from engine.season.queries.world_q import hold_force
from engine.season.state.carriers import Act, Claim, Question, View
from engine.season.tests._forgery_use import give_a_use
from ._seat_at_success import give_at_success  # noqa: F401  (the fixture; its reason is in its module)

pytestmark = pytest.mark.usefixtures("give_at_success")   # B28.02: the hand-over's fold is the question here, not its draw (`_seat_at_success.py`)

# The rows this position DECLINED or STOPPED on, each recorded with its reason in the position's
# receipt; none may become resolvable without the reason being answered first.
# roster-exempt: TEST EXPECTATION, the declined set this position's falsifier asserts.
# v9 IN-11 (#453 R-3 (b)): `repudiate` LEFT -- its row is cut, not built (`release` ends a `commit`).
# v9 IN-45: `forge` LEFT -- typed (`survey`'s cell) and effected (`_eff_forge`), the reason answered:
# its consumer first (`rosters.yaml: record_sourced_operands.faction_sheet`), `emits` the matrix row's.
# v9 IN-45: `carry` LEFT -- effected (`_eff_carry`) on the gate's existing `entity` shape, the reason
# answered: the petition's `Record.stages` is the moved subject the docket append rides on, and the
# matter is the petition's `terms` (`engine/season/tests/test_in45_carry.py`).
# v9 PC-06 K-3: `thread_read` LEFT -- typed (a `scalar_threshold` of the actor's own Thread Sensitivity,
# `H-85`), the reason answered: its carrier (`Person.thread_sensitivity`, from the cast's `ts:`), and a
# person below the gate forms no Candidate, so it is not formed-and-refused in every world
# (`engine/season/tests/test_k3_thread_sensitivity.py`).
# v10 REM-2B (restores v9 IN-33, H-58): `exchange` LEFT -- typed on its two coined operands (`return_kind`,
# `return_amount`) with an effect, `_eff_exchange`; re-recorded.
# v10 IN-61 (RS-27): `succeed` LEFT (`("succeed", "tie / knot")` -> `("tie / knot",)`) -- re-specified as the
# heir's claim (`_req_succeed`, `_eff_succeed`), the reason answered: the reader is the claim itself (it opens
# the seat), and the heir is the actor, not an unbound operand; formed only on a seat whose `successions` title
# he holds (`rosters.yaml: own_title_declines`), so it is not formed-and-refused in every world
# (`engine/season/tests/test_in61_succession.py`).
# v12 B25.19 (A-28): the row was split -- `tie` is built (`_eff_tie`, resolvable) and `knot` stays declined, so `("tie / knot",)` -> `("knot",)`; re-recorded.
DECLINED = ("knot",)


def _view(w, pid):
    return View(pid, [], w.fixtures.get("view_k"))


def _sees(w, pid, whom):
    """The sighting WITNESS deposits where two stand together, planted. `give` fans its `to` over the persons `Fixtures telling_hearers` names, which since v14 B49.04 is
    `seen_since_move` (`person_q.present_persons`: a firsthand `seen` claim since his newest movement), no longer every person he knows."""
    see(w, pid, whom, when=1)


def _formed(w, pid, verb, referents, fx=None):
    q = Question("q:u7own", "need", tuple(referents))
    return [c for c in opening_set(w.persons[pid], _view(w, pid), q, fx or w.fixtures) if c.verb == verb]


# ======================================================================================
# 1 -- THE FOLD'S COUNTERPARTY CLAUSE, OVER EVERY ROW THAT NAMES ONE
# ======================================================================================

def test_14_every_counterparty_row_is_refused_at_the_fold_when_the_act_names_no_second_party():
    w = P.tiny_world()
    d = SeasonDriver(w)
    rows = [r for r in VERB_TABLE.values() if r.counterparty]
    assert rows, "no row names a counterparty -- the clause below would be checked against nothing"
    checked = 0
    for row in rows:
        # the clause ALONE: eligibility `own` and no precondition, so nothing earlier can refuse
        open_row = dataclasses.replace(row, eligibility=("own",), requires="—", requires_typed=None)
        want = tuple(k for k in row.refusal_for(COUNTERPARTY_CLAUSE) if k != "person.demanded")      # earned only (SE-01): a refusal of oneself demands nobody
        assert want, f"{row.verb!r} names a counterparty and declares no refusal for it"
        other = {"subject": "Hh"} if row.counterparty != "subject" else {}
        for key, named in (("self", "p_low"), ("none", None)):
            if key == "none" and row.counterparty_optional:      # v19: an act of an optional row that names nobody asks nobody (`commit` to a cause)
                continue
            payload = {**other, **({row.counterparty: named} if named is not None else {})}
            ok, kinds, _ = d._admits(w, Act(id=f"cp_{key}", actor="p_low", verb=row.verb,
                                             payload=payload), open_row)
            if key == "self" and row.counterparty_may_be_self:
                # IN-53 D2: a row declaring `counterparty_may_be_self` (`confer`) admits the actor
                # on its counterparty -- and ONLY such a row (the loop's other rows refuse it).
                assert ok is True and not kinds, (row.verb, key, ok, kinds)
                continue
            assert ok is False and tuple(kinds) == tuple(want), (row.verb, key, ok, kinds)
        # CONTROL: a second party who is somebody else is admitted by the same clause
        ok, kinds, _ = d._admits(w, Act(id="cp_other", actor="p_low", verb=row.verb,
                                         payload={**other, row.counterparty: "p_mid"}), open_row)
        assert ok is True and not kinds, (row.verb, kinds)
        checked += 1
    assert checked == len(rows) >= 1
    # IN-53 D2 (and v12 B26.09's `forge`: the forger may be whom the false paper names): exactly these rows waive the self half, so every other row above was refused on it
    assert [r.verb for r in rows if r.counterparty_may_be_self] == ["confer", "forge"]


# ======================================================================================
# 2 -- THE SELF-LOOP, END TO END
# ======================================================================================

def _petition_held_by(w, pid):
    """`pid` files a petition through the real fold and holds it. Returns its id."""
    P._run_d(w, lambda p, v, s, b: ([P.Act_(w, p, "petition", payload={
        "subject": "p_mid", "to": "p_mid", "from": "Hh"})] if p.id == pid else []))
    (rid,) = [r for r, rec in w.records.items() if rec.kind == "petition"]
    assert hold_force(w, rid).subject == pid, "fixture: the petitioner does not hold his petition"
    return rid


def test_14_a_give_to_oneself_opens_nothing_and_a_give_to_another_moves_the_hold():
    w = P.tiny_world()
    rid = _petition_held_by(w, "p_low")
    before = [(t.id, t.subject, t.until) for t in w.tenures if t.object == rid]
    d = P._run_d(w, lambda p, v, s, b: ([P.Act_(w, p, "give", payload={"subject": rid, "to": "p_low"})]
                                        if p.id == "p_low" else []))
    # B28.02: `give` is contested, and a contested act refused at admission never reaches the fold's `d.resolved`; the act store holds it.
    kinds = [e.kind for e in w.log if (e.causes or [None])[0] in {a.id for a in w.acts if a.verb == "give"}]
    assert "give.refused" in kinds and "record.given" not in kinds, kinds
    assert [(t.id, t.subject, t.until) for t in w.tenures if t.object == rid] == before, (
        "a give to oneself touched the custody it should have refused")
    # CONTROL: the same Record to a person standing in the giver's hearth is given
    P._run_d(w, lambda p, v, s, b: ([P.Act_(w, p, "give", key="2",
                                            payload={"subject": rid, "to": "p_mid"})]
                                    if p.id == "p_low" else []))
    assert hold_force(w, rid).subject == "p_mid", "the control give did not move the hold"


# ======================================================================================
# 3 -- THE BARE-STRING OBLIGE
# ======================================================================================

def test_14_an_oblige_to_a_bare_string_opens_no_edge_and_one_to_a_seat_does():
    cases = [("einhir_texts", False), ("off_duke", True)]

    def check(seat, ok):
        w = P.tiny_world()
        if ok:          # swearing to a seat is a draw (B25.04): the control plants a Success band, so it observes the edge and not the dice
            d = SeasonDriver(w)
            w.step, w.frozen = Step.RESOLVE, False
            w.log.extend(d._fold(w, mint_token(w, WriteClass.ACTS), P.Act_(w, w.persons["p_low"], "oblige", payload={"subject": seat}), Resolution("Success", {})))
        else:           # the refusal precedes the draw, but the contested fold still needs its depth
            P._run_d(w, lambda p, v, s, b: ([P.Act_(w, p, "oblige", payload={"subject": seat})]
                                            if p.id == "p_low" else []), contest_max_depth=w.fixtures.get("contest_max_depth"))
        edges = [t for t in w.tenures if t.kind == "oblige" and t.subject == "p_low" and t.live]
        kinds = {e.kind for e in w.log}
        if ok:          # CONTROL: a real seat the actor does not hold
            assert [t.object for t in edges] == [seat] and "duty.taken" in kinds, (edges, kinds)
        else:
            assert not edges and "duty.no_seat" in kinds and "duty.taken" not in kinds, (edges, kinds)      # B21.83: the `seat` clause's kind

    failures = []
    for case in cases:
        try:
            check(*case)
        except (AssertionError, pytest.fail.Exception) as exc:
            failures.append(f"{case!r}: {exc}")
    assert not failures, failures


# ======================================================================================
# 4 -- THE ALWAYS-REFUSED SET DOES NOT GROW BY THIS POSITION
# ======================================================================================

def test_14_no_declined_row_is_resolvable_and_no_unbindable_counterparty_row_forms():
    rv = resolvable_verbs()
    leaked = sorted(v for v in DECLINED if v in rv)
    assert not leaked, (f"{leaked} became resolvable, so it can be formed, attempted and refused in "
                        "every world -- the always-refused set grows by a row this position declined")
    assert len(DECLINED) >= 1 and all(v in VERB_TABLE for v in DECLINED), DECLINED
    # the untyped rows naming a second party their cell cannot carry: formed by nobody. IN-53:
    # `confer`'s `to` is filled by a known person (`VerbRow.known_person_operands`), so it is
    # carriable and leaves this set; `oblige`'s `subject` is not.
    unbindable = sorted(v for v, r in VERB_TABLE.items()
                        if r.counterparty and r.requires_typed is None
                        and not r.known_person_operands())
    # RE-RECORDED AT v10 IN-12 step 5: `interrogate` joins (`["oblige"]` -> `["interrogate", "oblige"]`) --
    # untyped, `counterparty: subject`, no known-person fan; like `oblige` since IN-10 (a) its second party
    # is the CLASSED referent carried on `subject` (`Detainee`, `world_q.detainees_held`), so it forms only
    # for a custodian, never on these plain referents (the loop below).
    # v17 NOTICE/1: `dispatch` joins (`counterparty: subject`, the man ordered is its second party, carried on `subject` by the classed `Person` referent).
    assert unbindable == ["dispatch", "interrogate", "oblige"], unbindable
    w = P.tiny_world()
    referents = ("off_duke", "off_dicastery", "p_mid", "Hh")
    for v in unbindable:
        assert not _formed(w, "p_low", v, referents), f"{v!r} formed with no carriable second party"


# ======================================================================================
# 5 -- `destroy_record`'s HOLD IS AN ARM (A-13 LANDED AT v9 IN-26; RE-RECORDED AS IT FLIPPED)
# ======================================================================================

def test_14_destroy_record_is_formed_by_nobody_while_a_13_is_held():
    """RE-RECORDED at v12 B26.10 (H-156 option (b) shipped): the name is kept (the plan cites it). The verb is not withheld, and a holder
    forms it on no paper that does not name him: his own petition, naming another, is stamped no `Damning`, and no question of his forms it."""
    from engine.season.queries.world_q import questions_for
    w = P.tiny_world()
    rid = _petition_held_by(w, "p_low")
    give_a_use(w, "p_low", "p_mid", "p_high")               # FORGERY: the control's `forge` needs a use
    assert hold_force(w, rid).subject == "p_low", "fixture: the holder must exist for this to mean anything"
    assert "destroy_record" not in w.fixtures.get("withheld_verbs"), "B26.10: the sink arm is shipped"
    qs = questions_for(w, w.persons["p_low"])
    assert not any(cls == "Damning" for q in qs for _r, cls in q.classes), [q.classes for q in qs]
    formed = [c for q in qs for c in opening_set(w.persons["p_low"], _view(w, "p_low"), q, w.fixtures)]
    assert not any(c.verb == "destroy_record" for c in formed)
    assert not _formed(w, "p_low", "destroy_record", (rid, "Hh", "p_mid"))
    # CONTROL: the same questions form another verb on the same held paper (`forge`, on the `Paper` stamp), so the empty set above is the
    # class and not an empty opening set
    assert any(c.verb == "forge" and c.operands.get("subject") == rid for c in formed), (
        "the holder forms nothing at all on his own document -- the assertion above is vacuous")


# ======================================================================================
# 6 -- `give` IS FORMABLE IN COMPUTED PLAY
# ======================================================================================

def test_14_give_forms_once_per_known_receiver_and_never_to_the_giver():
    w = P.tiny_world()
    rid = _petition_held_by(w, "p_low")
    w.persons["p_low"].ledger.append(
        Claim("c_u7_k", "p_low", "p_other", "exists:Person", 1, 0, "firsthand", 100, "own"))
    _sees(w, "p_low", "p_other")
    got = _formed(w, "p_low", "give", (rid,))
    tos = sorted(c.operands.get("to") for c in got)
    assert tos and "p_low" not in tos and "p_other" in tos, tos


# ======================================================================================
# 7 -- CANDIDATE-WHY
# ======================================================================================

"""v9 IN-12 `give` + Rung (#453 §9.6) -- a CESSION: a rung `hold` changes hands by `give`.

The entry's falsifier, verbatim: *"a rung `hold` changes hands by `give`"*. Every test drives the act
through the REAL fold (`SeasonDriver._fold`, the gate, the Event log) on a HAND-BUILT world
(`probes.tiny_world`, a settlement `S` the giver is made the holder of). Each claim has a control one
change away, so the cause is the widened object and nothing else:

  * the cession executes: the donor's `hold` on the rung closes, the receiver's opens, in ONE write, and
    the Event is `rung.ceded` (never `record.given`, which a handed Record still earns);
  * what is NOT the actor's to cede is refused (`give.refused`, nothing moves): a rung somebody else
    holds, a rung nobody holds, a seat (the gate's `handover` is for non-seat holds), a receiver who is
    not present;
  * the loosened cell still forms only on what a person holds (`OwnStateReader`'s `held_by`), observed through
    the real `opening_set` on a held and an unheld rung.
"""

import pytest

from engine.season.data.matrix import Step, WriteClass
from engine.season.data.verbs import VERB_TABLE
from engine.season.harness import probes as P
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.queries.world_q import hold_force
from engine.season.state.carriers import Act, Question, Tenure
from engine.season.tests._gov_fixtures import consent_waived, see  # noqa: F401  (the fixture; its reason is in its module)
from engine.season.tests.test_in10_record_operands import _formed, _knows
from ._seat_at_success import give_at_success  # noqa: F401  (the fixture; its reason is in its module)

pytestmark = pytest.mark.usefixtures("give_at_success")   # B28.02: the hand-over's fold is the question here, not its draw (`_seat_at_success.py`)

GIVER, RECEIVER, FAR, OTHER, DUKE = "p_low", "p_mid", "p_king", "p_other", "p_high"
RUNG = "S"                       # `tiny_world`'s settlement; p_low and p_mid live in `Hh`, a hearth of it, and p_king in no town (FIELDWORK: whoever is in one's own town is found there)


def _world(holder=GIVER):
    """`tiny_world` at a RESOLVE barrier, `holder` the live holder of the settlement `S` (a seeded
    `hold` on a rung, as the realm's territories are held)."""
    w = P.tiny_world()
    d = SeasonDriver(w)
    d.matter(mint_token(w, WriteClass.MATTER), [])
    w.step = Step.RESOLVE
    if holder is not None:
        w.add_tenure(Tenure("hold_S", holder, RUNG, "hold", since=0))
    return w, d


def _give(w, d, obj, to, actor=GIVER, key="g"):
    return d._fold(w, mint_token(w, WriteClass.ACTS),
                   Act(id=f"give_{key}", actor=actor, verb="give", payload={"subject": obj, "to": to}))


@pytest.mark.usefixtures("consent_waived")
def test_a_rung_hold_changes_hands_by_give_and_the_event_is_named():
    """THE ENTRY'S FALSIFIER: the receiver holds the rung, the donor's edge is closed AT the cession, and
    the diff is exactly those two edges."""
    w, d = _world()
    assert hold_force(w, RUNG).subject == GIVER, "fixture: the giver does not hold the rung"
    snap = w._tenure_snapshot()
    out = _give(w, d, RUNG, RECEIVER)
    assert [e.kind for e in out] == ["rung.ceded"], [e.kind for e in out]
    assert hold_force(w, RUNG).subject == RECEIVER, "the rung `hold` did not change hands"
    donor = next(t for t in w.tenures if t.id == "hold_S")
    assert donor.until == w.tick and not donor.live, "the donor's hold was not closed at the cession"
    diff = w._tenure_changes(snap)
    closed = [(t.subject, t.object) for t, was in diff if was is not None]
    opened = [(t.subject, t.object) for t, was in diff if was is None]
    assert closed == [(GIVER, RUNG)] and opened == [(RECEIVER, RUNG)], diff
    assert sum(1 for t in w.tenures if t.kind == "hold" and t.object == RUNG and t.live) == 1, (
        "two live holders: the cession was not one write")


def test_control_a_rung_give_without_hold_or_presence_is_refused():
    """A cession by a non-holder, of an unheld rung, or to an absent receiver is `give.refused` and moves nothing."""
    def control_the_giver_who_does_not_hold_the_rung_cedes_nothing():
        """One change from the cession: somebody else holds the rung. Refused, nothing moves."""
        w, d = _world(holder=OTHER)
        snap = w._tenure_snapshot()
        assert [e.kind for e in _give(w, d, RUNG, RECEIVER)] == ["give.refused"]
        assert hold_force(w, RUNG).subject == OTHER and not w._tenure_changes(snap)

    def control_a_rung_nobody_holds_is_not_ceded():
        w, d = _world(holder=None)
        assert hold_force(w, RUNG) is None, "fixture: the rung is held"
        assert [e.kind for e in _give(w, d, RUNG, RECEIVER)] == ["give.refused"]
        assert hold_force(w, RUNG) is None

    def control_a_receiver_who_is_not_present_is_refused():
        """The row's `with` conjunct is unchanged by the widening: `p_king` stands in the realm, in no town of the giver's."""
        w, d = _world()
        assert [e.kind for e in _give(w, d, RUNG, FAR)] == ["give.refused"]
        assert hold_force(w, RUNG).subject == GIVER

    failures = []
    cases = (control_the_giver_who_does_not_hold_the_rung_cedes_nothing, control_a_rung_nobody_holds_is_not_ceded, control_a_receiver_who_is_not_present_is_refused,)
    for case in cases:
        try:
            case()
        except (AssertionError, pytest.fail.Exception) as exc:
            failures.append(f"{case.__name__}: {exc}")
    assert not failures, failures


def test_a_seat_is_still_not_ceded_by_give():
    """The object's kind is the effect's now: a seat is neither a Record nor a Rung. `p_high` holds
    `off_duke`; a `give` of it to a person standing with him is refused and the seat does not move."""
    w, d = _world()
    for t in w.tenures:                                                     # OTHER moves to stand with p_high
        if t.kind == "contain" and t.subject == OTHER and t.live:
            t.until = w.tick
    w.add_tenure(Tenure("t_close", OTHER, "S", "contain", since=0))
    holder = hold_force(w, "off_duke").subject
    assert holder == DUKE
    out = _give(w, d, "off_duke", OTHER, actor=DUKE, key="seat")
    assert [e.kind for e in out] == ["give.refused"], [e.kind for e in out]
    assert hold_force(w, "off_duke").subject == DUKE


def test_a_handed_record_still_earns_record_given_not_rung_ceded():
    """The widening does not move the Record half: the same verb on a Record is `record.given`."""
    from engine.season.tests.test_give import RECEIVER as R0, _at_resolve, _give as _g
    w, d, rid = _at_resolve()
    assert [e.kind for e in _g(w, d, rid, R0)] == ["record.given"]
    assert hold_force(w, rid).subject == R0


def _gives(w, pid, referent):
    """The `give` Candidates `pid` FORMS on a question carrying `referent` -- the real `opening_set`."""
    _knows(w.persons[pid], RECEIVER)
    see(w, pid, RECEIVER)   # `telling_hearers` is `seen_since_move` (B49.04): he addresses only a man he has seen
    q = Question(f"q:give:{referent}", "claim_landed", (referent,), None)
    return [c for c in _formed(w, pid, q) if c.verb == "give"]


def test_the_loosened_cell_forms_only_on_what_a_person_holds():
    """The cell no longer asks the object's kind, so the person-side `held_by` reading
    (`OwnStateReader`'s `held_by`, asked of the cell in `decision/options.py::opening_set`) is what keeps a gift of an
    unheld referent from forming. OBSERVED THROUGH FORMATION, one change apart: the same question about
    the settlement `S` forms a `give` on it for the man who holds it, and none for the same man once
    another holds it. MUTATION, run at B10.61: `OwnStateReader`'s `held_by` answered UNKNOWN
    -> RED (the unheld arm forms a `give` on `S`), restored -> GREEN."""
    row = VERB_TABLE["give"]
    assert row.emits_at("Success") == ("record.given", "rung.ceded"), row.emits     # B28.02: band-keyed; the taking bands carry the pair
    assert row.requires_typed.known_person_operands() == ("to",)
    w, _ = _world(holder=GIVER)
    held = _gives(w, GIVER, RUNG)
    assert held and {c.subject for c in held} == {RUNG}, "CONTROL: no `give` forms on a held rung"
    w, _ = _world(holder=OTHER)
    assert _gives(w, GIVER, RUNG) == [], "a `give` formed on a rung the would-be giver does not hold"

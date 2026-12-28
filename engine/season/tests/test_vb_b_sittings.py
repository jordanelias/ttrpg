"""B32.22 to B32.26 (BIND_B, VB-B): the sittings' verbs. One function per gate.

  B1  `convene`'s Date id is salted by the seat (`Act.via`): one person convening one venue through two seats makes two sittings.
  B2  `determine` forms only on a `Party`: a person on the docket of a fired sitting before the asker's bench (`world_q.parties_before`).
  B3  `pardon` forms only on a `Restrained` person: a live restraint on a seat the asker holds granting `determine` (`world_q.restrained_on_seats`),
      and is refused through a seat that is not the restraint's object.
  B4  `pardon` is the seat's own decision, never drawn: custody and a ban both end (v17 L6 (ED-FA-0080)).
All hand-built worlds (`test_u7_remit`'s `tiny_world` Duke, `test_in12_arrest`'s watch seat).
"""

from __future__ import annotations

import copy
import dataclasses

from ..data.rosters import CONTEST_OWED
from ..data.verbs import PARTY_CLASS, RESTRAINED_CLASS, VERB_TABLE
from ..queries import world_q
from ..state.carriers import Office, Question, Record, Rung, Tenure
from . import test_in12_arrest as ARREST
from . import test_sc01_fired_slot as FIRED
from .test_in10_record_operands import _formed
from .test_u7_remit import DUKE, JUDGE, PARTY, SEAT, _act, _fold, _kinds, _open, _waits

SECOND = "off_duke_second"


def _two_seats(w):
    """The Duke holds a second seat of the same scope granting `convene`."""
    w.offices[SECOND] = Office(SECOND, "Second Duke", "D", ["convene", "determine"], faction="Valorsmark")
    w.add_tenure(Tenure("t_second", DUKE, SECOND, "hold", since=0))


def test_b1_two_seats_two_sittings():
    """One person convening one venue through two seats in one tick makes two Dates; one convening through one seat is as it was."""
    w, d = FIRED._world()
    _two_seats(w)
    for key, seat in (("cv1", SEAT), ("cv2", SECOND)):
        _waits(w)          # v19 COURT: each court is called for something that waits
        assert _kinds(_fold(w, d, _act(key, "convene", via=seat, subject=FIRED.VENUE))) == ["date.scheduled"], key
    assert sorted(v["holder"] for v in w.dates.values()) == sorted((SEAT, SECOND)), w.dates
    w, d = FIRED._world()      # control: one seat, convening twice in the tick is the one Date and a refusal
    _two_seats(w)
    _waits(w)
    assert _kinds(_fold(w, d, _act("cv1", "convene", via=SEAT, subject=FIRED.VENUE))) == ["date.scheduled"]
    _waits(w)          # something does wait: the refusal is the second calling of one seat's court
    assert _kinds(_fold(w, d, _act("cv2", "convene", via=SEAT, subject=FIRED.VENUE))) == ["convene.refused"]
    assert len(w.dates) == 1


def test_b1_a_sitting_is_called_on_the_seats_ground_and_for_no_past_date():
    """COURTS/1 (a): the Duke (scope `D`) calls no sitting in another duchy, and none for a date behind the tick. CONTROLS, one change each: the same seat convenes on its own ground, for this tick and for a later one."""
    w, d = FIRED._world()
    w.rungs["D2"] = Rung("D2", "duchy")
    w.add_tenure(Tenure("t_d2", "D2", "R", "contain", since=0))
    assert _kinds(_fold(w, d, _act("cv_far", "convene", via=SEAT, subject="D2"))) == ["convene.refused"]
    w.tick = 3
    assert _kinds(_fold(w, d, _act("cv_past", "convene", via=SEAT, subject=FIRED.VENUE, when=2))) == ["convene.refused"]
    assert not w.dates, w.dates
    for key, when in (("cv_now", 3), ("cv_next", 4)):
        _waits(w)
        assert _kinds(_fold(w, d, _act(key, "convene", via=SEAT, subject=FIRED.VENUE, when=when))) == ["date.scheduled"], when


def _determinations(w, who, q):
    return [c for c in _formed(w, who, q) if c.verb == "determine"]


def test_b2_determine_forms_only_on_a_party():
    """`determine` forms on the person docketed at a fired sitting before the Duke's bench, and on no other person a question names."""
    w, d = FIRED._world(**JUDGE)
    duke = w.persons[DUKE]
    assert world_q.parties_before(w, duke) == ()
    plain = Question("q:plain", "need", (PARTY, "p_king", "p_other"), None)
    assert _determinations(w, DUKE, plain) == [], "CONTROL: no sitting, so no party"
    FIRED._sitting(w, d)
    assert _kinds(_fold(w, d, _open("oc"))) == ["case.opened"]
    assert world_q.parties_before(w, duke) == (PARTY,)
    q, = [q for q in world_q.questions_for(w, duke) if q.id.startswith("q:sitting:")]
    assert (PARTY, PARTY_CLASS) in q.classes, q.classes
    assert [c.subject for c in _determinations(w, DUKE, q)] == [PARTY]
    both = dataclasses.replace(q, referents=("p_king", "p_other"))      # plain referents beside the Party: none forms
    assert [c.subject for c in _determinations(w, DUKE, both)] == [PARTY]
    assert world_q.parties_before(w, w.persons["p_king"]) == (), "off the bench"


def _restrain(w, subject, kind, seat):
    w.add_tenure(Tenure(f"t_{kind}_{subject}_{seat}", subject, seat, kind, since=0))


def _pardons(w, who, q):
    return [c for c in _formed(w, who, q) if c.verb == "pardon"]


def test_b3_pardon_forms_only_on_the_restrained():
    """`pardon` forms on a person under a live restraint on a seat the Duke holds, a ban as a custody; not on a free man, nor on one restrained on another bench's seat."""
    w, d = ARREST._world()
    duke = w.persons[DUKE]
    plain = Question("q:plain", "need", (ARREST.PRISONER, ARREST.FAR, "p_low"), None)
    assert world_q.restrained_on_seats(w, duke) == () and _pardons(w, DUKE, plain) == [], "CONTROL: nobody restrained"
    _restrain(w, ARREST.PRISONER, "detain", SEAT)
    _restrain(w, ARREST.FAR, "ban", SEAT)
    _restrain(w, "p_low", "detain", ARREST.WATCH)                 # the watch seat is another's, and grants no `determine`
    assert world_q.restrained_on_seats(w, duke) == tuple(sorted((ARREST.PRISONER, ARREST.FAR)))
    q = next(q for q in world_q.questions_for(w, duke) if (ARREST.PRISONER, RESTRAINED_CLASS) in q.classes)
    assert {c.subject for c in _pardons(w, DUKE, q)} == {ARREST.PRISONER, ARREST.FAR}
    assert {c.subject for c in _pardons(w, DUKE, dataclasses.replace(q, referents=("p_low",)))} == {ARREST.PRISONER, ARREST.FAR}
    assert world_q.detainees_held(w, duke) == (ARREST.PRISONER,), "`Detainee` stays `detain`-only, for `interrogate`"


def test_b3_pardon_through_a_seat_not_the_edge_object_refused():
    """A `pardon` through a seat that is not the restraint's object is refused; a new holder of the object's seat may pardon."""
    w, d = ARREST._world()
    _two_seats(w)
    _restrain(w, ARREST.PRISONER, "detain", SEAT)
    assert _kinds(ARREST._fold_at(w, d, "Success", _act("p0", "pardon", via=SECOND, subject=ARREST.PRISONER))) == ["pardon.refused"]
    for t in w.tenures:                                           # the seat passes to the stranger
        if t.kind == "hold" and t.object == SEAT and t.live:
            t.until = w.tick
    w.add_tenure(Tenure("t_new", ARREST.WATCHMAN, SEAT, "hold", since=0))
    assert _kinds(ARREST._fold_at(w, d, "Success", _act("p1", "pardon", via=SEAT, actor=ARREST.WATCHMAN, subject=ARREST.PRISONER))) == ["detention.ended"]


def test_a_pardon_is_the_seats_own_decision_and_is_never_denied_by_the_prisoner():
    """v17 L6 (ED-FA-0080) (verb design, "pardon"): the row is `brute: seat`, so nothing is drawn and the man pardoned has no say. Forty
    seeds, the ablest Will the scale holds: every pardon ends the custody AND the ban and emits no denial. Service is not lifted
    (an `oblige` on the seat stays), and the record of the verdict is left as it was."""
    checked = 0
    for seed in range(40):
        w, d = ARREST._world()
        w.world_seed = seed
        him = w.persons[ARREST.PRISONER]
        him.attributes = {**(him.attributes or {}), "attr.spirit.will": 7}
        for kind in ("detain", "ban", "oblige"):
            _restrain(w, ARREST.PRISONER, kind, SEAT)
        w.records["rec:verdict"] = Record("rec:verdict", "S", "case", subject_matter={"terms": "guilty", "charge": "theft", "arrangement": None, "accuser": ARREST.PRISONER})
        records = copy.deepcopy(w.records)
        out = ARREST._fold(w, d, _act("p0", "pardon", via=SEAT, subject=ARREST.PRISONER))
        live = sorted(t.kind for t in w.tenures if t.subject == ARREST.PRISONER and t.kind in ("detain", "ban", "oblige") and t.live)
        assert (_kinds(out), live) == (["detention.ended", "ban.ended"], ["oblige"]), (seed, _kinds(out), live)
        assert out[0].degree is None and w.records == records, seed
        checked += 1
    assert checked == 40 and VERB_TABLE["pardon"].brute == "seat" and not VERB_TABLE["pardon"].contests

"""B23.17 (H-229 limit 1) -- a holder forms `give` of a place he holds, and a cession passes no seat.

`give` is UNCLASSED (it forms on a Record through its question's plain referents), so the rungs a man holds reach it as a
class no row declares, `Held`, stamped by `queries/world_q.py::questions_for` off `state/gate.py::holdings_of` and offered to
`give` beside its plain referents in `decision/options.py::opening_set`. Observed through the REAL producer and the REAL
`opening_set` on `probes.tiny_world`, the giver made the holder of the settlement `S`; the cession is folded through the real
`SeasonDriver._fold`. Controls one change away: the same man once another holds `S` (no stamp, no gift), and a Record gift on
the same row (unchanged by the widening).
"""

from dataclasses import replace

import pytest

from engine.season.data.verbs import HELD_CLASS
from engine.season.decision.options import opening_set
from engine.season.queries.world_q import hold_force, questions_for
from engine.season.state.carriers import Tenure
from engine.season.tests.test_give import GIVER as G0, RECEIVER as R0, _at_resolve, _give as _g, _give_candidates
from engine.season.tests.test_in10_record_operands import _knows
from engine.season.tests.test_in12_give_rung import GIVER, OTHER, RECEIVER, RUNG, _give, _world
from engine.season.decision import assemble
from ._seat_at_success import give_at_success  # noqa: F401  (the fixture; its reason is in its module)
from ._gov_fixtures import consent_waived  # noqa: F401  (the fixture; its reason is in its module)

SEAT = "off_warden_S"            # a seat anchored on `S` whose holder-of-rung basis a cession could be read as passing


def _fx(w):
    """`test_give.py`'s arm: the fan reads every person the giver knows (B49.04 flipped the shipped arm to who he has seen since he moved)."""
    return w.fixtures.sweep("telling_hearers", "known")


def _formed_on(w, pid, q):
    p = w.persons[pid]
    return opening_set(p, assemble(p, q, 12), q, _fx(w))


def _head(w, pid):
    """The question `pid` answers -- `questions_for`'s head -- after he has come to know the receiver."""
    p = w.persons[pid]
    _knows(p, RECEIVER)
    qs = questions_for(w, p)
    assert qs, f"fixture: {pid} answers no question"
    return qs[0]


def _head_gives(w, pid):
    """The `give` Candidates `pid` forms on the question he answers, through the real `opening_set`."""
    q = _head(w, pid)
    return q, [c for c in _formed_on(w, pid, q) if c.verb == "give"]


def test_a_holder_forms_give_of_a_rung_he_holds():
    """THE ITEM'S FALSIFIER (`give` with a Rung still formed 0): the holder's head question carries `S` as `Held` -- not as a plain
    referent, so the stamp is the route -- and `give` forms on it, to the person he knows. Control, one change: another holds `S`;
    the stamp and the gift are both gone."""
    w, _ = _world(holder=GIVER)
    q, gives = _head_gives(w, GIVER)
    assert (RUNG, HELD_CLASS) in q.classes and RUNG not in q.referents, (q.referents, q.classes)
    assert {(c.subject, c.operands.get("to")) for c in gives if c.subject == RUNG} == {(RUNG, RECEIVER)}, gives
    w, _ = _world(holder=OTHER)
    q, gives = _head_gives(w, GIVER)
    assert (RUNG, HELD_CLASS) not in q.classes and not [c for c in gives if c.subject == RUNG], (q.classes, gives)


def test_held_is_read_by_give_alone():
    """The class is no `Rung`: no other verb forms on `S` off the stamp. The same head question with the `Held` pair struck forms
    every verb but `give` on `S` exactly as it does with it, and `give` on `S` only with it."""
    w, _ = _world(holder=GIVER)
    q = _head(w, GIVER)
    bare = replace(q, classes=tuple(pc for pc in q.classes if pc[1] != HELD_CLASS))
    on, off = _formed_on(w, GIVER, q), _formed_on(w, GIVER, bare)
    others = lambda cs: sorted(((c.verb, sorted(c.operands.items())) for c in cs if c.subject == RUNG and c.verb != "give"), key=repr)
    assert others(on) == others(off)
    gift = lambda cs: [c for c in cs if c.verb == "give" and c.subject == RUNG]
    assert gift(on) and not gift(off), (gift(on), gift(off))


@pytest.mark.usefixtures("consent_waived", "give_at_success")
def test_give_of_a_rung_passes_no_anchored_seat():
    """U5d-LAND's cession case: the computed gift moves the rung's `hold` and nothing else. A seat anchored on `S` under
    `holder_of_rung`, held by the giver, keeps its holder; the tenure diff is exactly the two `hold` edges on `S`. Seats pass
    by the receiver's own later act (`revoke` on the `holder_of_rung` basis), never by the gift."""
    w, d = _world(holder=GIVER)
    w.offices[SEAT] = replace(w.offices["off_duke"], id=SEAT, post="Warden", rung=RUNG, scope_rung=RUNG, remit_acts=[], revocation="holder_of_rung")
    w.add_tenure(Tenure("hold_warden", GIVER, SEAT, "hold", since=0))
    _q, gives = _head_gives(w, GIVER)
    cand = next(c for c in gives if c.subject == RUNG)
    snap = w._tenure_snapshot()
    out = _give(w, d, cand.subject, cand.operands["to"])
    assert [e.kind for e in out] == ["rung.ceded"], [e.kind for e in out]
    assert hold_force(w, RUNG).subject == RECEIVER
    assert hold_force(w, SEAT).subject == GIVER, "a seat changed hands by a `give`"
    moved = sorted((t.subject, t.object, was is None) for t, was in w._tenure_changes(snap))
    assert moved == sorted([(GIVER, RUNG, False), (RECEIVER, RUNG, True)]), moved


@pytest.mark.usefixtures("give_at_success")
def test_control_give_of_a_record_unchanged():
    """CONTROL: the Record half of the same unclassed row -- a held Record its question names still forms and still earns
    `record.given`; a man who holds no rung carries no `Held` pair."""
    w, d, rid = _at_resolve()
    p = w.persons[G0]
    assert not [pc for q in questions_for(w, p) for pc in q.classes if pc[1] == HELD_CLASS]
    _knows(p, R0)
    assert {(c.subject, c.operands.get("to")) for c in _give_candidates(w, G0, (rid,))} == {(rid, R0)}, "the Record gift no longer forms"
    assert [e.kind for e in _g(w, d, rid, R0)] == ["record.given"]
    assert hold_force(w, rid).subject == R0

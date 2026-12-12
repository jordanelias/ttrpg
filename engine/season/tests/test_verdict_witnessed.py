"""B27.03 -- A SENTENCE IS WITNESSED AS DONE TO SOMEONE: A RESTRAINT OR AN IMPOSED EDGE IS READ AS ITS TWO ENDS (SC_C edits 1-2).

Each test is asked of the HAND-BUILT `probes.tiny_world` (`test_u7_remit.py`'s fixture: the Duke `p_high` sits on `off_duke` and judges; `p_mid` is the party), through the real fold, the real WITNESS barrier
and the real readers (`claim_subjects`, `seen_subject`, `person_q.regard_parts`). Witnesses are PLANTED where a test needs a hearer who SAW the act (a `contain` edge moved to the Duke's
settlement, a pursuit and a stance row); everyone else in the world is reached by the chronicle, as the realm reaches them.

The numbers are the shipped ones, read off the tables (`LEAN`: the pursuit `virtue` dotted with the alignment of `matter.determined`); nothing here asserts a figure the code does not state.
"""

from __future__ import annotations

import pytest

from ..data import verbs as V
from ..data.fixtures import DEFAULT_FIXTURES
from ..data.matrix import WriteClass
from ..data.pursuits import to_axes
from ..data.rosters import PURSUIT_AXES
from ..loop.driver import mint_token
from ..queries import person_q
from .test_u7_remit import DUKE, JUDGE, PARTY, SEAT, _determine, _fold, _kinds, _open, _petition, _ready, _row_disposing, _world

pytestmark = pytest.mark.flat_fold

DISPOSALS = ("oblige", "ban", "detain")        # the three kinds a determination may open (`state/gate.py::DISPOSABLE_KINDS`)
SIGHTED = ("p_low", "p_other", "p_king")       # the witnesses a test plants into the Duke's settlement, where they SEE the act
SETTLEMENT = "S"
PURSUIT = "virtue"                             # one the shipped alignment of `matter.determined` leans POSITIVE on (asserted below)
LEAN = sum(to_axes({PURSUIT: 1.0})[ax] * V.align_kind("matter.determined", ax) for ax in PURSUIT_AXES)


def _witnessed(w, d, out):
    d.witness(mint_token(w, WriteClass.INTERIOR), out)


def _sentence(kind, **fx):
    """A world where the party is docketed under the row disposing `kind` and determined by a strong judge; the determination's Events are returned UNWITNESSED, with the world and the driver."""
    w, d = _world(**{**JUDGE, **fx})
    assert _kinds(_fold(w, d, _open("oc", arrangement=_row_disposing(kind), petition=_petition(w)))) == ["case.opened"]
    return w, d


def _seat_in(w, who, rung=SETTLEMENT):
    """Move `who`'s `contain` edge to `rung`, so he stands where the Duke does and SEES the act."""
    for t in w.tenures:
        if t.kind == "contain" and t.subject == who:
            t.object = rung
    w.discard_caches()


def _claims_naming(w, who, subject, predicate):
    return [c for c in w.persons[who].ledger if c.subject == subject and c.predicate == predicate]


def test_every_witness_holds_a_claim_naming_the_convicted():
    """All three disposal kinds: after a determination every person WITNESS reaches holds a `matter.determined` claim whose subject is the convicted party (and the seat he is bound to), where the claim named
    the sentence's own opaque edge id before. CONTROL: a world where the case is opened and never determined deposits no `matter.determined` claim at all, in any ledger."""
    checked = 0
    for kind in DISPOSALS:
        w, d = _sentence(kind)
        out = _fold(w, d, _determine("dt"))
        assert _kinds(out) == ["matter.determined"] and out[0].degree in ("Overwhelming", "Success"), (kind, out)
        edge, = [t for t in w.tenures if t.kind == kind and t.subject == PARTY and t.live and t.object == SEAT]
        _witnessed(w, d, out)
        for pid in w.persons:
            held = {c.subject for c in w.persons[pid].ledger if c.predicate == "matter.determined"}
            assert PARTY in held and SEAT in held, (kind, pid, sorted(held))
            assert edge.id not in held, (kind, pid)          # the edge's own id is what a witness could not act on
            checked += 1
    assert checked == len(DISPOSALS) * len(_world()[0].persons)
    w, d = _world(**JUDGE)                                   # the control: the matter is opened and never determined
    opened = _fold(w, d, _open("oc", arrangement=_row_disposing("oblige"), petition=_petition(w)))
    assert _kinds(opened) == ["case.opened"]
    _witnessed(w, d, opened)
    assert not [c for p in w.persons.values() for c in p.ledger if c.predicate == "matter.determined"]


def test_judge_regard_signed_by_stance_toward_the_convicted():
    """A verdict earns its judge `lean x bond` from each hearer who SAW it, and no longer a flat credit from every holder of the same pursuits: three hearers of one pursuit see the Duke sentence the party; the one
    with a stance FOR the party credits his judge least, the one with no stance the credit he had before the edit, the one with a stance AGAINST him the most. Read off `regard_parts(...).judged`, the Duke the
    referent. CONTROL: with `judged_gain` 0 every hearer reads 0. NOT ASSERTED: the party's own credit. The convict holds the `oblige` to the seat, so `seen_subject` files his sighting on the SEAT, not on himself,
    and the judge is credited to him as to a stranger (B27.03's receipt names it)."""
    gain = DEFAULT_FIXTURES.get("judged_gain")
    assert gain > 0 and LEAN > 0, (gain, LEAN)
    w, d = _sentence("oblige")
    for who in SIGHTED:
        _seat_in(w, who)
        w.persons[who].pursuits = {PURSUIT: 1.0}
    w.persons["p_low"].stance = [(PARTY, 5, 5)]             # for the party: +25, the stance's whole scale (bond 0)
    w.persons["p_king"].stance = [(PARTY, -5, 5)]           # against him (bond 2)
    _witnessed(w, d, _fold(w, d, _determine("dt")))
    judged = {who: person_q.regard_parts(w.persons[who], DUKE, w.fixtures).judged for who in SIGHTED}
    unchanged = gain * LEAN                      # the strange hearer's credit, `lean` at bond 1
    assert judged["p_other"] == pytest.approx(unchanged), judged
    assert judged["p_low"] < judged["p_other"] < judged["p_king"], judged
    off = DEFAULT_FIXTURES.sweep("judged_gain", 0.0)
    assert all(person_q.regard_parts(w.persons[who], DUKE, off).judged == 0.0 for who in SIGHTED)


def test_failed_determination_publishes_no_accused_after_sc_p6():
    """A bench that FAILS (B27.01) dismisses and its Event's one change names the case file, so the empty-changes rule no longer lands the claim on the act's subject: no witness holds a `matter.dismissed` or
    `matter.undetermined` claim naming the party, and WITNESS reaches the case file. Drawn, not planted: the first act id whose margin is `Failure` on the shipped judge. CONTROL: a `Success` on the strong judge
    deposits the party (the first test), so the absence here is the branch's and not the reader's."""
    for i in range(60):
        w, d = _ready("determine", pool_floor=DEFAULT_FIXTURES.get("pool_floor"))
        out = _fold(w, d, _determine(f"f{i}"))
        if out and out[0].degree == "Failure":
            break
    else:
        pytest.fail("no Failure drawn at the shipped judge")
    case = next(c for c in w.records if c in {ch.subject for ch in out[0].changes})
    _witnessed(w, d, out)
    named = [(pid, c.predicate) for pid, p in w.persons.items() for c in p.ledger if c.subject == PARTY and c.predicate.startswith("matter.")]
    assert named == [], named
    assert all(_claims_naming(w, pid, case, out[0].kind) for pid in w.persons), out[0].kind

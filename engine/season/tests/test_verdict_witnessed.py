"""B27.03 -- A SENTENCE IS WITNESSED AS DONE TO SOMEONE: A RESTRAINT OR AN IMPOSED EDGE IS READ AS ITS TWO ENDS (SC_C edits 1-2).

Each test is asked of the HAND-BUILT `probes.tiny_world` (`test_u7_remit.py`'s fixture: the Duke `p_high` sits on `off_duke` and judges; `p_mid` is the party), through the real fold, the real WITNESS barrier
and the real readers (`claim_subjects`, `seen_subject`, `person_q.regard_parts`). Witnesses are PLANTED where a test needs a hearer who SAW the act (a `contain` edge moved to the Duke's
settlement, a pursuit and a stance row); everyone else in the world is reached by the chronicle, as the realm reaches them.

The numbers are the shipped ones, read off the tables (`LEAN`: the pursuit `virtue` dotted with the alignment of `matter.determined`); nothing here asserts a figure the code does not state.
"""

from __future__ import annotations

import pytest

from ..epistemic import told_of
from ..queries import world_q
from ..data import verbs as V
from ..data.fixtures import DEFAULT_FIXTURES
from ..data.matrix import WriteClass
from ..data.pursuits import to_axes
from ..data.rosters import PURSUIT_AXES, STANCE_MAX
from ..loop.driver import mint_token
from engine.substrate.descriptors import PURSUITS
from ..queries import person_q
from .test_u7_remit import DUKE, JUDGE, PARTY, SEAT, _determine, _fold, _kinds, _open, _petition, _ready, _row_disposing, _world

pytestmark = [pytest.mark.flat_fold, pytest.mark.notice_off]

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
        _seat_in(w, PARTY)                                  # v19 SENTENCE: custody is on a man the judge is with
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
    raw = DEFAULT_FIXTURES.sweep("regard_unit", "raw").sweep("stance_clamp", False)    # B49.01 ships `stance`/clamped: the credit he had before the edit is the raw arm's
    assert person_q.regard_parts(w.persons["p_other"], DUKE, raw).judged == pytest.approx(unchanged)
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
    brought = w.records[case].subject_matter["accuser"]
    assert {PARTY, brought} <= told_of(w, out[0]), "the one judged and whoever brought it are served, though the verdict has cleared the docket"
    _witnessed(w, d, out)
    named = [(pid, c.predicate) for pid, p in w.persons.items() for c in p.ledger if c.subject == PARTY and c.predicate.startswith("matter.")]
    assert named == [], named
    # ED-IN-0637: a dismissal is news of the court's town, and is served on the judge
    town = [pid for pid in w.persons if world_q.settlement_at(w, world_q.place_of(w, pid)) == world_q.settlement_at(w, world_q.place_of(w, DUKE))]
    assert len(town) >= 2 and all(_claims_naming(w, pid, case, out[0].kind) for pid in town), out[0].kind


def _hearers_of_a_sentence(**fx):
    """B27.04's world: three hearers SEE the Duke sentence the party, each holding a stance toward the DUKE (the judge) of -25, 0, +25 (none toward the party, so the stored half is 0 for all three)."""
    w, d = _sentence("oblige", **fx)
    for who in SIGHTED:
        _seat_in(w, who)
    w.persons["p_king"].stance = [(DUKE, -5, 5)]            # -25: the stance's whole scale, against the judge
    w.persons["p_other"].stance = []                       #   0
    w.persons["p_low"].stance = [(DUKE, 5, 5)]             # +25: for the judge
    _witnessed(w, d, _fold(w, d, _determine("dt")))
    return w


def _fall(w, who, gain):
    """How far `who`'s regard for the convicted party falls at `sentence_gain` `gain`, the same ledger read at the control."""
    on, off = w.fixtures.sweep("sentence_gain", gain), w.fixtures.sweep("sentence_gain", 0.0)
    return person_q.regard(w.persons[who], PARTY, off) - person_q.regard(w.persons[who], PARTY, on)


def test_sentence_gain_orders_three_planted_hearers():
    """At `sentence_gain` 1 the convicted loses regard with every hearer, by more for the one given a stance FOR the judge (+25) than for the one with none, and by less for the one given a stance against him
    (-25): `relation = 1 + regard_gain x clamp(stance / STANCE_MAX, -1, 1)`, read off the shipped `regard_gain`, three distinct values in that order. A gain of 2 doubles each (the sweep's top)."""
    w = _hearers_of_a_sentence()
    rg = w.fixtures.get("regard_gain")
    assert rg > 0, rg
    fall = {who: _fall(w, who, 1.0) for who in SIGHTED}
    want = {"p_king": 1.0 - rg, "p_other": 1.0, "p_low": 1.0 + rg}
    assert fall == pytest.approx(want), (fall, want)
    assert fall["p_king"] < fall["p_other"] < fall["p_low"], fall
    # CONTROL (B27 close, Phase 4): the JUDGE is the doer, not the one it was done to: his claim from the same act is seen at the kind's stratum, so no hearer's regard for him carries the sentence
    assert {who: person_q.sentenced_deeds(w.persons[who], DUKE, w.fixtures.get("regard_gain")) for who in SIGHTED} == {who: 0.0 for who in SIGHTED}
    assert {who: _fall(w, who, 2.0) for who in SIGHTED} == pytest.approx({who: 2.0 * v for who, v in want.items()})
    assert STANCE_MAX == 25                                  # the three stances above are the scale's two ends and its middle


def test_sentence_gain_zero_moves_no_regard():
    """CONTROL: at `sentence_gain` 0 no hearer's regard for the convicted carries a `sentenced` addend and `regard` is its other addends' sum exactly, in the same world where the shipped gain (1) moves all three
    (so the zero is the gain's and not a hearer who holds no sentence: each of them holds the party's `matter.determined` claim, paired with the Duke)."""
    w = _hearers_of_a_sentence()
    assert DEFAULT_FIXTURES.get("sentence_gain") == 1.0
    off = w.fixtures.sweep("sentence_gain", 0.0)
    for who in SIGHTED:
        parts = person_q.regard_parts(w.persons[who], PARTY, off)
        assert parts.sentenced == 0.0
        assert person_q.regard(w.persons[who], PARTY, off) == pytest.approx(sum(parts)), who
        assert [c for c in person_q.suffered_deeds(w.persons[who].ledger, PARTY) if c.predicate == "matter.determined"], who
        assert _fall(w, who, 1.0) > 0, who


# --- B27.29: A FAILED IMPEACHMENT COSTS THE IMPEACHER IN THE ROOM (H-672) ------------------------------------------------------------------------------------------------------

def _impeached(seed):
    """`test_sc_hearing_evidence`'s impeachment world at `seed`: the accuser answers the accused's filed forgery by citing the finding that it is forged, folded and witnessed. Returns `(world, events)`."""
    from .test_sc_hearing_admission import G, records_of
    from .test_sc_hearing_evidence import _answered, _filing_world
    from ..state.carriers import Claim
    w0, _d0, _c0 = _filing_world(seed)
    rec = records_of(w0, G.ACCUSED)[0]
    planted = [(1, "filed", "against", "fact", rec, 1.0, "o_forger", "a0")]
    w, _case, out, _items = _answered(seed, (("c_found",), (3,)), planted, [Claim("c_found", G.ACCUSER, rec, "record.forged", True, 0, "firsthand", 100, "own")])
    return w, out


def _without(p, fx, subject, predicate):
    """`regard` of `subject` by `p` as if his ledger held no `predicate` claim of him: the ledger lent without it and restored."""
    kept = list(p.ledger)
    p.ledger[:] = [c for c in kept if not (c.subject == subject and c.predicate == predicate)]
    try:
        return person_q.regard(p, subject, fx)
    finally:
        p.ledger[:] = kept


def test_a_judge_who_witnessed_a_failed_impeachment_holds_it_against_the_impeacher():
    """B27.29 (H-672): over seeds 0 to 7, the accuser answers the accused's forged filing by citing the finding; where the answer FELL (Failure) each hearer in the room holds an `impeachment.failed` claim of the
    accuser and reads his regard below the same man's regard with that claim struck from his ledger (a judge of the same pursuits who did not witness it); where it did not fall, no such claim is held. A hearer
    is made a judge of justice, whose lean on the kind is against it (asserted), so the cost has a sign to take. `assert checked == 8` seeds read, and a Failure among them (`failed >= 1`)."""
    from .test_sc_hearing_admission import G, hearers
    checked = failed = judged = 0
    for seed in range(8):
        w, out = _impeached(seed)
        kinds = [e.kind for e in out]
        held = {h: [c for c in w.persons[h].ledger if c.subject == G.ACCUSER and c.predicate == "impeachment.failed"] for h in hearers(w)}
        if out[0].degree != "Failure":
            assert "impeachment.failed" not in kinds and not any(held.values()), (seed, kinds)
            checked += 1
            continue
        assert "impeachment.failed" in kinds and "matter.turned" in kinds, (seed, kinds)
        failed += 1
        for h, claims in held.items():
            assert claims, (seed, h)
            p = w.persons[h]
            p.pursuits = {k: (1.0 if k == "justice" else 0.0) for k in PURSUITS}          # a judge of justice: the kind's shipped lean on him is below zero
            assert person_q.deed_valence(person_q.projected_axes(p, 0.0), claims[0]) < 0, (seed, h)
            assert person_q.regard(p, G.ACCUSER, w.fixtures) < _without(p, w.fixtures, G.ACCUSER, "impeachment.failed"), (seed, h)
            judged += 1
        checked += 1
    assert checked == 8 and failed >= 1 and judged >= 1, (checked, failed, judged)


def test_the_failed_impeachment_cost_is_zero_at_gain_zero():
    """CONTROL: at `impeachment_gain` 0.0 a hearer who holds the failed impeachment reads the accuser exactly as he does with the claim struck, in the same world where the shipped gain moves him."""
    from .test_sc_hearing_admission import G, hearers
    moved = equal = 0
    for seed in range(8):
        w, out = _impeached(seed)
        if out[0].degree != "Failure":
            continue
        off = w.fixtures.sweep("impeachment_gain", 0.0)
        for h in hearers(w):
            p = w.persons[h]
            claims = [c for c in p.ledger if c.subject == G.ACCUSER and c.predicate == "impeachment.failed"]
            p.pursuits = {k: (1.0 if k == "justice" else 0.0) for k in PURSUITS}
            assert person_q.regard(p, G.ACCUSER, off) == _without(p, off, G.ACCUSER, "impeachment.failed"), (seed, h)
            equal += 1
            moved += person_q.regard(p, G.ACCUSER, w.fixtures) != _without(p, w.fixtures, G.ACCUSER, "impeachment.failed")
    assert equal >= 1 and moved == equal, (equal, moved)

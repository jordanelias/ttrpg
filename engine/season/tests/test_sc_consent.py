"""v12 B24a.01 (CR-58) -- SOME ACTS ARE ADMITTED ONLY ON A COUNCIL'S COUNT, AND A REFUSAL SAYS WHY.

`give` of a rung `hold` (a cession of land) and `requisition` carry the conjunct `licence` -- the actor holds a live `resolution` naming the
act's object (`data/requires.py`'s `consent` stem, `queries/world_q.py::consented`, CR-36's `confirming_resolutions`) -- where the object is a rung of
a kind `rosters.yaml: consent_acts` lists. A refusal on it is `<verb>.unlicensed`; the claim it leaves with the owner stamps the tier of a council he
may convene (`world_q.matters_awaiting`, CR-56's route), so `convene` forms on it.

THE WORLD is `test_u7_remit.py`'s (`probes.tiny_world`): the Duke `p_high` holds `off_duke` (rung `D`, granting `convene`), lives in the settlement
`S` and holds it; `p_other` is moved to stand with him as the receiver. No computed act mints a `resolution` naming a rung (`petition_seat` reads an
Office), so the licensing resolution is hand-planted with a creating `determine` act through another seat -- the shape `confirming_resolutions` reads.

FALSIFIERS (each seen red with its mechanism removed -- the discriminator emptied -- then green): the cession is refused `give.unlicensed`; the
refusal's claim stamps `D`; a held resolution licenses it. CONTROLS: a hearth (an unlisted kind) and a handed Record need no count and never
convene for one; the discriminator emptied gates nothing.
"""

from __future__ import annotations

from ..harness import probes as P
from ..queries import world_q
from ..state.carriers import Act, Event, Record, Tenure, View
from ..decision import opening_set
from .test_cr56_matter_stamped import _witnessed
from .test_u7_remit import DUKE, OUTSIDER, _fold, _kinds, _requisition, _world
import pytest
from ._seat_at_success import give_at_success  # noqa: F401  (the fixture; its reason is in its module)

pytestmark = pytest.mark.usefixtures("give_at_success")   # B28.02: the hand-over's fold is the question here, not its draw (`_seat_at_success.py`)

RECEIVER = "p_other"
COUNCIL_SEAT = "off_dicastery"          # a seat other than the owner's (`confirming_resolutions`' two-seat clause); it need not sit
HOLD = "hold_S"


def _estate(obj="S"):
    """The Duke holds `obj` and `p_other` stands beside him in `S`: a cession's receiver must be present (`give`'s `with` conjunct)."""
    w, d = _world()
    for t in w.tenures:
        if t.kind == "contain" and t.subject == RECEIVER and t.live:
            t.until = w.tick
    w.add_tenure(Tenure("t_close", RECEIVER, "S", "contain", since=0))
    w.add_tenure(Tenure(HOLD, DUKE, obj, "hold", since=0))
    return w, d


def _give(w, d, obj="S", key="g"):
    return _fold(w, d, Act(id=key, actor=DUKE, verb="give", payload={"subject": obj, "to": RECEIVER}))


def _count(w, obj="S", holder=DUKE):
    """A council's resolution naming `obj`, held by `holder`, its creating act a `determine` through `COUNCIL_SEAT` (what `confirming_resolutions`
    reads off the log: a hand-planted Record no Event names licenses nothing)."""
    rid = f"res_{obj}"
    act = Act(id="a_count", actor=OUTSIDER, verb="determine", via=COUNCIL_SEAT, payload={"subject": obj})
    w.acts.append(act)
    w.records[rid] = Record(rid, "R", "resolution", subject_matter={"terms": obj, "to": [RECEIVER]})
    w.log.append(Event("ev_count", "record.created", [P.about(w, rid)], [act.id], w.tick))
    w.add_tenure(Tenure(f"t_{rid}", holder, rid, "hold", since=0))
    return rid


def _convenes(w, pid=DUKE):
    """The venues `pid` is offered a `convene` on, through the real `opening_set`."""
    p = w.persons[pid]
    q = world_q.questions_for(w, p)[0]
    view = View(p.id, [], w.fixtures.get("view_k"), q)
    return {c.subject for c in opening_set(p, view, q, w.fixtures) if c.verb == "convene"}


def test_a_cession_without_a_held_resolution_is_unlicensed():
    """EXIT: the Duke's `give` of the settlement he holds, with no resolution naming it in his hand, is `give.unlicensed` and nothing moves. ONE CHANGE
    AWAY, the same cession with the council's resolution in his hand is `rung.ceded` and the receiver holds it."""
    w, d = _estate()
    snap = w._tenure_snapshot()
    assert _kinds(_give(w, d)) == ["give.unlicensed"]
    assert world_q.hold_force(w, "S").subject == DUKE and not w._tenure_changes(snap)
    w, d = _estate()
    _count(w)
    assert _kinds(_give(w, d)) == ["rung.ceded"]
    assert world_q.hold_force(w, "S").subject == RECEIVER
    w, d = _estate()
    _count(w, holder=RECEIVER)                       # the count is in another's hand: not the actor's licence
    assert _kinds(_give(w, d)) == ["give.unlicensed"]


def test_a_requisition_of_a_listed_rung_is_unlicensed_until_the_count_is_held(monkeypatch):
    """`requisition`'s `licence` conjunct, asked after `stores`: the Duke's requisition of the settlement's grain is `requisition.unlicensed` and the
    larder keeps it; with the count in his hand it is `requisition.taken`. A requisition of more than the larder holds is still `requisition.refused`
    (the clauses stay apart)."""
    w, d = _world()
    held = w.rungs["S"].stores["grain"]
    assert _kinds(_fold(w, d, _requisition("rq"))) == ["requisition.unlicensed"] and w.rungs["S"].stores["grain"] == held
    assert _kinds(_fold(w, d, _requisition("rq_big", amount=999))) == ["requisition.refused"]
    _count(w)
    from engine.season.loop import resolve as _resolve_mod      # B12c.13: `requisition` is a drawn row, a Partial takes half: plant the Success so the whole ask is what is read
    monkeypatch.setattr(_resolve_mod, "degree_of", lambda *a, **k: "Success")
    assert _kinds(_fold(w, d, _requisition("rq_ok"))) == ["requisition.taken"] and w.rungs["S"].stores["grain"] == held - 5


def test_an_unlicensed_refusal_stamps_the_councils_tier_as_a_convene_referent():
    """EXIT: the refusal's claim reaches the owner's ledger (WITNESS) and `matters_awaiting` stamps the lowest rung of his own convening seats
    containing the object, `D`, so `convene` forms on it. CONTROL before the refusal: nothing stamped and no convene candidate on `D`. And once the
    count is held the claim stamps nothing."""
    w, d = _estate()
    assert world_q.matters_awaiting(w, w.persons[DUKE]) == () and "D" not in _convenes(w)
    _witnessed(w, d, _give(w, d))
    assert any(c.predicate == "give.unlicensed" and c.subject == "S" for c in w.persons[DUKE].ledger)
    assert world_q.matters_awaiting(w, w.persons[DUKE]) == ("D",)
    assert "D" in _convenes(w)
    _count(w)
    assert world_q.matters_awaiting(w, w.persons[DUKE]) == ()


def test_an_act_needing_no_count_never_convenes_for_it():
    """CONTROL: a hearth (a kind `consent_acts` does not list) is ceded on the owner's say, no `unlicensed` claim is left and no tier is stamped; a
    handed Record needs no count either."""
    w, d = _estate(obj="Hh")
    out = _give(w, d, "Hh")
    assert "give.unlicensed" not in _kinds(out), _kinds(out)
    _witnessed(w, d, out)
    assert not any(c.predicate in world_q.UNLICENSED_KINDS for c in w.persons[DUKE].ledger)
    assert world_q.matters_awaiting(w, w.persons[DUKE]) == ()
    w, d = _estate(obj="rec_x")
    w.records["rec_x"] = Record("rec_x", "S", "petition", subject_matter={"terms": "off_duke", "to": None, "from": "S"})
    assert "give.unlicensed" not in _kinds(_give(w, d, "rec_x"))

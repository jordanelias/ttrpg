"""v12 B24a.03 (CR-59, narrowed by A-39) -- AN APPEAL GOES TO ANOTHER AUTHORITY, NEVER BACK TO THE SAME BENCH.

`pardon` closed a restraint only through the seat that is the edge's object (the gate's `determination` basis), so the Crown's seat could not
void a custody the Church's seat held. An arrangement row now names who may hear an appeal from it (`arrangements.yaml: appeal_to`, an
`offices.yaml: ladders` key; a `polity` row defaults `crown`), a restraint a determination opens carries the row it was opened under
(`Tenure.arranged_under`), and the gate's `appeal` basis (`state/gate.py::may_appeal`) admits a bench of that ladder's faction, other than
the seat the restraint is on, closing it. A-39: the basis ADMITS the appeal; whether the grounds are new is B27's, and nothing here tests them.

THE WORLD is `test_u7_remit.py`'s `tiny_world`: the Duke `p_high` holds `off_duke` (a Crown seat, rung `D`, granting `determine`) and `p_mid`
lives at `Hh` inside it; `off_dicastery` is the Church's seat. No computed act appeals (a restraint a computed determination opens names no
row), so the church custody is hand-built: the shape `_disposal` writes, on the Church's seat.

FALSIFIERS (each seen red with its mechanism removed, then green): the crown seat voids a church `detain` (the gate arm deleted -> `NotYours`;
`_eff_pardon`'s edge filter deleted -> `pardon.refused`); it is refused on a restraint under a row with no `appeal_to`, and on a restraint
naming no row. CONTROLS: the church seat does not appeal to itself; a polity row's default admits the same appeal.
"""

from __future__ import annotations

from unittest import mock

from ..data.arrangements import ARRANGEMENTS
from ..data.rosters import DETAIN_KIND
from ..data.verbs import VERB_TABLE, WRITE_CLAUSE
from ..state.carriers import ARRANGEMENT, Tenure
from ._gov_fixtures import seat
from .test_u7_remit import JUDGE, PARTY, SEAT, _act, _fold, _kinds, _sentenced, _world

CHURCH_SEAT = "off_dicastery"            # `tiny_world`'s Church seat, no holder: the seat the restraint is ON
CHURCH_ROW = "inquisition_hearing"       # a `church` row; no `appeal_to` of its own until a test gives it one
NO_APPEAL_ROW = "arbitration"            # `authority: parties`: no `appeal_to`


def _church_custody(w, row):
    """`PARTY` held in custody on the Church's seat under `row` -- the edge `_disposal` opens for a determination there."""
    edge = Tenure("t_church", PARTY, CHURCH_SEAT, DETAIN_KIND, since=0, payload=None if row is None else {ARRANGEMENT: row})
    w.add_tenure(edge)
    return edge


def _crown_pardons(w, d, key="p1"):
    return _kinds(_fold(w, d, _act(key, "pardon", subject=PARTY)))


def _church_row_appealing_to_crown():
    return mock.patch.dict(ARRANGEMENTS, {CHURCH_ROW: {**ARRANGEMENTS[CHURCH_ROW], "appeal_to": "crown"}})


def test_a_crown_seat_voids_a_church_detain():
    w, d = _world(**JUDGE)
    edge = _church_custody(w, CHURCH_ROW)
    with _church_row_appealing_to_crown():
        assert _crown_pardons(w, d) == ["detention.ended"]
    assert not edge.live


def test_a_restraint_under_a_row_with_no_appeal_to_is_refused():
    refused = list(VERB_TABLE["pardon"].refusal_for(WRITE_CLAUSE))
    for row in (NO_APPEAL_ROW, CHURCH_ROW, None):          # no `appeal_to`; the church row as shipped; a restraint naming no row
        assert ARRANGEMENTS.get(row, {}).get("appeal_to") is None
        w, d = _world(**JUDGE)
        edge = _church_custody(w, row)
        assert _crown_pardons(w, d) == refused, row
        assert edge.live, row


def test_a_polity_row_defaults_to_the_crown_and_a_restraint_names_its_row():
    polity = [n for n, r in ARRANGEMENTS.items() if r["authority"] == "polity"]
    assert polity and all(ARRANGEMENTS[n]["appeal_to"] == "crown" for n in polity)
    w, d = _world(**JUDGE)
    edge = _church_custody(w, polity[0])                     # the shipped default, no patch
    assert _crown_pardons(w, d) == ["detention.ended"] and not edge.live
    # CONTROL: the sentence on the Crown's own seat is pardoned by that bench, as before, and the restraint it opened names its row
    w, d = _sentenced(DETAIN_KIND)
    edge, = [t for t in w.tenures if t.kind == DETAIN_KIND and t.subject == PARTY]
    assert edge.arranged_under in polity and edge.object == SEAT
    assert _crown_pardons(w, d, "p2") == ["detention.ended"] and not edge.live


def _crown_seat_restraint(scope):
    """`PARTY` held in custody on a CROWN seat (the Duke's own faction) of rung `scope`, under the shipped polity default (`appeal_to: crown`)."""
    w, d = _world(**JUDGE)
    seat(w, "off_crown_other", "Other", scope, ["determine"], None, faction=w.offices["off_duke"].faction)
    w.add_tenure(Tenure("t_crown", PARTY, "off_crown_other", DETAIN_KIND, since=0, payload={ARRANGEMENT: "legal_trial"}))
    return w, d


def test_within_one_ladder_an_appeal_goes_up_never_to_a_peer_or_a_vassal():
    refused = list(VERB_TABLE["pardon"].refusal_for(WRITE_CLAUSE))
    w, d = _crown_seat_restraint("R")                       # the restraint is on a realm-wide Crown seat; the Duke sits over a duchy: a vassal
    assert _crown_pardons(w, d) == refused
    w, d = _crown_seat_restraint("D")                       # a peer (the same duchy)
    assert _crown_pardons(w, d) == refused
    w, d = _crown_seat_restraint("Hh")                      # a seat below him: the appeal lies
    assert _crown_pardons(w, d) == ["detention.ended"]

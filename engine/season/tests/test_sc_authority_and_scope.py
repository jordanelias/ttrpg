"""v12 B24a.04 (CR-60) -- A VENUE'S FORCE COMES FROM THE AUTHORITY ITS ROW NAMES, AND A SEAT'S GROUND IS ITS OWN `scope`.

The church's `determine` seats (`offices.yaml`) now carry `scope: {realm: true}` beside their `rung` (T9): `Office.scope_rung`, which `sits_over` and so the
bench and `open_case` read, is the realm; `Office.rung`, which `arrest`, `seize` and `issue` read through `purview_reaches`, stays T9. The gate's
`may_determine` takes the authority of the row a matter is docketed under (`authority:`; `Tenure.arranged_under` on the edge it opens) INSIDE the one predicate,
and the sitting's `sigma._bench_of` asks the same `gate.seat_has_authority`, so the seat the gate admits is the seat the sitting seats (B24.10's open point).

THE WORLD is `test_u7_remit.py`'s `tiny_world` (`R` > `D` > `S` > `Hh`): the Duke `p_high` holds `off_duke` (a Crown seat, rung and scope `D`); the church
seat `off_dicastery` is given the rung `S` and, where a test says so, the scope `R`, held by `p_other`. The realm tests read the shipped `build_realm(0)`.

FALSIFIERS (each seen red with its mechanism removed, then green): a church seat opens a case on a man outside its rung; the one accused under a `polity`
row and a `church` row gets two benches; the Crown's seat is refused a church-row matter at RESOLVE and the gate, and is not seated on it.
CONTROLS: with no `scope:` the same seat is refused (`case.unauthorized`); a `polity` row admits the Crown's seat; `purview_reaches` still stops at the rung.
"""

from __future__ import annotations

import pytest

from ..data.arrangements import ARRANGEMENTS
from ..data.rosters import AUTHORITY_BY_FACTION
from ..queries import world_q
from ..seam.wrappers.sigma import _bench_of
from ..state import gate as G
from ..state.carriers import Office, Tenure
from ._gov_fixtures import church_land
from .test_u7_remit import DUKE, OUTSIDER, PARTY, SEAT, _act, _determine, _fold, _kinds, _knows, _open, _petition, _world

CHURCH, CLERIC = "off_dicastery", "p_other"              # `tiny_world`'s Church seat, and the man given it
CHURCH_ROW, CROWN_ROW = "inquisition_hearing", "legal_trial"


def _church_world(scope: bool, **fx):
    """`tiny_world` with the Church's seat at the rung `S`, its scope the realm `R` or (no `scope:` key, as `build_realm` sets it) its own rung."""
    w, d = _world(**fx)
    w.offices[CHURCH] = Office(CHURCH, "Dicastery", "S", ["issue", "determine"], faction="Church of Solmund", scope_rung="R" if scope else "S")
    w.add_tenure(Tenure("t_cleric", CLERIC, CHURCH, "hold", since=0))
    church_land(w, "R")
    return w, d


def _opened_under(row, w, d):
    assert _kinds(_fold(w, d, _open("oc", arrangement=row, petition=_petition(w)))) == ["case.opened"]


def test_a_church_seat_opens_a_case_outside_t9():
    """A church seat whose scope is the realm opens a case on a man outside its rung; its `purview` (which `arrest`, `seize` and `issue` read) stays the rung."""
    w, d = _church_world(scope=True)
    seat = w.offices[CHURCH]
    assert not G.purview_reaches(w, seat, world_q.place_of(w, OUTSIDER)) and G.sits_over(w, seat, world_q.place_of(w, OUTSIDER))
    _knows(w, CLERIC, OUTSIDER)                                                        # B25.09: an opener charges what he holds
    assert _kinds(_fold(w, d, _act("oc", "open_case", via=CHURCH, actor=CLERIC, subject=OUTSIDER))) == ["case.opened"]
    w, d = _church_world(scope=False)                                                  # CONTROL: no `scope:` key, no reach beyond the rung
    assert _kinds(_fold(w, d, _act("oc", "open_case", via=CHURCH, actor=CLERIC, subject=OUTSIDER))) == ["case.unauthorized"]


def test_the_realm_gives_the_church_bench_seats_a_wider_scope_than_rung():
    """`build_realm(0)`: the three church seats granting `determine` sit in the realm and act in T9; the Senior Jarl of the Western Highlands sits in the Varfell duchy (Jordan, 2026-12-17, H-1601); the rulers' justices sit over their rulers' ground; every other seat's scope is its rung."""
    from ..boot.realm import build_realm
    w = build_realm(0)
    wide = sorted(o.id for o in w.offices.values() if o.scope_rung != o.rung)
    justices = {"off_justice_crown": "r_valoria", "off_justice_varfell": "duchy_varfell", "off_legal_advisor_hm": "duchy_hafenmark"}      # ED-SC-0110: each judges over the ground of the ruler who named them
    assert {i: w.offices[i].scope_rung for i in wide if i in justices} == justices
    wide = [i for i in wide if i not in justices]
    assert wide == ["off_cardinal_justice", "off_confessor", "off_senior_inquisitor", "off_senior_jarl_west"], wide
    church = [i for i in wide if i != "off_senior_jarl_west"]
    assert {w.offices[i].scope_rung for i in church} == {w.offices["off_king"].rung} and {w.offices[i].rung for i in church} == {"terr_T9"}
    assert w.offices["off_senior_jarl_west"].scope_rung == "duchy_varfell" and w.offices["off_senior_jarl_west"].rung == "terr_T12"


def test_one_accused_under_two_rows_gets_two_benches():
    """The same man at the same venue, docketed under a `polity` row and under a `church` row, is heard by two benches that share no seat."""
    w, _ = _church_world(scope=True)
    venue = world_q.place_of(w, PARTY)
    assert {w.persons[DUKE].id, CLERIC} <= set(world_q.judging_set(w, venue))
    benches = {r: _bench_of(w, venue, PARTY, ARRANGEMENTS[r]["authority"]) for r in (CROWN_ROW, CHURCH_ROW)}
    assert benches == {CROWN_ROW: [DUKE], CHURCH_ROW: [CLERIC]}, benches


def test_the_king_neither_sits_nor_judges_a_church_row_matter():
    """The Crown's seat is not seated on a church row's bench and the gate does not admit it to judge a church-row matter; a `polity` row is its own (control).
    Shipped realm: the King's seat, a church man at T9."""
    from ..boot.realm import build_realm
    w = build_realm(0)
    king = next(t.subject for t in w.tenures if t.kind == "hold" and t.object == "off_king" and t.live)
    cleric = next(t.subject for t in w.tenures if t.kind == "hold" and t.object == "off_confessor" and t.live)
    assert AUTHORITY_BY_FACTION[w.offices["off_king"].faction] == "polity" and AUTHORITY_BY_FACTION[w.offices["off_confessor"].faction] == "church"
    for on in (king, cleric):                      # REA-1: both stand on Crown land at build, which no Church court reaches without leave
        church_land(w, world_q.place_of(w, on))
    assert G.may_determine(w, king, "off_king", cleric, CROWN_ROW) and not G.may_determine(w, king, "off_king", cleric, CHURCH_ROW)
    assert G.may_determine(w, cleric, "off_confessor", king, CHURCH_ROW) and not G.may_determine(w, cleric, "off_confessor", king, CROWN_ROW)
    venue = world_q.place_of(w, cleric)
    assert king not in _bench_of(w, venue, cleric, "church") and cleric in _bench_of(w, venue, cleric, "church")


def test_a_seat_admitted_by_may_determine_is_seated_by_the_sitting():
    """B24.10's open point: ONE authority conjunct. Over every row, each seat the gate admits is a seat the sitting seats, and a church-row matter the Crown's seat
    determines is refused at RESOLVE (`determine.refused`) -- the sitting is never reached to refuse it for want of a seat."""
    w, d = _church_world(scope=True)
    venue = world_q.place_of(w, PARTY)
    admitted = {(r, s) for r in sorted(ARRANGEMENTS) for h, s in ((DUKE, SEAT), (CLERIC, CHURCH)) if G.may_determine(w, h, s, PARTY, r)}
    assert admitted
    for row, seat in admitted:
        holder = DUKE if seat == SEAT else CLERIC
        assert holder in _bench_of(w, venue, PARTY, ARRANGEMENTS[row]["authority"]), (row, seat)
    assert (CHURCH_ROW, SEAT) not in admitted and (CHURCH_ROW, CHURCH) in admitted and (CROWN_ROW, SEAT) in admitted and (CROWN_ROW, CHURCH) not in admitted
    _opened_under(CHURCH_ROW, w, d)
    assert _kinds(_fold(w, d, _determine("dt"))) == ["determine.refused"]               # the Crown's seat: refused where the gate asks, at RESOLVE
    assert world_q.docketed(w, PARTY), "the refused determination took the matter off the docket"


def test_the_gate_opens_a_disposal_only_under_the_authority_of_the_row_it_names():
    """A bare opening of the bench's `oblige` through the Crown's seat is the `determination` basis where the edge names a `polity` row, and `NotYours` where it
    names the church's; an edge naming no row (every computed determination) is asked no authority (the control: it is today's)."""
    from ..data.matrix import Step, WriteClass
    from ..loop.driver import mint_token
    from ..state.carriers import ARRANGEMENT, DETERMINED_BY
    from ..state.gate import NotYours

    def bare(row, key):
        w, _ = _world()
        w.step = Step.RESOLVE
        G.seat_hold(w, DUKE, SEAT).payload = {"remit_acts": ("determine",)}          # `determine` alone, so the `determination` basis is the one asked (`retention` is `confer`'s)
        t = Tenure(key, PARTY, SEAT, "oblige", since=w.tick, payload={DETERMINED_BY: "dt", **({} if row is None else {ARRANGEMENT: row})})
        w.write("Tenure", mint_token(w, WriteClass.ACTS), lambda: w.add_tenure(t), record_kind="Tenure", fieldname="since", driver="Act", actor=DUKE, via=SEAT)
        return [x for x in w.tenures if x.id == key]
    assert bare(CROWN_ROW, "t_a") and bare(None, "t_b")
    with pytest.raises(NotYours):
        bare(CHURCH_ROW, "t_c")

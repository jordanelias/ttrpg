"""S-R04.c3.01: MATTER docks a held complaint for the judge it was addressed to (`loop/matter.py::dock_petitions`).

Game-state, lane `season_loop`: it observes the docketing a petition reaches with nobody acting after it was filed (a seat that grants `determine`, over the matter's place, once, caused by the
filing). HAND-BUILT (`probes.tiny_world`, `test_in45_carry.py`'s `_filed`): `p_low` files a petition about `p_mid` to the Duke. Each refusal case is the first test's control: the same world,
one condition removed, docks nothing."""

from __future__ import annotations

from ..data.matrix import WriteClass
from ..loop.driver import mint_token
from ..queries import world_q
from ..state.carriers import Act, Underway
from ..state.gate import may_determine
from .test_in45_carry import DUKE, PARTY, PETITION, _filed
from .test_sc_consent import OWNER, _owner_files
from .test_u7_remit import _fold, _kinds
import pytest

from ..epistemic import told_of

pytestmark = pytest.mark.flat_fold


def _matter(w, d):
    n = len(w.log)
    d.matter(mint_token(w, WriteClass.MATTER), [])
    return [e for e in w.log[n:] if e.kind == "matter.docketed"]


def test_a_petition_to_a_judge_who_sits_over_the_matter_is_docketed_once_and_caused_by_its_filing():
    w, d = _filed()
    filed = w.first_event_naming(PETITION)
    assert filed is not None and filed.kind == "petition.filed"
    docked = _matter(w, d)
    assert len(docked) == 1 and docked[0].causes == [filed.id], (docked, filed.id)
    items = world_q.docketed(w, PARTY)
    assert len(items) == 1 and items[0][world_q.DOCKET_PETITION] == PETITION
    assert world_q._docketing_ref(w, docked[0]) == PETITION
    assert {DUKE, PARTY} <= told_of(w, docked[0])                # ED-IN-0637: its judge and the one it is about are served with it, wherever they are
    assert _matter(w, d) == []                                   # once: nothing is docketed twice


def test_a_petition_is_docketed_while_the_man_it_waits_on_is_on_a_road():
    """v17 M.D1: he stands nowhere until he arrives, and his matter waits where he set out from. CONTROL: nobody judges him until then."""
    (w, d), who = _filed(), PARTY
    p = w.persons[who]
    at = next(t for t in p.tenures if t.kind == "contain" and t.live)
    at.until = w.tick
    p.under_way = Underway(Act("ride", who, "move"), None, at.object, (0, 1), (9, 1), to="S")
    assert world_q.place_of(w, who) is None and world_q.waits_at(w, who) == at.object
    assert len(_matter(w, d)) == 1 and world_q.docketed(w, who)
    row = world_q.docketed(w, who)[0]["arrangement"]
    seat = next(t for t in w.persons[DUKE].tenures if t.kind == "hold" and "determine" in t.granted_acts).object
    assert not may_determine(w, DUKE, seat, who, row) and may_determine(w, DUKE, seat, who, row, at=at.object)


def test_the_same_petition_docks_nothing_where_the_seat_no_longer_grants_determine():
    w, d = _filed()
    seat = next(t for t in w.persons[DUKE].tenures if t.kind == "hold" and "determine" in t.granted_acts)
    w._grant_remit(seat, force=True, acts=tuple(a for a in seat.granted_acts if a != "determine"))
    assert "determine" not in seat.granted_acts                  # the mutation happened (else this asserts nothing)
    assert _matter(w, d) == [] and not world_q.docketed(w, PARTY)


def test_a_petition_about_land_that_needs_leave_is_docketed_nowhere():
    """game-state (v19 PARLIAMENT). A man refused a cession for want of leave, his petition naming the town filed: nothing goes on a docket, his own or the town's."""
    w, d = _owner_files()
    assert _kinds(_fold(w, d, Act(id="cede", actor=OWNER, verb="give", payload={"subject": "S", "to": "p_other"}))) == ["give.unlicensed"]
    assert _matter(w, d) == [] and not w.docket

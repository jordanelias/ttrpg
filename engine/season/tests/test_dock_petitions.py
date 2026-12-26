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
from .test_sc_consent import OWNER, PETITION as COUNT_PETITION, _owner_files
from .test_u7_remit import _fold, _kinds, _requisition, _world
import pytest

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
    assert _matter(w, d) == []                                   # once: nothing is docketed twice


@pytest.mark.parametrize("filed,who", [(_filed, PARTY), (lambda: _refused_owner(), OWNER)])
def test_a_petition_is_docketed_while_the_man_it_waits_on_is_on_a_road(filed, who):
    """v17 M.D1: he stands nowhere until he arrives, and his matter waits where he set out from: the accused's, and the one who asks a count. CONTROL: nobody judges him until then."""
    w, d = filed()
    p = w.persons[who]
    at = next(t for t in p.tenures if t.kind == "contain" and t.live)
    at.until = w.tick
    p.under_way = Underway(Act("ride", who, "move"), None, at.object, (0, 1), (9, 1), to="S")
    assert world_q.place_of(w, who) is None and world_q.waits_at(w, who) == at.object
    assert len(_matter(w, d)) == 1 and world_q.docketed(w, who)
    row = world_q.docketed(w, who)[0]["arrangement"]
    seat = next(t for t in w.persons[DUKE].tenures if t.kind == "hold" and "determine" in t.granted_acts).object
    assert not may_determine(w, DUKE, seat, who, row) and may_determine(w, DUKE, seat, who, row, at=at.object)


def _refused_owner():
    w, d = _owner_files()
    assert _kinds(_fold(w, d, Act(id="cede", actor=OWNER, verb="give", payload={"subject": "S", "to": "p_other"}))) == ["give.unlicensed"]
    return w, d


def test_the_same_petition_docks_nothing_where_the_seat_no_longer_grants_determine():
    w, d = _filed()
    seat = next(t for t in w.persons[DUKE].tenures if t.kind == "hold" and "determine" in t.granted_acts)
    w._grant_remit(seat, force=True, acts=tuple(a for a in seat.granted_acts if a != "determine"))
    assert "determine" not in seat.granted_acts                  # the mutation happened (else this asserts nothing)
    assert _matter(w, d) == [] and not world_q.docketed(w, PARTY)


def test_a_petition_for_a_councils_count_is_docketed_for_its_maker_in_a_council_that_is_not_his_own():
    """v18 COUNCIL/2: a petition naming a settlement (a rung whose levy needs a council's count) puts the man who ASKS before the room, under the deliberating row, with nobody carrying it.
    CONTROL: the Duke's own petition naming it docks nothing, since the one bench up the chain is his: nobody's own bench hears his cause."""
    w, d = _owner_files()
    assert _matter(w, d) == [] and not w.docket                  # CONTROL: he was refused nothing, so his plea about the town asks for no count (a hungry town petitions about itself)
    assert _kinds(_fold(w, d, Act(id="cede", actor=OWNER, verb="give", payload={"subject": "S", "to": "p_other"}))) == ["give.unlicensed"]
    docked = _matter(w, d)
    assert len(docked) == 1 and docked[0].causes == [w.first_event_naming(COUNT_PETITION).id], docked
    item, = world_q.docketed(w, OWNER)
    assert (item["arrangement"], item[world_q.DOCKET_PETITION]) == ("parliamentary_debate", COUNT_PETITION)
    assert _matter(w, d) == []
    w, d = _world()
    assert _kinds(_fold(w, d, Act(id="file_d", actor=DUKE, verb="petition", payload={"record": "pet_D", "subject": "S", "to": OWNER, "from": "S"}))) == ["petition.filed"]
    assert _kinds(_fold(w, d, _requisition("rq"))) == ["requisition.unlicensed"]
    assert _matter(w, d) == [] and not w.docket


@pytest.mark.parametrize("accusation", ["pet_A", "pet_Z"])
def test_a_charge_goes_before_its_targets_request_whichever_was_numbered_first(accusation):
    """HEAR/2, at MATTER: a man's request for a count and an accusation of him, both waiting: the accusation is docketed, by either record id, and his request is not spent: it is docketed once the charge clears."""
    w, d = _owner_files()
    assert _kinds(_fold(w, d, Act(id="cede", actor=OWNER, verb="give", payload={"subject": "S", "to": "p_other"}))) == ["give.unlicensed"]
    assert _kinds(_fold(w, d, Act(id="acc", actor="p_low", verb="petition", payload={"record": accusation, "subject": OWNER, "to": DUKE, "from": "S"}))) == ["petition.filed"]
    assert [world_q._docketing_ref(w, e) for e in _matter(w, d)] == [accusation]
    item, = world_q.docketed(w, OWNER)
    item["matter"] = None                                        # a determination takes the charge off
    assert [world_q._docketing_ref(w, e) for e in _matter(w, d)] == [COUNT_PETITION]
    assert _kinds(_fold(w, d, Act(id="acc2", actor="p_low", verb="petition", payload={"record": "pet_B", "subject": OWNER, "to": DUKE, "from": "S"}))) == ["petition.filed"]
    assert [world_q._docketing_ref(w, e) for e in _matter(w, d)] == ["pet_B"]      # and a later charge displaces it

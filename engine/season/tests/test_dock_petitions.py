"""S-R04.c3.01: MATTER docks a held complaint for the judge it was addressed to (`loop/matter.py::dock_petitions`).

Game-state, lane `season_loop`: it observes the docketing a petition reaches with nobody acting after it was filed (a seat that grants `determine`, over the matter's place, once, caused by the
filing). HAND-BUILT (`probes.tiny_world`, `test_in45_carry.py`'s `_filed`): `p_low` files a petition about `p_mid` to the Duke. Each refusal case is the first test's control: the same world,
one condition removed, docks nothing."""

from __future__ import annotations

from ..data.matrix import WriteClass
from ..loop.driver import mint_token
from ..queries import world_q
from .test_in45_carry import DUKE, PARTY, PETITION, _filed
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


def test_the_same_petition_docks_nothing_where_the_seat_no_longer_grants_determine():
    w, d = _filed()
    seat = next(t for t in w.persons[DUKE].tenures if t.kind == "hold" and "determine" in t.granted_acts)
    w._grant_remit(seat, force=True, acts=tuple(a for a in seat.granted_acts if a != "determine"))
    assert "determine" not in seat.granted_acts                  # the mutation happened (else this asserts nothing)
    assert _matter(w, d) == [] and not world_q.docketed(w, PARTY)

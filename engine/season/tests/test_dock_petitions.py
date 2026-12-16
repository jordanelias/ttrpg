"""S-R04.c3.01: MATTER docks a held complaint for the judge it was addressed to (`loop/matter.py::dock_petitions`).

Game-state, lane `season_loop`: it observes the docketing a petition reaches with nobody acting after it was filed (the seat that grants `determine`, over the matter's place, once, with a cause).
HAND-BUILT (`probes.tiny_world`, `test_in45_carry.py`'s `_filed`): `p_low` files a petition about `p_mid` to the Duke."""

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


def test_a_petition_to_a_judge_who_sits_over_the_matter_is_docketed_once_with_a_cause():
    w, d = _filed()
    assert not world_q.docketed(w, PARTY)
    first = _matter(w, d)
    assert len(first) == 1 and first[0].causes and first[0].causes != [], first
    items = world_q.docketed(w, PARTY)
    assert len(items) == 1 and items[0][world_q.DOCKET_PETITION] == PETITION
    assert world_q._docketing_ref(w, first[0]) == PETITION
    assert _matter(w, d) == []                                   # once: nothing is docketed twice


def test_a_petition_addressed_to_no_judge_is_not_docketed():
    w, d = _filed()
    for t in w.persons[DUKE].tenures:
        if t.kind == "hold" and getattr(t, "payload", None) and "remit_acts" in t.payload:
            t.payload = {**t.payload, "remit_acts": tuple(a for a in t.payload["remit_acts"] if a != "determine")}
    assert _matter(w, d) == [] and not world_q.docketed(w, PARTY)

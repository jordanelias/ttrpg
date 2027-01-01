"""WHOEVER GOES TO SPEAK TO SOMEBODY IN THEIR TOWN FINDS THEM (`proposals/2027-01-01-fieldwork-visit/`, sections 3 and 5; ED-IN-0630: walking inside a town is free).

On `tiny_world`: `p_low`, `p_mid` and `p_other` stand in the hearth `Hh`, which is in the town `S`; `p_high` stands in the town at large; `p_king` in `R`, in no town."""
from __future__ import annotations

import pytest

from ..data.matrix import Step, WriteClass
from ..data.verbs import VERB_TABLE
from ..harness import probes as P
from ..loop.driver import SeasonDriver, mint_token
from ..queries import world_q
from ..queries.person_q import said_of
from ..state.carriers import Act, Claim, Tenure
from ..seam import Resolution

pytestmark = pytest.mark.notice_off


def _world():
    w = P.tiny_world()
    w.persons["p_low"].ledger.append(Claim("c_held", "p_low", "Hh", "stores:grain", 8, 0, "firsthand", 37, "own"))
    return w, SeasonDriver(w)


def _tell(w, to):
    return Act(id=f"a_{to}", actor="p_low", verb="tell",
               payload={"subject": "Hh", "to": to, "said": said_of(w.persons["p_low"].ledger, "Hh", w.fixtures)})


def _told(w, pid):
    return [c for c in w.persons[pid].ledger if c.chain == ("p_low",) and c.predicate == "stores:grain"]


def test_a_caller_finds_whoever_is_elsewhere_in_the_town_and_is_heard_there():
    """The hearer, and who else is where the hearer is, hear it; who was left behind does not; the caller stands where they stood. Nobody is found outside the town."""
    w, d = _world()
    w.step = Step.RESOLVE
    for t in w.tenures:                      # one more stands with the hearer, and two stay where the caller set out from
        if t.subject == "p_other" and t.kind == "contain":
            t.until = 0
    w.add_tenure(Tenure("t_by", "p_other", "S", "contain", since=0))
    a = _tell(w, "p_high")
    ok, kinds, _ = d._admits(w, a, VERB_TABLE["tell"])
    assert ok, f"turned away with {kinds}"
    w.acts.append(a)
    out = d._fold(w, mint_token(w, WriteClass.ACTS), a, Resolution("Success", {}))
    w.log.extend(out)
    d.act_of.update({e.id: a for e in out})
    assert [world_q.event_place(w, e) for e in out] == ["S"]
    w.step = Step.WITNESS
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    assert (len(_told(w, "p_high")), len(_told(w, "p_other")), len(_told(w, "p_mid"))) == (1, 1, 0)
    assert world_q.place_of(w, "p_low") == "Hh"


@pytest.mark.parametrize("why", ["another town", "kept in custody"])
def test_a_caller_who_cannot_get_there_is_turned_away(why):
    w, d = _world()
    to = "p_king"
    if why == "kept in custody":
        to = "p_high"
        w.add_tenure(Tenure("t_held", "p_low", "off_duke", "detain", since=0))
    w.step = Step.RESOLVE
    out = d.resolve(mint_token(w, WriteClass.ACTS), [_tell(w, to)], contest_max_depth=w.fixtures.get("contest_max_depth"))
    assert [e.kind for e in out] == ["tell.refused"]


def test_force_needs_them_in_the_same_spot():
    """Only a word is carried across a town: who means to fight must stand where the other does."""
    w, _ = _world()
    assert world_q.calls_on(w, "tell", "p_low", "p_high") == "S"
    assert world_q.calls_on(w, "fight", "p_low", "p_high") is None

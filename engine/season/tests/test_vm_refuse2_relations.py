"""REFUSE/2 (v17, `12_verbs.md` W1 step 2): WHAT A FIGHT OR A STORE DECIDES IS ASKED BEFORE THE DICE. Each case reads the refusal's own clause off
`Event.observed`, beside a control that differs in one fact and is admitted."""
from __future__ import annotations

import pytest

from ..boot.realm import build_realm
from ..data.matrix import Step, WriteClass
from ..data.requires import evaluate, binding_from_act
from ..data.verbs import VERB_TABLE
from ..harness import probes as P
from ..loop.driver import SeasonDriver, mint_token
from ..queries import world_q
from ..queries.world_q import WorldReader
from ..seam.contest import Resolution
from ..state.carriers import Act, Tenure
from ._seat_at_success import challenge_at_success  # noqa: F401  (the fixture)
from .test_pc10b_challenge_record import _accept, _challenged

ORDERS = ("form_unit", "assign_troops", "disband_unit", "order_unit")


def _cell(w, act):
    """The act's own typed cell read of the world: the verdict, and the stem of the read that decided it."""
    v = evaluate(VERB_TABLE[act.verb].requires_typed, WorldReader(w, act.actor, via=act.via), binding_from_act(act))
    return v.value, str(v.observed[-1].predicate).partition(":")[0]


@pytest.fixture(scope="module")
def realm():
    w = build_realm(0)
    army = next(t for t in w.tenures if t.kind == "hold" and t.live and t.object in w.records and w.records[t.object].kind == "army")
    return w, army.subject, army.object


@pytest.mark.parametrize("verb", ORDERS)
def test_a_prisoner_commands_no_army(realm, verb):
    w, commander, army = realm
    act = Act(id=verb, actor=commander, verb=verb, payload={"subject": army})
    assert _cell(w, act)[0] is True, "CONTROL: the commander at liberty is admitted"
    held = Tenure("t_held", commander, next(iter(w.offices)), "detain", since=0)
    w.add_tenure(held)
    try:
        assert _cell(w, act) == (False, "at_liberty")
        w.step = Step.RESOLVE
        out = SeasonDriver(w)._fold(w, mint_token(w, WriteClass.ACTS), act, Resolution("Success", {}))
        assert [e.kind for e in out] == [f"{verb}.refused"]
    finally:
        held.until = w.tick


def test_forgive_asks_whether_there_is_anything_to_forgive():
    w = P.tiny_world()
    act = Act(id="f", actor="p_high", verb="forgive", payload={"subject": "p_other"})
    assert _cell(w, act) == (False, "forgivable")
    w.persons["p_high"].stance = [("p_other", -1.0, 1.0)]
    assert _cell(w, act)[0] is True


@pytest.mark.usefixtures("challenge_at_success")
def test_an_answered_challenge_is_refused_at_the_cell_and_never_fought(monkeypatch):
    monkeypatch.setattr(world_q, "holds_dispute", lambda p, referent, *read: True)      # the challenger's dispute is `test_cr87_violence_contexts.py`'s subject
    w, _d = _challenged()
    act = _accept(0)
    assert _cell(w, act)[0] is True, "CONTROL: an open challenge is admitted"
    w.records["rec:ch0"].stages = [*w.records["rec:ch0"].stages, (w.tick, "spent", "act:x", "Wounded")]
    assert _cell(w, act) == (False, "answerable")

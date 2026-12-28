"""REFUSE/2 (v17, `12_verbs.md` W1 step 2): WHAT A FIGHT OR A STORE DECIDES IS ASKED BEFORE THE DICE. Each case names the read that decided it,
beside a control that differs in one fact and is admitted."""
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
from . import test_cp_t03_09_capture as CAP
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


CASES_A_PRISONER_COMMANDS_NO_ARMY = ORDERS


def _case_a_prisoner_commands_no_army(realm, verb):
    w, commander, army = realm
    act = Act(id=verb, actor=commander, verb=verb, payload={"subject": army})
    assert _cell(w, act)[0] is True, "CONTROL: the commander at liberty is admitted"
    held = Tenure("t_held", commander, next(iter(w.offices)), "detain", since=0)
    w.add_tenure(held)
    try:
        assert _cell(w, act) == (False, "at_liberty")
        w.step = Step.RESOLVE
        out = SeasonDriver(w)._fold(w, mint_token(w, WriteClass.ACTS), act, Resolution("Success", {}))
        assert [e.kind for e in out] == [f"{verb}.refused"] and out[0].observed[-1].predicate == f"at_liberty:{commander}", out[0].observed
    finally:
        held.until = w.tick


def test_a_prisoner_commands_no_army_by_any_order(realm):
    """A commander in custody is refused every army order, and admitted at liberty."""
    failures = []
    assert CASES_A_PRISONER_COMMANDS_NO_ARMY
    for i, verb in enumerate(CASES_A_PRISONER_COMMANDS_NO_ARMY):
        try:
            _case_a_prisoner_commands_no_army(realm=realm, verb=verb)
        except (AssertionError, pytest.fail.Exception) as e:
            failures.append((f"a_prisoner_commands_no_army[{i}]", str(e)))
    assert not failures, failures


def test_forgive_asks_whether_there_is_anything_to_forgive():
    w = P.tiny_world()
    act = Act(id="f", actor="p_high", verb="forgive", payload={"subject": "p_other"})
    assert _cell(w, act) == (False, "forgivable")
    w.step = Step.RESOLVE
    out = SeasonDriver(w)._fold(w, mint_token(w, WriteClass.ACTS), act, Resolution("Failure", {}))
    assert [e.kind for e in out] == ["forgive.refused"] and out[0].observed[-1].predicate == "forgivable:p_high", out[0].observed
    w.persons["p_high"].stance = [("p_other", -1.0, 1.0)]
    assert _cell(w, act)[0] is True


@pytest.mark.usefixtures("challenge_at_success")
def test_an_answered_challenge_is_refused_before_the_fight(monkeypatch):
    monkeypatch.setattr(world_q, "holds_dispute", lambda p, referent, *read, **kw: True)      # the challenger's dispute is `test_cr87_violence_contexts.py`'s subject
    w, d = _challenged()
    act = _accept(0)
    assert _cell(w, act)[0] is True, "CONTROL: an open challenge is admitted"
    w.records["rec:ch0"].stages = [*w.records["rec:ch0"].stages, (w.tick, "spent", "act:x", "Wounded")]
    assert _cell(w, act) == (False, "answerable")
    depth, body = w.fixtures.get("contest_max_depth"), w.persons["p_low"].body
    w.step = Step.RESOLVE
    out = d.resolve(mint_token(w, WriteClass.ACTS), [act], depth)
    out += d.encounter(mint_token(w, WriteClass.ACTS), out, depth)
    assert [e.kind for e in out] == ["accept.refused"] and w.persons["p_low"].body == body, [e.kind for e in out]


def test_a_wrong_done_by_someone_since_dead_can_still_be_forgiven(monkeypatch):
    """The cell asks the effect's own question: a wrong remembered of a person no longer in the world is something to forgive."""
    w = P.tiny_world()
    monkeypatch.setattr(world_q, "holds_dispute", lambda p, referent, *read, **kw: True)
    del w.persons["p_other"]
    assert _cell(w, Act(id="f", actor="p_high", verb="forgive", payload={"subject": "p_other"}))[0] is True


def test_a_fight_already_fought_keeps_its_wounds_when_the_man_was_taken_first():
    """Two captors in one lap: the second was admitted before the first took him. His fight stands as fought; it opens no second custody."""
    w, d = CAP._world()
    w.add_tenure(Tenure("t_held", CAP.CAPTIVE, CAP.SEAT, "detain", since=0))      # taken between the declaration and the fight
    was = w.persons[CAP.CAPTIVE].body
    w.step = Step.ENCOUNTER
    out = d._fold(w, mint_token(w, WriteClass.ACTS), CAP._capture(0), Resolution("Wounded", CAP._scene(captive=CAP._state(1, 3), surrender=dict(by=CAP.CAPTIVE, turn=3, accepted=True))))
    assert w.persons[CAP.CAPTIVE].body < was and len(CAP._detains(w)) == 1, [e.kind for e in out or ()]

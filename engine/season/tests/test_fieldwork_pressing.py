"""FIELDWORK: PRESSING (ED-FI-0060; HAVE IT OUT, workplan v19). What somebody would not answer is had out with them, and they choose again (`loop/resolve.py::_press`); on the town of
`test_fieldwork_follow_up.py`."""
from __future__ import annotations

import pytest

from ..data.arrangements import ARRANGEMENTS
from ..decision.choose import FollowUp
from ..loop import resolve as R
from ..state.carriers import Act
from .test_fieldwork_follow_up import ASKER, TOLD_BY, _script, _sitting

PRESSED = FollowUp(TOLD_BY, "Hh", True)
KINDS = lambda out: [e.kind for e in out if e.kind.startswith(("interview.", "news."))]


def test_what_was_refused_may_be_pressed_once_in_a_visit_and_then_they_are_done():
    """The sitting stands on its Event; they answer again, and refuse again here; nothing more is offered of them, and nobody else may be pressed. CONTROL: nothing is pressed that was not refused."""
    hand = _script(PRESSED)
    w, d, out = _sitting(hand, says="refused")
    assert PRESSED in hand.seen[0][2] and hand.seen[0][1] == "interview.declined"
    assert KINDS(out) == ["interview.asked", "interview.declined", "interview.pressed", "interview.declined"]
    (sat,) = [e for e in out if e.kind == "interview.pressed"]
    assert sat.ending[0][:2] == ("proceeding", "pressing") and ARRANGEMENTS["pressing"]["turns"] == (8, 8)
    for _who, _heard, options in hand.seen[1:]:
        assert not any(o.press or o.who == TOLD_BY for o in options)
    told = _script()
    _sitting(told, says="tell")
    assert not any(o.press for o in told.seen[0][2])


def test_it_is_a_visits_one_press():
    """ED-FI-0060: not in an ordinary meeting, and not where the visit has had its argument."""
    plain = _script()
    _sitting(plain, says="refused", visit=False, matters=("S",))
    assert not any(o.press for _w, _h, options in plain.seen for o in options)
    argued = _script()
    _sitting(argued, says="refused", beside=[Act("a_arg", ASKER, "argue", payload={"subject": "S", "to": TOLD_BY}, day=1, form="met", scene="sc")])
    assert argued.seen and not any(o.press for o in argued.seen[0][2])


@pytest.mark.parametrize("landed, kinds", [(1.0, ["interview.pressed", "news.told"]), (-1.0, ["interview.pressed", "interview.declined"])])
def test_what_got_through_is_a_reason_to_answer(monkeypatch, landed, kinds):
    """Nobody's answer is handed in: the one pressed chooses, having refused somebody they think ill of. Only how far the sitting brought them differs."""
    real = R.sit

    def sat(w, act, **k):
        held = real(w, act, **k)
        if act.verb != "interview":
            return held
        from dataclasses import replace
        out = held["proceeding"]
        return {**held, "proceeding": replace(out, beats=(*out.beats[:-1], replace(out.beats[-1], mood=landed)))}
    monkeypatch.setattr(R, "sit", sat)
    w, d, out = _sitting(_script(PRESSED), says=None, thinks_ill=True)
    assert KINDS(out) == ["interview.asked", "interview.declined", *kinds]


@pytest.mark.parametrize("wants, pressed", [(True, True), (False, False)])
def test_somebody_nobody_plays_presses_where_it_is_worth_it_to_them(monkeypatch, wants, pressed):
    monkeypatch.setattr(R, "presses", lambda p, other, on, q, fx: wants)
    _w, _d, out = _sitting(None, says="refused")
    assert ("interview.pressed" in KINDS(out)) is pressed

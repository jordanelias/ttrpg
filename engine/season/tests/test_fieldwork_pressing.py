"""FIELDWORK: PRESSING (ED-FI-0060; HAVE IT OUT, workplan v19). What somebody would not answer is had out with them, and they choose again (`loop/resolve.py::_press`); on the town of
`test_fieldwork_follow_up.py`."""
from __future__ import annotations

from dataclasses import replace

import pytest

from ..data.arrangements import ARRANGEMENTS
from ..data.rosters import PRESS, PURSUITS
from ..decision.choose import FollowUp, presses
from ..loop import resolve as R
from ..queries.inputs import PlayHost
from ..seam.wrappers.sigma import PROCEEDING_ROLE
from ..state.carriers import Act, Proposition, Question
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
    def at_odds(w):
        w.propositions["pr"] = Proposition("pr", "OUGHT", "S", "it should stand", True, 0)
        one, other = sorted(PURSUITS)[:2]
        w.persons[ASKER].pursuits, w.persons[TOLD_BY].pursuits = {one: 0.9, other: 0.1}, {one: 0.1, other: 0.9}
    argued = _script()
    _sitting(argued, says="refused", beside=[Act("a_arg", ASKER, "argue", payload={"subject": "pr", "to": TOLD_BY}, day=1, form="met", scene="sc")], on_world=at_odds)
    assert argued.seen and not any(o.press for o in argued.seen[0][2])


def _sat(monkeypatch, moved):
    """Every sitting is held as it is, and then the one pressed stands `moved` of the whole scale from where they began; whoever else decides there stands the other way."""
    real = R.sit

    def sat(w, act, **k):
        held = real(w, act, **k)
        out, began = held["proceeding"], dict(held["starts"])
        at = lambda x: began[x] + (moved if x == TOLD_BY else -moved) * w.fixtures.get("mood_scale")
        return {**held, "proceeding": replace(out, state=replace(out.state, tracks=tuple((x, at(x)) for x, _ in out.state.tracks)))}
    monkeypatch.setattr(R, "sit", sat)
    monkeypatch.setattr(R, "_proceeding_ending", lambda resolution: ())          # the planted track is not the beats' sum, which the writing of a sitting rightly refuses


@pytest.mark.parametrize("moved, dislike, told", [(1.0, 0.5, True), (0.0, 0.5, False), (-1.0, 0.5, False), (1.0, 4, False)])
def test_what_got_through_is_one_reason_among_theirs(monkeypatch, moved, dislike, told):
    """Nobody's answer is handed in: the one pressed chooses, having refused somebody they think ill of. Being brought round carries a coolness and not a dislike; a sitting that moved nobody is no reason at all."""
    _sat(monkeypatch, moved)
    _w, _d, out = _sitting(_script(PRESSED), says=None, thinks_ill=dislike)
    assert KINDS(out)[:3] == ["interview.asked", "interview.declined", "interview.pressed"] and (KINDS(out)[-1] == "news.told") is told


def test_one_who_is_gone_by_then_is_not_pressed():
    """They have died since they were asked: nothing is held, and the player may still go on. CONTROL: `test_what_was_refused_may_be_pressed...`."""
    def hand(p, asked, heard, options):
        hand.times += 1
        if hand.times == 1:
            hand.w.persons.pop(TOLD_BY)
            return PRESSED
        return None
    hand.times = 0
    _w, _d, out = _sitting(hand, says="refused", on_world=lambda w: setattr(hand, "w", w))
    assert hand.times >= 1 and "interview.pressed" not in KINDS(out)


def test_a_matter_is_pressed_once_a_season():
    shut = _script()
    _sitting(shut, says="refused", before={(PRESS, TOLD_BY, "Hh")})
    assert not any(o.press for o in shut.seen[0][2])


def test_a_player_argues_their_own_side():
    """Whoever plays either side is asked each turn of it, by the season's host."""
    turns = []

    def turn(view):
        turns.append(view.mover)
        return None
    host = PlayHost(frozenset({ASKER}), deciders={PROCEEDING_ROLE: turn})
    _sitting(_script(PRESSED), says="refused", host=host)
    assert turns and set(turns) == {ASKER}


@pytest.mark.parametrize("liking, pressed", [(0, True), (25, False)])
def test_whether_it_is_worth_it_to_them(liking, pressed):
    """`presses` itself: what they want to know against their liking for the one who would not say. Liking them as much as anybody can be liked, they let it be."""
    w, _d, _out = _sitting(None, says="tell")
    p = w.persons[ASKER]
    if liking:
        p.stance.append((TOLD_BY, 1, liking))
    q = Question("q_w", "claim_landed", (TOLD_BY,), None, classes=((TOLD_BY, "Person"),), occasions=((TOLD_BY, "lead"),))
    assert presses(p, TOLD_BY, "Hh", q, w.fixtures) is pressed


@pytest.mark.parametrize("wants, pressed", [(True, True), (False, False)])
def test_somebody_nobody_plays_presses_where_it_is_worth_it_to_them(monkeypatch, wants, pressed):
    monkeypatch.setattr(R, "presses", lambda p, other, on, q, fx: wants)
    _w, _d, out = _sitting(None, says="refused")
    assert ("interview.pressed" in KINDS(out)) is pressed

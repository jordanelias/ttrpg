"""FIELDWORK, HAVE IT OUT (workplan v19 part 11): an offer somebody turned down is had out with them on a visit, and they answer it again (`loop/resolve.py::_offer_again`). On the paper of
`test_v19_decline.py`, where `test_a_paper_read_by_post_is_refused_by_letter_and_closed_for_both` is the control: with nothing had out, the no closes it for both, whatever word comes later."""
from __future__ import annotations

from dataclasses import replace

import pytest

from ..boot.realm import build_realm
from ..data.matrix import Step, WriteClass
from ..data.rosters import FACTION_BY_PROP, PRESS
from ..decision.choose import FollowUp, on_second_thoughts
from ..loop import resolve as R
from ..loop.driver import mint_token
from ..queries import world_q
from ..queries.world_q import covenant_in_force, loath_to_take_up, offers_turned_down
from ..state.carriers import Act, Scene
from ..state.ids import draw_factory
from .test_fieldwork_follow_up import _script
from .test_in12_covenant import DUKE, OTHER, _draw, _utter, _world, give_at_success  # noqa: F401

pytestmark = pytest.mark.usefixtures("give_at_success")
PAPER = "rec:cv_c"
HAD_OUT = FollowUp(OTHER, PAPER, True)


def _fold(w, d, acts, **scenes):
    w.step, w.frozen = Step.RESOLVE, False
    out = d.resolve(mint_token(w, WriteClass.ACTS), acts, contest_max_depth=w.fixtures.get("contest_max_depth"), **scenes)
    w.log.extend(out)
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    return out


def _turned_down():
    """The Duke's offer, made and turned down, and the Duke has heard so."""
    w, d = _world()
    terms = _utter(w, d)
    assert _draw(w, d, terms) == ["covenant.offered"]
    assert _fold(w, d, [Act("no", OTHER, "evade / defy", payload={"subject": PAPER})])[0].kind == "terms.declined"
    return w, d, terms


def _visit(w, d, hand, reply=None):
    """The Duke goes round the town and asks OTHER something; `hand` is the Duke's, `reply` OTHER's."""
    a = Act("a_ask", DUKE, "interview", payload={"subject": OTHER, "on": OTHER}, day=1, form="met", scene="sc")
    d.day, d._follow, d._reply = 1, lambda pid: hand if pid == DUKE else None, reply
    out = _fold(w, d, [a], scenes={"sc": Scene("sc", DUKE, [a], day=1, visit=True)})
    kinds = [e.kind for e in out]
    return out, kinds[kinds.index("interview.pressed"):] if "interview.pressed" in kinds else None


def _moves(monkeypatch, moved):
    """Every sitting is held as it is, and then OTHER stands `moved` of the whole scale from where they began."""
    real = R.sit

    def sat(w, act, **k):
        held = real(w, act, **k)
        out, began = held["proceeding"], dict(held["starts"])
        return {**held, "proceeding": replace(out, state=replace(out.state, tracks=tuple((x, began[x] + (moved * w.fixtures.get("mood_scale") if x == OTHER else 0.0)) for x, _ in out.state.tracks)))}
    monkeypatch.setattr(R, "sit", sat)
    monkeypatch.setattr(R, "_proceeding_ending", lambda resolution: ())          # the planted track is not the beats' sum, which the writing of a sitting rightly refuses


@pytest.mark.parametrize("moved, took_it", [(1.0, True), (-1.0, False)])
def test_an_offer_turned_down_is_had_out_and_answered_again(monkeypatch, moved, took_it):
    """Brought round, they give their word, and the paper they had turned down binds them both; otherwise it is turned down once more, and binds nobody. Whoever had it out hears which."""
    w, d, terms = _turned_down()
    _moves(monkeypatch, moved)
    hand = _script(HAD_OUT)
    _out, after = _visit(w, d, hand)
    assert after[1] == ("commitment.made" if took_it else "terms.declined")
    assert covenant_in_force(w, PAPER) is took_it
    assert any(t.kind == "commit" and t.live and t.object == terms for t in w.persons[OTHER].tenures) is took_it
    assert [heard for _who, heard, _options in hand.seen[1:]] in ([], [after[1]])
    assert (DUKE in d._realised) and (PRESS, OTHER, PAPER) in d._realised[DUKE]


def test_it_is_offered_once_a_season_and_only_where_they_have_heard_the_no():
    for unheard, had in ((False, False), (True, False), (False, True)):
        w, d, _terms = _turned_down()
        if unheard:
            w.persons[DUKE].ledger[:] = [c for c in w.persons[DUKE].ledger if c.predicate != "terms.declined"]
        if had:
            d._realised.setdefault(DUKE, set()).add((PRESS, OTHER, PAPER))
        hand = _script()
        _visit(w, d, hand)
        assert any(HAD_OUT in options for _who, _heard, options in hand.seen) is not (unheard or had)      # with nothing else to go on to, the hand is not asked at all


def test_a_played_person_answers_it_themselves(monkeypatch):
    """Nothing got through, and they take it up all the same, for it is theirs to say."""
    w, d, _terms = _turned_down()
    _moves(monkeypatch, -1.0)
    shown = []

    def reply(p, asked, options):
        shown.append(options)
        return options[0] if getattr(options[0], "verb", "") == "commit" else options[-1]
    _out, after = _visit(w, d, _script(HAD_OUT), reply)
    assert [x.verb for x in shown[-1]] == ["commit", "evade / defy"] and after[1] == "commitment.made"


@pytest.mark.parametrize("wants", [True, False])
def test_somebody_nobody_plays_has_it_out_where_it_is_worth_it_to_them(monkeypatch, wants):
    w, d, terms = _turned_down()
    monkeypatch.setattr(R, "presses", lambda p, other, on, q, fx, offer=None: wants and offer == terms)
    _out, after = _visit(w, d, None)
    assert (after is not None) is wants


def test_to_leave_ones_house_takes_more_than_to_take_up_a_bargain():
    """In the realm: what somebody would give up by swearing to another house is what a friend is worth and more; a bargain that asks for no such thing costs nothing. Half brought round is enough for the one and not for the other."""
    w = build_realm(0)
    checked = 0
    for p in (p for p in w.persons.values() if not p.is_cohort and world_q.own_factions(w, p)):
        house = next((h for h in sorted(FACTION_BY_PROP) if h not in world_q.own_factions(w, p) and not world_q.may_take_up(w, p, h)), None)
        if house is None:
            continue
        checked += 1
        assert loath_to_take_up(w, p, house) >= 2.0 and loath_to_take_up(w, p, "goal_crown_peninsular_sovereignty") == 0.0
    assert checked >= 10
    w, _d, terms = _turned_down()
    fx, draw = w.fixtures.sweep("choice_temperature", 0.0), draw_factory(w.world_seed, lambda: 0)
    says = lambda loath, landed: on_second_thoughts(w.persons[OTHER], DUKE, PAPER, terms, loath, fx, draw, landed=landed).verb
    assert (says(0.0, 0.5), says(2.5, 0.5), says(2.5, 1.0)) == ("commit", "evade / defy", "commit")
    assert offers_turned_down(w, w.persons[DUKE]) == ((OTHER, PAPER, terms),) and offers_turned_down(w, w.persons[OTHER]) == ()

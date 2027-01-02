"""FIELDWORK, HAVE IT OUT (workplan v19 part 11): an offer somebody turned down is had out with them on a visit, and they answer it again (`loop/resolve.py::_offer_again`). On the paper of
`test_v19_decline.py`, where `test_a_paper_read_by_post_is_refused_by_letter_and_closed_for_both` is the control: with nothing had out, the no closes it for both, whatever word comes later."""
from __future__ import annotations

from dataclasses import replace

import pytest

from ..data.matrix import Step, WriteClass
from ..data.rosters import FACTION_BY_PROP, PRESS, PURSUITS
from ..data.verbs import align
from ..decision.choose import FollowUp, on_second_thoughts
from ..loop import resolve as R
from ..loop.driver import mint_token
from ..queries.person_q import content_said, content_value, terms_worth
from ..queries.world_q import covenant_in_force, offer_named, offers_turned_down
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
    """Brought round, they give their word, and the paper they had turned down binds them both; otherwise it is turned down once more, and binds nobody. Whoever had it out knows which."""
    w, d, terms = _turned_down()
    _moves(monkeypatch, moved)
    hand = _script(HAD_OUT)
    _out, after = _visit(w, d, hand)
    assert after[1] == ("commitment.made" if took_it else "terms.declined")
    assert covenant_in_force(w, PAPER) is took_it
    assert any(t.kind == "commit" and t.live and t.object == terms for t in w.persons[OTHER].tenures) is took_it
    assert any(c.predicate == after[1] and c.when == w.tick and c.subject in (terms, PAPER, OTHER) for c in w.persons[DUKE].ledger)
    assert (PRESS, OTHER, PAPER) in d._realised[DUKE]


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


@pytest.mark.parametrize("liking, has_it_out", [(0, True), (25, False)])
def test_somebody_nobody_plays_has_it_out_where_it_is_worth_it_to_them(liking, has_it_out):
    """The Duke wants what was offered more than they mind asking twice; liking OTHER as much as anybody can be liked, they let it be."""
    w, d, terms = _turned_down()
    duke = w.persons[DUKE]
    duke.pursuits = {max(PURSUITS, key=lambda ax: align("covenant", ax)): 1.0}
    if liking:
        duke.stance.append((OTHER, 1, liking))
    _out, after = _visit(w, d, None)
    assert (after is not None) is has_it_out


def test_what_it_gives_and_asks_still_counts():
    """The same terms, offered as a lease and as a pledge that asks nothing, to somebody brought a little of the way round: what each is worth to them is what it was when it first came. A house is sworn to before its maker."""
    w, _d, terms = _turned_down()
    p, fx, draw = w.persons[OTHER], w.fixtures.sweep("choice_temperature", 0.0), draw_factory(w.world_seed, lambda: 0)
    offer = offer_named(w, PAPER, DUKE, OTHER)

    def turns_at(form):
        """How far round they must be brought before they say yes to it."""
        for c in [c for c in p.ledger if c.subject == PAPER and (content_said(c) or {}).get("terms")]:
            c.value = content_value({**content_said(c), "form": form})
        return next((n / 20 for n in range(-20, 21) if on_second_thoughts(p, offer, terms, fx, draw, landed=n / 20).verb == "commit"), 2.0)
    worth = {form: terms_worth(p, {"form": form, "terms": terms, "to": [OTHER]}, offer[2], DUKE, fx) for form in ("farm", "homage")}
    dear, cheap = sorted(worth, key=worth.get)
    assert worth[dear] < worth[cheap] and turns_at(dear) > turns_at(cheap), (worth, turns_at(dear), turns_at(cheap))
    house = on_second_thoughts(p, offer, min(FACTION_BY_PROP), fx, draw, pick=lambda options: options[0])
    assert (house.verb, house.operands["to"]) == ("commit", DUKE)


def test_a_word_given_when_pressed_is_a_word_and_broken_wrongs_whoever_it_was_given():
    w, d, terms = _turned_down()
    _visit(w, d, _script(HAD_OUT), lambda p, asked, options: options[0])
    assert covenant_in_force(w, PAPER)
    w.tick += 1
    word = next(t for t in w.persons[OTHER].tenures if t.kind == "commit" and t.live and t.object == terms)
    out = _fold(w, d, [Act("goes_back", OTHER, "release", payload={"subject": terms})])
    assert not word.live and not covenant_in_force(w, PAPER), [e.kind for e in out]
    assert any(c.predicate == "commitment.ended" and c.touched == DUKE for c in w.persons[DUKE].ledger)


def test_one_sent_again_since_is_the_one_that_stands():
    """The Duke has sent OTHER a newer paper on the same terms: the old one is not gone back to."""
    w, d, terms = _turned_down()
    assert offers_turned_down(w, w.persons[DUKE]) == ((OTHER, PAPER, terms),) and offers_turned_down(w, w.persons[OTHER]) == ()
    w.tick += 1
    made = w.acts.get("cv_c")
    assert _fold(w, d, [Act("cv_d", DUKE, "covenant", via=made.via, payload=dict(made.payload), form="wrote")])[0].kind == "covenant.offered"
    assert offers_turned_down(w, w.persons[DUKE]) == ()

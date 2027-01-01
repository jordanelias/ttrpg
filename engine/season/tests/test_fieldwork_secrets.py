"""FIELDWORK: WHAT SOMEBODY STANDS TO LOSE BY TELLING (`queries/person_q.py::telling_costs`), and what is held against whoever tells. On the town of `test_fieldwork_follow_up.py`."""
from __future__ import annotations

import pytest

from ..data.rosters import HARM_GRADES, OWN_WORTH
from ..decision.choose import what_they_answer
from ..epistemic import _heads_hurt
from ..gaps import Forbidden
from ..queries.person_q import gives_away, regard, said_of, telling_costs
from ..state.carriers import Claim, Tenure
from ..state.ids import draw_factory
from .test_fieldwork_calls_on import _town

pytestmark = pytest.mark.notice_off

ASKER, TOLD_BY, FRIEND, STRANGER = "p_high", "p_low", "p_a", "p_b"
WRONG = "record.forged"


def _knowing(of, circle="own", mine=False):
    """TOLD_BY, a friend of FRIEND, holds one claim: that `of` forged a paper. `(world, the driver, TOLD_BY)`."""
    w, d = _town()
    p = w.persons[TOLD_BY]
    p.ledger[:] = [Claim("c_wrong", TOLD_BY, of, WRONG, True, 0, "firsthand" if circle == "own" else "told_by", 90, circle, doer=of, chain=() if circle == "own" else (circle[0],))]
    p.ledger += [Claim(f"c_is_{x}", TOLD_BY, x, "exists:Person", 1, 0, "firsthand", 90, "own") for x in (FRIEND, STRANGER)]
    w.add_tenure(Tenure("t_friend", TOLD_BY, FRIEND, "tie", since=0))
    return w, d, p


def _cost(of, hearer=ASKER, **more):
    w, _d, p = _knowing(of, **more)
    return telling_costs(p, hearer, said_of(p.ledger, of, w.fixtures, p))


def test_what_telling_costs_is_how_dear_whoever_it_gives_away_is():
    """Their own wrong most, a friend's next, a stranger's nothing; a stranger's told them in confidence costs what a friend's does. CONTROL: nobody is given away to themself, nor a confidence to one who shares it."""
    assert _cost(TOLD_BY) == OWN_WORTH["self"] > _cost(FRIEND) == OWN_WORTH["friend"] > _cost(STRANGER) == 0
    circle = ("p_mid", TOLD_BY)
    assert _cost(STRANGER, circle=circle) == OWN_WORTH["friend"]
    assert _cost(FRIEND, hearer=FRIEND) == 0 and _cost(STRANGER, hearer="p_mid", circle=circle) == 0
    w, _d, p = _knowing(STRANGER, circle=circle)
    assert gives_away(p, ASKER, said_of(p.ledger, STRANGER, w.fixtures, p)) == {"wrong": STRANGER, "confidence": "p_mid"}


def _told(of, landed=None, weigh=1.0, n=60):
    """In how many of `n` askings TOLD_BY tells the truth of it."""
    w, _d, p = _knowing(of)
    fx = w.fixtures.sweep("secret_weighs", weigh)
    return sum(getattr(what_they_answer(p, ASKER, of, fx, draw_factory(k, lambda: 0), landed=landed), "verb", None) == "tell" for k in range(n)) / n


def _offers(of, weigh=1.0, asker=ASKER, more=(), **how):
    """What TOLD_BY could say of it: each telling's predicate, and the word for an answer that tells nothing."""
    w, _d, p = _knowing(of, **how)
    p.ledger += more
    got = []
    what_they_answer(p, asker, of, w.fixtures.sweep("secret_weighs", weigh), draw_factory(0, lambda: 0), pick=lambda options: got.extend(options))
    return [o if isinstance(o, str) else o.operands["said"].predicate for o in got]


def test_a_secret_is_kept_and_a_trifle_told():
    """CONTROL: at `secret_weighs` 0 a friend's wrong is told as a stranger's is."""
    assert _told(STRANGER) > 0.5 > 0.1 > _told(FRIEND)
    assert _told(FRIEND, landed=0.9) > 0.9 > 0.1 > _told(TOLD_BY, landed=0.9), "argument gives up a friend before oneself"
    assert abs(_told(FRIEND, weigh=0.0) - _told(STRANGER, weigh=0.0)) < 0.15 and "unknown" not in _offers(FRIEND, weigh=0.0)


def _answered(of, says, asker=ASKER, circle="own"):
    """TOLD_BY is asked and answers by `says`; the sitting's Events, witnessed by `of`, who stands by."""
    from ..data.matrix import Step, WriteClass
    from ..loop.driver import mint_token
    from ..state.carriers import Act
    w, d, _p = _knowing(of, circle=circle)
    for t in w.tenures:
        if t.kind == "contain" and t.subject == of:
            t.until = 0
    w.add_tenure(Tenure("t_by", of, "Hh", "contain", since=0))
    d.day, d._reply = 1, lambda p, asked, options: next(o for o in options if getattr(o, "verb", o) == says)
    a = Act("a_ask", asker, "interview", payload={"subject": TOLD_BY, "on": of}, day=1, form="met")
    out = d.resolve(mint_token(w, WriteClass.ACTS), [a], contest_max_depth=w.fixtures.get("contest_max_depth"))
    w.log.extend(out)
    w.step = Step.WITNESS
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    return w, [e.kind for e in out]


def test_whoever_is_given_away_holds_it_against_whoever_told():
    """Where it comes to their ears: here they stand by. CONTROL: a refusal, and a word that they know nothing of it, are held against nobody, and the second is no refusal to the one who asked."""
    w, kinds = _answered(FRIEND, "tell")
    assert kinds == ["interview.asked", "news.told", "wrong.told"]
    (told,) = [e for e in w.log if e.kind == "wrong.told"]
    assert not _heads_hurt(w, told, set()), "no house is written to about it"
    assert regard(w.persons[FRIEND], TOLD_BY, w.fixtures) == pytest.approx(-HARM_GRADES["wrong.told"] * OWN_WORTH["self"])
    for says, kind in (("refused", "interview.declined"), ("unknown", "interview.unknown")):
        w, kinds = _answered(FRIEND, says)
        assert kinds == ["interview.asked", kind] and regard(w.persons[FRIEND], TOLD_BY, w.fixtures) == 0


def test_a_broken_confidence_is_held_against_whoever_broke_it():
    """What FRIEND did, told TOLD_BY in confidence by `p_mid`, who stands by as it is passed on."""
    from ..queries.person_q import harm_deeds
    w, kinds = _answered(FRIEND, "tell", circle=("p_mid", TOLD_BY))
    assert kinds == ["interview.asked", "news.told", "confidence.broken", "wrong.told"]
    assert [d[:2] for d in harm_deeds(w.persons["p_mid"], TOLD_BY)] == [("confidence.broken", "p_mid"), ("wrong.told", FRIEND)]


NEWER = Claim("c_new", TOLD_BY, FRIEND, "tenure.opened", True, 5, "firsthand", 90, "own")


def test_a_wrong_comes_to_mind_behind_newer_news():
    """Asked about FRIEND, TOLD_BY would pass on the newest thing; what they know FRIEND did is theirs to tell or keep as well, once aloud and once in confidence. CONTROL: what the one who asks told them of is no secret
    from them: nothing is kept, and nobody given away."""
    got = _offers(FRIEND, more=[NEWER])
    assert set(got) == {"tenure.opened", WRONG, "unknown", "refused"} and got.count(WRONG) <= 2
    w, _d, p = _knowing(FRIEND, circle=(ASKER, TOLD_BY))
    assert _offers(FRIEND, circle=(ASKER, TOLD_BY), more=[NEWER]).count("unknown") == 0
    assert gives_away(p, ASKER, said_of(p.ledger, FRIEND, w.fixtures, p)) == {}


def test_one_who_confided_their_own_wrong_is_wronged_once():
    w, _d, p = _knowing(FRIEND, circle=(FRIEND, TOLD_BY))
    assert gives_away(p, ASKER, said_of(p.ledger, FRIEND, w.fixtures, p)) == {"confidence": FRIEND}


def test_what_was_done_to_a_place_is_nobodys_secret():
    """TOLD_BY lives in `Hh`, which was laid waste: a claim about the place, and not of anybody's hand."""
    w, _d, p = _knowing("Hh")
    p.ledger[0] = Claim("c_waste", TOLD_BY, "Hh", "site.ravaged", True, 0, "firsthand", 90, "own", touched="Hh")
    assert telling_costs(p, ASKER, said_of(p.ledger, "Hh", w.fixtures, p)) == 0


def test_argument_is_for_what_is_held_back_and_not_for_something_else():
    """Brought most of the way round, they give FRIEND up, and not the newer news they could have offered instead. CONTROL: unpressed they never do."""
    w, _d, p = _knowing(FRIEND)
    p.ledger.append(NEWER)
    gave = lambda landed: sum(WRONG == getattr(getattr(x, "operands", {}).get("said"), "predicate", None) for k in range(40)
                              if not isinstance(x := what_they_answer(p, ASKER, FRIEND, w.fixtures, draw_factory(k, lambda: 0), landed=landed), str))
    assert gave(None) == 0 and gave(1.0) >= 36


def test_an_answer_that_is_none_of_theirs_is_refused():
    w, _d, p = _knowing(FRIEND)
    with pytest.raises(Forbidden, match="none offered"):
        what_they_answer(p, ASKER, FRIEND, w.fixtures, draw_factory(0, lambda: 0), pick=lambda options: "perhaps")

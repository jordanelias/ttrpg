"""ED-FA-0172 -- people like, fear and respect one another apart, and fear gets less, and later, than liking or respect.

Game state: the rulers and officers of the shipped realm, each judging from their own ledger what a deed they hear of shows, and answering an order."""
from __future__ import annotations

import copy

import pytest

from ..boot.realm import build_realm
from ..data.requires import ISSUER_SEAT_KEY
from ..decision import choose as CH
from ..queries import person_q, world_q
from ..state.carriers import GRUDGED, PUT_OFF, Candidate, Claim, Question

DUKE_SEAT = "off_duke_varfell"


@pytest.fixture(scope="module")
def realm():
    return build_realm(0)


def _sitter(w, seat):
    return next(t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == seat and t.subject in w.persons)


def _officer(w):
    """Somebody the Duke may dismiss."""
    duke = _sitter(w, DUKE_SEAT)
    return duke, next(p for i, p in sorted(w.persons.items()) if i != duke and not p.is_cohort and (DUKE_SEAT, "post") in world_q.seats_over_person(w, p) and person_q.thought_to_hold(p, DUKE_SEAT) == duke)


def _hears(p, *deeds):
    """`p`, having heard each `(kind, doer, whom it was done to)`."""
    q = copy.deepcopy(p)
    when = max((c.when for c in q.ledger), default=0)
    q.ledger = [*q.ledger, *(Claim(f"c_heard_{n}", q.id, doer, kind, True, when, "told_by", 90, "own", lap=n, chain=("p_teller",), touched=whom) for n, (kind, doer, whom) in enumerate(deeds))]
    return q


def test_what_one_fears_is_what_they_could_take_and_have_been_known_to(realm):
    w = realm
    duke, p = _officer(w)
    over = world_q.seats_over_person(w, p)
    fear = lambda q, fx=w.fixtures, o=over: person_q.fear(q, duke, fx, o)
    before = fear(p)
    assert before.of == "post" and before.worth > 0
    assert fear(_hears(p, ("tenure.revoked", duke, "p_other"))).worth > before.worth                       # he has dismissed somebody
    assert fear(_hears(p, ("revocation.resisted", duke, "p_other"))).worth < before.worth                  # and somebody has held out against him
    assert fear(_hears(p, ("site.built", duke, None))).worth == before.worth                                # what has nothing to do with it does not frighten
    bold = copy.deepcopy(p)
    bold.attributes = {**bold.attributes, "attr.spirit.will": 7}
    meek = copy.deepcopy(p)
    meek.attributes = {**meek.attributes, "attr.spirit.will": 1}
    assert fear(bold).worth < fear(meek).worth and fear(bold, w.fixtures.sweep("dread_gain", 0.0)).worth == fear(meek, w.fixtures.sweep("dread_gain", 0.0)).worth
    gone = _hears(p)
    gone.ledger.append(Claim("c_dead", p.id, duke, "exists:Person", False, max(c.when for c in gone.ledger) + 1, "told_by", 90, "own", lap=0, chain=("p_teller",)))
    assert person_q.believed_dead(gone, duke, w.fixtures) and fear(gone).worth == 0.0
    assert person_q.regard(gone, duke, w.fixtures) == person_q.regard(p, duke, w.fixtures)                 # CONTROL: to be thought dead moves fear alone


def test_one_deed_is_thought_the_better_of_by_some_and_the_worse_of_by_others(realm):
    w = realm
    duke, p = _officer(w)
    moved = {}
    for name in ("justice", "wealth"):
        q = copy.deepcopy(p)
        q.pursuits = {name: 0.3}
        moved[name] = person_q.respect(_hears(q, ("tenure.revoked", duke, "p_other")), duke).shown - person_q.respect(q, duke).shown, person_q.projected_axes(q)["deontological_instrumental"]
    lo, hi = sorted(moved.values(), key=lambda v: v[1])
    assert lo[1] < 0 < hi[1] and lo[0] < 0 < hi[0], moved
    worse = _hears(p, *(("record.forged", "p_forger", f"p_{n}") for n in range(3)))
    assert sum(person_q.respect(p, "p_forger")) == 0 > sum(person_q.respect(worse, "p_forger"))               # contempt for somebody of no place
    assert person_q.respect(_hears(p, ("requisition.taken", duke, p.id)), duke) == person_q.respect(p, duke)   # a harm to oneself is weighed in liking alone


def _answers(w, p, weighed):
    """What `p` does with one order, of the answers they have, at the scores the rule gives them: first when it comes, then when it can wait no longer."""
    order = "rec:order"
    q = copy.deepcopy(p)
    q.ledger = [*q.ledger, Claim("c_order", q.id, order, "order.given", True, max(c.when for c in q.ledger), "firsthand", 100, "own")]
    asked = Question("q:order", "need", (order,), order, occasions=((order, "writ"),))
    memo = CH.deliberation_memo(q, w.fixtures)
    memo["order", order] = {"deed": 0.0, "trouble": 0.0, "liking": 0.0, "owed": 0.0, "respect": 0.0, "fear": 0.0, "why": {"fear": "post", "duty": "oath", "respect": "deeds"}, **weighed}
    cands = [Candidate(v, order, {ISSUER_SEAT_KEY: DUKE_SEAT}) for v in sorted(CH.ANSWER_VERBS)]
    score = lambda c: CH.score_total(CH.score_terms(q, c, w.fixtures, memo, None, asked))
    name = lambda c: "refuses" if c.verb in person_q.REFUSING_ANSWERS else "puts it off" if c.operands.get(PUT_OFF) == GRUDGED else "does it"
    return tuple(name(max(among, key=score)) for among in ([*cands, *CH.may_put_off(q, cands, w.fixtures, memo, asked)], cands))


@pytest.mark.parametrize("weighed, first, last", [
    ({"liking": 3.0, "trouble": -1.0}, "does it", "does it"),
    ({"respect": 3.0, "trouble": -1.0}, "does it", "does it"),
    ({"fear": 3.0, "trouble": -1.0}, "puts it off", "does it"),
    ({"trouble": -1.0}, "refuses", "refuses"),
    ({"fear": 3.0, "trouble": -1.0, "liking": -3.0}, "puts it off", "refuses"),
    ({"fear": 1.0, "trouble": -1.0, "liking": -5.0}, "refuses", "refuses"),
])
def test_three_lords_alike_but_for_the_feeling_get_different_answers(realm, weighed, first, last):
    """The same order from a lord who is liked, respected, feared, or none of these; then from one both hated and feared."""
    assert _answers(realm, _officer(realm)[1], weighed) == (first, last)


def test_the_record_names_what_lay_behind_an_answer(realm):
    """A liking with nothing known behind it is named only where nothing else spoke: what was owed, feared or respected is said first; and a liking that rests on a deed says so."""
    w, order = realm, "rec:order"
    duke, p = _officer(w)
    q = _with(p, Claim("c_order", p.id, order, "order.given", True, max(c.when for c in p.ledger), "firsthand", 100, "own"))
    asked = Question("q:order", "need", (order,), order, occasions=((order, "writ"),))
    yes = Candidate(CH.OBEYING, order, {ISSUER_SEAT_KEY: DUKE_SEAT})

    def reasons(**weighed):
        memo = CH.deliberation_memo(q, w.fixtures)
        memo["order", order] = {"deed": 0.0, "trouble": 0.0, "liking": 0.0, "owed": 0.0, "respect": 0.0, "fear": 0.0, "why": {"fear": "post", "duty": "oath", "respect": "deeds"}, **weighed}
        return CH.spoken_for(q, yes, CH.score_terms(q, yes, w.fixtures, memo, None, asked), asked, w.fixtures, memo)
    assert reasons(liking=5.0) == ["stance:house", "occasion:writ"]                                           # what the Duke has done for their house
    q.stance = [(duke, 3, 3)]
    assert reasons(liking=5.0) == ["stance", "occasion:writ"]                                                 # an old liking, and nothing behind it
    assert reasons(liking=5.0, owed=3.0) == ["duty:oath", "occasion:writ"]
    assert reasons(liking=5.0, fear=1.0) == ["fear:post", "occasion:writ"]


def test_an_order_not_yet_answered_is_not_forgotten(realm):
    """In a full memory an order somebody has put off outlasts an idle word of the same day, until they answer it."""
    w = realm
    _duke, p = _officer(w)
    when = max(c.when for c in p.ledger)
    paper = Claim("c_paper", p.id, "rec:order", "content:dispensation", (("to", (p.id,)), ("order", "mend")), when, "told_by", 90, "own")
    word, idle = (Claim(f"c_{k}", p.id, x, k, True, when, "told_by", 90, "own", chain=("p_teller",)) for x, k in (("rec:order", "compliance.deferred"), ("p_elsewhere", "news.told")))
    rank = lambda *more: person_q.held_longer(_with(p, paper, word, idle, *more), frozenset(), when + 1)
    assert rank()(paper) == rank()(word) > rank()(idle)
    done = Claim("c_done", p.id, "rec:order", "compliance.given", True, when, "firsthand", 100, "own", doer=p.id)
    assert rank(done)(paper) == rank()(idle)


def _with(p, *claims):
    q = copy.deepcopy(p)
    q.ledger = [*q.ledger, *claims]
    return q

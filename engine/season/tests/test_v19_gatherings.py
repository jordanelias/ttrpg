"""v19 GATHERINGS (S3): the card a trouble calls. MATTER is run on a hand-changed world and, for the hearing, WITNESS; no season is run."""
from __future__ import annotations

from ..boot.realm import build_realm
from ..data.days import stretch_days
from ..data.matrix import Step, WriteClass
from ..loop.driver import SeasonDriver, mint_token
from ..queries import world_q as W
from ..state.carriers import Act, Scene
from .test_march import _fold_one
from ._seat_at_success import seat_at_success  # noqa: F401  (the fixture: these tests are about the card, not the claim's draw)

FIRST, NEXT = "off_princess", "off_heir"      # two of the King's chairs, on one rung


def _do(w, verb, who, **how):
    for e in _fold_one(w, Act(f"a_{verb}_{w.tick}_{len(w.acts)}", who, verb, **how)):
        w.log.append(e)


def _lay_down(w, seat) -> str:
    """The holder of `seat` gives it up, by their own act."""
    who = W.hold_force(w, seat).subject
    _do(w, "release", who, payload={"subject": seat})
    return who


def _fill(w, seat, who):
    """The King gives `seat` to `who`."""
    king = "off_king"
    _do(w, "confer", W.hold_force(w, king).subject, via=king, payload={"subject": seat, "to": who})
    assert W.hold_force(w, seat) is not None and W.hold_force(w, seat).subject == who, "premise: the chair was filled"


def _matter(w, d) -> list:
    """One MATTER barrier: what it hands to WITNESS."""
    d.day, _ = stretch_days(w.fixtures, 0)
    out = d.matter(mint_token(w, WriteClass.MATTER))
    w.tick += 1
    return out


def _told(out) -> list:
    return [e for e in out if e.kind == "card.called"]


def test_a_trouble_is_told_once_one_at_a_time_in_a_place_and_again_only_after_it_has_ended(seat_at_success):
    w = build_realm(0)
    d = SeasonDriver(w)
    assert not W.open_cards(w), "premise: nothing told yet"
    _lay_down(w, FIRST)
    other = _lay_down(w, NEXT)
    place = w.offices[FIRST].rung
    assert w.offices[NEXT].rung == place, "premise: both chairs stand in one place"
    (first,) = _told(_matter(w, d))
    (card,) = W.open_cards(w)
    assert (card.kind, card.place, card.sides, card.event) == ("empty_chair", place, (FIRST,), first.id), "the longer standing of the two is told"
    assert first.causes == [next(t for t in W.every_trouble(w, kinds={"empty_chair"}) if t.sides == (FIRST,)).opened]
    assert not _told(_matter(w, d)), "it is told once, and the other waits while it is open"
    _fill(w, FIRST, other)
    assert not W.open_cards(w), "a filled chair's card is open no longer"
    (second,) = _told(_matter(w, d))
    assert [c.sides for c in W.open_cards(w)] == [(NEXT,)] and second.id != first.id
    _fill(w, NEXT, other)
    _lay_down(w, FIRST)
    (third,) = _told(_matter(w, d))
    assert third.observed[0].value == (FIRST,) and third.causes != first.causes, "a chair emptied again is a new trouble"


def test_the_card_is_news_that_people_come_to_hold():
    w = build_realm(0)
    d = SeasonDriver(w)
    _lay_down(w, FIRST)
    out = _matter(w, d)
    w.tick -= 1
    holds = lambda p: [c for c in p.ledger if c.predicate == "trouble:empty_chair"]
    assert _told(out) and not any(holds(p) for p in w.persons.values()), "premise: nobody has heard before the news is carried"
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    heard = [c for p in w.persons.values() for c in holds(p)]
    assert len(heard) > len(w.persons) // 2 and {(c.subject, c.value) for c in heard} == {(w.offices[FIRST].rung, (FIRST,))}


def _emptied(seed=0):
    """A realm with one empty chair told of and not yet carried: `(world, driver, card, seat, holder, what MATTER hands to WITNESS)`."""
    w = build_realm(seed)
    d = SeasonDriver(w)
    _lay_down(w, FIRST)
    out = _matter(w, d)
    w.tick -= 1
    (card,) = W.open_cards(w)
    seat, holder = W.card_seat(w, card)
    return w, d, card, seat, holder, out


def _occasions(w, pid):
    return {(i, n) for q in W.questions_for(w, w.persons[pid]) for i, n in q.occasions}


def _carry(w, d, events):
    d.witness(mint_token(w, WriteClass.INTERIOR), events)


def test_only_the_holder_who_has_heard_is_given_the_call_and_the_court_sits_with_no_persons_matter():
    w, d, card, seat, holder, out = _emptied()
    assert seat is not None and W.gathering_card(w, holder, card.place) is None, "premise: somebody is looked to, and has not heard"
    assert (card.place, "gathering_call") not in _occasions(w, holder)
    _do(w, "convene", holder, via=seat, payload={"subject": card.place})
    assert not W.waiting_matters(w, card.place) and not w.dates, "with nothing heard and nobody's matter waiting, no court is called"
    _carry(w, d, out)
    assert (card.place, "gathering_call") in _occasions(w, holder)
    assert all((card.place, "gathering_call") not in _occasions(w, x) for x in list(w.persons)[:40] if x != holder)
    _do(w, "convene", holder, via=seat, payload={"subject": card.place})
    (did,) = w.dates
    assert w.dates[did]["card"] == card.event and W.list_waits(w, did, set()), "the trouble is what the court has before it"
    assert W.gathering_card(w, holder, card.place) is None, "no second sitting for the same matter"


def test_an_act_that_answers_at_the_gathering_cites_it():
    w, d, card, seat, holder, out = _emptied()
    _carry(w, d, out)
    before = len(w.log)
    _do(w, "convene", holder, via=seat, payload={"subject": card.place})
    called = [e for e in list(w.log)[before:] if e.kind == W.SCHEDULED_KIND]
    (did,) = w.dates
    w.tick = w.dates[did]["due_at"]
    w.dates[did]["due_day"] = 1          # the court's own stretch, by hand: no season is run
    _carry(w, d, called)
    chair = card.sides[0]
    (q,) = [q for q in W.questions_for(w, w.persons[holder]) if (chair, "gathering_chair") in q.occasions]
    act = Act("a_answer", holder, "confer", via=seat, payload={"subject": chair, "to": holder}, scene="s_answer")
    w.acts.add_scene(Scene("s_answer", holder, [act], occasion=q))
    assert d._occasion_ids(w, act) == [called[0].id]


def _remembers(w, holder) -> set:
    return {p.id for p in w.persons.values() if any(c.predicate == W.PETITION_IGNORED_KIND and c.subject == holder for c in p.ledger)}


def _a_season_on(w, d) -> list:
    """The next season's MATTER, then WITNESS of what it hands on: the `card.unanswered` Events of it."""
    w.tick += 1
    out = _matter(w, d)
    w.tick -= 1
    _carry(w, d, out)
    return [e for e in out if e.kind == "card.unanswered"]


def test_a_card_nobody_calls_is_held_against_its_holder_once_by_those_it_concerned():
    w, d, card, seat, holder, out = _emptied()
    _carry(w, d, out)
    assert not [e for e in _matter(w, d) if e.kind == "card.unanswered"] and not _remembers(w, holder), "the season it was told is the holder's to answer in"
    w.tick -= 1
    deaf = next(p for p in sorted(W.card_concerned(w, card) - {holder}) if W.card_heard(w, w.persons[p], card))
    w.persons[deaf].ledger[:] = [c for c in w.persons[deaf].ledger if c.predicate != "trouble:empty_chair"]
    (left,) = _a_season_on(w, d)
    got = _remembers(w, holder)
    assert got and got <= W.card_concerned(w, card) - {holder, deaf}, "only those it concerned, and only who had heard of it"
    assert left.causes == [card.event] and not _a_season_on(w, d), "once a card"


def test_a_gathering_that_decides_nothing_is_held_the_same_and_one_that_decides_is_not():
    for decides in (False, True):
        w, d, card, seat, holder, out = _emptied()
        _carry(w, d, out)
        before = len(w.log)
        _do(w, "convene", holder, via=seat, payload={"subject": card.place})
        called = [e for e in list(w.log)[before:] if e.kind == W.SCHEDULED_KIND]
        (did,) = w.dates
        w.tick = w.dates[did]["due_at"]
        w.dates[did]["due_day"], w.dates[did]["fired"] = 1, True
        _carry(w, d, called)
        if decides:
            chair = card.sides[0]
            (q,) = [q for q in W.questions_for(w, w.persons[holder]) if (chair, "gathering_chair") in q.occasions]
            act = Act("a_answer", holder, "confer", via="off_king", payload={"subject": chair, "to": holder}, scene="s_answer")      # the holder here is the King
            w.acts.add_scene(Scene("s_answer", holder, [act], occasion=q))
            w.step, w.frozen = Step.RESOLVE, False
            d.happen(d.resolve(mint_token(w, WriteClass.ACTS), [act], 2))
            assert W.card_decided(w, card, holder), "premise: an act cited the gathering"
        assert bool(_a_season_on(w, d)) is not decides and bool(_remembers(w, holder)) is not decides

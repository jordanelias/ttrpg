"""FIELDWORK, TRAVELLING TO SOMEBODY: whoever has an occasion to call on a person in another town may ride to where they last saw or heard of them (`world_q.worth_the_road`), and calls on them on coming in. game-state. Lane: season_loop."""
from __future__ import annotations

import pytest

from ..boot.realm import build_realm
from ..data.days import NO, YES
from ..data.rosters import ABSENT_PREDICATE
from ..epistemic import Seen
from ..decision import opening_set
from ..decision.choose import occasion_of
from ..loop.driver import SeasonDriver
from ..loop.effects_migration import MOVED
from ..queries import world_q
from ..state.carriers import Act, Claim, Event, View
from .test_fieldwork_follow_up import _script
from .test_fieldwork_offers_had_out import DUKE, HAD_OUT, OTHER, _fold, _turned_down, _visit
from .test_in12_covenant import give_at_success  # noqa: F401


def _told_no(monkeypatch):
    """In the realm, somebody who has a no to have out with one who is in another town. `(world, them, the other, that town)`."""
    w = build_realm(0)
    town = lambda x: world_q.settlement_at(w, world_q.place_of(w, x))
    named = [x for x in sorted(w.persons) if not w.persons[x].is_cohort and town(x)]
    p, who = next((p, x) for p in named for x in named if town(x) not in (None, town(p)) and x in world_q.known_persons(w.persons[p].ledger, p) and world_q.road_days(w, town(p), town(x), knower=p))
    monkeypatch.setattr(world_q, "matters_to_have_out", lambda _w, x: {who: who} if x.id == p else {})
    _heard_at(w, w.persons[p], who, town(who), lap=0)
    return w, w.persons[p], who, town(who)


def _rides(w, p):
    """`{town: how much it is worth}` of the journeys they may choose for somebody there."""
    return {c.subject: hit[2] for q in world_q.questions_for(w, p) for c in opening_set(p, View(p.id, [], w.fixtures.get("view_k")), q, w.fixtures)
            if c.verb == "move" and (hit := occasion_of(p, c, q, w.fixtures)) is not None and hit[1] == "ride_to"}


def _heard_at(w, p, who, rung, when=0, lap=1):
    p.ledger.append(Claim(f"c_at_{rung}_{lap}", p.id, who, world_q.AT_STEM, rung, when, "told_by", 90, "own", lap=lap))


def test_they_ride_to_where_they_last_heard_of_them_and_the_nearer_the_sooner(monkeypatch):
    """Never to where the other is, which they have not heard, nor to their home on a guess. CONTROL: with nobody to call on there is no such journey, and a town they stand in is none."""
    w, p, who, town = _told_no(monkeypatch)
    here = world_q.settlement_at(w, world_q.place_of(w, p.id))
    far = {t: world_q.road_days(w, here, t, knower=p.id) for t, r in w.rungs.items() if r.kind == "settlement" and t not in (here, town)}
    far = {t: d for t, d in far.items() if d}
    near, distant = min(far, key=lambda t: (far[t], t)), max(far, key=lambda t: (far[t], t))
    assert far[near] < far[distant]
    assert set(_rides(w, p)) == {town}
    word = p.ledger.pop()
    assert _rides(w, p) == {}, "nothing seen or heard of them"
    p.ledger.append(word)
    _heard_at(w, p, who, near, lap=1)
    worth = _rides(w, p)
    assert set(worth) == {near}, "they went by the newest word, and the other has not moved"
    _heard_at(w, p, who, distant, lap=2)
    assert _rides(w, p).get(distant, 0.0) < worth[near]
    _heard_at(w, p, who, here, lap=3)
    assert _rides(w, p) == {}
    monkeypatch.setattr(world_q, "matters_to_have_out", lambda _w, _p: {})
    _heard_at(w, p, who, near, lap=4)
    assert _rides(w, p) == {}


def test_nobody_rides_back_to_an_empty_house_until_they_hear_more(monkeypatch):
    w, p, who, town = _told_no(monkeypatch)
    assert town in _rides(w, p)
    p.ledger.append(Claim("c_absent", p.id, who, ABSENT_PREDICATE, town, 0, "firsthand", 100, "own", lap=2))
    assert _rides(w, p) == {}
    _heard_at(w, p, who, town, lap=3)
    assert town in _rides(w, p), "somebody says they are there again"
    p.ledger[:] = [c for c in p.ledger if c.subject != who]
    p.ledger.append(Claim("c_saw", p.id, town, "seen", Seen("social", (), who=who), 0, "firsthand", 100, "own", lap=4))
    assert town in _rides(w, p), "or they saw them there themselves"


@pytest.mark.usefixtures("give_at_success")
def test_a_no_is_had_out_once_and_then_it_is_done_with():
    """One who turned down the Duke's offer is somebody to go back to, for the Duke alone, until they have had it out."""
    w, d, _terms = _turned_down()
    assert world_q.matters_to_have_out(w, w.persons[DUKE]) == {OTHER: OTHER} and world_q.matters_to_have_out(w, w.persons[OTHER]) == {}
    _visit(w, d, _script(HAD_OUT), lambda p, asked, options: options[-1])
    assert world_q.matters_to_have_out(w, w.persons[DUKE]) == {}


def _rode_in(w, d, pid, to):
    ride = Act(f"a_ride_{pid}", pid, "move", payload={"to": to}, day=1, form="road")
    w.acts.append(ride)
    came = Event(f"e_came_{pid}", MOVED, [], [ride.id], w.tick)
    w.log.extend([came])
    d.day = 2
    return [(ride, came.id)]


@pytest.mark.usefixtures("give_at_success")
@pytest.mark.parametrize("seen, kinds", [(True, "interview.pressed"), (False, "approach.refused")])
def test_whoever_rides_in_calls_on_them_that_day_and_may_be_turned_away(seen, kinds):
    """The Duke comes in from the road to where OTHER is: nobody asks the Duke again whether to call. Turned away by one who thinks ill of them, the matter is answered, as it is once had out. CONTROLS: with something else on that day it keeps; with no meeting left there is none."""
    w, d, _terms = _turned_down()
    if not seen:
        w.persons[OTHER].stance.append((DUKE, -1, 1))
    d._reply = lambda p, asked, options: options[-1]
    rode = _rode_in(w, d, DUKE, world_q.place_of(w, OTHER))
    assert d.call_on_them(rode, {DUKE}) == [] and len(rode) == 1, "another day will do"
    d._spent[DUKE, "met"] = 9
    assert d.call_on_them(list(rode), set()) == []
    d._spent.clear()
    (sc,) = d.call_on_them(rode, set())
    assert rode == [] and d._spent[DUKE, "met"] == 1
    assert (sc.actor, sc.visit, sc.day, [(a.verb, a.payload["subject"]) for a in sc.acts]) == (DUKE, True, 2, [("interview", OTHER)])
    out = _fold(w, d, sc.acts, scenes={sc.id: sc})
    assert kinds in [e.kind for e in out]
    assert world_q.matters_to_have_out(w, w.persons[DUKE]) == {}
    w.tick += 4
    assert world_q.matters_to_have_out(w, w.persons[DUKE]) == {}, "and it stays so, though the offer is not forgotten"


def test_a_harm_by_an_unknown_hand_is_cause_to_ride_and_an_empty_house_ends_it():
    """In the realm: somebody who has heard that a man in another town was hurt, and not by whom, may ride to ask him. He has left by then: they find it out by calling, and do not ride back."""
    w = build_realm(0)
    town = lambda x: world_q.settlement_at(w, world_q.place_of(w, x))
    named = [x for x in sorted(w.persons) if not w.persons[x].is_cohort and town(x)]
    pid, who, there = next((p, x, t) for p in named for x in named for t in (town(x),) if t != town(p) and x in world_q.known_persons(w.persons[p].ledger, p) and world_q.road_days(w, town(p), t, knower=p) and x not in world_q.officers_heard_of(w, w.persons[p]))
    p = w.persons[pid]
    p.ledger.append(Claim("c_hurt", pid, who, "body.changed", True, 0, "told_by", 90, "own"))
    assert who in world_q.leads_named(w, p) and there not in _rides(w, p)
    _heard_at(w, p, who, there, lap=0)
    assert there in _rides(w, p)
    seat = next(t for t in p.tenures if t.kind == "contain" and t.live)
    away = next(t for t in w.persons[who].tenures if t.kind == "contain" and t.live)
    away.object, seat.object = seat.object, there       # they have changed places
    w.discard_caches()
    d = SeasonDriver(w)
    (sc,) = d.call_on_them(_rode_in(w, d, pid, there), set())
    assert who in [a.payload["subject"] for a in sc.acts]
    _fold(w, d, sc.acts, scenes={sc.id: sc})
    assert world_q.town_last_seen_in(w, p, who) is None, "he was not there, and they know it"


def test_a_passing_coolness_shuts_no_door_on_one_who_has_ridden_days():
    """What anybody calling in the street would be refused for: a quarter of a step of dislike, or being asked questions by one who would not ask them. CONTROL: a whole step of it. A played person says for themselves."""
    w, d, _terms = _turned_down()
    p, ask = w.persons[OTHER], Act("a_q", DUKE, "interview", payload={"subject": OTHER, "on": OTHER}, day=1)
    p.stance.append((DUKE, -1, 0.25))
    assert d._asks(ask) == NO and d._asks(ask, rode=True) == YES
    d.seats, d._answer = frozenset({OTHER}), lambda *_a: NO
    assert d._asks(ask, rode=True) == NO
    d.seats = frozenset()
    p.stance.append((DUKE, -1, 1))
    assert d._asks(ask, rode=True) == NO

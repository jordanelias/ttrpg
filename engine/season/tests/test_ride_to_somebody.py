"""FIELDWORK, TRAVELLING TO SOMEBODY: whoever has an occasion to call on a person in another town may ride to where they last heard of them (`world_q.worth_the_road`). game-state. Lane: season_loop."""
from __future__ import annotations

import pytest

from ..boot.realm import build_realm
from ..data.rosters import ABSENT_PREDICATE
from ..decision import opening_set
from ..decision.choose import occasion_of
from ..queries import world_q
from ..state.carriers import Claim, View
from .test_fieldwork_follow_up import _script
from .test_fieldwork_offers_had_out import DUKE, HAD_OUT, OTHER, _turned_down, _visit
from .test_in12_covenant import give_at_success  # noqa: F401


def _told_no(monkeypatch):
    """In the realm, somebody who has a no to have out with one whose home is another town. `(world, them, the other, that town)`."""
    w = build_realm(0)
    town = lambda x: world_q.settlement_at(w, world_q.place_of(w, x))
    named = [x for x in sorted(w.persons) if not w.persons[x].is_cohort and town(x)]
    p, who = next((p, x) for p in named for x in named if town(x) not in (None, town(p)) and world_q.last_known(w, p, x) == town(x) and world_q.road_days(w, town(p), town(x), knower=p))
    monkeypatch.setattr(world_q, "matters_to_have_out", lambda _w, x: (who,) if x.id == p else ())
    return w, w.persons[p], who, town(who)


def _rides(w, p):
    """`{town: how much it is worth}` of the journeys they may choose for somebody there."""
    return {c.subject: hit[2] for q in world_q.questions_for(w, p) for c in opening_set(p, View(p.id, [], w.fixtures.get("view_k")), q, w.fixtures)
            if c.verb == "move" and (hit := occasion_of(p, c, q, w.fixtures)) is not None and hit[1] == "ride_to"}


def _heard_at(w, p, who, rung, when=0, lap=1):
    p.ledger.append(Claim(f"c_at_{rung}_{lap}", p.id, who, world_q.AT_STEM, rung, when, "told_by", 90, "own", lap=lap))


def test_they_ride_to_where_they_last_heard_of_them_and_the_nearer_the_sooner(monkeypatch):
    """Never to where the other is, which they have not heard. CONTROL: with nobody to call on there is no such journey, and a town they stand in is none."""
    w, p, who, town = _told_no(monkeypatch)
    here = world_q.settlement_at(w, world_q.place_of(w, p.id))
    far = {t: world_q.road_days(w, here, t, knower=p.id) for t, r in w.rungs.items() if r.kind == "settlement" and t not in (here, town)}
    far = {t: d for t, d in far.items() if d}
    near, distant = min(far, key=lambda t: (far[t], t)), max(far, key=lambda t: (far[t], t))
    assert far[near] < far[distant]
    assert set(_rides(w, p)) == {town}
    _heard_at(w, p, who, near, lap=1)
    worth = _rides(w, p)
    assert set(worth) == {near}, "they went by the newest word, and the other has not moved"
    _heard_at(w, p, who, distant, lap=2)
    assert _rides(w, p).get(distant, 0.0) < worth[near]
    _heard_at(w, p, who, here, lap=3)
    assert _rides(w, p) == {}
    monkeypatch.setattr(world_q, "matters_to_have_out", lambda _w, _p: ())
    _heard_at(w, p, who, near, lap=4)
    assert _rides(w, p) == {}


def test_nobody_rides_back_to_an_empty_house_until_they_hear_more(monkeypatch):
    w, p, who, town = _told_no(monkeypatch)
    assert town in _rides(w, p)
    p.ledger.append(Claim("c_absent", p.id, who, ABSENT_PREDICATE, town, 0, "firsthand", 100, "own", lap=2))
    assert _rides(w, p) == {}
    _heard_at(w, p, who, town, lap=3)
    assert town in _rides(w, p), "somebody says they are home again"


@pytest.mark.usefixtures("give_at_success")
def test_a_no_is_had_out_once_and_then_it_is_done_with():
    """One who turned down the Duke's offer is somebody to go back to, for the Duke alone, until they have had it out."""
    w, d, _terms = _turned_down()
    assert world_q.matters_to_have_out(w, w.persons[DUKE]) == (OTHER,) and world_q.matters_to_have_out(w, w.persons[OTHER]) == ()
    _visit(w, d, _script(HAD_OUT), lambda p, asked, options: options[-1])
    assert world_q.matters_to_have_out(w, w.persons[DUKE]) == ()

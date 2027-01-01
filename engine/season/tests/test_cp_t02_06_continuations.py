"""v10 CP-T02-06 as ED-WR-0137 amends it: A DEATH ENDS NOTHING. When the player's character dies the world goes on, and the player takes up another living named person of age: kin, heirs,
followers and friends of the dead shown first, then anyone.

  * `rosters.yaml: continuation_ties` is the closed ORDERED roster of that showing, read by `world_q.continuations` (on the living) and `world_q.offer_at_death`; `harness/play_surface.py::carry_on`
    is the client's re-bind on the `overrides` seam.

FALSIFIERS (`proposals/2026-12-30-named-deaths.md`): choosing one person or another changes anything in the world before that person acts; a game ends at a death while a named adult lives; the
player is offered someone who is no adult, or a population row.
"""
from __future__ import annotations

from dataclasses import replace

import pytest

from ..data.matrix import Step, WriteClass
from ..decision import make_chooser
from ..gaps import Forbidden, Unspecified
from ..harness.heir_hears import HEIR_SEAT, THRONE
from ..harness.heir_hears import holder as _holder
from ..harness.play_surface import carry_on, dispatching_chooser
from ..boot.realm import build_realm
from ..data.rosters import STAND_IN_PREFIX, SUCCESSIONS
from ..loop.driver import SeasonDriver, mint_token, resolvable_verbs
from ..loop.matter import _die
from ..queries import world_q
from ..state.carriers import DETERMINED_BY, Tenure
from ..state.ids import H, draw_factory


def _realm(retainers=2):
    """The realm at seed 0: the throne's holder, the heir-title's holder, and `retainers` other persons sworn
    (a live `oblige`) to the throne. Returns `(w, king, heir, [retainer ids])`."""
    w = build_realm(0)
    king, heir = _holder(w, THRONE), _holder(w, HEIR_SEAT)
    assert king and heir and king != heir, "fixture: no distinct throne-holder and heir"
    assert heir not in world_q.playable(w), "fixture: the shipped heir is a child, and no player takes up a child"
    w.persons[heir].born -= 100      # of age, for the arms below
    for t in w.tenures:                  # the realm ships three sworn retainers: end them, so each arm sets its own
        if t.kind == "oblige" and t.live and any(t.object == h.object for h in w.seat_holds(king)):
            t.until = w.tick
    for t in w.tenures:                  # B21.16: the throne lists five titles; every one but the heir's is ended, so the arms below keep one heir
        if t.kind == "hold" and t.live and t.object in SUCCESSIONS[THRONE] and t.object != HEIR_SEAT:
            t.until = w.tick
    others = [pid for pid in world_q.playable(w) if pid not in (king, heir)][:retainers]
    assert len(others) == retainers
    for i, pid in enumerate(others):
        w.add_tenure(Tenure(f"t_cp0206_sworn_{i}", pid, THRONE, "oblige", w.tick))
    return w, king, heir, others


def _kill(w, *ids):
    w.step = Step.MATTER
    w._emitted_by_write = []
    for pid in ids:
        _die(w, mint_token(w, WriteClass.MATTER), pid)
        assert pid not in w.persons


def _cb(p, v, s, ask_budget, auto):
    return auto(p, v, s, ask_budget)


def _ties(reading):
    return [c.tie for c in reading]


# --- THE QUERY -----------------------------------------------------------------------------------

def _tied(reading):
    return [c for c in reading if c.tie != "anyone"]


def test_the_reading_is_in_continuation_ties_order_and_holds_everyone_of_age():
    """The tied come first, in the roster's order, though the retainers' edges were added before anything else; then everyone else who may be played. Each once."""
    w, king, heir, sworn = _realm()
    reading = world_q.continuations(w, w.persons[king])
    order = [world_q.CONTINUATION_TIES.index(c.tie) for c in reading]
    assert order == sorted(order), reading
    assert {c.person for c in reading} == set(world_q.playable(w)) - {king} and len(reading) == len({c.person for c in reading})
    tie = {c.person: c.tie for c in reading}
    assert tie[heir] in ("kin", "heir_title") and all(tie[x] in ("kin", "sworn") for x in sworn), tie
    assert any(c.tie == "anyone" for c in reading)


def test_the_roster_not_the_reader_table_fixes_the_order(monkeypatch):
    w, king, heir, sworn = _realm()
    monkeypatch.setattr(world_q, "CONTINUATION_TIES", ("anyone", "kin", "heir_title", "sworn", "friend"))
    assert _ties(world_q.continuations(w, w.persons[king])) == ["anyone"] * (len(world_q.playable(w)) - 1)


def test_a_person_who_is_both_heir_and_sworn_is_read_once_at_the_earlier_tie():
    w, king, heir, sworn = _realm(retainers=1)
    w.add_tenure(Tenure("t_cp0206_heir_sworn", heir, THRONE, "oblige", w.tick))
    mine = [c for c in world_q.continuations(w, w.persons[king]) if c.person == heir]
    assert [c.tie for c in mine] in (["kin"], ["heir_title"]), mine


def test_a_friend_of_the_dead_is_shown_before_strangers():
    """CONTROL: the same person is `anyone` until the dead was tied to them. A stand-in is never offered."""
    w, king, heir, sworn = _realm(retainers=0)
    who = next(x for x in world_q.playable(w) if {c.person: c.tie for c in world_q.continuations(w, w.persons[king])}.get(x) == "anyone")
    w.add_tenure(Tenure("t_cp0206_friend", king, who, "tie", w.tick))
    assert {c.person: c.tie for c in world_q.continuations(w, w.persons[king])}[who] == "friend"
    stand_in = replace(w.persons[who], id=f"{STAND_IN_PREFIX}off_x#1")
    w.persons[stand_in.id] = stand_in
    assert stand_in.id not in world_q.playable(w)


def test_only_a_living_named_adult_is_offered():
    """CONTROL: the same person counts until made a child, and again at the age of majority."""
    w, king, heir, sworn = _realm(retainers=1)
    who = sworn[0]
    assert who in world_q.playable(w)
    w.persons[who].born = w.tick
    assert who not in world_q.playable(w) and who not in [c.person for c in world_q.continuations(w, w.persons[king])]
    assert all(not w.persons[x].is_cohort for x in world_q.playable(w)) and any(p.is_cohort for p in w.persons.values())


def test_the_query_writes_nothing():
    w, king, heir, sworn = _realm()
    before = w.content_hash()
    assert world_q.continuations(w, w.persons[king]) and world_q.playable(w)
    assert w.content_hash() == before, "the Query wrote"


# --- THE ROSTER IS CLOSED ------------------------------------------------------------------------

def test_a_roster_member_with_no_reader_and_a_reader_with_no_member_are_refused(monkeypatch):
    world_q.check_continuation_ties()
    monkeypatch.setattr(world_q, "CONTINUATION_TIES", (*world_q.CONTINUATION_TIES, "follower"))
    with pytest.raises(Unspecified):
        world_q.check_continuation_ties()
    monkeypatch.setattr(world_q, "CONTINUATION_TIES", ("heir_title",))
    with pytest.raises(Unspecified):
        world_q.check_continuation_ties()


# --- THE RE-BIND (the entry's falsifier) ---------------------------------------------------------

def test_the_player_takes_up_another_and_the_tied_of_the_dead_are_shown_first():
    """The king dies with one retainer; the heir is offered first, a stranger is offered too, and the callback moves to whoever was chosen. Choosing changes nothing in the world."""
    w, king, heir, sworn = _realm(retainers=1)
    overrides = {king: _cb}
    now, last = carry_on(w, overrides, king, (), None)
    assert now == king
    _kill(w, king, sworn[0])
    before = w.content_hash()
    offered = []
    stranger = lambda offer: offered.append(offer) or next(c for c in offer if c.tie == "anyone")
    now, reading = carry_on(w, overrides, king, last, stranger)
    offer = offered[0]
    assert offer[0].tie == "kin" and heir in [c.person for c in _tied(offer)] and sworn[0] not in [c.person for c in offer] and king not in [c.person for c in offer], offer[:3]
    assert {c.person for c in offer} == set(world_q.playable(w))
    assert overrides == {now: _cb} and now != heir and w.content_hash() == before
    assert reading == world_q.continuations(w, w.persons[now])


def test_with_no_tie_alive_anyone_may_still_be_taken_up():
    w, king, heir, sworn = _realm(retainers=0)
    overrides = {king: _cb}
    _, last = carry_on(w, overrides, king, (), None)
    _kill(w, king, *[c.person for c in _tied(last)])
    now, _ = carry_on(w, overrides, king, last, lambda offer: offer[-1])
    assert now in w.persons and overrides == {now: _cb}


def test_only_a_world_with_no_named_adult_left_offers_nobody():
    w, king, heir, sworn = _realm(retainers=0)
    overrides = {king: _cb}
    _, last = carry_on(w, overrides, king, (), None)
    w.fixtures = w.fixtures.sweep("majority_years", 1000)      # nobody is of age
    _kill(w, king)
    assert carry_on(w, overrides, king, last, lambda offer: pytest.fail("offered")) == (None, ())
    assert overrides == {}


def test_a_choice_outside_the_offer_is_refused():
    w, king, heir, sworn = _realm(retainers=1)
    overrides = {king: _cb}
    _, last = carry_on(w, overrides, king, (), None)
    _kill(w, king)
    with pytest.raises(Forbidden):
        carry_on(w, overrides, king, last, lambda offer: world_q.Continuation("sworn", "p_nobody"))
    assert overrides == {king: _cb}      # refused, not half-applied: the player's binding is still there to move


def test_an_imposed_oblige_is_a_sentence_and_is_not_offered_as_a_sworn_continuation():
    """The Phase 1 close: `sworn_to` lists an `oblige` a determination imposed, and `gate.py` and `world_q` elsewhere
    exclude it (`Tenure.imposed`). A person sentenced to serve the throne is no retainer who swore."""
    w, king, heir, sworn = _realm(retainers=1)
    edge = next(t for t in w.tenures if t.id == "t_cp0206_sworn_0")
    edge.payload = {DETERMINED_BY: "act_sentence"}                  # the one retainer was sentenced, not sworn
    assert edge.subject == sworn[0] and edge.imposed
    tie = lambda: {c.person: c.tie for c in world_q.continuations(w, w.persons[king])}[sworn[0]]
    assert tie() == "anyone", "fixture: the retainer is no kin of the king"      # sentenced: no sworn follower
    edge.payload = None                                              # the control: sworn, they are shown as one
    assert tie() == "sworn"


def test_the_rebound_callback_plays_the_successor_through_a_real_season():
    """The seam end to end: after the re-bind the NEXT season's DELIBERATE calls the callback for the heir."""
    w, king, heir, sworn = _realm(retainers=0)
    called = []

    def cb(p, v, s, ask_budget, auto):
        called.append(p.id)
        return auto(p, v, s, ask_budget)

    overrides = {king: cb}
    _, last = carry_on(w, overrides, king, (), None)
    _kill(w, king)
    now, _ = carry_on(w, overrides, king, last, lambda offer: next(c for c in offer if c.person == heir))
    assert now == heir
    mint = lambda pid, verb, subj: H(w.world_seed, w.tick, pid, f"act:{verb}:{subj}")
    auto = make_chooser(w.fixtures, mint, verbs=resolvable_verbs(), draw=draw_factory(w.world_seed, lambda: w.tick))
    SeasonDriver(w).season(dispatching_chooser(auto, overrides), None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    assert heir in called and king not in called, called


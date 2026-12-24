"""v17 M.D2: WHAT IS WRITTEN IS READ WHEN IT ARRIVES. A rider makes three days a leg, so what is written over two legs on day 10 is read on day 16, and on no day before.

The world is `test_travel.py`'s: the Duke at S-001 (`HOME`), and the man he writes to at S-005 (`FAR`), two legs away, or S-002 (`NEAR`), one."""

from __future__ import annotations

import pytest

from ..data.matrix import WriteClass
from ..harness.flat_fold import flat_fold
from ..loop import resolve as R
from ..loop.driver import SeasonDriver, mint_token
from ..loop.witness import LETTER_LAPSED
from ..queries import world_q
from ..state.carriers import Act, Letter
from ..state.gate import Change, death_subjects
from ..state.world import decode, encode
from .test_travel import FAR, HOME, NEAR, STAYS, WHO, _drive, _move, _world as _roads

DUKE, SEAT = "p_high", "off_duke"


def _world(**where):
    """`{person: where he stands}`; the Duke at `HOME`, the man at `FAR`. Nobody misses what is told in his town (`notice_arm` off): what is asked here is the day."""
    w = flat_fold(_roads())
    w.fixtures = w.fixtures.sweep("notice_arm", "off")
    for pid, at in {DUKE: HOME, WHO: FAR, **where}.items():
        for t in w.tenures:
            if t.subject == pid and t.kind in ("contain", "reside"):
                t.object = at
    return w


def _order(key="o1", to=WHO):
    return Act(key, DUKE, "dispatch", via=SEAT, payload={"subject": to})


def _heard(w, pid):
    """The `(season, day)` of every claim `pid` holds of what an order says."""
    return sorted({(c.when, c.lap) for c in w.persons[pid].ledger if c.predicate == "content:dispensation"})


def _writ(w):
    (rid,) = [r.id for r in w.records.values() if r.kind == "dispensation"]
    return rid


def test_an_order_written_on_day_10_over_two_legs_is_known_on_day_16_and_not_before():
    w = _world(**{STAYS: HOME, "p_mid": FAR})
    _drive(w, [(DUKE, 10, _order())])
    assert w.acts.get("o1").sent_to == WHO, [(e.kind, e.day) for e in w.log]
    assert _heard(w, DUKE) == [(0, 10)], "its writer has it at once"
    assert _heard(w, STAYS) == [(0, 10)], "and so has whoever stood in the room"
    assert _heard(w, WHO) == [(0, 16)], "the man it names learns of it when it comes"
    assert _heard(w, "p_mid") == [(0, 16)], "and so, of a decree, do his neighbours"
    assert w.under_way == [] or all(x.until > (0, 90) for x in w.under_way)
    assert not any(c.predicate == "seen" and "o1" in str(c.value) for c in w.persons[WHO].ledger)


def test_it_is_not_answered_before_it_comes():
    w2 = _world()
    seen = []

    def choose(p, v, s, ask):
        if p.id == WHO:
            seen.append((d.day, world_q.writs_addressed(w2, w2.persons[WHO]), len(w2.under_way)))
        return [_order()] if p.id == DUKE and d.day == 1 else []
    d = SeasonDriver(w2)
    d.season(choose, None, contest_max_depth=1)
    assert [day for day, writs, _n in seen if writs == (_writ(w2),)] == [19, 37, 55, 73], seen
    w3 = _world()
    seen3 = []
    _drive(w3, [(DUKE, 17, _order())], watch=lambda d, day: seen3.append((day, d.w.under_way and [x.until for x in d.w.under_way if x.to == WHO], world_q.writs_addressed(w3, w3.persons[WHO]))))
    assert (19, [(0, 23)], ()) in seen3, "written on day 17 it is still on its way when the next stretch opens"
    assert seen3[-1][2] == (_writ(w3),)


def test_a_letter_of_day_88_comes_on_day_4_of_the_next_season_and_a_saved_game_keeps_it():
    w = _world()
    _drive(w, [(DUKE, 88, _order())])
    assert _heard(w, WHO) == [] and [x.until for x in w.under_way if x.to == WHO] == [(1, 4)]
    back = decode(encode(w), w.fixtures).world
    assert back.under_way == w.under_way and back.content_hash() == w.content_hash()
    before = w.content_hash()
    kept, w.under_way[:] = list(w.under_way), []
    assert w.content_hash() != before, "what is on its way is part of the world"
    w.under_way[:] = kept
    _drive(w, [])
    assert _heard(w, WHO) == [(1, 4)] and w.under_way == []


def test_one_that_finds_its_reader_dead_comes_back_to_its_writer():
    w = _world()

    def die(d, day):
        if day == 12 and WHO in w.persons:
            w.write("exists", mint_token(w, WriteClass.ACTS), None, record_kind="Person", fieldname="exists", driver="Act", actor=WHO, emits=None,
                    change=Change(death_subjects(w, WHO, "person.died"), lambda: w.remove_person(WHO)))
            SeasonDriver.keep_day(d, day)
    _drive(w, [(DUKE, 10, _order()), (STAYS, 12, Act("u", STAYS, "utter", payload={"subject": "S"}))], watch=die)
    assert WHO not in w.persons
    assert [(c.subject, c.when, c.lap) for c in w.persons[DUKE].ledger if c.predicate == LETTER_LAPSED] == [(WHO, 0, 22)]
    assert not any(c.predicate == LETTER_LAPSED for pid, p in w.persons.items() if pid != DUKE for c in p.ledger) and w.under_way == []


def test_one_who_sets_out_before_it_comes_reads_it_on_the_day_he_arrives(monkeypatch):
    """He left `FAR` for `HOME` on day 10, two legs, and the letter reckoned to `FAR` for day 16 finds nobody there."""
    from ..harness.flat_fold import journeys_arrive
    journeys_arrive(monkeypatch)
    w = _world()
    _drive(w, [(WHO, 10, _move(HOME)), (DUKE, 10, _order())])
    assert [e.day for e in w.log if e.kind == "travel.moved"] == [24] and _heard(w, WHO) == [(0, 24)]


def test_one_written_to_a_man_on_a_road_is_taken_to_where_he_is_going():
    """The petition of day 10 to a man riding from `FAR` to `NEAR` until day 30: one leg from `HOME`, it would be there on day 13, and he reads it when he comes."""
    from ..loop.post import send
    from ..state.carriers import Event, Underway
    w = _world()
    p = w.persons[WHO]
    for t in p.tenures:
        if t.kind == "contain":
            t.until = 0
    p.under_way = Underway("ride", (0, 9), (0, 30), origin=FAR, to=NEAR, by=(NEAR,))
    d = SeasonDriver(w)
    act = w.acts.append(Act("pet", DUKE, "petition", payload={"subject": WHO}, day=10, form="wrote", sent_to=WHO))
    e = Event("ev", "petition.filed", [], ["pet"], 0, day=10)
    d.act_of["ev"] = act
    assert send(d, [(DUKE, e, "co_located"), (WHO, e, "document_key")], {}, "document_key") == [(DUKE, e, "co_located")]
    assert [(x.to, x.until) for x in w.under_way] == [(WHO, (0, 30))]
    p.under_way = Underway("ride", (0, 9), (0, 12), origin=FAR, to=NEAR, by=(NEAR,))
    w.under_way.clear()
    send(d, [(WHO, e, "document_key")], {}, "document_key")
    assert [(x.to, x.until) for x in w.under_way] == [(WHO, (0, 13))]


def test_what_no_road_can_take_is_known_lost_that_day(monkeypatch):
    monkeypatch.setattr(world_q, "road_days", lambda *a, **k: None)
    w = _world()
    _drive(w, [(DUKE, 10, _order())])
    assert _heard(w, WHO) == [] and w.under_way == []
    assert [(c.subject, c.lap) for c in w.persons[DUKE].ledger if c.predicate == LETTER_LAPSED] == [(WHO, 10)]


def test_the_answer_goes_back_to_its_giver_at_the_same_pace():
    from ._commit_helpers import answers_at
    w = _world()
    _drive(w, [(DUKE, 1, _order())])
    w.fixtures = _roads().fixtures                  # an answer has a band, which the flat fold gives none
    with answers_at():
        _drive(w, [(WHO, 5, Act("ans", WHO, "comply", payload={"subject": "rec:o1"}))])
    given = sorted({(c.when, c.lap) for c in w.persons[DUKE].ledger if c.predicate == "compliance.given"})
    assert given == [(1, 11)], given
    assert {(c.when, c.lap) for c in w.persons[WHO].ledger if c.predicate == "compliance.given"} == {(1, 5)}

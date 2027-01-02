"""WHOEVER CALLS A SITTING KEEPS ITS DAY. What was planned before the day was named gives way to it, what is chosen after is weighed against it, and a caller who does not come is heard of.

The world is `test_courts.py`'s: the Duke judges at `VENUE`, a case waits there, and `ELSEWHERE` is a second town."""

from __future__ import annotations

from types import SimpleNamespace

import pytest

from ..data.days import MET, ROAD, SITTING, WORK
from ..data.matrix import WriteClass
from ..data.verbs import PARTY_CLASS
from ..decision import choose as C
from ..decision.options import opening_set
from ..loop.calendar import work_due
from ..loop.driver import SeasonDriver, mint_token
from ..queries import world_q
from ..state.carriers import Act, Candidate, Claim, Office, Question, Scene, Tenure, Underway, View
from .test_courts import ELSEWHERE, VENUE, _date, _judged, _play, _seat_a_judge, _stands, _town
from .test_u7_remit import DUKE, OUTSIDER, PARTY, _act


def _called(monkeypatch, due, at=ELSEWHERE, named=(0, 5)):
    """A court the Duke, who stands at `at`, has called at `VENUE` for day `due`, one leg (a week) off."""
    w = _town(monkeypatch, legs=1)
    _stands(w, DUKE, at)
    w.dates["d"] = {"id": "d", "venue": VENUE, "holder": "off_duke", "due_at": 0, "due_day": due, "caller": DUKE, "called": (DUKE, PARTY), "list": (PARTY,), "named_by": "cv", "named_at": named}
    w.discard_caches()
    return w


@pytest.mark.parametrize("due,at,named,begins", [(30, ELSEWHERE, (0, 5), False), (60, ELSEWHERE, (0, 5), True), (30, VENUE, (0, 5), True), (30, ELSEWHERE, (0, -1), True)],
                         ids=["too-long", "done-in-time", "where-the-court-sits", "day-known-when-chosen"])
def test_long_work_planned_before_the_day_was_named_waits_where_it_would_keep_them_from_it(monkeypatch, due, at, named, begins):
    w = _called(monkeypatch, due, at, named)
    for form, act in ((WORK, Act("a", DUKE, "research", payload={"subject": "S"}, form=WORK)), (ROAD, Act("b", DUKE, "move", payload={"subject": ELSEWHERE, "to": ELSEWHERE}, form=ROAD))):
        if form == ROAD and at == VENUE:
            continue                # a journey from there, unlike work, does leave them elsewhere
        sc = Scene("sc", DUKE, [act], day=10, days=20)
        kept, _ends, _given = work_due(w, mint_token(w, WriteClass.ACTS), 10, {"sc": sc}, {})
        assert ("sc" in kept) is begins, form


@pytest.mark.parametrize("at,begins", [(ELSEWHERE, False), (VENUE, True)])
def test_work_begun_the_day_the_court_is_called_waits_only_where_it_would_keep_them_from_it(monkeypatch, at, begins):
    w = _town(monkeypatch, legs=1)
    _stands(w, DUKE, at)
    w.discard_caches()
    scenes = {"cv": Scene("cv", DUKE, [_act("cv", "convene", subject=VENUE)], day=5), "sc": Scene("sc", DUKE, [Act("a", DUKE, "research", payload={"subject": "S"}, form=WORK)], day=5, days=30)}
    kept, _ends, _given = work_due(w, mint_token(w, WriteClass.ACTS), 5, scenes, {})
    assert "cv" in kept and ("sc" in kept) is begins


@pytest.mark.parametrize("score,due,leant", [(0.5, 24, False), (99.0, 24, True), (0.5, 80, True)], ids=["worth-less", "worth-more", "in-time"])
def test_what_would_keep_them_from_it_is_weighed_and_not_barred(monkeypatch, score, due, leant):
    w = _called(monkeypatch, due)
    work, word = Candidate("research", "S", {}), Candidate("utter", "q", {})
    ranked = C.Ranked([work, word])
    ranked.score = lambda c: score if c is work else 0.1
    ranked.leans = lambda c: ranked.score(c) > 0
    allow = SimpleNamespace(named=True, reach=world_q.reach_query(w, w.persons[DUKE], {}))
    out = C.road_to_court(ranked, None, w.persons[DUKE], allow, w.fixtures)
    assert out.leans(work) is leant and out.leans(word)
    assert set(map(id, out)) == {id(work), id(word)} and (out[0] is work) is leant, "it is still there to be picked"


def test_a_meeting_agreed_before_the_day_was_named_moves_off_it(monkeypatch):
    w = _called(monkeypatch, 30, VENUE)
    clear = lambda on, days=1: world_q.clear_of_sittings(w, PARTY, DUKE, (0, on), days)
    assert clear(29) == (0, 29) and clear(31) == (0, 33) and clear(28, 3) == (0, 33)
    w.booked.append({"act": "x", "asker": PARTY, "asked": DUKE, "season": 0, "day": 33, "days": 1, "at": VENUE, "acts": [], "occasion": (), "forgone": ()})
    assert clear(31) == (0, 34), "nor onto another meeting of theirs"


def test_one_at_long_work_elsewhere_names_a_day_after_it(monkeypatch):
    w = _town(monkeypatch, legs=1)
    _stands(w, DUKE, ELSEWHERE)
    first = lambda: world_q.earliest_sitting(w, DUKE, VENUE, (0, 5), [PARTY])
    assert first() == (0, 26)
    w.persons[DUKE].under_way = Underway(_act("long", "research", via=None, subject="S"), ELSEWHERE, ELSEWHERE, (0, 1), (0, 40))
    assert first() == (0, 62), "asked again on day 55, and a week on the road"


@pytest.mark.parametrize("second,why", [(False, "comply"), (False, "research"), (True, "comply")], ids=["sent-away", "stayed-away", "another-judge"])
def test_a_caller_who_is_not_there_is_heard_of_and_the_court_put_off_dropped_or_held_without_them(monkeypatch, second, why):
    w = _town(monkeypatch, legs=1)
    if second:
        _seat_a_judge(w, OUTSIDER)
        _stands(w, OUTSIDER, VENUE)

    def sent_off(w, d):
        if d.day == 19:
            _stands(w, DUKE, ELSEWHERE)
            w.persons[DUKE].under_way = Underway(_act("long", why, via=None, subject="S"), ELSEWHERE, ELSEWHERE, (0, 19), (0, 50))
            w.discard_caches()
    _play(w, [(DUKE, 5, _act("cv", "convene", subject=VENUE, when=0, day=40)), (PARTY, 19, _act("s", "survey", actor=PARTY, via=None, subject="x"))], watch=sent_off)
    kind = "sitting.put_off" if why == "comply" and not second else "sitting.unkept"
    told = [e for e in w.log if e.kind.startswith("sitting.")]
    assert {(e.kind, e.day) for e in told if e.day == 40} == {(kind, 40)}
    assert all(e.observed[0].subject == DUKE and e.observed[0].value == {"comply": "sent", "research": "working"}[why] for e in told if e.day == 40)
    assert any(c.predicate == kind for c in w.persons[PARTY].ledger)
    later = [d for d in w.dates.values() if d.get("adjourned_from")]
    if second:
        assert not later and (OUTSIDER, 40) in _judged(w)
    elif why == "research":
        assert not later and not _judged(w) and world_q.waiting_matters(w, VENUE) == [PARTY], "no new day is named for one who chose to be elsewhere"
    else:
        (new,) = later
        assert (new["due_at"], new["due_day"]) > (0, 50) and new["list"] == (PARTY,) and not [j for j in _judged(w) if j[1] == 40]


@pytest.mark.parametrize("caller,goes", [(DUKE, True), (OUTSIDER, False)], ids=["their-own-court", "another's"])
def test_a_meeting_agreed_for_a_day_of_the_road_keeps_nobody_from_a_court_they_called(monkeypatch, caller, goes):
    w = _called(monkeypatch, 30)
    w.dates["d"].update(caller=caller, called=(caller, DUKE, PARTY))
    w.persons[DUKE].ledger.append(Claim("c", DUKE, "d", "date.scheduled", True, 0, "told_by", 100, "own"))
    w.booked.append({"act": "x", "asker": PARTY, "asked": DUKE, "season": 0, "day": 24, "days": 1, "at": ELSEWHERE, "acts": [], "occasion": (), "forgone": ()})
    assert [did for did, _when in world_q.courts_of(w, w.persons[DUKE], (0, 19))] == ["d"] * goes


@pytest.mark.parametrize("why", ["unseated", "dead"])
def test_a_court_whose_caller_cannot_sit_is_not_held_and_nobody_is_heard_at_it(monkeypatch, why):
    w = _town(monkeypatch, legs=1)

    def unseated(w, d):
        if d.day == 37 and DUKE in w.persons:
            for t in w.seat_holds(DUKE):
                t.until = w.tick
            if why == "dead":
                del w.persons[DUKE]
            w.discard_caches()
    _play(w, [(DUKE, 5, _act("cv", "convene", subject=VENUE, when=0, day=40)), (DUKE, 37, _act("x", "survey", via=None, subject="x")),
              (PARTY, 40, _act("sp", "speak", actor=PARTY, via=None, subject=PARTY))], watch=unseated)
    assert [(e.kind, e.observed[0].value) for e in w.log if e.kind.startswith("sitting.")][:1] == [("sitting.unkept", why)]
    assert _date(w)["closed"] and not any(a.verb == "speak" for a in w.acts) and not _judged(w)
    assert world_q.waiting_matters(w, VENUE) == [PARTY], "his case waits for another court"


def test_a_court_a_man_calls_over_his_own_case_waits_for_another_judge(monkeypatch):
    w = _town(monkeypatch, legs=1)
    _seat_a_judge(w, PARTY)
    _stands(w, DUKE, ELSEWHERE)
    call = Act("cv", PARTY, "convene", payload={"subject": VENUE, "when": 0, "day": 40}, via="off_second")
    _play(w, [(PARTY, 5, call), (DUKE, 19, _act("long", "research", via=None, subject="S"))], watch=lambda w, d: w.persons[DUKE].ledger.clear() if d.day in (19, 37) else None)
    told = {(e.kind, e.observed[0].value) for e in w.log if e.kind.startswith("sitting.") and e.day == 40}
    assert told == {("sitting.put_off", "no_judge")}, [(e.kind, e.day) for e in w.log if e.day == 40]


def test_a_court_called_through_a_seat_that_cannot_judge_is_held_by_a_judge_and_nobody_is_told_it_was_not(monkeypatch):
    w = _town(monkeypatch, legs=1)
    w.offices["off_marshal"] = Office("off_marshal", "Marshal", "D", ["convene"], faction="Valorsmark")
    w.offices["off_marshal"].scope_rung = "D"
    w.add_tenure(Tenure("t_marshal", OUTSIDER, "off_marshal", "hold", since=0))
    _stands(w, OUTSIDER, VENUE)
    _play(w, [(OUTSIDER, 5, Act("cv", OUTSIDER, "convene", payload={"subject": VENUE, "when": 0, "day": 40}, via="off_marshal"))])
    assert (DUKE, 40) in _judged(w) and not [e for e in w.log if e.kind.startswith("sitting.")]


@pytest.mark.parametrize("why,kind", [("comply", "sitting.put_off"), ("research", "sitting.unkept")])
def test_a_plots_motion_is_not_counted_without_its_mover(why, kind):
    from ..loop.calendar import _motions, _without_their_caller
    from .test_motion import BACKER, BRINGER, _bring_motion, _plot
    w, _plot_id = _plot()
    d, _ = _bring_motion(w)
    (date,) = [x for x in w.dates.values() if x.get("motion")]
    w.tick, d.day = date["due_at"], date["due_day"]
    here = world_q.place_of(w, BRINGER)
    away = next(r for r in sorted(w.rungs) if r.startswith("set_") and not world_q.in_court(w, BRINGER, date["venue"], {BRINGER: r}))
    _stands(w, BRINGER, away)
    w.persons[BRINGER].under_way = Underway(_act("x", why, via=None, subject="S"), away, here, (w.tick, 1), (w.tick, d.day))
    w.discard_caches()
    told = _without_their_caller(d, mint_token(w, WriteClass.ACTS), d.day)
    assert {(e.kind, d._asked[e.id]) for e in told} == {(kind, BRINGER), (kind, BACKER)}
    assert _motions(d, d.day) == ([], []), "no count, so nobody's name gets out"


@pytest.mark.parametrize("agreed", [False, True])
def test_one_who_must_leave_today_for_their_own_court_leaves_today_whatever_they_had_agreed(monkeypatch, agreed):
    w = _called(monkeypatch, 26)
    w.persons[DUKE].ledger.append(Claim("c", DUKE, "d", "date.scheduled", True, 0, "told_by", 100, "own"))
    w.acts.append(_act("cv", "convene", subject=VENUE))
    if agreed:
        w.booked.append({"act": "cv", "asker": PARTY, "asked": DUKE, "season": 0, "day": 19, "days": 1, "at": ELSEWHERE, "acts": [], "occasion": (), "forgone": ()})
    d, left = SeasonDriver(w), []

    def choose(p, v, s, ask):
        if p.id != DUKE or ask().court is None:
            return []
        left.append(d.day)
        return [_act("ride", "move", via=None, subject=ask().court, to=ask().court)]
    d.season(choose, None, contest_max_depth=1)
    assert left[:1] == [19] and next(a for a in w.acts if a.id == "ride" or a.verb == "move").day == 19


@pytest.mark.parametrize("due,until,done", [(30, 18, False), (50, 25, False), (30, 18, True)], ids=["would-be-late", "still-in-time", "on-its-last-day"])
def test_a_visit_makes_their_work_no_longer_where_they_would_then_be_late_for_their_own_court(monkeypatch, due, until, done):
    w = _called(monkeypatch, due)
    w.persons[DUKE].under_way = Underway(Act("long", DUKE, "research", payload={"subject": "S"}, form=WORK), ELSEWHERE, ELSEWHERE, (0, 1), (0, until - (due == 50)))
    _stands(w, PARTY, ELSEWHERE)
    met = Act("m", PARTY, "interview", payload={"subject": DUKE, "to": DUKE}, form=MET)
    day = until if done else 10
    _kept, ends, given = work_due(w, mint_token(w, WriteClass.ACTS), day, {"m": Scene("m", PARTY, [met], day=day, days=1)}, {})
    assert given == {DUKE: 1} and w.persons[DUKE].under_way.until == (0, until) and [a.id for a in ends] == ["long"] * done


def test_one_who_must_ride_to_their_own_court_sits_at_no_other_on_the_days_of_the_road(monkeypatch):
    w = _called(monkeypatch, 26, VENUE)
    w.dates["d"]["venue"] = ELSEWHERE
    w.dates["e"] = {**w.dates["d"], "id": "e", "venue": VENUE, "due_day": 19, "caller": OUTSIDER}
    w.persons[DUKE].ledger.extend(Claim(c, DUKE, c, "date.scheduled", True, 0, "told_by", 100, "own") for c in ("d", "e"))
    w.discard_caches()
    courts = lambda: [did for did, _when in world_q.courts_of(w, w.persons[DUKE], (0, 19))]
    assert courts() == ["d"]
    w.dates["d"]["due_day"] = 60
    assert courts() == ["e", "d"]


def test_a_judge_who_believes_the_accused_dead_still_rules_on_the_case_before_them(monkeypatch):
    w = _town(monkeypatch)
    w.persons[DUKE].ledger.append(Claim("lie", DUKE, PARTY, "exists:Person", 0, w.tick, "firsthand", 100, "own", lap=90))
    p = w.persons[DUKE]
    (hearing,) = world_q.hearings_before(w, p, (PARTY,))
    for hearings, offered in (((hearing,), True), ((), False)):
        q = Question("q", "need", (PARTY,), PARTY, classes=((PARTY, PARTY_CLASS),), hearings=hearings)
        formed = {c.verb for c in opening_set(p, View(p.id, [], w.fixtures.get("view_k"), q), q, w.fixtures)}
        assert ("determine" in formed) is offered


def test_a_day_is_named_with_the_road_from_their_other_named_days_left_free(monkeypatch):
    w = _called(monkeypatch, 30, VENUE)
    first = lambda on, venue: world_q.first_court_day(w, DUKE, (0, on), venue)
    assert [first(on, ELSEWHERE) for on in (20, 21, 33)] == [(0, 20), (0, 40), (0, 40)], "a week each way, and three days to sit"
    assert first(21, VENUE) == (0, 21) and first(28, VENUE) == (0, 33)


def test_a_case_nobody_there_may_judge_is_not_argued_and_waits_for_another_court(monkeypatch):
    """Two cases are on one list. The one judge who comes may hear OUTSIDER's and not PARTY's."""
    w = _called(monkeypatch, 30, VENUE)
    w.dates["d"]["list"] = (PARTY, OUTSIDER)
    for item in world_q.docketed(w, PARTY):
        item["date"] = "d"
    w.docket.append({**world_q.docketed(w, PARTY)[0], "matter": OUTSIDER})
    monkeypatch.setattr(world_q, "judges_at", lambda w, did, matter: {DUKE} if matter == OUTSIDER else set())
    d = SeasonDriver(w)
    d.day = 30
    speaks = {who: Scene(who, who, [Act(who, who, "speak", payload={"subject": who}, form=SITTING)], day=30) for who in (PARTY, OUTSIDER)}
    d.fall_due(mint_token(w, WriteClass.ACTS), 30)
    kept, _ends, _given = work_due(w, mint_token(w, WriteClass.ACTS), 30, speaks, {})
    assert set(kept) == {OUTSIDER} and not w.dates["d"].get("closed")

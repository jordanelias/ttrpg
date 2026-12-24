"""v17 M.D6: COURTS BY DAY. A court called today sits on a day its summons can reach and those it calls can keep, in this season if there is one.

The world is `test_u7_remit.py`'s: the Duke judges at `S`, and `JUDGE` is given a second judging seat over it. `S` is the one town, so a road is planted where a test needs one."""

from __future__ import annotations

import pytest

from ..loop.driver import SeasonDriver
from ..queries import world_q
from ..state.carriers import Office, Rung, Tenure
from .test_u7_remit import DUKE, OPENS, OUTSIDER, PARTY, SEAT, _act, _fold, _kinds, _knows, _open, _world

VENUE, ELSEWHERE = "S", "S2"


def _town(monkeypatch, legs=3):
    """The world, a matter waiting at `VENUE`, and a second town `legs` away in which nobody lives yet."""
    w, d = _world()
    w.rungs[ELSEWHERE] = Rung(ELSEWHERE, "settlement")
    w.add_tenure(Tenure("t_town", ELSEWHERE, "D", "contain", since=0))

    def road(w, a, b, kind="traveller"):
        here, there = world_q.settlement_at(w, a), world_q.settlement_at(w, b)
        return 0 if here == there else legs * w.fixtures.get(f"days_per_leg_{kind}")
    from ..loop import effects_migration
    for mod in (world_q, effects_migration):
        monkeypatch.setattr(mod, "road_days", road)
    assert _kinds(_fold(w, d, _open("oc"))) == ["case.opened"]
    return w


def _stands(w, pid, rung):
    for t in w.persons[pid].tenures:
        if t.kind == "contain" and t.live:
            t.object = rung


def _seat_a_judge(w, pid):
    """`pid` holds a second seat that judges over all the Duke's does."""
    w.offices["off_second"] = Office("off_second", "Second Duke", "D", ["convene", "determine"], faction="Valorsmark")
    w.offices["off_second"].scope_rung = "D"
    w.add_tenure(Tenure("t_second", pid, "off_second", "hold", since=0))
    assert set(world_q.judging_set(w, VENUE)) == {DUKE, pid}


def _play(w, plan, watch=None):
    """`plan`: `[(person, day, Act)]`, each done in the stretch that holds its day; whoever has a sitting before him judges it. Returns `{(person, first day): his allowance}`."""
    d, seen = SeasonDriver(w), {}

    def choose(p, v, s, ask):
        seen[p.id, d.day] = ask()
        acts = [a for who, day, a in plan if who == p.id and d.day <= day <= d.day + 17]
        return acts + [_act(f"det_{p.id}", "determine", actor=p.id, via=seat, subject=m) for _did, _c, ms in world_q.sittings_before(w, w.persons[p.id]) for m in ms
                       for seat in [next(t.object for t in w.persons[p.id].tenures if t.kind == "hold" and t.live and t.object in w.offices)]]
    resolve = d.resolve

    def resolving(token, acts, depth, scenes=None):
        if watch is not None:
            watch(w, d)
        return resolve(token, acts, depth, scenes=scenes)
    d.resolve = resolving
    d.season(choose, None, contest_max_depth=1)
    return seen


def _judged(w):
    return [(a.actor, a.day) for a in w.acts if a.verb == "determine"]


def _date(w):
    (d,) = w.dates.values()
    return d


def test_a_court_called_on_day_5_for_day_40_sits_that_day_and_takes_three_of_the_judge(monkeypatch):
    w = _town(monkeypatch)
    seen = _play(w, [(DUKE, 5, _act("cv", "convene", subject=VENUE, when=0, day=40))])
    assert (_date(w)["due_at"], _date(w)["due_day"]) == (0, 40) and PARTY in _date(w)["called"]
    assert [(e.day, e.kind) for e in w.log if e.kind == "date.fired"] == [(40, "date.fired")]
    assert _judged(w)[0] == (DUKE, 40), _judged(w)
    here = {day: seen[DUKE, day].end - seen[DUKE, day].day + 1 for day in (19, 37, 55)}
    assert here == {19: 72 - 3, 37: 54 - 3, 55: 36}, "the three days are gone from his calendar from the day he called it"
    met = {day: int(seen[DUKE, day]) for day in (1, 19, 73)}
    assert met[19] == met[73] == met[1] - 1, "and it is one of his five"


def test_what_he_does_on_the_days_of_a_sitting_is_nothing_else(monkeypatch):
    w = _town(monkeypatch)
    _play(w, [(DUKE, 5, _act("cv", "convene", subject=VENUE, when=0, day=40)), *((DUKE, 37, _act(f"s{n}", "survey", via=None, subject=f"x{n}")) for n in range(6))])
    assert sorted(a.day for a in w.acts if a.verb == "survey") == [37, 38, 39, 43, 44, 45]


def test_a_day_before_the_furthest_judge_can_be_there_is_refused(monkeypatch):
    """Called on day 1 with a judge three legs off: the rider is with him on day 10, he next chooses on day 19, and is 21 days on the road."""
    w = _town(monkeypatch)
    _seat_a_judge(w, OUTSIDER)
    _stands(w, OUTSIDER, ELSEWHERE)
    early, w2 = _act("cv", "convene", subject=VENUE, when=0, day=39), w
    _play(w2, [(DUKE, 1, early)])
    assert w2.dates == {} and [e.kind for e in w2.log if "cv" in e.causes] == ["convene.refused"]
    w = _town(monkeypatch)
    _seat_a_judge(w, OUTSIDER)
    _stands(w, OUTSIDER, ELSEWHERE)
    _play(w, [(DUKE, 1, _act("cv", "convene", subject=VENUE))])
    assert (_date(w)["due_at"], _date(w)["due_day"]) == (0, 40), "a caller who names no day has the earliest"


def test_an_order_where_all_are_his_own_and_one_letter_where_one_is_not(monkeypatch):
    for mine, form in ((True, "order"), (False, "wrote")):
        with pytest.MonkeyPatch.context() as mp:
            w = _town(mp)
            mp.setattr(world_q, "under", lambda w, giver, via, who: mine or who != PARTY)
            seen = _play(w, [(DUKE, 5, _act("cv", "convene", subject=VENUE, when=0, day=40))])
            assert next(a for a in w.acts if a.verb == "convene").form == form
            assert seen[DUKE, 19].wrote == seen[DUKE, 1].wrote - (not mine)


def test_a_judge_who_is_not_there_is_not_on_the_bench(monkeypatch):
    w = _town(monkeypatch)
    _seat_a_judge(w, OUTSIDER)
    _stands(w, OUTSIDER, VENUE)
    rd = world_q.WorldReader(w, DUKE, via=SEAT)
    assert rd.read(PARTY, "bench.size") == 2
    _stands(w, OUTSIDER, ELSEWHERE)
    assert rd.read(PARTY, "bench.size") == 1


def test_two_courts_of_one_seat_and_place_are_two(monkeypatch):
    w = _town(monkeypatch)
    d = SeasonDriver(w)
    for key, day, kind in (("c1", 40, "date.scheduled"), ("c2", 60, "date.scheduled"), ("c3", 60, "convene.refused")):
        assert _kinds(_fold(w, d, _act(key, "convene", subject=VENUE, when=0, day=day))) == [kind]
    assert [x["due_day"] for x in w.dates.values()] == [40, 60]


def test_a_judge_far_off_rides_to_the_court_he_is_called_to_and_judges_the_day_he_arrives(monkeypatch):
    """The chooser's own part: the road to the court comes before anything he would rather do, and what he will do at it is chosen from the road."""
    from ..boot.chooser import chooser
    from ..harness.flat_fold import journeys_arrive
    journeys_arrive(monkeypatch)
    w = _town(monkeypatch)
    _seat_a_judge(w, OUTSIDER)
    _stands(w, OUTSIDER, ELSEWHERE)
    _knows(w, OUTSIDER, PARTY)
    d, real, done = SeasonDriver(w), chooser(w, verbs=frozenset({"move", "determine"})), []

    def choose(p, v, s, ask):
        if p.id == DUKE:
            return [_act("cv", "convene", subject=VENUE)] if d.day == 1 else []
        if p.id != OUTSIDER or d.day < 19:
            return []
        out = real(p, v, s, ask)
        done.extend((d.day, a.verb, a.day) for sc in out for a in sc.acts)
        return [sc for sc in out if any(a.verb in ("move", "determine") for a in sc.acts)]
    d.season(choose, None, contest_max_depth=1)
    his = [(a.verb, a.day) for a in w.acts if a.actor == OUTSIDER]
    assert ("move", 19) in his and [e.day for e in w.log if e.kind == "travel.moved"][:1] == [40], (his, done)
    assert all(day == 40 for verb, day in his if verb == "determine") and any(verb == "determine" for verb, _day in his), (his, done)

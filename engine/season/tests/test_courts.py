"""v17 M.D6: COURTS BY DAY. A court called today sits on a day its summons can reach and those it calls can keep, in this season if there is one.

The world is `test_u7_remit.py`'s: the Duke judges at `S`, and `JUDGE` is given a second judging seat over it. `S` is the one town, so a road is planted where a test needs one."""

from __future__ import annotations

import pytest

from ..harness import probes as P
from ..loop.driver import SeasonDriver
from ..queries import world_q
from ..state.carriers import Candidate, Claim, Office, Rung, Tenure, Underway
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
    """`(judge, day)` of each sitting that came to something: an act refused, or a bench found empty, is none."""
    out = []
    for e in w.log:
        a = next((w.acts.get(c) for c in e.causes if w.acts.get(c) is not None), None)
        if a is not None and a.verb == "determine" and e.kind.startswith("matter."):
            out.append((a.actor, e.day))
    return out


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


def test_a_party_who_is_in_another_town_is_judged_without_being_there(monkeypatch):
    w = _town(monkeypatch)
    _stands(w, PARTY, ELSEWHERE)          # the court is the duchy's, which holds both towns
    _play(w, [(DUKE, 5, _act("cv", "convene", subject="D", when=0, day=40))])
    assert _judged(w)[:1] == [(DUKE, 40)]


@pytest.mark.parametrize("arrives,judged", [(38, True), (41, False)])
def test_a_party_riding_to_the_court_is_judged_if_he_is_there_by_its_day(monkeypatch, arrives, judged):
    """The court of day 40 is judged by a man who plans that stretch on day 37, with the party, called while he was in town and gone since, riding back. CONTROL: one a day late is judged by nobody."""
    w = _town(monkeypatch)
    offered = {}

    def rides(w, d):
        p = w.persons[PARTY]
        if d.day == 37:
            offered[d.day] = [(m, seat) for m, seat, _paper in world_q.hearings_before(w, w.persons[DUKE], world_q.parties_before(w, w.persons[DUKE]))]
        if d.day == 19 and p.under_way is None:
            for t in p.tenures:
                if t.kind == "contain" and t.live:
                    t.until = w.tick
            p.under_way = Underway(w.acts.append(_act("ride", "move", actor=PARTY, subject=VENUE)), None, ELSEWHERE, (0, 19), (0, arrives), to=VENUE, by=(VENUE,))
            w.discard_caches()
    _play(w, [(DUKE, 5, _act("cv", "convene", subject=VENUE, when=0, day=40)), *((DUKE, n, _act(f"s{n}", "survey", via=None, subject=f"x{n}")) for n in (19, 37))], watch=rides)
    assert offered[37] == ([(PARTY, SEAT)] if judged else []), offered
    assert bool([j for j in _judged(w) if j[1] == 40]) is judged, (_judged(w), [(e.kind, e.day) for e in w.log if e.day in (38, 40, 41)])


@pytest.mark.parametrize("judges", [True, False])
def test_a_judge_at_long_work_judges_a_party_who_is_away_and_works_three_days_longer(monkeypatch, judges):
    """v18 DAYS/1: the court sits where he works. He judges a man who is in another town, and its three days are added to the work though he judge nothing."""
    from ..data.days import WORK
    from ..state.carriers import Underway
    w, ended = _town(monkeypatch), []
    _stands(w, PARTY, ELSEWHERE)
    d = SeasonDriver(w)
    here = world_q.place_of(w, DUKE)

    def choose(p, v, s, ask):
        if p.id != DUKE:
            return []
        if d.day == 1:
            return [_act("cv", "convene", subject="D", when=0, day=40)]
        if d.day == 19:
            w.persons[DUKE].under_way = Underway(_act("long", "research", via=None, subject="S"), here, here, (0, 19), (0, 60))
        return [_act("det", "determine", subject=m) for _did, _c, ms in world_q.sittings_before(w, w.persons[DUKE]) for m in ms] if judges else []
    keep = d.keep_day
    d.keep_day = lambda day: (ended.append((day, w.persons[DUKE].under_way and w.persons[DUKE].under_way.until)), keep(day))[1]
    d.season(choose, None, contest_max_depth=1)
    assert dict(ended)[40] == (0, 63), ended
    assert bool([j for j in _judged(w) if j == (DUKE, 40)]) is judges


def test_two_matters_at_two_courts_of_one_stretch_are_each_judged_on_their_own_day(monkeypatch):
    w = _town(monkeypatch)
    _knows(w, DUKE, "p_low")
    assert _kinds(_fold(w, SeasonDriver(w), _open("oc2", subject="p_low"))) == ["case.opened"]
    _play(w, [(DUKE, 5, _act("c1", "convene", subject=VENUE, when=0, day=40)), (DUKE, 5, _act("c2", "convene", subject=VENUE, when=0, day=45))])
    assert [day for _who, day in _judged(w)][:2] == [40, 45], _judged(w)


@pytest.mark.parametrize("visited", [False, True])
def test_a_sitting_that_runs_into_the_next_stretch_keeps_its_days(monkeypatch, visited):
    w = _town(monkeypatch)
    callers = [("p_low", 37, _act("t1", "tie", actor="p_low", via=None, subject=DUKE, to=DUKE))] if visited else []        # one who asks a day of him in the stretch it opens in
    _play(w, [*callers, (DUKE, 5, _act("cv", "convene", subject=VENUE, when=0, day=54)), *((DUKE, 55, _act(f"s{n}", "survey", via=None, subject=f"x{n}")) for n in range(2))])
    assert _judged(w)[0] == (DUKE, 54) and [a.day for a in w.acts if a.verb == "survey"] == [57, 58], [(a.verb, a.day) for a in w.acts]


def test_a_court_he_calls_is_one_of_his_five_meetings_as_he_packs():
    from ..data.days import MET, ORDER, Reach
    from ..decision.budget import Allowance
    from ..decision.choose import pack_scenes
    w = P.tiny_world()
    reach = lambda verb, payload, via: Reach(ORDER, 0, None, True, calls=True) if verb == "convene" else Reach(MET, 1, payload["subject"])
    ranked = [Candidate("convene", VENUE), Candidate("interrogate", "p_low"), Candidate("interrogate", "p_mid"), Candidate("convene", "S")]      # v19 FREE WORDS: acts that cost a scene, as a court does
    got = pack_scenes(w.persons[DUKE], ranked, Allowance(2, wrote=5, day=1, last=18, end=90, reach=reach), w.fixtures, lambda *a: ":".join(a))
    assert [(a.verb, a.payload["subject"]) for sc in got for a in sc.acts] == [("convene", VENUE), ("interrogate", "p_low")]


def test_a_court_called_in_the_last_stretch_is_none_of_this_seasons_five(monkeypatch):
    w, read = _town(monkeypatch), {}
    d = SeasonDriver(w)

    def choose(p, v, s, ask):
        if p.id == DUKE:
            read[d.day] = world_q.reach_query(w, w.persons[DUKE], {})("convene", {"subject": VENUE}, SEAT).calls
        return []
    d.season(choose, None, contest_max_depth=1)
    assert read == {1: True, 19: True, 37: True, 55: True, 73: False}


def test_an_earlier_promise_stands_against_a_court_he_would_have_to_ride_to(monkeypatch):
    """He is called to `VENUE` for day 40 and then, 21 days off, for day 45: he keeps the first, and does not ride."""
    w = _town(monkeypatch)
    p = w.persons[DUKE]
    for n, (did, venue, day) in enumerate((("d1", VENUE, 40), ("d2", ELSEWHERE, 45))):
        w.dates[did] = {"id": did, "venue": venue, "holder": SEAT, "due_at": 0, "due_day": day, "called": (DUKE,)}
        p.ledger.append(Claim(f"c_{did}", DUKE, did, "date.scheduled", True, 0, "told_by", 100, "own", n + 1))
    assert world_q.courts_of(w, p) == [("d1", (0, 40))]
    p.ledger[:] = [c for c in p.ledger if c.id != "c_d1"]
    assert world_q.courts_of(w, p) == [("d2", (0, 45))], "CONTROL: with the first unheard of he would go"


def test_a_day_named_past_the_season_is_one_of_the_next_and_a_refused_day_costs_nothing(monkeypatch):
    w = _town(monkeypatch)
    _play(w, [(DUKE, 5, _act("c0", "convene", subject=VENUE, when=0, day=7)), (DUKE, 20, _act("c1", "convene", subject=VENUE, when=0, day=95))])
    assert (_date(w)["due_at"], _date(w)["due_day"]) == (1, 5)


def test_two_courts_of_one_seat_and_place_are_two(monkeypatch):
    w = _town(monkeypatch)
    d = SeasonDriver(w)
    for key, day, kind in (("c1", 40, "date.scheduled"), ("c2", 60, "date.scheduled"), ("c3", 60, "convene.refused")):
        assert _kinds(_fold(w, d, _act(key, "convene", subject=VENUE, when=0, day=day))) == [kind]
    assert [x["due_day"] for x in w.dates.values()] == [40, 60]


@pytest.mark.parametrize("seated,land", [(False, False), (True, False), (False, True)])
def test_a_judge_far_off_rides_to_the_court_he_is_called_to_and_judges_the_day_he_arrives(monkeypatch, seated, land):
    """The chooser's own part: the road to the court comes before anything he would rather do, and what he will do at it is chosen from the road. A player in his seat who takes the
    whole offer does the same, having been shown the road first. `land`: the court is the territory's that holds the town, which nobody can ride to; he rides to the town."""
    from ..boot.chooser import chooser
    from ..harness.play_surface import seen_at
    from ..boot.chooser import seat_space
    from ..harness.flat_fold import journeys_arrive
    journeys_arrive(monkeypatch)
    w = _town(monkeypatch)
    _seat_a_judge(w, OUTSIDER)
    _stands(w, OUTSIDER, ELSEWHERE)
    _knows(w, OUTSIDER, PARTY)
    if land:
        w.rungs["T"] = Rung("T", "territory")
        next(t for t in w.tenures if t.subject == VENUE and t.kind == "contain").object = "T"
        w.add_tenure(Tenure("t_land", "T", "D", "contain", since=0))
        w.discard_caches()
    verbs, shown = frozenset({"move", "determine"}), []

    def whole(sheet):
        shown.append([(r.candidate.verb, r.candidate.subject, r.reach.form) for r in seen_at(w, sheet, verbs)[2].rows])
        assert len(shown[-1]) == len(sheet.candidates), "the rows shown are the ones a pick names"
        return range(len(sheet.candidates))
    d, real, done = SeasonDriver(w), seat_space(w, whole, verbs) if seated else chooser(w, verbs=verbs), []

    def choose(p, v, s, ask):
        if p.id == DUKE:
            return [_act("cv", "convene", subject="T" if land else VENUE)] if d.day == 1 else []
        if p.id != OUTSIDER or d.day < 19:
            return []
        out = real(p, v, s, ask)
        done.extend((d.day, a.verb, a.day) for sc in out for a in sc.acts)
        return [sc for sc in out if any(a.verb in ("move", "determine") for a in sc.acts)]
    d.season(choose, None, contest_max_depth=1)
    assert not seated or ("move", VENUE, "road") in [rows[0] for rows in shown if rows], shown
    assert _judged(w)[0] == (OUTSIDER, 40), _judged(w)
    his = [(a.verb, a.day) for a in w.acts if a.actor == OUTSIDER]
    assert ("move", 19) in his and [e.day for e in w.log if e.kind == "travel.moved"][:1] == [40], (his, done)
    assert all(day == 40 for verb, day in his if verb == "determine") and any(verb == "determine" for verb, _day in his), (his, done)

"""v17 M.D6: COURTS BY DAY. A court called today sits on a day its summons can reach and those it calls can keep, in this season if there is one.

The world is `test_u7_remit.py`'s: the Duke judges at `S`, and `JUDGE` is given a second judging seat over it. `S` is the one town, so a road is planted where a test needs one."""

from __future__ import annotations

import pytest

from ..data.requires import BROUGHT_KEY
from ..harness import probes as P
from ..loop.driver import SeasonDriver
from ..queries import world_q
from ..state.carriers import Candidate, Claim, Office, Rung, Tenure, Underway
from .test_u7_remit import _judge_no_ruler, DUKE, OPENS, OUTSIDER, PARTY, SEAT, _act, _fold, _kinds, _knows, _open, _world

VENUE, ELSEWHERE = "S", "S2"


def _town(monkeypatch, legs=3):
    """The world, a matter waiting at `VENUE`, and a second town `legs` away in which nobody lives yet."""
    w, d = _world()
    _judge_no_ruler(w)
    w.rungs[ELSEWHERE] = Rung(ELSEWHERE, "settlement")
    w.add_tenure(Tenure("t_town", ELSEWHERE, "D", "contain", since=0))

    def road(w, a, b, kind="traveller", knower=None, tick=None):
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

    def resolving(token, acts, *rest, **named):
        if watch is not None:
            watch(w, d)
        return resolve(token, acts, *rest, **named)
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


@pytest.mark.parametrize("arrives,word,snow,judged", [(38, True, False, True), (41, True, False, True), (41, False, False, False), (41, True, True, False)],
                         ids=["in-time", "gone-told", "gone-with-no-word", "late-by-snow-alone"])
def test_the_road_is_no_refuge_from_a_court_whose_word_reached_him(monkeypatch, arrives, word, snow, judged):
    """The court of day 40 is judged by a man who plans that stretch on day 37, with the party, called while he was in town and gone since. v19 COURT (CRT-064): still on the road on the day, he is ruled on at the
    court of the place he left; CONTROL: with no word of it he is not. v19 ROADS: one the season's cards alone make late is waited for."""
    w = _town(monkeypatch)
    if snow:        # the same road, three days longer than with no card on it
        monkeypatch.setattr(world_q, "road_days", lambda w, a, b, kind="traveller", knower=None, tick=None: 7 if tick == world_q.NO_CARDS else 10)
    _seat_a_judge(w, next(x for x in w.persons if x not in (DUKE, PARTY)))      # a second judge in the room: one judge alone decides nothing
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
            if not word:
                p.ledger[:] = [c for c in p.ledger if c.subject not in w.dates]
            w.discard_caches()
    _play(w, [(DUKE, 5, _act("cv", "convene", subject=VENUE, when=0, day=40)), *((DUKE, n, _act(f"s{n}", "survey", via=None, subject=f"x{n}")) for n in (19, 37))], watch=rides)
    assert offered[37] == [(PARTY, SEAT)], offered
    assert bool([j for j in _judged(w) if j[1] == 40]) is judged, (_judged(w), [(e.kind, e.day) for e in w.log if e.day in (38, 40, 41)])


@pytest.mark.parametrize("calm,judged", [(7, False), (60, True)], ids=["home-by-the-cards", "home-too-far-anyway"])
def test_one_who_stays_at_home_is_waited_for_only_where_the_cards_alone_keep_them(monkeypatch, calm, judged):
    """game-state. v19 ROADS: called from another town to the court of day 40. The season's road takes 60 days; with no card on it, `calm`."""
    w = _town(monkeypatch)
    _seat_a_judge(w, next(x for x in w.persons if x not in (DUKE, PARTY)))
    monkeypatch.setattr(world_q, "road_days", lambda w, a, b, kind="traveller", knower=None, tick=None: 0 if world_q.settlement_at(w, a) == world_q.settlement_at(w, b) else calm if tick == world_q.NO_CARDS else 60)

    def stays(w, d):
        if d.day == 19 and world_q.settlement_at(w, world_q.place_of(w, PARTY)) == VENUE:
            _stands(w, PARTY, ELSEWHERE)
    _play(w, [(DUKE, 5, _act("cv", "convene", subject=VENUE, when=0, day=40)), *((DUKE, n, _act(f"s{n}", "survey", via=None, subject=f"x{n}")) for n in (19, 37))], watch=stays)
    assert bool([j for j in _judged(w) if j[1] == 40]) is judged, _judged(w)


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


def _opened_as_the_stretch_of_day_19_folds(w, done):
    """A case on `p_low` opened on day 19 before anything chosen that stretch is folded: after the first court was called, and before the second."""
    def watch(w, d):
        if d.day == 19 and not done:
            done.extend(_kinds(_fold(w, SeasonDriver(w), _open("oc2", subject="p_low"))))
    return watch


def test_two_matters_at_two_courts_of_one_stretch_are_each_judged_on_their_own_day(monkeypatch):
    """v19 COURT (D2): a court takes every case waiting for it, so the second court is called for a case opened after the first was."""
    w, done = _town(monkeypatch), []
    _knows(w, DUKE, "p_low")
    _play(w, [(DUKE, 5, _act("c1", "convene", subject=VENUE, when=0, day=40)), (DUKE, 20, _act("c2", "convene", subject=VENUE, when=0, day=45))], watch=_opened_as_the_stretch_of_day_19_folds(w, done))
    assert [day for _who, day in _judged(w)][:2] == [40, 45], (done, _judged(w))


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


def test_a_day_refused_for_a_road_the_caller_has_not_heard_of_says_it_was_too_soon(monkeypatch):
    """game-state. The day the caller could reckon is lawful; a card on the road, unheard, puts the court's own later."""
    w = _town(monkeypatch)
    _seat_a_judge(w, OUTSIDER)
    _stands(w, OUTSIDER, ELSEWHERE)

    def road(w, a, b, kind="traveller", knower=None, tick=None):
        here, there = world_q.settlement_at(w, a), world_q.settlement_at(w, b)
        return 0 if here == there else 3 * w.fixtures.get(f"days_per_leg_{kind}") * (1 if knower is not None else 2)
    monkeypatch.setattr(world_q, "road_days", road)
    _play(w, [(DUKE, 1, _act("cv", "convene", subject=VENUE, when=0, day=40))])
    said = [o.predicate for e in w.log if "cv" in e.causes and e.kind == "convene.refused" for o in e.observed]
    assert w.dates == {} and any("too soon for the journey" in p for p in said), said


def test_a_day_named_past_the_season_is_one_of_the_next_and_a_refused_day_costs_nothing(monkeypatch):
    w = _town(monkeypatch)
    _play(w, [(DUKE, 5, _act("c0", "convene", subject=VENUE, when=0, day=7)), (DUKE, 20, _act("c1", "convene", subject=VENUE, when=0, day=95))])
    assert (_date(w)["due_at"], _date(w)["due_day"]) == (1, 5)


def test_two_courts_of_one_seat_and_place_are_two(monkeypatch):
    w = _town(monkeypatch)
    d = SeasonDriver(w)
    _knows(w, DUKE, "p_low")
    for key, day, kind in (("c1", 40, "date.scheduled"), ("c2", 60, "date.scheduled"), ("c3", 60, "convene.refused")):
        assert _kinds(_fold(w, d, _act(key, "convene", subject=VENUE, when=0, day=day))) == [kind]
        if key == "c1":          # v19 COURT: a second court is called only for a second thing that waits
            assert _kinds(_fold(w, d, _open("oc2", subject="p_low"))) == ["case.opened"]
    assert [x["due_day"] for x in w.dates.values()] == [40, 60]


def _brought_by(w, pid):
    """The waiting case is `pid`'s: `test_u7_remit.py`'s opener is the judge himself."""
    rec = w.records["rec:oc"]
    rec.subject_matter = {**rec.subject_matter, "accuser": pid}


def test_a_court_is_called_only_where_something_waits_and_its_list_is_who_it_calls(monkeypatch):
    w, d = _world()
    assert _kinds(_fold(w, d, _act("c0", "convene", subject=VENUE))) == ["convene.refused"] and w.dates == {}
    w = _town(monkeypatch)
    d = SeasonDriver(w)
    assert _kinds(_fold(w, d, _act("c1", "convene", subject=VENUE, when=0, day=40))) == ["date.scheduled"]
    assert _kinds(_fold(w, d, _act("c2", "convene", subject=VENUE, when=0, day=60))) == ["convene.refused"], "nothing else waits: it is on a list already"
    w = _town(monkeypatch)
    _brought_by(w, "p_low")
    _knows(w, DUKE, "p_low")
    listed, done = [], []
    late = _opened_as_the_stretch_of_day_19_folds(w, done)

    def watch(w, d):
        late(w, d)
        if d.day == 40:
            listed.append([(i["matter"], i["date"]) for i in w.docket if i["matter"] is not None])
    _play(w, [(DUKE, 1, _act("c1", "convene", subject=VENUE, when=0, day=40))], watch=watch)
    first = _date(w)
    assert first["list"] == (PARTY,) and {DUKE, PARTY, "p_low"} <= set(first["called"]), first
    assert listed[0] == [(PARTY, first["id"]), ("p_low", None)], (done, listed)          # the case opened after the call is on no court that was told nothing of it
    assert [day for _who, day in _judged(w)] == [40], _judged(w)


def test_the_one_who_brought_the_case_is_asked_on_the_courts_day_and_speaks_before_the_ruling(monkeypatch):
    w = _town(monkeypatch)
    _brought_by(w, "p_low")
    asked, shut = {}, {}
    d = SeasonDriver(w)

    def choose(p, v, s, ask):
        if p.id == DUKE:
            if d.day == 1:
                return [_act("cv", "convene", subject=VENUE, when=0, day=40)]
            return [_act("det", "determine", subject=m, **{BROUGHT_KEY: True}) for _did, _c, ms in world_q.sittings_before(w, w.persons[p.id]) for m in ms] if d.day == 37 else []      # a brought case: ruled only once spoken to
        if p.id != "p_low":
            return []
        sits = [c for c in world_q.courts_of(w, w.persons["p_low"]) if (0, d.day) <= c[1] <= (0, d.day + 17)]
        asked[d.day] = [n for q in world_q.questions_for(w, w.persons["p_low"])[:1] for n in q.occasions if n[1] == "suit"]
        shut[d.day] = world_q.reach_query(w, w.persons["p_low"], {}, sits)("speak", {"subject": PARTY}).shut
        return [_act("sp", "speak", via=None, actor="p_low", subject=PARTY)] if d.day == 37 else []
    d.season(choose, None, contest_max_depth=1)
    assert asked[37] == [(PARTY, "suit")] and not asked[19], asked
    assert [shut[day] for day in (1, 19, 37)] == [True, True, False], shut        # there is no speaking to a matter but at the court on its day
    order = [e.kind.split(".")[1] for e in w.log if e.day == 40 and e.kind.startswith("matter.") and e.degree is not None]
    said = [w.acts.get(c).verb for e in w.log if e.day == 40 and e.kind.startswith("matter.") and e.degree is not None for c in e.causes if w.acts.get(c) is not None]
    assert said == ["speak", "determine"], (said, order)


@pytest.mark.parametrize("word,party_at,brings,ruled", [(False, VENUE, "p_low", False), (True, ELSEWHERE, DUKE, False), (True, ELSEWHERE, "p_low", True)],
                         ids=["he-had-no-word", "the-judge-is-alone", "on-the-papers"])
def test_a_court_rules_on_the_papers_of_one_who_was_told_and_not_alone(monkeypatch, word, party_at, brings, ruled):
    w = _town(monkeypatch)
    _brought_by(w, brings)
    w.dates["d1"] = {"id": "d1", "venue": VENUE, "holder": SEAT, "due_at": 0, "due_day": 1, "fired": True, "caller": DUKE, "called": (DUKE, PARTY, brings), "list": (PARTY,)}
    w.docket[0]["date"] = "d1"
    _stands(w, PARTY, party_at)
    if word:
        w.persons[PARTY].ledger.append(Claim("c_word", PARTY, "d1", "date.scheduled", True, 0, "told_by", 100, "own"))
    w.discard_caches()
    assert world_q.WorldReader(w, DUKE, via=SEAT).read(PARTY, f"sitting:{DUKE}") is ruled


def test_one_who_rode_into_another_land_after_the_call_is_still_under_that_court_and_may_be_warranted_without_word_of_it(monkeypatch):
    """v19 COURT: riding away does not take a listed man from the court that listed him; and the room's rules on a ruling ask nothing of a warrant, which is how an absent man is fetched."""
    w = _town(monkeypatch)
    _brought_by(w, "p_low")
    w.dates["d1"] = {"id": "d1", "venue": VENUE, "holder": SEAT, "due_at": 0, "due_day": 1, "fired": True, "caller": DUKE, "called": (DUKE, PARTY, "p_low"), "list": (PARTY,)}
    w.docket[0]["date"] = "d1"
    w.rungs["afar"] = Rung("afar", "settlement")      # under no ground of the Duke's
    w.add_tenure(Tenure("t_afar", "afar", "K", "contain", since=0))
    _stands(w, PARTY, "afar")
    w.discard_caches()
    rd = world_q.WorldReader(w, DUKE, via=SEAT)
    assert rd.read(PARTY, f"bench:{SEAT}") is True, "the court that listed him still has him"
    assert rd.read(PARTY, f"sitting:{DUKE}") is False, "no word reached him: no ruling"
    w.persons[PARTY].ledger.append(Claim("c_word", PARTY, "d1", "date.scheduled", True, 0, "told_by", 100, "own"))
    w.discard_caches()
    assert world_q.WorldReader(w, DUKE, via=SEAT).read(PARTY, f"sitting:{DUKE}") is True


def test_calling_a_court_is_not_spent_for_the_season(monkeypatch):
    """v19 COURT: a court takes only its list and ends, so whoever called one may call there again when something waits again."""
    w = _town(monkeypatch)
    seen = _play(w, [(DUKE, 5, _act("cv", "convene", subject=VENUE))])
    assert [a for (who, day), a in seen.items() if who == DUKE and day > 18], "control: a later stretch was played"
    later = max(day for who, day in seen if who == DUKE)
    assert [k for k, d in w.dates.items() if d.get("caller") == DUKE], "control: the court was called"
    assert not seen[DUKE, later].done("convene", {"subject": VENUE}, SEAT)


def test_a_judge_at_the_court_may_call_it_for_a_case_filed_there_though_nobody_told_them(monkeypatch):
    """v19 COURT: a court's docket is its bench's own business. CONTROL: one away from the court, with no word of the filing, is offered nothing."""
    w = _town(monkeypatch)          # the Duke filed it
    _seat_a_judge(w, OUTSIDER)
    w.offices["off_second"].rung = VENUE
    w.docket[0][world_q.DOCKET_VENUE] = VENUE      # filed at that court, as a case opened in play is
    w.persons[OUTSIDER].ledger.clear()
    for stands, offered in ((VENUE, True), (ELSEWHERE, False)):
        _stands(w, OUTSIDER, stands)
        w.discard_caches()
        assert bool(world_q.matters_awaiting(w, w.persons[OUTSIDER])) is offered, (stands, world_q.stored_court(w, PARTY))


def test_a_case_is_offered_only_against_one_the_filers_seat_can_reach(monkeypatch):
    """A filing nobody in that seat may make is not offered. CONTROL: the same man standing on the seat's ground is."""
    w = _town(monkeypatch)
    w.rungs["afar"] = Rung("afar", "settlement")      # under no ground of the Duke's
    w.add_tenure(Tenure("t_afar", "afar", "K", "contain", since=0))
    for stands, offered in ((VENUE, (PARTY,)), ("afar", ())):
        _stands(w, PARTY, stands)
        w.discard_caches()
        assert world_q.within_reach(w, w.persons[DUKE], (PARTY,)) == offered, stands


def test_a_judge_who_did_not_bring_the_case_rules_first(monkeypatch):
    w = _town(monkeypatch)          # the Duke brought it
    bench = lambda who, seat: world_q.WorldReader(w, who, via=seat).read(PARTY, f"sitting:{who}")
    assert bench(DUKE, SEAT), "with no other judge there he rules it himself"
    _seat_a_judge(w, OUTSIDER)
    _stands(w, OUTSIDER, VENUE)
    w.discard_caches()
    assert not bench(DUKE, SEAT) and bench(OUTSIDER, "off_second")


def test_a_judge_calls_a_court_over_ground_he_judges_though_his_seat_stands_elsewhere(monkeypatch):
    w = _town(monkeypatch)
    w.offices["off_wide"] = Office("off_wide", "Visitor", ELSEWHERE, ["convene", "determine"], faction="Valorsmark")
    w.offices["off_wide"].scope_rung = "D"
    w.add_tenure(Tenure("t_wide", OUTSIDER, "off_wide", "hold", since=0))
    w.discard_caches()
    monkeypatch.setattr(world_q, "_docketed_in_ledger", lambda w_, p: [(None, (PARTY,))])          # he has heard it docketed
    assert world_q.matters_awaiting(w, w.persons[OUTSIDER]) == (VENUE,)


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


def _called_for_day_1(w, *called):
    """`d1`, a court of `VENUE` called for day 1 and sitting, the matter on its list, each of `called` holding word of it."""
    w.dates["d1"] = {"id": "d1", "venue": VENUE, "holder": SEAT, "due_at": 0, "due_day": 1, "fired": True, "caller": DUKE, "called": (DUKE, PARTY), "list": (PARTY,)}
    w.docket[0]["date"] = "d1"
    for pid in called:
        w.persons[pid].ledger.append(Claim(f"c_word_{pid}", pid, "d1", "date.scheduled", True, 0, "told_by", 100, "own"))
    w.discard_caches()


def test_a_bench_that_adjourns_holds_the_matter_over_to_a_new_day_of_that_court(monkeypatch):
    """v19 COURT (v17 M.B4): no sentence, the case stays, the court gets a later day, nobody rules it before that day, and it is ruled on when the day comes."""
    from dataclasses import replace as _replace

    from ..data.matrix import WriteClass
    from ..loop.driver import mint_token
    from ..queries.inputs import is_adjourned
    from ..seam import Resolution
    from .test_sc_proceeding_host import _beat, _planted

    w = _town(monkeypatch)
    d = SeasonDriver(w)
    _seat_a_judge(w, OUTSIDER)
    _stands(w, OUTSIDER, VENUE)
    _called_for_day_1(w, PARTY, OUTSIDER)
    beats = [_beat(1, "p_low", "for", 0.1), _replace(_beat(2, OUTSIDER, "against", -0.1), move="adjourn")]
    act = _act("dt1", "determine", actor=OUTSIDER, via="off_second", subject=PARTY)
    w.acts.append(act)
    out = d._fold(w, mint_token(w, WriteClass.ACTS), act, Resolution("Success", _planted(beats, ended="budget")))
    w.log.extend(out)
    assert "matter.undetermined" in _kinds(out) and "matter.determined" not in _kinds(out), _kinds(out)
    assert not [t for t in w.tenures if t.kind == "oblige" and t.subject == PARTY], "an adjourned matter is not disposed of"
    assert any(is_adjourned(st) for st in w.records["rec:oc"].stages)
    (item,) = world_q.docketed(w, PARTY)
    new = w.dates[item["date"]]
    assert item["date"] != "d1" and not new.get("fired") and (new["venue"], new["holder"]) == (VENUE, SEAT), (item, new)
    assert (new["due_at"], new["due_day"]) > (0, 3), "not on the days of the court that adjourned"
    assert not world_q.WorldReader(w, OUTSIDER, via="off_second").read(PARTY, f"sitting:{OUTSIDER}"), "nobody rules on it before its new day"
    _play(w, [])
    w.discard_caches()
    sat = [e.day for e in w.log if e.kind == "date.fired"]
    assert sat == [new["due_day"]] and [day for _who, day in _judged(w) if day == new["due_day"]], (sat, _judged(w), new)


@pytest.mark.parametrize("emptied", [True, False], ids=["emptied", "control"])
def test_a_called_court_with_nothing_left_on_its_list_does_not_sit(monkeypatch, emptied):
    w = _town(monkeypatch)

    def watch(w, d):
        if d.day == 19 and emptied:
            for item in w.docket:
                item["matter"] = None
    _play(w, [(DUKE, 5, _act("cv", "convene", subject=VENUE, when=0, day=40))], watch=watch)
    assert [e.day for e in w.log if e.kind == "date.fired"] == ([] if emptied else [40])
    (did,) = w.dates
    assert world_q.court_over(w, did)
    if emptied:
        assert not world_q.courts_of(w, w.persons[DUKE], (0, 19)), "nobody is held to a court that will not sit"


@pytest.mark.parametrize("pressed", [False, True], ids=["at-leisure", "with-a-need-he-may-not-pass-over"])
def test_an_accused_cites_the_paper_he_holds_about_himself_in_his_defence(monkeypatch, pressed):
    """v19 COURT: he is asked at the court on its day, and what he files is on his own side -- and no less where a want of his heads his questions."""
    from ..boot.chooser import chooser
    from ..queries.inputs import is_filed
    from ..state.carriers import Proposition, Question, Record
    from .test_in10_record_operands import _formed

    w = _town(monkeypatch)
    if pressed:
        w.propositions["want"] = Proposition("want", "OUGHT", DUKE, "the Duke thrives", True, 0)
        w.add_tenure(Tenure("t_want", PARTY, "want", "commit", since=0))
        monkeypatch.setattr(world_q, "opens_mandatory", lambda w_, p, pid: True)
    w.records["paper"] = Record("paper", VENUE, "petition", subject_matter={"terms": PARTY, "to": None, "from": VENUE})
    w.add_tenure(Tenure("t_paper", PARTY, "paper", "hold", since=0))
    d, real = SeasonDriver(w), chooser(w, verbs=frozenset({"speak"}))

    def choose(p, v, s, ask):
        if p.id == DUKE:
            return [_act("cv", "convene", subject=VENUE, when=0, day=40)] if d.day == 1 else []
        return real(p, v, s, ask) if p.id == PARTY else []
    d.season(choose, None, contest_max_depth=1)
    filed = [st for r in w.records.values() if r.kind == "case" for st in r.stages if is_filed(st)]
    assert [(st[2], st[4]) for st in filed if st[4] == "paper"] == [("against", "paper")], (filed, [(a.verb, a.actor, a.payload) for a in w.acts if a.verb == "speak"])

    w.records["theirs"] = Record("theirs", VENUE, "petition", subject_matter={"terms": "p_low", "to": PARTY, "from": VENUE})          # the paper of another case before them is no defence in this one
    w.add_tenure(Tenure("t_theirs", PARTY, "theirs", "hold", since=0))
    w.persons[PARTY].ledger.append(Claim("c_theirs", PARTY, "theirs", "content:petition", w.records["theirs"].subject_matter, 0, "firsthand", 100, "own"))
    q = Question("q:both", "claim_landed", (), "c_theirs", classes=(("p_low", "Matter"), (PARTY, "Matter")), occasions=(("paper", "citable"), ("theirs", "citable"), (PARTY, "suit")))
    assert [c.operands["cites"] for c in _formed(w, PARTY, q) if c.verb == "speak" and c.subject == PARTY] == [("paper",)]

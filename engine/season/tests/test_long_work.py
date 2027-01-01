"""v17 M.D8 (DAYS-WORK/1): LONG WORK. Founding, building, restoring, watching and researching take the days of their `reach:` rows and hold whoever does them in place.

A worn fabric at the settlement `S` of `probes.tiny_world`, and the man who restores it: a restore takes twenty days. The worlds are played by the real season with choosers that do one thing on one day."""

from __future__ import annotations

from dataclasses import replace

import pytest

from ..data.days import MET, WORK, YES, Reach, take_days
from ..data.fixtures import DEFAULT_FIXTURES
from ..data.matrix import Step, WriteClass
from ..data.verbs import reach_of
from ..decision.budget import Allowance
from ..decision.choose import pack_scenes
from ..epistemic import _surveil_band
from ..harness import probes as P
from ..harness.flat_fold import flat_fold
from ..loop.calendar import work_due
from ..loop.driver import SeasonDriver, mint_token
from ..queries import world_q
from ..state.carriers import EFFORT, Act, Asked, Candidate, Event, Person, Question, Record, Scene, Site, Tenure, Underway, effort_of, put_off
from ..state.ids import ROOT
from ..state.world import decode, encode
from .test_works_founding import _declare, plant_band

SMITH, GUEST = "p_high", "p_king"       # both stand in `S`
# FIXTURE EDIT, NAMED (v19 MATERIALS): the twenty days of `craft` are now the twenty days of `restore` on the same Site, worn to `WORN`; what a craft made (`goods.made`, coin) is the
# fabric rising (`site.restored`), what it was refused (`craft.refused`) is `restore.refused`.
JOB, WORN = {"subject": "site_mint", "site": "site_mint"}, 500


def _world(fixtures=DEFAULT_FIXTURES):
    w = flat_fold(P.tiny_world(fixtures))
    w.sites["site_mint"] = Site("site_mint", "S", "smithy", condition=WORN)
    del w.sites["site_seam"]            # FIXTURE EDIT, NAMED (v19 MATERIALS): it was the seam, which dug; it is a second harbour now and nothing here asks after it
    next(t for t in w.persons[GUEST].tenures if t.kind == "contain").until = w.tick
    w.add_tenure(Tenure("t_guest", GUEST, "S", "contain", since=0))
    return w


def _act(verb, who, **payload):
    return Act(f"a_{verb}_{who}_{len(payload)}", who, verb, payload=payload)


def _play(w, plan, seasons=1, on_day=None):
    """`plan`: `{(season, stretch, person): [Act, ...]}`. `on_day(w, driver)` runs at the head of each day's fold. Returns the driver."""
    d = SeasonDriver(w)
    resolve = d.resolve

    def resolving(token, acts, depth, scenes=None):
        if on_day is not None:
            on_day(w, d)
        return resolve(token, acts, depth, scenes=scenes)
    d.resolve = resolving
    for _ in range(seasons):
        d.season(lambda p, v, s, ask: plan.get((w.tick, d.lap, p.id), []), None, contest_max_depth=1)
    return d


def _made(w):
    return [(e.emitted_at, e.day) for e in w.log if e.kind == "site.restored"]


def _waits(day):
    """Acts that fill the days before `day` of a stretch: a day's survey each."""
    return [Act(f"a_wait_{n}", SMITH, "survey", payload={"subject": f"x_{n}"}) for n in range(day - 1)]


@pytest.mark.parametrize("guests,ends", [(0, 20), (1, 21)])
def test_a_restore_takes_its_twenty_days_and_one_more_for_a_visitor(guests, ends):
    w = _world()
    before = w.content_hash()
    plan = {(0, 0, SMITH): [_act("restore", SMITH, **JOB)], (0, 0, GUEST): [_act("tie", GUEST, subject=SMITH, to=SMITH)] * guests}
    seen = {}
    _play(w, plan, on_day=lambda w, d: seen.setdefault(d.day, (w.persons[SMITH].under_way, w.sites["site_mint"].condition)))
    assert _made(w) == [(0, ends)] and w.sites["site_mint"].condition > WORN, _made(w)
    assert seen[ends][0].begun == (0, 1) and seen[ends][1] == WORN, "nothing is made before the last day"
    assert w.persons[SMITH].under_way is None and w.content_hash() != before


def test_a_day_given_to_two_people_at_once_is_given_once():
    """An office holder hears several in a day: a covenant takes days 3 to 5 and another's visit falls on day 4. Three days are given, not four."""
    w = _world()
    w.persons[SMITH].under_way = Underway(_act("restore", SMITH, **JOB), "S", "S", (0, 1), (0, 20))
    lent = {}
    for day, n in ((3, 3), (4, 1), (6, 1)):
        sc = Scene(f"sc_{day}", GUEST, [Act(f"a_{day}", GUEST, "tie", payload={"to": SMITH}, form="met")], day=day, days=n, asked=Asked(SMITH, YES, (0, day), n))
        work_due(w, mint_token(w, WriteClass.ACTS), day, {sc.id: sc}, lent)
        assert w.persons[SMITH].under_way.until == (0, 24 if day == 6 else 23), day


def test_a_visitor_from_elsewhere_or_a_word_in_passing_does_not_delay_it():
    w = _world()
    next(t for t in w.persons["p_mid"].tenures if t.kind == "contain").until = w.tick
    w.add_tenure(Tenure("t_far", "p_mid", "D", "contain", since=0))
    _play(w, {(0, 0, SMITH): [_act("restore", SMITH, **JOB)], (0, 0, "p_mid"): [_act("tie", "p_mid", subject=SMITH, to=SMITH)],
              (0, 0, GUEST): [_act("challenge", GUEST, subject=SMITH, to=SMITH)]})
    assert _made(w) == [(0, 20)]


def test_while_he_works_he_meets_who_is_there_and_starts_nothing_else():
    """In the second stretch he would see his guest, survey, and begin the same restore again. He sees his guest, a day longer at the mint; the survey waits for day 22, and the same restore is not begun twice."""
    w = _world()
    second = [_act("tie", SMITH, subject=GUEST, to=GUEST), _act("survey", SMITH, subject="x"), _act("restore", SMITH, **JOB)]
    _play(w, {(0, 0, SMITH): [_act("restore", SMITH, **JOB), _act("survey", SMITH, subject="y")], (0, 1, SMITH): second})
    days = {a.verb: a.day for a in w.acts if a.actor == SMITH}
    assert days == {"restore": 21, "survey": 22, "tie": 19}, days
    assert _made(w) == [(0, 21)]


def test_work_begun_late_is_carried_over_the_season_end():
    """Begun on day 80 (the eighth of the fifth stretch), it ends on day 9 of the next season, and as it would have in a world saved and loaded between the two."""
    w = _world()
    plan = {(0, 4, SMITH): [*_waits(8), _act("restore", SMITH, **JOB)]}
    d = _play(w, plan)
    u = w.persons[SMITH].under_way
    assert _made(w) == [] and (u.begun, u.until, u.place) == ((0, 80), (1, 9), "S")
    saved = decode(encode(w, None), w.fixtures).world
    for x in (d, SeasonDriver(saved)):
        x.season(P.NOCHOOSE, None, contest_max_depth=1)
    assert _made(w) == [(1, 9)] and saved.content_hash() == w.content_hash()


def test_a_visitor_who_dies_on_the_way_to_his_day_takes_none_of_the_workers():
    """The guest was to see the smith at his work on day 2 and dies on day 1: the season goes on, and the work is not a day longer."""
    w = _world()
    plan = {(0, 0, SMITH): [_act("restore", SMITH, **JOB)], (0, 0, GUEST): [_act("survey", GUEST, subject="y"), _act("tie", GUEST, subject=SMITH, to=SMITH)]}
    _play(w, plan, on_day=lambda w, d: w.persons.pop(GUEST, None) if d.day == 1 else None)
    assert GUEST not in w.persons and _made(w) == [(0, 20)]


def test_a_watch_ended_in_the_stretch_is_still_read_at_its_end_and_not_after():
    """Ten days from day 1. When the first stretch is witnessed, a word said on day 5 was within it and one said on day 12 was not; by the second stretch nothing of it is left."""
    w = _world()
    d = SeasonDriver(w)
    witness, seen = d.witness, []
    d.witness = lambda t, events: (seen.append([(pid, u.begun, u.until) for pid, u in w._ended]), witness(t, events))[1]
    says = [Act(f"a_g{n}", GUEST, "survey", payload={"subject": f"g_{n}"}) for n in range(12)]
    d.season(lambda p, v, s, ask: {SMITH: [_act("surveil", SMITH, subject="S")], GUEST: says}.get(p.id, []) if d.lap == 0 else [], None, contest_max_depth=1)
    assert seen[0] == [(SMITH, (0, 1), (0, 10))] and seen[1] == [] and w.persons[SMITH].under_way is None


def test_stores_gone_by_the_end_refuse_it_and_stores_never_there_do_not_let_it_begin(monkeypatch):
    # FIXTURE EDIT, NAMED (v19 MATERIALS): the long work that asks for stores is now `found` (thirty days, its grain stake), where it was a craft's ore.
    plant_band(monkeypatch)

    def founding():
        w = _world()
        _declare(w, SeasonDriver(w), "wk", "hearth", "S", actor=SMITH)
        return w
    job = _act("found", SMITH, subject="wk")
    w = founding()

    def rob(w, d):
        if d.day == 10:
            w.rungs["S"].stores["grain"] = 0
    rungs = len(w.rungs)
    _play(w, {(0, 0, SMITH): [job], (0, 0, GUEST): [Act(f"a_g{n}", GUEST, "survey", payload={"subject": f"g_{n}"}) for n in range(10)]}, on_day=rob)
    assert [(e.day, e.kind) for e in w.log if e.kind in ("rung.founded", "found.refused")] == [(30, "found.refused")]
    assert len(w.rungs) == rungs and w.persons[SMITH].under_way is None
    w = founding()
    w.rungs["S"].stores["grain"] = 0
    _play(w, {(0, 0, SMITH): [job]})
    assert [e.day for e in w.log if e.kind == "found.refused"] == [1]


@pytest.mark.parametrize("end", ["custody", "carried off", "workshop gone", "death"])
def test_what_takes_him_from_the_place_ends_it_with_nothing_left(end):
    w = _world()

    def take(w, d):
        if d.day != 10:
            return
        if end == "custody":
            w.add_tenure(Tenure("t_held", SMITH, "off_dicastery", "detain", since=0))
        elif end == "workshop gone":
            del w.sites["site_mint"]
        elif end == "carried off":
            next(t for t in w.persons[SMITH].tenures if t.kind == "contain" and t.live).until = w.tick
            w.add_tenure(Tenure("t_gone", SMITH, "Hh", "contain", since=0))
        else:
            step, w.step = w.step, Step.MATTER
            w.write("Tenure", mint_token(w, WriteClass.MATTER), lambda: w.remove_person(SMITH), record_kind="Tenure", fieldname="until", driver="Event",
                    caused_person_exists=SMITH, emits="tenure.closed", subject=SMITH, causes=[ROOT])
            w.step = step
    _play(w, {(0, 0, SMITH): [_act("restore", SMITH, **JOB)], (0, 0, GUEST): [Act(f"a_g{n}", GUEST, "survey", payload={"subject": f"g_{n}"}) for n in range(10)]}, on_day=take)
    assert _made(w) == [] and ("site_mint" not in w.sites or w.sites["site_mint"].condition == WORN) and not any(e.kind == "restore.refused" for e in w.log), "it ended when that happened, not on its last day"
    assert SMITH not in w.persons or w.persons[SMITH].under_way is None


def test_a_watch_sees_every_day_it_lasts_and_no_other():
    """Ten days from day 85: day 3 of the next season is within it, day 6 and day 84 are not."""
    w = _world(DEFAULT_FIXTURES.sweep("surveil_watch_rate", {"Success": 1.0, "Overwhelming": 1.0, "Partial": 1.0}))
    d = _play(w, {(0, 4, SMITH): [*_waits(13), _act("surveil", SMITH, subject="S")]})
    u = w.persons[SMITH].under_way
    assert (u.begun, u.until) == ((0, 85), (1, 4))
    found = next(n for n, e in enumerate(w.log) if e.causes[0] == u.act.id)
    w.log._events[found].degree = "Success"          # the roll is not what is tested: he watches well
    w.discard_caches()

    def sees(season, day):
        w.tick = season
        return _surveil_band(w, Event(f"e_{season}_{day}", "proposition.uttered", [], causes=["a_said"], emitted_at=season, day=day), SMITH) is not None
    w.acts.append(Act("a_said", GUEST, "utter", payload={"subject": "S"}))
    assert [sees(*x) for x in ((0, 84), (0, 85), (1, 3), (1, 6))] == [False, True, True, False]


def test_a_man_planned_to_be_visited_who_died_first_stops_nothing():
    """He was to begin on day 8 and a guest to see him that day; he died on day 5."""
    w = _world()

    def kill(w, d):
        if d.day == 5:
            step, w.step = w.step, Step.MATTER
            w.write("Tenure", mint_token(w, WriteClass.MATTER), lambda: w.remove_person(SMITH), record_kind="Tenure", fieldname="until", driver="Event",
                    caused_person_exists=SMITH, emits="tenure.closed", subject=SMITH, causes=[ROOT])
            w.step = step
    _play(w, {(0, 0, SMITH): [*_waits(8), _act("restore", SMITH, **JOB)],
              (0, 0, GUEST): [*(Act(f"a_g{n}", GUEST, "survey", payload={"subject": f"g_{n}"}) for n in range(7)), _act("fight", GUEST, subject=SMITH)]}, on_day=kill)
    assert SMITH not in w.persons and _made(w) == []


def test_a_meeting_promised_inside_the_work_is_counted_in_when_it_ends():
    """Twenty days from day 5 end on day 24. A meeting is promised for day 19, so they end on day 25 and what he plans at the second opening is for day 26, and is done."""
    w = _world()
    asking = _act("tie", GUEST, subject=SMITH, to=SMITH)
    w.acts.append(asking)
    w.booked.append({"act": asking.id, "asker": GUEST, "asked": SMITH, "season": 0, "day": 19, "days": 1, "at": "S", "acts": [replace(asking, form="met")],
                     "occasion": None, "forgone": ()})
    _play(w, {(0, 0, SMITH): [*_waits(5), _act("restore", SMITH, **JOB)], (0, 1, SMITH): [_act("survey", SMITH, subject="late")]})
    assert _made(w) == [(0, 25)] and [a.day for a in w.acts if a.verb == "survey" and (a.payload or {}).get("subject") == "late"] == [26]


def test_what_waits_for_the_work_to_end_does_not_cost_him_the_days_beside_it():
    allow = Allowance(5, wrote=5, day=19, last=36, end=90, held=35)
    got = pack_scenes(Person("p_a"), [Candidate("survey", "s_x"), Candidate("tie", "p_b", {"to": "p_b"})], allow, DEFAULT_FIXTURES, lambda *a: ":".join(a))
    assert [(sc.acts[0].verb) for sc in got] == ["tie"], "the visit makes the work end on day 36, and the survey waits for the next stretch"
    allow = Allowance(5, wrote=5, day=19, last=36, end=90, held=30)
    got = pack_scenes(Person("p_a"), [Candidate("survey", "s_x"), Candidate("tie", "p_b", {"to": "p_b"})], allow, DEFAULT_FIXTURES, lambda *a: ":".join(a))
    assert [(sc.acts[0].verb) for sc in got] == ["tie", "survey"]


def test_someone_in_no_place_does_not_do_long_work_in_a_moment():
    w = _world()
    next(t for t in w.persons[SMITH].tenures if t.kind == "contain").until = w.tick
    _play(w, {(0, 0, SMITH): [_act("research", SMITH, subject="S")]})
    his = [(e.kind, e.degree, e.day) for e in w.log if e.causes[0].startswith("a_research")]
    assert w.persons[SMITH].under_way is None and his == [("inquiry.refused", None, 1)], his


def test_beside_his_work_he_does_not_fight_nor_meet_a_man_in_another_town():
    w = _world()
    w.persons[SMITH].under_way = Underway(_act("restore", SMITH, **JOB), "S", "S", (0, 0), (0, 20))
    next(t for t in w.persons["p_mid"].tenures if t.kind == "contain").until = w.tick
    w.add_tenure(Tenure("t_far", "p_mid", "D", "contain", since=0))
    reach = world_q.reach_query(w, w.persons[SMITH], {})
    assert reach("covenant", {"subject": "t_x", "to": GUEST}).beside and reach("covenant", {"subject": "t_x", "to": "p_mid"}).beside      # away, it is a written piece (v19 AGREEMENTS)
    assert not reach("challenge", {"subject": "p_mid", "to": "p_mid"}).beside
    assert reach_of("determine").beside and not reach_of("determine", here=False).beside, "he judges no man in another town"
    assert reach_of("accept").beside and not reach_of("fight").beside, "he answers a duel he was called to, and starts no fight"
    allow = Allowance(5, wrote=5, day=2, last=18, end=90, held=20, reach=reach)
    got = pack_scenes(w.persons[SMITH], [Candidate("tie", GUEST, {"to": GUEST}), Candidate("fight", GUEST)], allow, DEFAULT_FIXTURES, lambda *a: ":".join(a))
    assert [[a.verb for a in sc.acts] for sc in got] == [["tie"]], "the meeting stands, and the fight waits for the work to end"


def test_long_work_is_done_without_effort_and_the_days_beside_it_are_counted_once():
    sc, = pack_scenes(Person("p_a"), [Candidate("research", "s_x", {EFFORT: 2})], Allowance(5, wrote=5, day=85, last=90, end=90), DEFAULT_FIXTURES, lambda *a: ":".join(a))
    assert (effort_of(sc.acts[0]), sc.days) == (0, 10)
    assert take_days(1, 0, 20, WORK, False) == (1, 2, 20)
    assert take_days(2, 20, 1, "met", True) == (2, 3, 21) and take_days(2, 20, 1, "own", False) == (21, 22, 20)
    assert take_days(2, 20, 0, "wrote", True) == (2, 2, 20)


@pytest.mark.parametrize("things,day,last,packed", [
    ([("tie", "A", 1), ("tie", "B", 1), ("tie", "C", 1), ("covenant", "A", 3), ("covenant", "B", 3)], 1, 6, [("A", 3), ("B", 1), ("C", 1)]),
    ([("tie", "A", 1), ("tie", "B", 2), ("covenant", "A", 2)], 88, 90, [("A", 1), ("B", 2)])])
def test_staying_on_in_a_meeting_never_pushes_out_what_he_ranked_above_it(things, day, last, packed):
    """The second time he would stay on is counted from where the first put the rest, and a two-day meeting is not pushed over the season's end."""
    days = {(verb, who): n for verb, who, n in things}
    allow = Allowance(5, wrote=5, day=day, last=last, end=90, reach=lambda verb, payload, via: Reach(MET, days[verb, payload["to"]], payload["to"], True))
    got = pack_scenes(Person("p_a"), [Candidate(verb, who, {"to": who}) for verb, who, _ in things], allow, DEFAULT_FIXTURES, lambda *a: ":".join(a))
    assert [(sc.acts[0].payload["to"], sc.days) for sc in got] == packed


def test_a_fold_on_the_last_day_of_a_watch_still_sees_it():
    """Ten days from day 1: what is folded on day 10, before it has a day, is seen, and what is folded on day 11 is not."""
    w = _world(DEFAULT_FIXTURES.sweep("surveil_watch_rate", {"Success": 1.0, "Overwhelming": 1.0, "Partial": 1.0}))
    w.acts.append(Act("a_said", GUEST, "utter", payload={"subject": "S"}))
    seen = {}

    def look(w, d):
        found = next((e for e in w.log if e.causes[0].startswith("a_surveil")), None)
        if found is not None:
            found.degree = "Success"
            w.discard_caches()
            seen[d.day] = _surveil_band(w, Event("e_now", "proposition.uttered", [], causes=["a_said"], emitted_at=w.tick), SMITH) is not None
    says = [Act(f"a_g{n}", GUEST, "survey", payload={"subject": f"g_{n}"}) for n in range(12)]
    _play(w, {(0, 0, SMITH): [_act("surveil", SMITH, subject="S")], (0, 0, GUEST): says}, on_day=look)
    assert [seen[day] for day in (2, 9, 10, 11)] == [True, True, True, False], seen


def test_a_visitor_who_died_before_the_day_he_was_given_delays_nothing():
    """The guest was to see him on day 8 and died on day 5."""
    w = _world()

    def kill(w, d):
        if d.day == 5:
            step, w.step = w.step, Step.MATTER
            w.write("Tenure", mint_token(w, WriteClass.MATTER), lambda: w.remove_person(GUEST), record_kind="Tenure", fieldname="until", driver="Event",
                    caused_person_exists=GUEST, emits="tenure.closed", subject=GUEST, causes=[ROOT])
            w.step = step
    waits = [Act(f"a_g{n}", GUEST, "survey", payload={"subject": f"g_{n}"}) for n in range(7)]
    _play(w, {(0, 0, SMITH): [_act("restore", SMITH, **JOB)], (0, 0, GUEST): [*waits, _act("tie", GUEST, subject=SMITH, to=SMITH)]}, on_day=kill)
    assert GUEST not in w.persons and _made(w) == [(0, 20)]


def test_long_work_cites_what_occasioned_it_on_its_last_day():
    w = _world()
    heard, told = Event("ev_heard", "news.told", [], [ROOT], w.tick), "claim_heard"
    w.log.append(heard)
    w.log.append(Event("ev_deposit", "claim.deposited", [P.apparatus_receipt(w, told, "set", "Act")], [heard.id], w.tick))
    act = _act("restore", SMITH, **JOB)
    _play(w, {(0, 0, SMITH): [Scene("sc_heard", SMITH, [act], occasion=Question("q_heard", "claim_landed", (), about=told))]})
    made, = [e for e in w.log if e.kind == "site.restored"]
    assert (made.day, made.causes) == (20, [act.id, heard.id]), made.causes


def test_a_man_in_custody_is_refused_long_work_and_not_set_to_it():
    w = _world()
    w.add_tenure(Tenure("t_held", SMITH, "off_dicastery", "detain", since=0))
    _play(w, {(0, 0, SMITH): [_act("restore", SMITH, **JOB)]})
    assert w.persons[SMITH].under_way is None and [e.day for e in w.log if e.kind == "restore.refused"] == [1]


def test_a_man_taken_into_custody_on_the_last_day_of_his_work_does_not_finish_it():
    w = _world()

    def taken(w_, d):
        if d.day == 20:
            w_.add_tenure(Tenure("t_held", SMITH, "off_dicastery", "detain", since=0))
    _play(w, {(0, 0, SMITH): [_act("restore", SMITH, **JOB)]}, on_day=taken)
    assert not _made(w) and w.persons[SMITH].under_way is None and [e.day for e in w.log if e.kind == "restore.refused"] == [20]


@pytest.mark.parametrize("writ,day,read", [("rec:read", 11, 10), ("rec:other", 2, 11)], ids=["the-paper-being-read", "another"])
def test_a_paper_is_carried_out_when_its_reading_is_done_and_another_beside_it(writ, day, read):
    """A played clerk set down to read the King's commission and then to carry it out, and carried it out twelve days before the reading was done."""
    plan = {(0, 0, SMITH): [_act("research", SMITH, subject="rec:read", site="site_mint"), _act("comply", SMITH, subject=writ)]}
    w = _world()
    for rid in ("rec:read", "rec:other"):
        w.records[rid] = Record(rid, "S", "dispensation", subject_matter={"terms": SMITH, "to": [SMITH], "at": None, "force": None})
    _play(w, plan)
    ended = {e.day for e in w.log if e.causes[0].startswith("a_research")}
    assert ended == {read} and [a.day for a in w.acts if a.verb == "comply"] == [day]
    got = pack_scenes(Person("p_a"), [Candidate("research", "rec:read"), Candidate("comply", writ)], Allowance(5, wrote=5, day=1, last=8, end=90), DEFAULT_FIXTURES, lambda *a: ":".join(a))
    assert [(sc.acts[0].verb, put_off(sc.acts[0].payload)) for sc in got] == [("research", False), ("comply", writ == "rec:read")], "past the stretch's last day they send word that it waits"


def test_a_paper_still_being_read_from_the_stretch_before_is_not_carried_out_beside_it():
    w = _world()
    w.persons[SMITH].under_way = Underway(_act("research", SMITH, subject="rec:read"), "S", "S", (0, 1), (0, 30))
    w.discard_caches()
    reach = world_q.reach_query(w, w.persons[SMITH], {})
    assert [reach("comply", {"subject": r}).beside for r in ("rec:read", "rec:other")] == [False, True]


def test_a_paper_whose_reading_waits_behind_other_work_is_carried_out_after_it():
    order = [Candidate("research", "rec:first"), Candidate("research", "rec:read"), Candidate("comply", "rec:read")]
    got = pack_scenes(Person("p_a"), order, Allowance(5, wrote=5, day=1, last=90, end=90), DEFAULT_FIXTURES, lambda *a: ":".join(a))
    assert [(sc.acts[0].verb, sc.acts[0].payload["subject"], put_off(sc.acts[0].payload)) for sc in got] == [(c.verb, c.subject, False) for c in order]

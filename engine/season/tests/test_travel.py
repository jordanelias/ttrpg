"""v17 M.D1: A JOURNEY TAKES THE DAYS OF ITS ROAD, and whoever is on it stands nowhere until it ends.

The world is `probes.tiny_world` with three settlements of the map hung under its duchy, so the roads are the map's own: S-009 is one leg (seven days) from S-001 and S-006 is two, from either.
One season is played at most; a journey that runs into the next is ended by a second season nobody acts in."""

from __future__ import annotations

import pytest

from ..data.fixtures import DEFAULT_FIXTURES
from ..data.rosters import settlement_rung_id
from ..harness import probes as P
from ..harness.flat_fold import journeys_arrive
from ..loop import resolve as R
from ..loop.driver import SeasonDriver
from ..queries import world_q
from ..state.carriers import Act, Claim, Question, Record, Rung, Scene, Tenure
from ..state.world import decode, encode

HOME, NEAR, FAR = (settlement_rung_id(s) for s in ("S-001", "S-009", "S-006"))
WHO, STAYS = "p_other", "p_low"


def _world():
    w = P.tiny_world()
    for rid in (HOME, NEAR, FAR):
        w.rungs[rid] = Rung(rid, "settlement", stores={"grain": 40})
        w.add_tenure(Tenure(f"in_{rid}", rid, "D", "contain", since=0))
    for pid in (WHO, STAYS):
        for t in w.tenures:
            if t.subject == pid and t.kind in ("contain", "reside"):
                t.object = HOME
    return w


def _drive(w, plan, watch=None):
    """One season in which each `(person, first free day, act)` of `plan` is chosen in the stretch that holds the day. `watch(driver)` runs as each folded day ends."""
    d, asked = SeasonDriver(w), []

    def choose(p, v, s, ask):
        asked.append((p.id, d.day))
        got = []
        for who, day, act in plan:
            if who == p.id and d.day <= day <= ask().last:
                got.append(act)
        return got
    release = d.deliberate

    def deliberate(chooser, question, questions):
        for who, day, _act in plan:             # he is taken up until the day before, so the day the act takes is the day named
            if d.day <= day < d.day + 18:
                d._busy.setdefault(who, set()).update(range(1, day))
        return release(chooser, question, questions)
    d.deliberate = deliberate
    if watch is not None:
        kept = d.keep_day
        d.keep_day = lambda day: (kept(day), watch(d, day))
    d.season(choose, None, contest_max_depth=1)
    d.asked = asked
    return d


def _move(to, who=WHO, verb="move"):
    return Act(f"a_{who}_{verb}", who, verb, payload={"to": to, "subject": to})


def _band(monkeypatch, label):
    """Every journey's throw lands at `label`."""
    journeys_arrive(monkeypatch)
    planted = R.degree_of
    monkeypatch.setattr(R, "degree_of", lambda r, *a, **k: label if isinstance(r, dict) and r.get("_journey_arrives") else planted(r, *a, **k))


def _events(w, *kinds):
    return [(e.kind, e.emitted_at, e.day) for e in w.log if e.kind in kinds]


TRAVEL = ("travel.set_out", "travel.moved", "travel.turned_back", "travel.blocked", "residence.changed")


def test_a_two_leg_ride_from_day_80_is_on_the_road_on_day_85_and_arrives_on_day_4_of_the_next_season(monkeypatch):
    _band(monkeypatch, "Success")
    w = _world()
    _drive(w, [(WHO, 80, _move(FAR))])
    p = w.persons[WHO]
    assert p.under_way is not None and p.under_way.until == (1, 4)
    assert WHO not in world_q.home_of(w), "on day 85, as at the season's end, he stands in neither town"
    assert not any(WHO in world_q.presence(w, r) for r in (HOME, FAR))
    assert not world_q.uprooted(w, p), "he stands nowhere because he is going somewhere"
    saved = decode(encode(w)).world
    assert saved.content_hash() == w.content_hash() and saved.persons[WHO].under_way == p.under_way, "a saved game keeps him on his road"
    before = w.content_hash()
    p.under_way, kept = None, p.under_way
    assert w.content_hash() != before, "the road is part of the world"
    p.under_way = kept
    d = _drive(w, [])
    assert _events(w, *TRAVEL) == [("travel.set_out", 0, 80), ("travel.moved", 1, 4)]
    assert world_q.home_of(w)[WHO] == FAR and p.under_way is None
    assert [day for who, day in d.asked if who == WHO] == [19, 37, 55, 73], "he is asked nothing until a stretch opens with him off the road"
    assert world_q.residence_of(w)[WHO] == HOME, "he moved; he did not go to live there"


def test_a_game_saved_while_he_rides_still_knows_why_he_went(monkeypatch):
    """He rides on news of the town he goes to. What he holds of his own arrival names that news, in the world that was saved and read back as in the one that was not."""
    _band(monkeypatch, "Success")
    w = _world()
    w.persons[WHO].ledger.append(Claim("c_news", WHO, FAR, "stores:grain", 40, 0, "firsthand", 100, "own"))
    act = _move(FAR)
    act.scene = "sc_ride"
    _drive(w, [(WHO, 80, Scene("sc_ride", WHO, [act], occasion=Question("q_news", "claim_landed", (FAR,), "c_news"), days=14))])
    assert w.persons[WHO].under_way is not None
    saved = decode(encode(w)).world
    for world in (w, saved):
        _drive(world, [])
        own = [c.value.why for c in world.persons[WHO].ledger if c.predicate == "seen" and c.when == 1 and c.doer == WHO]
        assert own == ["c_news"], own
    assert saved.content_hash() == w.content_hash()


def test_who_meets_him_on_the_day_he_leaves_and_on_no_day_after(monkeypatch):
    _band(monkeypatch, "Success")
    w = _world()
    seen = {}
    _drive(w, [(WHO, 3, _move(NEAR)), (STAYS, 3, _tend("day3"))], watch=lambda d, day: seen.setdefault(day, d.w._kept_days[day][0].get(WHO)))
    assert seen[3] == HOME and seen[10] == NEAR and sorted(seen)[:4] == [1, 3, 10, 19], seen
    assert _asked(w, "day3") == [("approach.deferred", 3), ("approach.lapsed", 19)], "he is packing: come another day, and by then he has gone"
    w = _world()
    _drive(w, [(WHO, 3, _move(NEAR)), (STAYS, 5, _tend("day5"))])
    assert _asked(w, "day5") == [("approach.lapsed", 5)], "nobody is met on a road"


def test_nobody_goes_to_see_a_man_on_a_road(monkeypatch):
    """He is far off when the second stretch opens: whoever means to visit him then is not put to him at all."""
    _band(monkeypatch, "Success")
    monkeypatch.setattr(world_q, "road_days", lambda *a, **k: 40)
    from ..loop import effects_migration
    monkeypatch.setattr(effects_migration, "road_days", lambda *a, **k: 40)
    w = _world()
    _drive(w, [(WHO, 1, _move(NEAR)), (STAYS, 20, _tend("day20"))])
    assert [(e.kind, e.day) for e in w.log if e.kind.startswith(("tend.", "approach."))] == [("tend.refused", 20)] and w.persons[WHO].under_way is None


def _tend(name):
    return Act(name, STAYS, "tend", payload={"subject": WHO})


def _asked(w, act):
    """What came of `act`, and on what day."""
    return [(e.kind, e.day) for e in w.log if act in e.causes]


@pytest.mark.parametrize("band,hurt,enemy,day,why", [("Overwhelming", True, True, 8, None), ("Partial", True, True, 8, None), ("Failure", False, False, 8, None),
                                                   ("Failure", True, False, 15, "wounded"), ("Failure", False, True, 15, "enemy land")])
def test_only_the_badly_hurt_or_one_crossing_enemy_land_arrives_late_and_he_is_told_why(monkeypatch, band, hurt, enemy, day, why):
    """v19 COURT: on an open road in good health he arrives on the day reckoned, whatever the throw."""
    from ..loop import effects_migration as EM
    _band(monkeypatch, band)
    w = _world()
    if hurt:
        w.persons[WHO].body = w.persons[WHO].body_ceiling // 5      # still under the health line that limits meetings after MATTER mends him, and not so low he cannot ride
    if enemy:                   # the road is another faction's, and at war with his
        monkeypatch.setattr(EM, "enemy_on_road", lambda w, who, road, but: "p_foe")
    _drive(w, [(WHO, 1, _move(NEAR))])
    assert _events(w, *TRAVEL) == [("travel.set_out", 0, 1), ("travel.moved", 0, day)]
    assert [c.value for c in w.persons[WHO].ledger if c.predicate == EM.LATE_STEM] == ([] if why is None else [why])


def _raze(w, day, *rungs):
    """The driver's fold of `day` ends with `rungs` gone, as `_eff_raze` leaves them."""
    def watch(d, now):
        pass
    d_fall = SeasonDriver.arrivals

    def arrivals(self, token):
        if self.day == day and self.w is w:
            for r in rungs:
                if w.rungs.pop(r, None) is not None:
                    for t in w.tenures:
                        if t.live and r in (t.subject, t.object):
                            t.until = w.tick
        return d_fall(self, token)
    return arrivals


@pytest.mark.parametrize("gone,stands", [((NEAR,), HOME), ((NEAR, HOME), None)])
def test_a_razing_on_the_way_turns_him_back_with_the_days_ridden_spent(monkeypatch, gone, stands):
    _band(monkeypatch, "Success")
    w = _world()
    monkeypatch.setattr(SeasonDriver, "arrivals", _raze(w, 4, *gone))
    busy = {}
    _drive(w, [(WHO, 1, _move(NEAR)), (STAYS, 4, Act("u4", STAYS, "utter", payload={"subject": "S"}))], watch=lambda d, day: busy.setdefault(day, set(d._busy.get(WHO, ()))))
    assert _events(w, *TRAVEL) == [("travel.set_out", 0, 1), ("travel.turned_back", 0, 4)]
    assert world_q.home_of(w).get(WHO) == stands and w.persons[WHO].under_way is None
    assert busy[4] == {1, 2, 3, 4}, "four days are gone, and no more"
    assert world_q.uprooted(w, w.persons[WHO]) is (stands is None)


def test_a_blocked_road_is_not_set_out_on_and_costs_no_day(monkeypatch):
    _band(monkeypatch, "Success")
    w = _world()
    monkeypatch.setattr(world_q, "road_days", lambda *a, **k: None)
    from ..loop import effects_migration
    monkeypatch.setattr(effects_migration, "road_days", lambda *a, **k: None)
    d = SeasonDriver(w)
    free = []

    def choose(p, v, s, ask):
        if p.id != WHO:
            return []
        free.append(ask().day)
        return [_move(NEAR)] if d.day == 1 else []
    d.season(choose, None, contest_max_depth=1)
    assert _events(w, *TRAVEL) == [("travel.blocked", 0, 1)] and world_q.home_of(w)[WHO] == HOME
    assert free[0] == 1 and not d._busy.get(WHO)


def test_a_journey_inside_one_settlement_takes_no_road(monkeypatch):
    _band(monkeypatch, "Success")
    w = _world()
    w.rungs["h1"] = Rung("h1", "hearth")
    w.add_tenure(Tenure("in_h1", "h1", HOME, "contain", since=0))
    _drive(w, [(WHO, 2, _move("h1"))])
    assert _events(w, *TRAVEL) == [("travel.moved", 0, 2)] and world_q.home_of(w)[WHO] == "h1"
    assert world_q.road_days(w, "h1", HOME) == 0 and world_q.road_days(w, "h1", FAR) == 14
    assert world_q.road_days(w, "D", NEAR) == world_q.road_days(w, None, NEAR) == DEFAULT_FIXTURES.get("days_per_leg_traveller")


@pytest.mark.parametrize("band,room,kind,lives", [("Success", True, "residence.changed", NEAR), ("Partial", True, "travel.moved", HOME), ("Failure", True, "travel.moved", HOME),
                                                  ("Success", False, "travel.moved", HOME)])
def test_a_migrant_lives_there_from_the_day_he_arrives_and_a_place_filled_since_only_lodges_him(monkeypatch, band, room, kind, lives):
    _band(monkeypatch, band)
    w = _world()
    from ..loop import effects_migration
    asked = []
    monkeypatch.setattr(effects_migration, "has_room", lambda *a: asked.append(1) or room or len(asked) == 1)
    seen = {}
    _drive(w, [(WHO, 1, _move(NEAR, verb="migrate"))], watch=lambda d, day: seen.setdefault(day, world_q.residence_of(d.w)[WHO]))
    assert [e[0] for e in _events(w, *TRAVEL)] == ["travel.set_out", kind]
    assert seen[1] == HOME and world_q.residence_of(w)[WHO] == lives and world_q.home_of(w)[WHO] == NEAR


def test_an_order_obeyed_sends_him_by_the_road_and_the_arrival_cites_his_answer(monkeypatch):
    """`comply`'s journey is `move`'s: the same days, the arrival the act's own."""
    w = _world()
    p = w.persons[WHO]
    w.records["writ"] = Record("writ", "S", "dispensation", subject_matter={"terms": "go", "to": [WHO], "at": FAR, "force": "order"})
    reach = world_q.reach_query(w, p, {})
    assert reach("comply", {"subject": "writ"})[:2] == ("road", 14)
    assert reach("comply", {"subject": "nothing"})[:2] == ("own", 1)
    held = w.add_tenure(Tenure("t_held", WHO, "off_duke", world_q.DETAIN_KIND, since=0))
    assert reach("comply", {"subject": "writ"})[:2] == ("own", 1), "an order he cannot go on is answered in a day, and is no journey"
    w.persons[WHO].tenures = [t for t in w.persons[WHO].tenures if t.id != "t_held"]
    from ..loop.effects_migration import _eff_comply
    from ..data.matrix import Step
    a = Act("obeys", WHO, "comply", payload={"subject": "writ"}, day=5)
    w.acts.append(a)
    w.step = Step.RESOLVE
    change = _eff_comply(w, a)
    assert any("travel.ordered" in s.kinds for s in change.subjects)
    change.apply()
    assert p.under_way.until == (0, 19) and p.under_way.origin == HOME and WHO not in world_q.home_of(w)
    _drive(w, [])
    came = [e for e in w.log if e.kind == "travel.moved"]
    assert [(e.day, e.causes) for e in came] == [(19, ["obeys"])] and world_q.home_of(w)[WHO] == FAR


def test_nothing_follows_a_journey_in_the_stretch_and_a_long_road_is_still_begun():
    """The packer's half: a journey takes its road's days though they run past the season, and is the last thing packed."""
    from ..data.days import OWN, ROAD, Reach
    from ..decision.budget import Allowance
    from ..decision.choose import pack_scenes
    from ..state.carriers import Candidate
    w = _world()
    reach = lambda verb, payload, via=None: Reach(ROAD, 21, None) if verb == "move" else Reach(OWN, 1, None)
    allow = Allowance(5, wrote=5, day=80, last=90, end=90, reach=reach)
    mint = lambda pid, verb, subj: f"{verb}:{subj}"
    got = pack_scenes(w.persons[WHO], [Candidate("work", "s1", {}), Candidate("move", FAR, {"to": FAR}), Candidate("work", "s2", {})], allow, w.fixtures, mint)
    assert [(s.acts[0].verb, s.days) for s in got] == [("work", 1), ("move", 21)]


def test_a_man_sent_away_overnight_does_nothing_more_that_he_had_meant_to(monkeypatch):
    """He meant to cross his own town on day 2 and to write a paper on day 3. An army has taken him to another town meanwhile, so the first is a journey now, and there is no second."""
    _band(monkeypatch, "Success")
    w = _world()

    def carried(d, day):
        if day == 1:
            for t in w.persons[WHO].tenures:
                if t.kind == "contain" and t.live:
                    t.object = FAR
    d = _drive(w, [(WHO, 2, _move(HOME)), (WHO, 3, Act("paper", WHO, "create_record", payload={"subject": "S"})), (STAYS, 1, Act("u", STAYS, "utter", payload={"subject": "S"}))], watch=carried)
    assert [a.verb for a in w.acts if a.actor == WHO][:1] == ["move"], [(a.verb, a.day) for a in w.acts]
    assert not any(e.kind == "record.created" for e in w.log), "nobody writes on a road"


def test_the_razing_of_the_town_he_left_is_not_seen_from_the_road(monkeypatch):
    _band(monkeypatch, "Success")
    w = _world()
    monkeypatch.setattr(SeasonDriver, "arrivals", _raze(w, 5, HOME))
    held = {}
    _drive(w, [(WHO, 1, _move(FAR)), (STAYS, 5, Act("u5", STAYS, "utter", payload={"subject": "S"}))], watch=lambda d, day: held.setdefault(day, dict(w._kept_days[day][0])))
    assert WHO in held[5] and held[5][WHO] is None and world_q.home_of(w)[WHO] == FAR, "he rides on, and is written down as nowhere and not as made homeless"


def test_a_man_on_a_road_is_arrested_by_nobody():
    from ..loop import effects_information as EI
    w = _world()
    seat = EI._warrant_custody_seat, EI.may_warrant
    EI._warrant_custody_seat, EI.may_warrant = (lambda *a: "off_duke"), (lambda *a: True)
    try:
        act = Act("take", "p_high", "arrest", payload={"subject": WHO}, via="off_duke")
        assert EI._eff_arrest(w, act).subjects
        for t in w.persons[WHO].tenures:
            if t.kind == "contain":
                t.until = 0
        assert not EI._eff_arrest(w, act).subjects
    finally:
        EI._warrant_custody_seat, EI.may_warrant = seat


def test_one_seed_twice_gives_one_hash():
    def run():
        w = _world()
        _drive(w, [(WHO, 3, _move(NEAR)), (STAYS, 60, _move(FAR, who=STAYS))])
        return w.content_hash()
    assert run() == run()


def test_a_walk_inside_one_town_takes_no_day_and_one_a_day_is_made(monkeypatch):
    """ED-IN-0630 (Jordan): a walk takes no day, so the road taken after it is set out on the same day; a second walk chosen for that day waits."""
    _band(monkeypatch, "Success")
    w = _world()
    for rid in ("h1", "h2"):
        w.rungs[rid] = Rung(rid, "hearth")
        w.add_tenure(Tenure(f"in_{rid}", rid, HOME, "contain", since=0))
    _drive(w, [(WHO, 2, _move("h1")), (WHO, 2, _move("h2")), (WHO, 2, _move(NEAR, verb="migrate"))])
    assert _events(w, "travel.moved", "travel.set_out") == [("travel.moved", 0, 2), ("travel.set_out", 0, 2)]

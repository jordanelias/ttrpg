"""v17 M.C (DAYS-CORE): THE SEASON IN DAYS. One fact read in several places: the day of an act is the day of its Event, of every claim the Event deposits, and the place it is folded in.

The worlds are `probes.tiny_world` and a handful of hand-built acts; nothing here needs more than one season."""

from __future__ import annotations

import pytest

from ..data import days as D
from ..data.days import ORDER, REPLY, WROTE, take_days
from ..data.fixtures import DEFAULT_FIXTURES
from ..data.matrix import Step, WriteClass
from ..data.requires import Observation
from ..data.verbs import reach_of
from ..decision.budget import Allowance
from ..decision.choose import Ranked, pack_scenes
from ..harness import probes as P
from ..loop.driver import SeasonDriver, mint_token
from ..loop.resolve import _canonical_order, stratum_of
from ..queries import world_q
from ..queries.person_q import LedgerReader
from ..queries.world_q import FIRED_KIND
from ..state.carriers import Act, Candidate, Event, Person, Scene, Tenure
from ..state.ids import ROOT


def _season(w, choose=P.NOCHOOSE):
    d = SeasonDriver(w)
    d.season(choose, None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    return d


def test_every_day_is_in_one_stretch_and_a_season_is_ninety():
    fx = DEFAULT_FIXTURES
    got = [day for n in range(fx.get("season_laps")) for day in range(D.stretch_days(fx, n)[0], D.stretch_days(fx, n)[1] + 1)]
    assert got == list(range(1, 91))
    assert D.stretch_days(fx, 2) == (37, 54), "five stretches of eighteen days"
    assert D.stretch_days(fx.sweep("season_laps", 1), 0) == (1, 90)
    assert D.day_after(fx, (3, 85), 10) == (4, 5), "ten days after day 85 is day 5 of the next season"


@pytest.mark.parametrize("due,stretch", [(1, 0), (18, 0), (19, 1), (40, 2), (90, 4)])
def test_a_date_fires_in_the_stretch_that_holds_its_day(due, stretch):
    w = P.tiny_world()
    w.dates["d_x"] = dict(id="d_x", venue="S", due_at=w.tick, due_day=due, holder="off_duke", fired=False)
    seen = {}

    def choose(p, v, s, ask):
        seen.setdefault(d.lap, w.dates["d_x"]["fired"])
        return []
    d = SeasonDriver(w)
    d.season(choose, None, contest_max_depth=1)
    assert seen == {n: n >= stretch for n in range(5)}, seen
    fired = [e for e in w.log if e.kind in (FIRED_KIND, "docket.formed")]
    assert [e.day for e in fired] == [due, due]
    heard = [c for p in w.persons.values() for c in p.ledger if c.predicate == FIRED_KIND]
    assert heard and {c.lap for c in heard} == {due}, "who hears of it holds the day it fell"


def test_an_overdue_date_fires_at_the_season_opening_and_a_later_season_waits():
    w = P.tiny_world()
    w.tick = 2
    for name, at in (("late", 1), ("next", 3)):
        w.dates[name] = dict(id=name, venue="S", due_at=at, due_day=70, holder=None, fired=False)
    _season(w)
    assert w.dates["late"]["fired"] and not w.dates["next"]["fired"]
    assert [e.day for e in w.log if e.kind == FIRED_KIND] == [1]


def test_every_event_has_a_day_and_its_claims_carry_it():
    w = P.tiny_world()
    _season(w, lambda p, v, s, ask: [Act(f"a_{p.id}_{d_of(w)}", p.id, "utter", payload={"subject": "S"})][:max(0, ask())])
    assert all(1 <= e.day <= 90 for e in w.log), [e.kind for e in w.log if not e.day]
    by_id = {c.id: c for p in w.persons.values() for c in p.ledger}
    checked = 0
    for e in w.log:
        for pid in w.persons:
            for n in range(3):
                c = by_id.get(P.H(w.world_seed, e.emitted_at, pid, f"claim:{e.id}:{n}"))
                if c is not None:
                    checked += 1
                    assert c.lap == e.day
    assert checked >= 5, checked


def d_of(w):
    return len(w.log)


def test_the_day_comes_before_the_stratum_in_the_fold():
    """An act of day 15 of an earlier stratum, handed over first, folds after one of day 3."""
    w = P.tiny_world()
    late = Act("a_late", "p_low", "move", payload={"subject": "S"}, day=15)
    early = Act("a_early", "p_mid", "utter", payload={"subject": "S"}, day=3)
    assert stratum_of(late) < stratum_of(early), "the fixture must set the stratum against the day"
    assert [a.id for a in _canonical_order(w, [late, early])] == ["a_early", "a_late"]


def test_a_stretch_is_folded_day_by_day_and_the_log_of_day_three_is_there_on_day_fifteen():
    """Two scenes of one stretch, handed over in reverse: day 3 is resolved, fought and logged before day 15 is resolved. WITNESS runs once, after both."""
    w = P.tiny_world()
    d = SeasonDriver(w)
    sc = {n: Scene(f"sc_{n}", pid, [Act(f"a_{n}", pid, "utter", payload={"subject": "S"}, scene=f"sc_{n}", day=n)], day=n)
          for n, pid in ((15, "p_low"), (3, "p_mid"))}
    d.deliberate = lambda *_: {x.id: x for x in sc.values()} if d.lap == 0 else {}
    calls = []
    resolve, witness = d.resolve, d.witness
    d.resolve = lambda t, acts, depth, scenes=None: (calls.append((d.day, [a.id for a in acts], [e.day for e in w.log if e.causes[0].startswith("a_")])),
                                                     resolve(t, acts, depth, scenes=scenes))[1]
    d.witness = lambda t, events: (calls.append("witness"), witness(t, events))[1]
    d.season(P.NOCHOOSE, None, contest_max_depth=1)
    first = calls[:calls.index("witness")]
    assert [(day, ids) for day, ids, _ in first] == [(3, ["a_3"]), (15, ["a_15"])], first
    assert first[0][2] == [] and first[1][2] and set(first[1][2]) == {3}, first


# -- WHAT HE MAY STILL DO: the two fives and the days ------------------------------------------------------------------------------------------------------------

def _allow(**kw):
    """A whole season's allowance in a stretch of ninety days, less what `kw` says."""
    base = dict(met=5, wrote=5, day=1, last=90, end=90)
    base.update(kw)
    return Allowance(base.pop("met"), **base)


def _mint(pid, verb, subj):
    return f"{pid}:{verb}:{subj}"


def _pack(cands, allow=None, fx=DEFAULT_FIXTURES):
    return pack_scenes(Person("p_a"), list(cands), _allow() if allow is None else allow, fx, _mint)


def test_a_person_starts_five_meetings_and_what_is_done_in_one_spends_one():
    six = [Candidate("tie", f"p_{n}", {"to": f"p_{n}"}) for n in range(6)]
    assert [sc.acts[0].payload["to"] for sc in _pack(six)] == [f"p_{n}" for n in range(5)]
    three = [Candidate(v, s, {"to": "p_b"}) for v, s in (("tie", "p_b"), ("covenant", "t_x"), ("argue", "t_y"))]
    one, = _pack(three)
    assert [a.verb for a in one.acts] == ["tie", "covenant", "argue", "give"] and (one.met, one.talk, one.days) == (0, 1, 3), "one meeting, as long as its longest part"      # v19 AGREEMENTS: the drawing ends with its hand-over, which fills no slot
    left = _pack([*three, *(Candidate("tie", f"p_{n}", {"to": f"p_{n}"}) for n in range(9))])
    assert sum(sc.talk for sc in left) == 5 and len(left) == 5, "three things in one meeting leave four"


def test_five_written_pieces_go_out_and_an_order_or_a_first_reply_is_not_one_of_them():
    def reach(verb, payload, via):
        return reach_of(verb, other=payload["to"], via=via, here=False, order=payload["to"] == "p_mine", reply=payload["to"] == "p_asked")
    out = [Candidate("commit", f"t_{n}", {"to": "p_far"}) for n in range(6)]
    got = _pack([*out, Candidate("commit", "t_o", {"to": "p_mine"}), Candidate("commit", "t_r", {"to": "p_asked"})], _allow(reach=reach))
    assert [sc.acts[0].form for sc in got] == [WROTE] * 5 + [ORDER, REPLY]
    assert sum(sc.days for sc in got) == 0 and sum(sc.met for sc in got) == 0, "writing takes no days"


def test_days_run_out_and_long_work_is_begun_though_it_runs_past_the_season_end():
    works = [Candidate("examine", f"s_{n}") for n in range(30)]
    assert len(_pack(works, _allow(last=18))) == 18, "a day each, and nothing begins after the stretch"
    assert [sc.acts[0].verb for sc in _pack([Candidate("build", "s_0"), Candidate("examine", "s_1")], _allow(day=70, last=72))] == ["build"], "thirty days from day 70 (M.D8); what cannot be done beside it waits"
    assert _pack([Candidate("covenant", "t_x", {"to": "p_b"})], _allow(day=89)) == [], "a meeting is not begun that would run past the season"


def test_a_plain_number_and_a_full_day_still_leave_writing_open():
    assert sum(sc.talk for sc in _pack([Candidate("tie", f"p_{n}", {"to": f"p_{n}"}) for n in range(9)], 2)) == 2
    full = _allow(met=0, day=19, last=18, reach=lambda v, q, via: reach_of(v, here=False))
    assert [sc.acts[0].verb for sc in _pack([Candidate("examine", "s_0"), Candidate("commit", "t_0")], full)] == ["commit"]


def test_the_computed_chooser_does_after_his_first_thing_only_what_he_leans_to_and_orders_a_thing_once():
    ranked = Ranked([Candidate("issue", "t_x", {"to": f"p_{n}"}) for n in range(4)] + [Candidate("examine", "s_0"), Candidate("tie", "p_z", {"to": "p_z"})])
    ranked.leans = lambda c: c.verb == "issue"
    got = pack_scenes(Person("p_a"), ranked, _allow(reach=lambda v, q, via: reach_of(v, other=q.get("to"), via=via, order=True)), DEFAULT_FIXTURES, _mint)
    assert [(sc.acts[0].verb, sc.acts[0].payload.get("to")) for sc in got] == [("issue", "p_0")], "a meeting he does not lean to is not held to use one of his five"
    ranked = Ranked([Candidate("release", "prop_first"), Candidate("release", "prop_aim"), Candidate("tell", "t_m", {"to": "p_c"})])
    ranked.leans = lambda c: c.verb == "tell"
    got = pack_scenes(Person("p_a"), ranked, _allow(reach=lambda v, q, via: reach_of(v, other=q.get("to"), here=False)), DEFAULT_FIXTURES, _mint)
    assert [(sc.acts[0].verb, sc.acts[0].form) for sc in got] == [("release", WROTE), ("tell", WROTE)], "his first pick and what he leans to; the other aim is not given up by letter"


def test_only_the_first_answer_is_free_and_a_thing_is_done_once_in_a_stretch():
    reach = lambda v, q, via: reach_of(v, other=q.get("to"), here=False, reply=True)
    got = _pack([Candidate(v, "t_m", {"to": "p_b"}) for v in ("commit", "argue", "tell")] + [Candidate("commit", "t_n", {"to": "p_b"})], _allow(reach=reach))
    assert [sc.acts[0].form for sc in got] == [REPLY, WROTE, WROTE, REPLY], "one free answer a matter"
    twins = _pack([Candidate("challenge", "p_b", {"stakes": x}) for x in ("life", "honour")])
    assert [a.payload["stakes"] for sc in twins for a in sc.acts] == ["life"], "one opportunity, however many ways there are to take it"


def test_what_he_does_not_lean_to_is_no_second_meeting_with_the_man_he_is_meeting():
    ranked = Ranked([Candidate("tie", "p_b", {"to": "p_b"}), Candidate("argue", "t_x", {"to": "p_b"}), Candidate("covenant", "t_y", {"to": "p_c"})])
    ranked.leans = lambda c: c.verb == "tie"
    got = pack_scenes(Person("p_a"), ranked, _allow(), DEFAULT_FIXTURES, _mint)
    assert [[a.verb for a in sc.acts] for sc in got] == [["tie"]]
    full = Ranked([Candidate(v, s, {"to": "p_b"}) for v, s in (("tie", "p_b"), ("covenant", "t_x"), ("argue", "t_y"), ("argue", "t_z"))])
    full.leans = lambda c: c.subject != "t_z"
    assert len(pack_scenes(Person("p_a"), full, _allow(), DEFAULT_FIXTURES, _mint)) == 1, "nor when that meeting is full"


def test_staying_on_in_a_meeting_does_not_push_out_what_he_ranked_above_it():
    """Days 17 and 18 are left. Two meetings of a day fit; the three-day covenant he ranks last would push the second past the stretch."""
    got = _pack([Candidate("tie", "p_b", {"to": "p_b"}), Candidate("tie", "p_c", {"to": "p_c"}), Candidate("covenant", "t_x", {"to": "p_b"})], _allow(day=17, last=18))
    assert [(sc.acts[0].payload["to"], len(sc.acts), sc.days) for sc in got] == [("p_b", 1, 1), ("p_c", 1, 1)]


@pytest.mark.parametrize("since", ["moved", "died"])
def test_what_happened_on_a_day_is_seen_by_who_stood_there_that_day(since):
    """`p_mid` speaks at the hearth on day 1 and by day 10 is up at the settlement, or dead. WITNESS runs after both: the hearth heard him, the settlement did not."""
    w = P.tiny_world()
    d = SeasonDriver(w)
    sc = [Scene(f"sc_{n}", pid, [Act(f"a_{n}", pid, "utter", payload={"subject": "S"}, scene=f"sc_{n}", day=n)], day=n) for n, pid in ((1, "p_mid"), (10, "p_other"))]
    d.deliberate = lambda *_: {x.id: x for x in sc} if d.lap == 0 else {}
    resolve = d.resolve

    def moving(token, acts, depth, scenes=None):          # this world has no road for `move` to draw on, so he is moved by hand on day 10
        if d.day == 10 and since == "died":
            step, w.step = w.step, Step.MATTER            # a death by the one road that takes a person out, `World.remove_person`
            w.write("Tenure", mint_token(w, WriteClass.MATTER), lambda: w.remove_person("p_mid"), record_kind="Tenure", fieldname="until", driver="Event",
                    caused_person_exists="p_mid", emits="tenure.closed", subject="p_mid", causes=[ROOT])
            w.step = step
        elif d.day == 10:
            next(t for t in w.persons["p_mid"].tenures if t.kind == "contain" and t.live).until = w.tick
            w.add_tenure(Tenure("t_moved", "p_mid", "S", "contain", since=w.tick))
        return resolve(token, acts, depth, scenes=scenes)
    d.resolve = moving
    d.season(P.NOCHOOSE, None, contest_max_depth=1)
    assert world_q.place_of(w, "p_mid") == ("S" if since == "moved" else None), "he must have moved or died, or nothing was tested"
    spoke = {e.id for e in w.log if e.causes and e.causes[0] == "a_1" and e.kind != "claim.deposited"}
    heard = {pid for pid, p in w.persons.items() for c in p.ledger if c.id in {P.H(w.world_seed, 0, pid, f"seen:{x}") for x in spoke}}
    assert "p_low" in heard and "p_high" not in heard, heard


def test_what_happened_on_a_day_reaches_who_was_knotted_or_held_the_thing_that_day():
    """`p_low` speaks on day 1, knotted to the King, who is in another town; the knot ends on day 10, before WITNESS runs. The King hears of day 1 all the same.
    And the Duke, who held his seat on day 1 and gave it up on day 10, is kept as its holder on day 1 and not on day 10."""
    w = P.tiny_world()
    w.add_tenure(Tenure("t_knot", "p_king", "p_low", "knot", since=0))
    d = SeasonDriver(w)
    sc = [Scene(f"sc_{n}", pid, [Act(f"a_{n}", pid, "utter", payload={"subject": "S"}, scene=f"sc_{n}", day=n)], day=n) for n, pid in ((1, "p_low"), (10, "p_other"))]
    d.deliberate = lambda *_: {x.id: x for x in sc} if d.lap == 0 else {}
    resolve = d.resolve

    def ending(token, acts, depth, scenes=None):
        if d.day == 10:
            for t in w.tenures:
                if t.id == "t_knot" or (t.subject, t.object) == ("p_high", "off_duke"):
                    t.until = w.tick
        return resolve(token, acts, depth, scenes=scenes)
    d.resolve = ending
    d.season(P.NOCHOOSE, None, contest_max_depth=1)
    spoke = {n: next(e for e in w.log if e.causes and e.causes[0] == f"a_{n}" and e.kind != "claim.deposited") for n in (1, 10)}
    told = {e.changes[0].subject for e in w.log if e.kind == "claim.deposited" and e.causes[0] == spoke[1].id}
    assert told & {c.id for c in w.persons["p_king"].ledger}
    assert ["off_duke" in w._kept_days[n][1].holds.get("p_high", ()) for n in (1, 10)] == [True, False]


def test_a_figure_read_again_on_a_later_day_is_held_as_he_last_saw_it():
    w = P.tiny_world()
    d = SeasonDriver(w)
    for n, (day, units) in enumerate(((2, 10), (5, 10), (9, 6))):
        a = Act(f"a_{n}", "p_low", "utter", payload={"subject": "S"})
        w.acts.append(a)
        e = Event(f"e_{n}", "proposition.uttered", [], causes=[a.id], emitted_at=w.tick, observed=(Observation("S", "stores:grain", units),), day=day)
        d.act_of[e.id] = a
        w.log.append(e)
    d.witness(mint_token(w, WriteClass.INTERIOR), list(w.log))
    held = [(c.lap, c.value) for c in w.persons["p_low"].ledger if c.predicate == "stores:grain"]
    assert held == [(2, 10), (9, 6)], held
    assert LedgerReader(w.persons["p_low"].ledger).read("S", "stores:grain") == 6, "and it is what he believes"


def _drive(w, choose):
    d = SeasonDriver(w)
    d.season(choose, None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    return d


def test_the_rules_turning_an_act_away_cost_its_day_and_no_count_and_both_fives_shrink_with_a_wound():
    w = P.tiny_world()
    asked = {}

    def choose(p, v, s, ask):
        if p.id != "p_low":
            return []
        a = ask()
        asked[d.lap] = (a.talks, a.wrote, a.day)      # a `tie` is a small meeting
        # nobody of that name exists: refused at admission
        return [Act("a_no", p.id, "tie", payload={"subject": "p_nobody", "to": "p_nobody"})] if d.lap == 0 else []
    d = SeasonDriver(w)
    d.season(choose, None, contest_max_depth=1)
    refused = [e for e in w.log if e.causes[0] == "a_no"]
    assert refused and all(e.degree is None for e in refused), [e.kind for e in refused]
    assert asked[0] == (5, 5, 1) and asked[1] == (5, 5, 19), asked
    assert w.acts.scenes()[-1].talk == 0 and w.acts.scenes()[-1].day == 1
    assert w.acts.get("a_no").form == "", "kept on the act, which is saved with the world: it was no meeting and no letter"
    hurt = P.tiny_world()
    hurt.persons["p_low"].body = 1
    seen = {}
    _drive(hurt, lambda p, v, s, ask: seen.setdefault(p.id, (int(ask()), ask().wrote)) and [])
    assert seen["p_mid"] == (5, 5) and seen["p_low"][0] == seen["p_low"][1] < 5, seen


def test_what_a_person_did_is_spent_for_the_season_and_what_others_brought_him_is_not():
    """Six people each meet `p_king`; he still has five to start. One of them meets him and has four."""
    w = P.tiny_world()
    asked = {}

    def choose(p, v, s, ask):
        asked[p.id, d.lap] = ask().talks
        if d.lap or p.id == "p_king":
            return []
        return [Scene(f"sc_{p.id}", p.id, [Act(f"a_{p.id}", p.id, "interview", payload={"subject": "p_king"}), Act(f"b_{p.id}", p.id, "tend", payload={"subject": "p_mid"})])]
    d = SeasonDriver(w)
    d.season(choose, None, contest_max_depth=1)
    assert asked["p_king", 1] == 5
    held = {sc.actor: sc.talk == 0 for sc in w.acts.scenes()}
    assert held and all(asked[who, 1] == (5 if away else 4) for who, away in held.items()), (held, asked)
    assert not all(held.values()), "at least one meeting must have been held, or nothing was tested"


def test_long_work_holds_him_into_the_next_stretch_and_the_ids_stay_apart():
    w = P.tiny_world()
    free = {}

    def choose(p, v, s, ask):
        if p.id != "p_high":
            return []
        free[d.lap] = ask().day, ask().held
        return [Act("a_long", p.id, "restore", payload={"subject": "site_harbour", "site": "site_harbour"})] if d.lap == 0 else [Act("a_long", p.id, "utter", payload={"subject": ("S", "D", "R", "Hh")[d.lap - 1]})]
    d = SeasonDriver(w)
    d.season(choose, None, contest_max_depth=1)
    assert free[0] == (1, 0) and free[1] == (19, 20), "twenty days from day 1 hold him until day 20: from day 19 he may do what can be done beside it"
    ids = [a.id for a in w.acts]
    assert len(ids) == len(set(ids)) == 5


def test_a_thing_already_done_takes_no_days_of_the_scene_it_is_dropped_from():
    """Twenty days of work done from day 1, then handed back in one scene with a word said in a day: only the word is left, and it takes the day it takes."""
    w = P.tiny_world()

    def choose(p, v, s, ask):
        if p.id != "p_low" or d.lap not in (0, 2):
            return []
        work = Act(f"a_work_{d.lap}", p.id, "restore", payload={"subject": "site_harbour"})
        return [work] if d.lap == 0 else [Scene("sc_two", p.id, [work, Act("a_word", p.id, "utter", payload={"subject": "S"})])]
    d = SeasonDriver(w)
    d.season(choose, None, contest_max_depth=1)
    assert [([a.verb for a in sc.acts], sc.day, sc.days) for sc in w.acts.scenes()] == [(["restore"], 1, 20), (["utter"], 37, 1)]


@pytest.mark.parametrize("lap", [0, 1])
def test_one_opportunity_handed_back_twice_is_taken_once_a_season(lap):
    """A chooser that packs for itself returns one deed twice, in two scenes, in every stretch from `lap` on. A whole stretch is released at once, so the second is dropped there."""
    w = P.tiny_world()

    def choose(p, v, s, ask):
        if p.id != "p_low" or d.lap < lap:
            return []
        return [Act(f"a_{d.lap}_{n}", p.id, "create_record", payload={"subject": "S"}) for n in range(2)]
    d = SeasonDriver(w)
    d.season(choose, None, contest_max_depth=1)
    assert [a.verb for a in w.acts] == ["create_record"], [(a.verb, a.day) for a in w.acts]


def test_a_subordinate_is_ordered_a_stranger_is_written_to_and_an_answer_is_free_once():
    """`world_q.reach_query` over a hand-built world: the Duke (`off_duke`, rung `D`) writes to a man sworn to his seat, to the King, and back to the King who wrote to him first."""
    w = P.tiny_world()
    duke, seat = w.persons["p_high"], "off_duke"
    w.add_tenure(Tenure("t_sworn", "p_mid", seat, "oblige", since=0))
    reach = world_q.reach_query(w, duke, world_q.letters_sent(w))
    assert reach("issue", {"subject": "S", "to": "p_mid"}, seat).form == ORDER
    assert reach("issue", {"subject": "S", "to": "p_king"}, seat).form == WROTE
    assert reach("issue", {"subject": "S", "to": "p_mid"}, None).form == WROTE, "without the seat he is one man writing to another"

    def sent(aid, who, to, about):              # the King lives in `R`, outside the Duke's town
        w.acts.append(Act(aid, who, "argue", payload={"subject": about, "to": to}, form=WROTE, sent_to=to))
    sent("l_1", "p_king", "p_high", "t_m")
    assert reach_at(w, duke, "t_m") == REPLY and reach_at(w, duke, "t_other") == WROTE
    w.acts.append(Act("l_2", "p_high", "argue", payload={"subject": "t_m", "to": "p_king"}, form=REPLY, sent_to="p_king"))
    assert reach_at(w, duke, "t_m") == WROTE, "the second piece is one of his five"


def reach_at(w, p, matter):
    return world_q.reach_query(w, p, world_q.letters_sent(w))("argue", {"subject": matter, "to": "p_king"}).form


def test_the_same_seed_gives_the_same_season_twice():
    def run():
        w = P.build_world(0) if hasattr(P, "build_world") else P.tiny_world()
        d = _drive(w, lambda p, v, s, ask: [Act(P.H(1, w.tick, p.id, f"u{d_of(w)}"), p.id, "utter", payload={"subject": "S"})])
        return w.content_hash()
    assert run() == run()


def test_a_walk_waits_out_long_work_and_is_not_made_after_the_last_day_of_the_stretch():
    def reach(verb, payload, via):
        return reach_of(verb)._replace(days=0, walks=True) if verb == "move" else reach_of(verb)
    walk = Candidate("move", "h_1", {"to": "h_1"})
    assert take_days(3, 0, 0, "", False, True) == (3, 3, 0) and take_days(19, 20, 0, "", False, True) == (21, 19, 20), "no day of its own, and never out from under the work"
    assert [sc.acts[0].verb for sc in _pack([walk], _allow(day=19, held=20, reach=reach))] == ["move"]
    assert [sc.acts[0].verb for sc in _pack([Candidate("examine", "s_0"), walk], _allow(day=18, last=18, reach=reach))] == ["examine"]

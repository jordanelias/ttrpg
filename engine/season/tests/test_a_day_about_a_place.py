"""v17 M.D9 (DAYS-ANSWER): A DAY ABOUT THE PLACE ONE IS IN carries up to three small things, to whoever is there. It takes the day of whoever goes about, and none of the five, and none of theirs;
who holds an office is reached only as a caller."""

from __future__ import annotations

from ..data.days import MET, SMALL, YES, Reach
from ..data.fixtures import DEFAULT_FIXTURES
from ..decision.budget import Allowance
from ..decision.choose import pack_scenes
from ..harness import probes as P
from ..queries.world_q import reach_query
from ..state.carriers import Act, Candidate, Claim, Person, Tenure
from .test_the_answer import Run

ME, DUKE = "p_low", "p_high"
OTHERS = ("p_mid", "p_other", "p_x1", "p_x2")


def _pack(cands, **kw):
    allow = Allowance(kw.pop("met", 5), **{"wrote": 5, "day": 1, "last": 90, "end": 90, **kw})
    return pack_scenes(Person(ME), list(cands), allow, DEFAULT_FIXTURES, lambda *a: ":".join(a))


def _tell(to, about="S"):
    return Candidate("tell", about, {"to": to})


def test_three_small_things_fill_a_day_and_the_fourth_opens_another():
    got = _pack([_tell(f"p_{n}") for n in range(4)], met=0)
    assert [(len(sc.acts), sc.days, sc.met) for sc in got] == [(3, 1, 0), (1, 1, 0)], "someone with none of the five left still has things to do"
    assert [a.after for sc in got for a in sc.acts] == [None] * 4, "what one of them says conditions nothing with the next"


def test_a_small_thing_for_someone_they_are_meeting_goes_into_the_meeting_while_there_is_room():
    tie = Candidate("tie", "p_b", {"to": "p_b"})
    got = _pack([tie, _tell("p_b"), _tell("p_c"), _tell("p_b", "D"), _tell("p_b", "R")])
    assert [[(a.verb, a.payload["to"], a.payload["subject"]) for a in sc.acts] for sc in got] == [
        [("tie", "p_b", "p_b"), ("tell", "p_b", "S"), ("tell", "p_b", "D")], [("tell", "p_c", "S"), ("tell", "p_b", "R")]]


def test_one_thing_a_scene_still_means_one():
    got = pack_scenes(Person(ME), [_tell(f"p_{n}") for n in range(3)], Allowance(5, wrote=5, day=1, last=90, end=90), DEFAULT_FIXTURES.sweep("scene_packing_rule", "one_per_scene"), lambda *a: ":".join(a))
    assert [len(sc.acts) for sc in got] == [1, 1, 1]


def _town(knows=True):
    w = P.tiny_world()
    for pid in OTHERS:
        if pid not in w.persons:
            w.persons[pid] = Person(pid, pid)
            w.add_tenure(Tenure(f"t_{pid}", pid, "Hh", "contain", since=0))
    next(t for t in w.persons[DUKE].tenures if t.kind == "contain").object = "Hh"       # the duke is in the same room
    me = w.persons[ME].ledger
    me.append(Claim("c_topic", ME, "S", "seen", True, w.tick, "firsthand", 100, "own"))
    if knows:
        me.append(Claim("c_seat", ME, "off_duke", "held_by", DUKE, w.tick, "told_by", 100, "own"))
    return w


def _tells(w, to):
    return lambda pid, lap: [Act(f"a_{t}", ME, "tell", payload={"subject": "S", "to": t}) for t in to] if (pid, lap) == (ME, 0) else []


def test_whoever_holds_a_higher_office_so_far_as_they_have_heard_is_met_and_not_told_in_passing():
    for knows, form in ((True, MET), (False, SMALL)):
        w = _town(knows)
        assert reach_query(w, w.persons[ME], {})("tell", {"subject": "S", "to": DUKE}).form == form
        assert reach_query(w, w.persons[ME], {})("tell", {"subject": "S", "to": "p_mid"}).form == SMALL
    # what is said OF an office holder, to nobody in particular, is no word to them
    assert reach_query(w, w.persons[ME], {})("utter", {"subject": DUKE}).form == SMALL
    # the newest they have heard is what counts
    w = _town()
    w.add_tenure(Tenure("t_mine", ME, "off_duke", "hold", since=0))     # one whose seat stands as high is spoken to in passing
    assert reach_query(w, w.persons[ME], {})("tell", {"subject": "S", "to": DUKE}).form == SMALL
    w = _town()
    w.persons[ME].ledger.append(Claim("c_new", ME, "off_duke", "held_by", "p_mid", w.tick, "told_by", 100, "own", 5))
    reach = reach_query(w, w.persons[ME], {})
    assert [reach("tell", {"subject": "S", "to": x}).form for x in (DUKE, "p_mid")] == [SMALL, MET]


def test_an_office_holder_who_practises_alone_calls_on_nobody():
    w = _town()
    w.persons[ME].ledger.append(Claim("c_mine", ME, "off_dicastery", "held_by", ME, w.tick, "told_by", 100, "own"))
    assert reach_query(w, w.persons[ME], {})("train", {"subject": ME}).form == SMALL
    w.persons["p_mid"].ledger.append(Claim("c_his", "p_mid", "off_dicastery", "held_by", ME, w.tick, "told_by", 100, "own"))
    assert reach_query(w, w.persons["p_mid"], {})("train", {"subject": ME}).form == MET, "the control: another who trains them"


def test_a_word_to_an_office_holder_is_asked_for_and_counted_and_one_to_anybody_else_is_neither():
    w = _town()
    asked = []
    r = Run(w, _tells(w, (DUKE, "p_mid")), lambda pid, act: asked.append(pid) or YES).season()
    assert asked == [DUKE] and r.d._spent[ME, "talk"] == 1 and r.left[ME, 0, 1] == 4
    assert not r.d._busy.get("p_mid") and r.d._busy[DUKE], "whoever is spoken to in passing keeps the day"


def test_an_office_holder_is_asked_for_a_word_and_not_for_a_lie():
    w = _town()
    asked = []
    Run(w, lambda pid, lap: [Act("a_l", ME, "lie", payload={"subject": "S", "to": DUKE})] if (pid, lap) == (ME, 0) else [], lambda pid, act: asked.append((pid, act.verb)) or YES).season()
    assert asked == [(DUKE, "tell")] and [a.verb for a in w.acts] == ["lie"]


def test_someone_in_another_town_takes_no_place_in_the_day():
    w = _town()
    w.persons["p_mid"].tenures[:] = [t for t in w.persons["p_mid"].tenures if t.kind != "contain"]
    reach = reach_query(w, w.persons[ME], {})
    assert reach("interview", {"subject": "p_mid"}).form == "own" and reach("interview", {"subject": "p_other"}).form == SMALL


def test_one_thing_said_in_passing_hangs_on_no_other():
    got = _pack([Candidate("interview", "p_a"), Candidate("utter", "p_a")])
    assert [[a.verb for a in sc.acts] for sc in got] == [["interview", "utter"]] and [a.after for a in got[0].acts] == [None, None]


def test_a_friendship_costs_a_small_meeting_and_force_costs_a_scene():
    """v19 FREE WORDS (ED-SC-0104): with no scene left and small meetings left, he still makes friends and cannot fight; the scene the fight takes is not one of the small ones."""
    def met(verb, payload, via):
        return Reach(MET, 1, payload["to"] if "to" in payload else payload["subject"], False)
    both = [Candidate("tie", "p_a", {"to": "p_a"}), Candidate("fight", "p_b", {"to": "p_b"})]
    pack = lambda allow: [(a.verb, sc.met, sc.talk) for sc in pack_scenes(Person(ME), list(both), allow, DEFAULT_FIXTURES, lambda *a: ":".join(a)) for a in sc.acts]
    assert pack(Allowance(0, wrote=5, day=1, last=90, end=90, reach=met, talks=5)) == [("tie", 0, 1)]
    assert pack(Allowance(5, wrote=5, day=1, last=90, end=90, reach=met, talks=0)) == [("fight", 1, 0)]

"""v17 M.D4 (DAYS-ANSWER): WHO HOLDS AN OFFICE HEARS SEVERAL CALLERS IN A DAY, by the rung the office sits at; anyone else, one."""

from __future__ import annotations

import random

import pytest

from ..data.days import LATER, YES
from ..data.fixtures import DEFAULT_FIXTURES
from ..data.rosters import APPROACH_DEFERRED
from ..decision.choose import Request, settle_requests
from ..harness import probes as P
from ..loop import deliberate as DEL
from ..queries import world_q
from ..queries.world_q import callers_heard
from ..state.carriers import Act, Claim, Office, Person, Tenure
from .test_the_answer import Run

DUKE = "p_high"                             # holds `off_duke`, which sits at a duchy
CALLERS = ("p_low", "p_mid", "p_other", "p_c4", "p_c5")


def _town(asked=DUKE):
    """The world with five who may call on `asked`, each having heard of them, all in one settlement."""
    w = P.tiny_world()
    for pid in CALLERS:
        if pid not in w.persons:
            w.persons[pid] = Person(pid, pid)
            w.add_tenure(Tenure(f"t_{pid}", pid, "Hh", "contain", since=0))
        w.persons[pid].ledger.append(Claim(f"c_{pid}", pid, asked, "seen", True, w.tick, "firsthand", 100, "own"))
    return w


def _call(w, asked, callers):
    r = Run(w, lambda pid, lap: [Act(f"a_{pid}", pid, "tie", payload={"subject": asked, "to": asked})] if pid in callers and lap == 0 else [], lambda pid, act: YES).season()
    return r, sorted(a.day for a in w.acts if a.verb == "tie")


def test_a_duke_hears_four_in_a_day_and_a_man_with_no_office_one():
    w = _town()
    r, days = _call(w, DUKE, CALLERS)
    assert days == [1, 1, 1, 1, 2] and not r.events(APPROACH_DEFERRED)
    assert (DUKE, "met") not in r.d._spent and r.left[DUKE, 0, 1] == 5, "his own five do not grow or shrink"
    w = _town("p_mid")
    _r, days = _call(w, "p_mid", ("p_low", "p_other", "p_c4"))
    assert days == [1, 2, 3]


def test_the_number_is_the_highest_offices_and_an_office_on_no_rung_hears_one():
    w = P.tiny_world()
    assert callers_heard(w, DUKE) == 4 and callers_heard(w, "p_mid") == 1
    w.add_tenure(Tenure("t_dic", "p_mid", "off_dicastery", "hold", since=0))
    assert callers_heard(w, "p_mid") == 1, "that office sits on no rung"
    for rung, n in (("S", 2), ("R", 5)):
        w.offices[f"off_{rung}"] = Office(f"off_{rung}", "Seat", rung, [], faction="Valorsmark")
        w.add_tenure(Tenure(f"t_{rung}", "p_mid", f"off_{rung}", "hold", since=0))
        assert callers_heard(w, "p_mid") == n


def test_a_long_meeting_leaves_its_later_days_open_to_others_in_the_next_stretch():
    w = _town()
    def plan(pid, lap):
        if (pid, lap) == ("p_low", 0):
            return [*(Act(f"a_own_{n}", pid, "survey", payload={"subject": f"x_{n}"}) for n in range(17)), Act("a_cov", pid, "covenant", payload={"subject": "S", "to": DUKE})]
        return [Act("a_late", pid, "tie", payload={"subject": DUKE, "to": DUKE})] if (pid, lap) == ("p_mid", 1) else []
    Run(w, plan, lambda pid, act: YES).season()
    assert [(a.verb, a.day) for a in w.acts if a.verb != "survey"] == [("covenant", 18), ("tie", 19)], "day 18 to day 20, and the duke hears four"


def test_custody_leaves_him_one():
    w = P.tiny_world()
    w.add_tenure(Tenure("t_cell", DUKE, "off_dicastery", "detain", since=0))
    assert callers_heard(w, DUKE) == 1


def test_a_day_of_his_own_is_not_a_day_for_callers_and_a_full_stretch_puts_them_off_together():
    own = {(0, day) for day in range(1, 19)}
    asks = [Request(f"s{n}", f"p{n}", "duke", (3,), YES, hears=2) for n in range(3)]
    got = settle_requests(asks, {"duke": set(own), **{f"p{n}": {(0, 3)} for n in range(3)}}, DEFAULT_FIXTURES, 0, 18)
    assert [got[f"s{n}"] for n in range(3)] == [(LATER, (0, 19)), (LATER, (0, 19)), (LATER, (0, 20))]
    # and a meeting already promised for a day is one of that day's callers
    got = settle_requests(asks[:2], {"duke": own | {(0, 19)}, "p0": {(0, 3)}, "p1": {(0, 3)}}, DEFAULT_FIXTURES, 0, 18, {("duke", (0, 19)): 1})
    assert [got[f"s{n}"][1] for n in range(2)] == [(0, 19), (0, 20)]


@pytest.mark.parametrize("asked", [DUKE, "p_king"])
def test_the_same_callers_in_another_order_get_the_same_answers(monkeypatch, asked):
    def run(n):
        monkeypatch.setattr(DEL, "deliberation_order", lambda w: random.Random(n).sample(list(w.persons.values()), len(w.persons)))
        w = _town(asked)
        r, _days = _call(w, asked, CALLERS)
        return sorted((a.actor, a.day) for a in w.acts if a.verb == "tie"), w.content_hash()
    got = [run(n) for n in range(3)]
    assert got[0] == got[1] == got[2] and len(got[0][0]) == 5


def test_a_day_promised_after_he_has_set_out_takes_no_second_caller():
    """He sets out on day 2 and had promised somebody day 5. One who comes on day 4 is not given day 5 beside them."""
    w = _town()
    w.booked.append({"act": "a_x", "asker": "p_c5", "asked": DUKE, "season": 0, "day": 5, "days": 1, "at": "S", "acts": [], "occasion": None, "decided": "", "forgone": ()})
    from ..loop.driver import SeasonDriver
    from ..state.carriers import Scene
    d = SeasonDriver(w)
    d.day, w.frozen = 1, True
    journey = Act("a_go", DUKE, "move", payload={"subject": "Hh"}, day=2, form="road")
    call = Act("a_call", "p_low", "tie", payload={"subject": DUKE, "to": DUKE}, day=4, form="met", scene="s_call")
    scenes = {"s_go": Scene("s_go", DUKE, [journey], day=2, days=1), "s_call": Scene("s_call", "p_low", [call], day=4, days=1)}
    d._spent, d._busy = {("p_low", "met"): 1}, {DUKE: {1, 2, 4}, "p_low": {1, 2, 3, 4}}
    DEL._settle_approaches(d, scenes, {"s_go": (2,), "s_call": (4,)}, {"s_go"}, {pid: (w.persons[pid], None) for pid in w.persons}, world_q.booked_days(w), 18, lambda p, v, act: YES)
    assert scenes["s_call"].asked.said == LATER and scenes["s_call"].asked.when[1] > 18, scenes["s_call"].asked

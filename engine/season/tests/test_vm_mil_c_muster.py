"""`14_VERBS_MILITARY_C` (the muster), B22.19: the one reader of an army's state as its commander may command it, asked of the real fold on `build_realm(0)`.

The falsifier is FA's seatless-member probe (`test_fa_levy_through_the_seat.py`): a Varfell member who sits in no seat shares the Duke's faction and so the cohorts `raisable_by` lists, and a reader
that asked `raisable_by` alone would hand him room to raise; `army_state` asks `may_levy` through his muster seat.
"""
from __future__ import annotations

import pytest

from engine.season.boot.realm import build_realm
from engine.season.data.matrix import Step, WriteClass
from engine.season.harness import military_menu as MM
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.queries import world_q

pytestmark = pytest.mark.flat_fold          # the fold's eligibility, not the task draw

VARFELL, DUKE, UNSEATED = "fac_varfell", "p_npc_052", "p_npc_002"


def _fold(w, *acts) -> list:
    d = SeasonDriver(w)
    w.step, w.frozen = Step.RESOLVE, False
    ev = d.resolve(mint_token(w, WriteClass.ACTS), list(acts), 2)
    w.log.extend(ev)
    return [e.kind for e in ev]


def test_army_state_reads_the_cohorts_the_seat_may_levy():
    w = build_realm(0)
    assert "record.created" in _fold(w, MM.act_for(w, DUKE, "create_record"))
    rid = world_q.army_of(w, VARFELL)
    assert world_q.faction_holding(w, UNSEATED) == VARFELL and not w.seat_holds(UNSEATED), "fixture: a Varfell member who sits in no seat"
    reach = [c for c, x in w.persons.items() if x.is_cohort and x.weight > 1 and world_q.raisable_by(w, c, VARFELL)]
    assert reach, "vacuous unless the faction may raise some cohort"
    duke, unseated = world_q.army_state(w, rid, DUKE), world_q.army_state(w, rid, UNSEATED)
    assert {c for c, _t, _n in duke["raise"]} and not unseated["raise"], "the seat decides which cohorts he may levy, not the faction he belongs to"
    assert duke["muster_room"] is True and unseated["muster_room"] is False and duke["surplus"] is False
    assert duke["raise"] == MM.menu(w, DUKE).raise_, "the menu reads the same state"
    for who, state in ((DUKE, duke), (UNSEATED, unseated)):       # the grammar's stem answers the same state, `room`'s shape (`<stem>:<actor>`)
        assert world_q.WorldReader(w, who).read(rid, f"muster_room:{who}") is state["muster_room"]
        assert world_q.WorldReader(w, who).read(rid, f"surplus:{who}") is state["surplus"]

"""v17 BONDS/2: four bond effects, each read off the world the fold leaves (lane: the season loop's governance acts).

  * a second live `commit` by one person to one thing is declined;
  * a drafted covenant opens its maker's own `commit` to the terms in the same write;
  * the forgiver's size of wrong counts a grudge kept as feeling, not only the deeds he holds;
  * a seat nobody holds takes no oath.

The fourth bond effect (a won first invitation opens both commits) is in `test_cp_t09_conspire.py`.
"""
from __future__ import annotations

import dataclasses

from engine.season.data.matrix import Step, WriteClass
from engine.season.data.rosters import FACTION_CREED
from engine.season.queries.world_q import WAR_MOOD
from engine.season.harness import probes as P
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.seam.contest import Resolution
from engine.season.seam.wrappers import sigma
from engine.season.state.carriers import Act

import pytest

from .test_in12_covenant import DUKE, OTHER, _covenant, _live, _utter, _world

pytestmark = pytest.mark.notice_off


def _fold(w, d, act, degree="Success"):
    w.step, w.frozen = Step.RESOLVE, False
    out = d._fold(w, mint_token(w, WriteClass.ACTS), act, Resolution(degree, {}))
    w.log.extend(out)
    return [e.kind for e in out]


def _commit(pid, prop, key):
    return Act(id=key, actor=pid, verb="commit", payload={"subject": prop})


def test_a_second_live_commit_to_one_thing_is_declined():
    w, d = _world()
    pid = _utter(w, d)
    assert _fold(w, d, _commit(OTHER, pid, "c_1")) == ["commitment.made"], "control failed -- the first commit did not open"
    assert _fold(w, d, _commit(OTHER, pid, "c_2")) == ["commitment.refused"]
    assert _live(w, OTHER, pid) == ["commit"]


def test_a_covenant_opens_its_makers_commit_to_the_terms():
    w, d = _world()
    pid = _utter(w, d)
    held = _live(w, DUKE, pid)
    assert "commit" not in held, "control failed -- the maker was committed before he drafted"
    assert _fold(w, d, _covenant(pid)) == ["covenant.offered"]
    assert _live(w, DUKE, pid).count("commit") == 1
    assert _live(w, OTHER, pid) == [], "the counterparty was committed by the maker's act"
    assert _fold(w, d, _covenant(pid, key="cv_2")) == ["covenant.offered"]
    assert _live(w, DUKE, pid).count("commit") == 1, "a second covenant on the same terms doubled his word"


def test_a_grudge_kept_as_feeling_is_part_of_the_size_of_the_wrong():
    w = P.tiny_world()
    SeasonDriver(w)
    man = w.persons["p_mid"]
    assert sigma._grievance_of(w, "p_mid", "p_high")[0] == 0.0, "control failed -- a wrong was already held"
    man.stance = list(man.stance) + [("p_high", -1.0, 4.0)]
    assert sigma._grievance_of(w, "p_mid", "p_high")[0] == 4.0


def test_a_vacant_seat_takes_no_oath():
    w = P.tiny_world()
    d = SeasonDriver(w)
    seats = {o: any(t.kind == "hold" and t.object == o and t.live for t in w.tenures) for o in w.offices}
    vacant = [o for o, held in seats.items() if not held]
    assert vacant and seats["off_duke"], f"control failed -- need a held and a vacant seat: {seats}"
    act = lambda seat, key: Act(id=key, actor="p_mid", verb="oblige", payload={"subject": seat})
    assert _fold(w, d, act(vacant[0], "ob_v")) == ["duty.no_seat"]
    assert _fold(w, d, act("off_duke", "ob_h")) == ["duty.taken"]


@pytest.mark.parametrize("what", ["war", "emerged creed", "plain cause"])
def test_a_drafted_covenant_joins_its_maker_to_no_war_and_no_creed(what):
    """A paper on a war or a faction's creed opens nobody's `commit` to it: the maker would be waging the war, or enrolled in the faction, by drafting. CONTROL: a plain cause, where he is bound."""
    w, d = _world()
    pid = _utter(w, d)
    old = w.propositions[pid]
    changed = {"war": {"mood": WAR_MOOD}, "emerged creed": {"mood": FACTION_CREED["mood"], "predicate": FACTION_CREED["predicate"]}, "plain cause": {}}[what]
    w.propositions[pid] = dataclasses.replace(old, **changed)
    assert _fold(w, d, _covenant(pid)) == ["covenant.offered"]
    assert _live(w, DUKE, pid).count("commit") == (1 if what == "plain cause" else 0)

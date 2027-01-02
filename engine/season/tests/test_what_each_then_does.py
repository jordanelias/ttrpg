"""HAVE IT OUT, its third part (workplan v19 part 11): once a matter has been had out, each may do something about it, whoever was pressed first, one thing each (`world_q.had_it_out_with`). Lane: season_loop."""
from __future__ import annotations

import pytest

from ..data.verbs import PRESSED_KIND
from ..decision import opening_set
from ..decision.choose import occasion_of
from ..queries import world_q
from ..queries.world_q import had_it_out_with
from ..state.carriers import Act, Scene, View
from .test_fieldwork_follow_up import _script
from .test_fieldwork_offers_had_out import DUKE, HAD_OUT, OTHER, _fold, _turned_down, _visit
from .test_command_basis import _move
from .test_v19_war_last_resort import _harmed
from .test_in12_covenant import give_at_success  # noqa: F401

pytestmark = pytest.mark.usefixtures("give_at_success")


def _had_out():
    w, d, _terms = _turned_down()
    out, _after = _visit(w, d, _script(HAD_OUT), lambda p, asked, options: options[-1])
    return w, d, next(e.id for e in out if e.kind == PRESSED_KIND)


def _offered(w, pid):
    p = w.persons[pid]
    return {c.verb for q in world_q.questions_for(w, p) for c in opening_set(p, View(pid, [], w.fixtures.get("view_k")), q, w.fixtures)
            if (hit := occasion_of(p, c, q, w.fixtures)) is not None and hit[1] in ("parted_well", "parted_ill")}


def test_whoever_was_pressed_first_and_then_whoever_pressed_them_one_thing_each():
    """CONTROL: before anything was had out neither has anything to do about it."""
    w, d, _terms = _turned_down()
    assert had_it_out_with(w, OTHER) == had_it_out_with(w, DUKE) == {}
    w, d, meeting = _had_out()
    assert had_it_out_with(w, OTHER) == {DUKE: meeting} and had_it_out_with(w, DUKE) == {}
    assert "tie" in _offered(w, OTHER) and not _offered(w, DUKE)
    grudge = (DUKE, -1, 3)
    w.persons[OTHER].stance.append(grudge)
    assert "tie" not in _offered(w, OTHER), "nobody makes friends of somebody they think ill of for having had it out with them"
    assert not _offered(w, OTHER), "nor is there anything to do about it for somebody merely disliked"
    wrong = _harmed(w, OTHER, DUKE, "body.changed", w.tick, touched=OTHER)
    _move(w, DUKE, world_q.place_of(w, OTHER))
    assert any((DUKE, "parted_ill") in q.occasions for q in world_q.questions_for(w, w.persons[OTHER])) and not _offered(w, OTHER), "nor, for a wrong, is anybody pushed to a duel"
    w.persons[OTHER].stance.remove(grudge)
    w.persons[OTHER].ledger[:] = [x for x in w.persons[OTHER].ledger if x.id != wrong]
    tie = Act("a_tie", OTHER, "tie", payload={"subject": DUKE, "to": DUKE}, day=3, scene="s_tie")
    q = next(q for q in world_q.questions_for(w, w.persons[OTHER]) if (DUKE, "parted_well") in q.occasions)
    out = _fold(w, d, [tie], scenes={"s_tie": Scene("s_tie", OTHER, [tie], occasion=q, day=3)})
    assert had_it_out_with(w, OTHER) == {} == had_it_out_with(w, DUKE), "one thing; and the other, who has not been told of it, does not act on it"
    assert meeting in next(e for e in out if "a_tie" in e.causes).causes, "and it is told as one story"
    w.today = 40
    assert had_it_out_with(w, DUKE) == {OTHER: meeting}
    _fold(w, d, [Act("a_tie_back", DUKE, "tie", payload={"subject": OTHER, "to": OTHER}, day=40)])
    assert had_it_out_with(w, DUKE) == had_it_out_with(w, OTHER) == {}, "it is over"


def test_whoever_pressed_them_does_not_wait_for_ever_nor_does_it_stand_for_ever():
    w, _d, meeting = _had_out()
    w.tick += 1
    assert had_it_out_with(w, DUKE) == {OTHER: meeting} and had_it_out_with(w, OTHER) == {DUKE: meeting}
    w.tick += 1
    w.discard_caches()
    assert had_it_out_with(w, DUKE) == had_it_out_with(w, OTHER) == {}

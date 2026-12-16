"""v16 B38.83 (`U5d_SE` edit 2; A-56; `04` §A.1 T-l): A COHORT FORMS ONLY THE HEAVY MOVES, BEHIND `Fixtures cohort_moves_on`. Lane: the season loop
(`decision/options.py::opening_set` on the hungry town `harness/scarce.py::governed` builds: its populace is ONE COHORT, a `Person` at `weight > 1`, and its
steward and reeves are named persons at weight 1).

With the switch on, a person for whom `Person.is_cohort` holds forms only the verbs of `rosters.yaml: cohort_moves` (`data.rosters.COHORT_MOVES`); a named person
forms what he did; off, everybody forms what they did (the control and the revert).
"""
from __future__ import annotations

from ..data.fixtures import DEFAULT_FIXTURES
from ..data.rosters import COHORT_MOVES
from ..decision import assemble
from ..decision.options import opening_set
from ..harness import scarce as S
from ..queries import world_q
from .test_aggrieved import LORD, _grieved_town

_ON, _OFF = DEFAULT_FIXTURES.sweep("cohort_moves_on", True), DEFAULT_FIXTURES.sweep("cohort_moves_on", False)


def _town(fx):
    """B51.04's grieved town (the populace is aggrieved at its reeve, so `petition` forms on him), under `fx`."""
    w = _grieved_town(1.0)
    w.fixtures = fx.sweep("aggrieved_threshold", 1.0)
    return w


def _formed(w, pid) -> set:
    """Every verb `pid` forms a Candidate of, over every question `questions_for` hands him."""
    p = w.persons[pid]
    return {c.verb for q in world_q.questions_for(w, p) for c in opening_set(p, assemble(p, q, 12), q, w.fixtures)}


def test_a_cohort_forms_only_the_roster():
    """The arm's flip, read on the hand-built cohort: off, the populace forms a verb outside the roster (the control: the roster restriction is not an empty
    opening set); on, everything it forms is a member of `COHORT_MOVES`, and what it forms is not empty."""
    off, on = _town(_OFF), _town(_ON)
    assert off.persons[S.POPULACE].is_cohort and on.persons[S.POPULACE].is_cohort, "fixture: the populace is no cohort"
    before, after = _formed(off, S.POPULACE), _formed(on, S.POPULACE)
    assert before - set(COHORT_MOVES), "control failed -- the cohort forms nothing outside the roster at the control"
    assert "petition" in before & after and after <= set(COHORT_MOVES), sorted(after - set(COHORT_MOVES))
    assert after <= before, "the switch added a verb"


def test_a_named_person_is_unrestricted():
    """The same person at weight 1 (the populace made a named person; the steward, reeve and lord form nothing in this town since the slate repair, so they cannot
    observe it): with the switch on he forms exactly what he forms with it off, and that includes verbs outside the roster."""
    formed = {}
    for name, fx in (("off", _OFF), ("on", _ON)):
        w = _town(fx)
        w.persons[S.POPULACE].weight = 1
        assert not w.persons[S.POPULACE].is_cohort
        formed[name] = _formed(w, S.POPULACE)
    assert formed["on"] == formed["off"]
    assert formed["on"] - set(COHORT_MOVES), "control failed -- the named person forms nothing outside the roster"

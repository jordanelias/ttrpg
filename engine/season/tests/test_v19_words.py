"""v19 WORDS -- the chronicle is told in sentences, and a warrant or an errand is prompted by what opened it.

What each observes: the telling of a played season names places and people and never an id or a blank (WLD-003, WLD-013); an `arrest` made on a warrant
cites the writing of that warrant, not the arrested man's last change (WLD-021)."""
from __future__ import annotations

import re

from ..harness import chronicle as CH
from ..harness import storybar as SB
from ..loop import resolve as R
from ..state.carriers import Question
from .test_in12_arrest import DUKE, PRISONER, WATCH, WATCHMAN, _act, _warrant_to_watchman, _world
from ._seat_at_success import writ_at_success  # noqa: F401  (the fixture)

#: An id as the world writes one: a minted hex id, or a kind prefix and an underscore.
ID = re.compile(r"[0-9a-f]{12,}|\brec:|\b(?:p|set|b|q|off|terr|fac|prop|cohort|army|rec|t)_[a-z0-9_]+")


def test_a_played_season_is_told_in_sentences_that_name_no_id_and_leave_no_blank():
    w, d, _bounds = SB.drive(0, 1, "off", 40)
    lines = CH.story(w, d.act_of)
    said = [x for x in lines if x.startswith("  ") and not x.startswith("      ")]
    assert len(said) >= 5, lines                                                      # the season has something to tell, so the checks below see it
    assert any(x.startswith("      because ") or x.startswith("      Chance") for x in lines), lines                  # and why someone chose
    for x in lines:
        assert not ID.search(x), x
        assert "  " not in x.strip() and " ," not in x and "{" not in x, x            # no blank where a name should be


def test_an_arrest_is_prompted_by_the_writing_of_its_warrant(writ_at_success):
    w, d = _world()
    rid = _warrant_to_watchman(w, d)
    wrote = next(e.id for e in w.log if e.kind == "dispensation.issued")
    act = _act("a1", "arrest", WATCHMAN, WATCH, subject=PRISONER)
    occ = Question("q1", "claim_landed", (PRISONER,), about=rid, occasions=((PRISONER, "warrant"),))
    assert R._opening_of(w, act, occ, PRISONER) == [wrote]


def test_a_claim_and_an_act_name_the_right_doer():
    w, _d = _world()
    words = CH.Words(w, CH.telling(), {DUKE: "Ada", PRISONER: "Bo", WATCHMAN: "Cy"})
    assert words.claim(DUKE, "war.declared", True) == "Ada declared war on someone"          # an unpaired deed's claim is about who did it
    assert words.claim(PRISONER, "person.died", True) == "Bo died"                            # a paired one is about who it befell
    assert words.claim(PRISONER, "body.changed", True, DUKE) == "Ada wounded Bo"
    assert words.claim(PRISONER, "exists:Person", 0) == "Bo no longer exists"
    fight = _act("f1", "fight", WATCHMAN, None, subject=PRISONER)
    assert words.act(fight, "body.changed", WATCHMAN) == "Bo wounded Cy"                       # the attacker hurt: the other party did it
    assert words.act(fight, "body.changed", PRISONER) == "Cy wounded Bo"

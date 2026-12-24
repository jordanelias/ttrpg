"""B28.08 (S1-D §4): HELPERS FOR A HAND-BUILT `commit`; B28.09 (S1-B §3): AND FOR A HAND-BUILT `covenant`; B28.03 (S1-B §2): AND FOR A HAND-BUILT ANSWER TO A WRIT. Not a test file.

`commit` is DRAWN (a `graded_tasks` row): the word is given at a band, and a lost draw opens no edge (`commitment.failed`). A test that plants a `commit` as plumbing (a faction's
member, a plot's backer, a covenant's party, an admission) wants the edge, not the roll, so it resolves under `commits_at`, which folds every `commit` at a PLANTED band through the
real fold and gate (`SeasonDriver._fold`, the seam's own dispatch with the band its draw decided) and leaves every other act's draw alone. Success is the band whose kinds are the
old undrawn act's (`commitment.made`) and whose edge weighs 1.0 (`Fixtures.degree_weight`), so an assertion on the kinds or on a faction's weight reads what it read before.
"""
from __future__ import annotations

from contextlib import contextmanager

from ..loop.driver import SeasonDriver
from ..seam.contest import Resolution

#: the band a planted `commit` folds at: the kinds of the act before it was drawn (`commitment.made`) and weight 1.0.
PLANTED_BAND = "Success"


def _planted(verb: str, band: str):
    """`SeasonDriver._grade` with every act of `verb` folded at `band` through the real fold and gate; every other verb draws as it would."""
    grade = SeasonDriver._grade

    def planted(self, w, token, a, route):
        return self._fold(w, token, a, Resolution(band, {})) if a.verb == verb else grade(self, w, token, a, route)
    return grade, planted


@contextmanager
def commits_at(band: str = PLANTED_BAND):
    """Every `commit` resolved inside the block is folded at `band`; every other verb draws as it would."""
    grade, planted = _planted("commit", band)
    SeasonDriver._grade = planted
    try:
        yield
    finally:
        SeasonDriver._grade = grade


@contextmanager
def covenants_at(band: str = PLANTED_BAND):
    """B28.09: every `covenant` resolved inside the block is drafted at `band` (the instrument's `force` is the band); every other verb draws as it would. Success reads as the instrument before it was drawn."""
    grade, planted = _planted("covenant", band)
    SeasonDriver._grade = planted
    try:
        yield
    finally:
        SeasonDriver._grade = grade


@contextmanager
def declarations_at(band: str = PLANTED_BAND):
    """S-R04 drew `create_record` (a `graded_tasks` row: a lost draw is `record.spoiled` and no Record): every `create_record` resolved inside the block is folded at `band`; every
    other verb draws as it would. For a test that declares a works as plumbing and asks what is then founded, built or asked of it."""
    grade, planted = _planted("create_record", band)
    SeasonDriver._grade = planted
    try:
        yield
    finally:
        SeasonDriver._grade = grade


@contextmanager
def answers_at(band: str = PLANTED_BAND):
    """B28.03: every answer to a writ (`rosters.yaml: writ_answers`: `comply`, `evade / defy`) resolved inside the block is folded at `band`; every other verb draws as it would.
    Success reads as the answer before it was drawn (`compliance.given`, `compliance.withheld`). For a test whose question is the answer's plumbing, never its draw
    (`test_vm_s1_b_documents.py` reads the draw, and must not use this)."""
    from ..data.verbs import WRIT_ANSWERS
    grade = SeasonDriver._grade

    def planted(self, w, token, a, route):
        return self._fold(w, token, a, Resolution(band, {})) if a.verb in WRIT_ANSWERS else grade(self, w, token, a, route)
    SeasonDriver._grade = planted
    try:
        yield
    finally:
        SeasonDriver._grade = grade

"""HELPERS THAT PLANT THE BAND OF A DRAWN ACT (`create_record`, and an answer to a writ). Not a test file.

A test whose question is what follows the act, never its draw, resolves it under one of these, which folds it at a PLANTED band through the real fold and gate
(`SeasonDriver._fold`, the seam's own dispatch with the band its draw decided) and leaves every other act's draw alone.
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

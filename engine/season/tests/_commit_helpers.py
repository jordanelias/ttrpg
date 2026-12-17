"""B28.08 (S1-D §4): HELPERS FOR A HAND-BUILT `commit`. Not a test file.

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


@contextmanager
def commits_at(band: str = PLANTED_BAND):
    """Every `commit` resolved inside the block is folded at `band`; every other verb draws as it would."""
    grade = SeasonDriver._grade

    def planted(self, w, token, a, route):
        return self._fold(w, token, a, Resolution(band, {})) if a.verb == "commit" else grade(self, w, token, a, route)
    SeasonDriver._grade = planted
    try:
        yield
    finally:
        SeasonDriver._grade = grade

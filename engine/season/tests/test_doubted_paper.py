"""B26.02 (`16_PESSIMIST_FI_B` edit 1): ONE READER SAYS WHICH PAPERS A PERSON DOUBTS.

Lane: `fi_season` (game-state: reads a held ledger's claims). `person_q.doubted` is the subjects of held claims whose predicate is a `COVERT_KINDS` member with a true value.
The red-until-later tests (B26.03 formation off a doubted paper, B26.04 `ledger_names`, B26.05 the empty sheet key) are written by their own rows.
"""
from __future__ import annotations

from ..data.rosters import COVERT_KINDS
from ..queries.person_q import doubted
from ..state.carriers import Claim


def _claim(i, subject, predicate, value):
    return Claim(f"c{i}", "p_holder", subject, predicate, value, 0, "seen", 100, "own")


def test_doubted_reads_covert_kind_claims():
    forged = _claim(0, "rec_a", "record.forged", True)
    assert "record.forged" in COVERT_KINDS
    assert doubted([forged]) == frozenset({"rec_a"})
    # controls: a false value, a non-covert predicate and an empty ledger doubt nothing
    assert doubted([_claim(1, "rec_b", "record.forged", False), _claim(2, "rec_c", "seen", True)]) == frozenset()
    assert doubted([]) == frozenset()

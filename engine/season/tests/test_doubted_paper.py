"""B26.02 (`16_PESSIMIST_FI_B` edit 1): ONE READER SAYS WHICH PAPERS A PERSON DOUBTS.

Lane: `fi_season` (game-state: reads a held ledger's claims). `person_q.doubted` is the subjects of held claims whose predicate is a `FALSIFYING_KINDS` member
(`rosters.yaml: falsifying_kinds`, a subset of `covert_kinds`) with a true value; `ledger_names` (B26.04) reads it, and B26.05's empty sheet key is tested here too.
"""
from __future__ import annotations

from ..data.rosters import FALSIFYING_KINDS
from ..queries.person_q import doubted
from ..state.carriers import Claim


def _claim(i, subject, predicate, value):
    return Claim(f"c{i}", "p_holder", subject, predicate, value, 0, "seen", 100, "own")


def test_doubted_reads_covert_kind_claims():
    forged = _claim(0, "rec_a", "record.forged", True)
    assert "record.forged" in FALSIFYING_KINDS
    assert doubted([forged]) == frozenset({"rec_a"})
    # controls: a false value, a non-falsifying predicate and an empty ledger doubt nothing
    assert doubted([_claim(1, "rec_b", "record.forged", False), _claim(2, "rec_c", "seen", True)]) == frozenset()
    assert doubted([]) == frozenset()


def test_ledger_names_skips_a_doubted_paper():
    """B26.04: a name known only from a paper the holder knows is false is not a name heard; the same paper undoubted names it."""
    from ..queries.person_q import ledger_names
    paper = Claim("c_doc", "p_holder", "rec_a", "content:dispensation", (("terms", "man_x"), ("to", ("p_y",)), ("at", None)), 0, "seen", 100, "own")
    assert "man_x" in ledger_names([paper])
    forged = _claim(1, "rec_a", "record.forged", True)
    assert "man_x" not in ledger_names([paper, forged])
    # control: doubting another paper leaves this one's name heard
    assert "man_x" in ledger_names([paper, _claim(2, "rec_b", "record.forged", True)])


def test_a_paper_seen_burned_is_still_heard():
    """R04.c7: a burning is covert (`covert_kinds`) but falsifies nothing: a holder who saw a GENUINE paper burned (`record.destroyed`, True) still
    hears its names -- r2 §A.16, *"he still believes what it said"* -- and an exhibit he saw burned is not impeached. CONTROL: the same ledger
    with the paper seen forged skips the name and impeaches."""
    from ..queries.person_q import impeaches, ledger_names
    paper = Claim("c_doc", "p_holder", "rec_a", "content:dispensation", (("terms", "man_x"), ("to", ("p_y",)), ("at", None)), 0, "seen", 100, "own")
    burned = Claim("c_b", "p_holder", "rec_a", "record.destroyed", True, 0, "seen", 100, "own")
    forged = Claim("c_f", "p_holder", "rec_a", "record.forged", True, 0, "seen", 100, "own")
    assert doubted([paper, burned]) == frozenset()
    assert "man_x" in ledger_names([paper, burned])
    assert not impeaches(burned, "rec_a")
    assert "man_x" not in ledger_names([paper, forged])
    assert impeaches(forged, "rec_a")


def test_empty_sheet_key_forms_no_bag():
    """B26.05: a surveyed genuine sheet whose `head` is `None` answers `to` with nothing, so no bag forms on the Record's own id; a sheet that names a head answers it."""
    from ..decision.options import _derive_operand
    from ..harness import probes as P
    from ..loop.witness import content_value
    from ..state.carriers import Question

    w = P.tiny_world()
    p = next(iter(w.persons.values()))
    q = Question("q:other", "claim_landed", ("S",), None)

    def sheet(head):
        sm = {"proposition": "prop_crown", "members": ["p_mid"], "holdings": [], "seats": [], "head": head}
        return Claim("c_s", p.id, "rec_s", "content:faction_sheet", content_value(sm), 0, "firsthand", 100, "own")

    assert _derive_operand(p, "to", q, "S", w.fixtures, held=sheet(None)) is None
    assert _derive_operand(p, "to", q, "S", w.fixtures, held=sheet(())) is None
    # control: the same sheet with a head answers it
    assert _derive_operand(p, "to", q, "S", w.fixtures, held=sheet("p_other")) == "p_other"

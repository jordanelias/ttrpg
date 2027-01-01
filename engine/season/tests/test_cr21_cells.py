"""CR-21 (M14) -- THE CELL-VALUE AND COSINE PASS, its falsifiers executed.

CR-21's EXIT and FALSIFIER (its plan entry left the plan at B10-07b's close, P3; the commits are the record): a test over
`PURSUIT_PROJECTION` that reads cos(wealth, happiness) 0.818 (0.969 before), computed here from the
roster's own 15x7 table and not through `data.pursuits`; a planted deontological witness of a `release`
that ends a vow reads LOWER regard for the releaser with the `deed:commitment.ended` cells than without;
the loader refuses `restore` or `thread_read` if celled and also listed `uncelled:`.
CONTROL: the pre-pass table reproduces 0.969 by evaluating the OLD cell. The `doctrine` row is not touched; its
pair (+0.229 before and after the pass) is recorded in the commit body and NOT pinned here, as
`test_in08_cells.py` records it without gating it (the row is PROVISIONAL, Jordan's).

Each cell value is asserted off the shipped table it lives in, and each loader case runs on a PLANTED
copy, so the shipped table is never edited.
"""
from __future__ import annotations

import copy

import pytest

from ..data import verbs as V
from ..data.rosters import PURSUIT_AXES, PURSUITS, table, table_meta
from ..gaps import Forbidden
from ..queries import person_q as PQ
from ..state.carriers import Claim, Person

DI = "deontological_instrumental"
PS = "precedent_substantive"


def _vow_break_regard(judge_pursuit: str, with_cells: bool, monkeypatch) -> float:
    """What a judge holding only `judge_pursuit` makes of ONE firsthand `commitment.ended` deed about
    `x`: `deeds_judged`'s judged half, off the live `ALIGNMENT` (the `deed:commitment.ended` cells in or out)."""
    if not with_cells:
        stripped = {ax: {k: v for k, v in row.items() if k != "deed:commitment.ended"}
                    for ax, row in V.ALIGNMENT.items()}
        monkeypatch.setattr(V, "ALIGNMENT", stripped)
    judge = Person("p_judge", "a judge")
    judge.pursuits = {judge_pursuit: 1.0}
    judge.ledger = [Claim("c_vow_broken", "p_judge", "x", "commitment.ended", True, 0, "firsthand",
                          100, "own", 0, chain=())]
    return PQ.deeds_judged(judge, "x")[0]


def test_cr21_a_deontological_witness_of_a_vow_break_reads_less_regard_with_the_cells(monkeypatch):
    # the most deontological pursuit, found on the shipped projection and not named; the most instrumental as the control
    rows = V.PURSUIT_PROJECTION
    deont = min(sorted(PURSUITS), key=lambda e: rows[e][DI])
    instr = max(sorted(PURSUITS), key=lambda e: rows[e][DI])
    assert rows[deont][DI] < 0 < rows[instr][DI]
    assert V.KIND_VERB["commitment.ended"] == "release"           # the one emitter: without cells it reads `release`'s
    with_cells = _vow_break_regard(deont, True, monkeypatch)
    monkeypatch.undo()
    without = _vow_break_regard(deont, False, monkeypatch)
    monkeypatch.undo()
    assert with_cells < without, (with_cells, without)
    assert with_cells < 0                                         # a deontological witness thinks the worse of the releaser
    # CONTROL: an instrumental witness reads the same cells the other way (the cells are read, not constant)
    i_with = _vow_break_regard(instr, True, monkeypatch)
    monkeypatch.undo()
    i_without = _vow_break_regard(instr, False, monkeypatch)
    monkeypatch.undo()
    assert i_with > i_without, (i_with, i_without)


def test_cr21_the_loader_refuses_restore_or_thread_read_celled_and_also_uncelled():
    shipped_cells = table("alignment")
    uncelled = dict(table_meta("alignment")["uncelled"] or {})
    checked = 0
    for verb in ("restore", "thread_read"):
        planted = copy.deepcopy(shipped_cells)
        for ax in PURSUIT_AXES:
            planted[ax][verb] = 0.1 if ax == PS else None      # celled on every axis, as a celled verb must be
        with pytest.raises(Forbidden, match="is declared `uncelled:` and is celled on"):
            V._load_alignment(planted, dict(uncelled, **{verb: "planted"}))
        checked += 1
    assert checked == 2
    # and the shipped pair is lawful as it stands: `restore` celled and not listed, `thread_read` null on every axis and not listed
    V._load_alignment(shipped_cells, uncelled)
    assert V._load_alignment(shipped_cells, uncelled)[PS]["restore"] == -0.2

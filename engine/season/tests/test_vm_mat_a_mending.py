"""B12c.04 -- THE FAMILY'S DRAW (`14_VERBS_MATERIAL_A` §2): the ladder is read by ONE reader, `effects_shared._scaled`, and `_fall` now reads it as `_rise` does.

WHAT IS ASKED, on `rosters.yaml: task_fraction` and a hand-built `Resolution` planted at a band:
  * at the CONTROL arm (`1 / 1 / 1 / 0`) a planted Success AND a planted Partial land the whole magnitude and a Failure none: `_scaled`, `_rise` and `_fall` reproduce today's;
  * with the shipped table (`1 / 1 / 0.5 / 0`) a planted Partial lands half of `full`, floored; `ceil=True` is the one keyword that rounds the half up, so a unit-sized
    `full` still moves one unit at a winning band (E-02's UNDECIDED, taken at its falsifier);
  * an act with no `Resolution` is the whole magnitude (the arm `off`), never a defect: the fold hands every flat act `res=None` and the hash rests on it.
"""

from __future__ import annotations

from fractions import Fraction

import pytest

from ..data import rosters
from ..loop.effects_economy import _fall, _rise
from ..loop.effects_shared import _scaled
from ..seam.contest import Resolution
from .test_in12_step9 import SITE, _world

WINNING = ("Overwhelming", "Success", "Partial")


def _control_arm(monkeypatch):
    """`task_fraction` at `1 / 1 / 1 / 0`: every winning band whole, Failure none."""
    for band in WINNING:
        monkeypatch.setitem(rosters.TASK_FRACTION, band, Fraction(1))
    monkeypatch.setitem(rosters.TASK_FRACTION, "Failure", Fraction(0))


def test_scaled_at_control_is_whole(monkeypatch):
    _control_arm(monkeypatch)
    w, _d = _world()
    site = w.sites[SITE]
    assert site.condition > 0
    whole_fall, whole_rise = _fall(w, site), _rise(w, site)
    assert whole_fall > 0
    checked = 0
    for band in WINNING:
        res = Resolution(band, {})
        assert _scaled(7, res) == 7 and _scaled(1, res) == 1, band
        assert _fall(w, site, res) == whole_fall and _rise(w, site, res) == whole_rise, band
        checked += 1
    assert checked == len(WINNING)
    assert _scaled(7, Resolution("Failure", {})) == 0 and _fall(w, site, Resolution("Failure", {})) == 0


def test_a_partial_moves_half_floored():
    partial, win, fail = Resolution("Partial", {}), Resolution("Success", {}), Resolution("Failure", {})
    assert [_scaled(n, partial) for n in (10, 11, 3)] == [5, 5, 1]
    assert [_scaled(n, win) for n in (10, 11, 3)] == [10, 11, 3] and _scaled(10, fail) == 0
    # the floor's falsifier: one unit of `full` at a winning band. The floor moves nothing at Partial (`train`'s one point, B07.02, keeps that);
    # `ceil=True` moves the one unit, and still moves nothing at Failure.
    assert _scaled(1, partial) == 0
    assert _scaled(1, partial, ceil=True) == 1 and _scaled(11, partial, ceil=True) == 6 and _scaled(1, win, ceil=True) == 1
    assert _scaled(1, fail, ceil=True) == 0 and _scaled(0, partial, ceil=True) == 0


def test_scaled_with_no_resolution_is_whole():
    # the plan's name for this test says "is a defect"; B07.02 landed `res=None` as the whole effect (the arm `off`), and the realm hash rests on it
    assert _scaled(7, None) == 7 and _scaled(1, None, ceil=True) == 1


def test_fall_reads_the_ladder_as_rise_does():
    w, _d = _world()
    site = w.sites[SITE]
    whole = _fall(w, site)
    assert whole > 1
    assert _fall(w, site, Resolution("Success", {})) == whole
    half = _fall(w, site, Resolution("Partial", {}))
    assert 0 < half < whole and half == whole // 2
    assert _fall(w, site, Resolution("Failure", {})) == 0

"""v12 B25.20 (FI08 §3; `14_VERBS_SOCIAL2_D_tie` edit 4): A TIE WEIGHS THE TELLER, behind `tie_gain`.

Lane: the season loop's told channel (game-state: each test observes the weight a hearer gives a told claim and the belief his ledger reads from it).

  * `test_tied_is_called_and_tie_gain_arms_hash_differently` -- FI08 §3's gate on a hand-built world (the realm reading is the commit-body one, `build_realm(s)`,
    s = 0-2, two seasons): a hearer holding a live `tie` to the teller weighs what that teller told him by `tie_gain x task_fraction[degree]` more, the weight
    falls back at `tie_gain` 0 (where `tied` is not even read), and the belief his ledger reads from two tellers of one cell is the other arm's.
"""
from __future__ import annotations

import pytest

from ..data.fixtures import DEFAULT_FIXTURES
from ..data.rosters import TASK_FRACTION
from ..harness import probes as P
from ..queries import person_q as PQ
from ..queries.person_q import LedgerReader, teller_weight
from ..state.carriers import Claim, Tenure

HEARER, TIED_TELLER, PLAIN_TELLER = "p_low", "p_other", "p_high"      # `p_low` owns no tie to either (the tiny world's own is to `p_mid`)
CELL = ("Hh", "stores:grain")


_BANDS = ("Partial", "Success")     # the two bands this file plants as DATA on a Tenure (it grades nothing from a margin)
_PARTIAL, _SUCCESS = _BANDS


def _world(gain: float, degree: str | None = _PARTIAL, tie: bool = True):
    """The tiny world on the `tie_gain` arm `gain`. The hearer holds a live `tie` of `degree` to the first teller (if `tie`) and two told claims on one cell:
    the tied teller's (value 0, when 2) and the plain teller's (value 5, when 3, the NEWER). Both are one hop; `record` has no pair to read (no firsthand claim)."""
    w = P.tiny_world(DEFAULT_FIXTURES.sweep("tie_gain", gain).sweep("regard_gain", 0.0))      # a friend is also liked (`own_worth`, ED-IN-0606), which `regard` weighs by its own gain
    if tie:
        w.add_tenure(Tenure("t_tie", HEARER, TIED_TELLER, "tie", since=0, degree=degree))
    p = w.persons[HEARER]
    mine = Claim("c_tied", HEARER, *CELL, 0, 2, "told_by", 100, "own", chain=(TIED_TELLER,))
    theirs = Claim("c_plain", HEARER, *CELL, 5, 3, "told_by", 100, "own", chain=(PLAIN_TELLER,))
    p.ledger[:] = [mine, theirs]
    return w, p, mine, theirs


def _read(w, p):
    weigh = teller_weight(p, w.fixtures, w.tick)
    return weigh, LedgerReader(p.ledger, weigh).read(*CELL)


def test_tied_is_called_and_tie_gain_arms_hash_differently(monkeypatch):
    """THE GATE'S TWO LINES, ON A HAND-BUILT WORLD. `tied` is called more than 0 times where `tie_gain` is above 0 and 0 times at the control; the tied teller's
    claim weighs `told_weight x (1 + tie_gain x task_fraction[degree])` (Partial half, Success whole) while the plain teller's weighs `told_weight` on every arm; and
    the two arms read a DIFFERENT BELIEF off one ledger: at 0 the newer claim of two equal weights wins (the plain teller's, 5), at 0.5 the tied teller's weighs more
    and wins (0). A falsifier for the term sits inside the arms: the SAME ledger with no `tie` edge reads the plain teller's value at every gain, so the weight moved
    by the bond, not by the gain alone."""
    calls = []
    real = PQ.tied
    monkeypatch.setattr(PQ, "tied", lambda p, teller: (calls.append(teller), real(p, teller))[1])
    told = DEFAULT_FIXTURES.get("told_weight")
    assert told == 0.5, "the arithmetic below is written for the shipped told_weight"

    beliefs, checked = {}, 0
    for gain in (0.0, 0.5, 1.0):
        calls.clear()
        w, p, mine, theirs = _world(gain)
        weigh, beliefs[gain] = _read(w, p)
        assert weigh(theirs) == told, "the plain teller's claim weighs told_weight on every arm"
        want = told * (1.0 + gain * float(TASK_FRACTION[_PARTIAL]))
        assert weigh(mine) == want, (gain, weigh(mine), want)
        assert (len(calls) > 0) == (gain > 0) and set(calls) <= {TIED_TELLER, PLAIN_TELLER}, (gain, calls)
        checked += 1
    assert checked == 3 and beliefs[0.0] == 5 and beliefs[0.5] == 0 and beliefs[1.0] == 0, beliefs
    assert beliefs[0.0] != beliefs[0.5], "the tie_gain 0 and 0.5 arms must read different beliefs"

    # the scaling: the band's share, Partial half of Success (rosters.yaml: task_fraction)
    w, p, mine, _ = _world(1.0, degree=_SUCCESS)
    assert teller_weight(p, w.fixtures, w.tick)(mine) == pytest.approx(told * (1.0 + float(TASK_FRACTION[_SUCCESS])))
    assert TASK_FRACTION[_PARTIAL] * 2 == TASK_FRACTION[_SUCCESS]

    # control: no tie edge, the same ledger -- every arm reads the plain teller's value and weighs both claims alike
    for gain in (0.0, 0.5, 1.0):
        w, p, mine, theirs = _world(gain, tie=False)
        weigh, belief = _read(w, p)
        assert weigh(mine) == weigh(theirs) == told and belief == 5, (gain, weigh(mine), belief)

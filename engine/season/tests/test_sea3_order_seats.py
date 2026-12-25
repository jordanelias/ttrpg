"""SEA-3 (workplan v17 part 4, I06a, I07a): the Order's three seats stand empty, and the King may fill them.

FALSIFIER: on the shipped realm a seat is missing or held at build, or the King may not confer one.
"""
from __future__ import annotations

from ..boot.realm import build_realm
from ..state import gate as G

EMPTY = ("off_knight_of_the_peace", "off_investigator", "off_riskbreaker_commander")


def _holders(w, seat):
    return [t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == seat]


def test_the_orders_seats_stand_empty_and_the_king_may_fill_them():
    w = build_realm(0)
    (king,) = _holders(w, "off_king")
    assert {s: _holders(w, s) for s in EMPTY} == dict.fromkeys(EMPTY, [])
    could = {s: G.may_fill(w, king, "off_king", w.offices[s]) for s in EMPTY}
    assert could == dict.fromkeys(could, True)

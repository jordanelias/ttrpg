"""SEA-2 (workplan v17 part 4, I05b): the two elected heads have their electors on the shipped realm.

FALSIFIER: with the Confessor's seat, or the Varfell duke's, vacated, a Cardinal, or a jarl of the council, may not fill it by
the election arm (`state/gate.py::may_elect`); before these remits, three Cardinals and the Military Jarl could not.
"""
from __future__ import annotations

import pytest

from ..boot.realm import build_realm
from ..data.rosters import faction_prop_id
from ..state import gate as G
from ._gov_fixtures import vacate

CHURCH_ELECTORS = ("off_cardinal_justice", "off_cardinal_fortitude", "off_cardinal_prudence", "off_cardinal_temperance")
VARFELL_ELECTORS = ("off_senior_jarl_west", "off_skald_chief", "off_military_jarl", "off_jarl_southern_farms")


def _holder(w, seat):
    (pid,) = [t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == seat]
    return pid


@pytest.mark.parametrize("seat, faction, electors, candidate", [
    ("off_confessor", "Church of Solmund", CHURCH_ELECTORS, "p_npc_034"),
    ("off_duke_varfell", "Varfell", VARFELL_ELECTORS, "p_npc_002")])
def test_every_elector_of_the_head_may_fill_its_vacant_seat(seat, faction, electors, candidate):
    w = build_realm(0)
    vacate(w, seat)
    prop = faction_prop_id(faction)
    assert any(t.kind == "commit" and t.object == prop and t.live for t in w.persons[candidate].tenures), "the candidate is of the faction"
    could = {via: G.may_elect(w, _holder(w, via), via, candidate, w.offices[seat]) for via in electors}
    assert could == dict.fromkeys(electors, True)

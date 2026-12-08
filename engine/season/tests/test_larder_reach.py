"""B12c.30 (A-116, J-02) -- a seat's larder reach is a data key: `larder_reach: report | residence`, read through
`world_q.larder_reach_of`, the one owner. Nothing reads the answer yet (B12c.32-.34 extend this file), so these tests observe the
roster, the load refusal and the reader, not a larder.
"""
from __future__ import annotations

import re

import pytest

from ..data import rosters
from ..data.rosters import SEAT_ROW_BY_ID, _larder_reach_refusals, roster
from ..gaps import Unspecified
from ..queries import world_q
from ..state.carriers import Office
from ..state.world import World


def test_larder_reaches_is_report_and_residence():
    assert roster("larder_reaches") == frozenset({"report", "residence"})


def test_an_unknown_larder_reach_is_refused_naming_the_row():
    with pytest.raises(Unspecified) as e:
        _larder_reach_refusals([{"id": "off_x", "larder_reach": "granary"}])
    assert "off_x" in str(e.value) and "granary" in str(e.value)
    # a lawful value, an absent key and a non-row pass: the refusal is the key's, not the row's
    _larder_reach_refusals([{"id": "off_a", "larder_reach": "residence"}, {"id": "off_b", "larder_reach": "report"}, {"id": "off_c"}])


def test_the_load_refuses_a_row_that_misspells_the_key(monkeypatch, tmp_path):
    """The falsifier: `larder_reach: residnce` must not load. Through `_load_offices` itself, over the shipped file with its first seat row bent."""
    bent, n = re.subn(r"(?m)^(  - id:\s+(\S+)\n)", r"\1    larder_reach: residnce\n", rosters.OFFICES_YAML.read_text(), count=1)
    assert n == 1, "the shipped file's first row is not spelled `  - id: <id>`; the control would not bend it"
    first = re.search(r"(?m)^  - id:\s+(\S+)\n    larder_reach", bent).group(1)
    path = tmp_path / "offices.yaml"
    path.write_text(bent)
    monkeypatch.setattr(rosters, "OFFICES_YAML", path)
    with pytest.raises(Unspecified) as e:
        rosters._load_offices()
    assert first in str(e.value) and "residnce" in str(e.value)


def test_an_absent_larder_reach_reads_report():
    w = World(0)
    w.offices["off_unrowed"] = Office("off_unrowed", "Steward", None, [], faction="Crown")
    assert "off_unrowed" not in SEAT_ROW_BY_ID
    assert world_q.larder_reach_of(w, w.offices["off_unrowed"]) == "report"


def test_no_shipped_seat_authors_a_reach_and_an_authored_one_reads_back(monkeypatch):
    assert rosters.SEAT_LARDER_REACH == {}
    seat = sorted(SEAT_ROW_BY_ID)[0]
    w = World(0)
    w.offices[seat] = Office(seat, "Steward", None, [], faction="Crown")
    monkeypatch.setitem(rosters.SEAT_LARDER_REACH, seat, "residence")
    assert world_q.larder_reach_of(w, w.offices[seat]) == "residence"

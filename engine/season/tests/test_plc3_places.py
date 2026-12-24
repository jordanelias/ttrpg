"""PLC-3 (workplan v17 part 4): Varfell's settlements S-026 to S-035 differ, through `venues/varfell.yaml` (X1's per-settlement block).

Read off the built realm: the buildings become hearth rungs with their dwellings and `site:` Sites. The control is the same seed with no
venue fragment at all, which must build none of them and house every person exactly where the fragment build does.
"""
from __future__ import annotations

from collections import Counter

import pytest

from ..boot import realm
from ..queries.world_q import ancestry

IDS = [f"S-{n:03d}" for n in range(26, 36)]


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    """`(shipped, control)`: the control's fragment directory is empty."""
    shipped = realm.build_realm(0)
    with pytest.MonkeyPatch.context() as mp:
        mp.setattr(realm, "VENUES_DIR", tmp_path_factory.mktemp("no_fragments"))
        control = realm.build_realm(0)
    return shipped, control


def _signature(w, sid):
    """What an act can find at a settlement: every Site's kind and condition at or under it."""
    here = realm.settlement_rung_id(sid)
    return tuple(sorted((s.kind, s.condition) for s in w.sites.values() if s.rung in w.rungs and here in (s.rung, *ancestry(w, s.rung))))


def test_every_settlement_gains_its_own_buildings_and_nobody_moves(built):
    shipped, control = built
    rows = realm.venues()["settlements"]
    checked = 0
    for sid in IDS:
        for b in rows[sid]["buildings"]:
            bid = f"b_{realm._slug(sid)}_{b['slug']}"
            assert bid in shipped.rungs and bid not in control.rungs, bid
            assert any(s.rung == bid and s.kind == "dwelling" for s in shipped.sites.values()), bid
            if "site" in b:
                assert any(s.rung == bid and s.kind == b["site"]["kind"] for s in shipped.sites.values()), bid
            checked += 1
    assert checked >= len(IDS)
    homes = lambda w: {p: sorted(t.object for t in w.tenures if t.subject == p and t.kind == "reside") for p in w.persons}
    assert homes(shipped) == homes(control)


def test_two_towns_of_one_type_no_longer_answer_alike(built):
    """Each pair the card must tell apart: the fragment gives the two different Sites. Read as what the fragment ADDS to each, so another
    card's change to the ground (SIT-1) does not move the reading."""
    shipped, control = built
    added = lambda sid: Counter(_signature(shipped, sid)) - Counter(_signature(control, sid))
    for a, b in [('S-032', 'S-033'), ('S-028', 'S-034'), ('S-032', 'S-034'), ('S-033', 'S-034')]:
        assert added(a) != added(b), (a, b)

"""PLC-4 (workplan v17 part 4): the Church's city and the Schoenland port S-036 to S-037 differ, through `venues/church.yaml` (X1's per-settlement block).

Read off the built realm: the buildings become hearth rungs with their dwellings and `site:` Sites. The control is the same seed without
`church.yaml` (every other card's fragment stays), which must build none of them and house every person exactly where the fragment build does.
"""
from __future__ import annotations

import shutil

import pytest

from ..boot import realm
from ..queries.world_q import ancestry

IDS = [f"S-{n:03d}" for n in range(36, 38)]


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    """`(shipped, control)`: the control has every venue fragment but this card's."""
    shipped = realm.build_realm(0)
    with pytest.MonkeyPatch.context() as mp:
        others = tmp_path_factory.mktemp("other_fragments")
        for f in realm.VENUES_DIR.glob("*.yaml"):
            if f.name != "church.yaml":
                shutil.copy(f, others / f.name)
        mp.setattr(realm, "VENUES_DIR", others)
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

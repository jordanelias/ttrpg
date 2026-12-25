"""PLC-3 (workplan v17 part 4): Varfell's settlements S-026 to S-035 differ, through `venues/varfell.yaml` (X1's per-settlement block).

Read off the built realm: the buildings become hearth rungs with their dwellings and `site:` Sites. The control is the same seed without
`varfell.yaml` (every other card's fragment stays), which must build none of them and house every person exactly where the fragment build does.
"""
from __future__ import annotations

import shutil
from collections import Counter

import pytest

from ..boot import realm
from ..gaps import Unspecified
from ..queries.world_q import ancestry

IDS = [f"S-{n:03d}" for n in range(26, 36)]


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    """`(shipped, control)`: the control has every venue fragment but this card's."""
    shipped = realm.build_realm(0)
    with pytest.MonkeyPatch.context() as mp:
        others = tmp_path_factory.mktemp("other_fragments")
        for f in realm.VENUES_DIR.glob("*.yaml"):
            if f.name != "varfell.yaml":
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
    # The duke and his guard are the two the control cannot house: his `npcs.yaml` home is the jarls' hall, which only the fragment builds.
    duke = {"p_npc_052", "cohort_guard_off_duke_varfell"}
    assert homes(shipped)["p_npc_052"] == [f"b_{realm._slug('S-031')}_jarls_hall"]
    assert homes(shipped)["cohort_guard_off_duke_varfell"] == [realm.settlement_rung_id("S-031")]
    assert {p: r for p, r in homes(shipped).items() if p not in duke} == {p: r for p, r in homes(control).items() if p not in duke}


def test_two_towns_of_one_type_no_longer_answer_alike(built):
    """Each pair the card must tell apart: the fragment gives the two different Sites. Read as what the fragment ADDS to each, so another
    card's change to the ground (SIT-1) does not move the reading."""
    shipped, control = built
    added = lambda sid: Counter(_signature(shipped, sid)) - Counter(_signature(control, sid))
    for a, b in [('S-032', 'S-033'), ('S-028', 'S-033'), ('S-028', 'S-032'), ('S-028', 'S-034'), ('S-032', 'S-034'), ('S-033', 'S-034')]:
        assert added(a) != added(b), (a, b)


def test_sigurdshelm_has_no_royal_court_and_an_unknown_drop_is_refused(built):
    shipped, control = built
    court = f"b_{realm._slug('S-031')}_court"
    assert court in control.rungs and court not in shipped.rungs
    with pytest.raises(Unspecified, match="drop 'palace'"):
        realm._settlement_block(realm.venues(), "S-031", {"drop": ["palace"]}, "test", {})

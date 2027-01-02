"""PLC-1 to PLC-4 (workplan v17 part 4): the 37 peopled settlements differ, through `venues/*.yaml` (X1's per-settlement block).

Read off the built realm: the buildings become hearth rungs with their dwellings and `site:` Sites. The control is the same seed with no fragment, which must
build none of them and house every person exactly where the shipped build does.
"""
from __future__ import annotations

from collections import Counter

import pytest

from ..boot import realm
from ..data.geography import geography, ruins
from ..gaps import Unspecified
from ..queries.world_q import ancestry

#: Pairs of one type the cards had to tell apart: each gains different Sites.
PAIRS = [("S-002", "S-003"), ("S-004", "S-006"), ("S-019", "S-020"), ("S-024", "S-025"),
         ("S-032", "S-033"), ("S-028", "S-033"), ("S-028", "S-032"), ("S-028", "S-034"), ("S-032", "S-034"), ("S-033", "S-034")]


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    """`(shipped, control)`: the control has no venue fragment."""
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
    assert set(rows) == set(geography()["settlements"]) - ruins() and len(rows) == 37
    for sid, row in rows.items():
        assert row["buildings"], sid
        for b in row["buildings"]:
            bid = f"b_{realm._slug(sid)}_{b['slug']}"
            assert bid in shipped.rungs and bid not in control.rungs, bid
            assert any(s.rung == bid and s.kind == "dwelling" for s in shipped.sites.values()), bid
            if "site" in b:
                assert any(s.rung == bid and s.kind == b["site"]["kind"] for s in shipped.sites.values()), bid
    homes = lambda w: {p: sorted(t.object for t in w.tenures if t.subject == p and t.kind == "reside") for p in w.persons}
    # The duke of Varfell, his guard and the people of the four cities (ED-WR-0130) are those the control cannot house where they live: each one's `npcs.yaml` home is a building only the fragment builds.
    written = {f"p_{realm._slug(r['case'])}": r["home"] for r in realm._load(realm.ROSTER)["npcs"]}
    new = {p for p, home in written.items() if home in shipped.rungs and home not in control.rungs}
    assert "p_npc_052" in new and len(new) == 8 and all(homes(shipped)[p] == [written[p]] for p in new), "a person does not live where their row says"
    duke = new | {"cohort_guard_off_duke_varfell"}
    assert homes(shipped)["p_npc_052"] == [f"b_{realm._slug('S-031')}_jarls_hall"]
    assert homes(shipped)["cohort_guard_off_duke_varfell"] == [realm.settlement_rung_id("S-031")]
    assert {p: r for p, r in homes(shipped).items() if p not in duke} == {p: r for p, r in homes(control).items() if p not in duke}


def test_two_places_of_one_type_no_longer_answer_alike(built):
    """Read as what the fragment ADDS to each, so another card's change to the ground (SIT-1) does not move the reading."""
    shipped, control = built
    added = lambda sid: Counter(_signature(shipped, sid)) - Counter(_signature(control, sid))
    for a, b in PAIRS:
        assert added(a) != added(b), (a, b)


def test_sigurdshelm_has_no_royal_court_and_an_unknown_drop_is_refused(built):
    shipped, control = built
    court = f"b_{realm._slug('S-031')}_court"
    assert court in control.rungs and court not in shipped.rungs
    with pytest.raises(Unspecified, match="drop 'palace'"):
        realm._settlement_block(realm.venues(), "S-031", {"drop": ["palace"]}, "test", {})

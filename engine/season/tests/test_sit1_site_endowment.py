"""SIT-1 (workplan v17 part 4), part (a): a settlement whose description disagrees with its territory's ground is given its own Sites
(`rosters.yaml: site_endowment.settlement`). Part (b): each of MAP-1's three ruins is given its own ground kind.

Read off the built realm. The control is the same seed with the override map emptied: the territory's row and nothing else.
"""
from __future__ import annotations

import pytest

from ..boot.realm import _slug, build_realm, settlement_rung_id
from ..data import fixtures as FX
from ..data.fixtures import SITE_YIELD
from ..data.geography import geography, town_of
from ..harness.populated import run

OVERRIDDEN = sorted(FX.SITE_ENDOWMENT["settlement"])
PRODUCING = ("harbour", "field")          # FIXTURE EDIT, NAMED (v19 MATERIALS): the `seam` kind is gone


def _yield(w, sid) -> dict:
    """The base yield of the producing Sites the entry `sid` was given, at full condition and before the hands (`site_crew`) scale it. Each is read to stand on its town's rung
    (v19 PROVINCES: a place's ground is its town's, so a town's rung carries its own and its places')."""
    made: dict = {}
    for s in w.sites.values():
        if s.id.startswith(f"s_{_slug(sid)}_") and s.kind in PRODUCING:
            assert s.rung == settlement_rung_id(town_of(sid)), (s.id, s.rung)
            for kind, n in SITE_YIELD[s.kind].items():
                made[kind] = made.get(kind, 0) + n
    return made


def test_an_overridden_settlement_is_given_other_sites_than_its_territory_row():
    shipped = build_realm(0)
    with pytest.MonkeyPatch.context() as mp:
        mp.setattr(FX, "SITE_ENDOWMENT", {**FX.SITE_ENDOWMENT, "settlement": {}})
        control = build_realm(0)
    checked = 0
    for sid in [s for s, row in geography()["settlements"].items() if not row.get("unpeopled")]:
        same = _yield(shipped, sid) == _yield(control, sid)
        assert same != (sid in OVERRIDDEN), sid          # the ruins have no territory row to differ from; their ground is asserted below
        checked += 1
    assert checked >= 37 and [s for s in OVERRIDDEN if s < "S-101"] == ["S-030", "S-032", "S-036"]
    # FIXTURE EDIT, NAMED (v19 MATERIALS): S-036's override is its field alone (its seam's ore is gone), against a territory row of nothing.
    assert set(_yield(shipped, "S-036")) == {"grain"} and _yield(control, "S-036") == {}


def test_the_three_ruins_are_given_their_ground_and_only_locked_ground_does_not_wear():
    w = build_realm(0)
    rates = w.fixtures.get("wear_per_season")
    seen = {sid: [s.kind for s in w.sites.values() if s.rung == settlement_rung_id(sid)] for sid in ("S-101", "S-102", "S-103")}
    assert seen == {"S-101": ["locked_ground"], "S-102": ["snapped_ground"], "S-103": ["oscillating_ground"]}
    assert [rates[k[0]] == 0 for k in seen.values()] == [True, False, False]
    run(seasons=1, w=w)
    conditions = {k: s.condition for s in w.sites.values() for k in [s.kind] if k.endswith("_ground")}
    full = w.fixtures.get("condition_scale")
    assert conditions["locked_ground"] == full and conditions["snapped_ground"] < full and conditions["oscillating_ground"] < full

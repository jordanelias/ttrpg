"""SIT-1 (workplan v17 part 4), part (a): a settlement whose description disagrees with its territory's ground is given its own Sites
(`rosters.yaml: site_endowment.settlement`). Parts (b), the three Southernmost site kinds, wait on MAP-1.

Read off the built realm. The control is the same seed with the override map emptied: the territory's row and nothing else.
"""
from __future__ import annotations

import pytest

from ..boot.realm import build_realm, settlement_rung_id
from ..data import fixtures as FX
from ..data.fixtures import SITE_YIELD
from ..data.geography import geography

OVERRIDDEN = sorted(FX.SITE_ENDOWMENT["settlement"])
PRODUCING = ("harbour", "seam", "field")


def _yield(w, sid) -> dict:
    """The base yield of the settlement's own producing Sites, at full condition and before the hands (`site_crew`) scale it."""
    made: dict = {}
    for s in w.sites.values():
        if s.rung == settlement_rung_id(sid) and s.kind in PRODUCING:
            for kind, n in SITE_YIELD[s.kind].items():
                made[kind] = made.get(kind, 0) + n
    return made


def test_an_overridden_settlement_is_given_other_sites_than_its_territory_row():
    shipped = build_realm(0)
    with pytest.MonkeyPatch.context() as mp:
        mp.setattr(FX, "SITE_ENDOWMENT", {**FX.SITE_ENDOWMENT, "settlement": {}})
        control = build_realm(0)
    checked = 0
    for sid in geography()["settlements"]:
        same = _yield(shipped, sid) == _yield(control, sid)
        assert same != (sid in OVERRIDDEN), sid
        checked += 1
    assert checked >= 37 and "S-036" in OVERRIDDEN and len(OVERRIDDEN) >= 4
    assert {"grain", "ore"} <= set(_yield(shipped, "S-036")) and "grain" not in _yield(control, "S-036")

"""v19 MATERIALS (ED-SE-0105): nothing is counted; a works asks for wood or iron at home or by an open road (`world_q.without_material`).

The real `build` act through the real fold on the built realm. A smithy needs wood and iron. `set_s_001` lies in a territory with no iron, `set_s_007` in one that has its own;
war is planted through the one reading of where it is fought (`world_q._war_territories`)."""
from __future__ import annotations

import pytest

from ..boot import realm as boot_realm
from ..boot.realm import VENUES, build_realm
from ..loop.driver import SeasonDriver, mint_token
from ..data.matrix import WriteClass
from ..data import geography
from ..data.rosters import territory_id_of
from ..queries import world_q
from ..state.carriers import Act
from .test_works_founding import plant_band

pytestmark = pytest.mark.flat_fold

MASTER = "p_npc_020"          # holds off_duke_valorsmark


def _build_smithy(monkeypatch, code: str, fought: tuple, kept: str = ""):
    """`(event kinds, whether the smithy stands, what the refusal says)` of the master's `build` of a smithy at settlement `code`, with war in the territories of `fought`."""
    real = boot_realm._load
    row = {"id": "works_smithy", "kind": "works", "plan": "smithy", "at": {"settlement": code}, "rung": {"settlement": kept or code},
           "master": "off_duke_valorsmark", "terms": 1}
    with monkeypatch.context() as patched:
        patched.setattr(boot_realm, "_load", lambda rel: {**real(rel), "planned_works": [row]} if rel == VENUES else real(rel))
        w = build_realm(0)
    monkeypatch.setattr(world_q, "_war_territories", lambda _w, _kinds: set(fought))
    out = SeasonDriver(w).resolve(mint_token(w, WriteClass.ACTS), [Act("b1", MASTER, "build", payload={"subject": "works_smithy"})],
                                  contest_max_depth=w.fixtures.get("contest_max_depth"))
    return [e.kind for e in out], "smithy:works_smithy" in w.sites, [(o.subject, o.predicate) for e in out for o in e.observed]


def test_the_map_names_a_smithy_in_a_building_of_a_town_with_iron_of_its_own():
    w = build_realm(0)
    levels = geography.material_levels()
    smithy = next(x for x in w.sites.values() if x.kind == "smithy" and x.condition > 0 and x.rung != world_q.settlement_at(w, x.rung)
                  and levels.get(territory_id_of(world_q.enclosing_territory(w, x.rung)), {}).get("iron") != "none")
    town = world_q.settlement_at(w, smithy.rung)
    pid = next(p for p in w.persons if world_q.home_settlement(w, p) == town)
    assert world_q.material_map(w, pid).endswith("a smithy offers arms")


def test_a_territory_without_iron_builds_by_an_open_road_and_not_when_it_is_cut(monkeypatch):
    plant_band(monkeypatch)
    assert _build_smithy(monkeypatch, "S-001", ())[:2] == (["site.built"], True)
    kinds, stands, why = _build_smithy(monkeypatch, "S-001", ("terr_T17",))
    assert (kinds, stands) == (["build.refused"], False)          # the iron's own territory is fought over
    assert ("set_s_001", "lacks:iron") in why                                                       # the refusal says which material
    assert _build_smithy(monkeypatch, "S-007", ("terr_T17",))[:2] == (["site.built"], True)              # CONTROL: iron at home asks no road
    assert _build_smithy(monkeypatch, "S-001", ("terr_T17",), kept="S-007")[:2] == (["build.refused"], False)    # iron is asked where the smithy goes up, not where the works is kept

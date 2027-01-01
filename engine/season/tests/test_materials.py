"""v19 MATERIALS (ED-SE-0105): nothing is counted; a works asks for wood or iron at home or by an open road (`world_q.without_material`).

The real `build` act through the real fold on the built realm. A smithy needs wood and iron. `set_s_001` lies in a territory with no iron, `set_s_007` in one that has its own;
war is planted through the one reading of where it is fought (`world_q._war_territories`)."""
from __future__ import annotations

import pytest

from ..boot import realm as boot_realm
from ..boot.realm import VENUES, build_realm
from ..loop.driver import SeasonDriver, mint_token
from ..data.matrix import WriteClass
from ..queries import world_q
from ..state.carriers import Act, Event, Tenure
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


def test_the_holder_of_the_land_is_told_whether_its_smithy_can_get_iron_and_a_resident_is_not(monkeypatch):
    w = build_realm(0)
    town = "set_s_006"                                     # a venue smithy in a building, in T2, which has no iron
    holder, other = [p for p in w.persons if world_q.home_settlement(w, p) == town][:2]
    w.add_tenure(Tenure("t_holds_s006", holder, town, "hold", 0))
    offers = lambda pid: world_q.material_map(w, pid).endswith("a smithy offers arms")
    assert (offers(holder), offers(other)) == (True, False)
    monkeypatch.setattr(world_q, "_war_territories", lambda _w, _kinds: {"terr_T17"})
    assert (offers(holder), offers(other)) == (False, False)


def test_a_territory_without_iron_builds_by_an_open_road_and_not_when_it_is_cut(monkeypatch):
    plant_band(monkeypatch)
    assert _build_smithy(monkeypatch, "S-001", ())[:2] == (["site.built"], True)
    kinds, stands, why = _build_smithy(monkeypatch, "S-001", ("terr_T17",))
    assert (kinds, stands) == (["build.refused"], False)          # the iron's own territory is fought over
    assert ("set_s_001", "lacks:iron") in why                                                       # the refusal says which material
    assert _build_smithy(monkeypatch, "S-007", ("terr_T17",))[:2] == (["site.built"], True)              # CONTROL: iron at home asks no road
    assert _build_smithy(monkeypatch, "S-001", ("terr_T17",), kept="S-007")[:2] == (["build.refused"], False)    # iron is asked where the smithy goes up, not where the works is kept


def test_a_town_reads_each_need_as_a_level_and_a_shortage_names_its_cause_off_the_world(monkeypatch):
    """v19 TRADE (ED-SE-0107): surplus, enough or short for food, salt, wood and iron, the cause one the world holds. A war on the iron's territory turns `enough` into `short`, saying the road."""
    w = build_realm(0)
    before = world_q.town_reading(w, "set_s_001")
    assert set(before) == {"grain", "salt", "wood", "iron"} and before["iron"] == ("enough", "")
    assert all((level == "short") == bool(why) for level, why in before.values())
    monkeypatch.setattr(world_q, "_war_territories", lambda _w, _kinds: {"terr_T17"})
    assert world_q.town_reading(w, "set_s_001")["iron"] == ("short", "no iron here, and no open road to any")
    monkeypatch.undo()
    # every cause past the road, the works and the harvest is read off the log: a levy on the town names itself
    monkeypatch.setattr(world_q, "demanded", lambda _w, _r, *a: {"grain": 10, "salt": 5})
    monkeypatch.setattr(world_q, "delivered", lambda _w, _r, *a: {"grain": 0, "salt": 0})
    monkeypatch.setattr(world_q, "hunger_cause", lambda *a, **k: None)      # the road and the harvest are `hunger_cause`'s, tested with it
    w = build_realm(0)
    levy = w.acts.append(Act(id="lv", actor=MASTER, verb="requisition", payload={"subject": "set_s_001", "kind": "grain", "amount": 1}))
    w.log.append(Event("e_lv", "requisition.taken", [], [levy.id], w.tick))
    for s in w.sites.values():
        s.condition = w.fixtures.get("condition_scale")
    assert world_q.town_reading(w, "set_s_001")["grain"] == ("short", "it was levied")
    assert world_q.town_reading(w, "set_s_001")["salt"][1] != "it was levied", "a grain levy explains no salt shortage"

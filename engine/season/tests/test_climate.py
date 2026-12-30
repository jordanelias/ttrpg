"""CLIMATE (ED-SE-0117, `proposals/2026-12-30-places-and-orders/01_what_a_place_is_made_of.md` section 5): three kinds of land, read off the map, that differ in what a
field gives, how hard an autumn is and which weather cards fall there."""
from __future__ import annotations

from engine.season.boot.realm import build_realm
from engine.season.data.geography import climate_of
from engine.season.data.tensions import deck
from engine.season.loop import matter
from engine.season.queries import world_q


def _land(w, town):
    return world_q.enclosing_territory(w, town)


def test_the_map_gives_each_town_its_kind_of_land():
    """game-state."""
    w = build_realm(0)
    assert [climate_of(_land(w, t)) for t in ("set_s_001", "set_s_012", "set_s_016", "set_s_007", "set_s_031", "set_s_033")] == [
        "low_plain", "low_plain", "high_ground", "high_ground", "wet_coast", "wet_coast"]


def test_a_field_gives_half_on_high_ground_and_a_harbour_is_not_halved():
    """game-state."""
    w = build_realm(0)
    given = {s.kind + ":" + climate_of(_land(w, s.rung)): world_q._bearing(w, s) * 100 // s.condition
             for s in w.sites.values() if s.condition and s.kind in ("field", "harbour") and climate_of(_land(w, s.rung))}
    assert given["field:low_plain"] == 100 and {v for k, v in given.items() if k.startswith("field:") and k != "field:low_plain"} == {50}
    assert {v for k, v in given.items() if k.startswith("harbour:")} == {100}


def test_each_weather_card_of_a_land_falls_only_where_that_land_is():
    """game-state."""
    w = build_realm(0)
    for card in (c for c in deck() if c.climate):
        card_places = matter._places_for(w, card, {})
        assert all(matter._of_climate(w, p, card.climate) for p in card_places), card.id
    winter = next(c for c in deck() if c.id == "card_hard_winter")
    w.tick = 3
    here = matter._places_for(w, winter, {})
    assert here and all(matter._of_climate(w, p, "high_ground") for p in here), here
    assert not matter._of_climate(w, _land(w, "set_s_009"), "high_ground")

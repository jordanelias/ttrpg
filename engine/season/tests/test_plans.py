"""Workplan v19 PLANS: somebody who rules a town with a building missing may have a plan drawn, one building at a time, and the town has a page."""
from __future__ import annotations

from engine.season.boot.realm import build_realm
from engine.season.harness import play_surface, storybar
from engine.season.queries import world_q as W
from engine.season.state.carriers import Record, Tenure


def _ruler(w):
    return next(p for p in w.persons.values() if W.plans_open(w, p))


def test_a_plan_drawn_in_play_stops_the_town_drawing_another():
    """game-state."""
    w = build_realm(0)
    p = _ruler(w)
    town = W.plans_open(w, p)[0][0]
    w.records["rec:plan"] = Record("rec:plan", town, "works", subject_matter={"plan": "smithy", "at": town})
    w.add_tenure(Tenure("t_plan", p.id, "rec:plan", "hold", 0))
    w.discard_caches()
    assert ("rec:plan", "smithy") in W.works_under_way(w, town)
    assert not W.plans_open(w, p), "one building at a time, and no other plan until this one is started"


def test_a_season_draws_plans_and_no_town_takes_two():
    """game-state. A ruler chooses to have one drawn; each town that gets one has one rising."""
    w0 = build_realm(0)
    start = {r.id for r in w0.records.values() if r.kind == "works"}
    w, _d, _b = storybar.drive(0, 1, "off", world=w0)
    drawn = [r for r in w.records.values() if r.kind == "works" and r.id not in start]
    assert drawn and len({r.subject_matter["at"] for r in drawn}) == len(drawn)


def test_a_town_page_says_what_stands_who_holds_it_and_what_is_missing():
    """game-state."""
    w = build_realm(0)
    p = _ruler(w)
    town = W.plans_open(w, p)[0][0]
    page = next(x for x in play_surface.town_pages(w, p) if x["town"] == town)
    assert page["holder"] == p.id and page["stands"] and page["missing"] == list(W.town_missing(w, town))

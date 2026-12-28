"""v19 MOTION: a plot ends when its target leaves the post, and is laid only against a post somebody may take away (A-35 for the Church's officers)."""
from __future__ import annotations

from dataclasses import replace

from engine.season.boot.realm import build_realm
from engine.season.queries import world_q as Q
from engine.season.state import gate

from ._gov_fixtures import see as _saw
from .test_in53_vacancy_need import _formed
from .test_cp_t09_conspire import MAN, OTHER, PLOTTER, TARGET, TARGET_SEAT, _laid


def test_a_plot_ends_when_its_target_leaves_the_post():
    w = _laid()
    plot = Q.plot_held(w, w.persons[PLOTTER])
    assert plot is not None and Q.plot_held(w, w.persons[OTHER]) is None and plot.id in Q.ambitions(w, w.persons[PLOTTER])
    for t in w.seat_holds(TARGET):
        if t.object == TARGET_SEAT:
            t.until = w.tick
    w.discard_caches()
    assert Q.plot_held(w, w.persons[PLOTTER]) is None and plot.id not in Q.ambitions(w, w.persons[PLOTTER])


def test_no_plot_is_offered_against_a_post_nobody_can_take_away():
    w = build_realm(0)
    confessor = next(p for p in w.persons if any(t.object == "off_confessor" for t in w.seat_holds(p)))
    assert w.offices["off_confessor"].revocation is None
    assert Q.target_seat(w, confessor) is None and Q.target_seat(w, TARGET) == TARGET_SEAT


def test_the_confessor_may_strip_a_cardinal_so_a_plot_may_name_one():
    w = build_realm(0)
    confessor = next(p for p in w.persons if any(t.object == "off_confessor" for t in w.seat_holds(p)))
    cardinal = next(p for p in w.persons if any(t.object == "off_cardinal_justice" for t in w.seat_holds(p)))
    assert Q.target_seat(w, cardinal) is not None
    assert gate.may_revoke(w, confessor, "off_confessor", w.offices["off_cardinal_justice"])


def test_a_man_already_in_the_plot_is_not_asked_again():
    w = _laid()
    plotter = w.persons[PLOTTER]
    for who in (MAN, OTHER, TARGET):
        _saw(w, PLOTTER, who, w.tick)
    questions = Q.questions_for(w, plotter)
    assert questions[0].backers == tuple(sorted((PLOTTER, OTHER))) and MAN not in questions[0].backers
    asked = [c.operands.get("to") for q in questions for c in _formed(w, PLOTTER, q) if c.verb == "conspire"]
    assert asked and OTHER not in asked
    unfiltered = [c.operands.get("to") for q in questions for c in _formed(w, PLOTTER, replace(q, backers=())) if c.verb == "conspire"]
    assert OTHER in unfiltered, "control failed -- he would not have been asked anyway"

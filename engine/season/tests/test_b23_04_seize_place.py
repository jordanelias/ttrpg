"""B23.04 (MAT-D §6, the Rung half; A-58, A-66, A-30; v14 f5 D-18): `seize_place` -- a seat takes the place its faction occupies after a won march, and the
place's `holder_of_rung` seats close with it; its authority reads `purview_or_occupation`.

The occupation is made by a real `march` (`test_in12_raze._occupy`: the Crown's army arrives at the Hafenmark town, and the field writes no title). Every act is
the real `seize_place` through the real driver. Lane: the faction-actions suite (`references/season_test_suites.yaml`).
"""
from __future__ import annotations

from copy import deepcopy
from dataclasses import replace

from engine.season.boot.realm import build_realm
from engine.season.data.matrix import Step, WriteClass
from engine.season.decision import assemble
from engine.season.decision import options as O
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.loop.effects_information import _eff_seize_place, seats_on
from engine.season.queries import world_q
from engine.season.seam.contest import Resolution
from engine.season.state.carriers import Act
from engine.season.state.gate import purview_reaches

from .test_in12_raze import ACTOR, CROWN, SEAT, TOWN, _occupy
from ._march_road import comes_up
import pytest
from ._before_walls import before_the_walls  # noqa: F401  (workplan v19 TOWN WALLS; its reason is in its module)

pytestmark = pytest.mark.usefixtures("before_the_walls")

HAFENMARK = "fac_hafenmark"
TREASURER = "p_npc_037"               # holds a Crown seat granting `issue` and no muster, so `raze`'s term (`towns_occupied`) stamps nothing for him
TOWN_SEAT = "off_commune_rep_hm"      # a Hafenmark seat, anchored on the town below with `revocation: holder_of_rung` (B23.02's arm (e) shape)


def _act(verb="seize_place", act_id="sp1"):
    return Act(id=act_id, actor=ACTOR, verb=verb, payload={"subject": TOWN}, via=SEAT)


def _planted(w, band, verb="seize_place"):
    """ONE act folded at a PLANTED band (the row is drawn; `test_v14_raze_after_occupation`'s shape)."""
    w.step, w.frozen = Step.RESOLVE, False
    out = SeasonDriver(w)._fold(w, mint_token(w, WriteClass.ACTS), _act(verb), Resolution(band, {}))
    w.log.extend(out)
    return [e.kind for e in out]


def _drawn(w, verb="seize_place"):
    """ONE act through the real RESOLVE, the draw included. The act enters the act store, as the loop's own acts do, so its Events' causes resolve."""
    w.step, w.frozen = Step.RESOLVE, False
    a = w.acts.append(_act(verb))
    return [(e.kind, e.degree) for e in SeasonDriver(w).resolve(mint_token(w, WriteClass.ACTS), [a], w.fixtures.get("contest_max_depth"))]


def _copy(w):
    """A deep copy whose log reads the COPY's act store: a deep-copied World's log keeps the original's act-store thunk (a lambda, `state/world.py`)."""
    c = deepcopy(w)
    c.log._act_ids = lambda: c.acts.ids()
    return c


def _seat_hold(w):
    return next(t for t in w.tenures if t.kind == "hold" and t.object == TOWN_SEAT and t.until is None)


def _seated_town(revocation="holder_of_rung"):
    w = build_realm(0)
    w.offices[TOWN_SEAT] = replace(w.offices[TOWN_SEAT], rung=TOWN, revocation=revocation)
    return w


def _formed(w, pid=ACTOR, verb="seize_place"):
    """The subjects `pid`'s real opening sets form `verb` on, over every question he answers."""
    p = w.persons[pid]
    return {c.subject for q in world_q.questions_for(w, p) for c in O.opening_set(p, assemble(p, q, 12), q, w.fixtures) if c.verb == verb}


def test_seize_place_after_a_won_march():
    """game-state. MAT-D §8: after the march the field's fold wrote no title; the aggressor's opening set holds `seize_place` on the place; once it is done
    the town's title and its `holder_of_rung` seat pass from the holder (the seat stands vacant). CONTROLS: the seat's `revocation` null, no seat moves (C3-L7);
    the act not formed, title stays with the holder and the army stays (A-66's occupation)."""
    w = _occupy(_seated_town())                                     # `_occupy` asserts the arrival wrote no title
    assert TOWN in _formed(w)
    assert TOWN not in _formed(w, TREASURER), "a seat of the side whose holder is not in the town is offered it"      # v19 SEIZURES
    held = _seat_hold(w)
    assert [o for o, _ in seats_on(w, TOWN, HAFENMARK)] == [TOWN_SEAT]
    assert _planted(w, "Success") == ["rung.seized"]
    assert world_q.governing_hold(w, TOWN).subject == ACTOR and world_q.holder_faction_of(w, TOWN) == CROWN
    assert held.until == w.tick, "the town's seat did not close with it"

    control = _occupy(_seated_town(revocation=None))               # C3-L7: the value null
    assert _planted(control, "Success") == ["rung.seized"] and world_q.holder_faction_of(control, TOWN) == CROWN
    assert _seat_hold(control).until is None, "a seat without `holder_of_rung` moved"

    occupied = _occupy(_seated_town())                             # A-66: occupation without the act
    assert world_q.holder_faction_of(occupied, TOWN) == HAFENMARK and world_q.mustered(occupied, TOWN, CROWN)
    assert _seat_hold(occupied).until is None


def test_taking_a_won_town_is_not_rolled():
    """game-state (ED-IN-0615). One occupation, the act through the real RESOLVE at world seeds 0-9: the town passes at every one, with no band on its Event."""
    base = _occupy(build_realm(0))
    for seed in range(10):
        w = _copy(base)
        w.world_seed = seed
        assert _drawn(w) == [("rung.seized", None)] and world_q.holder_faction_of(w, TOWN) == CROWN, seed


def test_the_winner_settles_the_town_before_he_marches_on(monkeypatch):
    """game-state (decision A1). Standing in the town his march took, the commander is offered no march on another place but a relief; once it is his side's, he is. Falsifier: before this he was offered every enemy town
    at once, and marched on, leaving the won town its loser's."""
    w = _occupy(build_realm(0))
    monkeypatch.setattr(world_q, "war_fields", lambda w_, p: ("set_s_018",))
    me = w.persons[ACTOR]
    assert world_q.held_by_his_town(w, me) and world_q.fields_in_reach(w, me) == ()
    (home,) = world_q.way_home(w, me)
    assert home != TOWN and world_q.holder_faction_of(w, home) == CROWN, "he may lead them home instead"
    with monkeypatch.context() as m:
        m.setattr(world_q, "occupying_faction", lambda *_a, **_k: None)          # too few to keep it any longer, and he may still go
        w.discard_caches()
        assert not world_q.held_by_his_town(w, me) and world_q.way_home(w, me) == (home,)
    monkeypatch.setattr(world_q, "towns_lost", lambda w_, p_: ("set_s_018",))   # word that a town of his has fallen sends him nowhere yet
    monkeypatch.setattr(world_q, "_wars_known", lambda w_, p_: {HAFENMARK})
    marches = lambda: _formed(w, verb="march") if not w.discard_caches() else None
    assert marches() == {home}
    assert _drawn(w) == [("rung.seized", None)]
    w.discard_caches()
    assert not world_q.held_by_his_town(w, me) and "set_s_018" in world_q.fields_in_reach(w, me) and "set_s_018" in marches()


def test_a_seat_that_occupies_a_town_outside_its_purview_may_seize_it():
    """game-state. GOVERN-047 on a hand-built world: the Crown's seat's purview does not reach the Hafenmark town; after its army occupies it, `seize_place` is
    admitted at `authority` (`purview_or_occupation`) and, at a planted Success, the title passes; `seize`, on `purview` alone, is still refused there.
    CONTROL: the same seat with no occupation is refused `seize.unauthorized`."""
    control = build_realm(0)
    assert not purview_reaches(control, control.offices[SEAT], TOWN)
    assert [k for k, _ in _drawn(control)] == ["seize.unauthorized"]
    w = _occupy(build_realm(0))
    assert [k for k, _ in _drawn(_copy(w), "seize")] == ["seize.unauthorized"]
    assert _planted(w, "Success") == ["rung.seized"] and world_q.holder_faction_of(w, TOWN) == CROWN

"""B22.31 (`14_VERBS_PHYSICAL_B` B2 grading): `raze` IS ONE DRAW OVER FOUR BANDS, folded here at PLANTED bands (the band is the input; whether the draw reaches it is `test_task_draw`'s).

The Crown's army occupies the Hafenmark town by a real `march`; the act is the real `raze`, folded through `SeasonDriver._fold`, the gate and the cascade. CONTROLS: the same act with no occupation.
"""
from __future__ import annotations

from engine.season.boot.realm import build_realm
from engine.season.data.matrix import Step, WriteClass
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.seam.contest import Resolution
from engine.season.state.carriers import Act

from .test_in12_raze import ACTOR, SEAT, TOWN, _occupy


def _fold(w, band):
    d = SeasonDriver(w)
    w.step, w.frozen = Step.RESOLVE, False
    out = d._fold(w, mint_token(w, WriteClass.ACTS), Act(id="rz31", actor=ACTOR, verb="raze", payload={"subject": TOWN}, via=SEAT), Resolution(band, {}))
    w.log.extend(out)
    return [e.kind for e in out]


def _seat_rung(w):
    return w.rungs[w.offices[SEAT].rung]


def _stocked(w):
    w.rungs[TOWN].stores = {"grain": 40, "timber": 7}
    return _occupy(w)


def test_success_ends_the_town_and_its_sites_and_the_seat_carries_off_half_the_stores():
    w = _stocked(build_realm(0))
    sites = [s.id for s in w.sites.values() if s.rung == TOWN]
    before = dict(_seat_rung(w).stores or {})
    assert sites and _seat_rung(w).id != TOWN
    assert _fold(w, "Success") == ["rung.razed", "site.razed"]
    assert TOWN not in w.rungs and not [s for s in sites if s in w.sites]
    after = _seat_rung(w).stores
    assert after.get("grain", 0) - before.get("grain", 0) == 20 and after.get("timber", 0) - before.get("timber", 0) == 3


def test_overwhelming_carries_off_everything():
    w = _stocked(build_realm(0))
    before = dict(_seat_rung(w).stores or {})
    assert "rung.razed" in _fold(w, "Overwhelming") and TOWN not in w.rungs
    assert _seat_rung(w).stores["grain"] - before.get("grain", 0) == 40


def test_partial_leaves_the_town_standing_lowers_its_sites_and_carries_off_a_quarter():
    w = _stocked(build_realm(0))
    condition = {s.id: s.condition for s in w.sites.values() if s.rung == TOWN}
    before = dict(_seat_rung(w).stores or {})
    assert _fold(w, "Partial") == ["site.ravaged"]
    assert TOWN in w.rungs and any(w.sites[i].condition < c for i, c in condition.items()), "no Site fell"
    assert _seat_rung(w).stores["grain"] - before.get("grain", 0) == 10


def test_failure_writes_nothing_and_a_razing_with_no_army_is_refused():
    w = _stocked(build_realm(0))
    stores = dict(w.rungs[TOWN].stores)
    assert _fold(w, "Failure") == ["raze.resisted"] and w.rungs[TOWN].stores == stores and TOWN in w.rungs
    control = build_realm(0)           # CONTROL: no march, so no army
    assert _fold(control, "Success") == ["raze.refused"] and TOWN in control.rungs

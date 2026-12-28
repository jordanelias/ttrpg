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
    """game-state. MAT-D §8: after the march the field's fold wrote no title; the aggressor's opening set holds `seize_place` on the place; at a planted Success
    the town's title and its `holder_of_rung` seat pass from the holder (the seat stands vacant). CONTROLS: the seat's `revocation` null, no seat moves (C3-L7);
    the act not formed, title stays with the holder and the army stays (A-66's occupation)."""
    w = _occupy(_seated_town())                                     # `_occupy` asserts the arrival wrote no title
    assert TOWN in _formed(w)
    assert TOWN in _formed(w, TREASURER) and world_q.towns_occupied(w, w.persons[TREASURER]) == (), "formed through raze's term, not this item's"
    held = _seat_hold(w)
    assert [o for o, _ in seats_on(w, TOWN, HAFENMARK)] == [TOWN_SEAT]
    assert _planted(w, "Success") == ["rung.seized"]
    assert world_q.hold_force(w, TOWN).subject == ACTOR and world_q.holder_faction_of(w, TOWN) == CROWN
    assert held.until == w.tick, "the town's seat did not close with it"

    control = _occupy(_seated_town(revocation=None))               # C3-L7: the value null
    assert _planted(control, "Success") == ["rung.seized"] and world_q.holder_faction_of(control, TOWN) == CROWN
    assert _seat_hold(control).until is None, "a seat without `holder_of_rung` moved"

    occupied = _occupy(_seated_town())                             # A-66: occupation without the act
    assert world_q.holder_faction_of(occupied, TOWN) == HAFENMARK and world_q.mustered(occupied, TOWN, CROWN)
    assert _seat_hold(occupied).until is None


def test_seize_place_bands_spread():
    """game-state. One occupation, the real draw at world seeds 0-39 (the draw is keyed on the seed): at least two bands land, and the Partial and Failure bands
    write no title (a resisted seizure). Pinning the degree at Success makes this red."""
    base = _occupy(build_realm(0))
    bands = {}
    for seed in range(40):
        w = _copy(base)
        w.world_seed = seed
        (kind, band), = _drawn(w)
        bands.setdefault(band, set()).add(kind)
        assert (world_q.holder_faction_of(w, TOWN) == CROWN) == (band in ("Overwhelming", "Success")), (seed, band, kind)
    assert len(bands) >= 2, bands
    assert all(k == {"seize.resisted"} for b, k in bands.items() if b in ("Partial", "Failure")), bands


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


def test_an_occupied_territory_outside_purview_is_not_offered_and_a_town_held_through_it_is():
    """game-state. The Crown's army marches on the Hafenmark territory `terr_T7` and its entry reads aggression (world seed 0): the Crown occupies it. The
    territory carries the Duchess's own `hold`, which only a seat whose purview reaches it may seize (`may_seize`), and the marshal's purview is `terr_T1`:
    `seize_place` on it is not offered, not admitted (`seize.unauthorized`), and the effect's Partial band lowers no garrison of it. The town held THROUGH it
    (`set_s_016`, no hold of its own) is offered, and a planted Success passes it to the marshal."""
    terr, town = "terr_T7", TOWN
    w = build_realm(0)
    d, depth = SeasonDriver(w), w.fixtures.get("contest_max_depth")
    w.step, w.frozen = Step.RESOLVE, False
    m = w.acts.append(Act(id="m1", actor=ACTOR, verb="march", payload={"subject": terr}, via=SEAT))
    out = d.resolve(mint_token(w, WriteClass.ACTS), [m], depth)
    w.log.extend(out + d.encounter(mint_token(w, WriteClass.ACTS), out, depth))
    w.log.extend(comes_up(w, d, depth))
    assert world_q.occupies(w, terr, CROWN) and world_q.hold_force(w, terr) is not None
    assert not purview_reaches(w, w.offices[SEAT], terr)
    formed = _formed(w)
    assert terr not in formed and town in formed, formed
    before = {s.id: s.condition for s in world_q.garrison_sites(w, terr)}
    assert before and any(before.values())
    w2 = _copy(w)
    w2.step, w2.frozen = Step.RESOLVE, False
    a = w2.acts.append(Act(id="sp_t", actor=ACTOR, verb="seize_place", payload={"subject": terr}, via=SEAT))
    assert [e.kind for e in SeasonDriver(w2).resolve(mint_token(w2, WriteClass.ACTS), [a], w2.fixtures.get("contest_max_depth"))] == ["seize.unauthorized"]
    # The effect's own Partial band, past the precondition (which now refuses it first): the change it would write is applied, and lowers nothing.
    _eff_seize_place(w, Act(id="sp_p", actor=ACTOR, verb="seize_place", payload={"subject": terr}, via=SEAT), Resolution("Partial", {})).apply()
    assert {s.id: s.condition for s in world_q.garrison_sites(w, terr)} == before
    assert _planted(w, "Success") == ["rung.seized"] and world_q.holder_faction_of(w, town) == CROWN


def test_a_seat_on_a_town_beneath_a_seized_territory_does_not_block_the_seizure():
    """game-state. FIXTURE EDITS, NAMED: the marshal's seat is scoped on the realm (so its purview reaches `terr_T7`), and a Hafenmark seat is anchored on the
    town `set_s_016` beneath `terr_T7` with `revocation: holder_of_rung`. The Crown occupies `terr_T7` (an aggression at world seed 0) and, at a planted Success,
    `seize_place` takes it; the town's seat is not carried (the gate's `holder_of_rung` rule reads the exact rung the seizer then holds, the territory), so
    it keeps its holder and the seizure is not refused."""
    w = build_realm(0)
    w.offices[SEAT] = replace(w.offices[SEAT], rung="r_valoria")
    w.offices["off_legal_advisor_hm"] = replace(w.offices["off_legal_advisor_hm"], rung=TOWN, revocation="holder_of_rung")
    d, depth = SeasonDriver(w), w.fixtures.get("contest_max_depth")
    w.step, w.frozen = Step.RESOLVE, False
    m = w.acts.append(Act(id="m1", actor=ACTOR, verb="march", payload={"subject": "terr_T7"}, via=SEAT))
    out = d.resolve(mint_token(w, WriteClass.ACTS), [m], depth)
    w.log.extend(out + d.encounter(mint_token(w, WriteClass.ACTS), out, depth))
    w.log.extend(comes_up(w, d, depth))
    assert world_q.occupies(w, "terr_T7", CROWN)
    w.step, w.frozen = Step.RESOLVE, False
    act = Act(id="sp_t7", actor=ACTOR, verb="seize_place", payload={"subject": "terr_T7"}, via=SEAT)
    assert [e.kind for e in SeasonDriver(w)._fold(w, mint_token(w, WriteClass.ACTS), act, Resolution("Success", {}))] == ["rung.seized"]
    assert world_q.holder_faction_of(w, "terr_T7") == CROWN
    assert any(t.kind == "hold" and t.object == "off_legal_advisor_hm" and t.live for t in w.tenures)

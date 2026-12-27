"""B22.29 (`14_VERBS_PHYSICAL_B` B1): `march` FORMS ONLY ON A `Field`, AND ONE OWNER SAYS WHO DEFENDS (`world_q.field_defender`).

All four drive the built realm, seed 0, through the real formation (`opening_set`) and the real fold (`SeasonDriver`); the hand-built part is who knows of the war
and where a person stands. CONTROLS: the same world with no war.
"""
from __future__ import annotations

from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver
from engine.season.queries import world_q as Q
from engine.season.state import gate
from engine.season.data.rosters import DETAIN_KIND
from engine.season.seam.wrappers import mass_battle as MB
from engine.season.state.carriers import Claim, Tenure

from ._dispatch_realm import realm_seating_dispatch
from .test_cp_t09_declare import FOE, OWN, _war
from .test_in53_vacancy_need import _formed
from .test_march import _fold_one, _manned, _march_act, _weigh
import pytest
from ._before_walls import before_the_walls  # noqa: F401  (workplan v19 TOWN WALLS; its reason is in its module)

pytestmark = pytest.mark.usefixtures("before_the_walls")

TOWN = "set_s_036"      # the Church's six (`test_march._contested`)


def _marches(w, pid):
    return {c.subject for q in Q.questions_for(w, w.persons[pid]) for c in _formed(w, pid, q) if c.verb == "march"}


def _crown_seat(w):
    """A Valorsmark person holding a seat whose grant carries `MUSTER_ACT`, and that seat's id."""
    for pid in sorted(Q.members(w, OWN)):
        for t in w.persons[pid].tenures:
            if t.kind == "hold" and t.live and t.object in w.offices and gate.MUSTER_ACT in t.granted_acts and gate.seat_faction(w, t.object) == OWN:
                return pid, t.object
    raise AssertionError("no seated muster-holder in the Crown")


def test_march_forms_on_a_hafenmark_town_only_in_a_war_the_marcher_has_heard_of():
    """The marcher's ledger names a Hafenmark town. With no war it is no `Field` and no `march` forms on it; with the Crown's war on Hafenmark live (his own declaration) it is both."""
    w = build_realm(0)
    pid, _seat = _crown_seat(w)
    town = next(r.id for r in sorted(w.rungs.values(), key=lambda r: r.id) if r.kind == "settlement" and Q.holder_faction_of(w, r.id) == FOE)
    w.persons[pid].ledger.append(Claim(f"c_told_{town}", pid, town, "stores.changed", True, 0, "told", 100, "own", 0, doer="p_npc_052"))
    assert town in Q.ledger_names(w.persons[pid].ledger)
    assert Q.fields_in_reach(w, w.persons[pid]) == () and town not in _marches(w, pid), "control failed -- a field or a march with no war"
    _war(w, SeasonDriver(w), OWN, FOE)
    assert town in Q.fields_in_reach(w, w.persons[pid])
    assert town in _marches(w, pid)


def test_no_march_forms_in_the_warless_realm():
    """The shipped realm at build, no war: nobody forms a `march` (the plan's figure, 26 formed over two seasons, is the plan's and is not reproduced here)."""
    w = build_realm(0)
    checked = 0
    for pid in sorted(w.persons):
        if w.persons[pid].tenures:
            checked += 1
            assert not _marches(w, pid), f"{pid} forms a march with no war"
    assert checked >= 30


def test_field_defender_is_the_holder_or_a_relief_and_nobody_elsewhere():
    """The holder when it is another faction's; nobody on one's own ground or a hearth; a faction at war with the marcher mustered on ground the marcher's own faction holds is the
    relief (and nobody with no war: the control)."""
    w = build_realm(0)
    pid, seat = _crown_seat(w)
    own_town = next(r.id for r in sorted(w.rungs.values(), key=lambda r: r.id) if r.kind == "settlement" and Q.holder_faction_of(w, r.id) == OWN)
    hearth = next(r.id for r in sorted(w.rungs.values(), key=lambda r: r.id) if r.kind == "hearth")
    assert Q.field_defender(w, seat, TOWN) == Q.holder_faction_of(w, TOWN) != OWN
    assert Q.field_defender(w, seat, own_town) is None and Q.field_defender(w, seat, hearth) is None and not Q.is_field_kind(w, hearth)
    foe = next(p for p in sorted(Q.members(w, FOE)) if any(t.live and t.kind in ("contain", "reside") for t in w.persons[p].tenures))
    for t in w.persons[foe].tenures:
        if t.live and t.kind in ("contain", "reside"):
            t.object = own_town
    assert Q.mustered(w, own_town, FOE), "fixture: the foe stands in the Crown's town"
    assert Q.field_defender(w, seat, own_town) is None, "control failed -- a relief with no war"
    _war(w, SeasonDriver(w), OWN, FOE)
    assert Q.field_defender(w, seat, own_town) == FOE


def test_a_march_onto_land_another_holds_is_opposed_whether_or_not_a_war_exists():
    """No war: a hand-built march on the Church's defended settlement folds a field (`sides_of`'s subject is `field_defender`: the holder), not `field.unopposed`. Control: the same
    march on a Crown-held settlement (no defender) is unopposed."""
    w = realm_seating_dispatch(0)      # `test_march`'s own builder: the spymaster holds a seat granting `dispatch`
    _weigh(w, Q.mustered(w, "set_s_014", OWN), 10)
    _weigh(w, Q.mustered(w, TOWN, "fac_church_of_solmund")[:1], 100)    # v19 TOWN WALLS: soldiers on the walls, five to one against the march: against men, people of name alone are no defence
    out = [e.kind for e in _fold_one(w, _march_act("p_npc_033", TOWN, "off_spymaster"))]
    assert out[0] == "march.declared" and any(k in ("field.won", "field.lost") for k in out) and "field.unopposed" not in out, out
    own = next(r.id for r in sorted(w.rungs.values(), key=lambda r: r.id) if r.kind == "settlement" and Q.holder_faction_of(w, r.id) == OWN and r.id != "set_s_014")
    out = [e.kind for e in _fold_one(_manned(realm_seating_dispatch(0)), _march_act("p_npc_033", own, "off_spymaster"))]
    assert "field.unopposed" in out, out


def test_a_captured_commander_is_not_mustered():
    """B22.35 (A-23): a hand-built world with one captured man in a field's muster. `mustered` at his rung excludes him, and the field's sides are built without his weight (the defender's
    side is `mustered` at the target, so the one owner covers both sides). CONTROL: the same man free is counted, and the other members are untouched."""
    w = build_realm(0)
    holder = Q.holder_faction_of(w, TOWN)
    people = Q.mustered(w, TOWN, holder)
    assert len(people) >= 2, "fixture: the Church's town musters at least two"
    captive, others = people[0], people[1:]
    weight_of = lambda ids: sorted(w.persons[p].weight for p in ids)
    free = MB.field_input(w, list(Q.mustered(w, "set_s_001", OWN)) or [people[0]], people, TOWN, factions=(OWN, holder))
    assert tuple(sorted(free.weights[1])) == tuple(weight_of(people)), "control: the free man's weight is in the side"
    w.add_tenure(Tenure("t_plant_detain_commander", captive, sorted(w.offices)[0], DETAIN_KIND, since=w.tick))
    assert Q.restrained(w, captive, DETAIN_KIND)
    held = Q.mustered(w, TOWN, holder)
    assert captive not in held and held == others, (captive, held)
    inp = MB.field_input(w, list(Q.mustered(w, "set_s_001", OWN)) or [people[0]], held, TOWN, factions=(OWN, holder))
    assert tuple(sorted(inp.weights[1])) == tuple(weight_of(others)) and inp.members[1] == tuple(others)

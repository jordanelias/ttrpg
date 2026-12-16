"""B22.30 (`14_VERBS_PHYSICAL_B` B2): `raze` FORMS ONLY ON A TOWN ITS SEAT MAY RUIN (`world_q.may_ruin`, the one licence), stamped `Occupied` by `towns_occupied`.

Real formation (`questions_for`, `opening_set`), the real fold for the march and the seizure; the realm is `test_march`'s dispatch-seated build. CONTROLS: before the occupation, and a town the
faction holds by inheritance (a hold no `rung.seized` opened).
"""
from __future__ import annotations

from engine.season.queries import world_q as Q

from .test_in53_vacancy_need import _formed
from .test_march import _occupy, _seize_kinds, build_realm

CROWN, PID, VIA, TOWN = "fac_valorsmark", "p_npc_033", "off_spymaster", "set_s_016"


def _razes(w, pid):
    return {c.subject for q in Q.questions_for(w, w.persons[pid]) for c in _formed(w, pid, q) if c.verb == "raze"}


def test_raze_forms_only_on_a_town_his_seat_may_ruin():
    """Over every person at build, a formed `raze` subject is a town `towns_occupied` names, and each of those is held by another faction beside people of his own faction: the licence is
    presence (`occupying_faction`, R-6), so the build's residents in a town held by another faction DO license it (nobody forms zero: measured, set_s_003 and four others at seed 0)."""
    w = build_realm(0)
    formed = checked = 0
    for pid in sorted(w.persons):
        if w.persons[pid].tenures:
            checked += 1
            razes = _razes(w, pid)
            assert razes <= set(Q.towns_occupied(w, w.persons[pid])), pid
            formed += len(razes)
    assert checked >= 30 and formed > 0


def test_raze_forms_on_the_town_his_army_occupies_and_on_the_one_he_took_and_not_on_an_inherited_one():
    w = build_realm(0)
    p = w.persons[PID]
    assert TOWN not in Q.towns_occupied(w, p) and TOWN not in _razes(w, PID), "control failed -- razable before any army arrived"
    _occupy(w, TOWN, PID, VIA)
    assert TOWN in Q.towns_occupied(w, p) and TOWN in _razes(w, PID)
    assert _seize_kinds(w, TOWN) == ["rung.seized"] and Q.holder_faction_of(w, TOWN) == CROWN
    assert TOWN in Q.towns_occupied(w, p), "the holder arm: what he took, while it is in his hand"
    inherited = next(r.id for r in sorted(w.rungs.values(), key=lambda r: r.id) if r.kind == "settlement" and r.id != TOWN
                     and Q.holder_faction_of(w, r.id) == CROWN and Q.mustered(w, r.id, CROWN))
    assert inherited not in Q.towns_occupied(w, p) and inherited not in _razes(w, PID), "an inherited town is no occupation"

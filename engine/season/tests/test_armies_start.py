"""Workplan v19 ARMIES: each power begins with the army written for it, in units, and raising a unit is one order with one roll.

Lane: the mass-battle suite (`references/season_test_suites.yaml`).
"""
from __future__ import annotations

from engine.season.boot.army_presets import STARTING_ARMIES
from engine.season.boot.realm import build_realm
from engine.season.data.fixtures import REALM_FIXTURES
from engine.season.loop.driver import SeasonDriver
from engine.season.queries import world_q
from engine.season.seam.wrappers import mass_battle as MB
from engine.season.state.carriers import Act, Claim, Proposition

KING, KING_SEAT, CROWN = "p_npc_020", "off_king", "fac_valorsmark"


def _army(w, faction):
    return w.records[world_q.army_of(w, faction)].subject_matter


def _men(record):
    return sum(n for unit in record["units"] for _c, n in unit["assigned"])


def test_every_written_power_starts_with_its_army_in_units_the_same_at_every_seed():
    """game-state. Each power written an army holds it, commanded by the holder of the written seat, every man in a unit and none waiting on paper, at least a thousand, the same at every seed."""
    worlds = [build_realm(seed) for seed in range(3)]
    for faction, (seat, _men_asked, _land) in STARTING_ARMIES.items():
        records = [_army(w, faction) for w in worlds]
        w, rec = worlds[0], records[0]
        commander = world_q.hold_force(w, world_q.army_of(w, faction)).subject
        assert commander == world_q.hold_force(w, seat).subject, faction
        assert world_q.may_march(w, faction, world_q.marching_host(w, commander, seat)), faction
        assert not rec["trained"] and len(rec["units"]) >= 3 and _men(rec) >= 1000, (faction, rec["trained"], _men(rec))
        assert records[1:] == records[:1] * 2, faction


def test_an_organised_army_is_no_smaller_than_the_muster_it_replaces():
    """game-state (the card's WRONG IF). The host of each great power fields at least as many men against a town with its written army as the same host did with none."""
    armed, bare = build_realm(0), build_realm(0, fixtures=REALM_FIXTURES.sweep("armies_at_build", "off"))
    town = "set_s_016"
    for faction in (CROWN, "fac_varfell", "fac_hafenmark"):
        seat = STARTING_ARMIES[faction][0]
        fielded = []
        for w in (armed, bare):
            who = world_q.hold_force(w, seat).subject
            inp = MB.field_input(w, world_q.marching_host(w, who, seat), world_q.townsfolk(w, town), town, factions=(faction, None), actor=who, via=seat)
            side = inp.orders_of_battle[0] if inp.orders_of_battle else None
            fielded.append(sum(u.troops for u in side.units) if side else 1000 * sum(inp.weights[0]))      # a weight is a thousand men under arms
        assert fielded[0] >= fielded[1] > 0, (faction, fielded)


def test_one_order_raises_a_unit_and_one_roll_says_how_many_come():
    """game-state. `recruit` naming a kind, a number and a territory: the men who come are in a new unit, none on paper; over many rolls not always the number asked, and sometimes none."""
    w = build_realm(0)
    d, rid = SeasonDriver(w), world_q.army_of(w, CROWN)
    before, came = w.records[rid].subject_matter, set()
    for n in range(12):
        w.records[rid].subject_matter = before
        d.fold_between(Act(f"raise{n}", KING, "recruit", payload={"subject": rid, "troop_type": "levy", "count": 100, "from": "terr_T1"}, via=KING_SEAT))
        after = w.records[rid].subject_matter
        got = _men(after) - _men(before)
        assert not after["trained"] and len(after["units"]) == len(before["units"]) + (got > 0)
        came.add(got)
    assert came <= {0, 50, 100} and len(came) > 1, came


def test_a_commander_at_war_is_prompted_to_raise_his_army(monkeypatch):
    """game-state. A commander whose army is short of its strength meets the `muster` occasion only while his faction is at war; `recruit` is what answers it."""
    w = build_realm(0)
    king = w.persons[KING]
    assert world_q.armies_to_muster(w, king) == ()
    w.propositions["war_x"] = Proposition("war_x", world_q.WAR_MOOD, CROWN, "war", "fac_hafenmark", 0)
    monkeypatch.setattr(world_q, "_war_waged", lambda _w, _p: True)
    assert world_q.armies_to_muster(w, king) == (), "a war he has heard nothing of"      # ED-WR-0124
    king.ledger.append(Claim("c_war", KING, "war_x", "war.declared", True, w.tick, "told_by", 100, "own"))
    (rid,) = world_q.armies_to_muster(w, king)
    assert rid == world_q.army_of(w, CROWN) and any((rid, "muster") in q.occasions for q in world_q.questions_for(w, king))

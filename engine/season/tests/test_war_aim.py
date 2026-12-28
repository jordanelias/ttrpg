"""Workplan v19, the war-aim chain (ED-FA-0112): an aim for land is a ground to claim it, and a house's claim to land nobody holds is a place its lords may march on.

Lane: the mass-battle suite (`references/season_test_suites.yaml`).
"""
from __future__ import annotations

from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver
from engine.season.queries import world_q
from engine.season.state.carriers import Proposition

DUKE, SEAT, VARFELL, ASKEHEIM, KING = "p_npc_052", "off_duke_varfell", "fac_varfell", "terr_T15", "p_npc_020"


def test_an_aim_is_a_ground_to_claim_its_place_and_nothing_else():
    """game-state. A man at work toward an aim may claim its place; a man with no such aim has no ground for it."""
    w = build_realm(0)
    assert world_q.casus_ground(w, DUKE, VARFELL, ASKEHEIM) == "aimed_at"
    assert world_q.casus_ground(w, KING, "fac_valorsmark", ASKEHEIM) is None


def test_a_houses_claim_to_unheld_land_is_a_place_its_lords_may_march_on():
    """game-state. Askeheim is held by nobody and lies outside the duke's purview: with no claim he has no march on it, with his house's claim he has one."""
    w = build_realm(0)
    SeasonDriver(w)
    p = w.persons[DUKE]
    assert ASKEHEIM not in world_q.fields_in_reach(w, p)
    w.propositions[world_q.claim_id(VARFELL, ASKEHEIM)] = Proposition(world_q.claim_id(VARFELL, ASKEHEIM), world_q.CLAIM_MOOD, VARFELL, "", ASKEHEIM, w.tick)
    assert ASKEHEIM in world_q.fields_in_reach(w, p)


def test_a_commanders_army_goes_with_him_through_whichever_seat_he_marches():
    """game-state. The duke commands Varfell's army; a march ordered through a seat of his with no people where he stands still sets out with him, and so has soldiers."""
    w = build_realm(0)
    other = "off_skald_chief"               # a seat of his house he does not sit in: its people are none of his host's own
    host = world_q.marching_host(w, DUKE, other)
    assert DUKE in host and world_q.may_march(w, VARFELL, host), (other, host)

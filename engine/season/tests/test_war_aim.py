"""Workplan v19, the war-aim chain (ED-FA-0112): an aim for land is a ground to claim it, and a house's claim to land nobody holds is a place its lords may march on.

Lane: the mass-battle suite (`references/season_test_suites.yaml`).
"""
from __future__ import annotations

from engine.season.boot.realm import build_realm
from engine.season.decision.options import opening_set
from engine.season.loop.driver import SeasonDriver
from engine.season.queries import world_q
from engine.season.state.carriers import Proposition, View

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


def test_the_claim_is_offered_to_the_head_of_the_house_and_no_other():
    """game-state. The duke, who may declare for Varfell, is offered the claim to the land he aims at and does not hold; the jarl of the same house and aim is not."""
    w = build_realm(0)
    def offered(pid):
        p, out = w.persons[pid], set()
        for q in world_q.questions_for(w, p):
            out |= {c.operands.get("value") for c in opening_set(p, View(pid, [], w.fixtures.get("view_k"), q), q, w.fixtures)
                    if c.verb == "utter" and c.operands.get("mood") == world_q.CLAIM_MOOD}
        return out
    assert ASKEHEIM in offered(DUKE) and "terr_T13" not in offered(DUKE) and offered("p_npc_082") == set()

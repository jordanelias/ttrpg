"""S3c, a town changing hands under an occupation: an occupation ends when the occupier is HANDED the town (`give`'s `rung.ceded`), as it
does when the town is seized. It does not vanish from the reading. CONTROL: a town ceded to a third party is still occupied.
PREMISE-CHECK 2026-12-24: before this, a cession to the occupier left `troubles` with no occupation row at all."""
from __future__ import annotations

import pytest

from engine.season.data.days import NO_END
from engine.season.harness import probes as P
from engine.season.queries import world_q as W
from engine.season.state.carriers import Act, Event, Tenure, Underway

from . import test_march as M
from ._gov_fixtures import consent_waived  # noqa: F401
from ._seat_at_success import give_at_success  # noqa: F401
from .test_in12_give_rung import GIVER, OTHER, RECEIVER, RUNG, _give, _world

pytestmark = pytest.mark.usefixtures("give_at_success", "consent_waived")


def _occupied():
    """`RECEIVER`, of another faction than the holder `GIVER`, arrived at the holder's town."""
    w, d = _world()
    for pid, fac in ((GIVER, "fac_valorsmark"), (RECEIVER, "fac_hafenmark"), (OTHER, "fac_church_of_solmund")):
        w.add_tenure(Tenure(f"t_{pid}", pid, fac, "commit", 0))
    w.acts.append(Act(id="a_arr", actor=RECEIVER, verb="march", payload={"subject": RUNG}))
    w.log.append(Event("e_arr", "army.arrived", [P.apparatus_receipt(w, RUNG, "set", "Event", "exists")], ["a_arr"], w.tick))
    assert [(t.kind, t.closed) for t in W.troubles(w)] == [("occupation", None)]
    return w, d


@pytest.mark.parametrize("to,ends", [(RECEIVER, True), (OTHER, False)])
def test_a_ceded_town_ends_its_new_holders_occupation_and_keeps_the_row(to, ends):
    w, d = _occupied()
    # `give` wants the receiver where the giver is; `OTHER` lives in the same hearth in `tiny_world`
    out = _give(w, d, RUNG, to)
    assert [e.kind for e in out] == ["rung.ceded"], [e.kind for e in out]
    w.log.extend(out)
    rows = [(t.kind, t.opened, t.closed) for t in W.troubles(w) if t.kind == "occupation"]
    assert rows == [("occupation", "e_arr", out[0].id if ends else None)]


def test_an_army_that_marches_away_ends_its_occupation_the_day_it_leaves(monkeypatch):
    """v17 M.D7: on the road for ninety days, it holds nothing in the town it left; the reading does not wait for it to come up. The day it comes back up to the town, it is occupied anew."""
    w, d = _occupied()
    leaves = w.acts.append(Act(id="a_go", actor=RECEIVER, verb="march", payload={"subject": "D"}))
    w.log.append(Event("e_go", W.MARCH_DECLARED_KIND, [], ["a_go"], w.tick))
    assert [t.closed for t in W.troubles(w)] == [None], "control: declared, and nobody has set out"
    w.persons[RECEIVER].under_way = Underway(leaves, None, RUNG, (0, 1), (0, NO_END), to="D")
    monkeypatch.setattr(W, "marching", lambda p: p.under_way and p.under_way.act)
    assert [t.closed for t in W.troubles(w)] == ["e_go"]


def test_a_real_seizure_closes_the_occupation_and_does_not_erase_it():
    """The fold's own `rung.seized`: every receipt of that write names the field `until`, the opened edge's too, so the holder
    before the taking is read off the Tenures. Before this the row vanished. S3c's tests hand-write a `since` receipt."""
    w = M.build_realm(0)
    town = "set_s_036"                                                                    # the Church's, held through its territory
    crown = W.mustered(w, town, M.CROWN)
    M._weigh(w, crown, 7)                                                                 # heads enough to take it unfought
    w.acts.append(Act(id="a_arr", actor=crown[0], verb="march", payload={"subject": town}))
    w.log.append(Event("e_arr", "army.arrived", [P.apparatus_receipt(w, town, "set", "Event", "exists")], ["a_arr"], w.tick))
    before = [(t.sides, t.closed) for t in W.troubles(w) if t.kind == "occupation"]
    assert before == [((M.CROWN, M.CHURCH), None)], before
    out = M._resolve_one(w, M._seize_act(town))
    assert [e.kind for e in out] == ["rung.seized"], [e.kind for e in out]
    assert [(t.sides, t.closed) for t in W.troubles(w) if t.kind == "occupation"] == [((M.CROWN, M.CHURCH), out[0].id)]


@pytest.mark.parametrize("town_first", [True, False])
def test_taking_the_territory_a_town_is_held_through_keeps_the_towns_occupation(town_first):
    """The town has no hold of its own: its holder is the territory's. Taking the territory after the town, or the territory alone, erased the row, the holder
    at the arrival being read as today's; now it ends at the seizure that made the occupier the town's holder, and stays ended when he lets the land go."""
    w = M.build_realm(0)
    town, terr = "set_s_036", "terr_T9"
    crown = W.mustered(w, town, M.CROWN)
    M._weigh(w, crown, 7)
    w.acts.append(Act(id="a_arr", actor=crown[0], verb="march", payload={"subject": town}))
    w.log.append(Event("e_arr", "army.arrived", [P.apparatus_receipt(w, town, "set", "Event", "exists")], ["a_arr"], w.tick))
    ended = M._resolve_one(w, M._seize_act(town)) if town_first else None
    M._station(w, crown, terr, "t_terr")
    took = M._resolve_one(w, M._seize_act(terr, act_id="z2"))
    assert [e.kind for e in took] == ["rung.seized"], [e.kind for e in took]
    row = [((M.CROWN, M.CHURCH), (ended or took)[0].id)]
    assert [(t.sides, t.closed) for t in W.troubles(w) if t.kind == "occupation"] == row
    assert [e.kind for e in M._resolve_one(w, Act(id="rl", actor="p_npc_020", verb="release", payload={"subject": terr}))] == ["tenure.closed"]
    assert [(t.sides, t.closed) for t in W.troubles(w) if t.kind == "occupation"] == row


def test_an_occupation_outlives_the_holders_death_and_ends_when_he_lets_his_own_town_go():
    """The heir takes the land with one new edge and closes none (his forebear's left the store with him): the arrival is read against the heir, as today's holder, and stands. A captain who held a
    town of his own inside the occupier's land releases it: the occupier is its holder from that Event, and the row ends there."""
    def arrived(town):
        w.acts.append(Act(id="a_arr", actor="p_npc_020", verb="march", payload={"subject": town}))
        w.log.append(Event("e_arr", "army.arrived", [P.apparatus_receipt(w, town, "set", "Event", "exists")], ["a_arr"], w.tick))
        w.tick += 1
    def closed():
        return [t.closed for t in W.troubles(w) if t.kind == "occupation"]
    w = M.build_realm(0)
    arrived("set_s_036")
    old = W.hold_force(w, "terr_T9")
    heir = next(p for p in W.members(w, M.CHURCH) if p != old.subject)
    w.persons[old.subject].tenures[:] = [t for t in w.persons[old.subject].tenures if t.id != old.id]
    w.add_tenure(Tenure("t_heir", heir, "terr_T9", "hold", since=w.tick))
    w.log.append(Event("e_succ", "succession.claimed", [P.apparatus_receipt(w, "t_heir", "set", "Tenure", "since")], ["a_arr"], w.tick))
    assert W.holder_faction_of(w, "set_s_036") == M.CHURCH and closed() == [None]

    w = M.build_realm(0)
    w.add_tenure(Tenure("t_cap", heir, "set_s_007", "hold", since=0))          # in the Crown's `terr_T3`
    arrived("set_s_007")
    assert closed() == [None]
    out = M._resolve_one(w, Act(id="rl", actor=heir, verb="release", payload={"subject": "set_s_007"}))
    assert W.holder_faction_of(w, "set_s_007") == M.CROWN and closed() == [out[0].id]

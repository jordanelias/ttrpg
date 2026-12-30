"""B23.10, B23.12, S-R04.c4.05: who defends reads leave, the occasions a march is formed on, and the beaten side leaves.

  * B23.10 (RES-V §2, §3): a march onto ground whose holder has a live covenant with the marcher's seat arrives with no field; after a won field
    and the victor's `seize_place`, `raze` is offered on the town he took (the holder arm), and before it on the town he occupies (the occupation arm).
  * B23.12 (IS-B3-FA-04; A-74, A-103): `march` is formed on a claim and on a grievance as on a war, never on no occasion, and no march is refused
    for want of a claim.
  * S-R04.c4.05: after a won field, a beaten defender whom the victor's seat may not muster is offered his own `move` to his side's ground, and
    folding it takes him off the field.

Every march and every move goes through the real driver. Lane: the faction-actions suite (`references/season_test_suites.yaml`).
"""
from __future__ import annotations

from engine.season.boot.realm import build_realm as shipped_realm
from engine.season.data.matrix import Step, WriteClass
from engine.season.harness.scenarios import roads_end
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.queries import world_q
from engine.season.seam.contest import Resolution
from engine.season.harness.probes import apparatus_receipt
from engine.season.state.carriers import Act, Claim, Event, Proposition, Tenure
from engine.season.state.gate import may_muster

import pytest
from ._seat_at_success import covenant_at_success  # noqa: F401  (the fixture; its reason is in its module)
from .test_b23_04_seize_place import _formed
from .test_b23_08_09_18_won_fold import FIELD, MARCHER, MARCHER_SEAT, _patch_field, _seated_field, _seize, _won_outcomes
from .test_b23_land import DUCHESS, DUCHY_SEAT, HAFENMARK, _fold
from .test_in12_raze import ACTOR, CROWN, ORIGIN, SEAT, TOWN
from .test_march import CHURCH, _contested, _fold_one, _lap_end, _march_act, _patch_lost, _weigh, build_realm
from ._before_walls import before_the_walls, give_men  # noqa: F401  (workplan v19 TOWN WALLS; its reason is in its module)

pytestmark = pytest.mark.usefixtures("before_the_walls")

END_STATES = ("field.won", "field.lost", "field.drawn")


def _won(monkeypatch):
    """The marcher's field on the Church town, won (the defender concedes), its lap ended."""
    _patch_field(monkeypatch, _won_outcomes()["conceded"])
    w = _seated_field(_contested(build_realm(0)))
    # B38.88: a cohort forms only the heavy moves (A-56); the marcher is a cohort and `seize_place` and `raze` are none, so this arm reads the unrestricted offer
    w.fixtures = w.fixtures.sweep("cohort_moves_on", False)
    _lap_end(w, _fold_one(w, _march_act(MARCHER, FIELD, MARCHER_SEAT)))
    return w


FIELD_TOWN = "set_s_020"       # Hafenmark-held; T8 has a second town, S-018


def _defended(n=1, town=TOWN):
    """The shipped realm with `n` Hafenmark men (not the Duchess) standing in the Hafenmark town `town`, planted as a `contain` there; returns `(w, guards)` when `n > 1`."""
    w = shipped_realm(0)
    guards = [m for m in world_q.members(w, HAFENMARK) if m != DUCHESS and world_q.place_of(w, m) is not None][:n]
    for guard in guards:
        for t in w.persons[guard].tenures:
            if t.kind == "contain" and t.live:
                t.until = w.tick
        w.add_tenure(Tenure(f"leg:{guard}:plant", guard, town, "contain", since=w.tick))
        assert guard in world_q.mustered(w, town, HAFENMARK)
    give_men(w, DUCHESS, DUCHY_SEAT, at=town)             # WAR/4, A1: the town has soldiers on it and not people of name alone
    return (w, guards) if n > 1 else w


# ---- B23.10 ----------------------------------------------------------------------------------------------------------------------

def test_a_march_under_a_live_covenant_arrives_with_no_field():
    """game-state. RES-V §2 gate: a Hafenmark man stands in the Hafenmark town. CONTROL: with no leave, the Hafenmark faction defends it and the Crown's
    march folds a field. Under the Duchess's live passage covenant with the marshal, nobody defends it: the march arrives and folds no field."""
    control = _defended()
    assert world_q.field_defender(control, SEAT, TOWN) == HAFENMARK
    kinds = [e.kind for e in _fold_one(control, Act(id="m1", actor=ACTOR, verb="march", payload={"subject": TOWN}, via=SEAT))]
    assert set(kinds) & set(END_STATES), kinds

    w = _defended()
    w.propositions["prop:pass"] = Proposition(id="prop:pass", mood="OUGHT", subject=CROWN, predicate="passage", value=TOWN, when=w.tick)
    _fold(w, Act(id="cv1", actor=DUCHESS, verb="covenant", via=DUCHY_SEAT, payload={"subject": "prop:pass", "to": ACTOR}))
    if world_q.hold_force(w, "rec:cv1").subject != ACTOR:      # v19 AGREEMENTS: nobody is held to terms never in his hands; the paper is carried to him
        world_q.hold_force(w, "rec:cv1").until = w.tick
        w.add_tenure(Tenure("carried:cv1", ACTOR, "rec:cv1", "hold", since=w.tick))
    _fold(w, Act(id="c1", actor=DUCHESS, verb="commit", payload={"subject": "prop:pass"}))
    _fold(w, Act(id="c2", actor=ACTOR, verb="commit", payload={"subject": "prop:pass"}))
    assert world_q.passage_granted(w, CROWN, HAFENMARK, TOWN)
    assert world_q.field_defender(w, SEAT, TOWN) is None
    kinds = [e.kind for e in _fold_one(w, Act(id="m1", actor=ACTOR, verb="march", payload={"subject": TOWN}, via=SEAT))]
    assert "army.arrived" in kinds and not set(kinds) & set(END_STATES), kinds


def test_an_unseated_member_cannot_grant_his_factions_leave():
    """game-state. U5d-LAND D5 (leave is a covenant between a SEAT OF EACH faction): the Crown's marshal covenants passage to the Hafenmark man
    standing in the Hafenmark town, who holds no seat, and both commit. He is of the holder's faction but no seat of it, so no leave stands: the
    Hafenmark faction still defends its town and the march folds a field. The seated case (the Duchess's covenant) is the control above."""
    w = _defended()
    (guard,) = world_q.mustered(w, TOWN, HAFENMARK)
    for t in w.seat_holds(guard):
        t.until = w.tick                                   # he has lost his office; he is still committed to Hafenmark
    assert w.seat_holds(guard) == [] and world_q.faction_of(w, guard) == HAFENMARK
    w.propositions["prop:pass"] = Proposition(id="prop:pass", mood="OUGHT", subject=CROWN, predicate="passage", value=TOWN, when=w.tick)
    assert _fold(w, Act(id="cv1", actor=ACTOR, verb="covenant", via=SEAT, payload={"subject": "prop:pass", "to": guard})) == ["covenant.offered"]
    assert _fold(w, Act(id="c1", actor=ACTOR, verb="commit", payload={"subject": "prop:pass"})) == ["commitment.refused"]      # BONDS/2: the covenant already bound its maker
    assert _fold(w, Act(id="c2", actor=guard, verb="commit", payload={"subject": "prop:pass"})) == ["commitment.made"]
    assert not world_q.passage_granted(w, CROWN, HAFENMARK, TOWN)
    assert world_q.field_defender(w, SEAT, TOWN) == HAFENMARK
    kinds = [e.kind for e in _fold_one(w, Act(id="m1", actor=ACTOR, verb="march", payload={"subject": TOWN}, via=SEAT))]
    assert set(kinds) & set(END_STATES), kinds


def test_after_seize_place_the_victor_may_raze_the_town_he_took(monkeypatch):
    """game-state. RES-V §3 gate: after a won field the victor is offered `raze` on the town by the occupation arm; once his `seize_place` passes it to
    him he is offered `raze` on it by the holder arm (he holds it, so nobody's occupation licenses it). CONTROL: a town his faction holds that no seizure
    of his gave him (his own) offers no `raze`."""
    w = _won(monkeypatch)
    assert world_q.occupying_faction(w, MARCHER_SEAT, FIELD) == CROWN
    assert FIELD in _formed(w, MARCHER, "raze"), "the occupation arm offered no raze"
    assert _seize(w) == ["rung.seized"] and world_q.holder_faction_of(w, FIELD) == CROWN
    assert world_q.occupying_faction(w, MARCHER_SEAT, FIELD) is None
    assert FIELD in _formed(w, MARCHER, "raze"), "the holder arm offered no raze on the town he took"
    own = ORIGIN                                                    # a Crown town the Crown's own people stand in
    assert world_q.holder_faction_of(w, own) == CROWN and world_q.mustered(w, own, CROWN)
    assert own not in _formed(w, MARCHER, "raze"), "raze offered on a town his faction held before"


# ---- B23.12 ----------------------------------------------------------------------------------------------------------------------

def _named(w, pid=MARCHER, rung=FIELD):
    """`pid` has been told of `rung` (a claim in his own ledger), so `places_named` reads it. The marcher's seat has men (WAR/4), so what forms or does not is the occasion's doing."""
    give_men(w, MARCHER, MARCHER_SEAT)
    w.persons[pid].ledger.append(Claim(f"c_told_{rung}", pid, rung, "seen", True, w.tick, "firsthand", 100, "own"))
    return w


def _from_outside(monkeypatch):
    """v19 WAR AND PEACE: between powers of the realm only a war is an occasion to march, so the claim and the grievance are read with the Church made a power from outside."""
    monkeypatch.setattr(world_q, "FOREIGN_FACTION_IDS", world_q.FOREIGN_FACTION_IDS | {CHURCH})


def test_no_war_no_claim_no_grievance_forms_no_march():
    """game-state. The control: the Spymaster holds a seat granting `dispatch`, has been told of the Church town, and has no war, no claim and no
    grievance against its holder: no occasion, no `march` on it."""
    w = _named(build_realm(0))
    assert not world_q._wars_known(w, w.persons[MARCHER]) and world_q.field_defender(w, MARCHER_SEAT, FIELD) == CHURCH
    assert FIELD not in world_q.field_occasions(w, w.persons[MARCHER])
    assert FIELD not in _formed(w, MARCHER, "march")


def test_a_march_forms_on_a_held_claim_proposition(monkeypatch):
    """game-state. The `claim` occasion's third arm: a live `commit` of his to the Crown's `claim:<faction>:<rung>` on the Church town offers `march` on it.
    A claim of another faction's on it offers nothing."""
    w = _named(build_realm(0))
    other = world_q.claim_id(CHURCH, FIELD)
    w.propositions[other] = Proposition(id=other, mood=world_q.CLAIM_MOOD, subject=CHURCH, predicate="claim", value=FIELD, when=w.tick)
    w.add_tenure(Tenure("commit:other", MARCHER, other, "commit", since=w.tick))
    assert FIELD not in world_q.field_occasions(w, w.persons[MARCHER])
    mine = world_q.claim_id(CROWN, FIELD)
    w.propositions[mine] = Proposition(id=mine, mood=world_q.CLAIM_MOOD, subject=CROWN, predicate="claim", value=FIELD, when=w.tick)
    w.add_tenure(Tenure("commit:mine", MARCHER, mine, "commit", since=w.tick))
    assert FIELD not in world_q.field_occasions(w, w.persons[MARCHER]) and FIELD not in _formed(w, MARCHER, "march"), "a lord went to war over a claim, and nobody had declared one"
    _from_outside(monkeypatch)
    assert world_q.field_occasions(w, w.persons[MARCHER]).get(FIELD) == "claim"
    assert FIELD in _formed(w, MARCHER, "march")


def test_a_march_forms_on_a_held_claim_against_the_holder(monkeypatch):
    """game-state. The `claim` occasion's second arm: the Spymaster once sat in a seat anchored on the Church town (`revocation: holder_of_rung`) and a
    Church `seize_place` of the town closed it: he is offered `march` on it. CONTROL: the same seat closed by his own release offers nothing."""
    def lost(by_seizure):
        w = _named(_seated_field(build_realm(0)))
        seat = "off_cardinal_prudence"
        t = Tenure("hold:lost", MARCHER, seat, "hold", since=w.tick - 1)
        w.add_tenure(t)
        t.until = w.tick
        if by_seizure:
            a = w.acts.append(Act(id="sp0", actor="p_npc_004", verb="seize_place", payload={"subject": FIELD}, via="off_senior_inquisitor"))
        else:
            a = w.acts.append(Act(id="rl0", actor=MARCHER, verb="release", payload={"subject": seat}))
        w.log.append(Event("ev_lost", "rung.seized" if by_seizure else "tenure.closed", [apparatus_receipt(w, t.id, "write", "planted", "until")], [a.id], w.tick))
        return w

    w = lost(True)
    assert FIELD not in world_q.field_occasions(w, w.persons[MARCHER])
    _from_outside(monkeypatch)
    assert world_q.field_occasions(w, w.persons[MARCHER]).get(FIELD) == "claim"
    assert FIELD in _formed(w, MARCHER, "march")
    control = lost(False)
    assert FIELD not in world_q.field_occasions(control, control.persons[MARCHER])


@pytest.mark.usefixtures("covenant_at_success")      # B28.09: the instrument's drafting is drawn; this test is about the march under it
def test_a_march_forms_on_a_grievance_below_the_setting(monkeypatch):
    """game-state. A stance row against the person holding the Church town, below `march_grievance_regard` (shipped -5.0), offers `march` on it; at the
    control (`None`) it does not. A-103: the march then folded has no claim behind it and is not refused for want of one."""
    w = _named(build_realm(0))
    holder = world_q.governing_hold(w, FIELD).subject
    w.persons[MARCHER].stance = list(w.persons[MARCHER].stance) + [(holder, -5.0, 2.0)]
    assert FIELD not in world_q.field_occasions(w, w.persons[MARCHER]) and FIELD not in _formed(w, MARCHER, "march"), "a lord went to war over a quarrel, and nobody had declared one"
    _from_outside(monkeypatch)
    assert world_q.field_occasions(w, w.persons[MARCHER]).get(FIELD) == "grievance"
    assert FIELD in _formed(w, MARCHER, "march")
    w.fixtures = w.fixtures.sweep("march_grievance_regard", None)
    assert FIELD not in world_q.field_occasions(w, w.persons[MARCHER])
    _patch_field(monkeypatch, _won_outcomes()["conceded"])
    _weigh(w, world_q.mustered(w, FIELD, CHURCH), 10)     # soldiers on the walls: against men, people of name alone are no defence
    kinds = [e.kind for e in _fold_one(w, _march_act(MARCHER, FIELD, MARCHER_SEAT))]
    assert "march.refused" not in kinds and "field.won" in kinds, kinds


# ---- S-R04.c4.05 -----------------------------------------------------------------------------------------------------------------

@pytest.mark.usefixtures("covenant_at_success")      # B28.09: the instrument's drafting is drawn; this test is about the march under it
def test_the_beaten_side_withdraws_by_its_own_move(monkeypatch):
    """game-state. The Crown's marshal wins a field against two Hafenmark men in the Hafenmark town (the defender concedes). Neither is a man the
    marshal's seat may muster, so the fold leaves them on the field; each is offered his own `move` to a town his faction governs off the field
    (`withdrawals`), and folding it takes him off the field. CONTROLS: before the field, and after a field the defender won, no withdrawal is offered.
    THE FIELD is one of the two towns of T8 (v19 PROVINCES: `TOWN` is the only town of its territory, its neighbour being a place on its land), so there is a town to go to.
    EDGE: the Church beaten at its one town, whose only other ground is the territory around it (a march's alone to stand at), is offered none."""
    _patch_field(monkeypatch, _won_outcomes()["conceded"])
    w, guards = _defended(2, FIELD_TOWN)
    w.fixtures = w.fixtures.sweep("escape_ob", {"field": -99.0, "stormed": -99.0})     # WOUNDS: both get away; one taken would be the seat's prisoner and go nowhere
    assert all(world_q.withdrawals(w, w.persons[g]) == () for g in guards), "a withdrawal offered before any field"
    events = _fold_one(w, Act(id="m1", actor=ACTOR, verb="march", payload={"subject": FIELD_TOWN}, via=SEAT))
    _lap_end(w, events)
    assert "field.won" in [e.kind for e in events]
    checked = 0
    for g in guards:
        assert not may_muster(w, ACTOR, SEAT, g) and FIELD_TOWN in world_q.ancestry(w, world_q.place_of(w, g)), "the fold re-homed him"
        (dest,) = world_q.withdrawals(w, w.persons[g])
        assert FIELD_TOWN not in world_q.ancestry(w, dest) and world_q.holder_faction_of(w, dest) == HAFENMARK, dest
        assert dest in _formed(w, g, "move"), (g, dest)
        checked += 1
    assert checked == 2
    g = guards[0]
    (dest,) = world_q.withdrawals(w, w.persons[g])
    w.step, w.frozen = Step.RESOLVE, False
    move = w.acts.append(Act(id="mv1", actor=g, verb="move", payload={"to": dest}))
    d = SeasonDriver(w)
    kinds = [e.kind for e in d._fold(w, mint_token(w, WriteClass.ACTS), move, Resolution("Success", {}))]
    assert "travel.set_out" in kinds and FIELD_TOWN not in world_q.ancestry(w, world_q.place_of(w, g)), kinds
    assert [e.kind for e in roads_end(w, d)] == ["travel.moved"]
    assert FIELD_TOWN not in world_q.ancestry(w, world_q.place_of(w, g)) and dest in world_q.ancestry(w, world_q.place_of(w, g)), "he is still on the field"

    _patch_lost(monkeypatch)
    lost, guards = _defended(2, FIELD_TOWN)
    _lap_end(lost, _fold_one(lost, Act(id="m1", actor=ACTOR, verb="march", payload={"subject": FIELD_TOWN}, via=SEAT)))
    assert all(world_q.withdrawals(lost, lost.persons[g]) == () for g in guards), "a withdrawal offered after a field the defender won"

    church = _won(monkeypatch)
    assert all(world_q.withdrawals(church, church.persons[m]) == () for m in world_q.mustered(church, FIELD, CHURCH))

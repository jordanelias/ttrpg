"""WOUNDS (workplan v19; decisions A2 and C7): a wound is near death, badly hurt, hurt or sound.

A named person mends one step each whole season without a new hurt; near death they keep to their bed; a duel on agreed terms
leaves nobody near death and marks nobody; a lost field cuts no person of name by their troops' share, and each of the beaten
rolls once to get away, those who fail being held at a seat of the winner's side.
"""
from __future__ import annotations

from ..boot.realm import build_realm
from ..data.matrix import Step, WriteClass
from ..queries import world_q
from ..state.gate import seat_faction
from ._field_outcomes import field_outcome
from .test_march import _march_act
from ..harness import probes as P
from ..loop import effects_combat as C
from ..loop.driver import SeasonDriver, mint_token
from ..seam.contest import Resolution
from ..state.carriers import Act, confined

NEAR, BADLY, SOUND = 100, 500, 800      # the floors of `band_floors["body"]`
ACTOR, SEAT, TARGET = "p_npc_036", "off_royal_marshal", "set_s_036"
MARCHERS = ("p_npc_036", "p_npc_009", "p_npc_030")


def _season(w, d):
    d.matter(mint_token(w, WriteClass.MATTER), [])
    w.tick += 1


def test_a_named_person_mends_one_step_each_whole_season_without_a_new_hurt():
    w = P.tiny_world()
    w.fixtures = w.fixtures.sweep("illness_rate", 0.0).sweep("age_step", 0.0)
    d = SeasonDriver(w)
    p = w.persons["p_low"]
    w.tick = 3
    p.hurt(40, w.tick)                  # hurt in season 3
    w.tick = 4
    seen = []
    for _ in range(5):
        _season(w, d)
        seen.append(p.body)
    assert seen == [40, NEAR, BADLY, SOUND, p.body_ceiling], seen       # season 4's pass: season 3 was not whole; then one step a season


def _near_death_world():
    w = P.tiny_world()
    w.persons["p_low"].hurt(NEAR - 1, 0)
    return w


def test_near_death_a_person_is_kept_and_a_crowd_is_not():
    w = _near_death_world()
    floors = w.fixtures.get("band_floors")["body"]
    assert confined(w.persons["p_low"], floors)
    w.persons["p_low"].weight = 40
    assert not confined(w.persons["p_low"], floors)


def _accept(terms, body_left):
    w = P.tiny_world()
    d = SeasonDriver(w)
    w.step, w.frozen = Step.ENCOUNTER, True
    who = dict(available=True, felled=False, wounds=3, max_wounds=3, health_full=100, health_remaining=body_left)
    res = Resolution("Wounded", dict(wound_state={"p_low": who, "p_mid": who}, terms=terms, shape=None))
    act = Act(id="a1", actor="p_low", verb="accept", payload={"to": "p_mid", "subject": None})
    C._eff_kill(w, act, res).apply()
    return w.persons["p_mid"], w


def test_a_duel_on_agreed_terms_leaves_nobody_near_death_or_marked():
    p, w = _accept("yield", 1)
    assert p.body == NEAR and p.body_ceiling == w.fixtures.get("condition_scale"), (p.body, p.body_ceiling)


def test_a_fight_to_the_death_marks_once():
    w = P.tiny_world()
    states = {"p_mid": dict(wounds=3, max_wounds=3)}
    w.fixtures = w.fixtures.sweep("body_mark_model", "deepest_gate")
    first = C._marks(w, {"p_mid": 10}, states)
    assert first == {"p_mid": SOUND - 1}
    w.persons["p_mid"].body_ceiling = first["p_mid"]
    assert C._marks(w, {"p_mid": 10}, states) == {}


def test_a_lost_field_cuts_no_named_person_and_holds_those_who_fail_to_get_away_at_the_winners_seat():
    w = build_realm(1)
    attackers = list(MARCHERS)
    defenders = [p for p in world_q.mustered(w, TARGET, "fac_church_of_solmund") if not w.persons[p].is_cohort]
    assert len(defenders) >= 3, defenders                                   # by hand: a lost battle with people of name on the losing side
    w.persons[attackers[1]].weight = 5                                      # troops march with them: a squad of persons alone is cut by its own fighting
    named = [p for p in attackers if not w.persons[p].is_cohort]
    bodies = {p: w.persons[p].body for p in attackers + defenders}
    w.step, w.frozen = Step.ENCOUNTER, True
    res = Resolution(C.WON, dict(parties=dict(claimants=attackers, subject_members=defenders, fielded=(None, None)),
                                 result=field_outcome(0.9, 0.3, defender_out=True)))
    events = SeasonDriver(w)._fold(w, mint_token(w, WriteClass.ACTS), _march_act(ACTOR, TARGET, SEAT), res)     # the real gate
    assert "person.taken" in [e.kind for e in events] and "person.captured" not in [e.kind for e in events], [e.kind for e in events]
    held = {t.subject: t.object for t in w.tenures if t.kind == "detain" and t.live}
    assert held and set(held) < set(defenders), (held, defenders)           # some are taken, not all
    assert {seat_faction(w, o) for o in held.values()} == {seat_faction(w, SEAT)}, held        # the winner's side, never an enemy court
    holders = {o: world_q.hold_force(w, o).subject for o in held.values()}
    assert all(world_q.place_of(w, p) == world_q.place_of(w, holders[o]) for p, o in held.items()), "a prisoner is brought to the holder of the seat"
    assert all(w.persons[p].body == bodies[p] for p in named), "no person of name on the winning side is harmed"
    floors = sorted(w.fixtures.get("band_floors")["body"].values(), reverse=True)
    for p in defenders:                                                     # away unhurt, or one step worse; never cut by the troops' share
        step = next((f for f in floors if f <= bodies[p]), None)
        assert w.persons[p].body in (bodies[p], step - 1), (p, bodies[p], w.persons[p].body)


def test_what_was_chosen_before_the_hurt_is_not_done_after_it():
    w = _near_death_world()
    d = SeasonDriver(w)
    w.step = Step.RESOLVE
    out = d.resolve(mint_token(w, WriteClass.ACTS), [Act(id="f1", actor="p_low", verb="fight", payload={"subject": "p_mid"})], 1)
    assert [e.kind for e in out] == ["act.ineligible"], [e.kind for e in out]


def test_from_a_sick_bed_one_speaks_and_orders_and_does_nothing_that_takes_a_body():
    w = _near_death_world()
    d = SeasonDriver(w)
    w.step = Step.RESOLVE
    acts = [Act(id=f"s_{v}", actor="p_low", verb=v, payload={"subject": "p_mid"}) for v in ("surveil", "train", "tell")]
    out = d.resolve(mint_token(w, WriteClass.ACTS), acts, 1)
    refused = {d.act_of[e.id].verb for e in out if e.kind == "act.ineligible"}
    assert refused == {"surveil", "train"}, (refused, [e.kind for e in out])

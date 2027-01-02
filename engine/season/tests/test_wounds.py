"""WOUNDS (workplan v19; decisions A2 and C7): a wound is near death, badly hurt, hurt or sound.

A named person mends one step each whole season without a new hurt; near death they keep to their bed; a duel on agreed terms
leaves nobody near death and marks nobody; a lost field cuts no person of name by their troops' share, and each of the beaten
rolls once to get away, those who fail being held at a seat of the winner's side.
"""
from __future__ import annotations

from ..boot.realm import build_realm
from ..data.matrix import Step, WriteClass
from ..queries import person_q, world_q
from ..state.gate import seat_faction
from ._field_outcomes import field_outcome
from .test_march import _march_act
from ..harness import probes as P
from ..loop import effects_combat as C
from ..loop.driver import SeasonDriver, mint_token
from ..seam.contest import Resolution
from ..seam.wrappers import combat
from ..state.carriers import Act, Proposition, Tenure, confined
from ..state.gate import PLOT_MOOD, PLOT_PREDICATE, sworn_to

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


# ED-FA-0129: THE THREE RULERS ARE LARGELY IMMUNE TO DEATH (`world_q.ruler_spared`).
RULERS = ("p_npc_020", "p_npc_050", "p_npc_052")      # who leads the three houses as the realm is built: the rule reads the seats, this only names them for the reading


def test_the_three_rulers_are_covered_by_rule_and_after_eight_seasons_only_from_a_hand_with_no_cause_on_record():
    """For eight seasons the three are spared anything and nobody else is, the Confessor included; after, a death at another's hand only, and an old plot with one of their household in it ends that."""
    w = build_realm(0)
    w.fixtures = w.fixtures.sweep("ruler_mortal_share", 0.0)
    who = lambda by_hand: tuple(p for p in sorted(w.persons) if world_q.ruler_spared(w, p, by_hand))
    assert who(False) == who(True) == RULERS
    w.tick = w.fixtures.get("ruler_safe_seasons")
    assert who(True) == (*RULERS, "p_npc_070") and who(False) == ()      # any house now, the Löwenritter's head with them
    king = RULERS[0]
    assert all(world_q.target_seat(w, p) is not None for p in RULERS)      # or no plot could ever be a cause
    seat = world_q.target_seat(w, king)
    home = world_q.residence_of(w)
    mine = next(p for p, r in sorted(home.items()) if p != king and r == home[king])
    outsider = next(p for p, q in sorted(w.persons.items()) if not q.is_cohort and home.get(p) != home[king] and p not in person_q.kin_known(w.persons[king]) and p not in RULERS)
    late = w.fixtures.get("ruler_plot_seasons")
    for n, (member, age, spared) in enumerate(((outsider, late, True), (mine, 1, True), (mine, late, False))):      # strangers' plot, one too fresh, one that counts
        pid = f"plot:t{n}"
        w.propositions[pid] = Proposition(pid, PLOT_MOOD, king, f"{PLOT_PREDICATE}:{seat}", None, w.tick - age)
        w.add_tenure(Tenure(f"t_plot_{n}", member, pid, "commit", since=w.tick - age))
        assert world_q.ruler_spared(w, king, True) is spared, (member, age)


def test_a_ruler_dealt_a_killing_blow_lives_and_the_odds_believed_are_not_touched():
    """The same killing fights (`mortal_wound_ob` out of reach: every felled party dies) with the immunity and without. CONTROL: the other party dies either way, and the estimate an attacker reads is
    the same number with the immunity as without it."""
    w = build_realm(0)
    w.fixtures = w.fixtures.sweep("mortal_wound_ob", {c: 99.0 for c in w.fixtures.get("mortal_wound_ob")})
    king, other = RULERS[0], "p_npc_070"      # who fells the King to death in about a third of these fights
    dealt = {}
    for share in (0.0, 1.0):
        w.fixtures = w.fixtures.sweep("ruler_mortal_share", share)
        seen = {king: set(), other: set()}
        for seed in range(60):
            w.world_seed = seed
            got = combat.resolve(w, [king, other], [], "the body", verb="fight")
            for pid, band in got.get("mortal", {}).items():
                seen[pid].add(band)
                assert got["wound_state"][pid]["felled"] is (band == "fail"), (share, seed, pid)      # `felled` is the field that kills
        dealt[share] = (seen, combat.fight_estimate(w, other, None, king, "fight"))
    (kept, odds_kept), (taken, odds_taken) = dealt[0.0], dealt[1.0]
    assert "fail" in taken[king] and "fail" not in kept[king], (taken, kept)
    assert "fail" in taken[other] and "fail" in kept[other]
    assert odds_kept == odds_taken


def test_an_illness_that_kills_the_weakened_lays_a_ruler_low_and_takes_the_others():
    w = build_realm(0)
    w.fixtures = w.fixtures.sweep("ruler_mortal_share", 0.0)
    w.fixtures = w.fixtures.sweep("illness_rate", 1.0)
    w.fixtures = w.fixtures.sweep("mortal_wound_ob", {c: 99.0 for c in w.fixtures.get("mortal_wound_ob")})
    named = [p for p, q in w.persons.items() if not q.is_cohort]
    for pid in named:
        w.persons[pid].body = 300      # weakened, and still so after the season's mending
    d = SeasonDriver(w)
    d.matter(mint_token(w, WriteClass.MATTER), [])
    assert all(p in w.persons and w.persons[p].body < 300 for p in RULERS) and any(p not in w.persons for p in named), [p for p in named if p not in w.persons][:5]

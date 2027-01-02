"""v9 IN-34 -- FORCE-BODIES: ageing and illness through the bodies motion (#457 D2). R04.c2d: natural death SHIPS ON (B37.10; `illness_rate` 0.04, `age_step` 0.001) and a strike is a graded roll (`bodies.spell`), so every arm below builds through `_build`, which sets the rates to the control (0) and sweeps the arm it asks about; the "SHIPPED DARK" lines below are the history of IN-34.

#457 D2, answered [medium; Jordan to correct]: ageing and illness are in scope, a HAZARD READER only,
rates swept. What the position built, each asked of the real builder, the real MATTER barrier and the
real Queries:
  * ONE FIELD, `Person.born` (`state/carriers.py`), defaulting to `-age_at_build`; age is READ OFF THE
    CLOCK (`world_q.age_of`), never stored; its two readers are `age_of` and, through it,
    `world_q.body_hazard` (ID-13);
  * THE HAZARD AS ITS READER, `world_q.body_hazard`: `illness_rate + age_step * age`, capped at 1,
    none for a cohort;
  * ONE BODIES WRITE AT MATTER (`loop/matter.py`'s bodies pass): a keyed draw per living person, and a
    hit is `(Person, exists)` through `World.remove_person`, emitting `person.died` chained to that
    person's own prior emission.
SHIPPED DARK: `age_step` and `illness_rate` ship at 0 and `age_at_build` at 0. NONE of the three is
chosen here -- they are Jordan's (#457 D2's gate) -- so every arm below is a TEST arm, swept, ruling
nothing.

THE FALSIFIERS, each with the failure it would show:
  * CONTROL (event level): lives in `test_season_weather.py` (`BASE_EVENTS`, beside the hash pins it
    proves a schema move for): at the shipped rates the ordered (kind, id) sequence of `_build(0)`'s
    log after one season and after two EQUALS the pre-IN-34 base's. A hazard that fired at step 0
    changes the sequence;
  * SECOND FALSIFIER, stated as what the tree delivers: a seat-holder's death by age deposits CLAIMS
    NAMING THE DEAD HOLDER on the persons at his place and none on persons out of reach, and the same
    arm at step 0 deposits none. It does NOT claim vacancy claims about the OFFICE or the closed
    HOLD: those are H-206's NOT DONE (`claim_subjects` does not expand a departed person's holds);
  * READER (ID-13): two individuals at one arm, one old and one new -- the old one dies and the new one
    lives, so `born` is read; an `age_of` that ignored it kills nobody;
  * CHAIN: a `person.died` at MATTER cites the person's own prior `person.died` when there is one.
"""

from __future__ import annotations

import dataclasses
import math

import pytest

from ..data import tensions
from ..data.matrix import Step, WriteClass
from ..data.fixtures import DEFAULT_FIXTURES
from ..data.rosters import ADMIT_ACT
from ..harness import populated as POP
from ..harness import scarce
from ..boot.realm import build_realm
from ..harness import probes as P
from ..loop import census
from ..loop.driver import SeasonDriver, mint_token
from ..queries import world_q
from ..state.attribution import causing_act
from ..state.carriers import Act, Person, Rung, Site, Tenure
from ..state.ids import ROOT
from ..state.world import World
from ._scar_helpers import wounded

# TEST ARMS, not game values: nothing here is the number the game ships (those are Jordan's). Each is
# chosen so the test can reach a certainty or a visible fraction, nothing more.
# [JUSTIFIED: test arms -- an `age_step` where a person is certain to die within a century of seasons, and one where a few seasons of age do it]
AGE_ARMS = (0.01, 0.25)
# [JUSTIFIED: test arms -- an age-free chance a draw misses about half the time, and certainty]
ILL_ARMS = (0.5, 1.0)


def _build(*args, **kwargs):
    """`build_realm` with the spell's two rates at the CONTROL (0): R04.c2d B37.10 ships natural death on, and each test below sweeps the arm it asks about."""
    w = build_realm(*args, **kwargs)
    w.fixtures = w.fixtures.sweep("illness_rate", 0.0).sweep("age_step", 0.0)
    return w


def _matter(w):
    """MATTER alone, through the real barrier and a real MATTER token (the `24f` tests' helper)."""
    d = SeasonDriver(w)
    w.step = Step.MATTER
    return d.matter(mint_token(w, WriteClass.MATTER), [])


def _individuals(w) -> list:
    return sorted(pid for pid, p in w.persons.items() if not p.is_cohort)


def _seats(w) -> list:
    """`(holder, office)` for every live `hold` on an Office, sorted."""
    return sorted((t.subject, t.object) for t in w.tenures
                  if t.kind == "hold" and t.live and t.object in w.offices)


def _died(evs) -> list:
    return [c.subject for e in evs if e.kind == "person.died" for c in e.changes]


def _age_to_certain(w, pid, arm):
    """Age `pid` to a hazard of exactly 1 at `age_step = arm` -- a season past where it reaches 1, so
    float rounding cannot leave it short. Only `born` moves; the world's own rates are left as they are."""
    w.persons[pid].born = w.tick - (math.ceil(1 / arm) + 1)
    fixtures = w.fixtures
    w.fixtures = fixtures.sweep("age_step", arm).sweep("age_onset", 0)
    try:
        assert world_q.body_hazard(w, pid) == 1.0
    finally:
        w.fixtures = fixtures


def _young(w):
    """R04.c2d B37.08: every person is built `age_at_build` old, so a test about ONE old person makes the rest newborn first."""
    for p in w.persons.values():
        p.born = w.tick


def _lethal(w, pids=None):
    """R04.c2d B37.04: A STRIKE KILLS ONLY ON A FAILING ROLL OF A BODY UNDER THE TOP FLOOR, so a test that wants a death pins the spell's roll to Failure
    (`mortal_wound_ob["spell"]` 99, a test arm) and puts the bodies it wants killed below the top floor (100)."""
    w.fixtures = w.fixtures.sweep("mortal_wound_ob", {**w.fixtures.get("mortal_wound_ob"), "spell": 99.0})
    for pid in (_individuals(w) if pids is None else pids):
        w.persons[pid].body = 100


def _realm_with_an_old_holder(arm, seed=0, **build):
    """`_build(seed, **build)` with its first seat-holder who has company (found by the realm, not named) aged
    to certain death at `age_step = arm`; the world's `age_step` is left at the shipped control."""
    w = _build(seed, **build)
    _young(w)
    seats = _seats(w)
    assert seats, "nobody is seated on the realm; the falsifier is vacuous"
    home = world_q.home_of(w)
    holder, office = next((h, o) for h, o in seats
                          if sum(1 for p in w.persons if p != h and home.get(p) == home.get(h)) >= 2)
    _age_to_certain(w, holder, arm)
    return w, holder, office, home.get(holder), home


def test_in34_age_is_read_off_the_clock_and_the_hazard_is_a_query_over_it():
    """No write ages anyone: advancing `tick` alone moves `age_of`, and `body_hazard` is the declared
    sum over it. A cohort has no hazard; a rate outside [0, 1] refuses."""
    w = P.tiny_world()
    w.fixtures = w.fixtures.sweep("illness_rate", 0.0).sweep("age_step", 0.0)      # the control: the shipped rates are on (B37.10)
    assert w.persons, "the fixture holds nobody; nothing below observes anything"
    pid = sorted(w.persons)[0]
    p = w.persons[pid]
    assert p.born == -P.DEFAULT_FIXTURES.get("age_at_build"), "`born` is not the declared default"
    p.born = -3
    w.tick = 2
    assert world_q.age_of(w, pid) == 5
    assert world_q.body_hazard(w, pid) == 0.0, "the shipped rates read a hazard"
    age_step, ill = AGE_ARMS[0], ILL_ARMS[0]
    w.fixtures = w.fixtures.sweep("age_step", age_step).sweep("age_onset", 0).sweep("illness_rate", ill)
    assert world_q.body_hazard(w, pid) == ill + age_step * 5
    w.tick = 3
    assert world_q.body_hazard(w, pid) == ill + age_step * 6, (
        "the hazard did not move with the clock -- age is being stored, not read")
    p.weight = 2
    assert world_q.body_hazard(w, pid) == 0.0, "a cohort read an individual's hazard"
    for bad in (-0.1, 1.5, float("nan")):
        w.fixtures = w.fixtures.sweep("age_step", bad).sweep("age_onset", 0)
        with pytest.raises(ValueError):
            world_q.body_hazard(w, pid)


def test_in34_a_person_minted_at_census_is_age_at_build_old_when_minted():
    """`loop/census.py::_individuate` mints from the `Person` defaults, whose `born` is `-age_at_build`
    -- age `age_at_build` at tick 0 and older by every season since. The mint passes its own `born`."""
    w = _build(0)
    at = sorted(r for r, x in w.rungs.items() if x.kind == "settlement")[0]
    w.fixtures = w.fixtures.sweep("age_at_build", 7)
    w.tick = 3
    census._individuate(w, "p_minted_probe", at)
    assert world_q.age_of(w, "p_minted_probe") == 7, (
        "a person minted at tick 3 is not `age_at_build` old: the mint took the bare default")


def test_in34_control_at_the_shipped_rates_nobody_dies_however_old():
    """THE CONTROL AT MATTER: the realm with every individual a thousand years old, at the shipped
    rates, runs the same MATTER barrier as the untouched realm -- the same events, in the same order --
    and loses nobody. A hazard that fired at step 0 would kill every one of them here."""
    base = _build(0)
    old = _build(0)
    people = _individuals(old)
    assert len(people) >= 10, "the realm seats too few individuals for the control to observe anything"
    for pid in people:
        old.persons[pid].born = -4000
    assert old.fixtures.get("age_step") == 0 and old.fixtures.get("illness_rate") == 0
    stocked = {r.id for r in old.rungs.values() if r.kind == world_q.HUNGER_KIND and (r.stores or {}).get("grain")}
    want = [(e.kind, e.id) for e in _matter(base)]
    events = list(_matter(old))
    got = [(e.kind, e.id) for e in events]
    # WHAT THE FLOOR OBSERVES: that MATTER ran over the realm (stores, weights and bodies across its towns), so `got == want` compares a barrier that did something and not two near-empty lists.
    # FIXTURE EDIT, NAMED (v19 MATERIALS): 100 before the mining towns lost their producing Sites (93 events at the change).
    # v19 PROVINCES: seventeen of the settlements are places that keep no store, their yield going to their town's (62 events at the change, 94 before), so the count is
    # stated with its cover: MATTER reported the store of every town that had food in one.
    assert len(want) >= 53, f"MATTER emitted {len(want)} events on the realm; the comparison is thin"
    reported = {c.subject for e in events if e.kind == "stores.changed" for c in e.changes}
    assert len(stocked) == 15 and stocked <= reported, sorted(stocked - reported)
    assert got == want, "the shipped rates moved MATTER's output"
    assert set(old.persons) == set(base.persons)
    assert not [e for e in got if e[0] == "person.died"]


@pytest.mark.parametrize("arm", AGE_ARMS[1:])    # `AGE_ARMS[0]` sets the same hazard (1.0) for the holder
def test_in34_a_seat_holders_death_by_age_deposits_claims_naming_him_where_he_stood(arm):
    """THE SECOND FALSIFIER, as the tree delivers it (H-206's holder half): one seat-holder is made
    exactly old enough that the hazard is 1, one FULL season runs on the built realm.
      * MATTER writes `person.died` for him alone, chained to ROOT (no prior), placed where he stood;
      * the persons at his place hold claims `person.died` naming him (floor >= 1 such persons);
      * of the persons elsewhere, his kin alone hold a claim of his death, being told of it (v19 AFTERMATH: `epistemic.py`; floor >= 1 kinless person checked);
      * whoever may fill a seat he left has heard that it closed (v19 JOINING).
    The step-0 reading is `test_in34_control_at_the_shipped_rates_nobody_dies_however_old`. NOT CLAIMED: vacancy claims about his OFFICE or the closed
    HOLD -- H-206's NOT DONE, a different fan-out. The holder is the first seat-holder with company,
    found by the realm and not named."""
    def named(w, holder, who, only=None):
        return {p: [c for c in w.persons[p].ledger if c.subject == holder
                    and (only is None or c.predicate == only)] for p in who if p in w.persons}

    # Seed 0: whether anyone in the room marks the death is their own chance; of the five there, two do at seed 0, one at 3 and none at 1 or 2 in the season as it is now played
    w, holder, office, place, home = _realm_with_an_old_holder(arm, seed=0)
    _lethal(w, [holder])
    # v11 CR-81: the realm starts with acquaintances, so a co-member away from his place holds a BUILD-TIME `exists:Person`
    # claim naming him (`populated.seed_acquaintances`). That claim is no news of the death; the reach asserted below is
    # what the SEASON deposited, so the claims held at build are set aside (`acquaintances=False` reads 0 of them).
    at_build = {c.id for p in w.persons.values() for c in p.ledger}
    seats = {t.object for t in w.tenures if t.kind == "hold" and t.live and t.subject == holder and t.object in w.offices}
    w.fixtures = w.fixtures.sweep("age_step", arm).sweep("age_onset", 0)
    here = {p for p in w.persons if p != holder and home.get(p) == place}
    away = {p for p in w.persons if p != holder and home.get(p) != place}
    kin = {t.subject for t in w.tenures if t.kind == "kin" and t.live and t.object == holder} & away      # ED-FA-0163 gave the holder a brother or sister in another town
    assert len(here) >= 1 and len(away - kin) >= 1
    assert world_q.body_hazard(w, holder) == 1.0
    others_hazard = [world_q.body_hazard(w, p) for p in w.persons if p != holder]
    assert not any(others_hazard), "someone else is old enough to die; the arm is not about one holder"

    POP.run(seasons=1, seed=0, w=w)

    died = [e for e in w.log if e.kind == "person.died" and any(c.subject == holder for c in e.changes)]
    assert len(died) == 1, f"{len(died)} `person.died` events name the holder"
    (fall,) = [e for e in w.log if e.id in died[0].causes]
    assert fall.kind == "body.changed" and causing_act(w, died[0]) is None, "the death cites the body write that carries the spell's terms"
    assert {o.predicate for o in fall.observed} == {"spell:season", "spell:want", "spell:age"}
    assert holder not in w.persons
    on_here = {p: cs for p, cs in named(w, holder, here, "person.died").items() if cs}
    assert len(on_here) >= 1, (
        f"no one at {place} holds a `person.died` claim naming the dead holder: the death reached "
        "nobody (H-206 not holding)")
    # R04.c2d B37.04: the DEATH's reach is what is asserted; the spell's own `body.changed` is news that travels (a `told_by` claim reached a cohort elsewhere).
    # `c.doer != p` (B11 lane A): an away man who tried an act on the dead holder reads `exists:Person` 0 off his OWN refusal, which is no news of the death reaching him; dropping the filter reds arm 0.25 (re-run at the B01 close).
    on_away = {p: [c for c in cs if c.id not in at_build and c.doer != p] for p, cs in named(w, holder, away, "person.died").items()}
    on_away = {p: cs for p, cs in on_away.items() if cs}
    assert set(on_away) == kin, f"out of reach, {sorted(on_away)} hold a claim naming him and his kin are {sorted(kin)}"
    may_appoint = {(t.subject, seat) for seat in seats for t in w.tenures
                   if t.kind == "hold" and t.live and ADMIT_ACT in t.granted_acts and t.subject in w.persons and world_q.may_fill(w, t.subject, t.object, w.offices[seat])}
    assert any(c.subject == seat and c.predicate == "tenure.closed" for p, seat in may_appoint for c in w.persons[p].ledger), "nobody who may fill a seat he left has heard it closed"
    assert world_q.event_place(w, died[0]) == place, "the death is not placed where he stood"


@pytest.mark.parametrize("arm", AGE_ARMS[1:])    # `AGE_ARMS[0]` sets the same hazard (1.0) for the holder
def test_in34_a_seat_holder_old_enough_dies_at_matter_and_his_seat_falls_vacant(arm):
    """THE CASCADE, at each live `age_step` arm, on the BUILT realm: MATTER kills the one old
    seat-holder and only him, once, and the death goes through the one cascade -- his `hold` closes, so
    the office has no live holder. A write that removed the person without the cascade leaves the seat
    held by a dead man."""
    w = _build(0)
    _young(w)
    w.fixtures = w.fixtures.sweep("age_step", arm).sweep("age_onset", 0)
    seats = _seats(w)
    assert seats, "nobody is seated on the realm; the falsifier is vacuous"
    holder, office = seats[0]
    (hold,) = [t for t in w.tenures if t.kind == "hold" and t.live
               and t.subject == holder and t.object == office]
    assert world_q.body_hazard(w, holder) == 0.0
    _age_to_certain(w, holder, arm)
    _lethal(w, [holder])
    others = set(w.persons) - {holder}

    evs = _matter(w)

    assert _died(evs) == [holder], f"the deaths at arm {arm} are {_died(evs)}, not the one holder"
    assert holder not in w.persons and others <= set(w.persons)
    assert not [h for h, o in _seats(w) if o == office], f"{office} is still held after its holder died"
    # THE EDGE ITSELF, NOT THE VIEW: `w.tenures` reads the living's own lists, so a death that only
    # popped the person would drop the seat from the view while the `hold` stayed open.
    assert not hold.live and hold.until == w.tick, (
        f"{hold.id} is still open after its holder died -- the death skipped the cascade")


def test_in34_born_has_a_reader_the_older_person_dies_and_the_younger_lives():
    """ID-13: no field without a reader. Two individuals at one `age_step` arm; only `born` differs.
    The old one is certain to die, the new one has no hazard. An `age_of` that ignored `born` (the
    field dead) gives both the same hazard, so either both live or both die -- red."""
    w = _build(0)
    old, new = _individuals(w)[:2]
    arm = AGE_ARMS[1]
    w.fixtures = w.fixtures.sweep("age_step", arm).sweep("age_onset", 0)
    w.persons[old].born = w.tick - 10
    w.persons[new].born = w.tick
    _lethal(w, [old])
    assert world_q.body_hazard(w, old) == 1.0 and world_q.body_hazard(w, new) == 0.0
    assert _died(_matter(w)) == [old]
    assert new in w.persons


def test_in34_a_second_person_died_at_matter_cites_the_first_it_chains_to():
    """`_die` chains `person.died` to ITS OWN PRIOR EMISSION (`last_emission_of`) where its caller names no cause: an id that died, was
    individuated again (`census._individuate`) and died again cites its first death, not ROOT. The first death has no antecedent and cites ROOT."""
    from ..loop.matter import _die
    w = _build(0)
    pid = _individuals(w)[0]
    w.step = Step.MATTER
    _die(w, mint_token(w, WriteClass.MATTER), pid)
    first = [e for e in w.log if e.kind == "person.died" and any(c.subject == pid for c in e.changes)]
    assert len(first) == 1 and first[0].causes == [ROOT]
    at = sorted(r for r, x in w.rungs.items() if x.kind == "settlement")[0]
    w.tick += 1
    census._individuate(w, pid, at)
    assert pid in w.persons
    _die(w, mint_token(w, WriteClass.MATTER), pid)
    second = [e for e in w.log if e.kind == "person.died" and any(c.subject == pid for c in e.changes)][1:]
    assert len(second) == 1
    assert second[0].causes == [first[0].id], (
        f"the second death cites {second[0].causes}, not its own prior emission {first[0].id}")


def test_in34_at_certain_illness_every_individual_dies_no_cohort_does_and_it_is_keyed():
    """THE EXTREME: `illness_rate` 1 is a chance every individual meets. Each dies exactly once and
    no cohort dies (a population's bound is E-1's, not this hazard). The same seed twice gives the
    same deaths, at an arm a draw can miss. In the first eight seasons the leaders of the three houses
    are all but never taken by it (ED-FA-0129, `world_q.ruler_spared`); past the eighth, in the same world,
    illness reaches them as anyone."""
    def run(rate, tick=0):
        w = _build(0)
        w.tick = tick
        w.fixtures = w.fixtures.sweep("illness_rate", rate)
        _lethal(w)
        people = _individuals(w)
        return people, _died(_matter(w)), w

    people, dead, w = run(1.0)
    rulers = {"p_npc_020", "p_npc_050", "p_npc_052"}      # who leads Valorsmark, Hafenmark and Varfell as the realm is built
    assert people and rulers <= set(people) and sorted(dead) == sorted(set(people) - rulers) and len(dead) == len(set(dead)), (
        f"{len(people)} individuals, {len(dead)} deaths at certain illness")
    assert {pid for pid, p in w.persons.items() if not p.is_cohort} == rulers, "a cohort died, or one lived"
    assert any(p.is_cohort for p in w.persons.values())
    later, all_dead, w_later = run(1.0, tick=w.fixtures.get("ruler_safe_seasons"))
    assert rulers <= set(later) and sorted(all_dead) == later and len(all_dead) == len(set(all_dead)), (
        f"{len(later)} individuals, {len(all_dead)} deaths at certain illness past the eighth season")
    assert w_later.persons and all(p.is_cohort for p in w_later.persons.values()), "a cohort died, or one lived"
    arm = ILL_ARMS[0]
    people, once, _w = run(arm)
    assert 0 < len(once) < len(people), f"{len(once)} of {len(people)} died at {arm}; no draw is observed"
    assert run(arm)[1] == once, "the same seed gave two sets of deaths"


def test_in34_one_persons_missing_draw_moves_nobody_elses_the_draws_are_keyed_not_a_shared_stream():
    """THE FALSIFIER FOR "ONE KEYED DRAW PER PERSON, NO OTHER STREAM MOVES". Every individual has a
    hazard of one half at `age_step` 0.05 and age ten, so the draws are live. The same one-season arm
    is run twice; the second time ONE individual is aged 0 (`born = w.tick`, hazard 0), so no draw is
    taken for him. The deaths must equal the base deaths minus him. A pass that consumed one shared
    stream in sorted-pid order would hand every later person the draw of the one before, and the sets
    would differ. He is chosen so that a death in the base sorts after him -- the one the shift reaches."""
    def run(skip):
        w = _build(0)
        w.fixtures = w.fixtures.sweep("age_step", 0.05).sweep("age_onset", 0)
        _lethal(w)
        for pid in _individuals(w):
            w.persons[pid].born = w.tick - 10
        if skip is not None:
            w.persons[skip].born = w.tick
            assert world_q.body_hazard(w, skip) == 0.0
        return _individuals(w), _died(_matter(w))

    people, base = run(None)
    assert 0 < len(base) < len(people), f"{len(base)} of {len(people)} died; the draws are not observed"
    after_him = [p for p in people if any(d > p for d in base)]
    assert after_him, "no death in the base arm sorts after any individual; the shift cannot be seen"
    skipped = after_him[0]
    _people, without = run(skipped)
    assert without == [d for d in base if d != skipped], (
        f"skipping {skipped}'s draw moved other people's: base {base}, without {without}")


# -- v10 REM-52 (B10-05): H-129's `body.changed` half, reachable the day `body_step` ships off 0 -----------

TOWN_129, HIT, HURT = "set_h129", "p_h129_hit", "p_h129_hurt"


def _two_cohorts_in_a_dearth() -> World:
    """realm > territory > settlement holding NOTHING with no Site (no yield), and two cohorts housed there,
    so each is short by its whole want at the first MATTER barrier. Fixtures are the SHIPPED ones."""
    w = World(0)
    for rid, kind in (("r_realm", "realm"), ("terr_h129", "territory"), (TOWN_129, "settlement")):
        w.rungs[rid] = Rung(rid, kind)
    w.add_tenure(Tenure("t_in_0", "terr_h129", "r_realm", "contain", 0))
    w.add_tenure(Tenure("t_in_1", TOWN_129, "terr_h129", "contain", 0))
    for pid in (HIT, HURT):
        w.persons[pid] = Person(pid, pid, weight=2)
        w.rungs[pid] = Rung(pid, "person")
        w.add_tenure(Tenure(f"t_{pid}_in", pid, TOWN_129, "contain", 0))
        w.add_tenure(Tenure(f"t_{pid}_home", pid, TOWN_129, world_q.RESIDE_KIND, 0))
    return w


def test_h129_a_wounded_then_starved_person_chains_to_the_wound_that_wrote_him_and_the_wounder_does_not():
    """H-129, THE `body.changed` HALF (REM-52 passes `written=True` at the bodies pass of `matter`, in the
    same commit that ships `body_step` off 0). The fold's `body.changed` for a wound is caused by the ACT, so
    it ANCHORS on the wounder (tier 1) and `last_emission_of("body.changed", pid)` by anchor answered for
    the wrong person: the victim's own later starvation write chained to `[ROOT]` (the wound that wrote his
    body was missed), and the WOUNDER's starvation write chained to the wound he had inflicted on somebody
    else. Both ends are asserted at the SHIPPED step: a `fight` folded between two STAGED cohorts (their weights
    are 1 around the fold, since CP-T03-01 refuses a cohort party; the wound is staged, not one `fight` could
    deal them), then the real MATTER barrier:
      * `HURT` (wounded by `HIT`, then starved) chains to the wound Event that wrote HIS body;
      * `HIT` (the wounder, starved, never wounded) chains to `[ROOT]`, not to the wound he dealt.
    MUTATION, run at REM-52 (`written=True` taken back off the read in `loop/matter.py`): both assertions
    red -- `HURT` cites `[ROOT]`, `HIT` cites the wound -- and with it on, both pass."""
    w = _two_cohorts_in_a_dearth()
    assert w.fixtures.get("body_step") > 0, "this test reads the SHIPPED live arm; the control would be vacuous"
    act = Act(id="h129_wound", actor=HIT, verb="fight", payload={"subject": HURT})
    w.step = Step.RESOLVE
    # v10 CP-T03-01: a cohort is never a party to a `fight` (the `individual` conjunct), and only cohorts starve. The
    # wound is what this test needs, not the pair's eligibility: they are individuals for the fold and cohorts again
    # for the barrier. The test is about which Event the barrier's write chains to.
    for pid in (HIT, HURT):
        w.persons[pid].weight = 1
    evs = SeasonDriver(w)._fold(w, mint_token(w, WriteClass.ACTS), act, wounded(HURT, full=10, left=5, actor=HIT))
    for pid in (HIT, HURT):
        w.persons[pid].weight = 2
    for ev in evs:                      # the fold returns the Events; the barrier logs them
        w.log.append(ev)
    (wound,) = [e for e in evs if e.kind == "body.changed" and any(c.subject == HURT for c in e.changes)]
    assert causing_act(w, wound) is not None and wound.causes[0] == act.id, "fixture: the wound is not act-caused"
    assert w.persons[HURT].body < w.fixtures.get("condition_scale") and w.persons[HIT].body == (
        w.fixtures.get("condition_scale")), "fixture: the wound did not land on the victim alone"
    assert w.last_emission_of("body.changed", HURT) is None, "fixture: the anchor read already finds the wound"
    assert w.last_emission_of("body.changed", HURT, written=True) == wound.id

    w.tick += 1
    starved = [e for e in _matter(w) if e.kind == "body.changed"]
    mine = {pid: [e for e in starved if any(c.subject == pid for c in e.changes)] for pid in (HIT, HURT)}
    assert all(len(v) == 1 for v in mine.values()), {k: len(v) for k, v in mine.items()}
    got = {HURT: mine[HURT][0].causes, HIT: mine[HIT][0].causes}
    assert got == {HURT: [wound.id], HIT: [ROOT]}, (
        f"the starvation writes cite {got}: the wounded-then-starved person's must be the wound {wound.id} "
        f"that wrote his body, and the wounder's (never wounded) must be [ROOT], not the wound he dealt")


# B15.06 (`HAP_A` edit 3): `world_q.mortal_terms`, the one owner of how hard a body is to kill.
def test_mortal_terms_refuses_an_unknown_cause():
    """A cause outside `mortal_causes` is refused, naming the roster."""
    from ..gaps import Unspecified
    w = _build(0)
    pid = _individuals(w)[0]
    with pytest.raises(Unspecified) as unknown:
        world_q.mortal_terms(w, pid, "plague", 3)
    assert "mortal_causes" in str(unknown.value)


# -- B12b.38 as FEED/1 re-forms it: CROWDS GROW BY A DRAW PER HEAD at `growth_rate` a year ------------

FED = {"grain": 100000, "salt": 100000}          # [JUSTIFIED: a test-fixture stock -- more than any cohort here eats in the seasons run]
# [JUSTIFIED: a test arm -- a rate a year above one, so every head's draw at the year's one growth succeeds and the rise is certain]
SURE = 4.0


def _growing(rate, weight, dwellings, stores=None, **sweeps):
    """`scarce.build` (one cohort at `set_hungry`) under `growth_rate` with the cohort's weight planted, `dwellings` dwelling Sites standing at its
    town (capacity is their count) and the larder stocked to feed it in full unless `stores` says otherwise, in the harvest season, the one a crowd grows in
    (v19 FIELDS). Run by `_run`, no chooser."""
    fx = DEFAULT_FIXTURES.sweep("growth_rate", rate)
    for name, value in sweeps.items():
        fx = fx.sweep(name, value)
    w = scarce.build(0, fx)
    w.tick = 2          # autumn: at tick 0 nothing grows and a "did not rise" assertion could not fail
    w.persons[scarce.POPULACE].weight = weight
    w.rungs[scarce.HUNGRY].stores = dict(FED if stores is None else stores)
    _dwell(w, dwellings)
    return w


def _dwell(w, n):
    for i in range(sum(1 for s in w.sites.values() if s.kind == "dwelling"), n):
        w.sites[f"s_dwelling_{i}"] = Site(f"s_dwelling_{i}", scarce.HUNGRY, "dwelling", condition=w.fixtures.get("condition_scale"))


def _run(w, seasons):
    """`[the cohort's weight after each season]`; the driver runs the real seasons."""
    d, out = SeasonDriver(w), []
    for _ in range(seasons):
        d.season(P.NOCHOOSE, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
        out.append(w.persons[scarce.POPULACE].weight)
    return out


def _rises(w):
    return [e for e in w.log if e.kind == "weight.changed"]


def _second_crowd(w, weight, dwellings):
    """A second cohort of `weight` residing at `set_granary`, fed and whole, with `dwellings` dwelling Sites there."""
    other = dataclasses.replace(w.persons[scarce.POPULACE], id="p_other_crowd", weight=weight, body=w.fixtures.get("condition_scale"), tenures=[], ledger=[])
    w.persons[other.id] = other
    w.add_tenure(Tenure("t_other_home", other.id, scarce.GRANARY, "reside", 0))
    w.rungs[scarce.GRANARY].stores = dict(FED)
    for i in range(dwellings):
        w.sites[f"s_other_{i}"] = Site(f"s_other_{i}", scarce.GRANARY, "dwelling", condition=w.fixtures.get("condition_scale"))
    return other


def test_a_fed_housed_crowd_grows_by_a_draw_on_each_head():
    w = _growing(SURE, 3, 99)
    heads = len(w.persons)
    assert _run(w, 1) == [6], "every head drew and the crowd did not double"
    (rise,) = _rises(w)
    assert [c.subject for c in rise.changes] == [scarce.POPULACE] and rise.causes == [ROOT] and len(w.persons) == heads
    # AT A RATE BELOW CERTAINTY a crowd of 400 gains about a tenth of its heads in the year -- not one head, and the same on a replay
    part, again = (_growing(0.1, 400, 500) for _ in range(2))
    (after,) = _run(part, 1)
    assert 420 <= after <= 460 and _run(again, 1) == [after], after
    control = _growing(0, 3, 99)
    assert _run(control, 2) == [3, 3] and not _rises(control), "`growth_rate` 0 is the control: no rise, no weight.changed"
    assert DEFAULT_FIXTURES.get("growth_rate") == 0.02


def test_crowds_grow_over_eight_seasons_only_at_harvest_at_the_shipped_rate():
    """FEED/1's proof as v19 FIELDS leaves it: at `growth_rate` as shipped, two fed, housed crowds of 100 heads both grow within eight seasons, only in the
    harvest season and not by more than a few in the hundred. Lane: season_loop."""
    w = _growing(DEFAULT_FIXTURES.get("growth_rate"), 100, 130)
    other = _second_crowd(w, 100, 130)
    d, when = SeasonDriver(w), {scarce.POPULACE: set(), other.id: set()}
    for season in range(8):
        before, tick = {pid: w.persons[pid].weight for pid in when}, w.tick
        w.rungs[scarce.HUNGRY].stores, w.rungs[scarce.GRANARY].stores = dict(FED), dict(FED)
        d.season(P.NOCHOOSE, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
        for pid, was in before.items():
            gain = w.persons[pid].weight - was
            assert 0 <= gain <= 8, (season, pid, gain)          # at most a few in the hundred in any year
            if gain:
                when[pid].add(tick % 4)
    assert all(seasons == {2} for seasons in when.values()), when
    assert all(100 < w.persons[pid].weight <= 112 for pid in when)


def test_a_crowd_on_the_road_draws_on_no_larder_and_does_not_grow():
    from ..state.carriers import Act, Underway
    w = _growing(SURE, 3, 99)
    crowd = w.persons[scarce.POPULACE]
    for t in crowd.tenures:
        if t.kind == "contain":
            t.until = 0
    crowd.under_way = Underway(Act("ride", crowd.id, "move"), None, scarce.HUNGRY, (0, 1), (9, 1), to=scarce.GRANARY)
    assert _run(w, 1) == [3]
    assert _run(_growing(SURE, 3, 99, subsistence_weight={}), 1) == [6], "control: where nobody eats, a crowd at home still grows"


def test_no_rise_past_capacity():
    w = _growing(SURE, 4, 4)
    heads = len(w.persons)
    assert _run(w, 1) == [4] and not _rises(w), "a cohort housed to the full rose past capacity"
    _dwell(w, 5)
    w.tick = 6          # the next harvest
    assert _run(w, 1) == [5] and len(_rises(w)) == 1, "one more dwelling did not make room for exactly one more head"
    assert world_q.population(w, scarce.HUNGRY) == world_q.capacity(w, scarce.HUNGRY) == 5 and len(w.persons) == heads


def test_no_rise_in_a_short_or_hungry_town():
    """`body_step` 0 keeps the body at full, so the larder is the only reason the crowd does not rise."""
    short = _growing(SURE, 3, 99, stores=dict(scarce.HUNGRY_STOCK), body_step=0)
    assert _run(short, 2) == [3, 3] and not _rises(short) and short._subsistence_shortfall, "a cohort left short rose"
    # FED IN FULL FROM THE LARDER ABOVE, THE TOWN ITSELF HOLDING NOTHING: it is fed, so it rises (ED-SE-0097: a town is fed or it is not)
    thin = _growing(SURE, 3, 99, stores={}, body_step=0)
    thin.rungs["terr_march"].stores = dict(FED)
    assert world_q.hunger(thin, scarce.HUNGRY)[0] == "fed"
    assert _run(thin, 1) == [6] and not thin._subsistence_shortfall, "a crowd fed from outside its town did not rise"
    fed = _growing(SURE, 3, 99, body_step=0)
    assert _run(fed, 1) == [6], "the control: the same cohort in a fed town rose"
    # A CROWD THAT STARVES TO DEATH THIS BARRIER IS GONE BEFORE GROWTH IS DRAWN
    # -- and a second crowd that grows in the same barrier must still be able to count who lives where
    dying = _growing(SURE, 3, 99, stores={}, hunger_severity_draw=False, famine_loss=0)      # the arm at which a crowd dies whole
    dying.persons[scarce.POPULACE].body = 1
    other = _second_crowd(dying, 3, 21)
    SeasonDriver(dying).season(P.NOCHOOSE, question=None, contest_max_depth=dying.fixtures.get("contest_max_depth"))
    assert scarce.POPULACE not in dying.persons and [c.subject for e in _rises(dying) for c in e.changes] == [other.id]


def test_a_starved_cohort_thins_then_regrows_once_it_is_fed_and_whole():
    w = _growing(SURE, 10, 99, stores={}, famine_loss=500, hunger_loss="per_head", hunger_severity_draw=False)
    w.tick = 1                                                            # so the fed season that follows is the harvest one
    w.persons[scarce.POPULACE].body = 90                                  # under `withdrawal_only` (100): the famine thins it
    assert _run(w, 1) == [5], "the starved cohort did not thin"
    assert len(_rises(w)) == 1
    w.rungs[scarce.HUNGRY].stores = dict(FED)                             # the larder is filled and the body made whole (the healer's work, not the clock's)
    w.persons[scarce.POPULACE].body = w.fixtures.get("condition_scale")
    assert _run(w, 1) == [10], "the cohort did not grow once fed"
    assert len(_rises(w)) == 2


# R04.c2d B37.02 (`HAP_A` edit 2 with `WR_C`'s exposure terms): `body_hazard` reads the season, the dearth at home, and age past onset.
def test_body_hazard_reads_season_want_and_age_past_onset(monkeypatch):
    w = _build(0)
    pid = next(p for p in _individuals(w) if world_q.home_settlement(w, p) is not None)
    w.fixtures = w.fixtures.sweep("illness_rate", 0.1)
    assert world_q.season_term(w, "illness") == 1.0, "the shipped season terms are not all 1.0"
    assert world_q.body_hazard(w, pid) == pytest.approx(0.1)
    terms = world_q.SEASON_TERMS[world_q.SEASONS_OF_YEAR[world_q.season_of_year(w)]]
    monkeypatch.setitem(terms, "illness", 2.0)
    assert world_q.body_hazard(w, pid) == pytest.approx(0.2), "a season term of 2 did not double the illness arm"
    monkeypatch.setitem(terms, "illness", 1.0)
    band = world_q.hunger(w, world_q.home_settlement(w, pid))[0]
    w.fixtures = w.fixtures.sweep("spell_want_factor", {band: 3})
    assert world_q.body_hazard(w, pid) == pytest.approx(0.3), "a want factor of 3 at his home's band did not triple the illness arm"
    w.fixtures = w.fixtures.sweep("spell_want_factor", {"no-such-band": 3})
    assert world_q.body_hazard(w, pid) == pytest.approx(0.1), "a band the factor omits is 1"
    w.fixtures = w.fixtures.sweep("spell_want_factor", {}).sweep("illness_rate", 0.0).sweep("age_step", 0.001)
    onset = w.fixtures.get("age_onset")
    w.persons[pid].born = w.tick - onset
    assert world_q.body_hazard(w, pid) == 0.0, "age at onset adds nothing"
    w.persons[pid].born = w.tick - onset - 20
    assert world_q.body_hazard(w, pid) == pytest.approx(0.02), "twenty seasons past onset at 0.001 a season"
    w.persons[pid].weight = 2
    assert world_q.body_hazard(w, pid) == 0.0, "a cohort has no hazard"


# R04.c2d B37.03 (`HAP_A` edit 3): the spell's obstacle steps with age past onset.
def test_mortal_terms_spell_obstacle_steps_with_age_past_onset():
    w = _build(0)
    pid = _individuals(w)[0]
    fx = w.fixtures
    base = fx.get("mortal_wound_ob")["spell"]
    for age, steps in ((0, 0), (fx.get("age_onset"), 0), (fx.get("age_onset") + fx.get("spell_age_every"), 1),
                       (fx.get("age_onset") + 2 * fx.get("spell_age_every") + 1, 2)):
        w.persons[pid].born = w.tick - age
        assert world_q.mortal_terms(w, pid, "spell", 3)[1] == base + steps, (age, steps)
    assert world_q.mortal_terms(w, pid, "death", 3)[1] == fx.get("mortal_wound_ob")["death"], "a wound's obstacle took an age step"


# R04.c2d B37.04 (`HAP_A` edit 4): the spell is a graded roll, not a death. Two MATTER barriers on the built realm, every individual struck each season (`illness_rate` 1.0, a test arm).
def _spell_run(seed, body=None):
    """`[(body of each individual at the barrier's start, body of each survivor at its end, the dead), ...]` over two MATTER barriers."""
    w = _build(seed)
    w.fixtures = w.fixtures.sweep("illness_rate", 1.0).sweep("body_mend", False)      # the spell alone: the named mend (B37p.05) is off
    for pid in _individuals(w) if body is not None else ():
        w.persons[pid].body = body
    people, out = _individuals(w), []
    for _ in range(2):
        start = {pid: w.persons[pid].body for pid in people if pid in w.persons}
        dead = _died(_matter(w))
        out.append((start, {pid: w.persons[pid].body for pid in start if pid in w.persons}, dead))
        w.tick += 1
    return w.fixtures, out

@pytest.fixture
def no_cards():
    """The clock these tests read alone: no card of the deck falls (v17 DEC-3)."""
    with tensions.deck_replaced(()):
        yield


@pytest.mark.usefixtures("no_cards")
def test_no_individual_dies_in_a_season_entered_at_full_body_and_all_four_bands_occur():
    checked, bands = 0, {"shrugged": 0, "ailed": 0, "grave": 0, "low": 0}
    for seed in range(8):
        fx, out = _spell_run(seed)
        top, step = max(fx.get("band_floors")["body"].values()), fx.get("spell_step")
        low = min(fx.get("band_floors")["body"].values()) - 1
        for start, end, dead in out:
            assert all(start[pid] < top for pid in dead), f"seed {seed}: a person at or above the top floor died"
            for pid, was in start.items():
                checked += 1
                if pid in dead:
                    continue
                drop = was - end[pid]
                band = ("shrugged" if drop == 0 else "ailed" if drop == step else "grave" if drop == 2 * step
                        else "low" if end[pid] == low else "ailed" if end[pid] == 1 else "other")      # a fall from under `spell_step` stops at 1 (only a failing roll kills)
                bands[band] = bands.get(band, 0) + 1
    assert checked >= 40 * 8, "the loop asserted nothing"
    assert all(bands[b] > 0 for b in ("shrugged", "ailed", "grave", "low")), f"a band never occurred: {bands}"
    assert not bands.get("other"), f"a fall that is none of the four bands: {bands}"


def test_planted_below_the_top_floor_a_failing_spell_kills():
    deaths = sum(len(dead) for seed in range(8) for _s, _e, dead in _spell_run(seed, body=700)[1][:1])
    assert deaths > 0, "no person under the top floor died at one barrier of certain strikes, over eight seeds: the second step cannot be seen"


# R04.c2d B37.05 (`HAP_A` edit 6): the death census names a death's cause, whether he was warned, and who took his seat.
def test_death_census_names_cause_warning_and_refill():
    from types import SimpleNamespace
    from ..harness import aperture as A
    w = _build(0)
    holder, office = _seats(w)[0]
    other = next(p for p in _individuals(w) if p != holder)
    w.fixtures = w.fixtures.sweep("illness_rate", 1.0).sweep("mortal_wound_ob", {**w.fixtures.get("mortal_wound_ob"), "spell": 99.0})
    marks = []
    for _ in range(2):
        marks.append((len(w.log), {pid: [obj] for pid, obj in _seats(w)}))
        _matter(w)                 # barrier 1: the hale holder is struck and brought low (a warning); barrier 2: a failing roll kills a body under the top floor
        w.tick += 1
    assert holder not in w.persons, "the planted death did not happen"
    w.add_tenure(Tenure("t_census_refill", other, office, "hold", w.tick))
    (row,) = [x for x in A.death_census(w, SimpleNamespace(act_of={}), marks)["deaths"] if x["victim"] == holder]
    assert (row["cause"], row["warned"], row["season"]) == ("spell", True, 1)
    assert row["refilled"] == {office: (other, w.tick)}
    # a hunger death, and one with no earlier write, read otherwise
    assert A._death_cause(SimpleNamespace(act_of={}), SimpleNamespace(causes=[]), None, {}) == "none"


# R04.c2d B37.06 (`WR_C`'s dearth reading): sickness follows dearth in the town.
def test_dearth_raises_the_spell_share():
    def fallen(factor):
        n = 0
        for seed in range(4):
            w = _build(seed)
            w.fixtures = w.fixtures.sweep("illness_rate", 0.2).sweep("spell_want_factor", factor)
            top = max(w.fixtures.get("band_floors")["body"].values())
            people = _individuals(w)
            for r in w.rungs.values():
                r.stores = {}                    # a realm with nothing to eat: every peopled town reads `starving`
            _matter(w)
            n += sum(1 for pid in people if pid not in w.persons or w.persons[pid].body < top)
        return n
    fed, hungry = fallen({}), fallen({"starving": 3})
    assert fed > 0, "no one fell at the control factor; the instrument cannot see a strike"
    assert hungry > 1.5 * fed, f"a want factor of 3 on the starving band raised the fallen only from {fed} to {hungry}"


# R04.c2d B37.19 (GOVERN-020): the injection point of an age sweep reaches the persons the builder places.
def test_a_swept_age_at_build_reaches_born():
    """The persons the builder places with no authored age (the cohorts; the cast rows author `age_years`, B37.08) are `age_at_build` old, read from the WORLD's fixtures."""
    swept = build_realm(0, fixtures=DEFAULT_FIXTURES.sweep("age_at_build", 200))
    plain = _build(0)
    cohorts = sorted(pid for pid, p in swept.persons.items() if p.is_cohort)
    assert cohorts and {swept.persons[p].born for p in cohorts} == {-200}, "a swept `age_at_build` did not reach `Person.born`"
    assert {plain.persons[p].born for p in cohorts} == {-DEFAULT_FIXTURES.get("age_at_build")}


# R04.c2d B37.08 (`HAP_A` edit 1): an age is authored in years and held as `Person.born`, in seasons of the year's one owner.
def test_age_years_converts_through_the_year_roster(tmp_path, monkeypatch):
    import yaml
    from ..boot import realm as R
    from ..gaps import Forbidden
    rows = yaml.safe_load(open(R.ROSTER, encoding="utf-8"))
    rows["npcs"][0]["age_years"] = 50
    del rows["npcs"][1]["age_years"]
    path = tmp_path / "npcs.yaml"
    path.write_text(yaml.safe_dump(rows), encoding="utf-8")
    monkeypatch.setattr(R, "ROSTER", str(path))
    pid = f"p_{R._slug(rows['npcs'][0]['case'])}"
    year = len(R.SEASONS_OF_YEAR)
    w = _build(0)
    assert world_q.age_of(w, pid) == 50 * year and R.age_years_to_born(50) == -50 * year
    other = f"p_{R._slug(rows['npcs'][1]['case'])}"
    assert w.persons[other].born == -w.fixtures.get("age_at_build"), "a row with no age_years keeps age_at_build"
    monkeypatch.setattr(R, "SEASONS_OF_YEAR", ("a", "b", "c", "d", "e"))
    assert R.age_years_to_born(50) == -250, "the year is read from its roster, not a literal 4"
    for bad in (-1, "fifty", True, 1.5):
        with pytest.raises(Forbidden):
            R._authored_age({"case": "NPC-X", "age_years": bad})
    assert R._authored_age({"case": "NPC-X"}) is None


# R04.c2d B37.09 (`HAP_A` edit 1): the cast's ages are authored, and a built person holds the age his row names.
def test_every_cast_row_authors_an_age():
    import yaml
    from ..boot import realm as R
    rows = yaml.safe_load(open(R.ROSTER, encoding="utf-8"))["npcs"]
    w = _build(0)
    checked = 0
    for row in rows:
        assert isinstance(row.get("age_years"), int) and not isinstance(row["age_years"], bool), f"{row['case']} authors no age"
        assert world_q.age_of(w, f"p_{R._slug(row['case'])}") == len(R.SEASONS_OF_YEAR) * row["age_years"]
        checked += 1
    assert checked == len(rows) >= 46


# R04.c2d close: only a FAILING roll kills, and a spell's terms are no claim in anyone's ledger.
def test_a_success_or_partial_never_kills_however_low_the_body_and_the_terms_are_no_claim():
    deaths, struck = 0, 0
    for seed in range(2):
        w = _build(seed)
        w.fixtures = w.fixtures.sweep("illness_rate", 1.0).sweep("body_mend", False)
        for pid in _individuals(w):
            w.persons[pid].body = 120                      # under both falls: Success (-200) and Partial (-400) would clamp to 0
        POP.run(seasons=1, seed=seed, w=w)             # a full season: WITNESS deposits MATTER's Events after it, so a stem left out of WORLD_ONLY_STEMS would show in a ledger
        evs = w.log
        deaths += len(_died(evs))
        struck += sum(1 for e in evs if e.kind == "body.changed" and any(str(o.predicate).startswith("spell:") for o in e.observed))
        assert not [c for p in w.persons.values() for c in p.ledger if str(c.predicate).startswith("spell")], "a spell term was deposited as a claim"
    assert struck >= 30 and 0 < deaths < struck, (struck, deaths)      # Failure kills some; the other bands left a body at 1 at the least


# R04.c2d B37.04 arm (a): at the control rates the pass takes no strike and writes no spell.

@pytest.mark.usefixtures("no_cards")
def test_control_both_rates_zero_takes_no_strike_and_writes_no_spell():
    w = _build(0)
    assert w.fixtures.get("illness_rate") == 0 and w.fixtures.get("age_step") == 0
    before = {pid: p.body for pid, p in w.persons.items()}
    evs = _matter(w)
    assert not [e for e in evs if any(str(o.predicate).startswith("spell:") for o in (e.observed or ()))], "a spell was written at the control"
    assert not [pid for pid in _individuals(w) if w.persons[pid].body != before[pid]], "an individual's body moved with the spell off"

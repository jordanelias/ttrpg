"""Plan position `24f` -- SUBSISTENCE IS TERRITORIAL. `workplans/2026-09-18-governance-settlement-
behaviour-plan_part2.md`, *"24f — SUBSISTENCE IS TERRITORIAL (`ED-IN-0255`, ruled 2026-09-18)"*; its
design step is `workplans/2026-09-28-the-plan-one-order-mc-v18-retired.md` §3.1 item 10.

⭐ THE RULING, verbatim: *"subsistence/starvation should largely be an abstract/governance issue, and we
can just have NPC synecdoches that just represent the overall population affected? i don't think
having lords and guild members etc worry about subsistence is worthwhile"*; *"it's a territorial
issue"*.

What the position built, each asked of the real builder, the real MATTER barrier and the real Queries:
  1. THE PRODUCER -- `engine/season/cohorts.yaml`, authored `weight > 1` rows, one per populated rung,
     read once by `harness/populated.py::build_realm` after the case-derived cast
     (`cohort_rows` checks the file; `seat_cohorts` seats it and checks each weight against
     `capacity`). `ED-WR-0011` option A: nothing mints a cohort at run time.
  2. THE EXEMPTION -- `world_q.subsistence_draw` feeds only `Person.is_cohort`. The individual at
     `weight == 1`, the ruling's *"lords and guild members"*, wants nothing, is never short, and
     MATTER never falls his body for dearth. Both landed in ONE commit: alone, the exemption empties
     the draw on every built world (the plan's own attack: *"DEAD ON ARRIVAL"*).

THE FALSIFIERS, each with the failure it would show:
  * the producer seats exactly the file's rows beside an unchanged cast, and REFUSES each shape a row
    cannot take -- a weight-1 row, a weight past `capacity`, an unknown or doubled rung, a field from
    `npcs.yaml`'s schema, an empty file. The ceiling is shown to READ the dwellings, not a copy;
  * `_part2`'s own falsifier, on the BUILT realm and not a probe crowd: under a non-zero `body_step`,
    an office-holder under a settlement in dearth keeps his body, and that settlement's cohort, in
    the same dearth, draws and its body falls. CONTROL: `body_step` swept to its control arm `0` moves
    no body (v10 REM-52: the SHIPPED `body_step` is now the live arm `10`, so that control is swept
    in-process and the shipped arm has its own falsifier, `test_rem52_...`);
  * THE REBUILT DRAIN GUARD (`test_w8`'s, retired 2026-09-18 with a pointer to rebuild it *"on the
    TERRITORIAL quantity"*): on the built realm, at least one cohort draws real stock, the record
    MATTER used names no individual, and the realm's matter is conserved across the draw exactly.

MUTATION-CHECKED at `24f`: deleting the `is_cohort` skip (then in `subsistence_draw`; since v9 IN-07 E1
in `modules/settlements/larder.py`, `settlements.larder_draw`) reddens five tests --
the eater set, the ceiling test's eater line, the falsifier (`p_npc_008`, seated under `set_s_018`,
falls 1000 -> 970), its control, and the drain guard. ⚠ AND ONE MUTATION IT DOES NOT CATCH, said
rather than implied: seating the cohorts BEFORE the cast's tie block leaves every test here green,
because on today's roster no NPC's tie reaches the `neighbour` tier from the last-sorted hearth, the
one place a settlement-homed cohort would enter the pool. The no-tie test pins the property; the
ORDER that guarantees it is argued at `build_realm`'s call site, not observed.
"""

from __future__ import annotations

import ast
from pathlib import Path

import pytest

from ._dispatch_realm import mend_order
from ..data import files, tensions
from ..data.fixtures import SUBSISTENCE_X1
from ..data.matrix import Step, WriteClass
from ..data.rosters import PURSUITS, table
from ..data.requires import SHORTFALL_PREDICATE
from ..epistemic import _ch_co_located
from ..gaps import Forbidden, ShapeGap, Unspecified
from ..harness import populated as POP
from ..boot.realm import COHORT_PREFIX, build_realm, cohort_rows, seat_cohorts, temperament_rows
from ..harness import probes as P
from ..harness import register as REG
from ..harness.run_cases import load_cases
from ..loop import matter as matter_step
from ..loop.driver import SeasonDriver, mint_token
from ..queries import world_q
from ..state.attribution import anchor_of
from ..state.carriers import Person, Rung, Site, Tenure
from ..state.ids import ROOT

WEIGHTS = P.DEFAULT_FIXTURES.get("subsistence_weight")
# B12a.54: the shipped realm is `endowment_mode` `ground`, where the harbour towns hold stock at build and only the others are short at the first draw.
# A test whose assertion is the `uniform` arm's world-gen artefact (EVERY larder empty at build, so EVERY cohort short at the first draw, none in
# surplus at the second) builds its realm with this fixture: the arm is named at each of them.
# R04.c2d: these read the hunger fall and the lord who does not eat, so the spell, the mend and the tend share are at their controls
UNIFORM = P.DEFAULT_FIXTURES.sweep("endowment_mode", "uniform").sweep("illness_rate", 0.0).sweep("age_step", 0.0).sweep("body_mend", False)
# B12a.55: the shipped realm seeds each seat rung with `granary_seasons` 4 of the deficit, so NO cohort is short at the first draw. A test whose
# assertion is the `granary_seasons` 0 arm's world-gen artefact (the highland and other cohorts short at season 0 under `ground`, B12a.54's realm) builds
# its realm with this fixture: the arm is named at each of them.
NO_GRANARY = P.DEFAULT_FIXTURES.sweep("granary_seasons", 0).sweep("illness_rate", 0.0).sweep("age_step", 0.0).sweep("body_mend", False)
# B12a.62: the shipped realm is `hunger_severity_draw` True, where each short cohort's fall is a drawn multiple of `body_step x units short`. A test whose
# assertion is the `False` arm's arithmetic (every short cohort falls by exactly `body_step x its shortfall`) builds its realm with these two (the control
# arm of the draw swept onto `UNIFORM` / `NO_GRANARY`): the arm is named at each of them.
UNIFORM_FLAT_FALL = UNIFORM.sweep("hunger_severity_draw", False)
NO_GRANARY_FLAT_FALL = NO_GRANARY.sweep("hunger_severity_draw", False)
# v9 SE-01 (`24g`): THE LIVE ARMS ARE READ OFF `H-125`'s OWN `sweep:` ROW, NOT COPIED. The register is
# where the sweep is declared and `harness/register.py` is its one reader, so a re-swept row moves
# these tests with it. The CONTROL arm (`0`) is the sweep's first point; every OTHER arm is a live arm,
# and the falsifier below runs at each of them -- never a new magnitude.
# v10 REM-52 (B10-05): THE SHIPPED DEFAULT IS NO LONGER THE CONTROL. It was (`CONTROL_ARM` read it off
# `DEFAULT_FIXTURES`, so the control and the live arms were derived from the shipped value); `body_step`
# now ships at `10`, a live arm, so the control is read off the sweep's own first point, `LIVE_ARMS` is
# the sweep less that point (so 10 and 67, where it was 10 and 67 with the shipped 0 left out), and
# `SHIPPED_ARM` is the default itself -- the arm the realm now runs at.
H125 = next(r for r in REG.load()["rows"] if r["id"] == "H-125")
CONTROL_ARM = H125["sweep"][0]
SHIPPED_ARM = P.DEFAULT_FIXTURES.get("body_step")
LIVE_ARMS = [arm for arm in H125["sweep"] if arm != CONTROL_ARM]


@pytest.fixture(autouse=True)
def _no_spoilage(monkeypatch):
    """This file isolates a mechanic that expects the stock it set: grain does not spoil here (`rosters.yaml: store_spoil`'s control, rate 0; B12c premise check shipped grain at 5)."""
    from engine.season.data import rosters
    monkeypatch.setitem(rosters._ROSTERS["store_spoil"]["rates"], "grain", 0)


def _cohorts(w) -> dict:
    return {pid: p for pid, p in w.persons.items() if p.is_cohort}


def _row_id(r) -> str:
    """A `cohorts.yaml` row's cohort id: `cohort_<rung>`, with `_<label>` for a second cohort in a settlement (CR-107)."""
    return f"{COHORT_PREFIX}{r['rung']}" + (f"_{r['label']}" if r.get("label") else "")


def _population_cohorts(w) -> dict:
    """The settlement cohorts, `cohorts.yaml`'s population rows: the guard cohorts (B21b.02: `guards` ships on) are posted beside a principal
    and are not the population file's rows (S-R06.ch.04: they hold their home territory's temperament, read by its own test below)."""
    return {pid: p for pid, p in _cohorts(w).items() if not pid.startswith(COHORT_PREFIX + "guard_")}


def _matter(w):
    """MATTER alone, through the real barrier and a real MATTER token."""
    d = SeasonDriver(w)
    w.step = Step.MATTER
    return d.matter(mint_token(w, WriteClass.MATTER), [])


def _want(weight: int, fixtures=None) -> dict:
    """What a person of this weight eats a season, recomputed from the fixture rather than copied (`fixtures`: the world's, where it plants an arm)."""
    weights = WEIGHTS if fixtures is None else fixtures.get("subsistence_weight")
    return {k: wt * weight for k, wt in sorted(weights.items()) if wt * weight > 0}


@pytest.fixture(scope="module")
def realm():
    """`build_realm(0)`, UNTOUCHED -- read-only tests share it; a test that runs MATTER builds its
    own, because MATTER writes."""
    return build_realm(0)


# ======================================================================================
# 1 -- THE PRODUCER: `cohorts.yaml`, seated at world-gen beside the cast
# ======================================================================================

def test_24f_the_realm_seats_exactly_the_authored_rows_beside_an_unchanged_cast(realm):
    rows = cohort_rows()
    cohorts = _population_cohorts(realm)
    assert rows, "the file is empty; every assertion below would pass over nothing"
    assert set(cohorts) == {_row_id(r) for r in rows}, (
        "the world's cohorts are not the file's rows -- something minted one, or dropped one")
    lives = world_q.residence_of(realm)
    stands = world_q.home_of(realm)
    for r in rows:
        pid = _row_id(r)
        assert cohorts[pid].weight == r["weight"], f"{pid}: weight is not the authored one"
        assert lives[pid] == stands[pid] == r["rung"], (
            f"{pid} lives at {lives.get(pid)!r} and stands at {stands.get(pid)!r}, not at its row's "
            f"rung {r['rung']!r}")
    # THE CAST IS THE CORPUS'S, UNCHANGED: one person per NPC case, every one an individual.
    cast = {pid for pid, p in realm.persons.items() if not p.is_cohort and not pid.startswith("p_of_")}      # and whoever was raised to a post before the game (ED-SE-0119)
    assert len(cast) == len(list(load_cases("NPC"))), (
        "the case-derived cast changed size when the cohorts were seated")
    assert all(realm.persons[pid].weight == 1 for pid in cast)
    # A COHORT HOLDS NOTHING AND BELONGS TO NOTHING: its only edges are the two the seeder mints.
    for t in realm.tenures:
        if t.subject in cohorts:
            assert t.kind in ("contain", world_q.RESIDE_KIND), (
                f"{t.subject} has a `{t.kind}` edge the producer never mints")


def test_24f_the_cohorts_are_seated_after_the_cast_so_no_want_or_tie_lands_on_one(realm):
    """THE SECOND SEED IS NOT AN EDIT TO THE FIRST. `build_realm`'s tie tiers pool over `contain`
    edges (`roof`, `neighbour`), so a cohort seated before them would become the subject of some
    NPC's want. Seated last, none can be."""
    cohorts = set(_cohorts(realm))
    assert cohorts, "no cohort was seated; this test would pass vacuously"
    about = {p.subject for p in realm.propositions.values()}
    assert not about & cohorts, f"a Proposition is about a cohort: {sorted(about & cohorts)}"
    named = {t.object for t in realm.tenures if t.subject not in cohorts}
    assert not named & cohorts, f"a cast member's edge names a cohort: {sorted(named & cohorts)}"


def test_24f_every_cohort_is_a_cohort_and_fits_its_rungs_capacity(realm):
    cohorts = _cohorts(realm)
    assert cohorts
    for pid, p in cohorts.items():
        rung = world_q.residence_of(realm)[pid]
        assert 1 < p.weight <= world_q.capacity(realm, rung), (
            f"{pid} at weight {p.weight} against capacity {world_q.capacity(realm, rung)}")


def _dwelling(w, sid, rung):
    w.sites[sid] = Site(sid, rung, world_q.DWELLING_KIND,
                        condition=w.fixtures.get("condition_scale"))


def test_24f_the_ceiling_reads_the_dwellings_and_refuses_a_cohort_they_cannot_house():
    """CHECKED AGAINST `capacity`, NEVER DERIVED FROM IT -- and the check reads the Query, so it
    moves when the Sites do. `tiny_world` has no dwelling: every rung is at the floor, which houses
    one, so a cohort of two refuses; one dwelling under `S` still houses one; a second admits it."""
    w = P.tiny_world()
    row = [{"rung": "S", "weight": 2}]
    assert world_q.capacity(w, "S") < 2, "the fixture already houses two; nothing below can refuse"
    with pytest.raises(ShapeGap):
        seat_cohorts(w, row)
    assert not _cohorts(w), "a refused row seated its cohort anyway"
    _dwelling(w, "s_hh_dwelling", "Hh")
    with pytest.raises(ShapeGap):
        seat_cohorts(w, row)
    _dwelling(w, "s_s_dwelling", "S")
    (pid,) = seat_cohorts(w, row)
    assert w.persons[pid].weight == 2 and world_q.residence_of(w)[pid] == "S"
    # AND IT IS NOW AN EATER, which is the whole point of seating it.
    assert set(world_q.subsistence_draw(w)) == {pid}


def test_24f_the_reader_refuses_every_shape_a_cohort_row_cannot_take():
    cases = [
        "cohorts: []\n",                                                  # nobody would eat
        "cohorts:\n- {rung: set_s_001, weight: 1}\n",                     # an individual, not a cohort
        "cohorts:\n- {rung: set_s_001, weight: true}\n",                  # YAML's `true` is not 1 < w
        "cohorts:\n- {rung: set_s_001, weight: 2.5}\n",                   # a weight is a whole number
        "cohorts:\n- {rung: set_s_001}\n",                                # no weight at all
        "cohorts:\n- {rung: set_s_001, weight: 2, case: NPC-001}\n",      # `npcs.yaml`'s schema
        "cohorts:\n- {rung: set_s_001, weight: 2}\n- {rung: set_s_001, weight: 3}\n",  # one per rung
    ]

    def check(text):
        with pytest.raises(ShapeGap):
            cohort_rows(text)

    failures = []
    for case in cases:
        try:
            check(case)
        except (AssertionError, pytest.fail.Exception) as exc:
            failures.append(f"{case!r}: {exc}")
    assert not failures, failures


def test_24f_a_row_naming_a_place_the_world_did_not_build_refuses():
    w = P.tiny_world()
    with pytest.raises(ShapeGap):
        seat_cohorts(w, cohort_rows("cohorts:\n- {rung: set_nowhere, weight: 2}\n"))


# ======================================================================================
# 2 -- THE EXEMPTION: only a cohort eats, and the draw is never empty on the built realm
# ======================================================================================

def test_24f_on_the_built_realm_the_eaters_are_exactly_the_cohorts_and_there_are_some(realm):
    """THE PRECONDITION THE PLAN DEMANDS (`_part2` 24f): *"its falsifier asserts the eater count on
    `build_realm(0)` is `>= 1`"*, so the exemption cannot silently empty the pass. And the other
    half: no individual is in the record at all."""
    record = world_q.subsistence_draw(realm)
    assert len(record) >= 1, "the exemption emptied the draw on the built realm"
    assert set(record) == set(_cohorts(realm)), (
        f"the eaters are not the cohorts: individuals {sorted(set(record) - set(_cohorts(realm)))}, "
        f"unfed cohorts {sorted(set(_cohorts(realm)) - set(record))}")
    # THE TERRITORIAL QUANTITY: the realm demands exactly its cohorts' weighted want, and a hearth
    # housing only named people demands nothing.
    total = sum(p.weight for p in _cohorts(realm).values())
    assert world_q.demanded(realm, "r_valoria") == _want(sum(
        p.weight for pid, p in _cohorts(realm).items()
        if "r_valoria" in world_q.ancestry(realm, world_q.residence_of(realm)[pid])))
    assert sum(sum(row[k][0] for k in row) for _h, row in record.values()) == \
        sum(_want(total).values())
    seated = {t.subject for t in realm.tenures
              if t.kind == "hold" and t.live and t.object in realm.offices}
    assert seated, "nobody is seated; the exemption's other half has no subject"
    seat_home = world_q.residence_of(realm)[sorted(seated)[0]]
    assert not [pid for pid in _cohorts(realm)
                if seat_home in world_q.ancestry(realm, world_q.residence_of(realm)[pid])]
    assert world_q.demanded(realm, seat_home) == {}, (
        f"{seat_home} houses only named people and still demands food")


def _holder_and_cohort_pairs(w) -> list:
    """`(office-holder, the cohort of the settlement he lives under, that settlement)` for every
    seated person whose residence sits under a settlement that has a cohort."""
    lives = world_q.residence_of(w)
    cohort_at = {lives[pid]: pid for pid in _cohorts(w)}
    seated = sorted({t.subject for t in w.tenures
                     if t.kind == "hold" and t.live and t.object in w.offices and t.subject in lives})
    out = []
    for pid in seated:
        for rung in world_q.ancestry(w, lives[pid]):
            if rung in cohort_at:
                out.append((pid, cohort_at[rung], rung))
                break
    return out


@pytest.fixture
def no_cards():
    """The clock these tests read alone: no card of the deck falls (v17 DEC-3)."""
    with tensions.deck_replaced(()):
        yield


@pytest.mark.usefixtures("no_cards")
@pytest.mark.parametrize("arm", LIVE_ARMS)
def test_24f_falsifier_in_dearth_the_office_holder_keeps_his_body_and_the_cohort_does_not(arm):
    """`_part2` 24f's FALSIFIER, verbatim: *"Under a non-zero `body_step` arm: a `weight == 1`
    office-holder at a rung in dearth keeps their body; a `weight > 1` cohort at the same rung draws
    and its body moves."* On the BUILT realm -- *"a guard that passes only on `probes.py:744` is the
    dead-on-arrival case above, passing"*. v9 SE-01 (`24g`) runs it at EVERY live arm of `H-125`'s
    sweep (read off the register), and asserts the fall is exactly `arm x shortfall` -- the live
    arm's whole arithmetic, `modules/settlements/subsist.py`'s `lost = step * sum(short)`.

    THE DEARTH IS THE REALM'S OWN, NOT PLANTED. At build every larder is empty and MATTER draws
    before it takes the first yield (#353 §25's order), so the first draw finds no stock anywhere:
    every settlement's `demanded` exceeds its `delivered`. Nothing here empties a store. PINNED TO `endowment_mode` `uniform` (B12a.54): under `ground`
    a harbour town holds stock at build and is not in dearth. PINNED TO `hunger_severity_draw` `False` (B12a.62): the fall asserted is `arm x shortfall`, the
    undrawn arm's arithmetic."""
    w = build_realm(0, fixtures=UNIFORM_FLAT_FALL.sweep("subsistence_weight", SUBSISTENCE_X1))   # B12b.44: sized at the x1 arm
    w.fixtures = w.fixtures.sweep("body_step", arm)
    pairs = _holder_and_cohort_pairs(w)
    assert pairs, "no office-holder lives under a settlement with a cohort; the falsifier is vacuous"
    for _holder, _cohort, rung in pairs:
        need, got = world_q.demanded(w, rung), world_q.delivered(w, rung)
        assert need and any(need[k] > got.get(k, 0) for k in need), f"{rung} is not in dearth"
    before = {pid: p.body for pid, p in w.persons.items()}

    evs = _matter(w)

    fell = {c.subject for e in evs if e.kind == "body.changed" for c in e.changes}
    for holder, cohort, rung in pairs:
        assert w.persons[holder].body == before[holder], (
            f"{holder}, seated, under {rung} in dearth, lost body "
            f"({before[holder]} -> {w.persons[holder].body}): the lord is worrying about "
            "subsistence, which `ED-IN-0255` rules out")
        assert holder not in w._subsistence_shortfall
        assert w.persons[cohort].body < before[cohort], (
            f"{cohort}, the population of {rung}, is in the same dearth and its body did not move")
        assert w._subsistence_shortfall[cohort] == _want(w.persons[cohort].weight, w.fixtures), (
            "the cohort's shortfall is not its whole weighted want on an empty ladder")
        lost = int(arm * sum(w._subsistence_shortfall[cohort].values()) / w.persons[cohort].weight)    # B98.31: `hunger_loss` ships `per_head`, so the cohort's loss is divided by its weight
        assert w.persons[cohort].body == max(0, before[cohort] - lost), (
            f"{cohort} fell {before[cohort]} -> {w.persons[cohort].body} at arm {arm}; the live "
            f"arm's arithmetic says {max(0, before[cohort] - lost)}")
    # NOT ONE INDIVIDUAL'S BODY MOVED, ANYWHERE; AND EVERY BODY THAT MOVED IS A COHORT'S.
    assert fell and fell <= set(_cohorts(w)), f"a body.changed about a non-cohort: {fell}"
    assert all(w.persons[pid].body == before[pid] for pid in w.persons if pid not in _cohorts(w))

@pytest.mark.usefixtures("no_cards")
def test_24f_control_at_the_control_body_step_no_body_moves_in_the_same_dearth():
    """THE PAIRED CONTROL: the same realm, the same first draw, `body_step` swept to `H-125`'s control
    arm. The cohorts are short and no body moves, so the fall above is `body_step`'s. v10 REM-52: the
    control is swept IN-PROCESS (it was the shipped default, read as it stood; the shipped arm is now
    `10`, and its own reading is `test_rem52_...` below); every assertion is the control's, unchanged. PINNED TO `endowment_mode` `uniform` (B12a.54): the dearth is every cohort's only there."""
    w = build_realm(0, fixtures=UNIFORM)
    w.fixtures = w.fixtures.sweep("body_step", CONTROL_ARM)
    assert w.fixtures.get("body_step") == 0, "the control arm moved; `H-125` and this test disagree"
    before = {pid: p.body for pid, p in w.persons.items()}
    evs = _matter(w)
    assert set(w._subsistence_shortfall) == set(_cohorts(w)), "the dearth is not the same dearth"
    assert {pid: p.body for pid, p in w.persons.items()} == before
    # v9 SE-01: THE CONTROL ARM EMITS NOTHING (`loop/matter.py:255-258`'s fabricating-sweep defect,
    # one clock over): no body write, no death, and no band crossing anchored on any person.
    assert not [e for e in evs if e.kind in ("body.changed", "person.died")]
    crossed = [e for e in w.log if e.kind == "condition.band_crossed"
               and anchor_of(w, e) in w.persons]
    assert not crossed, f"the control arm published {len(crossed)} body crossing(s)"


def test_rem52_the_shipped_arm_falls_every_short_cohort_by_step_times_its_shortfall_in_season_zero(monkeypatch):
    """v10 REM-52 (B10-05), THE SHIPPED ARM'S OWN FALSIFIER (H-125's live arm shipped as the default).
    The realm as `build_realm` returns it, NO sweep, one season through `populated.run` (the real
    driver; MATTER runs FIRST in a season, `SeasonDriver.season`, and its first draw finds every larder
    empty): every cohort the barrier recorded short stands at exactly `scale - step * (its shortfall in
    units)` at the season's end, or, where a `tend` restored it afterwards (`body.tended`, the one path
    that RAISES a body), at `scale` with that Event naming it.
    READ AT REM-52, seed 0: the lowest cohort body is 940 = 1000 - 10 * 6 (a weight-2 cohort, 3 units an
    eater, short by its whole want), 36 of the 37 cohorts at 940 and one at 1000 (tended).
    MUTATION, run at REM-52 on a scratch copy: `loop/matter.py`'s body write landing on a COPY of the
    person (`person = copy.copy(w.persons.get(pid))`) leaves every body at 1000 and this test reds -- the
    read/write asymmetry `CLAUDE.md` §0.1 pt 1 names, observed from the reader's side.
    CONTROL, below: the same realm with `body_step` swept back to the control arm moves no body, so
    the fall is the shipped arm's. PINNED TO `granary_seasons` 0 (B12a.55): under the shipped 4 no cohort is short at season 0, so there is no fall to read. PINNED TO
    `hunger_severity_draw` `False` (B12a.62): the fall asserted is `step x shortfall`, the undrawn arm's arithmetic.
    v11 CP-T03-08 (`tend` forms on the wounded) is read at its revert: with it live, every short cohort is stamped for
    itself below its ceiling and tends itself whole in the same season (MEASURED, seed 0: 37 of 37 tended, `fell` 0), so the
    fall this test observes would be erased before the season's end. Its own effect is pinned in
    `test_cp_t03_08_tend_on_the_wounded.py::test_rem52s_fall_is_tended_by_31_of_37_while_the_seat_news_floods_oblige`."""
    from .test_cp_t03_08_tend_on_the_wounded import revert_cp_t03_08
    revert_cp_t03_08(monkeypatch)
    from .test_b11a_duel_reach import revert_b11a
    revert_b11a(monkeypatch)   # B11 lane A (the duel chain's reach, a formation mover of every season), the same way
    from .test_b11a_scores_and_obstacle import revert_b11a_scores
    revert_b11a_scores(monkeypatch)   # B11 lane A (persons hold scores; the obstacle by task: a mover of the build and every season), the same way
    w = build_realm(0, fixtures=NO_GRANARY_FLAT_FALL.sweep("subsistence_weight", SUBSISTENCE_X1))   # B12b.44: sized at the x1 arm
    for r in w.rungs.values():
        r.stores = {k: n for k, n in (r.stores or {}).items() if k not in SUBSISTENCE_X1}     # ED-SE-0098: a farm town's stock would feed the rest, so none has any
    assert w.fixtures.get("body_step") == SHIPPED_ARM and SHIPPED_ARM in LIVE_ARMS, (
        "this test reads the SHIPPED default, unswept")
    scale = w.fixtures.get("condition_scale")
    cohorts = _cohorts(w)
    assert cohorts and all(p.body == scale for p in cohorts.values()), "fixture: a cohort starts short of full"
    POP.run(1, 0, w=w)
    short = set(w._subsistence_shortfall) & set(cohorts)
    assert short, "the season recorded no cohort short; the arm has nothing to fall"
    tended = {c.subject for e in w.log if e.kind == "body.tended" for c in e.changes}
    put_down = {c.subject for e in w.log if e.kind == "riot.put_down" for c in e.changes}   # B38.84: a riot put down wounds the cohort beyond the hunger's fall, so its body is not this arm's arithmetic
    unsaid = {c.subject for e in w.log if e.kind.startswith("field.") for c in e.changes if c.field == "body" and not c.delta}     # a receipt that names a crowd on the field and not what it lost (the marching guard's): it may have come through unhurt, and does since v19 PROVINCES
    fought = {c.subject for e in w.log if e.kind.startswith("field.") for c in e.changes if c.field == "body" and c.delta and c.delta[0][1] != c.delta[1][1]}      # a receipt that shows the body unmoved is a crowd that won unhurt (ED-MB-0167). v17 M.D7: nor is that of a crowd a field wounded (day 29): ninety days leave time to march
    checked, fell = 0, 0
    for pid in sorted(short):
        lost = int(SHIPPED_ARM * sum(w._subsistence_shortfall[pid].values()) / w.persons[pid].weight)    # B98.31: `per_head`, divided by the cohort's weight
        body = w.persons[pid].body
        if pid in tended:
            assert body == scale, f"{pid}: tended but at {body}, not whole"
        elif pid in unsaid - put_down - fought:
            assert body <= max(0, scale - lost), f"{pid}: fought, and at {body} stands above the hunger's fall"
        elif pid in put_down | fought:
            assert body < max(0, scale - lost), f"{pid}: put down or wounded at {body}, not below the hunger's fall"
        else:
            assert body == max(0, scale - lost), (
                f"{pid}: body {body}, the shipped arm's arithmetic says {max(0, scale - lost)}")
            fell += 1
        checked += 1
    assert checked == len(short) and fell >= 1, (checked, fell)
    lowest = min(w.persons[pid].body for pid in cohorts if pid not in put_down | fought | unsaid)
    # the home's falsifier, re-derived at the shipped step: the lowest cohort stands at scale - step * (its want)
    assert lowest == scale - max(int(SHIPPED_ARM * sum(_want(cohorts[pid].weight, w.fixtures).values()) / cohorts[pid].weight) for pid in short), (   # B98.31: `per_head`
        f"the lowest cohort body is {lowest}")
    assert lowest < scale




# ======================================================================================
# 3 -- THE REBUILT DRAIN GUARD: a cohort draws real stock on the built realm
# ======================================================================================

def test_24f_drain_guard_a_cohort_draws_stock_on_the_built_realm_and_matter_is_conserved(
        monkeypatch):
    """`test_w8`'s non-vacuity guard, retired 2026-09-18 because the drain it observed was a DUKE
    hauling grain, REBUILT ON THE TERRITORIAL QUANTITY as that retirement's own comment asks. It
    observes the draw MATTER actually ran: the module entry MATTER calls is wrapped, not re-called,
    so the record asserted on is the one the barrier derived its writes from. (v9 IN-07 E2: MATTER
    calls `settlements.subsist` through `loop/matter.py::_step_call`, no longer
    `world_q.subsistence_draw`; the wrap moved there, and reads the outcome's `draw` in the dict
    shape `subsistence_draw` returns.)

    Two MATTER barriers on `build_realm(0)`: the first takes the yield (its draw finds nothing, the
    dearth above), the second draws from that stock. The guard asserts it observed at least one
    cohort drawing (`take > 0`), that nobody else drew, and that the realm's matter after the second
    barrier is exactly `before - drawn + produced` -- so the draw moved real units out of real
    larders, not merely a number in a record. PINNED TO `endowment_mode` `uniform` (B12a.54): its first draw finds no stock anywhere and its second is in
    surplus only where every larder began empty."""
    # B12b.44: the second draw's surplus is sized at the x1 arm. B98.29: and with no year's spell (`season_spell_draw`'s control): the shipped spell draws a regional
    # hardship for the year, and at seed 0 it lands on s_001..s_003 (six cohorts short, measured; with the spell off none is, at the 54 cohorts the 51 rows and the guards make),
    # so "the realm is in surplus" is a precondition of this guard's draw and the weather is not what it observes (the drawing, the conservation).
    # v17 ARMY/1: and with no army at the build: a cohort under arms does not farm, and which cohorts the world-gen army holds is the draw's, so at seed 0 it can leave s_001 short. The surplus is
    # this guard's precondition and the armies are not what it observes.
    w = build_realm(0, fixtures=UNIFORM.sweep("subsistence_weight", SUBSISTENCE_X1).sweep("season_spell_draw", ()).sweep("armies_at_build", "off"))
    w.tick = 2          # the harvest season (v19 FIELDS): the first barrier takes the year's grain
    _matter(w)
    w.tick += 1
    seen: list = []
    real = matter_step._step_call

    def recording(role):
        fn = real(role)

        def call(inp):
            out = fn(inp)
            if role == matter_step.SUBSIST:
                seen.append(world_q._draw_dict(out.draw))
            return out
        return call

    monkeypatch.setattr(matter_step, "_step_call", recording)
    matter = lambda: sum(n for r in w.rungs.values() for k, n in (r.stores or {}).items() if k != "coin")      # coin is earned and paid out (v19 MONEY), not matter drawn or grown
    held_before = matter()

    with tensions.deck_replaced(()):          # no card falls: granary rot is the deck's write, not the draw this conserves
        evs = _matter(w)

    assert len(seen) == 1, f"MATTER drew {len(seen)} times in one barrier"
    (record,) = seen
    drawing = {pid: sum(cell[1] for cell in row.values())
               for pid, (_h, row) in record.items() if any(cell[1] > 0 for cell in row.values())}
    assert len(drawing) >= 1, (
        "NO COHORT DREW on the built realm -- the territorial subsistence pass is inert, which is "
        "the dead-on-arrival case this guard exists for")
    assert set(record) <= set(_cohorts(w)), f"an individual drew: {sorted(set(record) - set(_cohorts(w)))}"
    # WHAT THIS BARRIER PRODUCED: the `yield` of every rung it emitted `yield.taken` about. A rung
    # that produced nothing this barrier keeps an older `yield`, so the field is read only where the
    # barrier wrote it. Nothing else in MATTER moves a store (a `transfer` or `requisition` is RESOLVE's).
    took = {c.subject for e in evs if e.kind == "yield.taken" for c in e.changes}
    assert took, "no rung produced in the second barrier; the conservation check would be partial"
    produced = sum(sum((getattr(w.rungs[r], "yield") or {}).values()) for r in took)
    held_after = matter()
    assert held_after == held_before - sum(drawing.values()) + produced, (
        f"matter is not conserved across the draw: {held_before} held, {sum(drawing.values())} "
        f"drawn, {produced} produced, {held_after} held after")
    # AND THE REALM IS IN SURPLUS ON ITS SECOND DRAW: every cohort is fed in full, so no larder ran
    # dry with a mouth unfed and no write carries a shortfall (`19d`'s record; its first draw found
    # no stock at all, which `loop/matter.py` states is silent).
    assert all(cell[1] == cell[0] for _p, (_h, row) in record.items() for cell in row.values()), (
        "a cohort went short on the realm's second draw -- the realm is no longer in surplus")
    assert not [o for e in evs for o in e.observed
                if str(o.predicate).partition(":")[0] == SHORTFALL_PREDICATE]


# ======================================================================================
# 4 -- v9 SE-01 (`24g`): the person-keyed crossing, P3's demand, and the carrier's owners
# ======================================================================================

def test_se01_a_person_keyed_crossing_is_placed_at_the_person_s_parent():
    """P1's OTHER HALF, EXECUTED. A cohort's body crossing is anchored on the cohort (tier 3, through
    its own `body.changed`), and `place_of` -- the one owner `_ch_co_located` reads -- answers the
    cohort's `contain` PARENT, `parent_of(w, who)`, never the cohort's own same-id `person` rung
    (where `presence` is *nobody*). So a bystander standing in the same settlement is co-located
    with the crossing and a person standing elsewhere is not. Run at the live arm that crosses the
    first floor in one season (`H-125`'s cite: *"`67` crosses it in one"*), found rather than named.

    The bystander is PLANTED, because on the realm as built no named person's `contain` parent is
    a settlement that seats a cohort; a test-built person standing there is the observer the
    channel needs, and it eats nothing (weight 1). PINNED TO `endowment_mode` `uniform` (B12a.54): the first cohort crosses a band only where it is short."""
    w = build_realm(0, fixtures=UNIFORM)
    cohort = sorted(_cohorts(w))[0]
    at = world_q.parent_of(w, cohort)
    assert at is not None and at != cohort and at in w.rungs
    w.persons["p_se01_bystander"] = Person("p_se01_bystander", "a bystander")
    w.rungs["p_se01_bystander"] = Rung("p_se01_bystander", "person")
    w.add_tenure(Tenure("t_se01_bystander_in", "p_se01_bystander", at, "contain", 0))
    elsewhere = next(pid for pid in sorted(w.persons)
                     if not w.persons[pid].is_cohort and world_q.place_of(w, pid) not in (None, at))
    scale = w.fixtures.get("condition_scale")
    floor = w.fixtures.get("band_floors")["body"]["full_operations"]
    arm = next((a for a in sorted(LIVE_ARMS)
                if scale - a * sum(_want(w.persons[cohort].weight).values()) < floor), None)
    assert arm is not None, f"no live arm of {LIVE_ARMS} crosses a floor in one season"
    w.fixtures = w.fixtures.sweep("body_step", arm)

    _matter(w)

    mine = [e for e in w.log if e.kind == "condition.band_crossed" and anchor_of(w, e) == cohort]
    assert mine, f"{cohort} crossed no band at arm {arm}; the test observes nothing"
    for e in mine:
        assert world_q.place_of(w, anchor_of(w, e)) == at, "the crossing is not at the parent"
        assert _ch_co_located(w, e, "p_se01_bystander"), (
            "a person standing where the cohort stands did not see its crossing -- the `presence` "
            "branch is closed for a PERSON-keyed crossing")
        assert not _ch_co_located(w, e, elsewhere), f"{elsewhere}, elsewhere, saw it"


def _dispatching(w, subject, actor="p_high", via="off_duke"):
    """A chooser that issues ONE `dispatch` naming `subject`, in the first season only."""
    sent: list = []
    order = mend_order(w, actor, subject, "S")      # an order of a kind, whoever it names
    if not isinstance(subject, str):
        del order["subject"]                        # one naming nobody

    def choose(p, v, s, ask_budget):
        if p.id == actor and not sent:
            a = P.Act_(w, p, "dispatch", payload=order, via=via)
            sent.append(a)
            return [a]
        return []
    return choose, sent


def test_se01_a_dispatch_to_a_clerk_nobody_individuated_demands_him_and_census_mints_him():
    """THE EXIT, VERBATIM: *"a `dispatch` to a non-existent clerk emits `person.demanded` and,
    next season, a Person exists whose `person.individuated` cites it"*. The demand is the act's
    own refusal (it cites the act); the individuation cites the demand; the Person stands where
    the order was given (`place_of` of the dispatcher), with its `person` rung, at weight 1, and he
    is still there a season later. (A repeated order is not run here: the chooser sends once.)"""
    w = P.tiny_world()
    assert "p_clerk" not in w.persons and w.class_of("p_clerk") is None
    choose, sent = _dispatching(w, "p_clerk")
    P._run(w, choose)
    (act,) = sent
    demanded = [e for e in w.log if e.kind == "person.demanded"]
    assert len(demanded) == 1, f"{len(demanded)} demands for one dispatch"
    (dem,) = demanded
    assert dem.causes[0] == act.id, "the demand does not cite the act that made it"
    assert [e.kind for e in w.log if act.id in e.causes[:1]] == ["dispatch.refused",
                                                                 "person.demanded"]
    born = [e for e in w.log if e.kind == "person.individuated"]
    assert len(born) == 1 and born[0].causes == [dem.id], (
        f"the individuation does not cite the demand: {[(e.kind, e.causes) for e in born]}")
    # NEXT SEASON, A PERSON EXISTS.
    assert "p_clerk" in w.persons and w.persons["p_clerk"].weight == 1
    assert w.rungs["p_clerk"].kind == "person"
    assert world_q.place_of(w, "p_clerk") == world_q.place_of(w, "p_high") == "S"
    P._run(w, choose)
    assert "p_clerk" in w.persons, "the individuated clerk did not survive his first season"
    assert len([e for e in w.log if e.kind == "person.individuated"]) == 1


def test_se01_control_a_dispatch_that_asks_for_no_absent_person_demands_nobody():
    """THE CONTROL ARMS OF THE DEMAND: every other way a dispatch ends emits no `person.demanded`
    and individuates nobody. The 14 refusals measured on the shipped realm (a dispatch naming a
    building, a site or a record) are the first two rows' case; an ineligible actor is refused
    before he asks the world anything."""
    cases = [
        ("site_harbour", "p_high", "off_duke"),   # an id the world holds as a SITE: not a person
        ("S", "p_high", "off_duke"),              # an id the world holds as a RUNG
        ("p_mid", "p_high", "off_duke"),          # a person who exists: the order is GIVEN
        ("p_clerk", "p_low", None),               # an unheld id, but the actor holds no remit
        ({}, "p_high", "off_duke"),               # an order naming nobody (probe P9's payload shape)
    ]

    def check(subject, actor, via):
        w = P.tiny_world()
        persons = set(w.persons)
        choose, sent = _dispatching(w, subject, actor=actor, via=via)
        P._run(w, choose)
        assert sent, "the dispatch was never issued; the control observes nothing"
        assert not [e for e in w.log if e.kind in ("person.demanded", "person.individuated")]
        assert set(w.persons) == persons

    failures = []
    for case in cases:
        try:
            check(*case)
        except (AssertionError, pytest.fail.Exception) as exc:
            failures.append(f"{case!r}: {exc}")
    assert not failures, failures


def test_se01_control_a_date_the_world_already_holds_is_not_a_clerk_to_individuate():
    """B-F CLOSE: `class_of` has no `dates`, so a dispatch naming a convened date's id passed
    "unheld" and CENSUS would have minted a Person under it (and `place_of`, which checks persons
    first, would then have placed the date at the dispatcher's hearth)."""
    w = P.tiny_world()
    w.dates["d_se01_assembly"] = {"venue": "S"}
    assert w.class_of("d_se01_assembly") is None, "the control needs an id class_of cannot see"
    persons = set(w.persons)
    choose, sent = _dispatching(w, "d_se01_assembly")
    P._run(w, choose)
    assert sent, "the dispatch was never issued; the control observes nothing"
    assert not [e for e in w.log if e.kind in ("person.demanded", "person.individuated")]
    assert set(w.persons) == persons and "d_se01_assembly" not in w.rungs


def test_se01_control_a_person_who_died_is_not_a_clerk_to_individuate_again():
    """B-F CLOSE: `remove_person` pops the Person and its rung, so a dispatch to the dead id passed
    "unheld" and CENSUS would have re-minted him at full body with `person.died` already logged
    (the defect `World.remove_person` records as *the dead stayed referenceable*). The death is
    written through the real MATTER gate, as `loop/matter.py` writes it."""
    w = P.tiny_world()
    w.step = Step.MATTER
    w.write("exists", mint_token(w, WriteClass.MATTER), lambda: w.remove_person("p_other"),
            record_kind="Person", fieldname="exists", driver="Event", emits="person.died",
            subject="p_other", causes=[ROOT])
    assert "p_other" not in w.persons and w.class_of("p_other") is None
    assert [e.kind for e in w.log if e.kind == "person.died"], "the death was never logged"
    choose, sent = _dispatching(w, "p_other")
    P._run(w, choose)
    assert sent, "the dispatch was never issued; the control observes nothing"
    assert not [e for e in w.log if e.kind in ("person.demanded", "person.individuated")]
    assert "p_other" not in w.persons


# --------------------------------------------------------------------------------------
# THE CARRIED FALSIFIER: `Person.weight` written by anything but its owners (CENSUS, and MATTER's thinning and regrowth) fails; a stored
# aggregate where a Query is required fails.
# --------------------------------------------------------------------------------------

_SEASON = Path(__file__).resolve().parents[1]
_OWNED = {"weight": {"loop/census.py", "loop/matter.py"}}   # write_matrix.yaml: `weight` steps [MAT, CEN] (B12b.36: MATTER thins a starving cohort, behind `famine_loss`)


def _bare_writes(src: str, rel: str) -> list:
    """Every assignment to `.weight`, and every `setattr`/`__setattr__` naming one, in
    `src` -- the read/write asymmetry's WRITE side (`CLAUDE.md` §0.1 pt 1): a writer outside the
    owners would move the carrier the Queries read without passing the step that owns it."""
    out = []
    for n in ast.walk(ast.parse(src, rel)):
        targets = (n.targets if isinstance(n, ast.Assign)
                   else [n.target] if isinstance(n, (ast.AugAssign, ast.AnnAssign)) else [])
        for t in targets:
            if isinstance(t, ast.Attribute) and t.attr in _OWNED:
                out.append((rel, n.lineno, t.attr))
        if isinstance(n, ast.Call) and len(n.args) >= 2:
            f = n.func
            name = f.id if isinstance(f, ast.Name) else f.attr if isinstance(f, ast.Attribute) else ""
            a1 = n.args[1]
            if (name in ("setattr", "__setattr__") and isinstance(a1, ast.Constant)
                    and a1.value in _OWNED):
                out.append((rel, n.lineno, a1.value))
    return [x for x in out if x[0] not in _OWNED[x[2]]]


def test_se01_falsifier_no_module_but_the_weight_owners_writes_weight():
    """THE SWEEP, AND ITS PLANTED FAILURE. Over every non-test module under `engine/season`, no
    bare write to `Person.weight` stands outside `_OWNED` (`loop/census.py`, and `loop/matter.py`'s thinning and regrowth). A write planted in a THIRD
    module (`loop/resolve.py`) must be found, in both spellings -- otherwise the clean sweep would be the sweep that cannot see."""
    scanned = 0
    found = []
    for path in sorted(_SEASON.rglob("*.py")):
        rel = path.relative_to(_SEASON).as_posix()
        if rel.startswith("tests/"):
            continue
        scanned += 1
        found += _bare_writes(path.read_text(), rel)
    assert scanned >= 50, f"the sweep read {scanned} modules; it is not reading the tree"
    assert not found, f"a bare write outside the weight owners: {found}"
    planted = ("def _eff(w, p, r):\n    p.weight = 40\n"
               "    setattr(p, 'weight', 1)\n")
    assert _bare_writes(planted, "loop/resolve.py") == [
        ("loop/resolve.py", 2, "weight"), ("loop/resolve.py", 3, "weight")]
    assert _bare_writes(planted, "loop/census.py") == [], "an owner's write was flagged"


def test_se01_falsifier_the_gate_refuses_weight_at_resolve():
    """THE GATE HALF: a write of `(Person, weight)` at RESOLVE is FORBIDDEN by the write matrix
    (`weight` is `[CEN]`), and the carrier is untouched.
    ⚠ THE TWO ARMS DIFFER IN THE STEP ALONE: the same MATTER token, driver, emission and subject, so
    only the matrix's step check can have refused the first (an ACTS token at RESOLVE would also be
    refused by the class check, and deleting the step check would leave that test green)."""
    w = P.tiny_world()
    kind, field, value = "Person", "weight", 40
    rec = w.persons["p_mid"]
    was = getattr(rec, field)

    def write():
        w.write(field, mint_token(w, WriteClass.MATTER), lambda: setattr(rec, field, value),
                record_kind=kind, fieldname=field, driver="Event",
                emits=f"{field}.changed", subject=rec.id, causes=[ROOT])

    w.step = Step.RESOLVE
    with pytest.raises(Forbidden):
        write()
    assert getattr(rec, field) == was, "a refused write moved the carrier"
    w.step = Step.CENSUS
    write()
    assert getattr(rec, field) == value


def test_a_rung_given_an_envelope_is_refused():
    """A-115: `Rung.envelope` is deleted, not left unwritten. A caller passing it meets `Rung`'s
    undeclared-fields refusal, and the name is not among the declared fields."""
    with pytest.raises(Forbidden):
        Rung("r_x", "settlement", envelope=[1])
    assert "envelope" not in Rung._DECLARED


def test_se01_falsifier_a_stored_aggregate_on_a_rung_is_refused(realm):
    """*"A stored aggregate where a Query is required fails"*: a settlement's population is
    `world_q.population`, a Query, and storing it on the Rung raises (S10.1 / L3) rather than
    standing beside the Query as a second answer that can go stale. (A refused write mutates
    nothing, so the module's shared read-only realm serves.)"""
    w = realm
    rung = world_q.parent_of(w, sorted(_cohorts(w))[0])
    assert world_q.population(w, rung) >= 1
    with pytest.raises(ShapeGap):
        w.rungs[rung].population = world_q.population(w, rung)
    assert not hasattr(w.rungs[rung], "population")


# ======================================================================================
# 3 -- v10 SE-06: A COHORT'S PURSUITS ARE ITS TERRITORY'S TEMPERAMENT (`cohorts.yaml: temperaments:`)
# ======================================================================================
#
# The rule is `data/pursuits.py::temperament_pursuits`; every expectation below is recomputed HERE from
# `tables.pursuit_projection` and the source's (alpha, beta), never by calling the owner. T3 (alpha = beta = 0.5)
# cannot tell the two poles apart, so the asymmetric T6 (0.9, 0.1) carries the planted failure.

_AXIS = "deontological_instrumental"            # the axis the rule reads, `-` deontological and `+` instrumental
_PURSUIT_ROWS = table("pursuit_projection")      # {pursuit: {axis: cell}}


def _expected(alpha: float, beta: float) -> dict:
    d = {p: _PURSUIT_ROWS[p].get(_AXIS, 0.0) for p in PURSUITS}
    raw = {p: alpha * max(0.0, d[p]) + beta * max(0.0, -d[p]) for p in PURSUITS}
    total = sum(raw.values())
    return {p: raw[p] / total for p in PURSUITS}


def _agree(got: dict, want: dict) -> bool:
    return set(got) == set(want) and all(abs(got[p] - want[p]) < 1e-12 for p in want)


def test_se06_a_cohort_at_lowenskyst_holds_what_the_rule_yields_from_t3s_row(realm):
    """`set_s_007` is in T3 (alpha = beta = 0.5). The vector is the whole roster, totals 1, and a pursuit with no
    projection on the axis takes 0. The numbers are asserted, not just the shape."""
    assert world_q.parent_of(realm, "set_s_007") == "terr_T3", "set_s_007 is no longer in T3; the row below is stale"
    cohort = realm.persons[f"{COHORT_PREFIX}set_s_007"]
    assert _agree(cohort.pursuits, _expected(0.5, 0.5)), cohort.pursuits
    assert abs(sum(cohort.pursuits.values()) - 1.0) < 1e-12
    assert cohort.pursuits["family"] == 0.0 and cohort.pursuits["individuality"] == 0.0
    row = next(r for r in cohort_rows() if _row_id(r) == cohort.id)
    assert cohort.conviction == row["conviction"], "a cohort holds a creed other than its row's"


def test_se06_the_poles_are_not_interchangeable_alpha_is_read_on_the_instrumental_pole(realm):
    """`set_s_012` is in T6 (alpha 0.9, beta 0.1: outcomes first). `wealth` projects +0.6 on the axis (the
    instrumental pole) and `honour` -0.7 (the deontological one), so an outcomes-first territory weights wealth
    above honour; a rule reading alpha on the other pole, or the sign the other way, fails here and passes T3."""
    assert world_q.parent_of(realm, "set_s_012") == "terr_T6"
    cohort = realm.persons[f"{COHORT_PREFIX}set_s_012"]
    assert _agree(cohort.pursuits, _expected(0.9, 0.1)), cohort.pursuits
    assert cohort.pursuits["wealth"] > cohort.pursuits["honour"]
    assert world_q.parent_of(realm, "set_s_009") == "terr_T5"           # alpha 0.3, beta 0.7: conduct first
    conduct = realm.persons[f"{COHORT_PREFIX}set_s_009"].pursuits
    assert _agree(conduct, _expected(0.3, 0.7)) and conduct["honour"] > conduct["wealth"]


def test_se06_every_cohort_holds_a_vector_and_two_of_one_territory_are_identical(realm):
    cohorts = _population_cohorts(realm)
    checked = 0
    by_terr: dict = {}
    for pid, p in cohorts.items():
        assert p.pursuits and set(p.pursuits) == set(PURSUITS), f"{pid} holds {p.pursuits!r}"
        assert p.conviction == next(r["conviction"] for r in cohort_rows() if _row_id(r) == pid), f"{pid} holds a creed other than its row's"
        by_terr.setdefault(world_q.parent_of(realm, world_q.residence_of(realm)[pid]), []).append(p.pursuits)
        checked += 1
    assert checked == len(cohort_rows()), f"only {checked} cohorts were checked; the file has {len(cohort_rows())} rows"
    assert any(len(v) > 1 for v in by_terr.values()), "no territory holds two cohorts; the identity claim is vacuous"
    assert all(v == [v[0]] * len(v) for v in by_terr.values()), "two cohorts of one territory differ"
    rows = temperament_rows()
    want = len({round(r["alpha"] / (r["alpha"] + r["beta"]), 9) for r in rows})     # equal ratio, equal vector
    got = len({tuple(sorted(v[0].items())) for v in by_terr.values()})
    assert got == want > 1, (got, want)         # as many distinct vectors as the source gives distinct ratios


def test_se06_a_guard_holds_the_temperament_of_the_territory_it_lives_in(realm):
    """S-R06.ch.04: a guard cohort holds a vector (it no longer chooses by the dice alone), and that vector is the one the
    rule yields from the row of the territory containing the town it RESIDES in, recomputed here, not read off a neighbour."""
    rows = {f"terr_{r['territory']}": r for r in temperament_rows()}
    home = world_q.residence_of(realm)
    checked = 0
    for pid, p in _cohorts(realm).items():
        if not pid.startswith(COHORT_PREFIX + "guard_"):
            continue
        terr = world_q.area_rung(realm, home[pid])
        row = rows[terr]
        assert _agree(p.pursuits, _expected(row["alpha"], row["beta"])), (pid, terr, p.pursuits)
        assert p.conviction == {}, f"{pid} holds a creed"
        checked += 1
    assert checked == 3, f"{checked} guard cohorts were checked; `cohorts.yaml: guards` has 3 rows"


def _planted(tmp_path, monkeypatch, text: str) -> None:
    """Point the loaders at a COPY of `cohorts.yaml`; the tracked file is never written."""
    path = tmp_path / "cohorts.yaml"
    path.write_text(text, encoding="utf-8")
    monkeypatch.setattr(files, "COHORTS_YAML", path)


def test_se06_a_block_that_omits_a_territory_a_cohort_lives_in_refuses_naming_both(tmp_path, monkeypatch):
    text = files.COHORTS_YAML.read_text(encoding="utf-8")
    lines = text.splitlines(keepends=True)
    kept = [ln for ln in lines if not ln.startswith("- {territory: T3,")]
    assert len(kept) == len(lines) - 1, "T3 has no row to remove"
    _planted(tmp_path, monkeypatch, "".join(kept))
    with pytest.raises(Unspecified) as e:
        build_realm(0)
    assert "T3" in str(e.value) and "cohort_set_s_007" in str(e.value), str(e.value)[:300]


def test_se06_the_reader_refuses_every_shape_a_temperament_row_cannot_take():
    cases = [
        "temperaments: []\n",                                                        # an empty block configures nothing
        "temperaments:\n- {territory: T1, alpha: 0.7}\n",                            # a field missing
        "temperaments:\n- {territory: T1, alpha: 0.7, beta: 0.3, name: x}\n",        # a field the file does not declare
        "temperaments:\n- {territory: T1, alpha: 1.5, beta: 0.3}\n",                 # alpha out of [0, 1]
        "temperaments:\n- {territory: T1, alpha: 0.7, beta: -0.1}\n",                # beta out of [0, 1]
        "temperaments:\n- {territory: T1, alpha: true, beta: 0.3}\n",                # YAML's `true` is not 1
        "temperaments:\n- {territory: T1, alpha: 'x', beta: 0.3}\n",                 # not a number
        "temperaments:\n- {territory: T1, alpha: 0.7, beta: 0.3}\n- {territory: T1, alpha: 0.3, beta: 0.7}\n",  # twice
        "temperaments:\n- {territory: T99, alpha: 0.7, beta: 0.3}\n",                # no such territory
        "temperaments:\n- {territory: [T1], alpha: 0.7, beta: 0.3}\n",                # an unhashable territory
        "temperaments: 5\n",                                                         # not a list of rows
    ]

    def check(block):
        with pytest.raises(ShapeGap):
            temperament_rows("cohorts: []\n" + block)

    failures = []
    for case in cases:
        try:
            check(case)
        except (AssertionError, pytest.fail.Exception) as exc:
            failures.append(f"{case!r}: {exc}")
    assert not failures, failures


def test_se06_the_shipped_block_has_one_row_per_territory_but_askeheim():
    rows = temperament_rows()
    assert rows, "the shipped file carries no temperaments block"
    assert sorted(r["territory"] for r in rows) == sorted(f"T{n}" for n in range(1, 18) if n != 15), "T15 holds no cohort"


_NO_ARMIES = __import__('engine.season.data.fixtures', fromlist=['DEFAULT_FIXTURES']).DEFAULT_FIXTURES.sweep('armies_at_build', 'off')


def test_se06_control_without_the_block_the_realm_is_the_uniform_one(tmp_path, monkeypatch, realm):
    """THE REVERT. The same file less its `temperaments:` block seats every cohort with no pursuits (the pre-SE-06
    shape), and clearing the shipped realm's cohort pursuits by hand reproduces that realm's hash exactly: the block
    moves cohorts' pursuits and nothing else."""
    text = files.COHORTS_YAML.read_text(encoding="utf-8")
    _planted(tmp_path, monkeypatch, text[:text.index("temperaments:\n")] + text[text.index("# THE GUARD COHORTS"):])
    assert temperament_rows() is None
    uniform = build_realm(0, fixtures=_NO_ARMIES)     # armies mustered at build (B22.33) read a cohort's pursuits to pick a leader; the claim here is the pre-army realm's
    assert len(_cohorts(uniform)) >= len(cohort_rows()) and all(not p.pursuits for p in _cohorts(uniform).values())
    assert uniform.content_hash() != realm.content_hash(), "the block moved nothing"
    monkeypatch.undo()
    shipped = build_realm(0, fixtures=_NO_ARMIES)
    from ..queries.person_q import SELF_STEM
    for p in _cohorts(shipped).values():
        p.pursuits = {}
        # B10.99 re-read: since B10.65 the build seeds a `self:<key>` claim for each pursuit a person holds, so the pursuits the
        # block seats also seat those claims; a cohort with no pursuit holds none, and the uniform realm's cohorts hold none
        p.ledger[:] = [c for c in p.ledger if not (c.predicate.startswith(SELF_STEM) and c.subject == p.id)]
    assert shipped.content_hash() == uniform.content_hash()

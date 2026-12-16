"""Plan position `19c` -- MIGRATE, carrying `24d-ii`'s `capacity`, and the `travel_leg` ride-along.
`workplans/2026-09-18-governance-settlement-behaviour-plan_part2.md` "19c — MIGRATE" and "24d-ii —
CAPACITY"; the ruling is `RULINGS.yaml` RR-2 (*"must be able to build hearths and accept people who
move settlements"*; *"migration is a verb persons take"*).

What the position built, each asked of the real fold, the real MATTER barrier and the real gate:
  * THE RIDE-ALONG: a `travel_leg` ends at the next MATTER (`loop/matter.py`'s travel pass), the
    `MAT` half of `(Person, travel_leg)`'s `steps: [MAT, RES]`, emitting `travel.ended`. Before it
    nothing emptied the list and `decision/budget.py` charged every past leg in every season.
  * THE SPLIT: `contain` is where a person IS; `reside` (a Tenure kind, one live per person, minted
    by every builder) is where he LIVES. `move` re-homes the first and leaves the second; `migrate`
    makes the same journey and re-homes both (`loop/effects.py::_eff_migrate` argues the carrier).
  * `24d-ii`'s `capacity` -- `max(floor, the dwelling Sites at the rung and below)`, the floor on
    `rosters.yaml: capacity_floor` (`H-167`) -- landed with its first caller, `migrate`'s throttle:
    a NEWCOMER whose weight would take `population` past `capacity` is refused.

THE FALSIFIERS (the plan's own), and the control each carries:
  * after N moves and the legs' end, `len(travel_leg)` is 0 -- and the budget penalty is back to 0;
  * a `migrate` from chain `a` to chain `b` of the spine changes residence; a `move` does not;
  * a `migrate` into a rung at capacity refuses -- and the same act is admitted once a dwelling is
    BUILT there (RR-2's lever), while a `move` into the full rung is never refused;
  * a rung with no dwelling reads exactly the floor, never 0 (and the sweep reaches it); one more
    dwelling raises its capacity and every ancestor's by one; `capacity(` has a caller outside tests.
Every one was mutation-checked at the build (the throttle removed, the floor dropped, the count cut
to the rung's own Sites, the newcomer rule removed, population counted by presence): each went red.
"""

from __future__ import annotations

from ..data.fixtures import DEFAULT_FIXTURES
from ..data.matrix import WriteClass
from ..decision import budget
from ..harness import probes as P
from ..loop.driver import SeasonDriver, mint_token
from ..state.carriers import Act
import pytest

pytestmark = pytest.mark.flat_fold

TRAVELLER, STAYER = "p_low", "p_mid"          # both in `Hh` at build; only the first travels


def _world(builder=P.tiny_world, **fx):
    """`builder()` at the given fixture arms, its tick-0 MATTER barrier run."""
    fixtures = DEFAULT_FIXTURES
    for name, value in fx.items():
        fixtures = fixtures.sweep(name, value)
    w = builder(fixtures) if builder is P.tiny_world else builder()
    d = SeasonDriver(w)
    d.matter(mint_token(w, WriteClass.MATTER), [])
    return w, d


def _fold(w, d, *acts):
    """One RESOLVE pass, its Events logged as `season` logs them."""
    out = d.resolve(mint_token(w, WriteClass.ACTS), list(acts),
                    contest_max_depth=w.fixtures.get("contest_max_depth"))
    w.log.extend(out)
    return out


def _season(w, d):
    """The next season's MATTER barrier and nothing else: the tick advances, MATTER runs."""
    w.tick += 1
    return d.matter(mint_token(w, WriteClass.MATTER), [])


def _kinds(events):
    return [e.kind for e in events]


def _move(key, to, actor=TRAVELLER):
    return Act(id=key, actor=actor, verb="move", payload={"to": to})


# ======================================================================================
# 1 -- THE RIDE-ALONG: A LEG ENDS AT THE NEXT MATTER
# ======================================================================================

def test_19c_after_n_moves_the_legs_end_at_the_next_matter_and_the_penalty_returns_to_zero():
    """The plan's falsifier, *after N moves and the legs' end, `len(travel_leg)` is 0*, with the
    budget read BOTH sides of the end so the fix is observed where the defect bit (a write nobody
    reads would pass the length half alone -- `CLAUDE.md` §0.1 pt 1).

    Two moves in one season (`Hh` -> `S` -> `D`, each a strict ascent from a person-rung) lay two
    legs and cost two scenes; the next MATTER ends both in ONE write, emitting ONE `travel.ended`
    whose cause is the second move's `travel.moved` -- so the walk runs back to the act. CONTROLS:
    the person who never moved emits no `travel.ended` and keeps the full budget throughout; and the
    leg's end is not a return -- the traveller is still contained where the last leg took him."""
    w, d = _world()
    fx, k = w.fixtures, 5
    base = budget(w.persons[TRAVELLER], None, k, fx)
    assert base == budget(w.persons[STAYER], None, k, fx), "the two start unequal"
    first = _fold(w, d, _move("m1", "S"))
    second = _fold(w, d, _move("m2", "D"))
    assert _kinds(first) == _kinds(second) == ["travel.moved"], (_kinds(first), _kinds(second))
    traveller = w.persons[TRAVELLER]
    n = len(traveller.travel_leg)
    assert n == 2, traveller.travel_leg
    assert budget(traveller, None, k, fx) == base - n * fx.get("budget_leg_penalty") < base

    ended = [e for e in _season(w, d) if e.kind == "travel.ended"]
    assert traveller.travel_leg == [], traveller.travel_leg
    assert budget(traveller, None, k, fx) == base, "the distance penalty outlived its leg"
    assert len(ended) == 1, [e.kind for e in ended]
    assert ended[0].causes == [second[0].id], (ended[0].causes, second[0].id)
    assert budget(w.persons[STAYER], None, k, fx) == base
    home = next(t.object for t in traveller.tenures if t.kind == "contain" and t.live)
    assert home == "D", home

    # ... and a season with no move ends nothing: the pass is keyed on a leg, not on a person.
    assert not [e for e in _season(w, d) if e.kind == "travel.ended"]


def test_h140_a_move_to_where_the_mover_stands_is_refused_and_one_rung_up_moves():
    """B12a.15 (`H-140`; ruling A-81 consequence 1): a `move` whose `to` is the rung its mover already
    stands in is no journey -- it used to close his leg and open an identical one, pad `travel_leg`
    and publish `travel.moved`. It declines now, so the fold emits the row's refusal, `travel.blocked`,
    and writes nothing: his `contain` legs (the Tenure ids, not only the rung) and his `travel_leg` are
    what they were. CONTROL, same world and mover: one rung up (`Hh` -> `S`) is a journey and moves.
    The two keys are those whose draw succeeds, so the refusal read is the effect's, not a failed draw's."""
    w, d = _world()
    who = w.persons[TRAVELLER]
    stands = next(t.object for t in who.tenures if t.kind == "contain" and t.live)
    assert stands == "Hh", stands
    legs = [(t.id, t.object, t.live) for t in who.tenures if t.kind == "contain"]

    same = _fold(w, d, _move("same", stands))
    assert _kinds(same) == ["travel.blocked"], _kinds(same)
    assert [(t.id, t.object, t.live) for t in who.tenures if t.kind == "contain"] == legs
    assert who.travel_leg == []

    up = _fold(w, d, _move("m1", "S"))
    assert _kinds(up) == ["travel.moved"], _kinds(up)
    assert who.travel_leg == ["S"]
    assert next(t.object for t in who.tenures if t.kind == "contain" and t.live) == "S"


# ======================================================================================
# 2 -- RESIDENCE: EVERY BUILDER MINTS IT, `move` LEAVES IT, `migrate` RE-HOMES IT
# ======================================================================================

def _live(w, pid, kind):
    return [t for t in w.tenures if t.subject == pid and t.kind == kind and t.live]


def test_19c_every_builder_houses_every_person_where_he_stands():
    """`world_q.residence_of` reads ONE edge kind and never falls back to presence (its docstring),
    so a builder that forgot to mint would leave its people of no fixed abode -- and a `population`
    of zero under every rung. Asserted over every builder the season engine ships, with the person
    count `>= 1` so an empty world cannot pass, and residence EQUAL to presence at build: the two
    diverge only when somebody travels."""
    from ..harness import corpus_run as C, governance_spine as G, headless as HL
    from ..boot.realm import build_realm
    from ..harness import run_cases as R, scarce
    from ..queries import world_q
    case = next(c for c in R.load_cases("NPC") if str(c.get("scale")) == "person")
    for name, w in (("tiny_world", P.tiny_world()), ("spine", G.build(0)),
                    ("realm", build_realm(0)), ("headless", HL.build_world(0)),
                    ("scarce", scarce.build(0)), ("corpus", C.build_at(case, 0))):
        lives, stands = world_q.residence_of(w), world_q.home_of(w)
        assert len(w.persons) >= 1 and set(lives) == set(w.persons), (name, sorted(w.persons))
        # B21b.02 (the guards ship on): a guard is POSTED at its principal's rung and lives in the town above it (`seat_guards`: "a guard is posted at a door
        # and lives in the town"), so it is the one person whose residence is the settlement above where he stands; every other person lives where he stands.
        guards = {p for p in w.persons if p.startswith("cohort_guard_")}
        assert all(lives[g] == next(r for r in world_q.ancestry(w, stands[g]) if w.rungs[r].kind == "settlement") for g in guards), (name, guards)
        assert {p: lives[p] for p in lives if p not in guards} == {p: stands[p] for p in stands if p not in guards}, (
            name, {p: (lives.get(p), stands.get(p)) for p in w.persons if p not in guards and lives.get(p) != stands.get(p)})


def _build_dwelling(w, d, at, by, key="wd"):
    """A dwelling STOOD at `at` by the real acts `24e` built -- `create_record` of a works planning a
    `dwelling` there (its maker's `hold` minted with it), then `build` by the works' holder -- so the
    capacity a test reads was raised the way RR-2 says it rises (*"`found` is the throttle"*: the
    lever that lifts the bound), not planted."""
    made = _fold(w, d, Act(id=key, actor=by, verb="create_record",
                           payload={"record": key, "kind": "works",
                                    "subject_matter": {"plan": "dwelling", "at": at}, "rung": at,
                                    "stages": [(w.tick + 1, "term1", key)]}))
    # PLANTED, v9 IN-28 (`H-166` limit 1): the dwelling's price, `rosters.yaml: works_cost`, at the
    # works' rung, which `build` consumes -- so the store is where it was once the dwelling stands.
    r = w.rungs[at]
    r.stores = dict(r.stores or {})
    for kind, n in w.fixtures.get("works_cost")["dwelling"].items():
        r.stores[kind] = r.stores.get(kind, 0) + n
    built = _fold(w, d, Act(id=f"{key}:b", actor=by, verb="build", payload={"subject": key}))
    assert _kinds(made) == ["record.created"] and _kinds(built) == ["site.built"], (
        _kinds(made), _kinds(built))


def test_19c_a_migrate_from_chain_a_to_chain_b_changes_residence_and_a_move_does_not():
    """The plan's OBSERVABLE, on the governance spine's two disjoint chains: *a `migrate` from chain
    `a` to chain `b` changes residence; a `move` does not* -- and the plan's falsifier *a `move`
    leaves `residence` unchanged*, asserted on the SAME person, destination and world, so the verb is
    the only difference. The `move` re-homes presence and leaves the `reside` edge where it was; the
    `migrate` then re-homes residence, closing the old edge in the same write (exactly one live
    `reside` after, and the old one's `until` is this tick). `lr_hearth_b` is given room first -- a
    second dwelling, BUILT (section 3 is the refusal without it)."""
    from ..harness import governance_spine as G
    from ..queries import world_q
    w, d = _world(lambda: G.build(0))
    who, home, there = "lp_hearth_a", "lr_hearth_a", "lr_hearth_b"
    assert world_q.residence_of(w)[who] == world_q.home_of(w)[who] == home
    _build_dwelling(w, d, there, by="lp_hearth_b")
    assert world_q.population(w, there) + 1 <= world_q.capacity(w, there) == 2

    moved = _fold(w, d, _move("mv", there, actor=who))
    assert _kinds(moved) == ["travel.moved"], _kinds(moved)
    assert world_q.home_of(w)[who] == there, "the move did not re-home presence"
    assert world_q.residence_of(w)[who] == home, "a `move` changed where he lives"

    settled = _fold(w, d, Act(id="mg", actor=who, verb="migrate", payload={"to": there}))
    assert _kinds(settled) == ["residence.changed"], _kinds(settled)
    assert world_q.residence_of(w)[who] == there and world_q.home_of(w)[who] == there
    live = _live(w, who, world_q.RESIDE_KIND)
    assert [t.object for t in live] == [there], live
    ended = [t for t in w.tenures if t.subject == who and t.kind == world_q.RESIDE_KIND
             and not t.live]
    assert [(t.object, t.until) for t in ended] == [(home, w.tick)], ended
    # B22.08 close (`H-140`, `_eff_migrate`'s backstop): the `move` already stood him in `there`, so the `migrate` settles him and makes no second journey (one leg, the move's).
    assert w.persons[who].travel_leg == [there], "a migrant already standing in his destination made a second journey"


def test_19c_a_migrate_declines_where_it_changes_no_residence_and_where_the_ladder_refuses():
    """The effect's two declines, each emitting the `write` clause's `migrate.refused` and writing
    nothing: a migrant who already lives at the destination (a migration that changes no residence
    is none -- `H-140`'s shape, answered for this verb), and a destination the §10 ladder will not
    seat him in (a sibling PERSON-rung, `move`'s own decline). And the `path` clause, which emits
    `move`'s `travel.blocked` because it is the same fact: a destination with no containment path.
    CONTROL: the same migrant, the same fold, a destination he does not live in and can reach, is
    admitted -- so each refusal is its clause's and not the verb's. The control is ALSO the throttle's
    newcomer rule: `lr_settlement_a` is over capacity (three live under it, one dwelling), and he is
    one of the three, so settling there grows nothing and nothing refuses it."""
    from ..harness import governance_spine as G
    from ..queries import world_q
    w, d = _world(lambda: G.build(0))
    who = "lp_hearth_a"
    before = (world_q.residence_of(w)[who], list(w.persons[who].travel_leg))
    for key, to, kind in (("same", "lr_hearth_a", "migrate.refused"),
                          ("sideways", "lp_hearth_b", "migrate.refused"),
                          ("nowhere", "ls_hearth_b_dwelling", "travel.blocked")):
        out = _fold(w, d, Act(id=key, actor=who, verb="migrate", payload={"to": to}))
        assert _kinds(out) == [kind], (key, _kinds(out))
        assert (world_q.residence_of(w)[who], list(w.persons[who].travel_leg)) == before, key
    town = "lr_settlement_a"
    assert world_q.population(w, town) == 3 > world_q.capacity(w, town) == 1
    ok = _fold(w, d, Act(id="ok", actor=who, verb="migrate", payload={"to": town}))
    assert _kinds(ok) == ["residence.changed"], _kinds(ok)
    assert world_q.population(w, town) == 3, "a settler already under the town changed its count"


def test_c6_a_migrate_to_no_rung_or_to_a_rung_nobody_lives_in_is_refused_and_says_why():
    """S-R04.c6.01 (three refusals say why), each case's kind and clause asserted. An id that is no rung is the row's `path` clause failing: `travel.blocked` (the same fact
    `move`'s refusal states), the read `clause:path` False riding the Event. A rung kind people do not live in (the realm: its `room` reads True, since its dwellings are summed
    below it) is the effect's decline, `migrate.refused`, and the Event carries `(rung, lived_in, False)`; he stays where he lived and lays no leg. CONTROL: a lawful settlement
    seats him, and persons are conserved across all three acts."""
    from ..harness import governance_spine as G
    from ..queries import world_q
    w, d = _world(lambda: G.build(0))
    who, n_persons = "lp_hearth_a", len(w.persons)
    before = (world_q.residence_of(w)[who], world_q.home_of(w)[who], list(w.persons[who].travel_leg))
    seen = {}
    for key, to, kind in (("ghost", "zzz_no_such_rung", "travel.blocked"), ("realm", "lr_realm", "migrate.refused")):
        out = _fold(w, d, Act(id=key, actor=who, verb="migrate", payload={"to": to}))
        assert _kinds(out) == [kind], (key, _kinds(out))
        assert (world_q.residence_of(w)[who], world_q.home_of(w)[who], list(w.persons[who].travel_leg)) == before, key
        seen[key] = {(o.subject, o.predicate, o.value) for e in out for o in e.observed}
    assert (who, "clause:path", False) in seen["ghost"], seen["ghost"]
    assert ("lr_realm", "lived_in", False) in seen["realm"], seen["realm"]
    ok = _fold(w, d, Act(id="ok", actor=who, verb="migrate", payload={"to": "lr_settlement_a"}))
    assert _kinds(ok) == ["residence.changed"], _kinds(ok)
    assert len(w.persons) == n_persons


# ======================================================================================
# 3 -- THE THROTTLE: A FULL RUNG REFUSES A NEWCOMER, AND BUILDING IS THE LEVER
# ======================================================================================

def test_19c_a_migrate_into_a_rung_at_capacity_refuses_and_a_built_dwelling_admits_it():
    """The plan's FALSIFIER, *a `migrate` into a rung at capacity refuses*, on the spine -- whose
    hearths carry one dwelling each (`24d-i`'s decision (4)), so the capacity half runs where the
    residence half does. `lr_hearth_b` houses one (`lp_hearth_b`) under one dwelling: FULL. A newcomer
    from chain `a` is refused with the `write` clause's kind, and nothing moves -- not his residence,
    not his presence, not his leg. Then RR-2's loop, closed: the hearth's own holder BUILDS a second
    dwelling (`24e`'s acts; `build` never consults capacity), the capacity rises by one, and the SAME
    act is admitted. CONTROL: a `move` into the full hearth is admitted before anything is built --
    presence fills no house, so the throttle is `migrate`'s alone."""
    from ..harness import governance_spine as G
    from ..queries import world_q
    w, d = _world(lambda: G.build(0))
    who, full = "lp_hearth_a", "lr_hearth_b"
    assert world_q.population(w, full) == world_q.capacity(w, full) == 1
    before = (world_q.residence_of(w)[who], world_q.home_of(w)[who], list(w.persons[who].travel_leg))
    refused = _fold(w, d, Act(id="mg1", actor=who, verb="migrate", payload={"to": full}))
    assert _kinds(refused) == ["migrate.refused"], _kinds(refused)
    assert (world_q.residence_of(w)[who], world_q.home_of(w)[who],
            list(w.persons[who].travel_leg)) == before

    visitor = _fold(w, d, _move("mv", full, actor="lp_settlement_a"))
    assert _kinds(visitor) == ["travel.moved"], "a full rung refused a visitor"
    assert world_q.population(w, full) == 1, "a visitor was counted as a resident"

    _build_dwelling(w, d, full, by="lp_hearth_b")
    assert world_q.capacity(w, full) == 2
    admitted = _fold(w, d, Act(id="mg2", actor=who, verb="migrate", payload={"to": full}))
    assert _kinds(admitted) == ["residence.changed"], _kinds(admitted)
    assert world_q.residence_of(w)[who] == full and world_q.population(w, full) == 2
    again = _fold(w, d, Act(id="mg3", actor="lp_community_a", verb="migrate", payload={"to": full}))
    assert _kinds(again) == ["migrate.refused"], "the second newcomer found room that was taken"


def test_19c_the_throttle_on_the_populated_realm_admits_an_empty_hearth_once():
    """The same falsifier on `populated.build_realm(0)`, the world the plan names for the capacity
    half: one dwelling per hearth, and most of the 211 hearths empty. A person migrating into an
    EMPTY hearth in another settlement is admitted (capacity 1, nobody living there); a second
    newcomer into the same hearth is refused (one lives there now, one dwelling); and a `move` there
    by the second is admitted and leaves his residence where it was."""
    from ..boot.realm import build_realm
    from ..queries import world_q
    w, d = _world(lambda: build_realm(0))
    lives = world_q.residence_of(w)
    # ⚠ PLAN POSITION `24f`: THE FIRST TWO INDIVIDUALS, NOT THE FIRST TWO RESIDENTS. The realm now
    # seats one authored cohort per settlement (`cohorts.yaml`), and `cohort_set_s_...` sorts ahead
    # of `p_npc_...`. A cohort of weight 2 cannot move into a one-dwelling hearth at all -- `population
    # + weight` passes `capacity` on the first migration -- which is the throttle counting WEIGHT,
    # asserted below, and not the one-person-per-dwelling sequence this test is about.
    first, second = sorted(p for p in lives if not w.persons[p].is_cohort)[:2]
    town_of = {p: world_q.ancestry(w, lives[p])[1] for p in (first, second)}
    empty = next(r for r, rung in sorted(w.rungs.items())
                 if rung.kind == "hearth" and world_q.population(w, r) == 0
                 and town_of[first] not in world_q.ancestry(w, r)
                 and town_of[second] not in world_q.ancestry(w, r))
    assert world_q.capacity(w, empty) == 1
    ok = _fold(w, d, Act(id="r1", actor=first, verb="migrate", payload={"to": empty}))
    assert _kinds(ok) == ["residence.changed"], _kinds(ok)
    no = _fold(w, d, Act(id="r2", actor=second, verb="migrate", payload={"to": empty}))
    assert _kinds(no) == ["migrate.refused"], _kinds(no)
    assert world_q.residence_of(w)[second] == lives[second]
    visit = _fold(w, d, _move("r3", empty, actor=second))
    assert _kinds(visit) == ["travel.moved"] and world_q.residence_of(w)[second] == lives[second]
    # AND A COHORT IS THROTTLED BY ITS WEIGHT (`24f`): the next empty hearth houses one, and a
    # settlement's people -- weight 2 -- are refused there where a single newcomer was admitted.
    crowd = sorted(p for p in lives if w.persons[p].is_cohort)[0]
    # v9 IN-07 E4: `population` SUMS WEIGHT, NOT HEADS -- a rung housing a cohort (weight > 1) reads
    # more than the heads residing under it. (A headcount `settlements.housing` passes every other
    # line here, since the refusal below is the actor's own `weight` against an empty hearth.)
    under = set(world_q._subtree(w, lives[crowd]))
    heads = sum(1 for home in world_q.residence_of(w).values() if home in under)
    assert w.persons[crowd].weight > 1 and world_q.population(w, lives[crowd]) > heads
    spare = next(r for r, rung in sorted(w.rungs.items())
                 if rung.kind == "hearth" and world_q.population(w, r) == 0
                 and lives[crowd] not in world_q.ancestry(w, r))
    assert world_q.capacity(w, spare) == 1 < w.persons[crowd].weight
    refused = _fold(w, d, Act(id="r4", actor=crowd, verb="migrate", payload={"to": spare}))
    assert _kinds(refused) == ["migrate.refused"], _kinds(refused)


# ======================================================================================
# 4 -- `capacity` (`24d-ii`): THE FLOOR, THE STEP, AND A CALLER
# ======================================================================================

def test_24d_ii_a_rung_with_no_dwelling_reads_exactly_the_floor_and_the_sweep_reaches_it(monkeypatch):
    """`24d-ii`'s FALSIFIER: *a rung with zero dwellings returns exactly the floor, never 0* -- RR-2's
    stated reason for the floor. `tiny_world` stands no dwelling anywhere, so every rung's capacity
    IS the floor; and `H-167`'s three sweep arms are executed through `Fixtures.sweep`, so the floor is
    read through the fixture a sweep reaches (the `zero` arm is RR-2's refused reading, the control:
    a dwelling-less rung then houses nobody, and a newcomer is refused where the default admits).
    B12c.21: the `found` that makes the new rung is drawn (`a task`), so its band is planted at `Success` on `works_outlay`'s control."""
    from ..queries import world_q
    from .test_works_founding import plant_band
    plant_band(monkeypatch)
    for floor, expect in ((None, 1), (0, 0), (2, 2)):
        fx = {} if floor is None else {"capacity_floor": dict(DEFAULT_FIXTURES.get("capacity_floor"),
                                                              dwelling=floor)}
        w, d = _world(**fx)
        assert not [s for s in w.sites.values() if s.kind == world_q.DWELLING_KIND]
        for rung in ("Hh", "S", "D", "R"):
            assert world_q.capacity(w, rung) == expect, (floor, rung)
        # A hearth FOUNDED under `S` by `24e`'s acts: no dwelling, nobody living there. `p_king`
        # lives at `R`, above it, so he is a newcomer to it: the floor alone decides whether a
        # dwelling-less place can take anyone -- admitted at 1 and 2, refused at the control.
        made = _fold(w, d, Act(id="wf", actor="p_high", verb="create_record",
                               payload={"record": "wf", "kind": "works", "rung": "S",
                                        "subject_matter": {"plan": "hearth", "at": "S"},
                                        "stages": [(w.tick + 1, "term1", "wf")]}))
        founded = _fold(w, d, Act(id="f", actor="p_high", verb="found", payload={"subject": "wf"}))
        assert _kinds(made) == ["record.created"] and _kinds(founded) == ["rung.founded"]
        new = next(r for r in world_q.descendants(w, "S") if r.endswith(":wf"))
        assert world_q.capacity(w, new) == expect and world_q.population(w, new) == 0, floor
        out = _fold(w, d, Act(id="k", actor="p_king", verb="migrate", payload={"to": new}))
        want = "residence.changed" if expect >= 1 else "migrate.refused"
        assert _kinds(out) == [want], (floor, _kinds(out))


def test_24d_ii_one_more_dwelling_raises_capacity_at_the_rung_and_every_ancestor_by_one_step():
    """`24d-ii`'s FALSIFIER: *one more dwelling under a rung raises its capacity and every
    ancestor's by the same step* -- which is what makes the rung's OWN dwelling count (`descendants`
    excludes the rung; `capacity` unions it back in) and a count over the whole subtree. On the spine
    every rung of chain `b` holds `lr_hearth_b`'s dwelling, so each reads at least the floor by its
    Sites; one more BUILT at `lr_hearth_b` raises all seven of chain `b` and the realm by exactly one,
    and CONTROL -- chain `a`, which shares only the realm, does not move."""
    from ..harness import governance_spine as G
    from ..queries import world_q
    w, d = _world(lambda: G.build(0))
    chain_b = world_q.ancestry(w, "lr_hearth_b")
    chain_a = [r for r in world_q.ancestry(w, "lr_hearth_a") if r not in chain_b]
    assert len(chain_b) == 7 and len(chain_a) == 6, (chain_b, chain_a)
    before = {r: world_q.capacity(w, r) for r in chain_b + chain_a}
    _build_dwelling(w, d, "lr_hearth_b", by="lp_hearth_b")
    after = {r: world_q.capacity(w, r) for r in chain_b + chain_a}
    assert all(after[r] == before[r] + 1 for r in chain_b), (before, after)
    assert all(after[r] == before[r] for r in chain_a), (before, after)


# ======================================================================================
# 5 -- v9 IN-45 `migrate`: THE DESTINATION CHANNEL (H-168 limit 1), THROUGH THE REAL FORMATION
# ======================================================================================
# `to` binds the question's referent, so before this a computed `migrate` aimed wherever the person
# was asked about -- most often his own residence, refused every time (H-168 limit 1). The channel is
# `queries/world_q.py::places_named`: the Rungs his OWN ledger names, the ladder seats him in, and he
# does not already live under, stamped on the question he answers as `Rung` (IN-53 D1's partition);
# `migrate` declares `referent_class: Rung`. Every act below is COMPUTED -- `questions_for`, the real
# `opening_set`, the real `pack_scenes` -- and folded by the real RESOLVE. Hand-built worlds only;
# no test here asserts anything about the seed-0 realm (v9 §0.5).
# MUTATIONS, run at the build 2026-10-16. Each went RED, then was restored byte-exact and went GREEN:
#   * `places_named` returning `()` (the channel's source disabled) -> the first test RED (no
#     `migrate` forms on the place he was told of);
#   * `migrate`'s `referent_class: Rung` deleted from `verb_table.yaml` -> the second test RED (a
#     computed `migrate` forms on his own residence again);
#   * `_eff_migrate`'s capacity decline disabled (`newcomer and` -> `False and`) -> the first test
#     RED (the computed act into the full hearth executes);
#   * `_derive_operand`'s document gate removed (`and (q is None or subject in q.referents)`) -> the
#     third test RED (`to` re-aimed at the petition's addressee).

from ..decision import assemble as _assemble
from ..decision import options as _options
from ..decision.choose import pack_scenes as _pack
from ..state.carriers import Claim as _Claim
from ..state.ids import H as _H

WHO, HOME, TOWN, THERE = "lp_hearth_a", "lr_hearth_a", "lr_settlement_a", "lr_hearth_b"


def _told_of(w, pid, *rungs):
    """`pid` holds a firsthand claim about each of `rungs` -- a larder he saw (`stores:grain`), the
    ledger state a witnessed `stores.changed` leaves -- planted, so the cause is controlled."""
    p = w.persons[pid]
    for i, r in enumerate(rungs):
        p.ledger.append(_Claim(f"told:{pid}:{i}:{w.tick}", pid, r, "stores:grain", 8, w.tick,
                               "firsthand", 100, "own"))


def _asked(w, pid):
    from ..queries import world_q
    return world_q.questions_for(w, w.persons[pid], since=(w.tick, 0))


def _computed_migrations(w, pid, q=None):
    """The `migrate` acts `pid` forms on `q` -- by default the question he answers first, which the
    classed referents ride (`questions_for`'s `_stamped`) -- through the real `opening_set`, packed
    by the real `pack_scenes`."""
    p = w.persons[pid]
    if q is None:
        qs = _asked(w, pid)
        if not qs:
            return []
        q = qs[0]
    cands = [c for c in _options.opening_set(p, _assemble(p, q, 12), q, w.fixtures)
             if c.verb == "migrate"]
    mint = lambda who, verb, subj: _H(w.world_seed, w.tick, who, f"act:{verb}:{subj}")
    return [a for s in _pack(p, cands, 99, w.fixtures, mint) for a in s.acts]


def test_in45_a_computed_migrate_reaches_a_place_he_was_told_of_and_its_capacity_refusal():
    """THE CHANNEL, CAUSE CONTROLLED. `lp_hearth_a` is told of `lr_hearth_b` (the other chain's
    hearth), of his own hearth, of the town above it, and of another person. `places_named` offers
    exactly `lr_hearth_b`: his residence and what he lives under are not ANOTHER place, and a
    person's rung is no place to live. The computed `migrate` carries `to = lr_hearth_b`.
      * `lr_hearth_b` is FULL (one dwelling, one resident), so the computed act is refused by
        the CAPACITY throttle -- since v10 REM-29 the `room` conjunct at admission, `has_room` (section
        6) -- reached by a computed act, not only by section 3's hand-built ones, and nothing moves.
      * RR-2's lever: its holder BUILDS a second dwelling, and next season the same person's computed
        `migrate` executes there: `residence.changed`, and he lives at `lr_hearth_b`.
    CONTROL: a person told of nothing forms no `migrate` at all."""
    from ..harness import governance_spine as G
    from ..queries import world_q
    w, d = _world(lambda: G.build(0))
    _told_of(w, WHO, THERE, HOME, TOWN, "lp_hearth_b")
    assert world_q.places_named(w, w.persons[WHO]) == (THERE,)
    assert world_q.places_named(w, w.persons["lp_community_b"]) == ()
    assert _computed_migrations(w, "lp_community_b") == []

    (full,) = _computed_migrations(w, WHO)
    assert full.payload.get("to") == THERE == full.payload.get("subject"), full.payload
    assert world_q.population(w, THERE) + w.persons[WHO].weight > world_q.capacity(w, THERE)
    assert _kinds(_fold(w, d, full)) == ["migrate.refused"]
    assert world_q.residence_of(w)[WHO] == HOME and w.persons[WHO].travel_leg == []

    _build_dwelling(w, d, THERE, by="lp_hearth_b")
    _season(w, d)
    _told_of(w, WHO, THERE)
    (room,) = _computed_migrations(w, WHO)
    assert room.payload.get("to") == THERE and room.id != full.id, (room, full)
    assert _kinds(_fold(w, d, room)) == ["residence.changed"]
    assert world_q.residence_of(w)[WHO] == THERE
    # ... and once he lives there it is no longer ANOTHER place: nothing forms on it again.
    assert THERE not in world_q.places_named(w, w.persons[WHO])


def test_in45_a_computed_migrate_never_forms_on_the_residence_it_would_change_nothing_at():
    """THE CONTROL H-168 limit 1 measured: a question whose referent IS his own residence (a claim
    about his hearth landing) forms no `migrate` -- the row forms only on `Rung`-classed referents,
    and what he lives under is never one. Asserted on the formed acts AND by folding whatever forms,
    so a `migrate` into his own residence that formed and executed fails twice."""
    from ..harness import governance_spine as G
    from ..queries import world_q
    w, d = _world(lambda: G.build(0))
    _told_of(w, WHO, HOME, TOWN)
    qs = _asked(w, WHO)
    assert any(HOME in q.referents for q in qs), [q.referents for q in qs]   # anti-vacuity
    acts = [a for q in qs for a in _computed_migrations(w, WHO, q=q)]
    assert [a.payload.get("to") for a in acts if a.payload.get("to") in (HOME, TOWN)] == [], acts
    executed = [a for a in acts if "residence.changed" in _kinds(_fold(w, d, a))]
    assert executed == [] and world_q.residence_of(w)[WHO] == HOME


def test_in45_a_document_the_question_is_about_does_not_re_aim_a_classed_destination():
    """THE REFERENT RULE, ONE PARTITION OVER. The question he answers is about a PETITION he holds,
    addressed to `lp_hearth_b` (`record_sourced_operands.petition: {to: to}` answers `to` on it), and
    `lr_hearth_b` rides it as a `Rung`. The `migrate` formed on the place carries `to = lr_hearth_b`,
    not the petition's addressee: a document answers acts ON it, never an act on a classed referent.
    CONTROL: a `petition` formed on the same question is still addressed by the document -- READ, SINCE v10
    REM-24 (B10-05), WITH `petition`'S `referent_class: Person` BLANKED IN-PROCESS (the REM-23 formation this
    control was written against): `petition` declares `Person` and forms on a Person-classed referent alone, and
    a classed row skips the reader of the document the question is about, so under the shipped table the same
    question forms NO `petition` (asserted below, and in `test_information_cluster.py::
    test_rem24_a_question_about_a_sheet_forms_no_petition_under_the_shipped_class`)."""
    import dataclasses
    from unittest import mock
    from ..harness import governance_spine as G
    from ..loop.witness import content_value
    from ..state.carriers import Question, Record
    w, d = _world(lambda: G.build(0))
    p = w.persons[WHO]
    sm = {"terms": HOME, "to": ["lp_hearth_b"], "from": HOME}
    w.records["rec_p"] = Record("rec_p", HOME, "petition", subject_matter=sm)
    p.ledger.append(_Claim("c_pet", WHO, "rec_p", "content:petition", content_value(sm), 0,
                           "firsthand", 100, "own"))
    q = Question("q:claim:c_pet", "claim_landed", ("rec_p",), "c_pet", classes=((THERE, "Rung"), (THERE, "Settlement")))     # B12c.14: `migrate` declares `Settlement`
    (mg,) = _computed_migrations(w, WHO, q=q)
    assert mg.payload.get("to") == THERE, mg.payload
    assert [c for c in _options.opening_set(p, _assemble(p, q, 12), q, w.fixtures)
            if c.verb == "petition"] == []
    table = {**_options.VERB_TABLE,      # v12 B25.05: the REM-23 formation blanks `counterparty_class` too, so `to` keeps the document's reading
             "petition": dataclasses.replace(_options.VERB_TABLE["petition"], referent_class="", counterparty_class="")}
    with mock.patch.object(_options, "VERB_TABLE", table):
        pet = [c for c in _options.opening_set(p, _assemble(p, q, 12), q, w.fixtures)
               if c.verb == "petition"]
    assert pet and all(c.operands.get("to") == "lp_hearth_b" for c in pet), pet


# ======================================================================================
# 6 -- v10 REM-29 (B10-06, `-08` AM-A-15): ROOM IS A CONJUNCT THE MIGRANT LEARNS FROM
# ======================================================================================
# RR-2's throttle was a decline hidden in `_eff_migrate`'s body: the refusal carried no read of it, so
# a migrant refused for room re-formed the same `migrate` into the same full rung round after round.
# `room` is now a `relation` stem (`data/requires.py: REQUIRES_STEMS`, a `CELL_STEMS` member) on
# `migrate`'s cell, answered by `queries/world_q.py::has_room` -- the one owner, which `_eff_migrate`'s
# decline also calls. The route under test: the fold refuses AT ADMISSION on the `room` conjunct, its
# read `(to, "room:<actor>", False)` rides `Event.observed`, the real WITNESS deposits it into the
# actor's own ledger (`observation_deposit_mode: actor`), and `epistemic.belief_contradicts` -- through
# `LedgerReader.read`'s plain `(subject, predicate)` match (the home's `[UNVERIFIED]` branch, observed
# here by the decline itself) -- declines his next `migrate` there.
# MUTATIONS, run at the build. Each went RED, then was restored byte-exact and went GREEN:
#   * the deposit dropped (`loop/witness.py` skipping a `room` read beside `WORLD_ONLY_STEMS`) ->
#     `test_rem29_a` RED (no claim lands; the test's own `none` arm shows he then re-forms it);
#   * the `room` conjunct and its refusal key deleted from `migrate`'s row (the key alone left is a
#     loader refusal) -> `test_rem29_a` RED (the refusal is the effect's again and carries no `room`
#     read); every older test in this file stays green, the refusal kind being the same;
#   * `_eff_migrate` keeping its own inline throttle (`ancestry`/`population`/`capacity` imported by
#     name at module level, the pre-REM-29 code) instead of calling `has_room` -> `test_rem29_b` RED
#     (the patched leaf reaches the conjunct, and the effect still declines) and
#     `test_24d_ii_capacity_has_a_caller_outside_the_tests` (retired since) RED.

from unittest import mock as _mock

from ..data.requires import UNKNOWN as _UNKNOWN
from ..data.requires import Observation as _Obs


def _witness(w, d, events):
    """The WITNESS barrier on `events`, as `season` runs it after each round's RESOLVE."""
    return d.witness(mint_token(w, WriteClass.INTERIOR), list(events))


def _migrations_to(w, pid, dest):
    """Every `migrate` act `pid` forms to `dest` over EVERY question he is asked now, and the number
    of those questions that carry `dest` as a `Rung`-classed referent (the stamp the row forms on)."""
    carried, acts = 0, []
    for q in _asked(w, pid):
        if (dest, "Rung") in tuple(q.classes or ()):
            carried += 1
        acts += [a for a in _computed_migrations(w, pid, q=q) if a.payload.get("to") == dest]
    return carried, acts


def _refused_once_and_witnessed(w, d):
    """`WHO` told of the full `THERE`, his computed `migrate` folded and refused, and the refusal's
    Events through the real WITNESS. Returns the refusal Event."""
    from ..queries import world_q
    _told_of(w, WHO, THERE)
    assert world_q.population(w, THERE) + w.persons[WHO].weight > world_q.capacity(w, THERE)
    assert world_q.has_room(w, WHO, THERE) is False
    (first,) = _computed_migrations(w, WHO)
    assert first.payload.get("to") == THERE, first.payload
    out = _fold(w, d, first)
    assert _kinds(out) == ["migrate.refused"], _kinds(out)
    _witness(w, d, out)
    return out[0]


def test_rem29_a_a_refusal_for_room_is_learned_and_his_next_deliberation_forms_no_migrate_there():
    """THE FALSIFIER (rem-02 §2.3 REM-29). Into a full rung the first computed `migrate` is refused
    with `Event.observed` carrying `room:<actor>` False on the destination; WITNESS deposits that read
    into HIS ledger; and at the next deliberation -- the place still stamped on his question, so the
    row is offered it -- he forms no `migrate` to it, this round and next season.
    MUTATION, in the test: the same world at `observation_deposit_mode: none` (`H-122`'s control arm,
    the deposit dropped) -- no claim lands, and he forms the same `migrate` again.
    CONTROL: another person, told of the same full rung and never refused there, still forms it -- the
    belief is the migrant's own (AX-2), not a filter on world truth."""
    from ..harness import governance_spine as G
    w, d = _world(lambda: G.build(0))
    ev = _refused_once_and_witnessed(w, d)
    room = f"room:{WHO}"
    assert _Obs(THERE, room, False) in ev.observed, ev.observed
    held = [c for c in w.persons[WHO].ledger if (c.subject, c.predicate) == (THERE, room)]
    assert [c.value for c in held] == [False], held
    carried, again = _migrations_to(w, WHO, THERE)
    assert carried >= 1, "anti-vacuity: no question carries the full rung as a Rung"
    assert again == [], again
    _season(w, d)
    _told_of(w, WHO, THERE)
    carried, later = _migrations_to(w, WHO, THERE)
    assert carried >= 1 and later == [], later

    other = "lp_community_a"
    _told_of(w, other, THERE)
    _c, theirs = _migrations_to(w, other, THERE)
    assert theirs, "the control formed nothing: the decline would be a filter, not his belief"

    w0, d0 = _world(lambda: G.build(0))
    w0.fixtures = w0.fixtures.sweep("observation_deposit_mode", "none")
    _refused_once_and_witnessed(w0, d0)
    assert not [c for c in w0.persons[WHO].ledger if c.predicate == room]
    carried, reformed = _migrations_to(w0, WHO, THERE)
    assert carried >= 1 and reformed, "with the deposit dropped he did not re-form it"


def test_rem29_b_has_room_is_the_one_owner_the_conjunct_and_the_effect_both_read():
    """ONE OWNER, OBSERVED BY MOVING IT. `world_q.capacity` patched to house everyone: the fold then
    ADMITS the computed `migrate` into the full rung -- which requires BOTH the `room` conjunct
    (`WorldReader.read` -> `has_room`) and `_eff_migrate`'s decline (-> `has_room`) to read through the
    patched leaf; an inline copy of the throttle in the effect, binding its own `capacity`, would still
    decline. CONTROL: unpatched, the same act is refused and the reader answers False; UNKNOWN for a
    subject that is no rung and an actor who is no person (`ID-5`)."""
    from ..harness import governance_spine as G
    from ..loop.effects_shared import EFFECTS
    from ..queries import world_q
    from ..state.gate import NO_CHANGE
    w, d = _world(lambda: G.build(0))
    _told_of(w, WHO, THERE)
    (act,) = _computed_migrations(w, WHO)
    reader = world_q.WorldReader(w, WHO)
    assert reader.read(THERE, f"room:{WHO}") is False
    assert reader.read("no-such-rung", f"room:{WHO}") is _UNKNOWN
    assert reader.read(THERE, "room:no-such-person") is _UNKNOWN
    assert EFFECTS["migrate"](w, act) is NO_CHANGE
    with _mock.patch.object(world_q, "capacity", lambda _w, _r: 10 ** 6):
        assert reader.read(THERE, f"room:{WHO}") is True
        assert EFFECTS["migrate"](w, act) is not NO_CHANGE
        assert _kinds(_fold(w, d, act)) == ["residence.changed"]
    assert world_q.residence_of(w)[WHO] == THERE

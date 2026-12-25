"""`14_VERBS_MILITARY_C` (the muster), B22.19 to B22.23: the one reader of an army's state as its commander may command it, the levy as a task row on `command`, the roll that outlives its holder and the armies the
world is made with, each asked of the real fold on `build_realm(0)`.

The falsifier is FA's seatless-member probe (`test_fa_levy_through_the_seat.py`): a Varfell member who sits in no seat shares the Duke's faction and so the cohorts `raisable_by` lists, and a reader
that asked `raisable_by` alone would hand him room to raise; `army_state` asks `may_levy` through his muster seat.
"""
from __future__ import annotations

import importlib

import pytest

from dataclasses import replace

from engine.season.boot.realm import build_realm
from engine.season.tests._dispatch_realm import armyless_fixtures, undrawn
from engine.season.data.fixtures import REALM_FIXTURES
from engine.season.data.matrix import Step, WriteClass
from engine.season.decision.options import opening_set
from engine.season.decision.sheet import View
from engine.season.harness import military_menu as MM
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.loop.matter import _die
from engine.season.queries import world_q
from engine.season.state import gate
from engine.season.state.carriers import Act


# by name and inside the call: `engine/` imports no module code, and `test_engine_does_not_import_systems` imports every file here
def _armyrecord():
    return importlib.import_module("modules.mass_battle.armyrecord")


def _recruitment():
    return importlib.import_module("modules.mass_battle.troop_types.recruitment")

VARFELL, DUKE, UNSEATED = "fac_varfell", "p_npc_052", "p_npc_002"
DUKE_SEAT = "off_duke_varfell"
ARMY_VERBS = ("recruit", "form_unit", "assign_troops", "disband_unit", "discharge_troops", "order_unit")


def _fold(w, *acts) -> list:
    d = SeasonDriver(w)
    w.step, w.frozen = Step.RESOLVE, False
    ev = d.resolve(mint_token(w, WriteClass.ACTS), list(acts), 2)
    w.log.extend(ev)
    return [e.kind for e in ev]


@pytest.mark.flat_fold          # the fold's eligibility, not the task draw
def test_army_state_reads_the_cohorts_the_seat_may_levy():
    w = build_realm(0, fixtures=armyless_fixtures())     # B22.33: the realm holds armies; this world mints the one it asks of
    assert "record.created" in _fold(w, MM.act_for(w, DUKE, "create_record"))
    rid = world_q.army_of(w, VARFELL)
    assert world_q.faction_holding(w, UNSEATED) == VARFELL and not w.seat_holds(UNSEATED), "fixture: a Varfell member who sits in no seat"
    reach = [c for c, x in w.persons.items() if x.is_cohort and x.weight > 1 and world_q.raisable_by(w, c, VARFELL)]
    assert reach, "vacuous unless the faction may raise some cohort"
    duke, unseated = world_q.army_state(w, rid, DUKE), world_q.army_state(w, rid, UNSEATED)
    assert {c for c, _t, _n in duke["raise"]} and not unseated["raise"], "the seat decides which cohorts he may levy, not the faction he belongs to"
    assert duke["muster_room"] is True and unseated["muster_room"] is False and duke["surplus"] is False
    assert duke["raise"] == MM.menu(w, DUKE).raise_, "the menu reads the same state"
    for who, state in ((DUKE, duke), (UNSEATED, unseated)):       # the grammar's stem answers the same state, `room`'s shape (`<stem>:<actor>`)
        assert world_q.WorldReader(w, who).read(rid, f"muster_room:{who}") is state["muster_room"]
        assert world_q.WorldReader(w, who).read(rid, f"surplus:{who}") is state["surplus"]



# ------------------------------------------------------------------------------------------------ B22.21: the levy is drawn
def _duke_with_army(w=None):
    w = w or build_realm(0, fixtures=armyless_fixtures())      # B22.33: the realm holds armies; this world mints its own
    with undrawn(w):
        assert "record.created" in _fold(w, MM.act_for(w, DUKE, "create_record"))
    return w, world_q.army_of(w, VARFELL)


def _cohort(w):
    res = world_q.residence_of(w)
    return sorted(p for p, x in w.persons.items() if x.is_cohort and x.weight > 1 and world_q.holder_faction_of(w, res[p]) == VARFELL)[0]


def _folded(w, *acts) -> list:
    d = SeasonDriver(w)
    w.step, w.frozen = Step.RESOLVE, False
    ev = d.resolve(mint_token(w, WriteClass.ACTS), list(acts), 2)
    w.log.extend(ev)
    return ev


def test_a_levy_has_four_bands():
    """A spoken levy of 60 from one cohort, 200 acts on one army (each folded from the same record): the draw lands in all four bands, and the men on the roll are 60, 60, 30 and 0 by band
    (`task_fraction`: Overwhelming and Success all, Partial half, Failure nobody and a `levy.shirked` Event). THE FALSIFIER: `share` ignored in the effect raises 60 at a Partial; the control, the rows
    out of `graded_tasks`, raises 60 every time."""
    w, rid = _duke_with_army()
    base, cohort, seen = w.records[rid].subject_matter, _cohort(w), {}
    for i in range(200):
        out = _folded(w, Act(id=f"lv{i}", actor=DUKE, verb="recruit", payload={"subject": rid, "cohort": cohort, "troop_type": "levy", "count": 60}, via=DUKE_SEAT))
        (e,) = [e for e in out if e.kind in ("army.recruited", "levy.shirked")]
        seen.setdefault(e.degree, set()).add(sum(n for _c, _t, n in w.records[rid].subject_matter["trained"]))
        w.records[rid].subject_matter = base
    assert seen == {"Overwhelming": {60}, "Success": {60}, "Partial": {30}, "Failure": {0}}, seen


def test_a_named_discharge_is_scaled_by_its_band():
    """W5 (v17 ARMY/2): a spoken discharge of 100 sends home 100 at a whole success, 50 at a Partial and nobody at a Failure, as the unnamed step is scaled. THE FALSIFIER: the named form passing
    its `count` unscaled sends 100 home at a Partial."""
    w, rid = _duke_with_army()
    cohort = _cohort(w)
    with undrawn(w):
        assert "army.recruited" in _fold(w, Act(id="dc_r", actor=DUKE, verb="recruit", payload={"subject": rid, "cohort": cohort, "troop_type": "levy", "count": 200}, via=DUKE_SEAT))
    base, seen = w.records[rid].subject_matter, {}
    for i in range(200):
        out = _folded(w, Act(id=f"dc{i}", actor=DUKE, verb="discharge_troops", payload={"subject": rid, "cohort": cohort, "troop_type": "levy", "count": 100}, via=DUKE_SEAT))
        (e,) = [e for e in out if e.kind in ("army.discharged", "discharge.balked")]
        seen.setdefault(e.degree, set()).add(200 - sum(n for _c, _t, n in w.records[rid].subject_matter["trained"]))
        w.records[rid].subject_matter = base
    assert seen == {"Overwhelming": {100}, "Success": {100}, "Partial": {50}, "Failure": {0}}, seen


def test_a_half_success_on_an_order_keeps_the_first_field_that_differs():
    """W5 (v17 ARMY/2): a Partial `order_unit` sets the first ordered field that differs from the unit's row, so an order that changes only the standing order is not refused. THE FALSIFIER: a Partial
    that keeps role and posture alone leaves nothing to do and refuses it."""
    from engine.dice_engine.dice_engine import Degree
    from engine.season.queries.inputs import ArmyCommand
    A = _armyrecord()
    rec = A.form(A.raised(A.new("fac_varfell"), "c1", "levy", 60), "screen", "levy")
    order = lambda **args: A.apply(ArmyCommand(rec, "order", {"name": "screen", "band": Degree.PARTIAL, **args}))["units"][0]
    orders = (("own_strength:0.4", {"stance": "retreat"}),)
    got = order(standing_orders=orders)
    assert got["standing_orders"] == orders, got
    got = order(posture="hold", standing_orders=orders)
    assert (got["posture"], got["standing_orders"]) == ("hold", ()), ("one field, the first that differs", got)
    assert order(role=rec["units"][0]["role"], posture="hold")["posture"] == "hold", "a field that does not differ is passed over"
    with pytest.raises(ValueError):
        order(role=rec["units"][0]["role"])


def _witnessed(w, d, events):
    w.step, w.frozen = Step.WITNESS, False
    d.witness(mint_token(w, WriteClass.INTERIOR), events)


def _formed_on(w, who, rid) -> set:
    """The army verbs `who` forms on the army `rid`, through the real `opening_set` over the questions his ledger gives him."""
    p = w.persons[who]
    return {c.verb for q in world_q.questions_for(w, p) for c in opening_set(p, View(p.id, [], w.fixtures.get("view_k")), q, w.fixtures)
            if c.verb in ARMY_VERBS and c.subject == rid}


@pytest.mark.flat_fold
def test_a_commander_at_strength_does_not_call_the_levy_again():
    """The doctrine's step raises the army to its target, and the Event says so (`muster_room:<actor>` False): his ledger holds it, and he forms no `recruit` on that army again, where a commander who never
    read it forms it and the fold refuses it. THE FALSIFIER, planted: the Observation dropped from the Event before WITNESS, and the Duke forms `recruit` and is refused on `muster_room`'s ground
    (the module has nothing to raise) in the next season."""
    for dropped in (False, True):
        w, rid = _duke_with_army()
        d = SeasonDriver(w)
        assert "recruit" in _formed_on(w, DUKE, rid), "control: a commander who has read nothing is offered the levy"
        out = _folded(w, Act(id="lv1", actor=DUKE, verb="recruit", payload={"subject": rid}, via=DUKE_SEAT))
        assert [e.kind for e in out] == ["army.recruited"] and _armyrecord().by_type(w.records[rid].subject_matter), "the step raised men"
        if dropped:
            out = [replace(e, observed=tuple(o for o in e.observed if not o.predicate.startswith("muster_room"))) for e in out]
        _witnessed(w, d, out)
        w.tick += 1
        assert ("recruit" in _formed_on(w, DUKE, rid)) is dropped, (dropped, _formed_on(w, DUKE, rid))
        again = _folded(w, Act(id="lv2", actor=DUKE, verb="recruit", payload={"subject": rid}, via=DUKE_SEAT))
        assert [e.kind for e in again] == ["recruit.refused"], "the fold refuses what the step has nothing to do for"


# ------------------------------------------------------------------------------------------------ B22.22: the roll outlives its holder
def _army_of_600_whose_duke_has_fallen(seasons=2):
    """The Duke mints Varfell's army, which holds 600 men of two cohorts on its roll; he dies; `seasons` pass. Returns `(w, rid, heir)`, the heir another Varfell leader who may wage."""
    w, rid = _duke_with_army()
    cohorts = [c for c, _wt, _s in MM.cohorts_raisable(w, DUKE)][:2]
    rec = w.records[rid]
    rec.subject_matter = _armyrecord().raised(_armyrecord().raised(rec.subject_matter, cohorts[0], "levy", 300), cohorts[1], "levy", 300)
    heir = next(p for p in world_q.leaders(w, VARFELL) if p != DUKE and gate.may_wage(w, p, VARFELL))
    w.step = Step.MATTER
    w._emitted_by_write = []
    _die(w, mint_token(w, WriteClass.MATTER), DUKE)
    w.log.extend(w._emitted_by_write)
    assert DUKE not in w.persons and world_q.army_of(w, VARFELL) is None, "fixture: the army stands unheld"
    w.tick += seasons
    return w, rid, heir


def _a_thinned_roll(seasons=2):
    """`_army_of_600_whose_duke_has_fallen`, at the first world seed whose draws left the roll thinned and not gone (the roll's value is the seed's, so a test that reads a thinned one names it)."""
    w, rid, heir = _army_of_600_whose_duke_has_fallen(seasons)
    w.world_seed = next(s for s in range(200) if 0 < sum(world_q.present_strength(replace_seed(w, s), rid).values()) < 600)
    return w, rid, heir


def replace_seed(w, seed):
    w.world_seed = seed
    return w


def test_a_leaderless_army_disperses_when_read():
    """An army of 600 whose holder fell two seasons ago: its strength read at 50 world seeds takes several values, 600 at some and less at another (the keyed graded draw of each season, composed), with
    `leaderless_dispersal` at the control (None) the army is 600 at every seed, and the Record itself is untouched by any read."""
    w, rid, _heir = _army_of_600_whose_duke_has_fallen()
    written = w.records[rid].subject_matter
    seen = set()
    for seed in range(50):
        w.world_seed = seed
        seen.add(sum(world_q.present_strength(w, rid).values()))
    assert len(seen) > 2 and 600 in seen and min(seen) < 600, sorted(seen)
    assert w.records[rid].subject_matter == written, "a read writes nothing"
    w.fixtures = w.fixtures.sweep("leaderless_dispersal", None)
    assert {sum(world_q.present_strength(w, rid).values()) for seed in range(50) if setattr(w, "world_seed", seed) is None} == {600}, "the control disperses nobody"


def test_a_successor_takes_up_the_roll():
    """The next leader of the faction who may wage, minting its army, takes up the old roll: `record.taken_up`, no second Record, `army_of` the old id, held by him, and the cohort's room is the cap less
    the men still on the roll (a number between 0 and the whole, the roll read at the season's draw)."""
    w, rid, heir = _a_thinned_roll()
    alive = world_q.present_strength(w, rid)["levy"]
    assert 0 < alive < 600, "fixture: the roll came back thinned"
    with undrawn(w):                   # the take-up is a `create_record`, drawn like the mint
        out = _folded(w, MM.act_for(w, heir, "create_record"))
    assert [e.kind for e in out] == ["record.taken_up"], [e.kind for e in out]
    assert world_q.army_of(w, VARFELL) == rid and world_q.hold_force(w, rid).subject == heir
    assert len([r for r in w.records.values() if r.kind == "army"]) == 1, "nothing was minted"
    left = sum(n for _c, _t, n in w.records[rid].subject_matter["trained"])
    assert left == alive and 0 < left < 600, (left, alive)
    roll = {c: n for c, _t, n in w.records[rid].subject_matter["trained"]}
    for c, n in roll.items():          # the cohort's room is the cap less what the roll still holds (`cohort_claims`, the one reader), whichever seat asks
        claims = _armyrecord().cohort_claims(w.records[rid].subject_matter, (), c)
        assert _recruitment().recruit_limit("levy", w.persons[c].weight, {}, claims, w.fixtures.get("condition_scale")) == _recruitment().under_arms_cap(w.persons[c].weight) - n, (c, n)
    assert 0 < sum(roll.values()) < 600


def test_the_strength_read_twice_is_one_value_and_an_act_writes_it():
    """C3-L11's falsifier: the read twice at one tick is one value; the next act on the Record (the successor's take-up) writes it, and the read after the write is the same value, not the roll
    thinned again."""
    w, rid, heir = _a_thinned_roll()
    first = world_q.present_strength(w, rid)
    assert first == world_q.present_strength(w, rid) and sum(first.values()) < 600, "vacuous unless the roll thinned"
    with undrawn(w):
        assert [e.kind for e in _folded(w, MM.act_for(w, heir, "create_record"))] == ["record.taken_up"]
    assert world_q.present_strength(w, rid) == first and _armyrecord().by_type(w.records[rid].subject_matter) == first, "the act wrote the read value, and nothing is drawn twice"
    w.tick += 1
    assert world_q.present_strength(w, rid) == first, "a held army is not thinned by the season"


# ------------------------------------------------------------------------------------------------ B22.23: armies at build
def test_armies_at_build_off_holds_no_army_record():
    """`off`, the control, holds no army Record; the shipped arm (B22.33) is `mustered` and the realm holds some."""
    w = build_realm(0, fixtures=REALM_FIXTURES.sweep("armies_at_build", "off"))
    assert w.fixtures.get("armies_at_build") == "off" and not [r for r in w.records.values() if r.kind == "army"]
    shipped = build_realm(0)
    assert shipped.fixtures.get("armies_at_build") == "mustered" and [r for r in shipped.records.values() if r.kind == "army"]


def test_empty_mints_one_empty_army_per_faction_leader():
    """`empty`: each faction whose leader may wage holds one army, empty, minted through the fold; none is raised or organised. CONTROL: `off` holds none."""
    w = build_realm(0, fixtures=REALM_FIXTURES.sweep("armies_at_build", "empty"))
    armies = [r for r in w.records.values() if r.kind == "army"]
    waging = {f for f in sorted(world_q.FACTION_BY_PROP) if f in w.propositions and any(gate.may_wage(w, p, f) for p in world_q.leaders(w, f))}
    assert armies and {r.subject_matter["faction"] for r in armies} <= waging and len(armies) == len({r.subject_matter["faction"] for r in armies}), "one per faction"
    assert all(not r.subject_matter["trained"] and not r.subject_matter["units"] for r in armies)
    assert all(world_q.army_of(w, r.subject_matter["faction"]) == r.id for r in armies), "each is held"

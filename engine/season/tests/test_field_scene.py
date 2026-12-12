"""The field scene's report (B20.05, SCN §D): a folded field's band Event carries what each phase of the battle cost each side.

Game state: a real field (the module's own `resolve_field`, not a planted outcome) fought through the real driver, RESOLVE then ENCOUNTER, and the
Observations the band Event carries. Lane: season_loop (`engine/season/tests/`); suite: mb (`references/season_test_suites.yaml`)."""
from __future__ import annotations

from types import SimpleNamespace

from ..data.matrix import Step, WriteClass
from ..loop.driver import SeasonDriver, mint_token
from ..loop.effects_combat import INTERVENTION_STEM, ORDER_FIRED_STEM, PHASE_SUMMARY_STEM
from ..queries import world_q
from ..state.carriers import Act
from ._dispatch_realm import realm_seating_dispatch as build_realm
from ._field_outcomes import SCALE

CROWN, CHURCH = "fac_valorsmark", "fac_church_of_solmund"


def _fought_field(monkeypatch, plant=None):
    """The Crown pair at `set_s_014` (3,000 troops each) marching on the Church's six at `set_s_036` (10,000 each), the module's real field
    folded through the real driver. Returns the band Event's phase Observations `{phase: value}` and the `FieldOutcome` the module returned
    (read off the entry the seam calls, which is left in place). `plant`, if given, maps the input the seam builds to the one the module is
    handed (B20.06: the realm's armies hold no orders, so a test that wants one fired hands the module an order of battle that holds it); the
    outcome returned is the module's own on that input. With it, the Event's other Observations come back too, `{predicate: value}`."""
    from engine.season.seam.wrappers import mass_battle as MB
    seen = []
    real_entry_for = MB.entry_for

    def spy(prize, module):
        entry, refusal = real_entry_for(prize, module)
        if entry is None:
            return entry, refusal

        def fn(inp, rng, **kw):
            out = entry.fn(inp if plant is None else plant(inp), rng, **kw)
            seen.append(out)
            return out
        return SimpleNamespace(fn=fn), refusal
    monkeypatch.setattr(MB, "entry_for", spy)
    w = build_realm(0)
    for pid in world_q.mustered(w, "set_s_014", CROWN):
        w.persons[pid].weight = 3
    for pid in world_q.mustered(w, "set_s_036", CHURCH):
        w.persons[pid].weight = 10
    act = Act(id="m1", actor="p_npc_033", verb="march", payload={"subject": "set_s_036"}, via="off_spymaster")
    d = SeasonDriver(w)
    w.step, w.frozen = Step.RESOLVE, False
    events = d.resolve(mint_token(w, WriteClass.ACTS), [act], 2)
    events = events + d.encounter(mint_token(w, WriteClass.ACTS), events, 2)
    monkeypatch.setattr(MB, "entry_for", real_entry_for)     # undone here, so a test may fold two fields (the spy would otherwise wrap itself)
    assert len(seen) == 1, "the field was fought once"
    phases, others = {}, {}
    for e in events:
        if not str(e.kind).startswith("field."):
            continue
        for o in e.observed:
            others[str(o.predicate)] = o.value
            if str(o.predicate).startswith(PHASE_SUMMARY_STEM):
                assert int(o.predicate[len(PHASE_SUMMARY_STEM):]) not in phases, "one Observation a phase, carried once"
                phases[int(o.predicate[len(PHASE_SUMMARY_STEM):])] = o.value
    return (phases, seen[0]) if plant is None else (phases, seen[0], others)


def test_field_event_names_who_broke_first(monkeypatch):
    """SCN gate 3: a folded field's Event carries, for both sides, who broke first and in which phase. Each phase is one Observation
    `(phase, ((lost_share, parts_broken), (lost_share, parts_broken), (flanked, flanked)))`, attacker first.

    Falsifier: a phase's `lost_share` that does not add up to the side's share drop (`FieldOutcome` side `share`, read off the unit's hp, not the
    trace): the phases' losses summed must be exactly `scale - share` for each side. A side with a unit that gave way (the
    side routed, or a part of it did) has a phase in which one broke, and a side with none has none; a side whose first part to break is named
    has a phase naming it; the earliest such phase is the answer to which broke first. Game state: the Observations on the real
    fold's band Event. Lane: season_loop."""
    phases, out = _fought_field(monkeypatch)
    assert phases, "the band Event carries a phase Observation"
    assert sorted(phases) == list(range(len(phases))) and len(phases) <= 3, f"phases 0.. in order, at most three: {sorted(phases)}"
    for side_ix, outcome in enumerate((out.attacker, out.defender)):
        lost = sum(v[side_ix][0] for v in phases.values())
        assert lost == SCALE - outcome.share, f"side {side_ix}: phases lost {lost}, the field took {SCALE - outcome.share}"
    broke = {side_ix: [p for p in sorted(phases) if phases[p][side_ix][1] > 0] for side_ix in (0, 1)}
    for side_ix, outcome in enumerate((out.attacker, out.defender)):
        gave_way = outcome.routed or any(part.routed for part in outcome.parts)
        assert bool(broke[side_ix]) == bool(gave_way), f"side {side_ix} gave way={gave_way} but broke in phases {broke[side_ix]}"
        assert outcome.broke_first is None or broke[side_ix], f"side {side_ix} names {outcome.broke_first} first to break, the report names no phase"
    assert any(broke.values()), "this field is decided by a break: somebody broke, and the Event says in which phase"


def test_field_event_names_the_orders_that_fired_and_the_actions_taken(monkeypatch):
    """MGR gate 3, `orders_fired` half (B20.06): a field whose side holds two standing orders and whose commander is listed an action at
    window 1 leaves, on the band Event, one `order_fired:<i>` Observation per firing, `(tick, unit, trigger)`, and one `intervention:<i>` per action
    taken, `(side, window, kind, unit, arg)`, each read off the module's own `FieldOutcome` (`report.orders_fired`, `interventions`). Falsifier: a
    report whose `orders_fired` is empty when an order visibly fired (the unit's own queue cursor says it did). Control: the same field with
    no order and no action carries neither predicate. Game state: the Observations on the real fold's Event. Lane: season_loop."""
    from dataclasses import replace
    import importlib
    _mb = importlib.import_module("modules.mass_battle.massbattle")   # by name: an engine/ file never imports a subsystem (test_engine_does_not_import_systems)
    CommanderAction, OrderOfBattle, UnitRow = _mb.CommanderAction, _mb.OrderOfBattle, _mb.UnitRow
    action = CommanderAction("signal", arg="advance")

    def plant(orders, acts):
        def fn(inp):
            oob = OrderOfBattle((UnitRow("line", "heavy_infantry", 3000.0, standing_orders=orders),))
            return replace(inp, orders_of_battle=(oob, None), interventions=acts)
        return fn
    rows = (("tick:2", {"stance": "hold"}), ("tick:4", {"stance": "balanced"}))
    _phases, out, seen = _fought_field(monkeypatch, plant(rows, (("A", 1, action),)))
    fired = [seen[k] for k in sorted((k for k in seen if k.startswith(ORDER_FIRED_STEM)), key=lambda k: int(k[len(ORDER_FIRED_STEM):]))]
    assert fired == list(out.report.orders_fired) and len(fired) == 2, (fired, out.report.orders_fired)
    assert [(t, trig) for t, _unit, trig in fired] == [(2, "tick:2"), (4, "tick:4")], fired
    taken = [seen[k] for k in sorted((k for k in seen if k.startswith(INTERVENTION_STEM)), key=lambda k: int(k[len(INTERVENTION_STEM):]))]
    assert out.interventions and len(taken) == len(out.interventions) == 1, (taken, out.interventions)
    assert taken[0][:3] == ("A", 1, "signal") and taken[0][4] == "advance", taken
    _p, ctrl, none = _fought_field(monkeypatch, plant((), ()))
    assert ctrl.report.orders_fired == () and ctrl.interventions == ()
    assert not [k for k in none if k.startswith((ORDER_FIRED_STEM, INTERVENTION_STEM))], "control: nothing fired, nothing carried"


def test_two_policies_end_in_different_bands():
    """SCN gate 1 (B20.11): `field_scene.play` at one seed under two policies (storm at once; besiege then storm) ends in different bands with different
    persons hurt; the same policy at two seeds differs. The policies are written here (B20.12 lands `POLICIES`): a `Policy` is what the seat's player
    chooses -- the posture to march with this season (or none), and the answer at a window.

    Falsifier (SCN): a policy that cannot change a scenario's ending. Each pair is read on the Report's `bands` (the band Event of each field the
    world drew, in order) and on `hurt` (the persons whose `body` fell); an equal pair at every seed read is the choice being cosmetic.
    Season 0 is read alone as well: it is the policy's, whatever the cap. Game state: the real fold's Events and Persons of the `field` scenario.
    Lane: season_loop; suite: mb."""
    from ..harness import field_scene as FS
    storm = FS.Policy("storm", march=lambda sight: "storm" if sight.season == 0 else None)
    besiege_then_storm = FS.Policy("besiege_then_storm", march=lambda sight: "besiege" if sight.season == 0 else "storm")
    a, b, c = FS.play(0, storm, seasons=1), FS.play(0, besiege_then_storm, seasons=2), FS.play(1, storm, seasons=1)
    assert a.bands and b.bands and c.bands, "each run drew a field or a siege"
    assert a.bands[0][1:] != b.bands[0][1:], f"season 0 is the policy's alone: storm and besiege drew the same band {a.bands[0]}"
    assert a.bands != b.bands, f"storm and besiege-then-storm ended in the same bands: {a.bands}"
    assert a.hurt and b.hurt and a.hurt != b.hurt, f"storm and besiege-then-storm hurt the same persons: {sorted(a.hurt)}"
    assert {a.kind, b.kind, c.kind} <= {"won", "lost", "drawn"}
    assert (c.bands, c.hurt) != (a.bands, a.hurt), "the same policy at two seeds drew the same field"

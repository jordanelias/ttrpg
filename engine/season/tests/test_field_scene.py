"""The field scene's report (B20.05, SCN §D): a folded field's band Event carries what each phase of the battle cost each side.

Game state: a real field (the module's own `resolve_field`, not a planted outcome) fought through the real driver, RESOLVE then ENCOUNTER, and the
Observations the band Event carries. Lane: season_loop (`engine/season/tests/`); suite: mb (`references/season_test_suites.yaml`)."""
from __future__ import annotations

from functools import lru_cache
from types import SimpleNamespace

from ..data.matrix import Step, WriteClass
from ..data.verbs import VERB_TABLE
from ..decision.options import exercisable_seats
from ..loop.driver import SeasonDriver, mint_token
from ..loop.effects_combat import INTERVENTION_STEM, ORDER_FIRED_STEM, PHASE_SUMMARY_STEM
from ..queries import world_q
from ..state.carriers import Act
from ._dispatch_realm import realm_seating_dispatch as build_realm
from ._field_outcomes import SCALE

import pytest
from ._march_road import comes_up
from ._before_walls import before_the_walls, give_men  # noqa: F401  (workplan v19 TOWN WALLS; its reason is in its module)

pytestmark = [pytest.mark.notice_off, pytest.mark.usefixtures("before_the_walls")]      # R07.fi B98.18: `notice_arm` ships `on`; this file reads what a bystander deposits

CROWN, CHURCH = "fac_valorsmark", "fac_church_of_solmund"


def _fought_field(monkeypatch, plant=None):
    """The Crown pair at `set_s_014` (1,000 troops each) marching on the Church's six at `set_s_036` (3,000 each: the size is this file's own, and a field costs by its men), the module's real field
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
        w.persons[pid].weight = 1
    for pid in world_q.mustered(w, "set_s_036", CHURCH):
        w.persons[pid].weight = 3
    give_men(w, "p_npc_033", "off_spymaster")      # WAR/4: the marchers' two thousand, as a cohort sworn to his seat
    act = Act(id="m1", actor="p_npc_033", verb="march", payload={"subject": "set_s_036"}, via="off_spymaster")
    d = SeasonDriver(w)
    w.step, w.frozen = Step.RESOLVE, False
    events = d.resolve(mint_token(w, WriteClass.ACTS), [act], 2)
    events = events + d.encounter(mint_token(w, WriteClass.ACTS), events, 2)
    events = events + comes_up(w, d)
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
            oob = OrderOfBattle((UnitRow("line", "heavy_infantry", 10000.0, standing_orders=orders),))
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


@pytest.mark.stretches(1)
def test_two_policies_end_in_different_bands(monkeypatch):
    """SCN gate 1 (B20.11): `field_scene.play` at one seed under two policies (storm at once; besiege then storm) ends in different bands with different
    persons hurt; the same policy at two seeds differs. The policies are written here (B20.12 lands `POLICIES`): a `Policy` is what the seat's player
    chooses -- the posture to march with this season (or none), and the answer at a window.

    Falsifier (SCN): a policy that cannot change a scenario's ending. Each pair is read on the Report's `bands` (the band Event of each field the
    world drew, in order) and on `hurt` (the persons whose `body` fell); an equal pair at every seed read is the choice being cosmetic.
    Season 0 is read alone as well: it is the policy's, whatever the cap. Game state: the real fold's Events and Persons of the `field` scenario.
    Lane: season_loop; suite: mb."""
    from dataclasses import replace
    from ..harness import field_scene as FS
    from ..harness import scenarios
    row = scenarios.SCENARIOS["field"]

    def manned(seed=0):            # v19 TOWN WALLS: the holder's own men stand at the target after its duke has marched off, or the march meets nobody
        w = row.build(seed)
        give_men(w, FS._army_holder(w, FS.FOE), "off_skald_chief", at=FS.TARGET)      # sworn to a seat that does not march with the duke
        w.fixtures = w.fixtures.sweep("withheld_verbs", (*w.fixtures.get("withheld_verbs"), "recruit"))      # FIXTURE EDIT, NAMED (ED-SE-0128): nor taken into his army and led home by him, now that he rides off on no hopeless march
        staged.append(w)
        return w

    def own() -> str:
        """What came of the played side's first march on the target, in the world staged last. The duke marches too, on Halvardshelm, and his field may be drawn first (ED-SE-0119)."""
        w = staged[-1]
        march = next(a for a in w.acts if a.verb == "march" and a.payload.get("subject") == FS.TARGET and world_q.seat_faction(w, a.via) == FS.PLAYED)
        return next(e.kind for e in w.log if world_q.causing_act(w, e) is march and e.kind.startswith(("field.", "siege.")))
    staged: list = []
    monkeypatch.setitem(scenarios.SCENARIOS, "field", replace(row, build=manned))
    storm = FS.Policy("storm", march=lambda sight: "storm" if sight.season == 0 else None)
    besiege_then_storm = FS.Policy("besiege_then_storm", march=lambda sight: "besiege" if sight.season == 0 else "storm")
    # seed 2 for the pair, one stretch a season (the mark above): the storm of season 0 fights a field and the siege of season 0 fights none, and both runs leave persons hurt. FIXTURE EDIT, NAMED
    # (v19 PROVINCES): it was seed 1, where the army now does not outnumber the walls (the town is defended by its place's people too) and its siege is refused; at seed 2 it does and the siege is pressed.
    a, mine = FS.play(2, storm, seasons=1), own()
    b, theirs = FS.play(2, besiege_then_storm, seasons=2), own()
    others = [FS.play(seed, storm, seasons=1) for seed in (0, 1, 3)]      # the same policy over several seeds: two alone may happen to end alike
    assert a.bands and b.bands and all(c.bands for c in others), "each run drew a field or a siege"
    assert mine != theirs, f"season 0 is the policy's alone: storm and besiege drew the same band {mine}"
    assert a.bands != b.bands, f"storm and besiege-then-storm ended in the same bands: {a.bands}"
    # B98.53: recuperation ships on, so a field's loss lands on the unit rows of every cohort the army drew from and the SET of persons hurt is the same under both policies (all four); that policies differ is read
    # on the bands above and on the world they leave (the hash), the persons hurt only being asserted to exist
    assert a.hurt and b.hurt and a.hash != b.hash, f"storm and besiege-then-storm left the same world: hurt {sorted(a.hurt)}"
    assert {a.kind, b.kind, *(c.kind for c in others)} <= {"won", "lost", "drawn"}
    assert any((c.bands, c.hurt) != (a.bands, a.hurt) for c in others), "the same policy at four seeds drew the same field"


# ======================================================================================
# B20.12: the policies, the command line, the ending kinds (`IS-MB-01` steps 1, 3)
#
# The three 200-seed tests compare MODULE-LEVEL fields, not scenario runs: a scenario run is a season of the whole realm (13-20 s); a field is the module's entry on the input
# the seam built (~0.2 s at the size below). `_captured_field` folds ONE real march through the real driver under a policy -- the standing orders folded into the army record
# by `apply_orders`, the window decider the host's -- and keeps the input and keywords the seam handed the module; `.fight(s)` replays that call on the stream `s`. So the
# chain tested is policy -> army record -> `field_input` -> module, and only the draw varies. SHRINK scales every unit's troops down (both armies, by hand, in the test's own
# world): the smallest field that still reaches a standing order's own_strength mark; the scenario's own size is 10x this and takes 2 s a field.
# ======================================================================================
SHRINK = 0.1
SEEDS = range(200)


class _Captured:
    """One folded march's field, as the seam handed it to the module: `.fight(s)` is the module's `FieldOutcome` on the draw stream `s`."""

    def __init__(self, policy_name: str, drawn_on: "int | None" = None, shrink: float = SHRINK, sweeps: "dict | None" = None, host_plays: bool = True):
        from ..harness import field_scene as FS
        from ..queries.inputs import PlayHost
        from ..seam.wrappers import mass_battle as MB
        from ..state.ids import draw_factory
        policy = FS.POLICIES[policy_name]
        self.w = w = FS.build(0)
        for name, value in (sweeps or {}).items():                     # B20.19: a world's own fixtures (`npc_decider_roles`, `choice_temperature`), swept for this field alone
            w.fixtures = w.fixtures.sweep(name, value)
        FS.apply_orders(w, policy)
        for faction in (FS.PLAYED, FS.FOE):                           # the size of the fight: an instrument budget, as COHORTS_PER_SIDE is
            rec = w.records[world_q.army_of(w, faction)].subject_matter
            rec["units"] = tuple({**u, "assigned": tuple((c, max(1, int(n * shrink))) for c, n in u["assigned"])} for u in rec["units"])
        self.actor = FS.seat(w)
        self.before = {c: w.persons[c].body for c in FS._named(w) if c in w.persons}
        via = exercisable_seats(w.persons[self.actor], VERB_TABLE["march"])[0]
        self.seen = seen = []
        self.stream = draw_factory(w.world_seed, lambda: w.tick)
        real_entry_for = MB.entry_for

        def spy(prize, module):
            entry, refusal = real_entry_for(prize, module)
            if entry is None:
                return entry, refusal

            def fn(inp, rng, **kw):
                seen.append((entry.fn, inp, kw))
                return entry.fn(inp, rng if drawn_on is None else self.stream(self.actor, f"field{drawn_on}"), **kw)
            return SimpleNamespace(fn=fn), refusal
        MB.entry_for = spy
        try:
            host = PlayHost({self.actor}, {FS.FIELD_ROLE: FS.window_decider(policy)}) if host_plays else None   # `None`: nobody plays either commander
            d = SeasonDriver(w)
            w.step, w.frozen = Step.RESOLVE, False
            act = Act(id="m1", actor=self.actor, verb="march", payload={"subject": FS.TARGET}, via=via)
            events = d.resolve(mint_token(w, WriteClass.ACTS), [act], 2)
            self.events = events + d.encounter(mint_token(w, WriteClass.ACTS), events, 2, host=host)
            self.events = self.events + comes_up(w, d, 2, host)
        finally:
            MB.entry_for = real_entry_for
        assert len(seen) == 1, "the march drew one field"
        self.windowed = "decide" in seen[0][2]

    def fight(self, s: int):
        fn, inp, kw = self.seen[0]
        return fn(inp, self.stream(self.actor, f"field{s}"), **kw)


def _result(out) -> tuple:
    """What the battle came to: how it ended, its ticks, both sides' outcomes (share, routed, parts, who broke first). Not `report` (a record of which orders fired
    and which actions were taken: it differs whenever an order is present, which is the order being there, not the battle changing) and not `interventions`."""
    return (out.ended, out.ticks, out.bouts, out.attacker, out.defender)


def test_every_ending_kind_is_reached_and_each_writes():
    """IS-MB-01's first test, read at the battle (A-3's end states `won`, `lost`, `drawn`) and not the scenario: the delegated battle -- no standing order, no window
    action: what `auto` fights while no unplayed commander acts (B20.19 ships no cell) -- at the scenario's own size, on draws 0-199 (it stops at the first draw that
    completes the three kinds), reaches `drawn` and at least one of `won` and `lost` (`assert` on the count of battles read), and for each kind reached a real march folded with the field drawn on that stream leaves its band Event, with
    the phases it cost and a fall in somebody's body (A-81: every end state leaves a durable write).
    Why not the scenario's own kinds: under `auto` the played seat takes the chooser's ranking whole and the ranking never marches on the foe (60 seeds, one season each,
    run once and not kept: 60 `time`/`drawn`, no band drawn), so `won` and `lost` are not reachable there before B20.19/B23; the scenario's `drawn` is read by the
    command-line test. Falsifier: a kind whose draw leaves no Event, or one whose Event carries no phase. Game state: the module's `FieldOutcome` and the real fold's
    Events. Lane: season_loop; suite: mb."""
    from ..seam.ladder import field_degree
    open_field = {"field_walls_dr": 0}                  # the walls off: an equal assault on full walls is always lost now; the old fixture reached a draw only because the walls did nothing
    delegated = _Captured("storm", shrink=1.0, sweeps=open_field)   # `auto`'s battle is `storm`'s: one march on the foe, no order, no window action; the scenario's own size
    degrees, first = [], {}
    for s in range(200):      # draws are about 4 in 100 here (11 in 300, read 2026-12-30; `ED-MB-0191` asks for about 1 in 20): if this ever needs most of the 200, draws have grown rarer, so read the rate again
        degrees.append(field_degree(delegated.fight(s)))
        first.setdefault(degrees[-1], s)
        if len(first) == 3:
            break
    assert len(degrees) >= len(first) >= 2, f"battles read: {len(degrees)}"
    assert "Drawn" in first and ({"Won", "Lost"} & set(first)), f"kinds reached over {len(degrees)} draws: {sorted(first)}"
    for degree, draw in sorted(first.items()):
        got = _Captured("storm", drawn_on=draw, shrink=1.0, sweeps=open_field)
        bands = [e for e in got.events if str(e.kind).startswith("field.")]
        assert len(bands) == 1 and str(bands[0].degree) == degree, f"{degree}: the fold wrote {[(str(e.kind), str(e.degree)) for e in bands]}"
        assert any(str(o.predicate).startswith(PHASE_SUMMARY_STEM) for o in bands[0].observed), f"{degree}: the band Event carries no phase"
        assert any(got.w.persons[c].body < b for c, b in got.before.items()), f"{degree}: the field wrote no fall in any body"
    walled = _Captured("storm", shrink=1.0)             # what the walls are worth: the same assault with them on
    lost = sum(field_degree(walled.fight(s)) == "Lost" for s in range(12))
    assert lost >= 10, f"an equal assault on full walls was lost {lost} times in 12"


@lru_cache(maxsize=None)
def _storm_results() -> tuple:
    storm = _Captured("storm")
    return tuple(_result(storm.fight(s)) for s in SEEDS)


def test_a_fall_back_point_changes_some_battle():
    """B20.01's falsifier (MGR: "a standing order that cannot change an outcome at any of 200 seeds"; P-3 read 1 of 1,500 cells): `storm` against `fall_back_early`
    (every unit of the played army told to turn at `own_strength` 0.9, set by the `order_unit` verb into the army record), the same field on the same 200 draws, differs in
    the battle's result at some seed. Control: the same policy replayed on one draw gives the same result (the comparison can see equality), and a draw at which the two
    differ is one at which the order fired (the unit's `report.orders_fired`), so the difference is the fall-back and not a stream shifted. Game state: the module's
    `FieldOutcome` on the input the real fold built from the army record. Lane: season_loop; suite: mb."""
    storm, fallback = _Captured("storm"), _Captured("fall_back_early")
    base = _storm_results()
    assert base[0] == _result(storm.fight(0)), "control: one draw, one result"
    checked, differ, fired_where_differ = 0, 0, 0
    for s in SEEDS:
        out = fallback.fight(s)
        checked += 1
        if _result(out) != base[s]:
            differ += 1
            fired_where_differ += bool(out.report.orders_fired)
    assert checked >= 200, checked
    assert differ > 0, f"a fall-back point changed no battle in {checked} draws: the choice is cosmetic"
    assert fired_where_differ == differ, f"{differ - fired_where_differ} differing battles show no order fired"


def test_a_window_action_changes_some_battle():
    """MGR gate 2: `storm` against `signal_then_hold` (a signal at window 1, one unit ordered to hold at window 2, side A's decider), the same field on the same 200
    draws, differs in the battle's result at some seed, and the actions are taken (`FieldOutcome.interventions`). Control: `storm`'s own decider is `none` at every
    window and its field takes no action. Game state: the module's `FieldOutcome`. Lane: season_loop; suite: mb."""
    storm, scripted = _Captured("storm"), _Captured("signal_then_hold")
    assert storm.windowed and scripted.windowed, "both fields were fought with the host's window decider in the call"
    base = _storm_results()
    checked, differ, acted = 0, 0, 0
    for s in SEEDS:
        out = scripted.fight(s)
        checked += 1
        acted += bool(out.interventions)
        differ += _result(out) != base[s]
    assert checked >= 200, checked
    assert acted == checked, f"the script acted in {acted} of {checked} fields"
    assert storm.fight(0).interventions == (), "control: `storm` takes no action at any window"
    assert differ > 0, f"a window action changed no battle in {checked} draws: the choice is cosmetic"


@pytest.mark.stretches(1)      # the march is chosen and the field fought in the first: one round shows two runs agree
def test_same_seed_twice_is_one_hash(capsys):
    """The scenario's command line, twice at one seed (`python -m engine.season.harness.field_scene --seed 0 --policy storm`): one `content_hash`, exit 0, and a Report
    whose last line names the ending and its kind (`time: drawn` at the season cap, a state a player can act on: the block before it says where each army stands, what
    each unit row's cohorts lost and who holds each settlement). Control, run elsewhere (`test_two_policies_end_in_different_bands`): storm at two seeds differs.
    Falsifier: two hashes, or a last line with no kind. Game state: the scenario's world hash. Lane: season_loop; suite: mb."""
    from ..harness import field_scene as FS
    from ..harness.scenarios import ENDING_KINDS
    lines = []
    for _ in range(2):
        assert FS.main(["--seed", "0", "--policy", "storm", "--seasons", "1"]) == 0
        lines.append(capsys.readouterr().out.splitlines())
    hashes = [next(x for x in out if x.startswith("content_hash ")) for out in lines]
    assert hashes[0] == hashes[1] and len(hashes[0].split()[1]) == 32, hashes
    assert lines[0] == lines[1], "the whole Report is the same"
    kind = lines[0][-1].rpartition(": ")[2]
    assert kind in ENDING_KINDS, lines[0][-1]
    assert any(x.startswith("army   ") for x in lines[0]) and any(x.startswith("holds  ") for x in lines[0]), "the last block says where each army stands and who holds what"


@pytest.mark.stretches(1)
def test_the_three_field_entries_print_one_hash(capsys):
    """B20.21 (`IS-MB-01` step 4): the three entries to the field -- `harness.scene mass_battle.resolve_field --fixture field`, `play_surface --scenario field` and `field_scene` -- stage ONE
    world, `field_scene.build`, and each exits 0. WHAT HOLDS, which is less than the plan's one hash at seed 0 (the plan's `[ASSUMPTION]` read: the three print one hash): the entries stop at
    different points of one world, so each prints the hash of the point it stops at. `scene` stages the opening `march` ALONE, no season around it (its `content_hash` is the BUILT world's,
    a march's acts recorded but nothing folded); `play_surface` and `field_scene --policy auto` play the plain run, ONE season, from the same build, and print one hash, the last line
    of each naming the ending kind; `field_scene --policy storm`, two seasons, is a different run and a different hash (the same-seed-twice claim is `test_same_seed_twice_is_one_hash`'s).
    In-process (`main` is what `python -m` calls; the run is the same, a subprocess costs the interpreter's start again).
    Falsifier: an entry that builds the field from a builder other than `field_scene.build` (two worlds for one name): the built world's hash then differs from `scene`'s, or `play_surface`'s
    and `field_scene`'s one-season hashes differ. Game state: the one world's hash through three entries. Lane: season_loop; suite: mb."""
    import json
    from ..harness import field_scene as FS, play_surface as PS, scene as SCENE, scenarios as SC
    from ..data.rosters import FIELD_BANDS
    assert SCENE.FIXTURES["field"]["build"] is FS.build is SC.SCENARIOS["field"].build, "one builder named three ways"
    built = FS.build(0)
    act = SCENE.FIXTURES["field"]["act"]
    assert (act["actor"], act["via"]) == (FS.seat(built), exercisable_seats(built.persons[FS.seat(built)], VERB_TABLE["march"])[0]), "the fixture's opening march is the played commander's, by his seat"
    assert SCENE.main(["mass_battle.resolve_field", "--fixture", "field", "--seed", "0"]) == 0
    record = json.loads(capsys.readouterr().out)
    assert record["status"] == "RESOLVED" and record["degree"] in FIELD_BANDS, record["status"]
    assert record["content_hash"] == built.content_hash(), "`scene` stages the built world: the march is recorded and nothing is folded"
    runs = {}
    for name, entry, argv in (("play_surface", PS.main, ["--seed", "0", "--person", FS.seat(built), "--scenario", "field", "--developer"]),
                              ("field_scene", FS.main, ["--seed", "0", "--policy", "auto", "--seasons", "1"])):
        assert entry(argv) == 0
        lines = capsys.readouterr().out.splitlines()
        runs[name] = (next(x for x in lines if x.startswith("content_hash ")).split()[1], lines[-1].split()[-1])
    assert runs["play_surface"] == runs["field_scene"], runs
    assert runs["play_surface"][1] in SC.ENDING_KINDS and runs["play_surface"][0] != record["content_hash"], runs


# ======================================================================================
# B20.19 (`IS-MB-03`): a commander nobody plays acts at a window
# ======================================================================================
_AXIS = "grandiose_humble"
#: A `signal` offered at every bout window, whether or not a unit of his own has routed (one row for each `own` band): the battle's draw decides which band a window is in, so a test that
#: needs the commander to decide at every window offers it at both.
_SIGNAL_ROWS = [{"window": "bout", "own": band, "value": {"kind": "signal", "arg": "advance"}, "weight": 0.0} for band in ("unbroken", "broken")]


def _served(monkeypatch, rows, cell=None, temperature=0):
    """A field fought with NOBODY playing either commander and `npc_decider_roles` naming the field's role, so each commander is the chooser's `make_decider` over his own
    interior. `rows` are `window_responses` rows and `cell` the one weight of `signal` on `_AXIS` the test authors (`None`: no cell), planted through the loaders' own functions and
    read by the closure at the window; `temperature` the world's `choice_temperature` (`None`: the shipped). Returns `(captured field, signs)`: `signs` is `{person: weight on _AXIS}`
    of the two commanders, which the test sets before each `.fight` (the weights are read at the window)."""
    from ..data import rosters, verbs as V
    from ..decision import choose as CH
    from ..harness import field_scene as FS
    signs: dict = {}
    real_project = CH.project
    monkeypatch.setattr(CH, "project", lambda person, shift=0.0, **read: ({ax: (signs[person.id] if ax == _AXIS else 0.0) for ax in rosters.PURSUIT_AXES}
                                                                          if person.id in signs else real_project(person, shift, **read)))
    monkeypatch.setattr(V, "ALIGNMENT", V._load_alignment(choices={rosters.COMMANDER_ACTION_KEY: {"signal": {_AXIS: cell}}} if cell is not None else {}))
    monkeypatch.setattr(rosters, "WINDOW_RESPONSES", rosters._load_window_responses(rows))
    sweeps = {"npc_decider_roles": (FS.FIELD_ROLE,), **({} if temperature is None else {"choice_temperature": temperature})}
    cap = _Captured("storm", sweeps=sweeps, host_plays=False)
    assert cap.windowed, "the field was fought with a decider in the call: the unplayed commanders'"
    signs.update({FS._army_holder(cap.w, FS.PLAYED): 0.0, FS._army_holder(cap.w, FS.FOE): 0.0})
    return cap, signs


def _signallers(out) -> set:
    return {side for side, _window, action in out.interventions if action.kind == "signal"}


def test_two_commanders_opposed_on_one_axis_act_differently_at_a_window(monkeypatch):
    """IS-MB-03's second test, at temperature 0 with ONE cell (`commander_action: signal` on `_AXIS`) and ONE row (a `signal` offered at a bout window, whether his own side holds or has a unit routed,
    weight 0, so the cell alone weighs it against `none`) authored here: the same field, the two commanders' weights on the axis +1 and -1, has the one whose weight the cell
    favours signal and the other not, and swapping the weights swaps who does (so it is the commander's own interior that moves the act, not the side or the window). The signal
    carries its reasons (the winner's two terms, `pursuit` the cell's pull). Controls, in the same body: two commanders of one sign act alike (both signal, then neither), and
    with the cell un-authored nobody acts though the row is there (the row alone, at weight 0, moves nothing). Falsifier: an unplayed commander's answer that does not follow his
    axis weight. Game state: the module's `FieldOutcome.interventions` on the real fold's field. Lane: season_loop; suite: mb."""
    from ..harness import field_scene as FS
    cap, signs = _served(monkeypatch, _SIGNAL_ROWS, cell=0.4)
    attacker, defender = FS._army_holder(cap.w, FS.PLAYED), FS._army_holder(cap.w, FS.FOE)
    assert attacker != defender

    def fight(a, d):
        signs.update({attacker: a, defender: d})
        return cap.fight(0)
    plus_minus, minus_plus = fight(1.0, -1.0), fight(-1.0, 1.0)
    assert _signallers(plus_minus) == {"A"} and _signallers(minus_plus) == {"B"}, (_signallers(plus_minus), _signallers(minus_plus))
    assert _signallers(fight(1.0, 1.0)) == {"A", "B"} and _signallers(fight(-1.0, -1.0)) == set()
    first = next(a for _s, _w, a in plus_minus.interventions)
    assert first.reasons and first.reasons[0][0] == "pursuit" and first.reasons[0][1] > 0 and first.reasons[1] == ("bias", 0.0), first.reasons
    monkeypatch.undo()                                    # control: the same row and the same weights, with no cell authored
    cap0, signs0 = _served(monkeypatch, _SIGNAL_ROWS, cell=None)
    signs0.update({attacker: 1.0, defender: -1.0})
    assert cap0.fight(0).interventions == (), "a row at weight 0 with no cell moved a commander"


def test_the_window_decider_draws_nothing_from_the_battles_stream(monkeypatch):
    """IS-MB-03's falsifier ("a decider that changes the count of draws from the battle's stream"): fought on one stream, the battle with two served commanders who DO decide (a `signal`
    row at weight 0 and no cell, so each window is a real draw between `none` and `signal` at the shipped temperature) takes the battle's stream the same number of draws and comes
    to the same result as the delegated battle, at 30 seeds (two fields a seed, 0.2 s each); and they did decide (a signal was taken at some window and `none` at another: the draw was a draw). A signal is the one
    action no unit here waits on, so it moves no battle draw itself: anything that moved the count is the decider's. Game state: the module's `FieldOutcome` and the stream's own
    count. Lane: season_loop; suite: mb."""
    delegated = _Captured("storm", host_plays=False)
    served, _signs = _served(monkeypatch, _SIGNAL_ROWS, cell=None, temperature=None)
    assert not delegated.windowed, "control: the delegated field is fought with no decider in the call"
    (base_fn, base_inp, base_kw), (fn, inp, kw) = delegated.seen[0], served.seen[0]
    answers = []

    def watched(view):
        answers.append(kw["decide"](view))
        return answers[-1]
    checked = 0
    for s in range(30):
        base_rng, rng = delegated.stream(delegated.actor, f"field{s}"), served.stream(served.actor, f"field{s}")
        base, got = base_fn(base_inp, base_rng, **base_kw), fn(inp, rng, **dict(kw, decide=watched))
        assert _result(got) == _result(base) and rng.n == base_rng.n, f"seed {s}: the decider moved the battle's stream ({rng.n} draws against {base_rng.n})"
        checked += 1
    assert checked >= 30 and any(a is not None for a in answers) and any(a is None for a in answers), (checked, len(answers))


def test_a_seat_of_no_faction_has_neither_side_to_win_or_lose_with(monkeypatch):
    """A successor may belong to no faction: both settlements in one side's hands is not his loss, and the run plays out to `time`."""
    from ..harness import field_scene as F
    w = F.build(0)
    pid = F.seat(w)
    monkeypatch.setattr(world_q, "holder_faction_of", lambda w, rung: F.FOE)
    assert F.field_ending(w, pid, 1) == "loses_both"
    monkeypatch.setattr(world_q, "faction_holding", lambda w, who: None)
    assert (F.field_ending(w, pid, 1), F.field_ending(w, pid, 0)) == (None, "time")

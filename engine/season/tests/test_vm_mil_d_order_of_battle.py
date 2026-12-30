"""`14_VERBS_MILITARY_D` (the order of battle), B22.25 to B22.27: the four organising verbs as task rows on `command` -- the stems the army's state answers, the band each of the four lands in and the record each leaves,
the steadier bodies a better commander makes, and the order of battle an army raised by doctrine steps gives the field. Each asked of the real fold on `build_realm(0)`, the Duke of Varfell's army.
"""
from __future__ import annotations

import importlib

import pytest

from engine.season.boot.realm import build_realm
from engine.season.tests._dispatch_realm import armyless_fixtures, undrawn
from engine.season.data.matrix import Step, WriteClass
from engine.season.harness import military_menu as MM
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.queries import world_q
from engine.season.seam.wrappers import mass_battle as MB
from engine.season.state.carriers import Act, Underway


# by name and inside the call: `engine/` imports no module code, and `test_engine_does_not_import_systems` imports every file here
def _armyrecord():
    return importlib.import_module("modules.mass_battle.armyrecord")


def _registry():
    return importlib.import_module("modules.mass_battle.troop_types.registry")

VARFELL, DUKE, DUKE_SEAT = "fac_varfell", "p_npc_052", "off_duke_varfell"
_N = [0]


def _fold(w, *acts) -> list:
    d = SeasonDriver(w)
    w.step, w.frozen = Step.RESOLVE, False
    ev = d.resolve(mint_token(w, WriteClass.ACTS), list(acts), 2)
    w.log.extend(ev)
    return ev


def _army():
    w = build_realm(0, fixtures=armyless_fixtures())     # B22.33: the realm holds armies; this world mints its own
    with undrawn(w):
        assert "record.created" in [e.kind for e in _fold(w, MM.act_for(w, DUKE, "create_record"))]
    return w, world_q.army_of(w, VARFELL)


def _step(w, rid, verb, **payload):
    """One act of `verb` by the Duke on his army: the doctrine's step where `payload` names no command. Returns its Events."""
    _N[0] += 1
    return _fold(w, Act(id=f"d{_N[0]}", actor=DUKE, verb=verb, payload={"subject": rid, **payload}, via=DUKE_SEAT if verb in ("recruit", "discharge_troops") else None))


def _rec(w, rid):
    return w.records[rid].subject_matter


def _state(w, rid):
    return world_q.army_state(w, rid, DUKE)


STEMS = ("unformed", "unassigned", "understrength", "off_doctrine")


@pytest.mark.flat_fold
def test_the_four_stems_read_army_state():
    """Each stem is true only while its verb's step has a command, from the army as the fold leaves it: trained men of a kind with no unit (`unformed`), then trained men a unit of their kind awaits
    (`unassigned`), then a unit under the rout floor (`understrength`), then a unit off its doctrine row or the footing a war wants (`off_doctrine`). The grammar's reader answers the same cells.
    THE FALSIFIER: `off_doctrine` read always true is red at the first assertion that has it false."""
    w, rid = _army()
    reader = world_q.WorldReader(w, DUKE)
    assert [_state(w, rid)[s] for s in STEMS] == [False] * 4, "an empty army has nothing for the four verbs to do"
    # men put in the trained pool by a spoken command (the doctrine's step forms and assigns its own, v19 ARMIES)
    assert [e.kind for e in _step(w, rid, "recruit", cohort="cohort_set_s_026", troop_type="levy", count=100)] == ["army.recruited"]
    assert [_state(w, rid)[s] for s in STEMS] == [True, False, False, False]
    assert [e.kind for e in _step(w, rid, "form_unit")] == ["army.formed"]
    assert [_state(w, rid)[s] for s in STEMS] == [False, True, False, False], "the unit is formed with its doctrine role, empty, and the men wait for it (not understrength: the assign step fills it)"
    assert [e.kind for e in _step(w, rid, "assign_troops")] == ["army.assigned"]
    assert [_state(w, rid)[s] for s in STEMS] == [False] * 4 and [e.kind for e in _step(w, rid, "order_unit")] == ["order_unit.refused"], "nothing is off doctrine: the step has no command"
    # a unit ordered off its doctrine row is off doctrine until the step brings it back
    assert [e.kind for e in _step(w, rid, "order_unit", name="levy-1", role="Support")] == ["army.ordered"]
    assert _state(w, rid)["off_doctrine"] is True
    assert [e.kind for e in _step(w, rid, "order_unit")] == ["army.ordered"] and _state(w, rid)["off_doctrine"] is False and _rec(w, rid)["units"][0]["role"] == _registry().ROLE_OF["levy"]
    # a unit too small to stand, with no man waiting for it
    rec = w.records[rid]
    rec.subject_matter = _armyrecord().assign(_armyrecord().form(_armyrecord().raised(rec.subject_matter, "cohort_set_s_026", "heavy_infantry", 10), "tiny", "heavy_infantry"), "tiny", "cohort_set_s_026", 10)
    assert _state(w, rid)["understrength"] is True
    assert [e.kind for e in _step(w, rid, "disband_unit")] == ["army.disbanded"] and _state(w, rid)["understrength"] is False
    for stem in STEMS:                                       # the grammar asks the same state, `<stem>:<actor>`
        assert reader.read(rid, f"{stem}:{DUKE}") is _state(w, rid)[stem]


@pytest.mark.flat_fold
def test_a_war_sets_the_footing_the_order_step_brings_the_army_to(monkeypatch):
    """`off_doctrine` is also true where the army's footing is not the one its faction's war wants, and the order step sets it (`footing_wanted`, `world_q.at_war_anywhere`)."""
    w, rid = _army()
    assert _state(w, rid)["off_doctrine"] is False and _rec(w, rid)["footing"] == "peace"
    monkeypatch.setattr(world_q, "at_war_anywhere", lambda w, f: True)
    assert _state(w, rid)["off_doctrine"] is True
    assert [e.kind for e in _step(w, rid, "order_unit")] == ["army.ordered"] and _rec(w, rid)["footing"] == "war" and _state(w, rid)["off_doctrine"] is False


# ------------------------------------------------------------------------------------------------ B22.26: four bands each
def _bands_of(w, rid, verb, prepared, reps=200, **payload):
    """`reps` acts of `verb`, each folded on the same prepared record; `{band: set of (record after)}` and the Events seen by band."""
    base = prepared
    seen: dict = {}
    for _ in range(reps):
        w.records[rid].subject_matter = base
        out = _step(w, rid, verb, **payload)
        marker = next(e for e in out if e.degree)
        seen.setdefault(marker.degree, []).append((marker.kind, w.records[rid].subject_matter, [(o.predicate, o.value) for o in marker.observed]))
    w.records[rid].subject_matter = base
    return seen


def test_each_of_the_four_has_four_bands():
    """One act of each of the four on the Duke's army, 200 acts each from one record: all four bands occur for each, a Failure writes nothing and says why in its own kind, and the record after each band is
    `armyrecord`'s table (a formed levy is as raised at every band, a Partial `assign` moves half of what waits, a Partial `disband` leaves the pool half of the unit's men and discharges the rest, a Partial `order`
    sets the posture and leaves the standing orders)."""
    w, rid = _army()
    cohort, empty = "cohort_set_s_026", _rec(w, rid)
    # form: 100 levy trained, no unit
    base = _armyrecord().raised(empty, cohort, "levy", 100)
    seen = _bands_of(w, rid, "form_unit", base)
    assert set(seen) == {"Overwhelming", "Success", "Partial", "Failure"}, set(seen)
    assert {k for k, _r, _o in seen["Failure"]} == {"unit.unformed"} and all(r == base for _k, r, _o in seen["Failure"]), "a failed draw writes nothing"
    assert {tuple(sf.get("drill", 0) for sf in r["units"]) for b in ("Partial", "Success", "Overwhelming") for _k, r, _o in seen[b]} == {(0,)}
    # assign: a unit of 100 and 60 more waiting
    base = _armyrecord().assign(_armyrecord().form(_armyrecord().raised(empty, cohort, "levy", 160), "screen", "levy"), "screen", cohort, 100)
    seen = _bands_of(w, rid, "assign_troops", base)
    assert set(seen) == {"Overwhelming", "Success", "Partial", "Failure"}
    waiting = lambda r: sum(n for _c, _t, n in r["trained"])
    assert {k for k, _r, _o in seen["Failure"]} == {"assign.balked"}
    assert ({waiting(r) for b in ("Success", "Overwhelming") for _k, r, _o in seen[b]}, {waiting(r) for _k, r, _o in seen["Partial"]}, {waiting(r) for _k, r, _o in seen["Failure"]}) == ({0}, {30}, {60})
    # disband: a unit of 50 men, none waiting
    base = _armyrecord().assign(_armyrecord().form(_armyrecord().raised(empty, cohort, "levy", 50), "scrap", "levy"), "scrap", cohort, 50)
    seen = _bands_of(w, rid, "disband_unit", base)
    assert set(seen) == {"Overwhelming", "Success", "Partial", "Failure"} and {k for k, _r, _o in seen["Failure"]} == {"unit.balked"}
    assert {waiting(r) for b in ("Success", "Overwhelming") for _k, r, _o in seen[b]} == {50} and {waiting(r) for _k, r, _o in seen["Partial"]} == {25}
    assert {dict(o).get("army:discharged") for _k, _r, o in seen["Partial"]} == {25}, "the half sent home rides the Event"
    # order: a heavy foot unit on `refuse_to_chase`, posture hold and no standing order, off its row on both
    base = _armyrecord().assign(_armyrecord().form(_armyrecord().raised({**empty, "doctrine": "refuse_to_chase"}, cohort, "heavy_infantry", 400), "wall", "heavy_infantry"), "wall", cohort, 400)
    base = _armyrecord().order(base, "wall", posture="hold")
    seen = _bands_of(w, rid, "order_unit", base)
    assert set(seen) == {"Overwhelming", "Success", "Partial", "Failure"} and {k for k, _r, _o in seen["Failure"]} == {"order.unheeded"}
    row = lambda r: (r["units"][0]["posture"], r["units"][0]["standing_orders"] != ())
    assert {row(r) for b in ("Success", "Overwhelming") for _k, r, _o in seen[b]} == {(None, True)}
    assert {row(r) for _k, r, _o in seen["Partial"]} == {(None, False)}, "a Partial sets the posture and leaves the standing orders"


@pytest.mark.flat_fold
def test_an_npc_raised_army_has_an_order_of_battle():
    """An army raised by the doctrine's one step (recruit, which forms and assigns: the order step has nothing to do), none of them spoken, is an order of battle the field reads (`_order_of_battle`): units with the men the steps put in them,
    as new men are (levies, who start as raised), and with the Duke riding with the army."""
    w, rid = _army()
    assert _step(w, rid, "recruit")[0].kind == "army.recruited"          # one act raises, forms and assigns (v19 ARMIES)
    assert not _rec(w, rid)["trained"]
    oob = MB._order_of_battle(w, VARFELL, [DUKE])
    assert oob is not None and oob.units and sum(u.troops for u in oob.units) == sum(n for sf in _rec(w, rid)["units"] for _c, n in sf["assigned"]) > 0
    assert all(u.drill == (0 if u.troop_type == "levy" else -1) for u in oob.units), "newly raised men are not yet drilled"


def test_a_marshals_order_is_read_for_the_place_marched_on():
    """W (v17 ARMY/3): `marshal` writes a standing order about the place marched ON, so the field reads the attacker's under the target, not under the place it marched from. The King gives both by the
    verb, a different share each. THE FALSIFIER: reading the origin gives the other share; reading neither gives none."""
    from engine.season.queries.inputs import FieldOrder
    w, _rid = _army()
    king, target, origin = "p_npc_020", "set_s_026", world_q.march_origin(w, "p_npc_020")
    with undrawn(w):
        for n, (place, share) in enumerate(((target, "0.9"), (origin, "0.75"))):
            assert [e.kind for e in _fold(w, Act(id=f"mo{n}", actor=king, verb="marshal", payload={"subject": place, "retreat_at": share}, via="off_king"))] == ["order.marshaled"]
    assert MB.field_input(w, [king], [DUKE], target, factions=("fac_valorsmark", VARFELL)).orders == (FieldOrder("0.9"), None)


def test_a_sides_marshalled_fall_back_reaches_each_army_unit_with_no_order_of_its_own():
    """v17 ARMY/3: on a field with an order of battle, a unit with no standing order of its own carries its side's marshalled fall-back point; a unit with its own keeps its own. THE FALSIFIER: the
    army's side built without the order."""
    MBm = importlib.import_module("modules.mass_battle.massbattle")
    OOB = importlib.import_module("modules.mass_battle.orderofbattle")
    own = (("own_strength:0.6", {"stance": "retreat"}),)
    oob = OOB.OrderOfBattle((OOB.UnitRow("bare", "levy", 500), OOB.UnitRow("ordered", "levy", 500, standing_orders=own)))
    for side in ("A", "B"):
        bare, ordered = MBm._oob_unit(oob, 1.0, side, 6, retreat_at="0.9").units
        assert [o.trigger for o in bare.orders] == ["own_strength:0.9"], (side, bare.orders)
        assert [o.trigger for o in ordered.orders] == ["own_strength:0.6"], (side, ordered.orders)
        assert not MBm._oob_unit(oob, 1.0, side, 6).units[0].orders, (side, "control: no order held")


def test_a_marshalled_fall_back_changes_a_field_on_either_side():
    """v17 ARMY/3, the card's own falsifier: the same field at the same seed ends differently with a side's fall-back point at nine tenths and with no order, the attacker's and the defender's. THE
    FALSIFIER: a fall-back set below the 15-30% losses a unit breaks at is never reached, and the two outcomes are one.

    THE DEFENDER'S CASE is staged at half strength, so that it is the side losing: at full strength it wins before a unit of it has lost the tenth that sends it back (ED-MB-0166)."""
    from dataclasses import replace
    from engine.dice_engine import draw
    from engine.season.harness import field_scene as FS
    from engine.season.manifest.registrar import MODULE_ENTRIES
    from engine.season.queries.inputs import FieldOrder
    w = FS.build(0)
    SeasonDriver(w)
    inp = MB.field_input(w, world_q.mustered(w, FS.HOME, FS.PLAYED), world_q.mustered(w, FS.TARGET, FS.FOE), FS.TARGET, factions=(FS.PLAYED, FS.FOE))
    assert inp.orders_of_battle and None not in inp.orders_of_battle and inp.orders is None, "premise: two armies, no order held"
    fn = MODULE_ENTRIES["mass_battle.resolve_field"].fn
    def ending(i, s):                                  # how the battle ENDS: not the report, which changes as soon as any order fires
        o = fn(i, draw.seeded(draw.H2("vm_mil_d", s)))
        return (o.ended, o.ticks, o.attacker, o.defender)

    def defender_at(i, share):                         # the same field with the defending army's units cut to `share` of their men
        attacker, defender = i.orders_of_battle
        cut = replace(defender, units=tuple(replace(u, troops=u.troops * share) for u in defender.units), drawn=tuple((n, c, t * share) for n, c, t in defender.drawn))
        return replace(i, orders_of_battle=(attacker, cut))

    full = inp
    for label, orders, share in (("attacker", (FieldOrder("0.9"), None), 1.0), ("defender", (None, FieldOrder("0.9")), 0.5)):
        inp = defender_at(full, share)
        assert any(ending(replace(inp, orders=orders), s) != ending(inp, s) for s in range(3)), label


# ------------------------------------------------------------------------------------------------ DRILL (`ED-IN-0627`)
def _ready_to_drill(monkeypatch):
    """The Duke in the town his men come from, with 400 heavy foot newly formed, fearing a neighbour: `(w, army id, the record)`."""
    w, rid = _army()
    A, cohort = _armyrecord(), "cohort_set_s_026"
    w.records[rid].subject_matter = base = A.assign(A.form(A.raised(_rec(w, rid), cohort, "heavy_infantry", 400), "wall", "heavy_infantry"), "wall", cohort, 400)
    monkeypatch.setattr(world_q, "settlement_at", lambda w_, r: "set_s_026" if r in (world_q.place_of(w, DUKE), world_q.place_of(w, cohort)) else None)
    monkeypatch.setattr(world_q, "unfriendly_near", lambda *_a: True)
    return w, rid, base


def test_a_commander_who_fears_a_neighbour_spends_the_season_drilling_a_unit(monkeypatch):
    """Newly raised heavy foot start raw. Their commander, with them and fearing a neighbour, has a reason to order (`armies_to_drill`), and his order drills them a step; then the season is spent: no second drill, and
    his army does not march till the next. THE FALSIFIER: a drill with nothing to fear, from another town, or twice in a season."""
    from engine.season.loop.sides import sides_of
    w, rid, base = _ready_to_drill(monkeypatch)
    duke = w.persons[DUKE]
    assert world_q.armies_to_drill(w, duke) == (rid,) and base["units"][0]["drill"] == -1
    with monkeypatch.context() as m:
        m.setattr(world_q, "unfriendly_near", lambda *_a: False)
        assert world_q.armies_to_drill(w, duke) == (), "nothing to fear"
    with monkeypatch.context() as m:
        m.setattr(world_q, "settlement_at", lambda w_, r: "set_s_031" if r == world_q.place_of(w, DUKE) else "set_s_026")
        assert world_q.armies_to_drill(w, duke) == (), "he is in another town"
    march = Act(id="d_march", actor=DUKE, verb="march", payload={"subject": "set_s_016"}, via=DUKE_SEAT)
    assert sides_of(w, march, "set_s_016", "a field")[0], "control: his men can march"
    with undrawn(w):
        assert [e.kind for e in _step(w, rid, "order_unit")] == ["army.ordered"]
    assert _rec(w, rid)["units"][0].get("drill", 0) == 0 and world_q.armies_to_drill(w, duke) == ()
    assert sides_of(w, march, "set_s_016", "a field")[0] == [], "men at drill do not march"
    assert world_q.fields_in_reach(w, duke) == (), "and he is offered no march that would be refused"
    setattr(duke, "under_way", Underway(march, None, "set_s_026", (w.tick, 1), (w.tick, 11), to="set_s_016"))
    assert sides_of(w, march, "set_s_016", "a field")[0] == [DUKE], "one already on its road comes up all the same"
    duke.under_way = None
    w.tick += 1
    assert world_q.armies_to_drill(w, duke) == (rid,) and sides_of(w, march, "set_s_016", "a field")[0], "the next season is another"


def test_what_a_commander_fears_is_a_power_he_dislikes_beside_his_own_land_or_a_war(monkeypatch):
    """`unfriendly_near`, unpatched: with no war, a neighbour he thinks well of, or has not heard of, is no reason to drill; one he dislikes is; one he dislikes far off is not; and a war he knows of is, whoever is near."""
    w, _rid = _army()
    duke, crown, other = w.persons[DUKE], "fac_valorsmark", "fac_hafenmark"
    lands = {"set_s_026": crown, "set_s_016": other}
    monkeypatch.setattr(world_q, "holder_faction_of", lambda w_, r: lands.get(r))
    monkeypatch.setattr(world_q, "_wars_known", lambda *_a: ())
    mind = {"opinion": -1, "heard": {other}, "beside": True}
    monkeypatch.setattr(world_q, "propositions_heard", lambda *_a: mind["heard"])
    monkeypatch.setattr(world_q, "opinion_of", lambda *_a: world_q.INDIFFERENCE + mind["opinion"])
    here, there = (world_q.enclosing_territory(w, r) for r in ("set_s_026", "set_s_016"))
    monkeypatch.setattr(world_q.geo_data, "adjacent_territories", lambda: {here: (there,)} if mind["beside"] else {})
    assert here != there and world_q.unfriendly_near(w, duke, crown)
    for change in ({"opinion": 1}, {"heard": set()}, {"beside": False}):
        was, _ = dict(mind), mind.update(change)
        assert not world_q.unfriendly_near(w, duke, crown), change
        mind.update(was)
    mind["beside"] = False
    monkeypatch.setattr(world_q, "_wars_known", lambda *_a: ("a war",))
    assert world_q.unfriendly_near(w, duke, crown)


def test_a_better_commander_drills_more_surely_and_a_failed_season_adds_nothing(monkeypatch):
    """200 orders to drill from one record by a commander of `command` 5 and by one of none: he of the skill drills them more often, by more than three standard errors; where the order fails the unit is as it was,
    and he does not try again that season."""
    w, rid, base = _ready_to_drill(monkeypatch)
    share = {}
    for skill in (0, 5):
        w.persons[DUKE].capability = {**w.persons[DUKE].capability, "command": skill}
        drilled = failed = 0
        for _ in range(200):
            w.records[rid].subject_matter, w.tick = base, w.tick + 1            # a season each
            out = [e.kind for e in _step(w, rid, "order_unit")]
            step = _rec(w, rid)["units"][0].get("drill", 0) - base["units"][0]["drill"]
            assert (out, step) in ((["army.ordered"], 1), (["order.unheeded"], 0)), (out, step)
            drilled += step
            if not step and not failed:
                failed += 1
                assert world_q.armies_to_drill(w, w.persons[DUKE]) == (), "a failed season is spent too"
        assert failed, "vacuous: no order failed"
        share[skill] = drilled / 200
    se = sum(s * (1 - s) / 200 for s in share.values()) ** 0.5
    assert share[5] - share[0] > 3 * se > 0, share

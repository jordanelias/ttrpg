"""v9 IN-52 -- THE LEVY-TO-FIELD FEED, built OFF in a hand-built world, ON in the shipped (uncapped) realm (B12b.47) (`field_provisioning`, `H-241`).

A levied treasury PROVISIONS a field; it does not create troops (the design's §5, LF-1..LF-3, delegated-ruled
[ASSUMPTION; medium; Jordan to correct]). `settlements.provision` (`modules/settlements/provision.py`,
`entry: query`, reached here by role string as the adapter reaches it) bounds each side's troops by its
treasury at the larder's ration; the field adapter (`seam/wrappers/mass_battle.py::resolve`) hands them to
`mass_battle.resolve_field` as `troops_a`/`troops_b`; `_eff_march` debits what the field ate.

What each block proves, and the control that stops it passing vacuously:
  1. THE MODULE'S RULE: the control arm is `troops = weight`, `consumed = ()`; the arm on takes the MIN over
     ration kinds of whole rations (`//`), so a `max` or a `/` reddens here (the sides are chosen so both
     mutations give a different number).
  2. THE ADAPTER, ON A HAND-BUILT WORLD: `build_realm(0)` with stores PLANTED on the treasuries, because
     `requisition` executes 0 times in computed play (`H-163` limit 3(a)) and the realm's treasuries are
     empty. A short attacker treasury fields fewer troops than its mustered weight; an empty defender
     treasury fields 0, which the module's crash floor lifts (A16: a floor, not a refusal). The same call
     with the arm OFF fields Σ weight on both sides and consumes nothing -- the control.
  3. THE DEBIT, THROUGH THE REAL FOLD (RESOLVE -> ENCOUNTER): the attacker's treasury falls by exactly
     `consumed`; with the arm OFF it does not move.
  4. A PLANTED SECOND LEVY: two real `requisition` folds into the same treasury (each hand-built: its
     larder's grain is planted), a field between them -- the second field fields more troops than the first.
"""
import random
from engine.dice_engine import draw
from types import SimpleNamespace

import pytest

from engine.season.data.fixtures import DEFAULT_FIXTURES, REALM_FIXTURES, SUBSISTENCE_X1
from engine.season.data.matrix import Step, WriteClass
from engine.season.tests._dispatch_realm import realm_seating_dispatch as build_realm   # B21.03: the march seat holds `dispatch`
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.manifest.registrar import MODULE_ENTRIES
from engine.season.queries import world_q
from engine.season.tests._gov_fixtures import consent_waived  # noqa: F401  (the fixture; its reason is in its module)
from engine.season.queries.inputs import ProvisionInput
from engine.season.state.carriers import Act
from engine.substrate import composition

pytestmark = pytest.mark.flat_fold
from ._field_outcomes import field_outcome
from ._march_road import comes_up

# `build_realm(0)`'s fixture facts this file stands on (each re-asserted where it is used): the Crown's two
# at `set_s_014` march through `off_spymaster` (rung `terr_T1`, the treasury `requisition` fills) on
# `set_s_036`, where six of the Church of Solmund stand and the nearest held rung is `terr_T9`.
ACTOR, SEAT, ORIGIN, TARGET, DEFENDER = "p_npc_033", "off_spymaster", "set_s_014", "set_s_036", \
    "fac_church_of_solmund"
TREASURY_A, TREASURY_B = "terr_T1", "terr_T9"
LARDER = "set_s_001"                     # under `terr_T1`, inside the seat's purview


@pytest.fixture(autouse=True, scope="module")
def _module_entries_registered():
    """The adapter calls `mass_battle.resolve_field` through `MODULE_ENTRIES`, which the registrar fills at
    driver construction (`test_mass_battle_provider.py`'s fixture)."""
    SeasonDriver(build_realm(0))


def _provision(inp):
    return composition.require(world_q.PROVISION)(inp)


# ======================================================================================
# 1 -- THE MODULE'S RULE
# ======================================================================================

def test_the_control_arm_fields_the_whole_weight_and_consumes_nothing():
    """`on` false: `troops = weight` and `consumed = ()` whatever the treasury holds -- empty, short or
    full. The arm the feed ships at."""
    ration = (("grain", 2), ("salt", 1))
    for stores in ((), (("grain", 1),), (("grain", 100), ("salt", 100))):
        got = _provision(ProvisionInput(7, stores, ration, False))
        assert (got.troops, got.consumed) == (7, ()), (stores, got)


def test_the_bound_is_the_scarcest_kind_in_whole_rations():
    """`troops = min(weight, min over kinds of stores // ration)`. Grain 11 at 2 is 5 whole rations and salt
    3 at 1 is 3, so 3 troops, where `max` over kinds would read 5. The grain-bound side reads 3 (7 // 2),
    where `/` would read 3.5. Consumed is `ration x troops` per kind."""
    ration = (("grain", 2), ("salt", 1))
    salt_bound = _provision(ProvisionInput(8, (("grain", 11), ("salt", 3)), ration, True))
    assert (salt_bound.troops, salt_bound.consumed) == (3, (("grain", 6), ("salt", 3))), salt_bound
    grain_bound = _provision(ProvisionInput(8, (("salt", 9), ("grain", 7)), ration, True))
    assert grain_bound.troops == 3 and isinstance(grain_bound.troops, int), grain_bound
    assert grain_bound.consumed == (("grain", 6), ("salt", 3)), grain_bound
    rich = _provision(ProvisionInput(4, (("grain", 100), ("salt", 100)), ration, True))
    assert (rich.troops, rich.consumed) == (4, (("grain", 8), ("salt", 4))), (
        "a treasury richer than the side fields the side, never more people than it has")


def test_an_unprovisioned_side_fields_nobody_and_eats_nothing():
    """An empty treasury, a kind it does not hold, or a store driven negative: `troops = 0` and nothing is
    consumed (a zero debit would add a `kind: 0` key to `Rung.stores` for nothing). The crash floor is
    massbattle's, not this module's (A16)."""
    ration = (("grain", 2), ("salt", 1))
    for stores in ((), (("grain", 10),), (("grain", -4), ("salt", 5))):
        got = _provision(ProvisionInput(5, stores, ration, True))
        assert (got.troops, got.consumed) == (0, ()), (stores, got)
    # A ration with no positive kind bounds nothing.
    assert _provision(ProvisionInput(5, (), (("grain", 0),), True)).troops == 5


# ======================================================================================
# 2 -- THE ADAPTER, ON A HAND-BUILT WORLD
# ======================================================================================

WHOLE_RATION = ("grain", "salt")


def _world(on: bool, treasury_a=None, treasury_b=None, kinds=WHOLE_RATION):
    """`build_realm(0)` at the arm, with the two treasuries' stores PLANTED (hand-built: `requisition`
    executes 0 times in computed play, `H-163` limit 3(a), and the realm seeds no treasury).
    B12b.47: `kinds` is the `field_ration_kinds` arm. The default is the larder's WHOLE ration (grain AND salt, the control the numbers of
    this file's first blocks are read against); `kinds=None` leaves the shipped `("grain",)`."""
    # B12a.99: pinned to the `uniform` endowment arm (every settlement a harbour and a seam, as B12a.54's `test_hunger.py`): the shipped `ground` seeds the treasuries under `granary_seasons` 4, which the PLANTED stores here are read against (reverting `granary_seasons` or `endowment_mode` alone turns these three green)
    # B12b.44: the PLANTED stores are sized at the x1 ration (grain 2, salt 1); the shipped arm is x5, so the world plants x1.
    w = build_realm(0, fixtures=DEFAULT_FIXTURES.sweep("endowment_mode", "uniform").sweep("subsistence_weight", SUBSISTENCE_X1).sweep("armies_at_build", "off"))     # B22.33: headcount sides, as these tests read
    w.fixtures = w.fixtures.sweep("field_provisioning", on)
    if kinds is not None:
        w.fixtures = w.fixtures.sweep("field_ration_kinds", kinds)
    assert w.offices[SEAT].rung == TREASURY_A, "the march seat's treasury moved; re-pick the fixture"
    assert world_q.governing_hold(w, TARGET).object == TREASURY_B, "the target's held rung moved"
    if treasury_a is not None:
        w.rungs[TREASURY_A].stores = dict(treasury_a)
    if treasury_b is not None:
        w.rungs[TREASURY_B].stores = dict(treasury_b)
    return w


def _recording(monkeypatch):
    """The real `mass_battle.resolve_field` entry, wrapped to record the troops the adapter handed it."""
    from engine.season.seam.wrappers import mass_battle as MB
    real = MODULE_ENTRIES["mass_battle.resolve_field"]
    seen: list = []

    def fn(inp, rng, **kw):
        seen.append((tuple(sum(s) for s in inp.weights), kw))
        return real.fn(inp, rng, **kw)
    monkeypatch.setattr(MB, "entry_for", lambda prize, module: (SimpleNamespace(fn=fn), None))
    # B30.05: two against six single persons route to the squad entry. A levy ration is `resolve_field`'s arm (`troops_a`/`troops_b`), and the squad entry reads neither, so
    # these tests read the arm on the headcount entry they record. (The squad route still debits the ration: `test_a_squad_field_still_debits_the_ration_it_does_not_field_by`.)
    monkeypatch.setattr(MB, "squad_field", lambda w, inp: False)
    return seen


def _march_act(act_id="m1"):
    return Act(id=act_id, actor=ACTOR, verb="march", payload={"subject": TARGET}, via=SEAT)


def _provider_field(w, act):
    """The adapter called directly, the act planted in `w.acts` as the fold plants it before folding."""
    from engine.season.seam.wrappers.mass_battle import resolve
    w.acts.append(act)
    attackers = world_q.mustered(w, ORIGIN, "fac_valorsmark")
    assert len(attackers) == 2, attackers
    return resolve(w, attackers, [act.id], "a field", subject=DEFENDER, rung=TARGET,
                   rng=draw.seeded(draw.H2("test_levy_feed", 11)))


def test_on_a_short_attacker_treasury_fields_fewer_than_its_weight_and_an_empty_defender_the_floor(
        monkeypatch):
    """THE ENTRY'S EXIT: one ration (grain 2, salt 1) for a side of weight 2 fields 1; the defender's empty
    treasury fields 0, which `resolve_field`'s `_MIN_TROOPS` lifts -- a floor, not a refusal (A16): the
    field still RESOLVES."""
    seen = _recording(monkeypatch)
    w = _world(True, treasury_a={"grain": 2, "salt": 1})
    r = _provider_field(w, _march_act())
    assert r["status"] == "RESOLVED" and r["unopposed"] is False, r
    (weights, kw), = seen
    assert weights == (2, 6), weights
    assert kw == {"troops_a": 1, "troops_b": 0}, kw
    assert kw["troops_a"] < weights[0], "a short treasury fielded the whole mustered weight"
    assert r["provision"] == ((TREASURY_A, (("grain", 2), ("salt", 1))), (TREASURY_B, ())), r["provision"]


def test_a_squad_field_still_debits_the_ration_it_does_not_field_by(monkeypatch):
    """B30.05, THE REAL ROUTE (no patch): two persons against six, no order of battle, no cohort -- the squad entry fights it, and the entry reads no `troops_a`/`troops_b`. The
    adapter still computes the levy bound beforehand and the field's `provision` still carries what it consumed, which `_eff_march` debits from the treasury (`_ration_debits`):
    the ration is eaten and no bound is applied to the fight. This pins that state (a design question, not a ruling: should a squad field be rationed?), so the day the entry reads a
    bound, or the debit is dropped, this test says so. CONTROL: the arm off consumes nothing on the same route."""
    from engine.season.seam.wrappers import mass_battle as MB
    on = _world(True, treasury_a={"grain": 2, "salt": 1})
    off = _world(False, treasury_a={"grain": 2, "salt": 1})
    routed, real = [], MB.squad_field
    monkeypatch.setattr(MB, "squad_field", lambda w, inp: routed.append(real(w, inp)) or routed[-1])
    r_on, r_off = _provider_field(on, _march_act()), _provider_field(off, _march_act())
    assert routed == [True, True], routed             # the field really went to the squad entry, both times
    assert r_on["status"] == "RESOLVED" and r_off["status"] == "RESOLVED"
    assert r_on["provision"] == ((TREASURY_A, (("grain", 2), ("salt", 1))), (TREASURY_B, ())), r_on["provision"]
    assert r_off["provision"] == ((TREASURY_A, ()), (TREASURY_B, ())), r_off["provision"]


def test_off_the_same_field_is_the_whole_weight_and_consumes_nothing(monkeypatch):
    """THE CONTROL: the same treasuries, the arm OFF -- Σ weight on both sides, nothing consumed."""
    seen = _recording(monkeypatch)
    w = _world(False, treasury_a={"grain": 2, "salt": 1})
    r = _provider_field(w, _march_act())
    (weights, kw), = seen
    assert kw == {"troops_a": weights[0], "troops_b": weights[1]} and weights == (2, 6), (weights, kw)
    assert r["provision"] == ((TREASURY_A, ()), (TREASURY_B, ())), r["provision"]


def test_off_the_field_is_the_none_keyword_field():
    """THE OLD-BEHAVIOUR CONTROL ON THE ENTRY ITSELF: with the arm off the adapter's troops equal Σ weight,
    so `resolve_field` with them returns exactly what it returns with `troops_a=troops_b=None` (today)."""
    from engine.season.seam.wrappers.mass_battle import field_input
    w = _world(False)
    attackers = world_q.mustered(w, ORIGIN, "fac_valorsmark")
    defenders = world_q.mustered(w, TARGET, DEFENDER)
    inp = field_input(w, attackers, defenders, TARGET)
    fn = MODULE_ENTRIES["mass_battle.resolve_field"].fn
    weights = tuple(sum(s) for s in inp.weights)
    assert (fn(inp, draw.seeded(draw.H2("test_levy_feed", 3))) == fn(inp, draw.seeded(draw.H2("test_levy_feed", 3)), troops_a=None, troops_b=None)
            == fn(inp, draw.seeded(draw.H2("test_levy_feed", 3)), troops_a=weights[0], troops_b=weights[1]))


# ======================================================================================
# 3 -- THE DEBIT, THROUGH THE REAL FOLD
# ======================================================================================

def _fold(w, *acts):
    """RESOLVE then ENCOUNTER over `acts` -- a march declares at RESOLVE and fights at ENCOUNTER
    (`test_march.py::_fold_one`); the events are logged as `SeasonDriver.season` logs them."""
    d = SeasonDriver(w)
    w.step = Step.RESOLVE
    w.frozen = False
    events = d.resolve(mint_token(w, WriteClass.ACTS), list(acts), 2)
    events = events + d.encounter(mint_token(w, WriteClass.ACTS), events, 2)
    events = events + comes_up(w, d)
    w.log.extend(events)
    return events


@pytest.mark.parametrize("on", [True, False])
def test_the_field_eats_its_ration_from_the_treasury_only_when_on(on, monkeypatch):
    """LF-3: the attacker's treasury (grain 4, salt 1: one whole ration's worth of salt) falls by exactly what
    its one fielded troop ate; the defender's empty treasury does not move. OFF, neither moves."""
    seen = _recording(monkeypatch)
    w = _world(on, treasury_a={"grain": 4, "salt": 1})
    before_b = dict(w.rungs[TREASURY_B].stores or {})
    events = _fold(w, _march_act())
    kinds = {e.kind for e in events}
    fought = {"field.lost", "field.won", "field.drawn"}
    assert len(seen) == 1, seen
    if on:
        # B17.01: a field is told because the ration it ate is a durable write (`Drawn` debits as `Won` and `Lost` do)
        assert kinds & fought, sorted(kinds)
        assert seen[0][1] == {"troops_a": 1, "troops_b": 0}, seen
        assert w.rungs[TREASURY_A].stores == {"grain": 2}, w.rungs[TREASURY_A].stores
    else:
        # B17.16: at 1,000 troops a weight the realm's two against six are fought and told whatever the arm (at 30 a weight they were
        # under the rout floor and the march was refused); what OFF changes is what is eaten, asserted below
        assert kinds & fought, sorted(kinds)
        assert seen[0][1] == {"troops_a": 2, "troops_b": 6}, seen
        assert w.rungs[TREASURY_A].stores == {"grain": 4, "salt": 1}, w.rungs[TREASURY_A].stores
    assert dict(w.rungs[TREASURY_B].stores or {}) == before_b


def test_the_arm_is_off_in_a_hand_built_world_and_in_the_shipped_realm():
    """THE SHIPPED-DEFAULT ASSERTION (`H-241`, B22.36): the arm is OFF in a hand-built world (`DEFAULT_FIXTURES`, the class default) and OFF in the shipped
    (uncapped) realm too (`REALM_FIXTURES`, what `build_realm` reads when handed no fixtures and no cap): the levy decides a field's size, not a
    treasury's ration. The realm built with no fixtures carries the arm its `REALM_SWEEP` names, and the revert (`REALM_SWEEP = ("field_provisioning", True)`)
    is the arm the other tests of this file sweep ON."""
    assert DEFAULT_FIXTURES.get("field_provisioning") is False, (
        "the class default moved: the hand-built worlds' arm is its own declared commit; restate this test there")
    assert REALM_FIXTURES.get("field_provisioning") is False, (
        "the shipped realm's arm moved: B22.36 reverted B12b.47's flip; a new flip is its own declared commit; restate this test there")
    from engine.season.boot.realm import build_realm as shipped_build
    assert shipped_build(0).fixtures.get("field_provisioning") is False, "`build_realm` did not read the shipped realm's fixtures"


def test_grain_only_treasury_fields_troops(monkeypatch):
    """B12b.47 (U5d_SE §4's gate), THE `field_ration_kinds` ARM (shipped `("grain",)`, read with the supply arm ON): a treasury holding grain and
    no salt fields troops, and the fold debits the grain it ate (grain 2 at the ration 2 fields one of the attacker's two). The control,
    `field_ration_kinds` the larder's whole ration, fields nobody from the same treasury -- the U5d falsifier -- so the grain-only list is what
    fielded the troop."""
    assert tuple(DEFAULT_FIXTURES.get("field_ration_kinds")) == ("grain",)
    seen = _recording(monkeypatch)
    r = _provider_field(_world(True, treasury_a={"grain": 2}, kinds=None), _march_act())
    assert seen[-1][1] == {"troops_a": 1, "troops_b": 0}, seen
    assert r["provision"] == ((TREASURY_A, (("grain", 2),)), (TREASURY_B, ())), r["provision"]
    w = _world(True, treasury_a={"grain": 2}, kinds=None)
    _fold(w, _march_act())
    assert w.rungs[TREASURY_A].stores == {}, w.rungs[TREASURY_A].stores
    _provider_field(_world(True, treasury_a={"grain": 2}), _march_act("m_whole"))
    assert seen[-1][1] == {"troops_a": 0, "troops_b": 0}, ("a grain-only treasury fielded troops at the whole ration", seen)


def test_empty_treasury_side_fields_fewer_than_a_full_one(monkeypatch):
    """B12b.47 (IN-52's falsifier), THE SUPPLY ARM ON: the attacker's empty treasury fields 0 (the crash floor lifts it, A16) where a full one
    fields the whole of its weight 2, and the empty defender 0 where a full one fields its 6 -- so the fielded troops are bounded by the
    treasury and not by the weight alone."""
    seen = _recording(monkeypatch)
    _provider_field(_world(True, kinds=None), _march_act("m_empty"))
    _provider_field(_world(True, treasury_a={"grain": 100}, treasury_b={"grain": 100}, kinds=None), _march_act("m_full"))
    (_, empty), (_, full) = seen
    assert empty == {"troops_a": 0, "troops_b": 0} and full == {"troops_a": 2, "troops_b": 6}, seen


def test_on_the_defenders_treasury_is_debited_by_its_own_fielded_troops(monkeypatch):
    """LF-3, THE DEFENDER'S HALF: grain 6 and salt 3 at the shipped ration (grain 2, salt 1) field 3 of the
    defender's 6, and the fold debits exactly that ration from the defender's treasury -- to nothing. A debit
    dropping the defender's side (index 1 of the provision) leaves its stores untouched."""
    seen = _recording(monkeypatch)
    w = _world(True, treasury_b={"grain": 6, "salt": 3})
    assert dict(w.fixtures.get("subsistence_weight")) == {"grain": 2, "salt": 1}, (
        "the planted ration moved; re-derive this test's numbers")
    _fold(w, _march_act())
    assert len(seen) == 1, seen
    assert seen[0][1]["troops_b"] == 3, seen
    assert w.rungs[TREASURY_B].stores == {}, w.rungs[TREASURY_B].stores


def _patch_won_recording(monkeypatch):
    """The mass-battle entry patched to report the ATTACKER winning (`test_march.py::_patch_won`'s shape,
    accepting `**_`), recording the troops it was handed."""
    from engine.season.seam.wrappers import mass_battle as MB
    seen: list = []

    def fn(inp, rng, **kw):
        seen.append(kw)
        return field_outcome(1.0, 0.5, defender_out=True)
    monkeypatch.setattr(MB, "entry_for", lambda prize, module: (SimpleNamespace(fn=fn), None))
    monkeypatch.setattr(MB, "squad_field", lambda w, inp: False)      # B30.05, as `_recording`
    return seen


def test_on_a_won_march_with_movers_publishes_the_arrival_beside_a_debited_treasury(monkeypatch):
    """A debited treasury earns what the losers earn: `None` beside a moving army. Earning the band's own
    kind instead would put `field.won` in the fold's `earned` set and so DROP `army.arrived` from a `Won`
    whose army moved (`loop/resolve.py`: a non-empty `earned` publishes only those kinds)."""
    seen = _patch_won_recording(monkeypatch)
    w = _world(True, treasury_a={"grain": 4, "salt": 1})
    kinds = {e.kind for e in _fold(w, _march_act())}
    assert {"field.won", "army.arrived"} <= kinds, sorted(kinds)
    assert seen == [{"troops_a": 1, "troops_b": 0}], seen
    assert w.rungs[TREASURY_A].stores == {"grain": 2}, w.rungs[TREASURY_A].stores


def test_on_one_treasury_for_both_sides_is_never_eaten_twice(monkeypatch):
    """THE SAME RUNG ON BOTH SIDES: the seat's office re-pointed to the defender's held rung, so the
    attacker's and the defender's treasury are one. The attacker eats first (2 troops: grain 4, salt 2);
    the defender is provisioned on what is left (grain 3, salt 1: 1 troop, grain 2, salt 1). Provisioned
    on the whole store instead, the defender would field 3 and the store would go negative."""
    seen = _recording(monkeypatch)
    w = _world(True, treasury_b={"grain": 7, "salt": 3})
    w.offices[SEAT].rung = TREASURY_B
    r = _provider_field(w, _march_act("m_probe"))
    (side_a, consumed_a), (side_b, consumed_b) = r["provision"]
    assert side_a == side_b == TREASURY_B, r["provision"]
    w = _world(True, treasury_b={"grain": 7, "salt": 3})
    w.offices[SEAT].rung = TREASURY_B
    seen.clear()
    _fold(w, _march_act())
    assert len(seen) == 1 and seen[0][1] == {"troops_a": 2, "troops_b": 1}, seen
    after = w.rungs[TREASURY_B].stores
    assert all(units >= 0 for units in after.values()), after
    eaten = {k: dict(consumed_a).get(k, 0) + dict(consumed_b).get(k, 0) for k in ("grain", "salt")}
    assert eaten == {"grain": 6, "salt": 3}, (consumed_a, consumed_b)
    assert after == {k: {"grain": 7, "salt": 3}[k] - eaten[k] for k in eaten if {"grain": 7, "salt": 3}[k] - eaten[k]}, after   # B12b.28: an emptied kind is dropped


# ======================================================================================
# 4 -- A PLANTED SECOND LEVY RAISES THE NEXT FIELD
# ======================================================================================

def _requisition(act_id, amount):
    return Act(id=act_id, actor=ACTOR, verb="requisition", via=SEAT,
               payload={"subject": LARDER, "kind": "grain", "amount": amount})


@pytest.mark.usefixtures("consent_waived")
def test_a_second_levy_into_the_same_treasury_raises_the_next_fields_troops(monkeypatch):
    """Two REAL `requisition` folds into `terr_T1` -- hand-built, because none executes in computed play
    (`H-163` limit 3(a)): the larder's grain and the treasury's salt are planted. Levy 1 (grain 2) provisions
    one troop and the field eats it; levy 2 (grain 4) provisions two, and the next field fields two."""
    seen = _recording(monkeypatch)
    w = _world(True, treasury_a={"salt": 10}, treasury_b={"grain": 100, "salt": 100})   # B12b.24: the driver refuses the arm where no treasury holds one ration, and each march debits the defender's too, so the defender's holds enough for both marches, and the attacker's grain is what the levies fill
    w.fixtures = w.fixtures.sweep("march_cap_per_territory", 0)   # B21b.01: two marches into one territory in one tick; the cap off (control), this test is not about it
    w.rungs[LARDER].stores = {"grain": 20}
    assert [e.kind for e in _fold(w, _requisition("rq1", 2))] == ["requisition.taken"]
    assert w.rungs[TREASURY_A].stores == {"salt": 10, "grain": 2}
    _fold(w, _march_act("m1"))
    assert w.rungs[TREASURY_A].stores == {"salt": 9}, w.rungs[TREASURY_A].stores
    assert [e.kind for e in _fold(w, _requisition("rq2", 4))] == ["requisition.taken"]
    _fold(w, _march_act("m2"))
    first, second = (kw["troops_a"] for _w, kw in seen)
    assert (first, second) == (1, 2), seen
    assert w.rungs[TREASURY_A].stores == {"salt": 7}, w.rungs[TREASURY_A].stores

"""WHAT A STORE FEEDS, AND THAT IT NEVER SAYS HOW MANY FIGHT (v9 IN-52; decision A7, workplan v19 TIRED AND HUNGRY).

  1. THE MODULE'S RULE: `settlements.provision` (`modules/settlements/provision.py`, `entry: query`, reached by role string) feeds the MIN over ration kinds of whole rations (`//`),
     so a `max` or a `/` reddens here (the sides are chosen so both mutations give a different number).
  2. THE FIELD, THROUGH THE REAL FOLD: both sides fight at their whole weight with their stores empty, and no store moves.
"""
from types import SimpleNamespace

import pytest

from engine.season.data.fixtures import DEFAULT_FIXTURES
from engine.season.data.matrix import Step, WriteClass
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.manifest.registrar import MODULE_ENTRIES
from engine.season.queries import world_q
from engine.season.queries.inputs import ProvisionInput
from engine.season.state.carriers import Act
from engine.season.tests._dispatch_realm import realm_seating_dispatch as build_realm   # B21.03: the march seat holds `dispatch`
from engine.season.tests.test_cp_t09_declare import _war
from engine.substrate import composition
from ._before_walls import before_the_walls, give_men  # noqa: F401  (workplan v19 TOWN WALLS; its reason is in its module)
from ._march_road import comes_up

pytestmark = [pytest.mark.flat_fold, pytest.mark.usefixtures("before_the_walls")]

# `build_realm(0)`'s facts this file stands on: the Crown's two at `set_s_014` march through `off_spymaster` on `set_s_036`, where six of the Church of Solmund stand.
ACTOR, SEAT, TARGET, DEFENDER = "p_npc_033", "off_spymaster", "set_s_036", "fac_church_of_solmund"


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

def test_the_bound_is_the_scarcest_kind_in_whole_rations():
    """`troops = min(weight, min over kinds of stores // ration)`. Grain 11 at 2 is 5 whole rations and salt
    3 at 1 is 3, so 3 troops, where `max` over kinds would read 5. The grain-bound side reads 3 (7 // 2),
    where `/` would read 3.5. Consumed is `ration x troops` per kind."""
    ration = (("grain", 2), ("salt", 1))
    salt_bound = _provision(ProvisionInput(8, (("grain", 11), ("salt", 3)), ration))
    assert (salt_bound.troops, salt_bound.consumed) == (3, (("grain", 6), ("salt", 3))), salt_bound
    grain_bound = _provision(ProvisionInput(8, (("salt", 9), ("grain", 7)), ration))
    assert grain_bound.troops == 3 and isinstance(grain_bound.troops, int), grain_bound
    assert grain_bound.consumed == (("grain", 6), ("salt", 3)), grain_bound
    rich = _provision(ProvisionInput(4, (("grain", 100), ("salt", 100)), ration))
    assert (rich.troops, rich.consumed) == (4, (("grain", 8), ("salt", 4))), (
        "a store richer than the army feeds the army, never more people than it has")


def test_an_empty_store_feeds_nobody_and_gives_nothing():
    """An empty treasury, a kind it does not hold, or a store driven negative: `troops = 0` and nothing is
    consumed (a zero debit would add a `kind: 0` key to `Rung.stores` for nothing)."""
    ration = (("grain", 2), ("salt", 1))
    for stores in ((), (("grain", 10),), (("grain", -4), ("salt", 5))):
        got = _provision(ProvisionInput(5, stores, ration))
        assert (got.troops, got.consumed) == (0, ()), (stores, got)
    # A ration with no positive kind bounds nothing.
    assert _provision(ProvisionInput(5, (), (("grain", 0),))).troops == 5


# ======================================================================================
# 2 -- THE FIELD, THROUGH THE REAL FOLD
# ======================================================================================

def test_both_sides_fight_at_their_whole_weight_over_empty_stores_and_no_store_moves(monkeypatch):
    """Decision A7: a cohort of 2 for the marcher and one of 6 for the town, both lords' stores empty, are fought as 2 against 6, and the field takes nothing from any store.
    Falsifier: the bound deleted with `field_provisioning`, which fielded the crash floor on both sides here."""
    from engine.season.seam.wrappers import mass_battle as MB
    w = build_realm(0, fixtures=DEFAULT_FIXTURES.sweep("armies_at_build", "off"))     # B22.33: headcount sides, as this test reads
    give_men(w, ACTOR, SEAT, weight=2)
    give_men(w, "p_npc_013", "off_cardinal_prudence", weight=6, at=TARGET)
    d = SeasonDriver(w)
    _war(w, d, "fac_valorsmark", DEFENDER)                  # in peace the entry is judged first and at some act ids is let in unfought
    for rung in (w.offices[SEAT].rung, world_q.governing_hold(w, TARGET).object):
        w.rungs[rung].stores = {}
    before = {r: dict(g.stores or {}) for r, g in w.rungs.items()}
    real, seen = MODULE_ENTRIES["mass_battle.resolve_field"], []
    monkeypatch.setattr(MB, "entry_for", lambda prize, module: (SimpleNamespace(fn=lambda inp, rng, **kw: seen.append(kw) or real.fn(inp, rng, **kw)), None))
    w.step, w.frozen = Step.RESOLVE, False
    events = d.resolve(mint_token(w, WriteClass.ACTS), [Act(id="m1", actor=ACTOR, verb="march", payload={"subject": TARGET}, via=SEAT)], 2)
    events = events + d.encounter(mint_token(w, WriteClass.ACTS), events, 2) + comes_up(w, d)
    assert {e.kind for e in events} & {"field.lost", "field.won", "field.drawn"}, sorted({e.kind for e in events})
    assert [(kw["troops_a"], kw["troops_b"]) for kw in seen] == [(2, 6)]
    assert {r: dict(g.stores or {}) for r, g in w.rungs.items()} == before

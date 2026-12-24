"""DG-2 fighting-withdrawal residuals — ED-MB-0024 (proposals/mass_battle_fighting_withdrawal_v1.md).

ED-MB-0005 shipped the yield STATE + COMMANDED entry. This covers the three explicitly-deferred residuals:
  §2.2 EMERGENT auto-entry  — a disciplined subunit under casualty pressure enters yielding on its own.
  §2.4 RALLY exit           — a yielding subunit whose morale recovered reverts at the turn-break lull.
  §2.4 POCKET exit          — a yielding subunit with nowhere to give ground holds, malus removed.

All three are GATED OFF by default (MB_YIELD_EMERGENT / MB_YIELD_RALLY / MB_YIELD_POCKET) -> inert and
byte-exact; the emergent path in particular has the largest blast radius (§4.3)."""
import dataclasses


import pytest  # noqa: E402

from systems.mass_battle.sim import variant  # noqa: E402
from systems.mass_battle.sim import multi as M  # noqa: E402  (B17.05: the loops moved out of the module; `_reload` rebinds it to the variant's)
from engine.dice_engine import draw  # noqa: E402


def _using(rng):
    """Scope `rng` on the engine tree that is installed NOW (B17.12: `variant.install` evicts and rebuilds `modules.mass_battle.*`,
    so a `rngsource` imported at module level is the shipped tree's and is not the one the variant's engine reads)."""
    import importlib
    return importlib.import_module('modules.mass_battle.rngsource').using(rng)


def _reload(**flags):
    """The engine built from a config whose three yield switches are `flags` (each unnamed one off; B17.12: the module reads
    no process variable). `M` is rebound to the variant's multi-battle loops, since the module-level one is the shipped tree's."""
    global M
    off = {k: bool(flags.get(k)) for k in ('MB_YIELD_EMERGENT', 'MB_YIELD_RALLY', 'MB_YIELD_POCKET')}
    variant.install(dataclasses.replace(variant.DEFAULT, **off))
    import modules.mass_battle.config as C
    import modules.mass_battle.core.exchange as X
    import modules.mass_battle.core.state as S
    import modules.mass_battle.hierarchy.units as U
    import systems.mass_battle.sim.engine as E
    import modules.mass_battle.orchestration as O
    import systems.mass_battle.sim.multi as M
    return C, X, S, U, E, O


# ── §2.2 EMERGENT auto-entry ────────────────────────────────────────────────────────────────────────
def _pressured_pair(E, discipline=5):
    ua = E.build_unit('Line', 3, 'A', 'A', 20, discipline=discipline)
    ub = E.build_unit('Line', 3, 'B', 'B', 20)
    ua.hp = 0.4 * ua.hp_max  # cohesion 0.4 < 0.50 -> the §A.4 casualty trigger fires
    return ua, ub


def test_emergent_entry_on_disciplined_subunit():
    """ON: a disciplined (>=D_YIELD) subunit crossing the frac<0.50 casualty trigger enters yielding."""
    _, _, S, _, E, _ = _reload(MB_YIELD_EMERGENT=True)
    ua, ub = _pressured_pair(E, discipline=5)
    assert not ua.units[0].yielding
    with _using(draw.seeded(draw.H2("test_dg2_yield_residuals", 0))):
        S.morale_check_phase(ua, ub, 0)
    assert ua.units[0].yielding is True, "disciplined pressured subunit must enter yielding"


def test_emergent_skips_low_discipline():
    """ON: a subunit below D_YIELD erodes/routs exactly as today — it does NOT enter yielding."""
    _, X, S, _, E, _ = _reload(MB_YIELD_EMERGENT=True)
    ua, ub = _pressured_pair(E, discipline=X.D_YIELD - 1)
    with _using(draw.seeded(draw.H2("test_dg2_yield_residuals", 0))):
        S.morale_check_phase(ua, ub, 0)
    assert ua.units[0].yielding is False, "sub-D_YIELD subunit must not auto-yield"


def test_emergent_gate_off_is_inert():
    """OFF (default): the casualty trigger never sets yielding — rout dynamics unchanged (byte-exact)."""
    _, _, S, _, E, _ = _reload(MB_YIELD_EMERGENT=False)
    ua, ub = _pressured_pair(E, discipline=5)
    with _using(draw.seeded(draw.H2("test_dg2_yield_residuals", 0))):
        S.morale_check_phase(ua, ub, 0)
    assert ua.units[0].yielding is False, "OFF: emergent entry must be inert"


# ── §2.4 RALLY exit ─────────────────────────────────────────────────────────────────────────────────
def test_rally_reverts_recovered_yielding_subunit():
    """ON: at the between-turn lull a yielding subunit with healthy morale reverts to normal combat."""
    C, _, _, _, E, O = _reload(MB_YIELD_RALLY=True)
    ua = E.build_unit('Line', 3, 'A', 'A', 20)  # morale 6 == start -> >= 0.75*start
    ua.units[0].yielding = True
    M.between_turn_recovery(ua)
    assert ua.units[0].yielding is False, "recovered morale must rally the subunit"


def test_rally_keeps_pressured_yielding_subunit():
    """ON: a yielding subunit still below the rally morale fraction stays yielding (no premature reform)."""
    C, _, _, _, E, O = _reload(MB_YIELD_RALLY=True)
    ua = E.build_unit('Line', 3, 'A', 'A', 20)
    ua.units[0].yielding = True
    ua.set_morale(3)  # eff_morale 3 < 0.75*6 = 4.5
    M.between_turn_recovery(ua)
    assert ua.units[0].yielding is True, "morale below rally fraction must stay yielding"


def test_rally_gate_off_is_inert():
    """OFF (default): a yielding subunit is never auto-reverted at the turn boundary."""
    C, _, _, _, E, O = _reload(MB_YIELD_RALLY=False)
    ua = E.build_unit('Line', 3, 'A', 'A', 20)
    ua.units[0].yielding = True
    M.between_turn_recovery(ua)
    assert ua.units[0].yielding is True, "OFF: rally must be inert"


# ── §2.4 POCKET exit ────────────────────────────────────────────────────────────────────────────────
def _atom_at(U, anchor):
    su = U.Unit(shape='Line', troop_type='infantry', tier=3, starting_position=(0, 0))
    su._node_anchor = anchor
    return su


def test_pocket_map_edge():
    """A yielding body backed against the map edge (flee vector points off-field) is pocketed."""
    C, _, _, U, _, _ = _reload(MB_YIELD_POCKET=True)
    su = _atom_at(U, (0.0, 20.0))               # at the top edge
    # nearest enemy BELOW -> flee vector points UP, off the field (row < 0)
    assert su._yield_pocketed((-5.0, 20.0), [(5.0, 20.0)]) is True


def test_pocket_enemy_behind():
    """A yielding body with an enemy in its retreat direction (gotten behind) is pocketed."""
    C, _, _, U, _, _ = _reload(MB_YIELD_POCKET=True)
    su = _atom_at(U, (20.0, 20.0))
    # nearest enemy below (front); a second enemy ABOVE, within reach, sits in the flee path
    flee = (2 * 20.0 - 25.0, 2 * 20.0 - 20.0)   # reflect (25,20) through (20,20) -> (15,20), dir = up
    assert su._yield_pocketed(flee, [(25.0, 20.0), (18.0, 20.0)]) is True


def test_pocket_open_retreat_not_pocketed():
    """A yielding body with clear ground behind it (in-field, no enemy in the retreat path) is NOT pocketed."""
    C, _, _, U, _, _ = _reload(MB_YIELD_POCKET=True)
    su = _atom_at(U, (20.0, 20.0))
    flee = (2 * 20.0 - 25.0, 2 * 20.0 - 20.0)   # dir = up, one cell (19,20) in-field, no enemy behind
    assert su._yield_pocketed(flee, [(25.0, 20.0)]) is False


def test_pocket_removes_pool_malus():
    """A POCKETED yielding subunit fights in its own posture (the yield's `retreat` is lifted); a non-pocketed yielding subunit fights
    in the posture `retreat` (B19.12, MBA-04 step 4: the yield malus became the posture, `contact_draw.commitment`). Read on a body
    whose own stance is aggressive, so the two commitments differ."""
    C, X, _, U, E, _ = _reload(MB_YIELD_POCKET=True)
    import modules.mass_battle.core.contact_draw as CD
    u = E.build_unit('Line', 3, 'A', 'A', 20, discipline=5, stance='aggressive')  # eff_discipline 5 >= D_YIELD -> yield_active
    atom = u.units[0]
    own = CD.commitment(atom)
    atom.yielding = True
    yielding_c = CD.commitment(atom)                 # the posture `retreat`
    atom.pocketed = True
    pocketed_c = CD.commitment(atom)                 # the yield lifted: its own posture again
    assert own == C.STANCE_COMMITMENT['aggressive'] and yielding_c == C.STANCE_COMMITMENT['retreat']
    assert pocketed_c == own > yielding_c, f"pocketed commitment ({pocketed_c}) must exceed the yielding one ({yielding_c})"


def teardown_module(module):
    variant.restore()

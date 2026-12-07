"""ED-MB-0031 — stochastic rout breakpoint at the historical 15-30% casualty band
(Jordan historical research 2026-07-23: "routs would occur as early as 15% losses with 30% the
upper hand"). Verifies the break-point draw lands in the band, resilience skews it, a subunit routs
once its casualties cross it, the loser now breaks near the historical band (not ~90%), and it is
inert/byte-exact when gated off.

[ED-MB-0041, 2026-07-25] The DEFAULT IS NOW ON. It shipped OFF, and the casualty scoreboard measured
what that cost: the loser reached 61-87% casualties on every gauge row against this band's own 15-30%
expectation. Turning it on gives 29-41%. The flip drops the win-share count 10/20 -> 7/20 and is still
correct — see config.py's note at the flag. The on/off toggle below is unchanged and still exercises
both paths; only the assertion about which way it points has moved.
"""
import os
import statistics
import sys

import pytest

_SIM = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'sim'))
if _SIM not in sys.path:
    sys.path.insert(0, _SIM)

import modules.mass_battle.config as C  # noqa: E402
import modules.mass_battle.core.state as S  # noqa: E402
from systems.mass_battle.sim.engine import build_army, resolve_battle, SIDE_A_START_ROW, SIDE_B_START_ROW  # noqa: E402
from engine.dice_engine import draw  # noqa: E402
from modules.mass_battle import rngsource  # noqa: E402


def _unit(faction, disc=5, mor=6):
    sr = SIDE_A_START_ROW if faction == 'A' else SIDE_B_START_ROW
    return build_army([{'shape': 'Line', 'troop_type': 'infantry', 'unit_type': 'melee',
                        'discipline': disc, 'morale': mor, 'width': 6, 'depth': 2, 'troops': 1200,
                        'starting_position': (sr, 25)}], faction, faction, discipline=disc, morale=mor)


def test_default_is_on():
    """[ED-MB-0041] Ratified ON. This assertion previously read `is False`.

    It was not wrong when written — the flag moved the goldens, so gating it off kept them stable. What
    changed is the evidence: with the casualty scoreboard in place, OFF measurably means the loser is
    annihilated (61-87%) against this very band's 15-30% claim. A test that pins a default is pinning a
    DECISION, so when the decision is re-made on evidence the test moves with it — and says why, rather
    than being quietly deleted.
    """
    assert C.MB_STOCHASTIC_ROUT is True, (
        "stochastic rout is ratified ON (ED-MB-0041): OFF leaves the loser at 61-87% casualties against "
        "the 15-30% band this module tests. Reversible via MB_STOCHASTIC_ROUT=0.")


def test_band_is_historical():
    assert C.ROUT_ONSET_FRAC == pytest.approx(0.15)
    assert C.ROUT_CAP_FRAC == pytest.approx(0.30)


def test_breakpoint_in_band():
    with rngsource.using(draw.seeded(draw.H2("test_stochastic_rout", 12345))):
        for disc in (2, 3, 4, 5):
            su = _unit('A', disc=disc).units[0]
            assert getattr(su, '_rout_breakpoint', None) is None
            S._stochastic_break(su, 0.0)  # draws the break-point lazily
            bp = su._rout_breakpoint
            assert C.ROUT_ONSET_FRAC <= bp <= C.ROUT_CAP_FRAC, f"break-point {bp} outside the 15-30% band"


def test_resilience_orders_by_discipline():
    # a steady, disciplined body should be at least as resilient as a loose one
    lo = S._rout_resilience(_unit('A', disc=2).units[0])
    hi = S._rout_resilience(_unit('A', disc=5).units[0])
    assert hi > lo


def test_disciplined_skews_breakpoint_higher():
    # averaged over many draws, higher discipline -> break-point skewed toward the cap (holds longer)
    def mean_bp(disc, n=200):
        bps = []
        with rngsource.using(draw.seeded(draw.H2("test_stochastic_rout", 999))):
            for _ in range(n):
                su = _unit('A', disc=disc).units[0]
                S._stochastic_break(su, 0.0)
                bps.append(su._rout_breakpoint)
            return statistics.mean(bps)
    assert mean_bp(5) > mean_bp(2) + 0.01, "disciplined units must break later on average"


def test_break_fires_when_casualties_cross():
    su = _unit('A', disc=5).units[0]
    su._rout_breakpoint = 0.20  # pin a known break-point
    assert S._stochastic_break(su, 0.10) is False   # 10% losses -> below the point -> no break
    assert S._stochastic_break(su, 0.25) is True    # 25% losses -> past the point -> break


def _mean_loser_casualties(on, n=16, cells=False):
    """`cells` controls MB_CELL_MORALE, which must be pinned rather than inherited — see
    test_loser_breaks_near_historical_band and test_per_cell_break_subsumes_the_body_level_one."""
    import modules.mass_battle.config as cfg
    import modules.mass_battle.hierarchy.units as U
    prev = S.MB_STOCHASTIC_ROUT
    prev_cells = U.MB_CELL_MORALE
    prev_stand = cfg.STAND['arm']
    S.MB_STOCHASTIC_ROUT = on
    U.MB_CELL_MORALE = cells       # read by Unit.__post_init__ to decide whether to seed cells
    cfg.STAND['arm'] = 'off'       # the stand draw (B19.54) breaks and yields units by its own coin; this measures the break-point draw alone
    try:
        loser = []
        for s in range(n):
            with rngsource.using(draw.seeded(draw.H2("test_stochastic_rout", 3_000_000 + s))):
                ua, ub = _unit('A'), _unit('B')
                a0, b0 = ua.hp_max, ub.hp_max
                r = resolve_battle(ua, ub, 'Line', 'Line', {}, kind='multi', max_battle_turns=40)
                w = r.get('winner')
                if w == 'A':
                    loser.append(100 * (b0 - ub.hp) / b0)
                elif w == 'B':
                    loser.append(100 * (a0 - ua.hp) / a0)
        return statistics.mean(loser) if loser else 0.0
    finally:
        S.MB_STOCHASTIC_ROUT = prev
        U.MB_CELL_MORALE = prev_cells
        cfg.STAND['arm'] = prev_stand


def test_loser_breaks_near_historical_band():
    """With the gate ON the loser breaks far earlier than the ~90% grind — into/near the 15-30% band.

    Pinned to MB_CELL_MORALE=OFF, and that pin is the point: this test measures the BODY-LEVEL
    break-point, and per-cell morale supplies its own break-point one scale down. Were per-cell
    morale on, the OFF arm would already be broken by the cells and this would read as a no-op — see
    test_per_cell_break_subsumes_the_body_level_one, which asserts exactly that and is the reason for
    the pin rather than a separate curiosity.

    [ED-MB-0045 S7, corrected 2026-07-29] This docstring used to describe per-cell morale as "default
    ON since 2026-07-25". **That is false.** The flip was RETRACTED the same day it landed (the
    confounded measurement that produced CLAUDE.md §0.1), and `config.py:100` reads
    `MB_CELL_MORALE = environ.get('MB_CELL_MORALE', '0') == '1'   # RETRACTED to OFF 2026-07-25`.
    The pin here therefore matches the shipped default rather than departing from it — which changes
    nothing about the pin's correctness, but the reason given for it was wrong.
    """
    off = _mean_loser_casualties(False, cells=False)
    on = _mean_loser_casualties(True, cells=False)
    assert off > 60.0, f"baseline should grind to high casualties (got {off:.1f})"
    assert on < 45.0, f"stochastic rout must break the loser far earlier (got {on:.1f})"
    assert on < off - 30.0


def test_per_cell_break_subsumes_the_body_level_one():
    """[ED-MB-0042] With cells carrying their own break-points, the body-level flag stops mattering.

    Measured 2026-07-25: with MB_CELL_MORALE ON, the loser reaches ~35.6% casualties with stochastic
    body-rout OFF and ~36.1% with it ON — no separation at all. The cells break first (each drawing from
    the same 15-30% band, discipline-skewed) and CELL_BREAK_ROUT_FRAC ends the body before the
    subunit-level draw is ever consulted.

    This is recorded rather than quietly acted on. Read it for exactly what it measures: a CONDITIONAL
    about the arm this test pins ON, `MB_CELL_MORALE=1`.

    [ED-MB-0045 S7, corrected 2026-07-29] This paragraph used to conclude that MB_STOCHASTIC_ROUT "is
    now inert in the SHIPPED configuration ... so it is a retirement CANDIDATE". **That is false, and
    inverted.** It inherited the same mistaken premise as the docstring above — that per-cell morale
    ships ON. It does not (`config.py:100`, default `'0'`, RETRACTED 2026-07-25). In the SHIPPED
    configuration `atom.cell_morale` is empty, so the entire per-cell break block at
    `core/state.py:124-134` (`check_cell_breaks` / `propagate_cell_breaks` / `cohere_cells` /
    `CELL_BREAK_ROUT_FRAC`) is skipped, and `MB_STOCHASTIC_ROUT` at `core/state.py:135` — itself
    defaulted ON (`config.py:128`) — is the ONLY early break-point the engine ships. Far from being a
    retirement candidate, it is the single mechanism keeping shipped battles out of the ~90% grind;
    the subsumption measured below is what WOULD happen if the cell flag were flipped back on, which
    is why it is worth pinning, not evidence that the body-level flag is dead.
    """
    off = _mean_loser_casualties(False, cells=True)
    on = _mean_loser_casualties(True, cells=True)
    assert abs(on - off) < 10.0, (
        f"per-cell breaks should already be doing this work (off {off:.1f} vs on {on:.1f}); if these "
        f"have separated again, the cell break-point has stopped firing before the body-level one")
    assert off < 45.0, f"cells alone must break the loser well short of the grind (got {off:.1f})"


def test_contagion_reaches_the_cell_beside_it_after_a_deformation():
    """[ED-MB-0102, B19.74] A broken cell shakes the cells BESIDE it, read on live positions, not the cells whose LABELS are adjacent.

    Control: on the undeformed formation the shaken set is the label 8-neighbourhood (the move is conditional). Then a deformation: a
    label-adjacent cell is set 3 pitches away and a label-distant cell 1 pitch from the broken one. The far label-neighbour is not
    shaken; the label-distant near one is."""
    su = build_army([{'shape': 'Line', 'tier': 3}], 'A', 'A', anchor_col=20).units[0]
    su.seed_cell_morale()
    start = dict(su.cell_morale)
    b = (2, 2)

    def shaken_after(setup=None):
        su.cell_morale = dict(start)
        su.cell_morale[b] = 0.0
        if setup:
            setup()
        n = su.propagate_cell_breaks()
        return {c for c, m in su.cell_morale.items() if c != b and m < start[c]}, n

    label_nbrs = {(b[0] + dr, b[1] + dc) for dr in (-1, 0, 1) for dc in (-1, 0, 1) if (dr, dc) != (0, 0)}
    assert label_nbrs <= set(start)
    base_shaken, n = shaken_after()
    checked = len(base_shaken)
    assert checked >= 1 and base_shaken == label_nbrs and n == len(label_nbrs), "undeformed: shaken set must be the label 8-neighbourhood"

    far_label_nb, near_label_distant = (2, 3), (4, 4)
    br, bc = su._node_pos[b]

    def deform():
        su._node_pos[far_label_nb] = (br, bc + 3.0)             # label-adjacent, 3 pitches away
        su._node_pos[near_label_distant] = (br + 0.6, bc + 0.8)  # label-distant, 1 pitch away

    deformed, _ = shaken_after(deform)
    assert near_label_distant in deformed, "a cell one pitch from the broken one stands beside it, whatever its label"
    assert far_label_nb not in deformed, "a cell three pitches from the broken one does not, even with an adjacent label"


def test_a_drifted_body_keeps_its_cell_morale_on_the_live_ids():
    """[ED-1032, ED-MB-0041] A body that drifts to a Line keeps its cell morale on the live ids. Its broken men stand in the rear
    cells of the Line at the share they held and stay broken; the intact cells carry their troop-weighted morale and start-weighted
    break-point; no old id remains; and the next break check breaks nothing, because a renumbering is not a casualty."""
    with rngsource.using(draw.seeded(draw.H2("drift", 0))):
        army = build_army([{'shape': 'Arrowhead', 'tier': 3}], 'A', 'A', anchor_col=20)
        su = army.units[0]
        assert su.cell_morale, "MB_CELL_MORALE ships ON: a built body has cell morale"
        su.check_cell_breaks()                                   # draws every cell's break-point
        held = [c for c in su.cell_ids() if su.cell_troops.get(c, 0.0) > 0]
        assert len(held) >= 8
        for c in held[3:5]:
            su.cell_start_troops[c] *= 0.5                       # unequal start troops, so a start-weighted mean differs from a plain one
        for c in held[:3]:
            su.cell_troops[c] *= 0.9                             # a tenth lost: under every break-point
        for c in held[-3:]:
            su.cell_morale[c] = -1.0                             # broken, still holding men
        s0, m0 = su.broken_cell_share(), su.eff_morale

        def start_weighted_bp(ids):
            return sum(su.cell_start_troops[c] * su.cell_breakpoint[c] for c in ids) / sum(su.cell_start_troops[c] for c in ids)
        bp_intact0 = start_weighted_bp([c for c in held if su.cell_morale[c] > 0.0])
        bp_broken0 = start_weighted_bp([c for c in held if su.cell_morale[c] <= 0.0])
        fighting0 = sum(t for c, t in su.cell_troops.items() if not su.cell_broken(c))
        total0 = su.troop_total()
        assert 0.0 < s0 < 1.0

        su.discipline = C.MIN_DISCIPLINE['Arrowhead'] - 1      # below the shape's floor: it drifts
        army.check_drift()
        assert su.shape == 'Line'

        live = set(su.cell_ids())
        assert set(su.cell_morale) == set(su.cell_start_troops) == set(su.cell_breakpoint) == live == set(su.cell_troops)
        broken = [c for c in live if su.cell_broken(c)]
        checked = len(broken)
        assert checked >= 1, "the broken men are still broken after the drift"
        assert all(su.cell_morale[c] <= 0.0 for c in broken)
        assert set(broken) == set(sorted(live)[len(live) - checked:]), "the broken men stand in the rearmost cells of the Line"
        for c in live:                                           # each group's break-point is its start-weighted mean, drawn nothing new
            assert su.cell_breakpoint[c] == pytest.approx(bp_broken0 if c in broken else bp_intact0, rel=1e-12, abs=0.0)
        assert su.broken_cell_share() == pytest.approx(s0, rel=1e-12, abs=0.0)
        assert su.eff_morale == pytest.approx(m0, rel=1e-12, abs=0.0)
        assert sum(t for c, t in su.cell_troops.items() if not su.cell_broken(c)) == pytest.approx(fighting0, rel=1e-12, abs=0.0)
        assert su.troop_total() == pytest.approx(total0, rel=1e-12, abs=0.0)
        assert su.check_cell_breaks() == 0, "a renumbering breaks no cell"

        # the shipped grid path: an explicit width x depth footprint ignores the shape, so a drift to Line leaves the ids the SAME: the maps are
        # already right and nothing is renumbered, so the broken men stay exactly where they stand (none healed in front, none broken behind)
        grid_army = build_army([{'shape': 'Arrowhead', 'troop_type': 'infantry', 'unit_type': 'melee', 'width': 5, 'depth': 3,
                                 'troops': 1500, 'starting_position': (SIDE_A_START_ROW, 25)}], 'A', 'A')
        grid = grid_army.units[0]
        ids0 = set(grid.cell_ids())
        grid.check_cell_breaks()
        front_ids = sorted(ids0)[:2]                                        # the front cells broke under contact
        for c in front_ids:
            grid.cell_morale[c] = -1.0
        morale0, start0, bp0 = dict(grid.cell_morale), dict(grid.cell_start_troops), dict(grid.cell_breakpoint)
        grid.discipline = C.MIN_DISCIPLINE['Arrowhead'] - 1
        grid_army.check_drift()
        assert grid.shape == 'Line' and set(grid.cell_ids()) == ids0, "the grid footprint is the same cells under either shape"
        assert grid.cell_morale == morale0 and grid.cell_start_troops == start0 and grid.cell_breakpoint == bp0
        assert [c for c in sorted(ids0) if grid.cell_broken(c)] == front_ids, "the same cells are broken: none healed, none newly broken"

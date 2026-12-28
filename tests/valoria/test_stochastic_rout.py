"""The break-point at the historical 15-30% casualty band (ED-MB-0031; Jordan historical research 2026-07-23: "routs would occur as early as 15%
losses with 30% the upper hand"), drawn by each CELL (ED-MB-0041) with panic running cell to cell (ED-MB-0168, ED-MB-0167: each cell rolls for
itself). Verifies each cell's point lands in the band, Discipline skews it, a cell breaks once its casualties cross it, the loser breaks near the
band (not at the grind), and panic reaches a broken cell's neighbours on live positions. Each column and the unit draw points of their own in the same band (ED-MB-0186).
"""
import os
import statistics
import sys

import pytest

_SIM = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'sim'))
if _SIM not in sys.path:
    sys.path.insert(0, _SIM)

import modules.mass_battle.config as C  # noqa: E402
from systems.mass_battle.sim.engine import build_army, resolve_battle, SIDE_A_START_ROW, SIDE_B_START_ROW  # noqa: E402
from engine.dice_engine import draw  # noqa: E402
from modules.mass_battle import rngsource  # noqa: E402


def _unit(faction, disc=5, mor=6):
    sr = SIDE_A_START_ROW if faction == 'A' else SIDE_B_START_ROW
    return build_army([{'shape': 'Line', 'troop_type': 'infantry', 'unit_type': 'melee',
                        'discipline': disc, 'morale': mor, 'width': 6, 'depth': 2, 'troops': 1200,
                        'starting_position': (sr, 25)}], faction, faction, discipline=disc, morale=mor)


def test_default_is_on():
    """[ED-MB-0041, ED-MB-0168] The early break-point ships on, in the cells: a built body has cell morale, so its cells draw the 15-30% points.
    [ED-MB-0168] read `MB_STOCHASTIC_ROUT`, the body's one draw, until each cell drew its own."""
    assert C.MB_CELL_MORALE is True, "cell break-points are ratified ON: without them the loser grinds to annihilation"
    assert _unit('A').units[0].cell_morale


def test_band_is_historical():
    assert C.ROUT_ONSET_FRAC == pytest.approx(0.15)
    assert C.ROUT_CAP_FRAC == pytest.approx(0.30)


def _breakpoints(disc, bodies):
    """Every cell's drawn break-point over `bodies` freshly built bodies of Discipline `disc` (`check_cell_breaks` draws them, breaking none)."""
    bps = []
    for _ in range(bodies):
        su = _unit('A', disc=disc).units[0]
        assert not su.cell_breakpoint
        assert su.check_cell_breaks() == 0
        bps.extend(su.cell_breakpoint.values())
    return bps


def test_breakpoint_in_band():
    checked = 0
    with rngsource.using(draw.seeded(draw.H2("test_stochastic_rout", 12345))):
        for disc in (2, 3, 4, 5):
            for bp in _breakpoints(disc, 1):
                assert C.ROUT_ONSET_FRAC <= bp <= C.ROUT_CAP_FRAC, f"break-point {bp} outside the 15-30% band"
                checked += 1
    assert checked >= 4 * 8


def test_disciplined_skews_breakpoint_higher():
    # averaged over many cells, higher discipline -> break-point skewed toward the cap (holds longer)
    def mean_bp(disc):
        with rngsource.using(draw.seeded(draw.H2("test_stochastic_rout", 999))):
            return statistics.mean(_breakpoints(disc, 40))
    assert mean_bp(5) > mean_bp(2) + 0.01, "disciplined units must break later on average"


def test_break_fires_when_casualties_cross():
    su = _unit('A', disc=5).units[0]
    cell = sorted(su.cell_troops)[0]
    su.cell_breakpoint[cell] = 0.20  # pin a known break-point
    with rngsource.using(draw.seeded(draw.H2("test_stochastic_rout", 7))):   # the other cells draw theirs on the first check
        su.cell_felled[cell] = 0.10 * su.cell_start_troops[cell]
        su.check_cell_breaks()
        assert not su.cell_broken(cell)   # 10% losses -> below the point -> no break
        su.cell_felled[cell] = 0.25 * su.cell_start_troops[cell]
        assert su.check_cell_breaks() == 1 and su.cell_broken(cell)   # 25% losses -> past the point -> that cell, and no other, breaks


def _mean_loser_casualties(cells, n=16):
    """`cells` controls MB_CELL_MORALE: off, no cell has a break-point and no cell stands for itself. Returns (mean loser casualties in percent,
    fields with a winner)."""
    import modules.mass_battle.hierarchy.units as U
    prev_cells = U.MB_CELL_MORALE
    U.MB_CELL_MORALE = cells       # read by Unit.__post_init__ to decide whether to seed cells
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
        return (statistics.mean(loser) if loser else 0.0), len(loser)
    finally:
        U.MB_CELL_MORALE = prev_cells


def test_loser_breaks_near_historical_band():
    """The loser breaks far earlier than the grind, into or near the 15-30% band: the cells' own break-points and stand draws end the body
    (`ED-MB-0041`, `ED-MB-0168`). Control: with no cell morale the same seeds grind past 60%. Falsifier: a loser past 45%, or no field decided."""
    off, off_n = _mean_loser_casualties(cells=False)
    on, on_n = _mean_loser_casualties(cells=True)
    assert off_n >= 4 and on_n >= 4, f"too few decided fields to read: {off_n} off, {on_n} on"
    assert off > 60.0, f"baseline should grind to high casualties (got {off:.1f})"
    assert on < 45.0, f"cells breaking for themselves must end the loser far earlier (got {on:.1f})"
    assert on < off - 30.0


def test_panic_reaches_the_cell_beside_it_after_a_deformation(monkeypatch):
    """[ED-MB-0102, B19.74, ED-MB-0168] A broken cell's panic reaches the cells BESIDE it, read on live positions, not the cells whose LABELS are adjacent.

    Control: on the undeformed formation the cells asked to stand are the label 8-neighbourhood (the move is conditional). Then a deformation: a
    label-adjacent cell is set 3 pitches away and a label-distant cell 1 pitch from the broken one. The far label-neighbour is not asked; the
    label-distant near one is."""
    import modules.mass_battle.orchestration as O
    army = build_army([{'shape': 'Line', 'tier': 3}], 'A', 'A', anchor_col=20)
    su = army.units[0]
    su.seed_cell_morale()
    start = dict(su.cell_morale)
    b = (2, 2)
    asked = set()
    monkeypatch.setattr(O, 'stand_draw', lambda unit, atom, shock, cell: asked.add(cell) or O.STAND_STANDS)

    def asked_after(setup=None):
        asked.clear()
        su.cell_morale, su.panic_seen = dict(start), frozenset()
        su.cell_morale[b] = 0.0
        if setup:
            setup()
        O.stand_spread(army, 1)
        return set(asked)

    label_nbrs = {(b[0] + dr, b[1] + dc) for dr in (-1, 0, 1) for dc in (-1, 0, 1) if (dr, dc) != (0, 0)}
    assert label_nbrs <= set(start)
    base_asked = asked_after()
    assert base_asked == label_nbrs, "undeformed: the cells asked must be the label 8-neighbourhood"

    far_label_nb, near_label_distant = (2, 3), (4, 4)
    br, bc = su._node_pos[b]

    def deform():
        su._node_pos[far_label_nb] = (br, bc + 3.0)             # label-adjacent, 3 pitches away
        su._node_pos[near_label_distant] = (br + 0.6, bc + 0.8)  # label-distant, 1 pitch away

    deformed = asked_after(deform)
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
        m0 = su.eff_morale

        def start_weighted_bp(ids):
            return sum(su.cell_start_troops[c] * su.cell_breakpoint[c] for c in ids) / sum(su.cell_start_troops[c] for c in ids)
        bp_intact0 = start_weighted_bp([c for c in held if su.cell_morale[c] > 0.0])
        bp_broken0 = start_weighted_bp([c for c in held if su.cell_morale[c] <= 0.0])
        fighting0 = sum(t for c, t in su.cell_troops.items() if not su.cell_broken(c))
        total0 = su.troop_total()
        assert 0.0 < fighting0 < total0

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


def _body_and_struck(faces):
    """A levy of twelve files by four with a small enemy laid against each named side (`F` front, `L`, `R` its flanks), and the contacts
    `support_strain` reads."""
    import modules.mass_battle.orchestration as O
    from modules.mass_battle.hierarchy.units import Unit

    def unit(row, col, width, depth, adv):
        return Unit.of_type('heavy_infantry', 'Line', 2, (row, col), troops=100.0 * width * depth, width=width, depth=depth, advance_dir=adv)
    body = unit(30, 20, 12, 4, 1)
    fr, fc = body.front()
    ways = {'F': (fr, fc), 'L': (-fc, fr), 'R': (fc, -fr)}
    contacts = []
    for name in faces:
        way = ways[name]
        cells = O._rim_cells(body, way)
        at = body.mean_position(cells)
        enemy = unit(30, 20, 2, 2, -1)
        row, col = enemy.centroid()
        enemy._facing = (-way[0], -way[1])                      # it looks at the side it strikes
        enemy.translate(at[0] + 2 * way[0] - row, at[1] + 2 * way[1] - col)
        contacts.append((enemy, cells, list(enemy.cell_troops)))
    return body, contacts


def test_support_is_strained_more_the_more_sides_and_the_further_apart():
    """[ED-MB-0168; Jordan's statements 4 to 8] One side struck strains no cell's support; front and a flank strain the cells behind both; two
    opposite flanks strain them more; adding a side never lowers any cell's strain."""
    import modules.mass_battle.orchestration as O
    total = {}
    cells = {}
    for faces in ('F', 'FL', 'LR', 'FLR'):
        body, contacts = _body_and_struck(faces)
        cells[faces] = O.support_strain(body, contacts)
        total[faces] = max(cells[faces].values(), default=0.0)
    assert cells['F'] == {}
    assert 0.0 < total['FL'] < total['LR'], total
    assert cells['FL'] and all(cells['FLR'].get(c, 0.0) >= v - 1e-9 for c, v in cells['FL'].items()), 'a third side never steadies a cell'


def test_a_cell_giving_ground_as_ordered_is_not_asked_by_a_charge_of_foot():
    """[ED-MB-0168] A charge of foot on the front of a unit giving ground as ordered asks nothing; the same charge on the same unit not under that
    order rolls, and some seed fails. Once driven past its order (`stand_apply`) it rolls again."""
    import modules.mass_battle.orchestration as O
    army = build_army([{'shape': 'Line', 'tier': 3, 'discipline': 3}], 'A', 'A')
    atom = army.units[0]
    atom.discipline = max(atom.eff_discipline, C.D_YIELD)
    cell = sorted(atom.cell_troops)[0]
    shock = O.Shock('charge', 1, 'front', False)

    def results(ordered):
        atom.yielding, atom._yield_ordered = True, ordered
        out = []
        for seed in range(60):
            with rngsource.using(draw.seeded(draw.H2('ed_mb_0168_order', seed))):
                out.append(O.stand_draw(army, atom, shock, cell))
        return out
    assert all(r == O.STAND_STANDS for r in results(True))
    assert any(r != O.STAND_STANDS for r in results(False))
    atom.yielding, atom._yield_ordered = True, True
    O.stand_apply(atom, {c: O.STAND_BREAKS for c in atom.cell_troops})
    assert not atom._yield_ordered, 'half its men failed: it is driven back, not giving ground'

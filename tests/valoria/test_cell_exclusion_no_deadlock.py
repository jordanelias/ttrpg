"""ED-MB-0059 guard: the same-side cell-exclusion pass must never freeze a formation.

WHY THIS EXISTS. The pass shipped in its first form accepting a time-of-impact of s == 0.0, exactly as the cross-side
loop does. Bodies at pitch 1.0 that sit side by side are touching BY CONSTRUCTION, so accepting s == 0.0 capped
essentially the whole army to zero motion: frozen formations never closed, never contacted, and every battle ran to the
turn cap. Capping at s == 0.0 cannot un-overlap anything; the pass bounds a disjoint -> overlapping transition only.

The stop is `hierarchy.units._meet` now, every wanted path of both armies settled together. Every case here is one cell of
each of two units of one side, with the proposals set by hand; the control is where the two paths would have ended.
"""
import pytest  # noqa: E402

import modules.mass_battle.hierarchy.units as _hu  # noqa: E402
import modules.mass_battle.orchestration as _orch  # noqa: E402
from systems.mass_battle.sim import validators as _val  # noqa: E402
from systems.mass_battle.sim.engine import build_unit  # noqa: E402
from engine.dice_engine import draw  # noqa: E402
from modules.mass_battle import rngsource  # noqa: E402


@pytest.fixture
def field_path():
    """The exclusion pass lives inside resolve_toi_and_commit, which only runs under FIELD_MOVEMENT;
    on the grid oracle every assertion here would pass vacuously."""
    saved = [(m, m.FIELD_MOVEMENT, m.MB_NODE_COHESION) for m in (_hu, _orch)]
    _val._set_movement_path('node')
    try:
        yield
    finally:
        for m, fm, nc in saved:
            m.FIELD_MOVEMENT = fm
            m.MB_NODE_COHESION = nc


def _mk(name, faction, col):
    return build_unit('Line', 3, name, faction, col, troop_type='infantry', unit_type='melee',
                      power=4, command=4, discipline=5, morale=6, morale_start=None,
                      stance='balanced', speed='Standard', instructions=())


# ─── [ED-MB-0061] POSITIVE-BEHAVIOUR GUARD — the one the original pair could not provide ─────────
#
# The pass's POSITIVE behaviour (a guard that only passes when the pass does nothing is absent, not weak) and its one refusal.

def _two_units(start_gap=4.0, step=2.0, step_b=None):
    """One cell of each of two units of one side on a row, the first proposed `step` along the columns and the second
    `step_b` (default: `step` back, straight at the first). Returns `(second column - first column, the first's move, the same
    distance had each gone where it wanted)` after the commit. Proposals are set directly: ordinary formation movement rarely
    closes two same-side cells."""
    with rngsource.using(draw.seeded(draw.H2("test_cell_exclusion_no_deadlock", 20260730))):
        atoms = [_mk('A', 'A', 9).units[0], _mk('A2', 'A', 9).units[0]]
        cid = [(o_r, o_c) for o_r, o_c, _a, _b in _hu._oriented(atoms[0])][0]
        row, moves = 20.0, (step, -step if step_b is None else step_b)
        for u, col, move in zip(atoms, (10.0, 10.0 + start_gap), moves):
            u._node_pos = {cid: (row, col)}
            u.halted_cells = set()
            u._node_pending_proposal = {cid: (row, col, row, col + move)}
            u._node_pending_target_centroid = (row, 10.0 + start_gap / 2.0)
            u._node_pending_discipline = 5
        _hu.resolve_toi_and_commit(atoms, [])
        first, second = (u._node_pos[cid][1] for u in atoms)
        return second - first, first - 10.0, start_gap + moves[1] - moves[0]


def test_a_touching_pair_of_two_units_marches_on(field_path):
    """Two bodies already touching, marching the same way and closing by a hair: both march on, a pitch apart. Accepting
    s == 0.0 freezes both, which is how a whole army once stood still."""
    gap, moved, _wanted = _two_units(start_gap=1.0, step=1.01, step_b=1.0)
    assert moved > 0.9 and gap == pytest.approx(1.0, abs=0.02), (gap, moved)


def test_exclusion_actually_caps_a_closing_same_side_pair(field_path):
    """THE POSITIVE GUARD. Without the stop the pair ends where it wanted to: on one point."""
    on, _moved, off = _two_units()
    assert off == pytest.approx(0.0, abs=1e-9), (
        f"the fixture's two paths should end on one point, got separation {off}: they no longer close and the "
        f"assertion below is vacuous (§0.1 point 2).")
    assert on > off + 0.5, (
        f"two friends of different units closed on one another and were not stopped: separation {on}, wanted {off}.")


def test_exclusion_caps_a_pair_that_touches_EARLY_in_the_tick(field_path):
    """Kills the `s <= 0.5` mutant, which the 4.0-gap fixture above cannot.

    That pair's bodies first touch at s = 0.75 (they close 4.0 -> 0.0 and touch at separation 1.0),
    so a filter weakened to `s <= 0.5` still caps them and the mutant survives. This pair starts 1.5
    apart and closes 1.0 each, so first touch is at **s = 0.25** — inside the weakened filter's skip
    window. Under the mutant it is skipped and the bodies interpenetrate.

    The two cases together bracket the filter: one above 0.5, one below. A filter admitting only
    s > 0 passes both; any raised threshold fails this one."""
    on, _moved, off = _two_units(start_gap=1.5, step=1.0)
    assert off == pytest.approx(-0.5, abs=1e-9), (
        f"fixture drifted — unstopped, this pair should end 0.5 past each other, "
        f"got {off}; the ON assertion below would then be measuring the wrong thing")
    assert on == pytest.approx(1.0, abs=1e-6), (
        f"the pass must halt this pair exactly at body touch (separation 1.0), got {on}. A filter "
        f"threshold above s = 0.25 skips this pair entirely and lets the bodies interpenetrate.")

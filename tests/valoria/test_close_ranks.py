"""ED-MB-0028 — cell-level closing-ranks lifecycle (Jordan directive 2026-07-23):
"as cells lose troops, unengaged troops from other cells fill them in to keep engaged cells at
prescribed density; coverage shrinks as minimums aren't met — the internal-subunit version of
rotating troops."

Verifies the foundational primitive Unit.close_ranks(): leading ranks are refilled toward spawn
density from the rear, the rear depletes first, conservation holds, and it is inert when gated off.
"""
import os
import sys

import pytest

_SIM = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'sim'))
if _SIM not in sys.path:
    sys.path.insert(0, _SIM)

from systems.mass_battle.sim.engine import build_army, SIDE_A_START_ROW  # noqa: E402
import modules.mass_battle.hierarchy.units as HU  # noqa: E402


def _deep_subunit(width=3, depth=5, conc=100):
    spec = {'shape': 'Line', 'troop_type': 'infantry', 'unit_type': 'melee',
            'width': width, 'depth': depth, 'troops': width * depth * conc,
            'starting_position': (SIDE_A_START_ROW, 25)}
    return build_army([spec], 'A', 'A').units[0]


@pytest.fixture
def close_ranks_on():
    prev = HU.MB_CLOSE_RANKS
    HU.MB_CLOSE_RANKS = True
    yield
    HU.MB_CLOSE_RANKS = prev


def _front_hit(su, casualties):
    """Apply `casualties` evenly across the leading rank (orig_r == 0)."""
    front = [pid for pid in su.cell_troops if pid[0] == 0]
    per = casualties / len(front)
    for pid in front:
        su.cell_troops[pid] = max(0.0, su.cell_troops[pid] - per)


def test_default_gated_off():
    assert HU.MB_CLOSE_RANKS is True, (
        "close-ranks must default ON — Jordan ruled 2026-07-29 that every built mechanic defaults "
        "ON (ED-MB-0061). The prior assertion pinned the OPPOSITE policy and is superseded; per G20 "
        "a test asserting a flag defaults OFF protects the oracle, not the engine.")


def test_inert_when_off():
    """Still a valid behavioural claim — but it must FORCE the flag off, not assume the default.

    [ED-MB-0061] This used to rely on MB_CLOSE_RANKS defaulting OFF. That default is now ON, so the
    test was asserting inertness of an ACTIVE mechanism and failed. The inertness content is worth
    keeping (an OFF flag must be a true no-op, which is what makes the flag safe to pin in the grid
    oracle), so the flag is now pinned off explicitly for the duration of the test."""
    saved = HU.MB_CLOSE_RANKS
    HU.MB_CLOSE_RANKS = False
    try:
        su = _deep_subunit()
        _front_hit(su, 250)
        snapshot = dict(su.cell_troops)
        su.close_ranks()  # explicitly off -> no-op
        assert su.cell_troops == snapshot
    finally:
        HU.MB_CLOSE_RANKS = saved


def test_conservation(close_ranks_on):
    su = _deep_subunit()
    _front_hit(su, 250)
    before = sum(su.cell_troops.values())
    su.close_ranks()
    after = sum(su.cell_troops.values())
    assert abs(before - after) < 1e-6


def test_front_refilled_from_rear(close_ranks_on):
    su = _deep_subunit(width=3, depth=5)  # 1500 troops, 15 cells @100
    _front_hit(su, 250)                    # front rank down to ~16.7/cell
    su.close_ranks()
    # leading ranks restored to full prescribed density; the rearmost rank absorbed the loss
    for pid, t in su.cell_troops.items():
        if pid[0] == 0:
            assert t == pytest.approx(100.0), "front rank must be refilled to spawn density"
    rear_total = sum(t for pid, t in su.cell_troops.items() if pid[0] == max(p[0] for p in su.cell_troops))
    assert rear_total < 3 * 100.0, "the rear rank must have given up troops to the front"


def test_the_front_refilled_is_the_live_front(close_ranks_on):
    """B19.75: the fill order is the cells' live depth along the block's front, not their label rank. The label-rear rank is moved
    AHEAD of the label-front rank; the cells now in front are hit and refilled first, the label-front cells (now behind) give up the loss."""
    su = _deep_subunit(width=3, depth=5)
    last = max(pid[0] for pid in su.cell_troops)
    for c in range(3):
        a, b = (0, c), (last, c)
        su._node_pos[a], su._node_pos[b] = su._node_pos[b], su._node_pos[a]
    for pid in [p for p in su.cell_troops if p[0] == last]:      # the live front takes the casualties
        su.cell_troops[pid] -= 250 / 3
    su.close_ranks()
    checked = 0
    for pid, t in su.cell_troops.items():
        if pid[0] == last:
            checked += 1
            assert t == pytest.approx(100.0), "the cells now in front must be refilled to spawn density"
    assert checked == 3
    assert sum(t for pid, t in su.cell_troops.items() if pid[0] == 0) < 3 * 100.0, \
        "the label-front rank, now the live rear, must have given up the loss"


def test_depth_spent_before_frontage(close_ranks_on):
    su = _deep_subunit(width=3, depth=5)
    _front_hit(su, 500)  # lose a third of the block
    su.close_ranks()
    live_by_rank = {}
    for pid, t in su.cell_troops.items():
        live_by_rank.setdefault(pid[0], 0.0)
        live_by_rank[pid[0]] += (t > 0.5)
    # front ranks stay fully manned (3 live cells); the rear ranks are the ones that thin out
    assert live_by_rank[0] == 3, "frontage must be preserved"
    assert live_by_rank[max(live_by_rank)] < 3, "depth (rear) must be spent first"
    # as the next tick opens the places nobody stands in leave the field, and no reader of where the unit stands finds them; nobody steps back into one
    empty = {c for c, men in su.cell_troops.items() if men == 0}
    su.leave_empty()
    assert empty and su.taken == empty and not empty & set(su.cell_positions()) and len(su.cells_float()) == len(su.cell_troops) - len(empty)
    _front_hit(su, 60)
    su.close_ranks()
    assert all(su.cell_troops[c] == 0 for c in empty)


def test_shallow_cannot_sustain(close_ranks_on):
    # a 1-deep line has no reserve: close_ranks cannot refill it, so the front thins immediately
    su = _deep_subunit(width=6, depth=1)  # 600 troops, all front rank
    _front_hit(su, 300)
    su.close_ranks()
    front_avg = sum(su.cell_troops.values()) / len(su.cell_troops)
    assert front_avg == pytest.approx(50.0), "a shallow line has no depth to close ranks from"


def test_full_depletion_safe(close_ranks_on):
    su = _deep_subunit(width=2, depth=2)
    for pid in su.cell_troops:
        su.cell_troops[pid] = 0.0
    su.close_ranks()  # must not raise / divide-by-zero
    assert sum(su.cell_troops.values()) == 0.0


def test_the_fill_follows_the_blocks_front_not_its_first_bearing_or_its_advance_axis():
    """[B19.75] Depth is read along `front()`, the way the block is laid out: its start front turned by its wheel. Two ways to get it wrong,
    each a case here. (1) Where its men look is not the front: a block whose every man looks along an oblique bearing (about 153 degrees from its front) still
    refills its front rank first. (2) The advance axis `(advance_dir, 0)` is not the front once the block has wheeled: a block turned a quarter, its cells
    rotated about their centroid by the wheel's own rotation, refills the rank that now leads (label rank 0), not the rank that has the
    smallest row."""
    su = _deep_subunit(width=3, depth=5)
    su.cell_turn = {pid: HU._turn_between(su.front(), (0.8944, 0.4472)) for pid in su.cell_troops}
    last = max(pid[0] for pid in su.cell_troops)
    front = [pid for pid in su.cell_troops if pid[0] == 0]
    assert len(front) == 3
    for pid in front:
        su.cell_troops[pid] -= 250 / 3
    su.close_ranks()
    assert all(su.cell_troops[pid] == pytest.approx(100.0) for pid in front), "the front rank is refilled first"
    assert all(su.cell_troops[pid] < 100.0 for pid in su.cell_troops if pid[0] == last), "the rear gave up the loss"

    wh = _deep_subunit(width=3, depth=5)
    rc, rs = 0.0, -1.0                                                               # a quarter turn
    cr = sum(p[0] for p in wh._node_pos.values()) / len(wh._node_pos)
    cc = sum(p[1] for p in wh._node_pos.values()) / len(wh._node_pos)
    for pid, (r, c) in list(wh._node_pos.items()):                                    # the cells stand where the wheel puts them
        dr, dc = r - cr, c - cc
        wh._node_pos[pid] = (cr + rc * dr - rs * dc, cc + rs * dr + rc * dc)
    wh.settle_front(wh.front())
    assert wh.front() == pytest.approx((0.0, 1.0)), "the block has wheeled"
    lead = [pid for pid in wh.cell_troops if pid[0] == 0]
    assert len(lead) == 3
    for pid in lead:
        wh.cell_troops[pid] -= 250 / 3
    wh.close_ranks()
    assert all(wh.cell_troops[pid] == pytest.approx(100.0) for pid in lead), "the rank that leads the wheeled block is refilled first"
    assert all(wh.cell_troops[pid] < 100.0 for pid in wh.cell_troops if pid[0] == last), "the trailing rank gave up the loss"

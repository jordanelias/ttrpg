"""ED-MB-0165: how a body moves on the continuous field, read off fields fought through the engine's own entries.

Each test lays bodies out by hand. Most fight ticks (`run_battle`) or a field (`massbattle.resolve_field`) and read where the
bodies stand; two read which route a unit still holds, one of them moving the body by hand with no field fought.
"""
import math

import pytest

from engine.dice_engine import draw
from modules.mass_battle import massbattle, rngsource, terrain
from modules.mass_battle.config import ROUTE_BUDGET_TICKS, ROUTE_WAYPOINT_EPS
from modules.mass_battle.core.contact import check_orders
from modules.mass_battle.troop_types.table import carry_factors_of
from modules.mass_battle.hierarchy.units import Army, Order, Unit
from modules.mass_battle.orchestration import run_battle
from modules.mass_battle.orderofbattle import OrderOfBattle, UnitRow
from modules.mass_battle.resolution import tracing
from modules.mass_battle.troop_types import table
from modules.mass_battle.troop_types.registry import TROOP_TYPE_STATS, is_mounted
from .test_mass_battle_order_of_battle import _record


def _foot(position, advance_dir, width=8, troops=800, discipline=5, **kw):
    return Unit.of_type('heavy_infantry', 'Line', 2, position, troops=troops, width=width, depth=2, advance_dir=advance_dir,
                        discipline=discipline, **kw)


def _army(faction, *units, **kw):
    return Army(name=faction, faction=faction, power=4, command=4, discipline=5, discipline_start=5, morale=6, morale_start=6,
                units=list(units), **kw)


def _fight(a, b, ticks):
    """One bout of at most `ticks` ticks on a keyed stream."""
    with rngsource.using(draw.seeded(draw.H2("test_mass_battle_movement", 0))):
        run_battle(a, b, max_ticks=ticks)


def _standing(sub):
    """The positions of a traced unit's cells that still hold men."""
    return [cell['pos'] for cell in sub['cells'] if cell['troops'] > 0]


def _centre(sub):
    at = _standing(sub)
    return sum(r for r, _c in at) / len(at), sum(c for _r, c in at) / len(at)


def test_a_unit_with_a_sibling_advances_down_its_own_centre_column():
    """Where the body's centre stands after ten ticks: a sixteen-file unit with a sibling beside it, its enemy dead ahead, has gone
    forward and has not slipped sideways."""
    unit, sibling = _foot((120, 100), -1, width=16, troops=1600), _foot((120, 124), -1)
    a = _army('A', unit, sibling)
    row, col = unit._node_anchor
    enemy = _foot((100, 100), 1, width=16, troops=1600, stance='hold')
    assert enemy._node_anchor[1] == col, "control: the enemy stands dead ahead of the unit's centre"
    _fight(a, _army('B', enemy), ticks=10)
    assert row - unit._node_anchor[0] > 3.0, "control: the unit advanced"
    slip = abs(unit._node_anchor[1] - col)
    assert slip <= 0.05, f"the unit slipped {slip:.2f} cells sideways off its own column"


def test_a_unit_with_a_sibling_holds_the_column_its_route_ended_on():
    """Where the body's centre stands after its route: a unit sent six cells sideways beside a sibling, then closing on an enemy ahead, does
    not walk back to the column it deployed on."""
    unit, sibling = _foot((160, 100), -1), _foot((160, 120), -1)
    row, col = unit._node_anchor
    unit.orders = (Order('immediate', {'route': ((row, col - 6.0),)}),)
    a, b = _army('A', unit, sibling), _army('B', _foot((60, 90), 1, stance='hold'))
    for _ in range(18):
        _fight(a, b, ticks=1)
        if unit._route_idx == 1:
            break
    ended = unit._node_anchor
    assert abs(ended[1] - (col - 6.0)) <= ROUTE_WAYPOINT_EPS, "control: the route was marched"
    walked = []
    for _ in range(8):
        _fight(a, b, ticks=1)
        walked.append(abs(unit._node_anchor[1] - ended[1]))
    assert ended[0] - unit._node_anchor[0] > 3.0, "control: the unit then closed on the enemy ahead"
    assert max(walked) <= 0.05, f"the unit walked {max(walked):.2f} cells back towards the column it deployed on"


def test_a_unit_moved_sideways_holds_the_column_it_was_moved_to():
    """Where the body's centre stands after a relief's exchange has put it ten columns aside: it closes on the enemy ahead of its new place and
    does not walk back to the column it deployed on."""
    unit, sibling = _foot((160, 100), -1), _foot((160, 130), -1)
    unit.translate(0.0, 10.0)
    row, col = unit.centroid()
    a, b = _army('A', unit, sibling), _army('B', _foot((60, 110), 1, stance='hold'))
    walked = []
    for _ in range(8):
        _fight(a, b, ticks=1)
        walked.append(abs(unit.centroid()[1] - col))
    assert row - unit.centroid()[0] > 3.0, "control: the unit advanced"
    assert max(walked) <= 0.05, f"the unit walked {max(walked):.2f} cells off the column it was moved to"


def test_a_step_is_as_long_on_a_diagonal_as_along_an_axis():
    """How far a body has marched after two ticks with no enemy near enough to face: the same distance towards a waypoint on the diagonal as
    towards one along its row."""
    marched = []
    for dr, dc in ((0.0, 5.0), (5.0, 5.0)):
        unit = _foot((120, 100), -1, target_condition='in_range:1')
        start = unit._node_anchor
        unit.orders = (Order('immediate', {'route': ((start[0] + dr, start[1] + dc),)}),)
        _fight(_army('A', unit), _army('B', _foot((60, 100), 1, stance='hold')), ticks=2)
        assert unit.route, "control: the waypoint is inside the route budget"
        marched.append(math.dist(start, unit._node_anchor))
    along, diagonal = marched
    assert along > 1.0, "control: the unit marched"
    assert diagonal == pytest.approx(along, abs=1e-6), f"two ticks on the diagonal covered {diagonal / along:.3f} of the same march along a row"


def test_a_route_is_measured_against_every_bout_the_field_may_run_to():
    """Which route a unit holds once ordered: forty cells is kept by an army whose field may run six bouts, dropped by one of a single bout."""
    kept = {}
    for bouts in (1, 6):
        unit = _foot((120, 100), -1)
        row, col = unit._node_anchor
        unit.orders = (Order('immediate', {'route': ((row, col + 40.0),)}),)
        check_orders(_army('A', unit, max_bouts=bouts), 1, [])
        kept[bouts] = unit.route
    assert kept == {1: (), 6: ((row, col + 40.0),)}


def test_a_field_of_six_bouts_lets_a_unit_march_a_leg_longer_than_a_bout(monkeypatch):
    """Where a unit marched on a field fought through `resolve_field`: a waypoint twenty cells straight to its rear, past the nine a single
    bout's budget allows and more than a bout's march away, is kept by its standing order and stood on."""
    deployed, fight = [], massbattle.run_battle

    def fight_noting_where_it_deployed(a, b, **kw):
        deployed.append(a.units[0]._node_anchor)
        return fight(a, b, **kw)
    monkeypatch.setattr(massbattle, 'run_battle', fight_noting_where_it_deployed)

    def field(orders):
        side = OrderOfBattle((UnitRow('foot', 'heavy_infantry', 1000, standing_orders=orders),), 'line')
        enemy = OrderOfBattle((UnitRow('foot', 'heavy_infantry', 1000, posture='hold'),), 'line')
        deployed.clear()
        with tracing() as events:
            massbattle.resolve_field(_record(oobs=(side, enemy), max_bouts=6), draw.seeded(draw.H2("test_mass_battle_movement", 0)))
        return deployed[0], events

    (row, col), _events = field(())
    waypoint = (row + 20.0, col)
    start, events = field((('immediate', {'route': (waypoint,)}),))
    assert start == (row, col), "control: the two fields deploy alike"
    left = [math.dist(waypoint, _centre(e['a']['subunits'][0])) for e in events if e['cat'] == 'positions']
    dropped = [e['cat'] for e in events if e['cat'] in ('route_clamped', 'route_waypoint_stalled')]
    assert not dropped, f"the waypoint was dropped: {dropped}"
    assert min(left) <= ROUTE_WAYPOINT_EPS, f"the unit came no nearer the waypoint than {min(left):.1f} cells"
    arrived = 1 + next(t for t, d in enumerate(left) if d <= ROUTE_WAYPOINT_EPS)
    assert arrived > ROUTE_BUDGET_TICKS, f"control: the leg is longer than a bout's march (it took {arrived} ticks)"


def test_a_unit_rocking_in_place_gives_its_waypoint_up():
    """Which route a unit still follows: one pushed a cell nearer its waypoint and a cell farther by turns, never nearer than it has been, drops
    it after a bout's ticks. The pushes are made by hand on the whole body between calls of the route's own resolver, no field being fought."""
    unit = _foot((120, 100), -1)
    row, col = unit.centroid()
    unit.orders = (Order('immediate', {'route': ((row, col + 8.0),)}),)
    check_orders(_army('A', unit), 1, [])
    offered = 0
    while offered < 10 * ROUTE_BUDGET_TICKS:
        unit.translate(0.0, 1.0 if offered % 2 == 0 else -1.0)   # nearest on the first call, and on every other after it
        if unit._resolve_route_goal() is None:
            break
        offered += 1
    assert unit._route_idx == 1, f"the waypoint was still being offered after {offered} ticks with no nearer approach"
    assert offered == ROUTE_BUDGET_TICKS - 1, f"the waypoint was dropped after {offered + 1} ticks, not a bout's"


@pytest.mark.parametrize("discipline", [5, 2])
def test_foot_marches_at_one_pace_whatever_its_discipline(discipline):
    """How far a body has marched straight at a far enemy after four ticks: the pace their load leaves them, the same at Discipline 5 and at 2 (A5, ED-MB-0166)."""
    unit = _foot((160, 100), -1, discipline=discipline)
    row, _col = unit._node_anchor
    _fight(_army('A', unit), _army('B', _foot((60, 100), 1, stance='hold')), ticks=4)
    pace = carry_factors_of('heavy_infantry', 'primary')[1]
    assert pace < 1.0, "control: these men are slowed by what they carry"
    assert (row - unit._node_anchor[0]) / 4 == pytest.approx(pace, abs=1e-6)


def test_a_block_that_turns_as_it_marches_is_not_stopped_by_its_own_cells():
    """How far a lone sixteen-file unit gets in eighteen ticks towards an enemy far off to one side: nearly a cell a tick (C8, ED-MB-0166;
    with its own cells stopping one another it made under half of that)."""
    unit = _foot((200, 100), -1, width=16, troops=1600)
    row, col = unit.centroid()
    _fight(_army('A', unit), _army('B', _foot((150, 120), 1, width=16, troops=1600, stance='hold')), ticks=18)
    made = math.dist((row, col), unit.centroid())
    assert made >= 15.0, f"the unit made {made:.1f} cells in 18 ticks"


def test_a_pursuer_of_every_foot_kind_gains_on_a_unit_giving_ground():
    """How far a foot unit of each troop type, in each arm it carries, stands behind a yielding one after four ticks: nearer than
    it began, for every one of them (Jordan's ruling: a unit giving ground is slower than any pursuer; `MB_YIELD_PACE`)."""
    checked = 0
    for troop_type in sorted(TROOP_TYPE_STATS):
        if is_mounted(troop_type):
            continue
        for in_hand in table.IN_HAND:
            if in_hand == 'secondary' and not table.has_second(troop_type):
                continue
            pursuer = Unit.of_type(troop_type, 'Line', 2, (170, 100), troops=800, width=8, depth=2, advance_dir=-1, stance='balanced')
            if in_hand == 'secondary':
                pursuer.rearm(in_hand)
                pursuer.reforming = False
            giving = _foot((160, 100), 1, yielding=True)
            assert giving.yield_active, "control: the unit is giving ground"
            start = pursuer.centroid()[0] - giving.centroid()[0]
            _fight(_army('A', pursuer), _army('B', giving), ticks=4)
            gap = pursuer.centroid()[0] - giving.centroid()[0]
            assert giving.centroid()[0] < 160.0, f"control: the yielding unit gave ground before {troop_type}"
            assert gap < start - 0.5, f"{troop_type} ({in_hand}) did not gain on a unit giving ground: {start:.2f} -> {gap:.2f}"
            checked += 1
    assert checked >= 15, checked



@pytest.mark.parametrize('wide_is', ('A', 'B'))
def test_men_past_the_enemys_end_go_round_it(wide_is, monkeypatch):
    """Where the men of a forty-file unit stand against ten files that hold, on either side of the field: the files past the end come round behind the enemy, the
    nearer first, and strike; the furthest stay. On ground with no way round, or where equals meet, nobody does."""
    def behind(ticks, files=40, closed=False):
        """The files of the wide unit with a man beyond the enemy's last rank, and how many of its men are in contact."""
        up = wide_is == 'A'
        wide = _foot((106, 100) if up else (94, 100), -1 if up else 1, width=files, troops=files * 100)
        small = _foot((100, 115 if files == 40 else 100), 1 if up else -1, width=10, troops=1000, stance='hold')
        w, s = _army('W', wide), _army('S', small)
        w.no_way_round = s.no_way_round = closed
        last = [r for r, _c in small.cell_positions().values()]
        _fight(*((w, s) if up else (s, w)), ticks=ticks)
        past = {c[1] for c, (r, _k) in wide.cell_positions().items() if (r < min(last) - 0.5 if up else r > max(last) + 0.5)}
        return past, len(wide.halted_cells)
    early, late = behind(6), behind(16)
    assert late[0] and len(late[0]) > len(early[0]), f"files behind the enemy after 6 and 16 ticks: {sorted(early[0])}, {sorted(late[0])}"
    assert {0, 39}.isdisjoint(late[0]), f"the furthest files stay: {sorted(late[0])}"
    assert late[1] > behind(16, closed=True)[1], "those who came round strike"
    beside = {13, 14, 25, 26}   # the two files next to each of his ends, who turn on him as any man does
    assert behind(16, closed=True)[0] <= beside, "no way round"
    assert not late[0] <= beside
    assert not behind(16, files=10)[0], "nobody stands past an equal's end"
    monkeypatch.setattr(Unit, '_round_the_end', lambda self, foes, step: {})
    assert behind(16)[0] <= beside, "control: without the rule nobody else gets behind"


@pytest.mark.parametrize('ground, closed', ((terrain.OPEN_FLAT, False), (terrain.FOREST_BROKEN, True), (terrain.NARROW_PASS, True), (terrain.RIVER_CROSSING, False)))
def test_the_ground_closes_the_way_round(ground, closed, monkeypatch):
    """Whether either army may go round an enemy's end, as its field is fought on each ground: in no forest and in no narrow pass."""
    seen, fight = [], massbattle.run_battle
    monkeypatch.setattr(massbattle, 'terrain_row_for_territory', lambda *a, **kw: ground)
    monkeypatch.setattr(massbattle, 'run_battle', lambda a, b, **kw: (seen.append((a.no_way_round, b.no_way_round)), fight(a, b, **kw))[1])
    side = OrderOfBattle((UnitRow('foot', 'heavy_infantry', 300),), 'line')
    massbattle.resolve_field(_record(oobs=(side, side)), draw.seeded(draw.H2("test_mass_battle_movement", 0)))
    assert set(seen) == {(closed, closed)}


def test_broken_men_are_struck_while_an_enemy_can_reach_them():
    """What a broken body loses as it runs from foot who keep their place: a few men with its rear open, far more with the enemy round it, and nothing where
    those who stand against it have broken too."""
    def lost(round_it=False, both=False):
        ring = [_foot((104, 100), -1, width=10, stance='hold')]
        if round_it:
            ring += [_foot((100, 100), 1, width=10, stance='hold')] + [_foot((102, c), -1, width=2, troops=200, stance='hold') for c in (98, 110)]
        broken, apart = _foot((102, 100), 1, width=10, troops=1000), _foot((20, 20), 1, stance='hold')
        broken.routed = True
        for u in ring:
            u.routed = both
        places = [u.centroid() for u in ring]
        _fight(_army('A', *ring, _foot((200, 200), -1, stance='hold')), _army('B', broken, apart), ticks=5)
        assert both or [u.centroid() for u in ring] == places, "those who strike keep their place"
        return 1000 - broken.cur_troops
    assert 0 < lost() < lost(round_it=True) / 3
    last = Unit.of_type('levy', 'Line', 2, (102, 100), troops=4, width=1, depth=1, advance_dir=1)   # fewer than either blow fells
    last.routed = True
    a = _army('A', *(Unit.of_type('cavalry', 'Line', 2, at, troops=200, width=1, depth=1, advance_dir=way, discipline=5, stance='hold') for at, way in (((102, 101), -1), ((102, 99), -1))))
    b = _army('B', last, _foot((20, 20), 1, stance='hold'))
    started = b.hp
    _fight(a, b, ticks=2)
    assert last.cur_troops < 1, f"control: {last.cur_troops} of 4 are left"
    assert started - b.hp == pytest.approx(4 - last.cur_troops), "the army's count falls by the men who fell, once"

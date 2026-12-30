"""A1, ED-MB-0067 Part A (proposals/2026-09-25-squad-engagement-synthesis.md) — waypoint routes.

`Unit.route`/`_route_idx` (hierarchy/units.py) + `_resolve_route_goal` (composed on
`_resolve_maneuver_goal`, checked ahead of its enemy-cells gate so a route is followed with no
enemy in sight) + `check_orders`' path-length clamp (core/contact.py, `0.5*speed*max-ticks`,
ROUTE_BUDGET_TICKS/ROUTE_WAYPOINT_EPS in config.py). Also pins the two integration fixes this needed:
`_node_advance`'s target_centroid gate (hierarchy/units.py) and `run_battle`'s moving_a/moving_b
atom selection (orchestration.py), both widened with an `or` clause for an unfinished route.

Default route=() on every existing Unit -> every assertion here is about a NEWLY-exercised path;
byte-exactness for the untouched default is covered separately by bat.py --check (no BATTERY row
sets a route).

Waypoints below are built OFFSET FROM THE SUB-UNIT'S OWN LIVE `_node_anchor` (read right after
construction), never guessed from `starting_position` -- a first version of this file assumed the
anchor coincided with the raw spawn coordinate, which is FALSE (the anchor is the centroid of the
whole footprint, offset by the shape's own layout: verified here as (+1 row, +2 col) for a Line
tier-2 body, not (0, 0)) -- a review caught two tests whose stated distances were wrong (the
assertions still happened to pass by margin, but the comments were fabricated numbers). Building
from the live anchor makes every distance in this file exact by construction, not approximate.
"""
import math

import pytest

import modules.mass_battle.hierarchy.units as _hu
import modules.mass_battle.orchestration as _orch
from engine.dice_engine import draw
from modules.mass_battle import rngsource
from modules.mass_battle.config import (SIDE_A_START_ROW, SIDE_B_START_ROW, TICKS_PER_PHASE,
                                             MB_CAVALRY_SPEED_MULT, ROUTE_BUDGET_TICKS)
from modules.mass_battle.core.contact import check_orders
from modules.mass_battle.hierarchy.units import Order, Unit, Army
from modules.mass_battle.orchestration import run_battle
from modules.mass_battle.resolution import tracing


def _bare_subunit(faction='A', col=25, troop_type='infantry', target_condition=None):
    sr = SIDE_A_START_ROW if faction == 'A' else SIDE_B_START_ROW
    return Unit(shape='Line', troop_type=troop_type, tier=2,
                   starting_position=(sr, col), advance_dir=(-1 if faction == 'A' else 1),
                   stance='balanced', unit_type='melee', target_condition=target_condition)


def _route_unit_from_offsets(col_offsets, faction='A', target_condition=None, col=25):
    """Build a disc-5 (disc_mult=1.0) single-subunit Army whose ONE 'immediate' order sets a route
    of waypoints along the sub-unit's own anchor ROW, each `col_offsets[i]` columns to the side of
    its LIVE anchor column (not the raw starting_position column -- see module docstring). Returns
    (unit, subunit, anchor, route) so a test can assert against the exact, already-known distances
    (each waypoint is exactly `abs(col_offsets[i] - col_offsets[i-1])` from the previous one, and
    `abs(col_offsets[0])` from the anchor -- Manhattan == Euclidean here since every point shares
    the anchor's row)."""
    probe = _bare_subunit(faction=faction, col=col)
    ar, ac = probe._node_anchor
    route = tuple((ar, ac - off) for off in col_offsets)
    su = _bare_subunit(faction=faction, col=col, target_condition=target_condition)
    su.orders = (Order('immediate', {'route': route}),)
    u = Army(name=f'{faction}_route', faction=faction, power=4, command=4,
             discipline=5, discipline_start=5, morale=6, morale_start=6, units=[su])
    assert u.units[0]._node_anchor == (ar, ac), "control: two identically-constructed Units must anchor identically"
    return u, su, (ar, ac), route


def test_route_is_an_order_safe_field():
    """Regression pin: Order may set `route` (and `_route_idx`) without raising -- confirms both
    are in _ORDER_SAFE_FIELDS."""
    Order(trigger='immediate', behavior={'route': ((1.0, 2.0),), '_route_idx': 0})


def test_check_orders_fires_the_immediate_route_order():
    # offsets 2, 4 from the anchor -> waypoint-to-waypoint distance 2, cumulative 4 -- comfortably
    # inside the 9.0 budget verified below.
    u, su, anchor, route = _route_unit_from_offsets((2, 4))
    assert su.route == () and su._order_idx == 0
    check_orders(u, 1, [])   # 'immediate' fires regardless of enemy_cells (here: empty)
    assert su._order_idx == 1, "the immediate order must fire on the first check"
    assert su.route == route, \
        "both waypoints are within the path budget (cumulative distance 4 <= 9.0) -- neither should be clamped"


def test_route_speed_budget_matches_the_ruled_formula():
    """Value-level control on _route_speed_budget itself: 0.5*speed*max-ticks with speed=1 (Line,
    geometry.cell_speed) and max-ticks=ROUTE_BUDGET_TICKS=3*TICKS_PER_PHASE=18 -- 9.0, independent
    of the clamping test below (which only checks the clamp's EFFECT, not this number directly)."""
    su = _bare_subunit()
    assert TICKS_PER_PHASE == 6, "budget derivation assumes the shipped 3-phases-of-6 engagement; re-check ROUTE_BUDGET_TICKS's basis if this ever changes"
    assert su._route_speed_budget() == pytest.approx(9.0)


def test_path_budget_clamps_a_too_long_route():
    """B is 5 from the anchor (within the 9.0 budget); B->C is a further 10 (cumulative 15, past
    the budget) -- C must be dropped, and the route ends one waypoint short, not zero (a partial
    clamp, not an all-or-nothing rejection)."""
    u, su, anchor, (B, C) = _route_unit_from_offsets((5, 15))
    check_orders(u, 1, [])
    assert su.route == (B,), f"expected only B to survive the 9.0 budget, got {su.route}"


def test_route_waypoint_is_passed_before_the_next_is_chased():
    """'Done when a sub-unit ordered through waypoint B passes B before reaching C' -- drive
    advance_cells directly (bypassing run_battle) with target_centroid=None and enemy_cells=None,
    the exact case _node_advance's widened gate exists for (fact 1a of the brief)."""
    u, su, anchor, (B, C) = _route_unit_from_offsets((2, 4))   # both within the 9.0 budget
    check_orders(u, 1, [])
    assert su.route == (B, C), "both waypoints are within the 9.0 budget -- sanity check before the march"

    # Record the first tick the anchor comes within ROUTE_WAYPOINT_EPS of B and of C independently
    # of _route_idx's own bookkeeping (which increments at the START of the tick AFTER arrival, so
    # checking it directly against the anchor position at the same instant is off-by-one-tick and
    # was the first, wrong version of this test) -- the anchor-distance record is what "passes B
    # before reaching C" actually means.
    tick_at_b = tick_at_c = None
    for tick in range(1, 21):
        su.advance_cells(su.eff_discipline, None, enemy_cells=None)
        ar, ac = su._node_anchor
        if tick_at_b is None and math.hypot(ar - B[0], ac - B[1]) <= 1e-6:
            tick_at_b = tick
        if tick_at_c is None and math.hypot(ar - C[0], ac - C[1]) <= 1e-6:
            tick_at_c = tick
        if tick_at_c is not None:
            break
    assert tick_at_b is not None, "the sub-unit never reached B at all"
    assert tick_at_c is not None, "the sub-unit never reached C at all"
    assert tick_at_b < tick_at_c, f"B must be passed strictly before C is reached (tick_at_b={tick_at_b}, tick_at_c={tick_at_c})"
    # _route_idx's own increment happens at the START of the tick AFTER the anchor arrives (it is
    # read fresh from the PREVIOUS tick's end position -- see _resolve_route_goal), so one more
    # call is needed before the cursor itself reflects "C reached, route exhausted".
    su.advance_cells(su.eff_discipline, None, enemy_cells=None)
    assert su._route_idx == 2, f"route must be fully consumed once C is reached, got _route_idx={su._route_idx}"


def test_route_moves_a_subunit_with_no_enemy_in_sight():
    """Integration control for fact 2 (orchestration.py's moving_a/moving_b + cached_centroids.get
    fix): a full run_battle with the route-holder's target_atom held None throughout (target_
    condition='in_range:1', enemy starts ~19 rows away) -- 'no enemy in sight' in the brief's own
    words. Without the orchestration.py fix this atom is excluded from moving_a entirely and never
    calls advance_cells at all."""
    ua, sa, spawn, _route = _route_unit_from_offsets((2, 4), faction='A', target_condition='in_range:1')
    ub, _sb, _spawn_b, _route_b = _route_unit_from_offsets((), faction='B')   # plain far-side unit; no route of its own
    with rngsource.using(draw.seeded(draw.H2("test_mass_battle_routes", 0))):
        run_battle(ua, ub, max_ticks=6)
    assert sa.target_atom is None, "control: the enemy must still be out of the in_range:1 gate after 6 ticks"
    assert sa._route_idx >= 1 or sa._node_anchor != spawn, \
        "the route-holder never moved: run_battle's moving_a/moving_b must have excluded it"


# ─── Adversarial-review round 2 fixes ────────────────────────────────────────

def test_route_order_does_not_crash_on_the_legacy_lattice_arm():
    """Regression: a route order at MB_NODE_COHESION=0 (the legacy lattice arm -- documented
    elsewhere in this codebase, bat.py's own comment, as "not a way the game can be played", kept
    only as the byte-exact grid regression oracle) used to raise
    `AttributeError: 'Unit' object has no attribute '_node_anchor'` the instant check_orders
    tried to clamp the route (_clamp_route_to_budget dereferenced _node_anchor unconditionally).
    Must now be an explicit, harmless no-op: check_orders completes, the route is left unclamped
    (dead data -- _resolve_route_goal is unreachable on this arm via the normal call chain), and
    a direct advance_cells call on the legacy path with a route set also does not crash."""
    saved = _hu.MB_NODE_COHESION
    _hu.MB_NODE_COHESION = False
    try:
        su = _bare_subunit()
        su.orders = (Order('immediate', {'route': ((30, 20),)}),)
        assert not hasattr(su, '_node_anchor'), "control: this Unit must genuinely be on the legacy (non-node) arm"
        u = Army(name='A', faction='A', power=4, command=4, discipline=5, discipline_start=5,
                 morale=6, morale_start=6, units=[su])
        check_orders(u, 1, [])   # must not raise
        assert su.route == ((30, 20),), "unclamped (no node position to measure a budget from), but present -- not silently discarded either"
        su.advance_cells(su.eff_discipline, (30, 20), enemy_cells=None)   # must not raise
    finally:
        _hu.MB_NODE_COHESION = saved


def test_cavalry_route_budget_is_larger_than_infantrys():
    """A cavalry sub-unit's budget must include MB_CAVALRY_SPEED_MULT (3.0x by default), not the
    shape-table floor every troop type shares -- otherwise a cavalry route is bounded as if it
    marched at infantry pace, too short to reach a deployed enemy line at all."""
    su_inf = _bare_subunit(troop_type='infantry')
    su_cav = _bare_subunit(troop_type='cavalry')
    assert su_inf._route_speed_budget() == pytest.approx(9.0)
    assert su_cav._route_speed_budget() == pytest.approx(9.0 * MB_CAVALRY_SPEED_MULT)


def test_dropped_waypoint_is_traced_not_silent():
    """A waypoint beyond the budget must leave an observable record (this engine's existing
    observe-only trace seam, resolution.trace_event -- zero cost when tracing is off), not just a
    silently shorter route."""
    u, su, anchor, (B, C) = _route_unit_from_offsets((5, 15))   # B within budget; cumulative to C is not
    with tracing() as recorded:
        check_orders(u, 1, [])
        events = [e for e in recorded if e.get('cat') == 'route_clamped']
    assert su.route == (B,)
    assert len(events) == 1, f"expected exactly one route_clamped trace event, got {events}"
    assert events[0]['dropped'] == 1 and events[0]['kept'] == 1


def test_dropped_waypoint_is_not_traced_when_nothing_is_dropped():
    """Control: a route that fits entirely within budget must NOT emit a route_clamped event --
    otherwise the trace would be noise, not a diagnostic."""
    u, su, anchor, route = _route_unit_from_offsets((2, 4))
    with tracing() as recorded:
        check_orders(u, 1, [])
        events = [e for e in recorded if e.get('cat') == 'route_clamped']
    assert events == []


def test_reissuing_a_route_resets_the_cursor():
    """A caller that sets a NEW `route` without ALSO explicitly resetting `_route_idx` must not
    silently inherit the prior route's cursor position (e.g. resuming a brand-new route already
    'finished', or partway through, purely because of a stale index left over from the last one)."""
    u, su, anchor, (B, C) = _route_unit_from_offsets((2, 4))
    check_orders(u, 1, [])
    assert su.route == (B, C) and su._order_idx == 1
    su._route_idx = 2   # simulate having fully consumed this route already
    new_wp = (anchor[0], anchor[1] - 7)   # distance 7 from the anchor -- still within the 9.0 budget
    # A second order re-routes the sub-unit. The queue already advanced past index 0, so append a
    # tick:1 order (fires immediately at t=1, same as 'immediate' would here) as the SECOND order.
    su.orders = su.orders + (Order('tick:1', {'route': (new_wp,)}),)
    check_orders(u, 1, [])
    assert su._order_idx == 2, "the second (re-routing) order must also have fired"
    assert su.route == (new_wp,)
    assert su._route_idx == 0, "a fresh route must reset the cursor, not inherit the previous route's index"


def test_emergent_yield_abandons_a_route_rather_than_resuming_it_later():
    """[REVERSED at adversarial-pass round 2 -- this is the OPPOSITE assertion from round 1's
    now-deleted 'suspend' test, per Jordan's own correction of round 1's ruling.] `yield_active`
    can flip back to False because eff_discipline DROPS below D_YIELD (core/state.py's
    discipline-degradation check) -- the body getting WORSE, not recovering -- so 'resume once
    yield ends' resumed the route at exactly the moment the body was MORE disordered than when
    yield began. _resolve_route_goal must instead CLEAR the route (self.route=(), _route_idx=0)
    the moment yield_active is detected, and it must stay cleared even after yield_active later
    goes False."""
    u, su, anchor, (B,) = _route_unit_from_offsets((5,))   # within the 9.0 budget
    check_orders(u, 1, [])
    assert su.route == (B,)
    su.yielding = True
    assert su.yield_active, "control: yield_active must actually be True for this test to mean anything"
    with tracing() as recorded:
        assert su._resolve_route_goal() is None, "the route must not be offered as a goal while yield_active"
        events = [e for e in recorded if e.get('cat') == 'route_abandoned']
    assert su.route == () and su._route_idx == 0, "the route must be CLEARED (abandoned), not merely suspended"
    assert len(events) == 1 and events[0]['reason'] == 'yield', f"expected one route_abandoned/yield event, got {events}"
    su.yielding = False
    assert not su.yield_active
    assert su._resolve_route_goal() is None, \
        "an abandoned route must NOT resume once yield_active ends -- it is gone, not paused"
    assert su.route == (), "route data must stay cleared"


def test_retreat_stance_abandons_a_route_rather_than_resuming_it_later():
    """[REVERSED at adversarial-pass round 2] stance=='retreat' has no engine writer anywhere in
    this package (grep-confirmed) -- it is only ever set by an explicit order, i.e. already a
    commanded override, not a transient condition worth resuming through later. Must abandon the
    route (clear it) exactly like the yield case, not merely suspend it."""
    u, su, anchor, (B,) = _route_unit_from_offsets((5,))
    check_orders(u, 1, [])
    assert su.route == (B,)
    su.stance = 'retreat'
    with tracing() as recorded:
        assert su._resolve_route_goal() is None, "the route must not be offered as a goal while stance=='retreat'"
        events = [e for e in recorded if e.get('cat') == 'route_abandoned']
    assert su.route == () and su._route_idx == 0, "route data must be CLEARED (abandoned), not merely suspended"
    assert len(events) == 1 and events[0]['reason'] == 'retreat'
    su.stance = 'balanced'
    assert su._resolve_route_goal() is None, "an abandoned route must NOT resume once stance leaves 'retreat'"
    assert su.route == ()


# ─── Adversarial-review round 2 fixes (F2/F4/F5/F6/F11) ─────────────────────

def test_a_stalled_waypoint_is_dropped_after_the_route_budget_in_ticks():
    """F2: a waypoint has no general progress guarantee even once yield/retreat are handled
    correctly -- e.g. one placed where _node_advance's per-cell edge-clamping leaves the
    ACHIEVABLE anchor permanently more than ROUTE_WAYPOINT_EPS away from it. Since a pending route
    pre-empts every other _resolve_maneuver_goal branch unconditionally, an unreachable waypoint
    would otherwise lock the sub-unit forever. This drives _resolve_route_goal directly (not a full
    edge-clamp reproduction -- that is a much larger apparatus to construct) to isolate the
    stall-breaker's OWN bound: the anchor never actually moves closer to B across repeated calls,
    simulating 'no progress being made' regardless of cause."""
    u, su, anchor, (B, C) = _route_unit_from_offsets((5, 8))
    check_orders(u, 1, [])
    assert su.route == (B, C)
    for _ in range(int(ROUTE_BUDGET_TICKS) - 1):
        goal = su._resolve_route_goal()
        assert goal == B, "must keep offering the SAME unreached waypoint while under the tick bound"
    assert su._route_idx == 0, "control: cursor must not have moved yet"
    with tracing() as recorded:
        goal = su._resolve_route_goal()
        events = [e for e in recorded if e.get('cat') == 'route_waypoint_stalled']
    assert su._route_idx == 1, "the stalled waypoint must be force-dropped once the tick bound is reached"
    assert goal == C, "the goal must now be the NEXT waypoint (the route continues, it does not abort)"
    assert len(events) == 1 and events[0]['idx'] == 0, f"expected one route_waypoint_stalled event at idx 0, got {events}"


def test_route_only_atom_is_excluded_from_movement_on_the_legacy_arm():
    """F5: a route-only atom (no target_atom, no escort) must NOT be included in run_battle's
    moving_a/moving_b list on the legacy-lattice arm (MB_NODE_COHESION=0) -- advance_cells' legacy
    no-target branch (`else: cell_offsets[...] += actual_speed`) does not hold position, it marches
    the atom full-speed along advance_dir forever, so inclusion there was not the harmless no-op
    round 1's own docstring claimed (see orchestration._is_moving_atom's own docstring)."""
    saved = _hu.MB_NODE_COHESION
    _hu.MB_NODE_COHESION = False
    try:
        su = _bare_subunit()
        su.route = ((10.0, 10.0),)
        assert not hasattr(su, '_node_anchor'), "control: this must be the legacy arm"
        assert su.target_atom is None and su.escort_of is None, "control: genuinely no other movement goal"
        assert _orch._is_moving_atom(su) is False, \
            "a route-only atom on the legacy arm must be excluded from moving_a/moving_b"
    finally:
        _hu.MB_NODE_COHESION = saved


def test_route_only_atom_is_included_when_the_node_path_is_active():
    """Control for the above: the SAME route-only atom, on the node path (MB_NODE_COHESION default
    True here), must still be included -- this is the case _resolve_route_goal actually consumes as
    a real steering goal, so excluding it there would silently un-fix A1 entirely."""
    su = _bare_subunit()
    su.route = ((10.0, 10.0),)
    assert hasattr(su, '_node_anchor'), "control: this must be the node path"
    assert su.target_atom is None and su.escort_of is None
    assert _orch._is_moving_atom(su) is True, \
        "a route-only atom on the node path must still be included in moving_a/moving_b"


def test_resume_partway_escape_hatch_does_not_spend_budget_on_already_passed_legs():
    """F6: an order resuming a route partway (`_route_idx` set alongside `route` in the SAME
    behavior dict -- the escape hatch check_orders' own comment documents) must have its budget
    measured ONLY over the waypoints it will actually walk (route[_route_idx:]), never through
    whatever the array holds before that index -- those are legs the caller's own resume intent
    says are already behind the sub-unit. Built so the contrast is stark: waypoint 0 sits 20 away
    from the anchor (comfortably beyond the 9.0 budget on its own), waypoints 1 and 2 sit close to
    the anchor and to each other (well within budget if measured fresh)."""
    u, su, anchor, (wp0, wp1, wp2) = _route_unit_from_offsets((20, 3, 6))
    # Direct control: clamping from index 0 (the pre-fix default) really does drop everything --
    # confirms this scenario is a genuine test of the fix, not a vacuous one.
    assert su._clamp_route_to_budget((wp0, wp1, wp2), start_idx=0) == (), \
        "control: measuring from index 0 must blow the budget on wp0 alone (20 > 9.0) and drop the whole route"
    su.orders = (Order('immediate', {'route': (wp0, wp1, wp2), '_route_idx': 1}),)
    check_orders(u, 1, [])
    assert su._route_idx == 1, "the explicit resume index must be honored"
    assert su.route == (wp0, wp1, wp2), \
        f"resuming at index 1 must measure the budget only from wp1 onward (well within 9.0) -- got {su.route}"


def test_route_rejects_a_bare_coordinate_pair_instead_of_a_tuple_of_waypoints():
    """F11: `{'route': (30, 20)}` (a single coordinate pair, not wrapped in an outer tuple of
    waypoints) must fail loudly at Order construction -- it used to unpack as two waypoints `30`
    and `20` and crash deep inside _clamp_route_to_budget on the tick the order fires, far from
    where the mistake was made."""
    with pytest.raises(ValueError, match="waypoint"):
        Order(trigger='immediate', behavior={'route': (30, 20)})


def test_route_rejects_a_non_numeric_waypoint():
    with pytest.raises(ValueError, match="waypoint"):
        Order(trigger='immediate', behavior={'route': (('a', 'b'),)})


# ─── B19.54: the stand draw (26_MASS_BATTLE_rout_pursuit_and_giving_ground section 1) ───────────────────────────────────────────
# Both tests read the shipped arm (`config.STAND`, the troop file's `stand` block, `on`); the control of each is the same seeds planted `off`.

def _stand_events(events):
    return [e for e in events if e.get('cat') == 'draw' and e.get('kind') == 'stand']


def _charge_field(seed, def_type, instructions=(), reserve=True):
    """One horse unit charging one foot unit frontally from eight rows; the foot unit's army holds a reserve four rows behind it when `reserve`
    (the term `reserve_behind`, which the shipped seeds need for an unbraced levy ever to be drawn to stand). Returns (the struck unit, the field's
    stand-draw events in the order they were made: the first is the struck unit's, and the share of it lost at the moment its draw was applied)."""
    from engine.dice_engine import draw as _d
    att = Unit.of_type('cavalry', 'Line', 2, (SIDE_B_START_ROW - 2 - 8 + 10, 12), troops=200, width=4, depth=2, advance_dir=1)
    dfd = Unit.of_type(def_type, 'Line', 2, (SIDE_B_START_ROW + 10, 12), troops=200, width=4, depth=2, advance_dir=-1,
                       instructions=tuple(instructions), morale=6.0, morale_start=6.0)      # their army's spirit, as the season gives it
    held = ([Unit.of_type(def_type, 'Line', 2, (SIDE_B_START_ROW + 14, 12), troops=200, width=4, depth=2, advance_dir=-1,
                          instructions=('reserve',), morale=6.0, morale_start=6.0)] if reserve else [])
    ua = Army(name='A', faction='A', power=4, command=4, discipline=5, discipline_start=5, morale=6, morale_start=6, units=[att], dr=1)
    ub = Army(name='B', faction='B', power=4, command=4, discipline=5, discipline_start=5, morale=6, morale_start=6, units=[dfd] + held, dr=1)
    applied, real = [], _orch.stand_apply

    def record(atom, result):
        applied.append((atom, _loss(atom)))
        return real(atom, result)
    _orch.stand_apply = record
    try:
        with rngsource.using(_d.seeded(_d.H2('b1954_charge', seed))), tracing() as recorded:
            run_battle(ua, ub)
    finally:
        _orch.stand_apply = real
    first = next((loss for atom, loss in applied if atom is dfd), None)
    return dfd, _stand_events(recorded), first


def _loss(dfd):
    return 1.0 - dfd.cur_troops / dfd._start_troops


def _classify(dfd, drawn, at_draw):
    """What the field made of the struck unit: its stand draw's band, the share it had lost when the draw was applied, and whether it is
    routed or marked `gave_ground` at the end."""
    if not drawn:
        return 'no_draw'
    band = drawn[0]['band']
    if band == 'Failure':
        return 'broke_below_floor' if dfd.routed and at_draw < 0.15 else 'broke_at_or_above_floor'
    if band == 'Partial':
        return 'gave_ground' if dfd.gave_ground else 'gave_ground_unmarked'
    return 'stood' if not dfd.gave_ground else 'stood_but_marked'


def test_a_unit_struck_on_both_flanks_is_struck_on_two_faces():
    """CLASS game-state, lane mass_battle. `_compute_atom_sides` counts the distinct faces a body is struck on (the graded multi-side shock reads the count):
    a body struck from its left and its right is struck on two faces, one struck by two bodies abreast ahead of it on one."""
    def body(row, col, advance):
        return Unit.of_type('levy', 'Line', 2, (row, col), troops=200, width=4, depth=2, advance_dir=advance)
    struck = body(40, 40, 1)
    cells = lambda u: sorted(u.cell_positions())
    def pair(atk):
        return {'atom_a': atk, 'a_cells': cells(atk), 'atom_b': struck, 'b_cells': cells(struck)}
    left, right, ahead, ahead2 = body(40, 48, -1), body(40, 32, -1), body(44, 38, -1), body(44, 42, -1)
    left._facing, right._facing = (0.0, -1.0), (0.0, 1.0)   # each stands abeam and looks at the unit it strikes
    assert len(_orch._compute_atom_sides([pair(left), pair(right)])[id(struck)]) == 2
    assert len(_orch._compute_atom_sides([pair(ahead), pair(ahead2)])[id(struck)]) == 1
    # THE CASE THAT WAS A SIDE STRIKE: a wide body struck head-on by three narrower ones abreast, each on the cells of its front rank they meet
    wide = Unit.of_type('levy', 'Line', 2, (40, 20), troops=600, width=12, depth=2, advance_dir=1)
    front_row = max(q[0] for q in wide.cell_positions().values())
    abreast = [body(46, 20 + 4 * i, -1) for i in range(3)]
    pairs = []
    for atk in abreast:
        cols = [q[1] for q in atk.cell_positions().values()]
        met = sorted(c for c, q in wide.cell_positions().items() if q[0] == front_row and min(cols) <= q[1] <= max(cols))
        pairs.append({'atom_a': atk, 'a_cells': cells(atk), 'atom_b': wide, 'b_cells': met})
    assert len(_orch._compute_atom_sides(pairs)[id(wide)]) == 1, "three bodies met head-on across its front are one face"


def test_the_struck_arc_is_read_at_the_unit_from_its_front_vector():
    """CLASS game-state, lane mass_battle. The arc the stand draw reads (`orchestration._arc_of`) is one bearing per contact, from the struck unit's
    contact cells to the attacker's (their live float positions), against the struck unit's front as its block is laid out (`Unit.front`), binned
    by place: a body ahead of a unit's front is its front, one beside it that looks at it its flank, one behind it its rear. THE FALSIFIER OF "THE FRONT IS A VECTOR": the same unit wheeled to face the flanking
    body reads it as its front, and the body that was ahead (abeam after the quarter turn) as its flank, not a rear decided by float noise at 90 degrees; its cells merely LOOKING at the flanker do not turn its block. THE FALSIFIER
    OF "THE CONTACT IS WHERE THE BODIES MEET": a body whose corner meets the struck line's corner head-on is struck in front, though the bearing
    between the two whole bodies is 56 degrees; the flank is a body beside it that looks at it."""
    def body(row, col, advance):
        return Unit.of_type('levy', 'Line', 2, (row, col), troops=200, width=4, depth=2, advance_dir=advance)

    def arc(struck, atk, at=None, by=None):
        """`_arc_of` with the given contact cells (positions -> ids), or the whole bodies."""
        pick = lambda u, p: [c for c, q in u.cell_positions().items() if p is None or q == p]
        return _orch._arc_of(struck, atk, pick(struck, at), pick(atk, by))
    struck = body(40, 40, 1)                                     # faces +row (its line of advance), cols 40-43, front rank row 41
    ahead, beside, behind = body(44, 40, -1), body(40, 48, -1), body(34, 40, -1)
    beside._facing = (0.0, -1.0)                                 # it has come up abeam and looks at the unit
    got = {name: arc(struck, atk) for name, atk in (('ahead', ahead), ('beside', beside), ('behind', behind))}
    assert got == {'ahead': 'front', 'beside': 'flank', 'behind': 'rear'}, got
    corner = body(42, 43, -1)                                    # cols 43-46, front rank row 42: its left corner on the struck line's right corner
    assert arc(struck, corner) == 'front', "two fronts that point at one another meet in front, however their corners touch"
    assert arc(struck, corner, at=(41.0, 43.0), by=(42.0, 43.0)) == 'front', "a corner met head-on is struck in front"
    round_end = body(41, 44, -1)                                 # rows 41-42, cols 44-47: it overlaps the line's end and looks along the line at it
    round_end._facing = (0.0, -1.0)
    assert arc(struck, round_end) == 'front', "control: taken whole it stands ahead"
    assert arc(struck, round_end, at=(41.0, 43.0), by=(41.0, 44.0)) == 'flank', "the arc is read where the bodies meet"
    for cid in struck.cell_troops:
        struck.cell_turn[cid] = _hu._turn_between(struck.front(), (0.0, 1.0))   # its men look toward the flanking body; the block has not turned
    assert arc(struck, beside) == 'flank', "a block is not turned by where its men look"
    struck._facing, struck.cell_turn = (0.0, 1.0), {}   # the block wheeled a quarter turn to face +col
    turned = {name: arc(struck, atk) for name, atk in (('ahead', ahead), ('beside', beside))}
    assert turned == {'ahead': 'flank', 'beside': 'front'}, turned


def test_stand_draw_breaks_some_levy_below_the_floor(monkeypatch):
    """B19.54, gate 2: horse charging unbraced levy frontally, n 200 fields, arm `on`: some fields end with the levy routed at a loss below
    the casualty floor (0.15, `ROUT_ONSET_FRAC`), some with it giving ground, some with it standing (its draw cleared and it did not break below
    the floor); the same charge on a braced pike unit breaks it in fewer fields than it breaks the levy (over 400). Control: the same 200 seeds
    at `off` draw nothing (what breaks there is the army's own line, by its losses). Falsifier: a levy that never breaks below its floor with the draw on, a draw that returns one band
    at every seed. Game state: the field's units after `run_battle`. Lane: mass_battle."""
    from modules.mass_battle import config as _cfg
    n = 200
    with monkeypatch.context() as control:
        control.setitem(_cfg.STAND, 'arm', 'off')
        off = [_charge_field(s, 'levy') for s in range(n)]
    assert not any(drawn for _d, drawn, _l in off), 'control: at `off` the stand draws nothing'
    assert _cfg.STAND['arm'] == 'on', 'the shipped arm'
    tally, checked = {}, 0
    for s in range(n):
        dfd, drawn, at_draw = _charge_field(s, 'levy')
        checked += bool(drawn)
        k = _classify(dfd, drawn, at_draw)
        tally[k] = tally.get(k, 0) + 1
    print(f'\nB19.54 levy with a reserve, n={n}, arm on: {tally}')
    assert checked >= 200, f'the charge drew the stand in only {checked} of {n} fields'
    assert tally.get('broke_below_floor', 0) > 0 and tally.get('gave_ground', 0) > 0 and tally.get('stood', 0) > 0, tally
    assert 'gave_ground_unmarked' not in tally, 'a Partial must mark the part `gave_ground`'
    bare = {}
    for s in range(n):
        k = _classify(*_charge_field(s, 'levy', reserve=False))
        bare[k] = bare.get(k, 0) + 1
    print(f'B19.54 levy with no reserve, n={n}, arm on: {bare}')
    m = 400
    levy = pike = 0
    for s in range(m):
        levy += _classify(*_charge_field(s, 'levy')) == 'broke_below_floor'
        pike += _classify(*_charge_field(s, 'pike', instructions=('brace', 'hold'))) == 'broke_below_floor'
    print(f'B19.54 n={m}: levy broken below the floor in {levy} fields, braced pike in {pike}')
    assert pike < levy



def _fall_field(seed, units=10):
    """A ten-unit army of levy and a distant enemy (no contact inside the field); its commander is removed at tick 3."""
    from engine.dice_engine import draw as _d
    ua = Army(name='A', faction='A', power=4, command=4, discipline=5, discipline_start=5, morale=6, morale_start=6, dr=1,
              units=[Unit.of_type('levy', 'Line', 2, (SIDE_A_START_ROW, 4 + 6 * i), troops=100, width=2, depth=1, advance_dir=-1)
                     for i in range(units)])
    ub = Army(name='B', faction='B', power=4, command=4, discipline=5, discipline_start=5, morale=6, morale_start=6, dr=1,
              units=[Unit.of_type('levy', 'Line', 2, (SIDE_B_START_ROW - 12, 4 + 6 * i), troops=100, width=2, depth=1, advance_dir=1)
                     for i in range(units)])
    real = _orch.check_orders

    def fall_at_three(unit, t, enemy_cells):
        if t == 3 and unit is ua:
            unit.command = 0
        return real(unit, t, enemy_cells)
    _orch.check_orders = fall_at_three
    try:
        with rngsource.using(_d.seeded(_d.H2('b1954_fall', seed))), tracing() as recorded:
            run_battle(ua, ub, max_ticks=6)
    finally:
        _orch.check_orders = real
    return ua, [e for e in _stand_events(recorded) if e['side'] == 'A']


def test_a_generals_fall_breaks_some_units_not_all(monkeypatch):
    """B19.54 gate 3, ED-MB-0168: the army's commander removed from command at tick 3 of a ten-unit army, n 200 fields, arm `on`. The fall is
    felt first by the cells nearest his post, so only the units there roll; units stand apart here, so panic cannot carry to the rest. Most fields
    rout some units and not all, and no field asks a unit away from the post. Control: the same seeds at `off` rout every unit in every field
    (today's army-wide `set_morale(0.0)`). Falsifier: a fall that routs every unit, or none in most fields. Game state: the field's units after
    `run_battle`. Lane: mass_battle."""
    from modules.mass_battle import config as _cfg
    n = 200
    with monkeypatch.context() as control:
        control.setitem(_cfg.STAND, 'arm', 'off')
        assert all(sum(u.routed for u in _fall_field(s)[0].units) == 10 for s in range(n)), 'control: at `off` the fall routs all ten'
    mixed = 0
    for s in range(n):
        army, drawn = _fall_field(s)
        routed = sum(u.routed for u in army.units)
        assert 1 <= len(drawn) <= 2 and routed <= len(drawn), (s, len(drawn), routed)   # the post lies between the two middle units
        mixed += 0 < routed < 10
    assert mixed > n / 2, f'some units and not all broke in only {mixed} of {n} fields'

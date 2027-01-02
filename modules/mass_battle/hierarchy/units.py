"""modules.mass_battle.hierarchy.units — Unit and Army dataclasses (the army/unit hierarchy).
Stage-1 behaviour-frozen extract from orchestration.py. The DATA model + the per-object geometry/
movement/state methods. Depends only on LOWER layers — config, geometry (_oriented/footprint_for/
cell_speed/octagon), core.exchange (clamp_command),
troop_types.registry (stats_for), percell (build_column_grid) — and never imports orchestration
(no cycle). Re-imported by orchestration via star-import so every Unit(...)/Army(...) call site
is unchanged. [canonical: mass_battle_v30.md §A.3b/§A.4; derived_stats unit composition]"""
import bisect
import math
from engine.dice_engine import draw as _draw, fmath
from modules.mass_battle import rngsource  # single owner of engine randomness (see rngsource.py)
from dataclasses import dataclass, field
from typing import List, Tuple, Optional, Dict, Set
from modules.mass_battle.config import *
from modules.mass_battle.geometry import *
from modules.mass_battle.core.exchange import *
from modules.mass_battle.troop_types.registry import *
from modules.mass_battle.troop_types.table import IN_HAND, carry_factors_of, volley_range, volleys_of   # [B19.21] a body's volley reach and stock are its arm's columns
from modules.mass_battle.percell import *
from modules.mass_battle.resolution import *

# The maneuver, movement, contact and facing toggles this module reads (MB_ENVELOP_PATH, MB_SWEEP, FIELD_MOVEMENT,
# FIELD_CONTACT, MB_FACING_*, MB_ROLE_INSTRUCTIONS) are EngineConfig fields (B17.12), star-imported from
# config.py; the notes on their meaning stay here, beside the code that reads them.
# [movement-substrate review 06 — finding 2] Continuous-speed toggle. ON: a per-cell fractional-speed
# accumulator, so a discipline-degraded body advances at its TRUE average rate instead of flooring to 0
# each turn (floor(1*0.7)=0 freezes a slow degraded unit). Consumer-local here (advance_cells), like
# MB_ENVELOP_PATH/MB_SWEEP.
# [ED-1089, Jordan-ratified 2026-07-02: "yes, field movement is default."] The coordinate field is what runs
# by default; the integer grid remains available (FIELD_MOVEMENT=0 MB_NODE_COHESION=0) and stays the frozen
# byte-exact regression oracle, with those toggles pinned explicitly OFF in bat.py's grid digests.
# [movement-substrate review 06 — coordinate-field migration] FIELD_MOVEMENT is the continuous COORDINATE
# FIELD master toggle. Continuous positions require the node float path (MB_NODE_COHESION stores true floats
# in _node_pos): the field toggle therefore UNIFIES with it — field-ON implies the node path is active. A
# FIELD-ON / NODE-OFF run would silently half-migrate (legacy integer branch never emits floats), so
# run_battle enforces FIELD_MOVEMENT ⇒ MB_NODE_COHESION at setup (see run_battle).

# ─── FACING PHYSICS (anti-hyper-reactivity; movement-substrate review 06, facing-heading cluster) ───
# Cell-level facing STATE gating the octagon. Master toggle default OFF -> byte-exact (raw-movement-vector
# facing, instantly re-faced each turn, exactly as today). ON: facing becomes committed state with slew-rate,
# attention, an FOV blind arc, and rout-away facing. DEFAULT-OFF; F2 is NOT enabled — magnitudes below are
# ungrounded placeholders (calibrated debt), not ratified. Exported in __all__ so orchestration's
# star-import of units sees them.

# ─── ROLE INSTRUCTIONS → PRIMITIVES (MB-04, A5 role instincts; #445 U-3) ──────────────────────────────
# config.ROLE_SPEC gives each role a shape and an instruction package. This table is the SINGLE OWNER of
# which keywords the STANCE and FEINT primitives read (the 'stance:<s>' and 'feigned_retreat' rows, below);
# its other rows are reference: where a literal keyword is read elsewhere, or (None, why it is unwired). A keyword drives only a primitive that already existed; where none could
# honestly carry it, it stays unwired and says why, rather than gaining a fabricated effect.
#   * rows read through this table: 'stance:<s>' rows via Unit.eff_stance (the default posture a role
#     sets when the stance was never written on purpose -- an explicit stance, 'balanced' included,
#     always wins, as it does over every other role default in engine.build_army), and the 'feigned_retreat' row via
#     unit_lures at orchestration.resolve_feigned_retreat. Both read live, so an order that rewrites
#     `instructions` or `stance` mid-battle is honoured (no write-time copy to go stale).
#   * 'literal' rows were wired before MB-04 and are read by their keyword at the named site; listed so
#     the table covers the whole vocabulary, not re-routed (byte-exact).
# MB_ROLE_INSTRUCTIONS=0 restores the pre-MB-04 reading, where only the literal rows did anything.
ROLE_INSTRUCTION_PRIMITIVES = {
    # literal (pre-MB-04)
    'brace':   ('literal: brace', 'resolution._subunit_braced/_unit_braced (charge-shock floor, recoil); core.contact.check_orders (setup delay)'),
    'envelop': ('literal: envelop path', 'Unit._resolve_maneuver_goal -> _envelop_goal; Unit.advance_cells'),
    'sweep':   ('literal: sweep path', 'Unit._resolve_maneuver_goal -> _sweep_goal; Unit.advance_cells'),
    'kite':    ('literal: kite standoff band', 'Unit._resolve_maneuver_goal -> _kite_goal; Unit.advance_cells'),
    'reserve': ('literal: reserve commitment', 'systems.mass_battle.sim.multi.unit_in_reserve (workbench loop only)'),
    # MB-04 -- the STANCE primitive (STANCE_SPEED_MOD movement, STANCE_COMMITMENT intent, MB_SHOCK_HOLD_BRACE)
    'hold':    ('stance:hold', 'Unit.eff_stance'),
    'push':    ('stance:aggressive', 'Unit.eff_stance'),
    'charge':  ('stance:aggressive', 'Unit.eff_stance'),
    # MB-04 -- PP-256 Feigned Retreat (the same Army-wide feint the 'feign_retreat' order pseudo-field declares)
    'lure':    ('feigned_retreat', 'unit_lures -> orchestration.resolve_feigned_retreat, when an order turns the unit back (core.contact._apply_order)'),
    # unwired -- no existing primitive this keyword could honestly drive
    'pin':     (None, "pinning is emergent, not chosen: a body engaged in an enemy's front arc pins it "
                      "(MB_PIN_REACH, fixed_by_other in the per-cell refusal pass). Anvil's own behaviour is "
                      "brace and closing to contact at the balanced stance, which already fixes the enemy."),
    'loose':   (None, "open order is carried by the role's shape (GappedLine's footprint gaps); no "
                      "instruction-level spacing primitive exists, and adding one would be a new number."),
    'harass':  (None, "the only stand-off primitive is the kite band, and the one troop type offered "
                      "Skirmish (light_infantry, melee light_cut) has an EMPTY band there "
                      "(reach_for < MB_KITE_STANDOFF): it would hover and never strike."),
    'screen':  (None, "the screening primitive is escort mode, which needs a named friendly to screen; "
                      "the keyword names none, and yield (the other candidate) flees from tick 0."),
    # B19.56 -- the PURSUIT primitive: who may chase the broken is read from the troop registry, or this keyword
    'pursue':  ('pursuit', 'orchestration.may_pursue'),
    'volley':  (None, "redundant: volley fire is gated by unit_type == 'ranged' and ammunition; every "
                      "VolleyLine troop type is already ranged. VolleyLine carries no 'hold': that stance "
                      "freezes archers (STANCE_SPEED_MOD['hold'] = -99) and braces them against shock."),
    'shoot_move': (None, "redundant: a ranged body volleys whenever in range, moving or not; nothing to select."),
}
_STANCE_PREFIX = 'stance:'
_INSTRUCTION_STANCE = {k: p[len(_STANCE_PREFIX):] for k, (p, _w) in ROLE_INSTRUCTION_PRIMITIVES.items()
                       if p and p.startswith(_STANCE_PREFIX)}
_FEINT_KEYWORDS = frozenset(k for k, (p, _w) in ROLE_INSTRUCTION_PRIMITIVES.items() if p == 'feigned_retreat')


def unit_lures(unit):
    """True if any subunit's instructions declare PP-256's Feigned Retreat (the 'lure' row above).
    Read where the feint resolves, beside the order-set `Army.feigned`; mirrors
    multi.unit_in_reserve (systems/mass_battle/sim). False whenever MB_ROLE_INSTRUCTIONS is off."""
    return MB_ROLE_INSTRUCTIONS and any(k in _FEINT_KEYWORDS for a in getattr(unit, 'units', ())
                                        for k in getattr(a, 'instructions', ()))


__all__ = ['Unit', 'Army', 'Order', 'Officer', 'link_span', 'clamp_command', 'command_span', 'unit_conceded', 'MB_ENVELOP_PATH', 'MB_SWEEP', 'FIELD_MOVEMENT', 'FIELD_CONTACT',
           'MB_FACING_MODEL', 'MB_FACING_ATTENTION', 'MB_FACING_SLEW_BASE', 'MB_FACING_FOV_GATE', 'MB_FACING_ROUT',
           'MB_ROLE_INSTRUCTIONS', 'ROLE_INSTRUCTION_PRIMITIVES', 'unit_lures',
           'CELL_RADIUS', 'resolve_toi_and_commit', 'separate_all_bodies', 'turn_to_face_aggressors']

# [Stage A — true-adjacency halt] Per-cell physical-body radius.
# CELL_RADIUS (0.5, the body circle) is owned by geometry.py and arrives by the star import above.


def cell_bodies_for(atom, reach_front, floats=None):
    """One CellBody per cell of `atom`, aligned index-for-index with atom.cells_float() (both iterate _oriented(atom)
    order, so zip() pairs each float centre with its own body). The body is the circle of radius CELL_RADIUS; heading =
    the cell's facing (`Unit.cell_heading`, not `get_cell_facing`: a fleeing body still occupies its circle); reach_front = the atom's melee reach, passed in by the caller (reach_for(troop_type))
    so contact and collision feed the identical value. `floats` is `atom.cells_float()` when the caller holds it already.
    Pure/deterministic; no mutation of atom."""
    bodies = []
    for cid, (r, c) in zip(atom.cell_ids(), atom.cells_float() if floats is None else floats):
        fv = atom.cell_heading(cid)
        bodies.append(cellbody_from(float(r), float(c), (float(fv[0]), float(fv[1])), reach_front=reach_front))
    return bodies


def _more_aside(at, point):
    """Whether `point` lies more to the side of `at` than ahead of it or behind, on the field's own axes (armies are drawn up along its columns)."""
    return abs(point[1] - at[1]) >= abs(point[0] - at[0])


def march_pace(atom):
    """Cells a tick a body covers: foot one, horse `MB_CAVALRY_SPEED_MULT` times that (the one march pace, `ED-MB-0166` A5)."""
    return MB_CAVALRY_SPEED_MULT if is_mounted(atom.troop_type) else 1.0


def _turned(v, a):
    """`v` turned by `a` radians (row toward column positive, as `_turn_between` measures)."""
    c, s = fmath.cos(a), fmath.sin(a)
    return (v[0] * c - v[1] * s, v[0] * s + v[1] * c)


def _turn_between(u, v):
    """The signed turn from `u` to `v`, in (-pi, pi]; a turn within float noise of an exact reversal is +pi. 0 when either is nothing."""
    a = fmath.atan2(u[0] * v[1] - u[1] * v[0], u[0] * v[0] + u[1] * v[1])
    return math.pi if a < 1e-9 - math.pi else a   # [canonical: epsilon: float angle-wrap tolerance guard]


def _slew_facing(cur, desired, discipline):
    """Rotate `cur` toward `desired` by at most MB_FACING_SLEW_BASE*disc_mult degrees; return a unit vector.
    Zero-mag `desired` returns `cur` unchanged. Deterministic (no RNG). [movement-substrate review 06 — facing (b)]"""
    cmag = fmath.hypot(cur[0], cur[1])
    dmag = fmath.hypot(desired[0], desired[1])
    if dmag < 1e-9:  # [canonical: epsilon: float magnitude guard]
        return cur
    if cmag < 1e-9:  # [canonical: epsilon: float magnitude guard]
        return (desired[0] / dmag, desired[1] / dmag)
    cx, cy = cur[0] / cmag, cur[1] / cmag
    dx, dy = desired[0] / dmag, desired[1] / dmag
    ang = fmath.atan2(cx * dy - cy * dx, cx * dx + cy * dy)  # signed angle cur->desired
    disc_mult = 1.0 if discipline >= 5 else (0.7 if discipline >= 3 else 0.4)  # [canonical: mass_battle_v30.md §A.4 — Discipline degradation tiers]
    max_turn = math.radians(MB_FACING_SLEW_BASE * disc_mult)
    if ang > max_turn: ang = max_turn
    elif ang < -max_turn: ang = -max_turn
    ca, sa = fmath.cos(ang), fmath.sin(ang)
    return (cx * ca - cy * sa, cx * sa + cy * ca)


# Order.behavior may only set fields that are pure behavioral/targeting switches -- read fresh every tick,
# no cached derived state keyed off them. Fields that drive _oriented()/cell geometry (shape, tier, troops,
# concentration, starting_position) or a live position sign-multiplier (advance_dir) are DELIBERATELY
# excluded: __post_init__ distributes cell_troops over _oriented(self)'s ids exactly once at construction,
# so setattr-ing any of those mid-battle leaves cell_troops/cell_offsets stale against the new geometry
# (orphaned troops, or a cell teleported by a live sign-flip on accumulated cell_offsets).
_ORDER_SAFE_FIELDS = frozenset({
    'stance', 'instructions', 'unit_type', 'role',
    'target_condition', 'target_delay_ticks', 'order_target_idx',
    'escort_of', 'escort_offset', 'escort_engage_on_contact',
    # [DG-2, Jordan-ruled "build it now" 2026-07-08] `yielding` is a pure behavioural switch (like
    # `stance`), read fresh every tick via `yield_active` -- no cached derived state keyed off it,
    # same reasoning as every other field in this set.
    'yielding', 'conceded',    # `conceded` (CP-T04-03): a pure flag a `retreat_at` order sets, read by `unit_conceded` alone
    # [A1, ED-MB-0067 Part A] `route` (an ordered tuple of absolute waypoints) and `_route_idx` (its
    # cursor) are read fresh every tick by _resolve_route_goal -- no cached geometry keyed off
    # either, same reasoning as every other field in this set. `_route_idx` is included alongside
    # `route` so a re-routing order can reset the cursor to 0 in the SAME behavior dict as the new
    # route; without it, a subunit re-routed after partially following an earlier route would start
    # the new one part-way through (or already "finished") at whatever index the old route left it at.
    'route', '_route_idx',
    # [A4, ED-MB-0067 Part A] `fire_signal` is a PSEUDO-field: not a real Unit attribute at all, so
    # check_orders special-cases it (skips the generic setattr, adds the name to the issuing Army's
    # fired_signals set instead -- see check_orders' own comment). Listed here so an Order carrying it
    # passes construction-time validation like every other order-settable behavior key; it is the
    # order-writable path to fire a 'signal:' trigger from inside a battle, letting one order's OWN trigger
    # condition release a go-code for every OTHER pending order watching it, without messenger relay or
    # cross-Army broadcast (both still out of scope).
    'fire_signal',
    # [C4, ED-MB-0067 Part C / ED-MB-0071] `feign_retreat` is ALSO a PSEUDO-field, same shape as
    # `fire_signal` immediately above: not a real Unit attribute, so check_orders special-cases it
    # (skips the generic setattr, sets the ISSUING ARMY's `.feigned` instead of a Unit field --
    # PP-256's Feigned Retreat is an Army-wide tactic, per `Army.feigned`'s own declaration, not a
    # per-subunit one). Listed here for the same construction-time-validation reason as `fire_signal`.
    'feign_retreat',
    # [B19.60] `captured` is a real unit attribute: `0` is the standing order "no prisoners" (the unit as a pursuer takes none alive). Only 0 is admitted (see `Order.__post_init__`).
    'captured',
    # [B20.09, MNV section 2] Four more PSEUDO-fields, none a real Unit attribute (`core/contact._apply_order` reads each, none is `setattr`-ed):
    #   `pursue` (bool) is the standing answer to `enemy_broken`, read by `core/contact.chase_order` at the chase site and consumed unapplied, so it is
    #     legal only on that trigger; `feign` (bool) is `feign_retreat` under its plain name, the same Army-wide `feigned` (both spellings stay accepted);
    #   `reform` ({shape, depth, width}) changes a unit's formation: accepted and applied as NO CHANGE OF SHAPE until its reader lands
    #     (`26_MASS_BATTLE_movement_and_fatigue_as_data` section 4, B31) [ASSUMPTION: the reading that changes less -- basis: MNV "a row that needs one
    #     [mechanism] names it"; reversible: `_apply_order`'s one `reform` branch];
    #   `relieve` (the Unit this one relieves) is the commander's lull action, never a standing order's behaviour: `orderofbattle.ORDER_BEHAVIOURS`,
    #     the closed set a unit row draws on, does not name it, and `massbattle._apply_window_action` takes it in a lull only.
    'pursue', 'feign', 'reform', 'relieve',
    # `in_hand` ('primary' | 'secondary'): the arm the unit fights with, of the two its troop row names. Read fresh by every reader of the arm (`table.py`'s arm functions take it);
    #   `core/contact._apply_order` changes it through `rearm`, the one writer, because the change costs the tick.
    'in_hand',
})

# Recognized trigger prefixes -- validated eagerly at construction so a
# malformed trigger (a typo, e.g. 'tickk:4') fails loudly immediately rather than silently never firing
# for the rest of the battle (the two failure modes -- "malformed trigger" and "condition legitimately
# never met" -- are otherwise behaviourally indistinguishable to a caller; a condition that's correctly
# never satisfied SHOULD stay pending forever, that's by design, but a typo should not get that far).
_ORDER_TRIGGER_KINDS = ('immediate', 'enemy_broken', 'in_lull', 'flanked', 'tick:', 'enemy_range:', 'ally_at:', 'own_strength:', 'signal:')   # `enemy_broken` (B19.59) and `in_lull` (B20.09) carry no payload
_ORDER_NO_PAYLOAD = tuple(k for k in _ORDER_TRIGGER_KINDS if not k.endswith(':'))   # the kinds that are a bare name


@dataclass
class Order:
    """[Stage C] A single timed/conditional instruction queued on a Unit. trigger:
    'immediate' | 'tick:N' | 'enemy_range:D' | 'ally_at:D' (needs `ally`, a sibling unit's name, which `build_army` resolves to `waypoint_ref`) |
    'own_strength:FRAC' (ED-MB-0030 — fires when this subunit's current troops fall to <= FRAC of its
    spawn count, e.g. 'own_strength:0.5' = "act once I'm down to half": withdraw a spent body, commit a
    weakened one, brace when thinned, etc.) | 'signal:NAME' (A4, ED-MB-0067 Part A — a go-code: fires
    once NAME is in the issuing Army's `fired_signals` set, e.g. a caller does
    `unit.fired_signals.add('advance')` to release every pending order whose trigger is
    'signal:advance', on every subunit, in one act — see check_orders) | 'enemy_broken' (B19.59: the unit it was fighting has routed) |
    'in_lull' (B20.09: the bout has ended drawn and a lull is open; tested only in the lull between two bouts, `check_orders(..., lull=True)`). behavior: a dict of
    attribute->value, applied via setattr when the trigger fires (e.g. {'stance':'balanced',
    'instructions':('envelop',)}) -- restricted to _ORDER_SAFE_FIELDS (behavioral/targeting switches,
    including escort_of/escort_offset -- a subunit can switch INTO escort mode mid-battle via an
    order), not geometry/troop-accounting fields (see _ORDER_SAFE_FIELDS's own note for why).
    behavior may also set 'feign_retreat': bool (C4, ED-MB-0067 Part C / ED-MB-0071) -- a pseudo-field,
    not a real Unit attribute: once this order's trigger fires, the ISSUING ARMY's `.feigned` is set
    to the given value, pre-declaring a Feigned Retreat (PP-256) before the unit's normal rout check
    ever runs. Inert unless MB_FEIGNED_RETREAT is ON; resolved at the pursuit call site by the
    already-shipped feigned_retreat_recognized / feigned_retreat_check, unchanged by this field."""
    trigger: str
    behavior: dict = field(default_factory=dict)
    ally: Optional[str] = None                                         # B20.20: a sibling unit's name; required by, and lawful only with, an 'ally_at:D' trigger
    waypoint_ref: Optional[object] = field(default=None, repr=False)  # the sibling `ally` names, resolved by `build_army`, never authored; read by 'ally_at:D'

    def __post_init__(self):
        if self.trigger not in _ORDER_NO_PAYLOAD and not self.trigger.startswith(tuple(k for k in _ORDER_TRIGGER_KINDS if k.endswith(':'))):
            raise ValueError(f"Order.trigger {self.trigger!r} unrecognized; expected one of {_ORDER_TRIGGER_KINDS}")
        # [A4, ED-MB-0067 Part A] 'signal:NAME' carries a NAME, not a number -- validated separately,
        # outside the numeric-payload loop immediately below (which would otherwise try float(NAME)
        # and reject every legitimate signal name).
        if self.trigger.startswith('signal:') and not self.trigger[len('signal:'):]:
            raise ValueError(f"Order.trigger {self.trigger!r}: signal name must be non-empty")
        # Range-check the numeric payload EAGERLY at construction, so a malformed payload
        # ('own_strength:0.x5', 'tick:foo') fails when the order is queued, not on the tick the trigger is
        # tested. own_strength FRAC must be STRICTLY in (0.0, 1.0): FRAC>=1 fires at spawn (full strength,
        # never the intent), FRAC<=0 is permanently unfireable AND dams every order queued behind it
        # (check_orders stops at the first unfired order). tick/range payloads must be >= 0.
        for _pfx in ('tick:', 'enemy_range:', 'ally_at:', 'own_strength:'):
            if self.trigger.startswith(_pfx):
                _pay = self.trigger[len(_pfx):]
                try:
                    _v = float(_pay)
                except ValueError:
                    raise ValueError(f"Order.trigger {self.trigger!r}: payload {_pay!r} is not numeric")
                if _pfx == 'own_strength:':
                    if not (0.0 < _v < 1.0):
                        raise ValueError(f"Order.trigger {self.trigger!r}: own_strength FRAC must be strictly "
                                         f"in (0.0, 1.0) — FRAC>=1 fires at spawn, FRAC<=0 never fires")
                elif _v < 0:
                    raise ValueError(f"Order.trigger {self.trigger!r}: {_pfx.rstrip(':')} payload must be >= 0")
                break
        if self.trigger.startswith('ally_at:') != (self.ally is not None):
            raise ValueError("Order: 'ally_at:D' needs ally=<unit name>, and no other trigger takes one")
        if self.ally is not None and not (isinstance(self.ally, str) and self.ally):
            raise ValueError(f"Order.ally must be a unit's name (a non-empty str), got {self.ally!r}")
        bad = set(self.behavior) - _ORDER_SAFE_FIELDS
        if bad:
            raise ValueError(f"Order.behavior sets unsafe field(s) {sorted(bad)}; "
                              f"Order may only set {sorted(_ORDER_SAFE_FIELDS)} (see _ORDER_SAFE_FIELDS)")
        # [A4, ED-MB-0067 Part A] `fire_signal`'s value is a NAME (a non-empty str), validated eagerly for the
        # same reason every other malformed-payload case here is: a typo'd empty name should fail loud at
        # construction, not silently never release anything; a non-str likewise (an int is added to
        # fired_signals silently and never matches a 'signal:NAME' trigger's own str split, a list raises an
        # unhashable-type TypeError deep inside `unit.fired_signals.add(v)`, mid-battle).
        if 'fire_signal' in self.behavior:
            _fs = self.behavior['fire_signal']
            if not isinstance(_fs, str) or not _fs:
                raise ValueError(f"Order.behavior['fire_signal'] must be a non-empty string name, got {_fs!r}")
        # [B20.09] The four pseudo-fields' values, refused at construction as `fire_signal`'s is: `pursue` and `feign` are true or false, `pursue` only on
        # `enemy_broken` (the one site that reads it consumes the order unapplied, `contact.chase_order`) or as a commander's word on the spot (`Unit.called_back`); `reform` is `{shape, depth, width}`, a non-empty
        # subset of those keys (a shape a name, a depth and a width whole numbers of at least 1); `relieve` is the Unit relieved.
        for _flag in ('pursue', 'feign'):
            if _flag in self.behavior and not isinstance(self.behavior[_flag], bool):
                raise ValueError(f"Order.behavior[{_flag!r}] must be true or false, got {self.behavior[_flag]!r}")
        if 'pursue' in self.behavior and self.trigger not in ('enemy_broken', 'immediate'):
            raise ValueError(f"Order.behavior['pursue'] answers the trigger 'enemy_broken', or is given on the spot ('immediate'); this order's trigger is {self.trigger!r}")
        if 'reform' in self.behavior:
            _rf = self.behavior['reform']
            if not (isinstance(_rf, dict) and _rf and set(_rf) <= {'shape', 'depth', 'width'}):
                raise ValueError(f"Order.behavior['reform'] must be a non-empty dict of shape, depth and width, got {_rf!r}")
            if 'shape' in _rf and not (isinstance(_rf['shape'], str) and _rf['shape']):
                raise ValueError(f"Order.behavior['reform']['shape'] must be a shape name, got {_rf['shape']!r}")
            for _k in ('depth', 'width'):
                if _k in _rf and (isinstance(_rf[_k], bool) or not isinstance(_rf[_k], int) or _rf[_k] < 1):
                    raise ValueError(f"Order.behavior['reform'][{_k!r}] must be a whole number of at least 1, got {_rf[_k]!r}")
        if 'relieve' in self.behavior and not isinstance(self.behavior['relieve'], Unit):
            raise ValueError(f"Order.behavior['relieve'] must be the Unit relieved, got {self.behavior['relieve']!r}")
        # [B19.60] `captured`'s one value is 0 ("no prisoners"); any other is refused at construction, not read as a share.
        if 'captured' in self.behavior and (isinstance(self.behavior['captured'], bool) or self.behavior['captured'] != 0):
            raise ValueError(f"Order.behavior['captured'] must be 0 (no prisoners), got {self.behavior['captured']!r}")
        # `route`'s waypoints must each be a 2-tuple/2-list of numbers, validated eagerly for the same reason:
        # `{'route': (30, 20)}` (a single coordinate pair, not wrapped in an outer tuple) unpacks as two
        # waypoints `30` and `20` and would crash inside _clamp_route_to_budget on the tick the order fires
        # (`wr, wc = route[idx]` against a bare int).
        if 'route' in self.behavior:
            for _wp in self.behavior['route']:
                if not (isinstance(_wp, (tuple, list)) and len(_wp) == 2
                        and all(isinstance(_x, (int, float)) for _x in _wp)):
                    raise ValueError(f"Order.behavior['route'] waypoint {_wp!r} must be a 2-tuple/2-list of numbers")


@dataclass
class Unit:
    shape: str
    troop_type: str           # 'infantry'|'cavalry' etc. — anatomical type (v8 legacy)
    tier: int
    starting_position: Tuple[int, int]
    advance_dir: int = 1
    stance: str = "balanced"
    # unit_type governs combat role. 'melee' = engages at contact.
    # 'ranged' = fires in Phase 2 Volley at any enemy in line of sight, then optionally
    # closes to melee. [canonical: mass_battle_v30.md §A.7 Phase 2 Volley]
    unit_type: str = "melee"
    order_target_idx: Optional[int] = None
    cell_offsets: Dict[Tuple[int, int], int] = field(default_factory=dict)
    cell_offsets_c: Dict[Tuple[int, int], int] = field(default_factory=dict)
    halted_cells: Set[Tuple[int, int]] = field(default_factory=set)
    target_atom: Optional[object] = field(default=None, repr=False)
    # [class-B] targeting extensions
    target_delay_ticks: int = 0          # hold N ticks before first targeting; decremented each assign_targets call
    target_condition: Optional[str] = None  # None/'nearest'(default) | 'weakest' | 'in_range:N' | 'direct'
    # F-ii: last movement speed per orig coord (only updated when cell actually moves)
    cell_last_speed: Dict[Tuple[int, int], int] = field(default_factory=dict)
    # Per-cell raw movement vector for octagon angle computation.
    # Stored as (dr, dc) — the actual direction the cell moved last turn.
    # Initialized to advance_dir on first use. Updated whenever a cell moves.
    # [canonical: Jordan design — octagon facing = raw movement vector]
    cell_facing_vec: Dict[Tuple[int, int], Tuple[int, int]] = field(default_factory=dict)
    # [ED-MB-0041 phase 1] Per-cell morale (Jordan: "the cell is the primitive ... a cell should be able
    # to have worse morale than another cell in same subunit"). EMPTY until seeded, and empty means the
    # scalar path below is used verbatim -- so an unseeded subunit is byte-exact.
    cell_morale: Dict[Tuple[int, int], float] = field(default_factory=dict)
    # [ED-MB-0041 phase 2b] Per-cell strength at seed time + each cell's OWN drawn break-point.
    cell_start_troops: Dict[Tuple[int, int], float] = field(default_factory=dict)
    column_breakpoint: Dict[int, float] = field(default_factory=dict)   # each column's own loss break-point, drawn once (`core/state.py::_break_of_losses`)
    rout_breakpoint: float = None                                      # the unit's own, the same draw
    spent_asked: Dict[Tuple[int, int], int] = field(default_factory=dict)  # the clash each cell was last asked to stand for being spent
    cell_breakpoint: Dict[Tuple[int, int], float] = field(default_factory=dict)
    cell_felled: Dict[Tuple[int, int], float] = field(default_factory=dict)   # men felled in each cell (`percell._apply_with_spill`); the cell's break-point reads it, so men passed forward break nothing
    panic_seen: frozenset = frozenset()   # broken cells whose neighbours have already rolled (`orchestration.stand_spread`)
    strain: Dict[Tuple[int, int], float] = field(default_factory=dict)   # support pulled more than one way, per cell, this tick (`orchestration.support_strain`)
    # Position snapshot at start of advance_cells, used to revert on
    # discipline-pass collision (cell returns to its formation slot).
    # [canonical: Jordan design 2026-05-12 — discipline-gated formation hold]
    _prev_offsets: Dict[Tuple[int, int], int] = field(default_factory=dict)
    _prev_offsets_c: Dict[Tuple[int, int], int] = field(default_factory=dict)
    cell_turn: Dict[Tuple[int, int], float] = field(default_factory=dict)   # each cell's own facing on the field path: radians off its unit's front (`cell_heading`)
    _prev_facings: Dict[Tuple[int, int], Tuple[int, int]] = field(default_factory=dict)
    # Cells that actually moved this turn (vs halted or already-at-target).
    # Used by resolve_cross_side_contention to distinguish moving vs static cells.
    # Reset at top of advance_cells. [canonical: Jordan design 2026-05-12 — speed priority]
    _moved_this_turn: Set[Tuple[int, int]] = field(default_factory=set)
    # [field-movement, default OFF] per-cell fractional-speed carry for FIELD_MOVEMENT (continuous speed).
    # Empty and untouched on the default (floor) path -> byte-exact. [movement-substrate review 06 — finding 2]
    _speed_accum: Dict[Tuple[int, int], float] = field(default_factory=dict)
    # P-C: role drawn from the troop_type-gated menu (FM position→role) + the instruction package
    # the role applies. Which keyword drives which primitive is ROLE_INSTRUCTION_PRIMITIVES (MB-04).
    role: Optional[str] = None
    instructions: Tuple[str, ...] = ()
    # Continuous-scale (Jordan directive 2026-06-03): when `troops` is set the footprint is
    # generated from (troops, concentration) via footprint_for and `tier` becomes vestigial;
    # None keeps the legacy tier path (byte-exact).
    troops: Optional[float] = None
    concentration: Optional[float] = None
    # [ED-MB-0026, Jordan directive] Explicit frontage×depth: `width` (columns/frontage) and `depth` (rows).
    # When BOTH are set they define an exact width×depth rectangular footprint (troops set for the count),
    # and per-cell density = troops/(width·depth) follows — the coupled tactical axes ('columns vs rows,
    # which affect each other': wide-shallow = frontage/envelopment, narrow-deep = breakthrough/depth).
    # None (either) falls back to the density (`concentration`) path or the legacy tier path.
    width: Optional[int] = None
    depth: Optional[int] = None
    # [ED-MB-0025, Jordan directive] Depth density gradient: how the subunit's troops distribute across
    # its ranks. 'uniform' (default, byte-exact) = equal per cell; 'front' = leading ranks denser (shock /
    # weight at the point of contact); 'rear' = trailing ranks denser (depth / staying-power reserve — the
    # Theban deep wing at Leuctra). r=0 is the leading rank in the footprint. Sum over cells == troop_count.
    distribution: str = 'uniform'
    # Per-subunit quality stats (Jordan directive): a subunit is a homogeneous typed body
    # with its OWN combat stats; None INHERITS the parent Army (back-ref _unit set in Army.__post_init__),
    # so single-subunit / homogeneous units stay byte-exact. Mixed units (e.g. a cavalry subunit + an
    # infantry subunit) differentiate per-subunit in the pool, casualty exchange, and charge/brace/morale sigma.
    power: Optional[int] = None
    discipline: Optional[int] = None
    morale: Optional[int] = None
    morale_start: Optional[int] = None
    dr: Optional[int] = None
    # [A6, ED-MB-0067 Part A -- "Missile ammunition and resupply"] Per-subunit volley count:
    # None INHERITS the parent Army's own pool (single-subunit units
    # stay byte-exact via eff_volleys -> unit.volleys), an explicit value gives a subunit its OWN
    # independent pool. Ammo belongs to the shooter, not to a column other units pass through (a column
    # position is shared across whatever units currently occupy it, so ammo tracked there could
    # regenerate for free or silently stop being metered, depending on MB_CLOSE_RANKS) -- see
    # percell._ColBlock's own note.
    volleys: Optional[float] = None
    # Per-subunit rout lifecycle (Jordan directive 2026-06-17): a subunit tracks its OWN rout/disordered
    # state, so a heavily-hit subunit can break while a fresh sibling holds ("a section of the line
    # breaks" — §A.12 Cannae/Hastings). routed = its eroding morale reached 0; disordered = its discipline
    # reached 0 (formation gone, contributes 0 to combat). For a single-subunit unit these coincide with
    # the parent Army's routed/disordered so the homogeneous gauge stays byte-exact. discipline_start mirrors
    # morale_start (the per-subunit nominal start for degradation tracking); None inherits the Army.
    routed: bool = False
    disordered: bool = False
    overextended: bool = False   # drawn off after a feigned flight (`orchestration.resolve_feigned_retreat`): it strikes at `OVEREXTEND_PENALTY` until the lull
    discipline_start: Optional[int] = None
    # [DG-2, designs/proposals/mass_battle_fighting_withdrawal_v1.md, Jordan-ruled "build it now"
    # 2026-07-08] A yielding subunit gives ground under pressure but keeps FIGHTING and keeps FACING
    # the threat -- the mechanical distinction from `routed` (which turns away and stops fighting).
    # Default False -> inert/byte-exact for every existing Unit; entry is commanded-only this
    # pass (a 'yield' order's `behavior` dict sets this True directly via check_orders' existing
    # generic setattr application -- no new order-primitive code needed), gated on
    # `eff_discipline >= D_YIELD` at every CONSUMPTION site (movement/facing/combat pool), not at
    # entry -- ordering a too-disordered subunit to yield is simply a no-op, not a special case.
    yielding: bool = False
    conceded: bool = False    # CP-T04-03: set ONLY by a `retreat_at` order's behaviour dict (see `unit_conceded`, end of file)
    gave_ground: bool = False   # [B19.54] set ONLY by `orchestration.stand_apply` on a `gives_ground` stand draw; read by `massbattle` into `PartOutcome.gave_ground`
    pursuit_lost: float = 0.0   # [B19.58] the men this unit lost to a chase after its army routed; set ONLY by `orchestration.rout_exits`; read by `massbattle` into `PartOutcome.pursuit_loss`
    taken: Set[Tuple[int, int]] = field(default_factory=set, repr=False)   # the cells gone from the field: those of a broken unit the enemy took (`battle_loop._run`), and those left empty (`leave_empty`)
    felled_by: tuple = ()   # the enemy units that have cut down men of this one as it ran, in order (`battle_loop._fell_runners`)
    called_back: bool = False   # its commander has told it to leave the runners be (`core.contact._apply_order`); read by `battle_loop.chase_step`
    captured_men: float = 0.0   # [B19.60] of `pursuit_lost`, the men taken alive; set ONLY by `orchestration.captured_exits` (the draw's share of a chase) and `battle_loop._run` (men with nowhere to go); read by `massbattle` into `PartOutcome.captured`
    captured: Optional[float] = None   # [B19.60] set ONLY by an order's `captured: 0` ("no prisoners"): this unit, as a pursuer, takes none alive (`captured_exits`, `battle_loop._run`); None is the troop file's share
    # [ED-MB-0024, DG-2 §2.4 pocket exit] Set live during the yield movement pass when rearward motion is
    # structurally blocked (map edge in the flee direction, or an enemy has gotten behind into the retreat
    # path). While pocketed, yielding converts to a HOLD with the combat malus REMOVED (Cannae's pinned-
    # and-annihilated kill condition). Default False -> inert; only ever set when MB_YIELD_POCKET is on.
    pocketed: bool = False
    # [Stage C] Timed/conditional order queue -- fired in sequence by check_orders (core/contact.py),
    # called once per tick per side, before assign_targets. Empty tuple -> the consumer's loop body
    # never executes for any existing Unit (byte-exact).
    orders: Tuple[Order, ...] = ()
    _looks: tuple = field(default=None, repr=False)      # where a body on its way round a side turns to (`_round_side_goal`), this tick alone
    _order_idx: int = 0
    # [27A-3, B19.04] The tick a late-carried order falls due (`check_orders`, 27A-4); declared beside `_order_idx` with the same
    # default; unlike `_order_idx` (the queue's place, kept across bouts) it is a tick of one bout, so `orchestration.between_turn_recovery`
    # (the lull) resets it, and `_obey_block` below.
    _order_due: int = 0
    # [27A-3, B19.04] The typed record of the officer who carries this unit's orders (`queries/inputs.py::CommandRecord`, built by
    # the host from the unit row's `officer` column); None -> the unit has none and its commander gives its orders.
    officer_record: Optional[object] = field(default=None, repr=False)
    # [27A-4, B19.05] The unit's row name (`UnitRow.name`), which `Army.commander_post` names: the obedience draw measures the commander's
    # distance from the unit so named. None for a unit built without one. And the tick of the last draw that left an order not carried
    # out (`check_orders`: that order is not drawn again in the same phase); 0 = none.
    name: Optional[str] = field(default=None, repr=False)
    _obey_block: int = 0
    # [MB-04] True once the stance was WRITTEN on purpose (an Order's `stance` behavior, or a build spec's
    # `stance` key), including 'balanced': eff_stance then never lets a role keyword override it.
    _stance_explicit: bool = field(default=False, repr=False)
    _yield_ordered: bool = field(default=False, repr=False)   # an order set it yielding, and no stand roll has since driven half its men
    # [Stage C] Escort / formation-relative positioning ("hold position in front of the marching
    # archers"): a subunit tracking a friendly's position instead of (or until) engaging an enemy.
    # All default-inert -> byte-exact for any existing Unit.
    escort_of: Optional[object] = field(default=None, repr=False)   # live ref to the escorted friendly Unit
    escort_offset: Tuple[float, float] = (0.0, 0.0)   # (dr, dc) in the escorted unit's LOCAL (facing-rotated) frame; +dr = ahead
    escort_engage_on_contact: bool = False    # False = keep screening indefinitely; True = one-shot latch to normal enemy-targeting once acquired
    _escort_engaged: bool = False             # the latch
    # [ED-1095, Jordan-ruled 2026-07-02: "Bracing is not something that can be done instantaneously,
    # but must be prepared ahead of time and intentionally set."] Tick this subunit's 'brace'
    # instruction has been continuously present since -- -1 = not currently braced. Stamped 0 at
    # construction for a subunit deployed ALREADY braced (it had time to set up before the battle
    # began); stamped to the firing tick by check_orders when an Order adds 'brace' mid-battle (see
    # resolution._subunit_braced, which requires >=1 full tick since this stamp before treating the
    # subunit as braced).
    _brace_since_tick: int = -1
    # The arm in hand, of the two the troop row may name (`troops.yaml`: `primary`, `secondary`), and whether the unit is changing it this tick: it then strikes no blow and
    # looses no arrow (an order that fires inside a tick finds that tick's arrows already gone: volleys come first), and a blow it takes finds it re-forming (`stand.obstacle.reforming`). `rearm` writes both; `battle_loop.run_battle` ends the change when the tick's blows are struck.
    in_hand: str = 'primary'
    line_step: float = 1.0   # what its load, and that of the line it goes with, leaves of a step this tick (`keep_step`)
    reforming: bool = False
    # [D2, 2026-07-05] Latch for `_envelop_goal`'s phase-1/phase-2 transition: entry and exit would otherwise
    # use the SAME threshold (no hysteresis), so turning toward a rear enemy cell re-crosses that row and
    # flips back to phase 1 every tick, a permanent limit cycle that never reaches contact. The latch commits
    # the subunit to phase 2 the first time `past` is true. Default False -> byte-exact/inert for any subunit
    # that never uses 'envelop'.
    _envelop_committed: bool = False
    # [A1, ED-MB-0067 Part A -- squad-engagement synthesis, "Routes with waypoints"] An ordered tuple
    # of absolute (r,c) waypoints to march through in sequence, ahead of whatever
    # _resolve_maneuver_goal's instruction-based branches or the plain target_centroid default would
    # otherwise select -- see Unit._resolve_route_goal. Set via an Order's behavior (Order may
    # only set _ORDER_SAFE_FIELDS; `route` is clamped to the ruled path-length budget by
    # check_orders at the moment it is assigned, not re-clamped here). `_route_idx` is the read-fresh
    # cursor into it; both default to the empty/zero case, under which _resolve_route_goal returns
    # None immediately -> byte-exact/inert for any existing Unit that never receives a route.
    route: Tuple[Tuple[float, float], ...] = ()
    _route_idx: int = 0
    # [A3, ED-MB-0067 Part A / ED-1090's own queued reconciliation, ED-MB-0073] Names the Officer
    # (by Officer.name, in the parent Army's `officers`) commanding this subunit, or None for a
    # direct report to the general. Bookkeeping only -- validated once at build_army construction
    # time (see build_army's own docstring); nothing currently reads this at resolution time, same
    # inert-until-consumed shape as `role` before Stage D wired it. Default None -> byte-exact for
    # every existing Unit, which never sets it.
    officer: Optional[str] = None

    def __post_init__(self):
        self._astray = {}   # the men gone round the enemy's end (`_round_the_end`)
        # Construction-time validation: turn the cryptic
        # KeyError (invalid tier/shape) and silent off-grid placement into clear errors at the
        # point of construction, so resolution never sees a malformed atom. Valid in-bounds
        # formations are unaffected (byte-exact). Bounds are checked on the initial formation
        # (cell_offsets are 0 here); dynamic movement past the edge is a separate concern.
        if self.shape not in CELL_PATTERN_FN:
            raise ValueError(f"Unit shape {self.shape!r} unknown; valid shapes: {sorted(CELL_PATTERN_FN)}")
        # Continuous mode = troops set, with EITHER a density (concentration) OR an explicit width×depth
        # grid (ED-MB-0026). Legacy tier path = troops None (and no concentration/grid).
        _has_grid = self.width is not None and self.depth is not None
        if self.troops is None and (self.concentration is not None or _has_grid):
            raise ValueError("Unit: continuous mode (concentration or width×depth) needs troops set")
        if self.troops is not None and self.concentration is None and not _has_grid:
            raise ValueError("Unit: continuous mode needs a concentration (density) or an explicit width×depth")
        if self.troops is None and self.tier not in TROOPS_PER_TIER:
            raise ValueError(f"Unit (shape={self.shape}) tier must be one of {sorted(TROOPS_PER_TIER)}, got {self.tier!r}")
        for ar, ac in self.cells():
            if not (0 <= ar < BATTLEFIELD_SIZE and 0 <= ac < BATTLEFIELD_SIZE):
                raise ValueError(
                    f"Unit (shape={self.shape}, tier={self.tier}) at anchor {self.starting_position} "
                    f"places a cell at ({ar},{ac}) outside the {BATTLEFIELD_SIZE}x{BATTLEFIELD_SIZE} battlefield; "
                    f"move the anchor inward so the formation fits.")
        # Step 1 (cell-primary, Jordan directive 2026-06-03): per-cell troops are the SOURCE OF TRUTH.
        # troop_count spreads uniformly over the subunit's cells at spawn; columns + unit hp become
        # emergent sums over these. [arch: cell = primitive; column = first-level emergence.]
        _ids = [(o_r, o_c) for o_r, o_c, _a, _b in _oriented(self)]
        # [ED-MB-0025] Distribute troop_count across cells by the depth gradient. 'uniform' -> equal per
        # cell (byte-exact with the prior spread). 'front'/'rear' weight cells by their rank r (r=0 = front):
        # front-heavy loads the leading ranks (shock), rear-heavy the trailing ranks (depth reserve). The
        # weights are normalised so sum(cell_troops) == troop_count exactly (conservation preserved).
        if _ids and self.distribution in ('front', 'rear'):
            _rmax = max(o_r for o_r, _o_c in _ids)
            # linear ramp over depth; front: weight = (rmax - r + 1), rear: weight = (r + 1). Flat if depth 1.
            _w = {(o_r, o_c): ((_rmax - o_r + 1) if self.distribution == 'front' else (o_r + 1))
                  for (o_r, o_c) in _ids}
            _wsum = sum(_w.values()) or 1.0
            self.cell_troops = {pid: self.troop_count * _w[pid] / _wsum for pid in _ids}
        else:
            _per = self.troop_count / len(_ids) if _ids else 0.0
            self.cell_troops = {pid: _per for pid in _ids}
        self._unit = None                      # stat-inheritance back-ref (set by Army.__post_init__)
        self._start_troops = self.troop_count  # spawn troop count = per-subunit cohesion denominator
        # [ED-MB-0041 phase 1] Seed per-cell morale from the scalar, so the aggregate is IDENTICAL to the
        # scalar at t=0 and any divergence between cells is earned in play. Gated -> unseeded -> inert.
        #
        # [ED-MB-0042] `self.morale is not None` is LOAD-BEARING, not defensive. A subunit whose morale is None
        # INHERITS it from its parent Army, and the back-ref `_unit` is not set until `Army.__post_init__` runs
        # -- strictly AFTER this, because the Army is constructed from an already-built subunit list. Seeding
        # here would read `eff_morale`'s no-parent fallback of 0 and give every cell morale 0.0, i.e. **born
        # broken**: `cell_broken` is a <=0 test and `exchange.ranks_behind` excludes broken cells, so the body
        # would emit no combat weight and never recover (once cells exist `eff_morale` reads THEM and no
        # longer falls through to the parent scalar). Units that inherit are seeded by Army.__post_init__
        # instead.
        if MB_CELL_MORALE and self.morale is not None:
            self.seed_cell_morale()
        self._cell_target = dict(self.cell_troops)  # [ED-MB-0028] prescribed per-cell density at spawn (close_ranks fill target)
        self._spawn_position = self.starting_position  # snapshot for multi.reset_positions (multi-turn re-engagement)
        self._brace_since_tick = 0 if 'brace' in self.instructions else -1  # [ED-1095] prepared before the battle if deployed already braced
        if MB_NODE_COHESION:
            self._init_node_state()

    @classmethod
    def of_type(cls, troop_type, shape, tier, starting_position, **kw):
        """Construct a Unit of a canonical troop type (mass_battle_v30 §B.2). The type's
        skill (the Subunit's `power` field) / discipline / morale (and morale_start = morale) are filled from
        TROOP_TYPE_STATS unless the caller overrides them in **kw; an unknown type fills
        nothing (fields stay None -> inherit the parent Army). This is the taxonomy's
        'stat home'. It is purely additive: callers that build Unit(...) directly are
        unaffected, so single-subunit / homogeneous units stay byte-exact.
        NOTE: only STATS are mapped. unit_type (melee vs ranged) is a role, not a stat —
        a ranged type (archers / crossbow / sling) takes unit_type='ranged' via **kw."""
        preset = stats_for(troop_type)
        if preset:
            kw.setdefault('power', preset['skill'])
            kw.setdefault('discipline', preset['discipline'])
            kw.setdefault('morale', preset['morale'])
            kw.setdefault('morale_start', preset['morale'])
        return cls(shape=shape, troop_type=troop_type, tier=tier,
                   starting_position=starting_position, **kw)

    @property
    def troop_count(self):
        return self.troops if self.troops is not None else TROOPS_PER_TIER[self.tier]

    # ── per-subunit effective stats: own value, else inherit parent Army (byte-exact when None) ──
    def _u(self):
        return getattr(self, '_unit', None)
    @property
    def eff_power(self):
        return self.power if self.power is not None else (self._u().power if self._u() else 4)  # [canonical: sim_mb_06_v9_historical_spec.md — P4 tier baseline default]
    @property
    def eff_discipline(self):
        return self.discipline if self.discipline is not None else (self._u().discipline if self._u() else 5)
    @property
    def yield_active(self):
        """[DG-2 §2.5 anti-abuse, Jordan-ruled "build it now" 2026-07-08] The single, shared gate
        every yield consumption site (movement, facing-lock, combat-pool malus) checks --
        discipline-gated (a too-disordered subunit's yield order is a no-op, not honored) and
        melee-only ("ranged troop types already have kite; yielding is not a second kiting mechanic
        for archers to exploit for permanent standoff"). One property, not five repeated inline
        conditions, so the gate can't drift out of sync between call sites."""
        return self.yielding and self.eff_discipline >= D_YIELD and self.unit_type != 'ranged'
    @property
    def eff_stance(self):
        """[MB-04] The stance every movement/intent/shock site reads: the explicit `stance`, unless it is
        the neutral 'balanced' and was never written on purpose (`_stance_explicit`), in which case the first
        instruction with a 'stance:' row in ROLE_INSTRUCTION_PRIMITIVES sets it (ShieldWall's 'hold', Push's
        'push'). Equal to `stance` for every subunit without such a keyword, and whenever
        MB_ROLE_INSTRUCTIONS is off. An Order that releases a role-held body to 'balanced' therefore releases it."""
        if self.stance != 'balanced' or self._stance_explicit or not MB_ROLE_INSTRUCTIONS:
            return self.stance
        for k in self.instructions:
            s = _INSTRUCTION_STANCE.get(k)
            if s is not None:
                return s
        return self.stance
    @property
    def eff_morale(self):
        """[ED-MB-0041 phase 1] AGGREGATE-UP: when per-cell morale is seeded, the subunit's holistic
        morale is the troop-WEIGHTED mean of its live cells — derived, not stored. Weighted by troops so
        a nearly-empty shattered cell cannot drag the body down as hard as a full one, and so the
        aggregate tracks where the men actually are as the formation is stripped.

        Unseeded (the shipped default) falls through to the scalar exactly as before, so this is inert.
        """
        if self.cell_morale:
            m = self._cell_morale_mean(self.cell_morale)
            if m is not None:
                return m
        if self.morale is not None: return self.morale
        return self._u().morale if self._u() else 0

    def standing_morale(self):
        """The morale of the men still standing: `eff_morale` over the unbroken cells alone (None when every cell that holds men has broken). What a
        sibling unit's pull reads once panic carries the broken cells cell to cell (`core.state.morale_check_phase`), so one fright is not counted twice."""
        return self._cell_morale_mean([c for c in self.cell_morale if not self.cell_broken(c)])

    def _cell_morale_mean(self, ids):
        """The troop-weighted mean of `cell_morale` over `ids` (iterated in the order given), counting only cells that hold men;
        None when they hold none. The one owner of the weighting `eff_morale` reads and `rekey_cells` carries across a drift."""
        tot = 0.0; acc = 0.0
        live = []
        for cid in ids:
            m = self.cell_morale[cid]
            w = self.cell_troops.get(cid, 0.0)
            if w > 0:
                tot += w; acc += m * w; live.append(m)
        if tot <= 0:
            return None
        # [ED-MB-0042] A UNIFORM body returns its cells' value EXACTLY. The weighted mean of N equal values is
        # mathematically that value, but in floats it is off by an ulp (15 cells at 6.0 ->
        # 5.999999999999999), and `_morale_sigma` divides by morale_start, so a body at full morale would
        # report a sigma of -1.8e-16 instead of 0 -- enough to cross a degree-ladder boundary. This
        # returns the arithmetically correct answer where the float mean cannot.
        #
        # [ED-MB-0051 / plan-v2 A2] Relation to the consumer-side guard: THIS is an EXACTNESS fix. Where
        # the correct answer is derivable (a uniform body's weighted mean IS its cells' value) the
        # producer must return it exactly; a tolerance downstream cannot recover information the producer
        # threw away. The ladder's milli-unit quantisation (`dice_engine.MARGIN_SCALE`) and `resolution._snap_sigma`'s dust snap
        # are a TOLERANCE protecting the degree boundaries against accumulated ulp from ANY producer,
        # including the NON-uniform branch below, which has no exact answer to return. Exactness where
        # exactness is derivable; tolerance only where it is not.
        first = live[0]
        if all(m == first for m in live):
            return first
        return acc / tot

    def seed_cell_morale(self):
        """[ED-MB-0041 phase 1] Give every live cell the body's current morale as its starting point.

        Called at construction under MB_CELL_MORALE. Seeding from the scalar (rather than inventing a
        distribution) means the aggregate is identical to the scalar at t=0: divergence between cells is
        then EARNED by what happens to them, not injected at birth.
        """
        m = self.eff_morale
        self.cell_morale = {cid: float(m) for cid in self.cell_troops}
        self.cell_start_troops = dict(self.cell_troops)
        self.cell_breakpoint = {}
        self.cell_felled = {}
        self.panic_seen = frozenset()

    def erode_cell_morale(self, cid, amount):
        """Local morale loss on one cell. No floor — rout is a <=0 threshold, matching erode_morale."""
        if not self.cell_morale or amount <= 0:
            return
        if cid in self.cell_morale:
            self.cell_morale[cid] -= amount

    @property
    def eff_morale_start(self):
        if self.morale_start is not None: return self.morale_start
        return getattr(self._u(), 'morale_start', 0) if self._u() else 0
    @property
    def eff_dr(self):
        return self.dr if self.dr is not None else (self._u().dr if self._u() else 1)
    @property
    def eff_volleys(self):
        """[A6, ED-MB-0067 Part A] Own-else-inherited-Army pool. No-parent fallback is
        MB_VOLLEYS_START (an unseeded lone Unit starts fresh)."""
        if self.volleys is not None: return self.volleys
        u = self._u()
        return u.volleys if u is not None else MB_VOLLEYS_START
    def rearm(self, in_hand):
        """Take the other weapon in hand (an order's `in_hand`), the one writer of it: the unit fights with that arm's reach, ranks and blows from now on, shoots only if it is a missile arm,
        and spends the tick on the change (`reforming`): no blow, no arrow, no brace. No change and no cost for the arm already held."""
        if in_hand not in IN_HAND:
            raise ValueError(f"Unit.in_hand {in_hand!r} not in {IN_HAND}")
        if in_hand == self.in_hand:
            return
        self.in_hand, self.reforming = in_hand, True
        self.unit_type = unit_type_for(self.troop_type, in_hand)
    def drain_volleys(self, amount):
        # Reduce effective volleys (floor 0). Own-else-inherited-Army write routing, as eff_volleys.
        new = max(0.0, self.eff_volleys - amount)
        if self.volleys is not None: self.volleys = new
        else:
            u = self._u()
            if u is not None: u.volleys = new
    def resupply_volleys(self, amount):
        # Increase effective volleys, capped at the arm's own starting stock (B19.21: `volleys_of`, was the one global `MB_VOLLEYS_START`).
        new = min(volleys_of(self.troop_type), self.eff_volleys + amount)
        if self.volleys is not None: self.volleys = new
        else:
            u = self._u()
            if u is not None: u.volleys = new
    @property
    def eff_discipline_start(self):
        if self.discipline_start is not None: return self.discipline_start
        u = self._u()
        return u.discipline_start if u is not None else 5
    def set_morale(self, value):
        """[ED-MB-0042 sweep] SINGLE OWNER of an ABSOLUTE morale write on a subunit.

        `erode_morale` (below) owns the RELATIVE write and routes it across the cells; this is the owner of
        the ABSOLUTE write. Once cells are seeded `eff_morale` reads the cells and never falls back to the
        scalar, so a bare `.morale` assignment is a silent no-op under MB_CELL_MORALE.

        An absolute set is a body-wide statement ("this body's morale IS now X"), so every cell takes X.
        Local divergence between cells is earned only through LOCAL damage, never through a body-wide
        write — the same rule `erode_morale` follows for the relative case.
        """
        self.morale = value
        if self.cell_morale:
            for cid in self.cell_morale:
                self.cell_morale[cid] = float(value)

    def erode_morale(self, amount):
        # Reduce effective morale (may pass <=0 -> rout, matching the unit `morale -= loss`). Writes to own
        # morale if set, else routes to the inherited Army -> single-subunit reproduces the old unit erosion.
        # A body-wide loss is pressure on the WHOLE body, so it applies to every cell uniformly. Since
        # the aggregate is the weighted mean, subtracting `amount` from every cell lowers the aggregate
        # by exactly `amount` — the scalar and cellular models stay numerically identical for body-wide
        # effects, and cells only diverge through LOCAL (per-cell damage) erosion, which is the point.
        if self.cell_morale:
            for cid in self.cell_morale:
                self.cell_morale[cid] -= amount
            return
        new = self.eff_morale - amount
        if self.morale is not None: self.morale = new
        else:
            u = self._u()
            if u is not None: u.morale = new
    def pull_morale(self, delta):
        # [DG-4, ED-MB-0002, 2026-07-04 Jordan ruling: "[Unit] morale combination of own morale
        # and overall morale; more likely to wilt if other subunits losing, more likely to rally if
        # other subunits winning."] A CONTINUOUS, signed coupling toward siblings' state (called
        # from core/state.py's morale_check_phase every phase) -- distinct from erode_morale (a
        # one-directional casualty/exhaustion penalty) and cascade_morale_hit (a discrete, one-time
        # army-wide contagion event). delta>0 rallies (siblings trending better than this atom),
        # delta<0 wilts (siblings trending worse). Same own-else-inherited-Army write routing as
        # erode_morale/degrade_discipline. Capped at eff_morale_start on the rally side (siblings'
        # strength cannot rally a subunit ABOVE its own pristine ceiling); no floor on the wilt
        # side, matching erode_morale's own unbounded-negative convention (rout is a <=0 threshold
        # check elsewhere, not enforced here).
        # [ED-MB-0041 phase 1] Same cell-routing as erode_morale — see its note. Uniform across cells so
        # the aggregate moves by exactly `delta`; the rally-side cap is applied to the aggregate, then
        # realised as the same shift on every cell, so no cell is lifted above the body's own ceiling.
        if self.cell_morale:
            capped = min(self.eff_morale_start, self.eff_morale + delta)
            shift = capped - self.eff_morale
            if shift:
                for cid in self.cell_morale:
                    self.cell_morale[cid] += shift
            return
        new = min(self.eff_morale_start, self.eff_morale + delta)
        if self.morale is not None: self.morale = new
        else:
            u = self._u()
            if u is not None: u.morale = new
    def degrade_discipline(self):
        # -1 discipline toward floor 0 (formation degradation); own-else-inherited-Army write routing.
        new = max(0, self.eff_discipline - 1)
        if self.discipline is not None: self.discipline = new
        else:
            u = self._u()
            if u is not None: u.discipline = new
    def restore_discipline(self):
        # +1 discipline toward the nominal start (Reform); own-else-inherited-Army write routing.
        new = min(self.eff_discipline_start, self.eff_discipline + 1)
        if self.discipline is not None: self.discipline = new
        else:
            u = self._u()
            if u is not None: u.discipline = new
    @property
    def cur_troops(self):
        return sum(self.cell_troops.values()) if getattr(self, 'cell_troops', None) else self.troop_count
    @property
    def present(self):
        """Whether a man of it is left. A unit cut down or captured to the last man is no body: nobody fights it, turns to it or is stopped by it."""
        return self.cur_troops >= 1.0
    @property
    def cohesion(self):
        u = self._u()
        if u is not None and len(u.units) == 1:
            return (u.hp / u.hp_max) if u.hp_max else 0.0   # exact match to multi.base_combat_pool (byte-exact single-subunit path)
        start = getattr(self, '_start_troops', 0) or self.troop_count
        return (self.cur_troops / start) if start else 0.0
    @property
    def eff_size(self):
        u = self._u()
        if u is not None and len(u.units) == 1:
            return u.effective_size
        return self.cur_troops / BLOCK_SIZE

    @property
    def charge_pen(self):
        # Increment 5: intrinsic charge penetration (ranks punched through on impact).
        # Cavalry charge is the stubbed mechanic being wired ("noted but not wired").
        # [ASSUMPTION: cavalry charge_pen=3 ranks — basis: real shock-cavalry penetration of
        #  thin lines; absorbed by deep formations (pike/deep infantry). Class-B, Jordan-vetoable.]
        return charge_for(self.troop_type)   # [B17.11] the troop file's `charge` column (3 for today's `cavalry`)

    def _lattice_cells(self):
        """The grid path's positions in `_oriented` order: the spawn lattice plus the cell offsets (ints)."""
        out = []
        for orig_r, orig_c, or_r, or_c in _oriented(self):
            abs_r = (self.starting_position[0] + or_r
                     + self.cell_offsets.get((orig_r, orig_c), 0) * self.advance_dir)
            abs_c = (self.starting_position[1] + or_c
                     + self.cell_offsets_c.get((orig_r, orig_c), 0))
            out.append((abs_r, abs_c))
        return out

    def cells(self):
        """The cell positions in `_oriented` order. Node path: the live `_node_pos` floats, unsnapped ("the grid is nominal", Jordan: a
        position is never read through an integer after setup). Grid path (node cohesion off): the spawn lattice plus its offsets."""
        if MB_NODE_COHESION and hasattr(self, '_node_pos'):
            return self.cells_float()
        return self._lattice_cells()

    def cells_float(self, op=None):
        """Float analogue of cells() — same order/length. Node path returns the _node_pos floats (cells() returns the
        same); legacy path returns integer positions widened to float. Used by the FIELD_CONTACT contact pipeline. [movement-substrate review 06 — contact cluster]
        `op` is `_oriented(self)` when the caller holds it already."""
        if MB_NODE_COHESION and hasattr(self, '_node_pos'):
            out = []
            for orig_r, orig_c, _o_r, _o_c in (_oriented(self) if op is None else op):
                r, c = self._node_pos.get((orig_r, orig_c), (0.0, 0.0))
                out.append((float(r), float(c)))
            return out
        return [(float(r), float(c)) for r, c in self._lattice_cells()]

    def cell_ids(self):
        """The cell ids `(orig_r, orig_c)` in `_oriented` order (index-aligned with `cells()` / `cells_float()`). An id is a LABEL: it holds a
        cell's nominal troops, morale, facing and stamina and built the starting formation; it is never read as a position."""
        return [(o_r, o_c) for o_r, o_c, _a, _b in _oriented(self)]

    def cell_positions(self):
        """`{cell id: (r, c)}`, the live float position of every cell (`cells_float()` keyed by its id): the one place a contact's cell
        ids are turned into positions."""
        op = _oriented(self)
        return dict(zip(((o_r, o_c) for o_r, o_c, _a, _b in op), self.cells_float(op)))

    def iter_cells(self):
        """Cell-primary view (step 1): yield (cell_id, (r, c), troops) per cell in _oriented order. cell_id = (orig_r, orig_c), the
        cell's label (stable under movement). The position is the live one: `_node_pos` unsnapped on the node path, the spawn lattice
        plus offsets on the grid path (node cohesion off)."""
        for cid, pos in zip(self.cell_ids(), self.cells()):
            yield cid, pos, self.cell_troops.get(cid, 0.0)

    def troop_total(self):
        return sum(self.cell_troops.values())

    def leave_empty(self):
        """A place whose men have all fallen or gone forward leaves the field (`taken`), once, as a tick opens: where no man is there is nothing to stop, touch, shoot at or stand clear of, and nobody steps back into it, for others may walk
        over it now; whoever is behind walks up. A unit with no man left is no body at all already (`present`)."""
        if not MB_CLOSE_RANKS or not hasattr(self, '_node_pos') or not self.present:
            return
        gone = {c for c, men in self.cell_troops.items() if men <= 0} - self.taken
        self.taken |= gone
        for c in gone:
            self._node_pos.pop(c, None)

    def close_ranks(self):
        """[ED-MB-0028, task #29; Jordan 2026-07-23] Cell-level closing-ranks — the internal-subunit
        version of rotating troops. After casualties, redistribute the subunit's LIVING troops so the
        LEADING ranks (by live depth along the block's front; on an undeformed block, orig_r ascending, r=0 the front/engaged edge) are refilled toward their spawn
        prescribed density (`_cell_target`) by pulling troops FORWARD from the rear; the rearmost cells
        deplete first. So a DEEP formation sustains full front-cell density — and thus full front combat
        strength, since the contact draw weights the exchange by the actual troops in the engaged front
        cells — until its depth is spent, while a SHALLOW one thins at the front immediately. This is the
        reserve/rotation the depth machinery abstracts (stamina fatigue-damping), now made literal at the
        troop level: rear ranks step up as the front falls.

        Relational, not absolute — troops close toward the front rather than leaving sub-density holes
        scattered through the block ("troops will always be as close together as possible", Jordan). A
        cell emptied by the reflow keeps its key at 0.0 (every `iter_cells` consumer already gates on
        troops>0, so it contributes nothing to combat/contact — functional coverage shrinks from the rear
        without mutating the cell SET this pass; literal cell dissolution + lateral close-up is a later
        increment). CONSERVATION: sum(cell_troops) is unchanged by this pass — only casualties (applied
        elsewhere) reduce the total. Gated by MB_CLOSE_RANKS (default OFF → cell_troops untouched,
        byte-exact)."""
        if not MB_CLOSE_RANKS:
            return
        ct = self.cell_troops
        if not ct:
            return
        total = sum(ct.values())
        if total <= 0:
            return
        targets = getattr(self, '_cell_target', None) or ct
        # Fill priority: the live front first (depth along `front()`, which the ranks are square to; a label is only the tie-break), then
        # label order. A cell is filled to its spawn target; the pool empties front-to-back, so depth is spent from the rear.
        pos = self.cell_positions()
        fr, fc = self.front()

        def _depth(pid):   # rounded so float noise inside one rank never outranks the label
            if pid in self._astray:   # gone round the enemy's end, his file follows its front man there
                return round(-self.advance_dir * self._node_rel[pid][0], 9)   # [canonical: epsilon: float noise floor for rank ties]
            p = pos[pid]
            return round(-(p[0] * fr + p[1] * fc), 9)   # [canonical: epsilon: float noise floor for rank ties]
        # A file is refilled from behind ITSELF: walked over the whole unit in label order, every loss of the unit was charged to its last file, so
        # each unit had one hollow file at one end however its losses fell, and the same men in more units had more of them.
        files = {}
        for pid in ct:
            if pid not in self.taken:
                files.setdefault(pid[1], []).append(pid)
        for col, pids in files.items():
            rem = sum(ct[p] for p in pids)
            pids.sort(key=lambda pid: (_depth(pid), pid[0]))
            for pid in pids:
                take = min(rem, targets.get(pid, 0.0))
                ct[pid] = take
                rem -= take
            ct[pids[0]] += rem   # float remainder only

    def _init_node_state(self):
        """Node-relational cohesion (step 2): cells are nodes at live positions, held in formation by
        relational offsets read off the spawn layout. The shape lays them out once; thereafter the
        formation translates (later wheels/deforms) while the relational offsets maintain cohesion.
        [arch: shapes = initial layout; cohesion = node relational-distance, not re-imposed pattern.]"""
        self._facing = (float(self.advance_dir), 0.0); self.cell_turn = {}; self._astray = {}   # `_astray`: the men gone round the enemy's end (`_round_the_end`); deployed square: the front is the first rank, its normal the way it advances
        pos = {}
        for orig_r, orig_c, or_r, or_c in _oriented(self):
            pos[(orig_r, orig_c)] = (float(self.starting_position[0] + or_r),
                                     float(self.starting_position[1] + or_c))
        if not pos:
            self._node_pos = {}; self._node_rel = {}
            self._node_anchor = (0.0, 0.0); self._held_col = 0.0; self._node_prev_pos = {}
            return
        ar = sum(p[0] for p in pos.values()) / len(pos)
        ac = sum(p[1] for p in pos.values()) / len(pos)
        self._node_anchor = (ar, ac)
        self._held_col = ac   # the column its centre holds as it advances beside siblings (`_node_advance`): its own at deployment, then where a route ends (`_resolve_route_goal`)
        self._node_rel = {cid: (p[0] - ar, p[1] - ac) for cid, p in pos.items()}
        self._node_pos = dict(pos)
        self._node_prev_pos = dict(pos)

    def rekey_cells(self, new_ids):
        """[ED-MB-0054 / plan-v2 B1c] Re-key the GRID-path per-cell containers after a shape change.
The grid-path analogue of `_rekey_node_state`, mirroring its policy: *the sub-unit re-organizes in place,
it does not teleport back to spawn, and a formation reorganizing does not reset which way it is looking.*

PER-MAP POLICY:
  * displacement (`cell_offsets`, `cell_offsets_c`: ACCUMULATED DISPLACEMENT from the spawn lattice, where a
    missing entry puts the cell back at its SPAWN row) — every new id inherits the body's MEAN accumulated
    offset; the body's centroid does not move.
  * `cell_facing_vec` (a missing entry falls through to `(advance_dir, 0)`, discarding a committed facing) —
    every new id inherits the body's mean committed facing, normalized.
  * `_cell_target` (the close-ranks fill prescription) — redistributed evenly over the new ids, as `cell_troops`
    is when nothing is broken, because it IS a prescribed density and the prescription follows the shape.
  * transient per-tick state (`halted_cells`, `cell_last_speed`, `_speed_accum`) — CLEARED: a body that has
    just re-formed holds no halt, merge or velocity accumulator belonging to a formation it no longer has.

THE MEN AND THEIR MORALE (`cell_troops`, and when seeded `cell_morale`, `cell_start_troops`, `cell_breakpoint`). [ED-1032] The
living troops re-inherit the new (Line) formation instead of orphaning the wings: total strength is preserved and the spread
mirrors the spawn distribution, every new cell an equal share. When the cell ids do NOT change (an explicit width x depth footprint ignores the shape: the shipped
`deployment.arm: grid`) the three morale maps are already on the live ids and are left exactly as they are. When they do change (the tier
patterns) there is no old→new key bijection, so the old cells are pooled
in two GROUPS: BROKEN (`cell_broken`, still holding men) and INTACT (every other cell holding men). A cell with no men carries
nothing across — no morale, start count or break-point — so a broken cell that has lost all its men drops out and its contagion
stops. Per group, each over its own share of the new ids:
  * `cell_troops` — the group's troops spread evenly. With nothing broken that is exactly the old split (`total / n` over the
    new ids, in their order), so a body with no broken cell re-keys bit for bit as before.
  * `cell_morale` — the group's troop-weighted mean (`_cell_morale_mean`, the weighting `eff_morale` reads, with its exact
    return for a uniform group), so the body's morale does not change across the drift.
  * `cell_start_troops` — the group's start total over its new cells.
  * `cell_breakpoint` — DERIVED, NEVER REDRAWN: the start-weighted mean of the break-points already drawn in the group, left
    out when none were (drawn lazily later, as for any cell). Start-weighted because `check_cell_breaks` measures loss as a
    fraction of start troops, so the group's new loss fraction is the start-weighted mean of its old ones and the drift on
    its own breaks nothing, for cells the last break check found unbroken (casualties since are checked at the next one). A redraw would take one draw per new cell from the trial's `rngsource` stream and shift every
    later draw in a drifting trial.
With n new cells, B broken and U intact troops, the BROKEN group takes k = 0 if B = 0, n if U = 0, else
min(n-1, max(1, round(n*B/(B+U)))) new cells: the k REARMOST by sorted label `(orig_r, orig_c)` (front at r=0 on a fresh
block; node positions are re-keyed only after this returns, so labels, not positions, rank them). Their morale is a weighted
mean of values <= 0, so they stay broken; the fighting men, the broken-troop share and the total are preserved, and k >= 1
means renumbering alone can neither heal nor rout a body AT THE DRIFT. It does not last past the next tick on a shipped run:
`close_ranks` moves men without their morale (ED-MB-0028) and refills front-first toward an even `_cell_target`, which drains the
rear cells where the broken men now stand. An open defect of `close_ranks`, not of this re-key. The dicts are built in `new_ids`
order. Precedent: the `eff_morale` weighting (ED-MB-0041), `Army.check_drift`'s pooling, `close_ranks`' front-first fill
(ED-MB-0028); the start weighting and the refusal to redraw follow from `check_cell_breaks`' own arithmetic.
        """
        new_ids = list(new_ids)
        if not new_ids:
            self.cell_offsets = {}; self.cell_offsets_c = {}; self.cell_facing_vec = {}
            self.cell_last_speed = {}; self._speed_accum = {}; self._cell_target = {}
            self.halted_cells = set()
            self.cell_troops = {}
            if self.cell_morale:
                self.cell_morale = {}; self.cell_start_troops = {}; self.cell_breakpoint = {}
                self.cell_felled = {}; self.panic_seen = frozenset()
            return

        # Every group is read off the OLD maps before any map is overwritten.
        n = len(new_ids)
        old_troops = self.cell_troops
        seeded = bool(self.cell_morale)
        # An explicit width x depth footprint (the shipped `deployment.arm: grid`) ignores the shape: a drift then renumbers nothing, the
        # three maps are already on the live ids, and pooling them would move broken men that have not moved.
        identity = seeded and set(new_ids) == set(self.cell_morale)
        broken = [] if identity else [cid for cid, t in old_troops.items() if t > 0 and self.cell_broken(cid)]   # empty when nothing is seeded
        if not broken:
            per = sum(old_troops.values()) / n
            new_troops = {pid: per for pid in new_ids}
            groups = [(new_ids, [cid for cid, t in old_troops.items() if t > 0])]
        else:
            intact = [cid for cid, t in old_troops.items() if t > 0 and not self.cell_broken(cid)]
            b_troops = sum(old_troops[cid] for cid in broken)
            u_troops = sum(old_troops[cid] for cid in intact)
            k = n if not intact else min(n - 1, max(1, round(n * b_troops / (b_troops + u_troops))))
            rear = set(sorted(new_ids)[n - k:])
            new_broken = [pid for pid in new_ids if pid in rear]
            new_intact = [pid for pid in new_ids if pid not in rear]
            per_b = b_troops / k
            per_u = u_troops / len(new_intact) if new_intact else 0.0
            new_troops = {pid: (per_b if pid in rear else per_u) for pid in new_ids}
            groups = [(new_intact, intact), (new_broken, broken)]
        if seeded and not identity:
            morale, start, bp, felled = {}, {}, {}, {}
            for new_group, old_group in groups:
                if not new_group:
                    continue
                m = self._cell_morale_mean(old_group)
                if m is None:   # a group with no men (only a body with none at all): it keeps the body's morale
                    m = self.eff_morale
                s_tot = sum(self.cell_start_troops.get(cid, 0.0) for cid in old_group)
                drawn = [cid for cid in old_group if cid in self.cell_breakpoint]
                w_bp = sum(self.cell_start_troops.get(cid, 0.0) for cid in drawn)
                g_bp = sum(self.cell_start_troops.get(cid, 0.0) * self.cell_breakpoint[cid] for cid in drawn) / w_bp if w_bp > 0 else None
                f_tot = sum(self.cell_felled.get(cid, 0.0) for cid in old_group)
                for pid in new_group:
                    morale[pid] = m
                    start[pid] = s_tot / len(new_group)
                    felled[pid] = f_tot / len(new_group)
                    if g_bp is not None:
                        bp[pid] = g_bp
            self.cell_morale = {pid: morale[pid] for pid in new_ids}
            self.cell_start_troops = {pid: start[pid] for pid in new_ids}
            self.cell_breakpoint = {pid: bp[pid] for pid in new_ids if pid in bp}
            self.cell_felled = {pid: felled[pid] for pid in new_ids if pid in felled}
            self.panic_seen = frozenset()
        self.cell_troops = new_troops

        def _mean(d, default=0.0):
            vals = [v for v in d.values()]
            return (sum(vals) / len(vals)) if vals else default

        mean_off_r = _mean(self.cell_offsets)
        mean_off_c = _mean(self.cell_offsets_c)
        self.cell_offsets = {pid: mean_off_r for pid in new_ids}
        self.cell_offsets_c = {pid: mean_off_c for pid in new_ids}

        if self.cell_facing_vec:
            fr = sum(v[0] for v in self.cell_facing_vec.values()) / len(self.cell_facing_vec)
            fc = sum(v[1] for v in self.cell_facing_vec.values()) / len(self.cell_facing_vec)
            mag = (fr * fr + fc * fc) ** 0.5
            # [canonical: epsilon: float magnitude guard] — same guard the facing code already uses
            facing = (fr / mag, fc / mag) if mag > 1e-9 else (float(self.advance_dir), 0.0)
            self.cell_facing_vec = {pid: facing for pid in new_ids}
        if self.cell_turn:
            turn = _mean(self.cell_turn)
            self.cell_turn = {pid: turn for pid in new_ids}

        if self._cell_target:
            tot = sum(self._cell_target.values())
            per = tot / len(new_ids)
            self._cell_target = {pid: per for pid in new_ids}

        self.cell_last_speed = {}
        self._speed_accum = {}
        self.halted_cells = set()

    def _rekey_node_state(self, new_ids):
        """Mid-battle re-key of node state to a new pattern id set (movement audit finding 1.5,
        ED-1096) -- called by check_drift right after a shape change, mirroring the existing
        cell_troops re-key. Unlike _init_node_state (which lays a FRESH formation out at
        starting_position, i.e. spawn), this re-forms the new pattern's cells AROUND THE CURRENT
        LIVE ANCHOR -- the sub-unit re-organizes in place, it does not teleport back to spawn.
        The relational-offset math is identical to _init_node_state's (offsets are the new
        pattern's own (or_r,or_c) local layout centered on its own mean -- starting_position
        cancels out of a relative-offset computation identically either way), just anchored to
        self._node_anchor's live value instead of starting_position. Facing is preserved
        untouched -- a formation reorganizing does not reset which way it's looking.

        `new_ids` must equal self's CURRENT _oriented() id set -- it exists only for the caller to assert
        against, not as an alternative offset source (_oriented(self) is the sole source of the (or_r, or_c) offset
        geometry a bare id tuple cannot carry). Verified below rather than silently accepted: a caller computing
        new_ids from stale or differently-derived state would otherwise re-key to the wrong ids with no error."""
        offs = {(orig_r, orig_c): (float(or_r), float(or_c)) for orig_r, orig_c, or_r, or_c in _oriented(self)}
        assert set(offs) == set(new_ids), (
            f"_rekey_node_state: new_ids {sorted(new_ids)} doesn't match self's current "
            f"_oriented() id set {sorted(offs)} -- new_ids must be freshly derived from self's "
            f"CURRENT shape/tier/troops immediately before this call, not stale or independently "
            f"computed state.")
        if not offs:
            self._node_pos = {}; self._node_rel = {}; self._node_prev_pos = {}
            return
        mr = sum(p[0] for p in offs.values()) / len(offs)
        mc = sum(p[1] for p in offs.values()) / len(offs)
        ar, ac = self._node_anchor
        self._node_rel = {cid: (o[0] - mr, o[1] - mc) for cid, o in offs.items()}
        rc, rs = self.front()[0] * self.advance_dir, self.front()[1] * self.advance_dir   # re-formed square to the front it has
        self._node_pos = {cid: (ar + rc * r - rs * c, ac + rs * r + rc * c) for cid, (r, c) in self._node_rel.items()}
        self._node_prev_pos = dict(self._node_pos)

    def _route_speed_budget(self):
        """[A1, ED-MB-0067 Part A] Jordan's ruled path-length budget for a route: 0.5*speed*
        maximum-ticks-in-battle (this class's own _resolve_maneuver_goal docstring, a 2026-07-02
        verbal ruling, ED-1096). The ticks are ROUTE_BUDGET_TICKS (which says why) times
        `Army.max_bouts`, 1 for a unit in no army. `speed` is this sub-unit's own UNDEGRADED base cell speed — the same
        `base` local _node_advance marches at (Discipline does not slow it, A5) — not a live,
        continuously-recomputed rate: a route is a marching ORDER, planned once at issue time
        (check_orders clamps it there), so the budget should not shrink retroactively if the
        sub-unit is later damaged mid-route, any more than a real order's marching
        distance would be renegotiated because the men grew tired.

        The budget includes the cavalry speed multiplier -- a STRUCTURAL, troop-type-derived property (like the
        shape/tier speed table itself), not a live/time-varying one like discipline; `_node_advance`'s own
        `vel *= MB_CAVALRY_SPEED_MULT` is the precedent reused here, not a new magnitude."""
        op = _oriented(self)
        speeds = [cell_speed(self.shape, self.tier, r, c) for r, c, _o, _p in op]
        nz = [s for s in speeds if s > 0]
        base = min(nz) if nz else 0
        if PER_CELL and is_mounted(self.troop_type):
            base *= MB_CAVALRY_SPEED_MULT
        base *= carry_factors_of(self.troop_type, self.in_hand)[1]   # what the men carry shortens the march an order may ask of them, as it shortens the step
        bouts = self._u().max_bouts if self._u() else 1
        return 0.5 * base * ROUTE_BUDGET_TICKS * bouts

    def _clamp_route_to_budget(self, route, start_idx=0):
        """[A1] Truncate `route` (an ordered tuple of absolute (r,c) waypoints) to the prefix that
        fits within `_route_speed_budget`'s bound, measured as cumulative distance from this
        sub-unit's CURRENT anchor through the waypoints in order, STARTING FROM `start_idx`. A
        waypoint beyond the budget is dropped entirely (the route simply ends one waypoint short)
        rather than clipped mid-segment -- the simplest reading that still makes the budget bind,
        and it matches this resolver's existing one-goal-at-a-time (not path-segment) granularity.
        Called once, by check_orders, at the moment a route is assigned by an order -- not
        re-clamped on every read, so a sub-unit that is shoved backward by combat contention
        mid-route does not retroactively earn a longer effective route than the order planned.

        [F6] `start_idx`: check_orders' own comment documents a resume-partway escape hatch (an order setting
        both `route` and an explicit `_route_idx` together), so a legitimate resume-from-index-2 order must not have
        its budget consumed (and waypoints dropped) by legs the subunit will never walk. Waypoints before `start_idx`
        (`head`, below) are returned UNCLAMPED and UNMEASURED. The caller passes the resolved resume index explicitly
        (not read from self._route_idx here) so a plain fresh route (start_idx=0, the default) is never measured
        against a STALE index left over from whatever route preceded it.

        Guards `self._node_anchor`, which only exists on the node path (_init_node_state, gated on MB_NODE_COHESION).
        Routes are a node-path-only mechanism by construction (_resolve_route_goal is reached only via
        _resolve_maneuver_goal <- _node_advance, itself dispatched only when MB_NODE_COHESION and
        hasattr(self,'_node_pos')); on the legacy lattice arm there is no position to measure a budget from and no
        consumer of the result, so returning the route UNCLAMPED there is an explicit no-op on this method. See
        run_battle's moving_a/moving_b gate for why the sub-unit's overall INCLUSION in movement needs a separate
        guard."""
        if not route:
            return route
        if not hasattr(self, '_node_anchor'):
            return route
        start_idx = max(0, min(start_idx, len(route)))
        head, tail = route[:start_idx], route[start_idx:]
        budget = self._route_speed_budget()
        r, c = self._node_anchor
        total = 0.0
        out = []
        for (wr, wc) in tail:
            total += fmath.hypot(wr - r, wc - c)
            if total > budget:
                break
            out.append((wr, wc))
            r, c = wr, wc
        if len(out) < len(tail):
            # Visible, not silent: a dropped waypoint is a real planning consequence (the order asked for more
            # marching than the budget allows), so it goes through the SAME observe-only trace seam every other
            # mechanical event in this engine uses (resolution.trace_event) -- zero cost when tracing is off.
            trace_event('route_clamped', dropped=len(tail) - len(out), kept=len(out), budget=round(budget, 3))
        return head + tuple(out)

    def _resolve_route_goal(self):
        """[A1, ED-MB-0067 Part A -- squad-engagement synthesis, "Routes with waypoints"] March
        through self.route (already clamped to the path-length budget by check_orders when it was
        assigned) in order, advancing self._route_idx once the anchor is within ROUTE_WAYPOINT_EPS
        of the current waypoint. Returns the current unreached waypoint, or None once every
        waypoint has been passed (or none were ever set) -- falling through to whatever
        _resolve_maneuver_goal's instruction branches or the plain target_centroid default would
        otherwise select. Monotonic (_route_idx only ever increases), so unlike _envelop_goal's
        phase test this cannot oscillate between two goals. Default route=() -> _route_idx(0) >=
        len(())(0) immediately -> None -> byte-exact/inert for any Unit that never receives a
        route.

        A pending route is ABANDONED, not suspended, when `yield_active` (`yielding and eff_discipline >=
        D_YIELD and unit_type != 'ranged'`) or stance=='retreat' is detected: the route is CLEARED (self.route=(),
        self._route_idx=0). `yield_active` can flip back to False because eff_discipline DROPS below D_YIELD (the body
        degrading further), not because the pressure eased, so resuming then would march a more disordered body back
        onto a stale pre-battle waypoint; and stance=='retreat' is only ever set by an explicit order, i.e. already a
        commanded override. Naturally one-shot: once cleared, `route` is empty, so every later call returns None at the
        `idx >= len(route)` check. Visible via the same observe-only trace seam _clamp_route_to_budget's
        dropped-waypoint event uses.

        STALL BREAKER: a waypoint can be out of reach (cells are clamped to the field's edge one by one), and a pending
        route pre-empts every other goal. So a waypoint the body has come no closer to for ROUTE_BUDGET_TICKS ticks
        together is dropped, and the cursor advances as if it had been reached. REACHED is read on the anchor, the point
        `_node_advance` steers. PROGRESS is read on the centroid; it is measured against the least distance yet (`_route_wait_left`), since a body
        rocking in place is nearer than the tick before at every other tick, so the count restarts only at a new closest
        approach. The count belongs to one waypoint (`_route_wait_idx`; None: to none, and the next call starts it).

        Also guards `_node_anchor` (see _clamp_route_to_budget's note) in case this is ever reached off the node
        path."""
        if self.yield_active or self.eff_stance == 'retreat':
            if self.route:
                trace_event('route_abandoned', reason=('yield' if self.yield_active else 'retreat'),
                            idx=self._route_idx, remaining=len(self.route) - self._route_idx)
                running = self._route_idx < len(self.route)
                self.route = ()
                self._route_idx = 0
                if running:   # a route still running is given up where the body stands; one already finished left its column, and keeps it
                    self._held_col = self.centroid()[1]
            return None
        route = self.route
        idx = self._route_idx
        if idx >= len(route):
            return None
        if not hasattr(self, '_node_anchor'):
            return None
        ar, ac = self._node_anchor   # the point that is steered
        cr, cc = self.centroid()     # the whole body's centre, halted cells and all
        wr, wc = route[idx]
        if fmath.hypot(wr - ar, wc - ac) > ROUTE_WAYPOINT_EPS:
            left = fmath.hypot(wr - cr, wc - cc)
            if idx != getattr(self, '_route_wait_idx', None):   # a new waypoint, or a reset (None): count from here
                self._route_wait_idx, self._route_wait_ticks, self._route_wait_left = idx, 0, left
            closer = left < self._route_wait_left - 1e-9  # [canonical: epsilon: float magnitude guard]
            self._route_wait_left = min(self._route_wait_left, left)
            self._route_wait_ticks = 0 if closer else self._route_wait_ticks + 1
            if self._route_wait_ticks < ROUTE_BUDGET_TICKS:
                return (wr, wc)
            # [F2 fix] Stalled past the bound -- force-advance past this waypoint, same shape as
            # _envelop_wheel_goal's orbit-cap force-commit.
            trace_event('route_waypoint_stalled', idx=idx, waypoint=(round(wr, 3), round(wc, 3)),
                        anchor=(round(ar, 3), round(ac, 3)))
        # Reached, or dropped: on to the next waypoint.
        idx += 1
        self._route_idx = idx
        self._route_wait_idx = None   # the count was the passed waypoint's: a cursor set back to it later starts a fresh one
        if idx >= len(route):
            self._held_col = cc   # the column it stands on when the route ends (reached, or its last waypoint given up)
            return None
        return route[idx]

    def _resolve_maneuver_goal(self, enemy_cells):
        """[movement audit fix-plan step 7, ED-MB-0001 -- the waypoint primitive] Per-subunit maneuver
        goal for the ANCHOR (not per-cell -- the node path's relational cohesion, self._node_rel,
        already carries every cell along together as the anchor moves, so a single anchor-level
        goal is sufficient; no per-cell goal list is needed the way the legacy grid path required
        one). Modeled directly on the legacy 'envelop'/'sweep' two-state per-cell machines
        (advance_cells, ~L890-937) -- same phase logic and the same clearance/rear-margin
        magnitudes (ported, not reinvented), lifted to anchor granularity. Resolved FRESH every
        tick from LIVE enemy extent (never frozen coordinates -- a frozen goal goes stale against a
        moving enemy, this repo's own established discipline, already followed by the legacy
        version this ports). Returns (goal_r, goal_c) if a maneuver instruction is active and
        resolvable, else None (falls through to fix-plan step 4's lateral file-holding default).

        Jordan's "crossed past the enemy" test (2026-07-02, verbatim: "if this grid is 0,0 at
        bottom left, then the wings to encircle must literally be at a smaller x than their
        opponent") is exactly the existing `_past` predicate below -- already implemented in the
        legacy version this ports, not a new mechanic.

        Jordan-ruled 2026-07-02, path-length budget: "use a formula based upon like
        0.5*speed*maximum-ticks-in-battle". It is enforced at check_orders' order-application time for a free-form
        route (see _resolve_route_goal, checked immediately below -- BEFORE the `if not enemy_cells: return None` gate
        that follows, deliberately, since a marching order must be followed even with no enemy in sight), not here:
        envelop/sweep are each a bounded 2-phase state machine with no route length to validate. This resolver
        computes a goal point fresh each tick from whatever self.route/_route_idx and the live enemy extent say,
        never caching derived state.

        [ASSUMPTION: an unfinished route takes priority over EVERY instruction branch below
        (envelop/sweep/kite/yield/wheel), not just the plain target_centroid default -- basis: the
        brief names no ordering between a route and those instructions, and "follow the marching
        order you were given" reads as the more literal command-obedience interpretation than
        letting a concurrent instruction preempt it mid-route; once the route completes
        (_resolve_route_goal returns None), normal instruction-based resolution takes over exactly
        as before. Jordan-vetoable -- a caller wanting the reverse priority can still achieve it by
        not setting both a route and a preempting instruction on the same sub-unit at once.]"""
        route_goal = self._resolve_route_goal()
        if route_goal is not None:
            return route_goal
        if not enemy_cells:
            return None
        # Gated behind the SAME toggles the legacy per-cell version uses (MB_ENVELOP_PATH/MB_SWEEP): a real kill
        # switch for the node-path behavior, without which V-ENVELOP/V-SWEEP's on/off comparison would be
        # meaningless on the node path ('envelop'/'sweep' stay in Unit.instructions regardless of the toggle).
        if MB_ENVELOP_PATH and 'envelop' in self.instructions:
            return self._envelop_goal(enemy_cells)
        if MB_SWEEP and 'sweep' in self.instructions:
            return self._sweep_goal(enemy_cells)
        if MB_KITE_ENABLED and 'kite' in self.instructions:
            return self._kite_goal(enemy_cells)
        # [DG-2, Jordan-ruled "build it now" 2026-07-08] Discipline-gated at the CONSUMPTION site
        # (not at entry) -- a subunit ordered to yield below D_YIELD simply falls through to the
        # plain default steering below, exactly as if `yielding` were never set.
        if self.yield_active:
            return self._yield_goal(enemy_cells)
        # [ED-MB-0041 Tier-2] OVERHANG WHEEL (MB_WHEEL), live on the node path.
        #
        # The mechanism: a body whose whole footprint lies BEYOND the enemy's frontage span (past either
        # flank) has no one in front of it. Holding its file marches it into empty air forever. It should
        # turn in on the nearest enemy — which is a flank cell — so its facing vector rotates inward and
        # the octagon reads the enemy's flank/rear. That is the overlap-and-wrap that gives a wider line
        # its advantage, and without it the lateral file-holding default (below) pins an overlapping wing
        # to the column it holds with nothing to fight.
        #
        # Ported at ANCHOR granularity, like every other maneuver goal on this path: the legacy version
        # steered per-cell, but the node path's relational cohesion carries the cells with the anchor, so
        # a per-cell goal is neither needed nor coherent here (same reasoning as this method's docstring).
        # Requires a genuine whole-body overhang, so a body with any file inside the enemy frontage is
        # untouched — INERT for every head-on matchup.
        # It marches on with its line until that enemy lies more to its side than ahead, and turns in then: a wing that cut in from
        # the start of the march came up behind its own centre, not on the enemy's flank.
        if MB_WHEEL:
            _e_cols = [ec for (_er, ec) in enemy_cells]
            _emin, _emax = min(_e_cols), max(_e_cols)
            _my = [mc for (_mr, mc) in self.cells()] if hasattr(self, '_node_pos') else []
            if _my and (max(_my) < _emin or min(_my) > _emax):
                _ar, _ac = self._node_anchor
                _er, _ec = min(enemy_cells, key=lambda e: (e[0] - _ar) ** 2 + (e[1] - _ac) ** 2)
                if _more_aside((_ar, _ac), (_er, _ec)):
                    return _er, _ec
        return None

    def _envelop_goal(self, enemy_cells):
        """Where a body ordered round the enemy goes. MOBILITY decides which face (Jordan: 'envelopment needs cavalry that moves quickly'): horse wheels
        round to the REAR (`_envelop_wheel_goal`), foot goes round the nearer SIDE (`_round_side_goal`)."""
        fast = wheels_fast(getattr(self, 'troop_type', None)) or getattr(self, 'unit_type', None) == 'cavalry'  # [B17.11] the troop file's `wheel` column (`cavalry`, `light_cavalry`: ED-IN-0306)
        if fast:
            return self._envelop_wheel_goal(enemy_cells)
        target = getattr(self, 'target_atom', None)
        foes = [u for u in target._unit.units if u.present and not u.routed] if target is not None else []
        if not foes:
            return min(enemy_cells, key=lambda e: (e[0] - self._node_anchor[0]) ** 2 + (e[1] - self._node_anchor[1]) ** 2)
        side = -1.0 if self._node_anchor[1] < sum(c for _r, c in enemy_cells) / len(enemy_cells) else 1.0   # left wing -> left flank, right wing -> right
        end = max(foes, key=lambda u: max(side * c for _r, c in u.cells()))
        looks = [(u.cur_troops * u.front()[0], u.cur_troops * u.front()[1]) for u in foes if u is not end] or [end.front()]
        fr, fc = fmath.ltr_sum(r for r, _c in looks), fmath.ltr_sum(c for _r, c in looks)
        size = fmath.hypot(fr, fc)
        return self._round_side_goal(end, side, (fr / size, fc / size) if size > TIE else end.front())

    def _round_side_goal(self, foe, side, front):
        """The order's own points for a body sent round a side, `foe` the unit that stands at that end of the enemy's line: out past it, on level with its
        middle, and there it turns to it and only then closes. The side is that of the enemy's LINE, read each tick off `front`, the way the units beside `foe` look (his own where he
        stands alone), so an enemy who moves is followed and one who turns out of his line to meet it is met, not circled; in contact it presses on the middle of the side."""
        (fr, fc), (er, ec) = front, foe.centroid()
        ar, ac = self._node_anchor
        way = fr * side if abs(fr) > 0.1 else (ac - ec) * fr - (ar - er) * fc   # [JUSTIFIED: an assumption, fitted to nothing: a foe within some 6 degrees of facing along the line has no outer end; the nearer]
        nr, nc = (-fc, fr) if way > 0 else (fc, -fr)                        # outward from that side, square to the foe's front
        half = max((r - er) * nr + (c - ec) * nc for r, c in foe.cells_float())
        mid = (er + half * nr, ec + half * nc)
        out, ahead = (ar - mid[0]) * nr + (ac - mid[1]) * nc, (ar - mid[0]) * fr + (ac - mid[1]) * fc
        clear = max(fmath.hypot(*rel) for rel in self._node_rel.values()) + 2.0   # room to turn about without touching the end
        if self.halted_cells:
            return mid
        if abs(ahead) > 1.0:                                                # not yet level: out past the end first, then level with its middle
            keep = 0.0 if out >= clear - 0.5 else ahead
            self._looks = (mid[0] + clear * nr + keep * fr, mid[1] + clear * nc + keep * fc)   # it marches the way it looks
            return self._looks
        self._looks = mid
        mine = self.front()
        if -(mine[0] * nr + mine[1] * nc) < 0.9:   # [JUSTIFIED: an assumption, fitted to nothing: within some 25 degrees of square] level, and not yet turned to it: it stands and turns
            return (ar, ac)
        return mid

    def _envelop_wheel_goal(self, enemy_cells):
        """[ED-MB-0035, Jordan 2026-07-24 — the cavalry ORBITAL WHEEL]. A fast encircler MAINTAINS a field-
        coordinate RADIUS (the enemy's half-extent + ENVELOP_STANDOFF) from the enemy centre and WHEELS
        around it toward the enemy's REAR, then closes to strike — 'maintain distance … it can be understood
        as a radius since it's a field coordinate, which helps define wheeling.' Keeping the standoff radius
        means the sweep does NOT blunder into the front/flank mid-orbit (the failure the legacy wide-then-rear
        version only half-avoided against a MOVING enemy — C4). The rear is the enemy's far side = the
        direction WE advance (self.advance_dir); we orbit the shorter way toward it, then drive in."""
        import math
        ar, ac = self._node_anchor
        er = [r for r, _c in enemy_cells]; ec = [c for _r, c in enemy_cells]
        ecen_r = sum(er) / len(er); ecen_c = sum(ec) / len(ec)
        e_rad = 0.5 * max(max(er) - min(er), max(ec) - min(ec)) + 1.0
        radius = e_rad + ENVELOP_STANDOFF                       # the orbit radius we hold while wheeling
        rear = (float(self.advance_dir), 0.0)                   # enemy's far side = our advance direction
        br, bc = ar - ecen_r, ac - ecen_c                       # our current bearing from the enemy centre
        bmag = fmath.hypot(br, bc) or 1.0
        bu = (br / bmag, bc / bmag)
        aligned = bu[0] * rear[0] + bu[1] * rear[1]             # +1 = we're already behind the enemy
        orbits = getattr(self, '_envelop_orbit_ticks', 0)
        # Behind, already committed, OR orbited long enough: stop wheeling, close and strike the nearest
        # (now rear/flank) cell. The orbit CAP force-commits so a wing that can't reach dead-behind (a moving
        # or blocking enemy) still ENGAGES instead of orbiting to the tick cap (robustness + battle length).
        if aligned > 0.5 or self._envelop_committed or orbits >= ENVELOP_ORBIT_CAP:
            self._envelop_committed = True
            return min(enemy_cells, key=lambda e: (e[0] - ar) ** 2 + (e[1] - ac) ** 2)
        self._envelop_orbit_ticks = orbits + 1
        # Otherwise WHEEL: rotate the bearing toward `rear` by a step (shorter way via the cross-product
        # sign), holding the radius — the goal rides the standoff circle around to the enemy's rear.
        cross = bu[0] * rear[1] - bu[1] * rear[0]
        direction = 1.0 if cross >= 0 else -1.0                 # orbit the shorter way toward the rear
        step = 0.9  # [canonical: mass_battle_v30.md §A.7 manoeuvre — cavalry WHEEL rate rad/tick (ED-MB-0035 calibration; the node step-cap bounds the actual per-tick move)]
        s = fmath.sin(step) * direction; c = fmath.cos(step)
        nb = (bu[0] * c - bu[1] * s, bu[0] * s + bu[1] * c)     # bearing rotated toward the rear
        return (ecen_r + radius * nb[0], ecen_c + radius * nb[1])

    def _sweep_goal(self, enemy_cells):
        """Lateral flank-march then frontal engagement, ported from the legacy per-cell version.
        Phase 1: shift the anchor laterally toward the nearer enemy flank COLUMN, holding the
        current row (a pure sideways march, matching the legacy "hold row, step column" per-cell
        behaviour) -- the anchor's own existing step-distance scaling (in _node_advance's caller)
        handles the per-tick rate, so the goal is the flank column itself, not a one-step-ahead
        increment the way the legacy per-cell version needed. Phase 2 (at the flank): drive in to
        the nearest enemy cell."""
        ar, ac = self._node_anchor
        swc = [ec for (_er, ec) in enemy_cells]
        swmin, swmax = min(swc), max(swc)
        swcen = (swmin + swmax) / 2.0
        # UNIT-level flank direction (from the subunit's deploy column, not the live anchor column)
        # so the whole body commits to ONE flank coherently -- matches the legacy per-cell version's
        # own reasoning (advance_cells ~L929-931: "per-cell choice would tear the unit toward both").
        swsign = -1 if self._spawn_position[1] < swcen else 1
        swgoal_c = swmin if swsign < 0 else swmax
        if (swsign < 0 and ac > swgoal_c) or (swsign > 0 and ac < swgoal_c):
            return (ar, swgoal_c)    # phase 1: shift laterally toward the flank column, hold row
        return min(enemy_cells, key=lambda e: (e[0] - ar) ** 2 + (e[1] - ac) ** 2)  # phase 2: at the flank -> drive in

    def _kite_goal(self, enemy_cells):
        """Standoff-band regulation ('kite' instruction), ported to anchor granularity -- matching
        _envelop_goal/_sweep_goal's own established pattern (a mounted_archers subunit has
        instructions=('kite', 'shoot_move')).

        A kiter attacks then flees on countering (Jordan's gate-2 ruling, verbatim: 'Kite is a
        behaviour of attacking an opponent then fleeing upon countering'). Reuses MB_KITE_STANDOFF/
        the arm's greatest volley range/reach_for exactly as the legacy per-cell block does (advance_cells
        ~L903-910) -- no new magnitude.

        Matches the legacy 'toward'/'away'/in-band semantics precisely, not just approximately:
        the legacy block never redirects 'toward' to a specific enemy cell -- it leaves cell_target
        as whatever the ALREADY-computed plain approach resolved to (kite_mode='toward' is a no-op
        on dr/dc) -- so 'too far' here returns None, falling through to _node_advance's own step-4
        default exactly as if kite weren't active, rather than inventing a 'drive at the nearest
        cell' behaviour the legacy never had. 'Too close' reflects the nearest enemy point through
        the anchor (goal = 2*anchor - nearest), producing a flee delta -- the anchor-level
        equivalent of the legacy's dr,dc = -dr,-dc inversion. In-band returns the anchor's own
        current position (zero resulting delta downstream), matching the legacy's early `return`
        (hold position entirely, keep volleying) rather than the plain step-4 default (which would
        still close in row).

        [F7, ED-MB-0067 Part A] `far_bound` keys on `unit_type == 'ranged'` AND `eff_volleys > 0`: a kiter out of
        ammo (Unit.eff_volleys <= 0, once MB_AMMO_ENABLED is on) falls back to the melee `reach_for(troop_type)`
        bound a non-ranged kiter uses, so an empty kiter closes to melee instead of hovering at a volley-range band
        it can no longer fire from. Reads `self.eff_volleys` directly rather than gating on MB_AMMO_ENABLED: when
        ammo is disabled nothing ever drains eff_volleys, so this is byte-exact/inert whenever the flag is off, with
        no cross-module staleness risk from reading a bare MB_AMMO_ENABLED name bound at another module's import
        time."""
        ar, ac = self._node_anchor
        nearest = nearest_point((ar, ac), enemy_cells)
        d = fmath.hypot(nearest[0] - ar, nearest[1] - ac)
        far_bound = (volley_range(self.troop_type, self.in_hand)[1] if self.unit_type == 'ranged' and self.eff_volleys > 0
                     else reach_for(self.troop_type, self.in_hand))
        if d < MB_KITE_STANDOFF:
            return (2 * ar - nearest[0], 2 * ac - nearest[1])  # too close -> flee (reflect through anchor)
        if d > far_bound:
            return None  # too far -> close in via the plain default approach (matches legacy 'toward')
        return (ar, ac)  # in band -> hold position, keep volleying (matches legacy early return)

    def _yield_goal(self, enemy_cells):
        """DG-2 §2.3 (designs/proposals/mass_battle_fighting_withdrawal_v1.md): giving ground under
        pressure, reusing `_kite_goal`'s reflect-through-anchor flee vector -- the anchor-level
        equivalent of "move away from the nearest engaged enemy". Unlike kite, this ALWAYS flees
        (yielding isn't a standoff-band behaviour); the "at most 1 cell/tick" cap and the ED-MB-0001
        §6 path-budget bound are both enforced by the caller (`_node_advance`'s step-cap), not here,
        matching how `_envelop_goal`/`_sweep_goal`/`_kite_goal` all leave step-magnitude to the caller."""
        if not enemy_cells:
            if MB_YIELD_POCKET:
                self.pocketed = False
            return None
        ar, ac = self._node_anchor
        nearest = nearest_point((ar, ac), enemy_cells)
        flee = (2 * ar - nearest[0], 2 * ac - nearest[1])  # reflect through anchor -> flee vector
        # [ED-MB-0024, DG-2 §2.4] Pocket detection: rearward motion structurally blocked -> the body has
        # nowhere left to give ground. Set live so the contact draw lifts the yield's `retreat` posture this tick
        # (`core/contact_draw.py::commitment`, B19.12).
        if MB_YIELD_POCKET:
            self.pocketed = self._yield_pocketed(flee, enemy_cells)
        return flee

    def _yield_pocketed(self, flee, enemy_cells):
        """DG-2 §2.4 pocket: True iff the yielding body cannot give ground -- (a) stepping one cell along
        the flee vector leaves the battlefield (map edge), or (b) an enemy cell lies in the retreat
        direction within YIELD_POCKET_REACH (an enemy has gotten behind it). Reuses only enemy_cells +
        BATTLEFIELD_SIZE -- no new collision substrate, per the design doc's 'emerges from the existing
        standoff/collision detection' accounting."""
        ar, ac = self._node_anchor
        fr, fc = flee[0] - ar, flee[1] - ac
        fmag = fmath.hypot(fr, fc)
        if fmag < 1e-9:                       # [canonical: epsilon: float magnitude guard] threat coincident with anchor -> nowhere to flee
            return True
        ur, uc = fr / fmag, fc / fmag         # unit flee direction
        nr, nc = ar + ur, ac + uc             # one cell of retreat
        if not (0 <= nr < BATTLEFIELD_SIZE and 0 <= nc < BATTLEFIELD_SIZE):
            return True                       # (a) map edge in the flee direction
        for e in enemy_cells:                 # (b) an enemy in the retreat path (gotten behind)
            er, ec = e[0] - ar, e[1] - ac
            if er * ur + ec * uc > 0 and (er * er + ec * ec) <= YIELD_POCKET_REACH ** 2:
                return True
        return False

    def _marches_in_line(self):
        """Whether it is foot who go forward with the line: standing, and with no order of its own to hold, press, give way or go round."""
        return (self.present and not self.routed and not self.disordered and not is_mounted(self.troop_type) and self.eff_stance == 'balanced' and not self.yield_active
                and self._route_idx >= len(self.route) and not {'envelop', 'sweep', 'kite'} & set(self.instructions))

    def keep_step(self):
        """Sets `line_step`, what the men carry leaves of their step this tick (1.0 for men strong enough for all of it), once for the unit before anybody moves. Foot who go forward with the line keep the
        step of the most laden who go with them, so that a unit beside slower friends, to guard their side or merely next to them, does not walk ahead and meet the enemy alone. Friends already fighting,
        or off after runners, hold nobody back. [ASSUMPTION; Jordan to correct: the line is every such unit of the army, near or far]"""
        own = carry_factors_of(self.troop_type, self.in_hand)[1]
        with_him = [x for x in self._u().units if x.target_atom is not None and not x.halted_cells and x._marches_in_line()] if self._u() and self._marches_in_line() else []
        self.line_step = min([own, *(carry_factors_of(x.troop_type, x.in_hand)[1] for x in with_him)])

    def _node_advance(self, discipline, target_centroid, enemy_cells=None, enemy_cells_float=None, face_to=None):
        """Node-path advance (step 2, increment a): the formation translates toward the target as a
        body (vector-halt at adjacency preserved); each cell is carried by that whole step and relaxes toward its
        relational slot (anchor + rel) by a discipline-gated cohesion factor, so the formation holds together while
        contention/edges can dent it. [arch: relational cohesion replaces the re-imposed shape pattern.]

        [TOI refactor] When FIELD_MOVEMENT is on and enemy_cells_float is supplied, this method no
        longer clamps or commits anything itself -- it computes each non-halted cell's PROPOSED
        (uncapped) end-of-tick position (anchor step, WHEEL rotation, and cohesion relax all run at
        full magnitude, exactly as if no enemy existed) and stashes it on self._node_pending_proposal,
        then returns without touching self._node_pos/_node_anchor. The caller (orchestration.py's
        run_battle) calls this once for every atom on BOTH sides first (the propose phase), then calls
        the module-level resolve_toi_and_commit(atoms_a, atoms_b) exactly once, which finds the true
        continuous-collision time-of-impact for every cross-side cell pair (capping each cell to the
        exact tick-fraction at which it would first reach its reach-and-facing-gated standoff boundary,
        rather than an approximate pull-back) and commits final positions for both sides together.

        Every OTHER path (no enemy_cells_float -- the legacy `enemy_cells` Chebyshev/Euclidean dmin-1 cap, or
        no clamp at all) commits immediately within this call; byte-exact-off is untouched."""
        # [ED-MB-0041 Tier-2] A body on `hold` is definitionally not pressing (STANCE_SPEED_MOD['hold']
        # = -99 -> a speed of 0 everywhere the arithmetic below is reached). This early return SKIPS that
        # arithmetic, so without zeroing here a subunit that closed and was then ordered to hold kept its
        # approach speed in cell_last_speed forever -- and _momentum_speed would go on reading a stationary
        # braced wall as though it were still charging, muting the very differential the recoil depends on.
        # Same staleness class as the halted-cell branch below; same fix.
        if self.eff_stance == "hold":
            for _cid in self.cell_last_speed:
                self.cell_last_speed[_cid] = 0
            return
        self._node_prev_pos = {cid: p for cid, p in self._node_pos.items()}
        self._moved_this_turn = set()
        op = _oriented(self)
        disc_mult = 1.0 if discipline >= 5 else (0.7 if discipline >= 3 else 0.4)  # [canonical: mass_battle_v30.md §A.4 — Discipline degradation tiers]
        stance_mod = STANCE_SPEED_MOD[self.eff_stance]
        speeds = [cell_speed(self.shape, self.tier, r, c) for r, c, _o, _p in op]
        nz = [s for s in speeds if s > 0]
        base = min(nz) if nz else 0
        # [DG-10, 2026-07-22 — Jordan ruling "if it's broken and not commensurate with system, disable ... fields,
        # not grids. no grids." + "what even is the point of the continuous velocity accumulator?"] The node/field
        # path is the LIVE default (FIELD_MOVEMENT=1 routes movement HERE, not to advance_cells). On this path `step`
        # is the REAL velocity (no floor, no accumulator): _node_anchor/_node_pos are floats and the sole downstream
        # consumer moves the anchor by `eff = min(step, mag)` along a unit vector.
        # [A5, ED-MB-0166, decided by delegation, Jordan to reverse] ONE PACE: Discipline does not slow a march (foot a
        # cell a tick, horse MB_CAVALRY_SPEED_MULT times that, less what the men carry); it sets the shape and the turn
        # below. The legacy grid path (FIELD_MOVEMENT off) keeps its Discipline floor untouched.
        vel = base
        if PER_CELL and is_mounted(self.troop_type):
            vel *= MB_CAVALRY_SPEED_MULT
        # [ED-MB-0017, Jordan 2026-07-22] The envelop/sweep MANEUVER is a rapid flanking march (envelopment
        # is a timing race — the wing must reach the flank/rear before it is defeated in detail). A cell
        # executing it moves MB_ENVELOP_SPEED_MULT× faster; INERT for any cell without envelop/sweep
        # (byte-exact for the line-vs-line gauge/signature battles). Applies on the field path regardless
        # of PER_CELL so infantry envelopers speed up too, not only PER_CELL cavalry.
        if 'envelop' in self.instructions or 'sweep' in self.instructions:
            vel *= MB_ENVELOP_SPEED_MULT
        if FIELD_MOVEMENT:
            # continuous field velocity (no grid floor); what the men carry shortens the whole step, pressing or not (`troops.yaml`: `strength`, `secondary`): exactly 1.0 for men strong enough for all of it
            _sf = max(0.0, vel + stance_mod) * self.line_step
            # Keep a whole velocity as an int: a float 1.0 vs int 1 changes downstream int-typed
            # speed-differential / cell_last_speed / charge-momentum reads (and the recorded digest).
            # Only a genuinely FRACTIONAL velocity
            # (stance, what the men carry) stays a float and advances the anchor at its true sub-cell
            # rate. "fields, not grids": the fraction is not floored away.
            step = int(_sf) if _sf == int(_sf) else _sf
        else:
            step = max(0, math.floor(base * disc_mult) + stance_mod)   # legacy grid oracle: integer floor
            if PER_CELL and is_mounted(self.troop_type) and step > 0:
                step = int(math.floor(step * MB_CAVALRY_SPEED_MULT))
        # [DG-2 §2.5 anti-abuse, Jordan-ruled "build it now" 2026-07-08] "Speed capped below any realistic pursuer's closing
        # speed": a body giving ground cannot hold a standoff gap as a true kiter can. Applies whatever the unit's own speed
        # (a mounted unit ordered to yield too). The figure and what bounds it are `config.MB_YIELD_PACE`'s.
        if self.yield_active:
            step = min(step, MB_YIELD_PACE)
        toi_deferred = bool(FIELD_MOVEMENT and enemy_cells_float)
        ar, ac = self._node_anchor
        nar, nac = ar, ac
        # [A1, ED-MB-0067 Part A] A sub-unit marching an unfinished route must advance even with no
        # target_atom/escort (target_centroid=None) and no enemy in sight -- run_battle's moving_a/moving_b include
        # such atoms (see its own comment) but pass target_centroid=None for them, so the gate below is widened to
        # match; every other caller passes a real (truthy) target_centroid.
        _has_route = self._route_idx < len(self.route)
        self._looks = None
        if (target_centroid or _has_route) and step > 0:
            # [movement audit fix-plan step 7, ED-MB-0001] Maneuver goal resolution: an instruction-
            # driven goal (envelop/sweep) takes priority over the plain target_centroid steering.
            # Falls back to fix-plan step 4's lateral file-holding default (see _resolve_maneuver_
            # goal's docstring) when no maneuver instruction is active or resolvable.
            goal = self._resolve_maneuver_goal(enemy_cells)
            if goal is not None:
                goal_r, goal_c = goal
                face_to = self._looks or face_to   # a body on its way round a side faces as its order has it, not its nearest enemy
            elif target_centroid:
                # [step 4] Lateral file-holding: a plain advance with no active goal must not steer every subunit's column
                # at the SAME enemy-centroid column (wide-placed wings would collapse inward before any maneuver could
                # begin). A subunit that is one of several siblings in a multi-subunit Army holds its OWN column (`_held_col`:
                # its centre's at deployment, or where its last route ended; steered on the body's centre while no cell of it
                # is halted) while its row still closes on the target; a solo subunit steers its column at the target directly.
                #
                # An ESCORT atom (escort_of set) is checked FIRST, before the sibling-count fallback below: orchestration.py
                # already computes an escort-relative target_centroid[1] each tick (the escorted unit's live column + its
                # rotated escort_offset -- see its cached_centroids pass, "so screening survives the escorted unit
                # wheeling/enveloping/sweeping"). An escort is always one of >1 siblings in its Army by construction, so
                # without this check the sibling branch below would overwrite that live-tracking column with the column it
                # holds.
                _siblings = getattr(getattr(self, '_unit', None), 'units', None)
                if self.escort_of is not None:
                    goal_c = target_centroid[1]
                elif _siblings is not None and len(_siblings) > 1 and (self.halted_cells or not _more_aside((ar, ac), target_centroid)):
                    goal_c = self._held_col   # until its enemy lies more to its side than ahead: then it goes for him, or it would stand level with him and never close
                else:
                    goal_c = (face_to or target_centroid)[1]
                goal_r = target_centroid[0]
            else:
                # [A1] Reached only when _has_route was True (so this block was entered) but the
                # route finished THIS call (_resolve_route_goal returned None) with no
                # target_atom/escort to fall back on -- hold the anchor exactly where it is,
                # equivalent to this whole block never having been entered (the pre-A1 behaviour
                # for every atom with no target_centroid).
                goal_r, goal_c = ar, ac
            dr = goal_r - ar
            dc = goal_c - ac
            if self.eff_stance == "retreat":
                dr, dc = -dr, -dc
            if not toi_deferred and enemy_cells:
                # [migration S2, unchanged] legacy anchor pre-cap -- FIELD_MOVEMENT off (MB_NODE_COHESION
                # on) or no float data supplied; no per-cell TOI counterpart exists for this path, so it
                # keeps its own dmin-1 cap exactly as before.
                mine = self.cells()
                if mine:
                    dmin = min((fmath.hypot(mr - er, mc - ec) if FIELD_MOVEMENT else max(abs(mr - er), abs(mc - ec)))
                               for (mr, mc) in mine for (er, ec) in enemy_cells)  # [migration S2] Euclidean on the field; Chebyshev on the grid (byte-exact OFF)
                    step = min(step, max(0, dmin - 1))   # vector-halt: stop at adjacency, not past
            # The FIELD_MOVEMENT+enemy_cells_float anchor proposes its FULL uncapped step (no standoff clamp at the
            # body level at all); per-cell time-of-impact (resolve_toi_and_commit) is the sole standoff-enforcement
            # mechanism on this path.
            # The step's length is the straight-line distance on the field, whatever its direction (ED-1096: its audit lists
            # direction-dependent node movement speed as a finding; ED-MB-0102 is the ruling the continuous reading rests on:
            # positions and geometry are continuous); the legacy grid arm keeps the sum of its row and column offsets.
            mag = fmath.hypot(dr, dc) if FIELD_MOVEMENT else abs(dr) + abs(dc)
            # [D2b, 2026-07-05] The move is capped at min(step, mag): a fixed integer `step` that does not evenly
            # divide the remaining distance would overshoot a close-but-not-arrived goal and leave `mag` permanently
            # inside [0, 0.5) of a maneuver waypoint (e.g. _envelop_goal's phase-1 (rear_r, wide_c)), freezing the
            # anchor there forever. Capping closes the remaining gap exactly within one step of the goal, and is
            # bit-for-bit identical whenever mag >= step (the far-from-goal case).
            if step > 0 and mag > 1e-9:  # [canonical: epsilon: float magnitude guard]
                eff = min(step, mag)
                nar, nac = ar + eff * (dr / mag), ac + eff * (dc / mag)
        # THE WHEEL. The unit's one facing is the normal of its own front (`front`), measured where its cells stood when the tick opened. The order
        # is to turn it toward `face_to` (read before anyone moved), about the unit's centroid, half of what is left a tick and never faster than
        # the outermost man can walk; Discipline enters once, through the cohesion below, by which the cells close on the turned slots.
        # An exact reversal turns one fixed way.
        ordered, turn = self._facing, 0.0
        if (face_to is not None or target_centroid) and not (self._astray and self.halted_cells):   # while its ends go round the enemy the rest holds its front
            to = face_to if face_to is not None else target_centroid
            me = self.centroid()
            left = _turn_between(ordered, (to[0] - me[0], to[1] - me[1]))
            turn = 0.5 * left
            most = self.turn_rate(step)
            turn = max(-most, min(most, turn))
            ordered = _turned(ordered, turn)
        rc_w, rs_w = ordered[0] * self.advance_dir, ordered[1] * self.advance_dir   # (cos, sin) of the turn from the deployed front to it
        # Cohesion: the discipline multiplier, on the SHAPE only. A cell is carried by the anchor's whole step and whole turn and closes `k` of the
        # way from where it stands to its slot (at the anchor the tick opened on, turned by the wheel): disciplined formations hold tight,
        # ragged ones deform, and neither marches slower for it.
        k = disc_mult
        step_r, step_c = nar - ar, nac - ac
        going_round = self._round_the_end(enemy_cells, step) if toi_deferred else {}
        proposal = {}
        for orig_r, orig_c, _o_r, _o_c in op:
            cid = (orig_r, orig_c)
            if cid in self.halted_cells:
                # [ED-MB-0041 Tier-2] CHARGE MOMENTUM IS AN IMPULSE. A halted cell has zero motion this tick, so it records
                # zero: `_momentum_speed` reads this map with no moved-this-turn guard, and a cell is halted exactly when it
                # is in contact, so a stale charge speed would score impetus on every tick of a grind. The impact tick is
                # unaffected -- `halted_cells` is rebuilt from PRE-movement contacts, so on the turn contact is first made
                # the cell is not yet halted and still records its true closing speed. The charge lands once, at impact
                # (Sabin: impetus is spent in the first moments of contact, not sustained). The braced-wall REPEL is
                # preserved separately, by latching the charger role at contact rather than re-deriving it from a per-tick
                # differential -- see orchestration.py's `_pressing` latch.
                self.cell_last_speed[cid] = 0
                if toi_deferred:
                    # Frozen body still occupies space -- record it (proposed==start, zero motion) so
                    # OTHER (moving) cells, on either side, correctly treat it as a fixed obstacle in
                    # the cross-side TOI resolve. No facing/position write (matches the `continue`
                    # below exactly): a halted cell's own state is untouched this tick.
                    _fr, _fc = self._node_pos.get(cid, self._node_anchor)
                    proposal[cid] = (_fr, _fc, _fr, _fc)
                continue
            rel = self._node_rel.get(cid, (0.0, 0.0))
            des_r = nar + (rc_w * rel[0] - rs_w * rel[1])   # anchor + R(f0->f) . rel : rotated relational slot
            des_c = nac + (rs_w * rel[0] + rc_w * rel[1])
            cr, cc = self._node_pos.setdefault(cid, self._node_anchor)  # [canonical: continuous-mode seed: unseen cell defaults to anchor]
            if k == 1.0:   # the whole error closed in the tick: the slot itself, by the expression that rounds as it always has
                pr, pc = cr + k * (des_r - cr), cc + k * (des_c - cc)
            else:
                if turn:
                    br, bc = _turned((cr - ar, cc - ac), turn)
                    br, bc = nar + br, nac + bc
                else:
                    br, bc = cr + step_r, cc + step_c
                pr, pc = br + k * (des_r - br), bc + k * (des_c - bc)
            if cid in self._astray:   # round the enemy's end, or back to his place: he walks it
                gr, gc = going_round.get(cid, (des_r, des_c))
                far = fmath.hypot(gr - cr, gc - cc)
                share = min(1.0, step / far) if far > TIE else 0.0
                if cid not in going_round and far <= step:
                    del self._astray[cid]
                pr, pc = cr + share * (gr - cr), cc + share * (gc - cc)
            elif self.halted_cells and abs(self.cell_turn.get(cid, 0.0)) > TIE and not self.yield_active and self.eff_stance != "retreat":   # its unit is fighting and it has turned to an enemy near it: it walks the way it looks
                (fr, fc) = self.cell_heading(cid)
                pr, pc = cr + step * fr, cc + step * fc
            nr = min(BATTLEFIELD_SIZE - 1, max(0, pr))
            nc = min(BATTLEFIELD_SIZE - 1, max(0, pc))
            if not toi_deferred and enemy_cells:
                # The step is blocked when the cell's body would overlap an enemy body (centres closer than one pitch, 2 x CELL_RADIUS):
                # a distance between live positions, no integer cell membership ("the grid is nominal").
                if any(fmath.hypot(nr - er, nc - ec) < 2.0 * CELL_RADIUS for (er, ec) in enemy_cells):
                    nr, nc = cr, cc   # blocked: an enemy holds this cell -> hold (no pass-through; front dents); cohesion retries next tick
            self.cell_last_speed[cid] = step
            if toi_deferred:
                # [TOI refactor] Defer: (cr,cc) is the START position, (nr,nc) is the PROPOSED
                # (uncapped) end-of-tick position. No standoff clamp applied here at all -- see
                # resolve_toi_and_commit for the exact continuous-collision solve and commit.
                proposal[cid] = (cr, cc, nr, nc)
            else:
                self._commit_cell_position(cid, nr, nc)
        if toi_deferred:
            self._node_pending_proposal = proposal
            self._node_pending_front = ordered
        else:
            self._node_anchor = (nar, nac)
            self.settle_front(ordered)

    def _round_the_end(self, foes, step):
        """`{cell id: the point he makes for this tick}` for the men of a unit in contact who have come level with the enemy and have nobody before them: they go round the end of the enemy body they stand past,
        file after file, as a rope winds round a post. Each walks round its corner at his own distance from it, his ranks in his track, so the near files come first and no two cross; a file's place is as
        far along the flank, then the rear as far as its middle, as it stood past the end, and one further out than that stays. Come to his place, he goes for the nearest of them. Nobody goes where the
        ground or a wall leaves no way round (`Army.no_way_round`), nor from a unit whose orders send it another way. `foes`: where the unbroken enemy stood before anyone moved."""
        if (not foes or not self.halted_cells or self.yield_active or self.eff_stance == 'retreat' or self._route_idx < len(self.route) or {'envelop', 'sweep', 'kite'} & set(self.instructions)
                or getattr(self._unit, 'no_way_round', False)):
            return {}
        pitch, out, here, views = 2.0 * CELL_RADIUS, {}, self.cell_positions(), {}
        ranks = {}
        for c, (y, _x) in self._node_rel.items():
            ranks[c[0]] = -self.advance_dir * y
        ranks = sorted(ranks, key=ranks.get)

        def view(front):
            """The enemy seen along `front`: `(ahead, aside)` of each man, and of each body (men with no more than a man's room between them) its bounds."""
            if front not in views:
                foe = sorted((r * front[0] + c * front[1], c * front[0] - r * front[1]) for r, c in foes)
                near, todo, bodies = {}, set(range(len(foe))), []
                for i, j in _pairs_within(foe, 2.0 * pitch + TIE):
                    near.setdefault(i, []).append(j)
                    near.setdefault(j, []).append(i)
                while todo:
                    reach = [todo.pop()]
                    for i in reach:
                        more = [j for j in near.get(i, ()) if j in todo]
                        todo.difference_update(more)
                        reach.extend(more)
                    xs, ys = [foe[i][0] for i in reach], [foe[i][1] for i in reach]
                    bodies.append((min(xs), max(xs), min(ys), max(ys)))
                views[front] = foe, sorted(y for _x, y in foe), bodies
            return views[front]
        for c, (r, k) in here.items():
            if self.cell_troops.get(c, 0.0) <= 0 or self.cell_broken(c) or c in self.halted_cells:
                continue
            past, side, front, second = self._astray.get(c) or (None, 0.0, self.front(), False)
            foe, asides, bodies = view(front)
            x, y = r * front[0] + k * front[1], k * front[0] - r * front[1]
            x0, x1, y0, y1 = min(bodies, key=lambda b: (max(b[2] - y, y - b[3], 0.0), b))   # the nearest body along the line
            flank = x1 - x0 + pitch
            if past is not None and not -(y1 - y0) / 2 - 3.0 * pitch <= side * y - (y1 if side > 0 else -y0) <= past + 3.0 * pitch:
                self._astray[c] = None   # the body he went round is gone: he sets out afresh from where he is, or walks back
                past, side, front, second = None, 0.0, self.front(), False
            if past is None:
                before = bisect.bisect_left(asides, y - pitch + TIE)
                side = 1.0 if y > y1 else -1.0
                past = side * y - (y1 if y > y1 else -y0) - pitch
                if (before < len(asides) and asides[before] < y + pitch - TIE) or x < x0 - (2 + ranks.index(c[0])) * pitch or past < pitch / 2 or past > flank + (y1 - y0) / 2 + pitch:
                    continue   # somebody before him, not yet level, the end man (his own place is beside the enemy's: he turns to him as any man does), or too far out
            edge = y1 if side > 0 else -y0
            at, a = x - x0, side * y - edge - pitch   # from the post: the place beside the enemy's end man
            second = past > flank and (second or a <= pitch / 2 and at > 0.0)   # past the flank: about its far corner now
            self._astray[c] = (past, side, front, second)
            far, bearing = (past - flank, fmath.atan2(-a, at - flank)) if second else (past, fmath.atan2(at, a))
            end = math.pi / 2 - (ranks.index(c[0]) * pitch / far if second or past <= flank else 0.0)
            close = nearest_point((x, y), foe)
            if bearing >= end - TIE and c[0] == ranks[0]:   # come to his place: he goes for the nearest enemy
                to = close
            else:
                bearing = max(bearing, min(bearing + step / far, end))
                to = (flank + far * fmath.cos(bearing), -far * fmath.sin(bearing)) if second else (far * fmath.sin(bearing), far * fmath.cos(bearing))
                to = (x0 + to[0], side * (edge + pitch + to[1]))
            out[c] = (to[0] * front[0] - to[1] * front[1], to[0] * front[1] + to[1] * front[0])
        return out

    def _commit_cell_position(self, cid, nr, nc):
        """[TOI refactor, factored out of _node_advance] Write one cell's FINAL (post-standoff, if
        any) position; its unit's front is read off the positions afterwards (`settle_front`). Called either immediately (legacy /
        no-clamp paths, from _node_advance itself) or once per cell from resolve_toi_and_commit after
        the cross-side TOI resolve has determined the final position on the FIELD_MOVEMENT +
        enemy_cells_float path."""
        self._node_pos[cid] = (nr, nc)
        self._moved_this_turn.add(cid)

    def front(self):
        """THE unit's facing: the outward normal of its front, through its centroid. Written in one place (`settle_front`), once a tick."""
        return getattr(self, '_facing', None) or (float(self.advance_dir), 0.0)

    def settle_front(self, ordered):
        """Read the front off where the cells now stand: the rotation about the unit's centroid that best fits the block as it was laid out
        (least squares) to its live positions, applied to its deployed front. A unit held in contact has not turned, whatever it was ordered.
        `ordered` is kept where the cells fix no direction (one cell, or a heap)."""
        ids = [c for c in self._node_rel if c in self._node_pos]
        held = [c for c in ids if c not in self._astray]   # men gone round the enemy's end are no part of its front, unless all have gone
        ids, gone = (held, len(held) < len(self._node_rel)) if held else (ids, len(ids) < len(self._node_rel))
        cr, cc = self.mean_position(ids, self._node_pos)
        mr, mc = self.mean_position(ids, self._node_rel) if gone else (0.0, 0.0)
        along = across = 0.0
        for c in ids:
            (r, k), (pr, pc) = self._node_rel[c], self._node_pos[c]
            r, k = r - mr, k - mc
            along += r * (pr - cr) + k * (pc - cc)
            across += r * (pc - cc) - k * (pr - cr)
        if fmath.hypot(along, across) < 0.5:   # [JUSTIFIED: one cell half a pitch off centre: below it no direction]
            self._facing = ordered
        else:
            self._facing = _turned((float(self.advance_dir), 0.0), fmath.atan2(across, along))
        mr, mc = _turned((mr, mc), _turn_between((float(self.advance_dir), 0.0), self._facing)) if gone else (0.0, 0.0)
        self._node_anchor = (cr - mr, cc - mc)

    def centroid(self):
        c = self.cells()
        if not c: return self.starting_position
        return (sum(r for r, x in c) / len(c), sum(x for r, x in c) / len(c))

    def want(self, dr, dc):
        """The whole unit asks to go `(dr, dc)` this tick, every cell by the same step. `resolve_toi_and_commit` settles it with every other wanted path, so a
        chase and a flight stop at a body in the way like any march, and two chasers on one runner do not carry it twice as far."""
        if not hasattr(self, '_node_pos'):
            return self.translate(dr, dc)
        self.want_cells(dict.fromkeys(self.cell_positions(), (dr, dc)))

    def want_cells(self, steps):
        """Each cell of `steps` (`{cell id: (dr, dc)}`) asks to go its own step this tick; one not named asks nothing."""
        self.halted_cells = set()
        self._node_pending_proposal = {cid: (r, c, r + steps[cid][0], c + steps[cid][1]) for cid, (r, c) in self.cell_positions().items() if cid in steps}

    def translate(self, dr, dc):
        """B20.09: the whole unit moved `(dr, dc)` as it stands, every cell by the same step, nothing else changed (its facing, its files, its troops and
        its stamina are the men's, wherever they stand): the one move a relief's exchange of lines makes. Node path: the live floats, the anchor and the
        last tick's positions with them (so the next tick reads no step). Grid path: the spawn lattice moved by the whole cells nearest the step."""
        if MB_NODE_COHESION and hasattr(self, '_node_pos'):
            self._node_anchor = (self._node_anchor[0] + dr, self._node_anchor[1] + dc)
            self._held_col += dc   # the column it holds goes with it
            self._node_pos = {cid: (r + dr, c + dc) for cid, (r, c) in self._node_pos.items()}
            self._node_prev_pos = {cid: (r + dr, c + dc) for cid, (r, c) in self._node_prev_pos.items()}
        else:
            self.starting_position = (self.starting_position[0] + round(dr), self.starting_position[1] + round(dc))

    def mean_position(self, cids, pos=None):
        """The mean live float position of the cells `cids` (ids) this atom holds, summed in the order given, or None when it holds none of
        them. `pos` is `cell_positions()` when the caller has it already."""
        pos = self.cell_positions() if pos is None else pos
        pts = [pos[c] for c in cids if c in pos]
        return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)) if pts else None

    def advance_cells(self, discipline, target_centroid, enemy_cells=None, enemy_cells_float=None, face_to=None):
        """
        enemy_cells: set of abs (r,c) positions of all enemy cells.
        enemy_cells_float: [Stage A, additive] truthy when the enemy has any true-float cell (B17: a bool; it was a list of (r,c,reach) triples) --
        see _node_advance's docstring. Ignored on the legacy (non-node) path below.
        Cap each cell's advance to bring it to adjacency (distance=1) but not past the nearest enemy cell.
        Prevents over-run that produces paradoxical angles.
        [canonical: Jordan design — vector halt at first adjacency]
        """
        if MB_NODE_COHESION and hasattr(self, '_node_pos'):
            return self._node_advance(discipline, target_centroid, enemy_cells, enemy_cells_float, face_to)
        _stance = self.eff_stance   # read once: nothing in this method writes stance, instructions or _stance_explicit
        if _stance == "hold":
            for _cid in self.cell_last_speed:   # [ED-MB-0041 Tier-2] see _node_advance's hold branch
                self.cell_last_speed[_cid] = 0
            return
        # KITING (§13): a unit with the 'kite' instruction regulates its distance to stay in a
        # standoff band instead of closing to melee. Distance metric matches volley's
        # _atom_distance (Chebyshev, nearest cells) so "in band" == "can shoot" for a ranged kiter.
        # INERT without the 'kite' instruction -> byte-exact for every existing scenario.
        #
        # [movement audit gate 2, ED-MB-0001, Jordan-ruled 2026-07-02: "Kite is a behaviour of
        # attacking an opponent then fleeing upon countering, which means that it is BEST done
        # with ranged weapons like a bow but can still be executed by cavalry with spears/lances."]
        # No longer gated on unit_type=='ranged' -- kite is weapon-independent steering; ONLY
        # volley fire itself (a separate gate, orchestration.volley_phase) requires a ranged
        # weapon. The "far" edge of the band still uses the arm's greatest volley range for a ranged kiter
        # (unchanged, exact prior behaviour), but for a melee kiter (a lance/spear cavalry
        # executing a hit-and-run) a volley range would be meaningless -- reuses the already-
        # grounded PP-290 reach_for(troop_type) primitive instead (troop_types.registry) rather
        # than inventing a new melee-standoff magnitude: hover just past where its own weapon
        # can no longer threaten, not a volley-specific distance. NOTE: this block is unreachable on the default
        # node/field path (the early return above fires first); it runs only when MB_NODE_COHESION is off.
        kite_mode = None
        if MB_KITE_ENABLED and 'kite' in self.instructions and enemy_cells:
            far_bound = volley_range(self.troop_type, self.in_hand)[1] if self.unit_type == 'ranged' else reach_for(self.troop_type, self.in_hand)
            mine = self.cells()
            if mine:
                d = min((fmath.hypot(mr - er, mc - ec) if FIELD_MOVEMENT else max(abs(mr - er), abs(mc - ec))) for (mr, mc) in mine for (er, ec) in enemy_cells)  # [migration S2] Euclidean on the field (byte-exact OFF)
                if d < MB_KITE_STANDOFF: kite_mode = 'away'    # too close -> open the gap (retreat vector)
                elif d > far_bound:      kite_mode = 'toward'  # out of range -> close into the band
                else:                    return                # in band -> hold position, keep volleying
        # Snapshot offsets and facings before advance, used to revert any cell whose new position would collide
        # with another cell of this subunit (and the discipline check passes — formation held).
        # [canonical: Jordan design 2026-05-12 — discipline-gated formation hold]
        self._prev_offsets = dict(self.cell_offsets)
        self._prev_offsets_c = dict(self.cell_offsets_c)
        self._prev_facings = dict(self.cell_facing_vec)
        # v13: reset per-turn movement tracker
        self._moved_this_turn = set()
        op = _oriented(self)
        disc_mult = 1.0 if discipline >= 5 else (0.7 if discipline >= 3 else 0.4)  # [canonical: mass_battle_v30.md §A.4 — Discipline degradation tiers]
        stance_mod = STANCE_SPEED_MOD[_stance]
        all_speeds = [cell_speed(self.shape, self.tier, r, c) for r, c, _, _ in op]
        nonzero_speeds = [s for s in all_speeds if s > 0]
        min_speed = min(nonzero_speeds) if nonzero_speeds else 0
        for orig_r, orig_c, or_r, or_c in op:
            if (orig_r, orig_c) in self.halted_cells:
                # [ED-MB-0041 Tier-2] Momentum is an impulse here too -- see _node_advance's halted branch.
                self.cell_last_speed[(orig_r, orig_c)] = 0
                continue
            base_speed = cell_speed(self.shape, self.tier, orig_r, orig_c)
            if base_speed == 0: continue
            if FIELD_MOVEMENT:
                # [field-movement, default OFF — movement-substrate review 06, finding 2] CONTINUOUS speed:
                # accumulate the fractional discipline-scaled velocity and step by its whole part, carrying
                # the remainder, so a degraded body advances at its TRUE average rate instead of flooring to
                # 0 every turn (floor(1*0.7)=0 freezes a slow degraded unit). Integer positions are
                # preserved; only the per-turn step TIMING changes. The cavalry multiplier scales the float
                # velocity (not a re-floored integer). ON path is a recorded behaviour change (own baseline).
                vel = base_speed * disc_mult
                if PER_CELL and is_mounted(self.troop_type):
                    vel *= MB_CAVALRY_SPEED_MULT
                acc = self._speed_accum.get((orig_r, orig_c), 0.0) + vel
                whole = math.floor(acc)
                self._speed_accum[(orig_r, orig_c)] = acc - whole
                actual_speed = max(0, int(whole) + stance_mod)
            else:
                actual_speed = max(0, math.floor(base_speed * disc_mult) + stance_mod)
                if PER_CELL and is_mounted(self.troop_type) and actual_speed > 0:
                    # Increment 4-followup: cavalry velocity primitive — cavalry closes faster, producing the
                    # momentum differential that triggers the depth-absorbed charge (Incr5). [ASSUMPTION:
                    # cavalry speed x2 — basis: shock cavalry close far faster than infantry. Class-B, vetoable.]
                    actual_speed = int(math.floor(actual_speed * MB_CAVALRY_SPEED_MULT))
            if actual_speed == 0: continue
            if TIP_SUPPORT_ENABLED and base_speed > min_speed:
                current_offset = self.cell_offsets.get((orig_r, orig_c), 0)
                slow_offsets = [
                    self.cell_offsets.get((r2, c2), 0)
                    for r2, c2, _, _ in op
                    if cell_speed(self.shape, self.tier, r2, c2) == min_speed
                ]
                if slow_offsets and current_offset >= min(slow_offsets) + TIP_SUPPORT_GAP:
                    continue
            my_r = (self.starting_position[0] + or_r
                    + self.cell_offsets.get((orig_r, orig_c), 0) * self.advance_dir)
            my_c = (self.starting_position[1] + or_c
                    + self.cell_offsets_c.get((orig_r, orig_c), 0))
            # Column-local targeting — each cell maintains its starting column
            # and steers toward the enemy at that column-level. Bottom-up: historical
            # infantry maintained their assigned file in the formation. Lateral drift
            # only happens via deliberate maneuver, not engagement attraction.
            #
            # Effect: GappedLine blocks don't converge (gap stays open). Horseshoe
            # wings don't drift inward (wide footprint preserved). Wedge naturally
            # leads with tip because wedge cells are already at different columns.
            # [canonical: Jordan design 2026-05-12 — bottom-up column-local targeting]
            cell_target = None
            if target_centroid:
                my_starting_col = self.starting_position[1] + or_c
                cell_target = (target_centroid[0], my_starting_col)
                # ENVELOPMENT WHEEL (Jordan 2026-05-31): an OVERHANG cell — one with no enemy in its
                # file (beyond the enemy frontage) — wheels toward the nearest enemy cell (the flank)
                # instead of holding its column. Lateral movement -> the facing vector (set below at
                # cell_facing_vec) rotates inward -> the octagon angle reads the enemy's flank/rear.
                # "the front of the cell should be the same as its vector." Gated; toggle-off untouched.
                if PER_CELL and MB_WHEEL and enemy_cells:
                    e_cols = [ec for (_er, ec) in enemy_cells]
                    emin, emax = min(e_cols), max(e_cols)
                    # overhang = my column lies BEYOND the enemy's frontage span (past either flank)
                    if my_c < emin or my_c > emax:
                        cell_target = min(enemy_cells,
                                          key=lambda e: (e[0] - my_r) ** 2 + (e[1] - my_c) ** 2)
                # ENVELOP MANEUVER (build C): a subunit carrying the 'envelop' instruction paths AROUND the
                # enemy's flank into its REAR -- two phase. Phase 1 (not yet past the enemy's depth): steer to a
                # point wide of the nearer flank and beyond the enemy's far row edge (go around, not into the
                # front). Phase 2 (past the enemy's depth): turn in to the nearest enemy cell, which is now a
                # REAR cell -> the facing vector reads RED. Reuses the 2D cell_target steering; gated by the
                # 'envelop' instruction -> INERT for every existing scenario (no such instruction) -> byte-exact.
                # [canonical: Cannae 216 BC double-envelopment; Khalid at Walaja; A.8 Envelopment -- the wrap to the rear.]
                if PER_CELL and MB_ENVELOP_PATH and 'envelop' in self.instructions and enemy_cells:
                    _er_rows = [er for (er, _ec) in enemy_cells]
                    _ec_cols = [ec for (_er, ec) in enemy_cells]
                    _emin_r, _emax_r = min(_er_rows), max(_er_rows)
                    _emin_c, _emax_c = min(_ec_cols), max(_ec_cols)
                    _cen_c = (_emin_c + _emax_c) / 2.0
                    _ew = (_emax_c - _emin_c) + 2          # clearance >= enemy frontage so the pass stays out of contact range
                    _wide = (_emin_c - _ew) if my_c < _cen_c else (_emax_c + _ew)
                    if self.advance_dir < 0:
                        _past = my_r < _emin_r
                        _rear_r = _emin_r - 2
                    else:
                        _past = my_r > _emax_r
                        _rear_r = _emax_r + 2
                    if not _past:
                        cell_target = (_rear_r, _wide)            # phase 1: around the flank, past the depth
                    else:
                        cell_target = min(enemy_cells,            # phase 2: turn in to the (now rear) cells
                                          key=lambda e: (e[0] - my_r) ** 2 + (e[1] - my_c) ** 2)
                # SWEEP MANEUVER (build E, lateral half): a subunit carrying the 'sweep' instruction marches
                # LATERALLY to the nearer enemy FLANK column, then drives in to engage there -- concentrating
                # force on a flank WITHOUT the full wrap-to-rear of 'envelop'. Distinct from envelop (rear) and
                # from the wheel (which only turns OVERHANG cells): sweep repositions the whole body sideways
                # first, then engages the flank frontally. Gated by the 'sweep' instruction -> INERT for every
                # existing scenario -> byte-exact.
                # [ASSUMPTION: 'sweep' = lateral flank-ward repositioning then frontal flank engagement -- basis:
                #  oblique order / flank march (Leuthen 1757; Epaminondas at Leuctra). The original E item named
                #  'sweep' without semantics; this is a grounded editorial reading. Class-B, Jordan-vetoable.]
                if PER_CELL and MB_SWEEP and 'sweep' in self.instructions and enemy_cells:
                    _swc = [ec for (_er, ec) in enemy_cells]
                    _swmin, _swmax = min(_swc), max(_swc)
                    _swcen = (_swmin + _swmax) / 2.0
                    # UNIT-level flank direction (from the subunit's deploy column, NOT the cell's) so the whole
                    # body shifts coherently to one flank -- per-cell choice would tear the unit toward both.
                    _swsign = -1 if self.starting_position[1] < _swcen else 1
                    _swgoal = _swmin if _swsign < 0 else _swmax
                    if (_swsign < 0 and my_c > _swgoal) or (_swsign > 0 and my_c < _swgoal):
                        cell_target = (my_r, my_c + _swsign * actual_speed)   # phase 1: shift laterally (uniform) toward the flank
                    else:
                        cell_target = min(enemy_cells,            # phase 2: at the flank -> drive in to engage
                                          key=lambda e: (e[0] - my_r) ** 2 + (e[1] - my_c) ** 2)
            if cell_target:
                dr = cell_target[0] - my_r
                dc = cell_target[1] - my_c
                if _stance == "retreat": dr, dc = -dr, -dc
                if kite_mode == 'away': dr, dc = -dr, -dc  # kiter opens the gap; 'toward' keeps dr,dc (closes in); 'hold' returned above
                abs_dr, abs_dc = abs(dr), abs(dc)
                total = abs_dr + abs_dc
                if total < 0.5: continue
                if FIELD_MOVEMENT:
                    # continuous heading: true-diagonal float step, no 8-direction snap (field baseline).
                    # NOTE: on a valid field-ON run FIELD_MOVEMENT ⇒ MB_NODE_COHESION, so advance_cells returns
                    # early to _node_advance and this legacy branch is not reached; kept guarded for OFF byte-exactness.
                    r_step = actual_speed * (dr / total)
                    c_step = actual_speed * (dc / total)
                else:
                    r_step = round(actual_speed * (abs_dr / total))
                    c_step = actual_speed - r_step
                    r_step *= (1 if dr > 0 else -1) if abs_dr > 0 else 0
                    c_step *= (1 if dc > 0 else -1) if abs_dc > 0 else 0
                # v11: proximity cap removed — over-run corrected post-movement
                self.cell_offsets[(orig_r, orig_c)] = \
                    self.cell_offsets.get((orig_r, orig_c), 0) + r_step * self.advance_dir
                self.cell_offsets_c[(orig_r, orig_c)] = \
                    self.cell_offsets_c.get((orig_r, orig_c), 0) + c_step
            else:
                self.cell_offsets[(orig_r, orig_c)] = \
                    self.cell_offsets.get((orig_r, orig_c), 0) + actual_speed
            # EDGE-CORNERING (§13 follow-up / dynamic-bounds): a cell cannot move off the battlefield.
            # Clamp the resulting absolute position to [0, BATTLEFIELD_SIZE) and back-solve the offset
            # so it does not accumulate past the edge (no hysteresis when the cell later moves back).
            # Inward-moving units never reach an edge -> byte-exact; a retreating kiter pinned at the
            # edge can be overtaken (the vs-cavalry / cornering counter; Patay/Arsuf).
            _abs_r = self.starting_position[0] + or_r + self.cell_offsets[(orig_r, orig_c)] * self.advance_dir
            _abs_c = self.starting_position[1] + or_c + self.cell_offsets_c.get((orig_r, orig_c), 0)
            _cl_r = min(BATTLEFIELD_SIZE - 1, max(0, _abs_r))
            _cl_c = min(BATTLEFIELD_SIZE - 1, max(0, _abs_c))
            if _cl_r != _abs_r:
                self.cell_offsets[(orig_r, orig_c)] = (_cl_r - self.starting_position[0] - or_r) * self.advance_dir
            if _cl_c != _abs_c:
                self.cell_offsets_c[(orig_r, orig_c)] = _cl_c - self.starting_position[1] - or_c
            # F-ii: record speed when cell actually moves
            self.cell_last_speed[(orig_r, orig_c)] = actual_speed
            # v11: record raw movement vector for octagon angle
            _desired = (r_step if cell_target else actual_speed * self.advance_dir,
                        c_step if cell_target else 0)
            # [DG-2 §2.3, Jordan-ruled "build it now" 2026-07-08] Same facing-lock as the node path's
            # equivalent block (see its comment) -- fires regardless of MB_FACING_MODEL. Default
            # `yielding=False` -> inert; this legacy grid path is otherwise the frozen byte-exact
            # oracle and untouched by this change unless a scenario explicitly sets `yielding`.
            if self.yield_active and self.target_atom is not None:
                _tc = self.target_atom.centroid()
                _desired = (_tc[0] - my_r, _tc[1] - my_c)
            elif MB_FACING_MODEL:
                # (a) attention: face the ENGAGED target if one is committed, else the movement vector
                if MB_FACING_ATTENTION and self.target_atom is not None:
                    _tc = self.target_atom.centroid()
                    _desired = (_tc[0] - my_r, _tc[1] - my_c)
                # (b) slew/commitment: rotate current facing toward _desired at a disc-gated rate (no instant snap)
                _cur = self.cell_facing_vec.get((orig_r, orig_c), (self.advance_dir, 0))
                self.cell_facing_vec[(orig_r, orig_c)] = _slew_facing(_cur, _desired, discipline)
            else:
                self.cell_facing_vec[(orig_r, orig_c)] = _desired
            # v13: mark cell as having moved this turn (for cross-side contention)
            self._moved_this_turn.add((orig_r, orig_c))

    def check_cell_breaks(self):
        """[ED-MB-0041 phase 2b] A cell breaks at ITS OWN casualty break-point — the missing symmetry.

        The BODY has gradual erosion PLUS a du Picq break-point of its own (`core/state.py::_break_of_losses`, 15-30%
        casualties); a cell with gradual erosion only would have to be destroyed TWICE OVER to break (MORALE_PHASE_CAP=3
        against a 6.0 pool), so the body would always break first, after the event the cells were supposed to precede.
        This gives the cell the same mechanism at its own scale: each cell draws one break-point in the same
        historical band and breaks when its own casualty fraction crosses it — men in a savaged corner give way at the
        same fraction of loss that makes a whole body give way, which is the du Picq claim in the first place.
        """
        if not self.cell_morale:
            return 0
        broke = 0
        for cid, start in self.cell_start_troops.items():
            if start <= 0 or self.cell_broken(cid):
                continue
            bp = self.cell_breakpoint.get(cid)
            if bp is None:
                # skew toward the CAP as the body's discipline rises: a steadier body's cells hold
                # longer before giving, mirroring _rout_resilience's treatment one scale up.
                _d = max(0.0, min(1.0, self.eff_discipline / 6.0))  # [canonical: mass_battle_v30.md §B.2 — Discipline 1-6]
                bp = self.break_point(f'cell|{cid[0]},{cid[1]}', _d)
                self.cell_breakpoint[cid] = bp
            lost = self.cell_felled.get(cid, 0.0) / start   # men FELLED, not men gone: a cell that passes men forward has not been cut down
            if lost >= bp:
                self.break_cell(cid)   # body-wide paths still go through erode_morale
                broke += 1
        return broke

    def break_point(self, of, resilience):
        """One break-point drawn in the [ROUT_ONSET_FRAC, ROUT_CAP_FRAC] casualty band, skewed toward its cap by `resilience` (0..1); `of` names what it is for."""
        return ROUT_ONSET_FRAC + (ROUT_CAP_FRAC - ROUT_ONSET_FRAC) * self.break_u(of) ** (1.0 / (0.5 + resilience))

    def standing_cells(self):
        """The cells with men in them that have not broken."""
        return [c for c, men in self.cell_troops.items() if men > 0 and not self.cell_broken(c)]

    def break_u(self, of):
        """The uniform behind one break-point of this unit (`of`: a cell, a column or the unit), on its own key, so it does not hang on which army is asked first."""
        army = self._unit
        who = '' if army is None else f"{getattr(army, '_bout', 0)}|{dice_name(army, self)}"
        return _draw.seeded(_draw.H2(rngsource.get().key, f"break|{who}|{of}")).random()

    def break_cell(self, cid):
        """The one owner of a cell's break: its morale goes below zero without touching its siblings -- the whole point of a LOCAL break.
        A casualty break-point (`check_cell_breaks`) and a failed stand roll (`orchestration.stand_cells`) both come here."""
        if self.cell_morale:
            self.cell_morale[cid] = min(self.cell_morale.get(cid, 0.0), -1.0)

    def cell_broken(self, cid):
        """[ED-MB-0041 phase 2] A cell whose morale has collapsed. Local break, not a whole-body rout.

        Rout has always been all-or-nothing at subunit scale, so a body fought as one lump until the
        whole lump went. Real formations come apart in PLACES — a corner gives, the gap spreads. This is
        the predicate that makes a place able to give.
        """
        return bool(self.cell_morale) and self.cell_morale.get(cid, 1.0) <= 0.0

    def broken_cell_share(self):
        """Fraction of this subunit's LIVE troops standing in COLUMNS that are gone: files with no steady cell left.

        A column with one steady cell is still held, whatever has given way ahead of or behind it (decision A, question 8).
        Weighted by troops, for the same reason the morale aggregate is.
        """
        if not self.cell_morale:
            return 0.0
        files = {}
        for cid, men in self.cell_troops.items():
            if men > 0:
                held = files.setdefault(cid[1], [0.0, False])
                held[0] += men
                held[1] = held[1] or not self.cell_broken(cid)
        tot = sum(men for men, _held in files.values())
        if tot <= 0:
            return 0.0
        return sum(men for men, held in files.values() if not held) / tot

    def wall_carried(self, cells):
        """WHETHER THE WALL IS CARRIED WHERE `cells` OF THIS UNIT STAND: the unit has broken, or their own file (a cell across, six metres) or one next to it has no steady man left. Those who storm it there are over
        and in among its men: no cover for them, both hands for the others (`contact_draw._side_rolls`). Everywhere else along it the wall is still a wall. [ASSUMPTION; Jordan to correct: a gap serves the file beside it and no
        further; revert: False, and a wall covers its men to the end of the battle]"""
        if self.routed:
            return True
        gone = {c[1] for c, men in self.cell_start_troops.items() if men > 0} - {c[1] for c in self.standing_cells()}
        return any(c[1] + d in gone for c in cells for d in (-1, 0, 1))

    def behind_wall(self, foe, cells):
        """Whether `cells` of this unit stand on a wall that still holds against `foe`, who is storming it. Whoever comes up it comes up before the man there: nobody takes him in the flank or the rear
        [canonical: mass_battle_v30.md §A.9 ENVIRONMENTAL MODIFIERS -- "Walls / fortifications | ... no flanking"]."""
        return getattr(foe._unit, 'climbing', False) and not self.wall_carried(cells)

    def unit_gone(self):
        """A unit is gone when it has no men left, or all its columns are (no cell with men still stands)."""
        if self.troop_total() <= 0:
            return True
        return bool(self.cell_morale) and not self.standing_cells()

    def get_cell_facing(self, orig_r, orig_c):
        """Return the facing vector for a cell. Defaults to advance_dir if never moved."""
        # (d) rout facing: a routed body faces AWAY from the enemy (fleeing) -> rear penalties land.
        fv = self.cell_heading((orig_r, orig_c))
        if MB_FACING_MODEL and MB_FACING_ROUT and getattr(self, 'routed', False):
            return (-fv[0], -fv[1])
        return fv

    def turn_rate(self, step):
        """The most a unit turns in a tick, in radians: its outermost man walks no further than `step`, and men walking straight to their new places
        come no nearer one another on the way than men of one unit may (`_SAME_UNIT_SLACK`)."""
        if len(self._node_rel) <= 1:
            return math.pi
        return min(step / max(fmath.hypot(*rel) for rel in self._node_rel.values()), 2.0 * math.acos(1.0 - _SAME_UNIT_SLACK))

    def cell_heading(self, cid):
        """The way a cell looks: its unit's front turned by the cell's own angle off it (field path); the grid arm keeps its movement vector."""
        if not hasattr(self, '_node_pos'):
            return self.cell_facing_vec.get(cid, (self.advance_dir, 0))
        return _turned(self.front(), self.cell_turn.get(cid, 0.0))


class _ToiCell:
    """[TOI refactor] One cell's path for one tick's resolve: where it stands and where it wants to be."""
    __slots__ = ('atom', 'cid', 'sr', 'sc', 'pr', 'pc', 'movable')

    def __init__(self, atom, cid, sr, sc, pr, pc, movable):
        self.atom = atom; self.cid = cid
        self.sr = sr; self.sc = sc; self.pr = pr; self.pc = pc
        self.movable = movable


# Float tolerance on a distance between body centres. Two bodies one pitch apart are TANGENT, and the last ulp of
# a position must not read as overlap; it is not a game magnitude and no body is allowed closer than this.
_BODY_TOL = 1e-9  # [canonical: epsilon: float magnitude guard]
_SEPARATE_PASSES = 400  # [CALIBRATED-DEBT: bound on the push-apart passes of the opening pass, where every body can move. Measured on the byte-exact battery it settles in 11 passes at the median and 38 at the worst, so the bound is a guard, not a cost]
_SEPARATE_ROUNDS = 6  # [CALIBRATED-DEBT: how many times the opening pass rebuilds its candidate pairs after a push carries a cell toward bodies it was not near]


def _pairs_within(pos, radius):
    """Every index pair (i, j), i < j, whose points are closer than `radius`, in the order a double loop over i then j
    would give them, found through a spatial hash so the cost follows the number of neighbours, not n squared.
    Deterministic: buckets are visited by index and the result is sorted."""
    cell = max(radius, _BODY_TOL)
    grid = {}
    for k, p in enumerate(pos):
        grid.setdefault((math.floor(p[0] / cell), math.floor(p[1] / cell)), []).append(k)
    out = []
    r2 = radius * radius
    for k, p in enumerate(pos):
        kr, kc = math.floor(p[0] / cell), math.floor(p[1] / cell)
        for gr in (kr - 1, kr, kr + 1):
            for gc in (kc - 1, kc, kc + 1):
                for j in grid.get((gr, gc), ()):
                    if j > k and (p[0] - pos[j][0]) ** 2 + (p[1] - pos[j][1]) ** 2 < r2:
                        out.append((k, j))
    out.sort()
    return out


def _apart(apart, i, j):
    """The direction to push i from j when their centres coincide: from j's position in `apart` to i's (where the two stood before
    the move that put them on one point, so each goes back to its own side of the other), else +row. A fixed direction alone sends
    one army's follower back behind its halted leader and the mirror army's follower forward through it (a seat bias)."""
    if apart is not None:
        dr, dc = apart[i][0] - apart[j][0], apart[i][1] - apart[j][1]
        d = fmath.hypot(dr, dc)
        if d > _BODY_TOL:
            return dr / d, dc / d
    return 1.0, 0.0


def _relax_bodies(pos, near, moving, passes, apart=None):
    """Push interpenetrating body pairs apart along the line of their centres, in place, Gauss-Seidel. `near` is a
    list of (i, j, floor): the smallest centre distance allowed for that pair. The whole push goes to the cell that is
    moving if the other is static, half each if both move. Returns True once no pair is closer than its floor (less
    _BODY_TOL), False if `passes` ran out first. Deterministic, no RNG, and independent of the order of `pos`: pairs
    are examined in an order read off where the two cells stand, never off their indices, so no answer depends on which
    army is listed first, except for two cells standing on one point (equal places keep index order). A cell's place is (how far from the middle of all the cells, down and across; then its own
    point). This says nothing about which half of the field wins: a pair and its mirror image are not examined together. Compares squared distances and
    takes a square root only for a pair it pushes.

    `apart`, if given, is each cell's position before the move (`_apart`): two cells on one point are pushed back to the sides
    they came from."""
    mid_r = math.fsum(p[0] for p in pos) / (len(pos) or 1)
    mid_c = math.fsum(p[1] for p in pos) / (len(pos) or 1)
    place = [(abs(p[0] - mid_r), abs(p[1] - mid_c), p[0], p[1]) for p in pos]
    near = [(j, i, floor) if place[j] < place[i] else (i, j, floor) for i, j, floor in near]
    near.sort(key=lambda t: (place[t[0]], place[t[1]]))

    def share(i, j):
        if moving[i] and not moving[j]:
            return 1.0
        if not (moving[i] and moving[j]):
            return 0.0
        return 0.5

    pairs = [(i, j, floor, (floor - _BODY_TOL) ** 2, share(i, j)) for i, j, floor in near]
    for _ in range(passes):
        pushed = False
        for i, j, floor, lo2, share_i in pairs:
            pi, pj = pos[i], pos[j]
            dr, dc = pi[0] - pj[0], pi[1] - pj[1]
            d2 = dr * dr + dc * dc
            if d2 >= lo2:
                continue
            dist = math.sqrt(d2)
            ur, uc = (dr / dist, dc / dist) if dist > _BODY_TOL else _apart(apart, i, j)
            gap = floor - dist
            share_j = 1.0 - share_i
            pi[0] += ur * gap * share_i; pi[1] += uc * gap * share_i
            pj[0] -= ur * gap * share_j; pj[1] -= uc * gap * share_j
            pushed = True
        if not pushed:
            return True
    return False


_SAME_UNIT_SLACK = 0.1   # [canonical: registers/editorial_ledger_mb.jsonl ED-MB-0190 (2)] a block that wheels draws its own neighbours a hair closer on straight paths; they are not collisions


_CHANGES_OF_STEP = 12   # [JUSTIFIED: a bound on the work of a tick, fitted to nothing: a man whose friends have changed his step this often in one tick is hemmed in, and stands]
_CLOSING = 1e-6   # [JUSTIFIED: a float guard: two men closing by less than this in a tick are walking together, not into each other]


def _slips(a, b):
    """Whether the men of `a` and `b`, two units of one side, pass between each other: one of the two is running away."""
    return a is not b and a._unit is b._unit and (a.routed or b.routed)


def _meet(cells_a, cells_b):
    """From every wanted path together: each cell travels until its own first collision, settled in order of TIME alone. Two enemies that
    meet both stop (a contact). Two friends who shoulder together, each walking into the other, lose the part of their step that goes into each other and keep the rest (hemmed in by two at once, they stop); where only one
    walks into the other he keeps his own path at the pace the other leaves him, and waits where the other stands. One whose step has been changed `_CHANGES_OF_STEP` times in the tick stands. A cell stopped stays stopped for the tick, and is then
    an obstacle to whoever is still walking (the chain). A man of a broken unit gives way to friends (v19 part 11, GROUND): he slips back between the files of his own side's other units, and neither stops the other;
    until he did, a few of them caught between the enemy and their own second line held it where it stood for the rest of the battle. All collisions of one instant are judged on the velocities before that instant."""
    cells = cells_a + cells_b
    n_a, D, eps = len(cells_a), 2.0 * CELL_RADIUS, 1e-7   # [canonical: epsilon: float guard on a time and a squared gap]
    s = [(e.sr, e.sc) for e in cells]
    v = [(e.pr - e.sr, e.pc - e.sc) if e.movable and e.cid not in e.atom.halted_cells else (0.0, 0.0) for e in cells]
    stop = [1.0] * len(cells)
    going = [w != (0.0, 0.0) for w in v]
    top = max((fmath.hypot(*w) for w in v), default=0.0)
    pairs = [(i, j, D - (_SAME_UNIT_SLACK if cells[i].atom is cells[j].atom else 0.0), (i < n_a) != (j < n_a))
             for i, j in _pairs_within(s, D + 2.0 * top + eps) if (going[i] or going[j]) and not _slips(cells[i].atom, cells[j].atom)]

    def at(k, t):
        t = min(t, stop[k])
        return s[k][0] + v[k][0] * t, s[k][1] + v[k][1] * t

    def vel(k):
        return v[k] if going[k] else (0.0, 0.0)

    def meets(i, j, d, now):
        (ar, ac), (br, bc), (vr, vc), (wr, wc) = at(i, now), at(j, now), vel(i), vel(j)
        dr, dc, ur, uc = ar - br, ac - bc, vr - wr, vc - wc
        close, gap = dr * ur + dc * uc, dr * dr + dc * dc - d * d
        if close >= -_CLOSING:
            return None
        if gap <= eps:
            return now
        a = ur * ur + uc * uc
        disc = close * close - a * gap
        if disc < 0:
            return None
        when = now + (-close - math.sqrt(disc)) / a
        return when if when <= 1.0 else None

    due = [meets(i, j, d, 0.0) for i, j, d, _e in pairs]
    of, changed = {}, {}
    for k, (i, j, _d, _e) in enumerate(pairs):
        of.setdefault(i, []).append(k)
        of.setdefault(j, []).append(k)
    while True:
        now = min((x for x in due if x is not None), default=None)
        if now is None:
            break
        halt, slow, aside, shoulders, seen = set(), {}, {}, {}, []
        for k, x in enumerate(due):
            if x is None or x > now + eps:
                continue
            seen.append(k)
            i, j, _d, enemy = pairs[k]
            (ar, ac), (br, bc), (vr, vc), (wr, wc) = at(i, now), at(j, now), vel(i), vel(j)
            nr, nc = br - ar, bc - ac
            p, q = vr * nr + vc * nc, -(wr * nr + wc * nc)   # how fast each walks toward the other
            both = not enemy and p > 1e-10 and q > 1e-10
            for k, mine, his, sign in ((i, p, q, 1.0), (j, q, p, -1.0)):
                if going[k] and (enemy or mine > 1e-10):
                    if changed.get(k, 0) >= _CHANGES_OF_STEP:
                        halt.add(k)
                    elif both:
                        shoulders.setdefault(k, []).append((mine, sign * nr, sign * nc))
                    elif enemy or his > -1e-10:
                        halt.add(k)
                    else:
                        slow[k] = min(slow.get(k, 1.0), -his / mine)
        for k, met in shoulders.items():   # of several at one instant the one he walks into fastest; the rest are judged again on the step that leaves him. Two alike hem him in
            mine, nr, nc = max(met)
            if sum(m >= mine - 1e-9 for m, _r, _c in met) > 1:   # [canonical: epsilon: float guard on two equal speeds]
                halt.add(k)
            else:
                f = mine / (nr * nr + nc * nc)
                aside[k] = (v[k][0] - f * nr, v[k][1] - f * nc)
        for k, w in aside.items():
            here = at(k, now)
            v[k] = w
            s[k] = (here[0] - w[0] * now, here[1] - w[1] * now)
        for k, f in slow.items():
            s[k], v[k] = tuple(x - f * w * now for x, w in zip(at(k, now), v[k])), (f * v[k][0], f * v[k][1])
        for k in slow.keys() | aside.keys():
            changed[k] = changed.get(k, 0) + 1
        for k in halt:
            stop[k], going[k] = now, False
        for k in {m for h in halt | set(slow) | set(aside) for m in of[h]} | set(seen):
            i, j, d, _e = pairs[k]
            due[k] = meets(i, j, d, now) if (halt or slow or aside) and (going[i] or going[j]) else None
    return {id(e): at(k, 1.0) for k, e in enumerate(cells)}


def separate_all_bodies(unit_a, unit_b):
    """No two bodies interpenetrate where an army is deployed, a bout opens or a unit has just been re-laid in another shape (inside a tick `_meet` stops them at the touch). Takes every body of both
    sides, pushes any pair closer than one pitch apart along the line of its centres (_relax_bodies) and writes the cells it moved back. Only on the field path (FIELD_MOVEMENT and MB_NODE_COHESION); it moves nothing that is
    already clear, so a tick that overlaps nowhere is untouched. Returns the number of cells it moved."""
    if not (FIELD_MOVEMENT and MB_NODE_COHESION):
        return 0
    items = []
    for u in (unit_a, unit_b):
        for atom in u.units:
            if not hasattr(atom, '_node_pos') or not atom.present:   # a unit with no men left is no body
                continue
            ids = [(o_r, o_c) for o_r, o_c, _x, _y in _oriented(atom)]
            for cid, (r, c) in zip(ids, atom.cells_float()):
                items.append((atom, cid, [float(r), float(c)]))
    pos = [it[2] for it in items]
    before = [list(p) for p in pos]
    came_from = [atom._node_prev_pos.get(cid, p) for (atom, cid, _p), p in zip(items, before)]   # `_apart`: where each stood before this tick's move
    D = 2.0 * CELL_RADIUS
    # A unit that holds its ground is not pushed off it while the other body can give: everything else moves first, and
    # only what that leaves overlapping moves every body.
    firm = [atom.eff_stance != 'hold' for atom, _cid, _p in items]
    for mv in ((firm,) if all(firm) else (firm, [True] * len(pos))):   # no unit holding: one pass, over every body
        for _ in range(_SEPARATE_ROUNDS):
            # Every pair within two pitches is a candidate, not only the pairs overlapping now: pushing one body
            # apart carries it toward its other neighbours, and the pairs are rebuilt each round for the same reason.
            near = [(i, j, D - _BODY_TOL) for i, j in _pairs_within(pos, 2.0 * D) if (mv[i] or mv[j]) and not _slips(items[i][0], items[j][0])]
            if not any(fmath.hypot(pos[i][0] - pos[j][0], pos[i][1] - pos[j][1]) < f - _BODY_TOL for i, j, f in near):
                break
            _relax_bodies(pos, near, mv, _SEPARATE_PASSES, apart=came_from)
    moved = 0
    for (atom, cid, p), b in zip(items, before):
        if p[0] != b[0] or p[1] != b[1]:
            atom._node_pos[cid] = (min(BATTLEFIELD_SIZE - 1, max(0, p[0])), min(BATTLEFIELD_SIZE - 1, max(0, p[1])))
            moved += 1
    return moved


_FACE_BALANCE_TOL = 0.1  # [canonical: ED-MB-0081 -- an ASSUMPTION of this module, not canon; Jordan to correct: aggressors whose centroid lies within a tenth of a pitch of the cell are balanced (one each side), so it holds its facing]


def turn_to_face_aggressors(unit_a, unit_b):
    """Per-cell facing under attack. Every cell with enemy cells within OCTAGON_LOCAL_REACH (the same local set the
    octagon zone is judged against) turns toward the centroid of those cells, at most `Unit.turn_rate`
    per tick (a man gone round the end of the enemy turns as a lone man does, at once). A cell caught between enemies on opposite sides has a centroid on top of itself and keeps its facing; a
    cell whose aggressors lie in its rear blind arc does not see them and does not turn (MB_FACING_FOV_GATE, the same
    arc `_octagon_cell_mods` uses). Routed bodies are left alone (MB_FACING_ROUT owns theirs). It writes
    cell_turn, each man's angle off his unit's front, for held cells and `hold` stances too, which `_node_advance` never reaches: a cell in contact is
    halted, and a body on hold returns before it commits anything. Run once at the end of a tick, so the damage step
    reads the facing the cell had turned to by the tick before. Only on the field path. Returns the number turned."""
    if not (FIELD_MOVEMENT and MB_NODE_COHESION and MB_FACING_MODEL and MB_FACING_ATTENTION):
        return 0
    items = []
    for side, u in ((0, unit_a), (1, unit_b)):
        for atom in u.units:
            if not hasattr(atom, '_node_pos') or getattr(atom, 'routed', False) or not atom.present:
                continue
            ids = [(o_r, o_c) for o_r, o_c, _x, _y in _oriented(atom)]
            for cid, (r, c) in zip(ids, atom.cells_float()):
                items.append((atom, cid, side, (float(r), float(c))))
    pos = [it[3] for it in items]
    near = {}
    for i, j in _pairs_within(pos, OCTAGON_LOCAL_REACH + TIE):   # a tie at the reach is near, wherever the field lies
        if items[i][2] != items[j][2]:
            near.setdefault(i, []).append(j)
            near.setdefault(j, []).append(i)
    # every man reads the others as the tick left them: `leaders`, the men of his unit who have turned off its front; `rate`, his unit's most a tick
    turned, leaders, rate = 0, {}, {}
    for atom in {id(it[0]): it[0] for it in items}.values():
        leaders[id(atom)] = [(_turned(atom.front(), turn), atom._node_pos[q], turn) for q, turn in atom.cell_turn.items()
                             if abs(turn) > math.pi / 4 and q in atom._node_pos and atom.cell_troops.get(q, 0.0) > 0]
        rate[id(atom)] = atom.turn_rate(carry_factors_of(atom.troop_type, atom.in_hand)[1] * march_pace(atom))
    for i, (atom, cid, _side, p) in enumerate(items):
        want, js, walks = 0.0, near.get(i), cid in atom._astray          # nobody near: back to the unit's front
        cur = atom.cell_turn.get(cid, 0.0)
        look = atom.cell_heading(cid)
        if js:
            dr = sum(pos[j][0] for j in js) / len(js) - p[0]
            dc = sum(pos[j][1] for j in js) / len(js) - p[1]
            if fmath.hypot(dr, dc) < _FACE_BALANCE_TOL:
                continue
            if MB_FACING_FOV_GATE and not walks and math.degrees(abs(_turn_between(look, (dr, dc)))) > FOV_HALF_DEG:   # he who went round for him knows he is there
                continue
            want = _turn_between(atom.front(), (dr, dc))
        elif walks:                          # gone round the enemy's end: he looks where he goes
            (wr, wc) = atom._node_prev_pos.get(cid, p)
            want = _turn_between(atom.front(), (p[0] - wr, p[1] - wc)) if math.dist((wr, wc), p) > TIE else cur
        else:                                # behind a man who has turned off the front: he turns after him, rank after rank
            for (fr, fc), (r, c), turn in leaders[id(atom)]:
                # [JUSTIFIED: geometry: the man next before him, one pitch ahead give or take half, aside by no more than half a man past his own]
                if 0.5 < (r - p[0]) * fr + (c - p[1]) * fc < 1.5 and abs((c - p[1]) * fr - (r - p[0]) * fc) < 0.75:
                    want = turn
        if want == cur:
            continue
        most = math.pi if walks else rate[id(atom)]
        by = _turn_between(look, _turned(atom.front(), want))
        atom.cell_turn[cid] = _turn_between(atom.front(), _turned(look, max(-most, min(most, by))))
        turned += 1
    return turned


def resolve_toi_and_commit(all_atoms_a, all_atoms_b):
    """[TOI refactor] Cross-side time-of-impact resolve + commit. Call once per tick with EVERY
    subunit of both sides (moving or not) -- an atom that called _node_advance this tick (FIELD_MOVEMENT
    + enemy_cells_float) has stashed a proposal on self._node_pending_proposal (its start and PROPOSED,
    uncapped, end-of-tick position for every non-halted cell); an atom that did NOT move this tick (no
    target yet, a reserve, gated by target_delay_ticks/target_condition) contributes its CURRENT true
    positions as static (start==proposed) obstacle entries instead -- it must still be respected as a
    physical body by the other side's moving cells (feeding the resolve only the "moving" subset would let an enemy
    pass into/through a not-yet-targeting friendly formation for a tick).

    Where each cell stops is `_meet`'s: every wanted path of both armies together, settled by the time of each collision.

    Halted cells (already in contact, frozen) are included in the position data so moving cells on
    either side correctly treat them as fixed obstacles, but never themselves receive a cap (they don't
    move regardless)."""
    def _flat(atoms):
        out = []
        for atom in atoms:
            prop = getattr(atom, '_node_pending_proposal', None)
            if prop:
                for cid, (sr, sc, pr, pc) in prop.items():
                    out.append(_ToiCell(atom, cid, sr, sc, pr, pc, movable=True))
            else:
                # Static this tick (no target yet / reserve / delayed) -- current true position is a
                # fixed obstacle for the other side; never capped or committed itself.
                ids = [(o_r, o_c) for o_r, o_c, _, _ in _oriented(atom)]
                for cid, (r, c) in zip(ids, atom.cells_float()):
                    out.append(_ToiCell(atom, cid, r, c, r, c, movable=False))
        return out

    cells_a = _flat(a for a in all_atoms_a if a.present)   # a unit with no men left is no body: it stops nobody
    cells_b = _flat(b for b in all_atoms_b if b.present)
    finals = _meet(cells_a, cells_b)
    for entries in (cells_a, cells_b):
        for e in entries:
            if not e.movable or e.cid in e.atom.halted_cells:
                continue
            final_r, final_c = finals[id(e)]
            e.atom._commit_cell_position(e.cid, final_r, final_c)
    for atom in list(all_atoms_a) + list(all_atoms_b):
        prop = getattr(atom, '_node_pending_proposal', None)
        if not prop:
            continue
        del atom._node_pending_proposal
    for atom in list(all_atoms_a) + list(all_atoms_b):   # both sides stand where they will fight: read every front off it
        if getattr(atom, '_node_pos', None):
            atom.settle_front(atom.__dict__.pop('_node_pending_front', atom.front()))

# ─── OFFICER ─────────────────────────────────────────────────────────────────
# [A3, ED-MB-0067 Part A / ED-MB-0073] ED-1090 (2026-07-02): "the ratified Command formula clamps to 1..7, so
# reaching [more than Command] commanded sub-units implies a future Command-exceeding mechanism (e.g.
# subordinate officers/lieutenancy)".
# An Officer holds its own span value, read the SAME way a commander's is (`link_span`, 27_MB_A section 6) --
# no second table for the same quantity one echelon down. C5 (ED-MB-0067 Part C, ruled 2026-09-25,
# "one ladder... including the new officer post") is why: an officer's own span-of-control follows
# the identical "max commanded = Command" rule as the general's, not the concept's separate
# '3 + Cmd' ladder.


def command_span(score):
    """[27A-2] The number of units one leader can keep in hand, 1 to 7, from his `command` skill score by one table: the score through
    `core.exchange.clamp_command` (the single owner of the 1-7 clamp); `None` is `COMMAND_DEFAULT`. SEED table: the score is the span. It lives
    here, beside its one reader, because `config` is read by `exchange` and may not read it back."""
    return clamp_command(COMMAND_DEFAULT if score is None else score)

def link_span(record, fallback):
    """The span value (an integer 1 to 7) of one command link: `command_span` of its `CommandRecord`'s score (27A-2's one
    table), or, with no record, the integer the army was built with, clamped (`COMMAND_DEFAULT` in every field the season builds).
    The one place a link's span is read: an `Officer`, an `Army` and `build_army`'s span check all ask it."""
    return command_span(record.score) if record is not None else clamp_command(fallback)


@dataclass
class Officer:
    """A subordinate commander, holding its own Cmd, fielded over one or more Units so a
    general's own span-of-control counts OFFICERS rather than every Unit directly (build_army's
    `officers=`/per-spec `'officer'` param does the counting; this class only holds the stat).

    command defaults to `COMMAND_DEFAULT` (the tier-3 baseline) -- the SAME default `build_army`'s own `command` parameter
    already uses for a general with no explicit stats; deliberately not a new "quality tier" table
    invented for this one post. `record` is the officer's `CommandRecord`: with one, `command` is its span value
    (`link_span`), whatever integer was given."""
    name: str
    command: int = COMMAND_DEFAULT
    record: Optional[object] = field(default=None, repr=False)

    def __post_init__(self):
        # ONE clamp and one table (`link_span`): the record's span, else the given integer clamped.
        self.command = link_span(self.record, self.command)


# ─── UNIT ────────────────────────────────────────────────────────────────────

@dataclass
class Army:
    name: str
    faction: str
    power: int
    command: int
    discipline: int
    discipline_start: int
    morale: int
    morale_start: int
    units: List[Unit]
    dr: int = 1
    h_per_size: int = 0
    size: int = 0
    size_max: int = 0
    hp: int = 0
    hp_max: int = 0
    routed: bool = False
    rallied: bool = False   # [B19.58] the field's routed side made its rally draw and rallied (`routed` cleared, `orchestration.rout_exits`); it is still the field's loser, and `massbattle` reads it
    disordered: bool = False
    # ED-MB-0022: Feigned Retreat (PP-256). `feigned` = this unit declared a Feigned Retreat and is
    # withdrawing to bait a pursuer (its "rout" is a ruse). `overextended` = a pursuer that failed the
    # PP-256 Discipline check while chasing a feigning enemy — its NEXT engagement pool is cut by
    # OVEREXTEND_PENALTY. Both are inert unless MB_FEIGNED_RETREAT is ON (default ON; see config.py).
    # [C4, ED-MB-0067 Part C / ED-MB-0071] Jordan ruled fog stands (no automatic "enemy routing"
    # reveal) with a roll for the observer to identify it: orchestration.py's feigned_retreat_recognized
    # (Command Ob 2) chained into feigned_retreat_check (Discipline Ob 1), both invoked from
    # resolve_feigned_retreat on the tick the bait turns (`battle_loop.run_battle`). `'feign_retreat'` in core/contact.py's check_orders
    # is the path that SETS this flag; the resolver clears it: declared once, settled once. See Order's own docstring below and _ORDER_SAFE_FIELDS' note.
    feigned: bool = False
    overextended: bool = False
    stance: str = "balanced"
    # G-11: Speed tier — determines pursuit capability.
    # [canonical: designs/provincial/mass_battle_v30.md L120 — "Slow / Standard / Fast"]
    # [ASSUMPTION: Cavalry/Knights Templar = Fast; Heavy Infantry = Slow; others = Standard
    #  — basis: L429 "Cavalry → Standard" in forest implies Fast default]
    speed: str = "Standard"  # "Slow" | "Standard" | "Fast"
    # [A6, ED-MB-0067 Part A] Army-level volley pool -- the inherited-else-own target every unseeded (volleys=None) Unit's eff_volleys reads.
    volleys: float = MB_VOLLEYS_START
    # [A4, ED-MB-0067 Part A -- squad-engagement synthesis, "go-codes"] Names added here (e.g.
    # `unit.fired_signals.add('advance')`, or an order's own 'fire_signal' behavior key -- see
    # check_orders) make every pending order on any of this Army's units whose trigger is
    # 'signal:NAME' eligible to fire -- within the SAME check_orders call if that subunit's own
    # turn through the per-subunit loop has not yet been taken this tick, otherwise the next call
    # (see check_orders' 'signal:' branch). Per-UNIT, not synchronized across the several
    # Units of one multi-unit side (the multi-unit loop's side_a/side_b are plain lists of Armies,
    # with no side-level container to hold shared state instead -- [ASSUMPTION: a go-code is scoped
    # to the Army it's issued on, not broadcast across a whole multi-unit side -- basis: no such
    # broadcast primitive exists today and the brief explicitly scoped this item to "the signal
    # trigger kind and the fired-signals bookkeeping", not messenger/relay, which is where a
    # cross-Army broadcast would naturally belong]). Default empty -> inert for any Army that never
    # has a signal added.
    fired_signals: Set[str] = field(default_factory=set)
    # [A3, ED-MB-0067 Part A / ED-MB-0073] The officers fielded over this Army's units (see
    # Officer, above, and build_army's `officers=` param). Bookkeeping only, recorded for
    # introspection/a future UI -- nothing at resolution time reads it. Default empty -> byte-exact
    # for every existing Army, which never sets it (matches `fired_signals`' own A4 precedent).
    officers: Tuple['Officer', ...] = ()
    # [MB-05, A7 terrain] The dice the battle's A.9 terrain row moves, battle-wide, in A.6's own two
    # currencies: `terrain_off_d` shifts THIS unit's offence; `terrain_def_d` is defence, which this
    # engine spends the way INTENT_DEFENSE_D does -- it blunts the ENEMY's offence against this unit.
    # Set once, before the battle, by `massbattle._run_and_grade` from `terrain.py`'s row constants;
    # read in `orchestration.resolve_engagements` (sigma head: x SIGMA_PER_D, legacy path: whole dice
    # on the pool). Default 0 -> inert, byte-exact for every Army no terrain row touches.
    terrain_off_d: float = 0.0
    terrain_def_d: float = 0.0
    # The most bouts this army's field may run to (`MassBattleInput.max_bouts`), set once before the first by
    # `massbattle._run_and_grade`; `Unit._route_speed_budget` reads it. 1 -> one engagement, what a bare `run_battle` is.
    max_bouts: int = 1
    # [B19.12, MBA §1.4] The army's cover: the factor on the duel rounds its front men fight a tick (`exposure_d`'s `cover_d`, read
    # by the contact draw, `core/contact_draw.py::resolve_melee_pair`). Set by `massbattle._run_and_grade` on a WALLS field from
    # `troops.yaml: contact.exposure.cover.walls`. 1.0 -> no cover.
    cover: float = 1.0
    # The army is storming a wall that still covers the men on it: each of its men has one hand for his weapon (`contact_draw.hand_and_weapon`) until the wall is carried where he storms it (`Unit.wall_carried`). Set by `massbattle._run_and_grade`.
    climbing: bool = False
    # The ground leaves no way round an army's end (`terrain.NO_WAY_ROUND`, or a standing wall): `Unit._round_the_end`.
    no_way_round: bool = False
    # [27A-3, B19.04] The army's commander as a typed record (`queries/inputs.py::CommandRecord`) and the NAME of the unit he
    # rides with (`commander_post`; None is the army's rear centre). Both None -> no record, which reads as it does today.
    commander: Optional[object] = field(default=None, repr=False)
    commander_post: Optional[str] = None
    # [27A-4, B19.05] The obedience draw's three input scalars (`MassBattleInput.pool_add`, `.pool_floor`, `.obey_task`), which
    # `massbattle.resolve_field` sets; 0 / 0 / 0.0 is the field as it was.
    obey_pool_add: int = 0
    obey_pool_floor: int = 0
    obey_task: float = 0.0

    def span(self, atom=None):
        """The span value (1 to 7) of the link that covers `atom`: its officer's, else the commander's (27_MB_A section 6), read from the
        record by `link_span`; with neither, the integer this army was built with. `atom` None is the commander's alone (an army-wide read)."""
        officer = getattr(atom, 'officer_record', None)
        return link_span(officer if officer is not None else self.commander, self.command)

    def __post_init__(self):
        total = sum(a.troop_count for a in self.units)
        self.size = max(1, total // TROOPS_PER_SIZE)
        self.size_max = self.size
        self.h_per_size = max(1, min(self.discipline, self.span()) + self.dr)
        # v19: HP = TroopCount = Size × BLOCK_SIZE. Bottom-up: damage = soldier casualties.
        # [canonical: derived_stats architecture — "TroopCount = Size × block_size"]
        self.hp_max = float(total)   # step 1: hp_max = actual troops = Sum(cell troops); emergent from cells
        self.hp = float(self.hp_max)
        self.ncells = sum(len(a.cells()) for a in self.units)  # step 3: cell count for all-fight per-cell density
        self.effective_size = float(self.size)  # v16: continuous, not floored
        # [A6, ED-MB-0067 Part A] The army-level volley pool resets to the starting count.
        self.volleys = MB_VOLLEYS_START
        for a in self.units:
            if a.stance == "balanced": a.stance = self.stance
            a._unit = self                     # stat-inheritance back-ref (per-subunit eff_* falls back here)
            # [ED-MB-0042] Seed any subunit that INHERITS its morale. This is the first moment that
            # value is knowable — the back-ref above is what makes `eff_morale` resolve to the parent's
            # scalar instead of the no-parent 0 — so it is the only correct place to seed an inheriting
            # subunit. Explicit-morale units already seeded in their own __post_init__; the
            # `not a.cell_morale` guard keeps this from re-seeding (and so from silently discarding
            # morale a subunit has already lost, if an Army is ever rebuilt around live units).
            if MB_CELL_MORALE and not a.cell_morale:
                a.seed_cell_morale()
        # Increment 1: per-column block grid (state only; resolution wires in at Increment 2).
        self.col_grid = build_column_grid(self) if PER_CELL else None

    def total_troops(self): return sum(a.troop_count for a in self.units)

    # Derived unit-level aggregates (Jordan directive): troop-weighted means of the
    # units' effective stats. For a homogeneous unit these equal the unit's own stat; for a mixed
    # unit they are the genuine composite. Combat reads PER-SUBUNIT (below); these are the unit view.
    def _agg(self, attr):
        tt = sum(a.troop_count for a in self.units)
        if tt <= 0: return getattr(self, attr.replace('eff_', ''), 0)
        return sum(getattr(a, attr) * a.troop_count for a in self.units) / tt
    def agg_discipline(self): return self._agg('eff_discipline')
    def agg_morale(self):     return self._agg('eff_morale')
    def agg_stamina(self):
        """Density-weighted mean stamina of EVERY live column block of the army (`_ColBlock.stamina`, the one ledger),
        on the 0..STAMINA_MAX scale; STAMINA_MAX when no block is alive. NOT the number the contact draw uses: `percell.column_stamina_share`
        averages the ENGAGED files only, so the two agree only when every column is engaged."""
        blocks = [b for b in (getattr(self, 'col_grid', None) or ()) if b.alive()]
        tot = sum(b.density for b in blocks)
        if tot <= 0: return STAMINA_MAX
        return sum(b.stamina * b.density for b in blocks) / tot

    def _broken_share(self):
        """Fraction of this army's STARTING men who stand in columns that are gone: all of a routed unit's, and of the rest
        the share in gone columns (`Unit.broken_cell_share`). Counted in men, so cutting the same men into more units does
        not change it.

        Weighted by `_start_troops` -- the per-BATTLE strength snapshot, re-based at each campaign engagement boundary by
        `systems/mass_battle/sim/multi.py::reset_morale_between_battles`. A live weight would let a collapsing army read as progressively more intact.
        """
        tot = sum((getattr(a, '_start_troops', 0) or a.troop_count) for a in self.units)
        if tot <= 0:
            return 1.0 if self.units else 0.0
        return sum((getattr(a, '_start_troops', 0) or a.troop_count) * (1.0 if a.routed else a.broken_cell_share())
                   for a in self.units) / tot

    def line_gone(self):
        """The army's line has given way: more of its men stand in gone columns than still stand, and it has no formed unit
        that has not yet fought, or a lull has gone by since the line went (an unused reserve holds it only that long). Once gone it stays gone."""
        if getattr(self, '_line_lost', False):
            return True
        gone = self._broken_share()
        if gone <= 1.0 - gone:
            self._gone_bout = None
            return False
        now = getattr(self, '_bout', 0)
        if getattr(self, '_gone_bout', None) is None:
            self._gone_bout = now
        fresh = any(not u.routed and not getattr(u, '_fought', False) and u.troop_total() > 0 for u in self.units)
        self._line_lost = not fresh or now > self._gone_bout
        return self._line_lost

    def derive_rout(self):
        # Army-level rout DERIVED from unit state: the army routs when its general is gone (Command<=0), when its line has
        # given way (`line_gone`), or when its troop-weighted aggregate morale reaches 0 (the canonical Morale-0 rout,
        # §A.4/§A.12, read as the composite). A routed army's units all rout (the whole body flees).
        if self.routed:
            return
        # [B19.54] With the stand draw on, a commander's removal is drawn unit by unit (`battle_loop.run_battle`), not an army-wide rout here.
        if (self.command <= 0 and STAND['arm'] != 'on') or self.line_gone() or self.agg_morale() <= 0:
            self.routed = True
            for a in self.units:
                a.routed = True
    def set_morale(self, value):
        """[ED-MB-0042 sweep] SINGLE OWNER of an ABSOLUTE morale write at UNIT scale.

        Writes the unit's own (inherited-default) pool, then pushes the value into every subunit that
        INHERITS it — because an inheriting subunit's cells hold their own copies, and `eff_morale` reads
        those cells, so writing only the unit pool leaves the body reporting its old morale forever.
        Own-morale units are deliberately untouched: they do not read this pool, exactly as before.

        Unseeded (the shipped default) this reduces to `unit.morale = value` — the subunit loop finds no
        cells to write and `Unit.set_morale` just assigns a scalar those units never consult.
        """
        self.morale = value
        for a in self.units:
            if a.morale is None and a.cell_morale:
                for cid in a.cell_morale:
                    a.cell_morale[cid] = float(value)

    def cascade_morale_hit(self, amount):
        # Army-wide morale hit (§A.12 inter-unit cascade / contagion / flank erosion): erode the unit's
        # inherited-default morale ONCE (covers every subunit that INHERITS it -> no double-count for a
        # homogeneous unit) AND each subunit that carries its OWN morale, by `amount`. Single-subunit /
        # homogeneous: exactly the old `unit.morale -= amount` (byte-exact). Mixed: own-morale units
        # are eroded too, so the cascade is felt per-subunit consistently with the rest of the model.
        # [ED-MB-0042 sweep] Routed through erode_morale, which owns the RELATIVE write and applies it across the
        # cells.
        self.morale -= amount
        for a in self.units:
            if a.morale is None and a.cell_morale:
                a.erode_morale(amount)       # inheriting: the unit pool it reads is cellular now
            elif a.morale is not None:
                a.erode_morale(amount)

    def recalc_size(self):
        # v19: effective_size = HP / BLOCK_SIZE (HP = TroopCount).
        # [canonical: derived_stats architecture — "Size = floor(TroopCount / block_size)"]
        self.effective_size = self.hp / BLOCK_SIZE if BLOCK_SIZE > 0 else 0.0
        self.size = max(0, math.floor(self.effective_size))
        if self.size == 0:
            self.routed = True
            for a in self.units:        # destruction routs the unit; mark units for per-subunit consumers
                a.routed = True

    def discipline_penalty(self):
        # SMOOTH (Jordan 2026-06-15 'fix discipline'): continuous linear penalty over the SAME range as the
        # old tiers' endpoints (discipline>=5 -> 0, discipline 1 -> -2) -- no step/cliff. disc<=0 -> disordered.
        if self.discipline <= 0: return -99  # [canonical: mass_battle_v30.md §A.4 — sentinel: Disc<=0 formation-disordered]
        return -max(0.0, min(2.0, (5.0 - self.discipline) * 0.5))

    def check_drift(self):
        # per-subunit formation drift: each subunit's OWN Discipline governs whether it can hold its
        # shape (consistent with the per-subunit Discipline model); single-subunit == unit -> byte-exact.
        # Returns whether any unit lost its shape.
        drifted = False
        for a in self.units:
            if a.present and not a.routed and a.eff_discipline < MIN_DISCIPLINE[a.shape] and a.shape != "Line":   # men in flight or gone hold no shape to lose
                a.shape, drifted = "Line", True
                a.taken = set()   # laid out afresh, every place manned
                new_ids = a.cell_ids()
                # [movement audit finding 1.5, ED-1096] The node-path position state (_node_pos/_node_rel, keyed by pattern
                # id) is re-keyed too: left holding the OLD shape's ids, cells()/_node_advance's per-cell lookups
                # (keyed by the NEW ids) would fall through to their (0.0,0.0)/anchor setdefaults and cells would teleport
                # to the battlefield corner or collapse onto the anchor. Only reachable when node state exists at all
                # (MB_NODE_COHESION); the legacy grid path has no _node_pos.
                # [ED-MB-0054 / B1c] The grid-path containers (`Unit.rekey_cells`): runs on BOTH paths — the node path's
                # position state is separately handled, but troops/morale/facing/halt/target live on both.
                a.rekey_cells(new_ids)
                if MB_NODE_COHESION and hasattr(a, '_node_pos'):
                    a._rekey_node_state(new_ids)
        return drifted

# ─── DICE ────────────────────────────────────────────────────────────────────



# ─── TARGETING ───────────────────────────────────────────────────────────────


def unit_conceded(unit):
    """CP-T04-03 (retreat in good order): True once EVERY subunit of the unit has either conceded (its `retreat_at` order
    fired: `Unit.conceded`, set by that order's behaviour dict alone) or routed, and at least one has conceded. Keyed on
    the order's own mark, not on the stance: a DG-2 fighting withdrawal (`yielding` + `stance: 'retreat'`, which "keeps
    FIGHTING", the entry leaving the `MB_YIELD_*` yield untouched) and an army's `fall_back_at` are never a concession, and
    an emergent `yielding` cannot hide one. It is read by `battle_loop.run_battle`'s stop test (the battle ends for it as a
    rout ends it) and by `massbattle._grade` (it cannot be graded the winner); the multi-turn loop (`systems/mass_battle/sim/multi.py`) does
    not read it (it ends a conceded turn a 'draw', and breaks only on `.routed`), a sim-path grading `_grade` does not
    share. It sets nothing, so a conceding side does not take rout's facing flip. A side no subunit of which has conceded
    is never conceded, so a battle in which no `retreat_at` order fired is exactly what it was."""
    subs = getattr(unit, 'units', ())
    return bool(subs) and all(a.routed or a.conceded for a in subs) and any(a.conceded for a in subs)

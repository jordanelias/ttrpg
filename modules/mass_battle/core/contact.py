"""modules.mass_battle.core.contact — targeting + contact detection (the contact-event layer).
Stage-1 behaviour-frozen extract from orchestration.py (assign_targets, resolve_cross_side_contention,
find_contacts, count_engagements_per_atom). Depends on geometry (_oriented/octagon/facing) + config +
math + duck-typed unit/atom methods, and on hierarchy.units for its flags and body helpers, read as
attributes of the module at call time (`_u.FIELD_MOVEMENT`), not copied; units imports nothing from
here, so there is no cycle. Re-imported by orchestration via
star-import so resolve_engagements/run_battle and every caller are unchanged.
[canonical: mass_battle_v30.md §A.7 manoeuvre/contact]"""
from engine.dice_engine import fmath
import modules.mass_battle.hierarchy.units as _u
from modules.mass_battle.config import *
from modules.mass_battle.geometry import *
from types import SimpleNamespace
from engine.dice_engine import draw as _draw
from engine.dice_engine.dice_engine import Degree, degree_from_net, degree_label      # the one degree ladder (A-5)
from modules.mass_battle.percell import column_stamina_share, file_keys, slot_of
from modules.mass_battle.resolution import trace_event, tracing_on   # the module's one trace call: a no-op outside a `tracing()` block
from engine.dice_engine.sigma_leverage import LEVEL_SIGMA, band_odds, net_boost, pool_of, roll_net_continuous  # the one sampler, its closed form, boost and pool rule (A-5, A-6)
from modules.mass_battle import rngsource

__all__ = ['command_roll', 'check_orders', 'give_order', 'obey_odds', 'chase_order', 'assign_targets', 'resolve_cross_side_contention', 'find_contacts', 'count_engagements_per_atom']


def _visible_enemy_cells(sub, enemy_cells):
    """[A2, ED-MB-0067 Part A -- squad-engagement synthesis, "Order conditions limited to what the
    unit can know"] Filter `enemy_cells` down to the ones `sub` can actually perceive: within its
    facing cone, angle-to-facing <= FOV_HALF_DEG (105 deg -- ALL of GREEN (<45) and YELLOW (45-90)
    PLUS 15 degrees of RED (90-105); NOT the GREEN+YELLOW boundary itself, which is 90 -- see
    geometry.octagon_angle's own zone cutoffs). Composed on geometry.octagon_angle
    for the angle itself (not a re-implementation of its cos/acos math). Facing falls back to
    (advance_dir, 0) when the sub-unit's node facing is unset, the same fallback find_contacts'
    head_a/head_b computation and _resolve_maneuver_goal's envelop-wheel both already use.

    The facing-cone check is conditioned on `MB_FACING_MODEL and MB_FACING_FOV_GATE` -- the SAME two flags
    orchestration.py's own FOV-blind-arc gate composes on, rather than a second, parallel, always-on perception
    check. With either flag off, every enemy cell counts as visible (MB_FACING_MODEL is the master switch for
    every facing-gated mechanic). Both default ON but MB_FACING_MODEL is pinned OFF in every golden-battery mode
    (tools/ci_golden_modes_check.py's FIELD_PINS), which is what makes this mechanism structurally inert there.

    There is no standalone sight-range distance (see config.py's note on MB_SIGHT_RANGE).

    Order conditions are the ONLY thing this filters -- assign_targets' own targeting (which enemy a
    sub-unit fights once contact is joined) is untouched; this is command/perception (what a
    standing order can react to), not combat-target selection."""
    if not enemy_cells:
        return enemy_cells
    # [movement-substrate review 06 — contact cluster precedent] Read at CALL TIME, not import-bound
    # -- same reasoning as find_contacts' own _u.FIELD_MOVEMENT reads in this file: a runtime flag
    # flip (e.g. validators.py) stays consistent.
    if not (_u.MB_FACING_MODEL and _u.MB_FACING_FOV_GATE):
        return enemy_cells
    facing = sub.front()
    my = sub.centroid()
    out = []
    for e in enemy_cells:
        _, angle_deg = octagon_angle(e, my, facing)
        if angle_deg <= FOV_HALF_DEG:
            out.append(e)
    return out


# ─── THE OBEDIENCE DRAW (27A-4) ──────────────────────────────────────────────────────────────────────────────
# Whether a fired order takes effect: at once, late, or not at all (27_MB_A section 4). Read at call time off `ORDER_OBEY` (config's
# one dict; `arm: off` is today's certainty). Every number there is a seed; the form is what is decided.

_OBEYED, _LATE, _NOT_CARRIED_OUT = 'obeyed', 'late', 'not carried out'
#: The record a side with no commander record is rolled on: `COMMAND_DEFAULT` as the score, no dice added, no levels (27A control).
_DEFAULT_ROLLER = SimpleNamespace(person='', score=COMMAND_DEFAULT, addends=0, levels=0.0, post=None, fed_by=())
_PSEUDO_FIELDS = ('fire_signal', 'feign_retreat', 'feign')    # order keys that are not a posture (see `check_orders`); `feign` is `feign_retreat`'s plain name (B20.09)


def _holds(sub, key, value):
    """True when `sub` is already in the posture `key: value` an order would set."""
    return (sub.eff_stance if key == 'stance' else getattr(sub, key, None)) == value


def _order_kind(order, sub):
    """The kind of an order, the key of `ORDER_OBEY['step']` (26_MASS_BATTLE_maneuver_orders section 1): `keep` (the posture it sets is the
    one the unit holds: nothing is asked), `restrain` (a signalled halt: `stance: hold` on a signal), `signal` (any other change
    on a signal) or `change`. A `recall` order does not exist here (B20), so `restrain` is reached by a signalled halt only. A lull action
    (`relieve`, `reform`, `commit`, B20.09) is a `change`: each asks the unit for something it is not doing."""
    posture = {k: v for k, v in order.behavior.items() if k not in _PSEUDO_FIELDS}
    if all(_holds(sub, k, v) for k, v in posture.items()):
        return 'keep'
    if order.trigger.startswith('signal:'):
        return 'restrain' if posture.get('stance') == 'hold' else 'signal'
    return 'change'


def _post_cell(army, name):
    """Where the commander is: the centroid of the unit named `name`, or, with none, the army's rear centre (the rearmost unit's
    row, the mean column of the units)."""
    if name is not None:
        for u in army.units:
            if u.name == name:
                return u.centroid()
        raise ValueError(f"commander_post {name!r} names no unit of the army {army.name!r}")
    cells = [u.centroid() for u in army.units]
    adv = army.units[0].advance_dir
    return (min((r for r, _c in cells), key=lambda r: r * adv), sum(c for _r, c in cells) / len(cells))


def _distance_steps(roller, sub, army):
    """A distance step: the whole number of `obey.reach` cells between the roller's post and the unit's centroid, beyond the
    first. An officer is with his unit: none."""
    if roller is sub.officer_record and roller is not None:
        return 0
    post = _post_cell(army, roller.post if roller.post is not None else army.commander_post)
    here = sub.centroid()
    return max(0, int(fmath.hypot(here[0] - post[0], here[1] - post[1]) / ORDER_OBEY['reach']) - 1)


def steadiness(sub):
    """B20.16: how steady a unit is, `'disciplined' | 'ordinary' | 'unsteady'`, by its Discipline (`eff_discipline`): at or below 1 it is `unsteady` (the draw's
    `unsteady` obstacle term), at 4 or more `disciplined` (A-25: a `minor` level on whoever rolls for it), else `ordinary`. THE ONE OWNER of both cut points:
    `_obey_terms` reads them here, and a commander's view of his unit (`massbattle._window_view`) shows the same word."""
    discipline = sub.eff_discipline
    return 'unsteady' if discipline <= 1 else 'disciplined' if discipline >= 4 else 'ordinary'


def _in_contact(sub, enemy_cells):
    """True when an enemy cell's body is within reach of one of the unit's cells: centres no farther apart than the two body radii plus
    the unit's own weapon reach (`reach_for`), on the live float positions."""
    lim = 2.0 * _u.CELL_RADIUS + _u.reach_for(sub.troop_type, sub.in_hand)
    return any(fmath.hypot(r - er, c - ec) <= lim for r, c in sub.cells() for er, ec in enemy_cells)


def _obey_terms(order, roller, sub, army, enemy_cells):
    """`(pool, levels, obstacle)` of the draw (27_MB_A section 4), or None when the order's kind asks nothing (`step: none`)."""
    spec = ORDER_OBEY
    step = spec['step'][_order_kind(order, sub)]
    if step == 'none':
        return None
    signalled = order.trigger.startswith('signal:')
    waiting = sum(1 for u in army.units if any(o.trigger == order.trigger for o in u.orders[u._order_idx:])) if signalled else 0
    obstacle = (army.obey_task + step
                + (spec['distance'] * _distance_steps(roller, sub, army) if spec['distance'] else 0)
                + spec['across'] * max(0, waiting - 3)
                + (spec['unsteady'] if steadiness(sub) == 'unsteady' else 0)
                + (spec['in_contact'] if spec['in_contact'] and _in_contact(sub, enemy_cells) else 0))
    # A-25 [ASSUMPTION as the source marks it]: a body with Discipline 4 or more raises its roller by a `minor` level.
    pool, levels = pool_terms(roller, army, LEVEL_SIGMA['minor'] if steadiness(sub) == 'disciplined' else 0.0)
    return pool, levels, obstacle


def pool_terms(roller, army, extra_levels=0.0):
    """`(pool, levels)` of one command roll by `roller`, a `CommandRecord` (or `_DEFAULT_ROLLER`), on the field's inputs: the pool rule
    `max(pool_floor, score + addends + pool_add)` through `sigma_leverage.pool_of`, and the record's signed levels plus `extra_levels`. The one
    place a commander's or officer's skill becomes dice: `obey`, the recall, the feint's recognition and the rally read it (27_MB_A section 6)."""
    return pool_of(roller.score, roller.addends, army.obey_pool_add, army.obey_pool_floor), roller.levels + extra_levels


def command_roll(army, step, rng=None):
    """One roll by `army`'s commander (`_DEFAULT_ROLLER`, the record `COMMAND_DEFAULT` reads, when it has none) against the obstacle
    `army.obey_task + step`, on the one sampler and the module's draw stream: `(net, obstacle)`; the caller grades it by
    `degree_from_net` and traces it. With no record, `obey_task` 0.0 and no pool addition this is `roll_pool(COMMAND_DEFAULT)`.
    `rng`, a keyed `Draw` (B19.57: the rally's), replaces the module's stream for this one roll; None draws from it as the recall does."""
    pool, levels = pool_terms(army.commander if army.commander is not None else _DEFAULT_ROLLER, army)
    return roll_net_continuous(pool, rng=rngsource.get() if rng is None else rng) + net_boost(levels, pool), army.obey_task + step


def _roller_for(army, sub, source):
    """The persons who give `sub` an order, one draw each (27_MB_A section 3: an order is drawn once for each person who has to
    pass it on to the unit). A `standing` order or a `signal`: the unit's officer, else the commander. An `improvised` one: the
    commander, then, for an officered unit, the officer once more. A side with no commander record rolls `_DEFAULT_ROLLER`."""
    if source not in ('standing', 'signal', 'improvised'):
        raise ValueError(f"_roller_for: source {source!r} is not standing, signal or improvised")
    commander = army.commander if army.commander is not None else _DEFAULT_ROLLER
    officer = sub.officer_record
    if officer is None:
        return (commander,)
    return (commander, officer) if source == 'improvised' else (officer,)


def obey(order, roller, sub, army, t, link=0, enemy_cells=()):
    """Whether `roller`, passing `order` to `sub`, gets it carried out: 'obeyed', 'late' or 'not carried out' (27_MB_A section 4).
    At `arm: off`, and for an order that asks nothing (`keep`), 'obeyed' with NO draw consumed. Otherwise one draw on the one sampler and
    the one ladder, keyed on (the field's key, bout, tick, army, unit, queue place, link, what the order says) and purpose `obey` (A-30), so the draws do not depend
    on who issued the order or on any other draw the field makes. What it says is in the key because an obeyed improvised order takes no queue place: it and the standing
    order due the next tick on the same unit would otherwise share one key and one net."""
    if ORDER_OBEY['arm'] != 'on':
        return _OBEYED
    terms = _obey_terms(order, roller, sub, army, enemy_cells)
    if terms is None:
        return _OBEYED
    pool, levels, obstacle = terms
    key = _draw.H2(rngsource.get().key, f"obey|{getattr(army, '_bout', 0)}|{t}|{army.faction}|{army.name}|{slot_of(army, sub)}|{sub._order_idx}|{link}|{[(k, slot_of(army, v) if hasattr(v, 'troop_total') else v) for k, v in sorted(order.behavior.items())]!r}")      # a unit a behaviour names (`relieve`) by its slot, never by its state
    net = roll_net_continuous(pool, rng=_draw.seeded(key)) + net_boost(levels, pool)
    band = degree_from_net(net, obstacle)
    trace_event('draw', tick=t, side=army.faction, unit=getattr(sub, 'name', '?'), kind='obey', band=degree_label(net, obstacle))
    if band in (Degree.OVERWHELMING, Degree.SUCCESS):
        return _OBEYED
    return _LATE if band is Degree.PARTIAL else _NOT_CARRIED_OUT


def enemy_broken(sub):
    """The trigger `enemy_broken` (B19.59, 26_MASS_BATTLE_rout_pursuit_and_giving_ground section 3): the unit `sub` was fighting last tick (its
    `target_atom`) has routed, and the field goes on. "Broken" is the rout's break, `routed`, not formation gone (`disordered`)
    [ASSUMPTION: the glossary's *rout / break*]. Never true with `stand.arm` off: the trigger does not exist there."""
    return STAND['arm'] == 'on' and sub.target_atom is not None and sub.target_atom.routed


def chase_order(sub):
    """What the unit's standing order for `enemy_broken` says to do about the runners: 'pursue' (its behaviour hands out the `pursue` instruction),
    'hold' (it sets `stance: hold`), or None (no such order: the role decides, `battle_loop.chase_step`). Read as the standing order the unit
    carries, not as a posture applied: the draw that follows decides which it does, so `check_orders` consumes such an order without applying it."""
    return next((i for i in map(_chase_intent, getattr(sub, 'orders', ())) if i), None)


def _chase_intent(order):
    """'pursue' or 'hold' for an `enemy_broken` order that says one (see `chase_order`), else None."""
    if order.trigger != 'enemy_broken':
        return None
    if 'pursue' in order.behavior:     # [B20.09] the behaviour `pursue: true | false`: the same two answers as the instruction and the hold, named plainly
        return 'pursue' if order.behavior['pursue'] else 'hold'
    if 'pursue' in order.behavior.get('instructions', ()):
        return 'pursue'
    return 'hold' if order.behavior.get('stance') == 'hold' else None


def _verdict(order, sub, army, t, enemy_cells, source=None):
    """`obey` over every link of the order; the first that does not obey stops it. `(verdict, that link's roller)`. `source` is `_roller_for`'s;
    None reads it off the order's trigger (a `signal` or a `standing` order)."""
    source = source or ('signal' if order.trigger.startswith('signal:') else 'standing')
    for link, roller in enumerate(_roller_for(army, sub, source)):
        verdict = obey(order, roller, sub, army, t, link, enemy_cells)
        if verdict != _OBEYED:
            return verdict, roller
    return _OBEYED, None


def _obey_blocked(sub, t):
    """True while an order the draw left not carried out is in the phase it was left in: it is drawn again at most once a phase."""
    return bool(sub._obey_block) and t >= sub._obey_block and (t - 1) // TICKS_PER_PHASE == (sub._obey_block - 1) // TICKS_PER_PHASE


def _misread(sub, order):
    """The one case the data can express: `order` came by signal and the unit holds another pending order on a DIFFERENT signal. That
    order is taken off the queue and returned, to be answered now; `order` stays pending. None when there is none."""
    if not order.trigger.startswith('signal:'):
        return None
    for j in range(sub._order_idx + 1, len(sub.orders)):
        other = sub.orders[j]
        if other.trigger.startswith('signal:') and other.trigger != order.trigger:
            sub.orders = sub.orders[:j] + sub.orders[j + 1:]
            return other
    return None


def check_orders(unit, t, enemy_cells, lull=False):
    """[Stage C] Fire each subunit's pending orders (Unit.orders, a Tuple[Order,...]) whose trigger
    condition is met this tick. Called once per tick per side, BEFORE assign_targets (an order's
    behavior dict may itself set target_condition/target_delay_ticks/etc., so orders must land first).
    Orders fire in sequence -- a later order cannot fire before an earlier one's trigger is satisfied.
    Reuses the exact 'kind:value' trigger-parsing idiom already in production for target_condition's
    'in_range:N' (see assign_targets, immediately below) -- no new parsing pattern.

    Triggers: 'immediate' | 'flanked' (the unit has been struck on a flank or the rear in this bout) | 'tick:N' (t >= N) | 'enemy_range:D' (within D of the nearest OBSERVED
    enemy cell -- filtered per-sub-unit through _visible_enemy_cells, see A2) | 'ally_at:D' (within D
    of order.waypoint_ref's centroid -- the sibling Unit `order.ally` names, resolved by `build_army`) | 'own_strength:FRAC' (this
    subunit's own casualty fraction) | 'signal:NAME' (A4 -- NAME is in `unit.fired_signals`) | 'enemy_broken' (B19.59 -- the unit it
    was fighting last tick has routed and the field goes on; `stand.arm` on only; an order of `stance: hold` or the `pursue` instruction
    is the unit's standing answer to it, read by `battle_loop.chase_step` -- see `chase_order` -- and consumed here unapplied).
    behavior may also set 'fire_signal': NAME (A4) -- a pseudo-field, not a real Unit attribute:
    once THIS order's own trigger condition fires, NAME is added to the issuing Army's
    fired_signals, the one real order-writable path to release a 'signal:NAME' trigger from inside
    a battle. behavior may also set 'feign_retreat': bool (C4, ED-MB-0067 Part C / ED-MB-0071) --
    another pseudo-field: sets the issuing Army's `.feigned` (PP-256), declaring a Feigned
    Retreat, which `orchestration.resolve_feigned_retreat` settles the same tick: the bait has turned.

    [27A-4, B19.05] An order whose trigger holds is then DRAWN (`obey`) when `ORDER_OBEY['arm']` is 'on': obeyed -> applied now; late
    -> held `1 +` distance steps ticks (`Unit._order_due`), or, for an order on a signal while the unit holds another pending order on a
    different signal, MISREAD (the other is answered now, `_misread`); not carried out -> stays pending, not drawn again in the same
    phase (`Unit._obey_block`). Each link that has to pass the order on draws once (`_roller_for`). At 'off' nothing is drawn.

    [B20.09] `lull` True is the call the lull between two bouts makes (`massbattle._run_and_grade`, `t` 0: the tick before the next bout's first), and in it
    ONLY an order on the trigger `in_lull` is read: the first order of a unit's queue that is on any other trigger is left as it is, so the lull fires no
    `tick`, `own_strength` or `immediate` order a bout would. `in_lull` is true in that call and in no other; in a bout it never holds and, like any
    trigger not yet met, keeps the orders behind it waiting.

    Byte-exact: Unit.orders defaults to () -- the while loop body never executes for any existing
    Unit, the identical safe-default pattern as the already-shipped target_delay_ticks: int = 0; and `arm: off` applies every fired
    order as before."""
    for sub in unit.units:
        while sub._order_idx < len(sub.orders):
            order = sub.orders[sub._order_idx]
            if lull and order.trigger != 'in_lull':
                break                                                    # [B20.09] the lull reads the `in_lull` orders only
            fired = False
            carried = bool(sub._order_due) and t >= sub._order_due      # [27A-4] a late order, now due: applied without a new draw
            if sub._order_due and not carried:
                break                                                    # a late order is still on its way
            if carried:
                sub._order_due = 0
                fired = True
            elif order.trigger == 'immediate':
                fired = True
            elif order.trigger.startswith('tick:'):
                fired = t >= int(order.trigger.split(':', 1)[1])
            elif order.trigger.startswith('enemy_range:'):
                D = float(order.trigger.split(':', 1)[1])
                # [A2, ED-MB-0067 Part A] Perception-limited: an enemy cell only counts toward this
                # trigger if `sub` can actually see it (facing cone, when the facing model is on --
                # see _visible_enemy_cells) -- was every enemy cell unconditionally, omniscient
                # regardless of facing, in every configuration including the facing model's own OFF.
                visible = _visible_enemy_cells(sub, enemy_cells)
                if visible:
                    my = sub.centroid()
                    fired = min(fmath.hypot(my[0] - er, my[1] - ec) for (er, ec) in visible) <= D
            elif order.trigger.startswith('ally_at:'):
                D = float(order.trigger.split(':', 1)[1])
                my = sub.centroid(); wp = order.waypoint_ref.centroid()      # B20.20: `build_army` resolved the ally; None here is a build defect and raises, not waits forever
                fired = fmath.hypot(my[0] - wp[0], my[1] - wp[1]) <= D
            elif order.trigger.startswith('own_strength:'):
                # [ED-MB-0030] fire once THIS subunit is attrited to <= FRAC of its spawn count — a unit
                # reacting to its OWN losses (withdraw a spent body / commit a weakened one / brace when
                # thinned). Uses the same _start_troops spawn denominator the §A.4 casualty triggers +
                # per-subunit survival fraction already use; no new state. A subunit that never thins that far keeps
                # the order pending forever (by design, same as an unmet enemy_range).
                frac = float(order.trigger.split(':', 1)[1])
                start = getattr(sub, '_start_troops', 0) or 0
                fired = start > 0 and (sub.troop_total() / start) <= frac
            elif order.trigger.startswith('signal:'):
                # [A4, ED-MB-0067 Part A] Go-code: fires once NAME has been added to the issuing
                # Army's `fired_signals` set (see Army.fired_signals and Order's own docstring). A
                # signal never fired keeps the order pending forever, the same "correctly never
                # met" semantics every other trigger already has (an unmet enemy_range, an
                # unreached own_strength threshold).
                name = order.trigger.split(':', 1)[1]
                fired = name in unit.fired_signals
            elif order.trigger == 'flanked':
                fired = getattr(sub, '_stand_arc_bout', None) == getattr(unit, '_bout', 0)   # struck on a flank or the rear in this bout (`orchestration.stand_sites` marks it, `stand.arm` on)
            elif order.trigger == 'in_lull':
                fired = lull                    # [B20.09] the bout has ended drawn and a lull is open: true in the lull's own call, false in every tick of a bout
            elif order.trigger == 'enemy_broken':
                fired = enemy_broken(sub)       # [B19.59] the unit it was fighting has routed and the field goes on (`stand.arm` on)
                if fired and _chase_intent(order):
                    sub._order_idx += 1         # a hold-or-chase order is the chase site's (`battle_loop.chase_step`): consumed, not applied, not obey-drawn
                    sub.rearm(order.behavior.get('in_hand', sub.in_hand))   # but for the weapon it names, which the chase site does not read
                    continue
            if not fired:
                break
            if not carried and ORDER_OBEY['arm'] == 'on':
                if _obey_blocked(sub, t):
                    break
                verdict, roller = _verdict(order, sub, unit, t, enemy_cells)
                if verdict == _NOT_CARRIED_OUT:
                    sub._obey_block = t
                    break
                if verdict == _LATE:
                    answered = _misread(sub, order)
                    if answered is None:
                        sub._order_due = t + 1 + (_distance_steps(roller, sub, unit) if ORDER_OBEY['distance'] else 0)
                    else:
                        _note_fired(unit, sub, answered, t)
                        _apply_order(unit, sub, answered, t)
                    break
            _note_fired(unit, sub, order, t)
            _apply_order(unit, sub, order, t)
            sub._order_idx += 1


class _Given(_u.Order):
    """An order a commander gave a unit at a window (`give_order`) that the draw did not carry out at once and that waits in the unit's queue as
    an `immediate` order: it is applied like any other, but it is not a STANDING order, so `_note_fired` does not report it (`orders_fired`)."""


def _foe_cells(foe):
    """The enemy cells the `in_contact` term reads for an order given to a unit of the other army `foe` (None: none): `()` unless the draw is on and `in_contact` is a seed."""
    return {c for u in foe.units for c in u.cells()} if foe is not None and ORDER_OBEY['arm'] == 'on' and ORDER_OBEY['in_contact'] else ()


def give_order(army, sub, behaviour, t, foe=None):
    """B20.08 (MNV section 1, 27_MB_A section 3, third row): a commander's improvised order at the window ending tick `t` -- one behaviour dict, already
    checked against the closed set -- drawn as a standing order is, once for each person who has to pass it on (`_roller_for`, source `improvised`:
    the commander, then the unit's officer), through the same `_verdict` and so the same `obey`, keyed on the tick it first takes effect, `t + 1`,
    as a standing order's of that tick is: the draws do not depend on who decided. Returns the verdict.
    OBEYED: applied now (`_apply_order`, the one site). LATE or NOT CARRIED OUT: the order waits in the unit's queue as an `immediate` order, at the head,
    with `_order_due` (late: the standing order's `t + 1 + distance steps`) or `_obey_block` (not carried out: drawn again a phase later) set as
    `check_orders` sets them, so from there it is what a standing order is. [ASSUMPTION: an improvised order that is not carried out "stays pending
    and may fire again", as the band says of any order -- basis: MNV section 1's bands carry no exception for the order's issuer, and gate 2 asks
    equal outcomes whoever issued it; reversible: drop the queue insert and a failed order is lost.] Behind a late order already in flight (the
    unit's `_order_due` set) it is queued behind it with no clock of its own and drawn afresh when it reaches the head. `foe`, the other Army, only
    supplies the enemy cells of the `in_contact` term (a seed of 0). `arm: off`: `obey` draws nothing and every order is obeyed, as before."""
    order = _Given('immediate', behaviour)
    cells = _foe_cells(foe)
    due = t + 1
    verdict, roller = _verdict(order, sub, army, due, cells, 'improvised')
    if verdict == _OBEYED:
        _apply_order(army, sub, order, t)
        return verdict
    at = sub._order_idx + (1 if sub._order_due else 0)
    sub.orders = tuple(sub.orders[:at]) + (order,) + tuple(sub.orders[at:])
    if at == sub._order_idx:
        if verdict == _LATE:
            sub._order_due = due + 1 + (_distance_steps(roller, sub, army) if ORDER_OBEY['distance'] else 0)
        else:
            sub._obey_block = due
    return verdict


def obey_odds(army, sub, behaviour, me=None, foe=None):
    """B20.15 (27D-1): `(p_at_once, p_late, p_not)`, the chance that `give_order(army, sub, behaviour, ...)`'s draw reads obeyed, late or not carried out. The closed
    form of that ONE draw, not a second rule and not a field's odds: for each link `_roller_for` names for an improvised order it takes `_obey_terms`, the one
    composition of pool, levels and obstacle `obey` draws on, through `band_odds` (the dice owner's closed form of the one sampler) with the boost `obey` adds,
    `net_boost(levels, pool)`; at once is the Success and Overwhelming bands, late the Partial, not carried out the Failure. Links are taken in order and the first
    that does not obey stops the order, as `_verdict` has it, so at once is the PRODUCT of the links' at-once shares and each later verdict's share is weighed by
    the links before it having obeyed. `me`, the commander's own record (None: the army's, or `_DEFAULT_ROLLER`), replaces the first link's roller; `foe` supplies the
    enemy cells of the `in_contact` term as in `give_order`. `arm: off` and an order that asks nothing read `(1.0, 0.0, 0.0)`, as `obey` draws nothing for them.
    Draws nothing and reads no stream. `behaviour` is one behaviour dict, as `give_order`'s; the view and the commander's action of the window are the host's, who
    names the unit and the behaviour (`CommanderAction.arg`); a `FieldWindowView` holds plain values only, which `_obey_terms` cannot read, so it takes the unit."""
    if ORDER_OBEY['arm'] != 'on':
        return 1.0, 0.0, 0.0
    order = _Given('immediate', behaviour)
    cells = _foe_cells(foe)
    rollers = _roller_for(army, sub, 'improvised')
    if me is not None:
        rollers = (me,) + rollers[1:]
    still, late, not_carried = 1.0, 0.0, 0.0        # the share that has passed every link so far, and the shares stopped at each verdict
    for roller in rollers:
        terms = _obey_terms(order, roller, sub, army, cells)
        if terms is None:
            continue
        pool, levels, obstacle = terms
        fail, partial, success, overwhelming = band_odds(pool, obstacle, net_boost(levels, pool))
        late += still * partial
        not_carried += still * fail
        still *= success + overwhelming
    return still, late, not_carried


def _stamina_of(army, sub):
    """`sub`'s own stamina as a share of full, off the column ledger (`percell.column_stamina_share` over the files its live cells stand in)."""
    return column_stamina_share(army, file_keys(army, sub, [cid for cid, _pos, troops in sub.iter_cells() if troops > 0]))


def _exchange_lines(army, sub, other):
    """B20.09, THE RELIEF (MNV section 2: "relief moves the fresher unit's columns to the front and that is all it does"): of `sub` and `other`, units of
    one army, the fresher (the higher stamina share, `_stamina_of`) stands in the more forward place of the two, the unit nearer the enemy along its
    line of advance; when it already does, or they read equal, nothing moves. Each unit is moved whole to where the other stood (`Unit.translate`, its
    centroid to the other's): its files, troops and stamina are its own wherever it stands, so nothing else changes but the stall count of a route it is
    on, which starts again. The next bout's `separate_all_bodies` clears any overlap of two shapes that are not alike."""
    sub_sta, other_sta = _stamina_of(army, sub), _stamina_of(army, other)
    fresher, tired = (sub, other) if sub_sta > other_sta else (other, sub)
    if sub_sta == other_sta or _forward(fresher) >= _forward(tired):
        return
    (fr, fc), (tr, tc) = fresher.centroid(), tired.centroid()
    fresher.translate(tr - fr, tc - fc)
    tired.translate(fr - tr, fc - tc)
    for moved in (fresher, tired):   # a unit on a route was carried off it, so its least distance left is stale: the next call of `Unit._resolve_route_goal` starts the stall count again
        moved._route_wait_idx = None


def _forward(sub):
    """How far along its own line of advance a unit stands: its centroid's row times the way it advances (larger is nearer the enemy)."""
    return sub.centroid()[0] * sub.advance_dir


def _note_fired(unit, sub, order, t):
    """B20.06 (MGR §6): the one `order` trace event, at the point `check_orders` applies a standing order's behaviour (obeyed now, late and due,
    or the misread order answered in its place): the tick, the side, which of the army's units (`ix`, its place in `unit.units`: a unit may
    have no name, so the report labels it as a window does) and the trigger. A no-op outside a `tracing()` block; draws nothing."""
    if tracing_on() and not isinstance(order, _Given):
        trace_event('order', t=t, side=unit.faction, ix=next(i for i, u in enumerate(unit.units) if u is sub), trigger=order.trigger)


def _apply_order(unit, sub, order, t):
    """Apply one fired order's behaviour to `sub` (the one site an order takes effect; `check_orders` calls it once the order is
    due, obeyed, late or misread). Its body is the loop that was inline in `check_orders`, unmoved but for its indent."""
    _mid_route = sub._route_idx < len(sub.route)   # read before the loop below overwrites the route
    for k, v in order.behavior.items():
        if k == 'fire_signal':
            # [A4, ED-MB-0067 Part A] Not a real Unit attribute -- a PSEUDO-field consumed here directly, adding
            # the name to the ISSUING Army's fired_signals set (per-Army, see Army.fired_signals' own note) instead of
            # being setattr-ed onto the subunit. This is the one real, order-writable path to fire a 'signal:'
            # trigger from inside a battle: once THIS order's own trigger condition is met (any kind), it releases
            # every other pending order (on any subunit of this same Army) watching for the same name -- WITHIN THIS
            # SAME tick's check_orders call if that other subunit's own turn through the `for sub in unit.units`
            # loop below has not yet been taken, otherwise on the next call. Unit ITERATION ORDER decides which of
            # the two happens, and no messenger latency is modelled (out of scope for A4) -- so "at most one tick's
            # delay, never more" is the honest guarantee, not "always next call".
            unit.fired_signals.add(v)
            continue
        if k in ('feign_retreat', 'feign'):
            # [C4, ED-MB-0067 Part C / ED-MB-0071] Same shape as fire_signal immediately above: not a real Unit
            # attribute, so it is set on the ISSUING ARMY instead -- PP-256's Feigned Retreat is an Army-wide tactic
            # (Army.feigned), not a per-subunit one. This is the trigger for PP-256's resolution machinery
            # (feigned_retreat_recognized / feigned_retreat_check / resolve_feigned_retreat, all in orchestration.py).
            unit.feigned = bool(v)     # [B20.09] `feign` is the same pseudo-field under its plain name
            sub._feigner = bool(v)     # [B20.10] the unit that feigns is the one whose own draw the feint's resolution makes first (`orchestration._feint_baits`)
            continue
        if k == 'pursue':
            sub.called_back = not v   # a standing order for `enemy_broken` is read where the chase begins (`chase_order`) and never comes here: this is a commander's word given meanwhile
            continue
        if k == 'reform':
            # [B20.09] no reader until B31 (`26_MASS_BATTLE_movement_and_fatigue_as_data` section 4): applied as no change of shape.
            continue
        if k == 'relieve':
            _exchange_lines(unit, sub, v)
            continue
        if k == 'in_hand':
            sub.rearm(v)
            continue
        if k == 'stance':
            if v == 'retreat' and any(i in _u._FEINT_KEYWORDS for i in sub.instructions):
                unit.feigned = sub._feigner = True   # a unit told to lure feigns when it is told to turn back
            sub._stance_explicit = True   # [MB-04] an Order's stance (even 'balanced') beats a role keyword
        if k == 'yielding':
            sub._yield_ordered = bool(v)   # [ED-MB-0168] giving ground because told to, not because it was driven (`orchestration.stand_draw`)
        setattr(sub, k, v)
    # [A1, ED-MB-0067 Part A] Clamp a freshly-assigned route to Jordan's ruled path-length
    # budget (0.5*speed*max-ticks) THE MOMENT it is assigned, using the sub-unit's position
    # at THIS tick as the route's start point -- see Unit._clamp_route_to_budget. Applying
    # this here (not inside _resolve_route_goal, which reads the route fresh every tick
    # without re-deriving it) means the budget is a fixed planning bound set at order-issue
    # time, not one that silently grows if the sub-unit is later shoved backward by combat
    # contention. Inert whenever 'route' is not one of the fields this order sets.
    #
    # The resume index is resolved ONCE here (`order.behavior.get('_route_idx', 0)`, not read back off
    # `sub._route_idx` after setattr already applied it) and threaded explicitly into BOTH the clamp call
    # (`start_idx=`, so a resume-partway order's already-passed legs are never measured against the budget)
    # and the cursor assignment immediately after, so the two can never disagree about which index this
    # order resumes at.
    if 'route' in order.behavior:
        if _mid_route:
            sub._held_col = sub.centroid()[1]   # a running route is replaced: if the budget cuts the new one to nothing, the unit holds the column it stands on
        _resume_idx = order.behavior.get('_route_idx', 0)
        sub.route = sub._clamp_route_to_budget(sub.route, start_idx=_resume_idx)
        sub._route_idx = _resume_idx
        # [F2] A fresh/re-issued route must not inherit a stalled-waypoint tick count left over from whatever
        # the sub-unit was previously chasing (see _resolve_route_goal's stall-breaker): an index COLLISION (old
        # and new route resuming at the same idx) would otherwise carry the old count onto an unrelated
        # waypoint. None: the next call of the resolver starts the count again.
        sub._route_wait_idx = None
    # [ED-1095] Track when 'brace' most recently BECAME present via an order (vs. having been
    # present since construction, stamped 0 in __post_init__) -- resolution._subunit_braced
    # requires a full tick since this stamp before treating the subunit as braced. Reset to -1
    # on removal so a later re-brace gets its own fresh delay rather than reusing a stale stamp.
    if 'brace' in sub.instructions:
        if sub._brace_since_tick < 0:
            sub._brace_since_tick = t
    else:
        sub._brace_since_tick = -1




def assign_targets(unit_a, unit_b):
    """Assign target_atom per subunit every tick.
    Priority: delay countdown > order_target_idx (direct by index) > target_condition.
    Conditions: 'nearest'(default) | 'weakest'(fewest remaining troops) | 'in_range:N'(hold until within N).
    Delay: target_delay_ticks=N holds the subunit N ticks before first activation (one-shot countdown)."""
    at = {id(u): u.centroid() for army in (unit_a, unit_b) for u in army.units}   # nobody moves while the picks are made

    def _pick(atom, enemies):
        if STAND['arm'] == 'on':
            enemies = [e for e in enemies if not e.routed]       # [B19.59] a broken enemy is dropped before the pick: its victor takes its next target
        if not enemies: return None
        if atom.target_delay_ticks > 0:
            atom.target_delay_ticks -= 1
            return None                                          # subunit holds this tick
        if atom.order_target_idx is not None and atom.order_target_idx < len(enemies):
            return enemies[atom.order_target_idx]               # direct: fixed index
        cond, my = atom.target_condition or 'nearest', at[id(atom)]

        def away(e):   # to a millionth: float drift picks no enemy
            return round(fmath.hypot(my[0] - at[id(e)][0], my[1] - at[id(e)][1]), 6)   # [JUSTIFIED: a numerical guard, not a game value: decimals kept, `geometry.TIE`]
        if cond == 'nearest':
            return min(enemies, key=away)
        elif cond == 'weakest':
            return min(enemies, key=lambda e: sum(e.cell_troops.values()) if e.cell_troops else 0)
        elif cond.startswith('in_range:'):
            R = float(cond.split(':', 1)[1])
            nearest = min(enemies, key=away)
            d = fmath.hypot(my[0] - at[id(nearest)][0], my[1] - at[id(nearest)][1])
            return nearest if d <= R else None                   # hold until in range
        else:
            return min(enemies, key=away)
    for atom in unit_a.units: atom.target_atom = _pick(atom, unit_b.units)
    for atom in unit_b.units: atom.target_atom = _pick(atom, unit_a.units)

# ─── CONTACTS ────────────────────────────────────────────────────────────────

# [canonical: Jordan design — speed-priority cell contention; historical: Crécy/Agincourt timing, Leuctra oblique order, hoplite equal-speed combat resolution]
def resolve_cross_side_contention(unit_a, unit_b):
    """Cross-side cell contention — strict speed-differential resolution.

    Rule (Jordan design): "if they were to occupy the same cell, then the troop with higher speed gets
    priority for taking up that adjacent cell while the other remains in place."

    Implementation, for each contested abs position (cells from BOTH sides):
      - Skip if both sides have only static cells (stale contention)
      - If a_speed > b_speed: A wins, B loser-cells that moved this turn revert to their pre-move snapshot
        (didn't advance into A's space)
      - If b_speed > a_speed: symmetric
      - Tied speed: NO MOVEMENT-BASED RESOLUTION. Cells stay at the contested position; combat resolves
        via find_contacts + engagement damage (equal-speed meetings, e.g. phalanx against phalanx, are
        decided by the push, not by movement priority).

    Size and random tiebreakers from Jordan's spec are NOT applied: random tiebreakers per contested
    position per turn add noise that does not model anything historical. Charge-through (cavalry past
    static infantry) and end-of-phase displacement are not implemented.

    Citation: see preceding canonical comment.
    """
    if _u.FIELD_MOVEMENT:
        # ⚠ [ED-MB-0061] Co-location on the field path is NOT guaranteed impossible: 875 DEEP cross-side body
        # interpenetrations (obb_overlap with penetration depth >= 0.1) were measured over 140 historical-scale
        # snapshots, and tests/valoria/test_obb_contact_toi.py fails under MB_FACING_MODEL=1 ("opposing cell
        # BODIES interpenetrated after a commit"), because the TOI certificate is issued for a heading that
        # _commit_cell_position then REWRITES (see hierarchy/units.py's resolve_toi_and_commit and the ED-MB-0061
        # fix plan R2). This function is a no-op on the field path (cross-side resolution belongs to the TOI
        # solve), so nothing here may be relied on as a guarantee that co-location cannot occur. The OFF/grid
        # path below does the full speed-priority resolution.
        return 0

    def collect(unit):
        """abs_pos -> [(subunit, orig_coord, contention_speed)]"""
        result = {}
        for su in unit.units:
            op = _oriented(su)
            for orig_r, orig_c, or_r, or_c in op:
                ar = (su.starting_position[0] + or_r
                      + su.cell_offsets.get((orig_r, orig_c), 0) * su.advance_dir)
                ac = (su.starting_position[1] + or_c
                      + su.cell_offsets_c.get((orig_r, orig_c), 0))
                if MB_NODE_COHESION and hasattr(su, '_node_pos'):
                    # Co-location is the two live positions being equal (this branch runs with FIELD_MOVEMENT off only: see the
                    # early return above). No integer snap.
                    ar, ac = su._node_pos.get((orig_r, orig_c), (0.0, 0.0))
                # Contention speed: only counts if cell moved this turn
                speed = (su.cell_last_speed.get((orig_r, orig_c), 0)
                         if (orig_r, orig_c) in su._moved_this_turn
                         else 0)
                result.setdefault((ar, ac), []).append((su, (orig_r, orig_c), speed))
        return result

    a_pos = collect(unit_a)
    b_pos = collect(unit_b)
    contested = set(a_pos.keys()) & set(b_pos.keys())
    n_resolved = 0
    for pos in contested:
        a_cells = a_pos[pos]
        b_cells = b_pos[pos]
        # Each side's representative speed is its highest at this position
        a_speed = max(sp for _, _, sp in a_cells)
        b_speed = max(sp for _, _, sp in b_cells)
        # Skip stale contention — neither moved into this position this turn
        if a_speed == 0 and b_speed == 0:
            continue
        # Strict speed differential only. Equal-speed meetings stay co-located
        # (combat resolves via engagement, not movement priority).
        if a_speed > b_speed:
            winner = 'A'
        elif b_speed > a_speed:
            winner = 'B'
        else:
            continue  # tied speed → combat resolves, no movement adjustment
        losers = b_cells if winner == 'A' else a_cells
        for su, oc, _ in losers:
            if oc in su._moved_this_turn:
                # Loser moved this turn → revert to pre-move snapshot.
                # Historical: "the other remains in place" — slower cell
                # didn't actually advance to the contested cell; it stays at
                # the position it held at the start of the turn.
                su.cell_offsets[oc] = su._prev_offsets.get(oc, 0)
                su.cell_offsets_c[oc] = su._prev_offsets_c.get(oc, 0)
                su.cell_facing_vec[oc] = su._prev_facings.get(oc, (su.advance_dir, 0))
                if MB_NODE_COHESION and hasattr(su, '_node_pos'):
                    su._node_pos[oc] = su._node_prev_pos.get(oc, su._node_pos.get(oc, (0.0, 0.0)))
                n_resolved += 1
            # Loser that didn't move: nothing to revert. The mover (winner) is
            # already at this position; both cells now occupy it. This is the
            # cavalry-charge-through case (handled separately when implemented).
    return n_resolved


def find_contacts(unit_a, unit_b):
    # Toggles read at CALL TIME (not import-bound) so a runtime flag flip stays consistent across modules.
    # [movement-substrate review 06 — contact cluster]
    if _u.FIELD_MOVEMENT:
        # [Stage A] The continuous-field halt (_node_advance) now stops cells at the reach-and-body stand-off distance -- not at
        # Chebyshev<=1 -- so contact must fire at the SAME radius, or cells halt at 2-3 lattice units
        # while contact still only fires at <=1 (out of sync).
        return _find_contacts_standoff(unit_a, unit_b)
    return _find_contacts_adjacent(unit_a, unit_b)


def _find_contacts_adjacent(unit_a, unit_b):
    """The legacy arms (FIELD_MOVEMENT off): two cells are in contact when their live positions (`cells()`) are within one pitch on each
    axis (Chebyshev <= 1). Reports the engaged cell IDS per side, sorted, as `_find_contacts_standoff` does (one pair shape on every
    arm); no position is snapped."""
    pairs = []
    fa = {id(a): list(zip(a.cell_ids(), a.cells())) for a in unit_a.units}
    fb = {id(b): list(zip(b.cell_ids(), b.cells())) for b in unit_b.units}
    for atom_a in unit_a.units:
        for atom_b in unit_b.units:
            ea, eb = {}, {}   # {cell id: {ids it touches}}, one side each (ED-MB-0167: each cell in contact rolls on its own)
            for ia, (ra, ca) in fa[id(atom_a)]:
                for ib, (rb, cb) in fb[id(atom_b)]:
                    if abs(ra - rb) <= 1 and abs(ca - cb) <= 1:
                        ea.setdefault(ia, set()).add(ib); eb.setdefault(ib, set()).add(ia)
            if ea:
                pairs.append({"atom_a": atom_a, "atom_b": atom_b, "a_cells": sorted(ea), "b_cells": sorted(eb),
                              "a_links": {c: sorted(v) for c, v in ea.items()}, "b_links": {c: sorted(v) for c, v in eb.items()}})
    return pairs


def _find_contacts_standoff(unit_a, unit_b):
    """[Stage A] FIELD_MOVEMENT ON: contact fires when `reach_reaches` holds on the cells' true floats (one body's reach meets the other's body, either way round: the bodies the halt stops on)
    (`cells_float()`, no snapping) -- so contact and halt never drift out of sync. Each pair reports, per side, the engaged cell IDS (`a_cells` / `b_cells`,
    sorted `(orig_r, orig_c)` labels): an id holds the cell's troops, facing, morale and stamina, and a reader that needs where the cell
    is reads its live position (`Unit.cell_positions`). "The grid is nominal" (Jordan): no engaged cell is binned to a lattice cell, so
    two cells never merge into one and a field translated by any fraction of a pitch is read identically."""
    pairs = []
    # Each cell is a circular body (CellBody) whose weapon reach extends its FRONT along its own heading; contact
    # fires on reach_reaches (a's reach body meets b's body, or b's meets a's). The bodies are built by
    # _u.cell_bodies_for, index-aligned with cells_float() and heading/reach-identical to the bodies
    # resolve_toi_and_commit stops on, so contact and the collision stop share one touch surface exactly.
    def side(atom):
        op = _oriented(atom)
        floats = atom.cells_float(op)
        return [(o_r, o_c) for o_r, o_c, _x, _y in op], floats, _u.cell_bodies_for(atom, _u.reach_for(atom.troop_type, atom.in_hand), floats)
    here_a, here_b = ([u for u in army.units if u.present] for army in (unit_a, unit_b))   # a unit with no men left is no body
    af = {id(a): side(a) for a in here_a}
    bf = {id(b): side(b) for b in here_b}
    for atom_a in here_a:
        ids_a, fa, bodies_a = af[id(atom_a)]
        for atom_b in here_b:
            ids_b, fb, bodies_b = bf[id(atom_b)]
            # [v2 Stage D, ED-MB-0013] The ENGAGED cell bodies (index-deduped) feed engaged_frontage(): a CONTINUOUS
            # front-overlap width per side, the contact's frontage magnitude.
            eng_a, eng_b = {}, {}
            link_a, link_b = {}, {}   # which engaged cell touches which, by index (ED-MB-0167)
            for ia, ((ar, ac), body_a) in enumerate(zip(fa, bodies_a)):
                if atom_a.emptied(ids_a[ia]):   # no man stands there to touch or be touched
                    continue
                for ib, ((br, bc), body_b) in enumerate(zip(fb, bodies_b)):
                    # Cheap reject: a's reach body reaches b's body only if their centres are within the two radii plus
                    # the longer reach (exact bound, never skips a pair that engages). Far pairs skip the test in O(1).
                    _lim = 2.0 * _u.CELL_RADIUS + max(body_a.reach_front, body_b.reach_front)
                    if (ar - br) * (ar - br) + (ac - bc) * (ac - bc) >= _lim * _lim or atom_b.emptied(ids_b[ib]):
                        continue
                    if reach_reaches(body_a, body_b):
                        eng_a.setdefault(ia, body_a)
                        eng_b.setdefault(ib, body_b)
                        link_a.setdefault(ia, []).append(ib)
                        link_b.setdefault(ib, []).append(ia)
            if eng_a:
                # Representative frontage axis per side = perpendicular to the atom's live facing
                # (matches _cell_heading's fallback chain: node facing, else advance_dir).
                head_a, head_b = atom_a.front(), atom_b.front()
                bodies_ea, bodies_eb = list(eng_a.values()), list(eng_b.values())
                a_front = engaged_frontage(bodies_ea, bodies_eb, head_a)
                b_front = engaged_frontage(bodies_eb, bodies_ea, head_b)
                pairs.append({"atom_a": atom_a, "atom_b": atom_b,
                               "a_cells": sorted(ids_a[i] for i in eng_a), "b_cells": sorted(ids_b[i] for i in eng_b),
                               "a_front": a_front, "b_front": b_front,
                               "a_links": {ids_a[i]: sorted(ids_b[j] for j in v) for i, v in link_a.items()},
                               "b_links": {ids_b[j]: sorted(ids_a[i] for i in v) for j, v in link_b.items()},
                               "a_widths": _cell_widths(atom_a, ids_a, eng_a, link_a, eng_b),
                               "b_widths": _cell_widths(atom_b, ids_b, eng_b, link_b, eng_a)})
    return pairs


def _cell_widths(atom, ids, bodies, links, enemy_bodies):
    """`{cell id: width}`: how much of each engaged cell's own front, across the way it looks, meets the enemy cells it touches."""
    return {ids[i]: round(engaged_frontage([bodies[i]], [enemy_bodies[j] for j in links[i]], atom.cell_heading(ids[i])), 9) for i in bodies}   # [JUSTIFIED: a numerical guard, not a game value: decimals kept, for float drift is no width]

def count_engagements_per_atom(pairs):
    counts = {}
    for p in pairs:
        counts[id(p["atom_a"])] = counts.get(id(p["atom_a"]), 0) + 1
        counts[id(p["atom_b"])] = counts.get(id(p["atom_b"]), 0) + 1
    return counts

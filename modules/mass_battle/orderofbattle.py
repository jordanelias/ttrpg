"""modules.mass_battle.orderofbattle -- a faction's ORDER OF BATTLE as a typed input, and the builder that turns
it into the multi-subunit `Army` the engine fights with (ED-IN-0306, phase 1).

WHAT THIS IS. `massbattle._weighted_unit` builds every season army as ONE 'infantry' subunit sized by headcount.
An `OrderOfBattle` says what the army actually is: named UNITS (one `UnitRow` each), each of one troop type (spearmen, archers,
light cavalry, ...), one size, one role, and optionally a posture and a fall-back point; plus one STRATEGY for the
whole army. `build_unit` constructs the Army through `armies.build_army`, the engine's one multi-subunit
constructor, so troop-type stats, reach, density, the role -> shape/instruction menu and the UNIT_CAP all come
from their existing owners: nothing is re-implemented here.

WHAT IT DECIDES AND WHAT IT DOES NOT. It decides placement (where on the field each unit starts) and which
fields it hands `build_army`. It resolves nothing: the fight is `run_battle`'s. It reads no `World`: the host
(`engine/season/seam/wrappers/mass_battle.py`) builds the record from season state and hands it on.

THE DEPLOYMENT RULE (ASSUMPTION; medium; Jordan to correct): melee in the front line, centred; ranged and artillery in
a line behind it; mounted units on the two flanks, alternating left and right. A battle line is the common
shape of RTK and Total War deployments and of the engine's own `build_army` default; the rear offset is the front
line's own depth plus one row, so nothing is placed inside another unit. If the army cannot fit that layout on
the field, it degrades to one centred line on the front row rather than raising.

STRATEGY is a named posture policy applied to each class of unit unless the unit sets its own posture
(`STRATEGIES`, below). Three are built.

[canonical: none -- the strategy table and the deployment rule are this module's, marked ASSUMPTION; the troop types,
stats, reach and roles they refer to are `troop_types/registry.py` and `config.py`'s.]
"""
from __future__ import annotations

import math
from dataclasses import dataclass, replace
from typing import Optional, Tuple

from modules.mass_battle.armies import DEPLOY_GAP, ENVELOP_WING_GAP, UNIT_CAP, _centered_line_cols, _spec_span, build_army
from modules.mass_battle.config import BATTLEFIELD_SIZE, COMMAND_DEFAULT, MAX_TROOPS_PER_UNIT, ROLE_SPEC, STANCE_SPEED_MOD, cell_cap_for
from modules.mass_battle.geometry import footprint_for
from modules.mass_battle.hierarchy.units import Order, _INSTRUCTION_STANCE, _ORDER_SAFE_FIELDS, _ORDER_TRIGGER_KINDS
from modules.mass_battle.troop_types import table as _troops
from modules.mass_battle.troop_types.registry import default_role_for, is_mounted, roles_for, stats_for, unit_type_for

__all__ = ['UnitRow', 'OrderOfBattle', 'STRATEGIES', 'POSTURES', 'TARGETINGS', 'class_of', 'build_unit',
           'validate', 'cells_for', 'place_posts', 'formation_of', 'STANDING_ORDER_CAP', 'ORDER_TRIGGERS', 'ORDER_BEHAVIOURS',
           'ORDER_TRIGGER_TEXT', 'ORDER_BEHAVIOUR_TEXT', 'SQUAD_CONDITIONS', 'SQUAD_RESPONSES', 'SQUAD_CONDITION_TEXT', 'SQUAD_RESPONSE_TEXT', 'validate_standing_orders', 'doctrine_orders']

#: Postures a unit may be set to (the engine's stances, `config.STANCE_SPEED_MOD`'s keys; 'retreat' is reachable only through
#: a standing order's row, since a unit that STARTS retreating is not a deployment).
POSTURES = ('balanced', 'aggressive', 'hold')

#: Targeting a unit may be told to prefer (`Unit.target_condition`; None is the engine's 'nearest').
TARGETINGS = (None, 'nearest', 'weakest')

#: Strategy -> the posture each CLASS of unit takes unless it sets its own. `class_of` names the classes.
#: ASSUMPTION; medium; Jordan to correct. 'line' is the engine's neutral default; 'advance' presses the melee and the
#: horse; 'defend' holds them and lets the missile troops work. Ranged stay 'balanced' in all three: a held archer
#: is frozen (`STANCE_SPEED_MOD['hold']` is -99) and braced against shock, which is not what holding means for them.
STRATEGIES = {
    'line':    {'melee': 'balanced',   'ranged': 'balanced', 'mounted': 'balanced'},
    'advance': {'melee': 'aggressive', 'ranged': 'balanced', 'mounted': 'aggressive'},
    'defend':  {'melee': 'hold',       'ranged': 'balanced', 'mounted': 'hold'},
}
#: B19.18: an army's strategy names its formation (`formation_of`), so every other formation row of the troop file is a strategy too, with
#: `line`'s postures (the wings' timed release and the refused wing's trigger are standing orders, not a posture of the strategy).
STRATEGIES.update({name: dict(STRATEGIES['line']) for name in _troops.formations() if name not in STRATEGIES})


def formation_of(strategy: str) -> str:
    """The formation row an army's `strategy` names: the strategy itself where it is a row of `references/troops.yaml: formations`, else `line`
    (an army RECORD's strategy is always one of these rows, B20.02; `advance` and `defend` are `STRATEGIES` rows of an order of battle a host builds, read as the one line)."""
    return strategy if strategy in _troops.formations() else _troops.DEFAULT_FORMATION

# Rows. Side 'A' (the attacker) advances toward -row, side 'B' toward +row (`armies.build_army`'s convention), and a
# footprint extends toward +row from its start row on BOTH sides, so A's front face is its start row and B's is its
# last row. THE TWO FRONT FACES START THE FORMATION'S `opening_rows` APART (`references/troops.yaml: formations.<name>.opening_rows`,
# 3 for `line`, was `_APPROACH_ROWS`), NOT THE ENGINE'S OWN 15-ROW APPROACH: the season runs ONE
# 18-tick engagement (`massbattle._run_and_grade`), not a multi-turn battle, and lines 19 rows apart never closed in
# that time (a levy line took no casualties at all). The single headcount line it replaces started on the same cells --
# a battle already joined -- so this keeps the field a fight and leaves room for the missile troops' opening volley.
# [ASSUMPTION; medium; Jordan to correct: 3 rows is the smallest gap measured to join every melee type in one turn.]
#: The FLOOR of the opening distance (was `_APPROACH_ROWS`, 3): what `opening_rows: auto` falls to when no missile arm out-ranges it, so two armies
#: with no missiles start three rows apart as they always did. The row (`formations.<name>.opening_rows`) is the head where it is a whole number.
APPROACH_ROWS = 3
# [ED-IN-0306 -- a deployment ASSUMPTION of this module, not canon; Jordan to correct] The deployment is the field's continuous centre, BATTLEFIELD_SIZE / 2
# on the axis where cell i spans [i, i + 1) ("the grid is nominal": a start row or column is a whole cell only because a footprint is laid on cells).
# A's front face, the near edge of its front row, stands half the floor opening past the centre and B's face (`_place`) the same distance short of it,
# so the two front rows are reflections (row i and row BATTLEFIELD_SIZE - 1 - i): 195 and 191 on the 387 field. That holds for the floor opening (APPROACH_ROWS, 3), which a headcount line and foot with no missile arm read; `opening_rows: auto` reads the missile reach (archers 40), and then only B is moved back, so the two faces are NOT reflections about the centre (open: HANDOFF_MB.md).
_A_FRONT_ROW = (BATTLEFIELD_SIZE + APPROACH_ROWS) // 2
_SIDE_DIR = {'A': -1, 'B': 1}
_ANCHOR_COL = BATTLEFIELD_SIZE / 2         # [canonical: ED-MB-0017] the field's centre on the column axis, the middle of its centre column (193 on the 387 field); `_centered_line_cols` centres a line on it
_MIN_COL, _MAX_COL = 1, BATTLEFIELD_SIZE - 2    # keep a 1-cell margin, as `_centered_line_cols` does
_MIN_ROW = 1                # and the same margin at the back of B's rearmost line: the cap of the `auto` opening distance

#: The Army-level baseline the units inherit where a troop type sets nothing: the season adapter's own
#: (`massbattle._SEASON_FORCE_POWER`, `_MVP_UNIT_COMMAND`). Power and discipline are duplicated as literals rather than imported
#: (`massbattle` imports THIS module, and a cycle is the worse of the two); command is `config.COMMAND_DEFAULT`, which
#: both read. A test pins them equal.
_UNIT_POWER, _UNIT_COMMAND, _UNIT_DISCIPLINE = 4, COMMAND_DEFAULT, 5  # (command: `config.COMMAND_DEFAULT`, 27A-2) [canonical: sim_mb_06_v9_historical_spec.md -- T3 baseline P4/C4/D5 defaults, as massbattle._SEASON_FORCE_POWER and _MVP_UNIT_COMMAND carry them]


# --- B20.01 (MGR section 2): A UNIT ROW'S STANDING ORDERS, FROM CLOSED SETS ---------------------------------------------------------------
#: The most standing orders one unit row carries, in priority order (D-U1-11f). A SEED: the form (a cap) is what is decided. Exported as the
#: scalar `standing_order_cap` by `tools/export_battle_orders.py`; no literal of it lives in `armyrecord`.
STANDING_ORDER_CAP = 4  # [JUSTIFIED: B20.01, D-U1-11f: the cap is a SEED, the form (a cap on a unit row's orders) is what is decided; exported as `standing_order_cap`]

#: The kinds of trigger a row may name: the engine's own (`hierarchy/units.py::_ORDER_TRIGGER_KINDS`, each without its `:` payload mark), so a
#: trigger the engine does not know is not exported and a row naming it is refused. Nine: `immediate`, `enemy_broken` (B19.59), `in_lull` (B20.09), `flanked`,
#: `tick`, `enemy_range`, `ally_at`, `own_strength`, `signal`. `volleys_spent` (`04_MB_unit_loadout_and_weapon_in_hand_B`, B31) joins when the
#: engine's set holds it; this tuple then names it and `ORDER_TRIGGER_TEXT` must carry their line (the exporter refuses a member with none).
ORDER_TRIGGERS = tuple(k.rstrip(':') for k in _ORDER_TRIGGER_KINDS)

#: What a row may set: a named subset of the engine's `_ORDER_SAFE_FIELDS`.
ORDER_BEHAVIOURS = ('stance', 'target_condition', 'yielding', 'conceded', 'route', 'fire_signal', 'pursue', 'reform', 'feign', 'in_hand')   # B20.09 adds three; `in_hand`: the weapon in hand
assert set(ORDER_BEHAVIOURS) <= _ORDER_SAFE_FIELDS, sorted(set(ORDER_BEHAVIOURS) - _ORDER_SAFE_FIELDS)

#: One line of text per member of `ORDER_TRIGGERS` and `ORDER_BEHAVIOURS`, for the client to show a named choice (B34.07's shape; `tools/export_battle_orders.py`
#: refuses a member with none and a line for a non-member). [ASSUMPTION: drafted wording, listed for Jordan's correction, as `massbattle.ORDER_ROLE_TEXT`.]
ORDER_TRIGGER_TEXT = {
    'immediate': "At once; only as a unit's last order, since it always holds.",
    'enemy_broken': "When the enemy the unit was fighting has broken.",
    'in_lull': "In the lull between two bouts of the battle.",
    'flanked': "When the unit has been struck on its side or from behind.",
    'tick': "At a set tick of the battle.",
    'enemy_range': "When the nearest enemy comes within a set distance.",
    'ally_at': "When a named ally comes within a set distance.",
    'own_strength': "When the unit is down to a set share of its starting strength.",
    'signal': "When the named signal is fired.",
}
#: B30.04 (the squad's row rule (4)): a squad member's standing-order row is `(condition, response)`; these are the two closed sets, exported as `conditions` and
#: `responses` by `tools/export_battle_orders.py`. A condition reads the duel round's view (own wounds, the opponent's, the round, whether the measure is closed) and the
#: formation (`front_empty`: nobody stands before me; `leader_down`: my side's leader is felled or yielded). A response is an approach, a target word or `withdraw`.
#: Read by `resolve_squad` (`modules/mass_battle/squad.py`) and, for the closed sets, by `queries/inputs.py::SquadMember`. [ASSUMPTION: drafted wording, as `ORDER_TRIGGER_TEXT`.]
SQUAD_CONDITIONS = ('own_wounds', 'opponent_wounds', 'round', 'measure_closed', 'front_empty', 'leader_down')
SQUAD_APPROACHES = ('aggressive', 'normal', 'defensive')
SQUAD_TARGET_WORDS = ('opposite', 'weakest', 'leader')
SQUAD_WITHDRAW = 'withdraw'
SQUAD_RESPONSES = SQUAD_APPROACHES + SQUAD_TARGET_WORDS + (SQUAD_WITHDRAW,)
SQUAD_CONDITION_TEXT = {
    'own_wounds': "When my own wounds reach a set level.",
    'opponent_wounds': "When my opponent's wounds reach a set level.",
    'round': "From a set round of the exchange.",
    'measure_closed': "When the measure between me and my opponent is closed.",
    'front_empty': "When nobody stands before me.",
    'leader_down': "When my side's leader is felled or has yielded.",
}
SQUAD_RESPONSE_TEXT = {
    'aggressive': "Fight the one I face at the aggressive approach.",
    'normal': "Fight the one I face at the normal approach.",
    'defensive': "Fight the one I face at the defensive approach.",
    'opposite': "Take the member at the same file across.",
    'weakest': "Take the most wounded member I can reach.",
    'leader': "Take the other side's leader, if I can reach him.",
    'withdraw': "Leave the exchange.",
}

ORDER_BEHAVIOUR_TEXT = {
    'stance': "Take up a posture: aggressive, balanced, hold or retreat.",
    'target_condition': "Prefer a kind of target.",
    'yielding': "Give ground while fighting.",
    'conceded': "Give up the field.",
    'route': "Follow a route of waypoints.",
    'fire_signal': "Fire a named signal for every unit waiting on it.",
    'pursue': "Chase the broken enemy (true) or hold and refuse to (false); on the trigger 'enemy_broken', or given on the spot: call it back (false) or let it loose again (true).",
    'reform': "Take a new formation: a shape, a depth, a width.",
    'feign': "Feign a retreat to draw the enemy on.",
    'in_hand': "Take the other weapon in hand: primary or secondary. The change costs a moment in which the unit cannot strike.",
}


def validate_standing_orders(rows, label: str = 'standing_orders', troop_type: Optional[str] = None) -> tuple:
    """B20.01: `rows` as the `((trigger, behaviour[, ally]), ...)` a unit row carries, or ValueError naming what is wrong. At most `STANDING_ORDER_CAP` rows; each
    trigger is of a kind in `ORDER_TRIGGERS` (its payload is the engine's own check, `Order`); each behaviour a non-empty dict of `ORDER_BEHAVIOURS`
    keys with values the engine reads; `immediate` only as the last row (an unconditional first row starves the rest). B20.20: a row on `ally_at` carries a third
    element, the name of the sibling unit it watches, and a row on any other trigger refuses one. With a `troop_type` (a unit's own rows; a doctrine's name none) `in_hand: secondary` is refused
    where the troop row carries no second arm. Returns the rows as a tuple of `(trigger, dict)` or
    `(trigger, dict, ally)`, so the caller stores the clean form."""
    if not isinstance(rows, (tuple, list)):
        raise ValueError(f"{label} must be a list of (trigger, behaviour[, ally]) rows, got {rows!r}")
    if len(rows) > STANDING_ORDER_CAP:
        raise ValueError(f"{label}: {len(rows)} rows is more than standing_order_cap ({STANDING_ORDER_CAP})")
    out = []
    for i, row in enumerate(rows):
        if not (isinstance(row, (tuple, list)) and len(row) in (2, 3) and isinstance(row[0], str) and isinstance(row[1], dict)):
            raise ValueError(f"{label}[{i}] must be (trigger, behaviour[, ally]) with a text trigger and a dict behaviour, got {row!r}")
        trigger, behaviour = row[0], row[1]
        kind = trigger.split(':', 1)[0]
        if kind not in ORDER_TRIGGERS:
            raise ValueError(f"{label}[{i}]: trigger {trigger!r} is not of a kind in {ORDER_TRIGGERS}")
        if (kind == 'ally_at') != (len(row) == 3):
            raise ValueError(f"{label}[{i}]: a row on 'ally_at' names its ally as a third element, and a row on any other trigger takes none, got {row!r}")
        if kind == 'immediate' and i != len(rows) - 1:
            raise ValueError(f"{label}[{i}]: an immediate trigger is legal only as the last row (it would starve the rows after it)")
        if not behaviour:
            raise ValueError(f"{label}[{i}]: the row for {trigger!r} names no behaviour")
        stray = sorted(set(behaviour) - set(ORDER_BEHAVIOURS))
        if stray:
            raise ValueError(f"{label}[{i}]: behaviour {stray} is not one of {ORDER_BEHAVIOURS}")
        if 'stance' in behaviour and behaviour['stance'] not in STANCE_SPEED_MOD:
            raise ValueError(f"{label}[{i}]: stance {behaviour['stance']!r} not in {tuple(STANCE_SPEED_MOD)}")
        if 'target_condition' in behaviour and behaviour['target_condition'] not in TARGETINGS:
            raise ValueError(f"{label}[{i}]: target_condition {behaviour['target_condition']!r} not in {TARGETINGS}")
        if 'in_hand' in behaviour:
            if behaviour['in_hand'] not in _troops.IN_HAND:
                raise ValueError(f"{label}[{i}]: in_hand {behaviour['in_hand']!r} not in {_troops.IN_HAND}")
            if troop_type is not None and behaviour['in_hand'] == 'secondary' and not _troops.has_second(troop_type):
                raise ValueError(f"{label}[{i}]: {troop_type!r} carries no second weapon to take in hand")
        for flag in ('yielding', 'conceded', 'pursue', 'feign'):
            if flag in behaviour and not isinstance(behaviour[flag], bool):
                raise ValueError(f"{label}[{i}]: {flag} must be true or false, got {behaviour[flag]!r}")
        ally = row[2] if len(row) == 3 else None
        Order(trigger, dict(behaviour), ally=ally)          # the engine's own checks of the payload, the signal name, the route and the ally's form, at the boundary
        out.append((trigger, dict(behaviour)) if ally is None else (trigger, dict(behaviour), ally))
    return tuple(out)


def doctrine_orders(doctrine: str, troop_type: str) -> tuple:
    """B20.10 (MNV section 3): what the doctrine `doctrine` (a key of `references/troops.yaml: doctrines`) gives a unit of `troop_type`, as `(post, standing_orders)`:
    the row of the doctrine that names the type's class (`troop_types/table.py::troop_class`: the arm in hand, `mounted` and `charge`, never a name) -- its post
    (None: the class's default) and its orders as `validate_standing_orders` returns them. `(None, ())` where the doctrine has no row for the class, as `balanced` has none for
    any. THE ONE READER OF A DOCTRINE ROW: `troop_types/presets.py::plan` writes an unplayed commander's orders by it. It names no manoeuvre and reads none:
    a doctrine is data that writes orders. KeyError for a doctrine that is none."""
    cls = _troops.troop_class(troop_type)
    for row in _troops.doctrine(doctrine):
        if cls in row['classes']:
            return row['post'], validate_standing_orders(row['standing_orders'], f"doctrine {doctrine!r}")
    return None, ()


for _doctrine in _troops.doctrines():       # the shipped doctrines' orders are held to the unit row's own validator as this module loads (`troop_types/table.py` cannot import it: that cycle)
    for _row in _troops.doctrine(_doctrine):
        validate_standing_orders(_row['standing_orders'], f"doctrine {_doctrine!r}")
del _doctrine, _row



def units_needed(troops) -> int:
    """W6: the fewest units none of which passes `MAX_TROOPS_PER_UNIT` that `troops` of one kind fill. THE ONE CUT: an organised army's
    (`units_to_form`) and an unorganised side's (`massbattle._unit_counts`)."""
    return max(1, math.ceil(troops / MAX_TROOPS_PER_UNIT))

@dataclass(frozen=True)
class UnitRow:
    """One unit of the order of battle: a body of troops of ONE type, with how it fights.

    `troops` is a headcount (the engine sizes the footprint from it). `role` is a `config.ROLE_SPEC` key from the troop
    type's gated menu (`roles_for`); None is a plain Line with no instructions. `posture` None takes the strategy's. `target`
    is `TARGETINGS`. `standing_orders` is `((trigger, behaviour[, ally]), ...)`, at most `STANDING_ORDER_CAP`, in priority order (B20.01,
    `validate_standing_orders`): `_spec_for` builds one `Order` per row. A fall-back point is the row `(own_strength:F, {stance: retreat})`:
    the unit withdraws once it is down to the fraction F (strictly in (0, 1)) of its own starting strength."""
    name: str
    troop_type: str
    troops: float
    role: Optional[str] = None
    posture: Optional[str] = None
    target: Optional[str] = None
    standing_orders: tuple = ()
    officer: Optional[object] = None          # [27A-3] the unit's officer as a typed record (`CommandRecord`), built by the host; None -> none
    depth: Optional[int] = None               # [B19.17] the unit formation's depth in cells (rows); None -> the troop type's `depth` (`cells_for`)
    width: Optional[int] = None               # [B19.17] its width in cells (files); None -> from the troops, the depth and `deployment.cell_troops`
    post: Optional[str] = None                # [B19.18] the post it stands at in the army's formation (a key of `formations.<name>.posts`); None -> its class's `default_post`
    drill: int = 0                            # what its drill adds to the Discipline of its kind (`armyrecord.drill`), floor 1 (`_spec_for`)


@dataclass(frozen=True)
class OrderOfBattle:
    """An army: its units, in line order, and one strategy for the whole. `drawn` is the host's, not the battle's:
    `((unit name, cohort id, troops), ...)`, the troops each cohort gave each unit (its assigned count scaled by how fit the
    cohort was), so a fight's casualties are written to the people who fought, each cohort by the unit it fed, and not to
    everybody standing nearby (B17.03). The battle never reads it; `massbattle.resolve_field` reads it to cut each cohort."""
    units: Tuple[UnitRow, ...]
    strategy: str = 'line'
    drawn: Tuple[Tuple[str, str, float], ...] = ()
    commander: Optional[object] = None        # [27A-3] the commander as a typed record (`CommandRecord`), built by the host; None -> none
    commander_post: Optional[str] = None      # [27A-3] the name of the unit he rides with; None is the army's rear centre
    formation: str = 'line'                   # [B19.18] a row of `references/troops.yaml: formations`: where each unit starts (`place_posts`); the record's `strategy` names it (`formation_of`)

    @property
    def cohorts(self) -> Tuple[str, ...]:
        """The cohorts the troops were drawn from, each once, in the order `drawn` first names them."""
        return tuple(dict.fromkeys(cohort for _unit, cohort, _troops in self.drawn))


def class_of(troop_type: str) -> str:
    """'mounted' | 'ranged' | 'melee' -- how deployment and strategy treat a troop type. Derived from the registry
    (`is_mounted`, and the assigned weapon's reach via `unit_type_for`), never listed here."""
    if is_mounted(troop_type):
        return 'mounted'
    return 'ranged' if unit_type_for(troop_type) == 'ranged' else 'melee'


def validate(oob: OrderOfBattle) -> None:
    """Refuse an order of battle the engine could not build, loudly and at the boundary. Raises ValueError."""
    if oob.strategy not in STRATEGIES:
        raise ValueError(f"unknown strategy {oob.strategy!r} (known: {sorted(STRATEGIES)})")
    if oob.formation not in _troops.formations():
        raise ValueError(f"unknown formation {oob.formation!r} (known: {sorted(_troops.formations())})")
    if not oob.units:
        raise ValueError("an order of battle needs at least one unit")
    if len(oob.units) > UNIT_CAP:
        raise ValueError(f"{len(oob.units)} units exceeds the cap of {UNIT_CAP}")
    if oob.commander_post is not None and oob.commander_post not in {sf.name for sf in oob.units}:
        raise ValueError(f"commander_post {oob.commander_post!r} names no unit of the order of battle")
    seen = set()
    for sf in oob.units:
        if sf.name in seen:
            raise ValueError(f"duplicate unit name {sf.name!r}")
        seen.add(sf.name)
        if stats_for(sf.troop_type) is None:
            raise ValueError(f"{sf.name!r}: troop type {sf.troop_type!r} has no stat preset")
        if not sf.troops > 0:
            raise ValueError(f"{sf.name!r}: troops must be positive, got {sf.troops!r}")
        if sf.role is not None and sf.role not in roles_for(sf.troop_type):
            raise ValueError(f"{sf.name!r}: role {sf.role!r} is not in {sf.troop_type!r}'s menu {roles_for(sf.troop_type)}")
        if sf.posture is not None and sf.posture not in POSTURES:
            raise ValueError(f"{sf.name!r}: posture {sf.posture!r} not in {POSTURES}")
        if sf.target not in TARGETINGS:
            raise ValueError(f"{sf.name!r}: target {sf.target!r} not in {TARGETINGS}")
        for row in validate_standing_orders(sf.standing_orders, f"{sf.name!r}: standing_orders", sf.troop_type):
            if len(row) == 3 and (row[2] == sf.name or row[2] not in {u.name for u in oob.units}):      # B20.20: an ally is another unit of this order of battle
                raise ValueError(f"{sf.name!r}: order {row[0]!r} names ally {row[2]!r}, which is no other unit of the order of battle")
        if sf.post is not None and sf.post not in _troops.formation(oob.formation)['posts']:
            raise ValueError(f"{sf.name!r}: post {sf.post!r} is not a post of the {oob.formation!r} formation "
                             f"(known: {sorted(_troops.formation(oob.formation)['posts'])})")
        for col in ('depth', 'width'):
            v = getattr(sf, col)
            if v is not None and (isinstance(v, bool) or not isinstance(v, int) or v < 1):
                raise ValueError(f"{sf.name!r}: {col} must be a whole number of at least 1 (cells), got {v!r}")


def cells_for(troop_type: str, troops: float, depth: Optional[int] = None, width: Optional[int] = None,
              arm: Optional[str] = None) -> dict:
    """B19.17: how a body of `troops` of `troop_type` is laid into cells, as the footprint keys of a `build_army` spec or a `Unit`:
    THE ONE FUNCTION `_spec_for` AND BOTH HEADCOUNT CONSTRUCTORS (`massbattle._line_spec`) CALL. A unit formation is a grid, `depth`
    rows by `width` files of cells (`footprint_for`'s explicit arm, which ignores the floor and the cap by design):

        depth = unit's depth or the troop type's `depth`
        width = unit's width or max(1, round(troops / (depth * deployment.cell_troops)))

    `arm` (default `deployment.arm` of the troop file) is `cap`, today's packing and the control: a body that names no depth and no
    width is passed as the densest packing its type allows (`concentration`), exactly as before; or `grid`, which lays every body
    on the grid. A unit that names its own `depth` or `width` is laid on the grid under either arm (the unit's own formation is a
    choice, the arm only the default for a body that makes none)."""
    dep = _troops.deployment()
    if (arm or dep['arm']) == 'cap' and depth is None and width is None:
        return {'concentration': float(cell_cap_for(troop_type))}
    d = depth or _troops.depth_of(troop_type)
    w = width or max(1, round(troops / (d * dep['cell_troops'])))
    room = _MAX_COL - _MIN_COL + 1
    if width is None and depth is None and w > room:
        # A body wider than the field (an army mustered at build, B22.32, can be tens of thousands of one type) is laid `room` files wide and as many
        # rows deep as its cells need, where it would raise in `Unit.__post_init__`: degrade, don't crash (the rule `_centered_line_cols` keeps).
        # A unit that names its own `width` or `depth` is its row's choice and is not changed.
        d, w = math.ceil(d * w / room), room
    return {'width': w, 'depth': d}


def _spec_for(sf: UnitRow, strategy: str) -> dict:
    """The `build_army` spec dict for one unit (placement is added by `_place`)."""
    cls = class_of(sf.troop_type)
    # No role named -> a plain Line with no instruction package, the shape the headcount line has always fought as.
    # The type's first menu entry is NOT a safe default: a levy's menu is the 'any' fallback (Support, Reserve), and a
    # Reserve body does not advance. Roles are chosen on purpose, by the host or the menu. THE ONE RULED EXCEPTION is
    # `build_army`'s (ED-1095, Jordan: mounted archers "shouldn't be closing in on the enemy"): a mounted_archers body
    # with no role stands off as Kite, and naming a shape here would opt it out of that.
    role = sf.role or default_role_for(sf.troop_type)   # [B17.11] the troop file's `default_role` (`Kite` for `mounted_archers`)
    spec = dict(name=sf.name, troop_type=sf.troop_type, troops=float(sf.troops),   # [27A-4] the row's name rides on the unit `commander_post` names
                **cells_for(sf.troop_type, float(sf.troops), sf.depth, sf.width))
    # POSTURE PRECEDENCE: the unit's own, then the one its role's instructions set (ShieldWall and Hold hold,
    # Push presses -- `Unit.eff_stance` reads them only while the engine stance was never written on purpose), then
    # the strategy's for its class. Always writing the strategy's posture made a role unable to set it.
    role_stance = role is not None and any(k in _INSTRUCTION_STANCE for k in ROLE_SPEC[role]['instructions'])
    if sf.posture is not None:
        spec['stance'] = sf.posture  # D-9: `build_army`'s spec key is the engine attribute `Unit.stance`, which keeps its name (an Order sets it by name, `_ORDER_SAFE_FIELDS`)
    elif not role_stance:
        spec['stance'] = STRATEGIES[strategy][cls]
    if role is not None:
        spec['role'] = role
    else:
        spec['shape'] = 'Line'
    if sf.target is not None:
        spec['target_condition'] = sf.target
    if sf.officer is not None:
        spec['officer_record'] = sf.officer
    if sf.drill:     # the unit's Discipline is its type's with its drill added, never below 1 (a type with no preset leaves the army's, which no drill is added to)
        preset = stats_for(sf.troop_type)
        if preset:
            spec['discipline'] = max(1, preset['discipline'] + sf.drill)
    if sf.standing_orders:
        spec['orders'] = [Order(row[0], dict(row[1]), ally=row[2] if len(row) == 3 else None) for row in sf.standing_orders]   # B20.01: one Order per row, in the row's order; B20.20: a third element is the ally `build_army` resolves
    return spec


def _rows_of(spec: dict) -> int:
    """Depth in rows of a spec's footprint, computed before construction (as `_spec_span` does for columns)."""
    shape = spec['shape'] if 'shape' in spec else ROLE_SPEC[spec['role']]['shape']
    pat = footprint_for(shape, spec['troops'], spec.get('concentration'), spec['troop_type'],
                        width=spec.get('width'), depth=spec.get('depth'))
    rs = [r for r, _c in pat]
    return (max(rs) - min(rs) + 1) if rs else 1


_ACROSS_SIDE = {'left': -1, 'wide_left': -1, 'right': 1, 'wide_right': 1}   # which side of the centre line an `across` term stands on


def _is_centre(post: dict) -> bool:
    return post['across'] == 'centre'


def place_posts(specs: list, posts: list, formation: str, side: str, row: int, anchor_col: float = _ANCHOR_COL, waves: Optional[list] = None) -> dict:
    """B19.18, THE ONE READER OF A FORMATION ROW (`references/troops.yaml: formations`): `{spec index: (row, col)}` for each spec that names no
    `starting_position`, where `posts[i]` is the name of the post spec `i` stands at and `row` is the row of the first line. THE SEASON'S
    `_place` AND THE HARNESS'S `build_envelopment` / `build_refused_flank` BOTH CALL IT: an army deploys by one rule wherever it is built.
    A spec that names a `starting_position` stands where it says, and the posts beside it are laid against where it is, not where the rule
    would have put it. It reads no field and resolves nothing; it does not check that the layout fits (`_place` does, and degrades).

    Each line (`rank_line`) is laid on its own: its units across the centre are centred on `anchor_col` (the whole line, side posts included,
    when the row's `frontage` is `whole`), and its side posts stand outside that, clear of it by the post's `gap` or else the deploy gap
    (`left`, `right`) or the wing gap (`wide_*`), each outward from the one before. A line stands one clear row behind the depth of the line
    in front of it (a line's depth is its centre units'; footprints run toward +row, so A's later lines are at larger rows and B's at smaller);
    a post's `forward` then moves it that many rows toward the enemy (A advances toward -row, B toward +row).
    `waves[i]` above 0 (`_waves`) is the line of the storm unit `i` goes up in: behind the missile troops and ahead of a reserve, with no `forward`."""
    f = _troops.formation(formation)
    frame, whole = f['posts'], f['frontage'] == 'whole'
    adir = _SIDE_DIR[side]
    lines: dict = {}
    waves = waves or [0] * len(specs)
    for i, name in enumerate(posts):
        lines.setdefault(1 + waves[i] / len(specs) if waves[i] else frame[name]['rank_line'], []).append(i)     # between line 1, the missile troops', and line 2, the reserve's
    rows, prev = {}, None
    for k in sorted(lines):
        if prev is None:
            rows[k] = row
        elif waves[lines[k][0]]:                      # a later wave stands behind everybody laid so far, a wing held back among them; only A storms, so behind is +row
            rows[k] = 1 + max(rows[l] - (0 if waves[i] else frame[posts[i]].get('forward', 0)) + _rows_of(specs[i]) for l in rows for i in lines[l])
        else:
            centre = [i for i in lines[k] if _is_centre(frame[posts[i]])] or lines[k]
            pcentre = [i for i in lines[prev] if _is_centre(frame[posts[i]])] or lines[prev]
            rows[k] = (rows[prev] + max(_rows_of(specs[i]) for i in pcentre) + 1 if adir < 0
                       else rows[prev] - 1 - max(_rows_of(specs[i]) for i in centre))
        prev = k
    out, extent = {}, None
    for k in sorted(lines):
        laid = [i for i in lines[k] if whole or _is_centre(frame[posts[i]])]
        cols = dict(zip(laid, _centered_line_cols([specs[i] for i in laid], anchor_col))) if laid else {}
        sited = {}                                    # spec index -> the column it stands at, where it stands across the centre or names its own
        for i in lines[k]:
            post = frame[posts[i]]
            if 'starting_position' in specs[i]:
                sited[i] = specs[i]['starting_position'][1]
            elif _is_centre(post):
                sited[i] = cols[i]
                out[i] = (rows[k] + (0 if waves[i] else post.get('forward', 0)) * adir, cols[i])
        centred = [i for i in lines[k] if _is_centre(frame[posts[i]])]
        if centred:
            extent = (min(sited[i] + _spec_span(specs[i])[0] for i in centred), max(sited[i] + _spec_span(specs[i])[1] for i in centred))
        lo, hi = extent if extent is not None else (math.floor(anchor_col), math.floor(anchor_col))   # a whole column: setup puts integers on the nominal grid
        edge = {-1: lo, 1: hi}                        # the inner edge of each side's last unit: the next stands outside it
        for i in lines[k]:
            post = frame[posts[i]]
            if _is_centre(post) or 'starting_position' in specs[i]:
                continue
            cmin, cmax = _spec_span(specs[i])
            way = _ACROSS_SIDE[post['across']]
            empty = post['gap'] if 'gap' in post else (DEPLOY_GAP if post['across'] in ('left', 'right') else ENVELOP_WING_GAP - 1)
            if way < 0:
                col = edge[-1] - 1 - empty - cmax
                edge[-1] = col + cmin
            else:
                col = edge[1] + 1 + empty - cmin
                edge[1] = col + cmax
            out[i] = (rows[k] + post.get('forward', 0) * adir, col)
    return out


def _posts_for(classes: list, explicit: list, formation: str) -> list:
    """The post each unit stands at: its own where it names one, else the formation's `default_post` for its class (a list of posts is
    taken in turn by the units of that class that name none). If nothing then stands across the centre of the first line, the units behind
    it step up to it (missile troops with nothing to screen them stand at the front), or, with none behind, every unit does (a horse-only
    army is one centred line of its own)."""
    f = _troops.formation(formation)
    frame, taken = f['posts'], {}
    names = []
    for cls, own in zip(classes, explicit):
        if own is not None:
            names.append(own)
            continue
        given = f['default_post'][cls]
        n = taken.get(cls, 0)
        taken[cls] = n + 1
        names.append(given[n % len(given)] if isinstance(given, list) else given)
    first = next(name for name, p in frame.items() if p['rank_line'] == 0 and _is_centre(p))
    if first not in names:
        behind = [i for i, n in enumerate(names) if frame[n]['rank_line'] > 0]
        for i in (behind or range(len(names))):
            names[i] = first
    return names


def first_line(oob: OrderOfBattle) -> list:
    """How many files wide each unit of an army's first line stands, the horse beside it among them; 0 for a unit posted behind it."""
    frame = _troops.formation(oob.formation)['posts']
    names = _posts_for([class_of(sf.troop_type) for sf in oob.units], [sf.post for sf in oob.units], oob.formation)
    spans = [_spec_span(_spec_for(sf, oob.strategy)) for sf in oob.units]
    return [hi - lo + 1 if frame[name]['rank_line'] == 0 else 0 for (lo, hi), name in zip(spans, names)]


def manned(garrison: OrderOfBattle, storm: OrderOfBattle) -> OrderOfBattle:
    """The garrison as it stands on its wall against `storm`. Whoever attacks comes at as much of the wall as his first line is wide, so the garrison's first line holds as much, in the ranks it always keeps (a width or depth its orders
    name gives way to this) and with as many fewer men at each place; those posted behind stand as they would in the field. It never draws in, and spreads no wider than finds room on the field. How long the whole wall is, is not asked: three hundred men
    would have some 1,900 metres of it, which takes some 30,000 to fill (the coordinating session, 2027-01-02, `ED-MB-0196`)."""
    wide = first_line(garrison)
    for front in range(min(sum(first_line(storm)), _MAX_COL - _MIN_COL + 1), sum(wide), -1):
        spread = replace(garrison, units=tuple(replace(sf, width=max(n, n * front // sum(wide)), depth=_rows_of(_spec_for(sf, garrison.strategy))) if n else sf for sf, n in zip(garrison.units, wide)))
        specs = [_spec_for(sf, spread.strategy) for sf in spread.units]
        names = _posts_for([class_of(sf.troop_type) for sf in spread.units], [sf.post for sf in spread.units], spread.formation)
        if _finds_room(specs, place_posts(specs, names, spread.formation, 'B', _MIN_ROW)):
            return spread
    return garrison


def _finds_room(specs: list, pos: dict) -> bool:
    """Whether every unit laid at `pos` stands between the field's sides."""
    return all(c + lo >= _MIN_COL and c + hi <= _MAX_COL for (_r, c), (lo, hi) in ((pos[i], _spec_span(specs[i])) for i in pos))


def _waves(specs: list, first: list, wall: int) -> list:
    """The line of a storm each unit goes up in, 0 the first. The garrison stands as wide as the storm (`manned`), so the units of the first line (`first`, in the army's order) go up in one, but for a storm wider than the field, where men would
    stand in one another: they are dealt into as many lines as they need, each as near the width of the enemy's own first line (`wall`) as its units allow, and whoever is behind goes up when those before him are spent (`ED-MB-0193`, `ED-MB-0196`)."""
    waves, wave, front = [0] * len(specs), 0, 0
    for i in first:
        lo, hi = _spec_span(specs[i])
        width = hi - lo + 1
        if front and abs(front + width - wall) >= abs(wall - front):
            wave, front = wave + 1, 0
        front += width
        waves[i] = wave
    return waves


def _place(specs: list, classes: list, side: str, explicit: Optional[list] = None, formation: str = 'line', foe: tuple = (), wall: Optional[int] = None) -> None:
    """Write `starting_position` into each spec, in place, by the army's formation row (`place_posts`; the rule in the module docstring is the
    `line` row). Leaves the layout one centred line on the first row (`build_army` places the lot) if it does not fit the field.
    `explicit[i]` is the post unit `i` names, or None for its class's default. `foe` is the troop types of the OTHER army: the approach rule reads
    the missile arms on either side (`opening_rows: auto`; A's row does not depend on it, so B's call is the one that reads it). `wall` is how wide the enemy stands on a wall this army storms (None: it storms none), and deals its first line into `_waves`."""
    names = _posts_for(classes, explicit or [None] * len(specs), formation)
    f = _troops.formation(formation)
    frame = f['posts']
    first = [i for i, n in enumerate(names) if frame[n]['rank_line'] == 0 and _is_centre(frame[n])]
    depth = max(_rows_of(specs[i]) for i in first)
    ahead = max([0] + [frame[n].get('forward', 0) for n in names])    # the first face stands where the opening puts it: a post forward of it moves the line back
    if side == 'A':
        row = _A_FRONT_ROW + ahead
    else:
        # B's front face is its LAST row: put the deepest front unit's face `opening` short of A's.
        opening = f['opening_rows']
        if opening == _troops.OPENING_AUTO:
            # The approach rule: the longest missile `range[1]` on either side, floor `APPROACH_ROWS`, capped so B's rearmost line stands on the field.
            opening = max(APPROACH_ROWS, _troops.missile_reach([sp['troop_type'] for sp in specs] + list(foe)))
            rearmost = min(r for r, _c in place_posts(specs, names, formation, side, _A_FRONT_ROW - opening - 1 - (depth - 1) - ahead).values())
            opening = max(APPROACH_ROWS, opening - max(0, _MIN_ROW - rearmost))
        row = (_A_FRONT_ROW - opening - 1) - (depth - 1) - ahead
    pos = place_posts(specs, names, formation, side, row, waves=None if wall is None else _waves(specs, first, wall))
    while wall is not None and wall > 1 and not _finds_room(specs, pos):   # the horse beside the line takes room too: more lines, each narrower
        wall -= 1
        pos = place_posts(specs, names, formation, side, row, waves=_waves(specs, first, wall))
    for i, (r, c) in pos.items():
        cmin, cmax = _spec_span(specs[i])
        if c + cmin < _MIN_COL or c + cmax > _MAX_COL or r + _rows_of(specs[i]) > BATTLEFIELD_SIZE:
            # Does not fit the layout: degrade to ONE centred line on the front row (`_centered_line_cols` fits or
            # compresses it to the field), keeping the opening distance, rather than raise.
            pos = {i: (row, c) for i, c in enumerate(_centered_line_cols(specs, _ANCHOR_COL))}
            break
    for i, p in pos.items():
        specs[i]['starting_position'] = p


def build_unit(oob: OrderOfBattle, name: str, side: str, *, morale_start: int, foe: Optional[OrderOfBattle] = None, wall: Optional[int] = None):
    """The `Army` for `oob` on `side` ('A' attacker, 'B' defender): `armies.build_army` over one spec per
    unit, placed by `_place`. `morale_start` is the side's season morale, applied to every subunit
    (`build_army` gives each its own copy). Army-level power/command/discipline are the season adapter's baseline;
    the TROOP TYPE's own stats override them per subunit (`Unit.of_type`). [ASSUMPTION; medium; Jordan to correct:
    the side's morale is every subunit's start, so a troop type's own morale preset (levy 2, knights 6) does not apply
    -- in the season morale is a fact about the SIDE (stance, loyalty, battle history, `massbattle._morale_start`);
    revert: pass no `morale` here so `Unit.of_type`'s preset applies.] `foe` is the army it will meet (None: one with no missile troops), read
    only by the approach rule of a formation whose `opening_rows` is `auto`. `wall`: `_place`'s."""
    if side not in _SIDE_DIR:
        raise ValueError(f"side must be 'A' or 'B', got {side!r}")
    validate(oob)
    specs = [_spec_for(sf, oob.strategy) for sf in oob.units]
    classes = [class_of(sf.troop_type) for sf in oob.units]
    _place(specs, classes, side, [sf.post for sf in oob.units], oob.formation, tuple(u.troop_type for u in foe.units) if foe is not None else (), wall)
    army = build_army(specs, name, side, power=_UNIT_POWER, command=_UNIT_COMMAND, discipline=_UNIT_DISCIPLINE,
                      morale=morale_start, morale_start=morale_start,
                      commander=oob.commander, commander_post=oob.commander_post)
    return army

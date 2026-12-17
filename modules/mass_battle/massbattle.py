"""Season-facing adapter: `resolve_field`, the one battle path the season reaches, over `run_battle`.

`run_battle(unit_a, unit_b, max_ticks=18)` takes constructed Armies; the season's edge is strategic. `resolve_field`
builds each side (from an order of battle when either side carries one, `_oob_unit`; one unit per commanding person
when `field_units` is `'person'`, `_person_unit`; else one Line unit, `_weighted_unit`), sizes every headcount side by
`under_arms_cap(weight)`, takes each side's morale-start from season state (`_morale_start`) and the terrain from the
target's territory and garrison (`terrain_row_for_territory`), fights it in `_run_and_grade`, and `_grade`s the finished
battle into a frozen `FieldOutcome`: the two survivor shares, each side's `routed` / `conceded` flags, the parts of
each side and the part that broke first.
"""
from __future__ import annotations

import math
from dataclasses import asdict, dataclass, replace
from typing import Any, Optional

from engine.dice_engine import draw as _draw
from engine.dice_engine.dice_engine import Degree, degree_from_net, degree_label
from engine.season.queries.inputs import DuelRoundInput, DuelRoundOutcome, DuelState, FieldOutcome, FieldReport, PartOutcome, PhaseSummary, SideOutcome
from modules.mass_battle import rngsource
from modules.mass_battle import config as _config
from modules.mass_battle.config import (STAMINA_MAX, COMMAND_DEFAULT, MAX_TROOPS_PER_UNIT, MIN_ARMY_TROOPS,
                                        MIN_UNITS_PER_ARMY, OCTAGON_DMG_MULT, ROLE_SPEC, TICKS_PER_PHASE)
from modules.mass_battle.armies import UNIT_CAP
from modules.mass_battle.core.contact import (_DEFAULT_ROLLER, _apply_order, _distance_steps, check_orders, command_roll, find_contacts, give_order,
                                                steadiness)
from modules.mass_battle.core.contact_draw import COVER_WALLS
from modules.mass_battle.hierarchy.units import Order, Unit, Army, unit_conceded
from modules.mass_battle.orchestration import RALLY_OB, ROUT_CONTAGION_MORALE_HIT, run_battle, between_turn_recovery, trace_event
from modules.mass_battle.percell import file_key
from modules.mass_battle.resolution import tracing
from modules.mass_battle.troop_types import table as _table
from modules.mass_battle.orderofbattle import (OrderOfBattle, UnitRow, _SIDE_DIR, _place, cells_for, class_of,
                                               build_unit as _build_oob_unit, validate_standing_orders)
from modules.mass_battle.troop_types.recruitment import under_arms_cap
from modules.mass_battle.terrain import (FOREST_BROKEN, RIVER_CROSSING, RIVER_CROSSING_OFF_D,
                                             SPEED_TIERS, UPHILL, UPHILL_ATTACKER_OFF_D,
                                             UPHILL_DEFENDER_DEF_D, WALLS, WALLS_DEFENDER_DR,
                                             river_crossed, terrain_row_for_territory)

#: [d.1, ED-MB-0068] Canon's Morale ladder, the range a morale-start must land in:
#: `mass_battle_v30.md:230-231` states it directly ("Morale (1-7)"). The floor is 1, not 0: rout fires at
#: morale <= 0, so a side cannot START already routed -- this implementation's own reading, Jordan-vetoable.
_MORALE_FLOOR = 1  # [JUSTIFIED: mass_battle_v30.md:230-231 states canon's Morale range directly ("Morale (1-7)") — this is the direct citation, not an inference from the separate in-battle erosion floor at :254]
_MORALE_CEIL = 7  # [JUSTIFIED: Morale's canon ceiling, mass_battle_v30.md:230-231, "Morale (1-7)"]

#: The morale-start of a side whose members' stance toward their own faction is zero -- no field lost,
#: nothing written. It is the flat value (`morale=5`) every unit started at before d.1: the control arm.
#: ⚠ Not the shipped world: with `loyalty_toward_creed` True, `boot/realm.py` seeds each member's loyalty row
#: on the creed id `_side_stance` reads as morale (`H-256`; `_morale_start`).
_MORALE_START_BASE = 5  # [canonical: inherited default — the pre-port adapter's flat morale-start, carried by _faction_to_unit until d.1 and by _weighted_unit since; see GAP above]


def _round_half_up(x):
    """Round half UP (toward +inf), not Python's builtin `round()` (round-half-to-even / banker's
    rounding). Its input is `_MORALE_START_BASE` plus a side's mean stance, which can be negative;
    every value below 0.5 then clamps to `_MORALE_FLOOR` in `_morale_start`, so how a NEGATIVE half
    rounds never reaches a result, and half-up and half-away-from-zero agree on every input that does.

    WHY THIS EXISTS, NOT bare `round()`: a side's mean stance lands on an exact .5 in ordinary play --
    half the side lost a field at `field_morale_weight` 1 and half did not -- and `round()` at those
    boundaries is asymmetric in a way that has nothing to do with game state: `round(4.5) == 4` but
    `round(3.5) == 4` too, so one loss across half a side would cost a point of morale at one level
    and nothing at the next. `_round_half_up` treats every .5 boundary the same way."""
    return math.floor(x + 0.5)


def _morale_start(stance):
    """A side's starting morale from its members' mean stance toward their own faction (`ED-MB-0067`:
    *faction state sets the morale baseline*).

    THE SOURCE, AND WHY IT IS THIS ONE. The season has no faction stat vector, by architecture
    (`04_CODE_ARCHITECTURE.md`, the faction view's list: *"NEVER: a member of `World` · a field of its own · ..."*), so faction state
    is what members hold toward the faction. Jordan's M4 ruling on a lost field (`ED-IN-0279` clause
    (b): *"casualties only, decrease in morale, and a grudge token"*) is already built as a stance row
    on each loser, `(own faction, -1.0, field_morale_weight)` (`loop/effects_combat.py::_eff_march`):
    that row IS the season's morale. The provider sums it through `queries.person_q.stance_toward`, the one
    reader of a stance row, and hands each side's weight-mean here.

    THE MAPPING, AND THE ONE THING IT ASSUMES. One stance unit toward one's own faction is one point
    of morale, added to `_MORALE_START_BASE` and clamped to canon's ladder. That identity is the
    assumption; it adds no knob, because the magnitude is already `field_morale_weight`'s (`H-148`,
    swept 0/1/3): `_eff_march` writes its row on a faction id, and `boot/realm.py`'s build-time loyalty rows land
    on the same id when `loyalty_toward_creed` is True (`H-256`), so a scale factor here would only multiply
    that weight. At weight 0 a lost field writes a zero row and this returns the base -- the control.
    ONE EXCEPTION (`H-151`): in a SAME-FACTION march winner and loser are one faction, so each loser also
    carries the grudge row `(faction, -1.0, field_grudge_weight)` and `stance_toward` sums both: the next
    morale-start is `5 - (morale_w + grudge_w)` (3 at the defaults 1/1), and at weight 0 the grudge still
    moves it. The control above holds for a cross-faction field only."""
    return max(_MORALE_FLOOR, min(_MORALE_CEIL, _round_half_up(
        _MORALE_START_BASE + float(stance))))


#: [canonical: mass_battle_integration_v30.md §4.10 sub-step 3 — the strategic entry point. ⚠ THE
#:  VALUES BELOW ARE NOT CANON AND THIS COMMENT DOES NOT CLAIM THEY ARE. They are the pre-port
#:  adapter's minimum-viable defaults, carried over FIELD-FOR-FIELD so the engine swap is a
#:  single-variable experiment, and the [GAP] on both this module's construction paths is the
#:  honest status: no canonical spec exists for army -> Army construction of ANY kind. The
#:  fabrication gate is right to ask; the answer is "inherited, with a recorded gap", not
#:  "derived".] SHARED, until `29b` deleted `_faction_to_unit`, BY THAT FUNCTION AND `_weighted_unit` (§8:
#: one owner for the MVP shape); `_weighted_unit` is now the only user. `concentration` is deliberately
#: NOT here -- it is continuous-mode-only (`_weighted_unit` sets it; the deleted tier-sized Unit
#: did not).
_MVP_SUBUNIT_SHAPE = dict(
    shape='Line',
    troop_type='infantry',
    tier=2,                          # [canonical: inherited default — 200 troops, see GAP above]
    stance='balanced',
    unit_type='melee',
)

#: SAME SHARING, FOR THE UNIT SIDE. `power`/`morale`/`morale_start` are NOT here: they are set by
#: `_weighted_unit` itself (morale from `_morale_start`, since plan position `20-iv`).
_MVP_UNIT_COMMAND = dict(
    command=COMMAND_DEFAULT,         # [27A-2: config.COMMAND_DEFAULT, the one owner of the literal]
    discipline=5,                    # [canonical: inherited default — see GAP above]
    discipline_start=5,              # [canonical: inherited default — see GAP above]
)


#: A season `Person` carries no troop-density signal at all -- `power` is an Army-level QUALITY
#: stat (baseline for a subunit with no per-subunit override; `eff_power`'s own fallback, cited
#: there as "[canonical: sim_mb_06_v9_historical_spec.md -- P4 tier baseline default]"), not
#: something army headcount should feed. Re-used here rather than derived from weight -- headcount
#: is a SIZE fact (below), and conflating it with quality would let a Crown-sized force out-CLASS a
#: Guild-sized one on quality alone.
_SEASON_FORCE_POWER = 4  # [canonical: sim_mb_06_v9_historical_spec.md — P4 tier baseline default, eff_power's own fallback]

#: B17.01: THE ONE SCALE. A headcount side's troops are `under_arms_cap(weight)` (`troop_types/recruitment.py`), the
#: most the side's weight could put under arms and the size `_oob_unit` already gives a headcount side that meets an
#: order of battle; the `troops_per_weight` fixture is gone (`hole_register.yaml` H-250, closed). `_SEASON_FORCE_POWER`
#: is a quality stat and is not scaled.
_MIN_TROOPS = 1.0  # floor only -- `Army.total_troops() == 0` divides by zero deep in
                   # `orchestration.resolve_engagements`; this is the smallest value that avoids
                   # that crash, not a claim about what a minimal army is.


def _refusal(army_a, army_b):
    """B17.04: THE TWO SHAPES THE CELL ENGINE CANNOT HOLD, as a typed refusal beside the typed outcome, or `None` for a field it can.
    A dict on `PARTY-GAP`'s shape (`status`, `why`), which `seam/wrappers/mass_battle.py::resolve` hands on and `seam/contest.py::
    REFUSAL_STATUSES` reads as the game's refusal. Read off the Armies as built, so the headcount arms and an order of battle are one
    rule. `SCALE-GAP`: a unit past `config.MAX_TROOPS_PER_UNIT`, the module's stated ceiling, or an army of more than `armies.UNIT_CAP` units. `PARTY-GAP`: BOTH sides are nobody, every
    unit of each at or below `_MIN_TROOPS`, the crash floor, which is a floor-sized phantom and not a block (a field of nobody
    against nobody, or one man a side, is the host's no-party branch, not a battle that the attacker `loses`). One side of nobody
    against a real side is fought as it was."""
    sizes = [[u._start_troops for u in army.units] for army in (army_a, army_b)]
    big = max(max(side) for side in sizes)
    if max(len(army.units) for army in (army_a, army_b)) > UNIT_CAP:
        return dict(status="SCALE-GAP", why=f"an army of more than {UNIT_CAP} units is past the module's ceiling "
                    f"(armies.UNIT_CAP)")
    if big > MAX_TROOPS_PER_UNIT:
        return dict(status="SCALE-GAP", why=f"a unit of {big:g} troops is past the module's ceiling of "
                    f"{MAX_TROOPS_PER_UNIT} (config.MAX_TROOPS_PER_UNIT)")
    if all(n <= _MIN_TROOPS for side in sizes for n in side):
        return dict(status="PARTY-GAP", why="a field battle needs a block of troops on a side; both sides are nobody "
                    "or one man (the crash floor)")
    return None


#: CP-T04-02 (`H-361`): THE STANDING ORDER'S VOCABULARY, owned HERE and read by the season through
#: `tools/export_battle_orders.py` -> `engine/engine_params/battle_orders.json` (`engine/substrate/battle_orders.py`),
#: never from a second list. `ORDER_ROLES` is `config.ROLE_SPEC`'s names, the whole set: a standing order is the
#: commander's, so it is NOT gated by `registry.role_allowed` for the line's stand-in troop type ('infantry', whose
#: menu is Hold/Push/ShieldWall and moves a field by under 3 points, `H-361`). [ASSUMPTION; medium; Jordan to correct;
#: revert: gate `role` on `registry.role_allowed` for the stand-in troop type in `_role_fields`.]
#: `ORDER_RETREAT_AT` is the closed set of the order's second key, `none` or the share of its starting strength at
#: which a subunit of the side falls back (`_retreat_orders`; CP-T04-03).
ORDER_ROLES = tuple(ROLE_SPEC)
ORDER_RETREAT_AT = ('none', '0.5', '0.25')

#: One line of text per member of `ORDER_ROLES` and `ORDER_RETREAT_AT`, for the client to show a named order
#: (`tools/export_battle_orders.py` refuses a member with none and a line for a non-member).
#: [ASSUMPTION: drafted wording, listed for Jordan's correction (B34.07, D-19); the text sits beside the tuples it describes.]
ORDER_ROLE_TEXT = {
    'ShieldWall': "Close shields in a line, brace against shock and hold the ground.",
    'Hold': "Stand the line and do not give ground.",
    'Anvil': "Brace and take the blow so that another body can strike.",
    'Push': "Press forward in an aggressive line.",
    'Skirmish': "Fight in open order, with gaps in the line.",
    'Screen': "Cover the front of the main body.",
    'Pursue': "Run down a broken enemy.",
    'Shock': "Strike in an arrowhead and charge.",
    'Flanker': "Go around the enemy's flank and envelop it.",
    'Feint': "Show weakness to lure the enemy forward.",
    'VolleyLine': "Stand in a line and shoot volleys.",
    'Harass': "Harry the enemy in loose order from a distance.",
    'Kite': "Shoot, then keep out of the enemy's reach.",
    'Support': "Stay behind the line, holding strength to commit where it is needed.",
    'Reserve': "Hold back uncommitted until called.",
}
ORDER_RETREAT_AT_TEXT = {
    'none': "Never fall back: stand to the end.",
    '0.5': "Fall back once the side is down to half its starting strength.",
    '0.25': "Fall back once the side is down to a quarter of its starting strength.",
}


def _role_fields(role):
    """CP-T04-02: the `Unit` fields a standing order's `role` sets, from `config.ROLE_SPEC` (shape and instruction
    package, as `armies.build_army` takes them), at CONSTRUCTION -- the footprint is generated from the shape, so a
    shape written afterwards would change nothing. `None` is `{}`: the subunit exactly as it was. A role outside
    `ROLE_SPEC` is refused here, naming the set."""
    if role is None:
        return {}
    if role not in ROLE_SPEC:
        raise ValueError(f"order role {role!r} is not one of {ORDER_ROLES}")
    spec = ROLE_SPEC[role]
    return dict(shape=spec['shape'], role=role, instructions=spec['instructions'])


#: What a unit does when it falls back: the `retreat` posture AND the order's own mark `conceded`. The one behaviour of `_retreat_orders`' row and
#: of a commander's `withdraw` (B20.03): a withdrawal at a window is the retreat a `retreat_at` order sets, applied now to every unit.
_RETREAT_BEHAVIOUR = {'stance': 'retreat', 'conceded': True}


def _retreat_orders(retreat_at):
    """CP-T04-03: a standing order's `retreat_at` as the Orders each of the side's units carries -- one
    `own_strength:FRAC` Order whose action is the `retreat` stance (the primitive `orderofbattle`'s `fall_back_at` writes,
    `hierarchy/units.py::Order`) AND the order's own mark `conceded` (which `fall_back_at` and a DG-2 withdrawal do not set):
    once THIS subunit is down to FRAC of its starting troops it turns and gives ground. A
    subunit retreats on its OWN strength, not the side's, and `unit_conceded` is what makes a side whose every subunit has
    retreated or routed give up the field. `None` and `'none'` are no order (`()`, the subunit exactly as it was); a
    value outside `ORDER_RETREAT_AT` is refused here, naming the set."""
    if retreat_at is None or retreat_at == 'none':
        return ()
    if retreat_at not in ORDER_RETREAT_AT:
        raise ValueError(f"order retreat_at {retreat_at!r} is not one of {ORDER_RETREAT_AT}")
    return (Order(f'own_strength:{float(retreat_at)}', dict(_RETREAT_BEHAVIOUR)),)


def _line_spec(role, troops):
    """The one headcount line's spec, as `orderofbattle._place` reads it: the MVP shape with the standing order's
    `role` fields, its troops and its cells (`orderofbattle.cells_for`, B19.17: at `deployment.arm: cap` the densest packing, `config.CELL_CAP`
    for the `infantry` row, as before; at `grid` the troop file's grid), no position yet."""
    return {**_MVP_SUBUNIT_SHAPE, **_role_fields(role), 'troops': troops, **cells_for(_MVP_SUBUNIT_SHAPE['troop_type'], troops)}


def _unit_counts(troops):
    """B17.16 (ED-MB-0101): HOW MANY UNITS EACH OF A SIDE'S PERSONS' TROOPS IS CUT INTO, `troops` being each person's (a `side`
    arm and an order's headcount line are one). Each is the fewest equal units none of which passes `MAX_TROOPS_PER_UNIT` (unless that would be more than `UNIT_CAP` units, and then `_refusal` refuses the field); and a
    side that raises at least `MIN_ARMY_TROOPS` is at least `MIN_UNITS_PER_ARMY` units in all, the extra cuts going to the largest
    unit first (the tie to the earlier person). A side below the army's floor is not cut further: it is under the ruled minimum
    and `armyrecord`'s form-time warning is where that is said, as `geometry.footprint_for` leaves a unit below its own."""
    counts = [max(1, math.ceil(t / MAX_TROOPS_PER_UNIT)) for t in troops]
    if sum(troops) >= MIN_ARMY_TROOPS:
        while sum(counts) < MIN_UNITS_PER_ARMY:
            counts[max(range(len(counts)), key=lambda i: (troops[i] / counts[i], -i))] += 1
    while sum(counts) > UNIT_CAP and max(counts) > 1:      # an army holds at most `UNIT_CAP` units: past it a unit passes the
        counts[max(range(len(counts)), key=lambda i: (counts[i], -i))] -= 1       # ceiling and `_refusal` reads it (`SCALE-GAP`)
    return counts


def _cut(troops):
    """B17.16: `troops`, one value per person, as the specs' troops and the index of the person owning each: `(sizes, owners)`.
    A person's units are equal, so his troops are what they were (to the float)."""
    sizes, owners = [], []
    for i, (t, n) in enumerate(zip(troops, _unit_counts(troops))):
        sizes += [t / n] * n
        owners += [i] * n
    return sizes, owners


def _weighted_unit(name, weight, side, morale_start=_MORALE_START_BASE, role=None, retreat_at=None):
    """One `Army`, its troops cut into units by `_cut` (B17.16: at least `MIN_UNITS_PER_ARMY` once the side is at the army's
    floor, none past `MAX_TROOPS_PER_UNIT`), each sized by `troops=` (the Jordan-directed continuous-scale field,
    `hierarchy/units.py`: "when `troops` is set the footprint is generated from (troops,
    concentration) ... `tier` becomes vestigial") rather than by `tier`'s fixed lookup table.

    B17.01: `troops = max(under_arms_cap(weight), _MIN_TROOPS)`, the one weight -> troops owner (`_oob_unit`'s size
    too). It is built with `faction` `side` ('A' the attacker, 'B' the defender) and placed by `orderofbattle._place`
    as an order of battle's line is, so a headcount field starts the `line` formation's `opening_rows` apart as an army field does.

    `_MVP_SUBUNIT_SHAPE`'s `tier=2` is still passed because `Unit.__post_init__` requires SOME
    tier even in continuous mode; it is inert here (troops overrides it). `concentration` is set
    to `config.CELL_CAP` -- pack as densely as the engine allows before it would open a second
    cell, the smallest-footprint reading available and not a claim about real troop density.
    `morale_start` is `_morale_start`'s value for this side (the base when omitted); `morale` starts
    equal to it, and the Unit sets neither, so its `eff_morale` falls through to the Army's.
    Every other Unit/Army field is the non-canonical inherited default of the pre-port adapter, carried
    via `_MVP_SUBUNIT_SHAPE`/`_MVP_UNIT_COMMAND`.

    CP-T04-02: `role`, the side's standing order (`_role_fields`); `None` is the side as it was. CP-T04-03: `retreat_at`,
    the order's second key (`_retreat_orders`); `None` or `'none'` is the side as it was."""
    return _line_army(name, _cut([max(float(under_arms_cap(weight)), _MIN_TROOPS)])[0], side, morale_start, role, retreat_at)


def _line_army(name, sizes, side, morale_start, role, retreat_at):
    """The one Army a headcount side is: a line unit of each of `sizes` troops, placed by `orderofbattle._place` for `side`, every
    unit with the side's standing order (`role`) and retreat order (`retreat_at`), the Army with its command and morale.
    `_weighted_unit` and `_person_unit` differ only in where `sizes` comes from."""
    specs = [_line_spec(role, t) for t in sizes]
    _place(specs, [class_of(sp['troop_type']) for sp in specs], side)
    subs = [Unit(**spec, advance_dir=_SIDE_DIR[side], orders=_retreat_orders(retreat_at)) for spec in specs]
    return Army(name=name, faction=side, power=_SEASON_FORCE_POWER, **_MVP_UNIT_COMMAND,
                morale=morale_start, morale_start=morale_start,
                units=subs)


#: CP-T04-01 (`H-359`): the two shapes a headcount side takes, the fixture `field_units`' closed set. `side` is the
#: side as it was, ONE subunit sized by Σ weight; `person` is one subunit per commanding person, sized by his own weight.
SUBUNIT_ARMS = ('side', 'person')


def _person_troops(weights, fed):
    """CP-T04-01: each commanding person's troops, `under_arms_cap` of his own weight (B17.01's one scale), floored at `_MIN_TROOPS`
    as `_weighted_unit` floors the side. `fed`, when the host provisioned the field (v9 IN-52), is the side's fielded troops
    standing in for Σ weight, spread over the persons in proportion to their weights, so the side's total is what it was."""
    total = float(sum(weights))
    share = (float(fed) / total) if (fed is not None and total > 0) else 1.0
    return [max(float(under_arms_cap(float(wt) * share)), _MIN_TROOPS) for wt in weights]


def _person_owners(weights, fed=None):
    """B17.16: which person owns each unit of the side `_person_unit` builds, the person's index per unit in unit order
    (`_cut`'s owners): a person's troops are one or several units, kept together and named as one part (`_person_namer`)."""
    return tuple(_cut(_person_troops(weights, fed))[1])


def _person_unit(name, weights, members, side, morale_start=_MORALE_START_BASE, fed=None, role=None,
                 retreat_at=None):
    """CP-T04-01: the `person` arm of a headcount side -- ONE `Army`, its units CUT PER COMMANDING PERSON (`_cut`: one unit,
    or the several his troops need under `MAX_TROOPS_PER_UNIT`, and a side at the army's floor is at least `MIN_UNITS_PER_ARMY` in all),
    each person's troops `_person_troops` and the line placed by `orderofbattle._place` for `side`. Every unit has `_weighted_unit`'s
    shape and the Army its command and morale. The unit at index `i` is `members[_person_owners(...)[i]]`'s (B17.03:
    `_person_namer` and the engine's order of breaking name him by that index; the unit carries no person of its own).
    CP-T04-02: `role`, the side's standing order, is every unit's (`_role_fields`). CP-T04-03: so is `retreat_at`
    (`_retreat_orders`): each unit retreats on its OWN strength."""
    return _line_army(name, _cut(_person_troops(weights, fed))[0], side, morale_start, role, retreat_at)


def _enter_tired(army, entry):
    """B19.28: a side enters the field at `entry` of full stamina, written to the column ledger (`_ColBlock.stamina`, the one store).
    `entry` is one share in `[0, 1]` for the whole side, or a tuple of them, one per unit of the army in `army.units` order (the
    per-part form); each unit's files (`percell.file_key`) take its share. `1.0` -- the default -- writes nothing, so the
    field as it was is reproduced exactly. Refused, never ignored: a share outside `[0, 1]`, a tuple not one per unit, and any entry
    below 1.0 where the army has no column grid (the `PER_CELL` off arm keeps no stamina)."""
    shares = tuple(entry) if isinstance(entry, (tuple, list)) else (entry,) * len(army.units)
    if len(shares) != len(army.units):
        raise ValueError(f"entry_stamina: {len(shares)} shares for an army of {len(army.units)} units")
    for share in shares:
        if isinstance(share, bool) or not isinstance(share, (int, float)) or not 0.0 <= share <= 1.0:
            raise ValueError(f"entry_stamina: a share is a number in [0, 1]; got {share!r}")
    if all(share == 1.0 for share in shares):
        return
    if not army.col_grid:
        raise ValueError("entry_stamina below 1.0 where the engine keeps no column grid (PER_CELL off): the field has no stamina to enter tired")
    lowest = {}
    for slot, (unit, share) in enumerate(zip(army.units, shares)):
        for pid, _pos, troops in unit.iter_cells():
            if troops > 0:
                lowest[file_key(slot, pid)] = share
    for block in army.col_grid:
        if block.col in lowest:
            block.stamina = STAMINA_MAX * lowest[block.col]


def _share(left, start, scale):
    """B17.03: THE ONE QUANTISER, a survivor count as an integer on the body scale: `round(scale x left / start)`, `start` floored at
    1 as `_grade`'s ratio always was, clamped to `0..scale`. It is where the engine's floats meet the host's integers, so a side
    the battle never touched reads EXACTLY `scale` (a ratio one part in 10^15 short of 1 rounds to it), and a share never exceeds
    it. Quantised at the seam, not an integer-state commitment (A-29)."""
    return max(0, min(scale, round(scale * left / max(1.0, start))))


def _cohort_share(drawn, left, cohort, scale):
    """B17.03: a cohort's survivors on the body scale. `drawn` is `OrderOfBattle.drawn`, `((unit, cohort, troops), ...)`; `left` maps a
    unit's name to the fraction of it that survived. Each unit's surviving fraction is applied to the troops this cohort gave
    that unit, summed over the units it fed, over what it gave in all."""
    gave = [(unit, troops) for unit, c, troops in drawn if c == cohort]
    return _share(sum(troops * left[unit] for unit, troops in gave), sum(troops for _unit, troops in gave), scale)


def _cohort_fraction(drawn, fraction, cohort):
    """B19.58: the troops-weighted mean of `fraction` (a unit's name to a fraction of that unit's men) over the units a cohort fed, each by the
    troops the cohort gave it (`OrderOfBattle.drawn`): the part's share of its own men a quantity of its units' covers, unquantised."""
    gave = [(unit, troops) for unit, c, troops in drawn if c == cohort]
    return sum(troops * fraction[unit] for unit, troops in gave) / max(1.0, sum(troops for _unit, troops in gave))


def _unit_stamina(army, slot):
    """B22.03 (`16_PESSIMIST_MB_one_stamina_ledger` step 2, `Army.agg_stamina` taken per unit): the density-weighted mean stamina of the live column blocks of the unit at `slot` of `army`,
    as a share of `STAMINA_MAX`; 1.0 where the engine keeps no column grid (`PER_CELL` off) or no block of the unit is alive. The ledger is `_ColBlock.stamina`, the one store."""
    blocks = [b for b in (getattr(army, 'col_grid', None) or ()) if b.col[0] == slot and b.alive()]
    total = sum(b.density for b in blocks)
    return 1.0 if total <= 0 else max(0.0, min(1.0, sum(b.stamina * b.density for b in blocks) / total / STAMINA_MAX))


def _ended(routed, rallied, withdrew, gave_ground):
    """B22.03: a part's end state word (`inputs.PART_ENDED`). A part that rallied rallied whatever else it did; one still broken is `routed`; of the rest, `withdrew` (every unit left
    under its own `retreat_at` order) before `gave_ground` (a stand draw gave it)."""
    return 'rallied' if rallied else 'routed' if routed else 'withdrew' if withdrew else 'gave_ground' if gave_ground else 'stood'


def _captured_of(taken, chased):
    """B19.60: a part's `captured`, the share of the men a chase felled that were taken alive, from the fraction of its men taken and the fraction felled; 0 where none was felled."""
    return min(1.0, taken / chased) if chased > 0 else 0.0


def _person_namer(members, owners):
    """B17.03: how the `person` arm names the parts of its side, for `_run_and_grade`. A part is one member and his unit or units
    (B17.16: `owners[i]` is the index into `members` of the person the unit at index `i` is), named by the cohort rule
    (`_cohort_namer`): his share is his units' survivors over his units' start, and he is routed when every unit of his routed.
    `(parts, credit)`, the parts in `members`' order and the id the engine's `(side, unit index)` order of breaking credits for each
    unit index."""
    def name(army, scale):
        parts = []
        for k, pid in enumerate(members):
            mine = [sub for sub, o in zip(army.units, owners) if o == k]
            start = max(1.0, sum(sub._start_troops for sub in mine))
            chased = sum(sub.pursuit_lost for sub in mine)
            routed = all(bool(sub.routed) for sub in mine) or army.rallied
            held = [(sub, _unit_stamina(army, slot)) for slot, (sub, o) in enumerate(zip(army.units, owners)) if o == k]
            parts.append(PartOutcome(pid, _share(sum(sub.cur_troops for sub in mine), start, scale), routed, gave_ground=any(sub.gave_ground for sub in mine),
                                     pursuit_loss=chased / start, rallied=army.rallied,
                                     captured=_captured_of(sum(sub.captured_men for sub in mine), chased),
                                     stamina_left=sum(st * sub._start_troops for sub, st in held) / start,
                                     ended=_ended(routed, army.rallied, all(bool(sub.conceded) for sub in mine), any(sub.gave_ground for sub in mine))))
        return tuple(parts), tuple(members[o] for o in owners)
    return name


def _cohort_namer(oob):
    """B17.03: how an army (an order of battle) names the parts of its side. A part is a COHORT: each of the order's units
    surviving fraction (`cur_troops / _start_troops`) is applied to the troops each cohort gave it (`OrderOfBattle.drawn`) and
    summed per cohort (`_cohort_share`); a cohort is routed when every unit it fed routed. A unit's break is credited to the cohort
    that gave it the most troops (the first, on a tie): the part that broke the line, by the engine's order of breaking."""
    def name(army, scale):
        left = {row.name: sub.cur_troops / max(1.0, sub._start_troops) for row, sub in zip(oob.units, army.units)}
        out = {row.name: bool(sub.routed) for row, sub in zip(oob.units, army.units)}
        gave = {row.name: bool(sub.gave_ground) for row, sub in zip(oob.units, army.units)}   # B19.54: a unit's stand draw gave ground
        chased = {row.name: sub.pursuit_lost / max(1.0, sub._start_troops) for row, sub in zip(oob.units, army.units)}   # B19.58: the fraction a chase felled
        taken = {row.name: sub.captured_men / max(1.0, sub._start_troops) for row, sub in zip(oob.units, army.units)}   # B19.60: the fraction of it taken alive
        tired = {row.name: _unit_stamina(army, slot) for slot, row in enumerate(oob.units)}                            # B22.03: the share of full stamina each unit ended with
        conceded = {row.name: bool(sub.conceded) for row, sub in zip(oob.units, army.units)}                          # a unit that left in good order under its own `retreat_at`
        parts = tuple(PartOutcome(c, _cohort_share(oob.drawn, left, c, scale),
                                  all(out[unit] for unit, cohort, _t in oob.drawn if cohort == c) or army.rallied,
                                  gave_ground=any(gave[unit] for unit, cohort, _t in oob.drawn if cohort == c),
                                  pursuit_loss=_cohort_fraction(oob.drawn, chased, c), rallied=army.rallied,
                                  captured=_captured_of(_cohort_fraction(oob.drawn, taken, c), _cohort_fraction(oob.drawn, chased, c)),
                                  stamina_left=max(0.0, min(1.0, _cohort_fraction(oob.drawn, tired, c))),
                                  ended=_ended(all(out[unit] for unit, cohort, _t in oob.drawn if cohort == c) or army.rallied, army.rallied,
                                               all(conceded[unit] for unit, cohort, _t in oob.drawn if cohort == c),
                                               any(gave[unit] for unit, cohort, _t in oob.drawn if cohort == c)))
                      for c in oob.cohorts)
        credit = tuple(max((r for r in oob.drawn if r[0] == row.name), key=lambda r: r[2], default=(None, None, 0))[1]
                       for row in oob.units)
        return parts, credit
    return name


#: The troop type a side with no order of battle fights as, once the OTHER side has one. It is the nearest canonical
#: stand-in for `_MVP_SUBUNIT_SHAPE`'s bare 'infantry' (which has no stat preset): one line of light infantry, sized by
#: the side's headcount. NOT `levy`, though a levy is what a side that raised nothing could call up: measured at 300 a
#: side over twelve seeds, a levy line closes to contact in 0 of them and every other infantry or mounted type in 11-12
#: (`Army` discipline 1), so a levy fallback would make a field against a headcount side a standing-still draw. [ASSUMPTION; medium; Jordan to correct -- ED-IN-0306 phase 5 gives every faction a real
#: preset order of battle, after which this fallback is reached only by a hand-built record.]
_HEADCOUNT_LINE_TYPE = 'light_infantry'


def _oob_unit(oob, weight, side, morale_start, foe=None):
    """The Army for a side when the field carries orders of battle (ED-IN-0306). `oob` None -> a single
    `_HEADCOUNT_LINE_TYPE` `UnitRow`, so both sides deploy by the same rule. Its size is the most the side's
    `weight` could put under arms, `under_arms_cap(weight)` (`troop_types/recruitment.py`), NOT the bare weight:
    an order of battle counts troops (a weight-12 cohort raises up to 12,000) and a season weight counts households,
    so a side left at its weight would meet a hundred troops with twelve. [ASSUMPTION; medium; Jordan to correct;
    revert: `max(float(weight), _MIN_TROOPS)`, and a headcount side is a tenth the army it could muster.]
    Built with `faction` 'A'/'B', the engine's deployment convention, rather than `_weighted_unit`'s side names:
    the sides must start on opposite rows, which the single-line path's shared (8, 12) never needed. `foe` is the other side's order of battle
    (None for a headcount side, which carries no missile arm), read by the approach rule of an `auto` formation."""
    if oob is None:
        # B17.16: the headcount line is cut into units as every headcount side is (`_cut`), named `line`, `line_2`, ...
        sizes, _owners = _cut([max(float(under_arms_cap(weight)), _MIN_TROOPS)])
        oob = OrderOfBattle(tuple(UnitRow(_line_name(i), _HEADCOUNT_LINE_TYPE, t)
                                  for i, t in enumerate(sizes)))
    return _build_oob_unit(oob, f'side_{side.lower()}', side, morale_start=morale_start, foe=foe)


# ─── B20.03 (MGR §4): ONE COMMANDER'S ACTION AT EACH WINDOW OF THE SAME CALL ──────────────────────────────────────────────
#: What a commander may do at a window (MGR §4's table): fire a `signal`, give an improvised `order` to one unit, `rally` one unit, `withdraw`
#: the army, or do `none`. One action a window, per side. B20.09 (MNV section 2): the three LULL actions join them, legal only in a lull (`LULL_KINDS`),
#: the pause between two bouts, which is a window like the others and is counted among them: `relieve` (two units exchange lines: `unit` is the one that
#: relieves, `arg` the name of the one it relieves), `reform` (`unit` takes a new formation, `arg` is `{shape, depth, width}`) and `commit` (`unit`, held in
#: reserve, takes its place in the line).
LULL_KINDS = ('relieve', 'reform', 'commit')
WINDOW_KINDS = ('signal', 'order', 'rally', 'withdraw', 'none') + LULL_KINDS


@dataclass(frozen=True)
class FieldWindowView:
    """One side's own view at a window, built by the module and never a `Unit` (a decider is handed plain values only). `window` is 1-based and
    counts the field's windows across its bouts; `side` is 'A' (the attacker) or 'B'. `units` is one row for each of the side's own units,
    in unit order: `(name, share, routed, in_contact, in_hand, orders_pending, reach_steps, steady, officer_pool)` -- `share` its men now on the field's body scale
    (`_share`), `in_contact` whether an enemy unit is in contact with it (the whole of what a decider learns of the other side), `in_hand` the
    arm it holds (None: no unit carries one until B31), `orders_pending` how many of its standing orders have not fired. B20.16 (27D-2): `reach_steps` the
    whole distance steps from the commander's post to the unit, by `contact._distance_steps`, the function the obedience draw reads (never a second rule);
    `steady` `'disciplined' | 'ordinary' | 'unsteady'`, `contact.steadiness` of the unit's Discipline; `officer_pool` the dice of the unit's officer AS THE
    COMMANDER BELIEVES THEM, copied from `MassBattleInput.officer_pools` (`None`: unknown, he holds no claim of that officer, or the unit has none),
    never read off `Unit.officer_record`, whose score is the officer's own. A unit with no name
    is `line`, `line_2`, ... as a headcount side's units are named on an order of battle's field (`_oob_unit`). `signals_fired` is the signals
    this side has fired, sorted. `lull` is True at the window the lull between two bouts is (the only window the three lull actions are legal at)."""
    window: int
    side: str
    units: tuple
    signals_fired: tuple
    lull: bool = False


@dataclass(frozen=True)
class CommanderAction:
    """What a commander does at a window. `kind` is one of `WINDOW_KINDS`; `unit` names the unit an `order`, a `rally` or a lull action is for (a name in the
    side's `FieldWindowView.units`); `arg` is the signal's name (`signal`), one behaviour dict of `ORDER_BEHAVIOURS` (`order`), the name of the unit relieved
    (`relieve`) or the new formation `{shape, depth, width}` (`reform`). B20.16: `reasons` is what the chooser says moved it, opaque to the module, never read by
    it and returned untouched in `FieldOutcome.interventions` (the action is kept whole); `()` is none given."""
    kind: str
    unit: Optional[str] = None
    arg: Any = None
    reasons: tuple = ()


def _line_name(i):
    """The name of the `i`th unit of a side that has none of its own: `line`, `line_2`, ... by place."""
    return 'line' if i == 0 else f'line_{i + 1}'


def _unit_labels(army):
    """The name each of `army`'s units goes by in a view and in an action: its own, else `line`, `line_2`, ... by place (`_oob_unit`'s)."""
    return tuple(a.name or _line_name(i) for i, a in enumerate(army.units))


def _window_view(window, side, army, touching, scale, lull=False, pools=()):
    """`side`'s `FieldWindowView`: plain values read off its own units (`touching` is the ids of the units an enemy unit is in contact with; `pools` is
    `MassBattleInput.officer_pools` for this side, `((unit name, believed pool), ...)`, copied in and never read off a unit's own officer record, B20.16).
    `reach_steps` is the one distance rule the obedience draw reads, from the commander the side has (`_DEFAULT_ROLLER`'s no-post reading where it has none)."""
    believed = dict(pools)
    roller = army.commander if army.commander is not None else _DEFAULT_ROLLER
    rows = tuple((label, _share(a.troop_total(), getattr(a, '_start_troops', 0) or a.troop_count, scale), bool(a.routed), id(a) in touching,
                  getattr(a, 'in_hand', None), len(a.orders) - a._order_idx, _distance_steps(roller, a, army), steadiness(a), believed.get(label))
                 for label, a in zip(_unit_labels(army), army.units))
    return FieldWindowView(window, side, rows, tuple(sorted(army.fired_signals)), lull)


def _unit_named(army, name, kind):
    labels = _unit_labels(army)
    if name not in labels:
        raise ValueError(f"CommanderAction {kind!r}: unit {name!r} is not one of this side's units {labels}")
    return army.units[labels.index(name)]


def _apply_window_action(action, army, t, foe=None, lull=False):
    """Apply one `CommanderAction` to `army` at the window ending tick `t`, by the primitive each names (MGR §4's table), refusing a malformed one
    by name. `signal` adds the name to the army's `fired_signals` (every order waiting on it fires, on every unit; each unit's own order on it is
    drawn by `check_orders`, one draw per unit waiting on it, as 27_MB_A section 3's second row says -- the signal itself is not drawn a second
    time); `order` is `contact.give_order`, the obedience draw on the commander and then the unit's officer, then the one site an order takes
    effect (B20.08); `withdraw` sets `_RETREAT_BEHAVIOUR` on every unit; `rally` is `_window_rally`, its own draw on the commander's `command`
    (MGR §4; neither is drawn again through `obey`, B20.08's reading of U-12). `foe` is the other army, for `give_order`'s `in_contact` term.
    B20.09: a lull action (`LULL_KINDS`) is legal only in a lull (`lull` True, the window `_run_and_grade` opens between two bouts) and refused by name at
    any other; each is drawn as an order (`give_order`, B20.08's call to `obey`) over the behaviour `_lull_behaviour` builds."""
    if not isinstance(action, CommanderAction) or action.kind not in WINDOW_KINDS:
        raise ValueError(f"a decider returns a CommanderAction of kind {WINDOW_KINDS}; got {action!r}")
    if action.kind == 'none':
        return
    if action.kind in LULL_KINDS and not lull:
        raise ValueError(f"CommanderAction {action.kind!r} is legal only in a lull, the pause between two bouts, not at a window inside a bout")
    if action.kind == 'signal':
        Order('immediate', {'fire_signal': action.arg})      # the engine's own check of a signal's name (a non-empty str)
        army.fired_signals.add(action.arg)
    elif action.kind == 'order' or action.kind in LULL_KINDS:
        sub, behaviour = _action_order(action, army)
        give_order(army, sub, behaviour, t, foe)
    elif action.kind == 'withdraw':
        for sub in army.units:
            _apply_order(army, sub, Order('immediate', dict(_RETREAT_BEHAVIOUR)), t)
    else:
        _window_rally(army, _unit_named(army, action.unit, 'rally'), t)


def _action_order(action, army):
    """`(the unit, the behaviour)` a window action that is an order to one unit hands `give_order`: an `order`'s `arg` checked as a standing order is, or a lull action's
    `_lull_behaviour`; None for the actions that are no order to one unit (`signal`, `withdraw`, `rally`, `none`). The one place an action becomes an order: `_apply_window_action`
    applies it and `armyrecord.window_odds` reads its odds off it."""
    if action.kind == 'order':
        (_trigger, behaviour), = validate_standing_orders([('immediate', action.arg)], 'CommanderAction order')
        return _unit_named(army, action.unit, 'order'), behaviour
    if action.kind in LULL_KINDS:
        sub = _unit_named(army, action.unit, action.kind)
        return sub, _lull_behaviour(action, army, sub)
    return None


def _lull_behaviour(action, army, sub):
    """The behaviour a lull action orders `sub` to take (B20.09), refusing by name what cannot be done. `relieve`: `{relieve: the unit relieved}` (`action.arg`
    names another of the army's units; neither may have routed or lost its order); `reform`: `{reform: {shape, depth, width}}` as `Order` checks it
    (applied as no change of shape until B31); `commit`: the release of a unit held in reserve (`reserve` among its instructions, or a posture of `hold`):
    its `reserve` instruction dropped and, if it held, the posture `balanced`, which is a unit in the line. A unit that is not held is refused. In a lull a
    reform costs no ticks and a relief moves nothing but the units."""
    if sub.routed or sub.disordered:
        raise ValueError(f"CommanderAction {action.kind!r}: unit {action.unit!r} has {'routed' if sub.routed else 'lost its order'} and takes no order")
    if action.kind == 'relieve':
        other = _unit_named(army, action.arg, 'relieve')
        if other is sub or other.routed or other.disordered:
            raise ValueError(f"CommanderAction 'relieve': {action.unit!r} cannot relieve {action.arg!r} (itself, or a unit routed or out of order)")
        return {'relieve': other}
    if action.kind == 'reform':
        return {'reform': action.arg}
    if 'reserve' not in sub.instructions and sub.eff_stance != 'hold':
        raise ValueError(f"CommanderAction 'commit': unit {action.unit!r} is not held in reserve")
    behaviour = {'instructions': tuple(i for i in sub.instructions if i != 'reserve')}
    if sub.eff_stance == 'hold':
        behaviour['stance'] = 'balanced'
    return behaviour


def _window_rally(army, sub, t):
    """THE COMMANDER'S RALLY OF ONE UNIT: his pool (`contact.command_roll`) against `obey.task + RALLY_OB`, on a keyed draw of the field, the bout, the
    tick, the side and the unit (A-30: no other draw moves it, and the field's stream is not drawn from). Success or better restores the unit's
    morale to its start (`Unit.pull_morale`, which caps at `eff_morale_start`). A commander who is out (`command <= 0`) and a unit already
    routed do not roll: a routed unit's rally is the end-of-field draw (`orchestration.rally_roll`). [ASSUMPTION: `orchestration.rally_check` is
    an empty hook that stays empty (16_PESSIMIST_MB_rout_has_two_exits step 1), so this is the draw `rally_roll` makes, on the unit and at `RALLY_OB`
    with no armour step, and Success restores all the deficit -- basis: MGR §4 asks "a draw on the commander's `command` skill restoring morale
    toward its start"; reversible: this function.]"""
    if army.command <= 0 or sub.routed:
        return
    labels = _unit_labels(army)
    name = labels[next(i for i, u in enumerate(army.units) if u is sub)]     # by identity, as `_report` and `_note_fired` find a unit (a dataclass `==` would read two alike units as one)
    key = _draw.H2(rngsource.get().key, f"window_rally|{getattr(army, '_bout', 0)}|{t}|{army.faction}|{name}")
    net, obstacle = command_roll(army, RALLY_OB, rng=_draw.seeded(key))
    trace_event('draw', tick=t, side=army.faction, unit=name, kind='rally', band=degree_label(net, obstacle))
    if degree_from_net(net, obstacle) in (Degree.OVERWHELMING, Degree.SUCCESS):
        sub.pull_morale(max(0, sub.eff_morale_start - sub.eff_morale))


def _scripted_actions(interventions):
    """`MassBattleInput.interventions` as `{(side, window): action}`, refusing by name an entry that is not `(side, window, CommanderAction)`, a side
    that is not 'A' or 'B', a window that is not a whole number from 1, and a second action for one side at one window (one action a window)."""
    scripted = {}
    for i, entry in enumerate(interventions):
        if not (isinstance(entry, tuple) and len(entry) == 3 and isinstance(entry[2], CommanderAction)):
            raise ValueError(f"interventions[{i}]: expected (side, window, CommanderAction); got {entry!r}")
        side, window, action = entry
        if side not in ('A', 'B') or not isinstance(window, int) or isinstance(window, bool) or window < 1:
            raise ValueError(f"interventions[{i}]: side is 'A' or 'B' and window a whole number from 1; got ({side!r}, {window!r})")
        if (side, window) in scripted:
            raise ValueError(f"interventions[{i}]: side {side!r} already acts at window {window} (one action a window)")
        scripted[(side, window)] = action
    return scripted


def _duel_contacts(duel, by_pair, window, tick, unit_a, unit_b, frame, unresolved):
    """B30.03 (A-4, MGR §7): THE OFFICERS' DUEL CONTACTS OF ONE WINDOW. Each pair of units in contact whose two units carry an officer, and for which the host handed a
    `PersonalCombatInput` (`duel_inputs`, by the two units' names), fights ONE round, called as `duel(DuelRoundInput, rng)` -- `duel` is the entry `nested_entry` handed the
    host, which this module never names. THE ROUND'S DRAW IS KEYED `H(field_key, window, pair)` (A-30): it takes nothing from the field's stream, so the field's own draws are the
    same whether or not a `duel` was handed in. The two `DuelState`s, the round number and the measure the last round ended in are held in `frame` (this field's, one entry a pair),
    never on an attribute. A refusal (a result that is not a `DuelRoundOutcome`: the `ContestError` of the depth cap) leaves the contact as it was and is added to `unresolved`, no
    draw taken and nothing traced. A pair whose round felled or yielded an officer fights no more rounds; the officer's UNIT, and no other, loses morale (`_officer_falls`).
    The round is a `duel` draw event on the trace (`report.draws`), its band the round's `ended_by`."""
    labels = tuple(_unit_labels(army) for army in (unit_a, unit_b))
    name = lambda army, labs, atom: labs[next(i for i, u in enumerate(army.units) if u is atom)]
    seen = set()
    for contact in find_contacts(unit_a, unit_b):
        atoms = (contact['atom_a'], contact['atom_b'])
        if (id(atoms[0]), id(atoms[1])) in seen or any(getattr(a, 'officer_record', None) is None or a.routed for a in atoms):
            continue
        seen.add((id(atoms[0]), id(atoms[1])))
        pair = (name(unit_a, labels[0], atoms[0]), name(unit_b, labels[1], atoms[1]))
        fighters = by_pair.get(pair)
        book = frame.setdefault(pair, dict(states=(DuelState(), DuelState()), round=0, closed=False, over=False))
        fell = frame.setdefault('fell', set())      # the officers fallen, by person: one officer, one fall, whatever pairs his unit(s) are in (unit names repeat across armies)
        if fighters is None or book['over'] or fell & set(fighters.claimants):
            continue
        rng = _draw.seeded(_draw.H2(rngsource.get().key, f"duel|{window}|{pair[0]}|{pair[1]}"))
        out = duel(DuelRoundInput(fighters=fighters, states=book['states'], plans=({}, {}), round=book['round'] + 1, prev_closed=book['closed']), rng)
        if not isinstance(out, DuelRoundOutcome):
            unresolved.append((window, pair[0], pair[1], out))
            continue
        book.update(states=out.states, round=book['round'] + 1, closed=out.closed)
        trace_event('draw', tick=tick, side='A', unit=pair[0], kind='duel', band=out.ended_by)
        for person in (out.felled, out.yielded):
            if person is not None:
                book['over'] = True
                fell.add(person)
                _officer_falls(atoms[fighters.claimants.index(person)])


def _officer_falls(atom):
    """MGR §7: an officer felled or yielded erodes HIS UNIT's morale by `cascade_morale_hit`'s amount (`ROUT_CONTAGION_MORALE_HIT`, the one discrete hit the module has) over
    that unit's own Discipline (never flat; a Discipline under 1 reads as 1). `Army.cascade_morale_hit` is the whole army's, so the unit's own write is used: `erode_morale`, the
    owner of the relative write, which on a unit holding cell morale (every unit the field builds) moves that unit's cells and no other unit and not the army."""
    atom.erode_morale(ROUT_CONTAGION_MORALE_HIT / max(atom.eff_discipline, 1))


def _window_hook(decide, interventions, unit_a, unit_b, scale, officer_pools=((), ()), duel=None, duel_inputs=()):
    """The `on_window` of one field (`run_battle`'s, called at each window of every bout; `_run_and_grade` calls it once more at each lull with `lull=True`,
    B20.09) and the list it fills with the actions taken, `(side, window,
    action)` in the order taken, a `none` not among them (B20.04: `FieldOutcome.interventions`). WITH a decider each side's view is built in turn (both
    built before either action is applied, so neither commander sees the other's act of this window), the decider is called and its one action
    applied; WITHOUT one the actions `interventions` lists for the window are applied, side A's then side B's, and no view is built. The count of
    windows runs on through the field's bouts. `decide` draws nothing from the field's stream; whatever it returns is refused by name if malformed.
    Neither a decider nor a listed action: no hook, the field as it was. B30.03: a `duel` with `duel_inputs` is a hook of its own (`_duel_contacts`, at a window inside a
    bout and not at a lull, after the commanders' actions); the contacts it could not resolve are the third element returned, `(window, attacker unit, defender unit, refusal)`."""
    taken, unresolved, frame = [], [], {}
    wants_duel = duel is not None and bool(duel_inputs)
    by_pair = dict(duel_inputs)      # once a field, not once a contact
    if decide is None and not interventions and not wants_duel:
        return None, taken, unresolved
    scripted = {} if decide is not None else _scripted_actions(interventions)
    count = [0]

    def on_window(t, lull=False):
        count[0] += 1
        armies = (('A', unit_a), ('B', unit_b))
        if decide is None:
            chosen = [(side, army, scripted.get((side, count[0]))) for side, army in armies]
        else:
            pairs = find_contacts(unit_a, unit_b)
            touching = (({id(p['atom_a']) for p in pairs}), ({id(p['atom_b']) for p in pairs}))
            views = [_window_view(count[0], side, army, touched, scale, lull, pools)
                     for (side, army), touched, pools in zip(armies, touching, officer_pools)]
            chosen = [(side, army, decide(view)) for (side, army), view in zip(armies, views)]
        for side, army, action in chosen:
            if action is None:
                continue
            _apply_window_action(action, army, t, unit_b if army is unit_a else unit_a, lull)
            if action.kind != 'none':
                taken.append((side, count[0], action))
        if wants_duel and not lull:
            _duel_contacts(duel, by_pair, count[0], t, unit_a, unit_b, frame, unresolved)
    return on_window, taken, unresolved


def _run_and_grade(unit_a, unit_b, terrain, rng, scale, walls_dr=None, namers=(None, None), max_bouts=1, decide=None, interventions=(), officer_pools=((), ()), duel=None, duel_inputs=()):
    """`run_battle` plus the finished field's typed outcome (`_grade`; `resolve_field` is its only caller).

    `walls_dr` (plan position `20-v`, `H-150`): the strength of the WALLS row, on A.9's DR scale. `None` -- the
    default -- is A.9's own number, `terrain.WALLS_DEFENDER_DR`, read here and never copied, the full cover; an int
    overrides it for the one call (the season's `field_walls_dr` fixture, swept 3 / 0 / 1: full cover, none, a third).

    ⚠ CAVEATS THAT BIND THIS PATH.
    DETERMINISM: `rng` is scoped over the battle by `rngsource.using`; the canon engine drew from the
    global `random` module at seven sites, so without that holder a seeded run is unpinnable.
    TERRAIN: UPHILL, RIVER_CROSSING and WALLS are applied (UPHILL's two A.9 clauses fully; NARROW_PASS
    is identified and applies nothing, see below); the attacker is `unit_a`, the defender `unit_b`.
    FOREST_BROKEN's speed half is INERT -- nothing on this path reads `.speed` (who pursues is `orchestration.may_pursue`'s, B19.56, from the
    troop registry, not the speed tier; the multi-unit loop of `systems/mass_battle/sim/multi.py` is not reachable from here).
    WALLS (plan position `20-iv`, the garrisoned march target) sets the DEFENDER's `cover` (B19.12, MBA §1.4: the factor on the
    duel rounds its front men fight a tick, read by the contact draw), scaled by `walls_dr` against `terrain.WALLS_DEFENDER_DR`;
    mutating it here is the same in-place shape the speed half uses. WALLS' other clauses, "no flanking; Slow cannot
    advance", are NOT applied: this engine's one-subunit season units have no flank or advance order to
    forbid. UPHILL and RIVER_CROSSING (MB-05) are dice rows: their A.9 dice go onto
    `Army.terrain_off_d`/`terrain_def_d` (`terrain.py`'s constants, which say how a die reaches the
    engine -- `config.SIGMA_PER_D`, calibrated debt); RIVER_CROSSING also steps the crosser one
    `SPEED_TIERS` slower (inert, as forest's is). NARROW_PASS is identified and NOT applied, and it is
    not a deferral: "1 engagement per side; Fibonacci impossible" restricts how many units engage and
    the Concentration tactic, and a season unit is ONE subunit with no tactic -- both clauses already
    hold on every field this function fights, so applying them would change nothing. NO VERDICT: this returns
    the typed outcome (each side's share and flags) and decides nothing; the host's `field_degree` reads it.

    Takes `rng` directly rather than a `world`-shaped object -- this is the only thing either
    caller ever reads off `world`, so narrowing the parameter to what is actually used means
    `resolve_field` (which has no `World`, only a bare `rng`) needs no adapter object to satisfy
    an attribute it does not otherwise have.

    B17.03: `scale` is the body scale each share is quantised onto (`_share`). `namers` is `(attacker's, defender's)`, each `None`
    (a headcount side, which names no part) or the side's namer (`_person_namer`, `_cohort_namer`), read off the units AFTER the
    battle; `run_battle`'s `broke` (its order of breaking) names the part that broke first on each side."""
    if terrain == FOREST_BROKEN:
        if unit_a.speed == 'Fast':
            unit_a.speed = 'Standard'
        if unit_b.speed == 'Fast':
            unit_b.speed = 'Standard'
    elif terrain == WALLS:
        # [B19.12, MBA §1.4] Walls are the defender's COVER on the contact draw's exposure, not armour: "`WALLS_DEFENDER_DR = 3`
        # becomes `cover: 0.5`" (`troops.yaml: contact.exposure.cover.walls`, `contact_draw.COVER_WALLS`). The season's `walls_dr`
        # sweep keeps its arms by scaling the cover's deficit linearly: `walls_dr` 3 (A.9's, the default) is the full cover, 0 is the
        # open field (cover 1), 1 a third of it. [ASSUMPTION: linear in the DR it replaces -- basis: the sweep's arms (3 / 0 / 1) must
        # still read the walled field, the open field and a weaker wall; reversible: this line]. `dr` is no longer touched: the
        # contact draw reads armour from the troop row, never a subtracted DR.
        walls = WALLS_DEFENDER_DR if walls_dr is None else walls_dr
        unit_b.cover = max(0.0, 1.0 - (1.0 - COVER_WALLS) * walls / WALLS_DEFENDER_DR)
    elif terrain == UPHILL:
        unit_a.terrain_off_d += UPHILL_ATTACKER_OFF_D
        unit_b.terrain_def_d += UPHILL_DEFENDER_DEF_D
    elif terrain == RIVER_CROSSING:
        unit_a.terrain_off_d += RIVER_CROSSING_OFF_D
        unit_a.speed = SPEED_TIERS[max(0, SPEED_TIERS.index(unit_a.speed) - 1)]

    ticks, broke, bouts, dropped = 0, [], 0, 0.0
    on_window, taken, unresolved = _window_hook(decide, interventions, unit_a, unit_b, scale, officer_pools, duel, duel_inputs)    # B20.03/B20.04: no decider and nothing listed, no window
    with rngsource.using(rng), tracing(spatial=False) as trace:    # B20.05: opened here, closed before this returns; the report reads it (`_report`)
        # [B19.22] A FIELD IS BOUTS WITH LULLS, and this is the one loop of them (`resolve_field` is `_run_and_grade`'s only caller).
        # A bout is `run_battle`'s one engagement turn; its draws are keyed by the bout `run_battle` counts on both armies. What
        # the loop carries from bout to bout is the armies' troops, stamina and morale, which are the two `Army`s held in this
        # frame -- nothing is held by the host. A later bout is fought when the one before ended with neither side out (rout or
        # concession: the field is still drawn) and `max_bouts` is not spent; the lull between two rests the columns by the ledger's one lull rule, fires the
        # units' `in_lull` standing orders and opens one commander's window (B20.09; a decider's other `CommanderAction`s are taken at the windows inside a
        # bout, B20.03). `max_bouts` 1 is one `run_battle` and no lull: the field as it was.
        for bout in range(1, max_bouts + 1):
            # [canonical: mass_battle_v30.md §A.7 — 18-tick battle (3 phases x 6), the canon engine's own default]
            trace_event('bout', n=bout)    # B20.23: where a bout begins, for the report's draws (no RNG; a no-op outside a trace)
            ran = run_battle(unit_a, unit_b, max_ticks=18, on_window=on_window)   # [JUSTIFIED: the bout's tick bound is unchanged from before B20.03 (`max_ticks=18`); `on_window` is the only new argument]
            bouts, ticks = bout, ticks + ran['turns']
            broke += [b for b in ran['broke'] if b not in broke]
            dropped += ran['truncated_troops']    # B20.07 (R-29): `run_battle`'s battle-scoped count; `ran` is the last bout's alone
            if (unit_a.routed or unit_b.routed or unit_a.rallied or unit_b.rallied   # B19.58: a rallied side left the field and does not re-enter it
                    or unit_conceded(unit_a) or unit_conceded(unit_b)):
                break
            if bout < max_bouts:
                between_turn_recovery(unit_a)
                between_turn_recovery(unit_b)
                # [B20.09] THE LULL IS OPEN (the bout ended drawn, neither side out, and the loop goes on): the units' `in_lull` standing orders fire (`check_orders`
                # with `lull`, tick 0, the tick before the next bout's first, so a late order is due at its tick 1 and the draw is keyed on the bout that ended), then
                # the commander's window, the same hook a bout's windows are, called with `lull=True` (the three lull actions are legal there and nowhere else).
                # Neither runs on a field of one bout (no lull), and with no `in_lull` order and no hook this adds no draw and moves no state.
                check_orders(unit_a, 0, (), lull=True)
                check_orders(unit_b, 0, (), lull=True)
                if on_window is not None:
                    on_window(0, lull=True)
    ran = dict(ran, broke=broke, turns=ticks)

    named = [((), ()) if namer is None else namer(army, scale) for namer, army in zip(namers, (unit_a, unit_b))]
    first = tuple(next((credit[i] for who, i in ran['broke'] if who == side and i < len(credit)), None)
                  for side, (_parts, credit) in zip('AB', named))
    return _grade(unit_a, unit_b, scale, ran['turns'], tuple(parts for parts, _credit in named), first, bouts=bouts, interventions=tuple(taken),
                  report=_report(trace, unit_a, unit_b, scale, dropped, bouts), unresolved_contacts=tuple(unresolved))


def _report(trace, unit_a, unit_b, scale, dropped=0.0, bouts=1):
    """B20.05 (SCN §D): the field's `FieldReport`, read off the engine's own trace (`resolution.tracing()`, opened by `_run_and_grade` over the
    whole field): what each phase cost each side. Pure reading, no draw. A phase is six ticks (`TICKS_PER_PHASE`), `(tick - 1) // 6`, and the phases of
    every bout fold onto the same three. `casualty` events (an attributed hp loss, melee, volley or pursuit) give a side's loss, summed to a phase and
    quantised the one way the module does (`_share`) at each phase's end, so a side's phases add to `scale - share` exactly; `broke` events (a unit
    named broken, `battle_loop._note_breaks`) its parts broken; `melee` events (one per exchange, in the tick the last `tick` event opened) their
    two `arc` fields (a side's mean octagon multiplier over its contact cells), a phase's mean of them at the flank's multiplier or above being a side
    struck on the flank or rear (`_flanked`). B20.06: `order` events (a standing order applied) give `orders_fired`, `(tick, unit, trigger)`
    in the order applied, the unit named as a window names it (`_unit_labels`). The phases run from 0 to the last one the trace has an event in; a field with none has no phases. B20.07 (R-29): `dropped` is `run_battle`'s `truncated_troops`
    summed over the field's bouts (troops in depth groups past `MAX_SUB_PHASES`, which fight no tick), `truncated_troops` its nearest whole number.
    B20.23 (27_MB_C 27C-1; 26 §3): `draw` events (a named draw, B19.06's sites) give `draws`, `(bout, tick, side, unit, kind, band)` in the order they fell, the
    bout counted by the `bout` event `_run_and_grade` opens each with (a draw before the first is bout 1: none is); `minutes` is `bouts` times the troop file's
    `deployment.scale.bout_minutes`. The pair's roll and the cells' breakpoints are no `draw` event and so are not listed (B19.06 traced the named sites only)."""
    lost, broke, arcs, last, tick, fired, drawn, bout = {}, {}, {}, -1, 0, [], [], 1
    labels = {'A': _unit_labels(unit_a), 'B': _unit_labels(unit_b)}
    for ev in trace:
        cat = ev['cat']
        if cat == 'tick':
            tick = ev['t']
            continue
        if cat == 'bout':
            bout = ev['n']
            continue
        if cat == 'draw':                  # B20.23: one event per named draw (`trace_event('draw', ...)` at B19.06's sites); it opens no phase
            drawn.append((bout, ev['tick'], ev['side'], ev['unit'], ev['kind'], ev['band']))
            continue
        if cat == 'order':                 # B20.06: one event per standing order applied (`contact._note_fired`); it opens no phase
            fired.append((ev['t'], labels[ev['side']][ev['ix']], ev['trigger']))
            continue
        if cat == 'casualty':
            side, t = ev['faction'], ev['t']
        elif cat == 'broke':
            side, t = ev['side'], ev['t']
        elif cat == 'melee':
            phase = (tick - 1) // TICKS_PER_PHASE
            for side, arc in (('A', ev['arc_a']), ('B', ev['arc_b'])):
                total, n = arcs.get((phase, side), (0.0, 0))
                arcs[phase, side] = (total + arc, n + 1)
            last = max(last, phase)
            continue
        else:
            continue
        phase = (t - 1) // TICKS_PER_PHASE
        last = max(last, phase)
        if cat == 'casualty':
            lost[phase, side] = lost.get((phase, side), 0.0) + ev['delta']
        else:
            broke[phase, side] = broke.get((phase, side), 0) + 1
    ends = {}
    for side, unit in (('A', unit_a), ('B', unit_b)):
        total, share = 0.0, scale
        for phase in range(last + 1):
            total += lost.get((phase, side), 0.0)
            after = _share(unit.hp_max - total, unit.hp_max, scale)
            ends[phase, side], share = share - after, after
    return FieldReport(phases=tuple(
        PhaseSummary(phase, attacker=(ends[phase, 'A'], broke.get((phase, 'A'), 0)), defender=(ends[phase, 'B'], broke.get((phase, 'B'), 0)),
                     flanked=tuple(_flanked(arcs.get((phase, side))) for side in 'AB')) for phase in range(last + 1)),
        orders_fired=tuple(fired), truncated_troops=round(dropped), draws=tuple(drawn),
        minutes=bouts * _table.deployment()['scale']['bout_minutes'])


def _flanked(arc):
    """B20.05: whether a side's contact in a phase, `(sum of its arcs, exchanges)` or `None`, was on the flank or rear on the whole: the mean arc at the
    flank's own multiplier or above (`OCTAGON_DMG_MULT['YELLOW']`)."""
    return arc is not None and arc[0] >= OCTAGON_DMG_MULT['YELLOW'] * arc[1]


def _grade(unit_a, unit_b, scale, ticks, parts=((), ()), broke_first=(None, None), bouts=1, interventions=(), report=FieldReport(), unresolved_contacts=()):
    """A FINISHED battle's typed outcome (B17.03; B17.01's one reading, split out of `_run_and_grade` so it has one owner -- the walkthrough
    harness reads a run it has already fought through this, not a copy), and NO verdict. `unit_a` is the attacker. A side's share is its
    troops left over its troops at the start, `hp / hp_max`, quantised onto `scale` (`_share`: a side that took no casualty reads
    exactly `scale` and none reads above it). `ended` is `rout` when either army routed, else `concession` when a side gave the
    field up, else `time`. The band is the host's: `engine/season/seam/ladder.py::field_degree` reads `a_out = routed or conceded`
    (CP-T04-03: a side every one of whose units retreated or routed has given the field up, `unit_conceded`) and the same for the
    defender, and a side that is out with the other standing is lost; both out, or neither out when the ticks ran down, is
    drawn. `parts` and `broke_first` are `(attacker's, defender's)`.

    B19.53: each part's `fight_loss` is written here, the share of its men lost before it broke or the field ended: all it lost,
    `(scale - share) / scale` from the share the part already carries, less `pursuit_loss`, the share a chase felled after it broke
    (B19.58: the namers fill `pursuit_loss` and `rallied` off the units, `rout_exits` having written them; a part's `share` is its men after
    the chase). B19.60: the namers fill `captured` too, of the men the chase felled the share taken alive (`orchestration.captured_exits`; 0 at `stand.arm: off`), so
    it is read here beside the rest and not computed. A RALLIED side is still the field's loser (A-3): its `routed` is cleared in the
    engine, and the outcome says it routed all the same (`rallied`, it left the field). B20.05: `report` is `_report`'s, handed in by `_run_and_grade`."""
    parts = tuple(tuple(replace(p, fight_loss=max(0.0, (scale - p.share) / scale - p.pursuit_loss)) for p in side) for side in parts)
    ended ='rout' if unit_a.routed or unit_b.routed or unit_a.rallied or unit_b.rallied else (
        'concession' if unit_conceded(unit_a) or unit_conceded(unit_b) else 'time')
    return FieldOutcome(ended=ended, ticks=int(ticks), attacker=_side_outcome(unit_a, scale, parts[0], broke_first[0]),
                        defender=_side_outcome(unit_b, scale, parts[1], broke_first[1]), bouts=bouts, interventions=interventions, report=report, unresolved_contacts=unresolved_contacts)


def _side_outcome(unit, scale, parts, broke_first):
    return SideOutcome(share=_share(unit.hp, unit.hp_max, scale), routed=bool(unit.routed or unit.rallied),
                       conceded=bool(unit_conceded(unit)), parts=parts, broke_first=broke_first)


def resolve_field(inp, rng=None, *, cfg=None, troops_a=None, troops_b=None, decide=None, duel=None):
    """THE SEASON-FACING ENTRY POINT, AND THE `mass_battle` MODULE'S ENTRY (A-25, plan position `31c`) --
    `04 §C.5.1`'s roster contract, reconciled with this module's OWN requirement for an `Army` to hand
    `run_battle`.

    THE ENTRY. The composition row `mass_battle.resolve_field` (`references/module_contracts.yaml`,
    `entry: verb_call`, `verb: march`) targets this function; the registrar resolves it by string into
    `manifest.MODULE_ENTRIES` at driver construction, and the host adapter
    `engine/season/seam/wrappers/mass_battle.py::resolve` -- the `@provider("contest", "mass_battle")` the
    prize row `a field` names -- calls it with the typed input record its builder `field_input` made
    (`engine/season/queries/inputs.py::MassBattleInput`) and the seeded `rng`. It never reads or writes
    `World`, holds no token, and keeps
    no state between calls: the draws are scoped to this call by `rngsource.using` (`_run_and_grade`), the
    geography arrives on the record (`inp.geography`, the host's read), and the one trace block it opens (B20.05, `_report`) is closed before it returns.

    §C.5.1: *"units = PersonId[] at weight — one type. There is NO unit class, at any scale."* The
    record's `weights` are each side's `Person.weight`s (`state/carriers.py`: "A COHORT IS A PERSON AT
    weight > 1"); no `Army`/`Faction`-shaped object crosses this boundary. Internally, `run_battle` still
    needs an `Army` -- that requirement does not go away because the caller's contract changed -- and
    headcount is a SIZE fact, not a quality one (see `_weighted_unit` and `_SEASON_FORCE_POWER`'s note). "No unit
    class, at any scale" is honoured at the SEAM this function's signature draws; it does not reach inside an
    adapter whose whole job is to become an `Army` for the engine that only speaks one.

    ⚠ **AN EMPTY DEFENDING SIDE gets `_MIN_TROOPS`' crash-avoidance floor, not an invented auto-win.**
    What an empty defending force MEANS is eligibility policy for whichever verb calls this (open,
    per `ED-IN-0279` clause (a)'s live design fork on the season-side spatial join -- NOT yet
    Jordan's ruling on an auto-win specifically, which this function does not attribute to that row)
    -- the same discipline `seam/wrappers/*` already follows: derive what you can, decide nothing
    you were not asked to. See `_MIN_TROOPS`' own docstring for the SCALE gap this does not solve
    either -- a real corpus side's weight sum is nowhere near this engine's calibrated battle size,
    and this function does not invent the missing conversion.

    THE RECORD'S FIELDS (plan position `20-iv` and after), each a plain value the host read off the world:
      `weights` -- `(attacker, defender)`, each side's member weights, SUMMED here into its Army's troops.
      `territory`, `fort_level` -- the geography territory id of the place fought over and its
          fortification (`world_q.fortification_of`, `[0.0, 1.0]`), turned into ONE A.9 row by
          `terrain_row_for_territory` and applied in `_run_and_grade`. The second side is the DEFENDER,
          so walls stiffen it. `None` territory is the lookup's own no-modifier fallback, whatever the
          fortification, because that function asks "is this a known territory" first.
      `stances` -- `(attacker, defender)`: each side's weight-mean stance toward its own faction, which
          `_morale_start` turns into a morale-start. `0.0` is the base: the pre-`20-iv` flat 5.
      `walls_dr` -- plan position `20-v` (`H-150`): the defender DR a WALLS field adds, handed to
          `_run_and_grade` unchanged. `None` is A.9's number, `terrain.WALLS_DEFENDER_DR`; an int
          overrides it. Inert on a field `terrain_row_for_territory` does not call WALLS.
      `origin` -- MB-05r: the territory the attacking side marched from, or `None`. Whether the march
          crossed a river is `terrain.river_crossed(origin, territory)` (the geography's water, which
          the host never reads), handed to `terrain_row_for_territory` as its `river_crossing`, the
          one place RIVER_CROSSING can come from. `None` crosses nothing: the field as before MB-05r.
    The row is derived here from the facts that decide it (`territory`, `fort_level`, `origin`), so
    no caller can hand in a row that disagrees.
      `geography` -- the parsed geography file both lookups read, the HOST's (read once per process by
          `engine/season/data/geography.py`). This module opens no file and never writes into it.

    v9 IN-52 (the levy-to-field feed): `troops_a`/`troops_b` are each side's FIELDED troops when the host
    provisioned the field (`settlements.provision`, read by the adapter), `None` -- the default -- meaning
    the side's Σ weight, the field before the feed. They size the Army in the weight's place and nothing
    else; `_MIN_TROOPS`' floor still applies, so an unprovisioned side (`0`) fields the crash floor.

    B17.01: a headcount side is sized by `under_arms_cap` of whatever stands in the weight's place -- Σ weight or the fed
    troops (provision bounds in weight units, so the cap applies after the bound). A side with an order of battle is
    sized by that order's own headcounts; the headcount side facing it is sized by the same cap, so there is one scale.

    CP-T04-01 (`H-359`): `inp.units` is the `field_units` fixture. `side`, shipped, is the side as it was. `person`
    builds a headcount side as one unit per member of `inp.members` (`_person_unit`) and the return then names each
    person as a part of his side, with his own share and rout, and the person who broke first (`_person_namer`); a side that holds
    an order of battle, or faces one, is unchanged by it (its units are the order's, not persons': its parts are its cohorts,
    `_cohort_namer`).

    CP-T04-02 (`H-361`): `inp.orders` is `(attacker, defender)`, each a record with `role` (a `ROLE_SPEC` name) and
    `retreat_at`, or `None`. A side's `role` is the shape and instruction package of every subunit of its headcount line,
    on either `units` arm (`_role_fields`); a side with `None` is the line it always was, so no order held is today's
    field. A side that holds an army's order of battle, or faces one, fights as that order says and an order of battle
    here is not read. CP-T04-03: a side's `retreat_at` is each of its headcount line's units' `own_strength` retreat Order
    (`_retreat_orders`), on either `units` arm; `'none'`, or no order, is no Order. `_grade` reads the side's concession.

    B19.22: THE FIELD IS BOUTS WITH LULLS. `inp.max_bouts` bounds the bouts; the loop is in `_run_and_grade` (one `run_battle` a bout, the
    armies' troops, stamina and morale carried on the two `Army`s of this call, `orchestration.between_turn_recovery` the lull between
    two). A later bout is fought when neither side is out after the one before. `FieldOutcome.bouts` is how many were fought.

    B17.03: returns a frozen `FieldOutcome` on every arm (`_run_and_grade`'s), each share an integer on `inp.condition_scale`.
    B17.04: or a refusal dict (`_refusal`: `SCALE-GAP` past `MAX_TROOPS_PER_UNIT`, `PARTY-GAP` for two sides of nobody) on which
    `run_battle` is never entered.

    B17.12: `cfg` is the engine's `EngineConfig`, stated, never found: `None` is the shipped one (`config.DEFAULT`). The
    module's constants are read off the config this tree was built from, so a config that is not this tree's own is
    refused here by name, not run as if it were: a variant is a tree built from it
    (`systems/mass_battle/sim/variant.py`), whose own `resolve_field` accepts it. `decide` and `duel` are the seams
    for a decision hook and a duel resolver. B20.03: `decide(view)` is read at each window of each bout (`_window_hook`): called once for
    each side, handed that side's `FieldWindowView`, it returns a `CommanderAction`; `None`, the default, takes no window and the field is the
    field as it was, and a decider answering `none` at every window gives the same outcome and the same draws. B20.04: the actions taken come back as `FieldOutcome.interventions`, and `inp.interventions` is what a field
    with no `decide` applies at each window, so `resolve_field(replace(inp, interventions=out.interventions), rng)` is the commanded field again, outcome
    and draws; the draws that name a window's action are keyed by field, bout, tick, side and unit (`_window_rally`), never by who chose it.
    B30.03 (A-4, MGR §7): `duel` is `(DuelRoundInput, rng) -> DuelRoundOutcome` (or the typed refusal of the nested entry's depth cap), handed by the host adapter and never named here;
    at each window inside a bout the officers of two units in contact fight one round of it (`_duel_contacts`, `inp.duel_inputs`), on draws keyed by field, window and pair."""
    if cfg is not None and asdict(cfg) != asdict(_config.DEFAULT):
        raise ValueError("resolve_field: cfg is not this engine's config; build the engine from it "
                         "(systems/mass_battle/sim/variant.py) and call that engine's resolve_field")
    if isinstance(inp.max_bouts, bool) or not isinstance(inp.max_bouts, int) or inp.max_bouts < 1:
        raise ValueError(f"max_bouts: a whole number of at least 1; got {inp.max_bouts!r}")
    weight_a, weight_b = (sum(side) for side in inp.weights)
    if troops_a is not None:
        weight_a = troops_a
    if troops_b is not None:
        weight_b = troops_b
    stance_a, stance_b = inp.stances
    morale_a = _morale_start(stance_a)
    morale_b = _morale_start(stance_b)
    oob_a, oob_b = inp.orders_of_battle or (None, None)
    armies = oob_a is not None or oob_b is not None
    # CP-T04-02: each side's standing order's role, `None` for a side holding none (`inp.orders` unset is both).
    order_a, order_b = inp.orders or (None, None)
    role_a = None if order_a is None else order_a.role
    role_b = None if order_b is None else order_b.role
    retreat_a = None if order_a is None else order_a.retreat_at
    retreat_b = None if order_b is None else order_b.retreat_at
    if inp.units not in SUBUNIT_ARMS:
        raise ValueError(f"field_units {inp.units!r} is not one of {SUBUNIT_ARMS}")
    namers = (None, None)
    if not armies and inp.units == 'person':
        # CP-T04-01: one unit per commanding person. `members` is `weights`' own order, so zip pairs a person with
        # his weight. A provisioned side (`troops_a`/`troops_b`) is spread over its persons by weight.
        unit_a = _person_unit("side_a", inp.weights[0], inp.members[0], 'A', morale_a, troops_a, role_a, retreat_a)
        unit_b = _person_unit("side_b", inp.weights[1], inp.members[1], 'B', morale_b, troops_b, role_b, retreat_b)
        namers = (_person_namer(inp.members[0], _person_owners(inp.weights[0], troops_a)),
                  _person_namer(inp.members[1], _person_owners(inp.weights[1], troops_b)))
    elif not armies:
        unit_a = _weighted_unit("side_a", weight_a, 'A', morale_a, role_a, retreat_a)
        unit_b = _weighted_unit("side_b", weight_b, 'B', morale_b, role_b, retreat_b)
    else:
        # ED-IN-0306: a side with an order of battle fights as that order says. Its headcounts are authoritative,
        # so `troops_a`/`troops_b` (the provisioning feed) are not applied to it -- recruiting is what bounds an
        # order of battle's size (phase 2), and scaling it here would silently overrule that.
        unit_a = _oob_unit(oob_a, weight_a, 'A', morale_a, oob_b)
        unit_b = _oob_unit(oob_b, weight_b, 'B', morale_b, oob_a)
        # B17.03: an army's parts are its cohorts; a headcount side facing one names none.
        namers = tuple(None if oob is None else _cohort_namer(oob) for oob in (oob_a, oob_b))
    refused = _refusal(unit_a, unit_b)
    if refused is not None:
        return refused
    for army, entry in zip((unit_a, unit_b), inp.entry_stamina):
        _enter_tired(army, entry)
    # [27A-4, B19.05] The obedience draw's inputs ride on the armies: a side's commander record (a record the order of battle already
    # gave is kept when the input has none) and the three scalars the draw reads. `(None, None)`, 0, 0, 0.0 is the field as it was.
    for army, record in zip((unit_a, unit_b), inp.commanders):
        if record is not None:
            army.commander = record
        army.obey_pool_add, army.obey_pool_floor, army.obey_task = inp.pool_add, inp.pool_floor, inp.obey_task
    # No territory: `river_crossed` answers False and the lookup OPEN_FLAT. WALLS outranks a crossing
    # (`terrain_row_for_territory`), so a fortified field does not derive one.
    crossing = inp.fort_level <= 0 and river_crossed(inp.origin, inp.territory, geography=inp.geography)
    return _run_and_grade(unit_a, unit_b,
                          terrain_row_for_territory(inp.territory, inp.fort_level, crossing,
                                                    geography=inp.geography),
                          rng, inp.condition_scale, walls_dr=inp.walls_dr, namers=namers, max_bouts=inp.max_bouts, decide=decide,
                          interventions=inp.interventions, officer_pools=inp.officer_pools, duel=duel, duel_inputs=inp.duel_inputs)

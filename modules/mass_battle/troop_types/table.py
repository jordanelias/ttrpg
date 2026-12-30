"""modules.mass_battle.troop_types.table -- the troop file's reader: every troop type and arm, from one data file.

The authored head is `references/troops.yaml`; `tools/export_troops.py` writes it, behind one blocking `--check`, as
`engine/engine_params/troops.json` (the artifact the port reads) and as `troops_data.py` beside this module (the same
document as a Python literal). This module reads the second, once, on first use, and imports no `engine` code and no
other module of this package (so `config.py`, `registry.py`, `recruitment.py` and `equipment/` may all import it
without a cycle). WHY A LITERAL AND NOT THE JSON: a registered module opens no file (A-25;
`engine/season/tests/test_mass_battle_module.py` watches `open` while a field is fought), and the exporter's `--check`
pins the two artifacts equal, so there is no second owner.

THE TABLES IT REPLACED, each now a function of this loader (or a view of it) under its present name and signature:
`stats_for` (the §B.2 stat line), `is_mounted`, `roles_for`, `training_site_for`, `loadout_for_names` (what
`equipment.loadout_for` turns into records) and `cell_cap_of` (what `config.cell_cap_for` wraps with its density flag).
B17.11 adds the four columns code used to read by a troop type's spelling -- `charge_of`, `wheels_fast`,
`default_role_of` and (with `is_mounted`) `mounted` -- and derives reach and support depth from the arm in hand:
`reach_of` and `support_ranks_of` read the `classes` row of that arm's class, so no per-type reach table is kept.
B19.62 adds `troop_class` (one of `MATCHUP_CLASSES`, from the arm class, `mounted` and `charge`; no name) and `matchup_row` / `matchups`
(the `matchups` rows; None where the file has none). The views (`stats_table`, `mounted_types`, `role_menus`, `role_spec_table`, `training_sites`) are built from the file
for a reader that iterates a table; none is a second copy.

IT REFUSES, by name (`TroopFileError`): an unknown or missing column; a troop row naming an arm, armour tier, role or
site kind that is not a member of its closed set; an arm whose mass is stated both here (`mass_kg`) and in personal
combat's export; a `secondary` equal to the `primary`; (B19a.01) an arm with neither a `duel_key` nor a `sidearm`, a `duel_key` or
`sidearm` that is not a key of personal combat's weapon export, a two-handed arm with no one-handed `sidearm`, a `duel_key_status` outside its closed set, a `contact` value with
no `status` (a null value is admitted only for `exposure.base`), a `matchups` row naming a class, a situation, a `closes` or a
`status` outside its closed set; (B19.28) a `fatigue` row that is not a number of at least 0, or a column outside `FATIGUE_COLUMNS`; (B19.17) a `deployment` column outside `DEPLOYMENT_COLUMNS`, a `cell_troops` that is not a whole number of at least 1, an `arm` outside `DEPLOYMENT_ARMS`, a troop row whose `depth` is not a whole number of at least 1; (B19.20) a `deployment.scale` row outside `SCALE_COLUMNS` or not a whole number of at least 1, a `deployment.max_bouts` that is not; (B19.54) a `stand` block with a column outside `STAND_COLUMNS`, an `arm` outside `STAND_ARMS`, an `obstacle` term outside `STAND_TERMS` (or missing) or not a number; (B19.57) an `armour` block with a tier of `armour_tiers` missing a row, a row with no `rally_step` (or a column besides it), a key that is neither a tier nor `mounted_rally_step`, or a step that is not a whole number; (B19.60) a `captured` block with a column outside `CAPTURED_COLUMNS`, an `ob` that is not above 0, a `share` band outside `CAPTURED_BANDS` or not a number in 0..1, a `status` outside `STATUSES`; (B19.21) a missile arm without `range`, `range_stated` (each `[least, greatest]`, whole, 1 <= least <= greatest) or `volleys` (above 0), any other arm with one of them, a `formations.<name>.opening_rows` that is neither a whole number of at least 1 nor `auto`; (B20.10) a `doctrines` block without `balanced` (rows an empty list), (B20.17) a doctrine with a key outside `DOCTRINE_KEYS` or without one, or a `commander_post` that is not a post of `formations.line`, a doctrine row with a column outside `DOCTRINE_COLUMNS`, a class outside `MATCHUP_CLASSES` or in two rows of one doctrine, a post that is not a post of `formations.line`, or standing orders `orderofbattle.validate_standing_orders` refuses (imported inside `check`, since that module reads this one; so `check` needs a troop literal that imports); a column (or section) name that is also a field of `config.EngineConfig`
(B17.12: a NAME is the troop file's or the config's, never both; a value copied under another name is not seen). The mass check reads
`engine/engine_params/combat_engine_v1.json` (its `weapons` section) as DATA, never an import of `modules/combat/`.
`check` is the one validator. It opens that export, so it runs where a file may be opened -- the exporter, on what it
derives from the YAML, before either artifact is written -- and never inside a field.
"""
from __future__ import annotations

import copy
import functools
import json
import os
from typing import Optional

__all__ = ['TroopFileError', 'check', 'combat_weapon_hands', 'COMBAT_EXPORT_PATH', 'troop_types', 'row_of',
           'stats_for', 'is_mounted', 'roles_for', 'training_site_for', 'loadout_for_names', 'cell_cap_of',
           'fatigue', 'drill', 'deployment', 'formations', 'formation', 'doctrines', 'doctrine', 'doctrine_shares', 'doctrine_commander_post', 'stand', 'captured', 'rally_step_of', 'troop_class', 'matchups', 'matchup_row', 'WILDCARD', 'depth_of', 'charge_of', 'wheels_fast', 'default_role_of', 'reach_of', 'support_ranks_of', 'side_hand_of', 'side_arm_of', 'climbing_arm_of', 'pole_in_hand', 'has_second', 'carry_factors_of', 'IN_HAND', 'volley_range', 'volley_arm', 'volleys_of', 'missile_reach', 'DEFAULT_MISSILE_ARM', 'OPENING_AUTO', 'stats_table', 'mounted_types', 'role_menus', 'role_spec_table', 'training_sites']

_REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
COMBAT_EXPORT_PATH = os.path.join(_REPO, 'engine', 'engine_params', 'combat_engine_v1.json')

#: The keys the exporter adds to the file's own; the loader accepts and ignores them.
META_KEYS = ('_generated', 'schema_version', 'source', 'carry', 'two_handed')
#: The two arms a row may name, and what a body may have IN HAND: the column read (`row[in_hand]`). `carry` above is the exporter's: `{troop type: {in hand: [fatigue, step]}}`, what the row's
#: loadout costs with that arm in hand and the other carried, by a person's own rule and prices (`engine/substrate/combat_kit.py::carry_factors`); no person writes it.
IN_HAND = ('primary', 'secondary')
HEADER_KEYS = ('site_kinds', 'armour_tiers', 'default_roles', 'role_specs', 'arms', 'classes', 'contact', 'matchups', 'fatigue', 'drill', 'deployment', 'formations', 'stand', 'armour', 'captured', 'aftermath', 'doctrines', 'troops')
ROLE_COLUMNS = ('shape', 'instructions')
ARM_COLUMNS = ('class', 'mass_kg', 'duel_key', 'duel_key_status', 'sidearm', 'range', 'range_stated', 'volleys')
#: (B19.21) The columns a MISSILE arm (an arm of the `classes` row `MISSILE_CLASS`) must carry, and no other arm may: its volley's `range` (the
#: least and the greatest distance in cells a body shoots at), the sourced `range_stated` beside it, and the `volleys` a body starts with.
MISSILE_CLASS = 'missile'
VOLLEY_COLUMNS = ('range', 'range_stated', 'volleys')
#: The arm a `ranged` body shoots as when its own arm in hand is not a missile arm (the unmustered `infantry`, which has none): a closed-set member,
#: no number of its own.
DEFAULT_MISSILE_ARM = 'bow'
#: `formations.<name>.opening_rows` is a whole number of rows or this: the rule `orderofbattle` reads (the longest missile `range[1]`, floor 3).
OPENING_AUTO = 'auto'
CLASS_COLUMNS = ('reach', 'support_ranks', 'front_only')   # `front_only`: an arm of the class serves against an enemy before the man and not one at his side (`side_arm_of`)
#: What a `contact` value, a `matchups` row and its first tick may be named (MBA §1.3, §1.4, §3.1, §3.2).
CONTACT_COLUMNS = ('exposure', 'mount_armour', 'levels', 'K', 'missile')
EXPOSURE_COLUMNS = ('base', 'posture_k', 'cover')
LEVEL_COLUMNS = ('intent_offense', 'intent_defense', 'terrain_die', 'charge_cap', 'morale_near_rout')
MISSILE_COLUMNS = ('bands', 'hit', 'shots_per_tick', 'felling_per_hit', 'profile')
MATCHUP_COLUMNS = ('a', 'd', 'situation', 'closes', 'close_ob', 'first_tick', 'stand', 'status')
#: (B19.62) `close_ob` is the obstacle of the will check a `closes: draw` row makes, and only such a row carries it.
MATCHUP_REQUIRED = ('a', 'd', 'situation', 'closes', 'first_tick', 'stand', 'status')
#: (B19.62) The class a `pursuit` row may name on either side to mean "any": the rout's chase is one law for every pair (MBA-06 step 1).
#: Accepted on a `pursuit` row only; `matchup_row` falls back to the row keyed `(WILDCARD, WILDCARD)` for `pursuit` and for nothing else.
#: [ASSUMPTION: the wildcard's spelling -- basis: §3.2's "any | any | ★ pursuit" and MBA-01 step 5's closed-set refusal]
WILDCARD = '*'
PURSUIT = 'pursuit'
#: (B19.62) `troop_class`: the class of the arm in hand maps to the foot class; a row that carries no arm (the unmustered `infantry`) reads as
#: `DEFAULT_ARM_CLASS`, the melee default `registry.reach_for` takes. An arm of the missile class that is not carried (`mass_kg` 0: crew-served) is `crew`.
#: [ASSUMPTION: the crew test -- basis: §3.2 names `crew` from the artillery row but gives it no column of its own; the arm's `mass_kg` 0
#: ("crew-served: not carried", the `siege` arm) is the one column that says so without a name; Jordan may add a column]
FOOT_CLASS = {'non_pole': 'foot_short', 'pole': 'foot_pole', 'pike': 'foot_pike', 'missile': 'foot_missile'}
DEFAULT_ARM_CLASS = 'non_pole'
FIRST_TICK_COLUMNS = ('exposure_a', 'exposure_d', 'levels_a', 'levels_d')
#: The closed sets (a single Python owner, not prose). `STATUSES` says how a value is known; `DUEL_KEY_STATUSES` how near an arm's
#: duel weapon is; `MATCHUP_CLASSES` and `SITUATIONS` are §3.2's eight classes and seven situations; `MISSILE_BANDS` the range bands.
STATUSES = ('seed', 'calibrated', 'derived')
DUEL_KEY_STATUSES = ('exact', 'proxy', 'none')
MATCHUP_CLASSES = ('foot_short', 'foot_pole', 'foot_pike', 'foot_missile', 'crew', 'horse_shock', 'horse_light', 'horse_missile')
SITUATIONS = ('charge_front_braced', 'charge_front_unbraced', 'charge_flank_or_rear', 'marching', 'in_cover', 'pursuit', 'skirmish')
CLOSES = ('closes', 'draw', 'evades', 'refused')
MISSILE_BANDS = ('close', 'effective', 'long')
#: The one value that may be null: the exposure's absolute level, set in B19 (uncalibrated).
NULLABLE_VALUE = 'contact.exposure.base'
TROOP_COLUMNS = ('skill', 'discipline', 'morale', 'strength', 'mounted', 'charge', 'wheel', 'default_role', 'cell_cap',
                 'depth', 'primary', 'secondary', 'armour', 'roles', 'training_site', 'min_site_condition', 'upkeep')
STAT_COLUMNS = ('skill', 'discipline', 'morale')
#: The `fatigue` rows (B19.28: `lull_recover`; B22.03: `carry` and `carry_laps`; B31.06 adds the rest). Each is a bare number, never null, but `carry`: one of `FATIGUE_CARRY`
#: (`off`, the control, a field is always entered at full stamina; `on`, a unit that fought lately is entered at what it ended with, `world_q`'s `entry_stamina`). `carry_laps` is how many
#: seasons after a unit's last field the carry still reads (0: the season it fought in only); the season's pass, `lap`, is a driver local the World does not hold, so the season is its measure.
FATIGUE_COLUMNS = ('lull_recover', 'carry', 'carry_laps')
#: The `drill` row (B22.24, 27_MB_A's `unsteady` step): `raw_discipline_step`, the whole number of points a RAW unit (a unit newly formed, or swollen past its drill: `armyrecord`'s `raw` column) is built one
#: less steady by, its Discipline floored at 1 (`orderofbattle._spec_for`, the one reader).
DRILL_COLUMNS = ('raw_discipline_step',)
FATIGUE_CARRY = ('off', 'on')
#: The `aftermath` block (B22.04, 27E-3): what a battle's losses become on a unit row and how they come back. `recuperation` (`off`: today's loop, the control, the body alone carries a loss; `on`:
#: `_eff_march` writes each part's loss by kind on the row, `armyrecord.lose`), `return` (`unprompted`: absent men may return of themselves, A-78; `off`: nobody does, the test's control), four tables of a share (0..1) by the band of a draw, `window` (the seasons absent men are drawn for before the
#: injured are struck and the fled read as deserted), and `terms`: the obstacle each odds term of a draw adds (`AFTERMATH_TERMS`; `fled_rally`, the band the part's last rally draw landed in).
#: Every value but the two words is null until it is set, and `recuperation: on` with any null is REFUSED, here and where the host reads the block (`engine/substrate/troops.py`).
AFTERMATH_COLUMNS = ('recuperation', 'return', 'injured_share', 'fled_share', 'recover_share', 'regroup_share', 'window', 'terms')
AFTERMATH_TABLES = ('injured_share', 'fled_share', 'recover_share', 'regroup_share')
AFTERMATH_BANDS = ('Overwhelming', 'Success', 'Partial', 'Failure')
AFTERMATH_TERMS = ('injured_held', 'injured_pursued', 'fled_rally', 'injured_routed', 'fled_far', 'fled_hostile')
AFTERMATH_BAND_TERMS = ('fled_rally',)        # the terms that are a table by band, not a number
AFTERMATH_WORDS = {'recuperation': ('off', 'on'), 'return': ('unprompted', 'off')}
#: The `deployment` rows (B19.17): `cell_troops`, the troops a cell holds at deployment (a whole number of at least 1), and `arm`, one of
#: `DEPLOYMENT_ARMS` (`cap` is today's packing and the control; `grid` lays a body as a width x depth grid, `orderofbattle.cells_for`).
DEPLOYMENT_COLUMNS = ('cell_troops', 'arm', 'scale', 'max_bouts', 'rows', 'files', 'field_exchanges')
#: B30.04: the squad's grid and exchange cap, each `{value, status}`, `value` a whole number of at least 1 (`rows` and `files`: the places one side holds; `field_exchanges`: the most pairing rounds one squad field runs).
SQUAD_COLUMNS = ('rows', 'files', 'field_exchanges')
#: `deployment.scale` (B19.20): what the numbers stand for -- metres a cell is a side, seconds a tick, ticks a bout, minutes a bout and the
#: stand-off after it. Each a whole number of at least 1. Read by the report; by no resolver. `deployment.max_bouts` (a whole number of at least 1) is
#: the bouts a battle may run: 1 is today's field (the control). B19.22: `engine/substrate/troops.py` hands it to `MassBattleInput.max_bouts`.
SCALE_COLUMNS = ('cell_m', 'tick_s', 'bout_ticks', 'bout_minutes')
DEPLOYMENT_ARMS = ('cap', 'grid')
#: The `formations` rows (B19.18): a formation's columns, its `frontage` (`centre`: the centre line is centred alone; `whole`: centred with the side posts), a post's columns,
#: where a post stands `across` the field, and the unit classes `default_post` names (`orderofbattle.class_of`'s). `line` is the row an army with no other formation takes.
FORMATION_COLUMNS = ('opening_rows', 'frontage', 'posts', 'default_post')
FRONTAGES = ('centre', 'whole')
POST_COLUMNS = ('rank_line', 'across', 'forward', 'gap')
POST_REQUIRED = ('rank_line', 'across')
ACROSS = ('centre', 'left', 'right', 'wide_left', 'wide_right')
POST_CLASSES = ('melee', 'ranged', 'mounted')
DEFAULT_FORMATION = 'line'
#: The `stand` block (B19.54): `arm` is one of `STAND_ARMS` (`off` is the band-only reading, the control), `obstacle` a mapping over exactly `STAND_TERMS`, each a
#: number (`base` at least 0; a term may be negative). `orchestration.stand_draw` reads the terms; `config.STAND` carries the block.
STAND_COLUMNS = ('arm', 'obstacle')
STAND_ARMS = ('off', 'on')
ARMOUR_ROW = ('rally_step',)   # (B19.57) `armour.<tier>`: the step a tier adds to a routed side's rally obstacle; the block's one other key is `MOUNTED_RALLY`
MOUNTED_RALLY = 'mounted_rally_step'
#: The `captured` block (B19.60): `ob` the obstacle of the pursuer's Discipline draw (a number above 0), `share` the fraction of the men a chase fells that are taken
#: alive, one number in 0..1 for each of the four bands, and the block's `status`. `contact_draw.captured_share` reads it; `config.CAPTURED` carries it.
CAPTURED_COLUMNS = ('ob', 'share', 'status')
CAPTURED_BANDS = ('failure', 'partial', 'success', 'overwhelming')
#: The `doctrines` block (B20.10): a name (the manoeuvre's, never a battle's or a person's) to `{commander_post, rows}` (B20.17), `rows` a list of rows, each `classes` (a non-empty list of `MATCHUP_CLASSES`, each in at most one row
#: of the doctrine), `post` (a post of the `DEFAULT_FORMATION`, or null for the class's `default_post`) and `standing_orders` (`[trigger, behaviour]` rows `orderofbattle.validate_standing_orders` accepts).
#: `commander_post` (B20.17, 27D-3) is a post of the `DEFAULT_FORMATION`, never null: the post the commander rides at under the doctrine.
#: B22.32: a doctrine may also carry `shares`, the arms it raises an army in: rows of `SHARE_COLUMNS`, in the order the preset fills them (`troop_types/presets.py::plan`,
#: `armyrecord.target`): `group` a label of the row (one of `SHARE_GROUPS`, each in at most one row), `share` the part of each cohort's under-arms cap the row takes (above 0, the rows
#: summing to at most 1: the levy takes the rest) and `types`, the troop types in order of preference, the first the cohort may raise being the one it raises. A doctrine with no `shares` raises
#: `balanced`'s army (a manoeuvre's doctrine changes orders, not the muster); `balanced` carries them.
DOCTRINE_KEYS = ('commander_post', 'rows', 'shares')
DOCTRINE_REQUIRED = ('commander_post', 'rows')
DOCTRINE_COLUMNS = ('classes', 'post', 'standing_orders')
SHARE_COLUMNS = ('group', 'share', 'types')
SHARE_GROUPS = ('melee', 'missile', 'mounted')
STAND_TERMS = ('base', 'charged_by_horse_unbraced', 'struck_flank', 'struck_rear', 'shaken', 'reforming', 'braced_against_front_charge', 'reserve_behind', 'panic')


class TroopFileError(ValueError):
    """The troop file names something it may not. The message names the section, the row and the offending key."""


def _columns(where, got, allowed, required=()):
    for k in got:
        if k not in allowed:
            raise TroopFileError(f"{where}: unknown column {k!r} (allowed: {', '.join(allowed)})")
    for k in required:
        if k not in got:
            raise TroopFileError(f"{where}: missing column {k!r}")


def _member(where, value, closed, what, nullable=True):
    if value is None and nullable:
        return
    if value not in closed:
        raise TroopFileError(f"{where}: {what} {value!r} is not a member of {sorted(closed)}")


def combat_weapon_hands(path: str = COMBAT_EXPORT_PATH) -> dict:
    """`{key: hands}` of personal combat's weapon roster, from its typed export (`sections.weapons`)."""
    with open(path, encoding='utf-8') as fh:
        return {key: w['hands'] for key, w in json.load(fh)['sections']['weapons'].items()}


def _value(where, node) -> None:
    """Every value of `contact` is `{value, status}`: walk to the leaves and refuse a bare value, a leaf with no `status`, a status outside
    `STATUSES`, and a null that is not `NULLABLE_VALUE`."""
    if not isinstance(node, dict):
        raise TroopFileError(f"{where}: a value with no `status` (a contact value is {{value, status}}); got {node!r}")
    if not node:
        raise TroopFileError(f"{where}: an empty mapping where a {{value, status}} leaf or its parent is required")
    if 'value' in node or 'status' in node:
        _columns(where, node, ('value', 'status'), ('value', 'status'))
        _member(where, node['status'], STATUSES, 'status', nullable=False)
        if node['value'] is None and where != NULLABLE_VALUE:
            raise TroopFileError(f"{where}: a null value; only {NULLABLE_VALUE} may be null (uncalibrated)")
        return
    for key, child in node.items():
        _value(f"{where}.{key}", child)


def _check_contact(contact: dict, arms: dict, tiers: set) -> None:
    """The shape of `contact`: its closed keys, the arms and bands and tiers its tables range over, then every leaf's `status`."""
    _columns('contact', contact, CONTACT_COLUMNS, CONTACT_COLUMNS)
    _columns('contact.exposure', contact['exposure'], EXPOSURE_COLUMNS, EXPOSURE_COLUMNS)
    _columns('contact.exposure.cover', contact['exposure']['cover'], ('walls',), ('walls',))
    _member('contact.mount_armour', contact['mount_armour']['value'], tiers, 'armour tier', nullable=False)
    _columns('contact.levels', contact['levels'], LEVEL_COLUMNS, LEVEL_COLUMNS)
    missile = contact['missile']
    _columns('contact.missile', missile, MISSILE_COLUMNS, MISSILE_COLUMNS)
    for table_name, inner in (('hit', MISSILE_BANDS), ('felling_per_hit', tuple(sorted(tiers)))):
        if not isinstance(missile[table_name], dict):
            raise TroopFileError(f"contact.missile.{table_name}: expected a table keyed by arm; got {missile[table_name]!r}")
        for arm, cells in missile[table_name].items():
            _member(f"contact.missile.{table_name}", arm, arms, 'arm', nullable=False)
            _columns(f"contact.missile.{table_name}.{arm}", cells, inner, inner)
    if not isinstance(missile['shots_per_tick'], dict):
        raise TroopFileError(f"contact.missile.shots_per_tick: expected a table keyed by arm; got {missile['shots_per_tick']!r}")
    for arm in missile['shots_per_tick']:
        _member('contact.missile.shots_per_tick', arm, arms, 'arm', nullable=False)
    _columns('contact.missile.profile', missile['profile'], ('foot', 'mounted'), ('foot', 'mounted'))
    _value('contact', contact)


def _check_matchups(rows: list) -> None:
    """Each matchup row names a class, a situation, a `closes` and a `status` of its closed set, and its first tick's four keys; (B19.62) the
    wildcard class stands on a `pursuit` row only and on both sides of it or neither, `stand` and the four `first_tick` values are numbers (`stand` at
    least 0), a `draw` row carries a `close_ob` (a whole number of at least 1) and no other does, and no
    `(a, d, situation)` is stated twice."""
    seen = set()
    for i, row in enumerate(rows):
        where = f"matchups[{i}]"
        _columns(where, row, MATCHUP_COLUMNS, MATCHUP_REQUIRED)
        wild = PURSUIT == row['situation']
        if (row['a'] == WILDCARD) != (row['d'] == WILDCARD):
            raise TroopFileError(f"{where}: `{WILDCARD}` stands on both sides of a row or on neither (`matchup_row` falls back to `({WILDCARD}, {WILDCARD})` only); "
                                 f"got a={row['a']!r}, d={row['d']!r}")
        for side in ('a', 'd'):
            if not (wild and row[side] == WILDCARD):
                _member(where, row[side], MATCHUP_CLASSES, f'class ({side}; `{WILDCARD}` only on a `{PURSUIT}` row)', nullable=False)
        _member(where, row['situation'], SITUATIONS, 'situation', nullable=False)
        _member(where, row['closes'], CLOSES, 'closes', nullable=False)
        _member(where, row['status'], STATUSES, 'status', nullable=False)
        _columns(f"{where}.first_tick", row['first_tick'], FIRST_TICK_COLUMNS, FIRST_TICK_COLUMNS)
        for name, v in (('stand', row['stand']), *((f'first_tick.{k}', row['first_tick'][k]) for k in FIRST_TICK_COLUMNS)):
            if isinstance(v, bool) or not isinstance(v, (int, float)) or (name == 'stand' and v < 0):
                raise TroopFileError(f"{where}.{name}: a number{' of at least 0' if name == 'stand' else ''} is required; got {v!r}")
        if (row['closes'] == 'draw') != ('close_ob' in row):
            raise TroopFileError(f"{where}: `close_ob` is the obstacle of a `closes: draw` row and of no other (closes {row['closes']!r})")
        if 'close_ob' in row:
            _whole(f"{where}.close_ob", row['close_ob'], 1)
        key = (row['a'], row['d'], row['situation'])
        if key in seen:
            raise TroopFileError(f"{where}: the row {key} is stated twice")
        seen.add(key)


def _whole(where, v, least):
    if isinstance(v, bool) or not isinstance(v, int) or v < least:
        raise TroopFileError(f"{where}: a whole number of at least {least} is required; got {v!r}")


def _check_volley(where: str, arm: dict) -> None:
    """(B19.21) A missile arm carries `range`, `range_stated` (each `[least, greatest]`, whole numbers, 1 <= least <= greatest) and `volleys`
    (a number above 0); an arm of any other class carries none of the three."""
    if arm['class'] != MISSILE_CLASS:
        for k in VOLLEY_COLUMNS:
            if k in arm:
                raise TroopFileError(f"{where}: `{k}` on an arm of class {arm['class']!r}; only a {MISSILE_CLASS} arm volleys")
        return
    for k in VOLLEY_COLUMNS:
        if k not in arm:
            raise TroopFileError(f"{where}: a {MISSILE_CLASS} arm needs `{k}`")
    for k in ('range', 'range_stated'):
        span = arm[k]
        if not isinstance(span, (list, tuple)) or len(span) != 2:
            raise TroopFileError(f"{where}.{k}: [least, greatest] is required; got {span!r}")
        _whole(f"{where}.{k}[0]", span[0], 1)
        _whole(f"{where}.{k}[1]", span[1], 1)
        if span[0] > span[1]:
            raise TroopFileError(f"{where}.{k}: the least {span[0]} is above the greatest {span[1]}")
    if isinstance(arm['volleys'], bool) or not isinstance(arm['volleys'], (int, float)) or arm['volleys'] <= 0:
        raise TroopFileError(f"{where}.volleys: a number above 0 is required; got {arm['volleys']!r}")


def _check_armour(block: dict, tiers) -> None:
    """(B19.57) The `armour` block: a row for every `armour_tiers` member, each carrying `rally_step`, and `mounted_rally_step`; every step a whole number
    (negative allowed). A tier with no `rally_step` is refused here, so a body's armour never reads a step the file did not state."""
    _columns('armour', block, tuple(tiers) + (MOUNTED_RALLY,), tuple(tiers) + (MOUNTED_RALLY,))
    steps = [(MOUNTED_RALLY, block[MOUNTED_RALLY])]
    for tier in tiers:
        _columns(f"armour.{tier}", block[tier], ARMOUR_ROW, ARMOUR_ROW)
        steps.append((f"{tier}.rally_step", block[tier]['rally_step']))
    for where, value in steps:
        if isinstance(value, bool) or not isinstance(value, int):
            raise TroopFileError(f"armour.{where}: a whole number is required; got {value!r}")


def _check_captured(block: dict) -> None:
    """(B19.60) The `captured` block: its three columns, an `ob` above 0, a `share` over exactly `CAPTURED_BANDS` each a number in 0..1, and a `status` in `STATUSES`."""
    _columns('captured', block, CAPTURED_COLUMNS, CAPTURED_COLUMNS)
    _member('captured', block['status'], STATUSES, 'status', nullable=False)
    if isinstance(block['ob'], bool) or not isinstance(block['ob'], (int, float)) or block['ob'] <= 0:
        raise TroopFileError(f"captured.ob: a number above 0 is required; got {block['ob']!r}")
    _columns('captured.share', block['share'], CAPTURED_BANDS, CAPTURED_BANDS)
    for band, value in block['share'].items():
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not 0 <= value <= 1:
            raise TroopFileError(f"captured.share.{band}: a number in 0..1 is required; got {value!r}")


def _check_aftermath(block: dict) -> None:
    """(B22.04) The `aftermath` block: its closed columns, the three words in their sets, each share table over exactly `AFTERMATH_BANDS` (a number in 0..1, or null), `window` (null, or a whole number
    of at least 1), `terms` over exactly `AFTERMATH_TERMS`; and `recuperation: on` refused while any value is null. (The host's reader of the block, `engine/substrate/troops.py`, a stdlib leaf that cannot
    import this module, refuses the same one case at the read, so a block a test puts there is held to it too.)"""
    _columns('aftermath', block, AFTERMATH_COLUMNS, AFTERMATH_COLUMNS)
    for key, words in AFTERMATH_WORDS.items():
        _member(f'aftermath.{key}', block[key], words, key, nullable=False)

    def number(where, v, least, greatest):
        if v is not None and (isinstance(v, bool) or not isinstance(v, (int, float)) or not least <= v <= greatest):
            raise TroopFileError(f"{where}: null, or a number in {least}..{greatest}, is required; got {v!r}")
    absent = []
    for name in AFTERMATH_TABLES:
        _columns(f'aftermath.{name}', block[name], AFTERMATH_BANDS, AFTERMATH_BANDS)
        for band, v in block[name].items():
            number(f'aftermath.{name}.{band}', v, 0, 1)
            absent += [f'{name}.{band}'] if v is None else []
    w = block['window']
    if w is not None and (isinstance(w, bool) or not isinstance(w, int) or w < 1):
        raise TroopFileError(f"aftermath.window: null, or a whole number of at least 1, is required; got {w!r}")
    absent += ['window'] if w is None else []
    _columns('aftermath.terms', block['terms'], AFTERMATH_TERMS, AFTERMATH_TERMS)
    for name, v in block['terms'].items():
        if name in AFTERMATH_BAND_TERMS:
            _columns(f'aftermath.terms.{name}', v, AFTERMATH_BANDS, AFTERMATH_BANDS)
            for band, x in v.items():
                number(f'aftermath.terms.{name}.{band}', x, -1000, 1000)
                absent += [f'terms.{name}.{band}'] if x is None else []
        else:
            number(f'aftermath.terms.{name}', v, -1000, 1000)
            absent += [f'terms.{name}'] if v is None else []
    if block['recuperation'] == 'on' and absent:
        raise TroopFileError(f"aftermath.recuperation: on is refused while a value is not set (null: {', '.join(absent)})")


def _check_stand(block: dict) -> None:
    """(B19.54) The `stand` block: its two columns, an `arm` in `STAND_ARMS`, an `obstacle` over exactly `STAND_TERMS`, each term a number (`base` at least 0)."""
    _columns('stand', block, STAND_COLUMNS, STAND_COLUMNS)
    _member('stand', block['arm'], STAND_ARMS, 'arm', nullable=False)
    _columns('stand.obstacle', block['obstacle'], STAND_TERMS, STAND_TERMS)
    for key, value in block['obstacle'].items():
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TroopFileError(f"stand.obstacle.{key}: a number is required; got {value!r}")
    if block['obstacle']['base'] < 0:
        raise TroopFileError(f"stand.obstacle.base: a number of at least 0 is required; got {block['obstacle']['base']!r}")


def _check_formations(rows: dict) -> None:
    """Each formation names its columns, a `frontage` and posts of its closed sets, a first line with a post across the centre, and a
    `default_post` that gives every class a post the formation has; and `line` is there."""
    if DEFAULT_FORMATION not in rows:
        raise TroopFileError(f"formations: the row {DEFAULT_FORMATION!r} is required (an army with no other formation takes it)")
    for name, row in rows.items():
        where = f"formations.{name}"
        _columns(where, row, FORMATION_COLUMNS, FORMATION_COLUMNS)
        if row['opening_rows'] != OPENING_AUTO:
            _whole(f"{where}.opening_rows", row['opening_rows'], 1)
        _member(where, row['frontage'], FRONTAGES, 'frontage', nullable=False)
        posts = row['posts']
        if not isinstance(posts, dict) or not posts:
            raise TroopFileError(f"{where}.posts: a mapping of post name to its row is required; got {posts!r}")
        for post, p in posts.items():
            pw = f"{where}.posts.{post}"
            _columns(pw, p, POST_COLUMNS, POST_REQUIRED)
            _whole(f"{pw}.rank_line", p['rank_line'], 0)
            _member(pw, p['across'], ACROSS, 'across', nullable=False)
            if 'forward' in p and (isinstance(p['forward'], bool) or not isinstance(p['forward'], int)):
                raise TroopFileError(f"{pw}.forward: a whole number of rows is required; got {p['forward']!r}")
            if 'gap' in p:
                _whole(f"{pw}.gap", p['gap'], 0)
        if not any(p['rank_line'] == 0 and p['across'] == 'centre' for p in posts.values()):
            raise TroopFileError(f"{where}.posts: no post across the centre on rank_line 0 (the first line has nothing to stand on)")
        _columns(f"{where}.default_post", row['default_post'], POST_CLASSES, POST_CLASSES)
        for cls, given in row['default_post'].items():
            if isinstance(given, list) and not given:
                raise TroopFileError(f"{where}.default_post.{cls}: an empty list names no post for the class (one post, or a list of at least one, is required)")
            for post in (given if isinstance(given, list) else [given]):
                _member(f"{where}.default_post.{cls}", post, posts, 'post', nullable=False)


def _check_shares(where: str, shares, troops: dict) -> None:
    """A doctrine's `shares` (B22.32): a non-empty list of rows of exactly `SHARE_COLUMNS`; a `group` of `SHARE_GROUPS` in one row at most; a `share` above 0 (the rows summing to at most 1, so the levy
    has room); `types` a non-empty list of troop rows (never `levy`, which takes what the shares leave)."""
    if not isinstance(shares, list) or not shares:
        raise TroopFileError(f"{where}.shares: a non-empty list of rows is required; got {shares!r}")
    seen, total, typed = set(), 0.0, set()
    for i, row in enumerate(shares):
        rw = f"{where}.shares[{i}]"
        _columns(rw, row, SHARE_COLUMNS, SHARE_COLUMNS)
        _member(rw, row['group'], SHARE_GROUPS, 'group', nullable=False)
        if row['group'] in seen:
            raise TroopFileError(f"{rw}.group: {row['group']!r} is in an earlier row of the doctrine")
        seen.add(row['group'])
        share = row['share']
        if isinstance(share, bool) or not isinstance(share, (int, float)) or not 0 < share <= 1:
            raise TroopFileError(f"{rw}.share: a number above 0 and at most 1 is required; got {share!r}")
        total += share
        types = row['types']
        if not isinstance(types, list) or not types:
            raise TroopFileError(f"{rw}.types: a non-empty list of troop types is required; got {types!r}")
        for t in types:
            _member(f"{rw}.types", t, set(troops) - {'levy'}, 'troop type', nullable=False)
            if t in typed:
                raise TroopFileError(f"{rw}.types: {t!r} is in an earlier row of the doctrine")
            typed.add(t)
    if total > 1 + 1e-9:
        raise TroopFileError(f"{where}.shares: the shares sum to {total}, over 1 (the levy takes what they leave)")


def _check_doctrines(rows: dict, posts: dict, troops: dict) -> None:
    """Each doctrine is `{commander_post, rows}` (B20.17): a post of the `line` formation (the commander's, never null) and a list of rows of exactly `DOCTRINE_COLUMNS`: classes of
    `MATCHUP_CLASSES` (each in one row of the doctrine at most, since a unit takes the one row of its class), a post of the `line` formation or null, and standing orders, a list the unit row's own
    validator accepts: `orderofbattle` runs it over every shipped doctrine when it loads, and `doctrine_orders` runs it again at each read (this module imports nothing of that one, which reads it). `balanced`, today's doctrine, is there and gives no order."""
    if not isinstance(rows, dict) or 'balanced' not in rows or not isinstance(rows['balanced'], dict) or rows['balanced'].get('rows'):
        raise TroopFileError("doctrines: a mapping with the doctrine 'balanced', whose rows are an empty list (today's doctrine gives no order), is required")
    for name, doctrine in rows.items():
        where = f"doctrines.{name}"
        if not isinstance(name, str) or not name.isidentifier() or not name.islower():
            raise TroopFileError(f"{where}: a doctrine is named by a lower-case word (a manoeuvre's name), got {name!r}")
        if not isinstance(doctrine, dict):
            raise TroopFileError(f"{where}: a mapping of {DOCTRINE_KEYS} is required; got {doctrine!r}")
        _columns(where, doctrine, DOCTRINE_KEYS, DOCTRINE_REQUIRED)
        if 'shares' in doctrine or name == 'balanced':
            _check_shares(where, doctrine.get('shares'), troops)
        _member(where, doctrine['commander_post'], posts, 'commander_post', nullable=False)
        if not isinstance(doctrine['rows'], list):
            raise TroopFileError(f"{where}.rows: a list of rows is required; got {doctrine['rows']!r}")
        taken = set()
        for i, row in enumerate(doctrine['rows']):
            rw = f"{where}.rows[{i}]"
            _columns(rw, row, DOCTRINE_COLUMNS, DOCTRINE_COLUMNS)
            classes = row['classes']
            if not isinstance(classes, list) or not classes:
                raise TroopFileError(f"{rw}.classes: a non-empty list of unit classes is required; got {classes!r}")
            for cls in classes:
                _member(f"{rw}.classes", cls, MATCHUP_CLASSES, 'class', nullable=False)
                if cls in taken:
                    raise TroopFileError(f"{rw}.classes: {cls!r} is in an earlier row of the doctrine (a unit takes the one row of its class)")
                taken.add(cls)
            _member(rw, row['post'], posts, 'post')
            if not isinstance(row['standing_orders'], list):
                raise TroopFileError(f"{rw}.standing_orders: a list of rows is required; got {row['standing_orders']!r}")
            if not row['standing_orders']:
                raise TroopFileError(f"{rw}.standing_orders: a row that gives no order is no row")


def check(data: dict, combat_weapons=None, config_names=()) -> None:
    """Refuse a troop file that breaks a rule above. `combat_weapons` is the roster's `{key: hands}` (read from the export by
    default); `config_names` is the `EngineConfig` field names, which the caller supplies (`tools/export_troops.py` reads them:
    this module cannot import `config.py`, which imports it, without making the two an import cycle). Raises `TroopFileError`."""
    if combat_weapons is None:
        combat_weapons = combat_weapon_hands()
    for column in (HEADER_KEYS + ROLE_COLUMNS + ARM_COLUMNS + CLASS_COLUMNS + CONTACT_COLUMNS + EXPOSURE_COLUMNS + LEVEL_COLUMNS
                   + MISSILE_COLUMNS + MATCHUP_COLUMNS + FIRST_TICK_COLUMNS + FATIGUE_COLUMNS + DRILL_COLUMNS + DEPLOYMENT_COLUMNS + SCALE_COLUMNS + FORMATION_COLUMNS + POST_COLUMNS + DOCTRINE_KEYS + DOCTRINE_COLUMNS + SHARE_COLUMNS + TROOP_COLUMNS):
        if column.upper() in config_names:
            raise TroopFileError(f"troop file: the name {column!r} is a column here and a field of `EngineConfig` "
                                 f"(`config.py`); a value has one owner, never both")
    for k in data:
        if k not in HEADER_KEYS and k not in META_KEYS:
            raise TroopFileError(f"troop file: unknown section {k!r} (allowed: {', '.join(HEADER_KEYS)})")
    for k in HEADER_KEYS:
        if k not in data:
            raise TroopFileError(f"troop file: missing section {k!r}")
    sites, tiers = set(data['site_kinds']), set(data['armour_tiers'])
    roles, arms, classes = data['role_specs'], data['arms'], data['classes']
    for role, spec in roles.items():
        _columns(f"role_specs.{role}", spec, ROLE_COLUMNS, ROLE_COLUMNS)
    for r in data['default_roles']:
        _member('default_roles', r, roles, 'role', nullable=False)
    for name, c in classes.items():
        _columns(f"classes.{name}", c, CLASS_COLUMNS, CLASS_COLUMNS)
        if not isinstance(c['front_only'], bool):
            raise TroopFileError(f"classes.{name}.front_only: true or false is required; got {c['front_only']!r}")
    for name, arm in arms.items():
        where = f"arms.{name}"
        _columns(where, arm, ARM_COLUMNS, ('class', 'duel_key', 'duel_key_status'))
        _member(where, arm['class'], classes, 'class', nullable=False)
        _member(where, arm['duel_key_status'], DUEL_KEY_STATUSES, 'duel_key_status', nullable=False)
        _member(where, arm['duel_key'], combat_weapons, "duel_key (a key of personal combat's weapon export)")
        _member(where, arm.get('sidearm'), combat_weapons, "sidearm (a key of personal combat's weapon export)")
        if (arm['duel_key'] is None) != (arm['duel_key_status'] == 'none'):
            raise TroopFileError(f"{where}: duel_key_status {arm['duel_key_status']!r} with duel_key {arm['duel_key']!r}; "
                                 f"`none` goes with a null `duel_key` and only with it")
        if arm['duel_key'] is None and arm.get('sidearm') is None:
            raise TroopFileError(f"{where}: neither a `duel_key` nor a `sidearm`; the duel has no weapon to read for it")
        if classes[arm['class']]['front_only'] and arm.get('sidearm') is None:
            raise TroopFileError(f"{where}: no `sidearm`; an arm of a `front_only` class needs one for the enemy at a man's side")
        fought = arm['duel_key'] or arm['sidearm']
        if combat_weapons.get(fought, 1) > 1 and combat_weapons.get(arm.get('sidearm'), 2) > 1:
            raise TroopFileError(f"{where}: no one-handed `sidearm`; {fought!r} takes both hands, and a man storming a wall has one")
        if 'mass_kg' in arm and name in combat_weapons:
            raise TroopFileError(f"{where}: mass stated twice -- `mass_kg` here and the key {name!r} in personal "
                                 f"combat's export; keep it in one place")
        _check_volley(where, arm)
    if DEFAULT_MISSILE_ARM not in arms or arms[DEFAULT_MISSILE_ARM]['class'] != MISSILE_CLASS:
        raise TroopFileError(f"arms: {DEFAULT_MISSILE_ARM!r} (the arm a ranged body of no missile arm shoots as) is not a missile arm of the file")
    _check_contact(data['contact'], arms, tiers)
    _check_matchups(data['matchups'])
    _columns('fatigue', data['fatigue'], FATIGUE_COLUMNS, FATIGUE_COLUMNS)
    for key, value in data['fatigue'].items():
        if key == 'carry':
            _member('fatigue.carry', value, FATIGUE_CARRY, 'carry', nullable=False)
        elif isinstance(value, bool) or not isinstance(value, (int, float)) or value < 0:
            raise TroopFileError(f"fatigue.{key}: a number of at least 0 is required; got {value!r}")
    _check_aftermath(data['aftermath'])
    _columns('drill', data['drill'], DRILL_COLUMNS, DRILL_COLUMNS)
    step = data['drill']['raw_discipline_step']
    if isinstance(step, bool) or not isinstance(step, int) or step < 0:
        raise TroopFileError(f"drill.raw_discipline_step: a whole number of at least 0 is required; got {step!r}")
    dep = data['deployment']
    _columns('deployment', dep, DEPLOYMENT_COLUMNS, DEPLOYMENT_COLUMNS)
    if isinstance(dep['cell_troops'], bool) or not isinstance(dep['cell_troops'], int) or dep['cell_troops'] < 1:
        raise TroopFileError(f"deployment.cell_troops: a whole number of at least 1 is required; got {dep['cell_troops']!r}")
    _member('deployment', dep['arm'], DEPLOYMENT_ARMS, 'arm', nullable=False)
    _columns('deployment.scale', dep['scale'], SCALE_COLUMNS, SCALE_COLUMNS)
    for key, value in list(dep['scale'].items()) + [('max_bouts', dep['max_bouts'])]:
        if isinstance(value, bool) or not isinstance(value, int) or value < 1:
            raise TroopFileError(f"deployment.{key}: a whole number of at least 1 is required; got {value!r}")
    for key in SQUAD_COLUMNS:
        cell = dep[key]
        _columns(f'deployment.{key}', cell, ('value', 'status'), ('value', 'status'))
        if isinstance(cell['value'], bool) or not isinstance(cell['value'], int) or cell['value'] < 1:
            raise TroopFileError(f"deployment.{key}: a whole number of at least 1 is required; got {cell['value']!r}")
        _member(f'deployment.{key}', cell['status'], STATUSES, 'status', nullable=False)
    _check_formations(data['formations'])
    _check_doctrines(data['doctrines'], data['formations'][DEFAULT_FORMATION]['posts'], data['troops'])
    _check_stand(data['stand'])
    _check_captured(data['captured'])
    _check_armour(data['armour'], data['armour_tiers'])
    for name, row in data['troops'].items():
        where = f"troops.{name}"
        _columns(where, row, TROOP_COLUMNS, TROOP_COLUMNS)
        if isinstance(row['depth'], bool) or not isinstance(row['depth'], int) or row['depth'] < 1:
            raise TroopFileError(f"{where}: depth must be a whole number of at least 1 (cells deep); got {row['depth']!r}")
        _member(where, row['primary'], arms, 'arm (primary)')
        _member(where, row['secondary'], arms, 'arm (secondary)')
        if row['secondary'] is not None and row['secondary'] == row['primary']:
            raise TroopFileError(f"{where}: secondary {row['secondary']!r} equals the primary")
        _member(where, row['armour'], tiers, 'armour tier')
        _member(where, row['training_site'], sites, 'site kind')
        _member(where, row['default_role'], roles, 'role (default_role)')
        for r in (row['roles'] or ()):
            _member(where, r, roles, 'role', nullable=False)


@functools.lru_cache(maxsize=None)
def _data() -> dict:
    """The exported document, imported once, on first use (`config.py` imports it at its own import, so `config` cannot be imported before the literal exists).
    The exporter checked it before writing it; `--check` pins it equal to the JSON."""
    from modules.mass_battle.troop_types.troops_data import DATA
    return DATA


def _rows() -> dict:
    return _data()['troops']


def troop_types() -> tuple:
    """Every troop row's name, in the file's order (the unmustered `infantry` body included)."""
    return tuple(_rows())


def row_of(troop_type) -> Optional[dict]:
    """A copy of the troop's row, or None; the name matched exactly."""
    row = _rows().get(troop_type) if isinstance(troop_type, str) else None
    return dict(row) if row is not None else None


def _lower(troop_type) -> str:
    return str(troop_type).strip().lower()


@functools.lru_cache(maxsize=None)
def _stats() -> dict:
    return stats_table()


@functools.lru_cache(maxsize=None)
def _mounted() -> frozenset:
    return mounted_types()


@functools.lru_cache(maxsize=None)
def _menus() -> dict:
    return role_menus()


@functools.lru_cache(maxsize=None)
def _sites() -> dict:
    return training_sites()


def stats_table() -> dict:
    """`{troop type: {skill, discipline, morale}}` for each row with a full stat line (today's `TROOP_TYPE_STATS`)."""
    return {t: {k: r[k] for k in STAT_COLUMNS} for t, r in _rows().items() if all(r[k] is not None for k in STAT_COLUMNS)}


def stats_for(troop_type) -> Optional[dict]:
    """The row's stat line as a fresh dict, or None for a type with no full stat line (and for None). Case-insensitive."""
    if troop_type is None:
        return None
    preset = _stats().get(_lower(troop_type))
    return dict(preset) if preset is not None else None


def mounted_types() -> frozenset:
    """The rows that fight mounted (today's `MOUNTED_TYPES`)."""
    return frozenset(t for t, r in _rows().items() if r['mounted'])


def is_mounted(troop_type) -> bool:
    """True iff the row says `mounted`. Case-sensitive, as `MOUNTED_TYPES` was."""
    return troop_type in _mounted()


def role_menus() -> dict:
    """`{troop type: its menu}` for each row with a menu of its own, then `'any': default_roles` (today's
    `TROOP_TYPE_ROLES`)."""
    menus = {t: list(r['roles']) for t, r in _rows().items() if r['roles'] is not None}
    menus['any'] = list(_data()['default_roles'])
    return menus


def roles_for(troop_type) -> list:
    """The roles a troop type may take: its own menu, else `default_roles`. Case-sensitive, as the table was."""
    menus = _menus()
    return list(menus.get(troop_type, menus['any']))


def role_spec_table() -> dict:
    """`{role: {'shape', 'instructions'}}` (today's `config.ROLE_SPEC`), the instructions a tuple."""
    return {r: {'shape': s['shape'], 'instructions': tuple(s['instructions'])} for r, s in _data()['role_specs'].items()}


def training_sites() -> dict:
    """`{troop type: (site kind, least condition fraction)}` for each row trained at a site (today's `TRAINING_SITE`)."""
    return {t: (r['training_site'], r['min_site_condition']) for t, r in _rows().items() if r['training_site'] is not None}


def training_site_for(troop_type) -> Optional[tuple]:
    """`(site_kind, min_condition_fraction)`, or None for a type that needs no site. Case-insensitive."""
    return _sites().get(_lower(troop_type))


def loadout_for_names(troop_type, in_hand='primary') -> tuple:
    """`(arm key, armour tier)` the row carries, the arm the one `in_hand` names, or `(None, None)` for an unknown type, a falsy one, or a row with
    neither (the unmustered `infantry`). Case-insensitive. `equipment.loadout_for` turns the names into records."""
    row = _rows().get(_lower(troop_type)) if troop_type else None
    if row is None or (row['primary'] is None and row['armour'] is None):
        return (None, None)
    return (row[in_hand], row['armour'])


def cell_cap_of(troop_type) -> Optional[int]:
    """The most troops a cell of the type holds, or None when the file has no row of that name (exact match). The
    density flag and the fallthrough to `CELL_CAP` are `config.cell_cap_for`'s."""
    row = _rows().get(troop_type) if isinstance(troop_type, str) else None
    return row['cell_cap'] if row is not None else None


def fatigue() -> dict:
    """The `fatigue` block as a fresh dict, `{row: number}` (B19.28: `lull_recover`, the stamina a column block regains at a between-turn lull)."""
    return dict(_data()['fatigue'])


def drill() -> dict:
    """The `drill` block as a fresh dict, `{raw_discipline_step}` (B22.24: the Discipline a raw unit is built without)."""
    return dict(_data()['drill'])


def deployment() -> dict:
    """The `deployment` block as a fresh dict, `{cell_troops, arm, scale, max_bouts, rows, files, field_exchanges}` (B19.17; `scale` and `max_bouts` B19.20; `scale` is a copy)."""
    block = dict(_data()['deployment'])
    block['scale'] = dict(block['scale'])
    return block


def stand() -> dict:
    """(B19.54) The `stand` block as a fresh dict, `{arm, obstacle: {term: number}}` (`obstacle` is a copy)."""
    block = dict(_data()['stand'])
    block['obstacle'] = dict(block['obstacle'])
    return block


def captured() -> dict:
    """(B19.60) The `captured` block as a fresh dict, `{ob, share: {band: fraction}, status}` (`share` is a copy)."""
    block = dict(_data()['captured'])
    block['share'] = dict(block['share'])
    return block


def rally_step_of(troop_type) -> int:
    """(B19.57) The step a body of `troop_type` adds to its side's rally obstacle: `armour.<tier>.rally_step` of its row's tier (a row with no armour, and a type
    the file has no row of, is the `none` tier) plus `mounted_rally_step` when the row is mounted. The one reading `orchestration.rally_roll` weights by men."""
    block = _data()['armour']
    _arm, tier = loadout_for_names(troop_type)
    return block[tier or 'none']['rally_step'] + (block[MOUNTED_RALLY] if troop_type in _mounted() else 0)


def formations() -> tuple:
    """Every formation's name, in the file's order (B19.18)."""
    return tuple(_data()['formations'])


def formation(name: str) -> dict:
    """The formation row `name` as a deep copy (`opening_rows`, `frontage`, `posts`, `default_post`); KeyError for a name that is none (B19.18)."""
    return copy.deepcopy(_data()['formations'][name])


def doctrines() -> tuple:
    """Every doctrine's name, in the file's order (B20.10)."""
    return tuple(_data()['doctrines'])


def doctrine(name: str) -> list:
    """The doctrine `name`'s rows as a deep copy (`classes`, `post`, `standing_orders` each); KeyError for a name that is none (B20.10)."""
    return copy.deepcopy(_data()['doctrines'][name]['rows'])


def doctrine_shares(name: str) -> tuple:
    """B22.32: the arms doctrine `name` raises an army in, `((group, share of a cohort's under-arms cap, (the troop types in order of preference)), ...)`; a doctrine with no `shares` raises `balanced`'s.
    KeyError for a name that is none, as `doctrine` does."""
    d = _data()['doctrines']
    return tuple((r['group'], r['share'], tuple(r['types'])) for r in (d[name].get('shares') or d['balanced']['shares']))


def doctrine_commander_post(name: str) -> str:
    """The post the commander rides at under doctrine `name`, a post of the `line` formation (B20.17, 27D-3); KeyError for a name that is none, as `doctrine` does."""
    return _data()['doctrines'][name]['commander_post']


def troop_class(troop_type, in_hand='primary') -> str:
    """(B19.62, MBA-06 step 1) The one of `MATCHUP_CLASSES` a troop type is, from its columns and no name: the class of its arm in hand, `mounted`
    and `charge`. Mounted: a missile arm is `horse_missile`, else `charge` above 0 is `horse_shock`, else `horse_light`. On foot: the arm's class
    maps through `FOOT_CLASS`, and a missile arm that is not carried is `crew`. KeyError for a type the file has no row for (it has no columns)."""
    row = _rows().get(troop_type) if isinstance(troop_type, str) else None
    if row is None:
        raise KeyError(f"troop_class: no troop row named {troop_type!r}")
    arm = _data()['arms'][row[in_hand]] if row[in_hand] is not None else None
    arm_class = arm['class'] if arm is not None else DEFAULT_ARM_CLASS
    if row['mounted']:
        return 'horse_missile' if arm_class == MISSILE_CLASS else ('horse_shock' if row['charge'] > 0 else 'horse_light')
    if arm_class == MISSILE_CLASS and arm.get('mass_kg') == 0:
        return 'crew'
    return FOOT_CLASS[arm_class]


def matchups() -> tuple:
    """(B19.62) Every matchup row as a deep copy, in the file's order."""
    return tuple(copy.deepcopy(_data()['matchups']))


def matchup_row(a_cls, d_cls, situation) -> Optional[dict]:
    """(B19.62, MBA-06 step 1) The row for attacker class, defender class and situation as a deep copy, or None: a missing row means the plain
    contact draw. For `situation == 'pursuit'` with no row of its own, the row keyed `(WILDCARD, WILDCARD)` answers; no other situation falls back."""
    rows = _data()['matchups']
    for key in ((a_cls, d_cls), (WILDCARD, WILDCARD) if situation == PURSUIT else None):
        if key is None:
            continue
        for row in rows:
            if (row['a'], row['d'], row['situation']) == (key[0], key[1], situation):
                return copy.deepcopy(row)
    return None


def depth_of(troop_type) -> int:
    """The row's default depth in cells (the unit formation's `depth`, B19.17); 1 for a type with no row. Exact match."""
    row = _rows().get(troop_type) if isinstance(troop_type, str) else None
    return row['depth'] if row is not None else 1


def charge_of(troop_type) -> int:
    """The row's charge penetration (ranks punched through on impact); 0 for a type with no row. Exact match, as the
    `== 'cavalry'` it replaced. A recoil that needs "a charger" asks for `charge_of(t) > 0`."""
    row = _rows().get(troop_type) if isinstance(troop_type, str) else None
    return row['charge'] if row is not None else 0


def wheels_fast(troop_type) -> bool:
    """True iff the row makes the fast enveloping wheel (today's `cavalry` and `light_cavalry`). Exact match."""
    row = _rows().get(troop_type) if isinstance(troop_type, str) else None
    return bool(row['wheel']) if row is not None else False


def default_role_of(troop_type) -> Optional[str]:
    """The role a body of this type takes when no role, shape or instructions are named (`Kite` for mounted archers),
    or None. Exact match."""
    row = _rows().get(troop_type) if isinstance(troop_type, str) else None
    return row['default_role'] if row is not None else None


def _class_row(troop_type, in_hand='primary') -> Optional[dict]:
    """The `classes` row of the class of the troop's arm in hand, or None for an unknown type (case-insensitive, as
    `reach_for` was) or one that carries no arm (the unmustered `infantry`)."""
    row = _rows().get(_lower(troop_type)) if troop_type is not None else None
    if row is None or row[in_hand] is None:
        return None
    data = _data()
    return data['classes'][data['arms'][row[in_hand]]['class']]


def reach_of(troop_type, in_hand='primary') -> Optional[float]:
    """The front-face reach of the arm in hand (its class's `reach`), or None when there is no arm to read; the
    fallthrough to the melee default is `registry.reach_for`'s."""
    cls = _class_row(troop_type, in_hand)
    return cls['reach'] if cls is not None else None


def _missile_arm(troop_type, in_hand='primary') -> Optional[str]:
    """The troop's arm in hand where that is a missile arm, else None (an unknown type, a falsy one, a row with no arm)."""
    row = _rows().get(_lower(troop_type)) if troop_type else None
    arm = row[in_hand] if row is not None else None
    return arm if arm is not None and _data()['arms'][arm]['class'] == MISSILE_CLASS else None


def volley_arm(troop_type, in_hand='primary') -> str:
    """The key of the missile arm a `ranged` body of this type shoots as (B19.51): its own arm in hand where that is a missile arm, else
    `DEFAULT_MISSILE_ARM` -- the arm `volley_range` and `volleys_of` read, named, for the seeds `contact.missile` keys by arm."""
    return _missile_arm(troop_type, in_hand) or DEFAULT_MISSILE_ARM


def volley_range(troop_type, in_hand='primary') -> tuple:
    """`(least, greatest)` cell distance at which a body of this type shoots (B19.21: the `range` of the arm in hand; the unmustered body and an
    unknown type shoot as `DEFAULT_MISSILE_ARM`). Read at every shot, so a document swapped in-process is the one read."""
    least, greatest = _data()['arms'][volley_arm(troop_type, in_hand)]['range']
    return (least, greatest)


def volleys_of(troop_type) -> float:
    """The volleys a body of this type starts with (B19.21: the `volleys` of the missile arm it carries, first or second; `DEFAULT_MISSILE_ARM`'s for any other)."""
    arm = next(filter(None, (_missile_arm(troop_type, h) for h in IN_HAND)), DEFAULT_MISSILE_ARM)
    return float(_data()['arms'][arm]['volleys'])


def missile_reach(troop_types) -> int:
    """The longest `range[1]` among the missile arms the given troop types carry, first or second; 0 where none carries one
    (the `auto` opening distance's input: a body that shoots only because its type is not a missile type adds none)."""
    arms = _data()['arms']
    return max([arms[a]['range'][1] for t in troop_types for a in (_missile_arm(t, h) for h in IN_HAND) if a is not None], default=0)


def support_ranks_of(troop_type, in_hand='primary') -> Optional[int]:
    """The ranks behind contact the arm in hand reaches (its class's `support_ranks`), or None when there is no arm to
    read; the floor of one is `registry.support_ranks_for`'s."""
    cls = _class_row(troop_type, in_hand)
    return cls['support_ranks'] if cls is not None else None


def side_hand_of(troop_type, in_hand='primary') -> str:
    """The hand (`IN_HAND`) the men on a struck flank or rear fight from: the other one when the arm in hand serves only to the front (its class's `front_only`: a levelled pike cannot be brought round
    to a man at one's side), else the same. The other column may be empty: they then have the arm's `sidearm`, and the ranks behind reach as for a body with no arm (one)."""
    cls = _class_row(troop_type, in_hand)
    if cls is None or not cls['front_only']:
        return in_hand
    return 'secondary' if in_hand == 'primary' else 'primary'


def side_arm_of(troop_type, in_hand='primary') -> Optional[str]:
    """The duel weapon of `side_hand_of`: the other arm the row carries (its `duel_key`, or its `sidearm`), else the `sidearm` of the arm in hand. None where the arm in hand serves every way."""
    hand = side_hand_of(troop_type, in_hand)
    if hand == in_hand:
        return None
    row, arms = _rows()[_lower(troop_type)], _data()['arms']
    return arms[row[in_hand]]['sidearm'] if row[hand] is None else arms[row[hand]]['duel_key'] or arms[row[hand]]['sidearm']


def climbing_arm_of(troop_type, in_hand='primary') -> Optional[tuple]:
    """`(hand, duel weapon)` for a man climbing a wall, who has one hand for his weapon: the arm in hand if it takes one hand (the exporter's `two_handed`), else the other arm the row carries if that does, else the `sidearm`
    of the arm in hand (`check` refuses a two-handed arm without one). `hand` is whose ranks behind reach, as `side_hand_of`'s. None for a row with no arm."""
    row, arms, both = _rows().get(_lower(troop_type)) if troop_type else None, _data()['arms'], _data().get('two_handed', ())
    if row is None or row[in_hand] is None:
        return None
    other = 'secondary' if in_hand == 'primary' else 'primary'
    for hand in (in_hand, other):
        weapon = row[hand] and (arms[row[hand]]['duel_key'] or arms[row[hand]]['sidearm'])
        if weapon and weapon not in both:
            return hand, weapon
    return other, arms[row[in_hand]]['sidearm']


def pole_in_hand(troop_type, in_hand='primary') -> bool:
    """Whether the arm in hand is a pole or a pike (`troop_class`); a type with no row holds none."""
    try:
        return troop_class(troop_type, in_hand) in ('foot_pole', 'foot_pike')
    except KeyError:
        return False


def has_second(troop_type) -> bool:
    """Whether the row carries a second arm (its `secondary` column). Exact match."""
    row = _rows().get(troop_type) if isinstance(troop_type, str) else None
    return row is not None and row['secondary'] is not None


def carry_factors_of(troop_type, in_hand='primary') -> tuple:
    """`(fatigue, step)`: what the row's loadout costs a body with that arm in hand (the exporter's `carry`): stamina is drained `fatigue` times as fast and regained that much more slowly, and
    the marching step is multiplied by `step`. `in_hand` `armour`: a man who has thrown his arms away. `(1.0, 1.0)` for a type the file has no row of."""
    row = _data().get('carry', {}).get(troop_type) if isinstance(troop_type, str) else None
    return tuple(row[in_hand]) if row is not None else (1.0, 1.0)


def reaches_behind(weapon_key) -> bool:
    """B30.05 (the squad's row rule (1)): whether a blow of the weapon record `weapon_key` (a duel kit record, `DuelState.form`'s kind) reaches past a standing front place.
    The troop file's `duel_key` READ IN REVERSE: the arm whose `duel_key` is the key, an `exact` arm before a `proxy` one and the file's order between equals, names the class; the
    class reaches behind when it is the missile class or its `support_ranks` is more than one (the same column `support_ranks_of` reads for a troop type). A key no arm
    carries is no class, and reaches no further than the front."""
    arms = _data()['arms']
    held = [a for a in arms.values() if a['duel_key'] is not None and a['duel_key'] == weapon_key]
    held.sort(key=lambda a: a['duel_key_status'] != 'exact')   # stable: the file's order stays between equals
    if not held:
        return False
    cls = held[0]['class']
    return cls == MISSILE_CLASS or _data()['classes'][cls]['support_ranks'] > 1

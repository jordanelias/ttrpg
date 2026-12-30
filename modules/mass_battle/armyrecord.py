"""modules.mass_battle.armyrecord -- the CONTENT of a faction's army record, as pure functions (ED-IN-0306, phase 2).

Jordan ruled on 2026-10-28 that a faction's army is a record of its own (an order of battle), not only
`PersonId[] at weight`. The season carries it as a `Record` of kind `army`; THIS module owns what that record's
`subject_matter` says and every operation on it, so the season verbs (`recruit`, `form`, `assign`, `order`) are thin:
they read the world for the facts a rule needs, call one function here, and write the result. Nothing here reads
a `World`.

THE SHAPE (`subject_matter`'s exact key set, which `rosters.yaml: record_kinds` mirrors):

    faction       the faction Proposition id the army belongs to
    strategy      a formation's name (`troop_types.table.formations()`, default `line`): the army's formation and nothing else (B20.02: the army-wide postures
                  `advance` and `defend` are off the record; a unit's posture is its own, set by a standing order)
    trained       ((cohort person id, troop type, count), ...)   troops raised and not yet in a unit
    units         ({name, troop_type, role, posture, target, standing_orders, assigned}, ...)
                  where `assigned` is ((cohort person id, count), ...) and `standing_orders` is ((trigger, behaviour[, ally]), ...), at most
                  `orderofbattle.STANDING_ORDER_CAP`, in priority order (B20.01; `(own_strength:F, {stance: retreat})` is the old fall-back point); a unit row may also carry `officer`, the id of the
                  person who commands it (absent -> none; `order` sets it), and `depth` and `width`, its unit formation in cells (absent ->
                  the troop file's depth and the width its troops fill; B19.17, `orderofbattle.cells_for`), and `post`, where it
                  stands in the army's formation (absent -> its class's `default_post`; B19.18), and `absent`, `((cohort, kind, count, tick[, through]), ...)`, the men a battle took
                  out of `assigned` that are alive and still the cohort's (kind in `ABSENT_KINDS`: injured, fled; `tick` the season the loss was written, `through` the season
                  `world_q.army_strength` has drawn their return through, absent -> `tick`; B22.02), and `last_field`, `(season, day, stamina_left)`, when the unit last fought and the share
                  of full stamina it ended with (absent -> none; B22.03), `drill`, a whole number (absent -> 0; `ED-IN-0627`), what its drill adds to the Discipline of its kind (`orderofbattle._spec_for`), `new`, the men who joined since its last drill, and `drilled`, the season of that drill. The unit row's optional keys are
                  named here and nowhere else: `rosters.yaml: record_kinds` mirrors the record's top-level keys only
    commander_post  the NAME of the unit the commander rides with, or None for the army's rear centre (27A-3); `validate`
                  refuses a name that is no unit of the record. A record built before the key existed validates as it did.
    doctrine      the share of each kind of troop the army is raised to (a key of `references/troops.yaml: doctrines`, default `DEFAULT_DOCTRINE`); `target` reads it (B22.18)
    footing       whether the army is kept at peace strength or war strength (a key of `FOOTING_SHARE`, default `DEFAULT_FOOTING`); `target` scales by it (B22.18). A record
                  lacking either key validates as carrying the default.

A TROOP IS A HEADCOUNT OF A COHORT: `trained` and `assigned` name the cohort `Person` the people are drawn from and how
many, so the season can check the army never holds more of a cohort than its weight allows (this module checks the
arithmetic of its own record). Every function returns a NEW record and never mutates its argument; a rule broken
raises ValueError, which the verb turns into its refusal.

`to_order_of_battle` is the one reader the battle uses: it turns the record into `orderofbattle.OrderOfBattle`,
scaling each cohort's count by how much of that cohort is still fit to fight.
"""
from __future__ import annotations

import math
from dataclasses import replace
from fractions import Fraction
from types import SimpleNamespace
from typing import Callable, Optional

from engine.dice_engine.dice_engine import Degree
from modules.mass_battle.armies import UNIT_CAP
from modules.mass_battle.config import BLOCK_SIZE, CELL_FLOOR, MAX_TROOPS_PER_UNIT, MIN_ARMY_TROOPS, MIN_CELLS_PER_UNIT, MIN_UNITS_PER_ARMY, STAMINA_MAX, UNIT_ROUT_FLOOR
from modules.mass_battle.orderofbattle import (POSTURES, TARGETINGS, OrderOfBattle, UnitRow, _posts_for, class_of, doctrine_orders, formation_of,
                                               validate_standing_orders, units_needed)
from modules.mass_battle.troop_types import table as _troops
from modules.mass_battle.troop_types.recruitment import TRAINING_SITE, TROOPS_PER_WEIGHT, recruit_limit, under_arms_cap
from modules.mass_battle.troop_types.registry import ROLE_OF, TROOP_TYPE_STATS, roles_for, stats_for

__all__ = ['KEYS', 'new', 'raised', 'by_type', 'unassigned', 'form', 'assign', 'release', 'order', 'set_strategy', 'set_commander_post',
           'validate', 'to_order_of_battle', 'apply', 'OPS', 'fielded', 'disband', 'discharge', 'cohort_claims', 'options', 'post_holders',
           'commander_unit_for', 'window_odds', 'ABSENT_KINDS', 'LOSS_KINDS', 'lose', 'restore', 'strike', 'entering', 'under_arms',
           'DEFAULT_DOCTRINE', 'DEFAULT_FOOTING', 'FOOTING_SHARE', 'target', 'step', 'set_doctrine', 'set_footing']

#: `subject_matter`'s exact key set. `engine/season/rosters.yaml: record_kinds.values.army` mirrors it and a test pins
#: the two equal.
KEYS = ('faction', 'strategy', 'trained', 'units', 'commander_post', 'doctrine', 'footing')

#: The keys a record may omit (27A-3: a record built before the key existed is still whole; B22.18: a record without `doctrine` and `footing` carries the defaults below).
_OPTIONAL_KEYS = ('commander_post', 'doctrine', 'footing')

#: B22.18: the doctrine and the footing a record carries when it names none. The doctrine is a key of `references/troops.yaml: doctrines` (`balanced`, the one `ArmyPresetQuery` plans on).
DEFAULT_DOCTRINE = 'balanced'
DEFAULT_FOOTING = 'peace'

#: B22.18: the share of the doctrine's full strength an army is kept at, by footing. [ASSUMPTION; medium; Jordan to correct; revert: 1.0 for both.]
FOOTING_SHARE = {'peace': 0.25, 'war': 1.0}  # [canonical: 14_VERBS_MILITARY_C Edit 1 -- ASSUMPTION: a quarter at peace, the whole at war; Jordan to correct]

#: B22.02 (`27_MB_E`, MB lexicon D-17): the two kinds of loss a unit row HOLDS, men alive and still the cohort's who are not in the line (`absent`), and the four kinds a battle writes: the
#: dead and the taken (captured) leave the row and the army altogether.
ABSENT_KINDS = ('injured', 'fled')
LOSS_KINDS = ('dead', 'injured', 'fled', 'taken')


def _check_strategy(strategy) -> None:
    """Refuse a strategy that is not a formation's name (B20.02). The accepted set is the troop file's own rows, read where it is read;
    `orderofbattle.STRATEGIES` is the engine's posture table for an order of battle a host builds, not the record's roster."""
    if strategy not in _troops.formations():
        raise ValueError(f"unknown strategy {strategy!r} (known: {sorted(_troops.formations())})")


def _check_doctrine(doctrine) -> None:
    """B22.18: refuse a doctrine that is none of `references/troops.yaml: doctrines`, read where it is read (`troop_types/table.py`)."""
    if doctrine not in _troops.doctrines():
        raise ValueError(f"unknown doctrine {doctrine!r} (known: {sorted(_troops.doctrines())})")


def _check_footing(footing) -> None:
    if footing not in FOOTING_SHARE:
        raise ValueError(f"unknown footing {footing!r} (known: {sorted(FOOTING_SHARE)})")


def new(faction: str, strategy: str = 'line', doctrine: str = DEFAULT_DOCTRINE, footing: str = DEFAULT_FOOTING) -> dict:
    """An empty army record for `faction`."""
    _check_strategy(strategy)
    _check_doctrine(doctrine)
    _check_footing(footing)
    return {'faction': faction, 'strategy': strategy, 'trained': (), 'units': (), 'commander_post': None, 'doctrine': doctrine, 'footing': footing}


def _type(troop_type: str) -> str:
    t = str(troop_type).strip().lower()
    if stats_for(t) is None:
        raise ValueError(f"unknown troop type {troop_type!r}")
    return t


def _pos(count) -> int:
    if int(count) != count or count <= 0:
        raise ValueError(f"a count must be a positive whole number, got {count!r}")
    return int(count)


def _merge(rows, key, delta):
    """`rows` as ((*key, n), ...) with `delta` added to the row for `key`, dropping a row that reaches 0."""
    out, hit = [], False
    for r in rows:
        if tuple(r[:-1]) == tuple(key):
            hit = True
            n = r[-1] + delta
            if n < 0:
                raise ValueError(f"{key!r} would go below zero")
            if n:
                out.append((*key, n))
        else:
            out.append(tuple(r))
    if not hit:
        if delta < 0:
            raise ValueError(f"{key!r} is not held")
        if delta:
            out.append((*key, delta))
    return tuple(out)


def by_type(record: dict, cohort: Optional[str] = None) -> dict:
    """Troops under arms by type, trained and assigned together (and the absent, B22.02: injured and fled men are alive and still the cohort's): the figure the population cap counts. With
    `cohort`, only the troops drawn from that cohort (the cap is per cohort: a cohort is the population)."""
    out: dict = {}
    for c, t, n in record['trained']:
        if cohort is None or c == cohort:
            out[t] = out.get(t, 0) + n
    for sf in record['units']:
        for c, n in (*sf['assigned'], *((e[0], e[2]) for e in sf.get('absent', ()))):       # B22.02: an absent man is alive and still the cohort's
            if cohort is None or c == cohort:
                out[sf['troop_type']] = out.get(sf['troop_type'], 0) + n
    return out


def cohort_claims(record: Optional[dict], others, cohort: str) -> dict:
    """Troops already under arms from `cohort`, by type, across `record` (None for no army yet) and every record in
    `others`: the figure `recruit_limit` reads as `raised`. The cap is the cohort's population, whichever army it is
    raised into."""
    given: dict = dict(by_type(record, cohort)) if record is not None else {}
    for other in others:
        for t, k in by_type(other, cohort).items():
            given[t] = given.get(t, 0) + k
    return given


def raised(record: dict, cohort: str, troop_type: str, count) -> dict:
    """The record with `count` more troops of `troop_type` drawn from `cohort`, trained and unassigned. The caller
    has already checked the population and training limits (`troop_types.recruitment.recruit_limit`)."""
    t, n = _type(troop_type), _pos(count)
    return {**record, 'trained': _merge(record['trained'], (cohort, t), n)}


def unassigned(record: dict, cohort: str, troop_type: str) -> int:
    """Trained troops of `troop_type` from `cohort` not yet in any unit."""
    t = _type(troop_type)
    return sum(n for c, tt, n in record['trained'] if c == cohort and tt == t)


def _sf_index(record: dict, name: str) -> int:
    for i, sf in enumerate(record['units']):
        if sf['name'] == name:
            return i
    raise ValueError(f"no unit named {name!r}")


def _replace_sf(record: dict, i: int, sf: dict) -> dict:
    sfs = list(record['units'])
    sfs[i] = sf
    return {**record, 'units': tuple(sfs)}


def _start_drill(troop_type: str) -> int:
    """The drill a newly formed unit of the kind starts at, and new men bring it down to: `drill.lowest`, or as much of it as the kind's own Discipline leaves above 1 (a levy, at 1, starts at 0)."""
    return max(_troops.drill()['lowest'], 1 - stats_for(troop_type)['discipline'])


def _with_drill(sf: dict, drill: int, new: int, **more) -> dict:
    """`sf` with that `drill` and those `new` men, each key there only when it is not 0."""
    out = {k: v for k, v in sf.items() if k not in ('drill', 'new')}
    return {**out, **({'drill': drill} if drill else {}), **({'new': new} if new else {}), **more}


def _drilled(sf: dict, tick: int) -> dict:
    """`sf` a step better drilled, up to `drill.highest`, its new men now as good as the rest; unchanged where it has had its step this season."""
    if sf.get('drilled') == tick:
        return sf
    return _with_drill(sf, min(_troops.drill()['highest'], sf.get('drill', 0) + 1), 0, drilled=tick)


def drill(record: dict, name: str, tick: int) -> dict:
    """`ED-IN-0627`: the record after unit `name` drilled through the season `tick`. That its commander was with it and it stayed where it was is the host's to know."""
    i = _sf_index(record, name)
    sf = record['units'][i]
    if not _strength(sf):
        raise ValueError(f"unit {name!r} has no men to drill")
    return _replace_sf(record, i, _drilled(sf, tick))


def _joined(sf: dict, n: int) -> dict:
    """`sf`, its `n` new men already in it: where one in `drill.new_one_in` is now new since its last drill it drops a step, never below where its kind starts."""
    have, least = sf.get('drill', 0), _start_drill(sf['troop_type'])
    if have <= least:
        return sf
    new = sf.get('new', 0) + n
    return _with_drill(sf, have - 1, 0) if new * _troops.drill()['new_one_in'] >= _held(sf) else _with_drill(sf, have, new)


def _left(sf: dict, was: int) -> dict:
    """`sf`, which had `was` men, after some left it: the new among them left in the same share as the rest."""
    return _with_drill(sf, sf.get('drill', 0), sf['new'] * _strength(sf) // was) if sf.get('new') and was else sf


def form(record: dict, name: str, troop_type: str, role: Optional[str] = None) -> dict:
    """The record with a new, empty unit `name` of `troop_type`, its men not yet drilled (`_start_drill`). Fields beyond name, type and role start
    unset; `order` sets them. Refuses a duplicate name, an unknown type, a role outside the type's menu, and a
    twelfth unit (`armies.UNIT_CAP`)."""
    t = _type(troop_type)
    if not isinstance(name, str) or not name.strip():
        raise ValueError(f"a unit needs a name (a non-empty string), got {name!r}")
    if any(sf['name'] == name for sf in record['units']):
        raise ValueError(f"duplicate unit name {name!r}")
    if len(record['units']) >= UNIT_CAP:
        raise ValueError(f"an army holds at most {UNIT_CAP} units")
    if role is not None and role not in roles_for(t):
        raise ValueError(f"role {role!r} is not in {t!r}'s menu {roles_for(t)}")
    sf = _with_drill({'name': name, 'troop_type': t, 'role': role, 'posture': None, 'target': None, 'standing_orders': (), 'assigned': ()}, _start_drill(t), 0)
    return {**record, 'units': (*record['units'], sf)}


def assign(record: dict, name: str, cohort: str, count) -> dict:
    """Move `count` trained troops of the unit's type, from `cohort`, into unit `name`. A negative
    `count` is not accepted: to move troops out, assign them to the other unit after `release`. W6: no unit passes `MAX_TROOPS_PER_UNIT`,
    counting the absent who have a place to come back to (`_held`)."""
    n = _pos(count)
    i = _sf_index(record, name)
    sf = record['units'][i]
    have = unassigned(record, cohort, sf['troop_type'])
    if n > have:
        raise ValueError(f"{cohort!r} has only {have} trained {sf['troop_type']} unassigned, asked for {n}")
    if _held(sf) + n > MAX_TROOPS_PER_UNIT:
        raise ValueError(f"unit {name!r} holds {_held(sf)} of {MAX_TROOPS_PER_UNIT} men, no place for {n} more")
    trained = _merge(record['trained'], (cohort, sf['troop_type']), -n)
    sf2 = {**sf, 'assigned': _merge(sf['assigned'], (cohort,), n)}
    return _replace_sf({**record, 'trained': trained}, i, _joined(sf2, n))


def release(record: dict, name: str, cohort: str, count) -> dict:
    """The reverse of `assign`: return `count` troops from unit `name` to the trained, unassigned pool."""
    n = _pos(count)
    i = _sf_index(record, name)
    sf = record['units'][i]
    sf2 = _left({**sf, 'assigned': _merge(sf['assigned'], (cohort,), -n)}, _strength(sf))
    trained = _merge(record['trained'], (cohort, sf['troop_type']), n)
    return _replace_sf({**record, 'trained': trained}, i, sf2)


def disband(record: dict, name: str, pool: Fraction = Fraction(1)) -> dict:
    """The record without unit `name`; every man in it returns to the trained, unassigned pool, so no one is
    lost (B22.24: `pool` is the share of each cohort's men that return, rounded up, the rest sent home; 1, the whole, is the old rule). A commander who rode with it rides with the army's rear centre again (`commander_post` None): a post naming no unit is refused."""
    i = _sf_index(record, name)
    sf = record['units'][i]
    trained = record['trained']
    for cohort, n in (*sf['assigned'], *((e[0], e[2]) for e in sf.get('absent', ()))):      # B22.02: no man is lost, absent ones included [ASSUMPTION: they return to the pool with the rest]
        back = min(n, math.ceil(pool * n))
        if back > 0:
            trained = _merge(trained, (cohort, sf['troop_type']), back)
    sfs = tuple(_without_ally(s, name) for j, s in enumerate(record['units']) if j != i)
    post = record.get('commander_post')
    return {**record, 'trained': trained, 'units': sfs, 'commander_post': None if post == name else post}


def _without_ally(sf: dict, gone: str) -> dict:
    """`sf` without the standing orders that name `gone` as their ally (B20.20): an `ally_at` order watches a sibling unit, and once that unit is not on the field (disbanded here,
    or dropped from the order of battle for want of strength, `to_order_of_battle`) the order can never fire and `orderofbattle.validate` would refuse the whole army at the field."""
    rows = tuple(sf.get('standing_orders', ()))
    kept = tuple(r for r in rows if len(r) < 3 or r[2] != gone)
    return sf if len(kept) == len(rows) else {**sf, 'standing_orders': kept}


def discharge(record: dict, cohort: str, troop_type: str, count) -> dict:
    """The record with `count` trained, UNASSIGNED troops of `troop_type` from `cohort` sent home: they leave the army
    and stop counting against the cohort's cap. Troops in a unit are released (`assign` with a negative count,
    or `disband`) before they can be discharged."""
    t, n = _type(troop_type), _pos(count)
    have = unassigned(record, cohort, t)
    if n > have:
        raise ValueError(f"{cohort!r} has only {have} trained {t} unassigned, asked to discharge {n}")
    return {**record, 'trained': _merge(record['trained'], (cohort, t), -n)}


def _unit_absent(sf: dict) -> tuple:
    return tuple(tuple(e) for e in sf.get('absent', ()))


def _with_absent(sf: dict, absent: tuple) -> dict:
    """`sf` with `absent` as its row, the key dropped when it is empty (a row that never lost a man is the row it always was)."""
    out = {k: v for k, v in sf.items() if k != 'absent'}
    return {**out, 'absent': absent} if absent else out


def lose(record: dict, name: str, losses, tick: int = 0, last_field=None, fought: bool = False) -> dict:
    """B22.02: the record after a battle took men from unit `name`. `losses` is `((cohort, dead, injured, fled, taken), ...)`, whole counts of the four `LOSS_KINDS` of that cohort's
    men in the unit; `assigned` falls by all four (refused below zero), and the injured and the fled are appended to the unit's `absent` as `(cohort, kind, count, tick)`, the
    dead and the taken gone from the row (they are the battle's own record). `last_field`, `(season, day, stamina_left)`, is written to the row when given (B22.03); `losses=()` with one is
    that write alone. A loss of nobody changes nothing."""
    i = _sf_index(record, name)
    sf = record['units'][i]
    assigned, absent = sf['assigned'], list(_unit_absent(sf))
    for cohort, *counts in losses:
        if len(counts) != len(LOSS_KINDS) or any(isinstance(n, bool) or int(n) != n or n < 0 for n in counts):
            raise ValueError(f"losses of {cohort!r} must be {len(LOSS_KINDS)} whole counts of {LOSS_KINDS}, got {counts!r}")
        dead, injured, fled, taken = (int(n) for n in counts)
        if dead + injured + fled + taken:
            assigned = _merge(assigned, (cohort,), -(dead + injured + fled + taken))
        absent += [(cohort, kind, n, int(tick)) for kind, n in (('injured', injured), ('fled', fled)) if n]
    row = _with_absent(_left({**sf, 'assigned': assigned}, _strength(sf)), tuple(absent))
    if last_field is not None:
        row['last_field'] = tuple(last_field)
    return _replace_sf(record, i, _drilled(row, int(tick)) if fought and _strength(row) and row.get('drill', 0) < 0 else row)      # a battle makes raw men soldiers, and no more: only drill trains them


def _take(sf: dict, cohort: str, kind: str, count, tick=None, through=None) -> tuple:
    """`(absent after, the count taken)`: `count` men of `(cohort, kind)` out of the unit's `absent`, the loss written at `tick` first when one is named, else the oldest first. A
    `through` is written on every entry left of the cohort and kind that was taken from (B22.05: the season its return has been drawn through). Refused when fewer are absent."""
    n = _pos(count)
    if kind not in ABSENT_KINDS:
        raise ValueError(f"{kind!r} is not a kind a row holds absent (known: {ABSENT_KINDS})")
    rows = list(_unit_absent(sf))
    held = sorted((j for j, e in enumerate(rows) if e[0] == cohort and e[1] == kind and (tick is None or e[3] == tick)), key=lambda j: (rows[j][3], j))
    if sum(rows[j][2] for j in held) < n:
        raise ValueError(f"unit {sf['name']!r} has only {sum(rows[j][2] for j in held)} {kind} men of {cohort!r} absent, asked for {n}")
    left = n
    for j in held:
        c, k, have, t, *rest = rows[j]
        take = min(have, left)
        left -= take
        rows[j] = (c, k, have - take, t, *([through] if through is not None else rest))      # every entry of the selection is stamped, the ones it took nothing from too
    return tuple(e for e in rows if e[2] > 0), n


def restore(record: dict, name: str, cohort: str, kind: str, count, tick=None, through=None) -> dict:
    """B22.02: `count` of `cohort`'s absent `kind` men in unit `name` back into `assigned` (the oldest loss first, or the loss written at `tick`); refused where fewer are absent, so no man
    is returned who was not lost and the dead and the taken, who are not held, can never be. `through` stamps the entries it leaves (see `_take`)."""
    i = _sf_index(record, name)
    sf = record['units'][i]
    absent, n = _take(sf, cohort, kind, count, tick, through)
    return _replace_sf(record, i, _with_absent({**sf, 'assigned': _merge(sf['assigned'], (cohort,), n)}, absent))


def strike(record: dict, name: str, cohort: str, kind: str, count, tick=None) -> dict:
    """B22.05: `count` of `cohort`'s absent `kind` men struck from unit `name`'s `absent` and from the army (the injured who did not mend in the window, the fled who deserted): they are no
    longer the army's and stop counting against the cohort's cap. Refused where fewer are absent."""
    i = _sf_index(record, name)
    sf = record['units'][i]
    absent, _n = _take(sf, cohort, kind, count, tick)
    return _replace_sf(record, i, _with_absent(sf, absent))


def entering(left: Optional[float], rested: int, road: int, arrived: int, hungry: bool) -> float:
    """THE SHARE OF FULL STAMINA A UNIT ENTERS A FIELD AT (`references/troops.yaml: fatigue`): the lowest of what its last battle, its march and an empty store leave it, none added to another. `left` is what it ended its last
    battle with (None: it has fought none) and `rested` the days it has stayed put since; `road` the legs of its march and `arrived` the days since that ended; `hungry`, its lord's store cannot feed it abroad."""
    f = _troops.fatigue()
    day, fresh = f['day_rest'], float(STAMINA_MAX)
    battle = fresh if left is None else left * STAMINA_MAX + day * max(0, rested)
    march = fresh - min(f['road_most'], f['road_leg'] * max(0, road - 1)) + day * max(0, arrived)
    return max(0.0, min(fresh, battle, march, f['hungry'] if hungry else fresh)) / STAMINA_MAX


_UNSET = object()


def _cells(name: str, v) -> Optional[int]:
    """A unit formation's `depth` or `width` (B19.17): None, or a whole number of cells of at least 1."""
    if v is not None and (isinstance(v, bool) or not isinstance(v, int) or v < 1):
        raise ValueError(f"{name} must be a whole number of cells of at least 1, or None, got {v!r}")
    return v


def _post(record: dict, post) -> None:
    """B19.18: `post` is a post of the formation the record's strategy names (`troops.yaml: formations`), or it is refused."""
    known = _troops.formation(formation_of(record['strategy']))['posts']
    if post not in known:
        raise ValueError(f"post {post!r} is not a post of the {formation_of(record['strategy'])!r} formation (known: {sorted(known)})")


def order(record: dict, name: str, *, role=_UNSET, posture=_UNSET, target=_UNSET, standing_orders=_UNSET,
          officer=_UNSET, depth=_UNSET, width=_UNSET, post=_UNSET) -> dict:
    """Set unit `name`'s tactics: its role (from its type's menu), posture, targeting preference, standing orders (`((trigger, behaviour[, ally]), ...)`, the ally the name of a sibling unit, required on `ally_at` and refused on any other trigger,
    from the closed sets `battle_orders.json` exports, at most the cap, `immediate` only last: `orderofbattle.validate_standing_orders`; None or `()` clears them),
    officer (a person id, or None for none: the key is dropped from the row) and unit formation, `depth` and `width` in cells (a whole
    number of at least 1, or None for the troop file's: the key is dropped from the row) and `post` (a post of the army's formation, or None for
    its class's default: the key is dropped from the row). A field left out is unchanged; passing None clears it. Validated as `orderofbattle.validate`
    validates a unit."""
    i = _sf_index(record, name)
    sf = dict(record['units'][i])
    if role is not _UNSET:
        if role is not None and role not in roles_for(sf['troop_type']):
            raise ValueError(f"role {role!r} is not in {sf['troop_type']!r}'s menu {roles_for(sf['troop_type'])}")
        sf['role'] = role
    if posture is not _UNSET:
        if posture is not None and posture not in POSTURES:
            raise ValueError(f"posture {posture!r} not in {POSTURES}")
        sf['posture'] = posture
    if target is not _UNSET:
        if target not in TARGETINGS:
            raise ValueError(f"target {target!r} not in {TARGETINGS}")
        sf['target'] = target
    if standing_orders is not _UNSET:
        sf['standing_orders'] = validate_standing_orders(() if standing_orders is None else standing_orders, troop_type=sf['troop_type'])
        for row in sf['standing_orders']:
            if len(row) == 3 and (row[2] == name or row[2] not in {u['name'] for u in record['units']}):      # B20.20: an ally is another unit of the record
                raise ValueError(f"order {row[0]!r} names ally {row[2]!r}, which is no other unit of the record (units: {[u['name'] for u in record['units']]})")
    if officer is not _UNSET:
        if officer is None:
            sf.pop('officer', None)
        elif not isinstance(officer, str) or not officer.strip():
            raise ValueError(f"officer must be a person id (a non-empty string) or None, got {officer!r}")
        else:
            sf['officer'] = officer
    for col, v in (('depth', depth), ('width', width)):
        if v is not _UNSET:
            if _cells(col, v) is None:
                sf.pop(col, None)
            else:
                sf[col] = v
    if post is not _UNSET:
        if post is None:
            sf.pop('post', None)
        else:
            _post(record, post)
            sf['post'] = post
    return _replace_sf(record, i, sf)


def set_strategy(record: dict, strategy: str) -> dict:
    """The record under a different strategy (a formation's name). Refused if a unit stands at a post the strategy's formation has no row for."""
    _check_strategy(strategy)
    out = {**record, 'strategy': strategy}
    for sf in out['units']:
        if sf.get('post') is not None:
            _post(out, sf['post'])
    return out


def set_commander_post(record: dict, post: Optional[str]) -> dict:
    """The record with the commander riding with unit `post` (None: the army's rear centre). Refuses a name that is no unit."""
    if post is not None and not any(sf['name'] == post for sf in record['units']):
        raise ValueError(f"commander_post {post!r} names no unit of the record")
    return {**record, 'commander_post': post}


def set_doctrine(record: dict, doctrine: str) -> dict:
    """B22.24: the record under another doctrine (a key of `references/troops.yaml: doctrines`; refused otherwise). The units are not touched: `step('order')` brings them to it."""
    _check_doctrine(doctrine)
    return {**record, 'doctrine': doctrine}


def set_footing(record: dict, footing: str) -> dict:
    """B22.24: the record kept at another footing (a key of `FOOTING_SHARE`; refused otherwise). The men are not touched: `step('recruit')` and `step('discharge')` bring them to it."""
    _check_footing(footing)
    return {**record, 'footing': footing}


def post_holders(record: dict) -> dict:
    """`{unit name: the post it stands at}` for the record's units, in order (B20.17): the unit's own `post`, else its class's `default_post`, as the formation lays the
    army out (`orderofbattle._posts_for`, the one owner of that reading; a second would drift from where a unit is placed)."""
    sfs = record['units']
    names = _posts_for([class_of(sf['troop_type']) for sf in sfs], [sf.get('post') for sf in sfs], formation_of(record['strategy']))
    return {sf['name']: post for sf, post in zip(sfs, names)}


def commander_unit_for(record: dict, doctrine: str) -> Optional[str]:
    """The name of the unit the commander rides with under `doctrine` (B20.17, 27D-3): the first unit standing at the doctrine's `commander_post`
    (`troops.yaml: doctrines.<name>.commander_post`, a post name), or None where no unit stands there, which is the army's rear centre. KeyError for a doctrine that is none."""
    post = _troops.doctrine_commander_post(doctrine)
    return next((name for name, at in post_holders(record).items() if at == post), None)


def validate(record: dict) -> None:
    """Refuse a record that is not well formed: wrong key set, an unknown strategy or troop type, a non-positive
    count, a duplicate unit name, or more than `UNIT_CAP` units. Raises ValueError."""
    if not set(KEYS) - set(_OPTIONAL_KEYS) <= set(record) <= set(KEYS):
        raise ValueError(f"army record keys {sorted(record)} are not {sorted(KEYS)} (optional: {sorted(_OPTIONAL_KEYS)})")
    _check_strategy(record['strategy'])
    _check_doctrine(record.get('doctrine', DEFAULT_DOCTRINE))
    _check_footing(record.get('footing', DEFAULT_FOOTING))
    for c, t, n in record['trained']:
        _type(t)
        _pos(n)
    names = [sf['name'] for sf in record['units']]
    if len(set(names)) != len(names):
        raise ValueError("duplicate unit name")
    if len(names) > UNIT_CAP:
        raise ValueError(f"more than {UNIT_CAP} units")
    post = record.get('commander_post')
    if post is not None and post not in names:
        raise ValueError(f"commander_post {post!r} names no unit of the record (units: {names})")
    for sf in record['units']:
        _type(sf['troop_type'])
        for _c, n in sf['assigned']:
            _pos(n)
        validate_standing_orders(sf.get('standing_orders', ()), f"unit {sf['name']!r}: standing_orders", sf['troop_type'])
        if sf.get('officer') is not None and not (isinstance(sf['officer'], str) and sf['officer'].strip()):
            raise ValueError(f"unit {sf['name']!r}: officer must be a person id, got {sf['officer']!r}")
        for col in ('depth', 'width'):
            _cells(f"unit {sf['name']!r}: {col}", sf.get(col))
        if sf.get('post') is not None:
            _post(record, sf['post'])
        for e in sf.get('absent', ()):
            if len(e) not in (4, 5) or e[1] not in ABSENT_KINDS or not isinstance(e[0], str):
                raise ValueError(f"unit {sf['name']!r}: an absent entry is (cohort, {'|'.join(ABSENT_KINDS)}, count, tick[, through]), got {e!r}")
            _pos(e[2])
            if any(isinstance(t, bool) or not isinstance(t, int) or t < 0 for t in e[3:]) or (len(e) == 5 and e[4] < e[3]):
                raise ValueError(f"unit {sf['name']!r}: an absent entry's ticks are whole seasons, `through` not before `tick`, got {e!r}")
        d, least, most = sf.get('drill', 0), _troops.drill()['lowest'], _troops.drill()['highest']
        if isinstance(d, bool) or not isinstance(d, int) or not least <= d <= most:
            raise ValueError(f"unit {sf['name']!r}: drill is a whole number from {least} to {most}, got {d!r}")
        for col in ('new', 'drilled'):
            if isinstance(sf.get(col, 0), bool) or not isinstance(sf.get(col, 0), int) or sf.get(col, 0) < 0:
                raise ValueError(f"unit {sf['name']!r}: {col} is a whole number of at least 0, got {sf[col]!r}")
        lf = sf.get('last_field')
        if lf is not None and not (isinstance(lf, (tuple, list)) and len(lf) == 3 and all(isinstance(n, int) and not isinstance(n, bool) and n >= 0 for n in lf[:2])
                                   and isinstance(lf[2], (int, float)) and not isinstance(lf[2], bool) and 0.0 <= lf[2] <= 1.0):
            raise ValueError(f"unit {sf['name']!r}: last_field is (season, day, a stamina share in [0, 1]), got {lf!r}")


def to_order_of_battle(record: dict, fitness: Optional[Callable[[str], float]] = None) -> OrderOfBattle:
    """The `OrderOfBattle` the battle fights with. Each unit's strength is the sum over its assigned cohorts
    of `count * fitness(cohort)`; `fitness` is the share of a cohort still fit to fight (1.0 for a whole one; the
    season passes its body fraction). A unit left with no strength is dropped; an army with none left
    raises ValueError, since there is nothing to field. `OrderOfBattle.drawn` is `((unit, cohort, troops), ...)`, the strength
    each cohort gave each fielded unit (B17.03), so the battle's casualties can be cut cohort by cohort. B22.04: where the season writes a loss on the row (`lose`) it passes no `fitness`
    (every cohort 1.0): the loss is already in `assigned`, and a body scaled as well would count it twice."""
    fit = fitness or (lambda _c: 1.0)
    parts, drawn = [], []
    for sf in record['units']:
        gave = [(c, n * max(0.0, min(1.0, float(fit(c))))) for c, n in sf['assigned']]
        strength = sum(t for _c, t in gave)
        if strength > 0:
            drawn += [(sf['name'], c, t) for c, t in gave if t > 0]
            parts.append(UnitRow(sf['name'], sf['troop_type'], strength, role=sf['role'], posture=sf['posture'],
                                 target=sf['target'], standing_orders=tuple(sf.get('standing_orders', ())),
                                 depth=sf.get('depth'), width=sf.get('width'), post=sf.get('post'), drill=sf.get('drill', 0)))
    if not parts:
        raise ValueError("no unit has any troops assigned")
    fielded_names = {p.name for p in parts}
    parts = [p if all(len(r) < 3 or r[2] in fielded_names for r in p.standing_orders)       # B20.20: an ally that fields no strength is no sibling on this field
             else replace(p, standing_orders=tuple(r for r in p.standing_orders if len(r) < 3 or r[2] in fielded_names)) for p in parts]
    post = record.get('commander_post')
    return OrderOfBattle(tuple(parts), record['strategy'], tuple(drawn),
                         commander_post=post if post in {p.name for p in parts} else None, formation=formation_of(record['strategy']))


def _arm_shares(doctrine: str) -> tuple:
    """B22.18, B22.32: the shares of `doctrine`, `((group, share of a cohort's cap, the types in order of preference), ...)`, `references/troops.yaml: doctrines`' (`table.doctrine_shares`);
    the doctrine is checked here so a name that is none is refused at the one place it is read."""
    _check_doctrine(doctrine)
    return _troops.doctrine_shares(doctrine)


def target(record: dict, cohorts, full, others) -> dict:
    """B22.18: `{(cohort, troop type): count}`, what the army is raised to: the record's doctrine's share of each cohort's `under_arms_cap`, times its footing's share
    (`FOOTING_SHARE`), each type in the class's order of preference that the cohort holds or may raise now, the count bounded by `recruit_limit` against everything the cohort has under arms
    (`cohort_claims`: this army's men, absent ones counted, and the other armies'), and the levy taking what the footing's cap leaves, as `presets.plan` has it. `cohorts` is
    `((cohort id, weight, {site kind: condition}), ...)`, those the actor may levy; `full` the condition scale; `others` the other armies' records."""
    shares = _arm_shares(record.get('doctrine', DEFAULT_DOCTRINE))
    footing = FOOTING_SHARE[record.get('footing', DEFAULT_FOOTING)]
    out: dict = {}
    for cohort, weight, sites in sorted(cohorts):
        mine = by_type(record, cohort)
        claim = dict(cohort_claims(record, others, cohort))
        cap = under_arms_cap(weight)
        left = int(cap * footing)

        def want(t, n):
            """`n` of `t` asked for, as many as the cohort holds plus what it may raise now; the claim grows by what would be raised."""
            n = min(n, mine.get(t, 0) + recruit_limit(t, weight, sites, claim, full))
            if n > 0:
                claim[t] = claim.get(t, 0) + max(0, n - mine.get(t, 0))
                out[(cohort, t)] = n
            return max(0, n)

        for _cls, share, types in shares:
            ask = int(cap * share * footing)
            t = next((t for t in types if mine.get(t, 0) + recruit_limit(t, weight, sites, claim, full) > 0), None)
            if t is not None:
                left -= want(t, ask)
        want('levy', left)
    return out


def _scaled_up(n: int, share) -> int:
    """`n` as much of it as `share` lets land, rounded up and never above `n` (B22.18: `args['share']` is the band's `task_fraction`, read by the host and never restated here)."""
    return min(n, math.ceil(Fraction(share) * n))


def _release_order(record: dict, cohort: str, t: str) -> list:
    """The units of `t` holding men of `cohort`, `[(name, count)]`, the largest first (ties in the record's order)."""
    rows = [(sf['name'], dict(sf['assigned']).get(cohort, 0)) for sf in record['units'] if sf['troop_type'] == t]
    return sorted(((nm, n) for nm, n in rows if n > 0), key=lambda r: -r[1])


#: B22.24: the four ops that organise the units (`form_unit`, `assign_troops`, `disband_unit`, `order_unit`), each with a doctrine step of its own (`step`) and each stepped by the band.
ORGANISING_OPS = ('form', 'assign', 'disband', 'order')

#: The keys of a spoken organising command; an organising op whose args carry none of them is the doctrine's step (B22.24), as `_COMMAND_KEYS` is for the levy verbs.
_ORGANISING_KEYS = frozenset({'name', 'troop_type', 'role', 'cohort', 'count', 'posture', 'target', 'standing_orders', 'officer', 'depth', 'width', 'post', 'strategy',
                              'commander_post', 'footing', 'doctrine'})


def _strength(sf: dict) -> int:
    """The men a unit holds in its line: `assigned`, the absent not counted (they are out of it)."""
    return sum(n for _c, n in sf['assigned'])


def _held(sf: dict) -> int:
    """The men a unit has a place for: `assigned` and the absent, who come back to it."""
    return _strength(sf) + sum(e[2] for e in _unit_absent(sf))


def units_to_form(totals: dict, have: dict, free: int) -> tuple:
    """The new units the kinds in `totals` (`{troop type: men}`) need under the ceiling, beyond the `have` (`{troop type: units}`) they hold, one troop
    type per unit, at most `free`: a kind with none first, then the kind with the most men to a unit. What `free` leaves no room for waits, and so do fewer than `UNIT_ROUT_FLOOR`
    men past full units, the first unit's included: a unit of them would only be disbanded again."""
    have, new = dict(have), []
    while len(new) < free:
        short = [t for t in totals if have.get(t, 0) < units_needed(totals[t]) and totals[t] - have.get(t, 0) * MAX_TROOPS_PER_UNIT >= UNIT_ROUT_FLOOR]
        if not short:
            break
        t = min(short, key=lambda k: (have.get(k, 0) > 0, -totals[k] / max(1, have.get(k, 0)), k))
        have[t] = have.get(t, 0) + 1
        new.append(t)
    return tuple(new)


def deal(units, blocks) -> tuple:
    """The `(unit name, cohort, count)` that put `blocks` (`(cohort, men)`, one kind) into `units` (`(name, strength, held)` of that kind, in the record's
    order): each block into the weakest unit with room, up to an even share and never past `MAX_TROOPS_PER_UNIT`. Men with no room are not named."""
    if not units:
        return ()
    strength = {name: s for name, s, _h in units}
    held = {name: h for name, _s, h in units}
    even = min(MAX_TROOPS_PER_UNIT, math.ceil((sum(held.values()) + sum(n for _c, n in blocks)) / len(held)))
    out = []
    for cohort, n in blocks:
        while n > 0:
            open_to = [u for u in held if held[u] < even]
            if not open_to:
                break
            name = min(open_to, key=strength.get)
            go = min(n, even - held[name])
            out.append((name, cohort, go))
            strength[name] += go
            held[name] += go
            n -= go
    return tuple(out)


def _doctrine_row(record: dict, troop_type: str) -> dict:
    """What the record's doctrine says of a unit of `troop_type`, as the unit row's fields: the role its type takes (`registry.ROLE_OF`, the one table), the doctrine row's standing orders and post
    (`orderofbattle.doctrine_orders`), no posture and no targeting preference (a doctrine names neither)."""
    post, orders = doctrine_orders(record.get('doctrine', DEFAULT_DOCTRINE), troop_type)
    return {'role': ROLE_OF.get(troop_type), 'posture': None, 'target': None, 'standing_orders': tuple(orders), 'post': post}


def _off_doctrine(record: dict, sf: dict) -> dict:
    """The fields of unit `sf` that differ from its doctrine row, `{field: the doctrine's value}`."""
    want = _doctrine_row(record, sf['troop_type'])
    have = {'role': sf['role'], 'posture': sf['posture'], 'target': sf['target'], 'standing_orders': tuple(sf.get('standing_orders', ())), 'post': sf.get('post')}
    return {k: v for k, v in want.items() if have[k] != v}


def _organise(record: dict, op: str, facts) -> tuple:
    """B22.24: THE PRIMITIVE COMMANDS A PAYLOAD-LESS `form`, `assign`, `disband` OR `order` STANDS FOR, `((op, args), ...)` in the order `_apply` folds them; `()` where the army needs none (the stem
    that asks it is `bool` of this, so a verb is formed only where it has something to do). `facts` carries `footing_wanted` (`order` only; absent -> the record's own, so none).

      form     for each kind in `trained`, as many units as `MAX_TROOPS_PER_UNIT` requires of its men (`units_to_form`), while a slot is free (`UNIT_CAP`), named `<kind>-<n>` (the least `n` from 1 that is free), its role the doctrine's (`ROLE_OF`)
      assign   every trained man into a unit of his kind, each block of one cohort into the weakest unit of the kind with room (`deal`; the record's order breaking a tie); a kind with no unit, and a man with no room, wait
      disband  every unit under `UNIT_ROUT_FLOOR` men (empty ones included) unless trained men of its kind wait to be assigned to it: a unit `assign` would fill is not understrength, it is waiting
      order    for each unit the fields that differ from its doctrine row (`_off_doctrine`), then the army's `footing` set to `facts.footing_wanted` where it differs
    [ASSUMPTION; medium; Jordan to correct. `understrength` is `disband`'s own floor, not the menu advisory's `MIN_CELLS_PER_UNIT x CELL_FLOOR`, so the stem is true only while `disband` has a command.]"""
    units = record['units']
    waiting = {t for _c, t, _n in record['trained']}
    if op == 'form':
        names, cmds = {sf['name'] for sf in units}, []
        kinds = [sf['troop_type'] for sf in units]
        under_arms = by_type(record)
        totals = {t: under_arms[t] for t in waiting}
        for t in units_to_form(totals, {t: kinds.count(t) for t in waiting}, UNIT_CAP - len(units)):
            n = next(i for i in range(1, UNIT_CAP + 2) if f'{t}-{i}' not in names)
            names.add(f'{t}-{n}')
            role = ROLE_OF.get(t)
            cmds.append(('form', {'name': f'{t}-{n}', 'troop_type': t, **({'role': role} if role else {})}))
        return tuple(cmds)
    if op == 'assign':
        cmds = []
        for t in sorted(waiting):
            mine = [(sf['name'], _strength(sf), _held(sf)) for sf in units if sf['troop_type'] == t]
            blocks = [(c, n) for c, k, n in sorted(record['trained']) if k == t]
            cmds += [('assign', {'name': name, 'cohort': c, 'count': n}) for name, c, n in deal(mine, blocks)]
        return tuple(cmds)
    if op == 'disband':
        return tuple(('disband', {'name': sf['name']}) for sf in units if _strength(sf) < UNIT_ROUT_FLOOR and sf['troop_type'] not in waiting)
    cmds = [('order', {'name': sf['name'], **diff}) for sf in units if (diff := _off_doctrine(record, sf))]
    wanted = getattr(facts, 'footing_wanted', None)
    if wanted is not None and wanted != record.get('footing', DEFAULT_FOOTING):
        cmds.append(('order', {'footing': wanted}))
    return tuple(cmds)


def step(record: dict, op: str, facts) -> tuple:
    """B22.18: the primitive commands a payload-less `op` stands for, `((op, args), ...)` in the order `_apply` folds them. `facts` carries `cohorts`, `full`, `others` (as `target` takes
    them) and, optionally, `share` (the band's fraction: each count is scaled by it, rounding up; absent -> 1).

      recruit    `target` less what the army holds (`by_type`, absent men counted), per cohort and type, the positive entries, as `recruit` commands
      discharge  what the army holds over `target`, plus every man of a cohort that is not in `facts.cohorts`, plus what a cohort's army holds over its present cap
                 (`under_arms_cap`, against all armies' claims, the largest type first): the unassigned sent home first, then released from the largest unit and sent home,
                 then the men held absent struck, oldest first
      form, assign, disband, order   B22.24: `_organise`'s, the four ops that bring the units to the doctrine"""
    if op in ORGANISING_OPS:
        return _organise(record, op, facts)
    if op not in ('recruit', 'discharge'):
        raise ValueError(f"no doctrine step for {op!r} (known: recruit, discharge, {', '.join(ORGANISING_OPS)})")
    share = getattr(facts, 'share', 1)
    cohorts = {c: (w, s) for c, w, s in facts.cohorts}
    aim = target(record, facts.cohorts, facts.full, facts.others)
    if op == 'recruit':
        cmds = []
        for (c, t), n in aim.items():
            need = _scaled_up(n - by_type(record, c).get(t, 0), share)
            if need > 0:
                cmds.append(('recruit', {'cohort': c, 'troop_type': t, 'count': need, 'weight': cohorts[c][0], 'sites': cohorts[c][1], 'full': facts.full, 'others': facts.others}))
        return tuple(cmds)
    named = sorted({c for c, _t, _n in record['trained']} | {c for sf in record['units'] for c, _n in sf['assigned']} | {e[0] for sf in record['units'] for e in sf.get('absent', ())})
    over: dict = {}
    for c in named:
        held = by_type(record, c)
        if c not in cohorts:
            over.update({(c, t): n for t, n in held.items()})
            continue
        gone = {t: max(0, n - aim.get((c, t), 0)) for t, n in held.items()}
        over.update({(c, t): n for t, n in gone.items() if n > 0})
        excess = sum(cohort_claims(record, facts.others, c).values()) - sum(gone.values()) - under_arms_cap(cohorts[c][0])
        for t, n in sorted(((t, held[t] - gone[t]) for t in held), key=lambda r: (-r[1], r[0])):
            take = min(n, excess)
            if take > 0:
                over[(c, t)] = over.get((c, t), 0) + take
                excess -= take
    cmds = []
    for (c, t), n in sorted(over.items()):
        left = _scaled_up(n, share)
        home = min(left, unassigned(record, c, t))
        if home > 0:
            cmds.append(('discharge', {'cohort': c, 'troop_type': t, 'count': home}))
            left -= home
        for name, held_n in _release_order(record, c, t):
            go = min(left, held_n)
            if go > 0:
                cmds += [('assign', {'name': name, 'cohort': c, 'count': -go}), ('discharge', {'cohort': c, 'troop_type': t, 'count': go})]
                left -= go
        for sf in record['units']:
            if sf['troop_type'] != t:
                continue
            for e in sorted((e for e in _unit_absent(sf) if e[0] == c), key=lambda e: e[3]):
                go = min(left, e[2])
                if go > 0:
                    cmds.append(('strike', {'name': sf['name'], 'cohort': c, 'kind': e[1], 'count': go, 'tick': e[3]}))
                    left -= go
    return tuple(cmds)


#: B22.24: the four organising stems `options` reports, `(stem, op)`: the host's grammar asks each `<stem>:<actor>` of the army, and the stem is true while the op's step has a command.
ORGANISING_STEMS = (('unformed', 'form'), ('unassigned', 'assign'), ('understrength', 'disband'), ('off_doctrine', 'order'))

#: The payload keys of a spoken command (`recruit` and `discharge`): an op whose args carry none of them is the doctrine's step (B22.18).
_COMMAND_KEYS = frozenset({'cohort', 'troop_type', 'count'})

#: The commands `apply` runs: one per season verb (`recruit`, `form_unit`, `assign_troops`, `order_unit`) and
#: `validate`, which `create_record` asks of an army it mints.
OPS = ('recruit', 'form', 'assign', 'order', 'disband', 'discharge', 'lose', 'restore', 'strike', 'drill', 'validate')


def apply(cmd) -> dict:
    """THE ONE ENTRY THE SEASON CALLS (`mass_battle.army`, a `query` composition row): run `cmd.op` on `cmd.record`
    with `cmd.args` and return the new record, or raise ValueError with the rule broken. `cmd` is
    `engine/season/queries/inputs.py::ArmyCommand` (`record`, `op`, `args`); the host builds it from the act and the
    world and writes the result back, so nothing here reads a `World`.

      recruit  args cohort, troop_type, count, weight, sites ({site kind: condition}), full -- raise `count` troops
               from `cohort`, no more than `recruit_limit` allows for that cohort's `weight` and `sites`; or, with none of cohort, troop_type, count, the doctrine's step
               (`step`): args `cohorts`, `full`, `others` (optional) and `share` (optional, the band's `task_fraction`, each count scaled by it and rounded up)
      form     args name, troop_type, role (optional)
      assign   args name, cohort, count -- a negative count releases troops back to the trained pool
      order    args name and any of role, posture, target, standing_orders, officer, depth, width, post; or strategy alone, or commander_post alone, for the army.
               `persons`, optional, is the persons who may command a unit, the host's fact (B20.17): given, an `officer` outside it is refused; absent, any
               non-empty person id is taken, as the record has always taken one
      lose     args name, losses (`((cohort, dead, injured, fled, taken), ...)`), tick, last_field and fought (optional) -- a battle's losses written on one unit, by kind (B22.02, B22.04)
      drill    args name, tick -- a season's drill (`ED-IN-0627`)
      restore  args name, cohort, kind, count, tick and through (optional) -- absent men back into the unit (B22.05)
      strike   args name, cohort, kind, count, tick (optional) -- absent men struck from the army (B22.05)
      discharge args cohort, troop_type, count -- trained, unassigned troops sent home; or, with none of them, the doctrine's step, as `recruit`'s
      validate no args -- the record unchanged if well formed
    """
    try:
        return _apply(cmd)
    except (KeyError, TypeError, OverflowError) as e:    # a missing or mistyped payload field is a refusal, not a crash
        raise ValueError(f"bad {cmd.op!r} command: {type(e).__name__} {e}") from e


def _apply(cmd) -> dict:
    r, a = cmd.record, cmd.args
    validate(r)
    if cmd.op == 'validate':
        return r
    if cmd.op in ('recruit', 'discharge') and not _COMMAND_KEYS & set(a):       # B22.18: no command named, so the doctrine's step, each count scaled by the band's `share`
        facts = SimpleNamespace(cohorts=a['cohorts'], full=a['full'], others=a.get('others', ()), share=a.get('share', 1))
        for op, args in step(r, cmd.op, facts):
            r = _apply(SimpleNamespace(record=r, op=op, args=args))
        return r
    if cmd.op in ORGANISING_OPS and not _ORGANISING_KEYS & set(a):         # B22.24: no command named, so the doctrine's step, each command stepped by the band
        facts = SimpleNamespace(footing_wanted=a.get('footing_wanted'))
        for op, args in step(r, cmd.op, facts):
            r = _apply(SimpleNamespace(record=r, op=op, args={**args, **({'band': a['band']} if 'band' in a else {}), **({'persons': a['persons']} if 'persons' in a else {})}))
        return r
    band = a.get('band')
    if band is not None and not isinstance(band, Degree):
        raise ValueError(f"band is a member of the dice engine's Degree, got {band!r}")
    partial = band is Degree.PARTIAL
    if cmd.op == 'recruit':
        n = _pos(a['count'])
        # The cap is the cohort's population, whichever army it is raised into: what it has already given to any
        # other army (`others`, the host's: the other armies' records) counts against it.
        given = cohort_claims(r, a.get('others', ()), a['cohort'])
        room = recruit_limit(a['troop_type'], a['weight'], a['sites'], given, a['full'])
        if n > room:
            raise ValueError(f"{a['cohort']!r} can raise {room} more {a['troop_type']}, asked for {n}")
        return raised(r, a['cohort'], a['troop_type'], n)
    if cmd.op == 'form':
        return form(r, a['name'], a['troop_type'], a.get('role'))
    if cmd.op == 'assign':
        n = a['count']
        if n == 0 or int(n) != n:
            raise ValueError(f"a count must be a non-zero whole number, got {n!r}")
        moved = -(-abs(n) // 2) if partial else abs(n)                  # B22.24: a Partial moves half, rounded up
        return assign(r, a['name'], a['cohort'], moved) if n > 0 else release(r, a['name'], a['cohort'], moved)
    if cmd.op == 'disband':
        return disband(r, a['name'], Fraction(1, 2) if partial else Fraction(1))      # B22.24: a Partial sends half the men home
    if cmd.op == 'discharge':
        return discharge(r, a['cohort'], a['troop_type'], a['count'])
    if cmd.op == 'lose':
        return lose(r, a['name'], a['losses'], a['tick'], a.get('last_field'), a.get('fought', False))
    if cmd.op == 'drill':
        return drill(r, a['name'], a['tick'])
    if cmd.op == 'restore':
        return restore(r, a['name'], a['cohort'], a['kind'], a['count'], a.get('tick'), a.get('through'))
    if cmd.op == 'strike':
        return strike(r, a['name'], a['cohort'], a['kind'], a['count'], a.get('tick'))
    if cmd.op == 'order':
        if 'strategy' in a:
            if set(a) - {'band', 'persons'} != {'strategy'}:
                raise ValueError("an order names a strategy or a unit's tactics, not both")
            return set_strategy(r, a['strategy'])
        if 'commander_post' in a:
            if set(a) - {'band', 'persons'} != {'commander_post'}:
                raise ValueError("an order names a commander_post, a strategy or a unit's tactics, not more than one")
            return set_commander_post(r, a['commander_post'])
        for key, setter in (('footing', set_footing), ('doctrine', set_doctrine)):         # B22.24: the army's own, as `strategy` is
            if key in a:
                if set(a) - {'band', 'persons'} != {key}:
                    raise ValueError(f"an order names a {key} alone, not with a unit's tactics or another army-wide order")
                return setter(r, a[key])
        fields = {k: a[k] for k in ('role', 'posture', 'target', 'standing_orders', 'officer', 'depth', 'width', 'post') if k in a}
        if partial:                                                    # v17 ARMY/2: a Partial sets one field, the first ordered one that differs from the unit's row
            first = next((k for k, v in fields.items() if order(r, a['name'], **{k: v}) != r), None)
            if fields and first is None:
                raise ValueError("a partial order set no field that differs from the unit's row")
            fields = {} if first is None else {first: fields[first]}
        if fields.get('officer') is not None and a.get('persons') is not None and fields['officer'] not in a['persons']:
            raise ValueError(f"officer {fields['officer']!r} is not a person who may command a unit (known: {sorted(a['persons'])})")
        if not fields:
            raise ValueError("an order sets at least one of role, posture, target, standing_orders, officer, depth, width, post, or a strategy or commander_post")
        return order(r, a['name'], **fields)
    raise ValueError(f"unknown army command {cmd.op!r} (known: {OPS})")


def options(q) -> dict:
    """THE THIRD ENTRY THE SEASON CALLS (`mass_battle.army_options`, a `query` composition row): what a player may ask of
    this army, as plain data, and what is wrong with it as it stands. Read-only, and it decides nothing: a command listed
    here is one `apply` would accept and a command not listed is one it would refuse for the reason given, because the
    bounds are the same functions (`recruit_limit`, the registry's menus). `q` is
    `engine/season/queries/inputs.py::ArmyOptionsQuery`: `record`, `cohorts` (`((cohort id, weight, {site kind:
    condition}), ...)`, those the faction may raise), `full` (the condition scale), `others` (the other armies'
    records, whose claims on a cohort count against it).

      strategies, postures, targets  the vocabulary `order` accepts
      places        ((unit name, men), ...), how many more each unit has room for under `MAX_TROOPS_PER_UNIT`, its absent counted: what `assign` refuses past
      unofficered   (unit name, ...), the units that name no `officer` (B20.17: who commands each unit is a choice with odds)
      post_names_no_unit  (post name, ...), the posts of the army's formation no unit stands at (`post_holders`): a doctrine's `commander_post` there rides with no unit
      troop_types   ((type, roles, site kind or None), ...), the types `recruit` and `form` accept
      raise         ((cohort, type, room), ...), for each cohort and type with room above 0
      untrained     (unit name, ...), the units with men in them whose drill is under `drill.highest`, the least drilled first and of those the biggest
      absent_men    the men the army holds out of its line (injured and fled, `absent`), a count; they still count against their cohort (B22.02)
      muster_room   whether `step('recruit')` has a command (the army is under its doctrine's target), `surplus` whether `step('discharge')` has (B22.18): the one reading the menu and the
                    muster's cells both ask
      unformed, unassigned, understrength, off_doctrine   whether `step('form')`, `step('assign')`, `step('disband')` and `step('order')` have a command (B22.24: trained troops of a kind with `UNIT_ROUT_FLOOR` men or more past what its
                    units hold under the ceiling and a free slot; trained troops with a unit of their kind that has room; a unit under `UNIT_ROUT_FLOOR` men; a unit off its doctrine row or the footing not the one wanted, `q.footing_wanted`)
      footing_wanted  the footing the host's war wants (`q.footing_wanted`), read back (B22.25)
      advisories    ((kind, subject, have, floor), ...) -- a unit under `MIN_CELLS_PER_UNIT` x `CELL_FLOOR`
                    troops is under the ruled minimum of four cells (`unit_routs`, the kind's name kept), a record
                    fielding under one `BLOCK_SIZE` block routs at once (`army_routs`), under `MIN_UNITS_PER_ARMY`
                    units (`army_units`) or `MIN_ARMY_TROOPS` troops (`army_troops`) is under the ruled army
                    minimum (ED-MB-0101: warnings, never refusals), trained troops in no unit do not fight (`unassigned`), and a levy
                    unit never closes to contact (`levy_never_closes`, HANDOFF_MB)."""
    r = q.record
    validate(r)
    rows = []
    for cohort, weight, sites in sorted(q.cohorts):
        given = cohort_claims(r, q.others, cohort)
        for t in sorted(TROOP_TYPE_STATS):
            room = recruit_limit(t, weight, sites, given, q.full)
            if room > 0:
                rows.append((cohort, t, room))
    notes, fielded_total = [], 0
    for sf in r['units']:
        n = sum(k for _c, k in sf['assigned'])
        fielded_total += n
        if n < MIN_CELLS_PER_UNIT * CELL_FLOOR:
            notes.append(('unit_routs', sf['name'], n, MIN_CELLS_PER_UNIT * CELL_FLOOR))
        if sf['troop_type'] == 'levy':
            notes.append(('levy_never_closes', sf['name'], n, 0))
    if r['units'] and fielded_total < BLOCK_SIZE:
        notes.append(('army_routs', None, fielded_total, BLOCK_SIZE))
    if r['units'] and len(r['units']) < MIN_UNITS_PER_ARMY:
        notes.append(('army_units', None, len(r['units']), MIN_UNITS_PER_ARMY))
    if r['units'] and fielded_total < MIN_ARMY_TROOPS:
        notes.append(('army_troops', None, fielded_total, MIN_ARMY_TROOPS))
    idle = sum(n for _c, _t, n in r['trained'])
    if idle:
        notes.append(('unassigned', None, idle, 0))
    held = set(post_holders(r).values())
    return {'strategies': tuple(sorted(_troops.formations())), 'postures': POSTURES, 'targets': TARGETINGS,
            'places': tuple((sf['name'], max(0, MAX_TROOPS_PER_UNIT - _held(sf))) for sf in r['units']),
            'unofficered': tuple(sf['name'] for sf in r['units'] if sf.get('officer') is None),
            'post_names_no_unit': tuple(p for p in _troops.formation(formation_of(r['strategy']))['posts'] if p not in held),
            'troop_types': tuple((t, tuple(roles_for(t)), (TRAINING_SITE.get(t) or (None,))[0])
                                 for t in sorted(TROOP_TYPE_STATS)),
            'absent_men': sum(e[2] for sf in r['units'] for e in sf.get('absent', ())),
            'untrained': tuple(sf['name'] for sf in sorted(r['units'], key=lambda sf: (sf.get('drill', 0), -_strength(sf))) if _strength(sf) and sf.get('drill', 0) < _troops.drill()['highest']),
            'muster_room': bool(step(r, 'recruit', q)), 'surplus': bool(step(r, 'discharge', q)),
            **{stem: bool(step(r, op, q)) for stem, op in ORGANISING_STEMS}, 'footing_wanted': getattr(q, 'footing_wanted', DEFAULT_FOOTING),
            'raise': tuple(rows), 'advisories': tuple(notes)}


def under_arms(records) -> tuple:
    """B22.14 (`07_SE_campaign_supply_and_muster` (a); THE FOURTH ENTRY THE SEASON CALLS, `mass_battle.under_arms`, a `query` composition row): HOW MANY WEIGHT UNITS OF EACH COHORT
    STAND UNDER ARMS, exactly (a fraction of a unit is a fraction; the host rounds, once, for the readers that need whole heads). `records` is the `subject_matter` of the army Records the host asks of, as it reads them (`world_q.army_read`: the losses a field wrote are out, the
    recoverable share is back), in id order. The answer is `((cohort id, weight units), ...)` sorted by cohort: the troops the cohort has trained or assigned across all of them
    (`trained` and every unit's `assigned`; an absent man is out of the line, so not under arms), over `TROOPS_PER_WEIGHT`.
    A cohort with no troops is not named. The record's shape and the constant stay here: the host learns neither."""
    held: dict = {}
    for r in records:
        for c, _t, n in r['trained']:
            held[c] = held.get(c, 0) + n
        for sf in r['units']:
            for c, n in sf['assigned']:
                held[c] = held.get(c, 0) + n
    return tuple((c, n / TROOPS_PER_WEIGHT) for c, n in sorted(held.items()) if n > 0)


def fielded(muster) -> Optional[OrderOfBattle]:
    """THE SECOND ENTRY THE SEASON CALLS (`mass_battle.army_order`, a `query` composition row): the order of battle an
    army record fights with on one field, or None when none of its troops are there to fight.
    `muster` is `engine/season/queries/inputs.py::ArmyMuster` (`record`, `fit`); `fit` is `((cohort, fraction), ...)`
    for every cohort the host knows of (not only those near this field: an army is where its commander is, and the
    host has already decided the commander is here), the fraction being the share of each still fit to fight. A cohort
    the record names that is not in `fit` has no body left to give, and fights with nobody. A malformed record raises
    ValueError (`validate`); an army with nobody present is not malformed, it is absent, and reads None."""
    validate(muster.record)
    here = dict(muster.fit)
    try:
        return to_order_of_battle(muster.record, lambda c: here.get(c, 0.0))
    except ValueError:                  # `validate` passed, so the only refusal left is 'nobody has any strength here'
        return None


def window_odds(army, kind, unit=None, arg=None, foe=None):
    """B20.17 (27D-3): `(p_at_once, p_late, p_not)` of the obedience draw the window action `kind` on `unit` with `arg` (as a `massbattle.CommanderAction` names them) would make on
    `army`, a live field's army, or None where the action draws no obedience (`signal`, `withdraw`, `rally` and `none` are not orders to one unit: `massbattle._apply_window_action`).
    The ADAPTER from an action to the three things `contact.obey_odds` takes, and no second rule: the unit the action names (`_unit_named`) and the behaviour
    `_apply_window_action` would hand `give_order` (an `order`'s `arg`, checked as it checks it; a lull action's, `_lull_behaviour`). A `FieldWindowView` holds plain values
    only, so the host that prints the odds holds the army."""
    from modules.mass_battle import massbattle as _mb       # inside: `massbattle` is the field's, which a reader of the record need not load
    from modules.mass_battle.core import contact
    order = _mb._action_order(_mb.CommanderAction(kind, unit, arg), army)
    return None if order is None else contact.obey_odds(army, *order, foe=foe)

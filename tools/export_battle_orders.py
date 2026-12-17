#!/usr/bin/env python3
"""Cook the mass-battle module's standing-order vocabulary so the season reads it from an artifact, not a second list.

WHY THIS EXISTS (CP-T04-02, `marshal`). A standing order (`standing_order`, `engine/season/rosters.yaml:
record_kinds`) names a `role` and a `retreat_at`. The role names are the MODULE's: `modules/mass_battle/config.py::
ROLE_SPEC` is their one owner and `massbattle.ORDER_ROLES` / `ORDER_RETREAT_AT` are the order's two closed sets. The
season (`engine/season/`) names no module by import, so it reads them from `engine/engine_params/battle_orders.json`
through `engine/substrate/battle_orders.py`, a leaf. This is the same shape as `export_names.py` and
`export_composition.py`: one owner, one exporter with a blocking `--check`, one artifact, one leaf reader. A role added to
`ROLE_SPEC` reaches the season's choosers by re-running this exporter; a hand edit of the JSON fails `--check`.

THE STANDING ORDER'S ROW SETS (B20.01, MGR section 2). A unit row carries `standing_orders: ((trigger, behaviour[, ally]), ...)`; the artifact carries the two closed sets
`triggers` and `behaviours` (members as `{name, text}`) and the scalar `standing_order_cap`, from `modules/mass_battle/orderofbattle.py` (`ORDER_TRIGGERS` from the
engine's own `hierarchy/units.py::_ORDER_TRIGGER_KINDS`, `ORDER_BEHAVIOURS` a named subset of `_ORDER_SAFE_FIELDS`, `STANDING_ORDER_CAP`), so `armyrecord.order` and the
season's menu read one set. A trigger the engine does not know is not exported.

THE WINDOW'S CLOSED SETS (B20.19, `IS-MB-03`). `window_kinds` and `lull_kinds` (plain names, from `massbattle.WINDOW_KINDS` and `LULL_KINDS`) and `posts` (the post names of
every formation in `references/troops.yaml`, first seen first): the closed sets `commander_action` ranges over (`data/verbs.py::CHOICE_RANGES`) and the `rosters.yaml:
window_responses` rows are checked against, read through `engine/substrate/battle_orders.py`.

THE SQUAD'S CLOSED SETS (B30.04). `conditions` and `responses` (members as `{name, text}`) from `orderofbattle.SQUAD_CONDITIONS` / `SQUAD_RESPONSES`: what one row of a squad member's
`(condition, response)` standing orders may name; B30.05's `resolve_squad` reads them.

THE `obey` BLOCK (27A-2). Beside the two closed sets the artifact carries `obey`, the order-draw block, copied whole from
`modules/mass_battle/config.py::ORDER_OBEY` (its one owner; `reach` and `signal_reach` derive from `BATTLEFIELD_SIZE`, so a change
of the field's size re-runs this exporter). `engine/substrate/battle_orders.py::ORDER_OBEY` is its reader.

Usage:
    python3 tools/export_battle_orders.py           # write engine/engine_params/battle_orders.json
    python3 tools/export_battle_orders.py --check   # re-derive and diff vs committed (exit 1 on drift)
"""
from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ci_common  # noqa: E402

REPO = ci_common.REPO
OUT = os.path.join(REPO, 'engine', 'engine_params', 'battle_orders.json')


def build() -> dict:
    """The artifact, derived from the module's own constants; refuses an empty or repeating closed set."""
    if REPO not in sys.path:
        sys.path.insert(0, REPO)
    from modules.mass_battle import massbattle
    from modules.mass_battle.config import ORDER_OBEY, ROLE_SPEC
    from modules.mass_battle.orderofbattle import (ORDER_BEHAVIOUR_TEXT, ORDER_BEHAVIOURS, ORDER_TRIGGER_TEXT, ORDER_TRIGGERS,
                                                   SQUAD_CONDITION_TEXT, SQUAD_CONDITIONS, SQUAD_RESPONSE_TEXT, SQUAD_RESPONSES,
                                                   STANDING_ORDER_CAP)
    from modules.mass_battle.troop_types import table as troop_table
    roles, retreat_at = list(massbattle.ORDER_ROLES), list(massbattle.ORDER_RETREAT_AT)
    window_kinds, lull_kinds = list(massbattle.WINDOW_KINDS), list(massbattle.LULL_KINDS)
    posts = list(dict.fromkeys(p for f in troop_table.formations() for p in troop_table.formation(f)['posts']))     # B20.19: the post names of every formation, first seen first
    for name, values in (('roles', roles), ('retreat_at', retreat_at), ('triggers', list(ORDER_TRIGGERS)), ('behaviours', list(ORDER_BEHAVIOURS)),
                         ('window_kinds', window_kinds), ('lull_kinds', lull_kinds), ('posts', posts),
                         ('conditions', list(SQUAD_CONDITIONS)), ('responses', list(SQUAD_RESPONSES))):
        if not values or len(set(values)) != len(values):
            raise SystemExit(f'[battle_orders] {name} is empty or repeats: {values!r}')
    if set(roles) != set(ROLE_SPEC):
        raise SystemExit('[battle_orders] ORDER_ROLES is not config.ROLE_SPEC\'s names')
    if not (isinstance(STANDING_ORDER_CAP, int) and not isinstance(STANDING_ORDER_CAP, bool) and STANDING_ORDER_CAP >= 1):
        raise SystemExit(f'[battle_orders] standing_order_cap must be a whole number of at least 1: {STANDING_ORDER_CAP!r}')
    return {
        '_generated': 'tools/export_battle_orders.py -- do not hand-edit; edit modules/mass_battle/massbattle.py '
                      '(ORDER_ROLES from config.ROLE_SPEC, ORDER_RETREAT_AT, and their ORDER_*_TEXT lines), '
                      'modules/mass_battle/orderofbattle.py (ORDER_TRIGGERS, ORDER_BEHAVIOURS, STANDING_ORDER_CAP, SQUAD_CONDITIONS, SQUAD_RESPONSES, and their ORDER_*_TEXT lines) and '
                      'modules/mass_battle/config.py (ORDER_OBEY), modules/mass_battle/massbattle.py (WINDOW_KINDS, LULL_KINDS) and references/troops.yaml (formations.<name>.posts)',
        'schema_version': 2,   # v2 (B34.07): each member is {name, text}, not a bare name
        'source': 'modules/mass_battle/massbattle.py',
        'roles': _members('roles', roles, massbattle.ORDER_ROLE_TEXT),
        'retreat_at': _members('retreat_at', retreat_at, massbattle.ORDER_RETREAT_AT_TEXT),
        'triggers': _members('triggers', list(ORDER_TRIGGERS), ORDER_TRIGGER_TEXT),          # B20.01: the engine's trigger kinds a unit row may name
        'behaviours': _members('behaviours', list(ORDER_BEHAVIOURS), ORDER_BEHAVIOUR_TEXT),  # B20.01: the named subset of the engine's order-safe fields
        'standing_order_cap': STANDING_ORDER_CAP,                                          # B20.01: most rows one unit carries (D-U1-11f)
        'conditions': _members('conditions', list(SQUAD_CONDITIONS), SQUAD_CONDITION_TEXT),   # B30.04: what a squad member's standing-order row may test (`orderofbattle.SQUAD_CONDITIONS`)
        'responses': _members('responses', list(SQUAD_RESPONSES), SQUAD_RESPONSE_TEXT),      # B30.04: what a row may answer: an approach, a target word, `withdraw`
        'window_kinds': window_kinds,    # B20.19: what a commander may do at a window (`massbattle.WINDOW_KINDS`), the closed range of `commander_action`
        'lull_kinds': lull_kinds,        # B20.19: the three of those legal only in a lull (`massbattle.LULL_KINDS`)
        'posts': posts,                  # B20.19: the posts of the army's formations (`troops.yaml: formations.<name>.posts`): what a `window_responses` row's `post` names
        'obey': ORDER_OBEY,   # 27A-2: the order-draw block, one dict, `config.ORDER_OBEY` its owner
    }


def _members(label, names, texts) -> list:
    """A closed set as `{name, text}` members, in the set's order; refuses a member with no line of text, a blank
    line, and a line for a name the set does not hold (a second list the set would not govern)."""
    stray = sorted(set(texts) - set(names))
    if stray:
        raise SystemExit(f'[battle_orders] {label} text names {stray!r}, which are not members')
    out = []
    for n in names:
        t = texts.get(n)
        if not isinstance(t, str) or not t.strip():
            raise SystemExit(f'[battle_orders] {label} member {n!r} has no text')
        out.append({'name': n, 'text': t})
    return out


def main(argv):
    text = json.dumps(build(), indent=2, ensure_ascii=False) + '\n'
    if '--check' in argv:
        if not os.path.exists(OUT):
            print(f'[battle_orders] MISSING {os.path.relpath(OUT, REPO)} -- run without --check.')
            return 1
        if open(OUT, encoding='utf-8').read() != text:
            print(f'[battle_orders] DRIFT -- {os.path.relpath(OUT, REPO)} is stale. '
                  f'Run: python3 tools/export_battle_orders.py')
            return 1
        d = json.loads(text)
        print(f'[battle_orders] OK -- {len(d["roles"])} roles, {len(d["retreat_at"])} retreat_at values, '
              f'{len(d["triggers"])} triggers, {len(d["behaviours"])} behaviours, cap {d["standing_order_cap"]}.')
        return 0
    with open(OUT, 'w', encoding='utf-8') as fh:
        fh.write(text)
    print(f'[battle_orders] wrote {os.path.relpath(OUT, REPO)}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

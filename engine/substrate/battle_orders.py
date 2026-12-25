"""engine.substrate.battle_orders -- the standing order's closed sets, read from the cooked artifact.

The mass-battle module owns the vocabulary (`modules/mass_battle/massbattle.py::ORDER_ROLES`, `config.ROLE_SPEC`'s names,
and `ORDER_RETREAT_AT`); `tools/export_battle_orders.py` cooks it into `engine/engine_params/battle_orders.json` behind a
blocking `--check`; this is its single runtime reader. Each member is `{name, text}` (the text is for the client, B34.07); the season reads the names. The season (`marshal`'s `role` and `retreat_at`, the
`standing_order` Record, the chooser's fan) reads these two tuples and spells no role. A LEAF: stdlib only, importable
from `engine/` and from the module's tests without either naming the other (`names.py`' shape).
"""
from __future__ import annotations

import json
import os

_PATH = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine_params',
                                      'battle_orders.json'))

with open(_PATH, encoding='utf-8') as _fh:
    _DATA = json.load(_fh)

#: The roles a standing order may name, in `ROLE_SPEC`'s order.
ROLES = tuple(m['name'] for m in _DATA['roles'])

#: The values of an order's `retreat_at` (`none`, or the share of starting strength at which each unit falls back).
RETREAT_AT = tuple(m['name'] for m in _DATA['retreat_at'])

#: The kinds of trigger a unit's standing order may name (`tick`, `enemy_range`, `own_strength`, `signal`, ...; the payload follows a colon in a row), the
#: behaviours it may set, and the most rows one unit carries (`standing_order_cap`, in priority order). Owner `modules/mass_battle/orderofbattle.py`
#: (`ORDER_TRIGGERS`, `ORDER_BEHAVIOURS`, `STANDING_ORDER_CAP`, B20.01), cooked by `tools/export_battle_orders.py`.
TRIGGERS = tuple(m['name'] for m in _DATA['triggers'])
BEHAVIOURS = tuple(m['name'] for m in _DATA['behaviours'])
STANDING_ORDER_CAP = _DATA['standing_order_cap']

#: B30.04: what one row of a squad member's `(condition, response)` standing orders may name. Owner `orderofbattle.SQUAD_CONDITIONS` / `SQUAD_RESPONSES`, cooked by
#: `tools/export_battle_orders.py`; read by `queries/inputs.py::SquadMember` (and B30.05's `resolve_squad`).
CONDITIONS = tuple(m['name'] for m in _DATA['conditions'])
RESPONSES = tuple(m['name'] for m in _DATA['responses'])

#: B20.19 (`IS-MB-03`): what a commander may do at a window (`massbattle.WINDOW_KINDS`), the three of those legal only in a lull (`LULL_KINDS`), and the post names of the
#: army's formations (`POSTS`, `troops.yaml: formations.<name>.posts`). Owners `modules/mass_battle/massbattle.py` and `references/troops.yaml`, cooked by `tools/export_battle_orders.py`.
WINDOW_KINDS = tuple(_DATA['window_kinds'])
LULL_KINDS = tuple(_DATA['lull_kinds'])
POSTS = tuple(_DATA['posts'])

#: The order-draw block (`arm`, `step`, `across`, `unsteady`, `in_contact`, `reach`, `distance`, `signal_reach`): every
#: number a seed, `arm: 'off'` today's certainty. Owner `modules/mass_battle/config.py::ORDER_OBEY`.
ORDER_OBEY = _DATA['obey']

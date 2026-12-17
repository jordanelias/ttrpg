"""engine.substrate.troops -- the troop file's `deployment` facts the host hands the module, read from the cooked artifact.

The mass-battle module owns the troop file (`references/troops.yaml`, read by `modules/mass_battle/troop_types/table.py`);
`tools/export_troops.py` cooks it into `engine/engine_params/troops.json` behind a blocking `--check`; this is the host's reader
of the one fact it carries onto the field's input record. A LEAF: stdlib only, importable from `engine/` without naming the module
(`battle_orders.py`'s shape).
"""
from __future__ import annotations

import json
import os

_PATH = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine_params', 'troops.json'))

with open(_PATH, encoding='utf-8') as _fh:
    _DOC = json.load(_fh)
_DEPLOYMENT = _DOC['deployment']

#: B22.03 and B22.04: the troop file's `fatigue` and `aftermath` blocks, as cooked. Module-level so a test puts its own block here (as a test of a fixture sets the fixture); the readers below
#: are what the host calls, and each read is of the block as it stands.
FATIGUE = _DOC['fatigue']
AFTERMATH = _DOC['aftermath']

#: `deployment.max_bouts` (B19.20): the most bouts a field is fought in. `field_input` writes it to `MassBattleInput.max_bouts`.
MAX_BOUTS = _DEPLOYMENT['max_bouts']

#: B30.05: `deployment.rows` and `deployment.files` (B30.04), the places one side of a squad field may hold, front row first. `seam/wrappers/mass_battle.py::squad_input` lays a side's members on them.
ROWS = _DEPLOYMENT['rows']['value']
FILES = _DEPLOYMENT['files']['value']


def fatigue() -> dict:
    """B22.03: the `fatigue` block, a fresh dict. `field_input` reads `carry` and `carry_laps` (whether, and for how many seasons, a unit is entered at what its last field left it)."""
    return dict(FATIGUE)


def _unset(block, path=''):
    """The dotted names of every null in `block`, a nested dict of the troop file."""
    return [name for k, v in block.items() for name in (_unset(v, f'{path}{k}.') if isinstance(v, dict) else ([f'{path}{k}'] if v is None else []))]


def aftermath() -> dict:
    """B22.04: the `aftermath` block, a fresh dict, REFUSED (ValueError, naming the nulls) where `recuperation` is `on` and any value is not set: the one case the loader
    (`table._check_aftermath`) refuses at the file, held again at the read so a block set at run time is held to it too."""
    block = json.loads(json.dumps(AFTERMATH))
    if block['recuperation'] == 'on' and (missing := _unset(block)):
        raise ValueError(f"aftermath.recuperation: on is refused while a value is not set (null: {', '.join(missing)})")
    return block

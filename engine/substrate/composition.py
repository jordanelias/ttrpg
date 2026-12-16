"""engine.substrate.composition — resolve a ROLE to a subsystem callable, without naming it.

Status: [live, 2026-08-20]

WHY. `systems/` stems from `engine/` and `references/`: `engine/` must not name its own dependents
at module level, or the package graph carries a cycle.

`engine/` states WHAT it needs — a role name — and `references/module_contracts.yaml`'s
`composition_roles:` block states WHICH module provides it. This module is the resolver, reading the
cooked artifact `engine/engine_params/composition.json` (written by `tools/export_composition.py`,
blocking `--check`). Adding a subsystem to the campaign loop is a row in the registry, not an import
in the engine.

WHY LATE FAILURE IS NOT A RISK HERE, which is the obvious objection to import-by-string: the
exporter imports and resolves every declared target AT EXPORT TIME, behind a blocking CI gate. A
typo or a moved module reds CI, not a campaign run. `require()` additionally caches, so resolution
happens once per role per process and cannot change mid-run.

IT IS A LEAF. stdlib only, no `engine.*` or `systems.*` imports at module level — the `importlib`
call is by string, at first use, which is precisely what keeps `systems` out of `engine`'s import
graph.
"""
from __future__ import annotations

import importlib
import json
import os

_HERE = os.path.dirname(os.path.abspath(__file__))
_PATH = os.path.normpath(os.path.join(_HERE, '..', 'engine_params', 'composition.json'))

with open(_PATH) as _fh:
    _DATA = json.load(_fh)

#: {role -> {target, kind, entry, verb, needed_by}} exactly as references/ declares it (`entry` and
#: `verb` are null where a row names no module entry).
ROLES = _DATA['roles']

#: GO-12 F2: the `(role, module)` providers the `providers:` cells of the `composition_roles:` rows declare, sorted. The one
#: authored head of `engine/season/manifest/providers.py::PROVIDER_LIST`.
PROVIDER_LIST = tuple(tuple(p) for p in _DATA['provider_list'])

#: GO-12 F8: the cells `engine/season/manifest/registry.py::resolve` reads from a roster row beside `module:`.
RESOLVE_CELLS = tuple(_DATA['resolve_cells'])

_CACHE = {}


def require(role):
    """Return the module attribute `references/` binds to `role`. Raises if the role is undeclared.

    Almost every role is a CALLABLE — a resolver, a builder, a state class. One (`combat.duel_terms`)
    declares `kind: value` and resolves to a module CONSTANT: the closed set of duel terms
    (`modules/combat/wrapper.py::DUEL_TERMS`) a season roster is checked against, which no callable
    role could carry. The kind is recorded per row so the
    exporter's callable check stays on for everything that did not opt out; see
    `tools/export_composition.py`'s `_KINDS`.

    Deliberately NOT `get(role, default)`: a missing role is a registry defect, and a silent default
    would let a campaign run with a subsystem quietly absent — the failure mode this indirection
    exists to avoid, not to introduce.
    """
    if role in _CACHE:
        return _CACHE[role]
    row = ROLES.get(role)
    if row is None:
        raise KeyError(
            f'no composition role {role!r}. Declare it under composition_roles: in '
            f'references/module_contracts.yaml and re-run tools/export_composition.py — do not '
            f'import the subsystem directly to work around this.'
        )
    mod_name, attr = row['target'].split(':', 1)
    fn = getattr(importlib.import_module(mod_name), attr)
    _CACHE[role] = fn
    return fn

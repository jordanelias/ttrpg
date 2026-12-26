"""`modules/**` EQUALS THE REACHABLE CLOSURE, IN BOTH DIRECTIONS -- `SM-7`, built at plan position `31c`
(IN-05).

A-25 places in `modules/` the running code the season loop reaches, and nothing else: `31a`-`31c` moved a
module's reachable closure out of `systems/` and left the unreached files (workbenches, harnesses) behind.
`modules/` is the port's input set (GO-05's manifest resource lists `modules/**`), so a file there that
nothing reaches is dead weight the port would carry, and a file the closure reaches that stayed in
`systems/` is a module the port would get half of. Licensed by `CLAUDE.md` §0.1 pt 5: the artifact is
load-bearing on the port.

THE WALK. Roots: every composition row (`references/module_contracts.yaml`, read through
`engine.substrate.composition`) that carries `entry:` and targets a package under `modules/`. From each
root, every `import`/`from ... import` in the file -- module scope and function-local alike, so a lazy
import counts -- that resolves to a repository `.py` file is followed; the package `__init__.py` of every
reached module is reached too. The two directions:
  1. EVERY `.py` file under the module's directory is reached (a planted unreached file is red);
  2. NOTHING the closure reaches lies under `systems/` (the closure moved whole). The host (`engine/`) is
     not module code and is not walked: a module imports its record type and the dice engine from there.

A module directory is a package whose files import each other by dotted name, which this walk follows. One
without an `__init__.py` has no path seam to load it (CI-09) and is refused outright. The directories
checked are printed (`-s`).

NOT CHECKED HERE: DATA a module reads by path, which an import walk cannot see. The one such read
(`modules/mass_battle/terrain.py` opening the geography file) is gone: the host reads the file
(`engine/season/data/geography.py`) and hands it on the input record (`MassBattleInput.geography`), and
`engine/season/tests/test_mass_battle_module.py` observes, in a fresh process, that the module opens no
file while importing or fighting.
"""
from __future__ import annotations

import ast
import os
import sys

import pytest

from engine.substrate import composition

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
MODULES = "modules"


def _file_of(dotted: str):
    """The repository file a dotted module name loads from, or None (stdlib, third-party, absent)."""
    base = os.path.join(ROOT, *dotted.split("."))
    for cand in (base + ".py", os.path.join(base, "__init__.py")):
        if os.path.isfile(cand):
            return cand
    return None


def _imports(path: str, dotted: str) -> list:
    """Every dotted name `path` imports, at any depth of the file, relative imports resolved."""
    tree = ast.parse(open(path, encoding="utf-8").read(), filename=path)
    package = dotted if path.endswith("__init__.py") else dotted.rsplit(".", 1)[0]
    names = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names += [a.name for a in node.names]
        elif isinstance(node, ast.ImportFrom):
            if node.level:
                parts = package.split(".")
                stem = ".".join(parts[:len(parts) - node.level + 1])
                base = f"{stem}.{node.module}" if node.module else stem
            else:
                base = node.module
            names.append(base)
            names += [f"{base}.{a.name}" for a in node.names if a.name != "*"]   # `from pkg import submodule`
    return names


def closure(roots: list) -> set:
    """Repository files reached from `roots` (dotted module names), walking only module code: a file
    under `engine/` is recorded as reached and not walked further (the host is not module code)."""
    seen, stack = set(), list(roots)
    while stack:
        dotted = stack.pop()
        path = _file_of(dotted)
        if path is None or path in seen:
            continue
        seen.add(path)
        parts = dotted.split(".")
        stack += [".".join(parts[:i]) for i in range(1, len(parts))]   # the parent packages
        if os.path.relpath(path, ROOT).split(os.sep)[0] == "engine":
            continue
        stack += _imports(path, dotted)
    return seen


def _module_files(directory: str) -> set:
    out = set()
    for dirpath, dirs, files in os.walk(directory):
        dirs[:] = [d for d in dirs if d != "__pycache__"]
        out |= {os.path.join(dirpath, f) for f in files if f.endswith(".py")}
    return out


def _entry_roots() -> dict:
    """{module directory: [entry module, ...]} for every composition entry row targeting `modules/`."""
    roots = {}
    for role, row in composition.ROLES.items():
        mod = str(row.get("target", "")).split(":", 1)[0]
        if row.get("entry") and mod.split(".")[0] == MODULES:
            roots.setdefault(os.path.join(ROOT, *mod.split(".")[:2]), []).append(mod)
    return roots


def _rel(paths) -> list:
    return sorted(os.path.relpath(p, ROOT) for p in paths)



def check(module_dir: str, roots: list) -> tuple:
    """`(unreached, left_behind)` for one module: files under `module_dir` the walk from `roots` does not
    reach, and files the walk reaches under `systems/`."""
    reached = closure(roots)
    unreached = _module_files(module_dir) - reached
    left_behind = {p for p in reached if os.path.relpath(p, ROOT).split(os.sep)[0] == "systems"}
    return unreached, left_behind


def test_every_module_is_exactly_its_entries_reachable_closure():
    roots = _entry_roots()
    checked = []
    # What the walk below cannot see on its own: an entry row aimed outside `modules/`, a directory under
    # `modules/` that no entry row names, and a loose top-level file. Each would sit outside every closure.
    stray_targets = sorted(r for r, row in composition.ROLES.items() if row.get("entry")
                           and str(row.get("target", "")).split(".")[0] != MODULES)
    assert not stray_targets, f"entry rows whose target is not under `{MODULES}/`: {stray_targets}"
    top = os.path.join(ROOT, MODULES)
    unnamed = sorted(d for d in os.listdir(top) if d != "__pycache__"
                     and os.path.isdir(os.path.join(top, d))
                     and os.path.join(top, d) not in roots)
    loose = sorted(f for f in os.listdir(top) if f.endswith(".py") and f != "__init__.py")
    assert not unnamed and not loose, (
        f"`{MODULES}/` holds directories no entry row names {unnamed} or loose files {loose}; "
        "it holds the reachable closure of the entries only")
    for module_dir, entry_modules in sorted(roots.items()):
        rel = os.path.relpath(module_dir, ROOT)
        if not os.path.isfile(os.path.join(module_dir, "__init__.py")):
            raise AssertionError(
                f"{rel} is a flat module set; no path seam exists to load it (CI-09): give it an __init__.py")
        unreached, left_behind = check(module_dir, entry_modules)
        assert not unreached, (
            f"{rel}: files no entry reaches ({entry_modules}): "
            f"{_rel(unreached)}. `modules/` holds the reachable closure only (A-25); an unreached file goes "
            "back to `systems/` or is deleted")
        assert not left_behind, (
            f"{rel}: its closure reaches files left in `systems/`: "
            f"{_rel(left_behind)}. The closure moves whole")
        checked.append(rel)
    print(f"SM-7 checked: {checked}")
    assert os.path.join(MODULES, "mass_battle") in checked, (
        f"the walk checked {checked} and not `modules/mass_battle`, the package `31c` moved; the roots "
        f"are read from the composition rows -- has its entry row lost `entry:`?")
    assert os.path.join(MODULES, "combat") in checked, (
        f"the walk checked {checked} and not `modules/combat`, the package CI-09 made of the set `31b` moved")


if __name__ == "__main__":   # pragma: no cover
    pytest.main([__file__, "-q"])

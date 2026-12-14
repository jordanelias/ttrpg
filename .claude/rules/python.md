---
paths:
  - "tools/**/*.py"
  - "tests/**/*.py"
  - "systems/**/*.py"
  - "skills/**/*.py"
---

# Python style: lean, modular, injectable

Layer 0 (agent instruction), subordinate to `CLAUDE.md`; where the two differ, `CLAUDE.md` governs.
It is scoped away from `engine/season/` and `modules/` on purpose: Layer 1
(`architecture/meta/04_CODE_ARCHITECTURE.md`) owns how that code is written, and this file says
nothing about it. It binds code you write or rewrite. No retrofit.

Reference points, each for the one idea named: Bernhardt's "functional core, imperative shell";
Rhodes on pushing I/O outward; Hettinger and Beazley for idiom and economy. Where a reference and a
rule below differ, the rule wins.

## Rules

- Core logic is pure functions: no I/O, no mutation of arguments, the same output for the same
  input. The core returns what should be written or printed; the caller at the edge does it.
- I/O (files, subprocess, network, clock, randomness) sits at the edge: in a tool, its `main()` and
  the thin readers it calls.
- Pass dependencies as function arguments, the repo root and the random source included. No DI
  container, no globals, no singletons, no module-level mutable state.
- Importing a module only defines names: no import-time side effects.
- Use functions and dicts of callables where a base class or hierarchy would otherwise go. An
  in-process registry is a plain dict filled explicitly in its module, not by decorators, and exists
  only when two interchangeable implementations do.
- Add an abstraction only when a second use exists.
- Use the standard library before adding a dependency.
- Tests: the core is tested with plain values and no patching; edges are replaced by fakes passed as
  arguments.

## Owned elsewhere — pointers, not rules

- Where a fact, parameter, roster or registry that code reads may live: `CLAUDE.md` §0.05 and §5.
  This file adds no config tree, catalogue or data-folder convention.
- The repo root and the other dependency-free primitives: `tools/ci_common.py` (`CLAUDE.md` §8).

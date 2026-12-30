#!/usr/bin/env python3
"""ci_setting_reads.py: every setting the game asks for by name must exist.

A session that removes a setting and another that starts reading it can each pass alone and stop the season together
(found 2026-12-28). This reads the source for `fx.get("name")`, `_fx.get("name")` and `fixtures.get("name")` under
`engine/season/` and `modules/` and fails on a name no fixture set holds. `tests/` and `harness/` are not read: a probe
there asks for a missing name on purpose.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
READ = re.compile(r'(?:\bfx|\b_fx|fixtures)\.get\(\s*"(\w+)"')
SKIP = {"tests", "harness"}


def missing(text: str, known: set) -> list:
    """`[(line, name)]` for each setting `text` reads that `known` does not hold."""
    return [(text.count("\n", 0, m.start()) + 1, m[1]) for m in READ.finditer(text) if m[1] not in known]


def main() -> int:
    from engine.season.data.fixtures import DEFAULT_FIXTURES, REALM_FIXTURES, X1_FIXTURES
    known = set(DEFAULT_FIXTURES._v) | set(REALM_FIXTURES._v) | set(X1_FIXTURES._v)
    files = [p for top in ("engine/season", "modules") for p in sorted((ROOT / top).rglob("*.py"))
             if not SKIP & set(p.relative_to(ROOT).parts)]
    reads, bad = 0, []
    for p in files:
        text = p.read_text(encoding="utf-8")
        reads += len(READ.findall(text))
        bad += [f"{p.relative_to(ROOT)}:{line}: {name}" for line, name in missing(text, known)]
    if not reads:
        print("setting reads: found none, so the pattern no longer matches the code")
        return 1
    print("\n".join(bad + [f"setting reads: {reads} read, {len(bad)} with no such setting"]))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

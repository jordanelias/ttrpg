#!/usr/bin/env python3
"""ci_setting_reads.py: a setting the game asks for by its written name must exist.

A session that removes a setting and another that starts reading it can each pass alone and stop the season together
(found 2026-12-28). This reads the source for `<fx, _fx or anything ending in fixtures>.get("name")` under
`engine/season/` and `modules/`, `tests/` apart, and fails on a name no fixture set holds. It does not see a name that
reaches the read through a tuple, a helper, an alias or an f-string; a full season run is still what finds those.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
READ = re.compile(r"""(?:\b_?fx|fixtures)\.get\(\s*["'](\w+)["']""", re.IGNORECASE)
ABSENT_ON_PURPOSE = {"a_number_nobody_ruled"}     # `harness/probes.py` asks for it to see the read refused


def missing(text: str, known: set) -> list:
    """`[(line, name)]` for each setting `text` reads that `known` does not hold."""
    return [(text.count("\n", 0, m.start()) + 1, m[1]) for m in READ.finditer(text) if m[1] not in known]


def main() -> int:
    from engine.season.data.fixtures import DEFAULT_FIXTURES, REALM_FIXTURES, X1_FIXTURES
    known = ABSENT_ON_PURPOSE | set(DEFAULT_FIXTURES._v) | set(REALM_FIXTURES._v) | set(X1_FIXTURES._v)
    files = [p for top in ("engine/season", "modules") for p in sorted((ROOT / top).rglob("*.py"))
             if "tests" not in p.relative_to(ROOT).parts]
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

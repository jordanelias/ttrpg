#!/usr/bin/env python3
"""Check the NPC roster, `engine/season/npcs.yaml`: every row names a case, a place and people that exist.

Jordan, 2026-09-13: *"What is the best way to store NPC data? I don't want these NPCs hard-coded into any simulation/test, but pulled in by those scripts."*

THE ROSTER IS WRITTEN BY HAND AND NOTHING WRITES IT. It was first derived from the corpus cases (`engine/season/cases/NPC*.yaml`), and this tool could derive it
again (`--build`). By 2027-01-01 that would have put twelve people back in homes since corrected, and lost seven people's `lines` and every note in the file, so the
derivation was retired with the comparison against it. A person whose case is written before their row is still seated, by `boot/realm.py`'s own fallback.

`--check`, the one mode, fails where a row names a case, a home, a person, a seat or a rung that is not there. `boot/realm.py` seats a person whose `home` is not on
the map somewhere else, and never looks up a row with no case, and says nothing of any of them. It refuses an
`age_years` or a `lines` it cannot read.
"""

from __future__ import annotations

import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ci_common import REPO, load_yaml  # noqa: E402

ROSTER = os.path.join(REPO, "engine", "season", "npcs.yaml")


def check() -> int:
    sys.path.insert(0, str(REPO))
    from engine.season.boot.realm import _slug, build_realm, load_cases
    from engine.season.data.instruments import INSTRUMENTS
    w, cases = build_realm(0), {str(c.get("id")) for c in load_cases("NPC")}
    rows, hard = load_yaml(ROSTER)["npcs"], []
    for row in rows:
        who = row.get("case")
        if who not in cases:
            hard.append(f"{who}: names no NPC case in the corpus")
        if row.get("home") and row["home"] not in w.rungs:
            hard.append(f"{who}: home {row['home']!r} is not a rung in the world")
        for n, want in enumerate(row.get("wants") or (), 1):
            named = [want.get("thing"), want.get("place"), want.get("for"), want.get("from"), *(want.get("against") or ()), *((want.get("done") or {}).get(k) for k in ("by", "to"))]
            for c in named:
                if c and c not in INSTRUMENTS and c not in w.rungs and c not in w.offices and f"p_{_slug(c)}" not in w.persons:
                    hard.append(f"{who}: want {n} names {c!r}, which is no seat, no place, no paper and nobody seated")
    if hard:
        print(f"[npc-roster ✗] {len(hard)} row(s) name something that does not exist:")
        for h in hard:
            print(f"    {h}")
        return 1
    print(f"[npc-roster ✓] every row names a real case, a real place and a seated person ({len(rows)} NPCs)")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="fail on a reference to something that does not exist (the only mode)")
    ap.parse_args(argv)
    return check()


if __name__ == "__main__":
    raise SystemExit(main())

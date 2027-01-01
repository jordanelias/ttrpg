#!/usr/bin/env python3
"""Export the NPC roster — `engine/season/npcs.yaml` — from the corpus cases.

WHY THIS EXISTS, in Jordan's words (2026-09-13): *"What is the best way to store NPC data? I don't
want these NPCs hard-coded into any simulation/test, but pulled in by those scripts."*

WHAT WAS ALREADY RIGHT, AND WHAT WAS NOT. The 46 NPCs are not hard-coded and never were — they come
from `engine/season/cases/NPC*.yaml`, read at runtime. What WAS code is everything DERIVED about
them: where each one lives, what they want, and who they are tied to were computed by regular
expressions inside `harness/populated.py` on every single run. Three costs, and the third is the
one that matters:

  * you cannot correct ONE NPC without editing matcher code;
  * a change to a matcher moves people SILENTLY, with no diff naming who moved;
  * and the regexes are the authority, so the roster has no reviewable state — which is the
    `CLAUDE.md` §0.05 test failing in the direction it usually fails: the mechanism is real, and it
    is in the wrong place.

THE FORMAT IS THE REPOSITORY'S OWN CONVENTION, NOT A PREFERENCE. Seven authored registries live in
`engine/season/` and every one is YAML (`rosters`, `verb_table`, `write_matrix`, `requirements`,
`hole_register`, `ENDINGS_CLASSIFIED`, `venues`); the JSON artifacts all live under
`engine/engine_params/` and are all GENERATED, round-trip-checked, and port-facing. So: authored
source is YAML beside the code that reads it, and JSON is for what a machine consumes downstream.
A JSON roster here would be the only hand-edited JSON in the tree.

⚠ THE DERIVATION BECOMES A BOOTSTRAP, NOT A DEPENDENCY. After `--build`, `populated.py` reads the
roster and the matchers are no longer consulted at runtime. That is the whole point: a row a human
corrected must not be silently re-derived on the next run. Re-running `--build` regenerates the derived
columns (`name`, `institution`, `home`) and keeps the hand-written ones (`HAND_WRITTEN`); it is a deliberate command, not something the
loop calls.

⚠ `--check` IS THE ROUND-TRIP, and it is the half that makes this a mechanism rather than a
snapshot. It re-derives from the cases and compares against the file, reporting every row that
differs. It does NOT fail on a difference: a hand-corrected home or tie is the roster working as
intended, and a gate that reddened on one would forbid the editing this file exists to allow. It
fails only when a row names a case that does not exist, or a place that does not.
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

import yaml

# ⚠ THE BOOTSTRAP IS A `sys.path.insert`, NEVER AN ASSIGNMENT, AND THE FIRST CUT OF THIS FILE GOT
# IT WRONG. It wrote `ROOT = Path(__file__).resolve().parents[1]` -- a fifty-fourth spelling of a
# primitive `tools/ci_common.py` has owned since plan G7 (ED-IN-0159 §8.1), which is the exact rule
# `CLAUDE.md` §8 states and which this tool's own commit message quoted. A module cannot import
# `ci_common` without first knowing where `ci_common` is, so the path insert is legitimate; the
# derived CONSTANT is not, and `tests/valoria/test_ci_common_primitives.py` is the guard that
# reddened on it.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ci_common import REPO, load_yaml  # noqa: E402

ROOT = Path(REPO)
ROSTER = ROOT / "engine" / "season" / "npcs.yaml"

#: The columns a human writes and the derivation cannot: kept from the file on `--build`.
HAND_WRITTEN = ("age_years", "lines", "undecided", "concerns", "stance", "second", "met")


def _header() -> str:
    """The roster's comment block, taken from the file itself (its owner), so a `--build` does not restate it."""
    if not ROSTER.exists():
        return ""
    text = ROSTER.read_text(encoding="utf-8")
    return text[:text.index("\nmeta:") + 1]


def derive() -> tuple:
    """`(roster, world)` as THE MATCHERS see it. One place, called by `--build` and by `--check`.

    ⚠ `from_roster=False`, AND THE FIRST CUT OMITTED IT, WHICH MADE `--check` VACUOUS. It called
    `build_realm(0)`, whose default READS `npcs.yaml` -- so the "derivation" this compares the
    roster against was built FROM that same roster, and every row agreed with itself by
    construction. A round-trip that cannot report drift is not a weak check but an absent one
    (`CLAUDE.md` §0.1 pt 2), and it is the half of this tool that makes the roster a mechanism
    rather than a snapshot. `build_realm`'s own docstring already named this caller as *"the one
    caller that must not read the file it is about to write"*; the call did not obey it.

    ⚠ IT RETURNS THE WORLD TOO, because `check` needs the same one to validate `home` and
    `concerns` against and building a second costs a full realm (~10s) to reproduce a value it is
    already holding.
    """
    sys.path.insert(0, str(ROOT))
    from engine.season.boot.realm import _slug, build_realm, institution_of, load_cases

    w = build_realm(0, from_roster=False)
    home_of = {t.subject: t.object for t in w.tenures if t.kind == "contain" and t.live and t.subject in w.persons}
    held = {r["case"]: r for r in (load_yaml(ROSTER).get("npcs") or [])} if ROSTER.exists() else {}
    rows = []
    for case in load_cases("NPC"):
        cid = str(case.get("id"))
        pid = f"p_{_slug(cid)}"
        if pid not in w.persons:
            continue
        rows.append({"case": cid, "name": w.persons[pid].name, "institution": institution_of(case), "home": home_of.get(pid),
                     **{k: held[cid][k] for k in HAND_WRITTEN if k in held.get(cid, {})}})
    return ({"meta": {"source": "engine/season/cases/NPC*.yaml",
                      "generator": "tools/export_npc_roster.py",
                      "count": len(rows)},
             "npcs": rows}, w)


def build() -> int:
    data, _ = derive()
    body = yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=100)
    ROSTER.write_text(_header() + "\n" + body, encoding="utf-8")
    print(f"[npc-roster] wrote {ROSTER.relative_to(ROOT)} — {data['meta']['count']} NPCs")
    return 0


def check() -> int:
    if not ROSTER.exists():
        print(f"[npc-roster ✗] {ROSTER.relative_to(ROOT)} does not exist. Run --build.")
        return 1
    # `ci_common.load_yaml`, the intended owner. The residual count of bare loader calls in
    # `tools/` is pinned by `test_the_bare_yaml_load_residual_can_only_shrink` and may only go
    # DOWN; this call had no reason to bypass the owner, since the file is on disk and its absence
    # is already handled two lines up.
    # ⚠ THE GUARD COUNTS THE LITERAL TOKEN, so naming it even in a COMMENT raises the residual.
    # That is not a flaw worth fixing: a substring census is the only check that cannot be spelled
    # around, and the cost is that prose about the rule must avoid writing the rule's own name.
    on_disk = load_yaml(ROSTER)
    fresh, w = derive()
    sys.path.insert(0, str(ROOT))
    from engine.season.boot.realm import _slug, load_cases
    cases = {str(c.get("id")) for c in load_cases("NPC")}

    hard = []
    for row in on_disk.get("npcs") or []:
        if row.get("case") not in cases:
            hard.append(f"{row.get('case')}: names no NPC case in the corpus")
        if row.get("home") and row["home"] not in w.rungs:
            hard.append(f"{row.get('case')}: home {row['home']!r} is not a rung in the world")
        for where, c in (("concerns", row.get("concerns")), ("second", (row.get("second") or {}).get("concerns"))):
            if c and c not in w.rungs and f"p_{_slug(c)}" not in w.persons:
                hard.append(f"{row.get('case')}: {where} {c!r}, who is not seated and no rung")
        met = row.get("met")
        if met and met not in w.rungs and met not in w.offices:
            hard.append(f"{row.get('case')}: met {met!r} is no seat and no rung, so the want could never be won")

    by_case = {r["case"]: r for r in (on_disk.get("npcs") or [])}
    drift = []
    for r in fresh["npcs"]:
        old = by_case.get(r["case"])
        if old is None:
            drift.append(f"{r['case']}: in the corpus, absent from the roster")
            continue
        for k in ("home", "institution"):
            if old.get(k) != r.get(k):
                drift.append(f"{r['case']}.{k}: roster {old.get(k)!r} vs derived {r.get(k)!r}")

    if drift:
        print(f"[npc-roster] {len(drift)} row(s) differ from the derivation — REPORTED, NOT FAILED.")
        print("  A hand-corrected row is this file working as intended; a gate that reddened on")
        print("  one would forbid the editing the roster exists to allow.")
        for d in drift[:20]:
            print(f"    {d}")
        if len(drift) > 20:
            print(f"    … and {len(drift) - 20} more")
    if hard:
        print(f"[npc-roster ✗] {len(hard)} row(s) name something that does not exist:")
        for h in hard:
            print(f"    {h}")
        return 1
    print(f"[npc-roster ✓] every row names a real case, a real place and a seated person "
          f"({len(by_case)} NPCs)")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--build", action="store_true", help="regenerate the roster (OVERWRITES edits)")
    ap.add_argument("--check", action="store_true", help="round-trip: report drift, fail on a dead reference")
    a = ap.parse_args(argv)
    if a.build:
        return build()
    return check()


if __name__ == "__main__":
    raise SystemExit(main())

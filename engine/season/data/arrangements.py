"""`season.data.arrangements` -- THE ONE LOADER for `arrangements.yaml`. Plan position `18` (PROC-A), `21_RECONCILIATION.md` PHASE 2 step 6 / `19_PLAN.md` step 11 /
`03_PARAMETERS.md` PART D.

Modelled on `data/verbs.py::_load_verb_table` and `data/rosters.py::_load_offices` -- the two
existing "a sibling registry gets a loader that refuses unknown keys at import" precedents in this
package (`04_CODE_ARCHITECTURE.md:131` puts every closed set and the ONE loader in `data/`). Load-time
schema violations raise `SystemExit`, never `Unspecified` -- `H-115`'s ruling, carried from
`data/verbs.py`: a broken TABLE is not a per-act gap `corpus_run.run_case`'s `except ShapeGap` should
catch and misattribute to one case.

⚠ THIRTEEN KEYS, NOT FIFTEEN. See `arrangements.yaml`'s own header for the `19_PLAN.md` step 11
derivation (15 - `registers`/`verdict_reasons`/`stakes_grade` + `quorum` = 13). B05.21 (T13 edit 2) adds a fourteenth, `standard:`, a
`difficulty_levels` member required of every row. ⚠ B24p.03 (V2 p1 §D, p2 §B, §I, §J) makes it SEVENTEEN: `rite`, `turns`, `authority`,
`reason_lean` are added, `order` is deleted (the bearer opens, the rest by precedence), `proofs` is renamed `admits` (a `MATTERS` member each) and
`disposal` is renamed `close` (`bench`, `declared`, `hearers`, `consent`; `exchange` is `abridged(row)`'s alone). The file also carries the
`rites:`, `context:` and `disposal:` blocks, loaded before the rows and exposed as `RITES`, `CONTEXT`, `DISPOSAL`.
⚠ B27.16 (ARR edit 5) DELETES THE KEYS NOTHING READ -- `records_dissent`, `venue_min_rank`, `term_required`, `appeal_basis`, `interposed`, `disposal_reach` -- AND THE `speech_kinds:`
roster with its loader: a key lands WITH the reader that needs it. `bench_basis` stays, checked as it is loaded, and `floor` for `seam/wrappers/sigma.py`; `appeal_to` (`state/gate.py::may_appeal`),
`ballots` and `disposes_to` (`loop/effects_information.py`) have their readers. The row now carries fifteen keys (`ballots` and `disposes_to` optional, as `quorum` and `appeal_to` are).

⚠ C-1 IS REPORTED, NOT REFUSED, AND THE REASON IS STATED RATHER THAN QUIETLY DECIDED.
`21_RECONCILIATION.md` PHASE 2 step 6 names a load check: *"every row's `disposes` kind must name
`determine` in `ID-14`'s opener map (or the parties' `oblige` for `disposal: mutual`)."* `ID-14`'s
opener map is `data/verbs.py::_derive_openers_from_effects()`, an AST walk over `loop/effects.py`'s
`Tenure(...)` constructions -- and `determine` HAS NO EFFECT FUNCTION AT ALL YET (`grep -rn
'"determine"' loop/effects.py` returns nothing; that is `21_RECONCILIATION.md` PHASE 2 step 11's job,
explicitly out of this position's five parts). So the check, read as a hard load-time refusal, would
refuse EVERY row this loader could ever carry -- `determine` opens nothing today, for any Tenure kind,
and neither does any verb yet open an `oblige` on a mutual disposal's behalf. Enforcing it would make
the loader vacuous, contradicting this position's own stated artifact ("twelve rows load"). Built
instead as a REPORT (`arrangements_without_a_disposal_opener()` (now in `data/verbs.py`)), on the exact precedent
of an unopened tenure kind (`data/verbs.py::_OPENERS_FROM_EFFECTS`), the identical kind of fact: a kind
with a declared `writes:` cell and no opener is *"a real, disclosed hole, not an absent declaration."*
A row failing C-1 today is disclosed by that function, not silently admitted and not blocked.

⚠ SUPERSEDED IN ITS PREMISE AT PLAN POSITION `19` (U7-remit), 2026-09-29, AND LEFT A REPORT: the
paragraph above is true of `18`'s commit and no longer of the tree -- `loop/effects_information.py::_eff_determine`
EXISTS and opens an `oblige` (the disposal), the derived opener map reads `determine` beside
`oblige`'s own opener, and the report is EMPTY over the seeded rows (`test_arrangements.py`,
`test_u7_remit.py`). So the reason given for reporting rather than refusing -- *"`determine` opens
nothing today"* -- is gone. `19` did not turn it into a load refusal: the refusal would have to read
`data/verbs.py`'s derived map at `_load()` time, an import-order question for this module's owner,
and nothing seeded fails it. A row disposing a Tenure kind `determine` does not open (`hold`,
`commit`, ...) would still only be REPORTED.
"""

from __future__ import annotations

from typing import Any, Optional

from engine.dice_engine.sigma_leverage import LEVEL_SIGMA


from ..queries.inputs import SIDES   # the stdlib-only record leaf: it imports nothing, so `data/` takes no cycle from it
from . import files
from .rosters import (
    EFFECT_NONE,
    AUTHORITIES, DEGREE_BANDS, DEGREE_STEP, DIFFICULTY_LEVELS, DISPOSAL_WRITES, ERA_CONDITIONS, GROUNDS, ISSUE_RUNGS, LADDERS, MATTERS,
    PROCEEDING_FAULTS, PROCEEDING_MOVES, REMIT_ACTS, RESTRAINT_KINDS, TENURE_KINDS, in_tenths, is_number, load_yaml, roster,
)


ARRANGEMENTS_YAML = files.ARRANGEMENTS_YAML

# THE DEGREE LADDER, NOT RE-DERIVED: `DEGREE_BANDS` is bound ONCE, in `data/rosters.py` beside its first
# consumer (`FINDING_TERMS`), from `engine/dice_engine/dice_engine.py::DEGREE_LABEL` -- the single owner
# (Jordan ruling, 2026-08-14). A second spelling of the four labels is a second owner of one fact.

# ---------------------------------------------------------------------------
# roster-exempt: MECHANISM. These are THIS LOADER'S OWN GRAMMAR -- which values a key on THE ROW
# ITSELF may take -- not the game's vocabulary the way `matters` is.
# `data/requires.py::REQUIRES_STEMS`/`COMPARATORS` are the direct precedent for a closed set that
# stays a Python frozenset rather than a `rosters.yaml` entry: a grammar's own shape, checked once,
# never a content roster a designer edits to add a game.
# ---------------------------------------------------------------------------
_CLOSE_VALUES = frozenset({"bench", "declared", "hearers", "consent"})     # `exchange` is `abridged`'s, never a row's (B24p.03)
_FLOOR_FORMS = frozenset({"open", "closed", "admitted"})
# or a `TENURE_KINDS` member, checked separately (`yield` is a questioning's: what the questioned man gave up)
_DISPOSES_LITERALS = frozenset({"Record", "none", "yield"})
# B24p.03: THE RITE'S OWN GRAMMAR (V2 p2 §B) -- the sides a rite names and the values of its cells; the moves and the issues are rosters.
_REPLY_VALUES = frozenset({"must", "may", "raise"})
_SILENCE_VALUES = frozenset({"admits", "refusal", "free"})
_CONCEDE_VALUES = frozenset({"descends", "accepts"})
_IMPASSE = "impasse"          # the disposal table's band for a sitting that reached no verdict (V2 p2 §J)

# roster-exempt: MECHANISM, same reason as the block above -- THE ROW'S OWN FIELD NAMES, the
# identical shape `state/carriers.py::Rung._DECLARED` is exempted for. Not the game's vocabulary.
_ARRANGEMENT_KEYS = frozenset({
    "id", "rite", "turns", "authority", "reason_lean", "admits", "close", "bench_basis", "floor", "appeal_to", "disposes", "quorum", "standard", "ballots",
    "disposes_to", "admits_petition", "questions", "settings",
})
#: ED-FA-0158: the settings of a sitting a row may set for its own kind (`Fixtures` of the same names hold for every other): how much an answer to a point gains by being one, how hard it is to press somebody, what it costs them to be rattled, and what it costs to leave a point unanswered.
_ROW_SETTINGS = ("answer_level", "press_ob", "rattle_gain", "contempt_step")
# roster-exempt: MECHANISM, same reason as the block above -- the values of the row's own `disposes_to:` key (B27.11): who a verdict is FOR, where not the seat that heard it. Absent reads as the seat exercised.
_DISPOSES_TO_VALUES = frozenset({"petition"})
_RITE_KEYS = frozenset({"id", "genre", "live", "bears", "reply", "silence", "issues", "concede", "moves", "faults", "disclosed"})
# B24.09 (the hearing's cells, HEAR_B edit 3): a rite that has no hearing states neither, and reads as no faults and nothing disclosed.
_RITE_HEARING_KEYS = frozenset({"faults", "disclosed"})
_BENCH = "bench"       # the third key of a rite's `moves:` (the bench's own moves); `SIDES` are the two a room's speakers take
# the context tables' own field names (V2 p2 §I); an age's fields are the `GROUNDS`, a constitution's `power` the `AUTHORITIES`
_CONSTITUTION_KEYS = frozenset({"unlawful", "gravity", "standard", "reason_lean", "admits_add", "admits_drop", "power", "silence", "floor"})
_STRIFE_KEYS = frozenset({"turns", "unrest", "gravity", "care_want"})
_CONTEXT_TABLES = ("ages", "constitutions", "strife")
_STRIFE_OF = "strife_of"     # B51.06: the one map from an era condition to a `strife` row, beside the tables


def _refuse_unknown(row: dict, declared: frozenset, name: str, kind: str) -> None:
    unknown = sorted(k for k in row if k not in declared)
    if unknown:
        raise SystemExit(
            f"arrangements.yaml: {kind} {name!r} carries unknown key(s) {unknown}. "
            f"`04_CODE_ARCHITECTURE.md:468` -- unknown keys are rejected; a row's keys are the "
            f"ones this loader reads ({sorted(declared)}).")


def _refuse_not_in(name: str, field: str, value, roster, roster_label: str = "", *,
                    repr_fn=sorted) -> None:
    """A single value must be a roster member. `repr_fn` formats the roster for the message --
    `sorted` by default, or `list` where order is semantic (`RUNG_KINDS`'s rank order), passed
    rather than re-derived so a rank-ordered roster keeps displaying in rank order.
    `roster_label` describes the roster (e.g. "a `rung_kinds` member"); omitted, the message
    reads "not one of {repr}" with no parenthesised citation, for a roster with no name worth
    citing (a literal value set declared right here, not read from another file)."""
    if value not in roster:
        if roster_label:
            raise SystemExit(
                f"arrangements.yaml: {name!r} has `{field}: {value!r}`, not {roster_label} "
                f"({repr_fn(roster)}).")
        raise SystemExit(
            f"arrangements.yaml: {name!r} has `{field}: {value!r}`, not one of "
            f"{repr_fn(roster)}.")


def _refuse_any_not_in(name: str, kind: str, field_label: str, values, roster, roster_label: str,
                        *, repr_fn=sorted) -> None:
    """Every value in a list must be a roster member."""
    bad = [v for v in values if v not in roster]
    if bad:
        raise SystemExit(
            f"arrangements.yaml: {kind} {name!r} names {field_label} {bad} outside "
            f"{roster_label} ({repr_fn(roster)}).")


def _parse_floor(name: str, raw: Any) -> tuple:
    """`open | closed | admitted:<remit act>` -- the one key with an embedded parameter. Returns
    `(form, basis_or_None)`. `admitted` alone (no `:<basis>`) is admitted too: `03_PARAMETERS.md`'s
    own worked rows write bare `admitted` on three of the twelve games with no basis spelled out."""
    text = str(raw)
    form, _, basis = text.partition(":")
    if form not in _FLOOR_FORMS:
        raise SystemExit(
            f"arrangements.yaml: {name!r} has `floor: {raw!r}`, whose form {form!r} is not one of "
            f"{sorted(_FLOOR_FORMS)} (`open | admitted:<basis> | closed`, PART D's schema).")
    if basis and basis not in REMIT_ACTS:
        raise SystemExit(
            f"arrangements.yaml: {name!r} has `floor: {raw!r}`, whose basis {basis!r} is not a "
            f"`remit_acts` member ({sorted(REMIT_ACTS)}).")
    return form, (basis or None)


def _word(name: str, kind: str, key: str, value) -> str:
    if not isinstance(value, str) or not value:
        raise SystemExit(f"arrangements.yaml: {kind} {name!r} has `{key}: {value!r}`, not a non-empty word.")
    return value


def _load_rite(row: dict) -> dict:
    """One `rites:` row (V2 p2 §B): the type's structure, which no module compares by id. The sides are `queries/inputs.py::SIDES`; `moves` and `reply`
    are per side; a side with no move has no reply (the crowd of a `rally`); `bears` (who opens) is a side that has a move; `issues` is a
    list of `ISSUE_RUNGS` members, empty for the one undivided issue, the matter itself. B24.09 (the hearing's cells): `bears` may instead be a
    map `rung -> side` (who bears each rung; `bears` then reads as the bearer of the first issue, and the map is `bears_by_rung`); `moves` may
    carry `bench` (the bench's own moves); `faults` (`proceeding_faults` members) and `disclosed` (whether the other side's filings stand on a
    mover's board) are optional and read as `()` and false."""
    if not isinstance(row, dict) or not row.get("id"):
        raise SystemExit(f"arrangements.yaml: a `rites:` row has no `id`: {row!r}")
    name = str(row["id"])
    _refuse_unknown(row, _RITE_KEYS, name, "rite")
    missing = sorted(_RITE_KEYS - _RITE_HEARING_KEYS - set(row))
    if missing:
        raise SystemExit(f"arrangements.yaml: rite {name!r} has no {missing}; a rite states every cell (V2 p2 §B).")
    genre, live = (_word(name, "rite", k, row[k]) for k in ("genre", "live"))
    moves_in, reply_in = row["moves"], row["reply"]
    if not isinstance(moves_in, dict) or not isinstance(reply_in, dict) or not set(SIDES) <= set(moves_in) <= {*SIDES, _BENCH}:
        raise SystemExit(f"arrangements.yaml: rite {name!r} must give `moves:` for each of {list(SIDES)} (an empty list for a side "
                         f"with none; `{_BENCH}` is optional) and `reply:` as a mapping from a side.")
    moves, bench = {}, ()
    for side in (*SIDES, _BENCH):
        ms = list(moves_in.get(side) or ())
        _refuse_any_not_in(name, "rite", f"move(s) of the `{side}` side", ms, PROCEEDING_MOVES, "`rosters.yaml: proceeding_moves`",
                           repr_fn=list)
        if side == _BENCH:
            bench = tuple(ms)
        else:
            moves[side] = tuple(ms)
    issues = list(row["issues"] or ())
    _refuse_any_not_in(name, "rite", "issue(s)", issues, ISSUE_RUNGS, "`rosters.yaml: issue_rungs`", repr_fn=list)
    # `bears` is a side (who opens, one bearer for the whole live thing) or a map from an `issue_rungs` member to the side that bears that
    # rung (the kernel's proof bar, HEAR_B edit 3); a map's opener is the bearer of the rite's first issue, so every reader of `bears` keeps a side
    bears_in, bears_by_rung = row["bears"], {}
    if isinstance(bears_in, dict):
        for rung, side in bears_in.items():
            _refuse_not_in(name, "bears", rung, ISSUE_RUNGS, "an `issue_rungs` member", repr_fn=list)
            _refuse_not_in(name, f"bears.{rung}", side, SIDES, "a side")
            bears_by_rung[rung] = side
        unborne = [i for i in issues if i not in bears_by_rung]
        if not issues or unborne:
            raise SystemExit(f"arrangements.yaml: rite {name!r} has a `bears:` map and issue(s) {unborne or 'none'}; every issue the rite runs "
                             f"through needs a side to bear it ({list(ISSUE_RUNGS)}).")
        bears = bears_by_rung[issues[0]]
    else:
        bears = _word(name, "rite", "bears", bears_in)
    if bears not in SIDES or not moves[bears]:
        raise SystemExit(f"arrangements.yaml: rite {name!r} has `bears: {bears!r}`, not a side with a move ({list(SIDES)}).")
    faults = list(row.get("faults") or ())
    _refuse_any_not_in(name, "rite", "fault(s)", faults, PROCEEDING_FAULTS, "`rosters.yaml: proceeding_faults`", repr_fn=list)
    disclosed = row.get("disclosed", False)
    if not isinstance(disclosed, bool):
        raise SystemExit(f"arrangements.yaml: rite {name!r} has `disclosed: {disclosed!r}`, not true or false.")
    reply = {}
    for side, r in reply_in.items():
        _refuse_not_in(name, f"reply.{side}", side, SIDES)
        _refuse_not_in(name, f"reply.{side}", r, _REPLY_VALUES)
        reply[side] = r
    unanswering = [side for side in SIDES if moves[side] and side not in reply]
    if unanswering:
        raise SystemExit(f"arrangements.yaml: rite {name!r} gives {unanswering} moves and no `reply:` (must, may or raise).")
    silence, concede = row["silence"], row["concede"]
    _refuse_not_in(name, "silence", silence, _SILENCE_VALUES)
    _refuse_not_in(name, "concede", concede, _CONCEDE_VALUES)
    # roster-exempt: MECHANISM -- the return shape's own field names, not a second roster.
    return {"id": name, "genre": genre, "live": live, "bears": bears, "reply": reply, "silence": silence, "issues": tuple(issues),
            "concede": concede, "moves": moves, "bench": bench, "bears_by_rung": bears_by_rung, "faults": tuple(faults), "disclosed": disclosed}


def _load_rites(rows) -> dict:
    out: dict = {}
    for r in rows or ():
        rite = _load_rite(r)
        if rite["id"] in out:
            raise SystemExit(f"arrangements.yaml: rite id {rite['id']!r} appears more than once")
        out[rite["id"]] = rite
    if not out:
        raise SystemExit("arrangements.yaml: no `rites:` -- every row names one (V2 p1 §D).")
    return out


def _load_context(ctx) -> dict:
    """The `context:` block (V2 p2 §I): `ages` (a weight for each ground), `constitutions` and `strife` (the cell deltas), each row stating every
    key of its table, and `strife_of` (B51.06), the map from an era condition to a `strife` row. A key outside a table's set, a ground, authority or matter that does not exist, is refused naming the row. A rite or row
    named `unlawful` is checked in `_load`, once the rows are read."""
    if not isinstance(ctx, dict) or set(ctx) != set(_CONTEXT_TABLES) | {_STRIFE_OF}:
        raise SystemExit(f"arrangements.yaml: `context:` must carry exactly {[*_CONTEXT_TABLES, _STRIFE_OF]}, not {sorted(ctx) if isinstance(ctx, dict) else ctx!r}.")
    out: dict = {}
    for table, keys in (("ages", GROUNDS), ("constitutions", _CONSTITUTION_KEYS), ("strife", _STRIFE_KEYS)):
        rows = ctx[table]
        if not isinstance(rows, dict) or not rows:
            raise SystemExit(f"arrangements.yaml: `context.{table}` carries no rows.")
        out[table] = {}
        for rid, row in rows.items():
            name = f"{table}.{rid}"
            if not isinstance(row, dict):
                raise SystemExit(f"arrangements.yaml: `context` row {name!r} is not a mapping: {row!r}")
            _refuse_unknown(row, frozenset(keys), name, "context row")
            absent = sorted(set(keys) - set(row))
            if absent:
                raise SystemExit(f"arrangements.yaml: `context` row {name!r} has no {absent}; a context row states every key of its table.")
            out[table][rid] = dict(row)
    for rid, row in out["ages"].items():
        for g, w in row.items():
            if not is_number(w) or w <= 0:
                raise SystemExit(f"arrangements.yaml: `context` row 'ages.{rid}' weighs {g!r} at {w!r}, not a positive number.")
    strife_of = ctx[_STRIFE_OF]
    if not isinstance(strife_of, dict) or not strife_of:
        raise SystemExit("arrangements.yaml: `context.strife_of` carries no rows.")
    for cond, rid in strife_of.items():
        if cond not in ERA_CONDITIONS or rid not in out["strife"]:
            raise SystemExit(f"arrangements.yaml: `context.strife_of` maps {cond!r} to {rid!r}; a key is a `rosters.yaml: era_conditions` member and a value a `context.strife` row "
                             f"({sorted(out['strife'])}).")
    out[_STRIFE_OF] = dict(strife_of)
    for rid, row in out["strife"].items():
        for k, v in row.items():
            if not is_number(v) or (k == "turns" and v != int(v)):
                raise SystemExit(f"arrangements.yaml: `context` row 'strife.{rid}' has `{k}: {v!r}`, not a number"
                                 f"{' (a whole number of turns)' if k == 'turns' else ''}.")
    for rid, row in out["constitutions"].items():
        name = f"constitutions.{rid}"
        for k in ("gravity", "standard", "reason_lean"):
            if not is_number(row[k]):
                raise SystemExit(f"arrangements.yaml: `context` row {name!r} has `{k}: {row[k]!r}`, not a number.")
        for k in ("admits_add", "admits_drop"):
            row[k] = tuple(row[k] or ())
            _refuse_any_not_in(name, "context row", f"`{k}` kind(s)", row[k], MATTERS, "`rosters.yaml: matters`")
        row["unlawful"] = tuple(row["unlawful"] or ())
        power = row["power"]
        if not isinstance(power, dict) or set(power) != set(AUTHORITIES) or not all(is_number(w) and w >= 0 for w in power.values()):
            raise SystemExit(f"arrangements.yaml: `context` row {name!r} has `power: {power!r}`, not a weight of 0 or more for each of "
                             f"{sorted(AUTHORITIES)}.")
        if row["silence"] is not None:
            _refuse_not_in(name, "silence", row["silence"], _SILENCE_VALUES)
        if row["floor"] is not None:
            _refuse_not_in(name, "floor", row["floor"], _FLOOR_FORMS)
    return out


def _load_disposal(table) -> dict:
    """The `disposal:` block (V2 p2 §J): `disposes -> band -> typed writes`. A key is a `disposes` value (`_DISPOSES_LITERALS` or a
    `TENURE_KINDS` member); each states every band of the ladder and `impasse`; each write is a `rosters.yaml: disposal_writes` member."""
    if not isinstance(table, dict) or not table:
        raise SystemExit("arrangements.yaml: no `disposal:` -- every row's `disposes` names a row of it (V2 p2 §J).")
    bands = frozenset(DEGREE_BANDS) | {_IMPASSE}
    out: dict = {}
    for kind, by_band in table.items():
        if kind not in _DISPOSES_LITERALS and kind not in TENURE_KINDS:
            raise SystemExit(f"arrangements.yaml: `disposal:` row {kind!r} is not a `disposes` value (`Record`, `none`, `yield` or a "
                             f"`tenure_kinds` member).")
        if not isinstance(by_band, dict) or set(by_band) != bands:
            raise SystemExit(f"arrangements.yaml: `disposal:` row {kind!r} must state exactly the bands {sorted(bands)}.")
        out[kind] = {}
        for band, writes in by_band.items():
            writes = list(writes or ())
            _refuse_any_not_in(f"{kind}/{band}", "disposal row", "write(s)", writes, DISPOSAL_WRITES, "`rosters.yaml: disposal_writes`")
            out[kind][band] = tuple(writes)
    return out


def _load_arrangement(row: dict, rites: dict | None = None, disposal: dict | None = None) -> dict:
    """One `arrangements:` row. `rites` and `disposal` default to the loaded `RITES` and `DISPOSAL` (a caller outside `_load`, which passes
    them, reads the shipped blocks)."""
    rites = RITES if rites is None else rites
    disposal_table = DISPOSAL if disposal is None else disposal
    if not isinstance(row, dict) or not row.get("id"):
        raise SystemExit(f"arrangements.yaml: an `arrangements:` row has no `id`: {row!r}")
    name = str(row["id"])
    _refuse_unknown(row, _ARRANGEMENT_KEYS, name, "arrangement")

    def need(key: str):
        if key not in row:
            raise SystemExit(f"arrangements.yaml: {name!r} has no `{key}:`. PART D's keys, `standard:` "
                             f"(B05.21) and the proceeding's (B24p.03) are all required (a row states its shape in full, or not at all).")
        return row[key]

    rite = need("rite")
    _refuse_not_in(name, "rite", rite, rites, "a `rites:` id")
    turns = need("turns")
    if (not isinstance(turns, (list, tuple)) or len(turns) != 2
            or not all(isinstance(t, int) and not isinstance(t, bool) for t in turns) or not 1 <= turns[0] <= turns[1]):
        raise SystemExit(f"arrangements.yaml: {name!r} has `turns: {turns!r}`, not `(least, most)`, whole numbers with 1 <= least <= most.")
    authority = need("authority")
    _refuse_not_in(name, "authority", authority, AUTHORITIES, "an `authorities` member", repr_fn=list)
    reason_lean = need("reason_lean")
    if not in_tenths(reason_lean, -1, 1):
        raise SystemExit(f"arrangements.yaml: {name!r} has `reason_lean: {reason_lean!r}`, not a number in [-1, 1] that is a whole number "
                         f"of tenths (the venue's lean of the dice toward Reason or Presence, R11).")
    admits = list(need("admits") or ())
    _refuse_any_not_in(name, "arrangement", "kind(s) admitted", admits, MATTERS, "`rosters.yaml: matters`")
    close = need("close")
    if close == "exchange":
        raise SystemExit(f"arrangements.yaml: {name!r} has `close: exchange`, which only `abridged(row)` sets (the one speech's own "
                         f"margin with the one addressed); a row's close is one of {sorted(_CLOSE_VALUES)}.")
    _refuse_not_in(name, "close", close, _CLOSE_VALUES)
    bench_basis = need("bench_basis")
    if bench_basis != "none":
        _refuse_not_in(name, "bench_basis", bench_basis, REMIT_ACTS, "`none` or a `remit_acts` member")
    floor_form, floor_basis = _parse_floor(name, need("floor"))
    # B24a.03 (CR-59, A-39): WHO MAY HEAR AN APPEAL FROM A RESTRAINT THIS ROW'S DETERMINATION OPENS -- an `offices.yaml: ladders` key (a faction's rank ladder; the
    # appellate bench is a seat of that ladder's faction, `state/gate.py::may_appeal`). Optional: a row naming none has no appeal; the polity rows
    # author `crown` (P4 critic finding 9), in `arrangements.yaml`, where Jordan reads it. [ASSUMPTION; medium; Jordan to correct; revert: delete the key on a row.]
    appeal_to = row.get("appeal_to")
    if appeal_to is not None:
        _refuse_not_in(name, "appeal_to", appeal_to, LADDERS, "an `offices.yaml: ladders` key")
    # B27.02 (ARR edits 1-3, A-80): `disposes:` IS ONE KIND, OR A MAP FROM BAND TO KIND (a verdict's degree chooses its consequence). Every kind, scalar or in the map, passes the one check below. THE ROW
    # CARRIES BOTH FORMS, and neither reader is wrong: `disposes` stays the one kind (a scalar's own; a map's `Success` entry -- what a hand-built determination with no contest reads -- or, where `Success`
    # is not named, the entry of the highest band named: the kind the readers that ask a row for ONE kind, before any roll, read) and `disposes_by_band` is the authored map (`{}` for a scalar row); the one
    # reader of a kind at a band is `kind_at`, which reads a scalar as the same kind at every band. WHICH bands a map may name is `determine`'s `writes:` cell, read off `VERB_TABLE` by
    # `data/verbs.py::check_disposes_bands` (this loader cannot import it: `verbs.py` imports this module); here a key must be a rung of the ladder.
    disposes_authored = need("disposes")
    if isinstance(disposes_authored, dict):
        by_band = dict(disposes_authored)
        if not by_band:
            raise SystemExit(f"arrangements.yaml: {name!r} has `disposes: {{}}`, a map naming no band.")
        outside = sorted(set(by_band) - DEGREE_BANDS)
        if outside:
            raise SystemExit(f"arrangements.yaml: {name!r} has `disposes:` naming {outside}, not a band of the ladder ({sorted(DEGREE_BANDS)}).")
        disposes = by_band["Success"] if "Success" in by_band else by_band[max(by_band, key=DEGREE_STEP.get)]
    else:
        by_band, disposes = {}, disposes_authored
    for kind in (by_band.values() if by_band else (disposes,)):
        if kind not in _DISPOSES_LITERALS and kind not in TENURE_KINDS:
            raise SystemExit(
                f"arrangements.yaml: {name!r} has `disposes: {kind!r}`, not `Record`, `none`, `yield` or a "
                f"`tenure_kinds` member ({sorted(TENURE_KINDS)}).")
        if kind not in disposal_table:
            raise SystemExit(f"arrangements.yaml: {name!r} has `disposes: {kind!r}` and the `disposal:` block has no row for it "
                             f"({sorted(disposal_table)}); the fold would have no writes to perform (V2 p2 §J).")
    # A-139 AS CORRECTED: a party may also adjudicate, so the loader refuses only the row that can seat ONE character in every role -- a rite that
    # gives moves to one side alone, closed by the parties' consent: the one party would consent with himself. Every other combination loads
    # (`acclamation`, a consent on the `rally` structure under `authority: none`, among them); the sitting-level invariant is `Input`'s.
    # [ASSUMPTION; Jordan to correct: the data form of A-139's one refusal.]
    sides_with_moves = [side for side, ms in rites[rite]["moves"].items() if ms]
    if close == "consent" and authority == "parties" and len(sides_with_moves) < 2:
        raise SystemExit(f"arrangements.yaml: {name!r} has `close: consent` under `authority: parties` on the rite {rite!r}, which gives moves "
                         f"to {sides_with_moves} alone -- the one party would consent with himself (A-139: one character may not fill every role).")
    # B05.21 (T13 edit 2): WHAT THE ROOM DEMANDS -- a `difficulty_levels` member (`Fixtures.difficulty_ob` sizes it; no second ladder), required
    # of every row and refused outside the roster, as `verb_table.yaml`'s `difficulty:` is.
    standard = need("standard")
    _refuse_not_in(name, "standard", standard, DIFFICULTY_LEVELS, "a `rosters.yaml: difficulty_levels` member", repr_fn=list)
    # THE ONE KEY `19_PLAN.md` step 11 ADDS: required exactly when `disposal: declared`, and
    # refused otherwise -- both directions checked, on the same discipline `verb_table.yaml`'s
    # `requires_typed_note:` cross-check uses (a key present for no reason is as much a defect as
    # one absent for a reason). `19_PLAN.md` step 11's own falsifier: "a declared-disposal row
    # with no quorum fails the load."
    quorum = row.get("quorum")
    if close == "declared" and quorum is None:
        raise SystemExit(
            f"arrangements.yaml: {name!r} has `close: declared` and no `quorum:`. A declared "
            "disposal's tally IS the finding (`19_PLAN.md` step 11: \"the dissent key ... under a "
            "declared disposal it is the tally made visible\"), and a tally with no quorum is not "
            "a rule.")
    if close != "declared" and quorum is not None:
        raise SystemExit(
            f"arrangements.yaml: {name!r} has `quorum: {quorum!r}` and `close: {close!r}` -- "
            "`quorum` is `declared`'s own key; a row with a different close carrying one is a "
            "stray value nothing reads.")
    # B27.01 (ACQ edit 0, PRES §4.1): HOW MANY TIMES THE BENCH MAY BE ASKED AND FAIL BEFORE THE MATTER IS DISMISSED -- a whole number of 1 or more, optional, read as 1 where absent (a
    # failure dismisses, `ED-IN-0288`'s intent). No seeded row carries it; a row that wants the Venetian shape authors 3. Read by `loop/effects_information.py::_eff_determine`'s Failure branch.
    ballots = row.get("ballots", 1)
    if not isinstance(ballots, int) or isinstance(ballots, bool) or ballots < 1:
        raise SystemExit(f"arrangements.yaml: {name!r} has `ballots: {ballots!r}`, not a whole number of 1 or more (how many times the bench may be asked and fail before the matter is dismissed).")
    questions, settings = row.get("questions"), dict(row.get("settings") or {})
    if questions is not None:
        _refuse_not_in(name, "questions", questions, SIDES, "the side that questions")
    if not set(settings) <= set(_ROW_SETTINGS) or settings.get("answer_level", "minor") not in LEVEL_SIGMA or any(not is_number(v) or v < 0 for k, v in settings.items() if k != "answer_level"):
        raise SystemExit(f"arrangements.yaml: {name!r} has `settings: {settings}`; a row sets {list(_ROW_SETTINGS)} and no other, a level of {list(LEVEL_SIGMA)} and numbers of at least 0.")
    # B27.11 (PRES §8 part 1, SC_C item 4; A-38): WHOM A VERDICT SERVES -- `petition` where the one served is the seat the docketed petition names, the beneficiary, and the `oblige` a determination opens
    # has THAT seat as its object (`loop/effects_information.py::_eff_determine`); absent (`None`) is the seat exercised, as before. No seeded row carries it. A restraint (`detain`, `ban`) keeps the bench's seat
    # whatever the key says (custody and the ban are the court's to end).
    disposes_to = row.get("disposes_to")
    if disposes_to is not None:
        _refuse_not_in(name, "disposes_to", disposes_to, _DISPOSES_TO_VALUES, "`petition` or absent")
    # B28.04 (S1-D §1, "Exact edits" 1): DOES THE ROOM TAKE WRITTEN REQUESTS ONTO ITS LIST -- optional, a boolean, and read as true where a bench decides the row (`close: bench`: a court) and false otherwise, so a
    # room that is no court (a conversation, a deliberation, an election) admits none until a row says so. Read by `queries/world_q.py::petition_venue`, which a `carry` finds its room by.
    # [ASSUMPTION; medium; Jordan to correct; revert: delete the key, and `petition_venue` takes the first venue with a bench.]
    admits_petition = row.get("admits_petition", close == "bench")
    if not isinstance(admits_petition, bool):
        raise SystemExit(f"arrangements.yaml: {name!r} has `admits_petition: {admits_petition!r}`, not true or false (whether the room takes written requests onto its list).")
    # roster-exempt: MECHANISM -- the return shape's own field names, not a second roster.
    return {
        "id": name, "rite": rite, "turns": tuple(turns), "authority": authority, "reason_lean": reason_lean,
        "admits": tuple(admits), "close": close, "bench_basis": bench_basis,
        "floor": floor_form, "floor_basis": floor_basis, "appeal_to": appeal_to,
        "disposes": disposes, "disposes_by_band": by_band,
        "quorum": quorum, "standard": standard, "ballots": ballots, "questions": questions, "settings": settings, "disposes_to": disposes_to,
        "admits_petition": admits_petition,
    }


def kind_at(row: dict, band: str | None = None) -> str | None:
    """B27.02 -- THE KIND A ROW DISPOSES AT `band`: the map's entry for a band-mapped row (`None` where it names none: that band's determination opens nothing), the one kind for a scalar row, at every
    band. The ONE reader of a kind by band; a caller that asks a row for one kind before any roll reads `row["disposes"]`."""
    band = band or "Success"                      # a hand-built call with no contest (`band` None) takes the row's `Success` entry; the literal lives here because no `loop/effects_*.py` may name a band (`test_task_draw.py::test_no_effect_names_a_band`)
    return row["disposes_by_band"].get(band) if row["disposes_by_band"] else row["disposes"]


#: THE KINDS A SENTENCE MAY STAND IN FOR: a row disposing one of these gives a verdict on a person, where `yield`, `none`, `hold` and `Record` dispose of something else.
_VERDICT_KINDS = RESTRAINT_KINDS | {"oblige"}
#: THE ONE DISPOSAL WRITE THE FOLD PERFORMS ITSELF (v19 SENTENCE): a `Record` row's band listing it holds the matter over instead of disposing.
_ADJOURNS = "docket:adjourned"


def sentenced(row: dict, kind: str | None) -> dict:
    """v19 SENTENCE -- THE ROW AS IT DISPOSES OF THIS CHARGE: a verdict's row with the sentence `kind` (`data/content.py::sentence_kind`) for what it disposes at every band; `row` itself where the
    list gives no sentence (`None`, `"none"`) or the row gives no verdict on a person. What the fold opens, the card shows and the act is weighed by all read the row this returns."""
    if kind not in _VERDICT_KINDS or not kinds_of(row) <= _VERDICT_KINDS:
        return row
    return {**row, "disposes": kind, "disposes_by_band": {}}


def adjourns(kind: str, band: str) -> bool:
    """Does the `disposal:` row of `kind` hold a matter over at `band`."""
    return _ADJOURNS in DISPOSAL.get(kind, {}).get(band, ())


def kinds_of(row: dict) -> frozenset:
    """B27.02 -- EVERY KIND A ROW MAY DISPOSE: the map's values, or the one kind. What a gate or a guard that must admit any of them reads (`state/gate.py::DISPOSABLE_KINDS`, `_determinable`)."""
    return frozenset(row["disposes_by_band"].values()) if row["disposes_by_band"] else frozenset({row["disposes"]})


def own_authority(constitution: dict) -> Optional[str]:
    """The one authority a constitution weighs most (its `power`'s top), or `None` where two weigh alike. `world_q.constitution_in_force`
    reads it to find the constitution of the authority that rules (B51.01)."""
    top = max(constitution["power"].values())
    own = [a for a, x in constitution["power"].items() if x == top]
    return own[0] if len(own) == 1 else None


def _load() -> tuple[dict, dict, dict, dict]:
    if not ARRANGEMENTS_YAML.exists():
        raise SystemExit(f"arrangements.yaml not found at {ARRANGEMENTS_YAML}")
    doc = load_yaml(ARRANGEMENTS_YAML.read_text(encoding="utf-8")) or {}
    rites = _load_rites(doc.get("rites"))
    context = _load_context(doc.get("context"))
    disposal = _load_disposal(doc.get("disposal"))
    arrangements: dict = {}
    for r in doc.get("arrangements") or ():
        row = _load_arrangement(r, rites, disposal)
        if row["id"] in arrangements:
            raise SystemExit(f"arrangements.yaml: arrangement id {row['id']!r} appears more than once")
        arrangements[row["id"]] = row
    owns = [a for a in map(own_authority, context["constitutions"].values()) if a is not None]
    if len(owns) != len(set(owns)):      # B51.01: the constitution in force is the one whose own authority rules, so two rows of one authority would be ambiguous
        raise SystemExit(f"arrangements.yaml: `context.constitutions` rows share a top authority ({sorted(owns)}); the constitution in force would be ambiguous.")
    for rid, constitution in context["constitutions"].items():
        outlawed = [u for u in constitution["unlawful"] if u not in rites and u not in arrangements]
        if outlawed:
            raise SystemExit(f"arrangements.yaml: `context` row 'constitutions.{rid}' outlaws {outlawed}, which are neither a rite nor an "
                             f"arrangement id ({sorted(rites)}; {sorted(arrangements)}).")
    return rites, context, disposal, arrangements


RITES, CONTEXT, DISPOSAL, ARRANGEMENTS = _load()


def abridged(row: dict) -> dict:
    """THE ABRIDGED FORM OF A ROW (V2 p2 §B; pure): a copy with one turn, the one move `argue` for the bearer (the side its rite says opens) and
    none for the other side, and `close: exchange` -- the one speech's own margin with the one addressed, who is seated by the builder as a
    hearer who decides (B24p.13), so no bench is needed (V2 p4 §K B3). The venue stays: `standard`, `reason_lean`, `admits`, `authority`,
    `floor` and `disposes` are the row's (an abridged speech keeps its room). It is the only place `exchange` is set."""
    rite = RITES[row["rite"]]
    moves = {side: (("argue",) if side == rite["bears"] else ()) for side in SIDES}
    return {**row, "turns": (1, 1), "moves": moves, "close": "exchange"}


def counted(row: dict) -> dict:
    """v19 DEBATE (`ED-IN-0625`; pure): A ROW ARGUED BEFORE A COUNT -- a copy closed by `consent`, the one close that draws nothing: the house is spoken to and then votes, and no
    seat's verdict is drawn. Whoever is there speaks: neither side may `rest` its turn away. [ASSUMPTION; Jordan to correct: nobody present may keep silent] Everything else is the row's own."""
    moves = {side: tuple(m for m in ms if PROCEEDING_MOVES[m]["effect"] != EFFECT_NONE) for side, ms in RITES[row["rite"]]["moves"].items()}
    return {**row, "close": "consent", "moves": moves}


def in_form(arrangement: dict, form: str) -> dict:
    """A `proceeds:` entry's arrangement in its `form`: `abridged(row)` for `form: abridged`, the row itself otherwise."""
    return abridged(arrangement) if form == "abridged" else arrangement

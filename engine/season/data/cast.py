"""`season.data.cast` — THE CAST, READ FROM CANON INSTEAD OF DERIVED FROM A HASH.

`references/npc_registry.yaml` declares itself *"Canonical source of truth for ALL named
characters"*. Its ids are an EXACT 1:1 MATCH with `boot/realm.py::load_cases("NPC")`, and every
row carries an authored `faction` and `role`, some a `territory`, `goals`, `stats`, `ts` or
`title`. Every weighted `conviction:` entry names one of the canonical fifteen pursuits
(`references/descriptor_registry.yaml: pursuit_roster`), and `pursuits_of` raises on the first that
does not.

⚠ NOTHING THAT EXECUTES HAD EVER OPENED IT. The only two Python files naming it are a test that
checked it PARSES (`tests/valoria/test_references_yaml_parse.py`, a regression guard from when it
was unparseable, retired since) and a proposal whose own comment says it is out of scope. Meanwhile
`run_cases.seed_pursuits` draws each person's convictions from
`blake2b(seed, case_id, pid)` — so a corpus of 46 people with authored, weighted, canon-cited
conviction vectors was being given invented ones, and `R-06`'s *"characters must be robustly built
with goals, ambitions, convictions"* was measured against the invention.

WHAT THIS MODULE IS AND IS NOT. It READS and VALIDATES; it does not translate and it does not
guess. A faction string that resolves to no canonical faction comes back `None` and is counted,
never coerced to a plausible neighbour — §42.2's polarity rule, and the same line
`data/pursuits.py` holds one layer down: *"A name that is not canonical is a typo or a rename,
and both should stop the run rather than seed a person with a conviction `PURSUIT_PROJECTION`
has no row for."*

⚠ LAZY, AND `data/__init__.py` RECORDS WHY AT LENGTH. Nothing here runs at import. That module's
own docstring measured what eager loading cost the last time: seven modules that wanted only a
path became able to `SystemExit` at import, and the loaders lost their last external patch point
FAIL-OPEN. To exercise this loader's path resolution, patch `cast.NPC_REGISTRY_YAML` and re-call.
"""

from __future__ import annotations

import re
from typing import Optional

from . import files
from .rosters import SEAT_ROW_BY_ID, FACTION_ALIAS, FACTIONS, KIN_ROLES, LIFEPATH_RANKS, LIFEPATH_TEMPLATES, MANNER_OFFSET_AXES, RELATION_GROUNDS, SELF_BELIEVED, STANCE_VALENCE_SCALE, load_yaml, roster
from ..gaps import Unspecified
from ...substrate.descriptors import (
    ATTRIBUTE_CEILING, ATTRIBUTE_FLOOR, ATTRIBUTES, CAPABILITIES, HERITAGES, PRACTITIONER_STATS, TRAIT_BY_SEATING,
    attribute_key, rank_in_scale,
)

NPC_REGISTRY_YAML = files.NPC_REGISTRY_YAML

# ---------------------------------------------------------------------------
# ALIASES ARE READ FROM THE REGISTRY THAT OWNS THEM, NOT RETYPED HERE.
#
# ⭐ RULED by Jordan, 2026-09-13: *"the church is Church of Solmund."* Before that ruling
# `references/names_index.yaml` — which feeds the naming gate — carried `world.church` with
# `canonical: "Church"` while `rosters.yaml: factions` carried `"Church of Solmund"`: two
# registries single-owning one faction name and disagreeing, which is a §8 violation and surfaced
# the first time executing code read `references/npc_registry.yaml` (which uses the short form).
# The ruling landed in `names_index.yaml`, where `Church` is now an ALIAS of the canonical name.
#
# ⚠ SO THIS MODULE DERIVES ITS MAP AND DOES NOT AUTHOR ONE. A literal `{"Church": "Church of
# Solmund"}` here would have made this the THIRD owner of the same fact — the exact shape the
# ruling exists to end — and it would go stale silently the next time a faction gains an alias.
#
# ⚠ IT NO LONGER PARSES `names_index.yaml` ITSELF (2026-09-16). It did, and that made this the
# SECOND parser of that file — §8's own anti-pattern, the one the tree already carries as a known
# bug for `restructure_ledger.md`. `engine/substrate/names.py` is the single reader now, fed by
# `tools/export_names.py` behind a blocking `--check`, and it is a substrate leaf so `systems/`
# can read the same map instead of spelling faction names.
#
# ⚠ THE LOOKUP STAYS LENIENT, DELIBERATELY. `ALIASES.get(x, x)` passes an unrecognised string
# through; `names.canonical_for()` would RAISE. Those are both right, for different callers: the
# registry carries 6 of 46 rows this loader cannot resolve and COUNTS them (the refusal is the
# caller's, downstream), so raising here would turn a counted gap into a crash at import.
# `{alias: canonical}` over every `token_class: faction` row is `rosters.FACTION_ALIAS` (imported above), built ONCE
# at import from the naming leaf: both readers below run per row (46 cast rows, and the geography file's
# per-province `faction:` column). A faction resolves only if its `names_index.yaml` row carries `token_class: faction`.



# ⚠ `[^)]*` AND A SEPARATE `tail`, BECAUSE A NON-GREEDY `.*?` SWALLOWS THE CLOSING PAREN.
# `Crown (Inner Circle) / Löwenritter Liaison` (NPC-035, Theodor Kreutz) parsed to a
# sub-organization of `Inner Circle) / Löwenritter Liaison` — the faction still resolved off the
# base, so nothing raised and the mangling showed up only in a census of sub-organizations. The
# `)?` stays optional for the two rows whose closing paren YAML ate as a comment.
_PAREN = re.compile(r"^(?P<base>[^(]+?)\s*\((?P<inner>[^)]*)\)?(?P<tail>.*)$")

_CACHE: Optional[dict] = None

#: THE ONE LIST OF KEYS AUTHORED ON A ROW THAT NO ENGINE CODE READS BY NAME (B04.12, CAP A7 / DEF Edit 4), authored in
#: `rosters.yaml: cast_unread_keys` (a literal roster in a module is refused, `test_season_shape`): the person's name
#: parts, age, birthplace, territory, goals, notes and source (reference prose) and threadwork's tracks (`certainty`, `coherence`,
#: no reader until that lane builds one). The registry's `schema: required` + `optional` list only keys a reader takes (`row_keys`).
#: A key leaves this tuple by gaining a reader (and joining the registry's `schema:` block) or by leaving the registry. `_rows()`
#: refuses a row carrying a key in neither, so a fact authored on a row that nothing reads cannot sit there undeclared.
UNREAD_KEYS = roster("cast_unread_keys", ordered=True)         # `rosters.yaml: cast_unread_keys`, the list authored once


def row_keys(data: dict) -> frozenset:
    """The keys a cast row may carry: the registry's `schema: required` + `optional`, read from the parsed file. Raises
    `Unspecified` if either list is missing -- a registry that declares no keys would let every key through."""
    schema = (data or {}).get("schema") or {}
    lists = [schema.get(name) for name in ("required", "optional")]
    if not all(isinstance(v, list) and v for v in lists):
        raise Unspecified("the cast registry's `schema:` block", "references/npc_registry.yaml",
                          needs="`schema: required` and `optional` as lists of row keys",
                          law="CAP A7 / DEF Edit 4 -- the loader refuses a key it cannot check against a declared set")
    return frozenset(str(k) for v in lists for k in v)


def _rows() -> dict:
    """`{case_id: row}` from the registry, read once and kept.

    Raises `Unspecified` rather than returning `{}` if the file is absent: a world built from a
    silently empty cast is the invented-convictions behaviour this module exists to end, wearing
    a successful load's clothes."""
    global _CACHE
    if _CACHE is None:
        try:
            text = NPC_REGISTRY_YAML.read_text(encoding="utf-8")
        except FileNotFoundError as exc:
            raise Unspecified(
                f"the cast registry at {NPC_REGISTRY_YAML}", "references/npc_registry.yaml",
                needs="the canonical named-character registry",
                law="a cast read from nothing is a cast invented from a hash, which is the "
                    "behaviour this loader replaces") from exc
        data = load_yaml(text) or {}
        rows: dict = {}
        for n, r in enumerate(data.get("characters") or []):
            cid = str((r or {}).get("id") or "")
            if not cid:
                raise Unspecified(f"cast row #{n} carries no `id`", "references/npc_registry.yaml", needs="an `id` on every row",
                                  law="AUD-L05a-05 -- an id-less row was dropped in silence, and a person authored there never reached the world")
            if cid in rows:
                raise Unspecified(f"cast row {cid} is authored twice", "references/npc_registry.yaml", needs="one row per id",
                                  law="AUD-L05a-05 -- a duplicate id overwrote the first row in silence")
            rows[cid] = r
        allowed = row_keys(data) | set(UNREAD_KEYS)
        for cid, r in rows.items():
            stray = [k for k in r if k not in allowed]
            if stray:
                raise Unspecified(
                    f"cast row {cid} carries {stray}, which the registry's `schema:` block does not declare and `UNREAD_KEYS` does not list",
                    "references/npc_registry.yaml", needs="a key in `schema: required`/`optional` (the keys a reader takes) or in `cast.UNREAD_KEYS` (declared unread), or no key",
                    law="CAP A7 / DEF Edit 4 -- a cast row carries only keys the registry's schema lists as read or that `UNREAD_KEYS` declares unread")
        for cid, r in rows.items():
            raw = str(r.get("faction") or "")
            if raw.count("(") != raw.count(")"):
                raise Unspecified(
                    f"{cid}: faction cell {raw!r} has an unbalanced parenthesis", "references/npc_registry.yaml",
                    needs="the cell quoted, so an unquoted `#` is not read as a comment",
                    law="ID-5 -- refuse, don't default: a truncated cell resolves to a faction with its seat lost")
        _CACHE = rows
    return _CACHE


def load() -> dict:
    """`data.load_all`'s handle on this loader: read the registry now, then run every per-row `*_of` validator over every row, so a malformed
    authored value refuses at load and not at the first build that reads it (AUD-L05a-05). A duplicate or id-less row refuses in `_rows`.
    The same cache `row()` fills. The two validators that take a bound are handed the shipped fixture's (`data/fixtures.py` imports this
    module, so it is read here and not at import)."""
    from .fixtures import DEFAULT_FIXTURES
    rows = _rows()
    bound, pool = DEFAULT_FIXTURES.get("manner_offset_bound"), DEFAULT_FIXTURES.get("pool_default")
    for r in rows.values():
        faction_of(r), pursuits_of(r), conviction_of(r), thread_sensitivity_of(r), attributes_of(r), heritage_of(r), traits_of(r)
        manner_offset_of(r, bound), relations_of(r), kin_of(r), unaware_of(r), capabilities_of(r), capability_of(r, pool), title_of(r)
        goals_of(r), beliefs_of(r)
    names_of(HERITAGES[0])
    return rows


def row(case_id: str) -> Optional[dict]:
    """The registry row for a case, or `None` where the registry does not carry one."""
    return _rows().get(str(case_id))


def faction_of(r: dict) -> tuple[Optional[str], Optional[str], str]:
    """`(canonical faction | None, sub-organization | None, the raw cell)`.

    THE REGISTRY'S `faction` COLUMN IS 20 DISTINCT STRINGS FOR 8 ROSTER NAMES, because it packs a
    faction and a sub-organization into one cell: `Crown (Inner Circle)`, `Crown (Ministry)`,
    `Varfell (Jarl Council)`, `Independent (Southernmost Wardens)`. Two readings are tried and
    both are principled:

      * the BASE resolves — `Crown (Inner Circle)` is the Crown, seated in its Inner Circle;
      * the PARENTHETICAL resolves — `Independent (Schoenland)` is a Schoenland man who belongs to
        no Valorian faction, so the parenthetical is the affiliation and `Independent` is the
        statement that there is no other.

    Anything resolving on neither side returns `(None, sub, raw)` and is the caller's to count.

    ⚠ TWO ROWS ARE CORRUPTED IN THE SOURCE AND THIS FUNCTION SURVIVES THEM WITHOUT REPAIRING THEM.
    `faction: Hafenmark (Inner Council #4)` (NPC-081) and `Varfell (Jarl Council #5)` (NPC-082) are
    UNQUOTED, so YAML reads `#4)` and `#5)` as comments and the seat numbers are destroyed on load
    — the value arrives as `Hafenmark (Inner Council`, with an unbalanced paren. The regex tolerates
    the missing `)` so the faction still resolves, and the lost seat number is refused by
    `_rows()` at load rather than reconstructed here. Quoting the two cells is a fix to the registry,
    which is canon and not this module's to edit."""
    raw = str(r.get("faction") or "").strip()
    base, inner = raw, None
    m = _PAREN.match(raw)
    if m:
        base = m.group("base").strip()
        inner = (m.group("inner") or "").strip()
        tail = (m.group("tail") or "").strip(" /")
        inner = " / ".join(p for p in (inner, tail) if p) or None
    for candidate in (base, inner):
        if not candidate:
            continue
        resolved = FACTION_ALIAS.get(candidate, candidate)
        if resolved in FACTIONS:
            return resolved, (inner if candidate == base else None), raw
    return None, inner, raw


def resolve_faction(name: Optional[str]) -> Optional[str]:
    """A bare faction name resolved to its canonical roster spelling, or `None`.

    The one owner of *is this string a faction*. `faction_of` reads a registry ROW and has to
    unpack a packed `faction (sub-organization)` cell; this takes a plain string — the geography
    file's per-province `faction:` column, for one — and does nothing but alias-resolve and check.

    ⚠ `Uncontrolled` RESOLVES TO `None`, WHICH IS THE ANSWER AND NOT A FAILURE. It is the
    geography's own value for a province nobody holds, and the caller writes no `hold` edge for it
    — so the province shows up in `sovereign_fraction`'s `undetermined_count`, which is the
    mechanism reporting an unheld place rather than a lookup quietly failing."""
    if not name:
        return None
    resolved = FACTION_ALIAS.get(str(name).strip(), str(name).strip())
    return resolved if resolved in FACTIONS else None


def pursuits_of(r: dict) -> dict:
    """`{pursuit: weight}` from the row, every name checked against the canonical fifteen.

    ⚠ IT VALIDATES THROUGH THE ONE OWNER AND DOES NOT RE-DO THE MEMBERSHIP TEST.
    `data.pursuits.pursuit` already is that check, delegating in turn to
    `engine.substrate.descriptors.resolve_pursuit` — the single reader of the single export of
    the single roster. A second membership test here is the exact shape
    `tests/valoria/test_conviction_roster_single_owner.py` exists to prevent, and that guard is
    mutation-verified: three incompatible rosters once shipped at once and silently disabled the
    Conviction Scar.

    ⚠ THE ROW GROUPS ARE `primary` AND `secondary` AND BOTH ARE TAKEN FLAT. The registry's own
    schema separates them; §F2's score does not, because a weight is a weight. Keeping the groups
    would mean inventing what the distinction is worth, which nothing states.

    ⚠ RENAMED 2026-09-24 (`ED-IN-0261` item 1, rename half only): this function was
    `convictions_of`. It still reads `r.get("convictions")` -- `references/npc_registry.yaml`'s
    own key -- UNCHANGED; the values under it were migrated to the fifteen pursuits in IN-08's
    cells commit (the registry's header names the rule).

    ⚠ A ROW NAMING FEWER THAN THE FULL ROSTER IS REFUSED (v9 IN-64, ED-IN-0293 (1): *"every NPC
    must have a fully populated and coherent 15x7 pursuit-axis matrix"*). The roster is the leaf's
    `PURSUITS` (through `rosters`), never a count typed here. An EMPTY mapping is "no row" -- the
    caller's `cast.row(cid) or {}` for a corpus case added ahead of its registry row, the normal
    authoring order -- and returns `{}`, so `boot/realm.py` still falls back to
    `seed_pursuits` there."""
    from .pursuits import pursuit
    from .rosters import PURSUITS
    out: dict = {}
    if not r:
        return out                      # no row: the caller's `seed_pursuits` fallback
    block = r.get("convictions") or {}
    if isinstance(block, dict):
        for group, rows in block.items():
            if not isinstance(rows, list):
                # A KEY IN `convictions:` THAT HOLDS NO LIST OF ENTRIES IS REFUSED, NOT SKIPPED (B04.12): the two nested unread
                # keys it deleted (`cultural_label`, `self_other_initial`) sat here as scalars, and a skip would load them again.
                raise Unspecified(f"{r.get('id')!r} carries `convictions: {group}: {rows!r}`, which is not a list of "
                                  "conviction entries", "references/npc_registry.yaml -- convictions",
                                  needs="a list of `{conviction, weight}` entries under each group (`primary`)",
                                  law="B04.12 -- a key nothing reads is declared unread or deleted, at every level")
            for entry in rows:
                if isinstance(entry, dict) and entry.get("conviction") is not None:
                    out[pursuit(str(entry["conviction"]))] = float(entry.get("weight") or 0.0)
    missing = [p for p in PURSUITS if p not in out]
    if missing:
        raise Unspecified(
            f"cast row {r.get('id', '?')} names {len(out)} of the {len(PURSUITS)} pursuits; "
            f"missing {missing}", "references/npc_registry.yaml",
            needs="a weight on every pursuit of `descriptor_registry.yaml: pursuit_roster`",
            law="ED-IN-0293 (1): every NPC holds a fully populated pursuit vector (v9 IN-64)")
    return out


def conviction_of(r: dict) -> dict:
    """`{affiliation: intensity}` from the row's `affiliations:` mapping -- `Person.conviction`'s
    authored source (IN-08 H10), validated through `data/affiliations.py::conviction_map`, the one
    owner of both checks (a rostered name, an int on the 0-5 spine). `{}` for NO row (an empty
    mapping, the caller's `cast.row(cid) or {}`).

    ⚠ NOT THE ROW'S `convictions:` BLOCK. That key predates the rename and holds PURSUITS
    (`pursuits_of` above); a religious affiliation is a different object, and reading it out of the
    pursuit `doctrine` would invent which side a person is on.

    ⚠ A ROW WITHOUT A MEMBER OF EACH CONCERN IS REFUSED (v9 IN-64, ED-IN-0293 (2): *"every NPC
    must have a conviction concerning einhir, altonia and church"*). Every row of
    `references/npc_registry.yaml` carries `affiliations:` since IN-64 (authored at `4e942bac`).
    The concerns and their members are `descriptor_registry.yaml: affiliation_roster.concerns`,
    read through the leaf (`AFFILIATION_CONCERNS`), never a set typed here. A held 0 is a member
    present -- a considered rejection (IN-63) -- so an opponent satisfies the concern."""
    from engine.substrate.descriptors import AFFILIATION_CONCERNS
    from .affiliations import conviction_map
    where = f"{r.get('id', '?')}: affiliations"
    held = conviction_map(r.get("affiliations"), where=where)
    if not r:
        return held                     # no row: nothing authored, nothing to refuse
    unmet = [c for c, members in AFFILIATION_CONCERNS.items()
             if not any(m in held for m in members)]
    if unmet:
        raise Unspecified(
            f"cast row {r.get('id', '?')} holds no conviction concerning {unmet}", where,
            needs="a member of each concern of `descriptor_registry.yaml: affiliation_roster."
                  "concerns` (a 0 counts: a considered rejection)",
            law="ED-IN-0293 (2): every NPC holds a conviction concerning Einhir, Altonia and the "
                "Church (v9 IN-64)")
    return held


#: The authored shapes `ts:` takes that are not a bare whole number (v9 PC-06 K-3): a RANGE
#: (`75–80`; an en dash, a hyphen or an em dash) reads as its LOWER bound, and an APPROXIMATE value
#: (`~50`) as its number. [ASSUMPTION; medium; Jordan to correct; revert: the upper bound, or a
#: refusal of both shapes.] The lower bound is the conservative reading of a gate -- a person
#: authored "75 to 80" is at least 75 -- and `~` states imprecision, not a different number.
#: `Person.thread_sensitivity`'s lower bound, from the descriptor leaf that owns it.
_TS_FLOOR = PRACTITIONER_STATS["prac.thread_sensitivity"]["floor"]
_TS_RANGE = re.compile(r"^\s*(?P<n>\d+)\s*[-–—]\s*\d+\s*$")
_TS_APPROX = re.compile(r"^\s*~\s*(?P<n>\d+)\s*$")


def thread_sensitivity_of(r: dict) -> Optional[int]:
    """`Person.thread_sensitivity`'s authored source (v9 PC-06 K-3, `H-85`): the row's `ts:` key, a
    whole number, or `None` where nothing is authored -- the key absent, `ts: null # [GAP]`, or no row
    at all (the caller's `cast.row(cid) or {}`). `None` is NOT 0: a person nobody screened reads
    UNKNOWN at the gate and cannot attempt (`Person.thread_sensitivity`'s comment).

    The two non-numeric shapes the registry authors are read by `_TS_RANGE` / `_TS_APPROX` (above);
    ANY OTHER SHAPE REFUSES, naming the row, rather than being coerced to a plausible number -- this
    module reads and validates, it does not guess (its docstring). `conviction_of`'s precedent: one
    reader, called once per person at world build (`boot/realm.py::build_realm`)."""
    v = (r or {}).get("ts")
    if v is None:
        return None
    if isinstance(v, int) and not isinstance(v, bool):
        if v < _TS_FLOOR:
            raise Unspecified(
                f"cast row {r.get('id', '?')}: ts {v!r} is below the floor {_TS_FLOOR}", "references/npc_registry.yaml",
                needs="a whole number at or above 0, or null",
                law="v9 PC-06 K-3 -- a sensitivity below nothing is not a reading of the registry")
        return v
    if isinstance(v, str):
        m = _TS_RANGE.match(v) or _TS_APPROX.match(v)
        if m is not None:
            return int(m.group("n"))
    raise Unspecified(
        f"cast row {r.get('id', '?')}: ts {v!r} is no whole number, range or `~N`",
        "references/npc_registry.yaml",
        needs="a whole number, a range `A–B` (read as A), `~N` (read as N), or null",
        law="v9 PC-06 K-3 -- an authored value this reader cannot parse refuses rather than "
            "being read as a plausible number")


_ATTR_RANGE = re.compile(r"^\s*(?P<n>\d+)\s*[-–—]\s*(?P<hi>\d+)\s*$")   # `_TS_RANGE`'s pattern with the upper bound kept, so a backwards or out-of-scale range can refuse


def attributes_of(r: dict) -> dict:
    """`Person.attributes`' authored source (v10 CR-20): the row's `stats:` mapping, as `{registry key:
    whole number}` over Jordan's ten, or `{}` where nothing is authored -- the key absent, `stats: null #
    [GAP]`, or no row at all. A key left out of the row is left out of the result: ABSENT, never the
    registry's default.

    A spelling is read through the registry's own names (`substrate.descriptors.attribute_key`): the
    cast's legacy `cognition` is Reason's `attr.mind.acuity`; `social` is the category `agg.social`, not an attribute, and resolves to nothing. A name that is NONE
    OF THE TEN (a retired `bonds` included), two spellings of one key, or a value that is no whole number
    inside the attribute scale REFUSES, naming the row -- this module reads and validates, it does not
    guess. A range `A–B` reads as its lower bound (`thread_sensitivity_of`'s rule, the registry's own
    NPC-001 `attunement: 3–4`); a float, a bool and a numeric string refuse."""
    raw = (r or {}).get("stats")
    if raw is None:
        return {}
    who = (r or {}).get("id", "?")
    if not isinstance(raw, dict):
        raise Unspecified(f"cast row {who}: stats {raw!r} is no mapping", "references/npc_registry.yaml",
                          needs="a mapping of attribute name to a whole number, or null",
                          law="CR-20 -- an authored value this reader cannot parse refuses")
    out: dict = {}
    for name, v in raw.items():
        key = attribute_key(name)
        if key is None:
            raise Unspecified(
                f"cast row {who}: stats key {name!r} is none of the ten attributes",
                "references/descriptor_registry.yaml", needs=f"one of {', '.join(ATTRIBUTES)}, or an alias",
                law="CR-20 / ED-IN-0328 -- a value under a key that is not one of the ten is refused")
        if key in out:
            raise Unspecified(f"cast row {who}: stats names {key} twice (second spelling {name!r})",
                              "references/npc_registry.yaml", needs="one spelling per attribute",
                              law="CR-20 -- a duplicate would be read by whichever came last")
        m = _ATTR_RANGE.match(v) if isinstance(v, str) else None
        # a range reads as its lower bound; one that runs backwards or past the scale is no range and refuses below
        n = int(m["n"]) if m and int(m["n"]) <= int(m["hi"]) <= ATTRIBUTE_CEILING else v
        if not isinstance(n, int) or isinstance(n, bool) or not ATTRIBUTE_FLOOR <= n <= ATTRIBUTE_CEILING:
            raise Unspecified(
                f"cast row {who}: stats {name!r}: {v!r} is no whole number from {ATTRIBUTE_FLOOR} to "
                f"{ATTRIBUTE_CEILING}", "references/npc_registry.yaml",
                needs=f"a whole number {ATTRIBUTE_FLOOR}-{ATTRIBUTE_CEILING}, or a range `A–B` (read as A)",
                law="CR-20 -- the attribute scale is the registry's, and an out-of-scale value refuses")
        out[key] = n
    return out


def heritage_of(r: dict) -> Optional[str]:
    """`Person.heritage`'s authored source (v10 CR-30): the row's `heritage:` key, one of the registry's
    five descents (`substrate.descriptors.HERITAGES`), or `None` where nothing is authored -- the key absent,
    `heritage: null`, or no row at all. `None` is NOT a member: silence is not a descent. A value that is no
    member REFUSES, naming the row (`thread_sensitivity_of`'s shape; this module reads and validates).
    Authored ONLY where the row's own text states descent or birthplace, or canon names the person's descent
    (`canon/03_canonical_timeline.md`); a cultural label or a faction is not descent."""
    v = (r or {}).get("heritage")
    if v is None:
        return None
    if isinstance(v, str) and v in HERITAGES:
        return v
    raise Unspecified(
        f"cast row {(r or {}).get('id', '?')}: heritage {v!r} is none of {', '.join(HERITAGES)}",
        "references/descriptor_registry.yaml", needs=f"one of {', '.join(HERITAGES)}, or no key",
        law="CR-30 -- a heritage outside the registry's roster is refused at build")


NAMES_BY_HERITAGE_YAML = files.NAMES_BY_HERITAGE_YAML
NAME_PARTS = ("given", "family")
_NAMES: Optional[dict] = None


def names_of(heritage: str) -> dict:
    """NAM-1: `{"given": [...], "family": [...]}`, what a person of `heritage` minted in play may be called (`loop/census.py::_name_of`), from
    `references/names_by_heritage.yaml`, read once and kept. Refused: a key set that is not the registry's five heritages, a row that is not the
    two lists, an empty list, a name twice in one."""
    global _NAMES
    if _NAMES is None:
        raw = load_yaml(NAMES_BY_HERITAGE_YAML.read_text(encoding="utf-8")) or {}
        ok = isinstance(raw, dict) and set(raw) == set(HERITAGES) and all(
            isinstance(row, dict) and set(row) == set(NAME_PARTS)
            and all(isinstance(v, list) and v and all(isinstance(n, str) and n for n in v) and len(set(v)) == len(v) for v in row.values())
            for row in raw.values())
        if not ok:
            raise Unspecified(
                "`names_by_heritage.yaml`", "references/names_by_heritage.yaml",
                needs=f"exactly the heritages {', '.join(HERITAGES)}, each with non-empty lists {NAME_PARTS} of distinct names",
                law="NAM-1 -- a name list that does not cover the heritage roster names nobody of the missing heritage")
        _NAMES = raw
    return _NAMES[heritage]


def traits_of(r: dict) -> frozenset:
    """`Person.traits`' authored source (B04.07, A-107): the row's `resonant_style:` value, read lowercase through
    `descriptors.TRAITS[*].seated_by` -- the one trait that value seats -- as a one-member frozenset, or `frozenset()`
    where nothing is authored (the key absent, `resonant_style: null`, or no row at all). No second roster is made, and
    nothing is written into `Person.capability` (the skill map holds skills only). A value no trait row seats REFUSES,
    naming the row (`heritage_of`'s shape)."""
    v = (r or {}).get("resonant_style")
    if v is None:
        return frozenset()
    seats = TRAIT_BY_SEATING
    if isinstance(v, str) and v.strip().lower() in seats:
        return frozenset({seats[v.strip().lower()]})
    raise Unspecified(
        f"cast row {(r or {}).get('id', '?')}: resonant_style {v!r} seats no trait; the traits seat {sorted(seats)}",
        "references/descriptor_registry.yaml", needs=f"one of {sorted(seats)} (any case), or no key",
        law="A-107 -- a resonant_style no trait row names is refused at build")


def manner_offset_of(r: dict, bound: float) -> dict:
    """`Person.manner_offset`'s authored source (B10.58, A-108): the row's `manner:` mapping, as `{axis: float}`, or `{}` where nothing is authored
    -- the key absent, `manner: null`, or no row at all. An axis the row leaves out is left out of the result: ABSENT, never 0.0. An axis outside
    `rosters.yaml: manner_offset_axes`, a value that is no number (a bool and a numeric string included) or lies outside `+-bound`
    (`Fixtures.manner_offset_bound`, handed in because `data/fixtures.py` imports this module), or a `manner:` that is no mapping, REFUSES, naming the row
    (`attributes_of`'s shape). The ONE caller is `boot/realm.py::build_realm`."""
    raw = (r or {}).get("manner")
    if raw is None:
        return {}
    who = (r or {}).get("id", "?")
    if not isinstance(raw, dict):
        raise Unspecified(f"cast row {who}: manner {raw!r} is no mapping", "references/npc_registry.yaml",
                          needs="a mapping of manner axis to a number, or null",
                          law="A-108 -- an authored value this reader cannot parse refuses")
    out: dict = {}
    for axis, v in raw.items():
        if axis not in MANNER_OFFSET_AXES:
            raise Unspecified(f"cast row {who}: manner axis {axis!r} is none of {sorted(MANNER_OFFSET_AXES)}", "rosters.yaml",
                              needs=f"one of {sorted(MANNER_OFFSET_AXES)}",
                              law="A-108 -- a stored offset sits only on the axes `manner_offset_axes` names")
        if isinstance(v, bool) or not isinstance(v, (int, float)) or not -bound <= v <= bound:
            raise Unspecified(f"cast row {who}: manner {axis!r}: {v!r} is no number within +-{bound}", "references/npc_registry.yaml",
                              needs=f"a number from {-bound} to {bound}", law="A-108 -- a stored offset lies within `Fixtures.manner_offset_bound`")
        out[axis] = float(v)
    return out


# B10.62: the keys of one `relations:` entry, and the two signs its `valence` may take.
RELATION_FIELDS = frozenset({"to", "ground", "valence", "weight"})   # [JUSTIFIED: B10.62 edit 2 -- the four fields the entry names; the stance row it seeds is (referent, valence, weight) and `ground` names the bond claim]
RELATION_VALENCES = (-1, 1)   # [JUSTIFIED: B10.62 edit 2 -- "valence is -1 or +1": a relation's side, its size is the weight's; STANCE_VALENCE_SCALE bounds the row type, not this]


def relations_of(r: dict) -> tuple:
    """The row's authored `relations:` (B10.62), as a tuple of `(to, ground, valence, weight)` -- `to` still a registry CASE id (`NPC-050`), which
    `boot/realm.py::build_realm` maps to the seated person id by the one `_slug` mapping it seats the cast with -- or `()` where nothing is
    authored: the key absent, `relations: null`, or no row at all. A relation is authored on the side that holds it, so a symmetric one is two
    rows and they need not agree. A `relations:` that is no list, an entry that is no mapping of exactly `RELATION_FIELDS`, a `to` the registry
    carries no row for, a `ground` outside `rosters.yaml: relation_grounds`, a `valence` that is not -1 or +1, a `weight` that is no whole
    number from 0 to `STANCE_VALENCE_SCALE` (the stance row's own weight bound; the valence is +-1 here, so the row never passes `STANCE_MAX`),
    a repeated `(to, ground)` and a `to` that is the row's own id REFUSE, naming the row (`attributes_of`'s shape). A bool is no number."""
    raw = (r or {}).get("relations")
    if raw is None:
        return ()
    who = (r or {}).get("id", "?")
    if not isinstance(raw, list):
        raise Unspecified(f"cast row {who}: relations {raw!r} is no list", "references/npc_registry.yaml",
                          needs="a list of `{to, ground, valence, weight}` entries, or null",
                          law="B10.62 -- an authored value this reader cannot parse refuses")
    known = _rows()
    out = []
    for e in raw:
        if not isinstance(e, dict) or set(e) != RELATION_FIELDS:
            raise Unspecified(f"cast row {who}: relation {e!r} is not a mapping of exactly {sorted(RELATION_FIELDS)}", "references/npc_registry.yaml",
                              needs=f"`{{to, ground, valence, weight}}`", law="B10.62 -- a relation names its four fields and no other")
        to, ground, valence, weight = e["to"], e["ground"], e["valence"], e["weight"]
        if not isinstance(to, str) or to not in known:
            raise Unspecified(f"cast row {who}: relation `to: {to!r}` is no case id this registry carries", "references/npc_registry.yaml",
                              needs="a registry case id (`NPC-050`)", law="B10.62 -- a relation names a person the cast seats")
        if to == who:
            raise Unspecified(f"cast row {who}: relation `to: {to!r}` is the row's own id", "references/npc_registry.yaml",
                              needs="a case id other than the holder's own", law="B10.62 -- a relation is what ANOTHER person is to the holder")
        if not isinstance(ground, str) or ground not in RELATION_GROUNDS:
            raise Unspecified(f"cast row {who}: relation ground {ground!r} is none of {sorted(RELATION_GROUNDS)}", "rosters.yaml",
                              needs=f"one of {sorted(RELATION_GROUNDS)}", law="B10.62 -- a ground is a `relation_grounds` member")
        if isinstance(valence, bool) or valence not in RELATION_VALENCES:
            raise Unspecified(f"cast row {who}: relation valence {valence!r} is not -1 or +1", "references/npc_registry.yaml",
                              needs="-1 or 1", law="B10.62 -- a relation is toward or against, and its size is the weight's")
        if isinstance(weight, bool) or not isinstance(weight, int) or not 0 <= weight <= STANCE_VALENCE_SCALE:
            raise Unspecified(f"cast row {who}: relation weight {weight!r} is no whole number from 0 to {STANCE_VALENCE_SCALE}", "references/npc_registry.yaml",
                              needs=f"a whole number 0-{STANCE_VALENCE_SCALE}, the stance row's own weight bound",
                              law="B10.62 -- the weight is the stance row's, bounded as the loyalty row's is")
        if any(o[0] == to and o[1] == ground for o in out):
            raise Unspecified(f"cast row {who}: relation `(to: {to!r}, ground: {ground!r})` is authored twice", "references/npc_registry.yaml",
                              needs="one entry per (to, ground): the bond claim `c_bond_{holder}_{other}_{ground}` is minted once",
                              law="B10.62 -- a repeated pair would mint the one claim id twice")
        out.append((to, ground, valence, weight))
    return tuple(out)


KIN_MARK = "secret"       # ED-IN-0655: on a kin entry, a tie kept secret (`_knowers`), which no town's common knowledge holds
KIN_FIELDS = frozenset({"to", "as"})   # [JUSTIFIED: B37p.01 -- the two fields the entry names: `{to: NPC-nnn, as: <kin_role>}`]


def _knowers(r, mark) -> Optional[tuple]:
    """Who knows a secret beside those it is about, off its `mark`: `()` for `true`, the case ids of a list, `None` where there is no mark. Anything else, or an id of no row, refuses."""
    if mark is None:
        return None
    if mark is True:
        return ()
    if isinstance(mark, list) and mark and all(isinstance(x, str) and x in _rows() for x in mark):
        return tuple(mark)
    raise Unspecified(f"cast row {(r or {}).get('id', '?')}: secret {mark!r} is neither `true` nor a list of case ids", "references/npc_registry.yaml",
                      needs="`true`, or the case ids of who else knows", law="ED-IN-0655 -- a secret says who is in on it")


def kin_kept_secret(r: dict) -> dict:
    """`{case id of the kin: who else knows}` for the kin ties this row keeps secret."""
    return {e["to"]: who for e in ((r or {}).get("kin") or ()) if (who := _knowers(r, e.get(KIN_MARK))) is not None}


def house_kept_secret(r: dict) -> Optional[tuple]:
    """Who else knows what house this row is of, where that is a secret (`house_secret:`), or `None`."""
    return _knowers(r, (r or {}).get("house_secret"))


def kin_of(r: dict) -> tuple:
    """The row's authored `kin:` (B37p.01), as a tuple of `(to, role)` -- `to` still a registry CASE id, which `boot/realm.py::build_realm` maps to the
    seated person id by the one `_slug` mapping -- or `()` where nothing is authored: the key absent, `kin: null`, or no row at all. A kin tie is
    authored on the side that holds it (`relations_of`'s rule): a spouse is two rows. A `kin:` that is no list, an entry that is no mapping of exactly
    `KIN_FIELDS`, a `to` the registry carries no row for or that is the row's own id, an `as` outside `rosters.yaml: kin_roles` and a repeated `to` REFUSE,
    naming the row (`relations_of`'s shape)."""
    raw = (r or {}).get("kin")
    if raw is None:
        return ()
    who = (r or {}).get("id", "?")
    if not isinstance(raw, list):
        raise Unspecified(f"cast row {who}: kin {raw!r} is no list", "references/npc_registry.yaml", needs="a list of `{to, as}` entries, or null",
                          law="B37p.01 -- an authored value this reader cannot parse refuses")
    known = _rows()
    out = []
    for e in raw:
        if not isinstance(e, dict) or set(e) - {KIN_MARK} != KIN_FIELDS:
            raise Unspecified(f"cast row {who}: kin entry {e!r} is not a mapping of exactly {sorted(KIN_FIELDS)}", "references/npc_registry.yaml",
                              needs="`{to, as}`", law="B37p.01 -- a kin entry names its two fields and no other")
        to, role = e["to"], e["as"]
        if not isinstance(to, str) or to not in known:
            raise Unspecified(f"cast row {who}: kin `to: {to!r}` is no case id this registry carries", "references/npc_registry.yaml",
                              needs="a registry case id (`NPC-050`)", law="B37p.01 -- a kin tie names a person the cast seats")
        if to == who:
            raise Unspecified(f"cast row {who}: kin `to: {to!r}` is the row's own id", "references/npc_registry.yaml",
                              needs="a case id other than the holder's own", law="B37p.01 -- a kin tie is what ANOTHER person is to the holder")
        if not isinstance(role, str) or role not in KIN_ROLES:
            raise Unspecified(f"cast row {who}: kin `as: {role!r}` is none of {sorted(KIN_ROLES)}", "rosters.yaml",
                              needs=f"one of {sorted(KIN_ROLES)}", law="B37p.01 -- a role is a `kin_roles` member")
        if any(o[0] == to for o in out):
            raise Unspecified(f"cast row {who}: kin `to: {to!r}` is authored twice", "references/npc_registry.yaml",
                              needs="one entry per `to`", law="B37p.01 -- a repeated pair would mint the one edge id twice")
        out.append((to, role))
    return tuple(out)


PROMISED_POST_FIELDS = frozenset({"to", "post"})   # [JUSTIFIED: ED-FA-0188 -- the two fields the entry names: `{to: NPC-nnn, post: <offices.yaml id>}`]


def promised_posts_of(r: dict) -> tuple:
    """The row's authored `promised_post:` (ED-FA-0188), as a tuple of `(to, post)`, or `()` where there is none: whom this person had promised which post before the game opened. `kin_of`'s shape: anything it cannot read REFUSES, naming the row."""
    raw, who = (r or {}).get("promised_post"), (r or {}).get("id", "?")
    if raw is None:
        return ()
    if not isinstance(raw, list) or not all(isinstance(e, dict) and set(e) == PROMISED_POST_FIELDS and e["to"] in _rows() and e["to"] != who and e["post"] in SEAT_ROW_BY_ID for e in raw):
        raise Unspecified(f"cast row {who}: promised_post {raw!r}", "references/npc_registry.yaml", needs="a list of `{to, post}`: another case of this registry, and an `offices.yaml` id", law="ED-FA-0188 -- a promise names whom it was made to and which post")
    return tuple((e["to"], e["post"]) for e in raw)


def unaware_of(r: dict) -> frozenset:
    """THE KEYS A CAST ROW MARKS UNAWARE (B10.64, `U5a` edit 2): the row's `unaware:` list, as a frozenset of the keys `boot/realm.py::seed_self_knowledge` seeds no `self:` claim for, or
    `frozenset()` where nothing is authored -- the key absent, `unaware: null`, or no row at all. Each key must be a `data/rosters.py::SELF_BELIEVED` member
    (`rosters.yaml: self_believed` and the pursuit roster) AND a key the row actually holds: a pursuit its `convictions:` names (`pursuits_of`), the gift its
    `ts:` authors (`thread_sensitivity_of`). A `unaware:` that is no list, a key outside the roster, a key the row does not hold and a repeat REFUSE, naming
    the row (`attributes_of`'s shape). The ONE caller is `boot/realm.py::build_realm`."""
    raw = (r or {}).get("unaware")
    if raw is None:
        return frozenset()
    who = (r or {}).get("id", "?")
    if not isinstance(raw, list):
        raise Unspecified(f"cast row {who}: unaware {raw!r} is no list", "references/npc_registry.yaml",
                          needs="a list of `self_believed` keys the row holds, or null",
                          law="B10.64 -- an authored value this reader cannot parse refuses")
    if len(set(map(str, raw))) != len(raw):
        raise Unspecified(f"cast row {who}: unaware {raw!r} names a key twice", "references/npc_registry.yaml",
                          needs="each key once", law="B10.64 -- a mark is a set")
    for key in raw:
        if not isinstance(key, str) or key not in SELF_BELIEVED:
            raise Unspecified(f"cast row {who}: unaware key {key!r} is none of {sorted(SELF_BELIEVED)}", "rosters.yaml",
                              needs=f"one of {sorted(SELF_BELIEVED)}", law="B10.64 -- only a `self_believed` key may be marked unaware")
        held = (thread_sensitivity_of(r) is not None if key == "prac.thread_sensitivity" else key in pursuits_of(r))
        if not held:
            raise Unspecified(f"cast row {who}: unaware key {key!r} is one the row does not hold", "references/npc_registry.yaml",
                              needs="a key the row holds (a pursuit in `convictions:`, a value in `ts:`)",
                              law="B10.64 -- a person cannot be unaware of what he has not got")
    return frozenset(raw)


def capabilities_of(r: dict) -> dict:
    """`Person.capability`'s AUTHORED-SCORE source (B04.09, CAP A7): the row's `capabilities:` mapping, as `{skill id: whole
    number}`, or `{}` where nothing is authored -- the key absent, `capabilities: null`, or no row at all. Each id must be a
    skill `substrate.descriptors.CAPABILITIES` defines (a trait, an attribute or a typo is none) and each value a whole
    number inside THAT row's own `floor`..`ceiling`; a bool, a fraction, a numeric string, a non-mapping, or a value off the
    scale REFUSES, naming the row (`attributes_of`'s shape). `capability_of` (the lifepath expansion) is unchanged; the builder
    merges the two with this one winning. The case overlay's `cast: capability:` is checked through this same function
    (`harness/corpus_run.py::_check_capability`), so the two surfaces cannot disagree about what a skill score is."""
    raw = (r or {}).get("capabilities")
    if raw is None:
        return {}
    who = (r or {}).get("id", "?")
    if not isinstance(raw, dict):
        raise Unspecified(f"cast row {who}: capabilities {raw!r} is no mapping", "references/npc_registry.yaml",
                          needs="a mapping of skill id to a whole number, or null",
                          law="CAP A7 -- an authored value this reader cannot parse refuses")
    out: dict = {}
    for name, v in raw.items():
        row = CAPABILITIES.get(name) if isinstance(name, str) else None
        if row is None:
            raise Unspecified(
                f"cast row {who}: capabilities key {name!r} names no defined skill",
                "references/descriptor_registry.yaml", needs=f"one of {', '.join(CAPABILITIES)}",
                law="CAP A7 -- a score under an id no definition row carries is refused")
        if not rank_in_scale(name, v):
            raise Unspecified(
                f"cast row {who}: capabilities {name!r}: {v!r} -- magnitudes must be whole numbers from {row.floor} to "
                f"{row.ceiling}", "references/npc_registry.yaml",
                needs=f"a whole number {row.floor}-{row.ceiling} (the row's own scale)",
                law="CAP A7 -- the scale is the definition row's, and an out-of-scale value refuses")
        out[name] = v
    return out


def capability_of(r: dict, pool_default: int) -> dict:
    """`Person.capability`'s authored source (v10 CR-33): the row's `lifepath:` key EXPANDED through
    `rosters.yaml: tables: lifepath_templates` into `{capability key: pool_default}`, or `{}` where nothing is
    authored -- the key absent, `lifepath: null`, or no row at all -- or where the lifepath's starting skills
    name no key (most lifepaths map to none, and that is recorded in the table, not invented here).

    THE LIFEPATH ID IS READ AND DROPPED: it is stored on no `Person`, so no reader in play can ask for it (the
    keys it grants are the hook, `Person.capability`, which `faculty` and `train` already read). Each key is
    held AT `pool_default` (H-126's fixture), the value `faculty` already falls to, so the grant changes no pool -- except a
    `{<id>: <rank>}` entry of the template (B04.11), which is held AT that rank, checked at load against the skill's own scale;
    it makes the key one `train` can raise (`loop/effects_combat.py::_eff_train` raises only a held key). A
    value that names no template REFUSES, naming the row (`heritage_of`'s shape): a typo'd id would otherwise
    read as a lifepath that grants nothing."""
    v = (r or {}).get("lifepath")
    if v is None:
        return {}
    if isinstance(v, str) and v in LIFEPATH_TEMPLATES:
        return {key: LIFEPATH_RANKS[v].get(key, pool_default) for key in LIFEPATH_TEMPLATES[v]}
    raise Unspecified(
        f"cast row {(r or {}).get('id', '?')}: lifepath {v!r} names no template of `lifepath_templates`",
        "references/npc_registry.yaml", needs=f"one of the 34 ids of `rosters.yaml: lifepaths` (3-CR1 ... 3-CF6), or no key",
        law="CR-33 -- a lifepath outside the roster is refused at build; silence is no key")


def title_of(r: dict) -> Optional[str]:
    """The row's `title`, present on seven of the 46. Not normalised against `titles.domains` —
    `Doux`, `Confessor`, `Father` and `Prince` are real titles that govern no rung, and forcing
    them onto the eight-rung ladder would invent a placement canon does not make."""
    t = r.get("title")
    return str(t).strip() if t else None


def _statements(r: dict, key: str) -> tuple:
    """The row's `goals:` or `beliefs:`, a list of non-empty strings; `()` where the key is absent or null."""
    v = r.get(key)
    if v is None:
        return ()
    if not isinstance(v, list) or not all(isinstance(s, str) and s.strip() for s in v):
        raise Unspecified(f"{r.get('id', '?')}: `{key}:` is {v!r}", "references/npc_registry.yaml",
                          needs=f"`{key}: [<a sentence>, ...]`, or no key", law="X1 -- a row's aims and beliefs are a list of sentences")
    return tuple(v)


def goals_of(r: dict) -> tuple:
    """The row's authored aims. Validated at load; `boot/realm.py::build_realm` commits the person to the first (K10)."""
    return _statements(r, "goals")


def beliefs_of(r: dict) -> tuple:
    """The row's authored beliefs. Validated at load; `boot/realm.py::build_realm` commits a person with no aim to the first (K10)."""
    return _statements(r, "beliefs")


# ⭐ RULED by Jordan, 2026-09-13: *"Loyalty can be invented. Just do it on a scale of 0-100."* The
# SCALE is his; the SHAPE is read off canon rather than drawn, because a varying quantity makes a
# better game than a constant and canon supplies the material for one.
#
# ⚠ **AN OLD `affiliation_loyalty` BOUND OF 0-3 (`systems/world/sim/npe.py`, deleted; `FORK:5c5d8ec6`
# in `restructure_ledger.md`) IS NOT A PRIOR BOUND ON THIS SCALE.** The two never met at runtime and
# were not two ladders for one quantity (`CLAUDE.md` §0.06's S test); Jordan's 0-100 ruling names
# this scale explicitly. If the season engine needs an affiliation strength, it comes from here.
LOYALTY_SCALE = 100   # [JUSTIFIED: Jordan's ruled 0-100 scale, ED-IN-0229 — the unit's definition, not a tunable]
# Orthogonal ethics: neither aligned with the creed nor against it. DERIVED from the scale and
# not written as a second number — the cosine's `[-1,+1]` maps onto `[0, LOYALTY_SCALE]`, so
# indifference is its midpoint by construction and cannot drift out of step with the scale.
LOYALTY_INDIFFERENT = LOYALTY_SCALE // 2


def faction_leader(faction: Optional[str]) -> Optional[str]:
    """The case id of the faction's authored leader, or `None` where canon names none."""
    from .rosters import roster_map
    return (roster_map("faction_leaders", "by_faction") or {}).get(str(faction or ""))


def loyalty(r: dict, faction: Optional[str]) -> Optional[int]:
    """How far this person's own ethics run with their faction's, `0..100`. `None` if unmeasurable.

    **50 IS INDIFFERENT, NOT AVERAGE.** The measure is the cosine between two positions in the
    seven-axis ethical space — the person's, and their faction's role template's — mapped from
    `[-1, +1]` onto `[0, 100]`. So `100` is a person whose values point exactly where the faction
    expects, `50` is orthogonal (the creed is simply not about anything they care about), and `0`
    is someone whose ethics point the opposite way. A member at `0` is not a bad member; they are
    an opposed one, which is a thing a political game should be able to represent.

    ⚠⚠ **IT IS COMPUTED IN AXIS SPACE, AND THE FIRST WRITING COMPUTED IT OVER THE THIRTEEN.** That
    version returned **0 for 14 of 35 placed people — including Inge Baralta, who LEADS Hafenmark,
    and Magnus Vaynard, who leads Varfell.** The cause is sparsity, not disloyalty: a person holds
    1–3 of the thirteen and a template names 5, so two can share no vocabulary at all and score a
    bare zero. Projecting first asks *do these two point the same way ethically* instead of *do
    they happen to use the same words* — which is what `key_substrate_v30.md` §2.4 says the axis
    space is FOR: *"used by armature dot-products to produce per-observer interpretation."* After
    the fix the spread is 2–100 with no zeros, and the low end is legible: Kolbrun Thale, the
    Crown's Spymaster, reads 2.

    ⚠ **A LEADER MAY SCORE LOW AND THAT IS CANON, NOT A BUG.** `faction_canon_v30.md` §4 on the two
    factions sharing `military-order`: *"their differentiation comes from Mission, leader
    Convictions, and stat profile, not role template."* Vaynard read 3 against the order he leads
    on the old thirteen-conviction basis, where his authored `Utility` pulled on the instrumental
    axis and `military-order` expected `Honor` (re-measure on the 15x7). A pragmatist at the head of a traditionalist order is a situation.

    ⚠ **`None` FOR A FACTION WITH NO TEMPLATE, NEVER A DEFAULT.** `Guilds` and `Schoenland` have no
    `role_template`, no expected convictions and no authored leader — so there is nothing to be
    loyal TO, and inventing a midpoint would put a number where canon has a silence (§42.2's
    polarity rule)."""
    from .pursuits import pursuit_cosine
    from .rosters import ROLE_TEMPLATE_OF
    from .verbs import ROLE_TEMPLATE_PURSUITS
    template = ROLE_TEMPLATE_OF.get(str(faction or ""))
    if template is None:
        return None
    # The cosine is `data/pursuits.py::pursuit_cosine`'s (v9 IN-69, one owner: `world_q.attention_key` reads
    # the same quantity); `None` is a person with no convictions, who has no ethics to compare.
    cosine = pursuit_cosine(pursuits_of(r), ROLE_TEMPLATE_PURSUITS.get(template) or {})
    if cosine is None:
        return None
    return round(LOYALTY_INDIFFERENT * (cosine + 1))


# `STANCE_VALENCE_SCALE` and `STANCE_MAX` live in `data/rosters.py` (the row type's bounds; `data/fixtures.py` reads `STANCE_MAX` and cannot import this module).


def stance_from_loyalty(value: Optional[int]) -> Optional[tuple]:
    """A stance row's `(valence, weight)` from a `0..100` loyalty. `None` where loyalty is `None`.

    **THE TRANSLATION IS A REFLECTION ABOUT INDIFFERENCE, NOT A RESCALE.** Loyalty is a magnitude
    on one side of `LOYALTY_INDIFFERENT`; a stance row is a SIGN and a MAGNITUDE. So the sign comes
    from which side of 50 the person sits and the weight from how far, which is why a member at 50
    gets `(+1, 0)` — a row that sums to zero, indistinguishable in `stance_toward` from having no
    row at all. That is the honest encoding of *"the creed is not about anything they care about"*,
    and it means the indifferent member is not quietly given a small positive push.

    ⚠ **EVERY CONSTANT HERE IS DERIVED AND NONE IS CHOSEN.** The divisor is
    `LOYALTY_INDIFFERENT / STANCE_VALENCE_SCALE`, so the widest possible departure from
    indifference (50 points) maps to the widest weight the row type permits (5) by construction.
    Re-scale loyalty and the mapping follows; there is no second number to keep in step. The `min`
    is a belt against a loyalty outside `0..100` reaching here, not a clamp doing real work."""
    if value is None:
        return None
    offset = int(value) - LOYALTY_INDIFFERENT
    per_step = LOYALTY_INDIFFERENT / STANCE_VALENCE_SCALE
    weight = min(STANCE_VALENCE_SCALE, round(abs(offset) / per_step))
    return (1 if offset >= 0 else -1, weight)


# v11 CR-87 (ED-IN-0335: a major betrayal needs a series of events): THE MEMBER BAND -- the lowest `valence * weight`
# a build-time loyalty row may carry. A member's disaffection at build is a reservation about the creed, never a
# grudge; anything lower must be earned by deeds (CR-88's reading). One valence step, the row type's own unit.
# [ASSUMPTION; medium; Jordan to correct; revert: `Fixtures loyalty_toward_creed` False, no band]
MEMBER_BAND = -1   # [JUSTIFIED: ED-IN-0335 / CR-87 (5) -- "no lower than the member band (-1)": one valence step of the row type, the plan's stated bound, not a tuning]


def loyalty_in_band(st: Optional[tuple]) -> Optional[tuple]:
    """`stance_from_loyalty`'s `(valence, weight)` held at or above `MEMBER_BAND` (`valence * weight`): a negative
    row's weight is cut to `-MEMBER_BAND`; a positive one, or `None`, passes unchanged."""
    if st is None or st[0] >= 0:
        return st
    return (st[0], min(st[1], -MEMBER_BAND))

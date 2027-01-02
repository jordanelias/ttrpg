"""`season.data.claims_seed` -- THE SEEDED CLAIMS' ONE LOADER (X0): the fragments of `engine/season/claims/`.

A row is one of three things put in the world as it is made, and `boot/realm.py::seed_content` reads all of them:
- a CLAIM named people hold: `{id, holders: [<cast id>, ...], subject, predicate, value (optional), source}`;
- an OLD WRONG they remember, a claim of what somebody did: `{id, holders, predicate: <a kind `rosters.yaml: harm_grades` grades>, doer: <cast id>, harmed: <cast id or a place's world id> or harmed_kin_of: [<cast id>, ...], years_ago, unknown_to, asked, source}`;
- a DOCUMENT one person holds: `{id, holders: [<cast id>], record: {kind, content}, source}`;
- a CLUE nobody holds, at a place: `{id, record: {kind, content}, place: {<rung kind>: <key>}, source}`.
A key outside the schema, an id met twice and a holder the cast registry does not carry are refused by name. `kind` and `content` are
`Record`'s own to refuse, as it is built (`state/carriers.py`), and `place` is `boot/realm.py::resolve_anchor`'s.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

from . import cast, files
from .rosters import HARM_GRADES, read_fragments, roster_map
from ..gaps import Forbidden, Unspecified

CLAIMS_DIR = files.CLAIMS_DIR
_DEEDS = frozenset(roster_map("deed_touches", "rows"))
_FIELDS = ("id", "holders", "subject", "predicate", "value", "source", "record", "place", "touched", "seasons_ago", "told_to", "doer", "harmed", "harmed_kin_of", "years_ago", "unknown_to", "asked")
_WRONG_KEYS = ("doer", "harmed", "harmed_kin_of", "years_ago", "unknown_to", "asked")
_CLAIM_KEYS = ("subject", "predicate", "value", "touched", "seasons_ago", "told_to")
_RECORD_KEYS = ("kind", "content")
_LAW = "X0 -- a seeded claim says who holds what as the world is made, and why the row is written (`source:`)"


@dataclass(frozen=True)
class SeedClaim:
    id: str
    holders: tuple
    subject: Optional[str]
    predicate: Optional[str]
    value: object
    source: str
    record: Optional[dict] = None    # `{kind, content}`: a document (one holder) or a clue (none); `subject`, `predicate` and `value` are then None
    place: Optional[dict] = None     # a clue's rung anchor
    touched: Optional[str] = None    # ED-FA-0155, a card's alone: whom the deed `predicate` was done to, `subject` having done it; a wrong a quarrel can build on (`world_q.harms_between`)
    seasons_ago: Optional[int] = None      # and how long before the first season
    told_to: tuple = ()      # ED-FA-0171, a card's alone: cast ids who have had it from the first holder in a letter
    doer: Optional[str] = None       # an old wrong: who did it (a cast id), to whom (a cast id or the place the harmed belong to, or kin of these who are not in the cast), and how long ago
    harmed: tuple = ()
    harmed_kin_of: tuple = ()
    unknown_to: tuple = ()           # holders who know it was done and not by whom
    asked: Optional[tuple] = None    # `(who was asked to put it right, "refused" or "ignored")`
    years_ago: int = 0


def claim_of(row) -> SeedClaim:
    """One validated row; also the shape of a deck card's `seed_fact` effect (`data/tensions.py`)."""
    cid = row.get("id") if isinstance(row, dict) else None
    where = f"claims/*.yaml -- {cid}"
    if not isinstance(cid, str) or not cid.strip():
        raise Unspecified(f"a seeded claim is {row!r}, with no `id:` string", "claims/*.yaml", needs="a unique `id:`", law=_LAW)
    stray = sorted(str(k) for k in row if k not in _FIELDS)
    if stray:
        raise Forbidden(f"seeded claim {cid!r} carries {stray}", where, needs="only " + ", ".join(_FIELDS), law=_LAW)
    record, place = row.get("record"), row.get("place")
    wrong = {k: row[k] for k in _WRONG_KEYS if k in row}
    if wrong:
        kin, blind, asked = row.get("harmed_kin_of", []), row.get("unknown_to", []), row.get("asked")
        if not {"doer", "years_ago"} <= set(wrong) or ("harmed" in row) is bool(kin) or "subject" in row or "value" in row or record is not None:
            raise Unspecified(f"seeded claim {cid!r} tells of an old wrong by {sorted(wrong)}", where, needs="`doer:`, `years_ago:` and one of `harmed:` and `harmed_kin_of:`, and no `subject:`, `value:` or `record:`", law=_LAW)
        if row.get("predicate") not in HARM_GRADES or any(cast.row(str(x)) is None for x in (wrong["doer"], *kin)) or type(wrong["years_ago"]) is not int or wrong["years_ago"] < 1 or not set(blind) <= set(row.get("holders") or ()):
            raise Unspecified(f"seeded claim {cid!r}: {row.get('predicate')!r} by {wrong['doer']!r}, {wrong['years_ago']!r} years ago, unknown to {blind}", where,
                              needs="a harm `rosters.yaml: harm_grades` grades, by one of the cast, whole years ago; `unknown_to:` names holders", law=_LAW)
        if asked is not None and (set(asked) != {"of", "answer"} or cast.row(str(asked["of"])) is None or asked["answer"] not in ("refused", "ignored")):
            raise Unspecified(f"seeded claim {cid!r}: `asked:` is {asked!r}", where, needs="`{of: <cast id>, answer: refused or ignored}`", law=_LAW)
        wrong = {"doer": wrong["doer"], "years_ago": wrong["years_ago"], "harmed": (row["harmed"],) if "harmed" in row else (), "harmed_kin_of": tuple(kin), "unknown_to": tuple(blind), "asked": None if asked is None else (asked["of"], asked["answer"])}
        row = {**row, "subject": wrong["doer"]}
    for key in (("source",) if "record" in row else ("subject", "predicate", "source")):
        if not isinstance(row.get(key), str) or not row[key].strip():
            raise Unspecified(f"seeded claim {cid!r} carries no `{key}:` string", where, needs=f"a non-empty `{key}:`", law=_LAW)
    holders = row.get("holders", [])
    if not isinstance(holders, list) or ("record" not in row and not holders):
        raise Unspecified(f"seeded claim {cid!r}: `holders:` is {holders!r}", where, needs="a non-empty list of cast ids", law=_LAW)
    unknown = [h for h in holders if cast.row(str(h)) is None]
    if unknown:
        raise Unspecified(f"seeded claim {cid!r}: holder(s) {unknown} are no row of the cast registry", where,
                          needs="case ids of references/npc_registry.yaml", law=_LAW)
    if len(set(holders)) != len(holders):
        raise Forbidden(f"seeded claim {cid!r} names a holder twice: {holders}", where, needs="each holder once", law=_LAW)
    if "record" not in row:
        if "place" in row:
            raise Forbidden(f"seeded claim {cid!r} carries `place:`", where, needs="`place:` only on a row with a `record:` and no holder", law=_LAW)
        value = row.get("value", True)
        if not isinstance(value, (str, int, float, bool)):
            raise Unspecified(f"seeded claim {cid!r}: `value:` is {value!r}", where, needs="a string, a number or a truth value", law=_LAW)
        touched, ago = row.get("touched"), row.get("seasons_ago")
        if touched is not None and (not isinstance(touched, str) or not touched.strip() or row["predicate"] not in _DEEDS or value is not True):
            raise Unspecified(f"seeded claim {cid!r}: `touched:` is {touched!r} on {row['predicate']!r}", where, needs="whom it was done to, on a deed `deed_touches` has a row for, with no other `value:`", law=_LAW)
        if ago is not None and (isinstance(ago, bool) or not isinstance(ago, int) or ago < 1):
            raise Unspecified(f"seeded claim {cid!r}: `seasons_ago:` is {ago!r}", where, needs="a whole number of seasons, 1 or more", law=_LAW)
        told = tuple(row.get("told_to") or ())
        if set(told) & set(holders) or any(cast.row(h) is None for h in told):
            raise Unspecified(f"seeded claim {cid!r}: `told_to:` is {list(told)}", where, needs="cast ids, none of them a holder", law=_LAW)
        return SeedClaim(cid, tuple(holders), row["subject"], row["predicate"], value, row["source"], touched=touched, seasons_ago=ago, told_to=told, **wrong)
    stray = sorted(k for k in _CLAIM_KEYS if k in row)
    if stray:
        raise Forbidden(f"seeded record {cid!r} carries {stray}, which nothing reads beside a `record:`", where,
                        needs="what a document says in `record: {content: ...}`", law=_LAW)
    if not isinstance(record, dict) or set(record) != set(_RECORD_KEYS):
        raise Unspecified(f"seeded record {cid!r}: `record:` is {record!r}", where, needs="`{kind: <a record_kinds member>, content: <its keys, or null>}`", law=_LAW)
    if len(holders) > 1 or bool(holders) == ("place" in row):
        raise Unspecified(f"seeded record {cid!r} names {len(holders)} holder(s) and {'a' if 'place' in row else 'no'} `place:`", where,
                          needs="one holder and no `place:` (a document), or no holder and a `place:` (a clue)", law=_LAW)
    if record["kind"] == "army":
        raise Forbidden(f"seeded record {cid!r} is an army", where, needs="an army raised by `boot/army_presets.py`, which the army module validates", law=_LAW)
    if "place" in row and record["kind"] == "petition":
        raise Forbidden(f"seeded record {cid!r} is a petition nobody holds", where,
                        needs="a petition with its holder: MATTER dockets every petition there is, held or not (`loop/matter.py::dock_petitions`)", law=_LAW)
    if "place" in row and (not isinstance(place, dict) or len(place) != 1):
        raise Unspecified(f"seeded record {cid!r}: `place:` is {place!r}", where, needs="a one-entry mapping `{<rung kind>: <key>}`", law=_LAW)
    return SeedClaim(cid, tuple(holders), None, None, None, row["source"], record, place)


_CACHE: Optional[tuple] = None


def claims() -> tuple:
    """Every seeded claim, fragment by fragment in file-name order, read once and kept; `()` where there is no fragment."""
    global _CACHE
    if _CACHE is None:
        out: list = []
        seen: set = set()
        for _, doc in read_fragments(CLAIMS_DIR, {"claims": list}):
            for row in doc.get("claims") or []:
                claim = claim_of(row)
                if claim.touched or claim.seasons_ago or claim.told_to:
                    raise Forbidden(f"seeded claim {claim.id!r} carries `touched:`, `seasons_ago:` or `told_to:`", "claims/*.yaml", needs="a wrong from before the first day on a card of `deck/*.yaml`", law=_LAW)
                if claim.id in seen:
                    raise Forbidden(f"seeded claim {claim.id!r} is written twice", "claims/*.yaml", needs="one row per `id`", law=_LAW)
                seen.add(claim.id)
                out.append(claim)
        _CACHE = tuple(out)
    return _CACHE


_HISTORY: Optional[frozenset] = None


def history_predicates() -> frozenset:
    """The predicates `claims/histories.yaml` seeds: what is remembered and may be told two ways. Read once and kept."""
    global _HISTORY
    if _HISTORY is None:
        _HISTORY = frozenset(row["predicate"] for path, doc in read_fragments(CLAIMS_DIR, {"claims": list}) if str(path).endswith("histories.yaml")
                             for row in doc.get("claims") or [] if "predicate" in row)
    return _HISTORY


def load() -> tuple:
    """`data.load_all`'s handle on this loader."""
    return claims()

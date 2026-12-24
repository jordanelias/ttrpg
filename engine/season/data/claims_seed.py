"""`season.data.claims_seed` -- THE SEEDED CLAIMS' ONE LOADER (X0): the fragments of `engine/season/claims/`.

A row is what named people hold as the world is made: `{id, holders: [<cast id>, ...], subject, predicate, value (optional), source}`. This module
reads and validates; no world is built from a row yet (the reader in `boot/realm.py` is K07a's, W03's and E07's). A key outside the schema, an id
met twice and a holder the cast registry does not carry are refused by name.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

from . import cast, files
from .rosters import read_fragments
from ..gaps import Forbidden, Unspecified

CLAIMS_DIR = files.CLAIMS_DIR
_FIELDS = ("id", "holders", "subject", "predicate", "value", "source")
_LAW = "X0 -- a seeded claim says who holds what as the world is made, and why the row is written (`source:`)"


@dataclass(frozen=True)
class SeedClaim:
    id: str
    holders: tuple
    subject: str
    predicate: str
    value: object
    source: str


def claim_of(row) -> SeedClaim:
    """One validated row; also the shape of a deck card's `seed_fact` effect (`data/tensions.py`)."""
    cid = row.get("id") if isinstance(row, dict) else None
    where = f"claims/*.yaml -- {cid}"
    if not isinstance(cid, str) or not cid.strip():
        raise Unspecified(f"a seeded claim is {row!r}, with no `id:` string", "claims/*.yaml", needs="a unique `id:`", law=_LAW)
    stray = sorted(str(k) for k in row if k not in _FIELDS)
    if stray:
        raise Forbidden(f"seeded claim {cid!r} carries {stray}", where, needs="only " + ", ".join(_FIELDS), law=_LAW)
    for key in ("subject", "predicate", "source"):
        if not isinstance(row.get(key), str) or not row[key].strip():
            raise Unspecified(f"seeded claim {cid!r} carries no `{key}:` string", where, needs=f"a non-empty `{key}:`", law=_LAW)
    holders = row.get("holders")
    if not isinstance(holders, list) or not holders:
        raise Unspecified(f"seeded claim {cid!r}: `holders:` is {holders!r}", where, needs="a non-empty list of cast ids", law=_LAW)
    unknown = [h for h in holders if cast.row(str(h)) is None]
    if unknown:
        raise Unspecified(f"seeded claim {cid!r}: holder(s) {unknown} are no row of the cast registry", where,
                          needs="case ids of references/npc_registry.yaml", law=_LAW)
    value = row.get("value", True)
    if not isinstance(value, (str, int, float, bool)):
        raise Unspecified(f"seeded claim {cid!r}: `value:` is {value!r}", where, needs="a string, a number or a truth value", law=_LAW)
    return SeedClaim(cid, tuple(holders), row["subject"], row["predicate"], value, row["source"])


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
                if claim.id in seen:
                    raise Forbidden(f"seeded claim {claim.id!r} is written twice", "claims/*.yaml", needs="one row per `id`", law=_LAW)
                seen.add(claim.id)
                out.append(claim)
        _CACHE = tuple(out)
    return _CACHE


def load() -> tuple:
    """`data.load_all`'s handle on this loader."""
    return claims()

"""`season.data.content` -- THE ONE LOADER of `offences.yaml`, `order_kinds.yaml` and `content_ids.yaml` (X1, X2).

It reads and validates. `queries/person_q.py::charge_offence` reads the offence rows (v17 CRT-1); no step reads the order or content-id rows yet (K08). A key outside the schema, an id met twice, a row whose id is not in its
file's `ids:`, an event kind nothing writes, a sentence the game cannot perform, a deed that is no verb and an order not sent to one person are refused by name.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

from . import files
from .rosters import load_yaml, require_member, roster
from .verbs import EVENT_KINDS, VERB_TABLE
from ..gaps import Forbidden, Unspecified

OFFENCES_YAML, ORDER_KINDS_YAML, CONTENT_IDS_YAML = files.OFFENCES_YAML, files.ORDER_KINDS_YAML, files.CONTENT_IDS_YAML
SENTENCES = ("custody", "ban")   # [JUSTIFIED: 13_content.md D1 -- the two sentences the game can perform today]
_LAW = "X1 -- the offence list, the order kinds and the agreed ids are closed shapes; a misspelt key is refused, never skipped"


@dataclass(frozen=True)
class Offence:
    id: str
    events: tuple
    civil: Optional[str]
    church: Optional[str]
    tag: Optional[str]


@dataclass(frozen=True)
class OrderKind:
    id: str
    deed: str
    args: tuple
    obeyed: str


def _keys(doc, allowed: tuple, where: str) -> dict:
    if not isinstance(doc, dict) or set(doc) - set(allowed):
        raise Forbidden(f"{where} is {doc!r}" if not isinstance(doc, dict) else f"{where} carries {sorted(map(str, set(doc) - set(allowed)))}",
                        where, needs="only " + ", ".join(allowed), law=_LAW)
    return doc


def _ids(value, where: str) -> tuple:
    if not isinstance(value, list) or not all(isinstance(i, str) and i for i in value) or len(set(value)) != len(value):
        raise Unspecified(f"{where} is {value!r}", where, needs="a list of distinct ids", law=_LAW)
    return tuple(value)


def _rows(doc, key: str, fields: tuple, where: str):
    """`(row, its place)` for each row of `doc[key]`, each with an id of `doc['ids']`, met once."""
    _keys(doc, ("ids", key), where)
    ids, rows, seen = _ids(doc.get("ids"), f"{where}: ids"), doc.get(key), set()
    if not isinstance(rows, list):
        raise Unspecified(f"{where}: `{key}:` is {rows!r}", where, needs=f"`{key}: []` or a list of rows", law=_LAW)
    for row in rows:
        _keys(row, fields, f"{where}: a row")
        rid = row.get("id")
        if not isinstance(rid, str) or rid not in ids or rid in seen:
            raise Unspecified(f"{where}: row id {rid!r} is " + ("written twice" if isinstance(rid, str) and rid in seen else "not in `ids:`"), where,
                              needs="one row per id of `ids:`", law=_LAW)
        seen.add(rid)
        yield row, f"{where} -- {rid}"


def parse_offences(doc) -> tuple:
    out = []
    for row, where in _rows(doc, "offences", ("id", "events", "civil", "church", "tag"), "offences.yaml"):
        events = _ids(row.get("events"), f"{where}: events")
        if not events:
            raise Unspecified(f"{where}: no event", where, needs="the event on record", law=_LAW)
        for kind in events:
            require_member(kind, EVENT_KINDS, f"{where}: event {kind!r} is written by nothing", where, _LAW, needs="an Event kind of verb_table.yaml or the loop")
        for side in ("civil", "church"):
            if row.get(side) is not None:
                require_member(row[side], SENTENCES, f"{where}: `{side}:` is {row[side]!r}", where, _LAW)
        out.append(Offence(row["id"], events, row.get("civil"), row.get("church"), row.get("tag")))
    return tuple(out)


def parse_order_kinds(doc) -> tuple:
    out = []
    for row, where in _rows(doc, "order_kinds", ("id", "deed", "args", "obeyed"), "order_kinds.yaml"):
        require_member(row.get("deed"), VERB_TABLE, f"{where}: `deed:` is {row.get('deed')!r}, no verb", where, _LAW, needs="a verb of verb_table.yaml")
        if not isinstance(row.get("obeyed"), str) or not row["obeyed"].strip():
            raise Unspecified(f"{where}: no `obeyed:`", where, needs="the fact that shows it obeyed", law=_LAW)
        args = _ids(row.get("args"), f"{where}: args")
        if args[:1] != ("person",):
            raise Unspecified(f"{where}: `args:` is {args!r}", where, needs="`person` first: an order is sent to one named person", law=_LAW)
        out.append(OrderKind(row["id"], row["deed"], args, row["obeyed"]))
    return tuple(out)


def parse_content_ids(doc) -> dict:
    """`{seats, places, occasions: (id, ...), cards: (id, ...)}`; an id is met once within its list, a card id once across the families."""
    where = "content_ids.yaml"
    _keys(doc, ("seats", "places", "cards", "occasions"), where)
    cards = doc.get("cards")
    _keys(cards, tuple(roster("card_families")), f"{where}: cards")
    out = {k: _ids(doc.get(k), f"{where}: {k}") for k in ("seats", "places", "occasions")}
    out["cards"] = _ids([c for family in cards.values() for c in family], f"{where}: cards")
    return out


_CACHE: dict = {}


def _cached(name: str, read):
    if name not in _CACHE:
        _CACHE[name] = read()
    return _CACHE[name]


def offences() -> tuple:
    return _cached("offences", lambda: parse_offences(load_yaml(OFFENCES_YAML.read_text(encoding="utf-8"))))


def order_kinds() -> tuple:
    return _cached("order_kinds", lambda: parse_order_kinds(load_yaml(ORDER_KINDS_YAML.read_text(encoding="utf-8"))))


def content_ids() -> dict:
    return _cached("content_ids", lambda: parse_content_ids(load_yaml(CONTENT_IDS_YAML.read_text(encoding="utf-8"))))


def load() -> tuple:
    """`data.load_all`'s handle on this loader."""
    return offences(), order_kinds(), content_ids()

"""`season.state.world` -- THE STORE, AND THE GATE ON IT.

`World`, the read-only tenure concatenation `_TenureView`, the per-entity digest `_entity_digest`
that `World.content_hash` folds, and `MATRIX_REFUSAL_LAW`. Importers name this module directly
(`from ..state.world import World`; ED-IN-0203).

⚠ `MATRIX_REFUSAL_LAW` TRAVELS WITH ITS READER, NOT WITH THE MATRIX. It is a table and it looks
like data, and `data/matrix.py`'s own docstring records the adjudication: it goes with
`World.write`, its only reader. What makes it not-data is what it holds: a cell's `("no")` here
carries the NAME OF THE LAW REFUSING (`S3-L4`, `S24`, `S9.3`, `S20`, `S30`), so that the gate can
log a refusal as *the design saying no* rather than as bookkeeping. The matrix says which cells are
closed; this says on whose authority.

⚠ THE READ/WRITE ASYMMETRY GUARD IS IN THIS MODULE AND MUST STAY WHOLE. `CLAUDE.md` §0.1 point 1's
worked hazard is exactly `_TenureView` + `World.tenures` + `add_tenure` + `_rehome`: the store moved
onto `Person`, and a getter that returned a plain `list(...)` would have let all nine
`w.add_tenure(...)` sites go on appending to a throwaway, silently, with every test still green.
The four are un-splittable for that reason, and they are all here.

⚠ THIS MODULE IMPORTS `state.carriers` AND NOTHING ABOVE IT. The store knows the things it holds;
the things do not know the store. `queries`, `decision` and `loop` are later steps and none of them
may be imported here -- `World` is declared FIRST (S45.1) precisely so that everything reading the
world can be written after it.
"""

from __future__ import annotations

import copy as _copymod
import hashlib
import struct
from contextlib import contextmanager
from dataclasses import dataclass as _dataclass, fields as _dc_fields
from enum import Enum
from itertools import chain as _chain, compress as _compress, count as _count, repeat as _repeat
from operator import attrgetter as _attrgetter, is_ as _is, is_not as _is_not, ne as _ne
from typing import Any, Callable, NamedTuple, Optional

from ..data.fixtures import DEFAULT_FIXTURES, Fixtures
from ..data.matrix import Step, WriteClass, matrix_row, partition_lookup
from ..data.requires import UNKNOWN, Observation
from ..data.verbs import EVENT_KINDS
from ..data.rosters import (
    FACTION_BY_PROP, TITHE_PROP,
    COVERT_KINDS, ESTATE_OBJECT_KINDS, HOLD_OBJECT_KINDS, HOLD_SUBJECT_KINDS, RUNG_KINDS, TENURE_KINDS, ladder_stamp)
from ..gaps import Forbidden, InstrumentDefect, NoProducer, ShapeGap, Unowned, Unspecified
from ..trace_log import TRACE
from .attribution import actor_of, anchor_of, cover_at_logging
from .carriers import (
    Act, Asked, Claim, Event, Letter, Office, Person, Proposition, Question, Receipt, Record, Rung, Said, Scene, Site, StateChange, Tenure, Term, Underway,
)
from .ids import H
from .acts import ActStore
from .containment import RESIDE_KIND, TOWN_KIND, ancestry, descendants, home_map, home_of, town_of
from . import gate as _gate
from .gate import (
    EDGE, ENTITY, STAGED, TENURE_WRITE_CLASSES, Change, Gate, NoToken, Subject, Token, no_op,
    not_yours, refuse_unauthored)
from .log import EventLog

# Where S30's matrix says "no", the refusal belongs to the LAW THE CELL ENFORCES, not to the
# matrix's bookkeeping rule. These are the cells whose "no" is a named law refusing.
MATRIX_REFUSAL_LAW: dict[tuple[tuple[str, str], Step], tuple[str, str]] = {
    (("Person", "stance"), Step.MATTER): (
        "S3-L4",
        "L4 / S25 -- NO SOCIAL QUANTITY MOVES AT MATTER. 'The world may silt a harbour; IT MAY "
        "NOT SOUR A TOWN'S MOOD.' This is the design refusing, not the design failing to say"),
    (("Person", "stance"), Step.CALENDAR): (
        "S24", "S24 -- CALENDAR DECIDES NOTHING; it fires occasions"),
    (("Person", "stance"), Step.WITNESS): (
        "S9.3",
        "S9.3 -- WITNESS NEVER TOUCHES A BELIEF. If evidence can move a conviction the moral "
        "layer has become a second epistemic layer and T2 is gone"),
    (("Rung", "yield"), Step.RESOLVE): (
        "S30", "S30 -- `yield` is written at MATTER ONLY; it is the matrix's one single-cell row"),
    (("Person", "claim_ledger"), Step.RESOLVE): (
        "S20", "S20 -- `witness` is THE ONLY MINTER of a root token, and it runs at WITNESS"),
}

# EACH ROW STATES ITS OWN LAW. The table is keyed on `(kind, field)`, and a field gets L4/S25 and
# S9.3 only from its own row -- never by riding on a neighbour's (`(Person, convictions)` becoming a
# PASS that way is the defect keying on the pair prevents); an unlisted cell falls through to the
# generic "ANY UNMARKED CELL" branch and logs as bookkeeping, which `write()`'s comment on the
# matrix-refusal branch exists to prevent.
# roster-exempt: MECHANISM. The rows listed so each gets
# its own entry. Which rows these are is derivable from the matrix (`social: true`, Person);
# the list is a loop over a fix, not a definition.
# (`beliefs` and `axis_count` have no row: a write to either refuses as RETIRED through `matrix_row`.
# `conviction` is listed: a religious affiliation is a belief.)
for _pk_field in ("pursuits", "scar", "conviction"):
    MATRIX_REFUSAL_LAW[(("Person", _pk_field), Step.MATTER)] = (
        "S3-L4",
        "L4 / S25 -- NO SOCIAL QUANTITY MOVES AT MATTER. 'The world may silt a harbour; IT MAY "
        "NOT SOUR A TOWN'S MOOD.' This is the design refusing, not the design failing to say")
    MATRIX_REFUSAL_LAW[(("Person", _pk_field), Step.CALENDAR)] = (
        "S24", "S24 -- CALENDAR DECIDES NOTHING; it fires occasions")
    MATRIX_REFUSAL_LAW[(("Person", _pk_field), Step.WITNESS)] = (
        "S9.3",
        "S9.3 -- WITNESS NEVER TOUCHES A BELIEF. If evidence can move a conviction the moral "
        "layer has become a second epistemic layer and T2 is gone")




class _TenureView(list):
    """`World.tenures` -- a READ-ONLY concatenation over the owners (S15.1).

    ⚠ IT RAISES ON EVERY MUTATOR, and that is the whole reason it is a class rather than a plain
    `list(...)`. `CLAUDE.md` §0.1 point 1 names this exact hazard: *"when a getter starts computing
    from a new source while setters still write the old one, EVERY WRITER SILENTLY BECOMES A
    NO-OP."* Moving the store onto `Person` did precisely that to nine `w.add_tenure(...)`
    sites. Returning a plain list would have let all nine keep running, keep appending to a
    throwaway, and keep passing -- the Tenure would simply never exist. Every one of them now
    fails at the call, and the fix is `w.add_tenure(t)`, which routes by subject."""

    # roster-exempt: MECHANISM. These are PYTHON'S mutator method names, not a game definition
    # — rosters.yaml's own test is "would changing this change the GAME, or change how the code
    # works?", and editing this list changes only which call raises. It is also not a set anyone
    # may edit: it is fixed by the language. The guard flagging it is the guard working; a
    # declared exemption is the answer, and a name-based whitelist would not be (G2).
    _MUTATORS = ("append", "extend", "insert", "remove", "pop", "clear", "sort", "reverse",
                 "__setitem__", "__delitem__", "__iadd__", "__imul__")

    def _refuse(self, *_a, **_k):
        # `InstrumentDefect`, NOT `Forbidden`: this is a call-site bug, not a law of the design,
        # and filing it as a GAP is what put three false holes in the count. See the class.
        raise InstrumentDefect(
            "w.tenures is a READ-ONLY VIEW over the subjects that own the Tenures (S15.1). "
            "Use w.add_tenure(t) -- it routes by subject to the owner. Mutating the "
            "concatenation would write to a temporary and silently lose the Tenure.")


for _n in _TenureView._MUTATORS:
    setattr(_TenureView, _n, _TenureView._refuse)


def _written_fields(t: Tenure, copy: bool) -> tuple:
    """The eight fields a write can change on a Tenure, in `Tenure`'s constructor order after `id`
    -- so `Tenure(t.id, *fields)` rebuilds it. `copy=True` deep-copies the payload (see
    `World._tenure_snapshot`); comparison needs no copy, because `==` on a dict is by value.

    ⚠ `term` IS THE EIGHTH, AND OMITTING IT HERE WOULD BE THE
    WHOLE FEATURE'S BYPASS: a renewal writes nothing but `term`, so a snapshot blind to it reports
    no change, F3 judges nothing, and F9 refuses the renewal as a no-op -- or, through a closure,
    admits an unjudged clock-wind on another person's edge. `Term` is frozen, so it needs no copy:
    a renewal replaces the object, and the snapshot still holds the old one."""
    p = t.payload
    if copy and p is not None:
        p = _copymod.deepcopy(p)
    return (t.subject, t.object, t.kind, t.since, t.until, t.degree, p, t.term)


# `_written_fields`' order, as one C call. A fixed pair with it: `Tenure(t.id, *fields)` rebuilds.
_WRITTEN_NAMES = tuple(f.name for f in _dc_fields(Tenure))[1:]   # every field after `id`, in constructor order
_WRITTEN = _attrgetter(*_WRITTEN_NAMES)
_PAY = _WRITTEN_NAMES.index("payload")       # where `payload` sits in a fields tuple
_PAYLOAD_OF = _attrgetter("payload")
_VERSION_OF = _attrgetter("_v")              # `Tenure._v`: how many attribute sets it has had


def _snapshot_fields(t: Tenure) -> tuple:
    """`_written_fields(t, copy=True)`, taking the C-level read when there is no payload to copy."""
    return _written_fields(t, copy=True) if t.payload is not None else _WRITTEN(t)


class _TenureSnap:
    """What `World._tenure_snapshot` returns and `_tenure_changes` takes: the store's Tenures in walk
    order (`ts`, shared and never mutated), each one's eight fields as they stood (`fs`, a copy of the
    world's shadow), each one's version then (`vers`), which of them hold a payload (`pidx`), and the
    shadow it was cut from (`origin`, so the diff can bring the shadow up to date). Iterating it yields
    `(tenure, fields)` pairs, the shape the snapshot always had."""

    def __init__(self, ts, fs, vers, pidx, origin=None):
        self.ts, self.fs, self.vers, self.pidx, self.origin = ts, fs, vers, pidx, origin

    def __iter__(self):
        return zip(self.ts, self.fs)

    def __len__(self):
        return len(self.ts)


def _payload_holders(ts) -> tuple:
    """The indices of the Tenures in `ts` whose payload is not None."""
    return tuple(_compress(_count(), map(_is_not, map(_PAYLOAD_OF, ts), _repeat(None))))


def rung_kind_ascends(child_kind: str, parent_kind: str) -> bool:
    """THE §10 LADDER RULE, ONCE, ON KINDS: may a rung of `child_kind` be contained in one of
    `parent_kind`? Strictly above on `rung_kinds` (an ORDERED roster, `person` first) -- strict
    ascent, not adjacency, so a hearth under a settlement is lawful and a duchy under a hearth is not.

    `World.contain_ascends` reads it, and `found` must ask the rule of a Rung that does not exist yet -- `contain_ascends` answers
    `True` for an id it cannot resolve (its own docstring: *"Non-rungs pass"*), so asking it before
    the new Rung is stored would admit anything and let `add_tenure` raise inside RESOLVE. One owner,
    three readers: `add_tenure` raises on it, `_eff_move` and `_eff_found` decline on it."""
    order = list(RUNG_KINDS)
    return order.index(parent_kind) > order.index(child_kind)


# -- GO-07: THE CANONICAL ENCODING THE CONTENT HASH FOLDS -------------------------------------------
# The port compares worlds by `World.content_hash`, and a digest over Python's `repr()` and f-string
# formatting could be reproduced only by emulating CPython. So the hash folds THIS encoding instead:
# one ASCII tag byte per value, then its payload. Every encoding is self-delimiting, so a run of them
# parses back exactly one way, and nothing in it is Python's formatting of a value.
#
#   N              None
#   T / F          True / False
#   U              `data.requires.UNKNOWN`, the third truth value (neither None nor False): ANY instance
#                  of its class, so a deep-copied world encodes as the original does
#   i<dec>;        an int: base-10 ASCII digits, a leading `-` when negative
#   s<len>:<utf8>  a str (a `SeatId` too -- a str subclass carrying the same string); <len> is the
#                  UTF-8 byte count in base-10 ASCII
#   f<hex16>       a float: its IEEE-754 binary64 bit pattern, big-endian, 16 lowercase hex digits
#                  (`struct.pack('>d', x).hex()`). NEVER `repr(float)`.
#   e<enc>         an Enum member: the encoding of its `.value`
#   t<n>:<enc>...  a tuple of n items, each encoded, in order
#   l<n>:<enc>...  a list of n items, each encoded, in order
#   m<n>:...       a mapping of n entries, each <enc key><enc value>, sorted by the encoded key's bytes
#   M<n>:...       the same entries in INSERTION order: written by a snapshot (`encode`) and never by the hash
#   u<n>:... / z<n>:...  a set / a frozenset of n items, sorted by the encoded item's bytes
#   o<enc class name><n>:...  an object: n <enc field name><enc value> pairs. A dataclass's fields in
#                  DECLARATION order (`dataclasses.fields`); a named tuple's in `_fields` order; an
#                  object declaring `_DECLARED` (`Rung`, which is not a dataclass): those fields
#                  sorted by name.
#
# Every count and length is base-10 ASCII. A value of any other type RAISES `TypeError`: at
# `content_hash`, which every season's end calls, and at `state_of`'s read of an `entity` subject
# (either reading) in `World.write` -- AFTER `apply()` when the write itself introduced the value; a
# closure write is not read by `state_of`. A type with no rule here has no portable encoding, and
# guessing one would be a second, silent format.
#
# THREE ORDERS, and a port must implement each: `content_hash` sorts collection KEYS and Tenure ids by
# the raw `str` (code point); a mapping's entries and a set's items sort by their ENCODED bytes, so
# `s10:` precedes `s1:` and `s3:p_b` precedes `s5:p_aaa`; a `_DECLARED` object's fields sort by raw
# name. Dataclass fields are never sorted. A class is encoded by its bare `__name__`, an Enum member
# by its value alone. `t`/`l` and `u`/`z` follow the stored Python type, which the oracle's writers
# fix per site (`_grant_remit`'s `remit_acts` is a tuple, an addressee list a list). Nested mapping
# key order is not state. EVERY declared field folds, `repr=False` and `compare=False` ones included,
# save a field a class names in `_UNWRITTEN_EMPTY` while it is empty (`Person.remembered`), which is left out of the field count too.
# A float is its bits as stored: a NaN
# has no canonical form here and `-0.0` differs from `0.0`, as under `repr`; neither was seen when the
# encoder was spied over four worlds at GO-07 (a one-off reading, not kept).
_UNKNOWN_TYPE = type(UNKNOWN)
_OBJECT_HEADS: dict = {}


def _str_bytes(s: str) -> bytes:
    b = s.encode("utf-8")
    return b"s%d:%b" % (len(b), b)


def _object_head(cls: type, omit=None) -> tuple:
    """A dataclass's encoding prefix and its fields in declaration order, encoded once per class and per set of fields left out."""
    head = _OBJECT_HEADS.get((cls, omit))
    if head is None:
        names = tuple(f.name for f in _dc_fields(cls) if not f.metadata.get("unhashed") and (not omit or f.name not in omit))
        head = _OBJECT_HEADS[(cls, omit)] = (
            b"o" + _str_bytes(cls.__name__) + b"%d:" % len(names),
            tuple((n, _str_bytes(n)) for n in names))
    return head


def _encode_object(v: Any, names: Any, out: bytearray, ordered: bool) -> None:
    """`v` as an `o` object over `names` (a named tuple's `_fields`, a `_DECLARED` set sorted)."""
    out += b"o" + _str_bytes(type(v).__name__) + b"%d:" % len(names)
    for n in names:
        out += _str_bytes(n)
        _encode_into(getattr(v, n), out, ordered)


def _encode_into(v: Any, out: bytearray, ordered: bool = False) -> None:
    """Append `v`'s canonical encoding (the table above) to `out`. `ordered` (a snapshot's, never the hash's)
    writes a mapping as `M`, in insertion order, where the hash writes `m`, sorted: the game sums floats
    in a mapping's iteration order, so a world that keeps its mappings' order is the one that runs on."""
    t = type(v)
    if t is str:
        out += _str_bytes(v)
    elif v is None:
        out += b"N"
    elif t is int:
        out += b"i%d;" % v
    elif t is list or t is tuple:
        out += (b"l%d:" if t is list else b"t%d:") % len(v)
        for x in v:
            _encode_into(x, out, ordered)
    elif t is bool:
        out += b"T" if v else b"F"
    elif hasattr(t, "__dataclass_fields__"):
        omit = getattr(t, "_UNWRITTEN_EMPTY", None)
        prefix, names = _object_head(t, omit and tuple(n for n in omit if not getattr(v, n)))
        out += prefix
        for n, nb in names:
            out += nb
            _encode_into(getattr(v, n), out, ordered)
    elif t is float:
        out += b"f" + struct.pack(">d", v).hex().encode("ascii")
    elif isinstance(v, dict):
        if ordered:
            out += b"M%d:" % len(v)
            for k, x in v.items():
                _encode_into(k, out, True)
                _encode_into(x, out, True)
        else:
            out += b"m%d:" % len(v)
            for kb, vb in sorted((canonical(k), canonical(x)) for k, x in v.items()):
                out += kb
                out += vb
    elif t is _UNKNOWN_TYPE:
        out += b"U"
    elif isinstance(v, Enum):
        out += b"e"
        _encode_into(v.value, out, ordered)
    # A subclass of a hot type above (a `SeatId`, an int or float subclass) encodes as its base: one
    # encoding per type, so the delegation reads the exact-type branch and no wire line is repeated.
    elif isinstance(v, str):
        out += _str_bytes(v)
    elif isinstance(v, int):
        _encode_into(int(v), out, ordered)
    elif isinstance(v, float):
        _encode_into(float(v), out, ordered)
    elif isinstance(v, tuple) and hasattr(t, "_fields"):
        _encode_object(v, t._fields, out, ordered)
    elif isinstance(v, (list, tuple)):
        _encode_into(list(v) if isinstance(v, list) else tuple(v), out, ordered)
    elif isinstance(v, (set, frozenset)):
        out += (b"z%d:" if isinstance(v, frozenset) else b"u%d:") % len(v)
        for b in sorted(canonical(x, ordered) for x in v):
            out += b
    elif getattr(t, "_DECLARED", None) is not None:
        omit = getattr(t, "_UNWRITTEN_EMPTY", ())
        _encode_object(v, sorted(n for n in t._DECLARED if n not in omit or getattr(v, n)), out, ordered)
    else:
        raise TypeError(
            f"GO-07: no canonical encoding for a {t.__module__}.{t.__qualname__} ({v!r}); "
            f"`state/world.py`'s encoding table has no rule for this type")


def canonical(v: Any, ordered: bool = False) -> bytes:
    """`v`'s canonical, language-neutral encoding (the GO-07 table above `_OBJECT_HEADS`)."""
    out = bytearray()
    _encode_into(v, out, ordered)
    return bytes(out)


def _entity_digest(obj: Any) -> bytes:
    """`H-118`: ONE entity's own state, for `World.content_hash` and the gate's `state_of`.

    GO-07: it is the entity's canonical encoding (the table above). `Person`,
    `Site`, `Tenure` and the other carriers are `@dataclass`, encoded field by field in DECLARATION
    order, which is fixed by the class and not by insertion, so it is stable across two runs of the
    same seed (R4). `Rung` is not a dataclass (S10 -- it stores its fields via `object.__setattr__`
    behind a whitelist, `Rung._DECLARED`), so it is read off `_DECLARED`, sorted by field name, which
    makes the order structural rather than `Rung.__init__`'s insertion order. `dates` and `docket`
    hold PLAIN DICTS, encoded as mappings sorted by encoded key, so insertion order cannot reach the
    digest either (R4)."""
    return canonical(obj)


_FIELD_NAMES: dict = {}     # class -> (its declared field names, the reader of them all), made once (a class's fields do not move)


def _entity_values(item: Any) -> Any:
    """H-137: ONE entity's field values, SHALLOW: the value the entity holds now of each name, in the names' order, no value
    copied. The names are what `_entity_digest` encodes: a `Rung`'s `_DECLARED`, a dataclass's
    `fields`; a plain dict (`World.dates`' items) is its own mapping."""
    if type(item) is dict:
        return dict(item)
    cls = type(item)
    if cls not in _FIELD_NAMES:
        names = tuple(sorted(item._DECLARED)) if isinstance(item, Rung) else tuple(n for n, _ in _object_head(cls)[1])
        _FIELD_NAMES[cls] = names, _attrgetter(*names)
    return _FIELD_NAMES[cls][1](item)


def _values_of(items: Any) -> list:
    """`_entity_values` of each of `items`, a collection's, read in one go where all are of one class."""
    kinds = set(map(type, items))
    if len(kinds) == 1 and dict not in kinds:
        first = next(iter(items))
        _entity_values(first)                  # enters the class's getter
        return list(map(_FIELD_NAMES[type(first)][1], items))
    return list(map(_entity_values, items))


def _entity_moved(item: Any, was: Any) -> bool:
    """Does `item` hold something other than `was` (`_entity_values`' copy of it)? A value that
    cannot be hashed (a list, a dict, a set, a plain object: MUTABLE) is compared by `is`; any other
    by `==`. A mutable value mutated in place is the same object the copy holds, so it reads as unmoved:
    `effect_body_observed` says so."""
    if type(item) is dict:
        if item.keys() != was.keys():
            return True
        now, was = [item[k] for k in was], was.values()
    else:
        now = _entity_values(item)
    return not all(map(_is, now, was)) and any(n is not v and (type(v).__hash__ is None or n != v) for n, v in zip(now, was))


# -- B06.06: A SAVE IS A STATE SNAPSHOT ---------------------------------------------------------------
# `encode(w)` is ONE GO-07 encoding (the table above `_OBJECT_HEADS`; a float is its IEEE-754 bits, `_encode_into`'s
# own `f` rule, no second float format) of the tuple `("snapshot", ((name, value), ...))`, with one difference from
# what the hash folds: every mapping is written `M`, in INSERTION order, not `m`, sorted. The hash is blind to a
# mapping's order and the game is not (a float sum runs in iteration order, so two worlds of one hash can differ in
# the last bit of the next season; the round-trip control of `test_go07_canonical_digest.py` read exactly that).
# WHAT A SNAPSHOT HOLDS, in frame order:
#   the five named extras the digest omits   `world_seed`, `tick`, `acts` (the act store, in resolution
#                                            order), `fixtures` (`fixtures_digest`, a hex string), `scenario` (B34.21: the
#                                            name of the `SCENARIOS` row that built the world, or `None` for a world no
#                                            scenario built; `encode` writes what it is given and `decode` returns it as
#                                            written, looking nothing up: `state/` does not import the instrument package);
#   the hashed frames                        each of `World._STATE_COLLECTIONS` (a mapping), each of
#                                            `World._STATE_SEQUENCES` (a list);
#   what `content_hash` folds outside them   `unowned` (the Tenures no person owns: the person-owned ones ride
#                                            on `Person.tenures`) and `log` (every Event, its receipts and
#                                            observations);
#   unhashed facts the hash cannot rebuild   `covers_logged` (`{event id: cover id}`, as at each Event's
#                                            logging: a live read of the world, so decode must not re-read it) and
#                                            `subsistence_shortfall` (the last MATTER's `{pid: {kind: units short}}`,
#                                            read by the next barrier's `subsist_input` as `short_before`).
#   `scenes`                                 the Scene of each act somebody is still in the middle of (`Person.under_way`, v17
#                                            M.D1 and M.D8): it ends next season, and who did it then knows what they did it for
#                                            (`epistemic.py::_occasion_claim`). So does the Scene of each asking whose meeting
#                                            was put off (`World.booked`), which `approach.lapsed` cites. No other Scene is read after its season.
# NO GENERATOR STATE: a draw is a function of its key (A-30), so a loaded world continues with the draws the
# unbroken run would have made. NOT HELD, rebuilt or per-tick: the log's last-emission indexes (re-derived from
# the log), the gate's receipt serials (re-registered from the receipts the log holds), `draw`, `_departed`, `_kept_days`,
# `_staged`, the barrier cache and the tenure shadow (all empty at a season boundary),
# `manifest` (resolved by `boot`), `event_kinds` (the default roster), and the realm builder's census attributes
# (`_office_census`, `_goal_census` and the like: reported by the harness, read by no step of the loop).
# A `SeatId` decodes as the plain string it encodes as, and the constructors of `Office` and `Act` tag it again.
# An Enum has no decode rule (its class is not in the encoding); none is held.
_SNAPSHOT_TAG = "snapshot"
# Class name -> class, for the `o` objects a snapshot may hold; a class defined above this module (`epistemic.Seen`)
# enters it with `register_snapshot_type`, where it is defined.
_SNAPSHOT_TYPES: dict = {c.__name__: c for c in (Act, Asked, Claim, Event, Letter, Office, Person, Proposition, Receipt, Record, Rung,
                                                  Said, Scene, Site, StateChange, Tenure, Term, Underway, Observation, Question)}


class _SnapshotError(ValueError):
    """The bytes are not a snapshot this build reads (a grammar fault, a class or a field set it does not know)."""


@_dataclass(frozen=True)
class SnapshotRefused:
    """`decode`'s refusal, a VALUE and not a raise (the port loads saves, so `decode` is port-reached;
    `U5b_PC_residue.md` §4's application of `hol` §53). `reason` is `"fixtures_digest"` (the snapshot was written
    under other fixtures than the running build's: `expected` is the build's digest, `found` the snapshot's) or
    `"malformed"` (`found` says why; `expected` is empty); `harness.scenarios.resume` adds `"scenario"` (the snapshot names no
    registered row: `expected` lists the registered names, `found` is the name the snapshot holds)."""
    reason: str
    expected: str
    found: str


def digest128(b: bytes) -> str:
    """The blake2b-128 hex of `b`: the one width every digest of a canonical encoding reads (`World.content_hash`, the fixtures' digest, the offer digests, the pins)."""
    return hashlib.blake2b(b, digest_size=16).hexdigest()      # [JUSTIFIED: 16 bytes = the 128-bit digest the world's own `content_hash` reads]


def fixtures_digest(fixtures: Fixtures) -> str:
    """The blake2b-128 hex of the canonical encoding of every value `fixtures` holds (a swept value moves it)."""
    return digest128(canonical(fixtures._v))


def _scenes_still_read(w: World) -> list:
    """The `scenes` frame (its note, above), each Scene once: a whole host marches on one act."""
    acts = [p.under_way.act for _pid, p in sorted(w.persons.items()) if p.under_way is not None] + [a for bk in w.booked if (a := w.acts.get(bk["act"])) is not None]
    return list({sc.id: sc for a in acts if (sc := w.acts.scene(a.scene)) is not None}.values())


def encode(w: "World", scenario: "str | None" = None) -> bytes:
    """`w`'s snapshot: see the block above for what it holds. `scenario` is the name of the row that built `w`, which the world does not know."""
    frames = [("world_seed", w.world_seed), ("tick", w.tick), ("acts", list(w.acts)),
              ("fixtures", fixtures_digest(w.fixtures)), ("scenario", scenario), ("unowned", list(w._unowned)),
              ("log", list(w.log)), ("covers_logged", w._covers_logged),
              ("places_logged", w._places_logged), ("subsistence_shortfall", w._subsistence_shortfall),
              ("scenes", _scenes_still_read(w)), ("readings", list(w.readings))]
    frames += [(n, getattr(w, n)) for n in w._STATE_COLLECTIONS]
    frames += [(n, list(getattr(w, n))) for n in w._STATE_SEQUENCES]
    return canonical((_SNAPSHOT_TAG, tuple(frames)), ordered=True)


def register_snapshot_type(cls: type) -> type:
    """Enter `cls` in the table `decode` rebuilds `o` objects from. A module that owns a value class
    and already imports this one registers it where the class is defined, so this module names no
    class above it (`epistemic.Seen` is entered that way)."""
    _SNAPSHOT_TYPES[cls.__name__] = cls
    return cls


def _decode_count(b: bytes, i: int, end: bytes) -> tuple:
    j = b.index(end, i)
    return int(b[i:j]), j + 1


def _decode_object(name: str, fields: dict) -> Any:
    cls = _SNAPSHOT_TYPES.get(name)
    if cls is None:
        raise _SnapshotError(f"no class {name!r} in the snapshot's type table")
    declared = (set(cls._DECLARED) if getattr(cls, "_DECLARED", None) is not None
                else set(cls._fields) if hasattr(cls, "_fields") else {n for n, _ in _object_head(cls)[1]})
    if set(fields) | set(getattr(cls, "_UNWRITTEN_EMPTY", ())) != declared:
        raise _SnapshotError(f"{name} holds {sorted(declared)}, the snapshot {sorted(fields)}")
    if getattr(cls, "_DECLARED", None) is not None:                  # `Rung`: not a dataclass
        rest = dict(fields)
        return cls(rest.pop("id"), rest.pop("kind"), **rest)
    return cls(**fields)


def _decode_into(b: bytes, i: int) -> tuple:
    """The inverse of `_encode_into`: `(value, next position)` for the one value at `b[i:]`."""
    tag = b[i:i + 1]
    i += 1
    if tag == b"s":
        n, i = _decode_count(b, i, b":")
        return b[i:i + n].decode("utf-8"), i + n
    if tag == b"i":
        j = b.index(b";", i)
        return int(b[i:j]), j + 1
    if tag == b"N":
        return None, i
    if tag == b"T" or tag == b"F":
        return tag == b"T", i
    if tag == b"U":
        return UNKNOWN, i
    if tag == b"f":
        # [GROUNDED: a binary64 is 8 bytes = 16 hex digits, as `_encode_into` writes it]
        return struct.unpack(">d", bytes.fromhex(b[i:i + 16].decode("ascii")))[0], i + 16
    if tag in (b"t", b"l", b"u", b"z"):
        n, i = _decode_count(b, i, b":")
        items = []
        for _ in range(n):
            x, i = _decode_into(b, i)
            items.append(x)
        return ({b"t": tuple, b"l": list, b"u": set, b"z": frozenset}[tag](items)), i
    if tag == b"m" or tag == b"M":
        n, i = _decode_count(b, i, b":")
        out = {}
        for _ in range(n):
            k, i = _decode_into(b, i)
            out[k], i = _decode_into(b, i)
        return out, i
    if tag == b"o":
        name, i = _decode_into(b, i)
        n, i = _decode_count(b, i, b":")
        fields = {}
        for _ in range(n):
            k, i = _decode_into(b, i)
            fields[k], i = _decode_into(b, i)
        return _decode_object(name, fields), i
    raise _SnapshotError(f"tag {tag!r} at byte {i - 1} has no decode rule")


def _decoded(reading: tuple) -> tuple:
    """A `World.state_of` reading with each canonical field encoding (`bytes`) decoded to the value it
    encodes; the existence flag stands as it is. The receipt's `delta` holds THIS, not the bytes: the
    encoding table has no rule for `bytes`, so a bytes delta could neither be folded by `content_hash`
    nor written into a snapshot."""
    return tuple(_decode_into(x, 0)[0] if type(x) is bytes else x for x in reading)


def _delta(s: "Subject", before: Any, after: Any) -> Any:
    """B09.10: THE VALUE THE GATE SAW, for the receipt it mints: `(before, after)`, each `state_of`'s
    reading of `s` decoded (`_decoded`), when `s` names `fields`. `None` for a subject with no named
    attribute (a whole-entity digest, an `edge` -- the Tenure is its own record -- a `staged` cell)."""
    if s.ref[0] != ENTITY or s.ref[3] is None:
        return None
    return (_decoded(before), _decoded(after))


def _mode(s: "Subject", before: Any, after: Any) -> str:
    """B09.10: THE RECEIPT'S MODE, told honestly for a whole-entity digest subject: `create` when it was
    absent before the write, `delete` when it is absent after, else `set`. Every other subject is `set`."""
    if s.ref[0] == ENTITY and s.ref[3] is None:
        if before == (False,):
            return "create"
        if after == (False,):
            return "delete"
    return "set"


class Decoded(NamedTuple):
    """`decode`'s success: the rebuilt `world` and the `scenario` name the snapshot holds, as written (`None`: no scenario built the world)."""
    world: "World"
    scenario: "str | None"


def _snapshot_frames(data: bytes) -> dict:
    """The frames of `encode`'s bytes by name, or a raise (`decode`'s catch tells it as `malformed`): the one parse of the top frame."""
    top, end = _decode_into(data, 0)
    if end != len(data) or not (isinstance(top, tuple) and len(top) == 2 and top[0] == _SNAPSHOT_TAG):
        raise _SnapshotError("not one `snapshot` frame")
    return dict(top[1])


def snapshot_world_seed(data: bytes) -> "int | None":
    """The `world_seed` a snapshot holds, read off its frames and no world built, or `None` for bytes that are not one: what a reader that must pick the fixtures
    the world was built under (`harness/scenarios.py::resume`, `Fixtures` being held only as a digest) asks first."""
    try:
        seed = _snapshot_frames(data)["world_seed"]
    except (ShapeGap, ValueError, IndexError, KeyError, TypeError, AttributeError, struct.error, RecursionError):
        return None
    return seed if isinstance(seed, int) and not isinstance(seed, bool) else None


def decode(data: bytes, fixtures: Fixtures = DEFAULT_FIXTURES) -> "Decoded | SnapshotRefused":
    """Rebuild a `Decoded(world, scenario)` from `encode`'s bytes under `fixtures`, the running build's. The name is returned, never looked up. A snapshot written under
    other fixtures, or one this build cannot read, comes back as a `SnapshotRefused` VALUE: nothing is raised
    for it and no world is built. Reading is by class name: a class a snapshot holds outside `carriers`
    (`epistemic.Seen`) is known only once its module is imported, so a process decodes after loading the game."""
    try:
        frames = _snapshot_frames(data)
        want, found = fixtures_digest(fixtures), frames.get("fixtures")
        if found != want:
            return SnapshotRefused("fixtures_digest", want, str(found))
        name = frames["scenario"]
        if name is not None and not isinstance(name, str):
            raise _SnapshotError("the scenario is neither a name nor None")
        return Decoded(_world_from(frames, fixtures), name)
    except (ShapeGap, ValueError, IndexError, KeyError, TypeError, AttributeError, struct.error, RecursionError) as exc:
        return SnapshotRefused("malformed", "", f"{type(exc).__name__}: {exc}")


def _world_from(frames: dict, fixtures: Fixtures) -> "World":
    """`decode`'s second half: the world `frames` describe (the caller has read and checked them).

    A RESTORE, NOT A WRITE: it fills a fresh world's stores directly (`04` §C.2's gate is the one path for a write
    DURING a run, and it is bypassed here by design: the stores of a world no step has touched), then re-registers
    the receipts the log holds so the gate's serials continue from the last one. `04` is silent on a restore; this
    is the site that decides it (`layer-conformance` B4, third disposition)."""
    w = World(frames["world_seed"], fixtures)
    w.tick = frames["tick"]
    for n in World._STATE_COLLECTIONS:
        getattr(w, n).update(frames[n])
    for n in World._STATE_SEQUENCES:
        getattr(w, n)[:] = frames[n]
    w._unowned[:] = frames["unowned"]
    w.readings[:] = frames["readings"]
    w._tenure_version += 1
    for a in frames["acts"]:
        w.acts.append(a)
    for sc in frames["scenes"]:
        w.acts.add_scene(sc)
    # The gate re-registers the receipts the log holds, so the log's identity check passes and the next
    # receipt's serial follows the last one. One receipt sits in several Events and encodes once per Event;
    # a serial names ONE minted object, so the copies of a serial are folded back to the first decoded.
    minted = w.gate._minted
    for e in frames["log"]:
        for k, c in enumerate(e.changes):
            if isinstance(c, Receipt) and c.serial >= 0:
                e.changes[k] = minted.setdefault(c.serial, c)
                w.gate._serial = max(w.gate._serial, c.serial)
    for e in frames["log"]:
        w.log.append(e)
    # `_on_logged` just read each Event's cover off the world as it stands NOW; the snapshot holds the cover as
    # it stood at each logging, so it is put back and the last-emission maps are indexed again against it.
    w._covers_logged.clear()
    w._covers_logged.update(frames["covers_logged"])
    w._places_logged.clear()
    w._places_logged.update(frames["places_logged"])
    # B12b.40: the last barrier's record is loop input (`world_q.subsist_input`'s `short_before`), so it is held, as the cover is.
    w._subsistence_shortfall = dict(frames["subsistence_shortfall"])
    w._last_by_anchor.clear()
    w._last_by_subject.clear()
    w._last_by_place.clear()
    w._first_by_subject.clear()
    for e in frames["log"]:
        w._index_logged(e)
    return w


class World:
    def __init__(self, world_seed: int, fixtures: Fixtures = DEFAULT_FIXTURES,
                 event_kinds: frozenset = EVENT_KINDS):
        self.world_seed = world_seed
        self.tick = 0
        self.fixtures = fixtures
        self.persons: dict[str, Person] = {}
        self.rungs: dict[str, Rung] = {}
        self.offices: dict[str, Office] = {}
        self.sites: dict[str, Site] = {}
        self.records: dict[str, Record] = {}
        self.propositions: dict[str, Proposition] = {}
        # S15.1 -- the store is the SUBJECT'S. `_unowned` holds only the Tenures whose subject
        # is not a person (`contain : Rung -> Rung` is the bulk of them). See the `tenures` view.
        self._unowned: list[Tenure] = []
        # The store's VERSION: counts every change of which Tenures the store holds (`add_tenure`,
        # `remove_person`, `_rehome`, `_restore_tenures`). Underscore: derived, never folded into
        # `content_hash`. `tenure_extent` reads it.
        self._tenure_version = 0
        # The gate's shadow of the Tenure store (`_tenure_snapshot`). Underscore: derived, never folded into
        # `content_hash`.
        self._tshadow: Optional[_TenureSnap] = None
        # G1a. THE GATE, THE ACT STORE AND THE LOG ARE ONE UNIT (`04:1024` step 3) and are built
        # together because each is what makes the next checkable: the gate mints receipts, the
        # act store is what `causes[]` resolves against, and the log is where both are verified
        # at `append`. The log takes a THUNK for the act ids rather than the store itself -- the
        # set grows as RESOLVE folds, and a log holding a store could walk it.
        self.gate = Gate()
        self.acts = ActStore()
        # IN-56. THE LAST-EMISSION INDEX, a LOG INDEX and not an object-side one (`04` AX-4): it is
        # kept ON APPEND, because MATTER emits within its own step and reads its last emission in
        # that same step, so a barrier cache would be stale exactly where it is read. Two maps,
        # `(kind, anchor) -> id` and `(kind, a subject the Event's changes name) -> id`; the second is
        # `last_emission_of(..., written=True)`'s lookup (H-129's fix shape), and without it that
        # keyword would have to scan again. They live here, not in `state/log`, because `anchor_of`
        # needs the act store and the log may read nothing (`04` §A.2): the log calls `_on_logged`
        # on every append (a bound method, so a `deepcopy` of the World rebinds it to the copy).
        # Underscore, so `content_hash` never folds them (`test_h118`'s exclusion): derived from the
        # log, which the hash folds. Not pickled -- a World does not pickle (its `act_ids` thunk is a
        # lambda), so there is no load path to rebuild them on.
        # LIFETIME: D-34 and D-8 (`04:1052`, `04:1022`) govern a cache's lifetime -- driver-local,
        # dropped at the next barrier -- and this index is NOT a barrier cache, by design: CALENDAR
        # and MATTER read their own emissions within a step, which a cache dropped at the barrier
        # cannot serve. It persists across barriers and is kept correct by construction (the log is
        # append-only, the act store is append-only, and `_on_logged` fires only after `append`
        # commits) and by `test_in56`'s oracle against a log scan. Grade: CONVENTION.
        self._last_by_anchor: dict[tuple, str] = {}
        self._last_by_subject: dict[tuple, str] = {}
        # B11.63 (CP-T06-02): `(covert kind, the place its doer stood at when it was logged) -> id`, the latest -- `_last_by_anchor`'s
        # shape and its bound, one Event per kind per place -- read by `last_emission_of(..., at=True)`. NOT folded into
        # `content_hash` (underscore, as its siblings). The place is read ONCE, as the Event is logged, from the live `contain`
        # edge (`containment.home_of`), and kept by Event id in `_places_logged` as `_covers_logged` keeps the cover: a later move
        # of the doer cannot change where the deed was done, and a snapshot carries the place a restored world could not re-read.
        self._last_by_place: dict[tuple, str] = {}
        self._places_logged: dict[str, str] = {}
        # `{subject: the FIRST logged Event naming it}`, for `queries/world_q.py::_creating_act` (the act that made a Record): the same derived,
        # unhashed index of the log as the two above, written by the same `_index_logged`, so it replaces a forward scan of the whole log per call.
        self._first_by_subject: dict[str, Event] = {}
        # v9 IN-12 step 10: `{event id: cover id}` for every logged Event whose actor held a live cover
        # WHEN IT WAS LOGGED (`state/attribution.py::cover_at_logging`, written in `_on_logged` below),
        # which `anchor_of` reads for a logged Event -- so a logged Event's anchor cannot change after
        # it is logged (`_on_logged`'s own invariant), whatever later becomes of the cover. Underscore and NOT folded into
        # `content_hash`, which makes it unlike the `_last_by_*` maps: those are indexes of the log, this is
        # read off the world AS IT STOOD at the append (a dead man's edges, a destroyed Record), so the
        # hashed state alone cannot rebuild it. No path restores a World without it (`deepcopy` carries it;
        # nothing pickles or replays one), which is the whole of its standing.
        self._covers_logged: dict[str, str] = {}
        # The log is handed the derived roster (`data/verbs.py::EVENT_KINDS`) and refuses a kind outside it
        # (`04` §B.13 invariant 7); `state/log` imports no `data`. A test or probe that appends a kind no
        # column declares passes `event_kinds=EVENT_KINDS | {...}` here.
        self.log = EventLog(self.gate, event_kinds, lambda: self.acts.ids(), self._on_logged)
        self.dates: dict[str, dict] = {}
        #: THE SEASON STEP'S EVENTS NOT YET LOGGED, as lists: ENCOUNTER sets it, so that a fold can ask what has already been done today (`world_q.spoken_to`); empty otherwise, and no state.
        self._in_hand: tuple = ()
        #: THE DAY OF THE SEASON BEING FOLDED, lent by the driver (`SeasonDriver.day`) as the Events above are, so that a fold can say how long ago a thing was; no state.
        self.today: int = 0
        # B12c.10 (`IS-B3-SE-06`, `proposals/v12_B11_finding_what_is_hidden.md` (4)): THE RUNGS NOBODY HAS BEEN TOLD OF EXCEPT THEIR KEEPERS -- a rung id, authored content (the content item
        # fills it at build from a `hidden:` key; none is authored yet, so it is empty and every reader below is the control). A hidden place is a WITHHELD CLAIM, not a `Rung` field (`04`
        # bars a social aggregate there): this set only names which rung the channels withhold and which a `surveil` can find (`queries/world_q.py::is_hidden`). Authored once, never
        # written in play, so it is not game state and not in `_STATE_COLLECTIONS`.
        self.hidden_places: frozenset = frozenset()
        # B37p.03 (CP-T10-07, AM-F-02): WHAT EACH DEAD MAN LEFT, `{dead id: {"tick": t, "objects": (sorted ids)}}` -- the objects of his live `hold`s
        # whose class is in `rosters.yaml: estate_object_kinds`, recorded by `remove_person` before his own edges leave (they leave with him). A NEW OWNER:
        # no other store keeps which objects a dead man held. Written once per death and only where he held one, never cleared, never rewritten;
        # game state, so in `_STATE_COLLECTIONS` (a dict entry, `dates`' shape, so the entity snapshot reads it). Nothing is deposited by it.
        # 'Unclaimed' is read, not stored: an object is claimable while `world_q.hold_force(obj)` is `None`. Read by `state/gate.py::heir_of`.
        self.estates: dict[str, dict] = {}
        # THE CHRONICLE (ED-WR-0132): WHAT EVERY STATE OF THE LIST READ AT EACH SEASON'S CLOSE, and once before the first season, oldest first (`queries/states_q.py::season_reading`): a record of the
        # past, appended by `SeasonDriver.season` and never edited. Saved with the world; out of the content hash, because nothing in play reads it and a world with it is the same world.
        self.readings: list[dict] = []
        self.docket: list[dict] = []
        # v17 M.D3: THE MEETINGS TWO PEOPLE HAVE AGREED TO AND NOT YET HELD, in the order they were agreed: `{"act": the asking's id, "asker", "asked", "season", "day", "days", "at": the settlement, "acts"}`, and why he set out
        # (`"occasion"`, `"forgone"`, the asking Scene's own: the Scene store is not saved, and the meeting's acts are folded against them).
        # Written by RESOLVE, which carries out what was answered, and emptied by `loop/calendar.py::fall_due` on the day.
        self.booked: list[dict] = []
        # v17 M.D2: WHAT IS WRITTEN AND NOT YET ARRIVED (`state/carriers.py::Letter`), in the order it was sent. `loop/post.py` alone fills and empties it, at WITNESS.
        self.under_way: list = []
        self.manifest: dict[str, str] = {}      # S43 -- role -> provider, resolved AT BOOT
        self.step: Optional[Step] = None
        self.frozen = False
        self._barrier_cache: dict = {}
        self._ties_stood: Optional[tuple] = None      # how the ties stood when the cache was last dropped (`discard_caches`)
        self._in_parallel_map = False
        self.writes: list[tuple] = []
        # `W4`. The Events `write()` emitted during the current barrier, so a caller that needs an
        # ANTECEDENT can name the emission its own write just produced -- which is how a band
        # crossing's `causes[]` reaches the wear that crossed the floor.
        self._emitted_by_write: list[Event] = []
        # H-206. WHERE EACH REMOVED PERSON LAST STOOD, `{pid: (rung, tick)}`, written by
        # `remove_person` -- the one death cascade -- and read by `world_q.event_place`. It exists
        # because the cascade leaves NOTHING to read the place from: a Tenure is owned by its subject
        # (S15.1), so the dead man's own `contain` edge leaves `w.tenures` with him. Game state the
        # content hash does not fold: the only surviving copy of an ended `contain` edge's object,
        # because the dead man's own edges are deleted with him (the `tenures` view; against
        # 04_CODE_ARCHITECTURE.md:360's NEVER-deletion). Read only for an Event of the removal's own
        # tick, so everything it decides reaches the hashed log as `claim.deposited` that same tick.
        # Unhashed for that reason, not because it is derived (`test_h118`'s underscore exclusion).
        # v19 HOLY PLACES: `(season, town)` for each town whose faith a sermon moved this season (`effects_information._sermon`); saves fall at a season's end, so nothing is lost.
        self._faith_moved: set = set()
        self._departed: dict[str, tuple] = {}
        # v17 M.C: `{day: (where everyone stood, who held what and was knotted to whom)}` as that day ended (`{person: rung}`, `queries/cache.py::TenureIndex`), for the days of THIS season
        # on which anyone acted. WITNESS runs once a stretch, after people have moved on, and what happened on a day was seen by who stood there on it. Per-tick scratch, `_departed`'s
        # kind: the driver writes and clears it (`SeasonDriver.keep_day`), `places_on` and `keys_on` read it, nothing hashes it.
        self._kept_days: dict[int, tuple] = {}
        # v17 M.D8: `(person id, Underway)` of each work or watch that ended in this stretch: WITNESS runs at the stretch's end and must still read a watch kept on its third day
        # (`epistemic.py::_watches`). Per-stretch scratch, emptied by CALENDAR; not state, as `_kept_days` is not.
        self._ended: list[tuple] = []
        # The act ids of the watches whose last day is the one being folded: a fold still sees them. Reset at the head of each day (`loop/calendar.py::work_due`); scratch, as `_ended` is.
        self._last_watch: set = set()
        # WHO WAS SHORT OF FOOD IN THE LAST MATTER, `{pid: {kind: units short}}`: set by `loop/matter.py`'s
        # subsistence pass (overwritten at its end), read by `harness/populated.py::census`, by tests, by `world_q.uprooted` (is he hungry) and (B12b.40) by the NEXT
        # barrier's `world_q.subsist_input` as `short_before`, the crossing test. Not state: the content hash does not fold it; the snapshot holds it (`encode`'s `subsistence_shortfall` frame).
        self._subsistence_shortfall: dict[str, dict] = {}
        # G4 -- S27.3's SUM-THEN-CLAMP-ONCE ACCUMULATOR, `(record_kind, id, field) -> [(act id,
        # delta)]`. It lived as a local of `loop/resolve.py::resolve` and was fed off the success
        # EVENTS; it is a store now because an act's `work` WRITES to it, through the gate, and the
        # gate must be able to read it before and after (`Subject.staged`). RESOLVE-scoped: filled
        # by the fold's staging writes, drained by `resolve()`'s one write per cell at the end
        # (`take_staged`), so it is empty at every barrier -- which is why the content hash does not
        # fold it (and `test_h118`'s underscore exclusion is the right one, not an oversight).
        self._staged: dict[tuple, list] = {}
        # S33: "`purpose` must be unique per DRAW, not per operation, or two draws inside one
        # act collide." A per-TICK ordinal is unique within the tick AND identical across runs
        # of the same seed -- a global counter would be unique but NOT REPRODUCIBLE, which
        # destroys the replay contract, and a content hash collides when two draws are alike.
        self.draw = 0

    # -- S30.2: the write class is a PARAMETER of the store API, THE GATE APPLIES THE WRITE,
    # and `record_kind`/`fieldname` are REQUIRED so the L4 limb cannot be silenced by omission.
    # -- THE TENURE STORE, ROUTED BY SUBJECT (S15.1) -----------------------
    @property
    def tenures(self) -> "_TenureView":
        """Every live-or-dead Tenure, owner-first. Read-only -- see `_TenureView`.

        ⚠ A READ, AND ONLY A READ: the getter does not `_rehome()`, so a read of the aggregate is never
        a store mutation (DELIBERATE, a barrier that owns nothing, reads it through any `world_q` query).
        The repair runs at exactly one place, the MATTER barrier (see `_rehome`). Nothing is lost from
        THIS view by not rehoming here: an unhomed Tenure is still in `_unowned`, which is appended
        below, so the aggregate holds every Tenure either way -- only its position moves, and only
        for a Tenure whose subject was created after it, which no builder in the tree produces."""
        out: list[Tenure] = []
        for pid in sorted(self.persons):
            out.extend(self.persons[pid].tenures)
        out.extend(self._unowned)
        return _TenureView(out)

    def tenure_extent(self) -> tuple:
        """`(persons, version)` -- how many people the world holds and the store's VERSION, a counter
        every site that changes WHICH Tenures the store holds bumps (`add_tenure`, `remove_person`,
        `_rehome`, `_restore_tenures`: the four that append to or remove from a Tenure list). It
        stores nothing and reads no Tenure, and it is what the barrier's live-edge view
        (`state/containment.py::edges_of`) compares to know it is stale. Counts of the lists (people,
        unhomed, owned) could not say it: one Tenure removed and another added left every count as it was.

        ⚠ THE BOUND. A Tenure whose `subject`, `object`, `kind` or `id` is REWRITTEN IN PLACE stays in its list and bumps
        nothing, so the view keeps filing it under the old ones; likewise a list or the
        `persons` dict edited by hand rather than through the four (the person count still sees a person
        added or removed). `_restore_tenures` rewrites those two fields back, which is the same bound."""
        return (len(self.persons), self._tenure_version)

    @property
    def in_parallel_map(self) -> bool:
        """Whether a parallel map is running, inside which `cache_at_barrier` refuses to answer."""
        return self._in_parallel_map


    def contain_ascends(self, subject: str, object_: str) -> bool:
        """MAY `subject` BE CONTAINED IN `object_`? The §10 ladder, asked rather than raised.

        ⚠ ONE OWNER, TWO POLARITIES. Once `move` carries a real `to`, a person can name any rung
        their containment path reaches -- including a SIBLING, because `contain.path` asks for a
        shared ancestor and a sibling has one -- and the ladder would then refuse the write by
        RAISING, which kills the season. A person attempting a journey the world will not seat them
        in is not an instrument defect and not a design gap; it is a BLOCKED TRAVEL, which is the
        Event `move` already declares.

        So the question is asked here and answered twice: `add_tenure` raises on it, because a
        caller writing an illegal edge directly is a bug, and `_eff_move` declines on it, because a
        person is allowed to try. Two readings of one declaration -- the same shape `evaluate`
        gives a `requires` cell, and the reason neither site re-implements the ladder.

        Non-rungs pass: `add_tenure` never checked an edge whose ends are not both rungs (a
        `contain` onto a Record means something else), and narrowing that here would be a new
        rule wearing a refactor's clothes."""
        sub, obj = self.rungs.get(subject), self.rungs.get(object_)
        if sub is None or obj is None:
            return True
        return rung_kind_ascends(sub.kind, obj.kind)

    def add_tenure(self, t: Tenure) -> Tenure:
        """The ONE writer. Routes to `t.subject`'s own list, or to `_unowned` when the subject is
        not a person (`contain : Rung -> Rung` is most of those).

        ⚠ IT VALIDATES, so `rung_kinds` is a HIERARCHY and not a membership set. Jordan, 2026-09-02:
        *settlements are nested inside
        territories inside provinces inside duchies inside realm? I think that is required too, or
        is that unnecessary to nest these and instead just explicitly define scale?* The nesting is
        required and it is the thing the purview walk climbs (`state/gate.py::purview_reaches`/
        `descendants`) -- a scale label cannot be walked, so the two are not interchangeable. So every
        `contain` edge is direction-checked: a settlement containing a duchy is refused.

        ⚠ `Tenure.kind` IS CHECKED, which keeps `TENURE_KINDS` from being a write-only roster.
        `Tenure(..., "holds", ...)` -- the plural typo -- would otherwise be accepted, and `_eligible`
        tests `t.kind == "hold"`, so the office would be silently unheld by everybody. That is the same
        failure shape `Office.__post_init__` refuses for remit acts (§8: one rule, applied
        at every constructor rather than at one)."""
        if t.kind not in TENURE_KINDS:
            raise Unowned(
                f"tenure {t.id!r} has kind {t.kind!r}, which is not on the roster",
                "S15", needs=f"a kind from rosters.yaml: tenure_kinds {sorted(TENURE_KINDS)}",
                law=f"#353 §15 -- the Tenure kinds ({len(TENURE_KINDS)} on the roster, "
                    f"`rosters.yaml: tenure_kinds`) are a CLOSED set. An unrostered kind is "
                    f"not an error at write time and a silent never-match at read time")
        if t.kind == "hold":
            self._refuse_bad_hold(t)
            self._grant_remit(t)
        self._name_places(t)
        if t.kind == "contain" and not self.contain_ascends(t.subject, t.object):
            sub, obj = self.rungs[t.subject], self.rungs[t.object]
            raise Forbidden(
                f"`contain` from {sub.kind} {t.subject!r} to {obj.kind} {t.object!r} does "
                f"not go up the ladder", "S10",
                needs="a parent strictly above the child on `rung_kinds`",
                law="#353 §10 -- `contain : Rung -> Rung` is the containment LADDER. An "
                    "edge that does not ascend makes the purview walk (`state/gate.py::"
                    "purview_reaches`/`descendants`, since G3; `under_purview` before it, "
                    "deleted by `13d-i`) walk sideways or loop, and Jordan's governance "
                    "canon reads purview off that walk")
        (self.persons[t.subject].tenures if t.subject in self.persons else self._unowned).append(t)
        self._tenure_version += 1
        return t

    def class_of(self, entity_id: str) -> "str | None":
        """WHICH COLLECTION HOLDS THIS ID -- the one resolver, returning `None` for an id the
        world does not hold yet.

        ⚠ `None` IS "NOT YET", NOT "NOT A THING". A Tenure may be added before its subject exists
        (`_rehome` is the whole reason), so an unresolvable id is the ordering the store is built
        to tolerate and never a refusal. Every caller that turns a class into a verdict must
        decide what `None` means for IT; `_refuse_bad_hold` treats it as PERMITTED.

        The order is `_entity_stores`' and it IS LOAD-BEARING at one place: a `person`-kind rung
        carries its person's id (`harness/probes.py`, `boot/realm.py`: every person has a same-id
        rung), so that id is in `persons` and in `rungs`, and `Person` is answered first -- the
        answer `place_of`, `places_named`, `larders_in_purview` and the formation classes (v10 REM-24,
        B10-05) all rely on. Any other id in two collections returns the first, and the ambiguity is
        a defect in the id scheme rather than in this function."""
        for name, store in self._entity_stores():
            if entity_id in store:
                return name
        return None

    def _entity_stores(self) -> tuple:
        """`(class name, collection)` for every collection an id can resolve in, in `class_of`'s
        order. ONE list, read by `class_of` and by the F3 gate's existence-change observation
        (`write`'s `gone`), so *what counts as a thing that can cease to exist* cannot drift
        between the resolver and the cascade (§8)."""
        return (("Person", self.persons), ("Rung", self.rungs), ("Office", self.offices),
                ("Site", self.sites), ("Record", self.records),
                ("Proposition", self.propositions))

    # -- G3: WHAT A WRITE DID TO THE TENURE STORE ---------------------------------------------
    # `04 §C.2`'s F3 asks, per Tenure written, WHO wrote it. The write path this tree has cannot
    # say beforehand: an effect runs inside `apply()`, touches whatever it touches, and reports ids
    # afterwards -- and it runs inside whichever of its verb's `writes:` pairs comes FIRST, so the
    # declared pair is not where the Tenure changes (`kill / wound` closes its edges inside a
    # `(Person, body)` write; `establish` re-stamps grants inside `(Office, exists)`; `move` swaps
    # its legs inside `(Person, under_way)`). A check keyed on `record_kind == "Tenure"` would see
    # none of them. So the store is OBSERVED instead: a snapshot before `apply()`, a diff after, and
    # every changed Tenure put to `state/gate.py::tenure_write_basis` -- whatever pair it hid in.
    # ⚠ THE OBSERVATION STAYS UNDER A GATE-APPLIED `Change`, FOR TWO REASONS. (1) A `Change` names its subjects before it runs, but its
    # `apply` is still a closure, so an effect can still touch a Tenure it did not name -- and F3
    # must see EVERY Tenure written, named or not, or an unnamed edge write is the bypass. (2) G4
    # READS it: an `edge` subject has moved iff this diff lists it, so F9 and F3 share one
    # observation of the tenure store rather than taking two.
    # ⚠⚠ "EVERY TENURE WRITTEN" IS TRUE ONLY OF WHAT `apply` DOES, NOT OF THE EFFECT'S WHOLE
    # EXECUTION (`H-137`). The snapshot above is taken
    # inside `write()`, and an effect's own body runs BEFORE `write()` is ever called
    # (`loop/resolve.py::_apply_write`'s `change = eff(w, a, resolution)`) -- so a mutation an
    # effect made EAGERLY, before constructing and returning its `Change`, is already baked into
    # the snapshot itself and produces no diff at all. Every shipped effect defers its mutation
    # into `Change.apply`, which this observation does cover. CR-06: `effect_body_observed` (below)
    # takes this snapshot around the effect call too and refuses a Tenure an effect's own body
    # moved, and (H-137) an entity field it reassigned or an entity it added or removed; its
    # docstring states what an in-place mutation of a shared value escapes.
    def _tenure_walk(self) -> list:
        """Every Tenure in the store, owner-first: the order `_tenure_snapshot` reads them in."""
        cur = [t for p in self.persons.values() for t in p.tenures]
        cur.extend(self._unowned)
        return cur

    def _tenure_snapshot(self) -> _TenureSnap:
        """Every Tenure in the store, owner-first, with the eight fields a write can change.

        The payload is DEEP-copied: `_grant_remit(force=True)` re-stamps `payload["remit_acts"]`
        IN PLACE, so a reference would compare equal to itself after the write and the re-stamp
        -- `establish`'s write on another person's edge -- would be invisible.

        THE STORE IS NOT RE-READ FIELD BY FIELD ON EVERY WRITE: this and `_tenure_changes` would
        otherwise run over every Tenure twice per watched write, linear in the store and paid whether
        or not the write touched a Tenure. The world keeps a SHADOW (`_tshadow`): the
        walk, each Tenure's fields and each one's `Tenure._v`. A snapshot walks the store again (cheap:
        nothing is read from a Tenure but its version), takes the shadow when the same objects stand in
        the same order, and re-reads only the Tenures whose version moved since the shadow was cut and
        the payloads that no longer equal their copy. A store that is not the shadow's (a Tenure opened,
        removed or reordered, or no shadow yet) is read in full. What the shadow
        trusts is that every field set goes through `Tenure.__setattr__`; `discard_caches` checks that at
        each barrier against a full read."""
        cur = self._tenure_walk()
        sh = self._tshadow
        if sh is not None and len(sh.ts) == len(cur) and all(map(_is, cur, sh.ts)):
            vers = list(map(_VERSION_OF, cur))
            moved = set() if vers == sh.vers else {
                i for i, (a, b) in enumerate(zip(vers, sh.vers)) if a != b}
            moved.update(i for i in sh.pidx if cur[i].payload != sh.fs[i][_PAY])
            if moved:
                self._refresh_shadow(sh, cur, vers, moved)
        else:
            sh = self._tshadow = _TenureSnap(
                cur, [_snapshot_fields(t) for t in cur], list(map(_VERSION_OF, cur)),
                _payload_holders(cur))
        return _TenureSnap(sh.ts, list(sh.fs), list(sh.vers), sh.pidx, sh)

    @staticmethod
    def _refresh_shadow(sh: _TenureSnap, cur: list, vers: list, indices) -> None:
        """Re-read the Tenures at `indices` into the shadow, in place."""
        for i in indices:
            sh.fs[i] = _snapshot_fields(cur[i])
            sh.vers[i] = vers[i]
        sh.pidx = _payload_holders(cur)

    def _tenure_changes(self, snap: _TenureSnap) -> list:
        """`(t, was)` for every Tenure the write changed: `was` a DETACHED `Tenure` holding the
        fields as they stood, or `None` for one the write opened. Identity, not id strings: two
        Tenures may share an `id` (nothing refuses it), and a Tenure the write moved out of the
        store -- a dead person's, popped with them -- is still compared, because the snapshot
        holds the object.

        When the same objects stand in the snapshot's order (checked by identity, so a Tenure opened,
        removed or moved is never missed), only a Tenure whose version moved or whose payload no longer
        equals its copy can have changed, and those are compared field by field; the shadow is brought up
        to date with them. Any other shape of the store takes the identity-set walk,
        and the shadow is dropped to be read in full at the next snapshot."""
        cur = self._tenure_walk()
        sh = snap.origin
        if len(cur) == len(snap.ts) and all(map(_is, cur, snap.ts)):
            vers = list(map(_VERSION_OF, cur))
            moved = set() if vers == snap.vers else {
                i for i, (a, b) in enumerate(zip(vers, snap.vers)) if a != b}
            moved.update(i for i in snap.pidx if cur[i].payload != snap.fs[i][_PAY])
            out = [(cur[i], Tenure(cur[i].id, *snap.fs[i])) for i in sorted(moved)
                   if _written_fields(cur[i], copy=False) != snap.fs[i]]
            if moved and sh is not None and sh is self._tshadow:
                self._refresh_shadow(sh, cur, vers, moved)
            return out
        self._tshadow = None
        seen = {id(t) for t in snap.ts}
        out = []
        for t, f in snap:
            if _written_fields(t, copy=False) != f:
                out.append((t, Tenure(t.id, *f)))
        out.extend((t, None) for t in cur if id(t) not in seen)
        return out

    def _verify_tenure_shadow(self) -> None:
        """Raise `InstrumentDefect` if the shadow, brought up to date the way a snapshot does it, differs
        from a full read of the store: a Tenure field moved without `Tenure.__setattr__` seeing it
        (`__dict__`, `object.__setattr__`), the one thing the version cannot count. The shadow is the
        gate's evidence of what a write changed, so a store it cannot see is a gate that cannot see it;
        this makes that loud at the barrier instead of silent."""
        if self._tshadow is None:
            return
        snap = self._tenure_snapshot()
        full = [_snapshot_fields(t) for t in snap.ts]
        if snap.fs != full:
            bad = [t.id for t, a, b in zip(snap.ts, snap.fs, full) if a != b]
            raise InstrumentDefect(
                f"{len(bad)} Tenure(s) moved without `Tenure.__setattr__` counting it ({bad[:3]}): the "
                "gate's snapshot of the Tenure store is stale, so a write to them would go unjudged")

    def _restore_tenures(self, changes: list) -> None:
        """PUT THE TENURE STORE BACK: every changed Tenure's fields as they were, every opened one
        removed from whichever list holds it.

        ⚠ THE TENURE STORE ONLY, AND THAT IS STATED RATHER THAN IMPLIED. An effect that also wrote
        something else in the same `apply()` -- `establish`'s new office, `kill / wound`'s removed
        person -- keeps that write; undoing an arbitrary closure is not something the gate can do
        (`H-130` is this class): a `Change` names its subjects but its
        `apply` is a closure. What IS guaranteed: no Tenure write the gate refused -- for
        want of a basis (`NotYours`) OR because the write moved nothing it named (`NoOpReceipt`)
        -- survives the refusal."""
        self._tenure_version += 1
        for t, was in changes:
            if was is None:
                owner = self.persons.get(t.subject)
                for lst in ((owner.tenures,) if owner is not None else ()) + (self._unowned,):
                    lst[:] = [x for x in lst if x is not t]
            else:
                (t.subject, t.object, t.kind, t.since, t.until, t.degree, t.payload, t.term) = \
                    _written_fields(was, copy=False)

    def _entity_snapshot(self) -> dict:
        """H-137: `collection -> (members, values)` for each of `_STATE_COLLECTIONS`: `members` the
        collection's own `id -> item` mapping COPIED (its order, so a restore keeps it), `values`
        `id -> _entity_values(item)`. SHALLOW: no field value is copied."""
        return {name: (dict(coll), dict(zip(coll, _values_of(coll.values()))))
                for name in self._STATE_COLLECTIONS
                for coll in (getattr(self, name),)}

    def _entity_changes(self, snap: dict) -> list:
        """`(collection, id)` for every entity the snapshot saw that now holds other values, was added
        or was removed, in `_STATE_COLLECTIONS` order and, within one, the snapshot's then the added."""
        out = []
        for name, (members, values) in snap.items():
            coll = getattr(self, name)
            if len(coll) == len(members) and all(map(_is, coll, members)) and all(map(_is, coll.values(), members.values())) and not any(type(v) is dict for v in members.values()) \
                    and all(map(_is, _chain.from_iterable(_values_of(members.values())), _chain.from_iterable(values.values()))):
                continue                # the same entities, each holding the very objects it held
            out.extend((name, k) for k, item in members.items()
                       if coll.get(k) is not item or _entity_moved(item, values[k]))
            out.extend((name, k) for k in coll if k not in members)
        return out

    def _restore_entities(self, snap: dict, changes: list) -> None:
        """PUT THE ENTITIES BACK: each collection with a membership change takes its snapshot members
        in the snapshot's order; each entity named in `changes` gets its fields back one by one
        (`object.__setattr__`: a `Rung` and a frozen `Proposition` refuse a plain set)."""
        for name in {n for n, _k in changes}:
            members = snap[name][0]
            coll = getattr(self, name)
            if list(coll) != list(members) or any(coll[k] is not v for k, v in members.items()):
                coll.clear()
                coll.update(members)
        for name, k in changes:
            if k in snap[name][1]:
                item, was = snap[name][0][k], snap[name][1][k]
                if type(item) is dict:
                    item.clear()
                    item.update(was)
                else:
                    for f, v in zip(_FIELD_NAMES[type(item)][0], was):
                        object.__setattr__(item, f, v)

    def effect_body_observed(self, build, actor: Optional[str], via: Optional[str],
                             record_kind: str, fieldname: str) -> Any:
        """CR-06 / `H-137`: call `build()` -- an effect function, which returns its `Change` -- and
        refuse what its OWN BODY moved before returning: a Tenure, or a field of an entity in any of
        `_STATE_COLLECTIONS` (an entity added or removed too). The store and the entities are put back
        (`_restore_tenures`, `_restore_entities`) and `not_yours` raised with the reason, the pair
        `write()` uses for a write the gate refuses; `loop/resolve.py::_fold` emits it as the row's
        refusal. The choreography lives here, in `state/`, so that the undo of a store write is not
        made by `loop/` reaching into this class's private members (`04 §A.1`, AX-4: one write path,
        `state/` + the gate).

        ⚠ THE BOUND OF THE ENTITY ARM, as the tenure arm's is stated. The snapshot is SHALLOW: each
        entity's field values, none copied. A field the body REASSIGNS is seen (a value that cannot be
        hashed -- list, dict, set, a plain object -- by `is`; any other by `==`), and so is an entity
        added or removed. A mutable value MUTATED IN PLACE (`stores["grain"] = 9`, `scar[axis] += 1`,
        `ledger.append(...)`) is the same object the copy holds and reads as unmoved: seen only where
        the body also reassigned it. The restore puts back the values the snapshot held, so an in-place
        mutation it did not see stays; the gate's own `state_of` digest, taken inside `write()`,
        covers what `Change.apply` does to a named subject, not what the body did before. A `Tenure`
        is the tenure arm's, not this one's: `Person.tenures` is a list and an owner's list mutated in
        place reads as unmoved here. A body that moves something and then RAISES is not restored (the
        raise aborts the act, as any effect's does). `write()` takes its own snapshot after this call
        returns and is kept apart on purpose: handing this one to it would put a caller-supplied
        snapshot into F3's own observation of the store. Anything the body moves is refused, lawful or
        not: an effect body is not a write (no class or step check, no trace line, no receipt)."""
        snap = self._tenure_snapshot()
        ents = self._entity_snapshot()
        out = build()
        moved = self._entity_changes(ents)
        if moved:
            self._restore_entities(ents, moved)
        eager = self._tenure_changes(snap)
        if eager:
            self._restore_tenures(eager)
        if moved or eager:
            raise not_yours(eager, actor, via, record_kind, fieldname,
                            why=("moved an entity field in the effect's own body, before it "
                                 "returned its Change (H-137)") if moved else
                                ("moved Tenures in the effect's own body, before it returned its "
                                 "Change (CR-06, H-137)"))
        return out

    # -- G4: WHAT A SUBJECT READS, BEFORE AND AFTER A WRITE ------------------------------------
    def state_of(self, s: Subject) -> Any:
        """`04 §C.2`'s `get()` for ONE declared subject -- the value the gate compares either side
        of `apply()`. `state/gate.py`'s G4 block says why each shape reads what it reads.

        An `entity` is `(False,)` when absent and `(True, <digest>)` when present, so a creation
        and a deletion both move it. The digest is `_entity_digest` -- the encoding `content_hash`
        folds for that entity -- unless the subject names `fields`, when it is those attributes'
        canonical encodings: a snapshot, never a reference, because an in-place mutation
        (`scar[axis] = ...`, `payload["remit_acts"] = ...`) would otherwise compare equal to itself.
        A `staged` cell is the NET delta staged on it. An `edge` is not read here -- see `write`.

        GO-07: BOTH readings are the one canonical encoding, so a write that only re-orders a mapping
        (an entity's, or a named attribute's) reads as unmoved and F9 refuses it as a no-op -- the
        reading `before == after` has on a dict, where `repr` saw key order. It also keeps `1`, `True`
        and `1.0` apart, as `repr` did.

        ⚠ A STORE THAT IS NOT A STATE COLLECTION IS A CALLER BUG, AND IT RAISES. Read as "absent"
        it would compare `(False,)` to `(False,)` and every write naming it would be refused as a
        no-op for a typo -- a refusal that says the design declined when the effect misspelt."""
        tag = s.ref[0]
        if tag == ENTITY:
            _, store, eid, fields = s.ref
            if store not in self._STATE_COLLECTIONS:
                raise InstrumentDefect(
                    f"subject {eid!r} names store {store!r}, which is not one of World's state "
                    f"collections {list(self._STATE_COLLECTIONS)}")
            obj = getattr(self, store).get(eid)
            if obj is None:
                return (False,)
            if fields is None:
                return (True, _entity_digest(obj))
            return (True,) + tuple(canonical(getattr(obj, f)) for f in fields)
        if tag == STAGED:
            return sum(d for _, d in self._staged.get(s.ref[1], ()))
        raise InstrumentDefect(f"`state_of` has no reader for a {tag!r} subject ({s.id!r}); an "
                               f"`edge` is judged from the tenure observation in `write`")

    def stage(self, key: tuple, act_id: str, delta: int) -> None:
        """`S27.3`: STAGE ONE ACT'S DELTA on a cell, to be summed with every other act's and
        applied ONCE, clamped, by `resolve()` at the end of the fold (`take_staged`).

        ⚠ AN ALTER BY ZERO STAGES NOTHING, and that is the store's property rather than the
        effect's decision: adding zero to a sum is not a write. The gate sees the staged total
        unmoved and refuses the act as a no-op (`NoOpReceipt`), which is how `work` with no delta
        -- `H-94`'s worked case -- stops emitting `site.worked`. The act id is kept beside the delta
        because the accumulator's own write is judged per SUBJECT, and when it moves nothing every
        act that staged on that subject is refused with it."""
        if delta:
            self._staged.setdefault(key, []).append((act_id, delta))

    def take_staged(self) -> list:
        """Every staged cell and its `(act id, delta)` contributions, in staging order -- and the
        accumulator EMPTIED, so a cell is applied once and nothing staged survives its RESOLVE."""
        out = list(self._staged.items())
        self._staged = {}
        return out

    def _name_places(self, t: Tenure) -> None:
        """ED-IN-0606: writes `Tenure.places`: for a `reside`, the rungs above the house up to its town; for a `hold`, the rung held, or the one a title or ladder post governs (`Tenure.post`), and the towns
        beneath it. A post that only sits in a place has none."""
        at = t.object if t.object in self.rungs else t.seat_rung if t.kind == "hold" and t.post is not None else None
        if at is None or t.kind not in (RESIDE_KIND, "hold"):
            return
        if t.kind == "hold":
            places = [at, *(r for r in descendants(self, at) if r in self.rungs and self.rungs[r].kind == TOWN_KIND)]
        else:
            above, town = ancestry(self, at), town_of(self, at)
            places = above[1:above.index(town) + 1] if town is not None else []
        if places:
            t.payload = {**(t.payload or {}), "places": tuple(places)}

    def _grant_remit(self, t: Tenure, force: bool = False, acts: Optional[tuple] = None) -> bool:
        """`H-71` arm 2, THE WRITE HALF: seating a holder writes the office's remit acts into the
        `hold` Tenure's `payload`, so the grant rides on the thing the holder owns.

        RETURNS WHETHER IT WROTE THE PAYLOAD. `add_tenure` ignores it; `_eff_establish` reports
        exactly the Tenures it returns True for, so `tenure.payload_set` is earned by a real write.

        ⚠ IT IS HERE AND NOT IN `_eff_confer`, AND THAT PLACEMENT IS THE WHOLE FIX. `confer`'s
        effect is one of MANY mint paths -- `corpus_run.build_at`, `probes.edge`,
        `boot/realm.py` and the fixtures all open `hold` Tenures directly at world build.
        Writing the grant in the effect alone would leave every world-built holder ungranted and the
        eligibility branch would admit nobody in the corpus. This method sits in `add_tenure`,
        which its own docstring calls *"The ONE writer"* and which cites §8 for exactly this
        reason: *"one rule, applied at every constructor rather than at one"*. Every mint path gets
        the grant, `confer`'s included, and a path added later gets it without knowing it exists.

        ⚠ SNAPSHOT, NOT MIRROR, and the consequence is stated rather than discovered. The payload
        is the grant AS AT SEATING. Mutating `w.offices[x].remit_acts` afterwards does NOT reach a
        sitting holder -- `test_h71_the_grant_is_a_snapshot_not_a_mirror` pins it. That is arm 2's
        own semantics and not an oversight: the GRANT is what the holder has, and an office whose
        remit changes does so by an act. `_eligible` reads `t.granted_acts` too, the same
        snapshot this method writes, so the resolver's reading and the person's reading agree
        (`H-71`).

        ⚠ `force=True` IS HOW THE ACT REACHES SITTING HOLDERS, AND IT IS HERE SO THE KEY HAS ONE
        WRITER. The act that changes a remit is `establish`, and its effect
        re-stamps every live `hold` on the office it wrote, in the same act -- so a hand-mutation
        still reaches nobody (snapshot's property) while an act reaches every sitting holder
        (mirror's observable), and `choose` still receives no `World`. It also reaches a `hold`
        opened on an office id BEFORE the office existed, which the trace below records and which
        nothing but that act revisits. Without the flag the call below is a `setdefault` and leaves an existing grant
        untouched; a caller that wrote `payload["remit_acts"]` itself to get round that would be a
        second writer of a key `Tenure.granted_acts` says lives once (`CLAUDE.md` §8). With it, an
        EQUAL grant is still left alone, so a re-stamp that changes nothing reports nothing.

        ⚠ IT REACHES NO `World` FROM THE READ SIDE. `AX-2` is untouched and `choose`'s signature
        does not move, which is the property that made arm 2 preferable to arm 3's third
        `Sensation` scalar (S18.2 rules that type to exactly two).

        Leaves a payload another writer already set alone, and writes nothing for a `hold` whose
        object is not an office (`hold` also takes Rung, Record and Proposition per `holonic §15`).
        """
        off = self.offices.get(t.object)
        if off is None:
            # ⚠ TRACED, NOT SILENT. A `hold` may be added BEFORE its
            # Office exists -- an ordering `class_of` and `_rehome` explicitly tolerate -- and a
            # bare `return` left that holder permanently remit-ineligible with no error and no
            # tell. It is still not an error here (the object may legitimately be a Rung, Record
            # or Proposition per `holonic §15`), so the honest form is a note that names the one
            # case that IS a defect: an id the world does not hold yet.
            if self.class_of(t.object) is None:
                TRACE.note(f"`hold` {t.id!r} opened on {t.object!r}, which the world does not "
                           f"hold yet -- no remit granted until an `establish` founds it")
            return False
        # B21.69: `acts` is the grant a PARTIAL REVOCATION leaves the holder (`revoke`'s `keeps`), written through the one writer of the key; it
        # is read as given, never widened by the office's own remit, and is meaningful with `force` only (an existing grant is left alone without it).
        grant = tuple(off.remit_acts) if acts is None else tuple(acts)
        # `H-160` limit 1 / `H-158`: THE GRANT ALSO SAYS WHERE THE SEAT'S TREASURY IS -- the seat's
        # rung, read person-side by `Tenure.seat_rung` (its one reader of the key), so a holder paying
        # through his seat can name the rung he pays out of without a `World`. Written with the acts,
        # as one grant: the same snapshot, the same `force` re-stamp. ⚠ the Tenure's encoding folds into
        # `World.content_hash`, so this key alone moves the digest of every world holding a seat -- a
        # declared, structural hash move, the `Office.establishment` deletion's shape.
        stamp = {"remit_acts": grant, "seat_rung": off.rung}
        # CR-32 (B21c.01): AND THE SEAT'S POST, where it is a title or a rank-ladder post (`rosters.ladder_stamp`; nothing while `offices.yaml: ladders:` is
        # empty, so a world without ladders carries the two keys above and no third), read person-side by `Tenure.post` -- same snapshot, same re-stamp.
        post = ladder_stamp(off.post)
        if post is not None:
            stamp["post"] = post
        # ⚠ KEY-SCOPED, NOT WHOLE-FIELD. A whole-field `if t.payload is not None: return` would make
        # the grant FIRST-WRITER-WINS on a public constructor field: `Tenure(..., "hold", 0, payload={"note": "x"})` produced a
        # seated holder whose `granted_acts` was `()`, indistinguishable from an office that grants
        # nothing. The payload is a dict of independent keys, so only the grant's two keys are this
        # method's to own; a payload already carrying `remit_acts` is left alone, both keys, unless
        # `force`.
        if t.payload is None:
            t.payload = dict(stamp)
            return True
        if not isinstance(t.payload, dict):
            return False
        if "remit_acts" in t.payload and (
                not force or (t.granted_acts, t.seat_rung, t.post) == (grant, off.rung, post)):
            return False
        if post is None:
            t.payload.pop("post", None)       # a re-stamp onto a post that is no longer a title or ladder post drops the stale key
        t.payload.update(stamp)
        return True

    def _refuse_bad_hold(self, t: Tenure) -> None:
        """`holonic §15`'s own row for `hold`, enforced: *"`hold` | Person -> Office | Rung |
        Record | Proposition | 1 per object"*.

        ⚠ WITHOUT THIS A `hold` WHOSE SUBJECT IS NOT A PERSON (a faction's `hold` on a Rung) PASSES, so
        `in_holdings` -- *a `hold` whose object is a RUNG* -- is **false for every person over that
        rung**. A seat declaring `revocation: "holdings"` refused every revocation forever AND LOOKED
        EXACTLY LIKE A WORKING PRECONDITION, which is the shape `CLAUDE.md` §0.2 exists to catch:
        the branch executes, and it can never execute to True.

        ⚠ BOTH ROSTERS, AND NEITHER IS A LITERAL HERE. The domain and the codomain are
        `rosters.yaml: hold_subject_kinds` and `hold_object_kinds` -- Jordan, 2026-09-02:
        *definitions are not hardcoded* -- so widening `hold` to a new carrier is a data edit and
        an absent roster REFUSES rather than defaulting to a silent pass.

        ⚠ AN UNRESOLVABLE ID PASSES. See `class_of`: a Tenure added before its subject exists is
        the ordering `_rehome` repairs, not an error, and refusing it would refuse the store's own
        construction sequence."""
        sub, obj = self.class_of(t.subject), self.class_of(t.object)
        if sub is not None and sub not in HOLD_SUBJECT_KINDS:
            raise Forbidden(
                f"`hold` tenure {t.id!r} has subject {t.subject!r}, which is a {sub}",
                "S15",
                needs=f"a subject on rosters.yaml: hold_subject_kinds {sorted(HOLD_SUBJECT_KINDS)}",
                law="holonic §15 -- `hold` is a PERSON's edge. A faction holding a territory "
                    "makes `in_holdings` false for every person over that rung, so every "
                    "`revocation: \"holdings\"` basis refuses forever while looking satisfiable")
        if obj is not None and obj not in HOLD_OBJECT_KINDS:
            raise Forbidden(
                f"`hold` tenure {t.id!r} has object {t.object!r}, which is a {obj}",
                "S15",
                needs=f"an object on rosters.yaml: hold_object_kinds {sorted(HOLD_OBJECT_KINDS)}",
                law="holonic §15 -- `hold : Person -> Office | Rung | Record | Proposition`. A "
                    "`hold` on a Site is the class the table excludes and nothing refused")

    def seat_holds(self, who: str) -> list:
        """CP-T02-01: `who`'s live `hold` Tenures whose object is an OFFICE, in store order -- the seats
        his death empties. The one read both halves of a death share: `state/gate.py::death_subjects`
        names them before the write, and `remove_person` closes them and returns them."""
        # A Tenure is owned by its subject (S15.1), so his own list is the whole answer; `self.tenures` would
        # sort and concatenate EVERY person's edges per call (a death, a `succeed` precondition, its effect).
        # `_unowned` is appended for exactness with the aggregate: an unhomed edge of his is still his.
        own = self.persons[who].tenures if who in self.persons else ()
        return [t for t in (*own, *self._unowned)
                if t.kind == "hold" and t.subject == who and t.live and t.object in self.offices]

    def remove_person(self, who: str) -> list:
        """THE ONE DEATH CASCADE: every live edge naming this person closes, then they are gone.

        CP-T02-01: IT RETURNS THE SEAT `hold`s IT CLOSED (`seat_holds`, read before the closures), not
        `[who]`. The death writes name these holds as earning subjects
        (`state/gate.py::death_subjects`), so the seats the death empties are on its receipts.

        ⚠⚠ ONE CASCADE, THREE CALLERS, AND A SECOND COPY IS HOW THEY WOULD DRIFT: `_eff_kill` (`fight`)
        at RESOLVE, MATTER's body that reaches 0 from an empty larder (`loop/matter.py`), and
        `_eff_march`'s `total`-casualty-model arm (`H-152`). `(Person, body)` is licensed at **both**
        steps by the write matrix (`[MAT, RES]`, `social: false`, emitting `body.changed` and
        `person.died`). Three sites closing tenures by hand is the shape §8 is about: *the rule
        lives once*.

        ⚠ `self.tenures`, NOT `p.tenures`. A Tenure is owned by its SUBJECT (§15.1), so scanning the
        dead person's own list cannot see an edge ANOTHER person owns that names them as its OBJECT (a
        live `tie` from `p_low` to `p_mid` would survive `p_mid`'s death and DANGLE). §15.3 is explicit
        that the tenure ends THROUGH the death.

        ⚠ IT MUTATES AND RETURNS THE SEAT `hold`s IT CLOSED (v10 CP-T02-01; not ids); IT DOES NOT CALL `write`. Every caller is
        already inside a gated write when it reaches here — `_eff_kill` and `_eff_march` through
        their own `Change`'s `apply`, which the gate calls (G4; neither effect reads the return
        value, the gate reads the victim instead), MATTER through its own `w.write(..., change=Change(death_subjects(...), ...))` — and
        a nested write would be a write inside a write.

        ⚠⚠ THE CHECK BELOW IS MECHANICAL: it reads `self.gate.is_open` (`state/gate.py::Gate`), true for
        exactly the span `World.write` holds a window open around `apply()`/`change.apply()`
        (`.opening()` before the `try`, an unconditional `.close()` in the single `finally`, whatever
        the exit) -- "already inside a gated write" made CHECKABLE instead of trusted, one more property
        AX-4 (`04:115`, "one write path") holds through `World.write` + the gate's own state rather than
        through caller discipline. It is not a second, nested `world.write(...)` call -- that would check a
        (kind, field) pair this function does not itself declare and would re-open a window already open --
        it is a REFUSAL of a future caller reaching this function with no write open at all. Every call
        site in the tree (`_eff_kill`, `_eff_march`, `loop/matter.py`, and the two `harness/probes.py` /
        `test_season_shape.py` falsifiers that wrap it in `w.write(...)`) satisfies it.

        ⚠ THE CHECK IS "SOME WRITE OPEN", NOT "THE RIGHT WRITE OPEN" (`hole_register.yaml` H-131):
        `is_open` cannot see WHICH `(record_kind, fieldname)` is open, only that one is. Not a live
        gap (every real caller opens one of three pairs).

        ⚠ G3: AND THAT IS WHAT MAKES THE CASCADE ATTRIBUTABLE. The gate's F3 clause admits an edge
        closed by a non-owner -- or by no actor at all, at MATTER -- only as `destroy's cascade`:
        the edge names an id THE SAME WRITE removed. `write` observes the removal (the id is in a
        collection before `apply()` and absent after), so the closures below and the `pop` below
        must stay in one `apply()`. Split them across two writes and every closure is refused."""
        if not self.gate.is_open:
            raise InstrumentDefect(
                f"World.remove_person({who!r}) was called with no gate write open. AX-4 (`04:115`, "
                "'one write path that applies the write and returns a receipt') requires every "
                "mutation to happen inside `World.write`'s window -- call this from inside an "
                "effect's `Change` (`_eff_kill`/`_eff_march`'s own pattern: return a `Change` whose "
                "`perform()` calls `w.remove_person(...)`) or `world.write(..., change=Change("
                "death_subjects(...), lambda: w.remove_person(...)))` (`loop/matter.py`'s own pattern; a bare "
                "`apply=` closure writes the death but names no seat), never bare. This "
                "is a CALL-SITE BUG, exactly `NoToken`'s reasoning (`state/gate.py`): whoever called "
                "this was never handed an open write to mutate inside of.")
        seats = self.seat_holds(who)
        # B37p.03: HIS ESTATE, read before the closures below (his own edges leave `tenures` with him), written once, beside `_departed`.
        estate = sorted({t.object for t in self.tenures if t.subject == who and t.kind == "hold" and t.live and not t.kept
                         and self.class_of(t.object) in ESTATE_OBJECT_KINDS})
        # v19 AFTERMATH: AND WHOM HE WAS BOUND TO (the seat or man he was sworn to, his ties and knots), which leave with him the same way; and the one wrong he held most.
        bound = sorted({t.object for t in self.tenures if t.subject == who and t.kind in ("oblige", "tie", "knot") and t.live})
        quarrel = None if _gate.quarrel_reader is None else _gate.quarrel_reader(self.persons[who], self.fixtures, self.tick, self.persons)
        if quarrel is not None:
            heir = _gate.quarrel_heir_of(self, who, quarrel[0], tuple(o for o in estate if o in self.offices))
            quarrel = None if heir is None else (heir, quarrel[1])
        ties = tuple((t.kind, t.object, t.since, t.until, t.id) for t in self.persons[who].tenures      # v19 WAR AND PEACE: and whose they were, season by season (`world_q.house_then`; `_sides` by the edge's id)
                     if t.kind == "commit" and (t.object in FACTION_BY_PROP or t.object == TITHE_PROP) or t.kind == "hold" and (t.object in self.offices or t.object in self.rungs))
        if (estate or bound or quarrel or ties) and who not in self.estates:        # AFTERMATH: recorded for the ties or the quarrel alone, too
            self.estates[who] = {"tick": self.tick, "objects": tuple(estate), "bound": tuple(bound), "quarrel": quarrel, "ties": ties}
        for t in list(self.tenures):
            if (t.subject == who or t.object == who) and t.live:
                if t.kind == "contain" and t.subject == who:
                    self._departed[who] = (t.object, self.tick, self.persons[who].is_cohort)        # H-206: where he stood; B11F1.11: and whether he was a cohort
                t.until = self.tick
        self.persons.pop(who, None)
        self._tenure_version += 1                  # his edges left `tenures` with him
        # ⚠⚠ THE PERSON'S OWN `person`-KIND RUNG DIES WITH THEM, and leaving it behind would be a
        # LATENT ID-SCHEME DEFECT that only a death could reach. `class_of`'s own docstring names
        # the hazard -- *"no id is currently in two of these. If one ever is, this returns the
        # first and the ambiguity is a defect in the id scheme"* -- and a person-kind rung is
        # exactly that case: `persons` is scanned first, so the id reads `Person` while they live
        # and silently becomes `Rung` the moment they do not.
        #
        # A rung left standing keeps the dead referenceable: `confer` seats an office on a corpse
        # (`_refuse_bad_hold` -- *"`hold` tenure has subject 'p_c', which is a Rung"*), and a later act
        # names one as an adversary (`PARTY-GAP` -- *"claimant not a person"*). Both are the same fact:
        # THE DEAD STAYED REFERENCEABLE. A
        # rung is what `questions_for` walks, so as long as the node stood, the world went on
        # offering the man as something to confer on and someone to fight.
        #
        # ⚠ THE KIND IS CHECKED, NOT ASSUMED. Only a `person`-kind rung IS the person; a hearth
        # or a realm that happens to share an id would be a different defect and this must not
        # quietly delete it. §15.3 is the law -- the edges end THROUGH the death -- and the node
        # the edges hung from is not a thirteenth edge to close, it is the person.
        _node = self.rungs.get(who)
        if _node is not None and _node.kind == "person":
            self.rungs.pop(who, None)
        return seats

    def places_on(self, e) -> Optional[dict]:
        """v17 M.C: where everyone stood on the day of `e`, an Event of this season: the last day kept at or before it. `None`: no day was kept (another season's Event, one not logged yet,
        a hand-built one), and where people stand now is the answer. `world_q.event_place` and the co-presence channels ask it."""
        return self._kept_on(e)[0]

    def keys_on(self, e) -> Any:
        """v17 M.C: who held what and who was knotted to whom on the day of `e`, as `places_on` answers where they stood, `None` in the same cases. The `document_key` and
        `witness_key` channels ask it."""
        return self._kept_on(e)[1]

    def roads_on(self, e) -> dict:
        """v17 M.D2: `{person: his journey}` for whoever was on a road on the day of `e`, as `places_on` answers where the rest stood; as they are now where no day was kept."""
        roads = self._kept_on(e)[3]
        return {p.id: p.under_way for p in self.persons.values() if p.under_way is not None and p.under_way.place is None} if roads is None else roads

    def _kept_on(self, e) -> tuple:
        """What the driver kept on the last day at or before `e`'s own; `None` four times where it kept none."""
        if not e.day or e.emitted_at != self.tick:
            return None, None, None, None
        return self._kept_at(e.day)

    def _kept_at(self, day: int) -> tuple:
        kept = self._kept_days.get(day)
        if kept is None:            # nobody acted on that day: as the last day before it left things
            kept = self._kept_days.get(max((d for d in self._kept_days if d < day), default=None), (None, None, None, None))
        return kept

    def places_at(self, day: int) -> dict:
        """v17 M.D2: where everyone stood on `day` of this season, as `places_on` reads it for an Event; as they stand now where no day was kept."""
        places = self._kept_at(day)[0 if day in self._kept_days else 2]         # who set out on the last day kept was there on it, and is not there after it
        return home_map(self) if places is None else places

    def days_from(self, day: int) -> tuple:
        """`day`, and each later day of this season something was folded on."""
        return (day, *sorted(d for d in self._kept_days if d > day))

    def _departed_at(self, who: str, tick: int):
        """`_departed`'s record for `who` -- `(rung, tick, was_a_cohort)` -- only where `remove_person` took him out at `tick` and he is gone (the one guard of both readers)."""
        at = self._departed.get(who)
        return at if at is not None and at[1] == tick and who not in self.persons else None

    def departed_from(self, who: str, tick: int) -> Optional[str]:
        """The rung `who` stood in when `remove_person` took him out at `tick`, else `None` -- a
        person still here, or one who left at another tick, has no answer. The reader of
        `_departed` (H-206); `world_q.event_place` is its caller."""
        at = self._departed_at(who, tick)
        return at[0] if at is not None else None

    def departed_cohort(self, who: str, tick: int) -> bool:
        """B11F1.11: whether `who`, taken out by `remove_person` at `tick`, was a cohort (`Person.is_cohort`, read before the pop); `False` for anyone else. The reader `loop/witness.py` asks of a death."""
        at = self._departed_at(who, tick)
        return bool(at is not None and at[2])

    def _rehome(self) -> None:
        """A Tenure added BEFORE its subject existed landed in `_unowned`; move it now.

        Without this, ordering decides ownership: a fixture that appends the Tenure and then
        creates the Person leaves `p.tenures` empty while `w.tenures` still shows it -- so
        `person_side_eligible` would read zero seats for a duke the world agrees is a duke (`budget` read zero offices
        for him until B43.01 deleted its tenure read). That is a
        read/write asymmetry of exactly the shape §0.1 point 1 describes, and it would be
        invisible because both surfaces are individually correct.

        ⚠ ONE CALLER TODAY, THE MATTER BARRIER (`loop/matter.py`) -- NOT A STRUCTURAL GUARANTEE.
        DELIBERATE -- which `04 §A.2` says *"owns nothing ... token: none"* -- must not mutate the
        tenure store, so the repair runs at MATTER and not in the `tenures` getter or at the head of
        DELIBERATE. No step between MATTER and any DELIBERATE lap can create a Person (checked by
        grepping every `Person(` construction in the tree -- `harness/` only), so a Tenure homed at
        MATTER stays homed for the whole map; MATTER holding a token is not what makes this true,
        `_rehome` itself is not a gate write and is not token-checked (below). WHAT IS ACTUALLY GUARDED: `test_g2_token.py`'s DELIBERATE
        falsifier catches a call restored to DELIBERATE or to the `tenures` getter. It does NOT
        catch a new call added to RESOLVE, WITNESS or CENSUS -- there is no scan for that, only
        this docstring's word that the disposition is "here, once a season, and nowhere else." A
        future caller elsewhere would need its own review, not an automatic red.
        ⚠ IT IS STILL NOT A GATE WRITE, and that is stated rather than left to be found: it moves
        an already-admitted Tenure between two Python lists and changes none of its fields, so it
        has no `(kind, field)` row to be checked against.
        `test_g2_token.py::test_g2_deliberate_mutates_no_store_by_any_route` is the falsifier --
        restore either old call and it goes red on a planted unhomed Tenure."""
        if not self._unowned:
            return
        keep = []
        for t in self._unowned:
            (self.persons[t.subject].tenures if t.subject in self.persons else keep).append(t)
        self._unowned = keep
        self._tenure_version += 1

    def _refuse_undeclared_kind(self, thing, wclass, sname, record_kind, fieldname,
                                emits, declared) -> None:
        """A kind no Part D row declares is a FABRICATED kind, and the `emits:` column is the only
        thing that may name one.

        ⚠ ONE RULE, ONE MESSAGE, for the must-name-a-kind path and this one alike, so a test
        matching one message matches both (§8)."""
        if emits is None or emits in declared:
            return
        TRACE.write(thing, wclass.value, sname, False)
        raise Forbidden(
            f"({record_kind}, {fieldname}) tried to emit {emits!r}, which Part D does not "
            f"declare for it: {list(declared)}", "D22",
            needs=f"one of {list(declared)}",
            law="a kind no row declares is a FABRICATED kind, and the `emits:` column is the "
                "only thing that may name one")

    def write(self, thing: str, token: Token, apply: Optional[Callable[[], Any]],
              record_kind: str, fieldname: str, driver: str,
              caused_person_exists: Optional[str] = None,
              emits: Optional[str] = None,
              causes: Optional[list[str]] = None,
              subject: Optional[str] = None,
              actor: Optional[str] = None,
              via: Optional[str] = None,
              change: Optional[Change] = None,
              matured_term: Optional[str] = None,
              observed: tuple = (),
              spec: Any = None,
              stopped: frozenset = frozenset(), taken: frozenset = frozenset()) -> Any:
        """`G4`. A WRITE IS HANDED EITHER A CLOSURE (`apply`) OR A `Change` (`change`), NEVER BOTH.

        A `Change` is the fold's: the subjects an effect writes, named before it runs, and the
        write. The gate reads every subject, applies the write, reads them again -- `04 §C.2`'s
        *"before = get(); store._set(); after = get()"* -- and then, in this order: F3 (below) is
        asked of every Tenure the write touched, named or not, and refuses with the store put
        back; if NO named subject moved, the observed Tenure changes are put back too and it
        raises `NoOpReceipt` (F9); otherwise it MINTS one receipt per subject that moved, for no
        other, and returns `[(subject, receipt), ...]`. The fold mints nothing (`state/gate.py`'s
        header). The order is not a detail: authority first, so an unlawful edge write is refused
        as `NotYours` and put back rather than excused as a no-op that left it standing.

        A closure is every other writer's -- MATTER's clocks, CALENDAR, WITNESS's deposits, the
        probes, and the fold's check-only pairs after its first. It is applied unjudged, and its return
        value is returned. ⚠ THAT IS A BOUND, NOT AN OVERSIGHT: `04 §C.2`
        puts the no-op check on EVERY write, and the closure path does not apply it. A MATTER write that
        moves nothing would still trace as written and still emit its declared kind; the one live instance, `dwelling` wearing at 0 (`rosters.yaml`), is CLOSED at B09.21
        (`H-135`): `loop/matter.py` does not write a Site whose wear is 0 or whose condition is already 0. The
        closure branch's F9 judgment REMAINS UNDONE, so a later MATTER writer that moves nothing would be
        fabricated again. MATTER has no refusal kind for a no-op to become.

        `G3`. `actor` AND `via` ARE WHO IS WRITING AND THROUGH WHICH SEAT -- `04 §C.2`'s
        `gate.write(token, kind, field, id, change, actor?, via?)`. Both default to `None`, which
        is an ACTORLESS write (MATTER's clocks, WITNESS's deposits): it may still close a Tenure
        through a death or a destruction the same write caused (`cascade`), and nothing else. The
        fold passes the act's `actor` and `via` (`loop/resolve.py::_apply_write`). What the gate
        does with them is F3 -- see the block around `apply()` below, and `state/gate.py`.

        `G2`. THE SECOND ARGUMENT IS A `Token`, NOT A `WriteClass`. `04:199` -- *"`Token :=
        (write_class, tick)` -- constructed by loop/driver and NOWHERE ELSE"* -- and `04 §C.2`'s
        *"`gate.write(token, ...)`"*. The token is checked FIRST, before the matrix row, so a
        caller holding no token is refused as `NoToken` whatever it was trying to write; its class
        then feeds the S30.2 check.

        ⚠ THE S30.2 CHECK HAS TWO INDEPENDENT SOURCES: the class comes from the token the DRIVER
        minted for the step, and the step name from `self.step`, so a driver that handed RESOLVE a
        MATTER token is refused here. (A class computed from a hardcoded step on the write side and
        the same step on the check side could never disagree with itself.)

        `W4`. THE GATE IS ALSO THE EMITTER, because `H-12` is `ruled` that way: *"MATTER emits
        an Event per write so crossings have an antecedent"*, default *"Part D's `emits:` column"*.

        A MATTER write on a row that declares an `emits:` kind MUST name one, and naming one the
        row does not declare is refused. That pairing is `D22` made mechanical: a MATTER write with
        a declared emission that emits nothing is the SILENT WRITE the design forbids, and an
        emission the matrix never declared is a fabricated kind. Both directions matter — §42.2's
        polarity rule is that absence maps to the verdict against the thing measured, so the
        absence of an emission has to be a refusal rather than a quiet success.

        Emission lives HERE rather than at each call site because §8's invariant is that every rule
        lives once: keyed on `(record_kind, fieldname)`, which is the same key the write class and
        the social partition are already read from, so a new MATTER write inherits its emission by
        existing rather than by remembering.

        `observed=` is WHAT THE WRITER READ TO REACH THIS WRITE: a tuple of
        `data/requires.py::Observation`, put on the Event this call emits, which is `Event.observed`'s
        own meaning (`W-B`). The fold fills that field from a Verdict. The one writer here is MATTER's
        larder pass, which records the shortfall a drained larder left (`loop/matter.py`).
        ⚠ IT RIDES ONLY ON AN EMISSION: observations passed with no `emits=` are refused rather than
        dropped, since a read no Event carries reaches no witness and would be lost silently.

        `spec=` (B12b.25, 25 G-06) IS WHAT THE WRITE WAS OF, carried on the receipt the gate mints at EVERY mint site below (`Receipt.spec`, which
        `Gate.mint` already took): the `yield` write passes its produced map and the band of the season's draw. A RECEIPT FIELD A READER MAY
        PRINT, NEVER BRANCH ON -- no reader in the loop reads it, and `content_hash` folds `(subject, mode, driver, field, delta)` of a change, not it.

        `stopped=` (B37.12) is the persons whose access draw this same encounter ended in a Failure, which the CALLER knows
        and the store cannot observe; it is handed to F3 (`refuse_unauthored`) for the `detention` basis alone. Empty by
        default, so every write that predates it is judged as before."""
        # G2. NO TOKEN, NO WRITE -- and nothing else is consulted first, so the refusal is
        # attributable. `isinstance` rather than duck-typing: a bare `WriteClass` has a `.value`
        # and would otherwise pass straight through to the class check, which is the pre-G2 call
        # shape this exists to refuse.
        if not isinstance(token, Token):
            raise NoToken(
                f"World.write({thing!r}, ...) was handed {type(token).__name__} {token!r}, not a "
                f"Token. 04:199 -- only `loop/driver.py::mint_token` constructs one, and a step "
                f"writes with the token the driver passed it. DELIBERATE is handed none.")
        if token.tick != self.tick:
            raise NoToken(
                f"World.write({thing!r}, ...) was handed a token minted at tick {token.tick}; the "
                f"world is at tick {self.tick}. A token is dropped at its barrier (04 §C.1) and a "
                f"kept one authorizes nothing a season later.")
        # ONE OR THE OTHER, AND A `Change` THAT IS NOT ONE IS REFUSED BY TYPE: an effect on the
        # retired contract (mutate, return ids) returns a list, and admitting it as a
        # closure would re-open the unjudged path. After the token
        # checks, so a write with no token is still refused for want of a token first (G2).
        if (apply is None) == (change is None):
            raise InstrumentDefect(
                f"World.write({thing!r}, ...) takes a closure OR a Change, exactly one; got "
                f"apply={'set' if apply is not None else 'None'}, "
                f"change={'set' if change is not None else 'None'}")
        if change is not None and not isinstance(change, Change):
            raise InstrumentDefect(
                f"World.write({thing!r}, ...) was handed {type(change).__name__} {change!r} as its "
                f"change. An effect returns a `state/gate.py::Change` -- the subjects it writes and "
                f"the write -- so the gate can read them before and after (G4); an effect still "
                f"mutating and returning ids is on the retired contract")
        # Checked after the token and the closure-or-Change checks, so those refusals stay
        # the first ones a malformed call meets (G2's attributability).
        if observed and emits is None:
            raise InstrumentDefect(
                f"World.write({thing!r}, ...) was handed {len(observed)} observation(s) and no "
                f"`emits=`. An Observation reaches a witness only on the Event this write emits "
                f"(`Event.observed`), so with no emission it would vanish without a trace")
        wclass = token.write_class
        step = self.step
        sname = step.value if step else "-"
        # THE GATE IS KEYED ON `(kind, field)`, which is how S30's own rule is stated. Keyed on
        # `thing`, `(Person, convictions)` would ride on `stance`'s row, so a real gap became a PASS.
        # `thing` is a TRACE label only.
        try:
            row = matrix_row(record_kind, fieldname)
        except Unspecified:
            TRACE.write(thing, wclass.value, sname, False)
            raise
        allowed = row.steps
        if step not in allowed:
            TRACE.write(thing, wclass.value, sname, False)
            # ⚠ A REFUSAL IS NOT A DEBT. S30 and S30.1 are not one doctrinal condition, and raising
            # Unspecified here would report THREE OF THE DESIGN'S PROUDEST REFUSALS AS DEBTS: W3 ("the world sours a mood"), A3 ("an
            # arc ends at a counter"), P19 ("a threshold produces an outcome") all showed as
            # UNSPECIFIED at S30 -- L4 and L5 tallied as things the design failed to say.
            #
            #   a cell marked "no"  = the design REFUSING          -> Forbidden, at ITS law
            #   a row that is absent = the design NOT SAYING       -> Unspecified, at S30.1
            #
            law = MATRIX_REFUSAL_LAW.get(((record_kind, fieldname), step))
            if law is not None:
                raise Forbidden(f"({record_kind}, {fieldname}) written during {sname}", law[0],
                                needs=f"one of {sorted(s.value for s in allowed)}", law=law[1])
            raise Forbidden(f"({record_kind}, {fieldname}) written during {sname}", "S30",
                            needs=f"one of {sorted(s.value for s in allowed)}",
                            law="S30 -- ANY UNMARKED CELL IS A WRITE-CLASS VIOLATION")
        expect = row.write_class(step)
        if expect is not wclass:
            TRACE.write(thing, wclass.value, sname, False)
            raise Forbidden(
                f"({record_kind}, {fieldname}) written in class {wclass.value} at {sname}; "
                f"the matrix says {expect.value}",
                "S30.2", law="S30.2 -- the write class is a PARAMETER of the store API, checked PER WRITE SITE")
        social, prov = partition_lookup(record_kind, fieldname)
        if social and driver != "Act":
            TRACE.write(thing, wclass.value, sname, False)
            raise Forbidden(
                f"({record_kind}, {fieldname}) is social:true and was written by {driver}", "S3-L4",
                needs="a named person's act",
                law=f"L4 -- social:true means ONLY AN ACT may write it. The world may silt a harbour; IT MAY NOT SOUR A TOWN'S MOOD. [row provenance: {prov}]")
        # `(Person, coherence)` is written ONLY through seam Events (#353 :1925), and
        # the seam is RESOLVE via `contest` (:98). A row's comment constrains nothing, so it is
        # bounded here, on `(Tenure, until)`'s precedent one block below.
        if (record_kind, fieldname) == ("Person", "coherence") and driver != "Seam":
            TRACE.write(thing, wclass.value, sname, False)
            raise Forbidden(
                f"(Person, coherence) written by {driver}", "S54 item 15",
                needs="driver='Seam' -- a contest Event at RESOLVE",
                law="#353 :1925 -- Coherence is 'written only through SEAM Events', and :98 puts "
                    "the seam at RESOLVE via `contest`. Any other writer makes it a FOURTH "
                    "licensed clock, and §25.1 says the three are exhaustive")

        # S15.3 -- THE SEAM IS BOUNDED BY A CAUSATION RULE, NOT BY THE COLUMN. An actorless row
        # may write Tenure.until ONLY on a (Person, exists) change THE SAME ROW ALSO CAUSED -- OR
        # ON THE MATURATION OF A TERM DECLARED BY AN ACT. That second
        # cause is not a second seam: `04 §B.8`'s synthesis call rules it ONE seam with the rule
        # generalised, *"an actorless row may write `until` only where its cause is the existence
        # change it also caused, OR the maturation of a term declared by the act that opened this
        # Tenure. Both are causation-bound; both cite an author."* `matured_term` is the caller's
        # word for the second cause exactly as `caused_person_exists` is for the first; neither is
        # trusted alone -- F3 below observes the change and admits it only as `T-n` (a pure closure
        # of an edge whose own `term.matures_at` has come) or `cascade`, so a caller naming a term
        # that has not matured is refused there, with the store put back.
        if (record_kind, fieldname) == ("Tenure", "until") and driver != "Act":
            if caused_person_exists is None and matured_term is None:
                TRACE.write(thing, wclass.value, sname, False)
                raise Forbidden(
                    "an actorless row wrote Tenure.until with no (Person, exists) change of its own "
                    "and no matured term",
                    "S15.3", needs="the same row must cause the death it ends a tenure through, "
                                   "or name the Tenure whose declared term matured (T-n)",
                    law="S15.3 -- a plague that kills the praefect ends his tenure THROUGH THE DEATH; A STORM CANNOT TOUCH IT. 04 §B.8 generalises the causation rule to a second cause, a term an act declared, and to no third")
        # S30.2: "AND THE GATE MUST APPLY THE WRITE." A gate that validates, logs and returns
        # true while the mutation happens beside it is worse than no gate.
        # -- W4: THE EMISSION, GATED ON THE SAME ROW AS THE WRITE ------------------------
        declared = tuple(row.emits or ())
        if wclass is WriteClass.MATTER and declared and emits is None:
            TRACE.write(thing, wclass.value, sname, False)
            raise Forbidden(
                f"({record_kind}, {fieldname}) written at MATTER and emitted nothing, while "
                f"Part D declares {list(declared)}", "D22",
                needs="emits=<one of the row's declared kinds>",
                law="`H-12`, RULED: MATTER emits an Event PER WRITE so crossings have an "
                    "antecedent, and the kind is Part D's `emits:` column. A MATTER write "
                    "that emits nothing is the silent write `D22` names")
        self._refuse_undeclared_kind(thing, wclass, sname, record_kind, fieldname,
                                     emits, declared)
        # CP-T02-01: AN EMITTING WRITE HANDED A `Change` EMITS, BESIDE ITS OWN KIND, EACH FURTHER KIND
        # ITS SUBJECTS NAME (`Subject.kinds`) -- the fold's per-subject earning (`loop/resolve.py::
        # _apply_write`) at the gate's own emission. MATTER's death (`loop/matter.py::_die`) is the one
        # writer: `person.died` as before, and `tenure.closed` carrying the receipt of each seat the
        # death empties. Each further kind is refused here exactly as the write's own kind is.
        extra = ()
        if change is not None and emits is not None:
            extra = tuple(dict.fromkeys(k for s in change.subjects for k in s.kinds if k != emits))
            for k in extra:
                self._refuse_undeclared_kind(thing, wclass, sname, record_kind, fieldname,
                                             k, declared)

        # THE WINDOW OPENS HERE -- after every refusal above has had its chance and
        # immediately before the mutation, so a write that is going to be refused never
        # authorizes a mint. The gate mints internally -- for a `Change`, at both `self.gate.mint(...)`
        # call sites below, inside this same `try` -- and the fold mints nothing; the window closes,
        # unconditionally, before THIS call returns (the `finally` at the method's end), never
        # surviving past it. `state/gate.py`'s header states the bound that buys.
        self.gate.opening(record_kind, fieldname, wclass.value, self.tick)
        try:
            # G3 -- F3, `04 §C.2`: WHO WROTE EACH TENURE. The store is observed around `apply()`
            # (`_tenure_snapshot` says why it cannot be asked beforehand), and every Tenure the write
            # changed must meet a basis in `state/gate.py::tenure_write_basis`. `gone` is the set of ids
            # this same write removed from the world -- the existence changes it CAUSED, observed here
            # rather than claimed: `caused_person_exists` is the caller's word for S15.3's pre-check
            # above, and the cascade basis does not take it.
            # G4: A `Change` IS ALWAYS WATCHED -- its `edge` subjects are judged from this same
            # observation -- whatever its class. Every fold write is ACTS, which is watched anyway.
            watch = wclass in TENURE_WRITE_CLASSES or change is not None
            changes: list = []
            if watch:
                snap = self._tenure_snapshot()
                existed = [set(store) for _, store in self._entity_stores()]
            if change is None:
                before = apply()
            else:
                # `04 §C.2`: *"before = get(); store._set(); after = get()"*. `edge` subjects have no
                # `get()` of their own: the tenure diff below is theirs.
                was = [None if s.ref[0] == EDGE else self.state_of(s) for s in change.subjects]
                change.apply()
                before = None
            if watch:
                changes = self._tenure_changes(snap)
                if changes:
                    gone = frozenset().union(*(was_ids - set(store) for was_ids, (_, store)
                                               in zip(existed, self._entity_stores())))
                    # AND `born`, THE MIRROR -- every id this same write ADDED, observed the
                    # same way, for the `founding` basis (a newborn Rung's `contain` edge). The
                    # caller claims neither set; the store's before-and-after is the evidence.
                    born = frozenset().union(*(set(store) - was_ids for was_ids, (_, store)
                                               in zip(existed, self._entity_stores())))
                    refused = refuse_unauthored(self, changes, actor, via, gone, born, stopped=stopped, taken=taken)
                    if refused:
                        # THE REFUSAL IS ONLY HONEST IF THE EDGE IS AS IT WAS: the store goes back
                        # first, the trace records a refused write, and the mint window SHUTS -- a
                        # refused write must not be able to issue a receipt after it
                        # (`H-131`'s `close()`, given a caller).
                        self._restore_tenures(changes)
                        TRACE.write(thing, wclass.value, sname, False)
                        raise not_yours(refused, actor, via, record_kind, fieldname)
            moved: list = []
            if change is not None:
                # F9, AFTER F3 AND NEVER BEFORE IT (the docstring says why). An `edge` subject moved
                # iff the diff lists that Tenure -- by identity, changed or opened. B09.10: the pair
                # is kept, not the subject alone, so the receipt carries the value the gate saw.
                edged = {id(t) for t, _ in changes}
                for s, b in zip(change.subjects, was):
                    if s.ref[0] == EDGE:
                        if id(s.ref[1]) in edged:
                            moved.append((s, b, None))
                    elif (a := self.state_of(s)) != b:
                        moved.append((s, b, a))
                if not moved:
                    # NOTHING IT NAMED MOVED, SO NOTHING IT DID STANDS WHERE THE GATE CAN SEE IT: a
                    # Tenure the closure touched anyway goes back, as on `NotYours` -- otherwise the
                    # refusal Event would stand beside an edge the refused write opened.
                    if changes:
                        self._restore_tenures(changes)
                    TRACE.write(thing, wclass.value, sname, False, where="F9")
                    raise no_op(list(change.subjects), actor, record_kind, fieldname)
            TRACE.write(thing, wclass.value, sname, True)
            self.writes.append((thing, wclass.value, sname, record_kind, fieldname, driver))
            if change is not None:
                # THE GATE MINTS, AND ONLY FOR WHAT MOVED -- `04 §C.2`'s `r = Receipt(...)` after the
                # no-op check, so a receipt for a write that did not happen is never issued at all.
                # B09.10: the field is the pair's; the mode and the delta are what the gate read
                # (`_mode`, `_delta`).
                before = [(s, self.gate.mint(s.id, _mode(s, b, a), driver, fieldname, _delta(s, b, a), spec))
                          for s, b, a in moved]
            if emits is not None:
                # ⚠ THE SUBJECT IS THE RECORD, NOT THE TRACE LABEL. `thing` is a human label for the
                # trace line (`"condition"`); the emission's subject has to be the RECORD ID or
                # nothing can find the emission again: `last_emission_of` would never match, season 1's
                # wear would re-root at `[ROOT]` and the clock would not chain (`W4`'s ROOT-count proof).
                #
                # ⚠ `subject=` IS THE ONLY PLACE THE GATE LEARNS WHICH RECORD IT WROTE -- `thing` is a
                # label, `apply` is opaque -- and it goes on the minted receipt below as
                # `Receipt.subject`, which is `anchor_of`'s tier 2 and therefore what
                # `last_emission_of` matches on.
                if subject is None:
                    raise Forbidden(
                        f"({record_kind}, {fieldname}) emits {emits!r} with no `subject=`", "S33",
                        needs="subject=<the record id>",
                        law="THE SUBJECT IS THE RECORD, NOT THE TRACE LABEL. The fallback was "
                            "`subject or thing`, and `thing` is a human label for the trace line -- "
                            "which is exactly the value that made every site's wear emit under the "
                            "subject `\"condition\"`, so `last_emission_of` never matched and the clock "
                            "re-rooted every season. Leaving the fallback in place meant emission was "
                            "inherited by existing while the half that makes a clock CHAIN still had "
                            "to be remembered -- and a one-shot emission with a forgotten `subject=` "
                            "is silent. Found by the `W4` adversarial pass")
                subj = subject
                # ⚠ THE DRAW ORDINAL IS PART OF THE ID. Without it the id is
                # `(seed, tick, subject, kind)`, so TWO EMISSIONS OF ONE KIND ON ONE SUBJECT IN ONE
                # TICK GET THE SAME ID — and `W8` produces exactly that: MATTER's larder draw and its
                # yield credit both write `(Rung, stores)` and both emit `stores.changed` for the same
                # rung in the same season. S33's ordinal is the mechanism the
                # design already carries, reset per tick by `season()`, so ids stay reproducible: the
                # write order is deterministic (every loop here is sorted) and the counter follows it.
                ev = Event(
                    # ⚠ IN `purpose`, NOT AS A FIFTH ARGUMENT. `H`'s own docstring states the
                    # contract — *"`purpose` must be unique per DRAW, not per operation"* — so the
                    # ordinal belongs inside the string the design already reserves for it, and
                    # widening `H`'s signature would have been a second way to say the same thing.
                    id=H(self.world_seed, self.tick, subj, f"emit:{emits}#{self.new_draw()}"),
                    kind=emits,
                    # MINTED, NOT CONSTRUCTED. This Event is the gate's own emission, so its
                    # change is a receipt the gate minted. `Receipt` subclasses `StateChange` and adds
                    # no hashed field.
                    changes=[self.gate.mint(subj, "set", wclass.value, fieldname, None, spec)],
                    # ⚠ `causes` IS REQUIRED IN SUBSTANCE AND THE DEFAULT IS NOT `[ROOT]`. Handing an
                    # un-caused emission the root is how every Event in the `W9` artifact came to
                    # carry `causes=[ROOT]` — #353 §19.4 calls that field "the substrate of the entire
                    # emergent-narrative claim", and a default root populates it with nothing. A
                    # caller with no antecedent must say so by passing `[ROOT]` itself.
                    causes=list(causes if causes is not None else []),
                    emitted_at=self.tick,
                    observed=tuple(observed))
                # ⚠ NO EMPTY-`causes[]` CHECK HERE. `Event.__post_init__` already refuses one at
                # S19.4, and re-implementing it would be `CLAUDE.md` §8's violation one constructor
                # apart. The Event constructor raises before this line is reached.
                self.log.append(ev)
                TRACE.event(ev.id, ev.kind, ev.causes)
                # ⚠ BUFFERED ONLY AT MATTER, AND THE SCOPE IS THE POINT. `matter()` drains this to
                # decide what WITNESS fans out. A WITNESS-step emission (`claim.deposited`) left in
                # the buffer survives into the NEXT season's MATTER and is fanned there, which closes
                # a loop: a deposit emits, the emission is witnessed, that deposit emits. The buffer
                # is MATTER's, so only MATTER fills it.
                if step is Step.MATTER:
                    self._emitted_by_write.append(ev)
                # CP-T02-01: one Event per further kind a MOVED subject earned, carrying those
                # subjects' receipts, after the write's own and with the same causes. A kind no
                # moved subject earned is not emitted (G4: earned by what moved).
                for k in extra:
                    got = [r for s, r in before if k in s.kinds]
                    if not got:
                        continue
                    ev_k = Event(id=H(self.world_seed, self.tick, subj, f"emit:{k}#{self.new_draw()}"),
                                 kind=k, changes=got,
                                 causes=list(causes if causes is not None else []),
                                 emitted_at=self.tick)
                    self.log.append(ev_k)
                    TRACE.event(ev_k.id, ev_k.kind, ev_k.causes)
                    if step is Step.MATTER:
                        self._emitted_by_write.append(ev_k)
        finally:
            # THE WINDOW CLOSES ON EVERY EXIT -- success, the F3 and F9 refusals, the S33 `Forbidden` --
            # by this ONE `finally`, not by a call mirrored at each exit, so a new exit cannot leak it
            # (`gate.is_open` stays False between writes, which `remove_person`'s bare-call guard
            # reads). `is_open` has exactly one production reader (that guard) and `mint()` has
            # two callers: `World.write` itself (both calls inside this `try`, so nothing after it
            # still needs the window) and the harness's `probes.py::apparatus_receipt`, which opens
            # its own window and closes it again for a hand-built Event's receipt. Narrower than H-131's own open question (closing at ORDINARY
            # BARRIER TRANSITIONS independent of any write) -- this closes only the window THIS call
            # opened.
            self.gate.close()
        return before

    kept: Optional[dict] = None          # v19 PAGE: `containment.kept_while_reading`'s answers, held only inside `reading()`

    @contextmanager
    def reading(self):
        """v19 PAGE: a stretch in which the caller only reads. Repeated readings are answered once (`containment.kept_while_reading`) and ties are read from the
        barrier's view; both end with it, so nothing kept here can outlive a write. A reading opened inside another is part of it."""
        outer = self.kept
        self.kept = {} if outer is None else outer
        try:
            yield
        finally:
            self.kept = outer

    # -- S4: a Query MAY be cached. Built AT a barrier, read-only until the next, DISCARDED there.
    def cache_at_barrier(self, key: str, build: Callable[[], Any]) -> Any:
        if self._in_parallel_map:
            raise Forbidden(f"cache '{key}' built inside a parallel map", "S4",
                            law="S4 -- the cache is built AT A BARRIER; NOTHING INSIDE A PARALLEL MAP BUILDS ONE")
        if key not in self._barrier_cache:
            self._barrier_cache[key] = build()
        return self._barrier_cache[key]

    def barrier_cache_get(self, key: str) -> Any:
        """The barrier cache's value at `key` if one was ALREADY BUILT this barrier, else `None`. READ-ONLY: it builds nothing, so it is
        answerable inside a parallel map, where `cache_at_barrier` refuses (S4 governs the BUILD, unchanged): a reader inside the map may
        use an index the barrier prebuilt (`queries/cache.py::deposit_index`)."""
        return self._barrier_cache.get(key)

    def last_emission_of(self, kind: str, subject: str, *, written: bool = False, at: bool = False) -> Optional[str]:
        """The id of the most recent Event of `kind` about `subject`, or None.

        `written=True`: the Event that WROTE `subject` (H-129's fix shape), taken for `person.died`
        (whose fold emission anchors on the killer) and, since v10 REM-52, for the bodies pass's
        `body.changed` read.

        `at=True` (B11.63): the Event of covert `kind` that HAPPENED AT `subject`, a Rung -- the place its doer stood at when it
        was logged (`_places_logged`), whoever it was anchored on. `None` for a kind outside `rosters.yaml: covert_kinds`, for an
        Event no person did, and for a doer who held no `contain` edge. ONE Event per `(kind, place)`, the latest; an earlier deed
        of the same kind at the same place is unreachable (no fall-back to the next-older). `written` and `at` are one or the other.

        `W4`'s chaining primitive: a licensed clock's next tick names its previous one, so
        `[ROOT]` stops appearing after the clock's genuine first emission.

        Reads `anchor_of` (`Event.subject` does not exist). ⚠ `body.changed` and `person.died` are also
        emitted by the FOLD (on `Wounded`/`Felled`, `verb_table.yaml`) with `causes=[a.id]`
        (`loop/resolve.py`), so `anchor_of`'s tier 1 (actor) wins over tier 2 and the id returned is the
        COMBATANT's, not the victim's `pid` this method was asked about: `last_emission_of("body.changed",
        <victim>)` misses a combat-caused wound. Both halves of H-129 are FIXED at their one caller each
        (`hole_register.yaml` H-129): `person.died` through `written=True` and the bodies pass's
        `body.changed`. Every OTHER caller names a kind with exactly one emitter (MATTER's own
        auto-emission block, or CALENDAR's own `emits=` for the `date.fired` chain,
        `loop/calendar.py`), so tier 2 returns `subj` by construction for all of them."""
        # IN-56. A LOOKUP. The two maps are filled by `_on_logged` on every append, so the answer
        # is the last-appended Event of `kind` that matches -- what the reverse scan returned.
        if at:
            return self._last_by_place.get((kind, subject))
        return (self._last_by_subject if written else self._last_by_anchor).get((kind, subject))

    def first_event_naming(self, subject: str) -> Optional[Event]:
        """The first logged Event whose changes name `subject`, or `None`: a lookup of `_first_by_subject`, what a forward scan of `log` returned."""
        return self._first_by_subject.get(subject)

    def _on_logged(self, e: Event) -> None:
        """IN-56. The log calls this after EVERY append (`EventLog(on_append=...)`), so a probe's
        direct `w.log.append` is indexed as surely as `write()`'s own emission. `anchor_of` is read
        HERE, with the Event already in the log, which is the state the scan read it in: an act is
        in the store before any Event naming it is admitted, the store never removes one, and an
        appended Event is not edited, so the value cannot change between this call and a query.
        An Event with several changes registers each DISTINCT subject; a later Event of the same
        key overwrites, as the reverse scan stopped at the latest.

        v9 IN-12 step 10: THE ONE `anchor_of` INPUT THAT A LATER WORLD COULD MOVE -- whether the actor
        held a live cover (`attribution.live_cover`: his own `hold`, the cover's stages, both of which
        change) -- is read ONCE, here, and kept (`_covers_logged`), BEFORE the anchor is indexed, so
        the invariant above holds for a covered Event too."""
        cover = cover_at_logging(self, e)
        if cover is not None:
            self._covers_logged[e.id] = cover
        if e.kind in COVERT_KINDS:
            who = actor_of(self, e)
            place = home_of(self).get(who) if who is not None else None
            if place is not None:
                self._places_logged[e.id] = place
        self._index_logged(e)

    def _index_logged(self, e: Event) -> None:
        """The last-emission maps' (and the first-naming map's) one writer: `_on_logged` calls it per append and `decode` per restored Event."""
        self._last_by_anchor[(e.kind, anchor_of(self, e))] = e.id
        place = self._places_logged.get(e.id)
        if place is not None:
            self._last_by_place[(e.kind, place)] = e.id
        for subj in {c.subject for c in e.changes}:
            self._last_by_subject[(e.kind, subj)] = e.id
            self._first_by_subject.setdefault(subj, e)

    #: The barrier's indexes that rest on who is tied to what and on nothing else (`queries/cache.py`, `containment._view`).
    _OF_TIES = ("presence", "homes", "tenures", "live_edges")
    #: The first of the name of those that rest on the log alone, which is only added to, and bring themselves up to it (`queries/world_q.py::sat_through`).
    _OF_LOG = ("sat_through:",)

    def discard_caches(self, unless_ties_stand: bool = False) -> None:
        """Every index of the barrier, dropped. `unless_ties_stand`: but for what rests on the log alone (`_OF_LOG`), and for those `_OF_TIES` where no tie has been added, removed or edited since this was
        last called: for a caller inside a step, whose ties are written by the store's own writers alone (`Tenure._v`, `tenure_extent`)."""
        stand = self.tenure_extent(), len(self.rungs), sum(map(_VERSION_OF, self._tenure_walk()))
        stands = stand == self._ties_stood
        kept = {k: v for k, v in self._barrier_cache.items() if k.startswith(self._OF_LOG) or stands and k in self._OF_TIES} if unless_ties_stand else {}
        self._ties_stood = stand
        self._barrier_cache.clear()
        self._barrier_cache.update(kept)
        if not unless_ties_stand:                  # a barrier's check, and a caller inside a step is at none
            self._verify_tenure_shadow()

    # -- S33/S45.2/S66: THE ARTIFACT IS A CONTENT HASH OVER THE LOG. It is
    # the one execution artifact the architecture names as its done-condition.
    def new_draw(self) -> int:
        """S33's draw ordinal. Reset at the start of every tick by `season()`."""
        self.draw += 1
        return self.draw

    # `H-118`: EVERY GAME-STATE COLLECTION ON `World`, DECLARED ONCE. A hash that enumerates
    # collections inline goes stale the day someone adds one, silently and in the direction that
    # flatters it -- which is the defect H-118 IS. Declared here so `content_hash` iterates a
    # list rather than a hand-written sequence, and so
    # `test_h118_content_hash_folds_every_game_state_collection` can assert this covers the
    # World's actual attributes rather than a copy of them (§8: the rule lives once).
    #
    # ⚠ THE SET IS DERIVED AND TESTED, NOT TYPED: `records` and `propositions` must be among
    # them -- `create_record` and `utter` write exactly those (`_eff_create_record`,
    # `_eff_destroy_record`, `_eff_utter`) -- or a state divergence behind them is invisible to the hash.
    # roster-exempt: MECHANISM, on the same ground as `_STEP_CLASS` above. These are `World`'s
    # OWN PYTHON ATTRIBUTE NAMES -- what the object calls its own fields -- not the game's
    # vocabulary. `rosters.yaml` holds what the WORLD contains; this holds where THIS CLASS puts
    # it, and the test below derives the check from `vars(World)` rather than from this tuple, so
    # the tuple is a hash ORDER and not a definition. Moving it to data would invite someone to
    # edit how the hash works while believing they were editing the game.
    _STATE_COLLECTIONS = ("persons", "rungs", "offices", "sites", "records", "propositions",
                          "dates", "estates")
    # roster-exempt: MECHANISM, as `_STATE_COLLECTIONS` directly above -- the one state field that
    # is a LIST rather than a mapping, split out because its order is semantic (S31's queue) and
    # it is therefore folded positionally rather than sorted.
    _STATE_SEQUENCES = ("docket", "booked", "under_way")

    def content_hash(self) -> str:
        """`H-118`: folds EVERY game-state collection (`_STATE_COLLECTIONS` + `_STATE_SEQUENCES` + `tenures`; `_departed` and `_kept_days` are the per-tick exceptions, cleared at each season and read only for their own tick) --
        IN ID ORDER -- ahead of the log, so a state divergence that never reaches the log is visible to it
        (delete a person from one of two identical worlds with no Event appended, and the hashes differ).

        ⚠ SORTED-KEY ORDER, NEVER INSERTION ORDER (R4). Every mapping is hashed via `sorted(...)`
        over its own keys, and `self.tenures` (the read-only owner-first VIEW, S15.1) is re-sorted
        by `t.id` rather than trusted -- its own order is owner-then-unowned, a CONSTRUCTION
        order, and R4 (the same seed replaying byte-identically) would break the moment two runs
        added tenures in a different sequence for the same eventual world. `docket` is a LIST and
        its order is semantic (S31's queue), so it is folded in place, positionally.

        `Event.observed` is folded. The `getattr` default is not a claim that the field is absent: it
        keeps this callable on a stripped Event a test builds.

        GO-07: WHAT IS HASHED IS A RUN OF CANONICAL ENCODINGS (the table above `_OBJECT_HEADS`), not
        `repr()` or f-string text, so another language can rebuild it byte for byte. It is the
        concatenation, in this order, of the encoding of one TUPLE per frame:
        `(name, key, entity)` per entry of each `_STATE_COLLECTIONS` member, keys in sorted order;
        `(name, n, item)` per `_STATE_SEQUENCES` entry, `n` its position; `("T", t.id, t)` per Tenure,
        sorted by id; and per Event in log order `("E", id, kind, emitted_at, day, degree, causes)`
        (`causes` as a tuple), then `("~", subject, mode, driver, field, delta)` per change, then
        `("^", o)` per observed record, then `("!", ending)` -- ONE frame, the whole `Event.ending` tuple,
        folded only when `ending` is non-empty (CP-T03-02). Keys and ids sort as Python sorts `str`, by code point. Tenures
        sharing an id keep `World.tenures`' order (owners in `persons` order, then the unowned)."""
        # [JUSTIFIED: a HASH WIDTH, not a game value -- 16 bytes is the 32 hex characters the content hash is compared as; nothing in the model reads it as a quantity]
        h = hashlib.blake2b(digest_size=16)
        for name in self._STATE_COLLECTIONS:
            coll = getattr(self, name, {}) or {}
            for k in sorted(coll):
                h.update(canonical((name, k, coll[k])))
        for name in self._STATE_SEQUENCES:
            for n, item in enumerate(getattr(self, name, ()) or ()):
                h.update(canonical((name, n, item)))
        for t in sorted(self.tenures, key=lambda t: t.id):
            h.update(canonical(("T", t.id, t)))
        for e in self.log:
            # `Event.subject` does not exist, so it is not folded. The
            # written thing is folded as `changes[]` below; an act's actor is not folded
            # as a name, only through the ids it was minted into (`e.id`, `causes[]`).
            h.update(canonical(("E", e.id, e.kind, e.emitted_at, e.day, e.degree, tuple(e.causes))))
            for c in e.changes:
                h.update(canonical(("~", c.subject, c.mode, c.driver, c.field, c.delta)))
            # `Event.observed` is folded here. The `getattr` default is not a claim that the
            # field is absent -- it is on `Event` since `W-B` -- it keeps this callable on an
            # Event a test has stripped, which `test_wb_the_carrier_moves_the_seeded_hash` does.
            for o in (getattr(e, "observed", None) or []):
                h.update(canonical(("^", o)))
            # CP-T03-02: a fight band's per-party ending. Folded only where non-empty, so a log with
            # no Felled/Wounded fight hashes as it did before the field existed.
            if getattr(e, "ending", None):
                h.update(canonical(("!", e.ending)))
        return h.hexdigest()

    # -- S43: resolution AT BOOT, by string. A missing provider is a STARTUP FAILURE WITH A
    # NAME IN IT, not a null three seasons into a campaign.
    def boot(self, required_roles: tuple[str, ...]) -> None:
        """⚠ THE RULE LIVES IN `manifest.check_roles` AND THE METHOD DELEGATES (L4, ED-IN-0206).

        `04 §A.2:136` gives role->provider resolution its own module, `manifest/`, because a STORE
        owns rows and not seams; this delegates, since every caller holds a `World` rather than a
        manifest.

        `check_rows()` is the other half of `04:1031`'s done-condition -- *"a misspelled manifest
        row fails at boot naming the row"* -- and it runs HERE rather than at import, so a reader
        of one name does not pay for `module_contracts.yaml`."""
        from ..manifest import check_roles, check_rows
        check_roles(self.manifest, required_roles)
        check_rows()

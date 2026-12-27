"""`season.data.requires` -- the `requires` grammar.

Owns the requirement grammar in full: the third truth value (`_Unknown`/`UNKNOWN`), the read
carrier (`Observation`) and its verdict (`Verdict`), the five typed forms `@requirement_form`
registers (`Existence`, `ScalarThreshold`, `ContainPath`, `Relation`, `OwnLedger`), the
conjunction `AllOf` and the cell wrapper `TypedRequires`, the one evaluator (`evaluate`) and the
one binding constructor pair (`binding_of`/`binding_from_act`), and the loader
(`_build_clause`/`build_typed_requires`) that turns a `verb_table.yaml` cell into a `Requirement`.

`04_CODE_ARCHITECTURE.md` §F.24a: *"`F.24` said 'assumed: a small typed predicate grammar' and
supplied none... The 32 `requires` cells in the executable chain are the specification, and
reading them yields SEVEN forms."* `rosters.yaml: requires_forms` is the closed roster of their
names -- a cell naming an eighth REFUSES AT LOAD.

⚠ `WorldReader` AND `LedgerReader` DO NOT LIVE HERE, DELIBERATELY. They
are READERS -- `queries/` territory -- and the grammar this module owns asks only
`reader.read(subject, predicate)` of whichever one a caller hands it, never anything about WHERE
the answer came from. Moving a reader in here would give the grammar an opinion about that, which
is exactly the coupling `WorldReader`'s own docstring argues against (the actor's-own-ledger
carve-out: *"the fold may ask the ACTOR'S OWN ledger ... and no other"*). `queries/world_q.py` defines
`WorldReader` and `queries/person_q.py` defines `LedgerReader`, and both import `UNKNOWN` back from here -- the one name a reader's `read()` needs
from the grammar it serves.

⚠ THE ORDERING CONSTRAINT THIS MODULE EXISTS TO SATISFY. `_build_clause` refuses any requirement
form `REQUIREMENT_TYPES` does not carry -- and `season.data.verbs._load_verb_table` calls it once
per row while loading `verb_table.yaml` -- so every `@requirement_form` decorator below MUST have
run, registering its class, before that loader executes. This is not a comment asking the next
session to get an order right: `season/data/verbs.py` imports from this module BEFORE it defines
`_load_verb_table`, and Python fully executes an imported module (top to bottom) before the
importing module's own subsequent top-level code runs -- so `season.data.verbs` cannot observe a
partially-registered grammar regardless of which of the two a caller imports first. Import order
replaces file position.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Optional

from ..gaps import Unspecified
from .rosters import OBSERVATION_TERMS, RECORD_CONTENT, RECORD_KIND_KEYS, roster, roster_map

REQUIRES_FORMS = roster("requires_forms")
REQUIRES_OPERANDS = roster("requires_operands")
REQUIRES_FORM_NEEDS = roster_map("requires_forms", "needs")

def _check_operand_subset(operand_set: frozenset, operands: frozenset, name: str) -> None:
    """`operand_set` is a SUBSET of `operands`, never a second vocabulary -- refused if it names
    anything the closed operand roster does not. A function, so a test can plant a mismatch
    (§0.1 pt 3). Serves `record_sourced_operands` (per kind), `shortfall_sourced_operands` and
    `known_person_operands`."""
    if not operand_set <= operands:
        raise Unspecified(
            f"rosters.yaml: {name} names {sorted(operand_set - operands)}, "
            "not in requires_operands",
            f"rosters.yaml -- {name}",
            needs=f"every {name} member to also be a requires_operands member",
            law="a claim answers FOR an existing operand name; it does not coin a new one")


def _check_record_sourced(by_kind, operands: frozenset, kind_keys: dict,
                          read_from: Optional[dict] = None) -> None:
    """Plan position IN-10 (#453 §10.1). `record_sourced_operands` -- `{record kind: {operand:
    content key}}` -- refused at import unless every kind is a `record_kinds` member, every entry a
    non-empty map, every operand one of the closed roster (`requires_operands`), every content key one of THAT KIND's own
    keys, and no kind maps `from` (r2's ruling: *where the actor stands* stays off a document).
    `15c`'s subset rule, tightened to the kind's keys. `read_from` (`record_kinds.content.read_from`,
    `{content key: operand}`, how the MINT reads a key) is cross-checked against this map (how a
    holder's READER maps an operand back): for a kind carrying a `read_from` key and mapping that
    operand, the map must name the same key -- one fact, two directions, refused when they part.
    Neither is derived from the other. A kind that carries such a key but does not map its operand
    at all is refused too (`petition` losing `subject: terms` would load and make every `carry` a
    silent NO_CHANGE); a kind without the key (`faction_sheet`, no `terms`) is skipped. A function, so a test can plant each mismatch
    (`_check_operand_subset`'s reason, §0.1 pt 3)."""
    name = "record_sourced_operands"
    for kind, m in (by_kind or {}).items():
        if kind not in kind_keys:
            raise Unspecified(
                f"rosters.yaml: {name} maps kind {kind!r}, not a record_kinds member",
                f"rosters.yaml -- {name}",
                needs="a kind `record_kinds` declares", law="a document of no kind answers nothing")
        if not isinstance(m, dict) or not m:
            raise Unspecified(
                f"rosters.yaml: {name}.{kind} is {m!r}, not a non-empty operand: content-key map",
                f"rosters.yaml -- {name}", needs="`{operand: content key}`",
                law="an empty entry is a kind that answers nothing: delete it instead")
        _check_operand_subset(frozenset(m), operands, name)
        if "from" in m:
            raise Unspecified(
                f"rosters.yaml: {name}.{kind} maps `from`", f"rosters.yaml -- {name}",
                needs="drop it", law="r2 `02` §A.13 -- a document naming `from` would let a writ "
                                     "reach into a larder the executor is not standing in")
        for key, operand in (read_from or {}).items():
            if key in kind_keys[kind] and operand not in m:
                raise Unspecified(
                    f"rosters.yaml: {name}.{kind} carries {key!r}, which "
                    f"record_kinds.content.read_from mints from {operand!r}, but maps no {operand!r}",
                    f"rosters.yaml -- {name}",
                    needs=f"{operand!r} mapped to {key!r} (or the kind's key dropped)",
                    law="a document whose key is minted from an operand but whose reader cannot "
                        "answer it makes every act that reads it a silent NO_CHANGE")
            if key in kind_keys[kind] and m[operand] != key:
                raise Unspecified(
                    f"rosters.yaml: {name}.{kind} maps {operand!r} to {m[operand]!r}, but "
                    f"record_kinds.content.read_from mints {key!r} from {operand!r}",
                    f"rosters.yaml -- {name}",
                    needs=f"{operand!r} mapped to {key!r} (or read_from changed with it)",
                    law="the mint and the reader of one document must agree which key an operand is")
        bad = sorted(set(m.values()) - set(kind_keys[kind]))
        if bad:
            raise Unspecified(
                f"rosters.yaml: {name}.{kind} reads {bad}, not keys of {kind!r} "
                f"({list(kind_keys[kind])})", f"rosters.yaml -- {name}",
                needs="a content key the kind declares (`record_kinds.values`)",
                law="a key the kind does not carry declines every time -- `15c`'s `kind`/`amount`")


# `{record kind: {operand: content key}}`. Read by `decision/options.py` (`_content_answer`, through
# `_from_content_claim` and `held_record_claims`); `rosters.yaml: record_sourced_operands` names the
# two readings.
RECORD_SOURCED_OPERANDS = {k: dict(v) for k, v in
                           roster_map("record_sourced_operands", "values").items()}
_check_record_sourced(RECORD_SOURCED_OPERANDS, frozenset(REQUIRES_OPERANDS), RECORD_KIND_KEYS,
                      RECORD_CONTENT.get("read_from"))
# The operand names a SHORTFALL claim answers (`kind`, `amount`), and the
# predicate stem it is recorded under: `(rung, "<stem>:<kind>", units)`. MATTER writes the claim
# (`loop/matter.py`) and `decision/options.py::_from_shortfall_claim` reads it, so the stem
# lives here once and neither side spells it. The stem's collision checks (it may be neither a
# `requires` stem nor the content stem) sit below `REQUIRES_STEMS`, which they need.
SHORTFALL_SOURCED_OPERANDS = roster("shortfall_sourced_operands")
_check_operand_subset(frozenset(SHORTFALL_SOURCED_OPERANDS), frozenset(REQUIRES_OPERANDS),
                           "shortfall_sourced_operands")
SHORTFALL_PREDICATE = roster_map("shortfall_sourced_operands", "claim").get("predicate")
# B12c.14 (`14_VERBS_MATERIAL_B` §3): the two operand names a row may read off the asker's own `stores:<kind>` claims (`stock_sourced: [kind, return_kind]`), and the stem those claims
# carry. Unlike the shortfall stem, this one IS a `requires` stem (`stores`): the claim is the belief about a store level the `stores` form reads, so no collision check applies.
STOCK_SOURCED_OPERANDS = tuple(roster("stock_sourced_operands", ordered=True))      # ordered: the row declares the pair in this order, and a frozenset iterates by hash seed (B12c.14 failed to import under any seed but 0)
_check_operand_subset(frozenset(STOCK_SOURCED_OPERANDS), frozenset(REQUIRES_OPERANDS), "stock_sourced_operands")
STOCK_PREDICATE = roster_map("stock_sourced_operands", "claim").get("predicate")
NEED_PREDICATE = "need"    # v19 SUPPLY: `need:<kind>` beside `stores:<kind>` on the stock report (`loop/matter.py::_need`), read by `decision/options.py::_amount_of_share`
# Telling workplan `T4` (`ED-IN-0282`). The operand names a person answers with SOMEBODY THEY KNOW,
# one Candidate per known person (`decision/options.py::operand_bags`), and the claim shapes that
# make a person known (`queries/person_q.py::known_persons`). The subset rule is the siblings' rule,
# and the claim shape is checked below `REQUIRES_STEMS`, which it needs.
KNOWN_PERSON_OPERANDS = roster("known_person_operands")
_check_operand_subset(frozenset(KNOWN_PERSON_OPERANDS), frozenset(REQUIRES_OPERANDS),
                           "known_person_operands")
KNOWN_PERSON_CLAIM = roster_map("known_person_operands", "claim")

class _Unknown:
    """THE THIRD TRUTH VALUE, AND IT IS NOT `False`.

    An operand the binding does not supply, or a question the reader cannot answer, is UNKNOWN --
    *nobody knows*, which is a different fact from *it is false*. The distinction is the whole of
    §F1 clause 4: `opening_set` drops a Candidate only on a KNOWN-FALSE requirement, and *"absence
    of a belief is not a belief in the negative"*. Collapse UNKNOWN into False here and every
    person stops forming every candidate whose requirement they happen to hold no claim about.

    ⚠ IT IS FALSY, AND DELIBERATELY SO. The FOLD's polarity is §42.2's -- zero evidence goes to
    the verdict AGAINST the thing measured -- so an unevaluable precondition must REFUSE. Callers
    still test `is True` / `is False` rather than truthiness, because the two readings differ; the
    falsy `__bool__` is the safe default for a caller that forgets."""
    __slots__ = ()

    def __bool__(self) -> bool:
        return False

    def __repr__(self) -> str:
        return "UNKNOWN"

UNKNOWN = _Unknown()

@dataclass(frozen=True)
class Observation:
    """ONE READ, RECORDED. `(subject, predicate, value)` -- the same triple a `Claim` carries,
    which is not a coincidence: an Observation is what a Claim would be if the reader wrote one.

    ⚠ THE PREDICATE IS DERIVED FROM THE FORM, NEVER LOOKED UP IN A ROSTER. `f"stores:{kind}"`,
    `"condition"`, `f"contain.path:{to}"` -- the string falls out of the cell's own fields, so a
    verb cannot acquire a predicate nobody can produce, and the write side has a name to aim at."""
    subject: Any
    predicate: str
    value: Any

@dataclass(frozen=True)
class Verdict:
    """`True | False | UNKNOWN`, plus every read that produced it.

    `observed` is kept here AND is attached to every Event the act emits (`W-B`, `H-122`). Building
    the carrier before its reader exists is the dead-carrier defect `ID-13` refuses; the reader is
    `belief_contradicts`, which evaluates the SAME cell against `LedgerReader`, so no second
    evaluator exists (§27.2)."""
    value: Any
    observed: tuple = ()
    # ⚠ WHICH NAMED CONJUNCT DECIDED A VERDICT THAT IS NOT `True`: the first
    # clause that read False, else the first that read UNKNOWN (`AllOf`'s own precedence: FALSE
    # dominates UNKNOWN). `None` for a True verdict, an unnamed clause, or a cell with no names.
    # It is `04 §C.4`'s `(ok, failed_conjunct) = eval(row.requires, ...)`,
    # the second half of that tuple, and the fold reads it as `row.refusal_for(failed_conjunct)`
    # (`loop/resolve.py::_admits`). It is NOT on the Event: which conjunct refused is carried by the
    # refusal KIND the row keys to it, and `observed` already carries the reads.
    failed: Optional[str] = None

def _as_number(v):
    """A read coerced to a number, or UNKNOWN. A string is UNKNOWN rather than an error: a ledger
    claim may carry anything, and a comparison against a word is a question nobody can answer."""
    if v is UNKNOWN or v is None or isinstance(v, str):
        return UNKNOWN
    try:
        return float(v)
    except (TypeError, ValueError):
        return UNKNOWN

def _bound(binding: dict, name: str):
    return binding.get(name, UNKNOWN) if binding.get(name, UNKNOWN) is not None else UNKNOWN

COMPARATORS = {">=": lambda a, b: a >= b, "<=": lambda a, b: a <= b}

# THE SEAT AN ACT EXERCISES, AS A BINDING KEY. Structural like `actor` -- the
# Act carries it (`Act.via`), the payload does not -- so it is NOT a `requires_operands` member and
# `binding_of` adds it beside the actor. (`H-134`: ONE exception, and not a binding: a Candidate formed
# among several seats names its seat under this key in its operands, so the payload of its act repeats
# `Act.via` as a DISCRIMINATOR for `data/verbs.py::act_key`; `binding_of` drops it like any key
# outside `requires_operands` and `Act.via` is what the fold reads.) One spelling for the writer
# (`binding_of`) and the one reader (`Basis.check`); three more spellings are not
# bindings: `decision/options.py` writes it onto a multi-seat Candidate's operands and reads it back
# (`seat_of`), and `data/verbs.py::act_key` appends it to the id.
VIA = "via"
#: ED-FA-0059: the key a Candidate that answers a writ carries the issuing seat under (`Question.issuers`), read by `decision/choose.py::stance_referent` and dropped from the Act's payload.
ISSUER_SEAT_KEY = "issuer_seat"
#: HEAR/2: the key a judge's act carries the paper he chose to rule on under (`Question.hearings`), on the Act's payload: a docket holds a MAN, so without it a charge that displaced his request took the ruling
#: meant for the request (`loop/effects_information.py::_eff_determine`). No binding and no part of the act's id.
HEARING_KEY = "hearing"

REQUIREMENT_TYPES: dict = {}

def requirement_form(name: str):
    """Bind a form NAME from `rosters.yaml` to the class that evaluates it. The roster is the
    closed grammar; this is the implementation, and a name in one and not the other raises."""
    def deco(cls):
        if name not in REQUIRES_FORMS:
            raise SystemExit(f"{name!r} is not in rosters.yaml's requires_forms roster")
        REQUIREMENT_TYPES[name] = cls
        # ⚠ THE FORM'S NAME, ON THE CLASS. `rosters.yaml` gives each form a `needs:` -- the closed
        # set of operands a cell OF THAT FORM MAY reference -- and `operands_for` reads it to
        # decide which operands a Candidate carries BEYOND the ones its own cell binds.
        cls._form = name
        return cls
    return deco

class Requirement:
    # The form's name, stamped by `@requirement_form`. `AllOf` has none -- a conjunction is not a
    # form (`rosters.yaml`: "CONJUNCTION IS NOT AN EIGHTH FORM") -- and unions its clauses'.
    _form = ""

    def needs(self) -> frozenset:
        """The operand names a cell OF THIS FORM MAY reference -- `rosters.yaml`'s `needs:`.

        Wider than `operands()`, which is what THIS cell actually binds. The gap between them is
        where `operands_for` looks for the operands an act needs and its precondition does not:
        `transfer`'s cell binds one rung (`from`) and §E3 gives it TWO `Rung.stores` writes."""
        return frozenset(REQUIRES_FORM_NEEDS.get(self._form) or ())

    # ⚠ EVERY FORM DECLARES THE STEMS IT ASKS FOR, so `_build_clause` can close the predicate
    # vocabulary at LOAD without a second list to keep in step (§8). A form that reads a stem it
    # does not declare here would pass the load check and still read UNKNOWN forever -- so the
    # rule is: whatever `check()` passes to `_observe`, `stems()` names.
    def stems(self) -> tuple:
        return ()

    """One clause of a typed `requires:`. Subclasses ARE the seven forms; `evaluate` never
    branches on a form name, because the class IS the branch (`G2` -- forbid the shape, never
    enumerate the words)."""

    def operands(self) -> tuple:
        """Every operand name this clause reads. Checked at load against the form's `needs:`."""
        return ()

    def own_ledger_operands(self) -> tuple:
        """The operands a clause of form `own_ledger` reads, and `()` for every other form. Walks the
        TYPED FORM, so a caller asking *does this row read its actor's own ledger* never keys on a
        verb name (`decision/options.py::opening_set` is the reader)."""
        return ()

    def command_operands(self) -> tuple:
        """The operands a clause of form `basis` asks under the `command` rule (whom the seat may order), and `()` for every
        other clause. Walks the TYPED FORM, so `VerbRow.commanded_operand` (B21.55, `operand_bags`' reader) never keys on a verb name."""
        return ()

    def entity_operands(self) -> tuple:
        """The operand naming THE THING THE REQUIREMENT IS ABOUT -- what a Candidate's `subject`
        can bind, and nothing else. A Candidate is `(verb, subject, why)` and carries exactly one
        entity (`H-94`/`H-80`), so this is the only operand the person's reading can supply."""
        return ()

    def check(self, reader, binding: dict, observed: list):
        raise NotImplementedError

@requirement_form("existence")
@dataclass(frozen=True)
class Existence(Requirement):
    """§F.24a form 1 -- *existence over an edge kind*, read to cover an OBJECT of a named class
    as well. The widening is argued in `rosters.yaml: requires_forms`, and it is what makes
    §F.24a's own "closes 30 of 32 cells" true of `carry`, `commit` and `dispatch`."""
    of: str
    kind: str

    def operands(self) -> tuple:
        return (self.of,)

    def entity_operands(self) -> tuple:
        return (self.of,)


    def stems(self) -> tuple:
        return ("exists",)

    def check(self, reader, binding, observed):
        subj = _bound(binding, self.of)
        if subj is UNKNOWN:
            return UNKNOWN
        n = _as_number(_observe(reader, subj, f"exists:{self.kind}", observed))
        return UNKNOWN if n is UNKNOWN else n >= 1

@requirement_form("scalar_threshold")
@dataclass(frozen=True)
class ScalarThreshold(Requirement):
    """§F.24a form 2 -- *a computed scalar against a threshold*. `transfer`'s
    `stores(hearth(giver), kind) >= amount` and `determine`'s bench size against its quorum.

    The threshold is EITHER an operand (`transfer`'s `amount`) or a SECOND READ on the same
    entity (`determine`'s `quorum`, a Fixture). Exactly one, checked at load: a cell with both states two thresholds and a cell with
    neither states none."""
    of: str
    scalar: str
    comparator: str = ">="
    key: str = ""
    threshold: str = ""
    threshold_predicate: str = ""

    def __post_init__(self) -> None:
        if bool(self.threshold) == bool(self.threshold_predicate):
            raise SystemExit(
                f"a `scalar_threshold` cell needs exactly one of `threshold:` (an operand) and "
                f"`threshold_predicate:` (a second read); got {self.threshold!r} / "
                f"{self.threshold_predicate!r}")
        if self.comparator not in COMPARATORS:
            raise SystemExit(
                f"comparator {self.comparator!r} is not one of {sorted(COMPARATORS)}. §12.1's "
                "floor is inclusive; a strict comparator is a change to what a precondition can "
                "say and needs a ruling, not a table edit")

    def operands(self) -> tuple:
        return tuple(x for x in (self.of, self.key, self.threshold) if x)

    def entity_operands(self) -> tuple:
        return (self.of,)


    def stems(self) -> tuple:
        return (self.scalar, self.threshold_predicate) if self.threshold_predicate else (self.scalar,)

    def check(self, reader, binding, observed):
        subj = _bound(binding, self.of)
        if subj is UNKNOWN:
            return UNKNOWN
        pred = self.scalar
        if self.key:
            k = _bound(binding, self.key)
            if k is UNKNOWN:
                return UNKNOWN
            pred = f"{self.scalar}:{k}"
        lhs = _as_number(_observe(reader, subj, pred, observed))
        if lhs is UNKNOWN:
            return UNKNOWN
        rhs = (_as_number(_observe(reader, subj, self.threshold_predicate, observed))
               if self.threshold_predicate else _as_number(_bound(binding, self.threshold)))
        if rhs is UNKNOWN:
            return UNKNOWN
        return bool(COMPARATORS[self.comparator](lhs, rhs))

@requirement_form("contain_path")
@dataclass(frozen=True)
class ContainPath(Requirement):
    """§F.24a form 3 -- *path existence in the containment tree*. `move`'s whole cell (§E3 `:408`).

    ⚠ THE ENTITY IS THE DESTINATION, NOT THE ORIGIN. The origin is the actor and is bound from the
    act; a Candidate's `subject` names WHERE, which is the operand a person could hold a belief
    about (*there is no road from here to there*)."""
    of: str
    to: str

    def operands(self) -> tuple:
        return (self.of, self.to)

    def entity_operands(self) -> tuple:
        return (self.to,)


    def stems(self) -> tuple:
        return ("contain.path",)

    def check(self, reader, binding, observed):
        origin, dest = _bound(binding, self.of), _bound(binding, self.to)
        if origin is UNKNOWN or dest is UNKNOWN:
            return UNKNOWN
        v = _observe(reader, origin, f"contain.path:{dest}", observed)
        return UNKNOWN if v is UNKNOWN else bool(v)

@requirement_form("relation")
@dataclass(frozen=True)
class Relation(Requirement):
    """§F.24a form 5 -- *a relation between actor and subject*. `succeed`'s *the actor holds the
    office or estate whose heir is being designated*, and `restore`'s *the actor is present at
    it*. The relation NAME is the cell's; a relation the reader cannot answer is UNKNOWN, so an
    unimplemented one refuses rather than admitting."""
    of: str
    relation: str

    # ⚠ v10 PC-10b (H-240 route (1)): A RELATION MAY NAME ITS SECOND SIDE. A bare `relation:` is asked of
    # `of` and the ACTOR, as every relation before PC-10b was (`held_by:<actor>`). A relation spelt
    # `<stem>:<operand>` is asked of `of` and THAT OPERAND, and the predicate carries the operand's NAME
    # beside its value -- `names:to:<id>` -- because the reader answers it per name (the `names` stem
    # reads the content key `record_sourced_operands` maps for the operand). Only a stem in
    # `OPERAND_NAMED_STEMS` may be spelt so, and such a stem MUST be: a `with:to` would read `with:to:<id>`,
    # which no reader answers, and a bare `names` would name no key. The operand is a closed-roster member
    # inside the form's `needs:`, checked by `_build_clause` like any operand the cell binds.
    def _parts(self) -> tuple:
        stem, sep, operand = self.relation.partition(":")
        return stem, (operand if sep else "")

    def __post_init__(self) -> None:
        stem, operand = self._parts()
        if (stem in OPERAND_NAMED_STEMS) != bool(operand):
            raise SystemExit(
                f"relation {self.relation!r}: a stem in {sorted(OPERAND_NAMED_STEMS)} is spelt "
                "`<stem>:<operand>` and every other stem bare -- the operand-named shape reads "
                "`<stem>:<operand>:<value>`, which only those stems' reader answers")

    def operands(self) -> tuple:
        return (self.of, self._parts()[1] or "actor")

    def entity_operands(self) -> tuple:
        return (self.of,)


    def stems(self) -> tuple:
        return (self._parts()[0],)

    def check(self, reader, binding, observed):
        stem, operand = self._parts()
        subj, other = _bound(binding, self.of), _bound(binding, operand or "actor")
        if subj is UNKNOWN or other is UNKNOWN:
            return UNKNOWN
        pred = f"{stem}:{operand}:{other}" if operand else f"{stem}:{other}"
        v = _observe(reader, subj, pred, observed)
        return UNKNOWN if v is UNKNOWN else bool(v)

@requirement_form("own_ledger")
@dataclass(frozen=True)
class OwnLedger(Requirement):
    """§F.24a form 6 -- *membership in the ACTOR'S OWN ledger*.

    `tell`'s *the teller holds a claim on the subject* (§E3 `:417`). §B.2's corrected row (`F8`):
    *"the fold may ask the ACTOR'S OWN ledger ... and no other."* That carve-out is what licenses
    a resolver-side clause to read a ledger at all, and `WorldReader` makes it structural rather
    than promised -- it is constructed with one actor and can name no other person's claims.

    ⚠ IT READS WHETHER THE CLAIM IS HELD, NEVER WHETHER IT IS TRUE, which is the whole of `T3`.
    A liar and a mistaken witness both pass it, and the distortion lands at the receiver's
    WITNESS deposit."""
    of: str

    def operands(self) -> tuple:
        return (self.of,)

    def entity_operands(self) -> tuple:
        return (self.of,)

    def own_ledger_operands(self) -> tuple:
        return (self.of,)

    def stems(self) -> tuple:
        return ("claim.held",)

    def check(self, reader, binding, observed):
        subj = _bound(binding, self.of)
        if subj is UNKNOWN:
            return UNKNOWN
        v = _observe(reader, subj, "claim.held", observed)
        return UNKNOWN if v is UNKNOWN else bool(v)

@requirement_form("basis")
@dataclass(frozen=True)
class Basis(Requirement):
    """§F.24a form 7 -- *a basis lookup on the exercised seat* (`04_CODE_ARCHITECTURE.md:1144`),
    (U7-remit). It is in the closed roster (`rosters.yaml: requires_forms`, `needs: [subject,
    from, to]`); no form, operand or combinator is added beyond the grammar's seventh form. The
    vocabulary it adds is two STEMS, below.

    WHY THE FORM EXISTS. The remit verbs (`requisition`, `issue`, `determine`) read *"a predicate
    reading `via.scope`"* and also need OPERANDS a computed act can carry -- `kind`/`amount`, the
    executor `to` -- which only a TYPED cell earns (`decision/options.py::operands_for` returns `{}`
    for an untyped row). A predicate beside a typed cell is two owners of one cell
    (`test_wa_one_owner_...`, `give`'s and `oblige`'s notes), so without this form the choice would
    be *operands or the seat, never both*.

    THE SEAT IS STRUCTURAL, NOT AN OPERAND -- as `04_VERBS.md`'s determine row records (⑵: *"the
    conjunct binds `subject`; the actor is the acting person by construction and needs no
    operand"*). `Act.via` is to the binding what `Act.actor` is: carried by the Act itself,
    never by the payload as a binding (`H-134`: a Candidate formed among several seats repeats it
    on the payload as an id discriminator, which `binding_of` drops; see `VIA`), and put into the
    binding by `binding_of`'s `via=` (`04:120` AX-1, *"a seat
    enters through `Act.via`"*). `via` is NOT a `requires_operands` member and this form does not
    make it one -- coining it would be *"filling `H-94` by keyword argument"*. An act exercising NO
    seat binds no `via`, and the clause is UNKNOWN, which the fold refuses (§42.2): that is the
    plan's own falsifier for `19`, *"any of the five executing with `via=None`"*, made structural.

    THE PREDICATE CARRIES THE SEAT: `f"{basis}:{via}"`, the way `Relation` carries the actor
    (`held_by:<actor>`). So an Observation of it -- deposited at WITNESS like any other read (`W-B`)
    -- is an ABSOLUTE fact about one seat and one subject (*`off_duke`'s purview does not reach
    `R`*), never a seat-relative one a later reader would misapply to a different seat.

    `basis:` NAMES WHICH SEAT RULE IS ASKED, and the rule is the WRITE GATE'S OWN, never a copy
    (`state/gate.py` -- `_req_confer`/`may_fill`'s one-owner shape): `purview` is ruling (4),
    `purview_reaches` over the subject's place (`04:330`'s *"purview is asked of the seat exercised,
    never the actor"*); `scope` (v12 B24a.04, CR-60) is `sits_over` over the same place, the bench's ground (`Office.scope_rung`), which a church seat
    carries wider than its rung (`open_case` asks it; `arrest`, `seize` and `issue` keep `purview`); `bench` is `may_determine`, the `determination` basis's own predicate.
    `purview_or_occupation` (B23.04, v14 f5 D-18; GOVERN-047) is `purview` OR the seat's faction occupies the subject (`world_q.occupying_faction` with `unheld=True`, the one
    owner of occupation, as `_seize_rung` asks it): `seize_place`'s authority, so the precondition stops refusing what the effect admits. WORLD-ONLY for `command`'s reason
    (who stands where NOW is the world's to decide; a deposited stale reading would stop a later seizure from being formed on).
    `command` (B21.20, A-22) is `world_q.commands`: whom the seat may order (the sworn, the holder of a seat it may
    revoke, an unseated person in its land), which is not the purview of the person's place. Each is
    a `REQUIRES_STEMS` member, so a misspelt rule refuses at load rather than reading UNKNOWN forever.

    ⚠ OCCUPANCY IS ELIGIBILITY'S, NOT THIS FORM'S -- except where the gate's own predicate asks it.
    `purview` reads the seat's authority only; that the actor SITS in `via` is `_eligible`'s `remit:`
    branch (`seat_hold`), which every row using this form admits through. `requisition`'s second
    alternative, `presence:<rung>`, declines unconditionally today (`H-75`); the day it admits, a
    `purview` read would have to ask `seat_hold` too, and this sentence is where that is written.
    `bench` does ask it, because `may_determine` is the gate's whole test and is taken whole.

    ⚠ PERSON-SIDE the seat is the one `decision/options.py::seat_of` names (`exercised_seat` for a
    one-seat Candidate), passed to the same
    `binding_of` (`epistemic.belief_contradicts`), so §F1 clause 4 asks the cell the fold asks: a
    person who has watched `off_duke`'s requisition of `R` refused holds `(R, purview:off_duke, False)` and
    stops forming it -- a belief, not a world read (`LedgerReader`)."""
    of: str
    basis: str

    def operands(self) -> tuple:
        return (self.of,)

    def command_operands(self) -> tuple:
        return (self.of,) if self.basis == "command" else ()

    def entity_operands(self) -> tuple:
        return (self.of,)

    def stems(self) -> tuple:
        return (self.basis,)

    def check(self, reader, binding, observed):
        subj, seat = _bound(binding, self.of), _bound(binding, VIA)
        if subj is UNKNOWN or seat is UNKNOWN:
            return UNKNOWN
        v = _observe(reader, subj, f"{self.basis}:{seat}", observed)
        return UNKNOWN if v is UNKNOWN else bool(v)

@dataclass(frozen=True)
class AllOf(Requirement):
    """CONJUNCTION, AND IT IS NOT AN EIGHTH FORM. `restore`'s cell is *the site exists AND the
    actor is present at it*; `confer`'s and `revoke`'s carry an `and` too. §F.24a enumerated the
    ATOMS -- the `and` was already in the cells it read.

    ⚠ THREE-VALUED, AND FALSE DOMINATES UNKNOWN. One known-false conjunct makes the conjunction
    known-false even if a sibling is unreadable, which is what lets §F1 clause 4 fire on a person
    who knows one half of a requirement fails. Collapsing to UNKNOWN there would drop the
    contradiction, which is the under-refusal `G4` weighs equally with an invention."""
    clauses: tuple

    def operands(self) -> tuple:
        return tuple(dict.fromkeys(o for c in self.clauses for o in c.operands()))

    def entity_operands(self) -> tuple:
        return tuple(dict.fromkeys(o for c in self.clauses for o in c.entity_operands()))

    def own_ledger_operands(self) -> tuple:
        return tuple(dict.fromkeys(o for c in self.clauses for o in c.own_ledger_operands()))

    def command_operands(self) -> tuple:
        return tuple(dict.fromkeys(o for c in self.clauses for o in c.command_operands()))

    def needs(self) -> frozenset:
        return frozenset().union(*(c.needs() for c in self.clauses)) if self.clauses else frozenset()

    def stems(self) -> tuple:
        return tuple(x for c in self.clauses for x in c.stems())

    def check(self, reader, binding, observed):
        return self.decide(reader, binding, observed)[0]

    def decide(self, reader, binding, observed) -> tuple:
        """`(value, index)` -- `check`'s verdict and the position of the clause that DECIDED it:
        the first False, else the first UNKNOWN, else `None` (True). The
        per-conjunct half of `04 §B.13` invariant 4 needs to know WHICH conjunct refused, and this
        is `check`'s own loop returning what it already knew -- one body, so the reads, their order
        and the short-circuit on False are exactly `check`'s (a second loop could observe
        differently and move every Event's `observed`)."""
        unknown_at = None
        for i, c in enumerate(self.clauses):
            r = c.check(reader, binding, observed)
            if r is False:
                return False, i
            if r is UNKNOWN and unknown_at is None:
                unknown_at = i
        return (True, None) if unknown_at is None else (UNKNOWN, unknown_at)

@dataclass(frozen=True)
class TypedRequires:
    """ONE `requires_typed:` CELL -- the clause tree, and nothing else.

    ⚠ THE CELL CARRIES NO OPERAND DEFAULTS (the one-owner half of `H-94`): a default filled INSIDE
    `evaluate`, at the FOLD, would give the value two homes and let the fold ADMIT a `transfer` on
    operands the cell invented while `_eff_transfer` raised on the same operands being absent from
    the payload -- a precondition and an effect reading different acts. The values live in
    `DEFAULT_FIXTURES` (`default_store_kind`, `default_transfer_amount`), where the person derives
    them and the act CARRIES them.

    ⚠ `names` -- THE CELL'S TOP-LEVEL CONJUNCTS, NAMED, one per clause of a
    top-level `all:` (or one for a single clause), `None` where a clause carries no `conjunct:`. They
    exist for ONE reader, the keyed `emits_on_refusal:` (`data/verbs.py`, loader invariant 4's
    per-conjunct half), which maps each name to the refusal kind that conjunct emits; the loader
    refuses a name on a row that keys nothing to it, so a name is never a dead label (`ID-13`)."""
    requirement: Requirement
    names: tuple = ()

    def conjuncts(self) -> tuple:
        """The named top-level conjuncts, in order, `None`s dropped."""
        return tuple(n for n in self.names if n is not None)

    def known_person_operands(self) -> tuple:
        """The `known_person_operands` members this cell BINDS, where it binds `subject` too, so the
        topic and the person addressed are different operands (`issue`'s `terms` conjunct binds
        `subject`). Empty for a cell binding `to`
        without `subject` (`petition`): there `to` is what the act is about, the referent.
        `decision/options.py::operand_bags` fans these over known persons;
        `data/verbs.py::act_key` puts them in the act's id, since one topic now forms several acts."""
        bound = self.operands()
        if "subject" not in bound:
            return ()
        return tuple(n for n in KNOWN_PERSON_OPERANDS if n in bound and n != "subject")

    def named_own_ledger_operands(self) -> tuple:
        """The operands of the `own_ledger` clauses that carry a `conjunct:` NAME, in order.

        A NAMED own-ledger conjunct is a row declaring that *holding
        something about the operand* is a clause of its own, keyed to its own refusal (`tell`'s
        `holds`). `decision/options.py::opening_set` reads it to carry what the actor would SAY and
        to decline a Candidate with nothing to say. An unnamed one (`survey`, `reconstruct`) only
        asks whether a claim is held and carries nothing. Read off the data, never a verb name."""
        req = self.requirement
        clauses = req.clauses if isinstance(req, AllOf) else (req,)
        return tuple(dict.fromkeys(o for n, c in zip(self.names, clauses) if n is not None
                                   for o in c.own_ledger_operands()))

    def decide(self, reader, binding, observed) -> tuple:
        """`(value, failed)` -- the verdict and the NAME of the conjunct that decided a non-True one
        (`None` if True or unnamed). A top-level `AllOf` reports its deciding clause by position,
        which `names` turns into the name; a single clause decides alone. Nested conjunctions are
        one conjunct of their parent: only the top level is named."""
        req = self.requirement
        if isinstance(req, AllOf):
            value, i = req.decide(reader, binding, observed)
        else:
            value = req.check(reader, binding, observed)
            i = None if value is True else 0
        name = self.names[i] if i is not None and i < len(self.names) else None
        return value, name

    def operands(self) -> tuple:
        return self.requirement.operands()

    def entity_operands(self) -> tuple:
        return self.requirement.entity_operands()

    def own_ledger_operands(self) -> tuple:
        return self.requirement.own_ledger_operands()

    def command_operands(self) -> tuple:
        return self.requirement.command_operands()

    def needs(self) -> frozenset:
        return self.requirement.needs()

    def stems(self) -> tuple:
        """Delegated like every other accessor here, so the load-time stem closure sees a cell's
        stems whether it is asked of the wrapper or of the clause tree (§8: one owner)."""
        return self.requirement.stems()

    def check(self, reader, binding, observed):
        return self.requirement.check(reader, binding, observed)

def _observe(reader, subject, predicate: str, observed: list):
    v = reader.read(subject, predicate)
    observed.append(Observation(subject, predicate, v))
    return v

def evaluate(req: Optional[TypedRequires], reader, binding: dict) -> Verdict:
    """THE ONE EVALUATOR. `Verdict(value in {True, False, UNKNOWN}, observed)`.

    An UNTYPED verb is UNKNOWN to every reader -- not True, and not False. That is what makes
    `belief_contradicts` return *not contradicted* for one (§F1's asymmetry) while the fold still
    REFUSES one whose predicate is missing (§42.2's polarity). The same value, read with the two
    polarities the two sites actually have."""
    if req is None:
        return Verdict(UNKNOWN, ())
    # ⚠ THE BINDING IS THE CALLER'S AND THE CELL CONTRIBUTES NOTHING TO IT: an operand the ACT did
    # not carry is not supplied here. An unsupplied operand is UNKNOWN, and UNKNOWN refuses in the
    # fold and does not contradict for the person, which is the polarity pair the rest of this
    # block is built on.
    b = {k: v for k, v in (binding or {}).items() if v is not None}
    observed: list = []
    # `decide`, not `check` -- the same reads in the same order (`AllOf.check` IS `decide`'s
    # first half), plus the name of the conjunct that decided a refusal, for `refusal_for`.
    value, failed = req.decide(reader, b, observed)
    return Verdict(value, tuple(observed), failed)

def binding_of(actor: str, operands: dict, via: Optional[str] = None) -> dict:
    """THE ONE BINDING. An actor, plus the operands something carries -- and BOTH READERS BUILD IT
    HERE (`W-C`): the person and the fold evaluate the same cell over the same bag, with no second,
    undeclared decision about WHOSE granary a requirement is about (§54 item 7 says
    `hearth(GIVER)`, and the giver is the actor, never the referent).

    There is nothing to rebind: `operands_for` derives every operand the cell names, the act
    CARRIES them, and both sides pass the same bag through here. `actor` is the one operand that
    is never carried, because it is structural on both sides -- `Act.actor` for the fold, `p.id`
    for the person -- and a copy of it on the payload would be a second home for a fact the Act
    already holds (`ID-2`).

    Operands outside `requires_operands` are dropped: a payload is also where `record`, `stages`,
    `venue`, `harm` and `said` (a telling's `Said`, set at CHOOSE by `opening_set` and read by WITNESS)
    ride, and the grammar's vocabulary is closed -- `said` is a non-scalar the grammar never reads.

    ⚠ `via=` -- THE SEAT THE ACT EXERCISES, STRUCTURAL ON BOTH SIDES FOR THE
    REASON `actor` IS: `Act.via` for the fold (`binding_from_act`), `st` (the seat `opening_set` formed
    the Candidate for, which `seat_of` reads back onto `Act.via`) for the person
    (`epistemic.belief_contradicts`). It is read by one form, `Basis` (§F.24a form 7), and
    is added only when there is one, so a `basis` clause over a seatless act reads UNKNOWN. It is never taken from the payload: `via` is not an
    operand, and a payload key of that name would be dropped by the filter above like any other."""
    out = {"actor": actor,
           **{k: v for k, v in (operands or {}).items() if k in REQUIRES_OPERANDS}}
    if via is not None:
        out[VIA] = via
    return out

def binding_from_act(a) -> dict:
    """THE RESOLVER'S BINDING -- `Act.payload`, plus the actor.

    ⚠ THE BINDING CAN STILL BE INCOMPLETE. A COMPUTED act carries the operands its verb's cell
    names, because a Candidate that could not bind them is never formed. A HAND-BUILT act still binds
    whatever its author put on the payload, and an author who omits one still gets UNKNOWN and a
    refusal -- which is the polarity §42.2 wants and the reason this is not asserted here."""
    return binding_of(a.actor,
                      a.payload if isinstance(getattr(a, "payload", None), dict) else {},
                      getattr(a, "via", None))

# `WorldReader` and `LedgerReader` -- the two dispatchers `read()` on the stems below -- live in
# `queries/world_q.py` and `queries/person_q.py`, not here (see this module's docstring). `REQUIRES_STEMS` is the closed vocabulary
# `_require_known_stem` (below) checks a cell's stems against at LOAD; `WorldReader.read`'s own
# `if stem ==` chain is a separate, hand-written dispatcher over the same names -- the two are not
# generated from one another, so a stem added here without a matching branch there still loads
# clean and reads UNKNOWN forever. `LEDGER_DERIVED_STEMS` is read at the WITNESS deposit site in
# `loop/witness.py` and `data/goals.py`, which import it back from here.

# THE STEMS `WorldReader.read`/`LedgerReader.read` DISPATCH ON. The two readers below are the
# only consumers.
#
# ⚠ WHY THIS EXISTS: THE GRAMMAR CLOSES ON FORM AND OPERAND NAMES AND ALSO ON THE STRINGS THAT
# ACTUALLY SELECT THE PREDICATE. `Existence.kind`, `ScalarThreshold.scalar`/`threshold_predicate`
# and `Relation.relation` are what `read` dispatches on, and an unrecognised one would fall
# through to `return UNKNOWN` forever: `kind: Commit` for `commit`, or `relation: present-at`
# for `present_at`, would load clean, evaluate UNKNOWN in every world, and the fold would refuse
# the verb everywhere -- indistinguishable from `H-94`'s honest operand famine. A typo and a design
# gap must not be indistinguishable, which is the silent-wrong-answer shape this file refuses
# everywhere else.
# ⚠ FOUR MORE, EACH A QUESTION A REMIT VERB'S CELL ASKS AND NONE A NEW FORM:
# `purview` and `bench` are `Basis`'s (§F.24a form 7) two seat rules -- ruling (4)'s purview and the
# `determination` basis's bench, each the write gate's own predicate read early; `bench.size` and
# `quorum` are `determine`'s quorum conjunct, a `scalar_threshold` (form 2) of the bench's size
# against a SECOND READ, so no operand is added to `cardinality` (the
# widening `21_RECONCILIATION.md` A.1 struck). `WorldReader.read` answers all four.
# ⚠ `with` (`ED-IN-0282`): `relation` (form 5) asked of TWO PERSONS --
# *are `of` and the actor in the same place* -- the person-to-person co-location stem `give`'s
# `requires_typed_note` records as the cell waiting for it. `WorldReader.read` answers it through
# `world_q.place_of`; the person side never does (`WORLD_ONLY_STEMS`, below).
# roster-exempt: MECHANISM. These are the grammar's own predicate stems -- what a REQUIREMENT MAY
# ASK -- not the game's vocabulary; `rosters.yaml` says what the world contains.
# ⚠ v9 PC-06 K-3 (`H-85`): TWO STEMS, NOT OPERANDS (`requires_operands` stays closed): `thread_sensitivity`, the actor's own `Person.thread_sensitivity`, and `thread_sensitivity.gate`,
# the SECOND READ it is held against (`Fixtures thread_sensitivity_gate`) -- `determine`'s `bench.size`
# against `quorum`'s shape. Both are `SENSITIVITY_STEMS` (below).
# THE STEMS A PERSON ANSWERS OF HIMSELF, WITH NO LEDGER AND NO WORLD (v9 PC-06 K-3): his own Thread
# Sensitivity and the gate it is held against. `queries/person_q.py::OwnStateReader` is their ONE
# answerer; the fold's `WorldReader` delegates to it for the person the act names, and the person's
# own formation asks it of himself (`decision/options.py::opening_set`), so the two sides cannot read
# the value differently. They are also WORLD-ONLY to a ledger (`WORLD_ONLY_STEMS`): a witness to a
# reading sees the act, never the number, and the gate is a constant nobody needs told.
# MECHANISM, as `REQUIRES_STEMS` is -- which of the grammar's own predicates a person answers of
# himself, not vocabulary the world contains.
# [ASSUMPTION; medium; Jordan to correct; revert: `OWN_STATE_STEMS = SENSITIVITY_STEMS`] B10.59 (the offer's reader): the two
# stems above are `SENSITIVITY_STEMS`, the ones with no other reader at all. `OWN_STATE_STEMS` is every stem `OwnStateReader`
# answers: those two, and three the world's reader answers too, which the person answers of himself where he is the actor --
# `held_by` (his own live `hold` Tenures), `dispute` (his own judgement of a man's deeds, `person_q.holds_dispute`) and
# `individual` (asked of the actor). Their classification is unchanged: `held_by` stays a CELL stem, `dispute` and
# `individual` stay WORLD-ONLY. There is no `capability` stem and none is added: a skill never gates an act.
SENSITIVITY_STEMS = frozenset({"thread_sensitivity", "thread_sensitivity.gate"})
OWN_STATE_STEMS = SENSITIVITY_STEMS | frozenset({"held_by", "dispute", "individual"})

# ⚠ v9 IN-59 (b) (RS-26, the AUDIENCE half of the access gate): `audience`: `relation` (form 5)
# asked of a DESTINATION RUNG and the actor, `with`'s shape -- *may the actor enter this place* --
# on `move` and `migrate`. `WorldReader.read` answers it through `world_q.admits_audience`; WORLD-ONLY
# (below), so the person forms the Candidate and the fold refuses. One stem; no form, no operand.
# ⚠ v10 REM-29 (B10-06, `-08` AM-A-15): `room`: `relation` (form 5) asked of a DESTINATION RUNG
# and the actor, `audience`'s shape -- *is there room under this rung for the actor* (RR-2's throttle,
# `migrate`'s `room` conjunct). `WorldReader.read` answers it through `world_q.has_room`, the one owner
# `_eff_migrate` also calls. NOT world-only and NOT ledger-derived, so it is a `CELL_STEMS` member: the
# refusal's read `(dest, "room:<actor>", False)` rides `Event.observed`, WITNESS deposits it to the
# actor at `observation_deposit_mode: actor`, and `LedgerReader.read` answers the same cell from that
# claim, so §F1 clause 4 (`epistemic.belief_contradicts`) declines his next `migrate` there. One stem;
# no form, no operand.
# ⚠ B22.19 (`14_VERBS_MILITARY_C` Edit 2): `muster_room` and `surplus`: `relation` (form 5) asked of an ARMY RECORD and the actor, `room`'s shape -- *has the army room to raise more men
# under its doctrine, from cohorts the actor's seat may levy*, and *has it men to spare*. `WorldReader.read` answers both through `world_q.army_state`, the one reader of the army as its
# commander may command it (the module's `options`: `armyrecord.options`' `muster_room` and `surplus`). Neither is world-only and neither ledger-derived, so each is a `CELL_STEMS` member:
# the refusal's read `(army, "muster_room:<actor>", False)` rides `Event.observed`, WITNESS deposits it to the actor, and his ledger answers the next formation from it. No form, no operand.
# ⚠ B22.25 (`14_VERBS_MILITARY_D` Edit 2): FOUR MORE OF THE SAME SHAPE, `unformed`, `unassigned`, `understrength` and `off_doctrine`, answered by the same `army_state` -- *has the army trained troops
# enough for a unit their kind lacks, trained troops to put in the units it has, a unit too weak to stand, a unit off its doctrine (or a footing not the one its faction's war wants)*. The six are named once, here
# (`ARMY_STATE_STEMS`); `rosters.yaml: army_asks` says which verb asks which, at formation and in the effect, never as a typed conjunct (G-04: a clause carries no waiver for a spoken command).
ARMY_STATE_STEMS = ("muster_room", "surplus", "unformed", "unassigned", "understrength", "off_doctrine")
# ⚠ v10 CP-T03-01 (B10-11): `individual`: `relation` (form 5) asked of ONE PERSON, `with`'s shape
# -- *is `of` a single person, not a cohort* (`Person.is_cohort`, `weight > 1`, one owner in
# `state/carriers.py`). The relation's second argument (the actor) is not read. `WorldReader.read` answers
# it; WORLD-ONLY (below), because a weight can fall and whether a person is an individual NOW is the world's
# to decide -- a CELL stem would have WITNESS deposit an `individual:<actor>` reading into every witness's
# ledger. One stem; no form, no operand, no second meaning of an existing one.
# ⚠ v10 PC-10b (B10-11; H-240 route (1)): `names`: `relation` (form 5) asked of a RECORD and ONE
# NAMED OPERAND -- *does the Record `of` name this operand's value, under the content key its kind maps
# for that operand* (`rosters.yaml: record_sourced_operands`, the one map of what a document says; no
# second key list). Spelt `names:<operand>` (`Relation`'s operand-named shape, `OPERAND_NAMED_STEMS`
# below): `accept` asks `names:to` (its Record's `challenger` is the opponent) and `names:actor` (its
# `terms` is the acceptor). `WorldReader.read` answers it through `world_q.record_names`. NOT A SECOND
# COPY OF A RELATION: no other stem reads a Record's content (`held_by` reads a `hold` edge, `exists` a
# kind, `claim.held` the actor's ledger), and the person-side readers of the same map
# (`decision/options.py::_content_answer`) DERIVE operands, they ask nothing of the fold. WORLD-ONLY (below).
# ⚠ v11 CR-87 (B10-11; the DISPUTE, `ED-IN-0337`): `dispute`: `relation` (form 5) asked of a PERSON and the
# actor -- *does the actor hold a wrong `of` did him* (`queries/person_q.py::holds_dispute`, the one owner: since B21d.05, CR-88 (4), the
# deed half of `grievance_against` above zero -- each distinct deed his pursuits, kin and holdings score against him, firmed by its distinct
# origins; a deed he approves cancels none, a told repeat adds nothing). `challenge`'s conjunct: a duel settles a
# dispute, so a man challenges only one he holds a wrong against. `WorldReader.read` answers it off the ACTOR'S OWN
# ledger (`claim.held`'s F8 carve-out). WORLD-ONLY (below), for `names`' reason: a witness's ledger must not gain a
# `dispute:<actor>` reading from a refusal it saw. One stem; no form.
# ⚠ v12 B11.17 (`08_FI_04` §4): `stage_open`: `relation` (form 5) asked of a RECORD -- *has a declared stage of `of`
# not yet matured*, `state/attribution.py::a_stage_unmatured`, the one owner, with a Record that declares no stage
# open (nothing of it can lapse). `comply`'s conjunct: a writ ends when its last declared stage matures, so a
# lapsed writ is answered by no `comply`. `WorldReader.read` answers it; WORLD-ONLY (below), for `with`'s reason: which
# stages have ripened changes with MATTER, so a witness's ledger must not hold a `stage_open:<actor>` reading.
# The relation's second argument (the actor) is not read. One stem; no form, no operand.
# ⚠ B21.63 (`16_PESSIMIST_FA_B` edit 3): `admitted`: `relation` (form 5) asked of a PROPOSITION and the actor -- *may the actor's `commit` to
# it stand as a joining* (`queries/world_q.py::admitted_to`, the one owner): true for any Proposition that is no rostered faction's, for a
# faction nobody belongs to yet, for one the actor already belongs to, or where an admission stands (a member who may admit has `commit`ted to
# an `OUGHT` naming the actor and the faction) and no incompatible faction holds him. `commit`'s second conjunct. WORLD-ONLY (below), `names`'
# reason: who may admit and who belongs where is the world's to decide NOW, and a CELL stem would deposit an `admitted:<actor>` reading into every
# witness's ledger from each refused `commit`. The person forms the Candidate and the fold refuses it (`commitment.refused`). One stem; no form.
# ⚠ v12 B21b.01 (IN-36 (a), A-103): `march.nth` and `march.cap`, `declared.votes`/`declared.quorum`'s pair: `scalar_threshold` (form 2) of the count of this
# season's admitted marches into the subject's territory, WITH the one asked (`march.nth`), `<=` a SECOND READ, the cap (`march.cap`, `Fixtures march_cap_per_territory`).
# Both read 0 where the cap is 0 or None, so `0 <= 0` holds and nothing is counted. `WorldReader.read` answers `march.nth` through `world_q.marches_into`, the one owner, and `march.cap` from the fixture;
# WORLD-ONLY (below), `declared.votes`' reason: the count changes with every march a lap logs, so a witness's ledger must not hold one as a belief. No form, no operand.
# ⚠ v12 B12b.42 (`16_PESSIMIST_SE_A` edit 4): `ration.taken` and `ration.asked`, `march.nth`/`march.cap`'s shape: `scalar_threshold` (form 2) of the units the larder ladder gives the subject cohort
# (`taken`) `>=` the units it wants (`asked`), so the cell admits `tend` on a cohort whose unfed gap (`asked - taken`) is 0. `WorldReader.read` answers both through `world_q.cohort_ration`, the one owner;
# WORLD-ONLY (below), `march.nth`'s reason: what the larder gives changes with every transfer and every season, so a witness's ledger must not hold it as a belief. No form, no operand.
# ⚠ v12 B12c.25 (CP-T08-04): `makeable:<kind>`, `scalar_threshold` (form 2) of how many units of `<kind>` the Site `of` can make now (`world_q.makeable`, the one owner: the recipe's workshop kind, its condition floor
# and the rung's inputs), `>=` the `amount` asked -- `craft`'s whole cell beside `existence` and `present_at`. WORLD-ONLY (below), `ration.taken`'s reason. No form, no operand.
# ⚠ v12 B24a.01 (CR-58): `consent`: `relation` (form 5) asked of the act's SUBJECT and the actor -- *does the actor hold the council's count this
# object's cession or requisition needs* (`queries/world_q.py::consented`, the one owner): true for a subject that is no rung of a kind
# `rosters.yaml: consent_acts` lists, else a live `resolution` naming it is the actor's, held or heard of (v18, `world_q.consented`) (`confirming_resolutions`, CR-36's reader). A cell
# carries it as the conjunct `licence` where the act is consent-gated; the stem is blind to the verb. WORLD-ONLY (below), `names`' reason: who holds
# which resolution NOW is the world's to decide, and a CELL stem would deposit a `consent:<actor>` reading into every witness's ledger from a
# refused `give`. The person forms the Candidate and the fold refuses it (`<verb>.unlicensed`). One stem; no form, no operand.
# ⚠ v12 B24a.05 (CR-61): `case_file`: `relation` (form 5) asked of the act's SUBJECT (the matter) -- *is the case file the matter's docket item names still held*
# (`queries/world_q.py::case_file_held`, the one owner). `determine`'s fifth conjunct, `case`. WORLD-ONLY (below), `consent`'s reason: whether a file was burned is the world's
# to decide and no witness's belief to hold. One stem; no form, no operand.
# ⚠ v12 B25.28: `untied`: `relation` (form 5) asked of the act's `to` and the actor -- *has the actor NO live `tie` to him* (`queries/world_q.py::tie_live`, negated, the one owner). `tie`'s `already` conjunct. The
# grammar has no `not`, so the absence is the stem's own name (`case_file`'s and `stage_open`'s shape). WORLD-ONLY (below), `case_file`'s reason: whether a bond is live NOW is the world's to decide and no witness's belief to
# hold. One stem; no form, no operand.
# ⚠ v12 B25.16: `reads_otherwise`: `relation` (form 5) asked of the act's SUBJECT (a writ) and the actor -- *does the actor read the writ's terms otherwise* (the terms name a
# Proposition and his own ledger's newest claim on its cell holds another value; `queries/world_q.py::construal`, the one owner). `construe`'s third conjunct: S2B §2's steps
# 1-2 asked before the draw, so a refused act costs no draw. WORLD-ONLY (below): the terms' value is the writ's, which his ledger need not hold. One stem; no form, no operand.
# Named once (`READS_OTHERWISE_STEM`) for this roster pair and the obstacle's row test (`sigma._construes`); the reader's branch (`world_q.WorldReader.read`) spells the literal, which the stem closure reads.
READS_OTHERWISE_STEM = "reads_otherwise"
# ⚠ ED-FA-0059: `awaiting`: `relation` (form 5) asked of the act's SUBJECT (a writ) and the actor -- *is it addressed to him and has he not answered it*. `comply`'s, `evade / defy`'s and
# `construe`'s conjunct, so an order is answered only by the man it names and once. WORLD-ONLY (below): the person forms only on the writs `world_q.writs_addressed` stamps.
# ⚠ v12 B27.01 (ACQ edit 5, PRES §4.4-§4.5): `sitting` and `fresh`, two `relation` (form 5) stems asked of the act's SUBJECT alone (the actor is not read), `case_file`'s shape. `sitting` --
# *has the bench NOT yet failed this matter at the sitting its docket item is heard at*: the case file carries no `failed` stage at or after the tick its Date fired
# (`queries/world_q.py::sitting_asked`), `determine`'s sixth conjunct. `fresh` -- *is the matter free to be put before a room again*: no `dismissed` stage names it and no `matter.lapsed` Event cites
# its docket item, within `docket_lapse` seasons (`world_q.reopening_barred`, the one owner), `open_case`'s and `carry`'s last conjunct; the act that carries `new_items` is read with `fresh` waived
# (`WorldReader`'s `waived`, `loop/resolve.py::_admits`: a typed conjunct cannot ask about the act's own payload, `04` §F.24a). Both WORLD-ONLY (below), `case_file`'s reason.
# ⚠ v17 REFUSE/2 (`12_verbs.md` W1 step 2): FOUR `relation` (form 5) stems, each asked before the dice or the fight.
# `at_liberty`, of ONE PERSON (the second side is not read) -- *is `of` not in custody* (`state/carriers.py::in_custody`, the one owner): the four army orders anyone may give as himself (H-293), asked
# of the actor. `answerable`, of a `challenge` and the actor -- *is it still his to answer* (`world_q.challenge_open`, WAR/1's one reading). `forgivable`, of any referent and the actor -- *does he hold a
# row or a wrong against it* (`world_q.holds_against`, the effect's own question), `forgive`'s first cell. `holdable`, of a person and the actor -- *would some seat hold him, taken
# through the exercised seat* (`world_q.custody_seat`): `capture`'s, asked before a fight that cannot be undone. All WORLD-ONLY (below), `individual`'s and `dispute`'s reason: who is in custody, a
# paper's state and the actor's own grievances are no belief a witness should hold from a refusal he saw. No form, no operand.
# ⚠ v17 REFUSE/3 (`12_verbs.md` W1; VD 07 `transfer`): `keeps`, `relation` (form 5) of a store's rung and the actor -- *may he give out of it* (`world_q.keeps_store`: he holds it, lives there, or
# governs it through the exercised seat). WORLD-ONLY (below), as `purview_or_occupation`: who lives where and who sits over it is the world's.
# roster-exempt: MECHANISM. The grammar's own predicate stems (what a REQUIREMENT MAY ASK), not the game's vocabulary; `rosters.yaml` says what the world contains.
REQUIRES_STEMS = frozenset({
    "exists", "stores", "condition", "contain.path", "held_by", "present_at",
    "claim.held", "rank", "purview", "purview_or_occupation", "scope", "command", "bench", "bench.size", "quorum", "with", "audience", "room",
    "individual", "names", "dispute", "stage_open", "admitted",
    "march.nth", "march.cap", "ration.asked", "ration.taken", "makeable", "consent", "case_file", "sitting", "fresh", "untied", "awaiting", READS_OTHERWISE_STEM,
    "at_liberty", "answerable", "forgivable", "holdable", "keeps",
}) | OWN_STATE_STEMS | frozenset(ARMY_STATE_STEMS)

# THE STEMS A `relation` CELL SPELLS `<stem>:<operand>` (v10 PC-10b): asked of `of` and the named operand,
# read `<stem>:<operand>:<value>` (`Relation`). Every other relation stem is asked of `of` and the actor.
# roster-exempt: MECHANISM, as `REQUIRES_STEMS` -- which grammar stems take an operand name, not vocabulary.
OPERAND_NAMED_STEMS = frozenset({"names"})

# THE STEMS THE PERSON-SIDE READER NEVER ANSWERS: `queries/person_q.py::LedgerReader.read` returns
# UNKNOWN for them whatever the ledger holds, so §F1 clause 4 never declines on them. `with` asks
# where another person is NOW, which a ledger cannot hold current: the fold reads it
# (`Observation(to, "with:<actor>", ...)` rides `Event.observed`) but WITNESS does NOT deposit it
# (`loop/witness.py` skips `WORLD_ONLY_STEMS` beside `LEDGER_DERIVED_STEMS`, `ED-IN-0282`). Depositing it would make a stale belief decide presence if anything read it back
# -- and something else would: `claim.held` accepts any claim on the subject, Q2 raises a question
# on the hearer for a claim landing about them, and `said_of` can hand it on as the content of a
# telling. Presence is the world's to decide (the telling workplan's T-e; hearing is by presence,
# `epistemic.py`'s `co_located` channel). UNKNOWN is never a contradiction, so the person forms
# the Candidate and the fold refuses an absent hearer.
# MECHANISM, as `REQUIRES_STEMS` is -- which of the grammar's own predicates a ledger may answer,
# not vocabulary the world contains. ⚠ v9 PC-06 K-3 adds `OWN_STATE_STEMS`: no ledger answers a
# person's sensitivity either (he answers it of himself, `OwnStateReader`), and WITNESS deposits no
# claim about it, so no told or seen number can stand in for the one on the person.
# ⚠ v9 IN-59 (b): `audience` is WORLD-ONLY for `with`'s reason -- who stands guarded where, who holds
# what writ and who is sworn to whom NOW is the world's to decide, and a deposited stale reading would
# let a belief open (or shut) a court.
# ⚠ v10 CP-T03-01: `individual` is WORLD-ONLY for the same reason (a weight can fall).
# ⚠ v10 PC-10b: `names` is WORLD-ONLY on `individual`'s and `audience`'s precedent, and for a reason of its
# own: a CELL stem is deposited at WITNESS, so every refused `accept` would put a `names:to:<id>` reading
# into every witness's ledger -- a witness-deposit change moving every ledger an `accept` is seen in -- and
# `record` would then pair those readings as cells. What a document says reaches a person by the content
# deposit to its HOLDER (`loop/witness.py`), not by watching somebody else's refusal. The person forms the
# Candidate (UNKNOWN never contradicts) and the fold refuses a Record that does not name the pair.
# ⚠ B21.20 (`16_PESSIMIST_FA_C` edit 2, A-22): `command` is `Basis`'s third seat rule, `purview`'s dispatch -- the
# argument is the seat (`command:<via>`), answered by `world_q.commands`. WORLD-ONLY for `audience`'s reason: who is
# sworn to whom, and who holds what seat, NOW is the world's to decide, so a refused `issue` deposits no stale
# `command:<via>` reading that would stop a later oath from being formed on. The person forms the Candidate and the
# fold refuses it (`issue.refused` on `authority`; `issue.unauthorized` until B21.56). One stem; no form, no operand.
# roster-exempt: MECHANISM. The grammar's own predicate stems a ledger never answers, not the game's vocabulary.
WITH_STEM = "with"      # where another person is NOW; named once here for its two readers (`data/verbs.py::VerbRow.with_operands`, `loop/witness.py`'s absence deposit, B11.83)
# B08.05 (`RIVAL` 4): `precedence` is the net a rival's precedence draw came to (`loop/resolve.py::rival_key`, `_canonical_order`), carried on the
# act's Events as the reason it folded where it did. WORLD-ONLY, and in no `requires` cell (it is not in `REQUIRES_STEMS`): it is a read of the
# fold's own order, never a belief a witness could hold, so WITNESS must not deposit it as a claim into a ledger (`loop/witness.py` skips this set).
PRECEDENCE_STEM = "precedence"
# B25.27: `clause:<name>` is the refusal's own name, `(subject, "clause:<name>", False)`, which `loop/resolve.py::_names_clause` puts LAST on a refusal Event that no
# read of its own decided (a predicate's named clause, the fold's `eligibility`/`counterparty`/`cites`, a seam refusal such as `abridged_self`), so a reader of
# `Event.observed` can tell which clause refused. Like `precedence` it is in no `requires` cell and WORLD-ONLY: it names a refusal, it is no belief a witness could
# hold, so WITNESS deposits no claim of it (`loop/witness.py` skips this set) and no ledger, question or telling carries it.
CLAUSE_STEM = "clause"
SPELL_STEM = "spell"      # R04.c2d B37.04: the stem of `spell:season/want/age`, the Observations a spell's `body.changed` carries
# `SPELL_STEM` is in the set below: `spell:season/want/age` is what a spell read of a person, a record on his `body.changed`, never a claim about him.
WORLD_ONLY_STEMS = frozenset({WITH_STEM, "audience", "individual", "names", "dispute", SPELL_STEM,
                              "stage_open", "command", "admitted", "purview_or_occupation",
                              "march.nth", "march.cap", "ration.asked", "ration.taken", "makeable", "consent", "case_file", "sitting", "fresh", "untied", "awaiting", READS_OTHERWISE_STEM, PRECEDENCE_STEM,
                              "at_liberty", "answerable", "forgivable", "holdable", "keeps",
                              CLAUSE_STEM}) | SENSITIVITY_STEMS

# THE STEMS A LEDGER CLAIM IS A *CELL* OF -- one `(subject, predicate)` slot that holds one value at a
# time and can be re-asserted, so two claims on it agree or disagree (`queries/person_q.py::record`).
# Derived, not a second roster: what a requirement may ask, less what only the world answers. NOT a
# cell: `seen` (each sighting is a distinct `Seen` value, so two witnesses passing on the same
# sighting would differ) and the event-kind predicates (`news.told` ... -- the value is always
# `True`, so any pair would "agree"). Neither is in `REQUIRES_STEMS`.
# ⚠ NOT COMPLETE AS "EVERY SLOT THAT HOLDS ONE VALUE": `content:<kind>` and `shortfall:<kind>` claims
# are one value per `(subject, predicate)` too, and are outside `REQUIRES_STEMS`, so `record` never pairs
# them. Nothing is told about them today; a lie about a document's content could not lower the liar's
# record until G7 widens this (recorded at `H-183`).
CELL_STEMS = REQUIRES_STEMS - WORLD_ONLY_STEMS


def _check_known_person_claim(claim, requires_stems: frozenset, observation_terms) -> None:
    """`known_person_operands.claim` names the two claim shapes that make a
    person KNOWN: `predicate` -- an existence reading the grammar deposits (`<stem>:<kind>`, the
    stem a `REQUIRES_STEMS` member), held truthy; `seen_term` -- the `seen` claim's term naming who
    was seen (an `observation_terms` member). A told claim's teller is the third source and needs
    no data: it is `Claim.chain[-1]`. Refused at import on a stem no reader deposits, a predicate
    with no kind, or a term the `seen` struct does not carry -- each would make `known_persons`
    silently empty (`_check_shortfall_stem`'s precedent, one roster up)."""
    claim = claim or {}
    stem, sep, kind = str(claim.get("predicate") or "").partition(":")
    if not sep or not kind or stem not in requires_stems:
        raise Unspecified(
            f"rosters.yaml: known_person_operands.claim.predicate is {claim.get('predicate')!r}",
            "rosters.yaml -- known_person_operands",
            needs="`<stem>:<kind>`, the stem one the `requires` grammar deposits",
            law="a person is known from a reading somebody could have deposited; a stem no reader "
                "answers is a source that never fills")
    if claim.get("seen_term") not in tuple(observation_terms):
        raise Unspecified(
            f"rosters.yaml: known_person_operands.claim.seen_term is {claim.get('seen_term')!r}",
            "rosters.yaml -- known_person_operands",
            needs=f"one of observation_terms {list(observation_terms)}",
            law="the `seen` struct IS the roster; a term it does not carry reads nothing")


_check_known_person_claim(KNOWN_PERSON_CLAIM, REQUIRES_STEMS, OBSERVATION_TERMS)

# THE STEMS WHOSE VALUE IS COMPUTED **FROM THE HOLDER'S OWN LEDGER** -- and which therefore MAY
# NOT BE DEPOSITED INTO IT. `WorldReader.read`'s `claim.held` branch answers
# `any(c.subject == subject for c in p.ledger)`, so a WITNESS deposit of
# `Observation(X, "claim.held", False)` appends a Claim whose `subject` IS `X` and makes that same
# read return True from the barrier that stored it. **The belief is false the moment it becomes
# readable, and it is made false by the act of recording it.**
#
# ⚠ THIS IS A CLOSURE PROPERTY OF THE GRAMMAR, NOT A SPECIAL CASE ON A VALUE OR AN ENTITY. The
# rule quantifies over PREDICATES THAT READ THE STORE THEY WOULD BE WRITTEN INTO; `claim.held` is
# the only member today because `OwnLedger` is the only form that reads a ledger. It is the THIRD
# principled exclusion at the deposit site and it has the same shape as the other two -- UNKNOWN
# (the instrument's gap must not become a belief) and duplicates (one belief, stored once).
#
# ⚠ WHY IT IS EXCLUDED: `LedgerReader(p_a).read('r_hearth','claim.held')` is **False** once the
# claim is recorded while `WorldReader(w,'p_a').read('r_hearth','claim.held')` is **True** -- the
# two readers disagreeing about the SAME person's SAME ledger, which is the one thing
# `belief_contradicts`' docstring says cannot happen (*"the same cell asked of two readers,
# differing only in WHAT THEY READ and in POLARITY"*). The person would decline `tell` on a belief
# the fold would admit, and the belief would be corrected by FORGETTING (ledger eviction) rather
# than by anything the world did, which is a worse property than a wrong belief, not a milder one.
#
# ⚠ THE ALTERNATIVE IS REJECTED: make `LedgerReader` answer `claim.held` FROM MEMBERSHIP too, so
# the readers agree. That fails
# three ways -- the deposited Claim's `value` would then be written and never read (`ID-13`'s dead
# carrier, exactly what `W-A` refused to build), `any(c.subject == ...)` would live in two classes
# (§8: never re-implement a rule), and the belief store would become incapable of being wrong for
# form 6, which is the `T3` property `OwnLedger`'s own docstring exists to preserve.
# roster-exempt: MECHANISM, as `REQUIRES_STEMS` above -- this is a property of the GRAMMAR'S
# predicates (which of them read the ledger), not vocabulary the world contains.
LEDGER_DERIVED_STEMS = frozenset({"claim.held"})


def _check_shortfall_stem(stem, requires_stems: frozenset, content_stem) -> None:
    """THE SHORTFALL CLAIM'S STEM MUST MEAN ONE THING, so it may be neither a
    stem the `requires` grammar reads nor the `content:` stem. The first collision would have
    `LedgerReader` answer the claim as a belief about a store LEVEL, and `belief_contradicts` would
    then decline a transfer on a number that was never a level. The second would have
    `_from_content_claim` read a shortfall as a document. `record_kinds`/`tenure_kinds`' overlap
    refusal (`data/rosters.py`) is the precedent: one stem, one reading. An absent or non-string
    stem refuses too, because the writer would otherwise spell `None:grain`. Factored into a
    function so the test can plant each collision (§0.1 pt 3)."""
    if not isinstance(stem, str) or not stem or ":" in stem:
        raise Unspecified(
            f"rosters.yaml: shortfall_sourced_operands.claim.predicate is {stem!r}",
            "rosters.yaml -- shortfall_sourced_operands",
            needs="a bare predicate stem (a word with no `:`)",
            law="the claim is `<stem>:<kind>`; a stem that is absent or already holds a `:` "
                "cannot be split back into the kind the reader needs")
    if stem in requires_stems or stem == content_stem:
        raise Unspecified(
            f"rosters.yaml: shortfall_sourced_operands.claim.predicate {stem!r} is already a "
            f"stem another reader answers", "rosters.yaml -- shortfall_sourced_operands",
            needs="a stem no `requires` form reads and that is not the content stem",
            law="one stem, one reading -- a shared word is two questions spelled one way")


_check_shortfall_stem(SHORTFALL_PREDICATE, REQUIRES_STEMS, RECORD_CONTENT.get("predicate"))

# THE KEY A TOP-LEVEL `requires_typed:` CLAUSE IS NAMED BY, so a keyed
# `emits_on_refusal:` can say which refusal kind that conjunct emits. One spelling for the builder
# above and the verb loader (`data/verbs.py`), which checks the names against the keys.
CONJUNCT_KEY = "conjunct"


def _require_known_stem(stem: str, where: str) -> None:
    """A predicate stem outside `REQUIRES_STEMS` REFUSES AT LOAD rather than reading UNKNOWN
    forever. The three sibling closure checks below already do this for forms and operands; this
    is the fourth, and without it a typo is indistinguishable from a design gap."""
    if stem not in REQUIRES_STEMS:
        raise SystemExit(
            f"verb_table.yaml: {where} names predicate stem {stem!r}, which no reader dispatches "
            f"on. Declared stems: {sorted(REQUIRES_STEMS)}. An unknown stem would evaluate "
            f"UNKNOWN in every world and refuse the verb everywhere, which is indistinguishable "
            f"from an honest operand gap.")

def _build_clause(verb: str, cell: dict) -> Requirement:
    if not isinstance(cell, dict):
        raise SystemExit(f"verb_table.yaml: {verb!r} `requires_typed:` clause is not a mapping: "
                         f"{cell!r}")
    # ⚠ `conjunct:` IS A TOP-LEVEL NAME ONLY. `build_typed_requires` strips it
    # from each top-level clause before this runs; one arriving HERE sits inside a nested `all:`,
    # which is one conjunct of its parent and cannot have a refusal kind of its own. Refused rather
    # than ignored: a name nothing can key to is the dead label `ID-13` refuses.
    if CONJUNCT_KEY in cell:
        raise SystemExit(f"verb_table.yaml: {verb!r} names a `{CONJUNCT_KEY}:` inside a nested "
                         f"`all:` ({cell[CONJUNCT_KEY]!r}); only a top-level conjunct can be keyed "
                         "to a refusal kind")
    if "all" in cell:
        clauses = tuple(_build_clause(verb, c) for c in (cell["all"] or ()))
        if len(clauses) < 2:
            raise SystemExit(f"verb_table.yaml: {verb!r} has an `all:` with {len(clauses)} "
                             "clause(s); a conjunction of one is the clause itself")
        return AllOf(clauses)
    form = cell.get("form")
    if form not in REQUIRES_FORMS:
        raise SystemExit(
            f"verb_table.yaml: {verb!r} names requires form {form!r}, which is not in "
            f"rosters.yaml's requires_forms: {sorted(REQUIRES_FORMS)}. §F.24a derives SEVEN forms "
            "from the 32 live cells; an eighth is a new thing a precondition can ASK, which is a "
            "design change and not a table edit")
    cls = REQUIREMENT_TYPES.get(form)
    if cls is None:
        raise SystemExit(
            f"verb_table.yaml: {verb!r} uses form {form!r}, which is IN the grammar and has no "
            "implementation. `cardinality` and `basis` have no `own`-eligible cell -- their live "
            "cells are `confer` and `revoke`, which stay on REQUIRES_PREDICATES")
    try:
        req = cls(**{k: v for k, v in cell.items() if k != "form"})
    except TypeError as e:
        raise SystemExit(f"verb_table.yaml: {verb!r}'s {form!r} cell does not fit the form: {e}")
    allowed = set(REQUIRES_FORM_NEEDS.get(form) or ())
    # THE CLOSURE. A name joins `requires_operands` only by a roster edit made at the position that
    # owns it (`exchange`'s `return_kind` and `return_amount`, v9 IN-33), never by a cell.
    for o in req.operands():
        if o not in REQUIRES_OPERANDS:
            raise SystemExit(
                f"verb_table.yaml: {verb!r} binds operand {o!r}, which is not in rosters.yaml's "
                f"requires_operands: {sorted(REQUIRES_OPERANDS)}. Coining an operand is filling "
                "`H-94` by keyword argument")
        if o not in allowed:
            raise SystemExit(
                f"verb_table.yaml: {verb!r}'s {form!r} cell binds {o!r}, which is not in that "
                f"form's `needs:` ({sorted(allowed)})")
    # ⚠ THE FOURTH CLOSURE CHECK. The three above close the FORM
    # and the OPERANDS; this closes the PREDICATE STEM, which is what the readers actually
    # dispatch on. Every stem a requirement can ask for is read off the requirement itself, so a
    # new form contributes its stems automatically rather than needing this list edited.
    for stem in req.stems():
        _require_known_stem(stem, f"{verb!r}'s {form!r} cell")
    return req

def build_typed_requires(verb: str, cell) -> Optional[TypedRequires]:
    """A `requires_typed:` cell into a `TypedRequires`, or `None` for an explicit `none`.

    `None` means THE COLUMN IS NOT TYPED FOR THIS VERB, and the verb stays on
    `REQUIRES_PREDICATES` -- which for a verb with no predicate is the fold's existing refusal,
    naming what is missing. It is never a silent success."""
    if cell is None:
        return None
    if isinstance(cell, str):
        if cell.strip().lower() == "none":
            return None
        raise SystemExit(f"verb_table.yaml: {verb!r} `requires_typed:` is the string {cell!r}; "
                         "the only string admitted is `none`, which must carry a "
                         "`requires_typed_note:` saying why")
    if not isinstance(cell, dict):
        raise SystemExit(f"verb_table.yaml: {verb!r} `requires_typed:` is not a mapping: {cell!r}")
    # ⚠ `operand_defaults:` IS NOT A KEY AND A CELL CARRYING ONE MUST REFUSE, not be ignored
    # (`transfer`'s defaults live in `DEFAULT_FIXTURES`). `_build_clause` raises on any key the
    # form does not take, so the refusal is already structural.
    # ⚠ EACH TOP-LEVEL CONJUNCT MAY CARRY A `conjunct:` NAME -- stripped here,
    # before the form is built (a form takes only its own fields), and kept on the cell as
    # `TypedRequires.names`, which is what a keyed `emits_on_refusal:` maps from. Whether every
    # conjunct is named, and every name keyed, is the VERB loader's check (`data/verbs.py`,
    # invariant 4's per-conjunct half), because only the row knows whether it keys its refusals.
    tops = cell["all"] if "all" in cell and isinstance(cell.get("all"), list) else [cell]
    names = tuple(c.get(CONJUNCT_KEY) if isinstance(c, dict) else None for c in tops)
    named = [n for n in names if n is not None]
    if (any(not isinstance(n, str) or not n.strip() for n in named)
            or len(set(named)) != len(named)):
        raise SystemExit(f"verb_table.yaml: {verb!r} names its conjuncts {list(names)}; each "
                         f"`{CONJUNCT_KEY}:` is a non-empty word, and no two alike -- a keyed "
                         "`emits_on_refusal:` maps each to ONE refusal kind")

    def strip(c):
        return {k: v for k, v in c.items() if k != CONJUNCT_KEY} if isinstance(c, dict) else c
    stripped = ({**cell, "all": [strip(c) for c in tops]} if "all" in cell and tops is cell["all"]
                else strip(cell))
    req = TypedRequires(_build_clause(verb, stripped),
                        names if any(n is not None for n in names) else ())
    # v9 PC-06 K-3: A CELL ASKING THE ACTOR'S OWN STATE ASKS NOTHING ELSE. `opening_set` forms such a
    # row only where `OwnStateReader` reads the WHOLE cell True, so a conjunct it cannot answer (a
    # ledger's or the world's) would read UNKNOWN and silently decline the row for everybody. Refused
    # here, at load, rather than discovered as a verb nobody forms.
    own = set(req.stems()) & SENSITIVITY_STEMS
    if own and not set(req.stems()) <= SENSITIVITY_STEMS:
        raise SystemExit(
            f"verb_table.yaml: {verb!r} asks own-state stem(s) {sorted(own)} beside "
            f"{sorted(set(req.stems()) - SENSITIVITY_STEMS)}; a cell over `SENSITIVITY_STEMS` asks only "
            "those, because the person's own reading of it decides whether the row forms at all")
    return req

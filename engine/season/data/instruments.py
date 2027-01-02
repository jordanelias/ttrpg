"""`season.data.instruments` -- THE ONE LOADER for `instruments.yaml` (v12 B32.01; COL_A edit 2, SYN_A §1): the closed set of forms a `dispensation`
minted by `issue` or `covenant` may name (`rosters.yaml: record_kinds.optional`, content key `form`).

`data/arrangements.py`'s idiom (`_refuse_unknown`, `_refuse_not_in`), the precedent for a sibling registry whose rows are "just defined parameters": a
load-time schema violation raises `SystemExit` naming the row, never `Unspecified` (`H-115`: a broken TABLE is not a per-act gap). Exposes `INSTRUMENTS`,
`{id: Form}`; `Form` and `Clause` are frozen dataclasses.

IMPORT ORDER. `DEED_KINDS` is derived in `data/verbs.py` (every kind a verb row emits, less the refusal kinds); it is imported inside `_load()`, as
`data/arrangements.py` records doing for its derived map, so importing this module first imports `verbs` then and not at this module's head. `verbs` does
not import this module, so the order is free of a cycle either way.

THE READERS. `decision/options.py::_form_fan` (`made_by`, `grantor_act`), `queries/world_q.py::in_force` (`term`, `lapse`), `::dues` (each `due` clause's
`by`, `kind`, `every`, `to`) and `queries/person_q.py::kept` (`due` and `forbears`, `over`). A key no reader reads is not a key here (`instruments.yaml`'s
header names the source's keys that wait on theirs).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

from . import files
from .rosters import PROMISE_SIGNS, REMIT_ACTS, SEASONS_OF_YEAR, load_yaml


INSTRUMENTS_YAML = files.INSTRUMENTS_YAML

# ---------------------------------------------------------------------------
# roster-exempt: MECHANISM. THIS LOADER'S OWN GRAMMAR -- which values a key on THE ROW ITSELF may take -- not the game's vocabulary
# (`data/arrangements.py::_CLOSE_VALUES`' reason): a designer adds a form by adding a row, never a value here.
# ---------------------------------------------------------------------------
_TOP_KEYS = frozenset({"forms"})
_FORM_KEYS = frozenset({"id", "made_by", "in_person", "grantor_act", "offered_when", "term", "lapse", "due", "forbears", "grade", "source"})
TITHE_FORM = "tithe"                            # the one form with no clause: MONEY takes the tithe, and refusing this agreement holds it back (`queries/world_q.py::tithe_withheld`)
_DUE_KEYS = frozenset({"by", "kind", "every", "to"})
_FORBEAR_KEYS = frozenset({"by", "kind", "over"})
#: the reasons a form is offered; `decision/options.py::FORM_REASONS` reads each, and is held to this set where it is built
OFFERED_WHEN = frozenset({"war_other_side", "war_other_side_here", "head_accepting", "demand_between", "to_lower_unsworn", "to_officer", "church_on_land", "never"})
MADE_BY = frozenset({"issue", "covenant"})           # the verbs whose mint may name a form (`rosters.yaml: choice_sourced` fans `form` on exactly these)
SIDES = frozenset({"grantor", "grantee"})            # the instrument's maker; each person its `to` names
DUE_PLACES = frozenset({"grantor_rung", "grant_ground"})
FORBEAR_OVER = frozenset({"grant_ground", "grantee", "grantor"})
LAPSES = frozenset({"reverts", "stands"})
GRADES = frozenset({"assumption", "ruled"})
ONCE, YEAR = "once", "year"                          # `every`'s two words: one period from the making on; the length of `seasons_of_year`


@dataclass(frozen=True)
class Clause:
    """ONE CLAUSE OF A FORM: the side bound (`by`), the deed kind (`kind`), and, for a `due`, its period in seasons (`every`, `None` for `once`) and the
    place the deed is done to (`to`); for a `forbears`, the place or person the deed is forborne over (`over`)."""
    by: str
    kind: str
    every: Optional[int] = None
    to: Optional[str] = None
    over: Optional[str] = None


@dataclass(frozen=True)
class Form:
    """ONE ROW OF `instruments.yaml: forms`, checked and frozen."""
    id: str
    made_by: str
    in_person: bool
    grantor_act: str
    offered_when: str
    term: Optional[int]
    lapse: str
    due: tuple
    forbears: tuple
    grade: str
    source: str


def _refuse_unknown(row: dict, declared: frozenset, name: str, kind: str) -> None:
    unknown = sorted(k for k in row if k not in declared)
    if unknown:
        raise SystemExit(f"instruments.yaml: {kind} {name!r} carries unknown key(s) {unknown}; a row's keys are the ones this loader reads "
                         f"({sorted(declared)}).")


def _refuse_not_in(name: str, field: str, value, roster, roster_label: str = "") -> None:
    if value not in roster:
        raise SystemExit(f"instruments.yaml: {name!r} has `{field}: {value!r}`, not {roster_label or 'one of'} ({sorted(roster)}).")


def _need(row: dict, declared: frozenset, name: str, kind: str) -> None:
    missing = sorted(declared - set(row))
    if missing:
        raise SystemExit(f"instruments.yaml: {kind} {name!r} has no {missing}; every key is required (a row states its shape in full).")


def _positive_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool) and x > 0


def _clause(name: str, raw, keys: frozenset, deed_kinds: frozenset) -> Clause:
    label = f"{name}.{'due' if 'to' in keys else 'forbears'}"
    if not isinstance(raw, dict):
        raise SystemExit(f"instruments.yaml: {label} clause {raw!r} is not a mapping.")
    _refuse_unknown(raw, keys, label, "clause of")
    _need(raw, keys, label, "clause of")
    _refuse_not_in(label, "by", raw["by"], SIDES, "a side")
    _refuse_not_in(label, "kind", raw["kind"], deed_kinds, "a deed kind (`data/verbs.py::DEED_KINDS`)")
    if "to" in keys:
        _refuse_not_in(label, "to", raw["to"], DUE_PLACES, "a place a due is done to")
        every = raw["every"]
        if every == YEAR:
            every = len(SEASONS_OF_YEAR)
        elif every == ONCE:
            every = None
        elif not _positive_int(every):
            raise SystemExit(f"instruments.yaml: {label} has `every: {every!r}`, neither a positive whole number of seasons, `{YEAR}` nor `{ONCE}`.")
        return Clause(raw["by"], raw["kind"], every=every, to=raw["to"])
    _refuse_not_in(label, "over", raw["over"], FORBEAR_OVER, "a ground a deed is forborne over")
    return Clause(raw["by"], raw["kind"], over=raw["over"])


def load_form(row, deed_kinds: frozenset) -> Form:
    """ONE `forms:` row, checked and frozen; `SystemExit` naming the row on any refusal. `deed_kinds` is `DEED_KINDS`, passed so a test can plant a row."""
    if not isinstance(row, dict) or not row.get("id"):
        raise SystemExit(f"instruments.yaml: a `forms:` row has no `id`: {row!r}")
    name = str(row["id"])
    _refuse_unknown(row, _FORM_KEYS, name, "form")
    _need(row, _FORM_KEYS, name, "form")
    _refuse_not_in(name, "made_by", row["made_by"], MADE_BY, "a verb that mints a form")
    if not isinstance(row["in_person"], bool):
        raise SystemExit(f"instruments.yaml: {name!r} has `in_person: {row['in_person']!r}`, not true or false.")
    _refuse_not_in(name, "grantor_act", row["grantor_act"], REMIT_ACTS, "a `rosters.yaml: remit_acts` member")
    _refuse_not_in(name, "offered_when", row["offered_when"], OFFERED_WHEN, "a reason a form is offered")
    term = row["term"]
    if term is not None and not _positive_int(term):
        raise SystemExit(f"instruments.yaml: {name!r} has `term: {term!r}`, neither a positive whole number of seasons nor null.")
    _refuse_not_in(name, "lapse", row["lapse"], LAPSES)
    _refuse_not_in(name, "grade", row["grade"], GRADES)
    if not isinstance(row["source"], str) or not row["source"].strip():
        raise SystemExit(f"instruments.yaml: {name!r} has no `source:` string naming the paragraph it is shaped on.")
    for key in ("due", "forbears"):
        if not isinstance(row[key], list):
            raise SystemExit(f"instruments.yaml: {name!r} has `{key}: {row[key]!r}`, not a list of clauses (`[]` for none).")
    due = tuple(_clause(name, c, _DUE_KEYS, deed_kinds) for c in row["due"])
    forbears = tuple(_clause(name, c, _FORBEAR_KEYS, deed_kinds) for c in row["forbears"])
    if not due and not forbears and name != TITHE_FORM:       # v19 PARISH: the tithe's effect is its refusal (`world_q.tithe_withheld`), not a clause
        raise SystemExit(f"instruments.yaml: {name!r} carries no clause; a form with none is the bare decree, which is no form.")
    return Form(name, row["made_by"], row["in_person"], row["grantor_act"], row["offered_when"], term, row["lapse"], due, forbears, row["grade"], row["source"])


def load_forms(doc, deed_kinds: frozenset) -> dict:
    """The whole document's forms: `{id: Form}`, refusing an unknown top-level key and a repeated id."""
    if not isinstance(doc, dict):
        raise SystemExit(f"instruments.yaml: the document is not a mapping: {doc!r}")
    _refuse_unknown(doc, _TOP_KEYS, "instruments.yaml", "document")
    out: dict = {}
    for r in doc.get("forms") or ():
        form = load_form(r, deed_kinds)
        if form.id in out:
            raise SystemExit(f"instruments.yaml: form id {form.id!r} appears more than once")
        out[form.id] = form
    return out


def _load() -> tuple:
    from .verbs import DEED_KINDS        # derived in `verbs`; imported here, at load, not at this module's head (the module docstring)
    if not INSTRUMENTS_YAML.exists():
        raise SystemExit(f"instruments.yaml not found at {INSTRUMENTS_YAML}")
    doc = load_yaml(INSTRUMENTS_YAML.read_text(encoding="utf-8")) or {}
    return load_forms(doc, DEED_KINDS)


INSTRUMENTS = _load()
PEACE_LETTER = "peace_letter"                 # the peace that is delivered; `peace` goes by envoy (BONDS/4, v17)
PEACE_FORMS = ("peace", PEACE_LETTER)          # the `instruments.yaml` rows whose terms are a war: the fold and the chooser ask for them by name
assert set(PEACE_FORMS) <= set(INSTRUMENTS), "instruments.yaml lost a peace row"
ACCORD_FORM = "accord"                          # the one covenant that binds land (ACCORD, v17): `queries/world_q.py::bound_to`
SETTLEMENT_FORM = "settlement"                  # ED-FA-0127: a demand ended by agreement (`queries/world_q.py::settlement_answered`)
HOMAGE_FORM = "homage"
PASSAGE_FORM = "passage"                        # ED-SE-0127: leave to march
TIE_FORMS = (HOMAGE_FORM, ACCORD_FORM, PASSAGE_FORM)          # ED-FA-0144: what rests on the two it is between and on nothing else


def tie_of(form: str, maker: str, to: str) -> str:
    """ED-FA-0144: WHAT A HOMAGE OR AN ACCORD RESTS ON, a Proposition of its own (`<form>:<maker>:<to>`): one for each pair, and no house and no other matter, so a yes ties one person to another and says nothing else.
    Leave to march (ED-SE-0127) is between two houses: its `maker` and `to` are the house that would cross and the house whose land it is."""
    return f"{form}:{maker}:{to}"


def is_tie(terms) -> bool:
    return isinstance(terms, str) and terms.startswith(tuple(f"{form}:" for form in TIE_FORMS))


assert {ACCORD_FORM, HOMAGE_FORM, PASSAGE_FORM, SETTLEMENT_FORM} <= set(INSTRUMENTS), "instruments.yaml lost its `accord`, `homage`, `passage` or `settlement` row"

#: ED-FA-0144, A YES ON A CONDITION: `UNLESS_KEY` is what a no says would have made it a yes, one more promise of the maker's, as the deed kind they would swear not to do to the one answering; `ALSO_KEY` is that
#: promise written into the paper they send again (`rosters.yaml: record_kinds.optional`). Which may be asked is `rosters.yaml: promise_signs`'s to say.
UNLESS_KEY, ALSO_KEY, ANSWERS_KEY = "unless", "also", "answers"
#: `PROMISED_DEED` is the one that is done and not forborne: to send them stores every year.
PROMISED_DEED, GRANTEE_HOME = "transfer.made", "grantee_home"
from .verbs import DEED_KINDS  # noqa: E402  -- as `_load` imports it
PROMISES = frozenset(PROMISE_SIGNS)
if PROMISED_DEED not in PROMISES or not PROMISES <= DEED_KINDS or not all(PROMISE_SIGNS.values()):
    raise SystemExit(f"rosters.yaml: `promise_signs` names {sorted(PROMISE_SIGNS)}; each must be a deed kind with the news that would make somebody want it promised, and {PROMISED_DEED} one of them.")


def owed(form: Form, content) -> tuple:
    """EVERY DEED A PAPER OF `form` SAYING `content` BINDS ITS SIDES TO DO: the form's own, and the stores its maker promised besides, where that is what was asked (`ALSO_KEY`)."""
    also = content.get(ALSO_KEY) if isinstance(content, dict) else None
    return form.due if also != PROMISED_DEED else (*form.due, Clause("grantor", also, every=len(SEASONS_OF_YEAR), to=GRANTEE_HOME))


def forborne(form: Form, content) -> tuple:
    """EVERY FORBEARANCE A PAPER OF `form` SAYING `content` BINDS ITS SIDES TO: the form's own, and the one promise added at the asking of the one it was made with (`ALSO_KEY`)."""
    also = content.get(ALSO_KEY) if isinstance(content, dict) else None
    return form.forbears if also in (None, PROMISED_DEED) else (*form.forbears, Clause("grantor", also, over="grantee"))
assert TITHE_FORM in INSTRUMENTS, "instruments.yaml lost its `tithe` row"


def forms_made_by(verb: str, granted) -> tuple:
    """THE FORMS AN ACT OF `verb` MAY NAME THROUGH A SEAT WHOSE GRANT CARRIES `granted` (`Tenure.granted_acts`): each form whose `made_by` is the verb and whose `grantor_act` the grant carries, in file order. The one reading of *which forms are
    offered*, for `decision/options.py::_form_fan`."""
    return tuple(f.id for f in INSTRUMENTS.values() if f.made_by == verb and f.grantor_act in granted)

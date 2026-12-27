"""`season.data.instruments` -- THE ONE LOADER for `instruments.yaml` (v12 B32.01; COL_A edit 2, SYN_A §1): the closed set of forms a `dispensation`
minted by `issue` or `covenant` may name (`rosters.yaml: record_kinds.optional`, content key `form`).

`data/arrangements.py`'s idiom (`_refuse_unknown`, `_refuse_not_in`), the precedent for a sibling registry whose rows are "just defined parameters": a
load-time schema violation raises `SystemExit` naming the row, never `Unspecified` (`H-115`: a broken TABLE is not a per-act gap). Exposes `INSTRUMENTS`,
`{id: Form}`, and `BARE_MADE_BY`, the verbs whose act may name none; `Form` and `Clause` are frozen dataclasses.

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
from .rosters import REMIT_ACTS, SEASONS_OF_YEAR, load_yaml


INSTRUMENTS_YAML = files.INSTRUMENTS_YAML

# ---------------------------------------------------------------------------
# roster-exempt: MECHANISM. THIS LOADER'S OWN GRAMMAR -- which values a key on THE ROW ITSELF may take -- not the game's vocabulary
# (`data/arrangements.py::_CLOSE_VALUES`' reason): a designer adds a form by adding a row, never a value here.
# ---------------------------------------------------------------------------
_TOP_KEYS = frozenset({"bare", "forms"})
_FORM_KEYS = frozenset({"id", "made_by", "grantor_act", "offered_when", "term", "lapse", "due", "forbears", "grade", "source"})
_DUE_KEYS = frozenset({"by", "kind", "every", "to"})
_FORBEAR_KEYS = frozenset({"by", "kind", "over"})
#: the reasons a form is offered; `decision/options.py::FORM_REASONS` reads each, and is held to this set where it is built
OFFERED_WHEN = frozenset({"war_other_side", "head_accepting", "to_lower_unsworn", "holds_land", "rules_a_place", "commands_men", "to_officer", "beaten_them",
                          "beaten_by_them", "never"})
MADE_BY = frozenset({"issue", "covenant"})           # the verbs whose mint may name a form (`rosters.yaml: choice_sourced` fans `form` on exactly these)
SIDES = frozenset({"grantor", "grantee"})            # the instrument's maker; each person its `to` names
DUE_PLACES = frozenset({"grantor_rung", "grant_ground"})
FORBEAR_OVER = frozenset({"grant_ground", "grantee"})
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
    if not due and not forbears:
        raise SystemExit(f"instruments.yaml: {name!r} carries no clause; a form with none is the bare decree, which is no form.")
    return Form(name, row["made_by"], row["grantor_act"], row["offered_when"], term, row["lapse"], due, forbears, row["grade"], row["source"])


def load_bare(doc) -> frozenset:
    """`bare:`, the verbs whose act may name no form (a bare decree): a list of `MADE_BY` members, refused otherwise."""
    bare = doc.get("bare") if isinstance(doc, dict) else None
    if not isinstance(bare, list) or not set(bare) <= MADE_BY:
        raise SystemExit(f"instruments.yaml: `bare: {bare!r}` is not a list of the verbs that mint a form ({sorted(MADE_BY)}).")
    return frozenset(bare)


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
    return load_forms(doc, DEED_KINDS), load_bare(doc)


INSTRUMENTS, BARE_MADE_BY = _load()
PEACE_LETTER = "peace_letter"                 # the peace that is delivered; `peace` goes by envoy (BONDS/4, v17)
PEACE_FORMS = ("peace", PEACE_LETTER)          # the `instruments.yaml` rows whose terms are a war: the fold, the chooser and WITNESS ask for them by name
assert set(PEACE_FORMS) <= set(INSTRUMENTS), "instruments.yaml lost a peace row"
ACCORD_FORM = "accord"                          # the one covenant that binds land (ACCORD, v17): `queries/world_q.py::bound_to`
assert ACCORD_FORM in INSTRUMENTS, "instruments.yaml lost its `accord` row"


def forms_made_by(verb: str, granted) -> tuple:
    """THE FORMS AN ACT OF `verb` MAY NAME THROUGH A SEAT WHOSE GRANT CARRIES `granted` (`Tenure.granted_acts`): `None` first where the verb may make a bare one
    (`BARE_MADE_BY`), then each form whose `made_by` is the verb and whose `grantor_act` the grant carries, in file order. The one reading of *which forms are
    offered*, for `decision/options.py::_form_fan`."""
    return ((None,) if verb in BARE_MADE_BY else ()) + tuple(f.id for f in INSTRUMENTS.values() if f.made_by == verb and f.grantor_act in granted)

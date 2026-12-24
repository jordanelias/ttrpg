"""THE ONE OWNER OF THE CONSEQUENCE PREDICATE AND ITS TWO ROSTERS (moved out of `harness/arc.py`, which re-binds these names).

A leaf beside `corpus_run`: `harness/storybar.py`'s cascade reading needs the predicate and may not import `arc`, which imports `storybar`."""
from __future__ import annotations

from ..data.matrix import MATRIX, Step
from ..state.carriers import Receipt
from ..state.gate import TENURE_CLOSED
from .corpus_run import _Records


class ArcRosterRefused(ValueError):
    """A roster named a pair the ARC rosters may not hold (`validate_roster`)."""


# ---------------------------------------------------------------------------------------------
# THE ROSTERS. `(kind, field)` pairs; every one is checked against `write_matrix.yaml` at import.
# ---------------------------------------------------------------------------------------------

#: What no roster may name, besides a non-RES cell: the walking self-write and the death cell.
#: `claim_ledger` is matched on the FIELD (TL §1.2 "names `claim_ledger`").
_EXCLUDED_CELLS = frozenset({("Person", "travel_leg"), ("Person", "exists")})
_EXCLUDED_FIELDS = frozenset({"claim_ledger"})

# roster-exempt: THIS INSTRUMENT'S OWN ROSTERS, homed here by the B0.1 piece (not in `rosters.yaml`)
# and checked against `write_matrix.yaml` below, which is the head of every cell they name.
ARC_SELF = frozenset({
    ("Tenure", "since"), ("Tenure", "until"), ("Tenure", "term"), ("Tenure", "degree"),
    ("Person", "capability"), ("Person", "stance"), ("Person", "pursuits"),
})
ARC_WORLD = frozenset({
    ("Record", "exists"), ("Record", "stages"),
    ("DocketItem", "matter"), ("DocketItem", "arrangement"), ("DocketItem", "petition"),
    ("Site", "condition"),
    ("Rung", "exists"), ("Rung", "stores"),
    ("Office", "exists"), ("Office", "remit_acts"),
    ("Tenure", "since"), ("Tenure", "until"), ("Tenure", "term"), ("Tenure", "degree"),
    ("Person", "stance"), ("Person", "pursuits"), ("Person", "body"),
})


def validate_roster(pairs) -> frozenset:
    """`pairs` as a frozenset, or `ArcRosterRefused`: every pair must be a key of the write matrix
    (`data/matrix.py::MATRIX`), carry a `RES` step (an ACTS-class cell), carry no `WIT` step (an
    INTERIOR cell), and be neither `claim_ledger` (any kind), `Person.travel_leg` nor `Person.exists`."""
    out = set()
    for pair in pairs:
        kind, field = pair
        row = MATRIX.get(pair)
        if row is None:
            raise ArcRosterRefused(f"{kind}.{field} is not a key of write_matrix.yaml")
        if field in _EXCLUDED_FIELDS:
            raise ArcRosterRefused(f"{kind}.{field}: claim_ledger is witness bookkeeping, never an arc effect")
        if pair in _EXCLUDED_CELLS:
            raise ArcRosterRefused(f"{kind}.{field} is excluded by name (travel_leg is the walking self-write; "
                                   "exists is a death, counted apart)")
        if Step.RESOLVE not in row.steps:
            raise ArcRosterRefused(f"{kind}.{field} has no RES step: not an ACTS-class cell")
        if Step.WITNESS in row.steps:
            raise ArcRosterRefused(f"{kind}.{field} has a WIT step: an INTERIOR cell")
        out.add(pair)
    return frozenset(out)


validate_roster(ARC_SELF)
validate_roster(ARC_WORLD)


def consequence_kinds(w, act_of: dict, log=None) -> dict:
    """CR-68/CR-69 -- THE ONE OWNER of the consequence predicate: `{act id: (the distinct kinds, in log
    order, of the Events the act caused that carry a Receipt whose `(kind, field)` is in
    `ARC_SELF | ARC_WORLD`)}`. An act is a consequence act iff it is a key. Reads only.

    NO SECOND ROSTER: the pairs are the two above, classified by OWNERSHIP as `read_arcs` does (`read_arcs` also skips `PERSON_DIED` Events and this does not, so a
    `person.died` can appear in CR-69's histogram; the killing act counts through its `body.changed` either way) (a
    pair in `ARC_SELF` counts only when the record is the ACTOR's own, a pair in `ARC_WORLD` only when it is
    someone else's, so an actor's write to his own `Person.body` -- a self-tend -- and a pupil's `capability`
    are NOT consequences; a graded loss that writes -- a `field.lost` -- is one; a refusal writes nothing and
    is not). `Event.changes`
    is read by `_Records.of`, exactly as `read_arcs` reads it; the seat Receipts a death mints on a
    `tenure.closed` Event name an Office and are no write of a record, so they are skipped as `read_arcs`
    skips them. An Event the act caused is the Event `act_of` maps to it (what the act emitted); the
    Events other people's acts and MATTER chained after it are not counted. `log` defaults to `w.log`.
    The kinds are READ OFF the log (CR-69's histogram); no list of kinds is kept here.
    [ASSUMPTION; medium; Jordan to correct; revert: restore `--executed-only` and the depth-only pick]"""
    selfs, worlds = validate_roster(ARC_SELF), validate_roster(ARC_WORLD)
    records = _Records(w)
    out: dict = {}
    for ev in (w.log if log is None else log):
        act = act_of.get(ev.id)
        if act is None:
            continue
        for r in ev.changes:
            if not isinstance(r, Receipt):
                continue
            if ev.kind == TENURE_CLOSED and r.subject in w.offices:
                continue
            pair, owner = records.of(r, ev)
            if pair in (selfs if owner == act.actor else worlds):
                ks = out.setdefault(act.id, [])
                if ev.kind not in ks:
                    ks.append(ev.kind)
                break
    return {a: tuple(ks) for a, ks in out.items()}

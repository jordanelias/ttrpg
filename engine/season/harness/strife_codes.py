"""THE CODE-LEVEL READING OF A STRIFE MOVE (moved out of `harness/strife.py`, which re-binds these names): the signature readers, `classify` and the terminal test
`world_q.flows_in` is handed.

A leaf beside `strife_data`: `harness/storybar.py::strand_life` and `harness/arc.py::ld_tables` need `terminal_for` and may not import `strife`, which imports them."""
from __future__ import annotations

from typing import Callable, NamedTuple

from ..data.rosters import DETAIN_KIND, ROLE_TEMPLATE_OF, office_faction
from ..queries import world_q
from ..state.attribution import causing_act
from .corpus_run import death_seats
from .strife_data import MOVES, SIGNATURES


class Readers(NamedTuple):
    """What a signature needs to know about an Event, as functions, so a planted test can stand in
    for a World. `cause_verb` is the verb of the act that caused the Event, or `None` when no act did.
    `attacker_side` is `A`, `R` or `O` (a foreign faction) for a march and `None` otherwise or when it cannot be told.
    `victim_held` is true when the person the Event reports dead held a live `detain` tenure at its tick.
    `via_template` is the role template of the seat the causing act was exercised through (`act_template`), or `None`.
    `seat_held` is true when the death the Event reports emptied a seat (B21s.04: DN is a LEADER dying), read off the log (`corpus_run.death_seats`)."""
    cause_verb: Callable
    attacker_side: Callable
    victim_held: Callable = staticmethod(lambda e: False)
    via_template: Callable = staticmethod(lambda e: None)
    seat_held: Callable = staticmethod(lambda e: False)


def act_template(w, a):
    """B21s.02 (CR-74): THE ROLE TEMPLATE OF THE SEAT THE ACT `a` WAS EXERCISED THROUGH, or `None` (no act, no seat, a seat of a faction with no template):
    `ROLE_TEMPLATE_OF` of the seat's faction (`office_faction`, the one owner of seat -> faction). A church seat is one whose template is `ecclesiastical`,
    so a second church is covered by its roster row and a signature never names a faction."""
    seat = w.offices.get(a.via) if a is not None and a.via else None
    return ROLE_TEMPLATE_OF.get(office_faction(seat.body, seat.faction)) if seat is not None else None


def readers_for(w) -> Readers:
    def cause_verb(e):
        a = causing_act(w, e)
        return a.verb if a is not None else None

    def attacker_side(e):
        return world_q.march_side(w, causing_act(w, e))     # the side read's one owner (CR-76)

    def held(e, kind):
        victims = {c.subject for c in e.changes if c.field in ("exists", "body")}
        return any(t.kind == kind and t.subject in victims and t.since <= e.emitted_at
                   and (t.until is None or t.until >= e.emitted_at) for t in w.tenures)

    def victim_held(e):
        return held(e, DETAIN_KIND)

    seats: dict = {}

    def seat_held(e):
        # B21s.04: read off the LOG (`corpus_run.death_seats`), never `w.tenures`: a death pops the dead man and his seat `hold`s
        # with him (`World.remove_person`), so after a real death no live or closed seat of his is left in the store to find.
        if seats.get("n") != len(w.log):
            seats.update(n=len(w.log), by=death_seats(w))
        return bool(seats["by"].get(e.id))

    def via_template(e):
        return act_template(w, causing_act(w, e))

    return Readers(cause_verb, attacker_side, victim_held, via_template, seat_held)


def classify(e, rd: Readers, signatures=SIGNATURES) -> list:
    """The codes `e` matches, as `(code, side)`; `side` is the march's `A`/`R` or `None`."""
    out = []
    verb = side = None
    seen = False
    for g in signatures:
        if g["kind"] != e.kind:
            continue
        if not seen:
            verb, side, seen = rd.cause_verb(e), rd.attacker_side(e), True
        cv = g.get("cause_verb")
        if cv == "none" and verb is not None:
            continue
        if cv not in (None, "none") and verb != cv:
            continue
        if "attacker" in g and side != g["attacker"]:
            continue
        if "victim_held" in g and bool(rd.victim_held(e)) != g["victim_held"]:
            continue
        if "via" in g and rd.via_template(e) != g["via"]:
            continue
        if "office" in g and bool(rd.seat_held(e)) != g["office"]:
            continue
        out.append((g["code"], side))
    return out


def terminal_codes(rows) -> frozenset:
    """Codes a case can END on: `ends > 0` and `terminal` not false (XP is the study's mark of later linked trouble)."""
    return frozenset(r["code"] for r in rows if r.get("ends", 0) > 0 and r.get("terminal", True))


def terminal_for(w) -> Callable:
    """`world_q.flows_in`'s terminal test at CODE level, `terminal(e, a)` with `a` the causing act `flows_in`
    already resolved: a kind with signatures is terminal when a code it matches is terminal (`terminal_codes`:
    `ends` above 0 and `terminal` not false), read through `a`'s verb and march side; any other kind when every
    code it maps to is (`world_q.CONCLUDING_KINDS`)."""
    base = readers_for(w)

    def terminal(e, a) -> bool:
        if e.kind in _SIG_KINDS:
            rd = Readers(lambda _: a.verb if a is not None else None, lambda _: world_q.march_side(w, a), base.victim_held, seat_held=base.seat_held)
            return any(c in _TERMINAL for c, _ in classify(e, rd))
        return e.kind in world_q.CONCLUDING_KINDS
    return terminal


_TERMINAL = terminal_codes(MOVES)
# A kind read BY SIGNATURE ALONE: one with a signature that does not carry `via` (`harness/strife.py` says what a `via` signature layers).
_SIG_KINDS = frozenset(g["kind"] for g in SIGNATURES if "via" not in g)

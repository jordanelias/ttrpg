"""`season.loop.predicates` — the `requires:` cells the grammar does not type. The verbs are the keys
of `REQUIRES_PREDICATES` below, which is the owner: this comment names no list and carries no count.

The registry and its decorator live with the functions they register: **a decorator-filled table
lives in the module that defines the decorated things**, or the table is empty at the moment the
loader reads it.

A verb carries a typed cell in `verb_table.yaml` or a predicate here, never both. §8's rule is that
a rule lives once, and a verb carrying both would be two readings of one prose cell.
`test_wa_one_owner_a_verb_has_a_typed_cell_or_a_predicate_and_never_both` is the guard; it reads
`S.REQUIRES_PREDICATES`, which is this module's dict.
"""

from __future__ import annotations

from typing import NamedTuple, Optional

from ..data.requires import binding_from_act
from ..data.verbs import DISPOSAL_EVENTS
from ..data.rosters import (LETTER_ANSWER_KEY, is_stand_in, BINDS_BASES, FOUNDED_CONFERRAL, FOUNDED_REVOCATION, FOUNDER_KEEPS, RELEASABLE_KINDS,
                            RUNG_KINDS, is_season_count)
from ..data.days import FIRST_DAY, LATER, due_day
from ..queries import world_q
from ..gaps import Forbidden, Refusal, Unowned, Unspecified, refusal_of
from ..queries.person_q import ABOUT_KEYS
from ..queries.world_q import (GROWN_KINDS, may_shut, stores_shut, BAN_KIND, DETAIN_KIND, DOCKET_CASE, DOCKET_PETITION, WAR_MOOD, commands, docketed, founded_office_id,
                               founded_post, founds_over, members, opened_by_acts, place_of, restrained)
# B21b.13 (CR-91 (1)): a claim to a territory's mood, the faction test, and the ground reader `_req_utter` asks.
from ..queries.world_q import CLAIM_MOOD, casus_ground, faction_props
# v12 B24a.01: CR-36's reader of a held `resolution` lives in `queries/world_q.py` (the `consent` stem reads it too, and `queries/` may not import
# `loop/`); asked here by `_req_confer` and `_req_revoke`.
from ..queries.world_q import confirming_resolutions
from ..queries.world_q import of_the_parish
from ..queries.world_q import inherited_from      # B37p.03: the estate claim's one predicate, asked again by `_eff_succeed`
from ..queries.world_q import WorldReader         # v17 COURTS/2: the one reading of `with`, asked by `_req_interrogate`
from ..queries.world_q import waiting_matters     # v19 COURT: what `_req_convene` asks
from ..queries.world_q import sits_for_a_rival, stands_over, order_stands      # ED-FA-0117 on an appointment; no oath downward
from ..data.rosters import one_bench
from ..data.rosters import CASUS_GROUNDS     # the trace's list of the grounds asked; which holds is `casus_ground`'s
from ..state.carriers import Office, operand_of, subject_of
from ..trace_log import TRACE
# G3: THE SEAT-AUTHORITY RULES LIVE WITH THE GATE THAT ENFORCES THEM. The write gate's F3 clause
# evaluates `seated_on_the_rung_above` and `REVOCATION_RULES` (T-o) and `has_conferral_basis` (the
# conferral basis), and `state/` may not import the loop. Ruling (3)'s rule is asked of the SEAT
# exercised instead of the actor (`04:332`). The names are imported, not copied, so a precondition
# here and the gate there cannot disagree (`CLAUDE.md` §8) -- and a `monkeypatch` of this module's
# `has_conferral_basis` still reaches both preconditions that call it by that name.
from ..state.gate import (  # noqa: F401 -- `REVOCATION_RULES`, `in_holdings`, `seated_on_the_rung_above` re-exported
    CONCURRED_BASES, CONFIRMED_BASES, titles_held, REVOCATION_RULES, across_chains, has_conferral_basis, has_filler, has_revocation_disposal, in_holdings,
    may_claim, is_parish, may_fill, may_revoke, waits_on_claim, holds_a_town, lord_seat, may_sit, may_wage, purview_reaches, seat_hold, seated_on_the_rung_above, scope_reaches)


# A `requires:` predicate. The table states preconditions in PROSE, which the fold cannot read --
# the same defect `resolve` had, one column along. A verb with a prose precondition and no
# predicate here REFUSES, naming what is missing, rather than silently succeeding.
REQUIRES_PREDICATES: dict = {}


class Answer(NamedTuple):
    """B09.19: A NAMING PREDICATE'S ANSWER, `(ok, clause)`. `clause` is the one of the names the predicate declared at
    `requires_predicate(clauses=...)` that refused it (`None` when admitted). It is truthy exactly when `ok` is, so a caller
    that asks only *did it pass* (`if pred(w, a)`, `assert not pred(w, a)`) reads it as it read the bool, and a bare tuple's
    always-true `(False, name)` is not a trap. `loop/resolve.py::_admits` is the reader of `clause`: it becomes
    `Verdict.failed`, which `row.refusal_for` turns into the kind a KEYED row declares for that clause."""
    ok: bool
    clause: Optional[str] = None

    def __bool__(self) -> bool:
        return self.ok


ADMITTED = Answer(True)


def requires_predicate(verb: str, clauses: tuple = ()):
    """Register `fn` as `verb`'s `requires:` predicate. `clauses` are the names a refusal of it can carry, in branch order:
    THE ONE OWNER OF THEM. A predicate that declares none answers a bare bool, as the others do; one that declares them
    answers `Answer`, and `data/verbs.py::VerbRow.precondition_evaluable` admits a KEYED row of that verb only when its keys
    are exactly these (the loader cannot import `loop/`, so the names reach it through the predicate table)."""
    def deco(fn):
        fn.clauses = tuple(clauses)
        REQUIRES_PREDICATES[verb] = fn
        return fn
    return deco


def _refuse(clause: str, ids: str) -> bool:
    """REM-14: THE CLAUSE A PREDICATE REFUSED ON, LEFT IN THE TRACE. Returns `False`, so a refusing
    branch reads `return _refuse(...)`. The fold's own row (`loop/resolve.py`, "<verb> by <actor>:
    precondition unmet") says THAT a precondition failed; a predicate with several `return False`
    lines could not say WHICH. `"<clause> -> <ids>"` is the cluster-key form `harness/report.py` groups
    DECISION rows by (`what.split(" -> ")[0]`), as `loop/effects_migration.py` writes it.

    ⚠ A TRACE ROW AND NOTHING ELSE. The predicate carries no `observed` reads: returning a `Verdict`
    with them would deposit claims through WITNESS and move the world hash. What a refusal's NAME can
    change is its kind, through `_refuse_at`, and only on a keyed row. (B25.27: a predicate that DECLARES
    `clauses=` and refuses through `_refuse_at` also has its clause named on the refusal Event, as a
    WORLD-ONLY `clause:<name>` read (`data/requires.py::CLAUSE_STEM`), which `loop/resolve.py::_names_clause`
    adds and WITNESS never deposits; a bare-bool predicate, which names nothing, still leaves the trace row alone.)"""
    TRACE.decision(f"{clause} -> {ids}", "E2/S27.1", chose="refuse",
                   alternatives=["admit the act and leave the refusal to the effect or the write "
                                 "gate"])
    return False


def _refuse_at(clause: str, ids: str, said: Optional[str] = None) -> Answer:
    """`_refuse` for a predicate that declares `clauses=`: the same trace row, and the refusal answers `Answer(False, clause)`.
    `clause` is one of the names the caller declared (`test_predicates_clause.py` walks every call and checks it). `said` is the
    trace's phrase where it is a sentence rather than the name (the cluster key `harness/report.py` groups by), PAIRED with the
    name at the branch it describes, so the two cannot drift apart: the name is the owner and the phrase is its gloss."""
    _refuse(said or clause, ids)
    return Answer(False, clause)


# ---------------------------------------------------------------------------
# THE GOVERNANCE SLICE. Jordan, 2026-09-02, asked for governance and management across scales of
# governing bodies. The verbs for it are the eight `binding_decision` rows; `post_remit` and
# `chronicle`, two of `W6`'s five witness channels, need a binding decision.
#
# ⚠ A FACTION DOES NOT ACT. `ARCHITECTURE_V2.md:93` puts *"a faction acting as an actor"* in its
# REFUSAL table at `L1`, with three corpus cases that wanted it, and `H-21` completes it -- *"a
# faction's treasury is matter at the rung or office that holds it"*. Governance at a scale above
# the person is A PERSON HOLDING AN OFFICE acting at a rung, which is what these four do.
# ---------------------------------------------------------------------------


@requires_predicate("confer", clauses=("office", "basis", "term", "conferee", "purview", "nomination", "self_across_chains", "held",
                                       "displacement", "banned", "declined", "put_off"))
def _req_confer(w: "World", a: "Act") -> Answer:
    """Part E, IN FULL: *"the office's **conferral basis**, and 1-per-object: no live `hold` on the
    object, **or** the holder-Proposition has zero live `commit` (§54 it. 20)"*.

    ⚠ BOTH CLAUSES, AND THE `or` DISJUNCT. Dropping a disjunct is an OVER-REFUSAL -- an office
    whose holder-Proposition has no live commit would be refused where Part E admits it -- and `G4`
    weighs that equally with an invention.

    ⚠ G3 (plan position 6) ADDS TWO CONJUNCTS, AND BOTH ARE THE WRITE GATE'S OWN RULES ASKED EARLY.
    `_eff_confer` writes two Tenures that are somebody else's -- it OPENS the conferee's `hold` and,
    on a held office, CLOSES the incumbent's -- and the gate now refuses both unless a basis admits
    them (`04 §C.2` F3). A precondition that admitted what the gate refuses would turn a refusal
    that EMITS (`confer.refused`, `§E2`) into a gate refusal the fold emits unnamed (B03.76), so this asks the
    gate's own predicates, not a copy of them:
      * the CONFERRAL basis -- the seat the act exercises (`Act.via`) has purview over the office
        conferred (`may_fill`: ruling (4), `04:332`'s *"every purview walk uses `via.scope`"*);
      * on a held office, T-o for the incumbent's edge -- `via`'s revocation authority over the
        seat (`may_revoke`: ruling (3)) -- unless the incumbent IS the actor (T-m: his own edge).
    `04 §C.2`'s own F3 note names `confer` beside `revoke` as *"writing `Tenure.until` on an edge
    whose subject is somebody else"*, which is why the displacement is T-o and not a second reading
    of the conferral basis.

    B09.19: THE ANSWER IS `Answer(ok, clause)`, the clause one of those declared on the decorator -- `office`, `basis`,
    `term` (B21.01: the act declares a term that is no positive whole number), `conferee`, `purview` (G3's `may_fill`), `nomination` (v11 CR-36,
    B21c.04: a `nominated` seat with no confirming resolution held, `confirming_resolutions`), `self_across_chains`
    (B21.61: the conferrer seats himself on a seat of another faction than the seat he exercises), `held` (1-per-object: the seat is held and the conferral is to its own holder or
    displaces one who carries a live `commit`), `displacement` (T-o over the incumbent) and `banned` (S-R04.c2.04: the conferee holds a live `ban` reaching the seat's rung). The trace phrase beside each is the
    sentence the REM-14 rows have always carried."""
    obj = office_named_by(a)
    if not obj or not isinstance(obj, str) or obj not in w.offices:
        # (a list `subject`/`office` is unhashable: refuse, never raise)
        return _refuse_at("office", f"{a.actor} on {obj!r}", "a confer names no office the world holds")
    off = w.offices[obj]
    if not has_conferral_basis(off):
        return _refuse_at("basis", f"{a.actor} on {obj!r}", "a confer of an office with no conferral basis")
    # B21.01: A DECLARED TERM IS A POSITIVE WHOLE NUMBER, asked before `may_fill` so a malformed one refuses (and EMITS
    # `confer.bad_term`) where `_declared_term`'s raise would end the season; that raise stays as the backstop for an act that skipped this.
    declared = a.payload.get(TERM_KEY) if isinstance(a.payload, dict) else None
    if declared is not None and not is_season_count(declared):
        return _refuse_at("term", f"{a.actor} on {obj!r} term {declared!r}", "a confer declares a malformed term")
    # Batch B-I close (C1): THE CONFEREE IS A LIVING PERSON. `to` comes from the conferrer's own
    # claims (`known_persons`), which can name somebody since dead, and nothing downstream asks:
    # `_admits` refuses only a missing or self `to`, and the gate admits the hold under the
    # conferral basis, which reads `via` alone. `tell` gets this from its `hearer` conjunct; this row
    # is untyped, so it is asked here -- before `may_fill`'s purview walk, the dearer conjunct.
    conferee = operand_of(a, "to")         # a non-string `to` (a list is unhashable) reads as "": refused, never raised
    if conferee not in w.persons:
        return _refuse_at("conferee", f"{a.actor} to {conferee!r}",
                          "a confer on a conferee who is no living person the world holds")
    if not may_sit(w, conferee):           # B21.60: a seat is held by an individual -- the gate's own `may_sit`, asked early
        return _refuse_at("conferee", f"{a.actor} to {conferee!r}", "a confer on a conferee who may hold no seat: a cohort, or a stand-in")
    if any(one_bench(t.object, obj) for t in w.seat_holds(conferee)):
        return _refuse_at("conferee", f"{a.actor} to {conferee!r} on {obj!r}", "a confer of a second seat on a bench the conferee sits on")
    if (said := a.payload.get(LETTER_ANSWER_KEY)) == LATER:
        return _refuse_at("put_off", f"{a.actor} to {conferee!r} on {obj!r}", "a confer on somebody who was asked and has yet to say")
    if said is not None:      # ED-FA-0141: whether they take a post is theirs to say (`loop/deliberate.py::_settle_approaches`)
        return _refuse_at("declined", f"{a.actor} to {conferee!r} on {obj!r}", "a confer on somebody who was asked and said no")
    if not of_the_parish(w, conferee, off):      # v19 PARISH: a priest is a local
        return _refuse_at("conferee", f"{a.actor} to {conferee!r} on {obj!r}", "a confer of a priest's post on somebody who does not live in that territory")
    if restrained(w, conferee, BAN_KIND, at=off.rung):
        # S-R04.c2.04: A MAN BARRED FROM THE SEAT IS NOT RE-CONFERRED -- the ban `_eff_confer` declines on, asked here as `_req_succeed` asks
        # it, so the refusal names its clause (`confer.banned`) where the fold's own decline left `confer.refused` with nothing observed.
        return _refuse_at("banned", f"{a.actor} to {conferee!r} on {obj!r}", "a confer on a man a live ban bars from the seat's rung")
    if not may_fill(w, a.actor, a.via, off):
        # G3: the seat exercised does not reach the seat conferred
        return _refuse_at("purview", f"{a.actor} via {a.via!r} on {obj!r}",
                          "a confer the seat exercised does not reach the office conferred")
    # v11 CR-36 (B21c.04) step 4: A `nominated` SEAT IS CONFERRED ONLY AS A CONFIRMATION -- the actor holds a resolution naming the seat and
    # the conferee, made through another seat (`confirming_resolutions`); `confer.refused` otherwise (asked again in `_eff_confer`).
    if off.conferral in CONFIRMED_BASES and not confirming_resolutions(w, a.actor, a.via, obj, conferee):
        return _refuse_at("nomination", f"{a.actor} via {a.via!r} on {obj!r} to {conferee!r}",
                          "a confer of a nominated seat with no resolution held naming it and the conferee, made through another seat")
    # B21.61 (`16_PESSIMIST_FA_B` edit 2, A-105): NO SELF-CONFERRAL ACROSS CHAINS OF SEATS. A conferrer seating HIMSELF on a seat of another
    # faction than the seat he exercises is refused (`Office.faction`, the resolved faction); inside one chain it is admitted as before, and a
    # conferral on another person across chains is priced, not refused (`rosters.yaml: obstacle_terms`' `cross_chain`).
    if sits_for_a_rival(w, conferee, off) or (conferee == a.actor and across_chains(w, a.via, obj)):      # ED-FA-0117 holds for an appointment as for a joining
        return _refuse_at("self_across_chains", f"{a.actor} via {a.via!r} on {obj!r}",
                          "a confer on himself of a seat of another chain of seats")
    if waits_on_claim(w, off):
        return _refuse_at("basis", f"{a.actor} on {obj!r}", "a confer of a dead duke's own seat before the duchy is taken")
    tenures = w.tenures                    # one view for the three scans below
    if not any(t.kind == "hold" and t.object == obj and t.live for t in tenures):
        return ADMITTED                    # 1-per-object satisfied
    # THE `or` DISJUNCT: a held office is still conferrable when the holder-Proposition carries
    # no live `commit`. §54 item 20.
    # ⚠ READ AGAINST THE ROW AT IN-53 step (4) AND KEPT, WITH THE REASON. §54 item 20 (*"a
    # memberless faction's `hold`"*) counts the live `commit` edges TO a Proposition that HOLDS; this
    # counts any live `commit` BY the holder. The literal reading is unreachable as built: a `hold`
    # is a PERSON's edge (`holonic §15`; `World._refuse_bad_hold`), so no Proposition holds a seat,
    # and the tree already migrated the row to the holder (`harness/probes.py` F2: *"~~holder-
    # Proposition~~ -> holder, per `holonic §15`"*). Taking the literal reading would make this
    # disjunct, and with it `confer`'s displacement under T-o, dead code
    # (`test_g3_not_yours.py::test_g3_confer_refuses_at_the_precondition_what_the_gate_would_refuse`
    # arm `c3` reddens, measured); F2's *"zero commits to the cause he held it for"* needs a
    # seat -> cause map nothing declares. Neither is this position's to invent; left as it is.
    # H-133 (B21b.23): EVERY live holder of the seat, the set `_eff_confer` closes (a seat has one live `hold` in every built world, so for one holder this reads
    # as before; the refusal names the holder it refused on).
    holders = [t.subject for t in tenures if t.kind == "hold" and t.object == obj and t.live]
    if a.actor in holders and conferee != a.actor and lord_seat(w, off) and holds_a_town(w, conferee):
        return _refuse_at("held", f"{a.actor} to {conferee!r} on {obj!r}", "a hand-over to one who already sits as lord of a town")      # v19 DEPUTIES
    if not holders or conferee in holders:
        # B-I close, Phase 3 F1: conferring a seat on its own holder changes nothing but closes and
        # reopens his edge
        return _refuse_at("held", f"{a.actor} to {conferee!r} on {obj!r}", "a confer of a seat on its own holder")
    for holder in holders:
        if not (holder == a.actor and lord_seat(w, off)) and not is_stand_in(holder) and any(t.kind == "commit" and t.subject == holder and t.live for t in tenures):      # v19 DEPUTIES: one may pass on a town they hold themselves
            return _refuse_at("held", f"{a.actor} displacing {holder!r} on {obj!r}",
                              "a confer displacing a holder who carries a live commit")
    # G3: displacing the holder CLOSES HIS EDGE -- T-o, through the seat exercised.
    others = [h for h in holders if h != a.actor and not is_stand_in(h)]      # ED-FA-0126: a stand-in gives way to whoever is appointed
    if others and (is_parish(off) or not may_revoke(w, a.actor, a.via, off)):      # a priest is dismissed, a deed of its own, and never merely replaced
        return _refuse_at("displacement", f"{a.actor} via {a.via!r} displacing {others[0]!r} on {obj!r}",
                          "a confer displacing a holder the seat exercised has no revocation authority over")
    return ADMITTED


@requires_predicate("motion")
def _req_motion(w: "World", a: "Act") -> bool:
    """v19 MOTION: TO BRING ONE, `world_q.motion_open` admits the actor against the man named, `heir_to_name` on the seat of theirs whose next holder is to be named, or `leave_open` on the land named. TO COUNT ONE (`MOTION_KEY`, the act `loop/calendar.py::fall_due` mints on
    the day), the Date is about that man or land and falls today, and the actor is its mover, or for Parliament's whoever presides."""
    p, subject = w.persons.get(a.actor), subject_of(a)
    if p is None:
        return _refuse("motion", f"{a.actor} is no person")
    did, now = a.payload.get(world_q.MOTION_KEY) if isinstance(a.payload, dict) else None, (w.tick, a.day or FIRST_DAY)
    if did is not None:
        d = w.dates.get(did)
        if not d or d.get("against") != subject or (d["due_at"], due_day(d)) != (w.tick, a.day):
            counts = False
        elif world_q.for_parliament(w, d):
            counts = world_q.question_stands(w, d) and world_q.presiding(w, did) == (a.actor, a.via)
        else:
            counts = d.get("caller") == a.actor and world_q.motion_record(w, d["seat"], subject) is not None
        return counts or _refuse("motion", f"{did} is no motion for {a.actor} to count today")
    if world_q.needs_count(w, subject):
        return world_q.leave_open(w, p, subject, now) is not None or _refuse("motion", f"{a.actor} may ask no leave on {subject!r}")
    if subject in w.offices:
        return world_q.heir_to_name(w, p, subject, now) is not None or _refuse("motion", f"{a.actor} may have nobody named to follow them in {subject!r}")
    if subject not in w.persons or world_q.motion_open(w, p, subject, now) is None:
        return _refuse("motion", f"{a.actor} may bring no motion against {subject!r}")
    return True


@requires_predicate("succeed", clauses=("operand", "banned", "claim"))
def _req_succeed(w: "World", a: "Act") -> Answer:
    """v10 IN-61 (RS-27): THE HEIR'S CLAIM -- *admitted iff the throne has no live `hold` and the actor
    holds `successions[throne]`*. The seat is the act's `subject` (the classed `Office` referent of the
    question he answers: `world_q.seats_named`, the vacancy he was told of). The whole test is the write
    gate's own `may_claim`, asked with the seats the actor holds live -- so a claim the gate would refuse
    is refused here first and EMITS (`succession.refused`) rather than raising `NotYours` out of the fold.
    Untyped: the closed grammar has no cell for *no live `hold` on the subject* nor for a roster lookup.

    B09.19: THE ANSWER IS `Answer(ok, clause)`: `operand` (the subject is no seat), `banned`, and `claim` -- the gate's own
    `may_claim` refusing (a live hold on the seat, or no `successions` entry the actor holds), which the declared two did not
    name and which now leaves its trace row like every other refusing branch."""
    seat = subject_of(a)                   # a non-string `subject` (a list is unhashable) reads as "": refused, never raised
    if seat not in w.offices:
        # B37p.03 (CP-T10-07, AM-F-02): AN ESTATE OBJECT, a Record or a Rung a dead man left (`World.estates`), under the `inheritance` basis --
        # admitted for exactly its heir while nobody holds it (`world_q.inherited_from`, which `_eff_succeed` asks again); anybody else's is `claim`.
        if seat and any(seat in e["objects"] for e in w.estates.values()):
            if inherited_from(w, a.actor, seat) is not None:
                return ADMITTED
            return _refuse_at("claim", f"{a.actor} on {seat!r}", "an estate claim by one who is not its heir")
        return _refuse_at("operand", f"{a.actor} on {seat!r}")
    if restrained(w, a.actor, BAN_KIND, at=w.offices[seat].rung):
        # a banned man is seated by no route within the banning seat's reach (`confer` declines him, `_req_oblige` 5)
        return _refuse_at("banned", f"{a.actor} on {seat!r}")
    titles = titles_held(w, a.actor)
    if may_sit(w, a.actor) and may_claim(w, a.actor, w.offices[seat], titles):     # B21.60: `may_sit`, the gate's own, asked first
        return ADMITTED
    return _refuse_at("claim", f"{a.actor} on {seat!r}", "a succeed the heir's claim does not admit")


#: IN-10 (b): THE PAYLOAD KEY A `confer` DECLARES ITS SEAT-HOLD'S TERM UNDER -- the carrier's own field name (`Tenure.term`), not a
#: `requires_operands` member: no typed cell binds it (the row is untyped), exactly as `create_record`'s act-declared `stages` and a
#: hand-built `confer`'s `office` are payload keys the effect reads and no cell does. A computed act carries none. It lives beside
#: `office_named_by`, the other payload key `confer` reads, because `_req_confer` asks it before `loop/effects_governance.py`
#: (which imports this module) reads it; the seat row's `term:` (`offices.yaml`) is the same word.
TERM_KEY = "term"

#: B21.69 (`IS-B3-FA-07`, A-105): THE PAYLOAD KEY A `revoke` DECLARES THE ACTS THE HOLDER KEEPS UNDER -- a partial revocation, a reduction of his
#: grant, rolled as the whole strip is. Absent: the full revocation of today. Like `TERM_KEY` it is no `requires_operands` member (the roster is
#: closed at eight); a computed `revoke` carries none. Read by `_req_revoke` (its shape) and `_eff_revoke` (the re-stamp), which it sits beside.
KEEPS_KEY = "keeps"


def office_named_by(a: "Act") -> "Optional[str]":
    """THE OFFICE A `confer` ACT NAMES -- the one reader `_req_confer` and `_eff_confer` share
    (IN-53 step 2).

    A hand-built act supplies it on the payload's `office` key (the corpus overlays,
    `corpus_run._check_office`); a COMPUTED act carries it as its `subject`, the classed Office
    referent of the question it was formed from (`queries/world_q.py::questions_for`'s vacancies),
    read through `binding_from_act`, the fold's own binding. `office` wins where both are present,
    so no hand-built act changes meaning; `None` when the act names neither. `revoke` is a caller
    too (B21.13, BIND_C commit C2): `_req_revoke` and `_eff_revoke` read the seat through it, so a
    computed `revoke`, which carries the seat as `subject`, reaches its roll. `establish` is not a
    caller: the office it names does not exist yet (`office_described_by`)."""
    d = a.payload if isinstance(a.payload, dict) else {}
    return d.get("office") or binding_from_act(a).get("subject")


def office_described_by(a: "Act") -> "Optional[Office]":
    """THE OFFICE AN `establish` ACT DESCRIBES, read once for the precondition and the effect.

    The operands are the office overlay's own keys (`corpus_run._check_office`,
    `boot/realm.py::build_realm`): `office` (the id), `post`, `rung`, `remit`, `body` and/or `faction`,
    `conferral`, `revocation`. `None` when the id, post, rung or remit is absent, or any operand is
    not the shape the constructor takes -- which is every COMPUTED `establish` today, because the
    row is untyped and `operands_for` carries nothing (`15c` is what changes that).

    ⚠ OTHERWISE IT CONSTRUCTS THE `Office`, AND THE CONSTRUCTOR'S RAISES PROPAGATE. That is the
    point: `Office.__post_init__` is where a remit act is checked against `REMIT_ACTS` (`Unowned`),
    where `office_faction` refuses an unknown body or faction, a mismatch or an office belonging to
    nothing (`Unspecified`/`Forbidden`), where a title seated in a body is refused
    (`Forbidden`), and -- since `13d-i` -- where a declared `conferral` or `revocation` off its
    roster is refused (`Unspecified`). `corpus_run._check_office` validates an overlay the same
    way, for the reason it gives: *the validator is the constructor, not a second copy of its
    rules*. The object returned
    is held by nothing -- no `World` is read or written here."""
    d = a.payload if isinstance(a.payload, dict) else {}
    oid, post, rung, remit = d.get("office"), d.get("post"), d.get("rung"), d.get("remit")
    if not all(isinstance(x, str) and x.strip() for x in (oid, post, rung)):
        return None
    if not isinstance(remit, (list, tuple)) or not all(isinstance(x, str) for x in remit):
        return None
    body, faction = d.get("body"), d.get("faction")
    conferral, revocation = d.get("conferral"), d.get("revocation")
    if not all(x is None or isinstance(x, str) for x in (body, faction, conferral, revocation)):
        return None
    return Office(oid, post, rung, list(remit), conferral=conferral, revocation=revocation,
                  body=body, faction=faction)


# v11 CR-25 (CR-11's design §1): WHAT A COMPUTED FOUNDING DECLARES is `offices.yaml: founding:` (B04.23), read here
# through `data/rosters.py` (`FOUNDER_KEEPS`, `FOUNDED_CONFERRAL`, `FOUNDED_REVOCATION`) and checked against their
# rosters at load. The id rule and the post rule are `queries/world_q.py`'s (`founded_office_id`, `founded_post`): the
# stamp that offers a holding and the derivation that founds it read the one owner.


def office_founded_by(w: "World", a: "Act") -> "Optional[Office]":
    """THE OFFICE AN `establish` ACT FOUNDS, WITH THE WORLD (v11 CR-25, CR-11's design §1; [ASSUMPTION; medium;
    Jordan to correct; revert: drop `holdings_to_found` and the derivation]) -- `office_described_by`'s
    World-taking sibling, read once for the precondition and the effect (`_req_establish`, `_eff_establish`), so
    the two cannot disagree on what is founded.

    A HAND-BUILT ACT CARRYING THE OVERLAY KEYS KEEPS ITS READING: where `office_described_by(a)` returns an
    office, that office is returned unchanged, and is admitted by the same `founds_over` check (H-291): asked of
    the actor, the seat `Act.via` names and the described office's rung, exactly as the derived arm asks it, and
    `None` where it refuses (`_req_establish` names that clause). Otherwise the office is DERIVED from what a
    computed act already carries -- `subject`, a rung, and `Act.via`, the seat exercised (`state/carriers.py::Act`) -- with no ninth
    operand and no office coined by name:

      rung        `subject`, admitted by `queries/world_q.py::founds_over`'s four conjuncts (holding, purview,
                  rank, the seat on its parent);
      post        `queries/world_q.py::founded_post` (`offices.yaml: titles.domains`, `TITLE_DOMAINS`, post -> kind,
                  read in reverse for the rung's kind), as data and never a branch on a kind; where a kind has two posts (King/Queen,
                  Duke/Duchess, Count/Countess) the FIRST IN AUTHORED ORDER [ASSUMPTION; medium; Jordan to
                  correct; revert: the second, or the eventual holder's];
      faction,    the exercised seat's (a seat with a `body` founding a titled post is refused by the constructor,
      body        `refuse_a_title_in_a_body`, which clause 1 translates to False);
      remit       the founder's GRANT on the seat (`seat_hold(...).granted_acts`, the `13e` snapshot of the seat's
                  `remit_acts` that `_eligible` reads -- the design names `remit_acts`; the two are equal unless the
                  office was hand-mutated after seating, and `13e` makes the grant the one consumer read
                  [ASSUMPTION; medium; Jordan to correct; revert: the office's `remit_acts`]) less
                  `FOUNDER_KEEPS` (`offices.yaml: founding: keeps`, where its [ASSUMPTION] mark now sits);
      conferral   `FOUNDED_CONFERRAL`; revocation `FOUNDED_REVOCATION`; id `founded_office_id(rung, post)`.

    `None` when the seat or the subject is absent, a conjunct refuses, or no post names the rung's kind.
    ⚠ THE CONSTRUCTOR'S RAISES PROPAGATE, as `office_described_by`'s do, and for its reason: the caller
    translates them (clause 1)."""
    off = office_described_by(a)
    held = seat_hold(w, a.actor, a.via)
    seat = w.offices[a.via] if held is not None else None
    if off is not None:
        # H-291: the overlay arm asks the call the derived arm makes, for the described office's rung
        return off if seat is not None and founds_over(w, a.actor, seat, off.rung) else None
    rung = subject_of(a)
    if seat is None or not founds_over(w, a.actor, seat, rung):
        return None
    post = founded_post(w, rung)
    if post is None:
        return None
    return Office(founded_office_id(rung, post), post, rung,
                  [x for x in held.granted_acts if x not in FOUNDER_KEEPS],
                  conferral=FOUNDED_CONFERRAL, revocation=FOUNDED_REVOCATION,
                  body=seat.body, faction=seat.faction)


@requires_predicate("establish", clauses=("office resolves", "rung held", "conferral basis", "filler", "re-founding",
                                          "may fill", "reduction is revocation"))
def _req_establish(w: "World", a: "Act") -> Answer:
    """W3's row: *"the establishing office's conferral basis, and a rung to establish it at"*.

    ⚠ THE READING, STATED BECAUSE THE PROSE ADMITS TWO: *the establishing office* is THE OFFICE
    THE ACT DESCRIBES -- the one being founded, or re-remitted on an id that already exists -- and
    NOT the office the actor sits in. The basis `_req_confer` tests is a property of the office
    being FILLED (*"the office's conferral basis"*), so read the same way here it asks whether the
    new seat declares how it is filled. The other reading makes the founder's own seat's basis
    decide whether ANY office may be founded, which nothing in the row motivates; and it would let
    an establish found a seat with no basis, which `_req_confer` then refuses forever -- an office
    that exists and can never be filled. Eligibility (`remit:confer`) already says who may act.

    FOUR CLAUSES, EACH A REFUSAL AND NONE A RAISE -- a `NotYours` from inside the effect's `apply()`
    is caught by the fold since B03.76 and emits the row's refusal (a Tenure write put back, an
    entity the same `apply()` wrote kept), so a refusal asked HERE is cleaner and writes nothing:
      1. the office resolves: `office_founded_by` returns one (since v11 CR-25: the overlay keys
         `office_described_by` reads, else the derivation from `subject` and `Act.via`; since H-291 either
         arm only where `founds_over` admits it, an overlay act refused there naming its own clause), and the constructor's refusals
         (the three it raises) are translated to False HERE, so each rule still lives once, in the
         constructor. They remain the loud backstop inside the effect;
      2. its rung is one the world holds;
      3. it has a conferral basis, by the ONE basis test `_req_confer` also asks;
      4. its id is new -- held by no collection (a `hold` opened on it early is what the effect
         re-stamps) -- or it is an EXISTING office and the act changes its remit and nothing else.

    ⚠ CLAUSE 4's SECOND ARM IS A REMIT CHANGE, NOT A REFUSAL. `establish` is the only verb whose
    `writes:` name the office's remit, so refusing it on an existing id would leave no act able to
    change a remit. Any other difference -- a different post, rung, body, faction, conferral or
    revocation -- REFUSES: naming a different belonging for an existing id is re-founding, which
    `writes:` does not declare. The act restates the office in full; an operand it omits is read
    as the constructor reads it (`None`), never filled from the office it would replace.
    ⚠ SO AN OFFICE WITH NO RUNG (`Office.rung` is Optional, the office-cluster case §6.2) cannot
    have its remit changed by this verb: clause 2 requires a rung and clause 4 requires the same
    one. That is the row's prose, applied, not a choice made here.

    ⚠ CLAUSE 5 IS G3's, AND IT EXISTS BECAUSE `13f`'s RE-STAMP WRITES OTHER PEOPLE'S TENURES -- a
    fourth live non-owner write the G3 plan text did not list beside `revoke`, `confer` and
    `kill / wound`. `_eff_establish` re-stamps the grant (`Tenure.payload`) on every live `hold` on
    the office, and a sitting holder's `hold` is HIS edge -- the ACTOR's OWN included, since T-m
    never admits re-granting a seat-hold (`state/gate.py::tenure_write_basis`, corrected by G3's
    own antagonist pass). The write gate admits the re-stamp only under the conferral basis -- the
    authority that may fill a seat may re-grant it -- so this refuses first, with the gate's own
    predicate, whenever ANY live hold exists on the office, self included: 5. the seat the act
    exercises may fill the office (`may_fill`: purview over its rung, `via` not the office itself).
    A founding is unaffected, since there is no hold yet for `may_fill` to be asked about; ⚠ since
    v11 CR-25 (H-144 (b)) a VACANT EXISTING office is no longer: any existing office asks it, and since
    B21.69 a re-stamp that reduces a sitting holder's grant is refused at the clause (`reduction is revocation`),
    for it is a revocation and `revoke` carries it. A re-stamp that changes no grant writes nothing the gate would see,
    and this still asks `may_fill` -- mirroring `_grant_remit`'s equal-grant test here would be a second copy of it (§8).

    B09.19: THE ANSWER IS `Answer(ok, clause)`, the clause one of the seven declared on the decorator, in branch order:
    `office resolves` (clause 1: the constructor's refusals, an overlay act `founds_over` refuses, an operand missing),
    `rung held` (2), `conferral basis` (3), `filler`, `re-founding` (4: a different belonging, and an id some other class
    holds, which clause 4's *the id is new* also refuses), `may fill` (5) and `reduction is revocation`."""
    # v11 CR-25: the overlay keys, else the derivation from subject and via. GO-10 (B41.03): the constructor's refusal comes back as a
    # `Refusal` value (`gaps.py::refusal_of`) and is translated, never filled.
    off = refusal_of(lambda: office_founded_by(w, a),
                     (Unowned, "office refused"), (Unspecified, "office refused"), (Forbidden, "office refused"))
    if isinstance(off, Refusal):
        return _refuse_at("office resolves", f"{a.actor} via {a.via!r}", "an establish the office's constructor refused")
    if off is None:
        described = office_described_by(a)
        if described is not None:
            # H-291: an overlay act whose seat does not found over the described rung (clause 1's own refusal)
            return _refuse_at("office resolves", f"{a.actor} via {a.via!r} at {described.rung!r}",
                              "an establish over a rung the seat exercised does not found over")
        return _refuse_at("office resolves", f"{a.actor} via {a.via!r}", "an establish lacking an operand the office needs")
    if off.rung not in w.rungs:
        # "a rung to establish it at"
        return _refuse_at("rung held", f"{a.actor} at {off.rung!r}", "an establish at no rung the world holds")
    if not has_conferral_basis(off):
        # "the establishing office's conferral basis"
        return _refuse_at("conferral basis", f"{a.actor} on {off.id!r}",
                          "an establish of an office with no conferral basis")
    if not has_filler(off):
        # a seat only the heir's claim opens, with no title passing it (v10 IN-61)
        return _refuse_at("filler", f"{a.actor} on {off.id!r}",
                          "an establish of a seat only the heir's claim opens, with no title passing it")
    held_as = w.class_of(off.id)
    if held_as is not None:
        if held_as != "Office":
            # the id is a person's, a rung's... -- `class_of` ambiguity
            return _refuse_at("re-founding", f"{a.actor} on {off.id!r}", "an establish on an id some other class holds")
        cur = w.offices[off.id]
        if not (off.post == cur.post and off.rung == cur.rung and off.body == cur.body
                and off.faction == cur.faction and off.conferral == cur.conferral
                and off.revocation == cur.revocation):
            # re-founding, which `writes:` does not declare
            return _refuse_at("re-founding", f"{a.actor} on {off.id!r}",
                              "an establish naming a different belonging for an existing office (re-founding)")
    # 5. G3 -- the re-stamp writes EVERY sitting holder's grant, the actor's own included.
    #
    # ⚠ THE ACTOR'S OWN HOLD IS NOT EXCLUDED: T-m NEVER admits re-granting a seat-hold
    # (`state/gate.py::tenure_write_basis`, `04:330`), not even the actor's own, so a sole holder's
    # re-stamp needs `may_fill` exactly as another person's does -- else `p_king`, sole holder of
    # `off_mayor`, re-establishing it via `off_mayor` itself would pass this precondition and
    # raise an UNCAUGHT `NotYours` inside `_fold`. A FOUNDING IS UNAFFECTED: no holder exists yet,
    # so `may_fill` is asked only where a live `hold` already exists to re-stamp (or the id is an
    # existing Office, below).
    #
    # v11 CR-25, M8 taken, H-144 (b) [ASSUMPTION; medium; Jordan to correct; revert: `return not held or
    # may_fill(...)` over `held` alone]: A REMIT CHANGE ON AN EXISTING OFFICE, VACANT OR HELD, ASKS `may_fill`
    # (and so the exercising seat's purview). The test is "the id is an existing Office", which clause 4
    # computed as `held_as == "Office"`, no longer "a live hold exists": a vacant office was re-remittable from
    # anywhere in the realm. A founding is no existing office; its purview check is `founds_over`'s (ii).
    holds = [t for t in w.tenures if t.kind == "hold" and t.object == off.id and t.live]
    if (held_as == "Office" or holds) and not may_fill(w, a.actor, a.via, off):
        return _refuse_at("may fill", f"{a.actor} via {a.via!r} on {off.id!r}",
                          "an establish on an existing office the seat exercised does not reach")
    # v11 CR-25, M8 taken, H-132 (b) [ASSUMPTION; medium; Jordan to correct; revert: drop this clause]; B21.69
    # (`IS-B3-FA-07`, A-105): A REDUCTION IS A REVOCATION, AND `establish` IS NOT ITS VERB. A re-stamp that drops from a
    # sitting holder's grant (`Tenure.granted_acts`, the snapshot the re-stamp overwrites) an act the new remit does not
    # carry is refused: one verb, one draw and one gate basis carry every revocation (`revoke`, with its `keeps`
    # operand, `_eff_revoke`; the gate's `T-o` reads a re-stamp that drops an act as the partial revocation it is,
    # `state/gate.py::tenure_write_basis`). Asked only where a live hold exists, because H-132 concerns a sitting holder's
    # grant [ASSUMPTION; medium; Jordan to correct; revert: ask it on every existing office]. (A hold opened on the id
    # before the office existed carries no grant to reduce, so the clause needs the office: `held_as == "Office"`.)
    keeps = set(off.remit_acts)
    if held_as == "Office" and any(set(t.granted_acts) - keeps for t in holds):
        return _refuse_at("reduction is revocation", f"{a.actor} via {a.via!r} on {off.id!r}",
                          "an establish reducing a sitting holder's grant, which is a revocation and is `revoke`'s")
    return ADMITTED


@requires_predicate("release")
def _req_release(w: "World", a: "Act") -> bool:
    """`04 §A.3` row 14: *one `release` verb, eligibility `own`, generic over kind*. Part E:
    *"a live tenure of a releasable kind, owned by the actor, toward the subject"*.

    THREE CLAUSES, AND THE FIRST IS THE ONE THE DESIGN IS ABOUT. `t.subject == a.actor` is
    eligibility `own` made real: `_eligible` returns True for every `own` verb without looking at
    anything (*"every person may attempt their own acts"*), so a verb whose whole point is that it
    acts on WHAT THE ACTOR HOLDS must check ownership in its precondition or it is a licence to
    close other people's edges.

    ⚠ THIS CANNOT FABRICATE, AND THAT IS STRUCTURAL RATHER THAN CAREFUL. `_eff_oblige` was reverted
    (F8, `ED-IN-0211`) for opening a Tenure to `einhir_texts`, a bare string naming no entity,
    because an OPENER takes an id and asserts a relation into existence. A CLOSER scans relations
    that already exist: a subject naming nothing matches no Tenure, the effect touches nothing, and
    the fold emits `release.refused`. There is no path here that mints a fact about a thing nobody
    named -- which is why the antonym half of Jordan's ruling is buildable today while the opener
    half waits on distinct operands (`decision/options.py:307-312`).

    ⚠ `contain` IS EXCLUDED BY THE ROSTER, NOT BY A LITERAL HERE. See `RELEASABLE_KINDS`."""
    subj = subject_of(a)
    if not subj:
        return _refuse("a release names no subject", a.actor)
    owned = [t for t in w.tenures
             if t.subject == a.actor and t.object == subj and t.kind in RELEASABLE_KINDS and t.live]
    if not owned:
        return _refuse("a release of a tenure the actor does not own toward the subject "
                       "(live, of a releasable kind)", f"{a.actor} toward {subj!r}")
    # VRES §4 edit 1 (A-37, B21.07): A PARTY DOES NOT RELEASE AN EDGE A BENCH IMPOSED -- an imposed service ends by its term maturing
    # at MATTER (`_eff_pardon` closes only a restraint, never an `oblige`). `_eff_release` closes EVERY live edge the actor owns toward the
    # subject, so one such edge among them refuses the act. The opening Event is the first logged Event naming the edge whose causing
    # Act (`state/attribution.py::causing_act`) is of a verb that opens its kind (`_OPENERS_FROM_EFFECTS`, `opened_by_acts`' proxy:
    # a later closure naming the edge is not its opening), and the act is a bench's when that verb is a `DISPOSAL_EVENTS` key
    # (`rosters.yaml: own_edge_declines: disposal`). No field is added to `Tenure`.
    if any(act.verb in DISPOSAL_EVENTS for _e, act in opened_by_acts(w, tuple(owned)).values()):
        return _refuse("own: an edge a bench imposed is not the party's to release (A-37)",
                       f"{a.actor} toward {subj!r}")
    return True


@requires_predicate("oblige", clauses=("seat", "binds", "own_seat", "one_edge", "banned"))
def _req_oblige(w: "World", a: "Act") -> Answer:
    """Plan position `17a` (r2 item 9; `03_SEATS_AND_CONTENT.md` §A.9; `05` §A.1.5 RULED (b)): *the
    subject is a seat whose `binds` admits the joiner, the actor does not hold it, and no live
    `oblige` from the actor to it*. The seat rides `subject`, as `commit`'s Proposition does and as
    `release` -- the closer every `oblige` ends through -- reads it back.

    ⚠ `_eff_oblige` WAS WRITTEN AND REVERTED ONCE, AND THIS IS WHY IT HAS A PRECONDITION (`ED-IN-0211`,
    recorded at `_req_release` above): it opened a Tenure to `einhir_texts`, a bare string naming no
    entity, because an OPENER takes an id and asserts a relation into existence. `03` §A.9: *"the
    re-build must take the id from the payload and refuse a non-office: that is `_req_oblige`'s
    job."* So clause 1 is the reversion's own lesson.

    FIVE CLAUSES (four until v9 SC-03a), EACH A REFUSAL (`duty.refused`) AND NONE A RAISE:
      1. the subject is a seat somebody holds -- `w.offices` and a live `hold` (BONDS/2). A person, a rung, a Record, a bare string or a vacant seat refuses.
         (`holonic §15` also allows `oblige : Person -> Person`; no position builds that half, and
         `establishment_of` asks only about seats, so admitting it here would open edges nothing
         reads.)
      2. the seat's `binds` is a rostered basis (`BINDS_BASES`) -- `ARCH F.17`'s own resolution,
         *"`oblige`'s `requires` reads the seat's `binds`"*, taken as r2 `05` RULED (b) takes it and
         over `03` §A.9's refusal of it. `has_conferral_basis`'s shape one field along: the
         constructor refuses an off-roster value at build, and this asks membership at the act. ⚠
         ONE BASIS IS RULED (`members_by_admission`: the joiner's own act admits him), so every
         seat constructed today passes -- conceded in the roster's own note, and a second basis
         arrives with its rule HERE, not as a value this line would read as the first.
      3. the actor does not hold the seat -- the occupant is not his own staff. `establishment_of`
         returns those who serve and `hold_force` the one who sits (§22); `03` §A.14's schema
         refuses a seat's `obligees:` naming its `holder` for the same reason. Asked as `_req_confer` asks it, by a
         scan for the actor's own live `hold`, and NOT through `world_q.hold_force`, which RAISES on
         two live holders: a precondition that raised would kill the season where `duty.refused`
         should emit, and whether a seat has one holder is not this verb's question.
      4. no live `oblige` from the actor to this seat -- one edge per pair. `oblige` is MANY per
         person (`holonic §15`; probe `P40` holds two), never two to the same seat, which would make
         `establishment_of` list one person twice.
      5. v9 SC-03a (#453 §10.4 step 3, §8.1 Excommunication): the actor holds no live `ban` -- a
         banned person cannot serve (`world_q.restrained`, the restraint's one read) a seat within the
         banning seat's reach: asked `at` this seat's rung (B21.02) [ASSUMPTION; medium; Jordan to
         correct; revert: drop the argument].
    ⚠ NOT BUILT, AND SAID SO: `03` §A.9's reach clause (*"its `rung` reaches the actor's containing
    rung"*). `05` RULED (b) closes `ARCH F.17` by `binds` *"rather than by a substitute rule"*, and the
    reach clause was part of `03`'s substitute. A person may oblige to a seat from anywhere; what he
    LEARNS through it is place-bound (`epistemic._ch_post_remit`: at the seat or nothing).

    ⚠ NO COMPUTED ACT REACHES THIS TODAY, and that is the row's `counterparty: subject`, not this
    predicate: on the UNTYPED row no operand is carried, so `opening_set` forms no `oblige`
    Candidate at all -- `give`'s precedent (plan position 16) for a second party the chooser cannot
    yet name -- and no Question's referent is ever a seat in any case (plan position `15` measured
    it for `petition`). An `oblige` executes from an act that names its seat.

    B09.19: THE ANSWER IS `Answer(ok, clause)`, the clause being the name each of the five numbered above carries on the
    decorator (`seat`, `binds`, `own_seat`, `one_edge`, `banned`)."""
    seat = subject_of(a)
    off = w.offices.get(seat) if seat else None
    if off is None:
        # 1. an opener takes a SEAT's id (ED-IN-0211)
        return _refuse_at("seat", f"{a.actor} on {seat!r}")
    if not any(t.kind == "hold" and t.object == seat and t.live for t in w.tenures):
        # 1b. BONDS/2 (v17): a seat nobody holds takes no oath -- there is no one to swear to. Scanned, not `hold_force`, which raises on two holders (clause 3's reason). The
        # clause is `seat`'s (`duty.no_seat`): to the joiner an empty chair is no seat to serve. [ASSUMPTION; medium; Jordan to correct; revert: delete these two lines.]
        return _refuse_at("seat", f"{a.actor} on {seat!r}")
    if off.binds not in BINDS_BASES:
        # 2. ARCH F.17: the seat's `binds` admits the joiner
        return _refuse_at("binds", f"{a.actor} on {seat!r}")
    mine = [t for t in w.tenures if t.subject == a.actor and t.object == seat and t.live]
    if any(t.kind == "hold" for t in mine) or stands_over(w, a.actor, off):
        # 3. the occupant is not his own seat's obligee, nor is one whose own seat already stands over it (a great lord swears to none of his underlings)
        return _refuse_at("own_seat", f"{a.actor} on {seat!r}")
    if any(t.sworn for t in mine):
        # 4. one oath per (person, seat). B28.03: an obedience to the seat's writ (`Tenure.obeyed`) is no oath and does not bar his swearing one. v19 SENTENCE (CRT-113): NOR IS A SENTENCE A JOB: an edge a
        # bench imposed (`Tenure.imposed`) does not bar it either. (`release` of the seat stays refused while a sentence stands, `_req_release`.) [ASSUMPTION; medium; Jordan to correct; revert: `t.kind == "oblige" and not t.obeyed`.]
        return _refuse_at("one_edge", f"{a.actor} on {seat!r}")
    if restrained(w, a.actor, BAN_KIND, at=off.rung):
        # 5. v9 SC-03a: a banned man serves no seat
        return _refuse_at("banned", f"{a.actor} on {seat!r}")
    return ADMITTED


def charged_file(w: "World", subj: str) -> Optional[str]:
    """B25.10 (S2C §5) -- THE RECORD A DOCKET ITEM NAMING `subj` CARRIES THE CHARGE ON, or `None`: the item's case file (`DOCKET_CASE`, what `open_case` minted) or its petition
    (`DOCKET_PETITION`, what `carry` docketed; `world_q.case_file_of` calls it its own case file), whichever names `subj` as what the document is ABOUT (`person_q.ABOUT_KEYS` for its kind,
    the one owner of that key; the case file first). The one reading of 'is he charged and on what file': `_req_interrogate`'s clause 3 asks it, and `_eff_interrogate` files the confession
    on the Record it names, so what was admitted is what is written."""
    for item in docketed(w, subj):
        for rid in (item.get(DOCKET_CASE), item.get(DOCKET_PETITION)):
            rec = w.records.get(rid)
            said = rec.subject_matter if rec is not None and isinstance(rec.subject_matter, dict) else {}
            if rec is not None and said.get(ABOUT_KEYS.get(rec.kind)) == subj:
                return rid
    return None


@requires_predicate("interrogate", clauses=("person", "custody", "presence", "seat", "own_seat", "purview", "charge"))
def _req_interrogate(w: "World", a: "Act") -> Answer:
    """v10 IN-12 step 5, H-226 ROUTE (a) [ASSUMPTION; medium; Jordan to correct; revert: route (b), the
    fold running an effect on a band whose writes are empty]: #453 §9.1, *the subject is a person; custody
    is read ... which declines a subject holding no live `detain` edge; the charge is read ... once the
    docket item names the petition*. #453 puts both reads AT THE EFFECT, but the row writes `[]` at every
    band and `loop/resolve.py::_fold` runs an effect only for a non-empty `writes_at` (H-226), so they are
    read HERE, in the fold's `requires` step -- which runs before the seam is called (`loop/resolve.py::
    resolve`'s contest branch asks `_admits` first), so a refused act costs no draw.

    EACH CLAUSE A REFUSAL (`interrogation.refused`, the row's one kind) AND NONE A RAISE. B25.27: EACH BRANCH NAMES ITS CLAUSE (`person`; `custody`, `presence` (v17 COURTS/2: the questioner is with him), `seat`,
    `own_seat`, `purview`; `charge`, in branch order), which the row's one kind cannot say, so the refusal Event reads `clause:<name>` last (`_names_clause`):
      1. the subject is a person -- `w.persons`. A rung, a Record, a Proposition or nothing refuses.
      2. CUSTODY, AND IT IS THE SEAT EXERCISED'S OWN (B25.11, H-313): he owns a live `detain` (`world_q.restrained`, the restraint's
         one read, K-18: not a new stem) whose object is `a.via`, the seat the act is exercised through (`04:332`: asked of the seat
         exercised, not the actor; `_eligible`'s `remit:determine` branch has already required that the actor sits in it). A man held
         for another seat is that seat's to question, so the act through this one is refused; an act naming no seat is refused too.
         Then HE IS WITHIN THAT SEAT'S PURVIEW: `state/gate.py::purview_reaches` of where he is (`world_q.place_of`, the gate's one
         walk), so a man outside the duchy is refused though the custody is the seat's. Each refusal is its own named clause.
      3. THE CHARGE: a docket item naming him (`world_q.docketed`, the one owner) names a petition
         (`world_q.DOCKET_PETITION`, K-55) OR A CASE FILE (`DOCKET_CASE`, B25.10, S2C §5: what
         `open_case` minted) whose `terms` -- what the document is ABOUT, `person_q.ABOUT_KEYS` for
         its kind, the one owner of that key -- is he: the accusation `carry` put before the room (K-35;
         #453 §8.1, Charge) or the one `open_case` filed (`charged_file` is the one reading). THE
         `HOLDS`-PROPOSITION FORM (a petition whose `terms` is a `HOLDS` Proposition whose `subject` is
         the prisoner) WAITS: a computed `utter` mints `OUGHT` only (#453 §14.9's `mood` source), and
         the plan's decided route reads the accused alone.
    The record kind is not compared beyond the key it is about: a Record named under the docket's
    petition key is one `carry` docketed, and `carry` docketed only a petition (`_eff_carry`)."""
    subj = subject_of(a)                   # a non-string `subject` reads as "": refused, never raised
    if subj not in w.persons:
        return _refuse_at("person", f"{a.actor} on {subj!r}", "an interrogation of no person the world holds")
    if not restrained(w, subj, DETAIN_KIND):
        return _refuse_at("custody", f"{a.actor} on {subj!r}", "an interrogation of a man held in no custody")
    if WorldReader(w, a.actor).read(subj, f"with:{a.actor}") is not True:       # v17 COURTS/2 (W3): the questioner is with the prisoner
        return _refuse_at("presence", f"{a.actor} on {subj!r}", "an interrogation of a man the questioner is not with")
    seat = w.offices.get(a.via) if isinstance(a.via, str) else None
    if seat is None:
        return _refuse_at("seat", f"{a.actor} via {a.via!r} on {subj!r}", "an interrogation exercised through no seat the world holds")
    if not any(t.kind == DETAIN_KIND and t.subject == subj and t.live and t.object == seat.id for t in w.tenures):
        return _refuse_at("own_seat", f"{a.actor} via {a.via!r} on {subj!r}", "an interrogation of a man held in custody for another seat")
    if not purview_reaches(w, seat, place_of(w, subj)):
        return _refuse_at("purview", f"{a.actor} via {a.via!r} on {subj!r}", "an interrogation of a man outside the seat's purview")
    if charged_file(w, subj) is not None:
        return ADMITTED
    return _refuse_at("charge", f"{a.actor} on {subj!r}", "an interrogation with no docketed petition or case file naming the prisoner")


@requires_predicate("revoke", clauses=("office", "disposal", "authority", "keeps", "held", "concurrence"))
def _req_revoke(w: "World", a: "Act") -> Answer:
    """Part E: *"the office's **revocation basis**, and a live `hold` exists"*.

    ⚠ THE OFFICE CLAUSE: without a check that the object IS AN OFFICE, any live `hold` on the
    payload's object would do, and §13 makes possession of a Record a `hold` Tenure -- a holder of
    `remit:revoke` could revoke a person's possession of a book. Asymmetric with `confer`, which
    checks.

    ⚠ (`13d-i`) THE BASIS IS A ROSTERED VALUE AND IT SELECTS THE RULE -- no `is_title` branch
    (`H-109`). `ED-IN-0256` ruling (3), *"rung above of same faction"*, is one structural rule over
    every seat, and it arrives as the VALUE of the seat's declared `revocation` basis, dispatched
    through `REVOCATION_RULES`, never as a code path computed from a name. (Jordan, 2026-09-02:
    purview alone for an office; purview + holdings + strictly higher rank for a title --
    superseded by ruling (3).)

    THREE CLAUSES: the office's basis is on `rosters.yaml: revocation_bases` (`None` or off-roster
    refuses -- a seat declaring no basis is strippable by nobody); the actor satisfies the rule
    that basis names; and a live `hold` exists to close. v9 IN-31 adds a backstop BEFORE them: the
    seat's conferral basis has a revocation disposal (`has_revocation_disposal`), else refuse.

    ⚠ `remit:revoke` IS NECESSARY, at eligibility, AND `H-91` IS CLOSED (`ruled`, B21.64): the grant is what
    the seat may do and purview is where it reaches, both read of the seat exercised, so a seat carrying no
    `revoke` grant revokes nothing, as one carrying no `issue` grant issues nothing -- the one rule every
    remit verb follows (`loop/resolve.py::_eligible` asks `state/gate.py::_seat_grants`, and `may_revoke` the
    basis), not a collision between Part E and Jordan's 2026-09-02 *"so long as"*.

    B21.82: THE ANSWER IS `Answer(ok, clause)`, the clause one of the six declared on the decorator, in branch order:
    `office` (the act names no office the world holds), `disposal` (the conferral basis has no revocation disposal),
    `authority` (the seat exercised has no revocation authority over the seat), `keeps` (the `keeps` operand is no list of
    acts), `held` (a seat nobody holds) and, v11 CR-37 (B21c.05), `concurrence` (a seat whose basis is in `CONCURRED_BASES` revoked by an
    actor holding no live `resolution` naming it and its current holder, made by a determination through a seat other than `via`:
    `confirming_resolutions`, CR-36's reader, asked again by `_eff_revoke`). The short names are one per `_refuse` phrase [ASSUMPTION; medium; Jordan to
    correct -- basis: B09.18's `confer` names are single words; revert: the phrases themselves]; `keeps` is the branch
    (B21.69) the workplan entry did not list, named for its operand."""
    obj = office_named_by(a)               # `office`, else the computed act's `subject` (B21.13)
    if not obj or not isinstance(obj, str) or obj not in w.offices:   # a list is unhashable: refused, never raised
        return _refuse_at("office", f"{a.actor} on {obj!r}", "a revoke names no office the world holds")
    off = w.offices[obj]
    # v9 IN-31 (H-100): PROVENANCE UNREADABLE MEANS REFUSE. What the revocation costs is read off the
    # seat's conferral basis (`state/gate.py::REVOCATION_DISPOSAL`, total over the roster and `None`),
    # so a basis with no disposal -- reached only by a hand-mutated office, `Office.__post_init__`
    # refuses one -- refuses here (`revoke.no_disposal`, the `disposal` clause's kind) rather than default to some cost.
    if not has_revocation_disposal(off):
        return _refuse_at("disposal", f"{a.actor} on {obj!r}",
                          "a revoke of a seat whose conferral basis has no revocation disposal")
    # ⚠ G3: THE WRITE GATE'S T-o PREDICATE, ASKED EARLY -- `may_revoke` is `seat_hold` (`via`
    # present, the actor seated in it) + the basis on the roster (`None` or off-roster: the seat
    # cannot be stripped) + the rule that basis names, asked of `via`'s seat (`04:332`: the seat
    # exercised, not the actor).
    # The same function refuses the write at the gate, so this cannot admit what the gate refuses.
    if not may_revoke(w, a.actor, a.via, off):
        return _refuse_at("authority", f"{a.actor} via {a.via!r} on {obj!r}",
                          "a revoke the seat exercised has no revocation authority over the seat")
    # B21.69 (`IS-B3-FA-07`): `keeps`, where declared, is the list of acts the holder keeps -- a partial revocation. Anything else is refused: a
    # string would be read as its letters and a number as nothing.
    d = a.payload if isinstance(a.payload, dict) else {}
    keeps = d.get(KEEPS_KEY)
    if KEEPS_KEY in d and not (isinstance(keeps, (list, tuple)) and all(isinstance(x, str) for x in keeps)):
        return _refuse_at("keeps", f"{a.actor} on {obj!r}", "a revoke whose `keeps` is no list of acts")
    holders = [t.subject for t in w.tenures if t.kind == "hold" and t.object == obj and t.live]
    if not holders:
        return _refuse_at("held", f"{a.actor} on {obj!r}", "a revoke of a seat nobody holds")
    # v11 CR-37 (B21c.05) step 4: THE RECORD CONJUNCT -- a seat whose revocation basis needs a carried motion (`CONCURRED_BASES`) is
    # stripped only by an actor holding a live `resolution` naming it and its current holder, made through another seat
    # (`confirming_resolutions`); `revoke.no_resolution` otherwise (asked again in `_eff_revoke`).
    if off.revocation in CONCURRED_BASES and not world_q.motion_carried(w, obj) and not any(confirming_resolutions(w, a.actor, a.via, obj, h) for h in holders):
        return _refuse_at("concurrence", f"{a.actor} via {a.via!r} on {obj!r}",
                          "a revoke of a seat needing a carried motion, with no resolution held naming it and its holder made through another seat, and no motion carried")
    return ADMITTED


@requires_predicate("shut_stores")
def _req_shut_stores(w: "World", a: "Act") -> bool:
    """ED-SE-0117: A STORE IS SHUT BY WHOEVER KEEPS IT (`world_q.may_shut`), while it holds grain and stands open."""
    rung = subject_of(a)
    if not may_shut(w, a.actor, rung):
        return _refuse("no store of theirs to shut", f"{a.actor} at {rung!r}")
    return (any((w.rungs[rung].stores or {}).get(k) for k in GROWN_KINDS) and rung not in stores_shut(w)) or _refuse("an empty store, or one already shut", f"{a.actor} at {rung!r}")


@requires_predicate("open_stores")
def _req_open_stores(w: "World", a: "Act") -> bool:
    """ED-SE-0117: a shut store is opened by whoever shut it; one who loses it has it shut no longer (`world_q.stores_shut`)."""
    return stores_shut(w).get(subject_of(a)) == a.actor or _refuse("no store they have shut", f"{a.actor} at {subject_of(a)!r}")


@requires_predicate("dispatch")
def _req_dispatch(w: "World", a: "Act") -> bool:
    """Part E: *the named person exists*; and (`16_PESSIMIST_FA_C` edit 3, B21.21) *the seat he is sent by commands him*.

    THE SAME BASIS `issue` ASKS (B21.20): `world_q.commands(w, actor, via, subject)` -- his sworn man, the holder of a seat
    this seat may revoke, or an unseated person in its land (A-22). A `dispatch` is an order, so an order to a stranger
    (a man seated in another chain, living inside the sender's land) is refused here as `issue`'s writ is: he is not the
    sender's man by living where the sender's purview reaches. The basis reads the seat the act exercises (`a.via`); a
    dispatch naming none commands nobody (`commands` is False for a `via` that is no office).

    AN ORDER IS OF A KIND OR IT IS NOT GIVEN (Jordan: *"either it has a kind or it is not formed"*): it names its `deed`.

    B21.57 (`IS-B3-FA-05`, CP-T09-08): THE DESTINATION. An order that names one (`dest`, the key `_eff_dispatch` reads; a
    muster names none) names a Rung the seat's purview reaches (`purview_reaches`, the gate's one walk): a seat orders a man
    only to ground it holds [ASSUMPTION; medium; Jordan to correct; revert: drop this clause and `dest` is any rung the
    world holds].

    AND IT ASKS ITS CAUSE AGAIN (`world_q.order_stands`): chosen when the stretch opened, it is given only if the errand still stands on the day."""
    subject = subject_of(a)                # a non-string `subject` (a list is unhashable) reads as "": refused, never raised
    if subject not in w.persons:
        return _refuse("a dispatch names no person the world holds", f"{a.actor} to {subject!r}")
    if not commands(w, a.actor, a.via, subject):
        return _refuse("not commanded", f"{a.actor} via {a.via!r} to {subject!r}")
    d = a.payload if isinstance(a.payload, dict) else {}
    if not d.get("deed"):
        return _refuse("a dispatch that orders no deed", f"{a.actor} to {subject!r}")
    dest = d.get("dest")
    if dest is not None:
        # `commands` held above, so `a.via` is a seat the world holds
        if not isinstance(dest, str) or dest not in w.rungs or not purview_reaches(w, w.offices[a.via], dest):
            return _refuse("a dispatch to a place outside the seat's purview", f"{a.actor} via {a.via!r} to {dest!r}")
    if not order_stands(w, a):
        return _refuse("an order whose errand no longer stands", f"{a.actor} via {a.via!r} to {subject!r}")
    return True


# B25.06 (S2B §1): `_req_utter` IS NO LONGER A REGISTERED PREDICATE. `utter`'s row is typed (`own_ledger` of `subject`, named `holds`), and a row with a typed cell
# has no predicate (`test_season_shape.py::test_wa_one_owner_...`, §8), so `loop/effects_information.py::_eff_utter` asks it before it mints and declines a refused
# act (`NO_CHANGE`: `utter.refused` on the `write` clause, after the draw). Its clauses and what each asks are unchanged (the docstring is as B21 wrote it).
def _req_utter(w: "World", a: "Act") -> Answer:
    """B21.62 (`16_PESSIMIST_FA_B` edit 4, G4, A-20): A WAR HAS TWO PARTIES AND A DECLARER WHO CAN WAGE IT. Every other mood is admitted
    as it was (`utter` admits a Proposition's creation and nothing else, §14); only a `WAR` utterance is asked, and only of its payload and
    its declarer, never of a Proposition already in the world:
      * `subject` -- a named subject is a string (a list is unhashable: refused, never raised);
      * `same_party` -- the two parties are two (`subject != value`; the source's *payload well-formedness*, asked here because the tree has
        no Act-construction refusal and a refusal is an Event, never a raise);
      * `parties` -- each party is a faction with members (`world_q.members`; the source's `Existence(members(subject))` and `(value)`);
      * `declarer` -- the declarer is a member of one of them;
      * `seat` -- and sits in a seat of a party he belongs to whose grant carries `MUSTER_ACT` (`gate.may_wage`, B21.58, the rule `world_q.at_war` asks of
        each commit): a member's `WAR` utterance without such a seat of HIS OWN party is refused here (`seat`), never admitted as an ordinary utterance.
    The source types these as `requires_typed` clauses; that grammar binds closed operands and cannot read a payload's `mood` or `value`, and
    a cell asked of every utterance would refuse each other mood, so the conditions are this predicate's [ASSUMPTION; medium; Jordan to
    correct; revert: delete this predicate, the row's `requires:` and `emits_on_refusal:`].
    B21b.13 (CR-91 (1), A-103): AND A CLAIM TO A TERRITORY (`CLAIM_MOOD`, `claim:<faction>:<rung>`, `subject` the claimant faction, `value` the rung) IS UTTERED
    ONLY ON A GROUND. Its three clauses, each `utter.refused` on the flat row, the clause and the ground(s) asked named in the trace:
      * `claimant` -- the subject is a faction (`faction_props`) the utterer belongs to (`world_q.members`): a man claims for his own faction;
      * `rung` -- the value is a Rung the world holds;
      * `ground` -- a member of the closed roster `rosters.yaml: casus_grounds` holds for him or his faction (`world_q.casus_ground`, the first in roster order).
    A claim is an occasion and context, never a gate on `march`: no row's `requires_typed` names one [ASSUMPTION; medium; Jordan to correct; revert: drop the
    `CLAIM_MOOD` branch and the three clauses]."""
    d = a.payload if isinstance(a.payload, dict) else {}
    subject, value = d.get("subject"), d.get("value")
    if subject is not None and not isinstance(subject, str):
        return _refuse_at("subject", f"{a.actor} names {subject!r}", "an utterance names a subject that is no id")
    if d.get("mood") == CLAIM_MOOD:
        if not isinstance(subject, str) or subject not in faction_props(w) or a.actor not in members(w, subject):
            return _refuse_at("claimant", f"{a.actor} for {subject!r}", "a claim to a territory uttered for a faction the utterer is not of")
        if not isinstance(value, str) or value not in w.rungs:
            return _refuse_at("rung", f"{a.actor} to {value!r}", "a claim to a territory that names no rung the world holds")
        if casus_ground(w, a.actor, subject, value) is None:
            return _refuse_at("ground", f"{a.actor} for {subject!r} to {value!r}",
                              f"a claim to a territory on no ground (asked: {', '.join(CASUS_GROUNDS) or 'none rostered'})")
        return ADMITTED
    if d.get("mood") != WAR_MOOD:
        return ADMITTED
    if not isinstance(subject, str) or not isinstance(value, str):
        return _refuse_at("parties", f"{a.actor} {subject!r} against {value!r}", "a war between parties that are no ids")
    if subject == value:
        return _refuse_at("same_party", f"{a.actor} {subject!r}", "a war of a faction against itself")
    sides = (members(w, subject), members(w, value))
    if not all(sides):
        return _refuse_at("parties", f"{a.actor} {subject!r} against {value!r}", "a war between parties of which one has no members")
    if a.actor not in sides[0] and a.actor not in sides[1]:
        return _refuse_at("declarer", f"{a.actor} {subject!r} against {value!r}", "a war declared by a member of neither party")
    # ONE party the declarer belongs to AND wages for: a man of one party holding the other's war seat declares nothing
    if not any(a.actor in side and may_wage(w, a.actor, f) for side, f in zip(sides, (subject, value))):
        return _refuse_at("seat", f"{a.actor} {subject!r} against {value!r}", "a war declared by a member who sits in no seat that wages it")
    return ADMITTED


@requires_predicate("convene")
def _req_convene(w: "World", a: "Act") -> bool:
    """CORRECTED (plan position `18`/PROC-A, 2026-09-29; `21_RECONCILIATION.md` PHASE 2 step 9;
    `03_PARAMETERS.md` §C.1). Part E's cell was *the venue's **container** resolves, or is NONE*
    (§6.2) -- a bug the ordinal test below both fixes and replaces: a REALM has no container by
    construction (it IS the root of the containment tree), so that clause refused a convening at
    the top of the ladder, which Jordan's ruling admits explicitly: *"convene could happen at any
    scale except individual/person."* The lawful clause is the ordinal (`03_PARAMETERS.md` §C.1):

        rank(subject.kind) > rank(person)

    `rung_kinds` is ORDERED with `person` first (rank 0), so this is
    `RUNG_KINDS.index(kind) > 0` -- correct if a sub-settlement tier is ever added, where an
    enumerated kind list would not be. ⚠ THE GROUND IS A TYPE FACT, NOT AN OCCUPANCY FACT: *"the
    `person` kind is the address slot and the `Person` is who stands in it ... a proceeding
    convenes at a place; a person-rung is an address, not a place"* (§C.1, verbatim) -- so this
    reads `Rung.kind`, never who or how many live there.

    ⚠ THE VENUE RIDES `subject`, NOT `venue` -- C-11 (`21_RECONCILIATION.md:379`): *"subject
    already binds the rung."* `requires_operands` has never carried a `venue` member and a
    computed act cannot bind one; `_derive_operand`'s `subject` branch already returns the
    Question's own referent, so a person-formed convening needs no new plumbing. `_eff_convene`
    reads the same key.

    ⚠ NOT A `scalar_threshold` TYPED CELL, AND THAT IS A NAMED SCOPE-DOWN. That form's `check()`
    reads BOTH sides off the SAME bound entity (`subj`), so it has no channel for a literal
    constant: `threshold:` must be a `requires_operands` NAME carrying ONE meaning across every
    verb (`decision/options.py::_derive_operand`'s own stated rule -- *"a per-verb table would be
    the special case G2 is actually about"*), and `threshold_predicate:` is a second READ on the
    SAME subject, never a different one, so it cannot compare against `rank(person)` as a
    constant. Coining a ninth `requires_operands` member or overloading `floor`'s already-declared
    (and structurally different, per-site-kind) meaning would be exactly the collision that rule
    exists to forbid. The `rank` STEM is real, general infrastructure (`REQUIRES_STEMS`,
    `WorldReader.read`) for whatever next needs it typed; this predicate reads the same roster
    ordinal directly rather than smuggling a second stem in to dodge the constant."""
    d = a.payload if isinstance(a.payload, dict) else {}
    # v17 COURTS/1: no sitting for a date behind the tick, with a venue or without one. A date of this tick still fires at the next CALENDAR, so it is ahead.
    when = int(d.get("when", w.tick + 1))
    if when < w.tick:
        return _refuse("a convene for a past date", f"{a.actor} for {when} at {w.tick}")
    subject = subject_of(a)                # a non-string `subject` (a list is unhashable) reads as "": refused, never raised
    r = w.rungs.get(subject)
    if r is None:
        return _refuse("a convene at a venue that is no rung the world holds",
                       f"{a.actor} at {subject!r}")
    if RUNG_KINDS.index(r.kind) <= 0:
        return _refuse("a convene at a person-rung (an address, not a place)",
                       f"{a.actor} at {subject!r}")
    # v17 COURTS/1: a seat calls a sitting only on its own ground (`scope_reaches`: `sits_over`, the bench's test, or purview for a seat with no authored ground).
    seat = w.offices.get(a.via)
    if seat is not None and not scope_reaches(w, seat, subject):
        return _refuse("a convene outside the seat's ground", f"{a.actor} through {a.via} at {subject!r}")
    if not waiting_matters(w, subject):      # v19 COURT (D2): a court is called only where something waits
        return _refuse("a convene with nothing waiting to be heard", f"{a.actor} at {subject!r}")
    return True


# ---------------------------------------------------------------------------
# ⚠ `transfer`, `tell`, `move`, `work` AND `give` CARRY NO PREDICATE HERE: each is a TYPED CELL in
# `verb_table.yaml`'s `requires_typed:` column, read by `evaluate()`, and §8's rule is that the rule
# lives once -- a verb with both would be two readings of one cell, which is how `_req_confer` came
# to drop a disjunct and `_req_revoke` an entire clause.
# `test_wa_one_owner_a_verb_has_a_typed_cell_or_a_predicate_and_never_both` is the guard that
# fails on a recurrence.
#
# THE ONES THAT REMAIN are the keys of `REQUIRES_PREDICATES` (read the registry; no count is kept here).
# `confer`, `revoke`, `dispatch` and `convene` are `remit:`-eligible,
# not `own`-eligible, and `W-A`'s scope is the `own` rows. Two of them need grammar forms with no
# `own` cell (`cardinality`, `basis`) and `confer` needs a DISJUNCTION, which no `own` cell has
# and which is therefore not built (`ID-13`: a combinator nothing uses is a dead carrier).
# ⚠ `release` IS AN `own` ROW. `W-A`'s scope IS the `own` rows, and a predicate on one would ordinarily be a
# cell somebody failed to type. It is not here, and the reason is the same DISJUNCTION that keeps
# `confer` out: `release`'s domain is a SET of six tenure kinds, `data/requires.py` carries `all`
# and no `any`, and §F.24a form 1 `existence` takes ONE `kind:` -- so `all` of the six would mean
# *a live edge of every kind at once*, which is the opposite requirement, and one `existence`
# would silently narrow the verb to one kind. Adding `any` is a GRAMMAR CHANGE (`REQUIRES_STEMS`
# is closed) and `04 §A.3` row 14 asks for a verb, not a form. The verb row states the same thing
# at its `requires_typed_note:` and closes with the condition under which this stops being true:
# *"IF AN `any` COMBINATOR IS EVER RULED, THIS CELL IS THE FIRST THING TO TYPE."*
# ⚠ `establish` (`13f`, 2026-09-25), `remit:`-eligible like `confer`, `revoke`, `dispatch` and `convene`. Its
# operands -- post, rung, remit, body/faction, conferral -- are not in `requires_operands`, and its
# clauses ask the `Office` constructor and `World.class_of`, neither of which is a grammar form.
# ⚠ `oblige` (position `17a`, 2026-09-29), an `own` row. Its clauses read
# `Office.binds` (no stem reads a seat's own field), the seat's occupant, and a NEGATION -- no live
# `oblige` already -- and the grammar has no `not`, the same wall `release`'s disjunction hits.
# ---------------------------------------------------------------------------

"""`season.epistemic` — what a person can come to KNOW, and who comes to know it.

Two halves that belong together because they are the two ends of one channel:

  * **what is knowable** — `belief_contradicts` (§F1 clause 4, the one place a person's OWN
    ledger can refuse a candidate), and the two functions that decide what a deposit is ABOUT
    (`act_refs`, `claim_subjects`).
  * **who learns it** — the five `_ch_*` witness-channel predicates, the `CHANNEL_PREDICATES`
    table built from the roster, `live_channels` and `observers_for`. ⚠ **PLACE IS READ FROM
    `queries.world_q`**: `_ch_co_located` and `seen_subject` read `world_q.event_place(w, e)`, which is
    `place_of(w, anchor_of(w, e))` (`ARCH §F.14`'s name, taking any id rather than only an Event) plus H-206's limb (an act-caused
    Event is placed by its causing act's actor: a cover's anchor is no place).
  * **what they saw** — `R8.1`'s `Seen` struct, its `_term_*` readers and `seen_of` /
    `seen_subject`, which `loop/witness.py` deposits as the `seen` claim.

⚠ `CHANNEL_PREDICATES` IS BUILT BY A `globals()` LOOKUP, AND THAT IS WHY THE FIVE PREDICATES
COULD NOT BE LEFT BEHIND. The loop below asks this module's globals for `_ch_<name>` for every
channel in `rosters.yaml`, and RAISES on a channel with no predicate. Split the table from the
predicates and it raises at import — loud, which is the good case, and the reason this carve
moves the table, its loop and its `del` as one block rather than as three statements. It is the
package's second such lookup; `state/carriers.py` records the first.

⚠ NOTHING HERE READS `belief_contradicts`, AND THAT IS LOAD-BEARING RATHER THAN INCIDENTAL. It is defined in
`queries/person_q.py` since B11.21 (a person-side read of one ledger; `LedgerReader` and the typed `requires` are all it
needs) and bound here only for the importers that spell it `epistemic.belief_contradicts`. Its
bare-name callers are `opening_set`, which lives in `season.decision` and resolves
the name in THAT module's globals at call time (`person_q.dissents` reads person_q's own binding, since B11.21) — so every rebind must name `decision`
(`wd_acceptance.py`'s through `sweep_core.PS`).
**If a function here ever calls it directly, that reader would bind THIS module's copy and those
rebinds would become no-ops on it** — the same hazard, one module over.

⚠ `04_CODE_ARCHITECTURE.md` §A.2 DOES NOT NAME AN `epistemic` MODULE, and this docstring says so
rather than implying otherwise. Its nine are `state/ data/ queries/ decision/ loop/ seam/
manifest/ port/ tests/`; the channel half of this file is what §A.2's `loop/witness` row calls
*"channel predicates"*, and the knowable half is read by `decision`. The decomposition plan's §1
table names `epistemic.py` at layer 9 and that is what this is.
"""

from __future__ import annotations

from dataclasses import dataclass, fields as _dc_fields
from typing import Optional


from .data.instruments import is_tie
from .data.matrix import MATRIX
from engine.substrate import descriptors
from .data.rosters import ARMY_PASSED, DUTY_KINDS, HARM_GRADES, SECRET_SEATS, hidden_house, SEEN_OF, SEEN_WORDS, SHOWN_KEY, UNSENT_HARMS, GAVE_AWAY_KEY, ADMIT_ACT, FACTION_BY_PROP, HEAD_SEAT, is_faction_proposition, is_warrant, roster_map
from .state.gate import TENURE_CLOSED
from .data.rosters import (
    CLAIM_SUBJECT_RULES, COVERT_KINDS, DEGREE_STEP, DOER_SUBJECT_KINDS, DOMINANCE_KINDS, EVENT_REACH_ROWS, FAN_OUT_MODES, OBSERVATION_TERMS, PERSON_DIED,
    REACH_FROM_STRATUM, REACH_FROM_STRIFE, REACH_FROM_UNREST, REACH_ROOM, RESTRAINT_KINDS, RUNG_KINDS, SEEN_PREDICATE, STRIFE_KINDS, TERMS_SUPPLIED_BY, TOWN_NEWS_KINDS, UNANNOUNCED_KINDS, TAKEN_KINDS, BESIEGED_KINDS, CAPTIVE_KINDS, DETAIN_KIND, PLACE_NEWS_KINDS, FINDING_TERMS,
    WITNESS_CHANNELS, require_member, roster, shown_post)

AIM_TOLD_KINDS = frozenset(roster("aim_told_kinds"))
from .data.verbs import DOCKET_PETITION, WISH_STEM, SCHEDULED_KIND, GRANT_KIND, HEIR_NAMED_KIND, MOTION_FAILED_KIND, VOTE_FOR_KIND, VOTE_KINDS, ACTOR_DEED_KINDS, EVENT_KINDS, VERB_TABLE, VIOLENT_DECLARED_KINDS
from .gaps import Unspecified
from .state.attribution import event_by_id, actor_of, anchor_of, causing_act, covers_on, live_cover
from .state.containment import ancestry, edge_named, kept_of_event
from .state.gate import BENCH_BASIS, claim_titles, held_ruler, purview_reaches, is_plot, stands_next
from .state.ledgers import present_confidence
from .state.ids import ROOT, draw_factory
from .state.gate import TENURE_CLOSED
from .queries import cache, trouble_q, world_q
from .queries.person_q import LIED_OF, WARNED_AGAINST
from .data.rosters import ERRAND_SEP
from .queries.person_q import DEED_TOUCHES, DUEL_FOUGHT, GIVEN_UP_KINDS, JOINED_KIND, RELEASE_KIND, WRIT_ANSWERED_KINDS, LedgerReader, belief_contradicts, claims_by_id, DUTY_OATHS, addressees_of, denial_sent   # `belief_contradicts` moved to person_q (B11.21), re-bound for its importers
from .state.carriers import OBEYED_WRIT, Event, Person, subject_of
from .state.world import World, register_snapshot_type


def act_refs(a) -> list:
    """The ids an Act NAMES — the meta-architecture's `Act.refs`, read off what the tracer's Act
    already carries rather than added as a second home for it.

    ⚠ **THIS EXISTS BECAUSE A TELLING CHANGES NOTHING.** `tell` declares `writes: []` — correctly;
    it *"deposits at WITNESS, not here"* — so its Event's `changes[]` is empty, and a deposit that
    reads only the Event has nothing to be about. The one thing that knows what was told is the
    act, and `payload["subject"]` is where `pack_scenes` puts it and where `_req_tell` reads it."""
    if a is None:
        return []
    pay = getattr(a, "payload", None)
    subj = pay.get("subject") if isinstance(pay, dict) else (pay if isinstance(pay, str) else None)
    return [subj] if subj else []


def _public_edge_ends(w: "World", subject: str) -> tuple:
    """`H-71`'s office-shaped rule, factored so `claim_subjects` and `seen_subject` answer *what is
    this deposit really about* once rather than twice. If `subject` is the id of an EDGE whose two ends are
    public -- a `hold` Tenure (the edge, not what it connects), a restraint (`RESTRAINT_KINDS`: `detain`,
    `ban`) or any edge a determination IMPOSED (`Tenure.imposed`: a sentence) -- this returns its
    `(subject, object)` pair, or the one id where the two are the same; any other subject passes through
    unchanged, which is the safe default `claim_subjects` already documents for those kinds.

    ⚠ B27.03 (SC_C edits 1-2, A-38): THE SCOPING THAT KEPT `commit`, SWORN `oblige`, `succeed`, `tie` AND `knot` OPAQUE
    IS KEPT -- nobody has ruled an oath or a bond witnessable in this form. Only a restraint and an imposed edge are
    widened: a sentence is done TO someone, and a witness who holds the sentence's own opaque id holds no claim that
    names the convicted, so no one could learn who was sentenced. The two kinds a sentence's Event emits, `matter.determined`
    and `arrest.made`, are then read as done TO the party (`rosters.yaml: counterparty_kinds`, unioned into `person_q.PAIRED_KINDS`).

    ⚠ ONE OWNER FOR BOTH CALLERS (`R8.1`): `seen_subject` must not deposit a `hold` Tenure's own
    opaque id -- unwitnessable, because no live Tenure has a Tenure's own id as its `object`
    (`questions_for`'s `mine`), so Q2 could never fire for exactly the office-conferral/revocation
    events `R8.4`'s last row names."""
    t = edge_named(w, subject)
    if t is not None and (t.kind == "hold" or t.kind in RESTRAINT_KINDS or t.imposed):
        return (subject,) if t.subject == t.object else (t.subject, t.object)
    rec = w.records.get(subject)
    if rec is not None and (is_warrant(rec.kind, rec.subject_matter) or world_q.is_amends(rec)) and (made := w.first_event_naming(subject)) is not None and made.kind == world_q.DETERMINED_KIND:
        return (rec.subject_matter["terms"], subject)      # v19 SENTENCE: a warrant a bench draws up in place of a custody, and the order an upheld complaint gives, are done TO the one they name
    if t is not None and t.obeyed:      # B28.03: an obedience is done ON A WRIT -- the man who obeyed and the order he obeyed, the two a `comply` named before it wrote an edge
        return (t.subject, t.payload[OBEYED_WRIT])
    return (subject,)


DEPOSIT_HOLDERS = roster("deposit_holders")


def deposit_holder_on(w: "World") -> bool:
    """IS `Fixtures.deposit_holder` `on` (B38.05, `H-1582`), held to `rosters.yaml: deposit_holders`: an unknown arm raises, as `notice_on` does, so a misspelt arm cannot read as the control."""
    arm = w.fixtures.get("deposit_holder")
    require_member(arm, DEPOSIT_HOLDERS, f"deposit_holder {arm!r} is not in the roster", "H-1582",
                   law="`notice_on`'s precedent: an unrecognised arm silently reading `off` would make a sweep of the arm report the control twice")
    return arm == "on"


def hold_holder_news(w: "World", e: "Event", late: bool = False) -> tuple:
    """B38.05 (`20_NARRATIVE_C` edit 2), THE `hold` BRANCH'S OTHER HALF: `((object, holder), ...)`, one per Office or Rung that a `hold` Tenure named in `e.changes` is on, in
    change order -- WHO HOLDS IT AFTER THE EVENT (`world_q.hold_force` for a seat; for a rung `world_q.governing_hold`, the nearest held rung at or above it, the meaning `seed_held_by` seeds; a rung BELOW a changed one is not touched here, save the town of a changed land), or `None` where the hold closed and nobody holds it now. `claim_subjects` reads such a
    change as its two ends (`_public_edge_ends`: the holder and the thing held); this is the one claim those two do not say, that THE HOLDER OF THE THING IS THIS MAN, which a witness
    deposits beside them as `(object, "held_by", holder)` (`loop/witness.py`), the shape `seed_held_by` seeds and `person_q.believed_holder` reads. A death is not read here: it names the seat
    and not the edge (`Subject.seat`), so no belief is corrected on it (A-33). A STATED LIMIT: `w.tenures` is read at the end of the Event's day (`loop/witness.py::keep_holders`), so two Events of one day that change one seat both deposit the holder as the day leaves it, as `witness.py` says of a Record's custody. `()` for an Event that opens or closes no `hold` on a seat or a rung (a Record's custody is no holder of a place)."""
    news: dict = {}
    for c in e.changes:
        t = edge_named(w, c.subject) if c.subject else None
        if t is None or t.kind != "hold":
            continue
        if late:                    # v17 M.D2: read out of a letter, which says what was so when it was written: the man the Event seated, or, of a hold it ended and gave to nobody, nobody
            # the edge's own end, since a receipt names `until` for an edge opened too; one opened by this Event is read as it was seated, whenever it ended after
            ended = t.until == e.emitted_at and (t.since != e.emitted_at or e.kind in (TENURE_CLOSED, "tenure.revoked"))
            if ended and t.object in w.offices and (now := world_q.hold_force(w, t.object)) is not None and now.id != t.id \
                    and (made := w.first_event_naming(now.id)) is not None and made.causes[:1] == e.causes[:1]:
                continue            # the same act seated another in it: the Event that seated them says who holds it
            if t.object in w.offices or (t.object in w.rungs and not ended):       # an ended hold of a rung leaves whoever governs above it, whom the letter does not name
                news.setdefault(t.object, None if ended else t.subject)     # the edge an act opens is named before the one it closes
            continue
        if t.object in news:
            continue
        rung = w.rungs.get(t.object)
        if t.object in w.offices or (rung is not None and rung.kind != "person"):
            h = world_q.hold_force(w, t.object) if t.object in w.offices else world_q.governing_hold(w, t.object)   # a rung's belief is its GOVERNING holder, as `seed_held_by` seeds it
            news[t.object] = None if h is None else h.subject
    for place, holder in tuple(news.items()):          # ED-SE-0112: a town and its land are one hold, so news of the land is news of the town
        if place in w.rungs and (town := world_q.march_place(w, place)) != place:
            news.setdefault(town, holder)
    return tuple(news.items())


def claim_subjects(w: "World", e: "Event", rule: str, refs: Optional[list] = None,
                   anchor: Optional[str] = None) -> list:
    """`H-79`: what the claims deposited from one Event are ABOUT.

    `actor` is the incumbent — one claim, subject = the Event's anchor (`anchor_of`). `per_change` mints
    one per `StateChange`, subject = THE THING CHANGED, which is what makes §F1's Q2 clause
    "something they hold" reachable at all. `both` is the union.

    `anchor` (B11.58) is the anchor to use, the deposit's own call: `None` is `anchor_of` (the alias a
    cover makes of the actor), and `deposit_anchor` answers the actor itself where the deposit shows `who`.
    This function stays the one owner of what a deposit is about; the caller only says which anchor.

    Order is deterministic and de-duplicated, because a person holding two identical claims about
    one Event would double-count in every eviction comparison."""
    require_member(
        rule,
        CLAIM_SUBJECT_RULES,
        f"claim-subject rule {rule!r} is not in the roster",
        "H-79",
        law="#353 §20 types `Claim.subject` and never says what a WITNESS deposit's subject "
            "is; a rule outside the roster is a fourth answer nobody declared")
    # `anchor_of` (`state/attribution.py`) separates the two senses an Event's subject could carry: an
    # act-caused Event anchors on its ACTOR, a MATTER write on the THING WRITTEN, and a reader does not
    # have to infer which it received from whether the id happens to name a person.
    if e.kind in VOTE_KINDS:      # v19 MOTION: a side's Event is about everyone who took that side, read off the motion's own Date
        side = "for" if e.kind in (VOTE_FOR_KIND, GRANT_KIND) else "against"
        return [x for c in e.changes for x, s in w.dates.get(c.subject, {}).get("votes", {}).items() if s == side]
    if e.kind == HEIR_NAMED_KIND:      # ED-FA-0186: about the ruler who asked, and not whoever counted
        return [w.dates[c.subject]["caller"] for c in e.changes if c.subject in w.dates]
    if anchor is None:
        anchor = anchor_of(w, e)
    out = [] if rule == "per_change" else [anchor]

    def _add(entity: str) -> None:
        if entity not in out:
            out.append(entity)

    if rule in ("per_change", "both"):
        for c in e.changes:
            if not c.subject:
                continue
            # ⚠ H-71's OTHERS HALF -- A `hold` TENURE'S RECEIPT NAMES THE EDGE, NOT WHAT IT
            # CONNECTS, AND A WITNESS CANNOT ACT ON AN EDGE'S OWN ID. `_eff_confer`/`_eff_revoke`/
            # `_eff_release` report the Tenure's own hash id as touched -- correctly, because that
            # is what the gate actually wrote. Expanding
            # here, at the READER, keeps that honesty and still makes the fact legible: a claim
            # about a `hold` that opened or closed is really a claim about its SUBJECT (who) and
            # its OBJECT (what they hold).
            #
            # ⚠⚠ SCOPED TO `t.kind == "hold"`, NOT TO THE EVENT KIND (`e.kind in ("tenure.opened",
            # "tenure.closed")`). Both kinds are shared by every Tenure closer: `_eff_release`
            # ends ANY of `RELEASABLE_KINDS` (`hold, commit, oblige, succeed, tie, knot`,
            # `data/rosters.py`) through the ONE generic `tenure.closed` emit
            # (`verb_table.yaml`'s `release` row), so keying on the event kind admitted every one
            # of those, not just offices -- a `release` of a person's `commit` Tenure to an OUGHT
            # Proposition would have expanded into `(person, ...)` and `(proposition, ...)` and
            # broadcast both to every witness under the shipped `all_five` default, which is a
            # moral/ambition fact nobody ruled witnessable and the exact class of unmediated
            # deposit `AX-7`'s falsifier names. Keying on the TENURE'S OWN KIND is the correct cut
            # -- H-71 is about OFFICES, offices are held through `hold` Tenures, and `hold` is
            # already `_ch_document_key`'s own restriction for reading a live Tenure by its two
            # ends (`epistemic.py`, `_ch_document_key`: `t.kind == "hold" and t.subject == pid and
            # t.object == c.subject`) -- a search rather than an expansion, and keyed on the OBJECT
            # rather than the Tenure's own id, so it is a related read on the same restriction
            # rather than the identical operation. A `commit`/sworn `oblige`/`succeed`/`tie`/`knot`
            # closure still deposits the Tenure's own opaque id -- the safe default, and correct: nobody has ruled those witnessable in this form (B27.03: a restraint and an imposed edge are expanded).
            for s in _public_edge_ends(w, c.subject):
                _add(s)
            # v19 MOTION: A MOTION THAT FAILS PUTS THE NAMES OF THE PLOTTERS OUT: each ended word to the plot is read as its maker.
            if e.kind == MOTION_FAILED_KIND and (word := edge_named(w, c.subject)) is not None and word.kind == "commit":
                _add(word.subject)
        # ⚠ **AND WHAT THE ACT NAMED.** An Event that wrote
        # nothing has an empty `changes[]`, so every claim deposited from one is minted about
        # **the actor** — by the `or [anchor]` fallback below, the anchor being the actor for
        # anything the fold emits. §F1's Q2 admits a claim whose subject is the holder or
        # something the holder holds, so *a claim about the actor can never raise a listener's
        # question*: the news would arrive in a form nobody could act on.
        #
        # ⚠ **THE RULE IS ABOUT WRITE-NOTHING EVENTS, NOT ABOUT `tell` ALONE.** Reading 07 §3 says
        # *"the `tell` chain is the only transport"*; this line does not serve `tell` alone: it fires for every verb with `writes: []` (`speak`, `comply`, `dispatch`,
        # `evade`/`defy`, `construe`, the investigation acts), for `contest.resolved`, and for
        # every refusal. That is **correct and it is a different carrier**: Reading 07 §5 names
        # three, and the first is PRESENCE — *you were there*. A speech changes nothing and is
        # still witnessed, and what a witness learns is what was spoken ABOUT. Transport is what
        # reaches somebody who was NOT there, and that is still `tell` alone.
        #
        # ⚠ **AND THE CASCADE IS WORTH NAMING.** `speak` has
        # no precondition; `_req_tell` requires the teller to hold a claim on the subject. So a
        # witnessed speech about a proposition deposits the very claim `tell` needs, and `tell`
        # then executes *because* `speak` seeded it. The propagation this closes runs through
        # both, not through `tell` by itself.
        #
        # ⚠ **REFUSALS PROPAGATE TOO, AND THAT IS A DESIGN QUESTION NOBODY HAS RULED** — a
        # `news.untold` (since CP-T05-03 the lost telling; the refused one is `tell.refused`, which deposits alike) deposits a claim about the subject that was not told about. Registered as
        # `H-111`; the inquiries' `finding.none` is skipped at WITNESS since v9 FI-01, `news.untold` is not.
        # ⚠ `actor` STAYS THE DECLARED INCUMBENT and is untouched — it is the roster's control
        # arm, and this adds nothing to it.
        #
        # ⚠ **AND ONLY WHERE `changes[]` SUPPLIED NOTHING.** Adding the act's referents to EVERY
        # deposit inflates the ledger enough that `H-40`'s decay sweep stops being observable: the
        # cap evicts on `(confidence, recency)`, so the extra claims push the decayed ones out and
        # all three arms report a minimum confidence of 100 — *"the rate is inert and this sweep is
        # measuring nothing"*, which is `ID-10` produced by a fix rather than by a bug. The
        # rationale only justifies the empty case: an Event that wrote nothing has nothing
        # for `per_change` to find, and that is exactly where a telling lands.
        # ⚠ THE TEST IS ON `changes[]`, NOT ON `out`. Under the `both` rule `out` already holds
        # the actor, so testing the accumulator would skip every telling — which is the
        # case this exists for.
        #
        # ⚠ **AND IT REPLACES THE ACTOR RATHER THAN JOINING IT, WHICH IS BOTH THE CORRECT READING
        # AND THE ONE THAT DOES NOT PERTURB THE LEDGER.** A claim minted from a telling is about
        # WHAT WAS TOLD; the teller is not the news. Adding it as a second claim mints one extra
        # claim per telling, the cap evicts on `(confidence,
        # recency)`, and `H-40`'s decay sweep then reports a minimum confidence of 100 in all
        # three arms — the rate made inert by a fix, which is the `ID-10` defect class arriving
        # from the direction nobody watches. One claim per witnessed Event either way, so the
        # eviction pressure this sweep measures against is unchanged.
        #
        # ⚠ **EXCEPT A VIOLENT ROW'S DECLARED DEED (B42.09, COMBAT-016).** "A claim minted from a telling is about what was
        # told" does not describe a blow: `fight.declared` wrote nothing, so its referent was the struck man, and
        # `person_q.attributed_deeds` reads a claim's subject as the doer (H-192 (a)), so every witness held the VICTIM as the
        # wrongdoer. Such an Event keeps the actor (`out` above), which is the doer.
        if (not any(c.subject for c in e.changes) and any(refs or ()) and e.kind not in VIOLENT_DECLARED_KINDS and e.kind not in ACTOR_DEED_KINDS and e.kind != ARMY_PASSED):
            out = [r for r in (refs or ()) if r]
        # ED-FA-0059: AN ANSWER IS ALWAYS ABOUT ITS ORDER. A `comply` that opens no new obedience and moves only the man would leave no claim on the writ, so he could answer again and
        # would be counted as silent. The act's referents are added beside what the changes name.
        if e.kind in WRIT_ANSWERED_KINDS:
            for r in refs or ():
                if r:
                    _add(r)
    # ⚠ B42.11: A KIND WHOSE ONE EARNER IS ITS DOER (`rosters.yaml: kinds_whose_subject_is_the_doer`) IS ABOUT THE ONE WHO EARNED IT. `duel.yielded`
    # is on `fight`'s and `accept`'s rows and earned by the yielder alone (`effects_combat.py`), so the `changes[]` name him; the anchor is the act's
    # actor, who is the yielder only when the accepter gives way, and under `both` it made every hearer of a CHALLENGER's yield also hold "the
    # accepting actor yielded". Dropped unless a change names him (the anchor is then the yielder, and kept). `actor` and every other kind untouched.
    if rule == "both" and e.kind in DOER_SUBJECT_KINDS and anchor not in {c.subject for c in e.changes}:
        out = [s for s in out if s != anchor]
    # ⚠ G1b: AN EVENT NOTHING ANCHORS IS DEPOSITED ABOUT NOTHING, NOT ABOUT `None`.
    # `anchor_of` answers `None` for an Event with no act, no change and
    # no anchored antecedent. The channel predicates already admit nobody for one, but the `total`
    # arm fans every Event to everyone, and without this line it would mint `Claim(subject=None)` into
    # every ledger. `witness`'s own precedent decides it: a
    # read the instrument cannot answer (`UNKNOWN`) is NOT deposited, because the instrument's gap
    # would become a belief. No production emitter reaches this; `test_g1b_attribution.py` plants one.
    # v9 IN-12 step 10: A COVERED ACT'S DEPOSIT NAMES THE ALIAS AND NOT THE ACTOR. The anchor is the
    # cover's id, but a receipt that names the actor (`move`'s and `migrate`'s mover, `determine`'s
    # judge, `forgive`'s and a self-`tend`'s own person) re-added him through `changes[]`, so the
    # chronicle published the very name the cover hides. `seen.who` is not this function: it reads the
    # act (`_term_who`), and the people present still learn who acted.
    hidden = actor_of(w, e)
    if hidden == anchor:
        hidden = None
    kept = [s for s in out if s is not None and s != hidden]
    return kept or ([anchor] if anchor is not None else [])


# ---------------------------------------------------------------------------
# v19 OWN DEED: WHO DID A DEED AND WHOM IT TOUCHED (`rosters.yaml: deed_touches`, `contest_marks`).
# ---------------------------------------------------------------------------
CONTEST_ROWS = roster_map("contest_marks", "rows")


def _role(w: "World", e: "Event", act, role: str, actor: Optional[str]) -> Optional[str]:
    """The id the Event's act gives a `deed_touches` / `contest_marks` role, or `None` where it gives none. `actor` is the deposit's anchor (`deposit_anchor`: a
    covered act's alias); the rest are read off the act's operands, the edges the Event moved and the world's live holds."""
    if role == "actor":
        return actor
    real = _named_role(w, e, act, role)
    return actor if real == act.actor else real      # a covered actor is his alias in every role: the real name reaches no claim by way of an operand, an edge or a change


def _named_role(w: "World", e: "Event", act, role: str) -> Optional[str]:
    """`_role`'s readings of a role other than `actor`, in real ids."""
    pay = act.payload if isinstance(act.payload, dict) else {}
    subject = pay.get("subject")

    def held(obj) -> Optional[str]:
        return obj if obj in w.persons else next((t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == obj and t.subject in w.persons), None)

    def edges(kind):
        return (t for t in (edge_named(w, c.subject) for c in e.changes) if t is not None and t.kind == kind)

    if role in ("to", "subject"):
        return pay.get(role)
    if role == "passed":                          # the town an army went by
        return e.observed[0].subject
    if role in ("wrong", "confidence"):           # FIELDWORK: whom a telling gave away, as its teller had it when they told
        return pay.get(GAVE_AWAY_KEY, {}).get(role)
    if role == "town":                            # the town the thing or place named stands in, else the place itself
        at = w.sites[subject].rung if subject in w.sites else subject
        return world_q.settlement_at(w, at) or at
    if role == "places":                          # every place the Event names, where the deed is done to several at once
        return tuple(c.subject for c in e.changes if c.subject in w.rungs) or None
    if role == "of_subject":                      # the person named, else whoever holds the seat, the place or the paper named
        return held(subject)
    if role == "asked":                           # whom the act was put to
        return world_q.other_party(w, act.verb, act.payload)
    if role in ("caller", "heir"):                # of a motion an act counted: who brought it, and whom it would have follow them
        return w.dates.get(pay.get(world_q.MOTION_KEY), {}).get(role)
    if role == "unseated":                        # who lost the seat
        return next((t.subject for t in edges("hold") if t.until is not None), None)
    if role == "house":                           # the faction a released `commit` was to; a private pledge to a cause names nobody
        return next((t.object for t in edges("commit") if is_faction_proposition(t.object)), None)
    if role == "promised":                        # ED-FA-0144: whom a released `commit` was a promise to: that faction, else the other side of the agreement it made binding
        return _named_role(w, e, act, "house") or next((x for t in edges("commit") if (x := world_q.promised_to(w, t, e)) is not None), None)
    if role == "lord":                            # the one a released oath was sworn to: the seat's holder, else the seat
        seat = next((t.object for t in edges("oblige")), None)
        return None if seat is None else held(seat) or seat
    if role == "war_target":
        return next((w.propositions[c.subject].value for c in e.changes if c.subject in w.propositions), None)
    changed = [c.subject for c in e.changes if c.subject in w.persons]
    if role == "yielder":
        return changed[0] if changed else None
    if role == "other_party":                     # the party to a two-party fight who did not yield
        return next((x for x in (act.actor, subject, pay.get("to")) if x in w.persons and x not in changed), None)
    if role == "accuser":                         # who called the teller a liar
        return next((o.value.split(ERRAND_SEP)[0] for o in e.observed or () if o.predicate == LIED_OF), None)
    if role == "threatener":                      # whom a warning was against: whoever laid the plot, or gave the warrant
        return next((o.value for o in e.observed or () if o.predicate == WARNED_AGAINST), None)
    if role == "shown":                           # whom a forged paper was made for
        return pay.get(SHOWN_KEY)
    if role == "accused":                         # the one a charge is against, and nobody where the matter was a seat to fill
        return subject if _named_role(w, e, act, "filer") is not None else None
    if role == "filer":                           # who keeps the case file of the matter, whether or not this sitting wrote a stage on it
        rec = world_q.case_file_for(w, subject)
        # the verdict's own write has cleared the docket by now, so a conviction's file is read off the `case.opened` it cites
        opened = (ev for c in e.causes if (ev := event_by_id(w, c)) is not None and ev.kind == "case.opened")
        files = ([rec] if rec is not None else []) + [c.subject for ev in (e, *opened) for c in ev.changes if c.subject in w.records]
        return next((h for f in files if (h := held(f)) is not None), None)
    raise Unspecified(f"deed role {role!r} is not one `_role` reads", "rosters.yaml -- deed_touches", needs="a role of `epistemic._role`",
                      law="a role nothing resolves would read as a deed that touched nobody")


def deed_touch(w: "World", e: "Event", act, actor: Optional[str]) -> Optional[tuple]:
    """`(doer, touched, patient)` for an Event whose kind `rosters.yaml: deed_touches` records, or `None` (no row, another verb, a role unresolved, or a man's own
    deed on himself). `patient` says the claim about the touched one reads as done TO him."""
    row = DEED_TOUCHES.get(e.kind)
    if row is None or act is None or row.get("by") not in (None, act.verb):
        return None
    doer, touched = _role(w, e, act, row["doer"], actor), _role(w, e, act, row["touched"], actor)
    if doer is None or touched is None or doer == touched:
        return None
    return doer, touched, row.get("patient", True)


def contest_mark(w: "World", e: "Event", act, actor: Optional[str]) -> Optional[tuple]:
    """`(winner, loser)` of a contest the Event records as lost (`rosters.yaml: contest_marks`), or `None`."""
    row = CONTEST_ROWS.get(e.kind)
    if row is None or act is None:
        return None
    if row.get("when") == "restrained" and not any((t := edge_named(w, c.subject)) is not None and (t.kind in RESTRAINT_KINDS or t.imposed) for c in e.changes):
        return None                               # a sitting that seated him, or granted him a resolution, has not beaten him
    winner, loser = _role(w, e, act, row["winner"], actor), _role(w, e, act, row["loser"], actor)
    return None if winner is None or loser is None or winner == loser else (winner, loser)


# ---------------------------------------------------------------------------
# v9 FI-03 (`ED-FI-0002`): THE TRAIL A COVERT ACT LEAVES, AND WHO ALREADY HOLDS IT.
#
# ⚠ HERE AND NOT IN `queries/world_q.py`, WHERE THE DESIGN PUT IT, BECAUSE OF AN IMPORT EDGE: what
# "already known" means is `claim_subjects` above -- the one owner of *what a deposit about this Event
# is about* -- and this module imports `world_q`, so `world_q` cannot import it back. Beside its owner,
# the query composes on it instead of re-deriving it.
# ---------------------------------------------------------------------------

def released_as_heard(w: "World", p: "Person", e: "Event", subjects: list) -> list:
    """NEWS (v19): the subjects of a release as `p` hears it. What was let go is named only to one it touches -- it is `p`, or `p` is committed, sworn, seated or tied to it, so it is nothing they did not know
    (`person_q._released_touching`); to anyone else the edge stays its own opaque id (`H-71`: nobody has ruled an oath witnessable). Whom it was promised to they do learn (`deed_touch`), not on what terms.
    ED-FA-0144: so too a word given to a homage or an accord, to the two it is between: else neither would know it was sworn, and nobody could break it (`person_q.oaths_broken`)."""
    if e.kind not in (RELEASE_KIND, JOINED_KIND):
        return subjects
    mine = {p.id} | {t.object for t in p.tenures if t.live and t.kind in GIVEN_UP_KINDS}
    return list(dict.fromkeys(t.object if (t := edge_named(w, s)) is not None and t.kind in GIVEN_UP_KINDS and t.object in mine and (e.kind == RELEASE_KIND or is_tie(t.object)) else s for s in subjects))


def non_anchor_subjects(subj, anchor) -> list:
    """`subj` (a `claim_subjects` answer) minus the Event's anchor (`anchor_of`), order kept -- the
    subjects SPECIFIC to one Event; the one place that subtraction is written (`holds_trail`,
    `loop/witness.py::_found_claims`)."""
    return [s for s in subj if s != anchor]


def deposit_anchor(w: "World", e: "Event", shows_who: bool) -> Optional[str]:
    """B11.58 (CP-T06-09, R-07): THE ANCHOR AN EVENT-KIND DEPOSIT IS ABOUT, `claim_subjects`' `anchor` argument. A cover
    makes the Event's anchor an alias (`anchor_of`: the cover's id), which is right for a deposit that does not show the doer;
    where the deposit shows `who` (a channel whose `rosters.yaml: observation_terms.supplied_by` lists it, a finding whose band's
    `finding_terms` do), the witness knows who did it, so the claim is about the actor -- `(actor, kind, True)`, not
    `(cover, kind, True)`. The identity where the anchor is the actor (no cover, or an Event no one acted, whose anchor is the
    thing written). The observation, `seen`, told and content deposits take no event-kind subject from the anchor and do not call
    this. AM-D-16's limit: a found or seen deed reaches a bench through the bench's own regard and the witness's judgement of the
    doer, not through `proofs`, because the doer always holds his own claim."""
    anchor = anchor_of(w, e)
    actor = actor_of(w, e)
    return actor if shows_who and actor is not None else anchor


def holds_trail(w: World, p: Person, e: Event, rule: str) -> bool:
    """Does `p` already hold this deed as a witness would -- THE THING AND THE HAND?

    B11.61 (CP-T06-03): TRUE ONLY WHEN HE HOLDS THE HAND. Two tests, both read off his OWN ledger (AX-2), both at a claim no older than the
    Event and still above 0:
      (1) THE DEED: an event-kind claim `(s, e.kind, True)` for an `s` SPECIFIC TO `e` -- what the deposit rule makes a claim about `e`
          (`claim_subjects`) MINUS the Event's anchor (`anchor_of`, the actor for an act-caused Event), or, where nothing else is left (the
          `actor` rule, or an Event that names only its anchor), the anchor alone.
      (2) THE HAND, and ONE OF: the event-kind claim on the subject a hand-showing deposit files the deed under (`deposit_anchor`: the
          actor, else the anchor), or a `seen` claim on a specific subject whose `who` is set AND whose `stratum` is this deed's (`_term_stratum`: a `seen` claim
          names no Event, and the Record he was handed by the forger shows the forger too -- as the hand of a `give`, whose stratum differs.
          Every channel that shows `who` shows `stratum`, `rosters.yaml: observation_terms.supplied_by`, so no witness of the deed is excluded).
    A partial finding lands (1) and withholds (2) (`rosters.yaml: finding_terms`), so it leaves the hand to a LATER, BETTER finding of the same
    Event, which deposits only the triples the finder lacks (`loop/witness.py::_found_claims`); a second finding of the same Event, once the
    hand is held, deposits nothing. ⚠ THE EDGE, DECLARED: a claim on the anchor from the same actor's LATER Event of the same kind satisfies (2)
    for this one too -- the `when` guard cannot separate them -- so a finder who holds the forger from one forging has the hand of another he
    holds only the Record of.

    The anchor is excluded from (1) because it is not specific to ONE Event: `(forger, record.forged, True)` is the same claim for every
    forging by that forger, so keying (1) on it would close every LATER forging by him to an investigator who had found (or witnessed) ANY
    one of them.

    ⚠ A SUBJECT IS SPECIFIC TO ONE EVENT ONLY WHEN THE EVENT MINTED IT: each forging mints a fresh Record id, so `(rid, record.forged, True)`
    is about that forging alone. A repeatable covert deed on one patient (an arrest of the same man twice) would not be, so a held claim also
    has to be no OLDER than the Event (`c.when >= e.emitted_at`): a claim made before the Event existed cannot be knowledge of it. Nothing
    changes for `record.forged` (a witness's and a finder's claims are made at or after the forging).

    One test for both readers: `trail_of` (an Event he holds is not news, so it is not trail) and `loop/witness.py`'s found deposit
    (re-checked there, because a find runs at RESOLVE and two finds of one Event can reach the same WITNESS). Reads `p`'s OWN ledger only.

    ⚠ A CLAIM HE HAS FORGOTTEN DOES NOT HOLD IT (ED-IN-0320, `08_FI_04` §2): the held claim must still be read at
    a confidence above 0 -- `present_confidence` at `w.tick`, the one owner of the fade, never the stored value
    (which nothing rewrites). `deeds_judged` is NOT changed: a stale claim leaves the opinion there, by the same ruling."""
    subj = claim_subjects(w, e, rule, act_refs(causing_act(w, e)))
    specific = set(non_anchor_subjects(subj, anchor_of(w, e))) or set(subj)
    hand_subject = deposit_anchor(w, e, True)
    act = causing_act(w, e)
    stratum = _term_stratum(w, e, act, p.id)
    decay = w.fixtures.claim_decay()
    live = [c for c in p.ledger if c.when >= e.emitted_at and present_confidence(c.confidence, c.when, w.tick, decay) > 0]
    return (any(c.predicate == e.kind and c.value is True and c.subject in specific for c in live)
            and any((c.predicate == e.kind and c.value is True and c.subject == hand_subject)
                    or (c.predicate == SEEN_PREDICATE and c.subject in specific and getattr(c.value, "who", None) is not None
                        and c.value.stratum == stratum)
                    for c in live))


def trail_of(w: World, subject: Optional[str], pid: str) -> list:
    """THE TRAIL AN INQUIRY ABOUT `subject` CAN UNCOVER FOR `pid` -- the host's projection for the
    fieldwork scene (`seam/wrappers/fieldwork.py::fieldwork_input`), oldest first.

    For each `rosters.yaml: covert_kinds` member -- DATA, never a walk of every deed kind -- the most
    recent Event of that kind that WROTE `subject` (deeds done TO it: `World.last_emission_of(...,
    written=True)`) and the most recent one ANCHORED on it (deeds BY it: the anchor is the actor). The
    bound is the index's own -- one per kind per side -- and introduces no number. B11.63 (CP-T06-02): a THIRD side, the most
    recent one that HAPPENED AT `subject` taken as a place (`last_emission_of(..., at=True)`: where its doer stood when it was
    logged), so `surveil` of a Rung finds a deed done there while the watcher was away, and an `examine` of a Site reads its Rung's.
    ⚠ THE LIMIT (AM-D-08): `(kind, place)` keeps ONE Event, the latest, so a watcher is shown at most one deed per covert kind per
    place per find, and an earlier deed of the same kind at the same place is unreachable while the latest is held or after it is
    (no fall-back to the next-older). An Event is kept only
    if a PERSON did it (`actor_of`; a MATTER write is no one's hand), the person is not `pid` (a man
    knows his own act), and `pid` does not already hold it (`holds_trail`).

    The anchor side
    (`written=False`, deeds BY `subject`) is reachable only by a graded inquiry whose subject is a
    PERSON, and no graded inquiry takes one today (`surveil`'s Person case is named absent in
    `verb_table.yaml`; a `surveil` aimed at a person's same-id `person` Rung is refused by its
    `present_at` clause, since nobody stands inside a person's Rung -- observed on `trail_world`,
    2026-10-17); the walk is kept so such an inquiry needs no second projection."""
    if subject is None:
        return []
    p = w.persons.get(pid)
    rule = w.fixtures.get("claim_subject_rule")
    found: dict = {}
    place = w.sites[subject].rung if subject in w.sites else subject
    for kind in sorted(COVERT_KINDS):
        for side in ("written", "anchored", "at"):
            eid = (w.last_emission_of(kind, place, at=True) if side == "at"
                   else w.last_emission_of(kind, subject, written=side == "written"))
            if eid is None or eid in found:
                continue
            e = event_by_id(w, eid)
            actor = actor_of(w, e) if e is not None else None
            if actor is None or actor == pid or (p is not None and holds_trail(w, p, e, rule)):
                continue
            found[eid] = e
    return sorted(found.values(), key=lambda e: (e.emitted_at, e.id))


def trail_concealment(w: World, subject: Optional[str], pid: str) -> float:
    """B11.68 (`IS-B2-FI-07` (3)): HOW WELL THE DOERS OF THE TRAIL `trail_of(subject, pid)` RETURNS HAVE COVERED IT -- the highest `forgery_quality` among
    the live covers (`state/attribution.py::live_cover`) of those Events' doers (`actor_of`), `0.0` where there is no trail or no doer holds one.

    The cover's own number, the one the notice draw already reads for the doer of a deed (`notice`): `conceal`'s band written as the cover Record's `forgery_quality`
    (`loop/effects_information.py::_eff_conceal`). The finder's roll adds it to the obstacle through the input builder's one `forgery_quality` operand
    (`seam/wrappers/sigma.py::_read_social_roll`, for an inquiry), so the cover stands against the finder's draw as it stands against a bystander's. ONE
    TERM PER ACT, however many Events the trail holds (the strongest cover counts once); the doer is not read as an opponent, his skill in concealing is in the cover's quality already
    (ED-FA-0158), and what is left is the `opposed_ob(pool_default)` an inquiry already stands against."""
    best = 0.0
    for e in trail_of(w, subject, pid):
        cover = live_cover(w, actor_of(w, e))
        if cover is not None:
            best = max(best, float(w.records[cover].forgery_quality))
    return best


#: B12c.10: the Event kind a graded inquiry's finding bands emit (`verb_table.yaml`: `surveil`, `examine`, `research`; `Failure` emits `finding.none`, in `rosters.yaml: undeposited_kinds`).
FINDING_MADE = "finding.made"
#: The predicate a claim of a place's existing carries (`exists:<Kind>` of the rung's class, as `harness/scenarios.py::hear` and `loop/witness.py`'s endings read it).
RUNG_EXISTS = "exists:Rung"


def found_places(w: World, e: Event) -> tuple:
    """B12c.10 (`IS-B3-SE-06` (2), (4); `proposals/v12_B11_finding_what_is_hidden.md` (9)): THE HIDDEN RUNGS A FINDING NAMES TO ITS FINDER -- `(finder, (rung, ...))` or `None`.

    A `finding.made` (Overwhelming, Success, Partial; `finding.none` is a Failure and names nothing) whose act's subject is a RUNG names the hidden rungs below it that no claim in the
    finder's own ledger names (`world_q.hidden_unnamed`). No band grades it and no keeper is named: a hidden place is a rung, not an Event, so there is no `Seen` record to mask and
    `finding_terms` is not read (the design's option A). No verb is named: the kind and the subject's class are the test, and a `surveil` on a settlement is the one inquiry whose subject is a rung.
    The deposit itself is `loop/witness.py::_found_place_claims`, into the finder's OWN ledger, through the one gated deposit."""
    if e.kind != FINDING_MADE or not w.hidden_places:
        return None
    act = causing_act(w, e)
    subject = act.payload.get("subject") if act is not None and isinstance(act.payload, dict) else None
    finder = w.persons.get(act.actor) if act is not None else None
    if finder is None or subject not in w.rungs:
        return None
    rungs = world_q.hidden_unnamed(w, subject, finder)
    return (finder, rungs) if rungs else None


def place_concealment(w: World, subject: Optional[str], pid: str) -> float:
    """B12c.10 (`IS-B3-SE-06` (6)): HOW WELL THE KEEPERS OF THE HIDDEN PLACES BELOW `subject` HAVE COVERED THEM -- the highest `forgery_quality` among the live covers on the hidden rungs
    below it that no claim in `pid`'s own ledger names (`attribution.covers_on`), `0.0` where nothing is hidden there or none is kept. `trail_concealment`'s sibling and the same one term: the
    cover stands against the searcher's one draw through the input builder's `forgery_quality` operand, ONE per act (the strongest counts once). The keeper is not read as an opponent
    (his score in concealing is `pool_default` for everybody); an unkept place is found against the `surveil` row's own difficulty."""
    p = w.persons.get(pid)
    if not w.hidden_places or p is None or subject not in w.rungs:
        return 0.0
    return max((float(rec.forgery_quality) for h in world_q.hidden_unnamed(w, subject, p) for _holder, rec in covers_on(w, h)), default=0.0)


# ---------------------------------------------------------------------------
# `W6` -- THE FIVE WITNESS CHANNEL PREDICATES. `H-33`.
#
# ⚠ WHY THIS IS AN INJECTION AND NOT A READING. #353 §20 NAMES the five channels and gives none
# of them a predicate; `S61` states the consequence in terms -- *"WITNESS AS SPECIFIED FANS EVERY
# EVENT TO EVERY PERSON. Nothing said in private is private. A wrapper does not fix this and must
# not be presented as fixing it."* `H-33` is graded `assumption` for that reason and its sweep is
# `total / presence-only / all five`. `total` is the default AND the control, because the control
# has to be the design as written.
#
# ⚠ AND EVERY PREDICATE IS COMPUTED FROM WORLD STATE. §19.3 removes `target` from the Event and
# says why: *"observers are computed at WITNESS from presence; THE EMITTER DECLARES NO
# RECIPIENT."* A channel that needed the emitter to name someone would be a different design.
# ---------------------------------------------------------------------------

def _placed(w: "World", e) -> Optional[str]:
    return world_q.event_place(w, e, homes=cache.home_index(w))


def _ch_co_located(w: "World", e, pid) -> bool:
    """⚠ READS THE BARRIER'S PRESENCE INDEX (`cache.presence_index`), NOT `world_q.presence` DIRECTLY,
    which would rebuild the answer with a full `w.tenures` scan for every (event, person) pair.
    `cache_at_barrier` is safe here because the fan is built BEFORE `witness` enters its
    parallel map.

    ⚠ **`world_q.event_place(w, e)`, NOT A LOCAL LOOKUP.** It tests person-before-rung: testing
    `e.subject in w.rungs` FIRST fails, because `probes.py` gives every person a same-id
    `person`-kind Rung, so a person-subject Event returns the person's OWN rung and
    `world_q.presence` then answers *"who is contained IN p_high"* — nobody. Under `presence_only`
    that excludes THE SPEAKER AND EVERYONE STANDING IN THE ROOM, and `P15`'s only assertion
    (`narrow < total`) could not tell a channel broken CLOSED from one working — §0.1 pt 2.
    `world_q.place_of` carries that order (its own docstring names the hazard) and adds the
    Record/Date limbs `ARCH §F.14` asked for."""
    place = kept_of_event(_placed, w, e)
    if place is None:
        return False
    act = causing_act(w, e)
    asking = w.acts.get(act.prompt) if act is not None and act.prompt is not None else None
    if act is not None and pid in (act.actor, None if asking is None else asking.actor):
        return True                             # FIELDWORK: they were where they did it, wherever they stood before and after
    then = w.places_on(e)                       # v17 M.C: who stood there on the Event's own day; the index is of now
    if e.kind == ARMY_PASSED:                   # v19: soldiers going by are seen from every house in the town
        at = then.get(pid) if then is not None else world_q.place_of(w, pid)
        return at is not None and world_q.settlement_at(w, at) == place
    return then.get(pid) == place if then is not None else pid in cache.presence_index(w).get(place, ())


def _ch_document_key(w: "World", e, pid) -> bool:
    """⚠ READS `changes[]` (`R8.4`): `pid` holds, live, an object some change of this Event wrote.

    A test of `t.object == e.subject` could never fire on an act. Every fold-emitted Event sets
    `subject = a.actor` on the one path every act-emission takes
    (`loop/resolve.py::_fold`'s `ev`), and no `hold` Tenure takes a PERSON as object. So the
    equality could hold only where an Event's subject was ITSELF the held thing, which is
    `MATTER`/`CALENDAR` kinds alone: those carry no verb and no actor. `R5`'s bureaucratic
    channel would be unreachable on acts, and `R5` names three of the five channels bureaucratic
    rather than memorial.

    ⚠ A `hold` IS NOT ONLY OVER A RECORD OR AN OFFICE. `hold` over a RUNG is built all over the
    tree (`probes.py:991,998`; Part E's own `hold:<store>` eligibility cell). `tenure_kinds`
    declares no object type at all. The load-bearing half: no `hold` takes a PERSON as object,
    which is what makes the `e.subject` predicate unsatisfiable on an act.

    ⚠ Count the predicate EXHAUSTIVELY, not through `observers_for`: that
    function's `any(...)` short-circuits per person, so once `co_located` matches, later channels
    are never called and every count taken through it under-reports.

    THE OPERAND IS `changes[]` AND NOTHING IS ADDED TO CARRY IT. `H-79` already established that an
    act names what it wrote there, and `claim_subjects` already reads it to say what a deposit is
    ABOUT; this asks the same primitive who was WATCHING. `PLAN.md` §8.1 forbids an `actor` or
    `target` field on `Event` and this needs neither.

    ⚠ WHY A REPLACEMENT AND NOT A UNION -- BY CONSTRUCTION, WITH ONE NAMED CARVE-OUT.
    `write()` and `term.matured` both put their subject into `changes[0]`, so the `changes[]`
    reading is a superset of the `e.subject` one wherever they fire at all; every
    fold-emitted Event and every refusal has a PERSON subject, where `e.subject` never fired. **The one
    exception is `condition.band_crossed` (emitted in `loop/matter.py`), which
    carries `subject = <Site>` and `changes = []`** -- a person holding that Site would satisfy the
    `e.subject` reading and not `changes[]`. No `hold` over a
    Site exists anywhere in the tree, so the union would admit nobody today; the carve-out is named
    rather than hidden, because a Site-hold is not forbidden and this line is what would break.

    ⚠ THE CHANNEL DOES REACH A NON-AUTHOR. `_eff_transfer` names both rungs (G4: as
    the subjects of its `Change`), the gate mints a receipt
    subjected to each RUNG that moved, and the fold puts them on the Event. On `tiny_world`, with
    `p_other` holding `S` and acting, and `p_low` holding
    the destination `Hh`, `transfer.made` carries `changes=['S','Hh']` and `document_key` returns
    True for `p_low` -- **a non-author, witnessing an act, through the bureaucratic channel**
    (pinned by `test_r8_4_document_key_reaches_a_non_author_through_a_store`). Carin's world, where
    she holds no rung, reaches nobody but the author.

    ⚠ WHAT THIS DOES **NOT** FIX: `H-84`. No verb in the resolvable vocabulary moves
    a RECORD to another person, so the only person holding a Record is still its maker. The STORE
    route above is open; the RECORD route is not, and `PHASE 1` step 1's own falsifier is written
    about Records. That is a PRODUCER hole with its own row and its own owner (*Part E -- the verb
    that would do it*), and `H-84` forbids in terms inventing a `give_record` here to make a case
    pass. The verb is `give`, ratified plan position 16 (2026-09-29), a row in `verb_table.yaml`
    with its own effect. This channel is unchanged by it: once the receiver's `hold` is live,
    an Event changing the Record reaches the receiver here, and the giver's closed `hold` reaches
    nobody. No person forms a `give` until `15c` carries a receiver (see `H-84`'s row).

    ⚠ AND ONE INTERACTION THIS DOES NOT SETTLE, BECAUSE IT IS `PHASE 1` STEP 3's. A channel decides
    WHO witnesses, not WHAT they learn. Composed with the deposit layer -- `observers_for`
    reports the admitting channel (position `15d`), but only the deposit's SOURCE reads it (a
    `document_key`-only witness holds the event-kind claim `told_by`), and `claim_subjects` under the default
    `both` rule starts from the Event's anchor, the actor -- a `document_key`-only witness learns WHO ACTED. `R8.5`
    cites a ratified line pointing the other way (*"a document holder saw only that the document
    changed"*). ⚠ THE `seen` CLAIM SUPPLIES THE ASYMMETRY (`R8.1`, `seen_of` below):
    a `document_key`-only witness is shown no term at all -- *only that the document changed* --
    (`rosters.yaml: observation_terms.supplied_by`). The event-kind deposit above it still names
    the actor under `both`, so the attribution leak this paragraph describes survives on THAT
    claim; `seen` is added beside it, as `R8.1` rules, not in its place.
    """
    # IN-54: read through `cache.tenure_index` (object-side Tenures, a per-barrier cache -- its
    # docstring states why that is valid) rather than scanning `w.tenures` per (event, person). The answer
    # is the scan's: `pid` holds, live, an object some change of this Event wrote.
    # v17 M.C: as they stood on the Event's own day (`World.keys_on`); the index is of now.
    held = (w.keys_on(e) or cache.tenure_index(w)).holds.get(pid)
    if not held:
        return False
    return any(c.subject in held for c in e.changes if c.subject)


def _location_closed(w: "World", e, pid) -> bool:
    """DID `e` CLOSE `pid`'s OWN LOCATION? A razing closes the `contain` of what stood in the town: the person had no live `contain` as the Event's day ended, and one ended with this Event's
    tick on a rung the Event names and the world no longer holds (one who left earlier in the season stands elsewhere and is not meant). Such a person is a party to
    the Event and no bystander: `_ch_witness_key` admits them and `notice` draws nothing."""
    person, then = w.persons.get(pid), w.places_on(e)
    if person is None or (pid in then if then is not None else any(t.kind == "contain" and t.live for t in person.tenures)):
        return False
    return any(t.kind == "contain" and t.until == e.emitted_at and t.object not in w.rungs
               and any(c.subject == t.object for c in e.changes) for t in person.tenures)


def _ch_witness_key(w: "World", e, pid) -> bool:
    # The witness key is the Event's anchor -- the actor where one acted, the written thing otherwise.
    # v9 IN-12 step 10 (#453 §9.3; K-19): IT CHANGES WITH `anchor_of`.
    # An act by a person holding a live cover anchors on the cover's id (`attribution.live_cover`), a
    # Record id no person is and no `knot` names, so neither clause below admits anyone by key: his
    # knot-partners stop witnessing his covered acts through this channel. He himself, and anyone else
    # present, still witness through `co_located` (`event_place` places an act-caused Event by its
    # actor), which precedes this channel.
    # AND A PERSON WHOSE OWN LOCATION THE EVENT CLOSED, whom `co_located` places nowhere (`_location_closed`). It credits this channel's `claim_source`.
    if _location_closed(w, e, pid):
        return True
    anchor = kept_of_event(anchor_of, w, e)
    if anchor is None:
        return False
    if pid == anchor:
        return True
    # IN-54: `pid != anchor` here, so a live knot with both in its two ends is exactly the pair
    # `(pid, anchor)` or `(anchor, pid)`. Read through `cache.tenure_index`, as `_ch_document_key` does.
    knots = (w.keys_on(e) or cache.tenure_index(w)).knots         # v17 M.C: of the Event's own day, as there
    return (pid, anchor) in knots or (anchor, pid) in knots


def _ch_post_remit(w: "World", e, pid) -> bool:
    """THE OBLIGEE CHANNEL (plan position `17a`, r2 item 9): `pid` is obliged to the seat the
    Event's act was exercised through, and stands AT that seat. Mints `inferred` (`rosters.yaml:
    witness_channels.claim_source`, `ARCH §C.6`'s row: *"the change claims, `inferred`"*) -- an
    obligee at his post did not see the act, and knows it from the business of the office he serves.

    THREE CLAUSES, EACH COMPOSED ON ITS OWNER:
      1. THE SEAT is `Act.via` of the act that caused the Event (`state/attribution.causing_act`,
         `actor_of`'s own first-match rule) -- `04:120` (AX-1): *"only a person acts ... a seat
         enters through `Act.via`"*. An Event no act caused, or an act exercised through no seat
         (every `own` verb), admits nobody THROUGH THIS PREDICATE (`loop/witness.py`'s IN-22 purview limb admits seat holders under this channel, to reads only, as `rosters.yaml` states; and whoever keeps a town to what is done in secret there, by a draw, ED-FA-0158). The retired predicate's EVENT side -- kinds a
         `remit:` verb emits -- is what `via` now says exactly: the acts a post did under its remit.
      2. THE OBLIGEES are `world_q.establishment_of(w, seat)`, a Query over live `oblige` Tenures,
         and this channel is its caller -- r2 `05` §A.1.5 RULED (d): *"`establishment_of` becomes the
         single owner of the obligee set and `_ch_post_remit` calls it, in the same commit"*, the
         rule living once rather than re-derived here (§8).
      3. AT THE SEAT: the seat's rung is where `pid` stands or above it -- `state/gate.py::
         purview_reaches(w, seat, place_of(w, pid))`, the owner of *is this rung within this seat*,
         asked of the seat and not of anything `pid` holds. A seat with no rung (the office-cluster
         case, S6.2) has no ground, so nobody stands at it. r2 `05`'s falsifier: *"an obligee
         ELSEWHERE does not witness."*

    ⚠ WHY *AT THE SEAT* AND NOT *IN THE ROOM*. r2 says *"obligees co-located"*. Co-located with the
    EVENT is `_ch_co_located`, which precedes this channel, so an obligee standing where the act
    happened is credited there and holds it `firsthand` -- read that way this channel could never
    be the one credited and `inferred` would be unreachable by construction (§0.1 pt 2). So the
    co-location is with the SEAT, which keeps the channel place-bound (r2 `01`: *"which keeps it
    place-bound"*) while reaching the staff who were not in the room.

    ⚠⚠ IT IS PLACE-BOUND, NOT A BROADCAST. A predicate admitting any person holding a live `hold`
    whose granted remit covers a `remit:` verb emitting the Event's kind -- every such
    office-holder, anywhere in the realm -- is the place-blind broadcast r2 `02` §A.7 and `01`
    both delete (*"would make every seat with `remit:issue` witness every handover in the
    realm"*), and r2 item 9 re-bases it on the obligee rule rather than keeping it beside it -- a
    sixth channel or a union would keep the broadcast.

    ⚠ WHO CAN REACH IT: a computed `transfer` through a seat carries `Act.via` (B-E, v9 IN-22), so
    seat-borne transfers reach this predicate, and the IN-22 purview limb in `loop/witness.py`
    mints `inferred` claims for seat holders. `oblige`'s row is untyped and declares
    `counterparty: subject`, so `opening_set` forms no `oblige` Candidate (plan position 16's
    precedent -- and no Question's referent is ever a seat anyway). The realm seeds one `oblige`
    Tenure (`boot/realm.py` opens each authored obligee's, such as the Warden-Chief's NPC-075,
    as a term-less `oblige`), and at the Batch C close `populated.run(n, 0)` measured no `inferred` claim in any ledger after 1 season or after 4 (re-measure before citing: the IN-22 limb above post-dates it); WHY it stays 0 with an
    obligee present is NOT isolated here. The channel is exercised by acts
    that name their seat (the test that showed it, `tests/test_obligees.py`, was dropped at `FORK:217340fc`, ED-IN-0314).

    ⚠ NOT CACHED AT THE BARRIER, THOUGH `establishment_of` RE-SCANS `w.tenures` ON EVERY CALL.
    r2 `05` §A.1.5 RULED (d) is
    in words, not only in the call: *"the Query has a caller, and the channel has no second copy of
    the set"* -- `test_obligees.py::test_17a_the_channel_reads_the_obligee_set_through_establishment_of` (dropped with its file, `FORK:217340fc`)
    is that ruling as a falsifier, monkeypatching `establishment_of` mid-test and asserting this
    channel's answer moves with it. A barrier-scoped cache is a second copy by exactly the
    definition the ruling excludes: it would hold the Query's answer from the first call in the
    barrier across every later one, obligee membership no longer live for the rest of it. The
    re-scan is real cost and the fix stays declined -- `establishment_of` is a small Query over a
    Tenure set no world today grows large (§0.1 pt 5's predicate: correctness the ruling already
    named beats a saving nothing here is currently paying for)."""
    act = causing_act(w, e)
    seat = w.offices.get(act.via) if act is not None and act.via else None
    if seat is None or pid not in world_q.establishment_of(w, seat.id) or not purview_reaches(w, seat, world_q.place_of(w, pid, w.places_on(e))):
        return False
    return True


def _seat_place(w: "World", e) -> "str | None":
    """WHERE AN EVENT NO ONE PLACED HAPPENED, WHEN IT IS ABOUT A SEAT: the rung of the seat the causing act was exercised
    through (`Act.via` -> `Office.rung`, as `_ch_post_remit` reads it), else the rung of the first Office the Event's
    changes name (`None` for an office with no rung, `S6.2`'s cluster case). A MATTER death's `tenure.closed` has no actor
    and anchors on the Office, which `place_of` does not place (`event_place` is `None`), and the `chronicle` this channel
    replaced told the realm of the vacancy regardless: without this limb the death of a seat-holder at MATTER would reach
    nobody by `reach`. Asked only where `event_place` answers `None`. STILL UNPLACED, so reaching nobody: an act of an
    unplaced actor exercised through no seat (`release`'s `tenure.closed` and `commitment.ended`, eligibility its own)."""
    act = causing_act(w, e)
    seat = w.offices.get(act.via) if act is not None and act.via else None
    if seat is not None and seat.rung is not None:
        return seat.rung
    for c in e.changes:
        office = w.offices.get(c.subject)
        if office is not None:
            return office.rung
    return None


def kept_close(w: "World", e, act) -> Optional[frozenset]:
    """ED-IN-0655: WHO MAY HAVE `e` AS NEWS WHERE IT IS ABOUT A SECRET POST (`offices.yaml`, `secret: true`): filled, emptied, or the act `act` tried on it and failed. Its holder and whoever they are sworn to
    (`world_q.in_on_post`), whoever did it, and whoever held or was given it; `None` for any other Event. Whoever saw it done knows it by their eyes, and is not asked here (`loop/witness.py::_deposit`)."""
    named = {c.subject for c in e.changes if c.subject}
    holds = [t for x in named if (t := edge_named(w, x)) is not None and t.kind == "hold" and t.object in SECRET_SEATS]
    seats = {x for x in (*named, *act_refs(act)) if x in SECRET_SEATS} | {t.object for t in holds}
    if not seats:
        return None
    return frozenset({t.subject for t in holds} | {getattr(act, "actor", None)} | {pid for pid in w.persons if any(world_q.in_on_post(w, pid, s) for s in seats)})


def _ch_reach(w: "World", e, pid) -> bool:
    """The event-kind reach channel (CR-29): news of an event reaches persons by the event's kind, at a stated reach.

    True where `e.kind` has a reach in `EVENT_REACH` and `pid`'s place (`world_q.place_of`) lies within the rung of that
    kind that contains the event's place (`world_q.event_place`, else `_seat_place`), or is that place for `room`. Where the
    event's place has NO rung of that kind above it and the reach is wider than the place itself (Altonia, a territory in no
    `realm`), the outermost rung above it is the reach. An event no one placed, a kind with no reach or an unplaced person
    admits nobody (a strife opener has one only while `Fixtures.strife_reach` is on, B51.12: `_reach_of`). Unlike the `chronicle` it replaced, it reads `pid`: a person
    nowhere within the reach is not admitted.

    ⚠ `person.died` IS NOT IN THE MAP (A-33): a death reaches those who were there, those on its trail and those told.
    The seats it empties earn `tenure.closed`, which does travel."""
    reach = _reach_of(w, e.kind)
    if reach is None:
        return False
    if _for_parliament(w, e):
        reach = world_q.REALM_KIND
    if e.kind == JOINED_KIND and not joins_openly(w, e):       # ED-IN-0655
        return False
    if (aims := aims_given_up(w, e)):           # ED-IN-0635: no news of the realm
        if not _told_of_aim(w, pid, aims):
            return False
        reach = world_q.SETTLEMENT_KIND
    homes = w.places_on(e) or cache.home_index(w)
    at, here = _town_news_place(w, e) or world_q.event_place(w, e, homes=homes) or _seat_place(w, e), world_q.place_of(w, pid, homes=homes)
    if here is None:
        return False
    if at is not None and _within(w, reach, at, here):
        return True
    enemy = declared_on(w, e)                   # a war is declared TO somebody: their seat hears it wherever the declarer sits, and it is told from there as any news is
    return enemy is not None and _within(w, reach, enemy[1], here)


WAR_DECLARED, DEMAND_MADE = "war.declared", "demand.made"      # `declare`'s kinds: the war, and the asking before it (v19 WAR AND PEACE)


def declared_on(w: "World", e) -> Optional[tuple]:
    """NEWS (v19): `(head, place)` of the power a `war.declared` Event declares on, or a `demand.made` is made of -- who holds its head seat and where they are, or the seat's rung -- or `None` for any other Event, or a power with no head seat."""
    if e.kind not in (WAR_DECLARED, DEMAND_MADE):
        return None
    act = causing_act(w, e)
    pay = getattr(act, "payload", None)
    seat = HEAD_SEAT.get(FACTION_BY_PROP.get(pay.get("subject"))) if isinstance(pay, dict) else None
    if seat not in w.offices:
        return None
    held = world_q.hold_force(w, seat)
    head = None if held is None else held.subject
    place = (world_q.place_of(w, head) if head is not None else None) or w.offices[seat].rung
    return None if place is None else (head, place)


#: AFTERMATH (v19): the ties that make a death owed to somebody.
TIE_KINDS = frozenset(("tie", "knot", "succeed", "oblige", "kin"))


def _ended_entities(w, e: Event) -> list:
    """B11.60 (`16_PESSIMIST_FI_C` edit 3, R-02): THE ENTITIES THE EVENT ENDED, as `(entity id, Kind)` -- what a witness of an
    ending holds as `(entity, exists:<Kind>, 0)`, the cell the fold's `kind` conjunct asks (`data/requires.py::Existence`).

    KEYED ON THE CELL WRITTEN AND THE WORLD'S ANSWER, NEVER ON AN EVENT KIND OR A VERB. A change names an entity cell when its
    receipt's field is a write-matrix field, and it ENDED the entity when the gate read it so -- the receipt's `mode` is `delete`
    (a whole-entity write that left the subject absent, `world._mode`), or its `delta`, `(before, after)` over the named
    attributes (`world._delta`), reads the subject absent after the write -- or when the cell is `exists` itself (the cell MATTER's
    death writes, whose Event carries a bare `set` receipt on it: `create` is `exists`'s other direction, `person.individuated`,
    `record.created`) -- AND the subject is in no kind's store now (a town that paid for a building is named by `site.built` and stands, as a town). The second half is what tells `exists` set false from
    `exists` set true. `fight` writes `Person.body` and `World.remove_person` pops him in the same `apply()`, so a killing names
    `body`, not `exists`: a test of `field == "exists"` alone would see hunger's death and miss every blow. A write that leaves
    its subject standing (a `body.changed`) ends nothing.

    THE KIND comes from the write matrix by the field written: the kinds that have a row for it. `body` is Person's alone; `exists`
    is six kinds' cell, and there the rows that DECLARE the Event's kind (`emits`) say which -- the matrix naming its own cell,
    not a branch per kind. Not exactly one kind: nothing is deposited (an unknown is not a reading, the observation block's rule
    below; the receipt carries no record kind to ask). `w._entity_stores` is the one list of what can cease to exist, which
    `class_of` and the F3 gate share (a dead man's own same-id rung goes with him, `World.remove_person`, so he too is in none of them)."""
    stores = dict(w._entity_stores())
    out = []
    for c in e.changes:
        after = c.delta[1] if isinstance(c.delta, tuple) and len(c.delta) == 2 else None
        if not c.subject or not (c.mode == "delete" or after == (False,) or (c.field == "exists" and c.mode != "create")):      # M.D2: a letter tells of a making whose maker's paper may be gone since
            continue
        kinds = {k for (k, f) in MATRIX if f == c.field}
        if len(kinds) > 1:
            kinds = {k for k in kinds if e.kind in MATRIX[(k, c.field)].emits}
        if len(kinds) == 1:
            (kind,) = kinds
            if not any(c.subject in held for held in stores.values()):
                out.append((c.subject, kind))
    return out


def taken_place(w: "World", e) -> Optional[str]:
    """The place a `TAKEN_KINDS` Event took, razed or entered, or a siege was laid to (the act's `subject`, a rung), else `None`."""
    if e.kind not in PLACE_NEWS_KINDS:
        return None
    act = causing_act(w, e)
    place = act.payload.get("subject") if act is not None and isinstance(act.payload, dict) else None
    return place if place in w.rungs or (e.kind == "rung.razed" and place is not None) else None      # a razed town is gone, and still named to its lord


def _the_dead(w: "World", e) -> set:
    """WHO A `person.died` EVENT SAYS DIED: its subjects who are persons no longer, whatever field each death wrote (a fight writes `body`, hunger `exists`)."""
    return {who for who, kind in _ended_entities(w, e) if kind == "Person"}


def _lords_of(w: "World", place: str, at: int, taker: str, side: Optional[str] = None) -> set:
    """WHOSE `place` WAS when it was taken at tick `at`, and who judges there, `taker` aside: the holders of the nearest rung above it (or itself) that has any -- a town has no hold of its own,
    and the lord of the land governs it -- and the Lord of its territory, who holds the seat there that grants `determine` (ED-FA-0106: a plea is judged there before it climbs). Edges the deed
    itself closed (a razing closes the town's own `contain`) still count."""
    edges = [t for t in w.tenures if t.until in (None, at)]        # read once: `World.tenures` rebuilds on every read
    holds = [t for t in edges if t.kind == "hold" and t.subject != taker]
    rung, seen, land, judge = place, set(), set(), set()
    while rung is not None and rung not in seen:
        seen.add(rung)
        if not land:
            land = {t.subject for t in holds if t.object == rung}
        if (r := w.rungs.get(rung)) is not None and r.kind == "territory":
            judge = {t.subject for t in holds if BENCH_BASIS in t.granted_acts and (seat := w.offices.get(t.object)) is not None and seat.scope_rung == rung
                     and (side is None or world_q.seat_faction(w, t.object) != side)}       # `petition_venue`'s reading of a court; the taker's own side judges nothing against them
        rung = next((t.object for t in edges if t.kind == "contain" and t.subject == rung), None)
    return land | judge


def _close_to(w: "World", e, ids: set) -> set:
    """Whom a death of each of `ids` is owed to (`told_of`): the tied, the knotted, the sworn, the claimants of a seat it emptied and whom each was bound to. Unfiltered: `told_of` keeps the living persons."""
    gone = {o for d in ids for o in w.estates.get(d, {}).get("objects", ()) if o in w.offices}     # their own edges left with them; the estate keeps what they held
    out = {t.subject for t in w.tenures if t.kind in TIE_KINDS and t.object in ids | gone and t.until in (None, e.emitted_at)}
    # and whoever holds a title that may claim a seat the death emptied
    titles = {title for seat in gone for title in claim_titles(w, seat)}
    out |= {h.subject for seat in titles if (h := world_q.hold_force(w, seat)) is not None}
    # and whom the dead was bound to: the lord they were sworn to first, and their ties (the cascade recorded them)
    for bound in (b for d in ids for b in (w.estates.get(d, {}).get("bound", ()) if d not in w.persons else
                                           (t.object for t in w.persons[d].tenures if t.kind in ("oblige", "tie", "knot", "kin") and t.live))):      # one still living (taken, or a duellist) carries their own
        held = world_q.hold_force(w, bound) if bound in w.offices else None
        out.add(held.subject if held is not None else bound)
    return out


def _seats_of(w: "World", e) -> set:
    """The seats whose holds `e` opened or closed: a release, a revoking or an appointment names the hold, a death the seat itself (`state/gate.py`, `Subject.seat`)."""
    named = {c.subject for c in e.changes}
    return (named & set(w.offices)) | {t.object for t in w.tenures if t.id in named and t.kind == "hold" and t.object in w.offices} if named else set()


def _who_fills(w: "World", seats: set, filled: bool = False) -> set:
    """v19 JOINING: who may fill each of `seats` (`world_q.may_fill`, from a live hold that grants `ADMIT_ACT`) now that nobody sits in it, or, `filled`, now that somebody does. A seat emptied and already sat in
    again is nobody's news here."""
    tenures = w.tenures
    sat = {t.object for t in tenures if t.kind == "hold" and t.live}
    return {t.subject for seat in (seats & sat if filled else seats - sat) for t in tenures
            if t.kind == "hold" and t.live and ADMIT_ACT in t.granted_acts and world_q.may_fill(w, t.subject, t.object, w.offices[seat])}


def doer_known(w: "World", e) -> Optional[str]:
    """WHO THE WORD SENT OF A HARM SAYS DID IT: the act's doer, unless they went under a cover when they did it (`anchor_of`). [ASSUMPTION; Jordan to correct: a killing nobody else saw is laid to its doer too]"""
    act = causing_act(w, e)
    return act.actor if act is not None and anchor_of(w, e) == act.actor else None


def _heads_hurt(w: "World", e, lords: set) -> set:
    """v19 WAR AND PEACE (ED-FA-0127): THE HEAD OF EACH HOUSE A HARM WAS DONE TO by someone of another (`rosters.yaml: harm_grades`, small ones too: a quarrel builds from those, a refused friendship apart): a leader hears what is
    done to their people, but for what is done in secret or in words (`unsent`). A work damaged is not sent: whoever did it did not sign it. `lords` is whose a taken place was. A duel accepted is owed to them too, so that what it cost is known for no wrong."""
    if (e.kind not in HARM_GRADES or e.kind in UNSENT_HARMS) and e.kind != DUEL_FOUGHT or (act := causing_act(w, e)) is None:
        return set()
    row = DEED_TOUCHES.get(e.kind, {})

    def named(role: str) -> Optional[str]:
        return act.actor if role == "actor" else _named_role(w, e, act, role)
    doer = named(row.get("doer", "actor"))      # a marriage refused is the deed of whoever was asked
    hurt = lords or ({named(row["touched"])} if row else {subject_of(act), *(c.subject for c in e.changes), *_the_dead(w, e)})
    houses = {world_q.house_then(w, x, e.emitted_at) for x in hurt if x is not None and x != doer and x not in w.sites} - {world_q.house_then(w, doer, e.emitted_at), None}
    return {h for f in houses if (h := world_q.head(w, f)) is not None}


def told_of(w: "World", e) -> frozenset:
    """AFTERMATH (v19): the living persons an Event is owed to by name, whatever channel reaches them (A-33: a death is told, not announced): for `person.died`, whoever is tied, knotted or
    in line to the dead, and whoever is sworn to them or to a seat their death emptied; for a post left empty (by a death, or a hold that closed) or filled, whoever may fill it; for a town taken, razed, entered or
    besieged, whoever holds it and who judges there (`_lords_of`); for a person taken, whom a death of theirs would be owed to; and for a harm, the head of the house it was done to (`_heads_hurt`); and for what may meet a demand, whoever made it (`world_q.demanders_answered`). Empty for every other Event."""
    lords: set = set()
    if e.kind == DUEL_FOUGHT:           # v19 DUELS: whoever a death would be owed to hears it was a duel accepted, so it is no wrong to them
        out = _close_to(w, e, {c.subject for c in e.changes if c.subject})
    elif e.kind == PERSON_DIED:
        out = _close_to(w, e, _the_dead(w, e))
    elif e.kind == TENURE_CLOSED:
        out = _who_fills(w, _seats_of(w, e))
    elif e.kind in world_q.SEAT_OPENING_KINDS:
        out = _who_fills(w, _seats_of(w, e), filled=True)
    elif e.kind == world_q.MEN_LEVIED:      # ORDERS: each town men were raised from, and whoever holds or judges in it, wherever they are
        act = causing_act(w, e)
        towns = {c.subject for c in e.changes if c.subject in w.rungs}
        crowds = {pid for pid, home in world_q.residence_of(w).items() if pid in w.persons and w.persons[pid].is_cohort and world_q.settlement_at(w, home) in towns}      # and the people they were taken from
        return frozenset(crowds | {p for t in towns for p in _lords_of(w, t, e.emitted_at, act.actor, None) if p in w.persons and not w.persons[p].is_cohort})
    elif e.kind in CAPTIVE_KINDS:
        edges = {c.subject for c in e.changes}
        taken = {t.subject for t in w.tenures if t.kind == DETAIN_KIND and t.id in edges}
        act = causing_act(w, e)
        out = _close_to(w, e, taken) - taken - ({act.actor} if act is not None else set())      # v19 PRIVATE CARDS: the captive's own, as a death's; never the taker
        out |= {stands_next(w, s) for s in HEAD_SEAT.values() if held_ruler(w, s) in taken}      # and whoever may rule in a captive ruler's place
    elif (place := taken_place(w, e)) is not None:
        act = causing_act(w, e)
        if e.kind in ("field.unopposed", "army.arrived", "field.won") and act.via is not None and world_q.field_defender(w, act.via, place) is None:
            return frozenset()      # a march by leave, or onto the marcher's own side (a relief too), takes nothing
        side = world_q.seat_faction(w, act.via) if act.via is not None else None
        if e.kind in BESIEGED_KINDS and side is not None and world_q.holder_faction_of(w, place) == side:
            return frozenset()      # sitting down before their own town, to have it back from whoever stands in it, takes nothing
        out = lords = _lords_of(w, place, e.emitted_at, act.actor, side)
    elif e.kind in world_q.GOODS_LOST_KINDS:      # v19 TRANSFER: the sender hears, wherever they are, that their goods did not arrive
        act = causing_act(w, e)
        out = {act.actor} if act is not None else set()
    elif e.kind == trouble_q.STRIFE_CONFIDED:      # a holder failing in health: their kin, and those sworn to a seat of theirs
        failing = w.persons.get(e.observed[0].subject)
        out = {*world_q._kin_of(w, failing), *(t.subject for t in w.tenures if t.kind == "kin" and t.live and t.object == failing.id), *world_q._sworn_retainers(w, failing)} - {failing.id} if failing is not None else set()
    elif e.kind in DUTY_KINDS:      # ED-IN-0647: whoever knew the duty was due, and nobody else
        said, holder = e.observed[0].value, e.observed[0].subject      # a crowd that asked, or whose town it is, hears as anybody does
        if said.to in w.persons:      # asked before the ground: a person is a rung too
            out = {holder, said.to}
        elif said.to in w.rungs:      # owed to a town: whoever lives there, and the head of the holder's house, to whom they answer
            head = world_q.hold_force(w, HEAD_SEAT.get(w.offices[said.post].faction))
            out = {holder, None if head is None else head.subject} | {p for p, home in world_q.residence_of(w).items() if world_q.settlement_at(w, home) == said.to}
        else:
            out = {holder} | {t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object in w.offices and world_q.seat_faction(w, t.object) == said.to}
        return frozenset(p for p in out if p in w.persons)
    elif e.kind in VOTE_KINDS:      # v19 MOTION: each vote is told to the one it was against, wherever they are
        act = causing_act(w, e)
        about, did = act.payload.get("subject"), act.payload.get(world_q.MOTION_KEY)
        out = {about} & set(w.persons)
        if w.dates[did]["leave"] is not None:      # v19 PARLIAMENT: where something was asked of it, to whoever asked
            out.add(w.dates[did]["caller"])
    elif e.kind == "news.told" and (reader := denial_sent(causing_act(w, e))) is not None:      # ED-FA-0144: a denial sent by letter
        out = {reader}
    else:
        out = _served(w, e)
    out = out | _heads_hurt(w, e, lords) | world_q.demanders_answered(w, e)
    return frozenset(p for p in out if p in w.persons and not w.persons[p].is_cohort)


def quarrel_heir(w: "World", e) -> tuple:
    """AFTERMATH (v19; part 11 §2 step 5): `((heir, ((subject, predicate, value), ...)), ...)`: who takes up each of the dead's strongest wrong, as settled at the death (`World.remove_person`); `()` for none."""
    if e.kind != PERSON_DIED:
        return ()
    return tuple(got for dead in sorted(_the_dead(w, e)) if (got := (w.estates.get(dead) or {}).get("quarrel")) is not None)


def _within(w: "World", reach: str, at: str, here: str) -> bool:
    """Is `here` within `reach` of `at`: the same place for `room`, else inside the rung of that kind that contains `at` (the outermost where none does and the reach is wider)."""
    if reach == REACH_ROOM:
        return here == at
    chain = ancestry(w, at)
    rung = next((r for r in chain if getattr(w.rungs.get(r), "kind", None) == reach), None)
    if reach == "province":
        rung = world_q.enclosing_province(w, at)          # a land no province lies over is its own
    if rung is None:
        at_kind = getattr(w.rungs.get(at), "kind", None)
        if at_kind in RUNG_KINDS and RUNG_KINDS.index(reach) > RUNG_KINDS.index(at_kind):
            rung = chain[-1]
    return rung is not None and rung in ancestry(w, here)


#: v12 B26.15 (`14_VERBS_PHYSICAL_C` C2): THE WATCH CHANNEL IS NAMED FOR THE VERB WHOSE FINDING OPENS IT -- the one place the channel's name is read as a verb.
#: Refused at import where the roster lacks the channel or the table the verb, so the two cannot drift apart.
WATCH_CHANNEL = "surveil"
if WATCH_CHANNEL not in WITNESS_CHANNELS or WATCH_CHANNEL not in VERB_TABLE:
    raise Unspecified(f"the watch channel {WATCH_CHANNEL!r} must be both a `witness_channels` member and a verb", "rosters.yaml -- witness_channels",
                      needs="the channel and its verb row together", law="B26.15 -- a watch is opened by the finding of the verb the channel is named for")


def _watches(w: "World") -> dict:
    """`{watcher: ((rung, band, first, last, still kept), ...)}` -- every watch kept or ended in this stretch (v17 M.D8: `Person.under_way`, `World._ended`), with its first and last day, `(season, day)`: a watch
    counts on every day it lasts, over the season's end. Its band is its finding's: that of the Event its act caused, one `Fixtures.surveil_watch_rate` names (Failure names none, a
    refusal carries no band). The rung is the act's `subject`. A barrier cache: a day's fold sees the watches of the days before it."""
    def build() -> dict:
        rates = w.fixtures.get("surveil_watch_rate") or {}
        out: dict = {}
        kept = {u.act.id: (pid, u) for pid, u in (*((p.id, p.under_way) for p in w.persons.values() if p.under_way is not None), *w._ended) if u.act.verb == WATCH_CHANNEL}
        since = min((u.begun[0] for _, u in kept.values()), default=None)
        for e in reversed(w.log.graded() if kept else ()):
            if e.emitted_at < since:
                break
            if e.degree not in rates or (act := causing_act(w, e)) is None or act.id not in kept:
                continue
            pid, u = kept[act.id]
            rung = (act.payload or {}).get("subject")
            if rung in w.rungs:
                out.setdefault(pid, []).append((rung, e.degree, u.begun, u.until, act.id in w._last_watch or (pid in w.persons and w.persons[pid].under_way is u)))
        return {pid: tuple(v) for pid, v in out.items()}
    return w.cache_at_barrier("surveil_watches", build)


def _surveil_band(w: "World", e, pid) -> Optional[str]:
    """THE BAND OF `pid`'s WATCH THAT ADMITS HIM TO `e`, or `None` (v12 B26.15): among his watches (`_watches`) that cover the day of `e` and whose rung is `e`'s place or lies above it
    (`ancestry` of the place), the one of the highest rate; then ONE keyed draw, `H(world_seed, tick, e.id, "surveil.watch:<pid>")` through the one draw owner
    (`state/ids.py::draw_factory`, A-30), below `Fixtures.surveil_watch_rate[band]`. A person who watched nothing is answered without a draw."""
    mine = _watches(w).get(pid)
    if not mine:
        return None
    at = kept_of_event(_placed, w, e)
    if at is None:
        return None
    above = ancestry(w, at)
    rates = w.fixtures.get("surveil_watch_rate")
    held = [(rates[band], DEGREE_STEP[band], band) for rung, band, begun, until, on in mine if rung in above and (begun <= (e.emitted_at, e.day) <= until if e.day else on)]     # an Event with no day yet is being folded: today's
    if not held:
        return None
    rate, _, band = max(held)          # a tie on rate goes to the higher band, by the ladder's ordinal (`DEGREE_STEP`, `DEGREE_ORDINAL` keyed by label), never the label's spelling
    return band if draw_factory(w.world_seed, lambda: w.tick)(e.id, f"surveil.watch:{pid}").random() < rate else None


def _ch_surveil(w: "World", e, pid) -> bool:
    """THE WATCH CHANNEL (v12 B26.15, `14_VERBS_PHYSICAL_C` C2): `pid`'s `surveil` of a Rung reached a finding band, `e` happened at that Rung or under it on a day the watch lasts,
    and his keyed draw at `surveil_watch_rate[band]` admits him (`_surveil_band`). He watched it himself: `firsthand` (`witness_channels.claim_source`)."""
    return _surveil_band(w, e, pid) is not None


def _terms_surveil(w: "World", e, pid) -> tuple:
    """WHAT A WATCH SHOWS: `finding_terms[band]`'s terms of the band that admitted him (`_surveil_band`), within the channel's `supplied_by` row -- one mask, the
    finder's. A Partial watch withholds the hand."""
    band = _surveil_band(w, e, pid)
    return () if band is None else tuple(t for t in TERMS_SUPPLIED_BY[WATCH_CHANNEL] if t in FINDING_TERMS.get(band, ()))


def channel_shows(w: "World", e, pid, ch: str) -> frozenset:
    """THE TERMS CHANNEL `ch` SHOWS `pid` OF `e` -- `observation_terms.supplied_by[ch]`, narrowed by the channel's own mask where it has one (`_terms_<ch>`, found by
    derived name; `surveil`'s is its band's). Read by `shown_terms`, the union `seen_of` and `loop/witness.py`'s hand test ask."""
    mask = CHANNEL_TERM_MASKS.get(ch)
    return frozenset(TERMS_SUPPLIED_BY[ch] if mask is None else mask(w, e, pid))


def _reach_of(w: "World", kind: str) -> Optional[str]:
    """The reach `kind` has for the `reach` channel: `EVENT_REACH`'s, else `STRIFE_REACH`'s while `Fixtures.strife_reach` is on (B51.12:
    a strife opener is told in the settlement where it happened). With the switch off a strife opener has no reach here, as before the row."""
    return EVENT_REACH.get(kind) or (STRIFE_REACH.get(kind) if w.fixtures.get("strife_reach") else None)


def _town_news_place(w: "World", e: "Event") -> Optional[str]:
    """SITES: the rung the Site a town-news Event (`rosters.yaml: town_news`) is about stands on, or `None` for any other Event."""
    if e.kind not in TOWN_NEWS_KINDS:
        return None
    if e.kind == "matter.docketed" and (petition := anchor_of(w, e)) in w.records:      # the court's town, not the town of whoever keeps the petition
        return world_q.court_of(w, world_q.carried_matter(w, petition))
    return next((w.sites[c.subject].rung for c in e.changes if c.subject in w.sites), None)


def town_news(w: "World", e: "Event", pid: str) -> bool:
    """SITES: IS `e` NEWS OF `pid`'S OWN TOWN? One who misses the notice draw of such an Event still has it, as news and not as something seen."""
    return e.kind in TOWN_NEWS_KINDS and _ch_reach(w, e, pid)


def realm_news(kind: str) -> bool:
    """NEWS (v19): IS AN EVENT OF `kind` ANNOUNCED TO THE REALM? Such news goes by rider to every town (`loop/post.py`) and nobody draws to notice it (`notice.py`)."""
    return EVENT_REACH.get(kind) == world_q.REALM_KIND


def joins_openly(w: "World", e: "Event") -> bool:
    """ED-IN-0655: IS `e` SOMEBODY'S OPEN JOINING OF A HOUSE? Of a house that is not hidden (`hidden_house`); a word given to an aim, a belief, a war or a paper is none."""
    edges = [t for c in e.changes if c.subject and (t := edge_named(w, c.subject)) is not None and t.kind == "commit" and is_faction_proposition(t.object)]
    return e.kind == JOINED_KIND and any(not hidden_house(t.object) for t in edges)


def aims_given_up(w: "World", e: "Event") -> tuple:
    """ED-IN-0635: `((who, the Proposition), ...)` WHERE ALL THAT `e` ENDED IS SOMEBODY'S OWN AIM OR BELIEF, else `()`. An aim is a Proposition of what ought to be, or is, that is no faction's and on no paper of theirs: leaving a
    faction, an oath, a seat, a war and a word given on terms all end in the open. Such an ending is known to them, to whoever was there, and to whoever near had been told of the aim by them (`_ch_reach`)."""
    if e.kind not in (TENURE_CLOSED, RELEASE_KIND) or not e.changes:
        return ()
    out = []
    for c in e.changes:
        t = edge_named(w, c.subject) if c.subject else None
        prop = w.propositions.get(t.object) if t is not None and t.kind in ("commit", "hold") else None
        if prop is None or prop.mood not in (world_q.OUGHT_MOOD, world_q.HOLDS_MOOD) or is_faction_proposition(prop.id, prop):
            return ()
        out.append((t.subject, prop.id))
    aims = {aim for _who, aim in out}
    papers = [r for r in w.records.values() if isinstance(r.subject_matter, dict) and r.subject_matter.get("terms") in aims]
    word_given = any(r.subject_matter["terms"] == aim and (who in addressees_of(r.subject_matter) or world_q.issuer_of(w, r.id) == who) for r in papers for who, aim in out)
    return () if word_given else tuple(out)


def _told_of_aim(w: "World", pid: str, aims: tuple) -> bool:
    """Had `pid` word of one of `aims` from the person whose it was: they are in the same plot; or hold a telling of it that began with them, of the Proposition itself or of what it says (what an
    argument won leaves, `loop/witness.py::_argued_point`); or heard it uttered, where the utterance was theirs (they hold the Proposition as its maker)?"""
    for who, aim in aims:
        prop = w.propositions[aim]
        if is_plot(prop) and any(t.kind == "commit" and t.live and t.object == aim for t in w.persons[pid].tenures):
            return True
        points = {(prop.subject, prop.predicate), (prop.subject, f"{WISH_STEM}:{prop.predicate}")}
        for c in w.persons[pid].ledger:
            if c.chain and c.chain[0] == who and (c.subject == aim or (c.subject, c.predicate) in points):
                return True
            if c.subject == aim and c.predicate in AIM_TOLD_KINDS and any(t.kind == "hold" and t.object == aim for t in w.persons[who].tenures):
                return True
    return False


def announced(w: "World", e: "Event") -> bool:
    """IS `e` ITSELF ANNOUNCED TO THE REALM: of a kind that is (`realm_news`), and neither the giving up of an aim of one's own (`aims_given_up`) nor any word given but to an open house (`joins_openly`)."""
    return _for_parliament(w, e) or realm_news(e.kind) and not aims_given_up(w, e) and (e.kind != JOINED_KIND or joins_openly(w, e))


def _for_parliament(w: "World", e: "Event") -> bool:
    """Is `e` the calling of a sitting of Parliament (`world_q.for_parliament`)? The realm hears of it; a plot's motion on a lesser post is its town's news."""
    return e.kind == SCHEDULED_KIND and any(c.subject in w.dates and world_q.for_parliament(w, w.dates[c.subject]) for c in e.changes)


SERVICE_RUN_OUT = "duty.lapsed"      # `loop/matter.py::TERM_LAPSED`, the close of a matured oath
#: ED-IN-0637: the kinds served by name on those they concern, whatever else the town hears.
COURT_KINDS = frozenset(("matter.docketed", "matter.dismissed", "matter.undetermined", "matter.voided", SCHEDULED_KIND))


def _served(w: "World", e: "Event") -> set:
    """ON WHOM `e` IS SERVED BY NAME: a warrant, on whoever it is addressed to, never on the one it is for; a court's business, on the one whose matter it is, whoever brought it or keeps its file, the judge
    its petition was addressed to and the judges who are at that court; a term of service run out, on the one sworn and the holder of the seat they served."""
    records = [r for c in e.changes if (r := w.records.get(c.subject)) is not None and isinstance(r.subject_matter, dict)]
    if e.kind == "warrant.issued":
        return {a for r in records for a in addressees_of(r.subject_matter)} - {r.subject_matter.get("terms") for r in records}
    if e.kind == SERVICE_RUN_OUT:
        edges = [t for c in e.changes if (t := edge_named(w, c.subject)) is not None]
        return {t.subject for t in edges} | {h.subject for t in edges if (h := world_q.hold_force(w, t.object)) is not None}
    if e.kind not in COURT_KINDS or _for_parliament(w, e):
        return set()
    # the matters, read off the papers the Event names (a verdict has cleared the docket by now) and off the docket
    dates = {c.subject for c in e.changes if c.subject in w.dates}
    docketing = w.records.get(anchor_of(w, e)) if e.kind == "matter.docketed" else None
    papers = {r.id: r for r in (*records, docketing) if r is not None}
    matters = {None if docketing is None else world_q.carried_matter(w, docketing.id)} | {d["matter"] for d in w.docket if d.get("date") in dates} | {r.subject_matter.get("terms") for r in papers.values()} - {None}
    out: set = set()
    for m in matters:
        papers.update((r.id, r) for d in world_q.docketed(w, m) for r in (w.records.get(world_q.case_file_of(w, d)), w.records.get(d.get(DOCKET_PETITION))) if r is not None)
        court = world_q.court_of(w, m)
        out |= {m} | (set(world_q.bench_present(w, world_q.judging_set(w, court, m), m)) if court is not None else set())
    for r in papers.values():
        said, kept = r.subject_matter if isinstance(r.subject_matter, dict) else {}, world_q.hold_force(w, r.id)
        out |= {said.get("accuser"), said.get("from"), None if kept is None else kept.subject} | (set(addressees_of(said)) if r.kind == "petition" else set())
    return out


def _event_reach(rows: dict) -> dict:
    """`{event kind: reach}` for the `reach` channel, from `rosters.yaml: witness_channels.event_reach`: an entry
    `from_stratum: {stratum: reach}` expands to every kind a verb row of that stratum emits and `from_unrest: reach` to
    the unrest kinds `person_q.stability` reads (`DOMINANCE_KINDS` less `person.died`, A-33) -- both derived, never
    spelt -- and a kind an entry names must be one the loop declares (`EVENT_KINDS`) or import refuses. The reach values
    are `data/rosters.py::check_event_reach`'s. A function so a test can plant a row."""
    out = {}
    for k, v in rows.items():
        if k == REACH_FROM_STRATUM:
            for stratum, reach in v.items():
                for r in VERB_TABLE.values():
                    if r.stratum == stratum:
                        out.update({kind: reach for kind in (r.emits or ()) if kind not in UNANNOUNCED_KINDS})
        elif k == REACH_FROM_UNREST:
            out.update({kind: v for kind in DOMINANCE_KINDS if kind != PERSON_DIED})
        elif k == REACH_FROM_STRIFE:
            continue    # the strife openers' reach is `_strife_reach`'s, a separate map the `strife_reach` switch gates
        else:
            if k not in EVENT_KINDS:
                raise Unspecified(
                    f"`witness_channels.event_reach` names {k!r}, which is not an Event kind the loop declares",
                    "rosters.yaml -- event_reach", needs="name a kind in `data/verbs.py::EVENT_KINDS`",
                    law="04 section B.13 invariant 7 -- a kind outside the derived roster is one the log accepts from "
                        "no one, and its reach would read as built")
            out[k] = v
    return out


#: `{event kind: reach}` for `_ch_reach`, derived from the roster row (CR-29).
EVENT_REACH = _event_reach(EVENT_REACH_ROWS)


def _strife_reach(rows: dict, base: dict) -> dict:
    """`{event kind: reach}` for the strife openers (`rosters.yaml: strife_kinds.opens`) that `from_strife: reach` carries and `base`
    (`EVENT_REACH`) does not already give a reach: a kind with a reach keeps it, so the switch moves only what the row adds. A function so a
    test can plant a row."""
    reach = rows.get(REACH_FROM_STRIFE)
    return {k: reach for k in sorted(STRIFE_KINDS["opens"]) if reach is not None and k not in base}


#: `{event kind: reach}` for the strife openers, read by `_reach_of` only while `Fixtures.strife_reach` is on (B51.12).
STRIFE_REACH = _strife_reach(EVENT_REACH_ROWS, EVENT_REACH)
# ⚠ BUILT FROM THE ROSTER, NOT TYPED HERE. A dict literal mapping five channel names to five
# functions is A ROSTER OF NAMES IN A PYTHON BODY, which is exactly what Jordan ruled against on
# 2026-09-02 (*"I do not want definitions etc to be hardcoded"*) and what
# `test_jordan_no_definition_is_hardcoded_in_a_body` (retired) exists to catch. The names live
# once, in `rosters.yaml`; the functions are looked up by a derived name, so adding a channel is a
# data edit plus a function, and a channel with no function RAISES at import rather than silently
# never matching.
CHANNEL_PREDICATES = {}
for _c in sorted(WITNESS_CHANNELS):
    _fn = globals().get(f"_ch_{_c}")
    if _fn is None:
        raise Unspecified(
            f"channel {_c!r} is in the roster and has no `_ch_{_c}` predicate", "H-33",
            needs=f"define `_ch_{_c}(w, e, pid)`",
            law="a named channel with no predicate is the S61 debt wearing a roster entry -- an "
                "absent predicate must REFUSE, never quietly match nobody")
    CHANNEL_PREDICATES[_c] = _fn
del _c, _fn
# v12 B26.15: A CHANNEL MAY MASK WHAT IT SHOWS PER WITNESS (`_terms_<channel>`, found by derived name, optional); `channel_shows` reads it.
CHANNEL_TERM_MASKS = {_c: globals()[f"_terms_{_c}"] for _c in WITNESS_CHANNELS if f"_terms_{_c}" in globals()}


def live_channels(mode: str) -> tuple:
    """Which channels are LIVE under a fan-out mode -- the one owner of that dispatch.

    ⚠ THE ONE OWNER OF THE MODE -> CHANNEL-SET DISPATCH. The `seen` deposit asks
    *which channels admitted this witness* in order to know what they saw, and `observers_for`
    makes the same dispatch to decide WHETHER they saw. Two copies of it
    would drift the day a fourth arm lands (§8), so both callers ask here.

    `total` returns every channel, and neither caller consults them under that arm: `observers_for`
    admits everyone, and `seen_of` shows every witness every term (see there for why).

    ⚠ THE ARM NAMES ARE DATA (`rosters.yaml: fan_out_modes`), NOT LITERALS HERE, where Jordan's
    2026-09-02 ruling puts a definition. The two
    refusals below are DIFFERENT failures and that is the point: the first says a caller named an
    arm the sweep does not declare, the second says THE ROSTER GREW AND THIS FUNCTION DID NOT --
    the data/code drift a single combined check cannot see."""
    require_member(
        mode,
        FAN_OUT_MODES,
        f"fan-out mode {mode!r} is not one of H-33's declared sweep points",
        "H-33",
        law="H-33's sweep is declared in `rosters.yaml: fan_out_modes`. A mode outside it "
            "that fell back to `total` would make every reading of this sweep report the "
            "control")
    if mode in ("total", "all_five"):
        return tuple(WITNESS_CHANNELS)     # the names live once, in `witness_channels`
    if mode == "presence_only":
        return ("co_located",)
    raise Unspecified(
        f"fan-out mode {mode!r} is DECLARED in `fan_out_modes` and this function does not "
        f"dispatch it", "H-33",
        needs="give the new arm its channel selection here, beside the other three",
        law="`04 §B.13` ID-12 -- a declared row that reaches no code is the defect the "
            "loader's cross-validation exists to catch. A roster may grow; a dispatch that "
            "silently ignores the growth would run the new arm as whatever fell through")


def held_claim_ids(w: "World") -> frozenset:
    """THE ID OF EVERY CLAIM SOME PERSON'S LEDGER HOLDS NOW -- the operand `changes_only_held_claims`
    asks. `Person.ledger` is the only home of a Claim (`state/carriers.py::Claim`: *"lives in the
    HOLDER'S OWN ledger"*; no other store holds one), so this is a read of the ledgers and not a
    structure kept beside them. ⚠ BUILT BY THE CALLER, PER FAN, AND NEVER STORED: a stored set would
    go stale on the first deposit or eviction, and the one caller (`loop/witness.py::witness`) builds
    the fan before any of that barrier's deposits, so the answer cannot move under it."""
    return frozenset(c.id for p in w.persons.values() for c in p.ledger)


def changes_only_held_claims(w: "World", e: "Event", held: frozenset, mode: str) -> bool:
    """IN-55 / RS-24. Does this Event change nothing but Claims some ledger holds, with no act behind
    it -- the Event `observers_for` answers `[]` for under `mode`, so the fan need not be asked?

    DERIVED PER EVENT, FROM WHAT THE EVENT CARRIES AND WHAT THE LEDGERS HOLD -- never a kind list
    (scripting drift): no emitter meets it today -- `claim.decayed` did, until B09.01 retired
    `loop/matter.py`'s decay pass (a claim fades where it is read, `state/ledgers.py::present_confidence`,
    and nothing writes `Claim.confidence`) -- but any emitter that writes a held claim and nothing else
    would.
    Why the channels cannot admit it, one by one: no act caused it, so `post_remit` (reads
    `Act.via`) and the actor tier of `anchor_of` have nothing to read; every change subject is a
    claim id, a hash (`state/ids.py::H`) that is no person, site, record, date or rung, so the
    anchor is the claim, `place_of` answers `None` (`co_located` admits nobody), `witness_key`'s
    `pid == anchor` and its knot test have no person to match, and `document_key` needs a `hold`
    whose object is that claim id; `reach` is keyed on kinds a verb row emits and no verb emits a
    claim-changing kind.

    ⚠ NOT "EVERY CHANGE SUBJECT RESOLVES IN NO WORLD STORE". That also matches a MATTER death:
    `loop/matter.py::_die` routes through `World.remove_person`, which pops the person before
    WITNESS, and `person.died` is witnessed (H-206: `world_q.event_place`'s departed limb). The test
    here is that the subject IS a held claim -- positive, not a failure to resolve.

    ⚠ NOT UNDER `total`. That arm asks no predicate -- `observers_for` credits every person -- so it
    fans a claim-changing Event to everyone, and skipping it would turn the control into a narrow
    arm (`test_season_shape.py::test_r7_two_persons_hold_different_things_and_at_total_they_
    cannot`). The other two arms (`presence_only`, `all_five`) ask channels, and
    the argument above holds for both.

    WHEN IN DOUBT THE FAN RUNS. An Event with no change (`condition.band_crossed`, anchored through
    its cause), a change with no subject, or a claim id no ledger holds any more (its holder died, or
    the cap evicted it, or this very Event removed it) is NOT skipped. Nor is an Event whose kind
    the `reach` channel carries (`EVENT_REACH`: a kind with a reach may admit people the other
    channels do not; a strife opener's under `Fixtures.strife_reach`): no row emits a claim-changing kind today, and that is a fact of the table,
    not of this predicate."""
    if mode == "total" or not e.changes or causing_act(w, e) is not None or _reach_of(w, e.kind) is not None:
        return False
    return all(c.subject and c.subject in held for c in e.changes)


def arrived_paper(e: "Event") -> bool:
    """v19 SITES: is `e` a paper from outside the realm reaching its holder (`(Record, received)`, `loop/matter.py::_card_paper_to`)?"""
    return any(getattr(c, "field", None) == "received" for c in e.changes)


def observers_for(w: "World", e: "Event", mode: str, everyone: list) -> list:
    """Who witnesses this Event, under the fan-out mode `H-33` declares -- as `(person, channel)`
    pairs, ONE channel per person, in `everyone`'s order.

    `total` is the specified behaviour and the sweep's control. The other two arms are the hole's
    own sweep points. A mode outside the three REFUSES -- an unrecognised mode silently falling
    back to `total` would make every measurement of this sweep read the control. The refusals and
    the mode -> channel dispatch live in `live_channels`, which the `seen` deposit shares.

    PLAN POSITION `15d` (proceedings `19_PLAN.md` step 4 (a)). The channel is the one that ADMITTED
    the person, and where several do, the STRONGEST: the first live channel in `WITNESS_CHANNELS`'
    order, which `rosters.yaml` declares as the precedence. It is read here, once, so `witness` can
    set a deposit's source from it (`CHANNEL_CLAIM_SOURCE`) instead of re-deriving *how did this
    person come to know* a second way. ⚠ Precedence is iterated over the ROSTER, filtered
    by the arm, not over `live_channels`' own return order, so a later arm that lists a subset in
    another order cannot silently reorder the precedence.

    Still short-circuits per person, now at the STRONGEST channel -- so a count of any one channel
    taken through this function under-reports, as `_ch_document_key`'s docstring already warns.

    ⚠ `total` CREDITS EVERYONE TO THE PRECEDENCE HEAD, UNIFORMLY, AND ASKS NO PREDICATE. It is
    `H-33`'s control -- *"fans every event to every person"* identically, the maximal-information
    design as written -- and `seen_of`/`seen_subject` already refuse to personalise it for that
    reason. Asking the predicates here would make the control arm a narrow arm's source rule
    wearing a total fan, and a person no predicate admits would have no channel to report.

    ⚠ CREDITING `total` TO ROSTER POSITION 0 IS DELIBERATE, NOT AN ACCIDENTAL COUPLING:
    `WITNESS_CHANNELS[0]` is `co_located` by the roster's
    own precedence rule (presence first, `rosters.yaml: witness_channels`), and
    `test_told_by_channel.py` pins `CHANNEL_CLAIM_SOURCE[WITNESS_CHANNELS[0]] == "firsthand"`
    directly, so a reorder that moved a non-`firsthand` channel to the head would fail loudly. Not
    dispatching on the literal string `"firsthand"` here is also deliberate, not an omission: naming
    a `claim_sources` member in this function's own body is the hardcoding this repo's rule already
    forbids -- reading the roster's position is the correct way to ask it."""
    if mode != "total" and e.kind in (trouble_q.STRIFE_CONFIDED, *DUTY_KINDS):      # told in private: to those it is owed to by name (`told_of`), and to nobody for standing near
        return []
    if mode != "total" and arrived_paper(e):      # SITES: a sealed paper put in a man's hands is seen by him and nobody beside him
        rec = w.records.get(e.changes[0].subject)       # to whom it arrived (its rung), whoever holds it by the time the day is witnessed
        return [(p, "document_key") for p in everyone if rec is not None and p == rec.rung]
    live = live_channels(mode)
    if mode == "total":
        return [(pid, WITNESS_CHANNELS[0]) for pid in everyone]
    order = [c for c in WITNESS_CHANNELS if c in live and (e.kind != ARMY_PASSED or c in (WITNESS_CHANNELS[0], WATCH_CHANNEL))]      # v19: an army going by is seen by those in the town or watching it, and is in no post's papers
    with w.reading():                # nobody's witnessing writes anything, so what each asks of the one Event is answered once
        found = ((pid, next((c for c in order if CHANNEL_PREDICATES[c](w, e, pid)), None)) for pid in everyone)
        return [(pid, ch) for pid, ch in found if ch is not None]


NOTICE_ROLL = "social_contest.roll"      # [canonical: references/module_contracts.yaml §composition_roles social_contest.roll] the composition row whose module composes the obstacle and rolls one draw


# ---------------------------------------------------------------------------
# `R8.1` -- THE `seen` CLAIM: WHAT A WITNESS SAW, EACH TERM INDEPENDENTLY UNKNOWABLE.
#
# Jordan: *"a way for someone to say 'I don't know the description of the person who did x' and
# 'someone looking like y did x'"* ... *"I saw this person doing y, but I don't know what y is"* ...
# *"they saw someone skulking around for no reason they could discern"*. The event-kind deposit in
# `loop/witness.py` hands every witness the engine's own verb token (`predicate = e.kind`) and no
# actor or motive slot at all -- perfect knowledge of WHAT, no capacity for WHO or WHY. The `seen`
# claim sits BESIDE it and the observation deposit, replacing neither.
#
# ⚠ ONE STRUCT, NOT ONE CLAIM PER TERM. `R8.2` records the per-term "sighting" shape and why
# adjudication broke it: a sighting id is neither a person id nor a Tenure object, so it can never
# raise `questions_for`'s Q2 and would sever the one live propagation route. *"The sighting term
# earns its own id at the commit that builds a recognition or inference producer, and not before."*
# Do not split this struct until that producer exists.
#
# ⚠ THE SUBJECT IS WHAT CARRIES IT, AND IT IS THE LOAD-BEARING HALF. `seen_subject` returns the
# changed thing, else the RUNG the Event happened at. Q2 fires on `c.subject in mine`, and a
# person's live `contain` Tenure has the RUNG as its object -- so a `seen` claim about a rung
# raises Q2 for every witness standing in it, through machinery that already existed.
#
# ⚠ WHAT THE STRUCT COSTS, STATED RATHER THAN DISCOVERED: per-term contestability. A second
# witness's `marks` cannot contradict a first witness's `who`, and a later inference must REPLACE
# the struct (`LedgerReader`'s newest-wins) rather than layer beneath it.
# ---------------------------------------------------------------------------

# `SEEN_PREDICATE` -- bound in `data/rosters.py` (imported above), so `queries/person_q.py` can read
# it without importing this module; re-exported here for every existing `epistemic.SEEN_PREDICATE`.


@dataclass(frozen=True)
class Seen:
    """`R8.1`'s value -- `Claim.value` for a `seen` claim. Every term `None` where the channel
    withholds it; `marks=()` is *shown, and nothing describable*, which is not the same as `None`.

    FROZEN AND HASHABLE ON PURPOSE: `marks` is a tuple, so the struct can sit in the sets the
    corpus harness builds over `(subject, predicate, value)`, and the told channel's exact-triple
    guard compares it with `==`. ⚠ AND `==` IS WHOLE-VALUE, so `agreement()` would score two
    witnesses who agree on `who` and differ on `marks` as DISAGREEING -- `R8.3`'s stated price of
    deferring the per-term split. Today that price is not paid: `agreement` pairs only
    `person_predicates`, and `seen` is not one.

    The field names ARE `rosters.yaml: observation_terms` -- checked at import below."""
    stratum: Optional[str] = None
    marks: Optional[tuple] = None
    who: Optional[str] = None
    why: Optional[str] = None


register_snapshot_type(Seen)                     # `state.world.decode` rebuilds it by class name


if tuple(f.name for f in _dc_fields(Seen)) != tuple(OBSERVATION_TERMS):
    raise Unspecified(
        f"`Seen`'s fields {[f.name for f in _dc_fields(Seen)]} are not "
        f"`observation_terms` {list(OBSERVATION_TERMS)}", "R8",
        needs="edit the roster and the struct together; the roster is the definition",
        law="R8.1 -- the struct IS the roster. A term in one and not the other is either a term "
            "no witness can hold or a field nothing declares")


def _term_stratum(w: "World", e: "Event", act, pid: str) -> Optional[str]:
    """The coarse WHAT -- the acted verb's stratum, never the verb TOKEN. Case 3's *doing something
    I can't name*. An actorless Event (MATTER, CALENDAR) has no verb and so no stratum.

    ⚠ NEVER THE TOKEN, NOT NEVER THE INFORMATION. A stratum with exactly one member lets a witness
    shown it infer the verb with certainty even though the string differs from it. `movement` has
    two members (`move`, `migrate`; `data/verbs.py`'s table), so the stratum alone does not name
    the verb -- the event-kind claim still does. The event-kind claim beside this one already
    names `e.kind` under `both`/`per_change` (`claim_subjects`), so this term is not the leak's
    only source; it is not a leak this term closes for a bijective stratum, which R8.5's
    *"someone was doing something social"* example (a stratum with several members) does not
    have to contend with."""
    row = VERB_TABLE.get(getattr(act, "verb", None)) if act is not None else None
    return getattr(row, "stratum", None)


def _term_marks(w: "World", e: "Event", act, pid: str) -> Optional[tuple]:
    """The actor's appearance: `(heritage,)` for an actor whose descent is authored (`Person.heritage`, v10 CR-30),
    `()` for one whose is not -- `()` meaning *seen, and nothing describable* -- and `None` where there is no
    actor to see. Public at co-location, with no concealment, and deposited TRUE and verbatim like `who`.

    CR-32 (B21c.01): AFTER the heritage, the SORTED posts of the actor's live `hold`s that a witness can see (`rosters.shown_post`: a title, or a post
    of a ladder whose `livery` is true; the Riskbreakers' ladder shows nothing), as each `hold` carries it (`Tenure.post`). At no ladder declared no post
    is stamped, so the answer is the heritage alone as before.

    ⚠ The case of a witness holding `marks` with `who` `None` (`R8` case (2)) is unreachable: the only
    channel that shows marks shows `who` too."""
    actor = w.persons.get(act.actor) if act is not None else None
    if actor is None:
        return None
    posts = sorted({t.post for t in actor.tenures if t.live and t.kind == "hold" and shown_post(t.post)})
    shown = actor.passes_for or actor.heritage      # ED-FA-0175: one who passes for another birth is taken for it
    return ((shown,) if shown is not None else ()) + tuple(posts) + _looks(actor)



def _looks(actor) -> tuple:
    """ED-FA-0149: HOW SOMEBODY STRIKES WHOEVER SEES THEM: a word for their presence and one for their manners (`rosters.yaml: seen_words`), of each they have a score in."""
    return tuple(words[round(held - descriptors.scale_of(SEEN_OF[what])[0])] for what, words in SEEN_WORDS.items() if (held := (actor.attributes or {}).get(SEEN_OF[what])) is not None)


def _term_who(w: "World", e: "Event", act, pid: str) -> Optional[str]:
    """The actor. An actorless Event has nobody to see."""
    return act.actor if act is not None else None


def _antecedent_claim(w: "World", e: "Event", pid: str) -> Optional[str]:
    """THE CLAIM `pid` HOLDS THAT WAS DEPOSITED FROM AN ANTECEDENT OF `e`, or `None` (B09.17): walk `e.causes` in order, skipping
    `ROOT` and act ids; for the first cause that is a logged Event and from which his ledger holds a deposit, that claim's id.

    ⚠ FOUND BY LOOK-UP, NOT BY HOW WITNESS MINTS AN ID: `queries/cache.py::deposit_index` is the `claim.deposited` Events' own
    record (`causes[0]` the witnessed Event, the receipt's subject the claim), and this asks his OWN ledger which of them he holds
    -- so an id formula that changes cannot make a `why` name a claim he does not have, and a claim the cap evicted since is not
    named (`Person.ledger` is the only home of a `Claim`). The first held in deposit order, his event-kind claim before his `seen`
    one for a witness of both. An id in his own ledger leaks nothing: he already holds the thing it points to."""
    p = w.persons.get(pid)
    if p is None:
        return None
    index = cache.deposit_index(w)
    held = None
    for cid in e.causes:
        if cid == ROOT or cid in w.acts or cid not in index:
            continue
        if held is None:
            held = claims_by_id(p.ledger)
        for claim_id in index[cid]:
            if claim_id in held:
                return claim_id
    return None


def _occasion_claim(w: "World", e: "Event", act, pid: str) -> Optional[str]:
    """THE CLAIM THE ACTOR OF `e` ACTED ON, or `None`: the Scene his act was released in (`w.acts.scene_of`, B09.16) names a
    `claim_landed` question, `Question.about` is that claim's id, and he still holds it. Only where the act is on the question's own
    referent: an act on a classed referent (a vacancy, a writ) answers a standing occasion and not the question it was stamped
    onto (`loop/resolve.py::_occasion_ids`), and naming that claim would join two things the person never joined."""
    a = act if act is not None else causing_act(w, e)
    sc = w.acts.scene_of(a.id) if a is not None else None
    occ = getattr(sc, "occasion", None)
    if occ is None or occ.source != "claim_landed" or subject_of(a) not in occ.asked_about():     # v12 B25.03: a `Matter` is the question's own
        return None
    p = w.persons.get(pid)
    return occ.about if p is not None and any(c.id == occ.about for c in p.ledger) else None


def connects(w: "World") -> bool:
    """WHETHER ANY WITNESS MAY CONNECT A DEED TO ITS ANTECEDENT AT ALL: `Fixtures connection_chance` above 0 (`H-458`'s control is 0.0). The one gate `_term_why` and
    `loop/witness.py`'s deposit-index prebuild share."""
    return float(w.fixtures.get("connection_chance")) > 0


def _term_why(w: "World", e: "Event", act, pid: str) -> Optional[str]:
    """`why` -- THE ANTECEDENT HE HOLDS, WHICH HE MAY CONNECT (B09.17; `R8.4` narrowed: not the actor's motive, which the engine does
    not keep, but the link a witness is entitled to draw between two things he has himself seen). The id of a claim in `pid`'s OWN
    ledger deposited from an antecedent of `e` (`_antecedent_claim`), or `None` -- and it is `None` for every witness at
    `Fixtures connection_chance` 0.0 (`H-458`, the control; 0.6 ships, B98.06), where nothing is looked up and no draw is taken.

    ⚠ WHETHER HE CONNECTS THEM IS ONE KEYED DRAW, AND ONLY FOR A WITNESS WHO HOLDS AN ANTECEDENT. His channel supplying the term
    (`supplied_by`: `co_located`, `witness_key`, never `document_key`) makes him eligible, holding the antecedent makes the draw
    worth taking, and `draw(pid, "why:<event id>")` decides it, keyed so that no other stream moves. A well-placed witness still misses it sometimes. ⚠ THE ACTOR IS NOT DRAWN FOR: *a person always knows his own
    act* (`state/carriers.py::Claim.doer`) is an eligibility fact and not an outcome, so where `pid` is the actor the answer is the
    claim his Scene's question rode on (`_occasion_claim`), at any chance above 0. The chance is range-checked here, whenever the
    term is read, and a value outside [0, 1] raises."""
    rate = float(w.fixtures.get("connection_chance"))
    if not 0 <= rate <= 1:           # `not ... <=`, so a NaN is refused too
        raise ValueError(f"connection_chance {rate} is not a chance in [0, 1] (H-458)")
    if not connects(w):
        return None
    if actor_of(w, e) == pid:
        return _occasion_claim(w, e, act, pid)
    held = _antecedent_claim(w, e, pid)
    if held is None:
        return None
    return held if draw_factory(w.world_seed, lambda: w.tick)(pid, f"why:{e.id}").random() < rate else None


# ⚠ BUILT FROM THE ROSTER, LIKE `CHANNEL_PREDICATES`: a term with no `_term_<name>` RAISES at
# import rather than silently reading `None`.
TERM_READERS = {}
for _t in OBSERVATION_TERMS:
    _fn = globals().get(f"_term_{_t}")
    if _fn is None:
        raise Unspecified(
            f"observation term {_t!r} is in the roster and has no `_term_{_t}` reader", "R8",
            needs=f"define `_term_{_t}(w, e, act, pid)`",
            law="a term no reader can fill would be `None` for every witness forever, which is "
                "indistinguishable from a channel honestly withholding it")
    TERM_READERS[_t] = _fn
del _t, _fn

# ⚠ `supplied_by` IS KEYED ON EXACTLY THE FIVE CHANNELS AND NAMES ONLY DECLARED TERMS. A channel
# missing from it would show nothing by omission -- the silent-empty `rosters.yaml`'s header
# forbids -- and a term outside `observation_terms` would be a field `Seen` does not have.
if set(TERMS_SUPPLIED_BY) != set(WITNESS_CHANNELS):
    raise Unspecified(
        f"`observation_terms.supplied_by` keys {sorted(TERMS_SUPPLIED_BY)} are not the witness "
        f"channels {sorted(WITNESS_CHANNELS)}", "R8",
        needs="give every channel a row, `[]` if it shows nothing",
        law="R8.1 -- each term is None WHERE THE CHANNEL WITHHOLDS IT, which needs every channel "
            "to say what it shows")
for _c, _terms in TERMS_SUPPLIED_BY.items():
    if not isinstance(_terms, list) or not set(_terms) <= set(OBSERVATION_TERMS):
        raise Unspecified(
            f"`observation_terms.supplied_by.{_c}` is {_terms!r}, not a list of "
            f"{list(OBSERVATION_TERMS)}", "R8",
            needs="list only declared terms",
            law="R8.1 -- the struct's terms are closed")
del _c, _terms


def seen_subject(w: "World", e: "Event", pid: str, mode: str) -> Optional[str]:
    """`R8.1`: the changed thing when there is one, else the rung the Event happened at -- and
    where the Event changed SEVERAL things, the one THIS WITNESS holds.

    ⚠ PER-WITNESS. Taking the first non-empty `changes[]` subject for everyone would give a
    `transfer` (`changes = [src, dst]`) the DESTINATION'S holder a claim about the SOURCE -- a rung not in their live Tenure objects, on which Q2 can never fire. The
    channel that admitted them (`document_key`) admitted them BECAUSE they hold `dst`. So: the first
    changed thing among `pid`'s live Tenure objects (the same set `questions_for` calls `mine`,
    read the same way -- `w.persons[pid].tenures`, not a fresh scan of `w.tenures` filtered by
    subject, which is `O(fan size x |w.tenures|)` over a barrier's whole fan instead of the one
    person's own list), else the first changed thing, else the rung -- and BEFORE ALL OF THESE
    the witness himself when he is among the changed subjects (B42.10: the struck man, whose
    body the blow changed, sees who struck him). Still one claim per (witness, event).

    ⚠ AND EACH CHANGED SUBJECT PASSES THROUGH `_public_edge_ends` FIRST, FOR THE SAME REASON
    `claim_subjects` ALREADY DOES (`H-71`). A `confer`/`revoke`/`release` on a `hold` Tenure
    reports the Tenure's OWN opaque id in `changes[]` -- correct as a Receipt, unwitnessable as a
    subject, since no live Tenure has a Tenure's id as its `object`: depositing that raw id means
    `R8.4`'s office-conferral case could never raise Q2 for anyone. Expanding here keeps one answer to *what is this deposit about* shared
    with `claim_subjects` rather than two that can drift (§8).

    ⚠ EXCEPT UNDER `total`, WHICH IS UNIFORM BY DEFINITION, NOT PER-WITNESS. `total` is `H-33`'s
    control arm -- *"fans every event to every person"* IDENTICALLY -- and `seen_of` already
    special-cases it for the same reason (every term shown to everyone). A per-witness subject
    would make two co-located witnesses hold different claims under the one arm designed to be
    the uniform baseline every other arm is measured against.

    ⚠⚠ **`test_r7_two_persons_hold_different_things_and_at_total_they_cannot` DOES NOT CATCH THIS**
    (§0.1 pt 2). `_r7_witness_claims` keeps only claims whose predicate is a logged Event kind
    (`test_season_shape.py`), and `seen`'s predicate never is one, so every `seen` claim is
    filtered out of that comparison before it runs -- deleting this whole `if mode == "total"`
    branch passes that test unchanged. The real falsifier is
    `test_r8_the_total_arm_subjects_a_multi_change_event_uniformly` in `test_seen_claim.py`, which
    exercises a `transfer`-shaped multi-change Event under `total` and asserts
    every co-located witness gets the identical subject -- the one case this branch exists for.
    So under `total`, every witness gets the SAME subject: the first changed thing (after the
    `hold`-Tenure expansion above), else the rung -- deliberately not personalized here.

    `None` when the Event changed nothing and has no place; then nothing is deposited, because a
    claim about nothing raises no question and occupies a ledger slot the cap evicts somebody
    else for.

    ⚠ `world_q.event_place(w, e)`, NOT A LOCAL LOOKUP: same
    reasoning as `_ch_co_located` above."""
    changed = []
    for c in e.changes:
        if not c.subject:
            continue
        for s in _public_edge_ends(w, c.subject):
            if s not in changed:
                changed.append(s)
    if changed:
        if mode == "total":
            return changed[0]
        if any(c.subject == pid for c in e.changes):   # B42.10: the struck man's own body is the thing HE holds -- his `seen` pairs the doer to his wound.
            return pid                                  # The RAW subjects, not `changed`: a confer or give changes a hold Tenure, which `_public_edge_ends` expands to its holder, and he keeps the office he holds (R8.4).
        mine = {t.object for t in w.persons[pid].tenures if t.live}
        return next((s for s in changed if s in mine), changed[0])
    return world_q.event_place(w, e)


def seen_of(w: "World", e: "Event", act, pid: str, mode: str, unseen: frozenset = frozenset()) -> Seen:
    """What `pid` SAW of `e`: the union of the terms shown by every live channel admitting them, less `unseen` (B11.66: the terms a Partial notice withholds, the hand -- `()` for every
    other caller, so what is shown is the channels' alone).

    ⚠ EVERY CHANNEL IS ASKED, NOT THE FIRST THAT MATCHES. `observers_for` short-circuits because it
    needs only WHETHER and the one STRONGEST channel (the deposit's source, position `15d`); this
    needs WHAT, and a co-located knot partner is shown more than either channel alone would show.

    ⚠ `total` SHOWS EVERY TERM TO EVERY WITNESS. That arm is `H-33`'s control -- *"fans every event
    to every person"*, the maximal-information design as written -- so gating it on the channel
    predicates would make it a fan-out of WHO with the narrow arms' filter on WHAT, and a
    comparison against it would no longer be against the control. (`why` is shown too, and reads `None` at
    `connection_chance` 0.0, see `_term_why`.)

    ⚠ AN ALL-`None` STRUCT IS RETURNED, NOT DROPPED. *Something happened here and I know nothing
    about it* is information, and it is exactly `R8.5`'s document holder (*"saw only that the
    document changed"*). An actorless Event (MATTER, CALENDAR) also yields one: no verb, no actor.
    Whether to deposit is the caller's call, on the SUBJECT alone (`seen_subject`).

    ⚠ MUST BE CALLED BEFORE `witness` ENTERS ITS PARALLEL MAP. `_ch_co_located` reads
    `cache.presence_index`, and `World.cache_at_barrier` raises `Forbidden` inside the map whether
    or not the index is already built."""
    return seen_showing(w, e, act, pid, shown_terms(w, e, pid, mode) - unseen)


def shown_terms(w: "World", e: "Event", pid: str, mode: str) -> frozenset:
    """THE TERMS `pid` IS SHOWN OF `e`: every term at `total`, else the union of `channel_shows` over every live channel admitting him. The one owner of the union
    `seen_of` reads and `loop/witness.py`'s hand mask asks (R04.c7: the hand is masked only where NO admitting channel shows it, so adding a channel never loses
    information). Same barrier-cache precondition as `seen_of`."""
    if mode == "total":
        return frozenset(OBSERVATION_TERMS)
    admitted = [c for c in live_channels(mode) if CHANNEL_PREDICATES[c](w, e, pid)]
    return frozenset(t for c in admitted for t in channel_shows(w, e, pid, c))


def seen_showing(w: "World", e: "Event", act, pid: str, shown) -> Seen:
    """The `Seen` struct of `e` as `pid` saw it, with exactly the terms in `shown` read and every other term `None`.
    The readers are pure (`TERM_READERS[t](w, e, act, pid)`; only `why` reads the witness), so the mask is the
    whole of what differs between callers (`seen_of`, and `loop/witness.py::_found_claims`, which shows a finder the terms its
    band shows)."""
    return Seen(**{t: (TERM_READERS[t](w, e, act, pid) if t in shown else None)
                   for t in OBSERVATION_TERMS})

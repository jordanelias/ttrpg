"""`decision/` -- the `opening_set` member of `04_CODE_ARCHITECTURE.md` §A.2 (the `decision/` row), and its helpers.

⚠ **THE FILE IS `options.py` AND THE MEMBER IS `opening_set`, DELIBERATELY.** §A.2 (the `decision/` row) names four
members; a module named `opening_set.py` beside a function named `opening_set` makes
`decision.opening_set` ambiguous -- `__init__.py`'s re-export shadows the submodule -- and the
rebind surface needs the MODULE by name. "Option set" is the tree's own existing phrase for what
this returns, so the filename is idiomatic rather than coined (`CLAUDE.md` §4).

`opening_set` and its operand machinery (`operands_for`, `_derive_operand`, `_REFERENT_OPERANDS`,
`containing_rung_of`, `store_kind_of`, `_from_content_claim`, `_from_shortfall_claim`), the
eligibility predicate, and the two agreement/standing readers.

AX-2 binds every file under `decision/`: no `World`, as an import, a name, an attribute or a
string. Enforced BY PATH over this directory (`04 §E.1`).
"""

from __future__ import annotations

import itertools
from typing import Any, Callable, Mapping, Optional
from ..data.content import gravity, untried
from ..data.geography import town_lands
from ..data.requires import BROUGHT_KEY, HEARING_KEY, ISSUER_SEAT_KEY
from ..data.content import asks, order_kinds
from ..data.verbs import AGAIN_KEY, CLEARS_KEY, CONDEMNS_KEY, DENIES_KEY, NOT_SO, DOCKET_PETITION, NO_DEFIANCE, NOTHING_TO_GIVE, PLEADER_KEY
from ..data.rosters import AMOUNT_SHARE_KEY, BESIEGE, MARCH_POSTURE_KEY, SEEN_PREDICATE, CONCURRING_BODIES, FACTION_CREED, REVOCATION_BASES, SEAT_ROW_BY_ID, RIG_KEY, RIG_LEVELS, STANCE_MAX, WORKS_VERBS
from ..data.rosters import UTTER_MOOD_BY_SOURCE, collection_class, mints_what_it_says     # B25.06: the mood an utterance is spoken in, by the question's source
from ..data.rosters import DEMAND_ID, seat_admits, seat_opens, HEAD_SEATS, faction_prop_id
from ..data.rosters import PARISH, TITHE_PROP              # v19 PARISH: the tithe's question and whose head may ask it
from ..data.rosters import BED_VERBS, JOURNEY_VERBS, SHOWN_KEY, SICKBED_VERBS
from ..data.rosters import NAMES_VOTE_KEY, UNKNOWN_HAND
from ..data.rosters import FORM_KEY                          # v12 B32.05: the `form` choice `_form_fan` rides on a bag
from engine.dice_engine.dice_engine import DEGREE_LABEL, Degree
from ..data.rosters import OFFERED_ONCE, RIGHT_PAPERS
from ..queries import want_q
from ..queries.person_q import asks_back, offers_made, turned_down
from ..data.rosters import CHALLENGE_TERM_WHEN, STAKES_KEY
from ..data.rosters import is_warrant                        # v17 NOTICE/2: the one reading of which paper is a warrant
from ..data.instruments import ALSO_KEY, ANSWERS_KEY, PASSAGE_FORM, TIE_FORMS, UNLESS_KEY, is_tie, tie_of, INSTRUMENTS, OFFERED_WHEN, PEACE_FORMS, forms_made_by    # v12 B32.05: the forms a verb may name through a grant (`_form_fan`)
from ..data.fixtures import UTTER_CONTENT_ON      # B25 close: the shipped arm of `utter_content`, which the cites of an utterance follow
from ..data.requires import (
    OWN_STATE_STEMS, RECORD_SOURCED_OPERANDS, SENSITIVITY_STEMS, SHORTFALL_PREDICATE,
    NEED_PREDICATE, SHORTFALL_SOURCED_OPERANDS, STOCK_PREDICATE, VIA, ScalarThreshold, binding_of, evaluate,
)
from ..data.rosters import (
    STAND_IN_MOVES, known_by_its_people, is_stand_in, COHORT_PREFIX, AUTHORITY_BY_FACTION, CHALLENGE_KIND, COHORT_MOVES, CONTEXT_KEY, COVERT_KINDS, ERRAND_SEP, WORD_KEY, WRITTEN_TELLINGS, OCCASION_ANSWERS, OCCASION_COHORT_NARROWS, OCCASION_NARROWS, PURSUIT_AXES, SUCCESSIONS, HEAD_SEAT, NEWCOMER_PREFIX, PERSON_DEMANDED, FACTION_BY_PROP, require_member, CUSTODY_VERBS,
)
from ..data.verbs import (
    PARTY_CLASS, CHOICE_RANGES, CHOICE_SOURCED, DELIVERY_SOURCED, PAPER_SOURCED, PAPER_KINDS, CITED_KEY, CITES_KEY, CONTEXT_TERMS, CONCLUDED_KEY, CONCLUDED_RANK_KEY, CONCLUDING_VERBS, DETAINEE_CLASS, DISPOSAL_EVENTS, ELIGIBILITY_KINDS, ENEMY_CLASS, FILING_VERBS, FOUNDER_CLASS, FOUNDING_VERB, HELD_DOCUMENT_DECLINES, HELD_EDGE_DECLINES, HELD_EDGE_SOURCED, LEDGER_RANGES, OFFER_NEEDS_BY_VERB, LIE_VERBS, MATTER_CLASS,
    ARMY_ASKS, OPPOSED_WITHOUT_PRIZE, OWN_EDGE_DECLINES, OWN_FACTION_DECLINES, OWN_STANCE_DECLINES, RIGGED_VERBS, SAID_KEY, SAID_RANK_KEY, OWN_TITLE_DECLINES, RECORD_SUBKINDS_BY_VERB, RECORD_SUBKINDS_HELD,
    TERMS_DRAFTED, TERMS_SOURCED, VERB_TABLE, VIOLENCE_CONTEXTS, VIOLENT_VERBS, VOCATION_SOURCED, VOCATIONS, WARRANT_SOURCED,
    TARGET_CLASS,       # v19 MOTION: the invitation of a plot (`Question.backers`)
    CLASS_SOURCED,      # B23.17: the stamped-class occasions an unclassed row is offered on (`give` on `Held`)
)
from ..data.verbs import QUANTITY_STEMS, WISH_STEM       # v17 NEWS/2: what an utterance at a need can wish
from ..data.verbs import ASKED_KIND, ASKED_SOURCE, ASKER_CLASS, KIND_VERB, TOPIC_OPERAND, PLEDGE_SOURCED   # v12 B25.14: the topic an interview carries; the asked question's fan
from ..data.verbs import CHALLENGE_ANSWER_KINDS, CHALLENGE_OVER   # B28.06 step 4: what ends a held challenge's liveness (`holds_own_document`)
from ..gaps import Forbidden, Unspecified
# B11.21: `agreement` .. `teller_weight` and `belief_contradicts` are `queries/person_q.py`'s now (`loop/witness.py` reads two of them and may not
# import `decision/`); re-bound here by name, as `opening_set` and `standing_of` call them and the tests reach them as `options.<name>`.
from ..queries.person_q import HAND_PREDICATE, addressees_of, grievance_fade   # B51.08: the one fade tuple (`grievance_fade`); B28.02: the one reader of a document's addressee key (the delivery occasion)
from ..state.containment import lives_in      # reads the person's own edges; `person_q` may not import `state/containment` (AX-2)
from ..queries.person_q import claim_words, stores_said
from ..queries.person_q import containing_rung_of      # moved to person_q at the B25 close (one owner: `world_q` reads it too); re-bound here for its importers
from ..queries.person_q import (
    believed_capability,
    BOND_STEM, PAIRED_KINDS, LedgerReader, OwnStateReader, addressed_to, agreement, attackers_of, peace_letters, posted_claims, belief_contradicts, channel_remove,
    house_of, warnings_for, _absent_since, _sightings, absent_persons, attributed_deeds, cited_said, deed_told, commanded_read, dispute_grounds, contradicts, conclusion_cites, content_kind, content_said, dissents, doubted, faction_named, brought_by, stake_in, words_worth_forging, SeatHolders, believed_gone, heard_dead, held_against, holds_kept, holds_mark, known_persons, ledger_names, ledger_range,
    SEATS_OF_FACTION, holders_named, holds_dispute,      # B37.13: the `enmity` context's two reasons
    held_cites, is_cell as _is_cell, ledger_weigh, lies_worth_telling, LIE_AGAINST_KEY, LIE_GAIN_KEY, listed_wrong, projected_axes, rank, record, refracted_confidence, regard, said_of, said_set,
    APPOINTMENT_LOST, declined_post,
    teller_weight, petition_addressee, vacant_named, charge_offence, _filed, _Filed, once_as_they_stand, believed_holder, peace_answered, present_persons, believed_known as _believed_known, thought_to_hold, HELD_BY_PREDICATE,
    _judgement_factor, _judgement_rows, listed_wrong,
    BUILD_TIME_GRIEVANCE, grievance_against, serious_wrong, named_station, office_factions, officers_named, own_station, seat_rank,      # B21d.05: the duty decline's readers
    REFUSING_ANSWERS, answered_writs,                                                                          # v19 DECLINE
    holds_dispute,                                                                                           # B28.05: the own-stance decline's second reading
)
from ..data.goals import org_faction         # B21d.05: a seat's faction (`_duty_exempt`), the one rule
from ..state.carriers import Said, Act, Candidate, Claim, Person, Question, Record, View, bedridden, confined, fade_of, in_custody
from ..trace_log import TRACE

# v9 IN-12 step 7: THE CLASS A HELD WRIT RIDES THE QUESTION AS -- the carrier's own type name, which is
# what `queries/world_q.py::_stamped` stamps for a document (`World.class_of`) and what
# `rosters.yaml: referent_classes` declares; read off the type, never spelt. v12 B25.15: `_stamped` carries a Record as this bare class AND as `Record.<its kind>`; the bare pair
# is what the reads below take (every Record the question carries), the qualified one what a row declaring it forms on (`VerbRow.referents_of`).
_HELD_WRIT_CLASS = Record.__name__

# The Event kinds a bench's disposal emits (`rosters.yaml: own_edge_declines`' `DISPOSAL_EVENTS` values), as a set for the per-claim membership test.
_DISPOSAL_KINDS = frozenset(DISPOSAL_EVENTS.values())

CITABLE_OCCASION = "citable"     # `world_q.OCCASION_TERMS`: the claims and papers a speech on the matter could file
_ASKED_FOR = frozenset(OCCASION_ANSWERS.get("sent", {}).get("answered_by", ()))      # ORDERS: what one sent to see does there
_ERRAND_VERBS = frozenset(OCCASION_ANSWERS.get("errand", {}).get("answered_by", ()))      # the verbs an errand is answered by (`rosters.yaml: occasion_answers`)
_MUSTER_ORDER = "muster"            # ORDERS: a commander told to call men together (`muster_at` stamps); no place, no march
_ATTEND_ORDER = "attend"            # ORDERS: a man called to a sitting (`duty_at` stamps)
_HOLD_ORDER = "hold"               # ORDERS: a man in a besieged town told to stay there (`hold_at` stamps)
_DRILL_ORDER = "drill"             # `ED-IN-0627`: a commander told to drill his men, where they are (`drill_at` stamps)
_SEE_ORDER = "see"                 # ORDERS: one sent to another town to ask after somebody complained of (`see_at` stamps)
_MEND_ORDER = "mend"               # v19 FIELDS: and for a place whose harbour he knows was damaged
if not {_MEND_ORDER, _MUSTER_ORDER, _HOLD_ORDER, _ATTEND_ORDER, _DRILL_ORDER, _SEE_ORDER} <= {o.id for o in order_kinds()}:
    raise Unspecified(f"`order_kinds.yaml` lacks one of {(_MEND_ORDER, _MUSTER_ORDER, _HOLD_ORDER, _ATTEND_ORDER, _DRILL_ORDER, _SEE_ORDER)}", "order_kinds.yaml", needs="the row, or the errand's order named for another", law="v17 OFFER/4 -- no second list of order kinds (F11)")
_ORDER_STAMPS = frozenset({"errand_at", "muster_at", "hold_at", "drill_at", "see_at"})      # each `(man, ..., seat)`
CHARGE_CONJUNCT = "charge"       # the `requires_typed` conjunct name (`verb_table.yaml`) whose `said` is the wrong he holds, not the newest thing about the man


def _hears_by_presence(row: "VerbRow") -> bool:
    """WHETHER `row`'s CELL CARRIES A `with` CONJUNCT ON `to` -- the hearer must be with the actor (`tell`'s, `lie`'s, `give`'s,
    `argue`'s and `accept`'s cells). `VerbRow.with_operands` is the one reader of the conjunct (B11.69); this asks it of `to`."""
    return "to" in row.with_operands()


def own_state_unmet(row: "VerbRow", reader: Any, binding: dict, own_only: bool) -> str:
    """THE OWN-STATE CONJUNCT OF `row`'s CELL THAT DECLINED A CANDIDATE, as text: its name (`conjunct:`, where it carries one) and its own-state
    stems, the first clause whose stems are `OWN_STATE_STEMS` and that read False (`own_only`: or not True, the sensitivity cell's rule above).
    `decision/sheet.py::offer`'s `WithheldRow.unmet`. Asked of the same reader, on the same binding, the decline asked: it reads, it writes nothing."""
    req = row.requires_typed
    clauses = req.requirement.clauses if hasattr(req.requirement, "clauses") else (req.requirement,)
    for i, clause in enumerate(clauses):
        own = sorted(set(clause.stems()) & OWN_STATE_STEMS)
        if not own:
            continue
        said = clause.check(reader, {k: x for k, x in binding.items() if x is not None}, [])
        if said is False or (own_only and said is not True):
            name = req.names[i] if i < len(req.names) else None
            return f"{name}: {', '.join(own)}" if name else ", ".join(own)
    return ", ".join(sorted(set(req.stems()) & OWN_STATE_STEMS))


# v16 S-R04.c2.02: THE BASES THE REVOKE FORMATION NARROWING READS PERSON-SIDE (`_opening_set`'s `remit:revoke` block), a mirror of `state/gate.py::REVOCATION_RULES`'
# five, refused at import against `rosters.yaml: revocation_bases` as `state/gate.py` refuses its own table, so a fifth basis cannot be read here as some other one.
_NARROWED_REVOCATION_BASES = frozenset({"joint_concurrence", "same_rung_same_faction", "rung_above_same_faction", "rung_above_in_holdings", "head_of_the_house"})
# B23.02: `holder_of_rung` (the actor holds the seat's own rung) reads holdings, which no person-side state shows, so this block narrows nothing for it (`_reaches` returns True for a basis outside the
# narrowed five, the rule it states below); it is named here so the import check still refuses a basis nobody decided about.
_UNNARROWED_REVOCATION_BASES = frozenset({"holder_of_rung", "parliament"})      # v19 PARLIAMENT: which posts Parliament alone empties is public law, and the fold refuses a `revoke` of one
if set(REVOCATION_BASES) != _NARROWED_REVOCATION_BASES | _UNNARROWED_REVOCATION_BASES:
    raise Unspecified(f"`decision/options.py` narrows revoke formation by {sorted(_NARROWED_REVOCATION_BASES)} and leaves {sorted(_UNNARROWED_REVOCATION_BASES)} unnarrowed, `rosters.yaml: revocation_bases` holds {sorted(REVOCATION_BASES)}",
                      "rosters.yaml -- revocation_bases")


def _kin_wrong(p: Person, referent: str, fx: "Fixtures") -> bool:
    """A kinsman is let go only over a wrong; anyone else is not a question of kin."""
    return not any(t.kind == "kin" and t.live and t.object == referent for t in p.tenures) or bool(held_against(p, referent))


def _known_about(p: Person, hearer: str) -> Callable:
    """`_believed_known` of `hearer` or of anybody `p` has seen about him since he last moved: what is said aloud is heard by all of them (LIES)."""
    tests = [_believed_known(p, x) for x in dict.fromkeys((hearer, *present_persons(p.ledger, p.id)))]
    return lambda c: any(known(c) for known in tests)


def _told_first(p: Person, hearer: "str | None", said: tuple, again: Callable, pool, subject: str, fresh_to: Optional[dict] = None) -> tuple:
    """`said` with what `p` does not believe his hearer has put first: where one of `said` is believed known, the picks `again` finds among the rest lead, and `said` fills up to its
    own length, so a hearer is never offered fewer choices than another. That somebody exists is no news (`person_q.is_news`) and a sighting alone is none either, so neither leads.
    `fresh_to` holds, for each hearer this `pool` was read for, the test and what of the pool is news to them: the caller's, for as long as his ledger stands."""
    if hearer is None:
        return said
    fresh_to = {} if fresh_to is None else fresh_to
    if hearer not in fresh_to:
        fresh_to[hearer] = _believed_known(p, hearer), None
    known, news = fresh_to[hearer]
    stale = {c.predicate for c in _filed(pool).about_subject(subject) if known(c)}
    if not any(x.predicate in stale for x in said):
        return said
    if news is None:
        news = _Filed((c for c in _filed(pool).news.claims if not known(c)), only_news=True)
        fresh_to[hearer] = known, news
    fresh = tuple(x for x in again(news) if x.predicate != SEEN_PREDICATE)      # v17 NEWS/2: nor does what is no news lead
    taken = {x.predicate for x in fresh}
    return (fresh + tuple(x for x in said if x.predicate not in taken))[:len(said)]


def _warning_first(said: tuple, warning: tuple) -> tuple:
    """`said` with the warning a teller holds of somebody put first, and as many choices as before."""
    if not warning:
        return said
    return (*warning, *(x for x in said if x.predicate != warning[0].predicate))[:max(len(said), 1)]


def _covenant_paper(said) -> bool:
    """Is a document saying `said` (or `None`) a covenant -- its form one a `rosters.yaml: terms_drafted` verb makes? A covenant is answered by his own word, or refused by letter where he read it by post (v19 DECLINE), and is no order to obey."""
    form = INSTRUMENTS.get((said or {}).get(FORM_KEY))
    return form is not None and form.made_by in TERMS_DRAFTED


def _asked_again(p: Person, records: list) -> frozenset:
    """THE TERMS HE MAY GIVE HIS WORD ON AGAIN: each named by a covenant he holds or has read by post (`records`: `held_record_claims`, `person_q.posted_claims`), addressed to him, that he read after his live word on them. An older word
    does not answer it (`world_q.covenant_asks`, or `effects_information._paper_unanswered` for a paper in his hand or read by post, a house's creed among them: v19 AGREEMENTS, a sworn man's renewed word counts). A word and a paper of one season are told apart by his own `commitment.made` claim on
    that edge. Not a peace (answered by giving the word up) and not a war he heard declared, whatever the form (the fold takes no second word on
    one). Nor once he has been refused a word on them since he read the paper: he may have given his before he read it and after it was drawn, which its text does not tell him, and the
    refusal does. His own Tenures and ledger, no World."""
    out = set()
    said_no = answered_writs(p)     # v19 DECLINE: a paper he refused asks him nothing
    for c in records:
        said, terms = content_said(c), _content_answer(c, "subject")
        if (c.subject in said_no or not _covenant_paper(said) or said.get(FORM_KEY) in PEACE_FORMS or not addressed_to(said, p.id)
                or any(d.predicate == "war.declared" and d.subject == terms for d in p.ledger)):
            continue
        words = {t.id: t.since for t in p.tenures if t.kind == "commit" and t.live and t.object == terms}
        if not words or max(words.values()) > c.when:
            continue
        since = [d for d in p.ledger if d.doer == p.id and (d.when, d.lap) >= (c.when, c.lap)]
        refused = {(d.when, d.lap) for d in since if d.predicate == "commitment.refused"}     # it names him and no terms: they are what else that act taught him, at the same moment
        if not any((d.predicate == "commitment.made" and d.subject in words) or (d.subject == terms and (d.when, d.lap) in refused) for d in since):
            out.add(terms)
    return frozenset(out)


def _errand_order(ops: dict, seat: "str | None", errand_at: Mapping, duties: set, worn: set, musters: set, holds: Mapping, drills: Mapping, sees: Mapping) -> dict:
    """A `dispatch` bag with its order through `seat`: to hold, else to muster (no place), else to drill, else to go and see, else to attend at the errand's place, else to mend there; a bag none of these names keeps what it carried."""
    man = ops.get("subject")
    place = errand_at.get((man, seat))
    if place is not None:
        deed = _ATTEND_ORDER if (man, place, seat) in duties else _MEND_ORDER if place in worn else None
        if deed:
            ops = {**ops, "dest": place, "deed": deed}
    if (man, seat) in holds:
        return {**ops, "deed": _HOLD_ORDER, "dest": holds[man, seat]}
    if (man, seat) in musters:
        return {**{k: v for k, v in ops.items() if k != "dest"}, "deed": _MUSTER_ORDER}
    if (man, seat) in drills:
        return {**ops, "deed": _DRILL_ORDER, "dest": drills[man, seat]}
    if (man, seat) in sees:
        return {**ops, "deed": _SEE_ORDER, "dest": sees[man, seat][0], "about": sees[man, seat][1]}
    return ops


def _stocked(p: Person, referent: str, fx: "Fixtures") -> bool:
    """One man eats at no larder, so he may always rest himself. Otherwise: his newest claims about the place he stands name no food (every kind that feeds, of those he has news of, is at zero) -> not stocked. No news of food is no claim against it."""
    if referent == p.id and not p.is_cohort:
        return True
    here = containing_rung_of(p)
    news = {k: v for k, v in (_newest_stores(p, here, fx) if here is not None else {}).items() if k == fx.get("default_store_kind")}      # v19 TRADE: salt is reported too, and salt alone is not food
    return not news or any(v > 0 for v in news.values())


#: The verbs that answer a question put to a man (`rosters.yaml: occasion_answers`, `asked`). Read at import, as `OCCASION_NARROWS` is, so an arm that edits the row in play (`harness/arms.py::occasion_row`)
#: moves only what the occasion is worth, never whom the answer is offered to; a roster without the row names none.
_ANSWERS_ASKED = frozenset((OCCASION_ANSWERS.get(ASKED_SOURCE) or {}).get("answered_by", ()))

def _offer_to(p: Person, said) -> bool:
    """Is a paper saying `said` terms put to `p` that he answers yes or no? A peace is answered otherwise."""
    return _covenant_paper(said) and said.get(FORM_KEY) not in PEACE_FORMS and addressed_to(said, p.id)


def _no_offer(p: Person, referent: str, fx: "Fixtures") -> bool:
    """A paper of terms put to him is answered by his word or refused (`evade / defy`), never by tearing it up (v19 ASKED). His own ledger."""
    return not any(c.subject == referent and _offer_to(p, content_said(c)) for c in p.ledger)


OFFER_NEEDS = {"kin_wrong": _kin_wrong, "stocked": _stocked, "no_offer": _no_offer}
if set(OFFER_NEEDS_BY_VERB.values()) - set(OFFER_NEEDS):
    raise Unspecified(f"`rosters.yaml: offer_needs` names {sorted(set(OFFER_NEEDS_BY_VERB.values()) - set(OFFER_NEEDS))}, which no reader answers", "rosters.yaml -- offer_needs",
                      needs="a reader in `decision/options.py::OFFER_NEEDS`", law="OFFER/3 -- an offer is narrowed by a need the filter can read")


def opening_set(p: Person, v: View, q: Question, fx: "Fixtures") -> list[Candidate]:
    """§F1 -- computed from the verb table: the candidates `p` forms on `q`. `_opening_set`'s docstring is the account of every clause; the parameter
    list is `W-C`'s four and stays exact (`test_season_shape.py::test_w5_opening_set_has_no_roster_and_is_computed_from_the_table`)."""
    return _opening_set(p, v, q, fx, None)


def _opening_set(p: Person, v: View, q: Question, fx: "Fixtures", declined: Optional[list], ruled: Optional[list] = None) -> list[Candidate]:
    """§F1 -- COMPUTED FROM THE VERB TABLE. No `roster` parameter: that is `D2` entire.

    `questions_for()` produces `q`, so the set is computed from it:

        { Candidate(verb, subject, operands) :                   -- §F1's `why`: gone, `14`
            verb    in the verb table                            -- clause 1
          , eligibility(verb, p) holds                           -- clause 2
          , subject in referents(q)                              -- clause 3
          , requires(verb) not KNOWN-FALSE from p's OWN claims    -- clause 4
          , every operand requires(verb) names is DERIVABLE }     -- `W-C`, `H-94`

    ⚠ THE FIFTH LINE IS NOT A FIFTH CLAUSE OF §F1 AND MUST NOT BE READ AS ONE. Clauses 1-4
    are the design's; this is the instrument declining to MINT AN ACT WITH A HOLE. The
    difference matters because the two have opposite polarities: a clause of §F1 narrows what
    a person is willing to attempt, and this narrows what the person can COHERENTLY SAY. An
    act missing an operand is refused by the fold for the instrument's reason, and `W-B` will
    deposit that refusal as a belief -- so forming it would put a fabricated fact about a
    granary nobody named into every witness's ledger. `operands_for` traces every decline, so
    the count is measurable rather than inferred from a verb's absence.

    ⚠ `fx` IS THE FOURTH PARAMETER AND IT IS `budget`'s PRECEDENT, NOT A WIDENING. §F1 types
    this `opening_set(p, view, q)`. `Fixtures` is the PARAMS REGISTRY -- flat numbers, no
    entity, identical for every person in the season, assigned to `params` by #353 §22 -- and
    `Query.budget` already takes one for exactly this reason, with the argument written out
    there. Two of `transfer`'s operands (`kind`, `amount`) are values the design supplies NO
    number for, so they are fixtures with a register row and a sweep (`H-94`), and a person
    who cannot reach the registry cannot derive them. What §F1's signature is protecting is that no
    AUTHORED OPTION LIST reaches here (`D2`); a params registry is not one, and the AST proof
    still sees no `World`.

    ⚠ CLAUSE 4 IS THE EPISTEMIC DESIGN AND IS NOT "requires holds". §F1: the person filters on
    WHAT THEY BELIEVE, "so a person who *wrongly* believes the granary full still forms the
    Candidate, acts, and gets `transfer.refused` from the fold. That is T3 and L2 working; a
    filter on world truth would be `choose` reading the world." Jordan, 2026-09-02: *"our
    understanding of all other words and actions is subjective and singular."* So the test is
    KNOWN-FALSE — a claim the person holds that contradicts the requirement — and NOT
    "unproven". Absence of a belief is not a belief in the negative.

    `remit:` is evaluated person-side off the `hold` Tenure's granted acts, and `presence:` is
    the only eligibility kind that still declines unconditionally (`person_side_eligible`).

    B34.02 (`decision/sheet.py::offer`): `declined`, when a list is passed (the player's sheet's ranking, `choose.make_ranker`), is APPENDED `(verb, subject, unmet)` for each candidate the
    OWN-STATE decline below drops (`own_state_unmet`: the conjunct of the row's cell his own state answered). It is a display of the decline
    the person already makes: nothing is formed, dropped or ordered differently for it, and `None` (`opening_set`'s call) is the walk as it was."""
    TRACE.query("opening_set", "person")
    out: list[Candidate] = []
    tick, decay = fade_of(p)     # B09.01: his claims are read at his tick, faded (`state/ledgers.py::present_confidence`)
    weigh = ledger_weigh(p, fx, tick)
    fades = fx.get("grievance_fades")    # B51.08: a claim faded to confidence 0 contradicts nothing (`person_q.belief_contradicts`)
    # Own-ledger reads every row asks alike, computed at most once per call and only when a row
    # needs one: `ledger_names` for a `referent_named` row, `known_persons` for a fanned row's bags.
    named: Optional[frozenset] = None
    people: Optional[tuple] = None
    sought: Optional[frozenset] = None  # whom he looked for and never saw, that finding stale (OFFER/1), for the same rows
    shown_to: Optional[tuple] = None    # FORGERY: whom a forged paper could be handed to, read once
    told_of: dict = {}                  # what he would say about each entity, and to whom, by how the row says it: one ledger and one weighing, so every row that says it alike shares it
    fresh_to: dict = {}                 # `_told_first`'s reading of his ledger for each hearer
    thought: dict = {}                  # and how well they think of each person a paper or a lie could be about, read once (`feels`)

    def feels(x: str) -> float:
        if x not in thought:
            thought[x] = regard(p, x, fx)
        return thought[x]
    hearers: Optional[tuple] = None     # B11.08, B11.69: `present_persons`, for a row whose cell has a `with` conjunct (on `to`: the fan; on `subject`: the referent)
    records: Optional[list] = None
    held: Optional[frozenset] = None
    read: Optional[dict] = None         # `documents_known_as`, once per call, only if a sub-kind row is reached
    # v9 IN-26 (`H-156` option (a) as a switch, `Fixtures withheld_verbs`): A VERB HELD OUT OF FORMATION
    # forms no Candidate for anybody, before any other read -- so a withheld row costs the season nothing
    # and the hand-built fold, which never asks this, is untouched. A member the table lacks is refused,
    # not ignored: a misspelt hold would release the verb it meant to withhold.
    withheld = frozenset(fx.get("withheld_verbs") or ())
    if not withheld <= VERB_TABLE.keys():
        raise Forbidden(
            f"`Fixtures withheld_verbs` names {sorted(withheld - VERB_TABLE.keys())}, which the verb table "
            "lacks", "H-156", needs="`verb_table.yaml` verbs only",
            law="IN-26 -- a withheld verb is one the table forms; a name it lacks withholds nothing")
    gone = absent_persons(p.ledger, p.id) | believed_gone(p, fx)    # v17 OFFER/1: who his own newest claim says is not there; LIES: and whoever he believes dead
    # B21d.05: the duty decline's band, read and held to its floor once per call; what it derives from the actor alone is read at most once per
    # call and only when a row needs it (`duty`: whom his ledger names on his faction's seats; `lifted`: grievance per referent; `memo_duty`).
    band = betrayal_band(fx)
    duty: Optional[dict] = None
    lifted: dict = {}
    memo_duty: dict = {}
    fac_held = None          # v12 B26.08: `person_q.SeatHolders` over his ledger, built at the first own-faction decline
    # v16 B38.83 (`U5d_SE` edit 2; A-56, `04` §A.1 T-l; `Fixtures cohort_moves_on`): A COHORT FORMS ONLY THE HEAVY MOVES (`rosters.yaml: cohort_moves`) -- `Person.is_cohort`,
    # the one owner of the test, read at its second site: no type test, no person id, no field added. Off (the control) the cohort is offered the whole table.
    cohort_only = bool(fx.get("cohort_moves_on")) and p.is_cohort
    # v16 B51.10: STRICTLY UNDER the lowest body band's floor (the card reads "at or under"; revert: `<=`) [ASSUMPTION; medium; Jordan to correct]: `loop/matter.py` reads the same floor as
    # `body < floor` for the famine's thinning, `bands_below` counts floors strictly below, and `budget.py` puts a body AT the floor in the band; and a rioter put down lands exactly on
    # the floor (`_eff_riot`), so `<=` would bar a put-down rising from rising again.
    wounded_out = False
    floors_body = fx.get("band_floors")["body"]
    abed = bedridden(p, floors_body)                                     # WOUNDS: a named person near death keeps to their bed
    held_fast = in_custody(p.tenures)                                    # ARREST: a prisoner is offered `CUSTODY_VERBS` and nothing else
    arresters: Optional[frozenset] = None                                # ARREST: whom his ledger names on a seat that may arrest, read once, for a warrant
    unfit = confined(p, floors_body)                                     # ... and neither they nor a prisoner march, fight or duel
    if fx.get("body_band_offers"):
        floor = ((fx.get("band_floors") or {}).get("body") or {}).get("withdrawal_only")
        wounded_out = floor is not None and p.body < floor
    hearings = {(man, seat): paper for man, seat, paper in q.hearings} if q is not None else {}      # HEAR/2
    tried = frozenset(i for i, name in q.occasions if name == "tried") if q is not None else frozenset()      # ED-SC-0105 (`world_q.tried_before`)
    brought = frozenset(i for i, name in q.occasions if name == "suit" and i != p.id) if q is not None else frozenset()      # and the cases they brought to a court of this stretch (`suits_before`)
    errand_at: dict = {}                # v17 OFFER/4: (man, seat) -> the place his errand is for (`errand_at` stamps)
    case_at: dict = {}                  # v19 SENTENCE: man -> the seats that can hear a case about him (`case_at` stamps)
    worn: set = set()                   # v19 FIELDS: the places he knows a harbour was damaged (`mend_at` stamps)
    duties = {tuple(stamp.split(ERRAND_SEP)) for stamp, name in q.occasions if name == "duty_at"}      # ORDERS: (man, venue, seat)
    for stamp, name in sorted(q.occasions, key=lambda o: (o[1] == "errand_at" and tuple(o[0].split(ERRAND_SEP)) not in duties, o)):      # a sitting before a damaged harbour
        if name == "case_at":
            man, seat = stamp.split(ERRAND_SEP)
            case_at.setdefault(man, set()).add(seat)
        elif name == "errand_at":
            man, place, seat = stamp.split(ERRAND_SEP)
            errand_at.setdefault((man, seat), place)
        elif name == "mend_at":
            worn.add(stamp)
    musters = {tuple(stamp.split(ERRAND_SEP)) for stamp, name in q.occasions if name == "muster_at"}      # ORDERS: (commander, seat)
    holds = {(man, seat): town for man, town, seat in (stamp.split(ERRAND_SEP) for stamp, name in q.occasions if name == "hold_at")}
    drills = {(man, seat): town for man, town, seat in (stamp.split(ERRAND_SEP) for stamp, name in q.occasions if name == "drill_at")}
    sees = {(man, seat): (town, about) for man, town, about, seat in (stamp.split(ERRAND_SEP) for stamp, name in q.occasions if name == "see_at")}
    told_to = tuple(dict.fromkeys((x, who) for (_occasion, x), people in q.told_to for who in people))
    words = {(x, giver): found for x, giver, found, _order in q.words}      # GO AND SEE: whom he owes word of whom, and what he has found
    stand_in = is_stand_in(p.id)      # ED-FA-0126: the post's ordinary work and nothing else
    for verb, row in sorted(VERB_TABLE.items()):
        if verb in withheld or (cohort_only and verb not in COHORT_MOVES) or (stand_in and verb not in STAND_IN_MOVES):
            continue
        # v11 CR-27 (M9 taken (a), `rosters.yaml: lie_verbs`): A ROW THAT SAYS A FALSE VALUE IS FORMED ONLY WHILE
        # `Fixtures lie_offered` is True, and the gate is HERE, in formation, not in `loop/driver.py::
        # resolvable_verbs()`: a hand-built `lie` still folds, and the person simply does not offer it.
        if verb in LIE_VERBS and not fx.get("lie_offered"):
            continue
        if not person_side_eligible(p, row):
            continue
        # v16 B51.10 (R-12, R-27; `Fixtures body_band_offers`): AT OR UNDER THE LOWEST BODY BAND A PERSON IS NOT OFFERED A CONTEST HE WOULD START -- a row contested against its subject. His own `p.body`
        # against `band_floors.body.withdrawal_only` (`loop/matter.py`'s label); no World read. Off (the control) the whole table is offered.
        if (held_fast and verb not in CUSTODY_VERBS) or (wounded_out and row.contested_against_subject()) or (abed and (verb in JOURNEY_VERBS or verb in SICKBED_VERBS)) or (unfit and verb in BED_VERBS):
            continue
        # v9 PC-06 K-3 (`H-85`): A ROW WHOSE CELL ASKS THE ACTOR'S OWN STATE FORMS ONLY WHERE HIS OWN
        # STATE ADMITS IT -- `thread_read`'s Thread Sensitivity gate, read off the cell's stems
        # (`OWN_STATE_STEMS`), never off a verb name. Canon's verb-level statement is *TS >= 30
        # required* (`fieldwork_v30.md` §4.2; reference, not the mechanism). §2.2's *cannot attempt*
        # governs the attribute gates, and ED-FI-0009's retraction withdrew reading it as verb
        # availability; that a person below the gate does not FORM the act is THIS branch's reasoning
        # and its test -- so a person below it, or with no authored value, never forms the
        # Candidate, rather than forming it and being refused. The polarity is
        # NOT clause 4's (known-false declines, unknown forms): his sensitivity is not a belief about
        # the world he can be wrong about, the self-contest decline's reasoning below. The SAME cell,
        # asked of the same answerer the fold delegates to (`OwnStateReader`), so the two cannot
        # disagree; `build_typed_requires` refuses a cell mixing these stems with any other.
        # B10.59 (`02_CHAR_offer_what_can_be_done` edits 1-2): THE SAME READ, NOW FOR EVERY ROW WHOSE CELL ASKS ANY OWN-STATE STEM
        # (`held_by`, `dispute`, `individual` of the actor, beside the sensitivity pair), and asked BELOW, once the Candidate's
        # own operands are bound -- a cell over `subject` cannot be read before there is one. A cell of the sensitivity pair ONLY
        # (`thread_read`) keeps `is not True` (no authored value is UNKNOWN and declines); every other cell declines on `False`
        # alone, so a conjunct this reader cannot answer (UNKNOWN) still forms the Candidate, and clause 4 and the fold keep
        # theirs. Not a decline on a skill: there is no `capability` stem (A-11).
        own_stems = set(row.requires_typed.stems()) if row.requires_typed is not None else set()     # every stem the cell asks
        own_read = bool(OWN_STATE_STEMS & own_stems)
        own_only = own_read and own_stems <= SENSITIVITY_STEMS
        # A person's own lines (`Person.lines`) are not asked here but in `choose.make_ranker`, after scoring and before the sample, so the
        # struck candidate's score is known and the Scene can keep what was given up (`Scene.forgone`).
        # v9 IN-12 step 10 (`rosters.yaml: held_document_declines`): A VERB A PERSON DOES NOT FORM WHILE HE
        # HOLDS A DOCUMENT OF A NAMED KIND ABOUT HIMSELF -- `conceal` while he holds a cover (#453 §9.3's
        # person-side decline). His own Tenures and own ledger, no World (`holds_own_document`).
        held_kind = HELD_DOCUMENT_DECLINES.get(verb)
        if held_kind is not None and holds_own_document(p, held_kind, (tick, fx.get("challenge_answer_ticks"))):
            continue
        refs = row.referents_of(q)
        # v9 IN-12 step 7 (`rosters.yaml: terms_sourced`): A VERB THAT MAY FORM ON WHAT A HELD WRIT SAYS
        # forms, beside its own referents, on the `terms` of each writ this question carries as a held
        # `Record` (`writs_held`'s stamp) whose kind the roster names -- read off the person's OWN content
        # claim (`held_record_claims`, `record_sourced_operands`' `subject` key), so a covenant's addressee
        # forms `commit` on its Proposition once he holds it. The writ is the referent; a question that
        # carries none adds nothing, and `refs` is unchanged.
        terms_kinds = TERMS_SOURCED.get(verb)
        if terms_kinds:
            writs = q.referents_for(_HELD_WRIT_CLASS)
            if writs:
                if records is None:
                    records = held_record_claims(p, tick, decay)
                # v10 IN-12 step 5a: ONLY A DOCUMENT ADDRESSED TO HIM (`person_q.addressed_to`, the one
                # owner `writs_held` asks too) -- a petitioner holding his own petition is not who it
                # asks, and forms nothing on its `terms`. A writ reached here only through `writs_held`'s
                # addressee stamp, so for a dispensation this narrows nothing.
                said = (_content_answer(c, "subject") for c in records
                        if c.subject in writs and content_kind(c) in terms_kinds
                        and addressed_to(content_said(c), p.id)
                        and not (row.referent_class == "Proposition" and content_said(c).get(FORM_KEY) in RIGHT_PAPERS))      # ED-IN-0656: a right in a place asks nobody's word
                said = tuple(t for t in dict.fromkeys(said) if t is not None and t not in refs)
                if said and row.referent_class == "Proposition":      # FORGERY: a forged paper's `terms` name a person (`forged_key`): no word is given to a person
                    # v19 OFFICIALS: nor on anything the question classes as something else (a petition's matter is often a town)
                    spoken_for = frozenset((*known_persons(p.ledger, p.id), *(i for i, k in q.classes if k != row.referent_class)))      # its own name: `people` is the walk's ordered known persons
                    said = tuple(t for t in said if t != p.id and t not in spoken_for)
                refs = tuple(refs) + said
        # B10.72 (`rosters.yaml: held_edge_sourced`): A VERB THAT FORMS ALSO ON THE OBJECT OF A LIVE EDGE HE HOLDS -- `release` on a
        # `commit` of his own, which no question is about (the `need` question names the seat's holder). His own live Tenures, no
        # World; it ADDS the objects he holds and nothing else, so a person committed to nothing forms what he formed before.
        sourced_kind = HELD_EDGE_SOURCED.get(verb)
        if sourced_kind is not None:
            # NOT A FACTION MEMBERSHIP (a `commit` whose object is a faction, `fac_...`): releasing it is leaving the faction, and
            # at lap 0 every cast person did, so `holder_faction_of` read None and a march folded `field.unopposed` (B10.99's
            # bisect of test_in36_foreign and test_task_draw to B10.72). Release stays for a commit to a Proposition.
            mine = tuple(dict.fromkeys(t.object for t in p.tenures if t.kind == sourced_kind and t.live
                                       and t.object not in FACTION_BY_PROP))
            refs = tuple(refs) + tuple(o for o in mine if o not in refs)
        # B28.02 (S1-B §1; `rosters.yaml: delivery_sourced`): THE DELIVERY OCCASION -- A VERB NAMED THERE ALSO FORMS ON EACH RECORD HE HOLDS WHOSE CONTENT NAMES AN
        # ADDRESSEE OTHER THAN HIMSELF (`person_q.addressees_of`, read off his own content claim, `held_record_claims`), the Candidate's `to` that addressee and no other
        # (`delivered`, read at the fan below). His own Tenures and ledger, no World; it ADDS what he holds, `held_edge_sourced`'s shape, and a paper addressed to nobody
        # else adds nothing. R-WITH is the fan's: an addressee his own ledger places elsewhere is not offered (below). [ASSUMPTION; medium; Jordan to correct; revert: `values: []`.]
        delivered: dict = {}
        if verb in DELIVERY_SOURCED:
            if records is None:
                records = held_record_claims(p, tick, decay)
            for c in records:
                to_of = tuple(t for t in addressees_of(content_said(c)) if t != p.id)
                if to_of:
                    delivered[c.subject] = to_of
            if delivered:                   # `plain` is read only where a paper is held (`delivered` non-empty)
                plain = frozenset(refs)
                refs = tuple(refs) + tuple(r for r in delivered if r not in plain)
        # v19 HELD PAPERS (`rosters.yaml: paper_sourced`): AND ON A PAPER HE HOLDS THAT IS ABOUT A PERSON OR MATTER THIS QUESTION IS ABOUT -- to hand it over, or to tell of it.
        # The question's own referents and the matters on the docket, not its standing stamps (the seats and places he has heard of), which would make a paper on the matter of every question.
        borne: dict = {}
        if verb in PAPER_SOURCED:
            if records is None:
                records = held_record_claims(p, tick, decay)
            matters = frozenset(q.referents) | {i for i, cls in q.classes if cls == MATTER_CLASS}
            borne = {c.subject: dict(content_said(c)).get("terms") for c in records if content_kind(c) in PAPER_KINDS}
            borne = {rid: terms for rid, terms in borne.items() if terms in matters}
            refs = tuple(dict.fromkeys((*refs, *borne)))
        # B21b.08 (IN-30's occasion; `rosters.yaml: referent_classes` `Founder`): THE FOUNDING VERB ALSO FORMS ON HIMSELF WHERE HIS QUESTION STAMPS HIM A FOUNDER
        # (`world_q.creed_occasion`: he has left a faction and holds a seat or land), carrying the creed's mood and predicate (`FACTION_CREED`) -- the one
        # `utter` of himself he forms there is the creed's, not an empty one. His own id off the stamp; no World. REVERT: drop these lines.
        founding = verb == FOUNDING_VERB and p.id in q.referents_for(FOUNDER_CLASS)
        if founding and p.id not in refs:
            refs = tuple(refs) + (p.id,)
        # B23.17 (H-229 limit 1; `rosters.yaml: class_sourced`, `give: Held`): A VERB NAMED THERE ALSO FORMS ON EACH REFERENT HIS QUESTION STAMPS WITH ITS CLASS
        # (`Held`: `world_q.questions_for`'s rungs he holds), beside its plain referents -- `founding`'s shape, so the row stays unclassed and its Record half forms
        # exactly as before. Off the stamp, no World; whether he still holds it is the `held_by` reading below and the fold's.
        sourced_class = CLASS_SOURCED.get(verb)
        if sourced_class is not None:
            refs = tuple(refs) + tuple(r for r in q.referents_for(sourced_class) if r not in refs)
        # v12 B11.72 (`08_FI_07` §2 (a); `rosters.yaml: choice_sourced`'s `ledger_ranges`): A VERB WHOSE `site` IS CHOICE-SOURCED (`examine`) ALSO FORMS ON EACH ID HIS
        # OWN LEDGER PRESENTS AS A SITE (`person_q.ledger_range`) -- the place he has heard of, which is not what any question is about. His own claims and no
        # World; it ADDS referents and nothing else, `site` binds the referent as ever (`_derive_operand`), and whether the id is a Site and whether he
        # stands at it are the fold's `existence` and `present_at`. [ASSUMPTION; medium; Jordan to correct; revert: the question's subject.]
        for key in CHOICE_SOURCED.get(verb, ()):
            if key in LEDGER_RANGES:
                refs = tuple(refs) + tuple(r for r in ledger_range(p.ledger, key) if r not in refs)
        # B10-09 close one, D3 (`rosters.yaml: held_edge_declines`): A VERB A PERSON DOES NOT FORM ON AN OBJECT
        # HE ALREADY HOLDS A LIVE EDGE OF THE NAMED KIND ON -- `commit` on a Proposition he commits to
        # (`_eff_commit` always opens a fresh Tenure). After every widening above, so it covers each route
        # that carried the referent. His own live Tenures, no World. It NARROWS and widens nothing.
        edge_kind = HELD_EDGE_DECLINES.get(verb)
        if edge_kind is not None and (refs or verb == "commit"):
            on = {t.object for t in p.tenures if t.kind == edge_kind and t.live}
            # BONDS/4 (v17): ONE EXCEPTION -- `commit` on a war he has a peace on is how he answers it (`loop/effects_information.py::_eff_commit` closes his word and opens none),
            # so it is no repeat. A peace in his hand, or one sent him by letter, whose paper he never holds and which no writ puts on a question, so it is named here. His own
            # claims, no World.
            if verb == "commit":
                if records is None:
                    records = held_record_claims(p, tick, decay)
                posted = set(peace_letters(p))
                peace = posted | {_content_answer(c, "subject") for c in records
                                  if (content_said(c) or {}).get(FORM_KEY) in PEACE_FORMS and addressed_to(content_said(c), p.id)}
                # ANSWERED ALREADY (no live word of his left on it): not offered again -- the fold would refuse it. Still waging: offered, a lettered war added where no question carries it.
                # v19 WAR AND PEACE: a head answers for their power whether or not they ever swore to the war: open to them until they have said yes (`peace_answered`).
                open_to = (peace if any(t.kind == "hold" and t.live and t.object in HEAD_SEATS for t in p.tenures) else on) - peace_answered(p)
                refs = tuple(r for r in refs if r not in peace - open_to) + tuple(r for r in sorted(posted & open_to) if r not in refs)
                on -= peace | _asked_again(p, records + posted_claims(p))     # and a covenant put to him since he gave that word: an older word answers no later paper
            refs = tuple(r for r in refs if r not in on)
        # v9 IN-12 step 13 (`rosters.yaml: own_stance_declines`): A VERB A PERSON FORMS ONLY ON A REFERENT HE
        # HOLDS A ROW AGAINST -- `forgive` (#453 §9.4's person-side own-state decline). His own stance rows
        # (`person_q.held_against`, the reader the effect reads too), no World. It NARROWS the referents the
        # question carries and widens nothing (§F1 clause 3 stands).
        # B28.05 (S1-D §2): OR A WRONG HE HOLDS AGAINST IT (`person_q.holds_dispute`, the deed half of `grievance_against`, at his question's
        # fixtures), so the grudge `challenge` reads is one he can let go. `held_against` first: it is the cheaper read. Only a PERSON HE KNOWS
        # (`known_persons`, never himself): `opening_set` offers every referent a question carries, and a deed's doer is read off its claim's subject (H-192), so his own deed of his own
        # was a wrong he held against himself (a probe formed `forgive` on the Duke by the Duke) and a deed whose subject is a Record id formed one on the Record; a stance row never did.
        if verb in OWN_STANCE_DECLINES:
            known = frozenset(known_persons(p.ledger, p.id))
            refs = tuple(r for r in refs if held_against(p, r) or holds_kept(p, r) or holds_mark(p, r) or (r in known and holds_dispute(
                p, r, fx.get("scar_weight_shift"), fx.get("sworn_bond"), fx.get("scar_hold"),
                fx.get("scar_primary_mass"), fx.get("kin_bond"), grievance_fade(fx, fade_of(p)[0]))))     # B51.08: faded, as the fold reads it
        # A COVENANT IS NO ORDER: a row that answers a writ (its cell asks `awaiting`: `rosters.yaml: writ_answers`, `comply`, `evade / defy` and `construe`) does not form on a paper whose form a covenant makes. He answers that by his word.
        # v19 DECLINE (D5: *"they accept, refuse or take it away to think about"*): BUT A NO (`REFUSING_ANSWERS`) forms on one put to him, in his hand or read by post. Its answer goes back to the maker as any writ's does.
        if refs and "awaiting" in own_stems:
            if records is None:
                records = held_record_claims(p, tick, decay)
            no = verb in REFUSING_ANSWERS
            papers = {c.subject for c in (records if no else (*records, *posted_claims(p))) if _covenant_paper(content_said(c)) and not (no and _offer_to(p, content_said(c)))}
            refs = tuple(r for r in refs if r not in papers)
        # v17 OFFER/3 (`rosters.yaml: offer_needs`): A VERB OFFERED ONLY TO SOMEONE WHO HAS SOMETHING -- the need is data, its test a function of his own claims and ties.
        need = OFFER_NEEDS_BY_VERB.get(verb)
        if need is not None and refs:
            refs = tuple(r for r in refs if OFFER_NEEDS[need](p, r, fx))
        # v12 B26.08 (`rosters.yaml: own_faction_declines`): A VERB A PERSON FORMS ONLY ON A REFERENT HIS OWN CLAIMS GIVE ONE FACTION -- `survey`
        # (`person_q.faction_named`, no World). It NARROWS the referents and widens nothing; whether the world agrees stays the fold's.
        if verb in OWN_FACTION_DECLINES:
            if fac_held is None:
                fac_held = SeatHolders(p.ledger)      # once per call, filled per seat on first read, shared by every referent
            refs = tuple(r for r in refs if faction_named(p.ledger, r, fac_held) is not None or house_of(p, r) is not None)
        # v12 B21d.05 (CR-88 (1)): THE DUTY DECLINE is of this decline's shape and is read in the subject loop below, per referent and per seat, after
        # every widening (B29.01's heard warrant adds referents below) and where the seat the act goes through is known.
        # v11 CR-87 (`rosters.yaml: violence_contexts`, ED-IN-0337): A VERB A PERSON FORMS ONLY ON A SUBJECT HE
        # HOLDS A CONTEXT OF VIOLENCE AGAINST -- `fight` (war, crime, duel, defence; `violence_context_of`). His
        # own Tenures, ledger and the question he answers, no World. It NARROWS and widens nothing.
        contexts = VIOLENCE_CONTEXTS.get(verb)
        if contexts and refs:
            if records is None:
                records = held_record_claims(p, tick, decay)
            memo: dict = {"fade": (tick, decay), "fx": fx}   # what a reader derives from the actor alone, once per call, not once per referent (`fade`: his claims' reading, B29.02; `fx`: the params registry `enmity` reads, B37.13)
            # B15.08 (PHY_A A3): THE CONTEXT THAT ADMITTED A REFERENT RIDES ITS CANDIDATE (`CONTEXT_KEY`), the first of the line that holds
            # (`violence_context_of`, the one reader), for `combat_input` to read the fight's terms by (`rosters.yaml: context_terms`).
            context_of = {r: violence_context_of(p, q, r, contexts, records, memo) for r in refs}
            refs = tuple(r for r in refs if context_of[r] is not None)
        # v9 IN-26 (`A-13`): A VERB A PERSON FORMS ONLY ON A REFERENT HE HIMSELF HOLDS (`destroy_record`, `give`, `carry`,
        # `found`, `build`) is declined BELOW, with the rest of what he reads off himself: its cell's `held_by` conjunct is
        # asked of `OwnStateReader` (B10.59), which reads his own live `hold` Tenures. B10.61 deleted the roster that did
        # it here (`own_hold_declines`): the two readings gave the same candidate set on every person, seeds 0-2.
        # v10 IN-61 (`rosters.yaml: own_title_declines`, RS-27): A VERB A PERSON FORMS ONLY ON A SEAT WHOSE
        # `successions` TITLE HE HIMSELF HOLDS -- `succeed`, the person-side reading of the claim's title
        # conjunct (`state/gate.py::may_claim`). His own live `hold` objects against the roster (the law,
        # not world state), no World. It NARROWS and widens nothing; the claim itself is the fold's.
        # v14 B49.02 (`EV c_succ.md` L3): AND ONLY A SEAT HIS OWN LEDGER NAMES VACANT (`person_q.vacant_named`: he has heard it empty), so a man holding the title forms
        # no claim on a throne he believes held; a seat he has heard nothing of is not named vacant. The fold still decides the claim (`may_claim`'s vacancy is the store's).
        if verb in OWN_TITLE_DECLINES:
            if held is None:
                held = _held_objects(p)
            # v19 SUCCESSION: OR A SEAT HIS QUESTION CARRIES AS `heir` (`world_q.heirs_named`: a house's officer, or a dead holder's kin, who has heard it empty).
            heir = {i for i, name in q.occasions if name == "heir"}
            refs = tuple(r for r in refs if r in heir or (any(t in held for t in SUCCESSIONS.get(r, ())) and vacant_named(p.ledger, r)))   # B21.16: any listed title
            # v19 (CRT-002): AND A DEAD PERSON'S LANDS AND PAPERS HE MAY TAKE (`world_q.estates_named`, the occasion `estate`), which no `Office` referent carries.
            refs += tuple(i for i, name in q.occasions if name == "estate" and i not in refs)
        # v14 B49.02 (`rosters.yaml: occasion_answers`' `narrows: true`): A VERB WHOSE EVERY ANSWERING ROW NARROWS FORMS ONLY ON AN ID HIS QUESTION CARRIES UNDER ONE OF THOSE
        # OCCASIONS' NAMES (`Question.occasions`) -- `confer` only on a seat he believes vacant and his seat may fill, not on every seat he was told of. The roster names the
        # verb, never this line. His question and no World; it NARROWS and widens nothing. [ASSUMPTION; medium; Jordan to correct; revert: drop the key.]
        named_for = OCCASION_NARROWS.get(verb)
        # (Jordan, 2026-12-24; `cohorts_only: true`) AND FOR THE COMMON PEOPLE ALONE: a cohort forms `migrate` only on a question that names their need (`uprooted`).
        needed = OCCASION_COHORT_NARROWS.get(verb) if p.is_cohort else None
        if needed is not None and not any(name in needed for _, name in q.occasions):
            refs = ()
        if named_for is not None and refs:
            on = {i for i, name in q.occasions if name in named_for}
            refs = tuple(r for r in refs if r in on)
        # VB-A commit A1 (B21.07, `rosters.yaml: own_edge_declines`): A VERB A PERSON FORMS ONLY ON A REFERENT HE IS TIED TO BY A
        # LIVE EDGE OF A KIND THE ROW'S OWN `domain:` NAMES -- `release`, which the fold refuses on any referent he owns no
        # releasable edge toward (a person releasing the King, a cohort the settlement it lives in): no scene is spent on a refusal
        # of the row's conjunct he could have known. His own live Tenures, no World. It NARROWS and widens nothing; the
        # predicate is unchanged and stays the fold's check. (After every widening above, `held_edge_sourced`'s too.)
        kinds = OWN_EDGE_DECLINES.get(verb)
        if kinds is not None and refs:
            live = [t for t in p.tenures if t.kind in kinds and t.live]
            tied = {t.object for t in live}
            refs = tuple(r for r in refs if r in tied)
            # VRES §4 edit 1 (A-37; the formation half, the fold's being `loop/predicates.py::_req_release`): A PARTY DOES NOT RELEASE
            # AN EDGE A BENCH IMPOSED, so a referent he holds a claim of a determination on, naming his own edge to it, is dropped.
            # The claim is the generic Event claim (`loop/witness.py`): `subject` the disposal edge's id, `predicate` the Event kind
            # (`DISPOSAL_EVENTS`), `value` True -- it names the judge and the edge and never the party, whose own `tenures` say the
            # edge is his. `decision/` never reads the log (`04` §B.9: `state/acts` is resolver-side): his own ledger and Tenures only.
            # B27.03: THE CLAIM NOW NAMES THE CONVICTED AND THE SEAT (`epistemic._public_edge_ends` reads an imposed edge as its two ends), NOT THE EDGE'S OWN ID, so the
            # party is read off the claim that names HIM, and which edge is the bench's off his own Tenure (`Tenure.imposed`), so an oath he swore to the same seat is not dropped.
            if refs:
                found = {c.subject for c in p.ledger if c.predicate in _DISPOSAL_KINDS}
                imposed = {t.object for t in live if t.id in found or (t.imposed and p.id in found)}
                refs = tuple(r for r in refs if r not in imposed)
        # B11 lane A (`data/verbs.py::RECORD_SUBKINDS_BY_VERB`): A `Record` ROW WHOSE CELL ASKS A SUB-KIND forms only
        # on a Record his own content claims say is of that kind (`documents_known_as`) -- `accept` on a challenge,
        # `comply` on a dispensation. The kind is read off the row's own cell, never a verb name; a document is known
        # by what it says, so one he holds no reading of is no challenge to him (the addressee of a challenge made
        # before him reads it, `loop/witness.py`'s content deposit). It NARROWS and widens
        # nothing; the fold's `existence` conjunct stays for a hand-built act. [ASSUMPTION; medium; Jordan to
        # correct; revert: empty `RECORD_SUBKINDS_BY_VERB`.]
        # A HOLDING row (`RECORD_SUBKINDS_HELD`: `carry`, `found`, `build`, held by the person, whose own `held_by` reading is `OwnStateReader`'s) keeps
        # a document he holds no reading of -- unknown forms, clause 4's polarity -- and declines one his reading says is
        # of another kind.
        kinds_asked = RECORD_SUBKINDS_BY_VERB.get(verb)
        if kinds_asked and refs:
            if read is None:
                read = documents_known_as(p)
            if verb in RECORD_SUBKINDS_HELD:
                refs = tuple(r for r in refs if r not in read or read[r] & kinds_asked)
            else:
                refs = tuple(r for r in refs if read.get(r, frozenset()) & kinds_asked)
        # B12c.19 (`14_VERBS_MATERIAL_C` §3 (b), `rosters.yaml: works_verbs`; [ASSUMPTION; medium; Jordan to correct; revert: drop this block, and the row forms on any held Record again]): A ROW NAMED THERE FORMS ONLY ON
        # AN UNMADE WORKS HE HOLDS (`Question.works`, `world_q.works_unmade`'s stamp: the id is carried with its plan) WHOSE PLAN IS A MEMBER OF THE ROSTER THE ROW MAPS TO -- `found` a Rung kind, `build` a Site kind: the
        # person-side reading of `_eff_found`'s and `_eff_build`'s first decline, so a petition, a text, a cover, a sheet, a works already made and a works of the other verb's family are no referent of either.
        # THE PLAN IS HIS OWN READING OF THE WORKS WHERE HE HOLDS ONE (his newest `content:<kind>` claim on it, `works_plan_read`), else the stamp's -- an authored works is minted with no Event and so no claim.
        family = WORKS_VERBS.get(verb)
        if family is not None and refs:
            stamped = dict(q.works)
            refs = tuple(r for r in refs if r in stamped and (works_plan_read(p, r, kinds_asked or frozenset(), tick, decay) or stamped[r]) in family)
        # v9 IN-12 step 9 (`rosters.yaml: vocation_sourced`): A VERB THAT CARRIES A VOCATION forms one
        # Candidate per vocation in the RANGE -- `verb_capability`'s values (`data/verbs.py::VOCATIONS`,
        # #453 K-20) -- the key riding on the roster's operand -- THAT THE ACTOR HAS SOME RANK IN, and below, on no pupil
        # they believe has as much, or as much as lessons teach. ⚠ THE ONE EXCEPTION TO *capability gates nothing* (#353 §9.2, probe P11; ED-FA-0168):
        # people know what they can do, and nobody offers to teach what they do not know. It is knowledge of oneself and no
        # test of skill: whether the lesson lands is still the draw's (B22.13). A row the roster does not name is untouched.
        voc_operand = VOCATION_SOURCED.get(verb)
        vocations = ()
        if voc_operand is not None:
            vocations = tuple(sorted(k for k in VOCATIONS if ((p.capability or {}).get(k) or 0) > 0))
            if not vocations:
                continue
        # v9 IN-12 step 6 (`rosters.yaml: warrant_sourced`): A VERB WHOSE SUBJECT COMES FROM A WARRANT
        # forms only on a referent a HELD record of the warrant kind names -- IN-10's held-Record
        # channel (`held_record_claims`, answered through `record_sourced_operands`' `subject` key),
        # the person's own Tenures and own ledger and no World. It NARROWS the referents the question
        # carries and narrows (§F1 clause 3 stands; B29.01 adds, below, the persons a warrant addressed to him names, for `arrest` only), so `seize` is never formed for a seat that
        # holds no warrant naming what it was asked about.
        # v12 B26.11 (`14_VERBS_MATERIAL_D` §6 [ASSUMPTION; medium; Jordan to correct; revert: drop the `referent_class` test]): A ROW THAT DECLARES A CLASS TAKES ITS WARRANT
        # FROM THE STAMP, NOT FROM HERE -- `seize` forms on `Warranted` (`world_q.papers_warranted`: the papers a held warrant reaches), so the stamp is the narrowing, and the
        # heard-persons widening below never puts a man under it. `arrest` declares no class and keeps both.
        warrant_kind = WARRANT_SOURCED.get(verb) if not row.referent_class else None
        warranted = None
        if warrant_kind is not None:
            if records is None:
                records = held_record_claims(p, tick, decay)
            warranted = {_content_answer(c, "subject") for c in records
                         if content_kind(c) == warrant_kind and is_warrant(warrant_kind, content_said(c))}
            # B29.01 (`14_VERBS_PHYSICAL_A` A1 [ASSUMPTION; medium; Jordan to correct; revert: drop this block, and `warranted` is
            # the held set alone]): AND THE PERSONS A WARRANT ADDRESSED TO HIM NAMES, which his own ledger reads (`addressed_terms`: a
            # document he saw made or was told of, the maker's hand keeping it) AND the question carries as `Person`
            # (`world_q.warrants_heard`, stamped once on his head question, the occasion). Both: the stamp alone is every person a question
            # names, the ledger alone is every question he answers. They are ADDED to `refs`, since no question he answers is about the
            # man an order named; and only for a row whose subject is the one it is done to (`subject_is_opponent`), so `seize` forms
            # on no man. It widens only by what the ledger and the stamp both say.
            carried = q.referents_for("Person")
            if carried and subject_is_opponent(row):
                heard = tuple(t for t in dict.fromkeys(addressed_terms(p, warrant_kind, tick, decay)) if t in carried)
                warranted.update(heard)
                refs = tuple(refs) + tuple(t for t in heard if t not in refs)
        if not refs:        # B29.01: after the heard persons are added, so a question with no plain referent (the synthetic `need` head) still forms `arrest`
            continue
        # `19`: the seat(s) this row's act would exercise -- the untraced walk `pack_scenes` names
        # `Act.via` by (`seat_of`) -- for the belief test's `basis` conjunct below.
        # `H-134`: WHERE THE ADMITTING `remit:` ALTERNATIVE IS GRANTED BY SEVERAL OF THE PERSON'S
        # SEATS, EACH IS A SEAT THE ACT CAN BE EXERCISED THROUGH, and the Candidate is formed once
        # per seat (below) -- the fold's gate asks the one seat the act names. No seat is picked FOR
        # the person: the seat-Candidates score and draw alike (`choose.py` keys both on
        # `(verb, subject)`), so Tenure order still orders them in the ranking. One seat (or none)
        # leaves `seats` a single value that is `exercised_seat` exactly, and nothing below differs.
        seats = exercisable_seats(p, row)
        # `T4`: only a NAMED own-ledger conjunct carries `said` (`tell`'s `holds`, and since IN-10
        # `issue`'s `terms`, which nothing reads `said` off -- the row's note); `survey` and
        # `reconstruct` share the form unnamed and carry nothing (telling workplan, "From Batch 1").
        ledger_of = row.requires_typed.named_own_ledger_operands() if row.requires_typed else ()
        utters = mints_what_it_says(row)     # B25.06: a row that mints what it says carries a mood (below)
        refusers = turned_down(p, row.emits_by_degree.get(DEGREE_LABEL[Degree.FAILURE], ())) if verb in OFFERED_ONCE and row.counterparty else ()
        # v17 OFFER/2: A ROW WHOSE CONJUNCT IS NAMED `charge` (`open_case`) CHARGES A WRONG: what he holds behind his dispute with the man, not the newest claim about him.
        charges = CHARGE_CONJUNCT in (getattr(row.requires_typed, "names", ()) or ())
        # v19 SENTENCE: NOR A CASE NO COURT OF HIS WOULD SENTENCE -- the offences every seat he would file through has no sentence for (a Church seat and a false identity).
        unsentenced = {s: untried(AUTHORITY_BY_FACTION.get(org_faction("seat", s))) for s in seats} if charges else {}
        hopeless = frozenset.intersection(*unsentenced.values()) if unsentenced else frozenset()
        bench_stems = row.requires_typed.stems() if row.requires_typed else ()
        asks = KIND_VERB.get(ASKED_KIND) == verb     # B25.14: the row whose band asks (`ASKED_KIND`, read off the table's derived map) carries its topic (below)
        opposes_subject = subject_is_opponent(row)
        cites_of = verb in FILING_VERBS and CITES_KEY in CHOICE_SOURCED.get(verb, ())      # B24.27: a filing verb whose choice line names `cites` forms a citing variant
        lie_gains: dict = {}              # LIES: (entity, hearer) -> {false word: (what it gains, against whom)}
        said_of_entity = {} if charges or verb in LIE_VERBS else told_of      # entity -> `said_of`; a row that charges reads the wrongs behind it, and one that lies what serves it, and no row's else
        held_of_entity: dict = {}           # entity -> `held_cites` (the claims he could cite about it, read once for every seat and conclusion that forms on it)
        concluded = None                    # B11.73: `conclusion_cites` of his own ledger, read once per call for a row that reports a conclusion
        # IN-10 (a) (H-203): a row declaring `referent_named` forms only on a classed referent the
        # person's OWN LEDGER names (`person_q.ledger_names`: a deposit, or a held document's
        # `terms`) -- `oblige` on a seat he was told of, never on a vacancy a world read stamped.
        # Own state, no World; computed once per call, only if such a row has a referent.
        if row.referent_named and named is None:
            named = ledger_names(p.ledger)
        told = named if row.referent_named else None
        # IN-53 (H-207, DECISION 2026-10-13 D1): THE CLASS IS A PARTITION. A row declaring a
        # `referent_class:` iterates only the referents the question carries as that class; a row
        # declaring none iterates the plain `referents`, exactly as before (`VerbRow.referents_of`,
        # `Question.referents_for`) -- no World, no id test, no verb name, because this function
        # cannot ask what kind of thing an id is (L2).
        # v12 B11.69 (`14_VERBS_SOCIAL1_A` edit 3): A ROW WHOSE CELL ASKS ITS `subject` TO BE WITH THE ACTOR (`tend`, `train`, `fight`, `capture`,
        # `challenge`) forms only on a referent his OWN ledger places with him -- `present_persons`' reading, the one reader of believed co-location
        # (`known`, the control, is every person he knows, so it drops none of them; v17 OFFER/1's `gone` below is a second test, under either arm). Read off the cell (`VerbRow.with_operands`), never a verb name; the
        # fold's `with` stays world-only, so a man who is wrong is still refused there. TWO KEPT: a person stands with himself, and a referent he
        # does not know at all -- no belief places him elsewhere, and clause 4's polarity is that only a belief declines (`to` is fanned over known persons alone).
        with_subject = "subject" in row.with_operands()
        # ED-FA-0059: a row that answers a writ carries the seat that sent it (`Question.issuers`); v19 REGARD: and a row that gives its word, or refuses an offer, the maker of the offer.
        sent = dict(q.issuers) if q is not None and q.issuers and (verb in PLEDGE_SOURCED or row.requires_typed is not None and "awaiting" in row.requires_typed.stems()) else {}
        # v19 OFFERS: NO PLEDGE TO HIS OWN POST -- a row that refuses it (`own_seat`) is not formed on a seat he holds himself
        own_posts = frozenset(t.object for t in p.tenures if t.kind == "hold" and t.live) if "own_seat" in row.refusals_by_clause else frozenset()
        for subject in refs:
            if verb == "commit" and is_tie(subject) and p.id not in subject.split(":") and not any((said := content_said(c)) is not None and said.get("terms") == subject and addressed_to(said, p.id) for c in p.ledger):      # ED-FA-0144: nobody gives their word to a homage or an accord between two others; one drawn up for a house (ED-SE-0127) names no person, and whoever its letter is addressed to may
                continue
            if (f"{verb}{ERRAND_SEP}{subject}", "no_leave") in q.occasions:      # ED-FA-0144: they were refused it for want of Parliament's leave, and have none yet
                continue
            if subject in own_posts:
                if ruled is not None:
                    ruled.append((verb, subject, "own_seat"))
                continue
            # v17 OFFER/1: AN ACT ASKING ITS SUBJECT TO BE WITH THE ACTOR IS NOT FORMED ON A MAN HE HAS FOUND ABSENT since he last travelled, known to him or only heard of.
            if with_subject and subject != p.id and subject in gone:
                continue
            if told is not None and subject not in told:
                continue
            if warranted is not None and subject not in warranted:
                if ruled is not None:
                    ruled.append((verb, subject, "warrant"))
                continue
            if with_subject and subject != p.id:
                if hearers is None:
                    hearers = present_persons(p.ledger, p.id)
                if people is None:
                    people = known_persons(p.ledger, p.id)
                if subject in people and subject not in hearers and not (verb in _ASKED_FOR and (subject, "sent") in q.occasions) and not (q is not None and any(spoken and subject in whom for _q, whom, spoken in q.flock)):
                    # OFFER/1: SAVE ONE HE LOOKED FOR BEFORE HE TRAVELLED AND HAS NEVER SEEN. The refusal taught him that they exist, so they would count as known and unseen and never be sought
                    # again; he may try once where he now is (a finding still fresh is `gone`, above).
                    if sought is None:
                        # his own eyes: being told where a man was is not having seen him. And nobody he has heard is dead
                        sought = frozenset(x for x in _absent_since(p.ledger, None, {}).difference(_sightings(p.ledger, None)) if not heard_dead(p, x, (float("-inf"), 0), fx))
                    if subject not in sought:
                        continue
            # ⚠⚠ A CONTEST NEEDS TWO CLAIMANTS, AND A PERSON IS NOT THEIR OWN ADVERSARY.
            # `move`'s `contain_path` cell keeps the same shape of rule -- *"a node is not a path
            # to itself"* -- as the reader's own, and this is that rule one seam over. It reads
            # the ROW'S OWN COLUMN (`contests:`), never a verb name, so it holds for whatever
            # else declares a prize later. `opening_set` offers every person THEMSELVES as a
            # referent for every verb, so without this a person attacks himself.
            #
            # ⚠ WHY IT DECLINES HERE RATHER THAN REFUSING IN THE FOLD, which is the opposite of
            # the choice clause 4 makes: clause 4 is EPISTEMIC -- a person who wrongly believes
            # the granary full SHOULD form the Candidate and learn otherwise -- and being alone
            # in a room is not a belief anyone can be wrong about. There is no world-read here
            # and no `World`: `p.id` against a referent the person already holds.
            # ⚠ ONLY WHERE THE ROW'S SECOND SIDE IS ITS SUBJECT (telling workplan `T4`, Decision 3;
            # CR-16: no `counterparty:`, or `counterparty: subject`). A row that names its second
            # side on another operand contests against THAT (`tell`'s `to`),
            # so its `subject` is a topic and a person may tell somebody about themselves; the
            # counterparty rule below still declines the person as their own second side.
            # CP-T05-02 (iii): ...EXCEPT A ROW DECLARING `subject_may_be_self` (`speak`: a person may answer for himself; the
            # fold admits it only for a docketed party). The column is the row's own, never a verb name.
            if opposes_subject and subject == p.id and not row.subject_may_be_self:
                continue
            # v12 B21d.05 (CR-88 (1), ED-IN-0335; `proposals/v12_B21d_duty_of_office.md` §2): THE DUTY DECLINE. A person holding a seat of faction F
            # forms no opponent-rule verb (`subject_is_opponent`, the row's own columns: no roster, no verb named) on a man his OWN ledger names holding
            # a seat of F (`person_q.officers_named`), unless his grievance against him exceeds `Fixtures betrayal_band` (`_betrays`). A bound referent
            # keeps only the seats that exempt the act -- a seat of F that outranks him, down its chain (`_duty_exempt`); none, and the candidate is
            # declined and shown with its reason (B34.02's shape). An act done as himself (`seats` empty) is never exempt. His own Tenures and ledger,
            # no World; it NARROWS and widens nothing. `band` None (the control) reads nothing.
            # B22.13 close: NOT AN ACT HIS LIKING PULLS TOWARD (the row's own `regard_sign` 1): a row contested against its subject that
            # authors `+1` (`train`: the subject is the one taught) is done FOR the officer, not against him.
            duty_seats, relied = seats, False
            if band is not None and opposes_subject and row.regard_sign != 1:
                if duty is None:
                    duty = officers_named(p, office_factions(p))
                binds = duty.get(subject)
                bar = band
                if binds and (head := fx.get("betrayal_band_head")) is not None and any(subject in holders_named(p.ledger, HEAD_SEAT[f]) for f in binds if f in HEAD_SEAT):
                    bar = max(band, head)
                if binds and not (verb in FILING_VERBS and subject in brought) and not (verb in _ASKED_FOR and (subject, "sent") in q.occasions) and not _betrays(p, subject, fx, bar, lifted):      # ED-SC-0105: whoever brought the case may speak for it, at that sitting; GO AND SEE: and whoever was sent to ask an officer may ask them
                    if row.referent_class == PARTY_CLASS and subject in tried:      # ED-SC-0105: judging a case brought before them is the office's own duty, through a seat that may hear it
                        duty_seats, relied = tuple(st for st in seats if (subject, st) in hearings), True
                    else:
                        duty_seats = tuple(st for st in seats if _duty_exempt(p, verb, subject, st, binds, memo_duty))
                    if not duty_seats:
                        if declined is not None:
                            declined.append((verb, subject, DUTY_UNMET))
                        continue
            # v16 S-R04.c2.02 ([ASSUMPTION; Jordan to correct; revert: drop this block]): A ROW ADMITTED BY THE REVOKING REMIT (`remit:revoke`, the grant whose basis
            # is the seat's own `revocation:`, `state/gate.py::may_revoke`) FORMS ONLY THROUGH A SEAT THE SUBJECT'S RULE REACHES, read off his own state and the static
            # rows (`SEAT_ROW_BY_ID`): the subject declares a basis, he does not hold it and has not heard it empty (`vacant_named`), and through `st` -- for the two
            # rung-above bases, `st` outranks it (`seat_rank`) with no seat of his own strictly between (`commanded_read`'s B43.04 reading) and, for the same-faction
            # basis, shares its faction (`org_faction`); for `same_rung_same_faction`, another seat on its rung and faction; for `joint_concurrence`, a concurring body;
            # for `head_of_the_house`, the head seat of its faction.
            # The formation half of `REVOCATION_RULES`, never widening it: rank is not containment and holdings are not read, so the fold still refuses what this
            # over-includes. An unrostered (founded) subject is not narrowed. No World; it NARROWS and widens nothing.
            if "remit:revoke" in row.eligibility:
                if thought_to_hold(p, subject) is None:      # ED-FA-0141: a dismissal is of a person: nobody is dismissed by one who has not heard who they are
                    continue
                o_row, mine = SEAT_ROW_BY_ID.get(subject), _held_objects(p)
                basis, lo = (o_row or {}).get("revocation"), seat_rank(subject)

                def _reaches(st):
                    s_row = SEAT_ROW_BY_ID.get(st) or {}
                    if basis not in _NARROWED_REVOCATION_BASES:       # a basis this block does not read narrows nothing: no fall-through to another's reading
                        return True
                    if basis == "joint_concurrence":
                        return s_row.get("body") in CONCURRING_BODIES
                    if basis == "head_of_the_house":
                        return st == HEAD_SEAT.get(org_faction("seat", subject))
                    if basis == "same_rung_same_faction":
                        return st != subject and s_row.get("rung") == o_row.get("rung") and org_faction("seat", st) == org_faction("seat", subject)
                    hi = seat_rank(st)
                    return (hi > lo and not any(lo < seat_rank(o) < hi for o in mine if o != st)
                            and (basis != "rung_above_same_faction" or org_faction("seat", st) == org_faction("seat", subject)))
                if o_row is not None:
                    if basis is None or subject in mine or vacant_named(p.ledger, subject):
                        continue
                    duty_seats = tuple(st for st in duty_seats if st is not None and _reaches(st))
                    if not duty_seats:
                        continue
            # ⚠ OPERANDS BEFORE THE BELIEF TEST, AND THE ORDER IS THE POINT. Clause 4 asks
            # whether the requirement is known-false ABOUT THIS BINDING, so the binding has to
            # exist first -- asking it of an unbound cell is what made the person read a
            # different granary from the fold.
            # `T4`: ONE CANDIDATE PER BAG -- one bag for every row but one whose `to` is a KNOWN
            # PERSON (`operand_bags`), which forms one per person the teller knows.
            # `H-134`: seat-major, each seat's own bags (`from` is that seat's rung). One seat: the
            # one pass `operand_bags` made before.
            # IN-10: and the Records the person holds, whose addressees a fanned row's bags add.
            # v12 B11.08 (`08_FI_02` edit 5): A ROW WHOSE CELL CARRIES A `with` CONJUNCT ON `to` (`tell`, `lie`, `give`, `argue`, `accept`) OFFERS
            # ITS ACT TO THE PERSONS `present_persons` names (seen since his own last move); every other fanned
            # row ranges over everybody he knows.
            # v19 COURT: A RULING IS OFFERED ONLY THROUGH A SEAT THAT MAY HEAR THE MATTER (`q.hearings`, `world_q.hearings_before`): a lord's other seat is refused at the door.
            if hearings and BENCH_STEM in bench_stems:
                duty_seats = tuple(st for st in duty_seats if (subject, st) in hearings)
                if not duty_seats:
                    continue
            if charges and subject in case_at:      # v19 SENTENCE: through a seat that can hear him, of several
                duty_seats = tuple(st for st in duty_seats if st in case_at[subject])
                if not duty_seats:
                    continue
            fanned = None
            if row.known_person_operands():
                if _hears_by_presence(row):
                    if hearers is None:
                        hearers = present_persons(p.ledger, p.id)
                    fanned = hearers
                else:
                    if people is None:
                        people = known_persons(p.ledger, p.id)
                    fanned = people
                if records is None:
                    records = held_record_claims(p, tick, decay)
            # B28.02 (`delivery_sourced`, above): A HELD PAPER IS TENDERED TO ITS ADDRESSEE -- added to the fan where the question carries it too, and the fan's whole
            # range where only the occasion carried it, so it forms one Candidate per addressee and no gift of it to anybody else. R-WITH (`with_subject`'s reading,
            # one operand over): an addressee he knows and his own ledger does not place with him costs no scene; one he does not know at all is kept.
            to_of = delivered.get(subject, ())
            if to_of:
                if hearers is None:
                    hearers = present_persons(p.ledger, p.id)
                if people is None:
                    people = known_persons(p.ledger, p.id)
                to_of = tuple(t for t in to_of if t not in gone and (t not in people or t in hearers))
                if not to_of and subject not in plain:
                    continue
                fanned = tuple(dict.fromkeys(tuple(fanned or ()) + to_of)) if subject in plain else to_of
            if fanned is not None:      # v19 HOLY PLACES, PARISH: at his pulpit the crowds, and for a tithe the lords, are whom he may address
                if verb in WRITTEN_TELLINGS and told_to:      # LETTERS: whoever the matter is to be told to (`Question.told_to`), by letter where they are not here
                    fanned = tuple(dict.fromkeys((*fanned, *(who for x, who in told_to if x == subject and who != p.id))))
                for asked, whom, spoken in q.flock:
                    if subject == asked and spoken == _hears_by_presence(row):
                        fanned = tuple(dict.fromkeys((*fanned, *whom))) if spoken else whom      # a tithe is asked of who holds land and nobody else
            bagged = [(st, ops) for st in (duty_seats or (None,))
                      for ops in operand_bags(p, row, q, subject, fx, seat=st, people=fanned,
                                              records=records, tick=tick)]
            if subject in delivered and subject not in plain:
                bagged = [(st, ops) for st, ops in bagged if ops.get("to") in to_of]
            if gone and _hears_by_presence(row):     # OFFER/1: nor an act asking its `to` to be with him, on a man he has found absent, whoever put him there (the question, a paper, the fan)
                bagged = [(st, ops) for st, ops in bagged if ops.get("to") not in gone or verb in WRITTEN_TELLINGS and (subject, ops.get("to")) in told_to]
            if q.backers and row.referent_class == TARGET_CLASS:     # v19 MOTION: a plot's invitation does not ask a man already in
                bagged = [(st, ops) for st, ops in bagged if ops.get(row.counterparty) not in q.backers]
            if verb in _ERRAND_VERBS:       # v17 OFFER/4: an errand's order names the place it is for (the first by stamp order where the man has several)
                # ORDERS: a duty before an errand -- the man told to muster is not also offered an errand's journey, which shares his one opportunity (`opportunity_key`) and would always be taken
                # first. An order says what it orders; one with no deed is not drawn.
                bagged = [(st, order) for st, ops in bagged if (order := _errand_order(ops, st, errand_at, duties, worn, musters, holds, drills, sees)).get("deed")]
            if hearings and row.referent_class == PARTY_CLASS:      # HEAR/2: only through a seat that may hear him, and on the paper before it (`world_q.hearings_before`)
                bagged = [(st, {**ops, HEARING_KEY: hearings[(subject, st)], **({BROUGHT_KEY: True} if relied else {})}) for st, ops in bagged if (subject, st) in hearings]
            if verb == _WARRANT_ROW:        # ARREST: a warrant goes to someone who can arrest -- never the person wanted, the sovereign or the issuer (who is no `to` of his own bag)
                if arresters is None:
                    arresters = _named_on(p, _ARREST_SEATS) - _named_on(p, HEAD_SEATS[:1]) - {p.id}
                bagged = [(st, ops) for st, ops in bagged if ops.get("to") in arresters and ops.get("to") != subject]
            if words and verb in WRITTEN_TELLINGS:      # GO AND SEE: the telling says which order it answers, and no other telling is word of it
                bagged = [(st, {**ops, WORD_KEY: order} if (order := next((o for x, g, _f, o in q.words if (x, g) == (subject, ops.get("to"))), None)) else ops) for st, ops in bagged]
            if vocations:                   # IN-12 step 9: one bag per vocation carried (above), and none on a pupil believed to have no more to learn of them
                taught = [k for k in vocations if (has := believed_capability(p, subject, k, tick, decay)) is None or has < min(p.capability[k], fx.get("lesson_ceiling"))]
                bagged = [(st, {**ops, voc_operand: k}) for st, ops in bagged for k in taught]
            tested = None                   # the binding his own state and his ledger were last asked of: the forms and choices a bag fans into bind the same operands, and the answer is one
            for st, ops in bagged:
                # ⚠ AND A TWO-SIDED ACT NEEDS A SECOND SIDE (plan position `15`, `ED-IN-0210` ruling
                # 2). The rule above, one column over: a row naming its `counterparty:` operand forms
                # no Candidate whose counterparty is the person -- a petition to oneself is the
                # Tenure(X,X) fiat ruling 1 names. Declined HERE, not refused in the fold, for the
                # reason the contest rule gives: no read the fold makes can say *that is you*, so a
                # refusal teaches nothing: it feeds itself (the refusal's claim about the
                # petitioner raises the next question about them). Reads the row's column, never a
                # verb name, and the loader guarantees the operand is carried.
                # ⚠ AND A SECOND SIDE NOBODY CAN NAME IS NO SECOND SIDE (plan position 16). On a TYPED
                # row the loader guarantees the counterparty is carried, so `None` cannot arise there.
                # On an UNTYPED row (`give` until plan position `14` typed it; `oblige` carries its
                # `subject` since IN-10 (a)) nothing may be carried, and forming the Candidate would mint an act with no second party --
                # refused by the fold every time, for the instrument's reason, and each takes a
                # scene -- *a constant scene tax with nothing behind it*.
                # IN-53 D2: the self half waived for a row declaring `counterparty_may_be_self`
                # (`VerbRow.self_counterparty_refused`, the one owner the fold asks too).
                if row.counterparty and row.self_counterparty_refused(ops.get(row.counterparty), p.id):
                    continue
                # v19 HELD PAPERS: and a paper on the matter is not offered to the one it names -- a forger does not hand their forgery to the person it lies about.
                if subject in borne and ops.get("to") == borne[subject]:
                    continue
                # B12c.11 (`14_VERBS_MATERIAL_B` §2): A BAG WHOSE TWO `distinct:` OPERANDS ARE ONE THING FORMS NO CANDIDATE -- a store moved from a rung to
                # itself. Declined here for the self-decline's reason (no read the fold makes can teach him anything by refusing it). The row's column, never a verb name;
                # the loader guarantees both are bound, so a bag always carries the pair. `()` (every shipped row) reads nothing.
                if row.distinct and ops.get(row.distinct[0]) == ops.get(row.distinct[1]):
                    continue
                # FORGERY: A FORGERY IS MADE FOR A USE -- a paper naming someone he thinks ill of (`to`), to be handed to a person who can act on it: an office
                # holder he believes stands where he is (`show`; `give` is face to face). No such target or no such person, no forgery. Read off the row's
                # `how`, never its name; his own ledger alone (AX-2). [ASSUMPTION; medium; Jordan to correct: the holder of a seat or a rung, the one best regarded]
                if row.how == "drafting":
                    against = ops.get(row.counterparty)
                    if against == p.id:
                        continue
                    if shown_to is None:
                        if hearers is None:
                            hearers = present_persons(p.ledger, p.id)
                        officers = {believed_holder(p, c.subject) for c in p.ledger if c.predicate == HELD_BY_PREDICATE}
                        # the one they think best of first: a name is not a rank
                        shown_to = tuple(sorted((h for h in officers.intersection(hearers) if h not in (None, p.id) and h not in gone), key=lambda h: (-regard(p, h, fx), h)))
                    # FORGERIES: in a hand they know, and never shown to somebody whose own hand it is. A letter they have read says whose it is, whoever gave it them
                    signed = {word.chain[-1] for c in p.ledger if c.subject == subject for word in claim_words(c)} - {UNKNOWN_HAND}
                    hands = (signed or {getattr(c.value, "who", None) for c in p.ledger if c.subject == subject and c.predicate == SEEN_PREDICATE}) - {None, p.id}
                    other = next((h for h in shown_to if h != against and h not in hands), None) if hands else None
                    if other is None:
                        continue
                    if feels(against) >= 0:
                        continue
                    word = next(iter(words_worth_forging(p, against, other, fx, _believed_known(p, other), feels, tick=tick)), None)
                    if word is None:                 # nothing left to say against them that he has not written already
                        continue
                    ops = {**ops, SHOWN_KEY: other, SAID_KEY: word}
                # B21b.30: AND AN ACT DONE AGAINST ITS SUBJECT IS NOT ASKED OF THE SUBJECT AS ITS SECOND SIDE. A row whose `regard_sign` is `-1` and whose
                # counterparty is an operand other than `subject` (`conspire`'s invitee `to`) forms no Candidate binding that operand to the subject's own id: a
                # plotter is never offered his target as a backer, and the fold's refusal of it (`_eff_conspire`: the plotter, the invitee and the target are three
                # men) teaches nothing, the self-decline's reason. Read off the row's columns, never its name; `petition`, `retain`, `tell` and `lie` bind `to` to
                # their subject by design and author no `-1`.
                if (row.regard_sign == -1 and row.counterparty not in (None, "subject") and subject is not None
                        and ops.get(row.counterparty) == subject):
                    continue
                # ED-IN-0606: nor is one who has said no asked again (`rosters.yaml: offered_once`)
                if refusers and ops.get(row.counterparty) in refusers:
                    continue
                # B10.59: WHAT HE CAN READ OFF HIMSELF, ASKED OF THIS CANDIDATE'S OWN BINDING (the K-3 branch above says why).
                # B10.64, B10.65: `believes=True` -- the PERSON'S answer for a key in `SELF_BELIEVED` is his own `self:<key>` claim (read by `weigh`, so a claim he was told is
                # graded by his regard for the teller), so the two readers differ for him alone and by design: he does not deliberately read a Thread he does not know he
                # reads, and a hand-built act still folds.
                if (binding := binding_of(p.id, ops, st)) != tested:
                    tested, contradicted = binding, None
                    if own_read:
                        reader, bound = OwnStateReader(p, fx, believes=True, weigh=weigh), binding_of(p.id, ops)
                        own_verdict = evaluate(row.requires_typed, reader, bound).value
                if own_read:
                    if own_verdict is False or (own_only and own_verdict is not True):
                        if declined is not None:
                            declined.append((verb, subject, own_state_unmet(row, reader, bound, own_only)))
                        continue
                # `19`: THE SEAT THE ACT WILL BE EXERCISED THROUGH rides into the belief test as it rides
                # onto `Act.via` (`pack_scenes`), so a `basis` conjunct is asked of the same seat both
                # sides. `st` is the seat this Candidate is formed for.
                # `T3a`: and the person reads their own ledger WEIGHING hearsay by its teller.
                if contradicted is None:
                    said_no: list = []
                    contradicted = belief_contradicts(p, row, subject, ops, st, weigh=weigh, tick=tick, decay=decay, fades=fades, why=said_no)
                    if contradicted and ruled is not None and said_no[0] is not None:      # no name and no read: no reason to give
                        ruled.append((verb, subject, said_no[0]))
                if contradicted and not ((subject, st) in hearings and BENCH_STEM in bench_stems and said_no[0] == "party"):      # a judge told the accused is dead still hears the one whose case is before them
                    continue
                # AN ARMY ORDER IS OFFERED ONLY ON AN ARMY WITH SOMETHING FOR IT TO DO (`rosters.yaml: army_asks`): the commander knows his own men (`world_q.army_needs`), and men still to drill are a thing to do (`ED-IN-0627`).
                if verb in ARMY_ASKS and (subject, ARMY_ASKS[verb]) not in q.occasions and not (verb == "order_unit" and (subject, "drill") in q.occasions):
                    continue
                # WHAT THE TELLER WILL SAY IS DECIDED HERE, AT CHOOSE, AND RIDES THE ACT (`T1`,
                # `workplans/2026-10-01-telling-workplan.md`): a row whose typed cell holds a NAMED
                # `own_ledger` conjunct (`T4`; found by walking the form, never by a verb name)
                # passes on what the actor HOLDS about the clause's entity, copied out of their own
                # ledger now, so WITNESS reads the Act and never the teller's live ledger. Placed
                # after every decline so the copy is paid only for a Candidate that is formed;
                # `said` is not a `requires_operands` member, so `binding_of` drops it from both
                # readers' bindings.
                # ⚠ AND NOTHING TO SAY IS DECLINED: a telling that carries nothing passes nothing on,
                # and the fold would refuse it on `holds` -- a scene spent on a refusal the person could
                # have known. Only the named conjunct declines; `survey` and
                # `reconstruct` carry no `said` and are untouched.
                saids: tuple = (None,)
                # v12 B25.06 (S2B §1): A ROW THAT MINTS WHAT IT SAYS (`data/rosters.py::mints_what_it_says`: it carries `said` and writes `Proposition.exists`, read off its
                # columns) CARRIES THE MOOD HE SAYS IT IN, `_derive_operand`'s `mood` -- `rosters.yaml: utter_mood_by_source`'s for this question's source -- and a source
                # with no row forms no Candidate (S2B: *a source with no row forms no `utter`*). Like `said` it is no `requires_operands` member: `binding_of` drops it.
                mood = None
                if utters:
                    mood = _derive_operand(p, MOOD_OPERAND, q, subject, fx)
                    if mood is None:
                        continue
                if ledger_of:
                    # `said` depends on the entity, and for a telling on the hearer (`_told_first`), so a subject's
                    # telling is read once however many rows say it and hearers it fans to.
                    entity = ops.get(ledger_of[0])
                    # v17 OFFER/6: A TELLING PREFERS WHAT HE DOES NOT BELIEVE HIS HEARER ALREADY SAW (a belief, which may be wrong). A row that addresses nobody chooses as before.
                    hearer = ops.get("to") if _hears_by_presence(row) else None
                    ranges = SAID_KEY in CHOICE_SOURCED.get(verb, ())      # all of the row that what he says turns on
                    plain, key = (entity, hearer if (entity, hearer) in words else None, ranges), (entity, hearer, ranges)      # words meant for one hearer are chosen for them alone
                    if key not in said_of_entity and verb in LIE_VERBS:
                        # LIES: a row in `lie_verbs` says what is false, and only where it serves him (`lies_worth_telling`): with nothing to gain by it no Candidate is formed
                        gains = lies_worth_telling(p, entity, hearer, fx, _known_about(p, hearer), feels, tick=tick, weigh=weigh) if hearer is not None else ()
                        lie_gains[key] = {s: (gain, against) for s, gain, against in gains}
                        said_of_entity[key] = tuple(s for s, _gain, _against in gains)
                    if key not in said_of_entity:
                        # CR-27: every other row says the claim as held (`said_of`), of the actor's own ledger and nothing else.
                        # v12 B11.10 (`08_FI_02` edit 7): AND ONE CANDIDATE PER CLAIM -- the top `said_choices` the slant ranks (`said_set`).
                        # Only a row whose `choice_sourced` line names `said` ranges over several (`issue` shares the form and takes the one pick).
                        heard = [c for c in p.ledger if c.id in words[entity, hearer]] if (entity, hearer) in words else p.ledger
                        if charges:      # the deeds `holds_dispute` counts as wrongs (`dispute_grounds`, at the decline's own fixtures), the newest of them; the `seen` claims stay, to pair a hand with a deed
                            grounds = dispute_grounds(p, entity, fx.get("scar_weight_shift"), fx.get("sworn_bond"), fx.get("scar_hold"),
                                                      fx.get("scar_primary_mass"), fx.get("kin_bond"), grievance_fade(fx, fade_of(p)[0]))
                            # `grounds` names the FIRST claim of each deed; the deed is charged by its newest telling, and the newest deed wins.
                            wronged = {(c.subject, c.predicate, c.value) for c in p.ledger if c.id in grounds}
                            # v17 CRT-1: ONLY A WRONG THE FOLD WILL TRY -- `charge_offence`, asked person-side of the same ledger, so no judge spends a scene on a charge refused as no offence.
                            charged = [(c, offence) for c in p.ledger if (c.subject, c.predicate, c.value) in wronged
                                       for admitted, offence in (charge_offence(p.ledger, entity, cited_said(c)),) if admitted and offence not in hopeless]
                            newest = max(charged, key=lambda x: (-gravity(x[1]), x[0].when, x[0].lap), default=(None,))[0]      # the gravest wrong held, newest of equals
                            # the `seen` claims pair a hand with a deed, and so does the holder's own `struck_by` (`person_q.deed_doer`); a paper's content pairs a refusal of it with its addressee
                            heard = [c for c in p.ledger if c is newest or c.predicate == SEEN_PREDICATE or (c.predicate == HAND_PREDICATE and not c.chain)
                                     or (c.subject == newest.subject and content_kind(c) is not None)] if newest else ()
                        if plain not in said_of_entity:
                            said_of_entity[plain] = said_set(heard, entity, fx, p, pick=said_of, tick=tick, weigh=weigh, choose=ranges)
                        said_of_entity[key] = _told_first(p, hearer, said_of_entity[plain], lambda pool: said_set(
                            pool, entity, fx, p, pick=said_of, tick=tick, weigh=weigh, choose=ranges), heard, entity, None if charges else fresh_to)
                        if hearer is not None and verb not in LIE_VERBS and row.small:
                            known = _believed_known(p, hearer)
                            warn = [c for c in warnings_for(p, entity, hearer, tick, fx) if not known(c)]
                            said_of_entity[key] = _warning_first(said_of_entity[key], said_set(warn, warn[-1].subject, fx, p, pick=said_of, tick=tick, weigh=weigh, choose=False) if warn else ())
                    saids = said_of_entity[key]
                    if not saids and verb in CLASS_SOURCED and subject in q.referents_for(CLASS_SOURCED[verb]):
                        saids = (None,)      # v19 PARLIAMENT: a town they hold is known to them (`Held`'s rule), claim or none
                    if not saids:
                        continue
                # B11.73 (`08_FI_03` §3 act 1; FRES §7 (1)): A ROW THAT REPORTS A CONCLUSION (`CONCLUDING_VERBS`: `reconstruct`, read off its `emits:`) CARRIES WHAT HIS OWN
                # LEDGER LETS HIM CONCLUDE of this subject -- `(the one the deed was done to, deed kind, doer)`, `person_q._concluded`, fixed here as `said` is so WITNESS
                # reads the act and never his live ledger -- under `CONCLUDED_KEY`. It is no operand (`binding_of` drops it) and no part of the act's id (`act_key`). Own ledger only, no World.
                # v12 B11.75 (`19_LACUNA` R-19-04, "Which doer"): AND WHERE HIS LEDGER NAMES SEVERAL, THE SUSPECT IS A CHOICE -- ONE CANDIDATE PER `(deed kind, doer)` (`conclusion_cites`,
                # `_concluded`'s reading in ledger order), each carrying the deed claims that name him under `CITES_KEY` (what a later `utter` of the conclusion cites and what
                # `settle_conclusions` weighs it by) and, where there is more than one, its place among them (`CONCLUDED_RANK_KEY`, so the acts' ids differ, as `said`'s do).
                # `decision/choose.py::settle_conclusions` keeps one. One doer is no choice: no rank, no rename.
                conclusions: tuple = (None,)
                if verb in CONCLUDING_VERBS:
                    if concluded is None:
                        concluded = conclusion_cites(p.ledger, p.id, COVERT_KINDS)
                    named_by = tuple((k, ids) for k, ids in concluded.items() if k[0] == subject)
                    # v12 B26.13 (`14_VERBS_MATERIAL_E` §3 step 2): AND A SUBJECT HIS LEDGER NAMES NO DOER FOR IS DECLINED -- a reconstruct with nothing to conclude is a still
                    # scene (B26.06's hold), so the act forms only where it carries a conclusion (it superseded B11.73's keyless reconstruct).
                    if not named_by:
                        continue
                    conclusions = named_by
                for said_rank, said in enumerate(saids):
                    # v19 SENTENCE: AND NOT THROUGH A SEAT, of several, whose court sentences neither this charge nor any other wrong he holds (the fold would file it unheard).
                    if charges and len(seats) > 1 and said is not None:
                        none = unsentenced[st]
                        if charge_offence(p.ledger, subject, said)[1] in none and listed_wrong(p.ledger, subject, untried=none) is None:
                            continue
                    cand_ops = ops
                    if said is not None:
                        cand_ops = {**ops, "said": said}
                        if len(saids) > 1:       # a real choice: the rank is what the act's id and score read (`data/verbs.py::choice_values`)
                            cand_ops[SAID_RANK_KEY] = said_rank
                        if verb in LIE_VERBS:
                            gain, against = lie_gains[key][said]
                            cand_ops |= {LIE_GAIN_KEY: gain} if against is None else {LIE_GAIN_KEY: gain, LIE_AGAINST_KEY: against}
                    if mood is not None:         # B25.06: the mood rides beside what he says (the creed's own mood overrides it below)
                        # v17 NEWS/2: ONLY AN AMOUNT CAN BE WISHED ("it ought to be eight"), or a wish he has heard. What was done, who did it, that a man is no more, is a report: he
                        # speaks of it as a thing he holds to be so whatever raised the question, or a culprit named at a need reaches the room as what ought to have been.
                        wished = said is None or str(said.predicate).partition(":")[0] in (*QUANTITY_STEMS, WISH_STEM)
                        cand_ops = {**cand_ops, MOOD_OPERAND: mood if wished else UTTER_MOOD_BY_SOURCE["claim_landed"]}
                        # B25 close (H-947; the `CITES_KEY` comment of `data/verbs.py`): AN UTTERANCE CITES WHAT IT IS UTTERED FROM -- the claims of his OWN ledger that hold the very cell he
                        # says (`said`'s subject, predicate and value), read off the row's `choice_sourced` line (`cites`) and no verb name, never a filing variant (`cites_of`: `utter` is no
                        # speech to a bench). `_eff_utter` refuses any he does not hold (`_held_cites`). No claim of his holds it (a said of a refracted value): none cited. NOT AT THE `utter_content` CONTROL (that arm mints the word as before B25.06, so its act ids and support are the parent's) and NOT ON THE FOUNDER'S CREED (`FACTION_CREED` replaces the cell below, so the claims of the cell he said are not the creed's).
                        if said is not None and CITES_KEY in CHOICE_SOURCED.get(verb, ()) and verb not in FILING_VERBS and fx.get("utter_content") == UTTER_CONTENT_ON and not (founding and subject == p.id):
                            held_for_said = tuple(c.id for c in p.ledger if c.subject == said.subject and c.predicate == said.predicate and c.value == said.value)
                            if held_for_said:
                                cand_ops = {**cand_ops, CITES_KEY: held_for_said}
                    # v12 B25.14 (S2C §3): A ROW THAT ASKS CARRIES WHAT IT ASKS ABOUT -- `_derive_operand`'s `on`, no free choice. Like `mood` it is no `requires_operands` member:
                    # `binding_of` drops it. It carries no `said` (v17 NEWS/1, W5): he asks, and tells the man nothing.
                    if asks:
                        cand_ops = {**cand_ops, TOPIC_OPERAND: _derive_operand(p, TOPIC_OPERAND, q, subject, fx)}
                    if subject in sent:
                        cand_ops = {**cand_ops, ISSUER_SEAT_KEY: sent[subject]}
                        # v19 PLEA: a no to an offer from one who does not stand over him is no defiance. An order sent through a seat (a string here) is only ever written to one the seat
                        # commands (`world_q.commands`), so whoever sent it could order him; an offer names its maker (`(maker, paper, predicate)`, a fourth element where they could)
                        if verb in REFUSING_ANSWERS and isinstance(sent[subject], tuple) and len(sent[subject]) == 3:
                            cand_ops = {**cand_ops, NO_DEFIANCE: True}
                        # ED-FA-0144: and a no that one more promise would turn to a yes says so
                        if verb in REFUSING_ANSWERS and isinstance(sent[subject], tuple) and sent[subject][1] == subject and (
                                wanted := asks_back(p, sent[subject], [k for r, k in (i.split(ERRAND_SEP) for i, name in q.occasions if name == "might_promise") if r == subject], fx)):
                            cand_ops = {**cand_ops, UNLESS_KEY: wanted}
                    # `H-134`: the seat rides on the Candidate ONLY where it was chosen among several,
                    # under `VIA` -- not a cell operand, so `binding_of` drops it (the seat reaches the
                    # binding as `via=`), exactly as `said` is dropped; `pack_scenes` reads it onto
                    # `Act.via`. A single-seat Candidate carries nothing extra: byte-identical.
                    if len(seats) > 1:
                        cand_ops = {**cand_ops, VIA: st}
                    if founding and subject == p.id:        # B21b.08: the founder's own `utter` is the creed's (above)
                        cand_ops = {**cand_ops, "mood": FACTION_CREED["mood"], "predicate": FACTION_CREED["predicate"], "value": p.id}
                    # B24p.24: AND HOW HARD HE WOULD RIG THE SITTING, where the act carries a rig and he has the power to work one.
                    if verb in RIGGED_VERBS:
                        cand_ops = rig_offer(p, v, verb, subject, cand_ops, fx)
                    if contexts:                 # B15.08: the context that admitted this subject (set above where the decline reads it)
                        cand_ops = {**cand_ops, CONTEXT_KEY: context_of[subject]}
                    # v17 OFFER/5 (W5): A FILING SPEECH IS OFFERED ONLY WHERE IT HAS SOMETHING TO FILE -- the ids `questions_for` stamped `citable` (`world_q.citable_to`, the fold's own reader).
                    citable = frozenset(i for i, name in q.occasions if name == CITABLE_OCCASION) if cites_of else frozenset()
                    for place, concl in enumerate(conclusions):
                        c_ops = cand_ops
                        if concl is not None:
                            c_ops = {**cand_ops, CONCLUDED_KEY: concl[0], CITES_KEY: concl[1]}
                            if len(conclusions) > 1:
                                c_ops[CONCLUDED_RANK_KEY] = place
                        if not cites_of:
                            out.append(Candidate(verb, subject, operands=c_ops))
                        # B24.27 (EVID_B edit 6; FI_05_B E-1): AND THE SPEECH THAT CITES, where he holds claims about the matter a speech could be admitted on -- the one variant citing
                        # ALL of them (`held_cites`), each with the `Said` it carries (`CITED_KEY`, copied out of his own ledger now, as `said` is), and the Records he holds whose content names the matter (`held_record_claims`' `subject`, B24.43: a Record's id is cited, its content claim is the reading that names the matter). It rides a plain speech's score terms; what it costs is the room learning the items and their chain (E-7).
                        # ON HIS OWN PLEA (`subject == p.id`, v19 COURT) HE CITES PAPERS, NOT CLAIMS: his own deeds are no defence, and what he holds that `citable` admits (a paper about him, or the one
                        # his matter rests on) is filed on his own side.
                        if cites_of and subject == p.id:
                            if records is None:
                                records = held_record_claims(p, tick, decay)
                            others = ({i for i, name in q.occasions if name == "suit"} | {i for i, cls in q.classes if cls == MATTER_CLASS}) - {p.id}       # another case before him, brought or judged: its papers are no defence in this one
                            elsewhere = {c.subject for c in records if _content_answer(c, "subject") in others}
                            papers = tuple(sorted(t.object for t in p.tenures if t.kind == "hold" and t.live and t.object in citable and t.object not in elsewhere))
                            if papers:
                                out.append(Candidate(verb, subject, operands={**c_ops, CITES_KEY: papers, CITED_KEY: {}}))
                        elif cites_of:
                            if subject not in held_of_entity:
                                held_of_entity[subject] = held_cites(p.ledger, subject)
                            cited_held = tuple(c for c in held_of_entity[subject] if c.id in citable)      # NOT `held`: that name is the person's titles above (`OWN_TITLE_DECLINES`), read by every later verb of this call
                            if records is None:
                                records = held_record_claims(p, tick, decay)
                            kept = tuple(dict.fromkeys(c.subject for c in records if c.subject in citable and _content_answer(c, "subject") == subject))      # B24.43: the Records he holds whose content names the matter
                            if cited_held or kept:
                                out.append(Candidate(verb, subject, operands={**c_ops, CITES_KEY: tuple(c.id for c in cited_held) + kept, CITED_KEY: {c.id: cited_said(c) for c in cited_held}}))
    # ED-FA-0144, A JUDGMENT ON A DEED: to say before the people whose it was and that it was wrong, by the claim they hold of it (`world_q.deeds_to_judge`)
    if "utter" not in withheld and person_side_eligible(p, VERB_TABLE["utter"]):
        mine = {c.id: c for c in p.ledger}
        for cid, again, key in (i.split(ERRAND_SEP, 2) for i, name in q.occasions if name == "deed_to_judge_by"):
            doer = key.split(ERRAND_SEP)[0]
            if cid in mine:
                out.append(Candidate("utter", doer, {"subject": doer, "said": deed_told(p, mine[cid], fx, tick), "mood": "HOLDS", CITES_KEY: (cid,), CONDEMNS_KEY: key, **({AGAIN_KEY: True} if again else {})}))
        # A LIE SHOWN FALSE: to say before the people, as the judgment was given, that it was not so, by the word they now believe, and who first told the story (`world_q.judgments_to_take_back`)
        for row in (i.split(ERRAND_SEP) for i, name in q.occasions if name == "judgment_to_take_back_by"):
            doer, key, (cid, teller) = row[0], ERRAND_SEP.join(row[:4]), row[4:]
            if cid in mine:
                out.append(Candidate("utter", doer, {"subject": doer, "said": cited_said(mine[cid]), "mood": "HOLDS", CITES_KEY: (cid,), CLEARS_KEY: key, **({LIE_AGAINST_KEY: teller} if teller else {})}))
    for verb, judge, key in (i.split(ERRAND_SEP, 2) for i, name in q.occasions if name == "judged_falsely_by"):      # and, for the one judged or whoever saw it, to tell the judge so; the one who did it can only lie
        if verb not in withheld and person_side_eligible(p, VERB_TABLE[verb]):
            doer = key.split(ERRAND_SEP)[0]
            out.append(Candidate(verb, doer, {"subject": doer, "to": judge, "said": Said(doer, NOT_SO, key, fx.get("confidence_default")), DENIES_KEY: key, **({LIE_GAIN_KEY: "hides", LIE_AGAINST_KEY: judge} if verb == "lie" else {})}))
    # ED-FA-0144, A YES ON A CONDITION: an offer of theirs that would be taken with one more promise may be sent once more, with it (`world_q.asked_back`)
    if not cohort_only and "covenant" not in withheld and person_side_eligible(p, VERB_TABLE["covenant"]):
        out.extend(Candidate("covenant", terms, {"subject": terms, "to": to, FORM_KEY: form, ALSO_KEY: kind, ANSWERS_KEY: rid, VIA: seat})
                   for rid, terms, to, form, kind, seat in (i.split(ERRAND_SEP) for i, name in q.occasions if name == "asked_back_with"))
        # ED-SE-0127, LEAVE TO MARCH: a letter to each ruler whose land a march of theirs would cross (`world_q.leave_to_ask`)
        out.extend(Candidate("covenant", own, {"subject": own, "to": ruler, FORM_KEY: PASSAGE_FORM, ANSWERS_KEY: land, VIA: seat}) for land, ruler, own, seat in (i.split(ERRAND_SEP) for i, name in q.occasions if name == "leave_with"))
    if not cohort_only and "petition" not in withheld and (here := containing_rung_of(p)) is not None:      # ED-IN-0656: to ask whoever can give it for what one wants
        for want, giver in want_q.to_ask(p, fx):
            (about, paper), whose = want_q.matter(want), want.whose if want.how == "get" and want.whose != p.id else None
            if not any(c.verb == "petition" and c.subject == about and (c.operands or {}).get("to") == giver for c in out):
                out.append(Candidate("petition", about, {"subject": about, "to": giver, "from": here, **({} if paper is None else {"paper": paper}), **({} if whose is None else {"whose": whose})}))
    pleas = [tuple(stamp.split(ERRAND_SEP)) for stamp, name in q.occasions if name == "plea_ask"]
    if pleas and not cohort_only:
        out.extend(_plea_answers(p, pleas, out, withheld))
    # v19 PLANS: A PLAN FOR EACH BUILDING THE PERSON MAY HAVE DRAWN (`Question.plans`): a `create_record` of a `works`, the town its subject and its paying rung.
    if q.plans and not cohort_only and "create_record" not in withheld and person_side_eligible(p, VERB_TABLE["create_record"]):
        out.extend(Candidate("create_record", town, {"subject": town, "kind": "works", "subject_matter": {"plan": kind, "at": town}, "rung": town, "plan_at": town}) for town, kind in q.plans)
    # v19 RISING: REFUSING THE LORD IS OFFERED ON A PETITION OF THEIR OWN THAT WAS REFUSED OR LEFT UNANSWERED (`world_q.petitions_unmet`), to a crowd as to a person of name
    out.extend(Candidate("evade / defy", rid, {"subject": rid, "rise": rid}) for rid, name in q.occasions
               if name == "petition_refused" and "evade / defy" not in withheld and person_side_eligible(p, VERB_TABLE["evade / defy"]))
    return out


def _plea_answers(p: Person, pleas: list, formed: list, withheld: frozenset) -> list:
    """v19 PLEA: WHAT HE MAY DO ABOUT EACH PETITION PUT TO HIM (`world_q.open_asks`), every one naming the paper under `plea`, so only an answer to it is worth the occasion and only a chosen
    answer grants anything (an act he would have done anyway does not). The no is a written `evade / defy` on the paper (v19 DECLINE's shape). A grant is the ask's act (`asks.yaml`): an
    `issue` drawn to the petitioner over the town, a `dispatch` of each man he reads as commanded to mend it, or one of his own `march`, peace, discharge, case or removal on the matter, named
    for the plea. Silence is neither. His own seats, ledger and the question's own stamps; no World."""
    by_id, out, up = {a.id: a for a in asks()}, [], {}

    def may(verb: str) -> bool:
        return verb not in withheld and person_side_eligible(p, VERB_TABLE[verb])

    for rid, ask_id, ground, petitioner, seat, targets, orders, shut in pleas:
        targets = tuple(t for t in targets.split(",") if t)
        ask = by_id.get(ask_id)
        no = {"subject": rid, "plea": rid, PLEADER_KEY: petitioner, **({} if orders else {NO_DEFIANCE: True})}
        if ask is None:
            if may("evade / defy"):
                out.append(Candidate("evade / defy", rid, no))
            if targets and may("petition") and (here := containing_rung_of(p)) is not None:      # v19 PLEA: whom it may be sent up to; offered below only where they can give nothing themselves
                up[rid] = Candidate("petition", targets[1], {"subject": targets[1], "to": targets[0], "from": here, "plea": rid, PLEADER_KEY: petitioner})
            continue
        mark = {"plea": rid, "ask": ask.id, PLEADER_KEY: petitioner}
        for verb in ask.acts:
            if not may(verb):
                continue
            if ask.id == want_q.NAME_ASK and seat:      # ED-IN-0656: the post asked for, to whoever it was asked for
                out.append(Candidate(verb, ground, {"subject": ground, "to": targets[0], VIA: seat, **mark}))
            elif ask.id == want_q.PAPER_ASK and seat:
                out.append(Candidate(verb, ground, {"subject": ground, "to": targets[0], "at": ground, FORM_KEY: targets[1], VIA: seat, **mark}))
            elif verb == "issue" and petitioner and seat:
                out.append(Candidate(verb, rid, {"subject": rid, "to": petitioner, "at": ground, FORM_KEY: ask.form, VIA: seat, **mark}))
            elif verb == "dispatch" and seat:
                out.extend(Candidate(verb, man, {"subject": man, "dest": dest, "deed": ask.deed, VIA: seat, **mark}) for man in sorted(commanded_read(p, seat) - {p.id, *shut.split(",")}) for dest in targets or (ground,))
            elif verb == "open_case":
                # JUDGING A CASE ANOTHER BRINGS IS THE OFFICE'S DUTY (`ED-SC-0105`), so it asks no dispute of the judge's own: the charge is the newest listed wrong he holds against the man, the paper's among them
                held = listed_wrong(p.ledger, ground)
                if held is not None:
                    out.append(Candidate(verb, ground, {"subject": ground, "said": held[0], DOCKET_PETITION: rid, **({VIA: seat} if seat else {}), **mark}))
            elif verb == "pardon":
                if seat:      # the seat the man is held on (`open_asks`), the only one whose pardon ends it
                    out.append(Candidate(verb, ground, {"subject": ground, VIA: seat, **mark}))
            elif verb == "discharge_troops":
                out.extend(Candidate(verb, army, {"subject": army, **mark}) for army in targets)
            else:
                for c in formed:
                    ops = c.operands or {}
                    if c.verb != verb or "plea" in ops:
                        continue
                    if verb == "march" and c.subject not in targets or verb == "revoke" and ground not in holders_named(p.ledger, c.subject) or verb == "covenant" and (ops.get(FORM_KEY) not in PEACE_FORMS or ops.get("to") not in targets or c.subject not in targets):
                        continue
                    out.append(Candidate(verb, c.subject, {**ops, **mark}))
    for rid, sent in up.items():      # A LORD WHO CAN GIVE NOTHING SENDS IT UP, AND THAT IS THE ANSWER, NOT A NO
        if not any((c.operands or {}).get("plea") == rid and c.operands.get("ask") for c in out):
            out = [c for c in out if not (c.verb in REFUSING_ANSWERS and c.operands.get("plea") == rid)] + [sent]
    answered = {(c.operands or {}).get("plea") for c in out if (c.operands or {}).get("ask") or c.verb == "petition"}      # the rest are a no with nothing behind it, and say so
    return [Candidate(c.verb, c.subject, {**c.operands, NOTHING_TO_GIVE: True}) if c.verb in REFUSING_ANSWERS and c.operands.get("plea") not in answered else c for c in out]


#: The stake the arranger reckons a rig on (V2 p2 §H's `2 x stake x P(carried) - price`), in the fold's units: one, the unit V2's own grid of rig levels is
#: read at ("stakes up to 1"); the matter's worth to him is no number the tree holds (`Fixtures.stakes_ob` sizes the obstacle of the act that opens a kind, not a matter's worth).
_RIG_STAKE = 1.0       # [canonical: V2 p4 §F 19 / §K C3 -- the rig levels' grid, "the 27-case grid at stakes up to 1"; ASSUMPTION; Jordan to correct]


def rig_worth(stake: float, odds: float, tilt: float, price: float) -> float:
    """WHAT A RIG IS WORTH TO THE MAN WHO WORKS IT (V2 p2 §H, p4 §F 19): `2 x stake x P(carried) - price x tilt^2`, `price` the fold's `rig_price`.
    The one formula, read by `rig_offer` for each level and by nothing else: the price is `price x tilt^2` whoever is in the room and it rises with the rig,
    so no level is dearer for being secret, and a rig of no tilt costs nothing and buys nothing."""
    return 2.0 * stake * odds - price * tilt * tilt


def best_rig(stake: float, readings: dict, price: float) -> float:
    """THE LEVEL THE RECKONING PICKS: of `readings`, `{level: (odds, tilt)}`, the level whose `rig_worth` is greatest, the lowest where two tie (a rig
    is worked for what it buys, never for itself). Every level of `RIG_LEVELS` is best somewhere: none where the stake is small, the half where a little
    of the tilt pays, the whole where the stake is large."""
    return max(readings, key=lambda r: (rig_worth(stake, readings[r][0], readings[r][1], price), -r))


def rig_offer(p: Person, v: View, verb: str, subject, ops: dict, fx: "Fixtures") -> dict:
    """`ops`, WITH THE RIG THE RECKONING PICKS WHERE HE HAS THE POWER TO WORK ONE (B24p.24; V2 p2 §H, p4 §F 19). The host answers what the room
    would be (`View.odds.arranged(act, rig)`: his believed odds that the matter carries and the tilt his rig gives the forum, from the one room
    `proceeding_input` builds); a tilt only where he has more power than the other party, so between equals (a tilt of 0 at the full rig) nothing is
    offered and `ops` is what it was. Where there is a tilt, each level of `RIG_LEVELS` is priced on `rig_worth` and the best is the one Candidate this
    forms (a level above 0 rides under `RIG_KEY`; the best being 0, the act carries none): the chooser then scores that act as it scores every
    other, so the rig is ranked with the rest of what he could do and never beside it. [ASSUMPTION; medium; Jordan to correct: the reckoning
    picks the level rather than forming one Candidate per level, which would share one act id (`data/verbs.py::act_key`) and score alike, the chooser's
    score having no price term to tell them apart.] A View that cannot ask (`odds` None, or one with no `arranged`) offers none."""
    ask = getattr(getattr(v, "odds", None), "arranged", None)
    if ask is None:
        return ops
    act = Act(f"rig:{verb}:{subject}", p.id, verb, payload={**ops, "subject": subject})
    top = ask(act, RIG_LEVELS[-1])
    if top is None or top[1] <= 0.0:
        return ops
    readings = {r: (top if r == RIG_LEVELS[-1] else ask(act, r)) for r in RIG_LEVELS}
    if any(x is None for x in readings.values()):
        return ops
    best = best_rig(_RIG_STAKE, readings, fx.get("fold_rig_price"))
    return {**ops, RIG_KEY: best} if best > 0 else ops


def subject_is_opponent(row: "VerbRow") -> bool:
    """WHETHER AN ACT OF `row` IS CONTESTED AGAINST ITS `subject` -- the row declares a prize
    (`contests:`) and its second side IS its subject: it names no `counterparty:`, or names
    `counterparty: subject` (`determine`'s party, `arrest`'s prisoner). The test itself is
    `VerbRow.contested_against_subject` (`data/verbs.py`, the fold's own opponent rule,
    `payload[row.opponent_operand()]`, asked by `loop/resolve.py::_contest` too); this name is kept for its
    readers. Read off the row's own columns, never a verb name. One owner for two readers:
    `opening_set`'s self-subject decline (a person is not their own adversary) and
    `decision/choose.py`'s score term 2 under `stance_polarity: declared` (v9 IN-18 `G2`: an act
    against a disliked opponent scores higher, not lower). B11 lane A: OR the row is listed in `rosters.yaml: opposed_without_prize` (`challenge`:
    no prize, done against the man it calls out)."""
    return row.opposed_to_subject(OPPOSED_WITHOUT_PRIZE)


#: B21d.05: what a duty-declined candidate's `unmet` says (`Offer.withheld`, B34.02's surface): the decline is his own office, not a conjunct of the row.
DUTY_UNMET = "duty: his own faction's officer, and no grievance past the band"

#: B21d.05: the least legal `Fixtures betrayal_band` -- the most a person's build-time state can read in `grievance_against` (a grudge one step,
#: a rival creed one step: `person_q.BUILD_TIME_GRIEVANCE`, its owner), so a band below it would let a build-time stance and a creed alone lift the
#: decline (CR-88 (2)).
BETRAYAL_FLOOR = BUILD_TIME_GRIEVANCE


def betrayal_band(fx: "Fixtures") -> Optional[float]:
    """`Fixtures betrayal_band` (H-635), held to its floor where it is read: `None` (the control and the revert: the duty decline is off and
    reads nothing), or a number at or above `BETRAYAL_FLOOR` (`+inf` is legal: the decline at its tightest). Below the floor, or NaN, refuses."""
    band = fx.get("betrayal_band")
    if band is not None and not band >= BETRAYAL_FLOOR:          # `not >=`, so a NaN is refused too
        raise ValueError(f"betrayal_band {band} is below {BETRAYAL_FLOOR}: a build-time grudge and a rival creed alone would lift the duty "
                         "decline, which CR-88 forbids (H-635)")
    return band


def _betrays(p: Person, r: str, fx: "Fixtures", band: float, lifted: dict) -> bool:
    """Does `p`'s grievance against `r` exceed `band` (strictly, CR-88 (1))? Read once per referent per call (`lifted`)."""
    if r not in lifted:
        lifted[r] = grievance_against(p, r, fx).total > band
    return lifted[r]


def _duty_exempt(p: Person, verb: str, r: str, st: str, binds: frozenset, memo: dict) -> bool:
    """THE OFFICE ACTING DOWN ITS OWN CHAIN (B21d.05, the design's §2): the act on `r`, bound by the factions `binds`, is exempt where it goes through
    a seat (`seat_of`, the seat `pack_scenes` puts on `Act.via`, none in custody) whose faction is the only one binding `r` and whose rank exceeds
    `r`'s station as `p`'s ledger names it -- the King's arrest of a duke. Up or across the chain it is not (`may_warrant` is purview, not
    command). The seat is one `exercisable_seats` gave, so its grant is read from the hold Tenure's snapshot, never `offices.yaml`.
    [ASSUMPTION; medium; Jordan to correct; revert: no exemption, every opponent verb declined.]"""
    seat = seat_of(p, Candidate(verb, r, operands={VIA: st}))
    if seat is None or binds != {org_faction("seat", seat)}:
        return False
    if r not in memo:
        memo[r] = named_station(p.ledger, r)
    return seat_rank(seat) > memo[r]


# v11 CR-87: THE VIOLENT ROWS WHOSE SUBJECT IS THEIR OPPONENT (`data/verbs.py::VIOLENT_VERBS`, off `rosters.yaml:
# violent_prizes`, narrowed by `subject_is_opponent`): `fight` and `capture`. `accept` is violent and its opponent is
# `to` (PC-10b), so it is not in it (H-255). One owner for the conjunct the grudge bound (`choose.stance_term`), the
# DEFENCE deed kinds and the violence-decline import check each ask.
VIOLENT_OPPONENT_VERBS = frozenset(v for v in VIOLENT_VERBS if subject_is_opponent(VERB_TABLE[v]))


# v11 CR-87 (ED-IN-0337): THE CONTEXTS OF VIOLENCE, each a person-side reader `(p, q, subject, records, memo) -> bool`
# over the actor's own Tenures, his own ledger (`records`: `held_record_claims(p)`, computed once per
# `opening_set` call) and the question he answers -- never a World (AX-2). `rosters.yaml: violence_contexts`
# names which of them admit a verb; this mapping is the closed set of names (a fact of code: the readers).
_WARRANT_KINDS = frozenset(WARRANT_SOURCED.values())
#: ARREST: the row that draws a warrant up (read off its kind), and the rostered seats whose row grants what `arrest`'s row asks -- the law of the realm, no world read.
#: [ASSUMPTION; Jordan to correct: a seat founded in play is not yet known to arrest anybody]
_WARRANT_ROW = KIND_VERB.get("warrant.issued")
_ARREST_SEATS = tuple(sorted(s for s, seat_row in SEAT_ROW_BY_ID.items()
                             if {e.partition(":")[2] for e in VERB_TABLE["arrest"].eligibility} & set(seat_row.get("remit_acts") or ())))
VIOLENCE_CONTEXT_READERS: dict = {}


def _context(name: str):
    """Registers a context reader under its roster name (`data/requires.py::requirement_form`'s shape): the closed set
    of contexts is the set of readers defined here, one name each, and no list of names is written out."""
    def register(fn):
        VIOLENCE_CONTEXT_READERS[name] = fn
        return fn
    return register


def _named_on(p: Person, seats) -> frozenset:
    """ARREST: whom `p`'s own ledger names on any of `seats`: what he saw or was told of an appointment (`holders_named`), the holders he knew from the start (the `hold` claims
    `commanded_read` reads) and who he believes holds one now (`believed_holder`). World-free."""
    seats = frozenset(seats)
    named = {c.value for c in p.ledger if c.predicate == "hold" and c.subject in seats and isinstance(c.value, str)}
    named.update(h for s in seats for h in (*holders_named(p.ledger, s), believed_holder(p, s)) if h is not None)
    return frozenset(named)


@_context("war")
def _war_context(p: Person, q: Question, r: str, records: list, memo: dict) -> bool:
    """WAR: `r` is stamped `Enemy` on his question (`world_q.enemies_heard`: a war he knows of, `r` of the other
    faction)."""
    return r in q.referents_for(ENEMY_CLASS)


@_context("crime")
def _crime_context(p: Person, q: Question, r: str, records: list, memo: dict) -> bool:
    """CRIME: a warrant he holds, ADDRESSED TO HIM, names `r` (a held Record of a `warrant_sourced` kind, answered
    through `record_sourced_operands`' `subject` key -- the reading `arrest` forms on -- whose addressee is he,
    `person_q.addressed_to`, IN-12 step 5a's one owner), or one addressed to him that he has only heard of, its Record left in its
    maker's hand (B29.02; `addressed_terms`), or `r` is stamped `Detainee` on his question (a live `detain`
    on a seat he holds: `arrest`'s and `capture`'s custody, `world_q.detainees_held`).
    THE ADDRESSEE TEST NARROWS "A WARRANT HIS SEAT ISSUED OR HOLDS" [ASSUMPTION; medium; Jordan to correct; revert:
    drop the `addressed_to` test]: the maker of a warrant about the King keeps it in his hand and is not charged by it. The man a warrant charges is its addressee, not its maker.
    Only a paper carrying the warrant mark counts (`data/rosters.py::is_warrant`, v17 NOTICE/2)."""
    if "heard" not in memo:            # B29.02 (`14_VERBS_PHYSICAL_A` A2): AND A WARRANT ADDRESSED TO HIM THAT HE HAS ONLY HEARD OF, its Record left in its maker's hand (`addressed_terms`, the reading `arrest` forms on)
        memo["heard"] = {t for k in _WARRANT_KINDS for t in addressed_terms(p, k, *memo.get("fade", (0, 0)))}
    return (r in q.referents_for(DETAINEE_CLASS) or r in memo["heard"]
            or any(is_warrant(content_kind(c), content_said(c)) and _content_answer(c, "subject") == r
                   and addressed_to(content_said(c), p.id) for c in records))


@_context("duel")
def _duel_context(p: Person, q: Question, r: str, records: list, memo: dict) -> bool:
    """DUEL: he holds a `challenge` Record (PC-10b) whose two parties -- its challenger (`to`'s key) and the
    challenged (`subject`'s), read through `record_sourced_operands` -- are himself and `r`, either way round."""
    pair = {p.id, r}
    return any(content_kind(c) == CHALLENGE_KIND
               and {_content_answer(c, "to"), _content_answer(c, "subject")} == pair for c in records)


@_context("defence")
def _defence_context(p: Person, q: Question, r: str, records: list, memo: dict) -> bool:
    """DEFENCE [ASSUMPTION; medium; Jordan to correct; revert: drop `defence` from the roster]: he saw `r` do to him,
    in the newest season his ledger holds, a deed of a kind a violent opponent-rule row emits (`person_q.attackers_of`,
    `_OPPONENT_DEED_KINDS` below)."""
    if "attackers" not in memo:        # depends on the actor alone, never on `r`: one ledger pass per call
        memo["attackers"] = attackers_of(p.ledger, p.id, _OPPONENT_DEED_KINDS, strata=_OPPONENT_STRATA)
    return r in memo["attackers"]


def hostility(p: Person, r: str) -> float:
    """HOW FAR `p` IS SET AGAINST `r`: their own rows against them (`held_against`), summed as `stance_toward` sums and read as a share of `STANCE_MAX`, from 0 to -1."""
    return max(-1.0, sum(float(row[1]) * float(row[2]) for row in held_against(p, r)) / STANCE_MAX)


def _hates(p: Person, r: str, fx: "Fixtures") -> bool:
    """Is `p` set against `r` at all, and their `hostility` at or below `Fixtures enmity_floor`?"""
    return bool(held_against(p, r)) and hostility(p, r) <= fx.get("enmity_floor")


@_context("enmity")
def _enmity_context(p: Person, q: Question, r: str, records: list, memo: dict) -> bool:
    """ENMITY (v12 B37.13, A-16; the doer's side of ED-IN-0337's criminal context) [ASSUMPTION; medium; Jordan to correct; revert: drop
    `enmity` from `fight`'s line]: BOTH (1) A REASON -- he holds a dispute against `r` over a wrong done to him or his (`person_q.holds_dispute(own=True)`, read at the same
    fixtures as `challenge`'s `dispute` stem, `OwnStateReader.read`), or `r` is a RIVAL for a seat: his own ledger names `r` holding a
    seat (`person_q.holders_named`, inheriting its over-inclusion) that a title he himself holds may claim: `SUCCESSIONS`, and for a head seat with no list
    the house's other rostered seats (v19: what a person can know of `state/gate.py::claim_titles`, which also counts seats founded in play);
    and (2) HOSTILITY -- his own rows against `r` (`person_q.held_against`, `own_stance_declines`' reader), summed as `stance_toward`
    sums (valence x weight) and read as a share of `STANCE_MAX` clamped at -1, at or below `Fixtures enmity_floor`. No new relation is
    stored. The clamp makes any floor below -1 unreachable: that is the control (-2.0, H-1321's revert), where the context never holds;
    B98.50 ships -0.08."""
    fx = memo["fx"]                   # the caller's params registry (the World's), never the shipped default: `enmity` reads one owner
    if not _hates(p, r, fx):
        return False
    if "rivals" not in memo:           # depends on the actor alone, never on `r`: one pass over the successions per call
        held = _held_objects(p)
        claims = {head: tuple(s for s in SEATS_OF_FACTION.get(f, ()) if s != head) for f, head in HEAD_SEAT.items()}
        claims.update(SUCCESSIONS)
        memo["rivals"] = frozenset(h for seat, titles in claims.items() if held.intersection(titles)
                                   for h in holders_named(p.ledger, seat) if h != p.id)
    return r in memo["rivals"] or holds_dispute(
        p, r, fx.get("scar_weight_shift"), fx.get("sworn_bond"), fx.get("scar_hold"),
        fx.get("scar_primary_mass"), fx.get("kin_bond"), grievance_fade(fx, fade_of(p)[0]), own=True)     # B51.08: faded, as the fold reads it; v19 (part 11 §2 step 6): done to him or his, as a challenge's


# The deed kinds a DEFENCE reads: the paired kinds (a patient on the claim) emitted by a VIOLENT opponent-rule row
# (`data/verbs.py::VIOLENT_VERBS`: `fight`, `capture`), off the table, no kind listed. NARROWED from "any opponent-rule
# row" [ASSUMPTION; medium; Jordan to correct; revert: drop the `VIOLENT_VERBS` test]: `speak` is an opponent-rule
# row too, and its `pursuit.moved` would make a hard word a licence to fight.
_OPPONENT_DEED_KINDS = frozenset(k for v in VIOLENT_OPPONENT_VERBS for k in VERB_TABLE[v].deeds if k in PAIRED_KINDS)
# The strata those rows act at: a doer is an attacker only if seen acting at one of them (a kind `train` also emits is no blow).
_OPPONENT_STRATA = frozenset(VERB_TABLE[v].stratum for v in VIOLENT_OPPONENT_VERBS)


def violence_context_of(p: Person, q: Question, r: str, contexts: tuple, records: list,
                        memo: Optional[dict] = None) -> Optional[str]:
    """THE FIRST OF `contexts` (`rosters.yaml: violence_contexts`' line) IN WHICH `p` HOLDS VIOLENCE AGAINST `r`, or
    `None`. The one reader of the decline, for `opening_set` and any instrument that asks why a fight formed. A line holding
    `enmity` needs `memo["fx"]`, the caller's params registry (B37.13): there is no shipped-default fallback."""
    memo = {} if memo is None else memo
    return next((name for name in contexts if VIOLENCE_CONTEXT_READERS[name](p, q, r, records, memo)), None)


def expected_by(target: Person, actor_id: str, q: Question, fx: "Fixtures") -> bool:
    """DID `target` HAVE REASON TO EXPECT AN ATTACK FROM `actor_id`? (v12 B37.15, `UPR` §6 edit 1; D-41 B, after A-16.) True where any
    context reader of violence (`VIOLENCE_CONTEXT_READERS`, the closed set, every member) answers ASKED FROM THE TARGET'S SIDE about the actor,
    through `violence_context_of`, the one reader: a challenge Record naming both that he holds; a warrant addressed to him naming the actor, or
    the actor in his seat's custody; a violent deed by the actor he saw done to him in his newest season; a war he has heard of putting the actor
    among his enemies; his own enmity toward the actor. No new reader. Person-side, no `World`: `target` is his frozen `PersonInterior`, read at
    its own `tick` and `claim_decay` (`fade_of`); `q` carries the world-stamped classes the `war` and `crime` readers read off the question a person answers
    (`Enemy`, `Detainee`), which the host stamps for him (`seam/wrappers/combat.py::combat_input`); `fx` the params registry `enmity` reads.
    [ASSUMPTION; medium; Jordan to correct; revert: the four readers the source names, without `enmity`] -- the source predates `enmity` and
    names "the four"; every reader is asked, so a reader added later is mirrored with no edit here.
    A CHALLENGE HE HAS READ COUNTS AS ONE HE HOLDS (B28.06/B37.15): the records handed to the readers are his held Records' claims plus his own
    reading (`document_read`) of every document his ledger knows as a `CHALLENGE_KIND` (`documents_known_as`) that he no longer holds -- so the
    challenger who served his challenge by `give` (the hold passes to the challenged man) still expects the man he called out. Only the duel
    reader reads that kind; the others see the held Records as before."""
    fade = fade_of(target)
    records = held_record_claims(target, *fade)
    held = {c.subject for c in records}
    read = (document_read(target, rid, *fade) for rid, kinds in documents_known_as(target).items()
            if CHALLENGE_KIND in kinds and rid not in held)
    records = records + [c for c in read if c is not None]
    return violence_context_of(target, q, actor_id, tuple(VIOLENCE_CONTEXT_READERS), records,
                               {"fade": fade, "fx": fx}) is not None


for _v, _ctx in VIOLENCE_CONTEXTS.items():
    if set(_ctx) - VIOLENCE_CONTEXT_READERS.keys() or not subject_is_opponent(VERB_TABLE[_v]):
        raise Forbidden(
            f"`rosters.yaml: violence_contexts` names {_v!r}: {list(_ctx)}, and either a context has no reader "
            f"({sorted(VIOLENCE_CONTEXT_READERS)}) or the row's subject is not its opponent", "rosters.yaml",
            needs="a verb contested against its subject, and contexts `decision/options.py` reads",
            law="CR-87 -- a violence decline narrows an attack on its subject by a context the actor holds")


def _check_context_terms(terms: dict) -> dict:
    """B15.08 (PHY_A A3): `rosters.yaml: context_terms` held to the readers, or import refuses naming the line -- each key a name in
    `VIOLENCE_CONTEXT_READERS`, the range `CONTEXT_KEY` carries. A function, so a test can plant a bad line and watch it refuse."""
    if set(terms) - VIOLENCE_CONTEXT_READERS.keys():
        raise Forbidden(
            f"`rosters.yaml: context_terms` names {sorted(set(terms) - VIOLENCE_CONTEXT_READERS.keys())}, which is no context reader "
            f"({sorted(VIOLENCE_CONTEXT_READERS)})", "rosters.yaml",
            needs="a context `decision/options.py::VIOLENCE_CONTEXT_READERS` reads",
            law="PHY_A A3 -- a fight's terms follow a context the decline can record on the Candidate")
    return terms


_check_context_terms(CONTEXT_TERMS)


# `project` is defined ONCE, here, and `choose.py` imports it: that module imports this one, never the reverse.
# `project`'s stated single owner is `data/pursuits.to_axes`; it is not moved here.


def project(p: Person, scar_shift: float = 0.0, **scar_read) -> dict:
    """A person's fifteen pursuit weights, in the seven-axis basis. `U3` / R-06a.

    ⚠⚠ **§F2's `conviction[axis]` IS COMPUTED, NOT LOOKED UP.** V2 §F2 spells
    `score(c) = Σ_axis conviction[axis] · alignment(c.verb, axis)`, and that indexing needs a
    person's convictions KEYED BY AXIS:

        conviction[axis]  :=  Σ_conv  p.pursuits[conv] · projection[conv][axis]

    and `Σ_axis` above is untouched. A person holds weights over the FIFTEEN pursuits; the projection is
    the only thing that knows about axes.

    ⚠ **THE MATRIX IS READ, NOT INVENTED** — `conviction_axis_matrix_v30.md` §2, with a per-cell
    rationale in its §3. That is the difference between this table and `alignment`, whose own note
    says of its cells *"a reason is not a citation"*. They multiply together, so which of the two
    is argued and which is cited is worth being able to see.

    ⚠ **A CONVICTION THE MATRIX DOES NOT LIST PROJECTS TO NOTHING, AND THAT IS THE SPARSE DEFAULT
    RATHER THAN A SILENT DROP.** `PROJECTION_DEFAULT_CELL` is the declared 0.0; the loader has
    already refused any conviction name outside the roster, so an unlisted pair here is a cell the
    data chose to leave sparse, not a typo that got through.

    ⚠ DELEGATED, NOT DUPLICATED. `data.pursuits.to_axes` is the one owner of *convictions → axes*,
    because a second caller does not have a `Person`: `data.cast.loyalty` projects a
    ROLE TEMPLATE's expected-conviction vector through the same 15×7. `to_axes` reads
    `data.verbs.PURSUIT_PROJECTION` at call time, so that is still the rebind that reaches here.

    ⚠ `scar_shift` is IN-08 H9's crisis reader (`Fixtures.scar_weight_shift`, `H-187`): the weights
    `to_axes` projects are `person_q.crisis_weights(p, scar_shift)` -- a pursuit whose scar count has
    reached threshold 2 gives weight to the others. `0`, the shipped control, hands `to_axes` the
    person's own `pursuits` untouched. `scar_read` is `hold=` and `mass=` (`Fixtures.scar_hold`, `scar_primary_mass`; `person_q.crisis_weights`'s): a reader that holds the
    fixtures passes both, so the shifted weights keep the shift among a person's primaries at `scar_hold: primary`, as the writer scars them (B10.07)."""
    return projected_axes(p, scar_shift, **scar_read)




def person_side_eligible(p: Person, row: "VerbRow") -> bool:
    """§F1 clause 2, PERSON-SIDE. `own | remit | hold | presence`, NEVER `capability`.

    A DISJUNCTION: `transfer` is eligible by `remit:issue` OR `own` OR `hold:<store>`, so one
    alternative admitting is enough and one alternative declining decides nothing.

    ⚠ **ONE OF THE FOUR KINDS DECLINES HERE: `presence:`. `remit:` ADMITS** (`13b`, `H-71`): the
    grant rides on the `hold` Tenure (`World._grant_remit` writes it at `add_tenure`,
    `Tenure.granted_acts` owns the shape) and the body below admits on `arg in t.granted_acts`.

    ⚠ THE DECLINING KIND NAMES ITS HOLE, and neither it nor any other branch admits on an
    unevaluable predicate -- that would be a silent fill off the register (`G1`) at the opposite
    polarity to §42.2, which sends zero evidence to the verdict AGAINST the thing measured. The
    resolver's `_eligible` still evaluates both, because it HAS a `World`; this is the person's
    reading, and the gap between the two readings is the finding.

      * `remit:<act>` -- ADMITS (closed 2026-09-18; not a declining kind): it needs the OFFICE's `remit_acts`, and #353 §11.1: "who holds an office
        is NOT a field on the office -- it is a `hold` Tenure, owned by the holder". Two holders
        of one office share one remit, so it is not the person's state to move; a SNAPSHOT of the
        office's remit is stamped onto the Tenure when the hold opens, so the person reads their
        own row and `choose` still receives no `World`.
      * `presence:<rung>` -- declined because the ARGUMENT IS A PLACEHOLDER naming a kind of
        rung rather than an id, which is `H-75`, and is the same reasoning the `hold:<store>`
        branch already carries one block below."""
    return _admitted_through(p, row, trace=True)[0]


def exercised_seat(p: Person, row: "Optional[VerbRow]") -> Optional[str]:
    """G3 -- THE SEAT A COMPUTED ACT EXERCISES, BY DEFAULT: the office id its
    `Act.via` carries, or `None`. The FIRST of `exercisable_seats`; `opening_set` forms the
    Candidate per seat where there are several, so this is the answer only for a person with one.

    `04 §B.9` gives `Act` a `via : SeatId?` and `04:350` asks purview of the seat exercised, so
    the act a person mints has to say which seat it is exercised through -- and only the person can
    say, because only the person's own Tenures are in scope here (AX-2). It is the seat through
    which `person_side_eligible` ADMITTED the verb, read by the SAME walk (`_admitted_through`) so
    the two cannot disagree: a `remit:` alternative admits through a live `hold` whose grant
    carries the act, and that hold's object is the seat. An `own` or `hold` alternative admits the
    person AS THEMSELVES, and no seat is exercised -- `kill / wound`, `release` mint with `via=None`,
    and so does `transfer` for a person whose seats grant no `issue` (its first alternative is
    `remit:issue` since `H-160` limit 1, so a holder of a seat granting `issue` WITH A RUNG gives
    THROUGH it, from its rung). The fold's `_eligible` then admits the same act through the same
    seat, so making `via` required there moves no computed act.

    ⚠ WHEN SEVERAL SEATS GRANT THE ACT (`H-134`) THIS IS ONLY THE FIRST: `opening_set` forms ONE
    Candidate per seat (`exercisable_seats`), the seat riding on it (`VIA` in its operands) to
    `Act.via` (`seat_of`), and the fold's gate asks that seat. The person cannot say which seat
    reaches a target (that needs the containment tree, which is not the person's state), so a seat
    that does not reach it is refused there. `confer` reaches it since IN-53: a computed `confer`
    names its office on `subject` (`loop/predicates.py::office_named_by`), formed only on an Office
    referent (`H-207`). `revoke` does not (D1): it declares no referent class and reads its office
    from the payload's `office` alone (`_req_revoke`), so a computed `revoke` stays refused at its
    precondition as at the base.
    Traces nothing: the admission it mirrors already traced. A verb on no row (`row is None` -- a
    hand-ranked candidate naming an invented verb) exercises nothing; the fold refuses the verb
    itself, and inventing a seat for it here would be a second answer."""
    seats = exercisable_seats(p, row)
    return seats[0] if seats else None


BENCH_STEM = "bench"      # the `requires` stem `determine` asks of the seat exercised


def exercisable_seats(p: Person, row: "Optional[VerbRow]") -> tuple:
    """EVERY SEAT THE ACT OF `row` CAN BE EXERCISED THROUGH, in the person's own Tenure order -- the
    live `hold`s granting any act the row's `remit:` alternatives name
    (`_admitted_through`), distinct by seat. `()` for an act exercised as oneself (an `own` or
    `hold` alternative admitted it, or nothing did) and for `row is None`; one seat for nearly
    everyone. `exercised_seat` is the first; `opening_set` forms a Candidate per seat when there are
    several (`H-134`). Traces nothing: the admission it mirrors already traced."""
    if row is None:
        return ()
    seats = _admitted_through(p, row, trace=False)[1]
    if row.verb == "declare" and len(seats) > 1:      # v19 WAR AND PEACE: the head of a power speaks for it through a seat of that power, never another's they also hold
        led = {org_faction("seat", t.object) for t in p.tenures if t.kind == "hold" and t.live and t.object in HEAD_SEATS}
        return tuple(s for s in seats if org_faction("seat", s) in led) or seats
    return seats


def seat_of(p: Person, c: Candidate) -> Optional[str]:
    """THE SEAT A CANDIDATE'S ACT IS EXERCISED THROUGH -- the one `pack_scenes` puts on `Act.via`.
    The seat `opening_set` formed it for where it chose among several (`VIA` in its operands); else
    `exercised_seat`'s, which is the only seat there is. One reader, so a Candidate and the act
    minted from it cannot name two seats.

    NONE FOR A HOLDER IN CUSTODY (B21.11, A-23): a live `detain` he owns suspends every seat he holds
    (`state/gate.py::_seat_grants`, asked by every remit-act basis and by `loop/resolve.py::_eligible`'s `remit:` branch, refuses
    the act through it), so his candidate names no seat: `opening_set` still forms it, the act mints with `via=None`, and the fold
    admits it only on an eligibility alternative that needs no seat. The seat's `hold` is untouched: custody suspends, it does not vacate.
    The reading is `state/carriers.py::in_custody`'s, over the person's own Tenures because a `decision/` reader holds no `World`."""
    if in_custody(p.tenures):
        return None
    seat = (c.operands or {}).get(VIA)
    return seat if seat is not None else exercised_seat(p, VERB_TABLE.get(c.verb))


def _granting_holds(p: Person, act: str, need_treasury: bool = False) -> tuple:
    """The seats of the person's OWN live `hold`s whose grant carries `act`, in Tenure order and
    distinct by seat (a person seated on one office twice is one seat) -- the one person-side
    reading of *which seats grant this* (`H-71` arm 2's snapshot). `()` for none.

    `need_treasury` is set for a row whose cell binds `from`: an act exercised through a seat gives
    from the seat's rung (`treasury_of`), so a seat whose grant carries no rung grants nothing such
    an act can be exercised through, and is passed over. Every reader of the seat (`opening_set`'s
    belief seat, `_operands`, `pack_scenes`' `via`) goes through here, so `via` and `from` agree."""
    return tuple(dict.fromkeys(
        t.object for t in p.tenures if t.kind == "hold" and t.live and act in t.granted_acts
        and (not need_treasury or t.seat_rung is not None)))


def _admitted_through(p: Person, row: "VerbRow", trace: bool) -> tuple:
    """`(admitted, seats)`: `person_side_eligible`'s walk over the row's DISJUNCTION, once, for both
    of its readers -- the FIRST alternative that admits decides, and `seats` are the offices it
    admitted through (`()` unless that alternative was `remit:`; every seat granting any act the row's
    `remit:` alternatives name, the first act's seats first). `trace=False` is `exercisable_seats`' reading of a verb the first reading already
    traced, so the trace records each decline once.
    The declines are held and traced only when NO alternative admits, so a person a later
    alternative admits leaves no note that the verb declined."""
    need_treasury = None                    # read only by the `remit` branch; computed there, once
    pending: list = []                      # this walk's decline notes, traced only on (False, ())
    for alt in row.eligibility:
        kind, _, raw = alt.partition(":")
        kind, raw = kind.strip(), raw.strip()
        # A `<...>` argument is a PLACEHOLDER naming a KIND of object (`hold:<store>`), not an id.
        # Keeping the distinction is what lets the `hold` branch below refuse to guess.
        placeholder = raw.startswith("<") and raw.endswith(">")
        arg = raw.strip("<>")
        if kind not in ELIGIBILITY_KINDS:
            raise Forbidden(
                f"eligibility kind {kind!r} is not in the eligibility_kinds roster", "§E4",
                needs="one of the four; `capability` GATES NOTHING (#353 §9.2)",
                law="#353 §9.2 -- 'capability supplies dice and GATES NOTHING'. A fifth kind is a "
                    "new way to make a verb unavailable and needs a ruling, not a table edit")
        if kind == "own":
            return (True, ())
        if kind == "hold":
            # ⚠ THE ARGUMENT IS COMPARED. It was parsed and thrown away, so `transfer`'s
            # `hold:<store>` and `destroy_record`'s `hold:<record>` admitted anyone holding ANY
            # office -- an OVER-admission, which `G4` makes a defect of equal weight to an
            # over-refusal. `<store>`/`<record>` are PLACEHOLDERS naming a kind of object, not
            # ids, so a placeholder cannot be matched against a Tenure's `object` and this
            # DECLINES rather than guessing which store the act meant: that binding is `H-75`.
            if not raw:                       # bare `hold` -- holding anything admits
                if any(t.kind == "hold" and t.live for t in p.tenures):
                    return (True, ())
            elif not placeholder:             # a literal object id
                if any(t.kind == "hold" and t.live and t.object == arg for t in p.tenures):
                    return (True, ())
            elif trace:
                pending.append(f"`hold:<{arg}>` names an object KIND, not an id (H-75); "
                               f"{row.verb!r} declines rather than admitting on any held object")
        # `remit` and `presence` decline: see the docstring. TRACE records the decline so the
        # count is measurable rather than inferred from a verb's absence.
        elif kind == "remit":
            # ⚠ `H-71` CLOSED HERE, arm 2. The grant rides on the Tenure: `World._grant_remit`
            # stamps the office's remit acts into the `hold` Tenure's `payload` at the ONE writer,
            # and `Tenure.granted_acts` owns the shape both sides read. So the holder's own state
            # answers this, `choose` still receives no `World`, and `AX-2` is untouched.
            # A placeholder is not matched, for the same reason `hold:<store>` refuses: `<act>`
            # names a KIND of act, not one, and admitting on it would be the over-admission `G4`
            # weighs equally with an over-refusal. Every live `remit:` cell in `verb_table.yaml`
            # is a literal (`remit:issue`, `remit:confer`), so this refuses nothing that exists.
            # G3: the hold that grants it IS the seat exercised -- returned, not just found.
            # `H-134`: ALL of them, so `opening_set` can form the Candidate per seat.
            # A row binding `from` gives from the seat's rung when exercised through one
            # (`_granting_holds`).
            if need_treasury is None:
                need_treasury = (row.requires_typed is not None
                                 and "from" in row.requires_typed.operands())
            granting = lambda act: tuple(s for s in _granting_holds(p, act, need_treasury) if seat_opens(s, act, row.verb))
            seats = granting(arg) if arg and not placeholder else ()
            if seats:
                # a row naming two remit acts is admitted through every seat that grants either, not only the first act's (v19 SIEGES: `seize_place`)
                seats = tuple(dict.fromkeys(seats + tuple(x for other in row.eligibility if other.partition(":")[0].strip() == "remit"
                                                          for x in granting(other.partition(":")[2].strip()))))
                return (True, seats)
            if not trace:
                continue
            if placeholder:
                pending.append(f"`remit:<{arg}>` names an ACT KIND, not an act (H-75); "
                               f"{row.verb!r} declines rather than admitting on any granted remit")
            elif not arg:
                pending.append(f"bare `remit` names no act; {row.verb!r} declines")
            else:
                pending.append(f"`remit:{arg}` not granted on any live `hold` this person holds; "
                               f"{row.verb!r} declines")
        elif kind == "presence" and trace:
            pending.append(f"`presence:` eligibility is unevaluable person-side (H-33, the "
                           f"presence index); {row.verb!r} declines rather than admitting")
    for note in pending:
        TRACE.note(note)
    return (False, ())


def treasury_of(p: Person, seat: str) -> Optional[str]:
    """WHERE A HOLDER GIVES FROM WHEN HE GIVES THROUGH HIS SEAT: the seat's rung, its TREASURY (the
    retirement plan's G2, *"treasury = `Rung.stores` at the office's own rung"*), read off the
    person's OWN live `hold` on `seat` (`Tenure.seat_rung`, the grant's snapshot, `H-71` arm 2's
    shape). `None` for a seat he does not hold or a rungless seat, which has no treasury -- and the
    computed path never asks it of a rungless seat when the row binds `from` (`_granting_holds`'s
    `need_treasury` passes such a seat over, so the act is exercised as himself).

    `H-160` limit 1 / `H-158` [ASSUMPTION; medium; Jordan to correct; revert: a ruling that an `own`
    verb may be exercised through a seat]: `containing_rung_of`'s *where the actor is* stays the
    answer for an act exercised AS HIMSELF; an act exercised THROUGH A SEAT (`seat_of`: the seat
    `opening_set` formed the Candidate for, `exercised_seat`'s for one seat) gives from the seat's rung, because that is where the seat's
    matter is, and `loop/effects_economy.py::_renewals` already reads a payment of upkeep as exactly
    that (`seat.rung == from`). One rule for both positions of the actor, no verb named."""
    return next((t.seat_rung for t in p.tenures
                 if t.kind == "hold" and t.live and t.object == seat), None)


def _claim_by_id(p: Person, claim_id) -> Optional["Claim"]:
    """THE ONE CLAIM IN `p`'S OWN LEDGER WITH THIS ID, or `None`. `store_kind_of` and
    `_from_content_claim` (both below) each look a claim up by `q.about` before reading its
    predicate -- this is that lookup, factored once so it is not two loops over `p.ledger` written
    the same way. §20's constraint (a person's own ledger, never the world) lives at the call
    site, not here: this takes the ledger it is handed."""
    for c in p.ledger:
        if c.id == claim_id:
            return c
    return None


def store_kind_of(p: Person, q: "Question", subject=None) -> Optional[str]:
    """The matter kind THE QUESTION IS ABOUT, from the person's own ledger. `None` if it says none.

    `subject` (B11F1.08, D-9 (b)): the candidate's own referent. Given, the claim must be ABOUT it: a claim about another place names no kind for this one, so `None` (the fixture answers).
    `None` (no referent named) reads the claim whatever it is about, as before.

    `q.about` is the originating object's id; for §F1's Q2 (`claim_landed`) that is a Claim in
    THIS person's ledger, and a claim whose predicate is `stores:<kind>` names a kind. The
    predicate is the one the grammar DERIVES (`f"{scalar}:{key}"`, `Observation`'s docstring), so
    this reads the same namespace `belief_contradicts` reads and the write side has a name to aim
    at -- which is `H-116`'s other half and is `W-B`, not this item.

    ⚠ PERSON-SIDE, AND THE LEDGER IS THE REASON IT CAN BE. §20: claims live in the holder's own
    ledger and nobody else may read it. Looking `q.about` up in the WORLD would make this a
    resolver read wearing a person's signature."""
    if q is None or not q.about:
        return None
    c = _claim_by_id(p, q.about)
    if c is None or (subject is not None and c.subject != subject):
        return None
    # `stores` is `transfer`'s own `scalar:`, and `f"{scalar}:{key}"` is how `Observation`
    # derives the predicate -- so this reads the namespace the cell writes rather than a
    # second vocabulary. A claim about anything else names no matter kind.
    stem, sep, arg = str(c.predicate).partition(":")
    return arg if sep and arg and stem == "stores" else None


def _from_content_claim(p: Person, q: "Question", name: str):
    """AN OPERAND READ OFF A HELD (or merely witnessed) WRIT -- position `15c`, r2
    `02_THE_WRIT_AND_THE_WORD.md` §A.13: *"the operands are the WRIT's, not the fixtures'."*
    Modelled on `store_kind_of`, one paragraph above: both read a claim by `q.about`, never by
    the referent, because a document's content is what the PERSON HOLDING IT believes, and
    `AX-2` puts a belief nowhere else (§20) -- `subject`/the referent is a different fact and
    stays on its own branch below.

    `None` when `q.about` names no claim in `p`'s own ledger, the claim's predicate does not
    start `content:`, or its kind maps nothing for `name` (`_content_answer`). ⚠ THE MAP IS PER
    KIND (`rosters.yaml: record_sourced_operands`). ⚠ AND `subject` IS NEVER ASKED HERE, though both
    kinds map it: on a question about a document the act is about the document itself, so
    `_derive_operand` answers `subject` with the referent before it reaches this reader. A HELD
    Record answers `subject` too, through `held_record_claims` (`_derive_operand`'s `held=`).

    ⚠ A SINGLETON LIST COLLAPSES TO ITS ONE ID; ANY OTHER COUNT DECLINES. `to`'s writ-side type
    is `[PersonId|OfficeId]` (r2 §A.3) -- a LIST, because a document may address several people
    -- but every operand this vocabulary carries is a SCALAR (`_derive_operand`'s own
    `to`/`subject`/`site` branches, `_eff_transfer`'s single `w.rungs.get(...)`). Returning the
    raw tuple would form `petition`/`transfer` Candidates carrying it verbatim -- each one UNABLE
    TO EVER RESOLVE, because `w.persons`/
    `w.rungs` key on strings and a tuple matches nothing there, EVEN WHEN the sole named
    addressee genuinely exists. That would be the instrument inventing a NEW way to refuse an act
    for a reason that is not there (§42.2's polarity), on top of the ones the design already has.
    Naming WHICH of several addressees a scalar operand means is a choice nobody has ruled --
    `ID-13`'s `floor` precedent -- so more than one, or none, declines exactly as an unreadable
    floor does; exactly one is not a choice at all, so it is not held back."""
    if q is None or not q.about:
        return None
    return _content_answer(_claim_by_id(p, q.about), name)


def _content_key(c: "Claim", name: str) -> Optional[str]:
    """THE CONTENT KEY `c`'S KIND MAPS FOR OPERAND `name` (`rosters.yaml: record_sourced_operands`), or `None` where its kind maps nothing for `name`. The one lookup of the map:
    `_content_answer` reads the key's value, and `_derive_operand`'s held branch asks whether a mapped key is empty (B26.05)."""
    return RECORD_SOURCED_OPERANDS.get(content_kind(c), {}).get(name)


def _content_answer(c: Optional["Claim"], name: str):
    """WHAT A DOCUMENT'S CONTENT CLAIM ANSWERS FOR OPERAND `name`, or `None` -- plan position IN-10
    (#453 §10.1). Read through `rosters.yaml: record_sourced_operands`, PER KIND: the claim's kind
    (`content:<kind>`) maps `name` to one of its own content keys, and that key's value is the
    answer. `None` when `c` is no content claim, its kind maps nothing for `name`, or the key is
    absent. A singleton id list collapses to its one id and any other count declines
    (`_from_content_claim`'s docstring). The one reader of the map, for both
    channels (`_from_content_claim`, `_derive_operand`'s `held=`)."""
    said = None if c is None else content_said(c)   # `person_q`'s one reader of the claim's shape
    if said is None:
        return None
    key = _content_key(c, name)
    if key is None:
        return None
    v = said.get(key)
    if isinstance(v, tuple):
        return v[0] if len(v) == 1 else None
    return v


# Every operand name SOME record kind answers -- derived from the roster, never listed (the
# `test_jordan_no_definition_is_hardcoded_in_a_body` (retired) finding at `_derive_operand`'s document branch).
_RECORD_ANSWERABLE = frozenset(n for m in RECORD_SOURCED_OPERANDS.values() for n in m)


def _held_objects(p: Person) -> frozenset:
    """The ids of what `p` holds: the objects of his own live `hold` Tenures (an edge is owned by its
    subject, so this reads his `tenures`, never an index over every edge)."""
    return frozenset(t.object for t in p.tenures if t.kind == "hold" and t.live)


def held_record_claims(p: Person, tick: int = 0, decay: int = 0) -> list:
    """THE CONTENT CLAIMS OF THE RECORDS `p` HOLDS -- plan position IN-10, #453 §10.1's *"held
    Records"*: for each of `p`'s OWN live `hold` Tenures, the newest `content:<kind>` claim on its
    object in `p`'s OWN ledger, where `rosters.yaml: record_sourced_operands` maps that kind. In
    tenure order, one per held Record. Person-side and World-free (`AX-2`): the person's own Tenures
    and own ledger, never the Record itself -- a Record held but never read answers nothing.

    WHAT IT IS FOR: `_derive_operand(..., held=c)` answers an operand off one of these, `subject`
    included -- the act is about what the document SAYS (a dispensation's `terms`) -- and
    `operand_bags` forms one bag per such claim whose `terms` is the referent (its docstring)."""
    held = [t.object for t in p.tenures if t.kind == "hold" and t.live]       # TENURE ORDER (below)
    if not held:
        return []
    # NEWEST BY `LedgerReader._best`'s comparator, the one owner of *most recent, then most
    # confident* (strict `>`, first found wins a tie) -- not a second ladder.
    held_set = set(held)
    pool = [c for c in p.ledger if c.subject in held_set]
    out = []
    for o in dict.fromkeys(held):
        c = LedgerReader([c for c in pool if c.subject == o and content_said(c) is not None
                          and content_kind(c) in RECORD_SOURCED_OPERANDS], tick=tick, decay=decay).belief_among()
        if c is not None:
            out.append(c)
    return out


def document_read(p: Person, rid, tick: int = 0, decay: int = 0) -> Optional["Claim"]:
    """`p`'s OWN READING OF DOCUMENT `rid`: the newest `content:<kind>` claim on it in his ledger (`LedgerReader`'s
    comparator, `held_record_claims`' rule), whether he holds the Record or only read it made before him; `None`
    where he holds no reading. Person-side and World-free (AX-2)."""
    return LedgerReader([c for c in _filed(p.ledger).papers.get(rid, ()) if content_said(c) is not None
                         and content_kind(c) in RECORD_SOURCED_OPERANDS], tick=tick, decay=decay).belief_among()


def addressed_terms(p: Person, kind: str, tick: int = 0, decay: int = 0) -> tuple:
    """THE `subject` (A DISPENSATION'S `terms`) OF EACH WARRANT (`is_warrant`) OF `kind` THAT `p`'S OWN LEDGER READS AS ADDRESSED TO HIM -- B29.01
    (`14_VERBS_PHYSICAL_A` A1), the person-side twin of `world_q.addressed_records`' reading: the newest `content:<kind>` claim on each
    document (`document_read`, held or only heard), kept where its addressee list names him (`person_q.addressed_to`, the one owner of the
    test), answered through `record_sourced_operands`' `subject` key. The document may stay in its maker's hand: `loop/witness.py` deposits
    its content to an addressee who witnessed the making or was told. Person-side and World-free (AX-2); in the ledger's order, one per document."""
    out = []
    rids = dict.fromkeys(c.subject for c in _filed(p.ledger).contents if content_kind(c) == kind)
    false = doubted(p.ledger) if rids else ()     # a paper he knows is forged names nothing to him (his own forgery too)
    for rid in (r for r in rids if r not in false):
        c = document_read(p, rid, tick, decay)
        if c is not None and content_kind(c) == kind and is_warrant(kind, content_said(c)) and addressed_to(content_said(c), p.id):
            t = _content_answer(c, "subject")
            if t is not None:
                out.append(t)
    return tuple(out)


def documents_known_as(p: Person) -> dict:
    """WHAT `p`'s OWN LEDGER SAYS EACH DOCUMENT IS: `{record id: frozenset of kinds}` over every `content:<kind>` claim
    he holds (`person_q.content_kind`, the one reader of the stem). Person-side and World-free (AX-2): what a document
    is, to him, is what his reading of it says (B11 lane A, `opening_set`'s sub-kind rule). A document he holds no
    reading of is absent: its kind is unknown to him."""
    out: dict = {}
    for c in p.ledger:
        k = content_kind(c)
        if k is not None:
            out[c.subject] = out.get(c.subject, frozenset()) | {k}
    return out


_WORKS_PLAN_KEY = "plan"       # a works' content key naming what it makes (`rosters.yaml: record_kinds` `works: [plan, at]`; `world_q.works_target` reads the same)


def works_plan_read(p: Person, rid: str, kinds: frozenset, tick: int = 0, decay: int = 0) -> Optional[str]:
    """THE PLAN OF DOCUMENT `rid` AS `p`'S OWN LEDGER READS IT (B12c.19): the `plan` of his newest `content:<kind>` claim on it, for a `kind` in `kinds` (the row's own sub-kinds,
    `RECORD_SUBKINDS_BY_VERB`), `LedgerReader`'s comparator as `document_read`'s; `None` where he holds no reading, or none that names a plan. Person-side and World-free (AX-2)."""
    c = LedgerReader([c for c in p.ledger if c.subject == rid and content_kind(c) in kinds and content_said(c) is not None],
                     tick=tick, decay=decay).belief_among()
    said = content_said(c) if c is not None else None
    plan = said.get(_WORKS_PLAN_KEY) if said else None
    return plan if isinstance(plan, str) else None


def holds_own_document(p: Person, kind: str, window: Optional[tuple] = None) -> bool:
    """DOES `p` HOLD A DOCUMENT OF `kind` WHOSE CONTENT NAMES HIM? -- v9 IN-12 step 10, the read
    `rosters.yaml: held_document_declines` declines a verb on (`conceal` while a cover is held). Person-side
    and World-free (`AX-2`), `held_record_claims`' sources: his OWN live `hold` Tenures and the
    `content:<kind>` claims his OWN ledger holds on their objects (`loop/witness.py`'s content deposit to
    a new holder), read through `person_q.content_kind` / `content_said`. A Record held and never read
    answers nothing. "Names him" is any content value equal to his id: the kind's keys are the roster's,
    and none is spelt here.

    B28.06 step 4 (*"a second challenge on the same `to` while one is LIVE"*): A HELD CHALLENGE IS LIVE UNTIL HIS OWN LEDGER SAYS IT
    WAS ANSWERED -- a claim on the Record of a kind that answers it (`CHALLENGE_ANSWER_KINDS`: the `accept`, his own or witnessed,
    which a duel fought on it, and so a spent one, always carries), or a `challenge.over` claim on the Record
    (WITNESS's decline, deposited beside `challenge.declined`, whose subject is the challenged, not the paper).
    An answered or declined challenge he still holds declines nothing, nor, with `window` `(this tick, the answer window)`, one he read longer ago than the window: a paper whose other
    party died, or never heard it spoken, is never answered nor declined. Read off his own ledger: World-free, as above."""
    held = _held_objects(p)
    if not held:
        return False
    for c in p.ledger:
        if c.subject not in held or content_kind(c) != kind:
            continue
        said = content_said(c)
        if said and any(v == p.id or (isinstance(v, tuple) and p.id in v) for v in said.values()) and not _challenge_answered(p, c, said, window):
            return True
    return False


def _challenge_answered(p: Person, read: Claim, said: dict, window: Optional[tuple] = None) -> bool:
    """IS THE HELD DOCUMENT `p` READ AS `read` (a `content:<kind>` claim) AN ANSWERED CHALLENGE, by his own ledger (`holds_own_document`'s B28.06
    step 4)? `False` for any other kind: only a challenge is answered.

    Each claim read names the Record, so declining one man's challenge leaves another's standing (v19 DUELS, DUEL-009)."""
    if content_kind(read) != CHALLENGE_KIND:
        return False
    first = min(c.when for c in p.ledger if c.subject == read.subject and content_kind(c) == CHALLENGE_KIND)
    if window is not None and window[0] > first + window[1]:
        return True
    # WAR/1: A CALL-OUT LAUGHED OFF (`challenge.failed`) IS CLOSED TO ITS HOLDER -- it reads declined to no one, so without this he would call out nobody again.
    return any(c.subject == read.subject and (c.predicate in CHALLENGE_ANSWER_KINDS or c.predicate in ("challenge.failed", CHALLENGE_OVER)) for c in p.ledger)


def _from_shortfall_claim(p: Person, q: "Question", name: str, subject=None):
    """AN OPERAND READ OFF A HELD SHORTFALL CLAIM. Plan position `19d`, the retirement plan's G3:
    *"wiring the existing `transfer` verb's operands from a shortfall claim"*. The claim is
    `(rung, "shortfall:<kind>", units)`. MATTER records it on the write of a larder its draw ran
    dry with a mouth unfed, as `demanded - delivered` over the rung's subtree
    (`queries/world_q.py`), and WITNESS deposits it into those who saw that write. So a person
    asked about it knows WHICH matter the place lacks and HOW MUCH. This reads the two:
      * `kind`   -- the predicate's argument (`store_kind_of`'s own move, one stem over);
      * `amount` -- the claim's value, when it is a positive whole number of units.
    Both are read by `q.about` from `p`'s OWN ledger, never by the referent, on
    `_from_content_claim`'s precedent (§20, `AX-2`).

    `subject` (B11F1.08, D-9 (b)) is the CANDIDATE'S OWN REFERENT. Where the claim `q.about` names is about some other rung, the head question is not about the candidate's referent
    and its claim is not the candidate's need: the operand is read off the newest shortfall claim about `subject` instead (`_from_shortfall_about`, the one reader of that claim for a
    referent). `None` reads `q.about`'s claim whatever it is about, as before; a claim `q.about` is ABOUT `subject` reads exactly as before.

    ⚠ `to` IS NOT READ HERE. For a `claim_landed` question the referent IS the claim's subject, so
    the referent rule already binds `to` to the drained rung (`rosters.yaml:
    shortfall_sourced_operands`' note). ⚠ `from` IS NOT READ HERE EITHER. The giver gives from where
    they stand (`containing_rung_of`), or through a seat from the seat's own rung (`treasury_of`,
    `H-160` limit 1), for r2 §A.13's reason: a claim about somewhere else must not reach into a
    larder the actor neither stands in nor holds the seat of.

    ⚠ `None` IS SILENT BY DESIGN. It means no claim by `q.about` in `p`'s own ledger, a predicate
    that is not `shortfall:<kind>`, or an amount that is not a positive whole number, and the caller
    falls through to `store_kind_of`/the fixtures exactly as before. A drifted retelling (`15b`'s
    `_told_value`) stays positive by construction: it preserves sign and never crosses zero. So a
    rumour can misstate how short a place is, and it can never turn the shortfall into a surplus.

    REJECTED SHAPES, each for a reason:
      * A `content:` WRIT CARRYING `kind`/`amount` (`15c`'s reader, a new record kind). The writ is
        a document someone ISSUES. Here nobody asks: the larder ran dry and a witness saw it.
        Minting a document for a fact nobody authored is the automatic promotion S36.1 forbids
        (probe `F19`'s law).
      * THE `stores:<kind>` OBSERVATION `store_kind_of` already reads. That is a store LEVEL. A
        level is not a lack: a larder at 30 is plenty for three mouths and a famine for thirty, and
        a person cannot know the mouths (`demanded` is a world read).
      * THE PER-PERSON SHORTFALL, as witnessed through item 3b's `body.changed`.
        (`World._subsistence_shortfall` is no claim at all; the loop reads it only as `short_before`, B12b.40, and of the person himself in `world_q.uprooted`.) That claim is about
        a PERSON, so its referent is no rung and a transfer to it refuses (`_eff_transfer`: no
        rung, no transfer). It carries no kind or amount either (`value` is `True`). It is also the
        per-person scale `ED-IN-0255` ruled away from: *"i don't think having lords and guild
        members etc worry about subsistence is worthwhile"*, *"it's a territorial issue"*."""
    if q is None or not q.about:
        return None
    c = _claim_by_id(p, q.about)
    if c is None:
        return None
    if subject is not None and c.subject != subject:
        return _from_shortfall_about(p, subject, name)
    stem, sep, kind = str(c.predicate).partition(":")
    if not sep or not kind or stem != SHORTFALL_PREDICATE:
        return None
    if name == "kind":
        return kind
    if name == "amount":
        v = c.value
        ok = isinstance(v, int) and not isinstance(v, bool) and v > 0
        return v if ok else None
    return None


def _from_shortfall_about(p: Person, rung, name: str, only: Optional[str] = None):
    """AN OPERAND READ OFF THE NEWEST SHORTFALL CLAIM ABOUT `rung`, A PLACE STAMPED AS NEEDY (B12c.12, `14_VERBS_MATERIAL_B` §2 "Formation": *"`kind` and `amount` are read from the newest
    shortfall claim about the bound `to`"*). `_from_shortfall_claim`'s reading, keyed on the rung instead of on the claim `q.about` names: a classed row's subject rides the question
    without being what it is about, so that reader answers it nothing and its operands were the fixtures'. Newest by `(when, lap, ledger position)`, `wounded_with`'s rule, among the
    claims `(rung, "shortfall:<kind>", n)` in `p`'s OWN ledger; `kind` is its predicate's argument and `amount` its value where that is a positive whole number. `None` is silent, as there:
    no such claim (a rung stamped for a works or an obligee, or an empty larder), or an amount that is no positive whole number, and the caller falls through to the fixtures.
    [ASSUMPTION; medium; Jordan to correct; revert: drop the amount from the key, which leaves ledger position -- the kinds' sorted order, so the LAST kind alphabetically -- to decide]
    MATTER records every kind a larder ran short of in one write, so its claims share `(when, lap)` and "newest" alone cannot choose among them: THE LARGER SHORTFALL IS THE NEWER NEED,
    then ledger position. Without it the scarce world's steward sends salt (8) every season and grain (15 short) never (F-SE-04's "one kind, once"). `only` narrows to the claims of that one kind (the amount a levy of it asks)."""
    best = None
    for i, c in enumerate(p.ledger):
        stem, sep, kind = str(c.predicate).partition(":")
        if c.subject == rung and sep and kind and stem == SHORTFALL_PREDICATE and only in (None, kind):
            n = c.value if isinstance(c.value, int) and not isinstance(c.value, bool) else 0
            if best is None or (c.when, c.lap, n, i) > best[0]:
                best = ((c.when, c.lap, n, i), kind, c.value)
    if best is None:
        return None
    if name == "kind":
        return best[1]
    v = best[2]
    return v if isinstance(v, int) and not isinstance(v, bool) and v > 0 else None


def _newest_stores(p: Person, rung, fx, since: Optional[tuple] = None) -> dict:
    """WHAT `p`'S OWN LEDGER LAST SAID `rung` HOLDS, per kind: `{kind: units}` from the newest claim `(rung, "stores:<kind>", units)` for each kind, by the time it speaks of (`person_q.stores_said`; `world_q.places_in_need`'s
    rule, and its caveat: position is not arrival order), of those no older than `since` `(when, lap)`. A value that is no whole number is left out (the claim says nothing a quantity can be read off). Person-side: his ledger and nothing else."""
    return {k: v for k, v in stores_said(p, rung, fx, since).items() if isinstance(v, int) and not isinstance(v, bool)}


def _giving_store(p: Person, seat: Optional[str]) -> Optional[str]:
    """v19 TRADE: THE STORE A PERSON CAN GIVE FROM: the treasury of the seat the act is exercised through; else where he stands if he lives there or holds it, else his home."""
    if in_custody(p.tenures):      # a detained man keeps his home's store and no other (`world_q.keeps_store`)
        return lives_in(p)
    if seat is not None:
        return treasury_of(p, seat)
    here = containing_rung_of(p)
    if here is None:      # nowhere, so nothing to give from
        return None
    return here if any(t.live and t.kind in ("hold", "reside") and (t.object == here or town_lands().get(t.object) == here) for t in p.tenures) else lives_in(p)


def _derive_operand(p: Person, name: str, q: "Question", subject, fx: "Fixtures",
                    seat: Optional[str] = None, held: Optional["Claim"] = None,
                    on_referent: bool = True, shortfall_sourced: bool = False, takes_subject: bool = False):
    """ONE OPERAND, FROM THE PERSON'S OWN STATE. `None` means THIS PERSON CANNOT SUPPLY IT.

    `on_referent` is False when the ROW forms on a classed referent (`not VerbRow.referent_class`,
    passed by `_operands`): such a row's subject rides the question without being what it is about,
    so the three readers of the claim `q.about` names (the document, the shortfall,
    `store_kind_of`) answer nothing for it -- even when the same id is ALSO one of `q.referents`.

    `shortfall_sourced` (B12c.12; `VerbRow.shortfall_sourced`) is True for a CLASSED row that reads `kind` and `amount` off the newest shortfall claim about its referent
    (`_from_shortfall_about`), the readers of `q.about` below being silent for it.

    `held` (plan position IN-10, #453 §10.1) is the content claim of a Record the person HOLDS
    (`held_record_claims`), or `None`. When given it answers FIRST, for every name its kind maps in
    `rosters.yaml: record_sourced_operands` -- `subject` included: a held dispensation's `terms`
    answers `subject`, the act being about what the document says, and its addressee `to`. Without
    it nothing below moves.

    `seat` is the seat the act will be exercised through (`seat_of`), `None` for an act the
    person performs as himself. It moves `from` (and, for a row that takes from its subject, `amount`: what that rung is short of): through a seat, the giver gives from
    the seat's rung (`treasury_of`, `H-160` limit 1); as himself, from where he stands.

    ⚠ THE CHAIN IS NOT THE ROUTER `G2` FORBIDS, on `WorldReader.read`'s own precedent. It
    enumerates the CLOSED OPERAND VOCABULARY -- `rosters.yaml: requires_operands`, where an
    unrostered one already refuses at load -- and not verbs, entities or outcomes. There
    is no shape to forbid instead: each name is a different question, and a per-verb table
    would be the special case `G2` is actually about.

    THE RULE IT IMPLEMENTS, stated once so the branches are readable as one decision rather than
    eight: AN OPERAND NAMING WHAT THE ACT IS ABOUT BINDS THE QUESTION'S REFERENT; AN OPERAND
    NAMING THE ACTOR'S OWN POSITION BINDS THE ACTOR'S OWN STATE; AN OPERAND THE DESIGN SUPPLIES NO
    VALUE FOR IS A FIXTURE. That is why `subject`, `to` and `site` all bind the referent and are
    not one name -- the cells name them differently because they mean different things TO THE
    VERB, and the person answers all three the same way, with the thing they were asked about.

    ⚠ POSITION `15c` ADDS A FOURTH READING: AN OPERAND THE DOCUMENT THE QUESTION IS ABOUT ANSWERS
    BINDS THE DOCUMENT, not the referent and not the fixture. `15c` asked it for `to`/`kind`/`amount`
    (r2 §A.13: *"the executor's act is `transfer`, whose operands -- `from`, `to`, `kind`, `amount`
    -- are all in the closed eight"*); since IN-10 the names are the document's kind's, per
    `rosters.yaml: record_sourced_operands`, and only `to` resolves on a question (`subject` stays
    the referent; a HELD Record answers it, through `held=`). `from` is DELIBERATELY EXCLUDED
    from this check: r2's own ruling keeps *where you are* off the writ (*"a writ that could name
    `from` would let a Duke's document reach into a larder the executor is not standing in"*), so
    it stays on `containing_rung_of` alone, below. `at` -- the writ's OWN place of discharge -- is
    also excluded here, and DELIBERATELY: `at` is not (and r2 rules it must not become, *"I do not
    coin a ninth operand"*) a member of `requires_operands`, so no typed cell can ever ask
    `operands_for` for it and `_derive_operand` is never called with `name == "at"` at all -- a
    branch here would be dead code no test could reach (`ID-13`). `13f`/`19`/`19b`/`found` are
    where a NEW verb cell earns `at` a roster place, if one ever needs to bind it directly; this
    position supplies the READER those positions build on, not the roster edit.

    ⚠ POSITION `19d` ADDS A FIFTH SOURCE, FOR TWO NAMES: `kind` and `amount` are read off a held
    SHORTFALL claim (`_from_shortfall_claim`), ahead of `store_kind_of` and the fixtures. `to` is
    not among them, because a shortfall claim's subject already IS the question's referent.

    ⚠ S5 (round-1 `01_THE_BUILD_ORDER.md`, row S5): this widening adds no fifth carrier.
    `beneficiary_kinds` (`rosters.yaml`) stays four members (`actor, subject, to, none`) --
    CAT-2 closed the beneficiary as a STATIC verb-table column resolving to a carrier the
    Candidate already holds, never a new operand name, so `beneficiary_of(p, c)` inherits nothing
    new to read from this branch.

    ⚠ THE REFERENT IS WORLD-SOURCED, AND THAT IS §F1'S OWN SHAPE RATHER THAN A WIDENING OF IT.
    One of the two question sources reads the world directly (`questions_for` Q4 `need`
    from `w.propositions`); Q2 `claim_landed` is ledger-sourced -- `for c in p.ledger` -- but
    ADMITTED through `reach`/`place_of` (`queries/world_q.py`, position `11a`), which read
    world state (`w.tenures`, `w.offices`, `w.rungs`) to decide whether the person may be ASKED
    about a claim their own ledger already holds. `W-C` promotes that referent from *which Candidate forms* to *an operand of the
    minted act*. §F1 states the derivation in terms -- `subject ∈ referents(q)`, "what the
    question is ABOUT" -- and puts the epistemic constraint in a DIFFERENT clause: `requires(verb)
    not KNOWN-false FROM p's OWN CLAIMS`, with its own warning that softening THAT clause is the
    breach. So the belief filter is on the requirement, never on the referent; and `to`/`site` are
    the referent under the two other names the closed operand vocabulary has for it, not a second
    channel.
    Two things make the promotion safe rather than merely licensed, and both are properties of
    code above rather than of this paragraph. (a) EVERY SOURCE IS ADDRESSED TO THE PERSON: Q2
    reads their own ledger, filtered by `reach(w, p)` -- never another person's, and never widening
    who WITNESSED (`01` §A.4.4) -- and Q4 is their own live `commit`. A person cannot be handed a
    referent they have no reach to. (b) THE REFERENT PROPOSES AND THE FOLD DISPOSES: naming a
    receiver is not moving matter to it. `_eff_transfer` returns nothing when a
    side is no rung and the fold emits `transfer.refused`; `move`'s `contain_path` cell reads
    UNKNOWN off the world and `contain_ascends` blocks a sibling -- so world-sourced ids do not
    DECIDE where matter goes.

    ⚠ AN OPERAND WITH NO BRANCH DECLINES, AND `floor` IS THE LIVE CASE. §12.1's floors are
    per-SITE-KIND (`band_floors`), and person-side there is no way to learn a site's kind without
    `w.sites` -- so a person cannot name the floor, and a cell binding `floor` as an OPERAND would
    form no Candidate and say so in the trace. No live cell does. Declining is
    therefore the honest branch AND the one with nothing dead behind it (`ID-13`) -- the
    alternative, `min` over every kind's floors, is a number nobody chose."""
    if name == "actor":
        return p.id
    # v12 B25.06 (S2B §1): THE MOOD AN UTTERANCE IS SPOKEN IN is `rosters.yaml: utter_mood_by_source`'s for the question's source (`claim_landed` HOLDS, `need` OUGHT),
    # and `None` -- this person cannot supply it, so no Candidate forms -- for a source with no row. No branch on the verb: any row carrying a `mood` gets it.
    if name == MOOD_OPERAND:
        return UTTER_MOOD_BY_SOURCE.get(q.source)
    # v12 B25.14 (S2C §3): THE TOPIC AN INTERVIEW ASKS ABOUT (`on`) is the subject of the claim of his own his question is about (`q.about`), else the person
    # questioned (`subject`). No free choice and no `requires_operands` member: the one asked answers about it, read off the act (`loop/resolve.py::_replies`).
    if name == TOPIC_OPERAND:
        about = _about_claim(p, q)
        return about.subject if about is not None and about.subject is not None else subject
    # A HELD RECORD ANSWERS FIRST (IN-10), for every name its kind maps, `subject` included.
    if held is not None:
        v = _content_answer(held, name)
        if v is not None:
            return v
        # v16 B26.05 (`16_PESSIMIST_FI_B` edit 4): A KEY THE KIND MAPS FOR `name` WHOSE VALUE IS EMPTY (`None` or no ids -- a sheet with no `head`) IS A
        # PAPER SAYING NOTHING THERE, so this person cannot supply it and no bag forms; it never falls through to the Record's own id below.
        key = _content_key(held, name)
        if key is not None and not (content_said(held) or {}).get(key):
            return None
    # What the act is ABOUT, on a question: the referent, even when the question is about a
    # document -- the act is then about the document itself (`give` it, answer it), so the
    # document's own `terms` never re-aims it here. Only a HELD Record does, above.
    if name == "subject":
        return subject
    # THE DOCUMENT THE QUESTION IS ABOUT ANSWERS NEXT, for the names its kind maps in
    # `rosters.yaml: record_sourced_operands` (`to`; `from`/`at` are on no kind -- this function's
    # docstring). A question naming no document, or one whose kind maps no such name, falls
    # straight through to the referent/fixture below -- `None` is silent by design.
    # A CLASSED row (`on_referent` False) skips this reader and the shortfall and `store_kind_of`
    # readers below: each reads the claim `q.about` names, a claim about the question's own referent,
    # and a classed subject (a seat, a writ, a stamped place) rides the question without being what
    # it is about -- even when the stamped id is also a plain referent (B-K close, COR 4).
    if name in _RECORD_ANSWERABLE and on_referent:
        v = _from_content_claim(p, q, name)
        if v is not None:
            return v
    # AND A HELD SHORTFALL CLAIM ANSWERS NEXT (plan position `19d`), for the names
    # `rosters.yaml: shortfall_sourced_operands` declares (`kind`, `amount`). A question has one
    # `about`, and a claim is either a writ's or a shortfall's, never both, so the two readers
    # never compete for one operand and their order does not matter. Both come before
    # `store_kind_of` and the fixtures: a claim that NAMES the matter and the quantity outranks
    # a default that names neither.
    if name in SHORTFALL_SOURCED_OPERANDS and on_referent:
        v = _from_shortfall_claim(p, q, name, subject)
        if v is not None:
            return v
    # B12c.18: THE UPKEEP HE IS ASKED TO PAY ANSWERS FIRST on the place it is owed at, through the seat the act is exercised through (`Question.owed`, `world_q.upkeep_due`: his own held claims, the amount
    # computed where the World is). The kind is the fixture's `default_store_kind`, which `upkeep_due` read for the stock it checked. Not for a seat or a place the question does not carry.
    if name in SHORTFALL_SOURCED_OPERANDS and shortfall_sourced:
        owed = next((amount for place, via, amount in q.owed if place == subject and via == seat), None) if q is not None else None
        if owed is not None:
            return owed if name == "amount" else fx.get("default_store_kind")
    # B12c.12: AND A CLASSED ROW THAT DECLARES `shortfall_sourced` READS THE SAME TWO OPERANDS OFF THE NEWEST SHORTFALL CLAIM ABOUT ITS REFERENT, the rung it is formed on.
    if name in SHORTFALL_SOURCED_OPERANDS and shortfall_sourced:
        v = _from_shortfall_about(p, subject, name)
        if v is not None:
            return v
    # What the act is ABOUT -- three cell-side names for the one thing the person was asked about
    # (`subject` answered above, before the document the question is about could re-aim it).
    if name == "to":
        return subject
    if name == "site":
        return subject
    # Where the ACTOR is. §54 item 7's `hearth(giver)`, READ AS the actor's containing rung of
    # any kind -- a declared assumption with a named alternative and a measurement, not a reading
    # the document supplies. See `containing_rung_of`, and register row `H-94`. THROUGH A SEAT the
    # actor's position is the seat's, so `from` is its rung (`treasury_of`, `H-160` limit 1).
    if name == "from":
        if not shortfall_sourced:      # a `from` that moves no store (`petition`'s: the ground the plea rose from) is where he acts from
            return treasury_of(p, seat) if seat is not None else containing_rung_of(p)
        src = _giving_store(p, seat)
        kind = _derive_operand(p, "kind", q, subject, fx, seat, held, on_referent, shortfall_sourced)
        return src if src is not None and _newest_stores(p, src, fx).get(kind, 0) > 0 else None      # v19 TRADE: offered only from a store he keeps and knows to hold it
    # Values the design states no number for. `H-94`, declared / defaulted / swept.
    if name == "kind":
        return (store_kind_of(p, q, subject) if on_referent else None) or fx.get("default_store_kind")
    if name == "amount":
        # v17 OFFER/1: A ROW THAT TAKES FROM ITS SUBJECT (a levy: `takes_from_subject`) ASKS WHAT THE TAKING STORE IS SHORT OF, THE SEAT'S RUNG (else where he stands): the newest shortfall
        # claim he holds about it for the matter the act takes (`_from_shortfall_about`, `transfer`'s reader). No such claim leaves the fixture's one unit.
        # LIMITS, read not fixed [ASSUMPTION; Jordan to correct]: each larder offered is asked the whole shortfall, so several levies can exceed the need; and the claim is read as it stands, not netted against newer stock news about the taking rung.
        if takes_subject:
            taker = treasury_of(p, seat) if seat is not None else containing_rung_of(p)
            kind = _derive_operand(p, "kind", q, subject, fx, seat, held, on_referent, shortfall_sourced)
            short = _from_shortfall_about(p, taker, "amount", only=kind) if taker is not None else None
            if short is not None:
                # NEVER MORE THAN HIS OWN NEWS SAYS THE STORE HOLDS: a larger ask would be known-false against `stores >= amount` and no levy would form at all
                # [ASSUMPTION; Jordan to correct; revert: ask the whole shortfall]. TWO READINGS CAP IT: his newest claim, and the one the belief test reads (`belief_contradicts`: weighed, faded, lap ignored) -- the two can differ.
                tick, decay = fade_of(p)
                believed = LedgerReader(p.ledger, ledger_weigh(p, fx, tick), tick=tick, decay=decay,
                                        fades=fx.get("grievance_fades")).read(subject, f"{STOCK_PREDICATE}:{kind}")
                return min([short] + [n for n in (_newest_stores(p, subject, fx).get(kind), believed)
                                      if isinstance(n, int) and not isinstance(n, bool) and n > 0])
        return fx.get("default_transfer_amount")
    return None


# ⚠ TWO NAMES, AND THEY ARE THE SAME FACT. `subject` is *what the act is about* and `to` is *the
# far end it is aimed at*; the person answers both with the referent they were asked about, so
# carrying both is one fact under the two names the closed vocabulary has for it -- not a second
# decision. A Candidate carries them BEYOND the operands its own cell binds, and the reason is in
# Part E's write column rather than in its `requires` column: `transfer` declares
# `writes: [Rung.stores, Rung.stores]` -- TWO rungs -- and its cell names ONE (`from`, the giver's
# hearth). The receiver is declared by the WRITE and asked for by no precondition, so a rule that
# carried only what the precondition binds would mint a transfer that cannot be performed.
# ⚠ `site` IS NOT IN THIS TUPLE AND THE OMISSION IS THE POINT. `subject` and `to` are POSITIONS in
# an act; `site` asserts a TYPE -- *this referent is a Site* -- and only a cell that actually reads
# it may make that assertion on the person's behalf. `existence`'s `needs:` admits `site`, so
# including it here would put a `site` on every `carry`.
# roster-exempt: MECHANISM, and under the guard's own threshold besides. These are two members of
# `rosters.yaml: requires_operands` singled out by the argument above -- the roster is still the
# declaration of WHAT AN OPERAND MAY BE; this names which two the person answers with the referent.


def _about_claim(p: Person, q: "Question") -> Optional["Claim"]:
    """v12 B25.14: THE CLAIM OF HIS OWN `q` IS ABOUT (`q.about`, a claim id for every `claim_landed` and `asked` question), or `None` -- a `need`
    question is about a Proposition, a synthetic head about nothing. His own ledger only, no World."""
    return next((c for c in p.ledger if c.id == q.about), None) if q.about else None


_REFERENT_OPERANDS = ("subject", "to")
#: v12 B25.06: the payload key an utterance's mood rides under (`loop/effects_information.py::_eff_utter` reads `payload["mood"]`); no `requires_operands` member.
MOOD_OPERAND = "mood"


def operands_for(p: Person, row: "VerbRow", q: "Question", subject,
                 fx: "Fixtures") -> Optional[dict]:
    """§F1'S MISSING CHANNEL: the operands a Candidate carries, DERIVED PERSON-SIDE. `None` means
    THIS PERSON CANNOT FORM THIS CANDIDATE.

    ⚠ THE RETURN OF `None` IS THE LOAD-BEARING HALF, NOT THE DICT. Never mint an act with a hole.
    An act missing an operand is refused by the fold for a reason that is about the INSTRUMENT
    rather than about the world, and once `W-B` attaches a Verdict's reads to its Event that
    refusal is deposited at WITNESS and becomes a belief every witness holds -- a FALSE one, about
    a granary that was never asked about. Refusing to form the Candidate keeps the instrument's
    own gap out of everybody's ledger, and `TRACE.note` makes it countable instead.

    ⚠ WHAT IS CARRIED: THE CELL'S OWN OPERANDS, PLUS `subject`/`to` WHERE THE FORM ADMITS THEM.
    The rule the item states is *a form whose `needs` cannot be bound forms no Candidate*, and
    `needs:` is read here as the CEILING on what may be carried rather than the FLOOR of what must
    bind. Both halves of that are load-bearing and neither is a softening:
      * as a FLOOR it declines on operands nobody asks about. `scalar_threshold`'s `needs:`
        includes `floor`, which no live cell binds as an operand and which a person cannot derive at all
        -- §12.1's floors are per SITE KIND and a kind is a world read. So the floor reading
        refuses `transfer` for want of a value it does not read, which is a
        refusal for a reason that is not there.
      * as a CEILING it is exactly what keeps the two vocabularies apart. `existence`'s `needs:`
        admits `site` and `from`; carrying them would put a `site` on every `carry`, for no
        reader. And an UNTYPED verb carries NOTHING, which is what stops `kind` -- a MATTER kind
        here and a RECORD kind in `_eff_create_record` -- from arriving on a `create_record` and
        silently making every record a record of grain.

    ⚠ AN UNTYPED VERB IS NOT DECLINED. `{}` is the right answer for `utter` and `create_record`:
    the grammar states no precondition, nothing to bind, and
    refusing them would be reading "no cell" as "an unmet cell" -- the UNKNOWN/False collapse the
    whole of this block exists to refuse. Their effects want operands of their own (`stages` is
    `H-80`, `harm` is `W-E`); those are not in `requires_operands` and are not this item.

    ⚠ NO WORLD, AND THE GUARD ACTUALLY REACHES IT. The AST proof in
    `test_w5_sense_is_still_the_only_world_taking_non_decision_function` examines every function
    whose FIRST parameter is annotated `Person`, which is why `p` is first here and not `row`.

    ⚠ TELLING WORKPLAN `T4`: THE FIRST OF `operand_bags`, for the callers that ask for one bag. A
    row whose `to` is a known person has one bag per person known; this answers the first, or
    `None` for none."""
    bags = operand_bags(p, row, q, subject, fx)
    return bags[0] if bags else None


def operand_bags(p: Person, row: "VerbRow", q: "Question", subject,
                 fx: "Fixtures", seat: Optional[str] = None,
                 people: Optional[tuple] = None, records: Optional[list] = None, tick: int = 0) -> list[dict]:
    """EVERY OPERAND BAG `p` CAN FORM FOR `row` ON `subject` -- `[]` when none (telling workplan
    `T4`, `ED-IN-0282`). One bag for every row whose operands all come from `_derive_operand`
    (`operands_for`'s rule, unchanged); for a row whose cell binds a known-person operand beside
    `subject` (`TypedRequires.known_person_operands`: `tell`'s `to`, since plan position `14`
    `give`'s, and since plan position IN-10 `issue`'s, so a writ's `terms` and its executor separate
    -- `petition` binds `to` without `subject`, so `to` is what it is about and keeps the referent
    rule in `_derive_operand`), one bag PER PERSON `p` KNOWS (`queries/person_q.py::known_persons`, from `p`'s own claims,
    never the actor; since IN-18 step 2a the topic may be the hearer), in that function's sorted order. Nobody known is no bag:
    a telling to nobody is an act with a hole (`operands_for`'s `None`), traced and not formed.

    ⚠ PERSON-SIDE AND WORLD-FREE, like `operands_for` -- `p` first for the AST guard's reason
    recorded there. WHETHER the person told is present is the fold's `hearer` conjunct; a known
    person who is elsewhere still gets a Candidate. THE TELLER DOES NOT LEARN IT FROM THE REFUSAL: the
    `with` read is observed, never deposited, and `tell.refused` is one kind for
    both conjuncts, so a refused telling to an absent hearer is retried whenever the teller
    re-deliberates -- a scene tax with nothing behind it. (CP-T05-03: a LOST telling, `news.untold`,
    is a realised act and is not retried within the season; only the refusal is.)
    `give` (plan position `14`) shares the shape: its
    receiver is a known person and its `with` conjunct the fold's. `people` is `known_persons`'
    answer when the caller already holds it (`opening_set`, once per call); `None` computes it.

    ⚠ PLAN POSITION IN-10 (#453 §10.1, *"`operand_bags` fans one Candidate per held Record whose
    kind has an entry, as it fans known persons"*): ON A FANNED ROW, ONE BAG MORE PER RECORD `p`
    HOLDS WHOSE `terms` IS THIS REFERENT (`held_record_claims`; `records` is its answer when the
    caller holds it). The held Record answers through `_derive_operand`'s `held=` -- `subject` off
    its `terms`, the fan's operand off its addressee -- so a commission naming a seat and a person
    is a `confer` of that seat on that person, known to the holder or not. `terms` must BE the
    referent: §F1 clause 3 (`subject in referents(q)`, which `opening_set` iterates) is not widened,
    and a Record about anything else forms nothing here. A Record whose kind maps none of the fan's
    operands, or whose addressee is a known person's bag already, adds nothing (same act id,
    `data/verbs.py::act_key`). A row with no fan is untouched: its operands are what it is about."""
    bags = _person_bags(p, row, q, subject, fx, seat, people, records, tick)
    # B21.55 (`14_VERBS_BINDING_D` commit D2, A-22): A ROW THAT ORDERS A PERSON (`VerbRow.commanded_operand`: `issue`'s `to`, `dispatch`'s
    # `subject`) FORMS ONLY ON THE ONES `p` CAN READ AS COMMANDED (`person_q.commanded_read`), so a seat's writ or order is not offered to a
    # stranger the fold would refuse (`world_q.commands`, which still decides) and nobody orders himself. NARROWS and widens nothing.
    # B43.04 (H-615 part (1)): read THROUGH the seat the bag is formed for, so a holder of several seats offers a seated man only through
    # the one nearer him (`commanded_read`'s `via`); one seat, or none, reads as before.
    ordered = row.commanded_operand()
    if ordered is not None and bags:
        commanded = commanded_read(p, seat)
        if row.verb in _ERRAND_VERBS and q is not None:      # and whoever an errand was found for (`world_q.men_to_order`), which has asked the seat
            commanded |= {parts[0] for stamp, name in q.occasions if name in _ORDER_STAMPS and (parts := stamp.split(ERRAND_SEP))[-1] == seat}
        bags = [b for b in bags if b.get(ordered, subject if ordered == "subject" else None) in commanded]
    bags = _fanned_choices(row, bags)
    if CLASS_SOURCED.get(row.verb) is None or subject not in q.referents_for(CLASS_SOURCED[row.verb]):
        foes = frozenset(tuple(i.split(ERRAND_SEP)) for i, name in (q.occasions if q is not None else ()) if name == "war_foe")
        bags = _form_fan(p, row, bags, seat, fx=fx, tick=tick, foes=foes)
    elif CLASS_SOURCED[row.verb] == "Unvoiced":      # v19 PARLIAMENT: a paper naming who votes for a town takes no form, and says what it is
        bags = [{**b, NAMES_VOTE_KEY: True} for b in bags]
    return _amount_of_share(p, row, _siege_postures(bags, q), fx, seat)


class _Offer:
    """What one person reads to decide whether there is a reason to draw up a form for `to` on `subject`."""

    def __init__(self, p: Person, foes: frozenset = frozenset()):
        self.p, self.foes = p, foes      # `foes`: `(war, the other power)` of each war of a power they head (`world_q.war_foes`), and each demand between it and another (`world_q.unsettled`)
        self.__dict__.update(once_as_they_stand(p, ("offers", thought_to_hold, officers_named, holders_named), lambda: vars(_Standing(p))))      # one reading of themself by these readers, whatever the seat, the matter and the wars


class _Standing:
    """What a person knows of their own place that the reasons for a form turn on."""

    def __init__(self, p: Person):
        self.wars = {c.subject for c in p.ledger if c.predicate == "war.declared"}
        self.ours = officers_named(p, office_factions(p))
        self.seats = frozenset(t.object for t in p.tenures if t.kind == "hold" and t.live)
        self.leaders = frozenset((thought_to_hold(p, s), faction_prop_id(f)) for f, s in HEAD_SEAT.items())      # a person may head two powers
        self.station = own_station(p)      # once: the homage reason asks it of every addressee
        self.heads = (frozenset(h for s in HEAD_SEATS[1:] for h in holders_named(p.ledger, s)) - {p.id}
                      if HEAD_SEATS and HEAD_SEATS[0] in self.seats else frozenset())      # ACCORD (v17): only the highest head has lands to bind


def _war_other_side(o: _Offer, subject, to) -> bool:
    return subject in o.wars and not o.seats.isdisjoint(HEAD_SEATS) and to != o.p.id and any(war == subject and (to, foe) in o.leaders for war, foe in o.foes)      # v19 WAR AND PEACE: from one side's head to the other's


def _for_their_house(o: "_Offer", subject) -> bool:
    return subject in FACTION_BY_PROP and any(t.kind == "commit" and t.live and t.object == subject for t in o.p.tenures)


def _to_lower_unsworn(o: "_Offer", subject, to) -> bool:
    """HOMAGE IS OFFERED to someone who stands lower and holds no seat of the maker's faction, of whatever house they are: it is done to the maker, and a yes moves nobody from theirs (ED-FA-0144, `instruments.tie_of`).
    Only by one of the house they speak for, and on no other matter; no company swears."""
    if not _for_their_house(o, subject):
        return False
    if to is not None and to.startswith(COHORT_PREFIX):
        return False
    return to is not None and to not in o.ours and named_station(o.p.ledger, to) < o.station


#: FORMS (v19, decision C9): ONE READER PER `instruments.yaml: offered_when`, each off what the person knows. A form none of them admits is not on the list.
FORM_REASONS = {
    "war_other_side": _war_other_side,
    "war_other_side_here": lambda o, s, to: _war_other_side(o, s, to) and to in present_persons(o.p.ledger, o.p.id),      # handed over at a meeting, or it stays with its maker
    "head_accepting": lambda o, s, to: to in o.heads and _for_their_house(o, s),       # ED-FA-0144: between the two and about nothing else, so each head is asked once (`instruments.tie_of`)
    "demand_between": lambda o, s, to: any(d == s and (to, foe) in o.leaders for d, foe in o.foes),      # ED-FA-0127: a demand between their house and another, to that house's head
    "to_lower_unsworn": _to_lower_unsworn,
    "church_on_land": lambda o, s, to: s == TITHE_PROP and HEAD_SEAT.get(PARISH["faction"]) in o.seats and to not in o.ours,      # v19 PARISH: who holds land is the fan's (`q.flock`)
    "to_officer": lambda o, s, to: to in o.ours,
    "never": lambda o, s, to: False,
}
if set(FORM_REASONS) != OFFERED_WHEN:
    raise ValueError(f"FORM_REASONS reads {sorted(FORM_REASONS)}, `data/instruments.py::OFFERED_WHEN` names {sorted(OFFERED_WHEN)}")


def _term_reason(p: Person, when: str, against: str, fx: "Fixtures", tick: int) -> bool:
    """WHETHER A CHALLENGER HAS THE REASON TO NAME A TERM (`rosters.yaml: challenge_terms: when`)."""
    if when == "any":
        return True
    if when == "serious_wrong":
        return serious_wrong(p, against, fx, tick)
    if when == "hatred":
        return _hates(p, against, fx) and serious_wrong(p, against, fx, tick)     # the cheap stance read first
    raise ValueError(f"`rosters.yaml: challenge_terms` names the reason {when!r}, which nothing reads")


def _form_fan(p: Person, row: "VerbRow", bags: list, seat: Optional[str] = None, *, fx: Optional["Fixtures"] = None, tick: int = 0, foes: frozenset = frozenset()) -> list:
    """v12 B32.05 (COL_A edit 4): FOR A ROW WHOSE `choice_sourced` LINE NAMES `form` (`issue`, `covenant`), EACH BAG BECOMES ONE PER FORM IT MAY NAME -- the
    `instruments.yaml` forms the verb makes whose `grantor_act` the exercised seat's grant carries (`data/instruments.py::forms_made_by`, the one reading) AND FOR WHICH
    THE PERSON HAS A REASON (`offered_when`, `FORM_REASONS`; FORMS, v19). A bag with no such form is not offered: a decree that says nothing is no decree.
    AND A CHALLENGE'S BAGS (`stakes`) ARE KEPT ONLY FOR A TERM THE CHALLENGER HAS A REASON TO NAME (`challenge_terms: when`).
    SITE (step 0, recorded): `_fanned_choices` cannot filter a range per candidate -- it fans one closed set (`CHOICE_RANGES`) over every bag alike -- so the filter is here.
    PERSON-SIDE AND WORLD-FREE: the grant is the snapshot on his own `hold` of the seat (`Tenure.granted_acts`), the seat the bag is formed for or, for a
    Candidate formed without one, the seat the act is exercised through (`exercised_seat`). A row the roster fans by neither returns its bags untouched."""
    if STAKES_KEY in CHOICE_SOURCED.get(row.verb, ()):
        return [b for b in bags if b.get(STAKES_KEY) is None or _term_reason(p, CHALLENGE_TERM_WHEN[b[STAKES_KEY]], b.get("subject"), fx, tick)]
    if FORM_KEY not in CHOICE_SOURCED.get(row.verb, ()) or not bags:
        return bags
    seat = seat if seat is not None else exercised_seat(p, row)
    granted = frozenset(a for t in p.tenures if t.kind == "hold" and t.live and t.object == seat for a in t.granted_acts) if seat else frozenset()
    forms = forms_made_by(row.verb, granted)
    offer = _Offer(p, foes)
    # v19 WANTS: AN OFFER ALREADY MADE IS NOT MADE AGAIN to the same person on the same terms in the same form, answered or not (`rosters.yaml: offered_once`); it may be
    # again once the maker no longer holds their claim of it. [ASSUMPTION; Jordan to correct; revert: empty the roster]
    made = offers_made(p) if row.verb in OFFERED_ONCE else frozenset()

    def drawn(b: dict) -> tuple:      # v19 WAR AND PEACE: over a war there is nothing to agree on but its peace
        return tuple(f for f in forms if (f in PEACE_FORMS) == (b.get("subject") in offer.wars))

    def lately(b: dict) -> frozenset:      # another season of the war is something changed: a peace turned down, or lost on the road, may be offered again
        return frozenset((s.get(FORM_KEY), s.get("terms"), a) for c in p.ledger if c.doer == p.id and c.when >= tick and (s := content_said(c)) is not None and s.get("terms") == b.get("subject")
                         for a in addressees_of(s))
    return [{**b, FORM_KEY: f} for b in bags for f in drawn(b) if FORM_REASONS[INSTRUMENTS[f].offered_when](offer, b.get("subject"), b.get("to"))
            and (b.get("subject") != TITHE_PROP or INSTRUMENTS[f].offered_when == "church_on_land")      # v19 PARISH: the tithe's question is drawn up as a tithe and nothing else
            and str(b.get("subject")).startswith(DEMAND_ID) == (INSTRUMENTS[f].offered_when == "demand_between")      # ED-FA-0127: over a demand, standing or settled, theirs or others', there is nothing to agree on but its settlement
            and (f, tie_of(f, p.id, b.get("to")) if f in TIE_FORMS and b.get("subject") in FACTION_BY_PROP else b.get("subject"), b.get("to")) not in (lately(b) if f in PEACE_FORMS else made)]


def _stores_giver(row: "VerbRow") -> Optional[str]:
    """The operand whose `stores` the row's `>= amount` conjunct reads (`of:`: `requisition`'s `subject`, `transfer`'s `from`), or `None`; read off the cell, never a verb name."""
    req = getattr(row.requires_typed, "requirement", None)
    return next((c.of for c in getattr(req, "clauses", (req,) if req is not None else ())
                 if isinstance(c, ScalarThreshold) and c.scalar == "stores" and c.threshold == "amount"), None)


def takes_from_subject(row: "VerbRow") -> bool:
    """Whether the act takes its `amount` out of its subject's stores, so that the other store (the actor's seat's) is the one that wants it."""
    return _stores_giver(row) == "subject"


def _amount_of_share(p: Person, row: "VerbRow", bags: list, fx: "Fixtures", seat: Optional[str] = None) -> list:
    """B12b.19 (`07_SE_arc_needs` (b); A-56): A CHOSEN SHARE BECOMES THE BAG'S `amount`. A bag the choice fan gave an `amount_share` (`rosters.yaml: amount_shares`,
    ranged by `choice_sourced` on `requisition`, v19 LEVY: a quarter, a half or all; a one-member range is never fanned) takes
    `amount = max(1, stock_known x share // 1000)`, where `stock_known` is the LESSER of the newest `stores:<kind>` claim in HIS OWN ledger about the giving rung and the one the belief test
    reads (weighed and faded, `LedgerReader`): a share of the newest alone can exceed what he believes and form no levy. This replaces whatever `_derive_operand` put in the bag, so a
    shortfall of the taking store no longer sizes a levy where a share is carried. The giving rung is the one the row's `stores >= amount` conjunct reads (`of:`: `requisition`'s `subject`, `transfer`'s `from`), never
    named by verb. Where he holds no such claim, or the bag names no kind or rung, the amount stays the one the bag already carries (`_derive_operand`: the claim the
    question is about, else the fixtures'). The share is applied after the fan because the fan is where it is chosen; `_operands` has no share until then.
    PERSON-SIDE AND WORLD-FREE: a claim he holds is the only stock he can know, and a refusal at `stores` is what a stale or absent one costs him."""
    if not any(AMOUNT_SHARE_KEY in b for b in bags):
        return bags
    giver = _stores_giver(row)
    seen, decay = fade_of(p)
    reader = LedgerReader(p.ledger, ledger_weigh(p, fx, seen), tick=seen, decay=decay, fades=fx.get("grievance_fades"))
    seat = seat if seat is not None else exercised_seat(p, row)
    treasury = treasury_of(p, seat)      # the store the levy pays into
    out, offered = [], {}
    for b in bags:
        share, rung, kind = b.get(AMOUNT_SHARE_KEY), b.get(giver) if giver else None, b.get("kind")
        if share is None or not rung or not kind:
            out.append(b)
            continue
        stock = _newest_stores(p, rung, fx).get(kind)
        known = [n for n in (stock, reader.read(rung, f"{STOCK_PREDICATE}:{kind}")) if isinstance(n, int) and not isinstance(n, bool) and n > 0]
        if known:
            b = {**b, "amount": max(1, min(known) * int(share) // 1000)}        # [GROUNDED: a share is written in thousandths, `rosters.yaml: amount_shares`]
        offered.setdefault((rung, kind), []).append(b)
    for (rung, kind), shares in offered.items():
        # v19 SUPPLY: A LEVY IS FOR SOMETHING [ASSUMPTION; Jordan to correct]: what the store it pays into is known to lack (its hungry towns, its army). None known, no levy.
        want = _known_want(p, treasury, kind, fx) if treasury != rung else 0
        if not want:
            continue
        # A LEVY ASKS FOR THE LEAST OF THE SHARE, THE WANT AND WHAT THE GIVER IS KNOWN TO SPARE (its stock past its own need), and no share past the first that covers that is offered.
        own = _spare(p, rung, kind, fx)
        limit = want if own is None else min(want, own[1])
        for b in sorted(shares, key=lambda b: b["amount"]):
            if limit > 0:
                out.append({**b, "amount": min(b["amount"], limit)})
            if b["amount"] >= limit:
                break
    return out


def _spare(p: Person, place, kind: str, fx) -> Optional[tuple]:
    """WHAT `p`'S NEWEST NEWS SAYS `place` HOLDS OF `kind` PAST ITS NEED (negative: short by that), as `(season the need was heard, units)`; `None` where he holds no `need:<kind>` claim of it. A stores
    figure counts only if it is no older than that season's report that nobody retold him (lap 0 where he has the need only by telling), so a need repeated to him later unsays no figure he already holds;
    with none he holds nothing (an empty store's need comes without a figure)."""
    held = [((c.when, c.lap, i), c) for i, c in enumerate(p.ledger) if c.subject == place and c.predicate == f"{NEED_PREDICATE}:{kind}"]
    if not held:
        return None
    season, need = max(c.when for _k, c in held), max(held, key=lambda h: h[0])[1].value
    since = season, max((c.lap for _k, c in held if c.when == season and not c.chain), default=0)
    return since, _newest_stores(p, place, fx, since=since).get(kind, 0) - need


def _known_want(p: Person, place, kind: str, fx) -> int:
    """How short `p` knows `place` to be of `kind` (`_spare`). 0 where he has not heard the need this season: last season's want may have been met, and an emptied store writes nothing, so its last
    report would otherwise stand for ever. 0 too where he has heard since of another's levy touching it (the claim does not say which way the goods went): what it moved he was not told, so the want
    waits for the next report."""
    heard, (seen, _decay) = _spare(p, place, kind, fx), fade_of(p)
    if heard is None or heard[0][0] < seen or any(c.subject == place and c.predicate == _LEVY_TAKEN and c.doer != p.id and (c.when, c.lap) >= heard[0] for c in p.ledger):
        return 0
    return max(0, -heard[1])


_LEVY_TAKEN = VERB_TABLE["requisition"].emits[0]     # what one who sees a levy made holds about the two stores it touched


def _siege_postures(bags: list, q: "Question") -> list:
    """v19 A TOWN CAN FALL: BEFORE WALLS HE ALREADY SITS AT (the occasion `camp`), THE ONE MARCH LEFT TO MAKE IS THE STORM: to besiege again is no act. (v19 SIEGES barred a siege to whoever knew the marching seat's store
    empty; an army is no longer fed from that store alone, `world_q.army_larder`.)"""
    camp = {i for i, name in (q.occasions if q is not None else ()) if name == "camp"}
    return [b for b in bags if b.get(MARCH_POSTURE_KEY) != BESIEGE or b.get("subject") not in camp]


def _fanned_choices(row: "VerbRow", bags: list) -> list:
    """CP-T04-02 (`rosters.yaml: choice_sourced`): FOR A ROW THAT CARRIES A CHOICE, EACH BAG BECOMES ONE PER COMBINATION
    of the closed sets its keys range over (`data/verbs.py::CHOICE_RANGES`), each value riding on the bag under its own
    name -- `marshal`'s `retreat_at` (B22.32: three values; the `role` left the order, H-361), or no NPC ever marshals. The ranges are the module's vocabulary read
    through the roster pointers, in their own order; no value is chosen here (the chooser's draw is content-blind,
    `decision/choose.py`). A row the roster does not name returns its bags untouched.

    CP-T04-06: A KEY WHOSE RANGE HAS ONE MEMBER IS NOT FANNED -- there is nothing to choose among, and riding the lone
    value on every bag would rename every act (`data/verbs.py::act_key` suffixes the choice) and move the draws under
    those ids. `march`'s `posture` ships over `[storm]`, so no `march` Candidate carries one; `besiege` joining the
    roster is what makes the posture a choice."""
    sourced = CHOICE_SOURCED.get(row.verb)
    if not sourced:
        return bags
    keys = tuple(k for k in sourced if len(CHOICE_RANGES.get(k, ())) > 1)   # `said` has no roster: `opening_set` fans it over the claims `said_set` ranks
    if not keys:
        return bags
    combos = tuple(itertools.product(*(CHOICE_RANGES[k] for k in keys)))
    return [{**b, **dict(zip(keys, c))} for b in bags for c in combos]


def _person_bags(p: Person, row: "VerbRow", q: "Question", subject, fx: "Fixtures", seat: Optional[str] = None,
                 people: Optional[tuple] = None, records: Optional[list] = None, tick: int = 0) -> list[dict]:
    """`operand_bags`' body before the choice fan: one bag, or one per known person / held Record (its docstring)."""
    fan = row.known_person_operands()
    if not fan:
        ops = _operands(p, row, q, subject, fx, {}, seat)
        if ops is None:
            return []
        # v19 JOINING: a pledge to a house he is not in is asked of somebody who may admit: one bag per admitter he knows, none where the asking would have to fail.
        if (row.counterparty_optional and subject in FACTION_BY_PROP and HEAD_SEAT.get(FACTION_BY_PROP[subject]) not in _held_objects(p)     # whoever holds its head seat asks nobody
                and not any(t.kind == "commit" and t.live and t.object == subject for t in p.tenures)):
            return [{**ops, row.counterparty: who} for who in _admitters(p, subject, fx)]
        return [ops]
    # B11 lane A (the duel chain's fourth link, [ASSUMPTION; medium; Jordan to correct; revert: drop this branch]):
    # A ROW ABOUT A DOCUMENT (`referent_class: Record`) WHOSE SUBJECT HE HAS READ, AND WHOSE KIND ANSWERS EVERY FAN
    # OPERAND (`rosters.yaml: record_sourced_operands`, `_content_answer`), takes them from the document, not one bag
    # per person known: `accept` is fought against the challenge's `challenger`; a Candidate per
    # acquaintance would be refused by the fold's `names:to` for all but one. `subject` stays the document (no `held=`: the act answers the Record itself).
    if collection_class(row.referent_class) == _HELD_WRIT_CLASS:      # B25.15: a row declaring `Record` or `Record.<kind>`
        doc = document_read(p, subject, tick, fx.claim_decay())
        given = {n: _content_answer(doc, n) for n in fan}
        if doc is not None and None not in given.values():
            ops = _operands(p, row, q, subject, fx, given, seat)
            return [] if ops is None else [ops]
    # v12 B25.05 (S2B §3, v14 D-21 (b)): A ROW DECLARING `counterparty_class` (`petition`: `Governor`) FANS OVER THE IDS THE QUESTION CARRIES AS THAT CLASS -- the
    # seat-holders his own ledger names over where he stands (`world_q.governors_named`) -- less the act's own `subject`: his matter is not the man he asks. Read off
    # the row's column, never its name; the class is the whole range, so a question carrying none forms no bag (S2B's falsifier §3), and a held Record adds a bag
    # below only for an addressee in it.
    if row.counterparty_class:
        # v12 B25.24: ONE LORD A MATTER -- the class is stamped nearest first (`governors_named`), and `person_q.petition_addressee` takes the first that is not the subject
        crown = tuple(filter(None, (thought_to_hold(p, HEAD_SEATS[0]),))) if (subject, "war_appeal") in q.occasions else ()      # v19 WAR AND PEACE: a demand is laid before the King, whoever sits nearer
        pardoner = next((h for man, h in (tuple(i.split(ERRAND_SEP)) for i, name in q.occasions if name in ("pardon_at", "tithe_over")) if man == subject), None) if row.verb == "petition" else None      # v19 STRAWS: a held man's release is asked of who holds him
        addressee = pardoner or petition_addressee(crown if (subject, "war_appeal") in q.occasions else q.referents_for(row.counterparty_class), subject)
        people = (addressee,) if addressee is not None else ()
    # v12 B25.14 (S2C §3; CP-T06-05): ON THE QUESTION HE WAS ASKED (it carries the man who asked as `Asker`, `decision/choose.py::what_they_answer`), A ROW THAT ANSWERS ONE
    # (`tell`, `lie`: `rosters.yaml: occasion_answers`, `asked`) FANS OVER THE ASKER ALONE -- he answers the man who asked, or keeps silent (the chooser forms the act or
    # does not). Read off the class and the roster, never a verb or source name; a question carrying no `Asker` is untouched. A held Record adds no other addressee. No other row: a
    # question put to him does not keep him from handing over a paper or arguing with somebody else.
    askers = q.referents_for(ASKER_CLASS) if row.verb in _ANSWERS_ASKED else ()
    answering = bool(askers)
    if answering:
        people = askers
    if people is None:
        # B11.69 (`14_VERBS_SOCIAL1_A` edit 3): A FAN OPERAND THE CELL ASKS TO BE WITH THE ACTOR ranges over `present_persons`, as `opening_set`
        # hands it (which holds that answer once per call); a caller that hands none gets the same reading, never a wider one.
        people = present_persons(p.ledger, p.id) if any(n in row.with_operands() for n in fan) else known_persons(p.ledger, p.id)
    # IN-53 D2 (H-207): A ROW DECLARING `counterparty_may_be_self` (`confer`) ALSO RANGES OVER THE
    # PERSON THEMSELF -- a person knows himself from his own state, so this adds no source of
    # knowledge and no world read (`known_persons` stays its three sources, AX-2, ED-IN-0282); the
    # lord who assumes a vacant seat. Appended after the known, so their bags keep their order.
    if row.counterparty_may_be_self and p.id not in people:
        people = tuple(people) + (p.id,)
    # ORDERS/2: A ROW THAT ANSWERS A VACANCY FANS ONLY OVER THE PERSONS THE VACANCY NAMES (`world_q.questions_for`'s stamp: those who may sit, `gate.may_sit`), so no seat is offered on a population.
    sitting = "vacancy" in (OCCASION_NARROWS.get(row.verb) or ())
    if sitting:
        sitters = {i for i, name in q.occasions if name == "vacancy"}
        people = tuple(x for x in people if x in sitters)
        # v19 JOINING (C4): AND SOMEONE OF THE PLACE, weighed like any candidate: a liked person beats a stranger, a stranger beats a disliked one. Appointed like anyone once raised.
        # nobody is raised to a seat whose holder is nominated first (`state/gate.py::CONFIRMED_BASES`): the resolution names somebody there already
        if subject is not None and (SEAT_ROW_BY_ID.get(subject) or {}).get("conferral") != "nominated":
            newcomer, n = f"{NEWCOMER_PREFIX}{subject}", 1
            noes = declined_post(p, subject)
            while newcomer in noes or heard_dead(p, newcomer, (0, 0), fx) or any(c.predicate == HELD_BY_PREDICATE and c.value == newcomer and c.subject != subject for c in p.ledger):   # one raised there and since dead, or moved on, makes way
                n += 1
                newcomer = f"{NEWCOMER_PREFIX}{subject}#{n}"
            people, sitters = tuple(dict.fromkeys((*people, newcomer))), sitters | {newcomer}
            # THE APPOINTMENT FOLLOWS THE RAISING: their own ledger holds the asking that called somebody into being for this seat (a refusal deposits its claim about the seat).
            # ED-FA-0141: until it has been tried and come to nothing; then whoever else they know is thought of too.
            sent = max(((c.when, c.lap) for c in p.ledger if c.predicate == PERSON_DEMANDED and c.subject == subject and c.doer == p.id and c.when >= tick - 1), default=None)
            if sent is not None and not any(c.predicate in APPOINTMENT_LOST and c.subject == subject and c.doer == p.id and (c.when, c.lap) > sent for c in p.ledger):
                people = (newcomer,)
    out = []
    for who in people:
        ops = _operands(p, row, q, subject, fx, {n: who for n in fan}, seat)
        if ops is not None:
            out.append(ops)
    if records is None:
        records = held_record_claims(p, tick, fx.claim_decay())
    formed = {tuple(b.get(n) for n in fan) for b in out}
    allowed = set(people)
    for c in records:
        # The Record's own `terms` must BE the referent; a Record saying nothing about it (no
        # `terms`, several) answers `None` and forms no bag.
        if _content_answer(c, "subject") != subject:
            continue
        given = {n: _content_answer(c, n) for n in fan}
        key = tuple(given.values())
        if None in key or key in formed or ((row.counterparty_class or answering) and not set(key) <= allowed) or (sitting and not set(key) <= sitters):
            continue
        ops = _operands(p, row, q, subject, fx, given, seat, held=c)
        if ops is not None:
            formed.add(key)
            out.append(ops)
    if not out and not people:
        TRACE.note(f"{row.verb!r} needs {list(fan)} from a person {p.id} knows, and they know "
                   f"nobody; NO Candidate is formed (T4)", "§F1/H-94")
    return out


def _admitters(p: Person, prop: str, fx=None) -> tuple:
    """WHOM `p` MAY ASK TO BE TAKEN INTO `prop` (v19 JOINING): the person-side reading of `state/gate.py::may_admit`, off their own ledger and the roster -- who they know to hold its
    head seat or a seat of it that names people to posts; in a faction with neither, anybody they know to be of it. Into a body with no seat to ask (`known_by_its_people`) one is brought by somebody of it who has told them so themself
    (`person_q.brought_by`), and only with a stake in it (`stake_in`; ED-IN-0660). A crowd cannot join. `()` then, and no Candidate forms."""
    name = FACTION_BY_PROP[prop]
    if p.is_cohort:
        return ()
    head = HEAD_SEAT.get(name)
    seats = tuple(s for s in SEATS_OF_FACTION.get(name, ()) if s == head or seat_admits(s))
    named = SeatHolders(p.ledger)
    if seats:
        # who they believe holds it; where they have no such belief, who their claims name
        found = tuple(dict.fromkeys(h for s in seats for h in ((believed_holder(p, s),) if believed_holder(p, s) is not None else named[s])))
    else:
        if known_by_its_people(name):
            found = brought_by(p.ledger, prop) if stake_in(p, prop, [t.object for t in p.tenures if t.kind == "commit" and t.live], fx) else ()
        else:
            found = tuple(x for x in known_persons(p.ledger, p.id) if house_of(p, x) == prop)
    return tuple(x for x in found if x != p.id)        # asked face to face where they stand together, by letter where not


def _operands(p: Person, row: "VerbRow", q: "Question", subject, fx: "Fixtures",
              given: dict, seat: Optional[str] = None,
              held: Optional["Claim"] = None) -> Optional[dict]:
    """`operands_for`'s body: the cell's own operands plus `subject`/`to` where the form admits
    them, each from `given` if it names it (`operand_bags`' known person or held Record's addressee)
    else `_derive_operand` (with `held`, the held Record's content claim, IN-10); `None` for a bound
    operand nobody can supply. The rules are `operands_for`'s docstring's."""
    req = row.requires_typed
    if req is None:
        # An UNTYPED row carries nothing but what a known person fills for its named counterparty
        # (`VerbRow.known_person_operands`: `confer`'s `to`, IN-53); `given` is empty for every other.
        # IN-10 (a): AND ITS COUNTERPARTY WHERE THAT IS THE REFERENT ITSELF (`counterparty:
        # subject`, `oblige`'s seat), so the counterparty clause here and the fold's read the seat
        # the Candidate is formed on rather than nothing. The payload is unchanged (`_payload_of`
        # puts `subject` on every computed act); only the person-side decline can now see it.
        return {**given, "subject": subject} if row.counterparty == "subject" else dict(given)
    bound = tuple(req.operands())
    admitted = req.needs()
    names = bound + tuple(n for n in _REFERENT_OPERANDS if n in admitted and n not in bound)
    # The seat the act will be exercised through -- the walk `pack_scenes` names `Act.via` by -- so
    # the operands and the act's `via` cannot disagree about whether the actor acts as a seat.
    # `_derive_operand` reads it for `from`, and for a levy's `amount` (`takes_from_subject`), so the (untraced) walk runs only for a bag
    # carrying `from` or a row that levies. `H-134`: a `seat` the caller names (`opening_set`, forming one Candidate per
    # seat) is the one the act will be exercised through and is used as given; `None` is the walk's
    # first seat.
    takes_subject = takes_from_subject(row)
    if seat is None and ("from" in names or takes_subject):
        seat = exercised_seat(p, row)
    out: dict = {}
    for name in names:
        # `actor` is structural on both sides and is never carried; see `binding_of`.
        if name == "actor":
            continue
        v = given[name] if name in given else _derive_operand(
            p, name, q, subject, fx, seat, held, on_referent=not bool(row.referent_class), shortfall_sourced=row.shortfall_sourced, takes_subject=takes_subject)
        if v is None:
            if name not in bound:
                # An operand the CELL does not read cannot make the act malformed -- it is simply
                # not carried. Declining here would refuse a verb for want of a value nothing asks
                # for, which is the FLOOR reading this function's docstring rejects.
                continue
            TRACE.note(f"{row.verb!r} needs operand {name!r} and {p.id} cannot derive it "
                       f"person-side (H-94); NO Candidate is formed -- an act minted with a hole "
                       f"is refused for the instrument's reason and witnessed as a false belief",
                       "§F1/H-94")
            return None
        out[name] = v
    return out




def standing_gap(p: Person, fx: "Fixtures", tick: int = 0) -> Optional[int]:
    """`standing_of`'s gap, `None` where nothing said of them can be set beside anything they know of themselves."""
    told = [c for c in p.ledger if c.subject == p.id and c.source == "told_by"]
    own = [c for c in p.ledger if c.subject == p.id and c.source == "firsthand"]
    _agree, dis, paired = agreement(told, own, tick, fx.claim_decay())
    return (dis * fx.get("condition_scale")) // paired if paired else None


def standing_of(p: Person, fx: "Fixtures", tick: int = 0) -> int:
    """S18.2's scalar, PERSON-SIDE, as a fixed-point int on `condition_scale` (S48).

        standing(p) = gap( told_by claims about p , p's own firsthand claims about p )

    0 means everyone reads you exactly as you read yourself; `condition_scale` is total mismatch.
    §18.2 calls it "the GAP", so it is computed as a gap and not silently inverted into a
    reputation score -- ⚠ the WORD "standing" ordinarily suggests the opposite polarity, and that
    tension is recorded rather than resolved, because resolving it would be picking a meaning the
    design did not state.

    ⚠ NO PAIRED PREDICATE RETURNS THE MAXIMUM GAP, NOT ZERO, and that is `H-29`'s swept default.
    Zero would mean "nobody has told you anything about yourself, therefore everyone agrees with
    you", which is §42.2's polarity rule run backwards -- zero evidence maps to the verdict
    AGAINST the thing measured, and the flattering reading is the one that rule exists to refuse.
    Raising instead would restore the blocker §F4 warns about."""
    gap = standing_gap(p, fx, tick)
    return fx.get("condition_scale") if gap is None else gap

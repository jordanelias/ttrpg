"""`season.queries.world_q` — THE WORLD-FIRST HALF OF `Query`, AND THE TWO WORLD-FIRST
FUNCTIONS THAT WERE NEVER IN IT.

`04_CODE_ARCHITECTURE.md` §A.3 row 2 is the ruling and it is a MODULE ruling, not a signature one:
*"one `Query` class holding both families -> two modules; the second cannot import the first ... In
one class, a person-side function calls a resolver-side one with no import to scan."* The functions
here all take a `World` FIRST. The person-side functions live in `decision`, the module that
may not name `World` at all.

⚠ THESE ARE MODULE FUNCTIONS, CALLED AS `world_q.<name>`, so there is exactly one owner of each
rule.

⚠ THIS MODULE MUST NOT LEARN A PERSON. Its one-way rule is the same one `state/` states: nothing
here imports `decision`, `loop` or `seam`. `questions_for` takes a `Person` as its SECOND
argument and asks the WORLD about them; that is a world-first function, not a person-side one, and
the AST guard (`test_w5_sense_is_still_the_only_world_taking_non_decision_function`) is what keeps
the distinction checkable by signature rather than by intention. The guard parses the model set,
and `_model_modules()` derives that set from a recursive glob.
"""

from __future__ import annotations

import functools
import math
from collections import namedtuple
from dataclasses import dataclass, fields, replace
from fractions import Fraction
from typing import Any, Callable, NamedTuple, Optional

from engine.dice_engine.dice_engine import DEGREE_LABEL, DEGREE_ORDINAL, MARGIN_SCALE, Degree, degree_from_net
from engine.dice_engine import sigma_leverage as _sigma_leverage     # B15.06: `mortal_terms`' pool rule, one owner
from engine.dice_engine.fmath import ltr_sum

from ..data.matrix import Step
from ..data.tensions import CARD_SPELL
from ..data import geography as geo_data                    # B12b.02: `route`'s settlement graph and its pure shortest path
from ..data.rosters import JOURNEY_VERBS
from ..data.days import FIRST_DAY, LETTERS, MET, NO_END, OWN, ROAD, SITTING, SMALL, Reach, day_after, day_from, due_day, first_free, next_opening, season_days, span, stretch_days                      # v17 M.C: `reach_query`
from ..data.verbs import aimed_at, reach_of
from ..data.arrangements import ARRANGEMENTS, in_form      # B24p.16: `proceeding_row`
from ..data.arrangements import CONTEXT, own_authority   # B51.01: `constitution_in_force`'s rows and the authority each is of
from ..data.rosters import AUTHORITY_BY_FACTION           # B51.01: a faction's authority, the key a holder's faction reaches a constitution by
from ..data.requires import (SPELL_STEM, 
    KNOWN_PERSON_CLAIM, RECORD_SOURCED_OPERANDS, SENSITIVITY_STEMS, SHORTFALL_PREDICATE, STOCK_PREDICATE, UNKNOWN, Observation, binding_from_act, binding_of, evaluate,
)
from ..data.rosters import (MATERIALS, territory_id_of, FALSIFYING_KINDS,
    ABSENT_PREDICATE, CASE_KIND, CONTINUATION_TIES, EFFECT_ADJOURN, PROCEEDING_MOVES,
    FORGEABLE_KINDS, ARMS_KINDS, CONVICTION_MOVED, BAN_KIND, CHALLENGE_KIND, DEGREE_STEP, DETAIN_KIND, DOMINANCE_KINDS, ENDING_ALL_KINDS, ENDING_ANY_ONE, ENDING_BEAT, ENDING_BENCH, ENDING_CARD, ENDING_EXCHANGE, ENDING_HEAD, ENDING_SITTING, ENDING_VERDICT, ENDINGS, FACTION_BY_PROP, HEAD_SEAT, HUNGER_BANDS,
    DECLARED, GROWN_KINDS, INVESTED, LOST, DRAWN, SEASONS_OF_YEAR, UNOPPOSED, WON, SEASON_BAND_FACTORS, SEASON_TERMS, WEATHER_OF_BAND,
    MARCH_TARGET_KINDS, RAZE_TARGET_KINDS, MATTERS, PROPOSITION_MATTER, matter_of_record, OCCASION_ONLY_CLASSES, ORDER_AT_KEY, ORDER_KIND, PROCLAIMED, QUESTION_SOURCES, RECORD_CONTENT, RECORD_KINDS,
    BODY_FACTION, RESOLUTION_KIND, RESOLUTION_SEAT_KEY, SEAT_LARDER_REACH,
    RESTRAINT_KINDS, RUNG_KINDS, SITE_KINDS, STAKES_KEY, STANDING_CROSSED, SUBTREE_OCCUPATION_KINDS, TALLY_AXES, TENURE_KINDS, TITLE_DOMAINS,
    FACTION_CREED, faction_prop_id, factions_compatible, is_faction_proposition, settlement_rung_id,
    CASUS_GROUNDS, SEAT_ROW_BY_ID, MARCH_OCCASIONS, ARRIVAL_ONLY_KINDS,
    remove_distance, require_member, require_mortal_cause,
    roster, roster_map, CONSENT_RUNG_KINDS, OCCASION_ANSWERS, COVERT_KINDS,
    task_share,
)
from ..data.rosters import clocks as clock_rows         # B21d.02: the clock rows `clock` and `clock_events_by_claim` fold
from .clock import ClockEvent, SittingEvent, clock_fold  # B21d.02/.03: the one fold, and the two Events as they read one
from ..data.verbs import DISPOSAL_EVENTS                 # B21d.03: the determination's kind, `determine`'s disposal
from ..data.rosters import APPROACH_LAPSED, FABRIC_NEWS, is_season_count
from ..data.rosters import CHALLENGER_KEY           # PREMISE-CHECK: a dead challenger's call-out is closed
from ..data.rosters import is_warrant              # v17 NOTICE/2: the one reading of which paper is a warrant
from ..data.rosters import RECORD_CLASS, record_subclass      # v12 B25.15: the qualified Record class `_stamped` stamps beside the bare one
# v12 B32.04: the readers of an instrument -- the forms, the content key naming one, the deed kind's one verb, and the person-side sides, ground and reading.
from ..data.instruments import ACCORD_FORM, INSTRUMENTS, PEACE_FORMS, PEACE_LETTER, Form  # noqa: F401  (`Form`: `instrument_of`'s return type)
from ..data.rosters import FORM_KEY, FORM_KIND, REFERENT_CLASSES, record_qualifier
from ..data.verbs import KIND_VERB, PLEDGE_SOURCED
from .person_q import paper_read, peace_letters, posted_claims      # v17 PROMPTS/8: the offers of peace he holds
from ..data.instruments import PEACE_FORMS
from .person_q import instrument_ground, instrument_parties, kept
from .person_q import telling_hearers     # whether a man asked a question still believes his asker beside him (`asked_questions`)
from .person_q import heard_dead
from .person_q import RELEASE_KIND
from .person_q import own_station
from ..data.rosters import seat_rank
from ..data.arrangements import determining_arrangement
from .person_q import cited_said, held_cites      # v17 OFFER/5: what he could cite
from .person_q import commanded_read      # v16 S-R04.c2.01: the men a seat of his may order, as his own state names them (`errands`)
from .person_q import DUTY_OATHS, DUTY_PROBATION, SOVEREIGN_FACTION, TIE_KIND, containing_rung_of   # the sovereign's faction; B12c.18: the oath's kind
# IN-09: the Record kinds a held document is an occasion for, derived off the verb table's rows;
# v9 IN-49: the remit acts a seat exercises on a `Rung`-classed referent, the same way.
# v9 IN-27: `_OPENERS_FROM_EFFECTS` is which verbs open which Tenure kind, derived off the effects
# (`OPENERS-DERIVE`); `endings_reached` evaluates the `ENDINGS` vocabulary imported above.
# v10 REM-21: `DECLARED_CLASSES`, the referent classes some row declares, the same way.
from ..data.verbs import (
    ANSWERS_KEY, CITED_KEY, CITES_KEY, CONCLUDED_STEM, DECLARED_CLASSES, DETAINEE_CLASS, DOCKETED_CLASS, PARTY_CLASS, RESTRAINED_CLASS, RESTRAINED_REMIT_ACTS, TARGET_CLASS, DETAINEE_REMIT_ACTS, DISPUTANT_CLASS,
    ENEMY_CLASS, FILING_VERBS, FOUNDER_CLASS, FOUNDING_REMIT_ACTS, HOLDING_CLASS, HOLDING_RECORD_KINDS, CONVENING_REMIT_ACTS, PROCEEDS_DOCKET,
    RECORD_REFERENT_KINDS, RECORD_SUBKINDS_BY_VERB, RUNG_REMIT_ACTS, SEIZE_REMIT_ACTS, WAR_REMIT_ACTS, LARDER_CLASS, LARDER_REMIT_ACTS, MARKET_CLASS,
    FIELD_CLASS, FRONT_CLASS, HAVEN_CLASS, NEEDY_CLASS, OCCUPIED_CLASS, NEEDY_REMIT_ACTS, RESENTED_CLASS, SETTLEMENT_CLASS, UNFINISHED_CLASS, VERB_TABLE, WARRANT_SOURCED, WRIT_ANSWERS, WORN_CLASS, WOUNDED_CLASS,
    _OPENERS_FROM_EFFECTS, UNLICENSED_KINDS, COMPLAINT_CLASS, GOVERNOR_CLASS, MATTER_CLASS,
    NEW_ITEMS_KEY, ACCUSABLE_CLASS, HELD_CLASS, PAPER_CLASS, DAMNING_CLASS, WARRANTED_CLASS,
    ACTORLESS_DOCKETING_KINDS, DOCKET_KIND, DOCKET_PETITION, DOCKETING_KINDS, FIRED_KIND, SCHEDULED_KIND, SITS,       # B27.31: moved to `data/verbs.py`, re-bound by name
)
from ..data.rosters import ERRAND_SEP           # v17 OFFER/4: the join of an errand's man and place
from ..data.verbs import VANTAGE_CLASS            # B26.15 close: `surveil`'s class
from ..data.verbs import DELIVERY_SOURCED, TERMS_DRAFTED          # B28.02: the rows a document is tendered by (`served`'s kinds); B28.09: the rows that draw up a covenant's terms
from ..data.verbs import CHALLENGE_ANSWER_KINDS, CHALLENGE_DECLINED_KIND, CITATION_LAPSED_KIND   # B28.33: and what an unanswered citation reads as; B28.06: what answers a challenge, and what one unanswered reads as; moved to `data/verbs.py`, re-bound by name
from ..data.verbs import RESTIVE_CLASS             # v16 B38.84: the riot-place class the `restive` term stamps
from ..data.verbs import ASKED_KIND, ASKED_SOURCE, ASKER_CLASS, TOPIC_OPERAND   # v12 B25.14: the asked question (`asked_questions`)
from ..gaps import Forbidden, InstrumentDefect, Unspecified
# The asker-first module's readers (it may not import this one; this edge runs the other way).
from .person_q import HELD_BY_PREDICATE
from .person_q import (
    COMPLIANCE_GIVEN, WRIT_ANSWERED_KINDS, LedgerReader, OwnStateReader, addressed_to, content_said, content_value, ledger_names,
    suspicions)
# v9 IN-57: `attention_key`'s tier 2 scores a deed claim by `deed_valence`, one owner per factor.
from .person_q import (
    _seen_index, deed_valence, paired_deed_term, projected_axes)
# v9 SC-02 `22a`: `reception` and `proofs` read which claims record a person's deeds, what each is worth
# to its holder, and which deeds were done TO him, off the same person-side owners `regard` reads.
from .person_q import attributed_deeds, deed_term, grievance_fade, regard, holds_dispute, known_persons, suffered_deeds   # `holds_dispute`: v11 CR-87, the `dispute` stem's one owner
from .person_q import forgiven_since                                                             # B28.05: the forgiveness mark `reception`'s own term reads
from .person_q import leads_held                                                                 # v12 B26.18: the deeds whose doer his ledger does not name
# v12 B11.08: who holds a seat, and whether it is empty, as the ASKER's own claims say (`08_FI_01`); and the existence reading `questions_for` asks of a person subject.
from .person_q import stands_for, held_against, holds_kept, holders_named, vacant_named, addressees_of, content_kind, petition_addressee, recent_claims, stability   # `stability`: B21s.03, the one reader of unrest
from .person_q import ABOUT_KEYS, aggrieved_toward, believed_holder   # B51.04: the one predicate of a person's own grievance, and the held_by reader
# v12 B25.05: the petition's matter and delivery (`complaints_held`, `petitions_held`, `petition_ignored_by`) read the asker's own claims through the person-side owners.
# v11 CR-35 (B21c.02): the seat a docketed election names is its petition's about-key (`petitioned_seat`).
from .person_q import ABOUT_KEYS
# B21b.18: how one person reads a seat-holder's standing, `plot_targets`' first reader (it had no game caller before).
from .person_q import legitimacy
# v12 B11.78: `contradicted_tellers` pairs a told cell against a fresh firsthand one by `record`'s own step (`contradicts`) and reads the teller's `record`.
from .person_q import contradicts, is_cell, record as record_of
# B24.25: `filings` derives what a cited item is as proof, what it weighs and whether it impeaches a Record, off the one owners.
from .person_q import cited_said, claim_origin, claims_by_id, impeaches, proof_kind, proof_weight, teller_weight
# v9 IN-69: the one cosine (`cast.loyalty` calls it too).
from ..data.pursuits import pursuit_cosine_axes, to_axes
# v9 IN-67: `goal_referents` reads a goal's `object:` off the ONE loader and a `deed_doers` goal's
# doers off the person-side family.
from ..data import goals as _goals
from .person_q import _KIND_STRATA, deed_doers, stance_toward   # `stance_toward`: B43.09, a faction id's own stance row in `opinion_of`'s regard
# v9 IN-70: a person's opinion of a faction -- the formula person-side, membership and the faction's
# expectations here; the doer of a paired deed is the pairing rule's (IN-58).
from ..data.verbs import DEED_KINDS, EVENT_KINDS, VERB_CAPABILITY, VOCATION_SOURCED
from .person_q import PAIRED_KINDS, opinion
from ..state.attribution import (  # noqa: F401 -- re-exported
    a_stage_unmatured, actor_of, anchor_of, causing_act, covers_on, event_by_id, matured_terms)
from ..state.carriers import Act, Claim, Person, Proposition, Question, Said, Site, Tenure, Underway, confined, in_custody, put_off, subject_of
# ⚠ `parent_of` AND `descendants` ARE RE-EXPORTED, NOT DEFINED HERE. The write gate's F3 clause needs
# both -- ruling (3)'s parent rung and ruling (4)'s purview subtree -- and the gate is in `state/`,
# which may not import this module. These names are the same function objects as `state/containment`'s.
from ..state.containment import descendants, edges_all, edges_of, edges_to, parent_of  # noqa: F401 -- re-exported
# ⚠ AND `ancestry`/`home_of` BY THE SAME ROUTE: the write gate's `determination` basis asks the
# bench's containment test of the party's home. Same function objects.
from ..state.containment import ancestry, ground_of, home_map, home_of, home_of_one  # noqa: F401 -- re-exported
from ..state.containment import kept_while_reading
# B21.59: the residence kind and the one-person read live in `state/containment.py` (the gate reads a residence); `RESIDE_KIND` is read as
# `world_q.RESIDE_KIND` by boot, the loop and the harness, so it is the one name here that is re-exported as well as used.
from ..state.containment import RESIDE_KIND, _refuse_two_residences, lives_in
# `19`: the bench's two rules, owned by the gate that enforces them (`judging_set` asks both), and
# the seat-authority predicates the `basis` form's stems read (`WorldReader.read`, below).
from ..state.gate import BENCH_BASIS, CONFIRMED_BASES, PETITIONED_DISPOSALS, RECORD_DISPOSAL, SEAT_DISPOSAL, ban_reaches, claim_titles, claimable_seats, heir_of, may_determine, may_dismiss, may_elect, may_fill, may_revoke, may_sit, may_warrant, purview_of, provide_land_holder, purview_reaches, scope_reaches, seat_hold, sits_over
# v11 CR-25: conjuncts (i) and (iv) of a founding, asked by `founds_over` below.
from ..state.gate import MUSTER_ACT, holdings_of, in_holdings, seat_faction, seat_on_parent_of
# ⚠ AND `sworn_to` BY THE SAME ROUTE (v9 IN-40, `H-101`): THE QUERY OF THE LIVE `oblige` EDGES SWORN
# TO A SEAT. `purview_reaches`' oblige clause asks it, and the gate may not import this module, so
# its one body lives in `state/gate.py`; `world_q.sworn_to is gate.sworn_to`. `establishment_of`
# (below) composes on it.
from ..state.gate import sworn_to
# B21.58 (A-20): `at_war`'s last line asks the gate's `may_wage` of each live commit's subject.
from ..state.gate import commands_a_seated, may_admit, may_declare, may_levy, may_wage
from ..state.gate import seat_hold          # M.B3: `under` asks that the giver sits in the seat
# B21b.18 (CP-T09-09): a plot's shape and its one reader live in the gate (`may_recruit` asks it too); `plot_id`, `plot_held`, `plot_targets` below compose on them.
from ..state.gate import PLOT_PREDICATE, is_plot
from ..state.ids import H, ROOT, draw_factory
from ..state.ledgers import present_confidence
from ..state.world import World, rung_kind_ascends
from ..trace_log import TRACE
# v9 IN-07 E1: the `settlements` module's records (the one host leaf a module imports) and the
# role-string resolver its entries are reached through. Neither pulls in module code at import.
from .inputs import (ArmyCommand, ArmyOptionsQuery, Beat, Cond, DrawRecord, DrawRow, Eater, FabricInput, FortInput, HousingInput, LarderInput, Point,
                     ProduceInput, Sitting, SpellInput, SubsistInput, Under, is_dismissed, is_failed, is_filed, is_first, is_voided, written)
from ..data.fixtures import ENTRY_DRAW_ON, PARLIAMENT_READINGS, SITE_YIELD, check_season_weather
from engine.substrate import combat_kit as _combat_kit, composition, troops as _troops


# ===========================================================================
# S17 -- QUERY. THE SIDE COLUMN IS THE ENFORCEMENT.
# ===========================================================================

# ---- resolver-side: World FIRST, always -----------------------------
# `parent_of(w, rung_id)` and `descendants(w, rung_id)` -- see the import above and
# `state/containment.py`.

def r1_aggregate(w: World, rung_id: str, over: Callable[[str], int]) -> int:
    """R-1: COMPUTE ON DEMAND over DESCENDANTS. Never received, never stored. S22.4 cl.3:
    LIVE EDGES ONLY. S6.2: this is a claim about the CONTAINMENT TREE."""
    TRACE.query("r1_aggregate", "resolver")
    return sum(over(d) for d in descendants(w, rung_id))

def aggregate_guard(w: World, name: str, *, per_person_tally: bool = False,
                    over_ended_edges: bool = False) -> None:
    """S22.4 -- THE AGGREGATION BOUNDARY.

    S22.4 clause 2 is a READ-SIDE rule and is therefore checkable by
    GREPPING THE RESOLVER for a Query crossing holders -- a static check, not a runtime one.
    This function is the runtime half and THE CALLER VOLUNTEERS ITS OWN VIOLATION, which
    detects nothing on its own. `commit_count_guard` below is the part that actually
    detects, because it inspects the edge set rather than trusting a flag."""
    if per_person_tally:
        raise Forbidden(
            f"resolver-side Query '{name}' aggregates per-person tallies ACROSS HOLDERS",
            "S22.4", law="L3 clause 2 -- THAT IS STORED, MONOTONE, NEVER-DECAYING UNREST IN ALL BUT NAME -- worse than the field L3 banned, because the banned field could at least go down")
    if over_ended_edges:
        raise Forbidden(
            f"Query '{name}' composes over ENDED edges and is monotone", "S22.4",
            law="L3 clause 3 -- any Query monotone in the ENDED-edge set is a ratchet and is REFUSED. `count{commit}` over live AND ended rows is monotone; `count{hold: until != null}` is revocations-ever; each is built only from 'structural' edges and each EVADES clause 2")

def single_holder_counter(w: World, person: str, axis: str, registry: set[str], *,
                          kinds: Optional[frozenset] = None, about: Optional[str] = None) -> int:
    """L3 CLAUSE 1 -- a monotone counter per `(Person, axis)`, which the clause EXPLICITLY PERMITS.

    The head, verbatim: *"a monotone counter exists ONLY per `(Person, axis)` where `axis`
    is on a closed registry"*, and its own note calls such a counter **"legal, since every
    increment is in the holder's own ledger"**. Clause 2 bars only the CROSS-HOLDER SUM.

    What this raises when it is missing is THE CLOSED REGISTRY.

    B12b.13: THE BODY `tally_reached` COMPOSES ON. With `kinds` (an axis of `rosters.yaml: tally_axes`) it counts the claims in the
    person's OWN ledger whose predicate is one of the kinds and, with `about`, whose subject is that one referent; with neither it
    counts the claims whose predicate is `axis`, as the probes read it."""
    TRACE.query("single_holder_counter", "resolver")
    if not registry:
        raise Unspecified(
            f"the closed `axis` registry L3 clause 1 requires (asked for '{axis}')",
            "S22.4",
            needs="a closed roster of axes, and a write-matrix row admitting the increment",
            law="L3 clause 1 permits a monotone counter PER (Person, axis) -- 'legal, since every increment is in the holder's own ledger' -- but ONLY where `axis` is ON A CLOSED REGISTRY. No such registry exists in the chain, and no S30 row admits the write. S54 item 6 adds that the axis must not be spelled `exposure` bare, or it collides with the need scalar",
        )
    if axis not in registry:
        raise Forbidden(f"axis '{axis}' is not on the closed registry", "S22.4",
                        law="L3 clause 1 -- ONLY where `axis` is on a closed registry")
    if kinds is None:
        return sum(1 for c in w.persons[person].ledger if c.predicate == axis)
    return sum(1 for c in w.persons[person].ledger if c.predicate in kinds and (about is None or c.subject == about))


def tally_reached(w: World, p: Person) -> tuple:
    """THE TALLIES `p` HAS FILLED (B12b.13, `09_WR_provided_arcs` edit 1; rulings A-47, A-48, L3 clause 1, L5), `vacancies`' shape: for
    each axis of `rosters.yaml: tally_axes`, in the file's order, each referent of the axis's `about` class about which `p`'s OWN ledger
    holds at least `at` claims of the axis's `counts` kinds (`single_holder_counter`, the body: one counter per (person, axis), never
    summed across holders), sorted by id, never twice. `()` while the registry is empty, as shipped, and for a person whose ledger
    holds no full tally. A referent's class is asked of the World (`class_of`, as `stage_referents` asks it); no claim and no count is.

    ⚠ IT OPENS A QUESTION AND DECIDES NOTHING (L5, A-47): nothing fires at the count. `questions_for` stamps the referent (it marked the
    question `mandatory` until B51.04 deleted the unread mark); what he does with it is the chooser's draw. Resolver-side and read-only."""
    if not TALLY_AXES:
        return ()
    registry = set(TALLY_AXES)
    out: list = []
    for axis, m in TALLY_AXES.items():
        kinds = frozenset(m["counts"])
        for ref in sorted({c.subject for c in p.ledger if c.predicate in kinds and w.class_of(c.subject) == m["about"]}):
            if ref not in out and single_holder_counter(w, p.id, axis, registry, kinds=kinds, about=ref) >= m["at"]:
                out.append(ref)
    return tuple(out)


def commit_count_guard(w: World, edges: list[Tenure], name: str) -> int:
    """The DETECTING half of clause 3: it looks at the rows, not at a flag."""
    ended = [t for t in edges if not t.live]
    if ended:
        raise Forbidden(
            f"aggregate '{name}' composed over {len(ended)} ENDED edge(s)", "S22.4",
            needs="filter to until == null before summing",
            law="L3 clause 3 -- ended Tenures PERSIST as historical claim subjects (S15.2), so a count over live AND ended rows is monotone non-decreasing. That is a ratchet built entirely out of 'structural' edges")
    return len(edges)

def lateral(w: World, name: str, kind: str) -> list[Tenure]:
    """S6.2/S38 -- THE LATERAL GRAPH. Not governed by R-1/R-2. Resolver-side, World first,
    therefore unreachable from choose() BY CONSTRUCTION."""
    TRACE.query(f"lateral:{name}", "resolver")
    return [t for t in edges_all(w, kind) if t.live]

def verbs(w: World, site: Site, floors: dict[str, int]) -> set[str]:
    """S12.1 -- condition GATES VERBS. The comparison is on a SUMMED FIXED-POINT INT."""
    TRACE.query("verbs", "resolver")
    return {v for v, floor in floors.items() if site.condition >= floor}

def hold_force(w: World, obj: str) -> Optional[Tenure]:
    """S15 -- `hold` is 1 PER OBJECT. S54 item 20's lawful form rests on this cardinality."""
    live = [t for t in edges_to(w, "hold", obj) if t.live]
    if len(live) > 1:
        raise Forbidden(f"{len(live)} live `hold` Tenures on {obj}", "S15",
                        law="S15 -- `hold` cardinality is 1 PER OBJECT")
    return live[0] if live else None


def docketed(w: World, matter: Optional[str]) -> list[dict]:
    """THE DOCKET ITEMS NAMING `matter` -- the one owner of *is this matter before a room* (plan
    position `19`; `21_RECONCILIATION.md` PHASE 2 step 10). Read by the reader's `docket` branch
    (`exists:DocketItem`, `determine`'s docket conjunct) and by the two effects that write the
    cell: `open_case` declines a matter it already holds (`docket_holds`), and `determine` takes the matter off it.

    A docket item is a plain dict on `World.docket` (a `_STATE_SEQUENCES` member, so the content
    hash folds it): CALENDAR forms one per sitting with `matter: None` (`loop/calendar.py`, an empty
    slot), and `open_case` fills the nearest open slot, by ancestry from the matter's place, when the
    matter is a person (v9 SC-01 fired-slot step, `slot_for`) or, where none is open, appends `{"date": None, "matter": <subject>,
    DOCKET_ARRANGEMENT: <row id or None>, DOCKET_PETITION: <Record id or None>}` -- a filled slot has
    the same keys and keeps its `date` (v9 SC-03a, K-55: the item names the arrangement
    it is heard under and the petition it rose from; `docketed_under` reads the first). `matter is None` is never
    docketed -- an empty slot names nothing, and a `None` subject asks about nothing -- so a
    determination that CLEARS an item's matter (writes it back to `None`) takes the matter off the
    docket without deleting the slot the calendar formed."""
    if matter is None:
        return []
    return [d for d in w.docket if d.get("matter") == matter]


# v9 SC-03a (#453 §10.4 step 2b, K-55): THE TWO KEYS A DOCKET ITEM GAINED, named once, `TERM_KEY`'s
# shape (`loop/effects_governance.py`) -- each is also the PAYLOAD key a hand-built `open_case`
# declares it under, so the act's word and the item's word cannot drift. `DOCKET_ARRANGEMENT` names an
# `arrangements.yaml` row (`_eff_determine` reads the kind it `disposes:`); `DOCKET_PETITION` names the
# `petition` Record the matter rose from (its reader, `interrogate` and the contested bench reading the
# charge the petition's `terms` names, is #453 §10.4 step 5's, not yet built). A computed `open_case`
# carries neither -- no operand channel names them (`H-80`/§F1) -- and writes both as `None`.
DOCKET_ARRANGEMENT = "arrangement"
# B24.01 (`IS-B2-SC-02`): THE CASE FILE THE ITEM NAMES -- the `Record` `open_case` minted for the matter, written by `_docket_item`. A computed or
# calendar-formed item without one reads `None`; `carry` writes none, a carried petition being its own file (`case_file_of`).
DOCKET_CASE = "case"
#: v19 COURT NAMED: the docket item's key for the court a case opened in play waits at -- its opener's seat rung, a rung id. Read by `court_of` and `waits_at`; an item naming none (a carried petition,
#: a hand-planted one) reads as before.
DOCKET_VENUE = "venue"
# B24p.24 (V2 p2 §H): THE TWO KEYS A DOCKET ITEM GAINED -- who arranged its sitting and how hard (`rig`, a `rosters.yaml: rig_levels` member). Written by
# `_docket_item` and read by `seam/wrappers/sigma.py::arranged_by`, which hands them to the proceeding's builder.
DOCKET_ARRANGER = "arranger"
DOCKET_RIG = "rig"


def case_file_of(w: World, item: dict) -> Optional[str]:
    """THE CASE FILE A DOCKET ITEM NAMES (`IS-B2-SC-02`): the Record `open_case` minted for it (`DOCKET_CASE`), else the petition `carry`
    docketed (`DOCKET_PETITION` -- a carried petition is its own case file), else `None` (a slot CALENDAR formed, a computed item). The one reader:
    nothing reads the `case` key directly. `w` is the world the id is read in; the id is not checked against `w.records` here."""
    return item.get(DOCKET_CASE) or item.get(DOCKET_PETITION)


def case_file_for(w: World, matter: Optional[str]) -> Optional[str]:
    """THE CASE FILE A MATTER'S DOCKET ITEM NAMES (`case_file_of`) where the world still holds that Record, else `None`: a computed or calendar item names none. The one reading of
    'the case file of this matter' for the speech that files an item (`filings`), the sitting that is written on it (`_eff_determine`) and the host that reads its exhibits (`sigma`)."""
    return next((c for c in (case_file_of(w, i) for i in docketed(w, matter)) if c in w.records), None)




def tie_live(w: World, actor: Optional[str], to: Optional[str]) -> bool:
    """v12 B25.28: IS THE ACTOR'S OWN `tie` TO `to` LIVE -- the one reading of 'a bond already made', which `untied`'s stem (the `already` conjunct a `tie` is refused on BEFORE the draw) and `_eff_tie`'s
    decline (the second line, for a hand-planted order) both ask. Directed (`04` §A.3 row 9): his edge to `to`, never `to`'s to him."""
    return any(t.kind == TIE_KIND and t.subject == actor and t.object == to and t.live for t in w.tenures)


HOLDS_MOOD = "HOLDS"   # the mood of a reading a person holds to be so (S2B §2: "a `HOLDS` reading"); named here for `construal`'s mint (the S2B §2 mood, not a question source's: `utter_mood_by_source` is a different table that happens to hold the same word)


def writ_terms(w: World, writ) -> Optional[Proposition]:
    """v12 B25.16 (S2B §2, step 1): THE PROPOSITION A WRIT'S TERMS NAME -- the id under its kind's about-key (`person_q.ABOUT_KEYS`, the one owner: `terms` for a
    dispensation) where it is a Proposition the world holds; `None` for no Record, a kind with no about-key, or terms that name anything else (a place, a person).
    Read by `construal` and by the `clarity` member of the obstacle (`seam/wrappers/sigma.py::_clarity_of`)."""
    rec = w.records.get(writ) if isinstance(writ, str) else None
    content = getattr(rec, "subject_matter", None)
    tid = content.get(ABOUT_KEYS.get(rec.kind)) if isinstance(content, dict) else None
    return w.propositions.get(tid) if isinstance(tid, str) else None


def construal(w: World, actor: Optional[str], writ) -> Optional[tuple]:
    """v12 B25.16 (S2B §2, steps 1-2): WHAT A PERSON READS A WRIT'S TERMS TO BE, WHERE HE READS THEM OTHERWISE -- `(terms, his value)`: the writ's terms Proposition
    (`writ_terms`) and the value of the newest claim his OWN ledger holds on the terms' `(subject, predicate)` (`LedgerReader`'s comparator at the world's tick,
    `_reader_at`; F8: the actor's own ledger and no other's). `None` where the writ's terms name no Proposition, he holds no claim on that cell, or his value is the
    terms' own: he has nothing to construe. THE ONE OWNER of steps 1-2, asked before the draw by the `reads_otherwise` stem (`construe`'s conjunct, so a refused act
    costs no draw) and again by `loop/effects_information.py::_eff_construe`, which mints the reading from it."""
    terms = writ_terms(w, writ)
    p = w.persons.get(actor) if isinstance(actor, str) else None
    if terms is None or p is None:
        return None
    his = _reader_at(w, p.ledger).read(terms.subject, terms.predicate)
    return None if his is UNKNOWN or his == terms.value else (terms, his)


def maker_of(w: World, rid) -> Optional[str]:
    """THE PERSON WHO MADE THE RECORD `rid`, alive or not: the actor of its creating Act, or `None` where there is none."""
    return getattr(_creating_act(w, rid) if isinstance(rid, str) else None, "actor", None)


def issuer_of(w: World, rid) -> Optional[str]:
    """v12 B25.16 (OBS §2 member 25): THE PERSON WHO MADE THE RECORD `rid` -- the actor of the Act that caused its creating Event (`_creating_act`, `issuing_seat`'s read),
    or `None` (a hand-planted Record, an Event no act caused). The issuer a construer may hold above himself (`seam/wrappers/sigma.py::_deference_of`)."""
    actor = maker_of(w, rid)
    return actor if actor in w.persons else None


def case_file_held(w: World, item: dict) -> bool:
    """v12 B24a.05 (CR-61): IS THE FILE A DOCKET ITEM NAMES STILL THERE -- true for an item naming none (a hand-built or calendar-formed item: nothing to lose), else exactly when
    the Record `case_file_of` names is in the world (`destroy_record` removes it; a holder's death closes his `hold` and leaves the file standing, the same meaning
    `case_file_for` reads, so the speeches that file onto it and the `determine` that sits on it agree). Read by `determine`'s `case` conjunct and by `_eff_open_case`,
    which restarts a matter whose file is gone."""
    rid = case_file_of(w, item)
    return rid is None or rid in w.records


# B27.01 (ACQ edits 2-3, PRES §4.3-§4.6) -- A DISMISSED OR LAPSED MATTER, READ BACK. A failed determination is written on the case file as a `failed` stage and, at the file's `ballots`-th, a
# `dismissed` one (`queries/inputs.py::FAILED_STAGE`); a docket item held too long lapses by MATTER's own `matter.lapsed` Event and writes NO stage (`(Record, stages)` is a RES cell, so a MATTER append
# would be refused by the gate). The three readers below are the one owner of each reading; the `sitting` and `fresh` conjuncts, `_eff_determine` and `_admits` ask them and keep no copy.
LAPSED_KIND = "matter.lapsed"       # the kind `loop/matter.py`'s lapse pass emits; named here once for its reader
(DETERMINE_REFUSED,) = VERB_TABLE["determine"].refusal_for("bench")     # the one kind every key of `determine`'s `emits_on_refusal` answers (`refusal_note`); `void_cause` reads it


def _lapse_pairs(w: World) -> list:
    """EVERY `matter.lapsed` EVENT OF THE LOG with the docketing Event it cites (`causes[0]`: the `case.opened` or `petition.carried` that put the item there, `lapsing_items`), `[(lapsed, docketing or None)]`.
    The log is the record of a lapse (the item is gone from the docket and no stage was written), so this is read from it; `[]` where nothing ever lapsed (the log's own filing by kind, and one pass over it only then)."""
    lapsed = [e for _, e in w.log.of_kinds((LAPSED_KIND,))]
    if not lapsed:
        return []
    wanted = {c for e in lapsed for c in e.causes}
    by_id = {e.id: e for e in w.log if e.id in wanted}
    return [(e, by_id.get(e.causes[0]) if e.causes else None) for e in lapsed]


def _matters_of(w: World, subject) -> tuple:
    """`(matters, files)` A SUBJECT STANDS FOR WHEN PUT BEFORE A ROOM: a person is his own matter; a petition (a `carry`'s subject) is its own file and its `terms` (what it is ABOUT, `ABOUT_KEYS`) the matter."""
    matters, files = {subject}, set()
    rec = w.records.get(subject) if isinstance(subject, str) else None
    if rec is not None and rec.kind == PETITION_RECORD_KIND:
        files.add(subject)
        about = ABOUT_KEYS.get(rec.kind)
        said = (rec.subject_matter or {}).get(about) if about else None
        if isinstance(said, str):
            matters.add(said)
    return matters, files


def reopening_barred(w: World, subject) -> bool:
    """B27.01 (PRES §4.5) -- IS `subject` BARRED FROM BEING PUT BEFORE A ROOM AGAIN WITHOUT SOMETHING NEW: a case file carries a `dismissed` stage naming it, or a `matter.lapsed` Event cites a docket item
    that was put there for it, within `Fixtures docket_lapse` seasons of now (`None`, the control, bars for ever: nothing lapses, but a dismissal stands). The ONE reader of `fresh`. A matter the
    docket still holds is no lapse's or dismissal's concern here (`open_case` and `carry` decline it on `docketed`)."""
    matters, files = _matters_of(w, subject)
    lapse = w.fixtures.get("docket_lapse")

    def within(tick: int) -> bool:
        return lapse is None or w.tick - tick <= lapse
    for r in w.records.values():
        # v18 COUNCIL/2: a request for a council's count that was dismissed bars that request again, and is no dismissed charge against the man who asked.
        if r.kind in (CASE_KIND, PETITION_RECORD_KIND) and any(is_dismissed(st) and within(st[0]) and (r.id == subject if _counted_rung(w, r.id) else st[3] in matters) for st in r.stages):
            return True
    scope = matters | files
    return any(dock is not None and within(e.emitted_at) and _docketing_ref(w, dock) in scope
               for e, dock in _lapse_pairs(w))


def fired_tick(w: World, date: dict) -> Optional[tuple]:
    """H-1181 -- WHEN A DATE FIRED, `(season, day)` (v17 M.D6: a court may sit in the season it was called): the time of the first `date.fired` Event about its venue at or after its `due_at` (CALENDAR fires a Date at the first barrier at which it is due, so
    that Event is the Date's own: another Date of the venue due then fired at the same barrier, one due earlier at an earlier one), read from the log's tail and stopping where the log falls behind `due_at`.
    `due_at` where the Date has no such Event (a hand-built fired Date) and `None` for a Date with no `due_at`: an on-time firing reads `due_at`, as it did, and an OVERDUE one (B36.09) reads the late barrier it fired at."""
    if date.get("due_at") is None:
        return None
    due, venue = (date["due_at"], due_day(date)), date.get("venue")
    at = due
    for _, e in reversed(w.log.of_kinds((FIRED_KIND,))):
        if e.emitted_at < due[0]:
            break
        if anchor_of(w, e) == venue and (e.emitted_at, e.day or due[1]) >= due:
            at = e.emitted_at, e.day or due[1]
    return at


def sitting_asked(w: World, subject) -> bool:
    """B27.01 (PRES §4.4) -- HAS THE BENCH ALREADY FAILED THIS MATTER AT THE SITTING ITS DOCKET ITEM IS HEARD AT: the case file carries a `failed` stage whose tick is at or after the tick the item's Date
    fired (`fired_tick`: its `due_at` when CALENDAR fired it on time, the late barrier when it fired overdue); an item with no Date has no sitting, so the tick is the present one (a bench asked twice in one fold). The ONE reader of `sitting`: with `ballots` 1 it
    cannot bind (a failure dismisses, and the matter leaves the docket); it is what stops a bench with `ballots` 3 asking three times in one fold."""
    for item in docketed(w, subject):
        rec = w.records.get(case_file_of(w, item))
        if rec is None:
            continue
        date = w.dates.get(item.get("date"))
        since = fired_tick(w, date) if date is not None else None
        if any(is_failed(st) and (st[0], getattr(w.acts.get(st[2]), "day", 0) or season_days(w.fixtures)) >= ((w.tick, FIRST_DAY) if since is None else since) for st in rec.stages):       # an act that names no day was the season's last word
            return True
    return False


def void_cause(e) -> Optional[str]:
    """B27.12 (VERD edit 2) -- THE CONJUNCT A `determine.refused` EVENT REFUSED AT, where it is one that leaves a sitting unable to decide: `"bench"` (the `bench` basis read False: nobody who may
    determine sits over the matter) or `"quorum"` (the bench is smaller than the Fixture `bench_quorum`), else `None`. Read off the Event's own `observed`, which a refusal carries up to and including the clause that
    refused it (the kind is one for every key, `refusal_note`): the last read is the clause's own, and the `quorum` clause is two reads, the bench's size and the threshold it is held against.
    Every other clause (`party`, `docket`, `case`, `sitting`, `write`) is no sitting that could not decide, and answers `None`."""
    if e.kind != DETERMINE_REFUSED or not e.observed:
        return None
    last = e.observed[-1]
    if last.predicate.partition(":")[0] == "bench" and last.value is False:
        return "bench"
    size = next((o.value for o in e.observed if o.predicate == "bench.size"), None)
    if last.predicate == "quorum" and isinstance(size, (int, float)) and isinstance(last.value, (int, float)) and size < last.value:
        return "quorum"
    return None


def unvoided_refusals(w: World, venue: Optional[str]) -> list:
    """B27.12 (VERD edit 2; C-17) -- THE SITTINGS OF `venue` THAT COULD NOT DECIDE AND HAVE LEFT NO MARK: `[(case file id, cause, refused act id), ...]` in log order, one for each `determine.refused` Event
    that `void_cause` reads, whose act named a matter still docketed at a Date of `venue` (`slot_venue`) with a case file the world holds, emitted at or after the tick that Date fired (`due_at`: an earlier
    refusal was another sitting's), and whose act the case file carries no `voided` stage for. A refused act writes nothing (`04` §C.4), so the refusal path is not edited: this is the READ the next
    `convene` of the venue writes from, and a matter a later determination or dismissal took off the docket is no longer one (`docketed` names it no more). Computed when asked, stored nowhere."""
    if venue is None:
        return []
    out, seen = [], set()
    for e in w.log:
        cause = void_cause(e)
        if cause is None:
            continue
        a = causing_act(w, e)
        matter = a.payload.get("subject") if a is not None and isinstance(a.payload, dict) else None
        for item in docketed(w, matter):
            file, date = case_file_of(w, item), w.dates.get(item.get("date")) or {}
            if file not in w.records or date.get("venue") != venue or e.emitted_at < date.get("due_at", 0) or (file, a.id) in seen:
                continue
            if not any(is_voided(st) and st[3] == a.id for st in w.records[file].stages):
                out.append((file, cause, a.id))
                seen.add((file, a.id))
    return out


#: THE VERBS WHOSE CELL CARRIES THE `fresh` CONJUNCT, read off the table (the rows that put a matter before a room): the acts `something_new` reads `NEW_ITEMS_KEY` on.
REOPENING_VERBS = frozenset(v for v, row in VERB_TABLE.items() if row.requires_typed is not None and "fresh" in row.requires_typed.conjuncts())


def new_items_malformed(a) -> bool:
    """B27.01 (PRES §4.5 (b)) -- AN ACT'S `new_items` THAT IS NO LIST OF IDS: the Act-schema half of the rule, refused by the effect (`_eff_open_case`, `_eff_carry`) as its other payload keys are, before anything is written. Absent is well-formed."""
    d = a.payload if isinstance(a.payload, dict) else {}
    items = d.get(NEW_ITEMS_KEY)
    return items is not None and (not isinstance(items, (list, tuple)) or not items or any(not isinstance(i, str) for i in items))


def something_new(w: World, a) -> bool:
    """B27.01 (PRES §4.5 (b)) -- DOES THE ACT BRING SOMETHING NEW to a matter a dismissal or lapse bars: it carries `new_items`, and each is HELD by the actor (a `Claim` in his own ledger, or a Record he holds, as `filings`
    reads a cite) and is not among what the matter's earlier case files already carry as `filed` (a claim compared by the `Said` it is cited as, a Record by its id). `False` for any other verb, an absent
    or malformed key, an item he does not hold, or one already put to the bench. The ONE reader of the waiver: `loop/resolve.py::_admits` reads `fresh` as True for the act that passes it."""
    if a.verb not in REOPENING_VERBS or new_items_malformed(a):
        return False
    items = (a.payload if isinstance(a.payload, dict) else {}).get(NEW_ITEMS_KEY)
    p = w.persons.get(a.actor)
    if not items or p is None:
        return False
    subject = a.payload.get("subject")
    if not isinstance(subject, str):
        return False
    matters, files = _matters_of(w, subject)
    spent = []
    for r in w.records.values():
        if r.kind in (CASE_KIND, PETITION_RECORD_KIND) and (r.id in files or any((is_dismissed(st) or is_failed(st)) and st[3] in matters for st in r.stages)):
            spent += [st[4] for st in r.stages if is_filed(st)]
    own = {c.id: c for c in p.ledger}
    held = {t.object for t in p.tenures if t.kind == "hold" and t.live}
    for iid in dict.fromkeys(items):
        if iid in own:
            ref = cited_said(own[iid])
        elif iid in held and iid in w.records:
            ref = iid
        else:
            return False
        if any(ref == s for s in spent):
            return False
    return True


def docketed_row(w: World, subject: Optional[str]) -> Optional[dict]:
    """The `arrangements.yaml` row the act's matter (its `subject`) is docketed under, or `None`: nothing docketed, an item naming no row (every
    computed `open_case`, H-80), or more than one row on one matter (a hand-planted docket, which `_eff_determine` declines rather than choosing
    between: absence refuses, never a guessed row). The one reader: the host's roll (`seam/wrappers/sigma.py`) and the speech that files an item (`filings`) both ask it."""
    rows = docketed_under(w, subject)
    (row,) = rows if len(rows) == 1 else (None,)
    return ARRANGEMENTS.get(row) if isinstance(row, str) else None


def admitted_kinds(fx, docketed: Optional[dict]) -> Optional[tuple]:
    """The proof kinds the docketed row admits -- or `None` for no filter: nothing docketed, or `proof_admission` `off`. The one reader of the admission, for `proofs`' filter and for
    the speech that files an item (`filings`)."""
    return tuple(docketed["admits"]) if docketed is not None and fx.get("proof_admission") == "on" else None


def side_of(actor: str, subject: Optional[str], asks: bool = False) -> str:
    """The side a speech to a matter is on (`SocialContestInput.side`; the `side` of a stage a speech files): the accused's where he speaks to his own matter (the self-plea), else `for`, the
    bearer's -- and the docket's `for` for a determiner's draw. [ASSUMPTION; Jordan to correct; revert: always `for`. Basis: `proceeding_input` seats the first claimant as `for` and the
    matter's other party as `against`.] v18 COUNCIL/2: a man whose matter ASKS a council's count (`asks`, `asks_count`) is accused of nothing: he speaks `for` it."""
    return "against" if subject == actor and not asks else "for"


#: THE CLAUSE A CITING SPEECH IS REFUSED AT (`filings`): its `cites` or `answers` cell. The row is flat, so the refusal's kind is the row's one (`speech.unheard`) and this names the clause on the Verdict.
CITES_CLAUSE = "cites"


class Filing(NamedTuple):
    """ONE CITED ITEM A SPEECH FILES: `ref` what the stage carries (the citer's `Said` of a claim, or the id of a Record), `kind` the `matters` member it is as proof, `rung` the issue rung that kind
    bears on, `weight` its derived weight before the band's share, `origin` the root of its chain."""
    ref: object
    kind: str
    rung: str
    weight: float
    origin: str


class Filings(NamedTuple):
    """WHAT A CITING SPEECH PUTS BEFORE A MATTER: `case` the Record the matter's docket item names (`None` where it names none), `side` the speaker's, `items` each `Filing`, `answers` for each
    stage answered `(index, impeached)`, and `refused` the clause the speech is refused at (`CITES_CLAUSE`) or `None`."""
    case: Optional[str]
    side: str
    items: tuple
    answers: tuple
    refused: Optional[str]


def matter_of_proposition(w: World, pid) -> Optional[str]:
    """B25.17 (IS-B2-SC-07 step 1): THE `matters` MEMBER A PROPOSITION IS AS PROOF, or `None` -- the kind its minting verb's carrier names (`rosters.yaml: matters`, `PROPOSITION_MATTER`:
    `Proposition:construe` is a `construal`), read off the act that made it (`minting_verb`). A Proposition no such act made (the terms of a writ, an utterance, a hand-planted one) is no proof
    and is `None`: it is not citable, as before. The one reader, for the speech that files it (`filings`) and the exhibit it becomes (`sigma._exhibits_of`)."""
    return PROPOSITION_MATTER.get(minting_verb(w, pid)) if isinstance(pid, str) and pid in w.propositions else None


def _citer(w: World, p: Person, d: dict, answering: bool) -> tuple:
    """`(case, its stages, take)` FOR ONE PERSON CITING ON ONE MATTER (`filings`' rules, read once): `take(cid, items)` is `(Filing, the claim or None)` where the cite `cid` is
    admitted beside `items`, the filings already taken, else `None`. Whether a cite is admitted turns on those before it only through `items`, so `citable_to` asks each once."""
    case = case_file_for(w, d.get("subject"))
    stages = w.records[case].stages if case is not None else []
    side = side_of(p.id, d.get("subject"), asks_count(w, d.get("subject")))
    admits = admitted_kinds(w.fixtures, docketed_row(w, d.get("subject")))
    own = claims_by_id(p.ledger) if d.get(CITES_KEY) else {}      # read only by a cite
    held = {t.object for t in p.tenures if t.kind == "hold" and t.live}
    cited, weigh = d.get(CITED_KEY) or {}, teller_weight(p, w.fixtures, w.tick)
    standing = [st[4] for st in stages if is_filed(st) and st[2] == side and isinstance(st[4], Said)]       # what stands for his own side already

    def take(cid: str, items) -> "tuple | None":
        if cid in own:
            c = own[cid]
            ref = cited.get(cid) or cited_said(c)
            kind = proof_kind(ref) or ("testimony" if answering else None)
            if kind is None or any(contradicts(ref, o) for o in (*standing, *(i.ref for i in items if isinstance(i.ref, Said)))):
                return None
            weight = (float(proof_weight(ref)) if proof_kind(ref) is not None else 1.0) * weigh(c)
            item = Filing(ref, kind, MATTERS[kind]["bears_on"], weight, claim_origin(ref.chain, p.id))
        elif cid in held and cid in w.records:
            kind = matter_of_record(w.records[cid].kind)
            item = Filing(cid, kind, MATTERS[kind]["bears_on"], 1.0, cid)
        elif cid in held and matter_of_proposition(w, cid) is not None:      # B25.17: a construal he holds, cited by its id beside the terms' writ (origin the reading itself, as a Record's)
            kind = matter_of_proposition(w, cid)
            item = Filing(cid, kind, MATTERS[kind]["bears_on"], 1.0, cid)
        else:
            return None
        if admits is not None and item.kind not in admits:
            # v19 COURT: WHOEVER BROUGHT A MATTER MAY ALWAYS PUT THE PAPER IT RESTS ON (a request for a count is heard under a row that admits nothing). Where the row does not admit its kind it
            # weighs nothing: it is heard and proves nothing. [ASSUMPTION; Jordan to correct]
            if cid != case or p.id != bringer_of(w, d.get("subject")):
                return None
            item = item._replace(weight=0.0)
        return item, (own[cid] if cid in own else None)

    return case, stages, take


def filings(w: World, a) -> Filings:
    """B24.25 (EVID_B "Exact edits" 4; FI_05_B E-1, E-2; ADM) -- WHAT AN ACT THAT CITES OR ANSWERS FILES, AND WHETHER IT MAY BE ATTEMPTED AT ALL. The ONE READER: `loop/resolve.py::_admits` refuses
    on `refused` BEFORE THE DRAW, and `loop/effects_information.py::_eff_speak` writes the stages from `items` and `answers`, so what was admitted is what is written.
    `Act.payload["cites"]` is ids only (E-1), each a `Claim` in the actor's OWN ledger or a Record he holds (a live `hold`), refused otherwise, and refused where its kind is not one the matter's row
    admits (`proof_kind` for a claim, the Record's `matters` carrier for a Record; `admitted_kinds`), and refused where it contradicts an item already standing for the actor's own side or another cite of
    the same act (rule 2, the filing refusal). A claim's stage carries the `Said` the act carries for it (`CITED_KEY`, copied at CHOOSE) else one read off his own ledger (F8: no other person's is opened);
    its weight is `proof_weight` times how much the actor's own ledger weighs it (`teller_weight`, the hop discount of a told one), a Record's 1; its origin the root of the claim's chain, else the actor
    (a firsthand claim is his own), else the Record itself. `answers` are the places of filed stages of the OTHER side, each `impeached` where a cite is a held finding that the answered Record is forged
    (`person_q.impeaches`).
    [ASSUMPTION; Jordan to correct; revert: refuse a claim `proof_kind` has no kind for, always -- basis: an ANSWER cites a claim of the same cell and a different value, which is no deed, so its kind is
    `None`; one that answers is read as `testimony`, one that does not is refused as no proof (a withheld confession, B24.23, among them)]
    [ASSUMPTION: a Record's origin is the Record itself -- the tree carries no maker for one to name -- and a cited oath edge has no stage shape, so a cite that is no Record or ledger claim is refused]."""
    d = a.payload if isinstance(a.payload, dict) else {}
    cites, answers = d.get(CITES_KEY), d.get(ANSWERS_KEY)
    side = side_of(a.actor, d.get("subject"), asks_count(w, d.get("subject")))
    if cites is None and answers is None:
        return Filings(None, side, (), (), None)
    refuse = Filings(None, side, (), (), CITES_CLAUSE)
    p = w.persons.get(a.actor)
    if p is None or not isinstance(cites if cites is not None else (), (list, tuple)) or not isinstance(answers if answers is not None else (), (list, tuple)):
        return refuse
    case, stages, take = _citer(w, p, d, bool(answers))
    items, claims = [], []
    if any(not isinstance(cid, str) for cid in (cites or ())):      # BEFORE the dedupe hashes them: an unhashable cite (a list) is a refusal, not a TypeError
        return refuse
    for cid in dict.fromkeys(cites or ()):
        got = take(cid, items)
        if got is None:
            return refuse
        item, c = got
        items.append(item)
        if c is not None:
            claims.append(c)
    marked = []
    for idx in answers or ():
        if not isinstance(idx, int) or isinstance(idx, bool) or not 0 <= idx < len(stages) or not is_filed(stages[idx]) or stages[idx][2] == side:
            return refuse
        ref = stages[idx][4]
        marked.append((idx, isinstance(ref, str) and any(impeaches(c, ref) for c in claims)))
    return Filings(case, side, tuple(items), tuple(marked), None)


def true_paper(w: World, ref) -> bool:
    """v19 COURT: IS A CITED ITEM TRUE. A Record (or a reading he holds) is, unless an Event of a `falsifying_kinds` kind names it (`record.forged`, `cover.assumed`: `person_q.impeaches`' kinds).
    A claim is, where the world did the deed: a logged Event of its kind changed the claim's subject, or was caused by an act he did or one done on him. [ASSUMPTION; medium; Jordan to correct:
    a deed the world seeded with no Event reads as untrue]"""
    if not isinstance(ref, Said):
        return not any(e.kind in FALSIFYING_KINDS for _, e in w.log.naming((ref,)))
    for _, e in w.log.of_kinds((ref.predicate,)):
        if any(c.subject == ref.subject for c in e.changes):
            return True
        if any((act := w.acts.get(c)) is not None and ref.subject in (act.actor, subject_of(act)) for c in e.causes):
            return True
    return False


def speech_band(w: World, a, band: str) -> str:
    """v19 COURT: THE BAND A SPEECH IS HEARD AT. A man speaking to his own matter -- the one it is about, or whoever brought it (`bringer_of`) -- and citing a true paper (`true_paper`) is not turned
    against himself by the speaking: a lost draw reads `Partial`, the held matter. Every other act and band is as drawn. Asked by the fold, once, of what the roll gave."""
    if a.verb not in FILING_VERBS or band != DEGREE_LABEL[Degree.FAILURE]:
        return band
    matter = a.payload.get("subject") if isinstance(a.payload, dict) else None
    if matter is None or (a.actor != matter and a.actor != bringer_of(w, matter)):
        return band
    f = filings(w, a)
    return DEGREE_LABEL[Degree.PARTIAL] if f.refused is None and any(true_paper(w, i.ref) for i in f.items if i.ref != f.case or a.actor == matter) else band


def hearing_terms(w: World, a) -> tuple:
    """`(first_heard, cited, answered_over)` OF ONE ACT FROM ONE `filings` READ (B24.26, B24.35, B24.43): what the proceeding's host (`seam/contest.py`) and the chooser's
    believed odds (`sigma._believed_proceeding_chance`) hand a hearing's builder together. A refused act (never drawn) reads `False`, `()` and `None`.

      * `first_heard` -- a filing verb's act whose `answers` name a filed stage carrying the first-heard mark (`is_first`); the answering `speak`'s host builder reads it into the
        `first_heard` term of the speech's obstacle (`Input.first_heard`).
      * `cited` -- the `matters` kinds of the items its `cites` file, in the order cited, each once; the proceeding's host reads it into `Present.backed`'s `cites` condition.
      * `answered_over` -- the weight the item the act answers holds over its answer, `None` for an act that answers nothing: for each stage the act answers, the stage's weight less the
        heaviest of the act's own cited claims that contradicts it (`contradicts`; none, when the answer is a finding that the Record is forged), floored at 0; the greatest where it
        answers several. It is the board's `proceeding._answerable` `over`, read at the speech: the abridged speech's difficulty is `answer_ob`, and it meets the `answer` term on this
        weight. [ASSUMPTION; Jordan to correct; revert: the plain speech's difficulty -- basis: the answering act's own weights stand in for the board's, which the speech has none of: an
        answered stage's `weight` is what it was filed at, an answer's is its derived weight before the band's share]"""
    f = filings(w, a)
    if f.refused is not None:
        return False, (), None
    kinds = tuple(dict.fromkeys(i.kind for i in f.items))
    if a.verb not in FILING_VERBS or f.case is None:
        return False, kinds, None
    stages = w.records[f.case].stages
    first = any(is_first(stages[i]) for i, _ in f.answers)
    if not f.answers:
        return first, kinds, None

    def over(idx: int) -> float:
        target = stages[idx]
        answer = max((i.weight for i in f.items if isinstance(target[4], Said) and isinstance(i.ref, Said) and contradicts(i.ref, target[4])), default=0.0)
        return max(0.0, float(target[5]) - answer)
    return first, kinds, max(over(idx) for idx, _ in f.answers)


def slot_venue(w: World, item: dict) -> Optional[str]:
    """THE VENUE OF THE SITTING A DOCKET ITEM WAS FORMED FOR -- its Date's `venue` -- or `None` for a
    dateless item (`open_case`'s, where no sitting was convened) or a date the world no longer holds.
    v9 SC-01 fired-slot step: the name for *which room is this item before*, read by
    `open_slots`/`slot_for` (the act that fills a slot) and `sittings_before` (the bench that hears
    it). Read straight off `w.dates`, not through `place_of`: that answers a person, site, record or
    rung id as well, and a docket item whose `date` names one of those is no sitting."""
    return (w.dates.get(item.get("date")) or {}).get("venue")


def _is_person_id(w: World, x) -> bool:
    """`x` names a person the world holds (a matter that is a person; `slot_for`, `sittings_before`)."""
    return isinstance(x, str) and x in w.persons


def _reader_at(w: World, claims, weigh=None) -> LedgerReader:
    """A `LedgerReader` over `claims` read AT THE WORLD'S TICK: the one construction a resolver-side query makes, so a
    held claim's confidence is its present value (`state/ledgers.py::present_confidence`) and never the stored one."""
    return LedgerReader(claims, weigh, tick=w.tick, decay=w.fixtures.claim_decay())


def open_slots(w: World, venue: Optional[str]) -> list[dict]:
    """THE EMPTY SLOTS A SITTING AT `venue` HAS ON THE DOCKET, oldest first -- the items CALENDAR formed
    (`{"date": <id>, "matter": None}`, `loop/calendar.py`, for a date that fired WITH a holder) whose
    Date sits at `venue` and whose `matter` is `None`. v9 SC-01 fired-slot step: `_eff_open_case`
    fills the first (through `slot_for`) and appends a dateless item only where none is open. A slot a determination emptied
    (`_eff_determine` writes the matter back to `None` and keeps the slot) is open again: a sitting
    hears matters one after another, and nothing rules when a sitting ends. `None` venue: none."""
    if venue is None:
        return []
    return [d for d in w.docket if d.get("matter") is None and slot_venue(w, d) == venue and "list" not in w.dates[d["date"]]]      # v19 COURT: a called court's list is closed (`called_to`)


def slot_for(w: World, matter: Optional[str]) -> Optional[dict]:
    """THE SLOT A NEWLY OPENED MATTER FILLS, or `None` -- v9 SC-01 fired-slot step. The first open slot
    (`open_slots`) of the NEAREST sitting whose venue holds the matter: walking up from where the
    matter waits (`waits_at`) through `ancestry` (the start rung included), so a sitting at the matter's
    own settlement is filled before one at its duchy. ONLY A PERSON FILLS A SLOT: the one writer that
    empties a slot is `_eff_determine`, whose party cell binds a person, so any other matter (a rung,
    a Record -- `open_case` accepts any id) would hold its slot for ever and be asked about every
    season; it appends the dateless item instead. [ASSUMPTION; medium; Jordan to correct --
    Jordan names another key] THE VENUE IS THE MATCH KEY, matched by the containment walk the bench
    itself is found by (`sits_over`): `_eff_convene` keys its Date on `venue`, and a sitting hears
    what stands within it -- so any judge `judging_set` seats over the venue also sits over the
    matter's place, and `determine`'s `bench` conjunct holds wherever the slot was found, save a Church judge's where the accused stands on land his court does not reach (`church_reach`, REA-1). A matter
    with no place (`None`) fills nothing. REVERT: return `None` (every case appends a dateless item)."""
    if not _is_person_id(w, matter):
        return None
    place = waits_at(w, matter)      # v18 COUNCIL/2: a request for a count waits for its own council's sitting or one above it, never the court nearest the man who asks
    if place is None:
        return None
    for r in courts_over(w, matter, place):
        slots = open_slots(w, r)
        if slots:
            return slots[0]
    return None


def carried_slot(w: World, matter: Optional[str], venue: str, later: int = 0) -> Optional[dict]:
    """B28.04 (S1-D §1) -- THE SLOT A CARRIED PETITION'S MATTER FILLS AT THE ROOM IT WAS CARRIED TO: the `later`-th (0 is the next sitting) open slot (`open_slots`) at `venue`, or `None` where the venue
    has fewer, where `matter` is no person (`slot_for`'s rule: the one writer that empties a slot binds a person, so any other matter would hold its slot for ever) or where it is `None`. `slot_for` finds the
    sitting by where the MATTER stands; a carriage names its room, so the sitting is the venue's own."""
    slots = open_slots(w, venue) if _is_person_id(w, matter) else []
    return slots[later] if later < len(slots) else None


def undated_matters(w: World) -> list[dict]:
    """THE DOCKET ITEMS A MATTER WAITS IN WITH NO SITTING, in docket order (oldest first): a dateless item
    (`open_case` and `carry` append one where no slot is open) whose matter is a person -- the one kind
    `slot_for` places and `determine` clears. v11 CR-56: read by CALENDAR's re-slot step
    (`loop/calendar.py`); a convener's offer reads `_unlisted_items`. A non-person matter waits too, but no slot will take it and MATTER's lapse clears it."""
    return [d for d in w.docket if d.get("date") is None and _is_person_id(w, d.get("matter"))]


# B28.04 (S1-D §1): THE ROW A ROOM'S SITTING IS HEARD UNDER -- `determine`'s last `proceeds` entry (`verb_table.yaml`), the row a docket item naming none is heard under (v12 B24a.05, CR-61). Read off the verb table so the
# fall-through is spelt once; `loop/effects_information.py` reads it here, and so does `petition_venue`: no source gives a venue an arrangement of its own, so the room's is the one every unnamed item is already heard under.
# [ASSUMPTION; medium; Jordan to correct; revert: a `venue: arrangement` map in `arrangements.yaml`, which `petition_venue` reads in its place.]
FALLBACK_ROW = VERB_TABLE["determine"].proceeds[-1][1]
LEVY_TAKEN = VERB_TABLE["requisition"].emits      # the Events that spend a council's leave (`leave_stands`)
DETERMINED_KIND = "matter.determined"      # the Event a bench's determination emits (`verb_table.yaml: determine`), the one a venue's having heard a matter is read off
HELD_OVER_KIND = "matter.undetermined"     # v19 COURT: the Event of a matter heard and not disposed of (`determine`: a failure that leaves it docketed, an adjournment, a motion held over)


def _determined_at(w: World, matter: str) -> set:
    """THE VENUES WHOSE BENCH HAS ALREADY DETERMINED `matter` -- the `scope_rung` of the seat each `matter.determined` Event's determining act was exercised through, for each such Event whose act
    named `matter` as its subject. B28.04's skip (an appeal goes up, never back to the room that heard it)."""
    out: set = set()
    for _, e in w.log.of_kinds((DETERMINED_KIND,)):
        if any(getattr(w.records.get(c.subject), "kind", None) == RESOLUTION_KIND for c in e.changes):      # v18: a count granted him is no judgment of him
            continue
        for cause in e.causes:
            act = w.acts.get(cause)
            if act is not None and act.verb == "determine" and subject_of(act) == matter and act.via in w.offices:
                out.add(w.offices[act.via].scope_rung)
    return out


def petition_matter(w: World, petition: Optional[str]) -> Optional[str]:
    """WHAT A HELD PETITION IS ABOUT -- its `terms` (`person_q.ABOUT_KEYS` for its kind), the matter `carry` docks; `None` for no Record, a Record that is no petition or one that names none. The one reader,
    for `_eff_carry` and the host's naming of the room (`petition_venue`)."""
    rec = w.records.get(petition) if isinstance(petition, str) else None
    about = ABOUT_KEYS.get(rec.kind) if rec is not None and rec.kind == PETITION_RECORD_KIND else None
    matter = (rec.subject_matter or {}).get(about) if about else None
    return matter if isinstance(matter, str) else None


def _counted_rung(w: World, petition: Optional[str]) -> bool:
    """B50.02: DOES THE PETITION NAME A RUNG THAT NEEDS A COUNT -- its `terms` (`petition_matter`) a rung of a kind `rosters.yaml: consent_acts` lists (`needs_count`, the one predicate)."""
    return needs_count(w, petition_matter(w, petition))


def carried_row(w: World, petition: Optional[str]) -> Optional[str]:
    """B50.02 (B50.01 (5.1) (b)): THE ARRANGEMENT ROW A PETITION IS HEARD UNDER, or `None` for no row that can hear it. A petition naming a rung that needs a count is heard under `determining_arrangement()`,
    the one owner of the polity's deliberating row, where that row `disposes` a `Record` and admits petitions (both data reads); every other petition under `FALLBACK_ROW` (B28.04), where it admits them.
    [ASSUMPTION; medium; Jordan to correct; revert: `council_of_state`, the closed floor, for `determining_arrangement()`.]"""
    counted = _counted_rung(w, petition)
    row = determining_arrangement() if counted else FALLBACK_ROW
    return row if ARRANGEMENTS[row]["admits_petition"] and (not counted or ARRANGEMENTS[row]["disposes"] == RECORD_DISPOSAL) else None


def carried_matter(w: World, petition: Optional[str]) -> Optional[str]:
    """B50.02 (B50.01 (5.3)): THE MATTER A CARRIED PETITION DOCKS, the one reader `_eff_carry`, `petition_venue` and the draw's room term (`sigma._room_carried_to`) ask. Where the row it is heard under `disposes` a
    kind a determination makes off the petition's `terms` (`PETITIONED_DISPOSALS`: a seat filled, a Record minted), the matter is the petition's MAKER (`issuer_of`: the person the count serves, A-38 --
    never the carrier, who may be the lord it was `give`n to, and never the rung, which `determine` cannot take as a party); otherwise `petition_matter`, as B28.04 shipped it (an accusation docks the accused).
    `None` for no petition, a petition naming nothing, or a hand-planted one no logged Event made."""
    row = carried_row(w, petition)
    if row is not None and ARRANGEMENTS[row]["disposes"] in PETITIONED_DISPOSALS:
        return issuer_of(w, petition)
    return petition_matter(w, petition)


def petition_venue(w: World, actor: str, petition: Optional[str]) -> Optional[tuple]:
    """B28.04 (S1-D §1, "Exact edits" 2) -- THE ROOM A PETITION IS CARRIED TO: `(venue, arrangement)` or `None`.

    WHERE THE WALK STARTS (v17 COURTS/1): at the `Office.rung` of each live seat the first addressee (`to`) holds, in `seat_holds` order; an addressee with no seat at a rung: where they are (on a road, where they set out from); a paper addressed to
    nobody: where the actor is; an addressee who is nowhere (dead): no venue. [ASSUMPTION; medium; Jordan to correct]

    A PETITION FOR A COUNCIL'S COUNT (v18 COUNCIL/2) starts at the rung it names, whoever it is addressed to (`matters_awaiting`'s own walk): the council over the land to be levied hears it, not one over the
    place the petitioner happens to stand; and only a member of the one Parliament (`members_of`) sits in it, in no room the petitioner's own bench sits over. [ASSUMPTION; medium; Jordan to correct; revert: the addressee's start, any bench]

    THE ROOM: the first rung up each start's `ancestry`, the start itself first, at which a bench sits (a seat live in a `hold` granted `BENCH_BASIS` whose own `scope_rung` is that rung: the court OF the place,
    where `judging_set` finds the bench that sits OVER it), whose arrangement row (`carried_row`: `FALLBACK_ROW`, or B50.02's `determining_arrangement()` for a petition naming a rung that needs a count) admits
    petitions (`arrangements.yaml: admits_petition`), skipping a venue whose bench already determined the matter (`carried_matter`; the appeal goes up; a request for a count is skipped nowhere, each being its own cause). Where the matter is a person, or the row `disposes` a
    `Record`, the bench must also `may_determine` the matter (the row's authority and conjunct 2), so no room is named that could not bind the accused, and a man's own bench is no room for his own cause.
    `None`: no such venue, and `_eff_carry` declines (`carry.refused`). WORLD-SIDE ONLY: the person-side half (the act not formed where he holds no claim of such a venue) has no reader to stand on -- no claim
    names a bench or a room -- so the decline stands and is the next link. [ASSUMPTION; medium; Jordan to correct; revert: return `(place_of(w, actor), FALLBACK_ROW)`, the room is where he stands.]"""
    row, matter = carried_row(w, petition), carried_matter(w, petition)
    if row is None or matter is None:
        return None
    rec = w.records.get(petition)
    to = next(iter(addressees_of(rec.subject_matter)), None) if rec is not None else None
    seats = [w.offices[t.object].rung for t in w.seat_holds(to) if w.offices[t.object].rung is not None] if to else []
    counted = _counted_rung(w, petition)
    starts = [petition_matter(w, petition)] if counted else seats or [s for s in (place_of(w, to or actor) or ground_of(w, to or actor),) if s is not None]
    asked = ARRANGEMENTS[row]["disposes"] == RECORD_DISPOSAL or _is_person_id(w, matter)
    council = members_of(w, PARLIAMENT) if counted else ()
    own = bench_seats(w, w.persons[matter]) if counted and matter in w.persons else ()      # where the asker himself judges, the men beneath him do not judge him
    sat = {w.offices[t.object].scope_rung for t in w.tenures
           if t.kind == "hold" and t.live and BENCH_BASIS in t.granted_acts and t.object in w.offices and (not counted or t.subject in council)
           and (not asked or may_determine(w, t.subject, t.object, matter, row, at=ground_of(w, matter)))}
    determined = () if counted else _determined_at(w, matter)      # the matter of a count is the man who asks, and each of his petitions is its own cause: one heard bars no other
    return next(((r, row) for start in starts for r in ancestry(w, start) if r in sat and r not in determined and not any(sits_over(w, s, r) for s in own)), None)


def venue_backlog(w: World, venue: str) -> int:
    """B28.04 (S1-D §1; OBS §2 member 23) -- HOW MANY MATTERS ARE BEFORE THE ROOM AT `venue`: the docket items naming a matter that is dated to a sitting there (`slot_venue`) or stands within it (the venue is on the
    matter's `ancestry` from `waits_at`, `slot_for`'s own match key). The `backlog` term's raw operand."""
    return sum(1 for d in w.docket if d.get("matter") is not None
               and (slot_venue(w, d) == venue or venue in courts_over(w, d["matter"], waits_at(w, d["matter"]))))


def citable_to(w: World, p: Person, matter: str) -> tuple:
    """v17 OFFER/5 (W5, change 5): THE IDS `p` COULD FILE IN A SPEECH ON `matter` -- his claims about it (`person_q.held_cites`) and the Records he holds, each kept only where `filings`, the one reader the
    fold itself asks, admits it beside the ones already kept; `()` where the matter names no case file. Stamped on the question (`questions_for`) so `decision/`, which holds no World, offers no empty speech."""
    case = case_file_for(w, matter)
    if case is None:
        return ()
    # The case file is citable (`filings` admits it: a judge who holds nothing else still has it to file); any other Record counts only for the matter its own content is about (`options._opening_set` reads it so).
    about = sorted(r for r in held_record_ids(w, p)
                   if r == case or (isinstance(w.records[r].subject_matter, dict) and w.records[r].subject_matter.get("terms") == matter))
    p_ids = [c.id for c in held_cites(p.ledger, matter)] + about
    wanted = set(p_ids)
    said = {c.id: cited_said(c) for c in p.ledger if c.id in wanted}
    _case, _stages, take = _citer(w, p, {"subject": matter, CITES_KEY: p_ids, CITED_KEY: said}, False)
    kept, items = [], []
    for cid in p_ids:
        got = take(cid, items)
        if got is not None:
            kept.append(cid)
            items.append(got[0])
    return tuple(kept)


def sittings_before(w: World, p: Person) -> list[tuple]:
    """THE FIRED SITTINGS WITH A MATTER BEFORE `p`'s BENCH, AND THE CLAIM BY WHICH HE KNOWS EACH FIRED --
    `[(date id, claim, (matter, ...)), ...]` in docket order. v9 SC-01 fired-slot step (H-163 limit 2,
    #453 pass-1 step 4): `questions_for`'s sitting question, *a judge is asked about a docketed
    matter*. A sitting is before `p` when:
      * a docket item formed for its Date holds a matter that is a person (`slot_venue`,
        `_is_person_id`; a dateless item is no sitting, an empty slot names nothing, `docketed`'s
        rule, and a non-person matter is one `determine` can never clear -- `slot_for` admits none,
        and a hand-planted one is skipped here; a date left with no such matter is no sitting);
      * `p` is on the bench at its venue (`judging_set`, the one owner of who sits over a rung);
      * `p`'s OWN ledger holds a `date.fired` claim about that venue made ON THE FIRING'S TICK --
        CALENDAR's Event, deposited firsthand at WITNESS since IN-29, and the time is `fired_tick`'s; or, for a court of this stretch, the claim that it was called:
        the Date's `due_at`, or the later barrier an overdue Date fired at (H-1181). A judge who never heard the sitting fired is not asked; HEARSAY OF A FIRING
        (a claim landing on a later tick) IS NOT ADMITTED, and a later firing at the same venue does
        not stand for an earlier one. The claim is also what the question cites, so an act formed
        from it walks back to the firing (`occasioned_by`'s `claim_landed` route). Newest such
        claim, by `LedgerReader`'s comparator.
    ⚠ v19 COURT: A CALLED COURT (its Date has a `list`) CLOSES WHEN ITS DAYS ARE OVER (`court_over`) AND TAKES NO LATE MATTER. Only a date nobody called is a standing court: `open_slots` re-opens a slot a
    determination emptied there, and its bench is asked again when a new matter fills it.
    World-reading by construction, as `vacancies` and Q4 are (`questions_for`'s docstring): what is on
    the room's docket is the room's own business, and its bench is told."""
    by_date: dict[str, list] = {}
    after = next_opening(w.fixtures, opening(w)) if w.docket else None
    for item in w.docket:
        matter = item.get("matter")
        if _is_person_id(w, matter) and slot_venue(w, item) is not None:
            d = w.dates[item["date"]]
            if "list" in d and not opening(w) <= (d["due_at"], due_day(d)) < after:
                continue                    # v19 COURT: a called court's list is before its bench in the stretch its day falls in, not before and not after
            by_date.setdefault(item["date"], []).append(matter)
    out, coming = [], {did for did, _when in courts_of(w, p)} if by_date else set()
    for did, matters in by_date.items():
        venue, due = w.dates[did]["venue"], fired_tick(w, w.dates[did])
        heard = [c for c in p.ledger if c.subject == venue and c.predicate == FIRED_KIND
                 and c.when == due[0] and c.lap in (0, due[1])]
        if not heard and did in coming:          # v17 M.D6: he has heard the court was called for a day of this stretch, and he will be there
            heard = [c for c in p.ledger if tells_of_sitting(w, c, did)]
        if heard and (did in coming or petitioned_seat(w, matters[0]) is not None or in_court(w, p.id, venue)) and p.id in judging_set(w, venue):
            # REA-1: of the matters before the room, those a seat of his on this bench reaches. An elected matter's bench is its electorate and asks no land.
            mine = tuple(m for m in dict.fromkeys(matters) if petitioned_seat(w, m) is not None or any(sits_over(w, s, venue, m) for s in bench_seats(w, p)))
            if mine:
                out.append((did, _reader_at(w, heard).belief_among(), mine))
    return out


def suits_before(w: World, p: Person) -> list[tuple]:
    """v19 COURT (D2): `[(date id, claim, (matter, ...)), ...]`, THE COURTS OF THIS STRETCH `p` WILL BE AT WHERE A LISTED MATTER IS ONE HE BROUGHT OR IS ABOUT HIM, and the claim by which he knows each was called --
    `sittings_before`'s shape, for a party. `questions_for` asks him to speak (`occasion_answers: suit`)."""
    courts = courts_of(w, p)
    if not courts:
        return []
    after, out = next_opening(w.fixtures, opening(w)), []
    for did, when in courts:
        mine = tuple(dict.fromkeys(d["matter"] for d in w.docket if d.get("date") == did and d.get("matter") is not None
                                   and (d["matter"] == p.id or bringer_of(w, d["matter"]) == p.id))) if when < after else ()
        if mine:
            out.append((did, _reader_at(w, [c for c in p.ledger if tells_of_sitting(w, c, did)]).belief_among(), mine))
    return out


def parties_before(w: World, p: Person, sittings: Optional[list] = None) -> tuple:
    """B32.24 (VB-B) -- THE PERSONS ON THE DOCKET OF THE FIRED SITTINGS BEFORE `p`'s BENCH: the matters of `sittings_before(w, p)` (`sittings` where the caller holds it), in docket order, each once.
    `questions_for` stamps them as `Party`, the class only `determine` declares, so a bench forms the act on a man who stands before it and on no other person a question names. World-read, as
    `sittings_before` is.
    v18 COUNCIL/2: AND EACH MATTER HE HAS HEARD DOCKETED (`_docketed_in_ledger`, the docket question's gate) THAT A FIRED SITTING HOLDS AND A BENCH SEAT OF HIS THAT SITS OVER ITS VENUE MAY DECIDE (`may_determine`): news of a
    docketing reaches the realm and news of a firing only the room, so a king was never told that a cause waiting on him had its sitting. The seat that called a sitting
    knows what is before it, whoever told him. A petition for a council's count is before the council
    `petition_venue` names or a bench above it (`hears_count`); an elected matter is the sittings' alone (its bench is its electorate). `()` for a man on no such bench. [ASSUMPTION; medium; Jordan to correct; revert: the fired sittings' matters alone]"""
    before = [m for _did, _claim, matters in (sittings_before(w, p) if sittings is None else sittings) for m in matters]
    seats = () if in_custody(p.tenures) else bench_seats(w, p)
    dated = {d["matter"]: (w.dates[d["date"]].get("holder"), slot_venue(w, d)) for d in w.docket if _is_person_id(w, d.get("matter")) and slot_venue(w, d) is not None
             and in_court(w, p.id, slot_venue(w, d))} if seats else {}          # v17 M.D6: a judge sits only where he stands; one called from elsewhere has the matter by `sittings_before`, on the day he is there
    mine = {m: called_by for m, (called_by, venue) in dated.items() if petitioned_seat(w, m) is None
            and any(sits_over(w, s, venue, m) and may_determine(w, p.id, s.id, m, (docketed_row(w, m) or {}).get("id"), at=_comes_to_be_heard(w, m)) for s in seats)}
    if mine:
        heard = {m for _, ms in _docketed_in_ledger(w, p) for m in ms}
        before += [m for m, called_by in mine.items() if m in heard or called_by in {s.id for s in seats}]
    return tuple(m for m in dict.fromkeys(before) if not asks_count(w, m) or any(
        hears_count(w, s.id, m) and may_determine(w, p.id, s.id, m, (docketed_row(w, m) or {}).get("id"), at=_comes_to_be_heard(w, m)) for s in seats))


def _comes_to_be_heard(w: World, matter: str) -> Optional[str]:
    """v17 M.D6: WHERE A MAN ON A ROAD WILL STAND WHEN HE IS HEARD: his road's end, where a sitting that called him, or that his matter is dated to, sits there on the day he arrives or later; `None` for anyone else, who is taken where he stands. A bench
    chooses at a stretch's opening what it does on a later day, and those a court calls are riding to it then; the fold asks again on the day."""
    p = w.persons.get(matter)
    u = p.under_way if p is not None else None
    if u is None or u.place is not None:
        return None
    dated = {i.get("date") for i in docketed(w, matter)}
    return u.to if any((did in dated or matter in d.get("called", ())) and u.until <= (d["due_at"], due_day(d)) and in_court(w, matter, d["venue"], {matter: u.to}) for did, d in w.dates.items()) else None


def hearings_before(w: World, p: Person, parties: tuple) -> tuple:
    """HEAR/2: `((man, seat, paper), ...)`: EACH OF `parties` (`parties_before`) WITH EACH BENCH SEAT OF `p`'s THAT MAY HEAR HIM, and the paper his docket item rests on (`case_file_for`) -- the test the fold's
    `bench` conjunct asks of the seat (`may_elect` for an elected matter, else `may_determine`) and the council's (`hears_count`). A seat that cannot hear a man is not offered his matter: a king refused through
    his duchy held the refusal against the request his crown could hear."""
    out = []
    for m in parties:
        elected, row, paper = petitioned_seat(w, m), (docketed_row(w, m) or {}).get("id"), case_file_for(w, m)
        at = _comes_to_be_heard(w, m)
        out += [(m, s.id, paper) for s in bench_seats(w, p)
                if (may_elect(w, p.id, s.id, m, w.offices[elected]) if elected is not None else may_determine(w, p.id, s.id, m, row, at=at) and hears_count(w, s.id, m))]
    return tuple(out)


def _count_petition(w: World, matter: Optional[str]) -> Optional[str]:
    """v18 COUNCIL/2: THE PETITION FOR A COUNCIL'S COUNT THAT A DOCKET ITEM OF `matter` RESTS ON (`_counted_rung`), or `None`."""
    return next((d[DOCKET_PETITION] for d in docketed(w, matter) if _counted_rung(w, d.get(DOCKET_PETITION))), None)


def asks_count(w: World, matter: Optional[str]) -> bool:
    """v18 COUNCIL/2: DOES `matter`, AS DOCKETED, ASK A COUNCIL'S COUNT."""
    return _count_petition(w, matter) is not None


def docket_holds(w: World, matter: Optional[str], petition: Optional[str] = None) -> bool:
    """HEAR/2: DOES THE DOCKET ALREADY HOLD `matter` AGAINST A NEW ITEM resting on `petition` (`None` for a case): anything on it holds a second request for a count, and a waiting request holds up no charge
    against the man who made it. The charge takes his place on the docket (`_dock`, `_eff_open_case`) and he may ask again (`_council_done`), since a matter is one man and a docket hears him under one row."""
    return any(_counted_rung(w, petition) or not _counted_rung(w, d.get(DOCKET_PETITION)) for d in docketed(w, matter))


def stored_court(w: World, matter: Optional[str]) -> Optional[str]:
    """v19 COURT NAMED: the court a docketed case stores (`DOCKET_VENUE`), or `None`."""
    return next((v for d in docketed(w, matter) if (v := d.get(DOCKET_VENUE)) is not None), None)


def courts_over(w: World, matter: Optional[str], place: Optional[str]) -> tuple:
    """The venues a sitting may hear `matter` at: the court it stores and no other (v19 COURT NAMED), else `place`, where it waits, and each rung above it."""
    stored = stored_court(w, matter)
    return (stored,) if stored else tuple(ancestry(w, place)) if place is not None else ()


def waits_at(w: World, matter: Optional[str]) -> Optional[str]:
    """v18 COUNCIL/2: WHERE A MATTER WAITS TO BE HEARD: a request for a count at its council's room (`petition_venue`, over the land it names; `None` where that council has nobody who may judge it), any other
    where it is (`place_of`; a man on a road, at the court that called him if he will be there in time, else where he set out from, `ground_of`). Asked by `court_of`, `called_to`, `slot_for`, `matters_awaiting`, `venue_backlog` and `hears_count`.
    v19 COURT NAMED: a case that stores its court (`DOCKET_VENUE`) waits there, not where the accused stands -- a court sits where the court sits."""
    stored = stored_court(w, matter)
    if stored is not None:
        return stored
    rid = _count_petition(w, matter)
    if rid is None:
        return (_comes_to_be_heard(w, matter) or ground_of(w, matter)) if matter in w.persons else place_of(w, matter)
    return (petition_venue(w, matter, rid) or (None,))[0]


def hears_count(w: World, seat: str, matter: str) -> bool:
    """v18 COUNCIL/2: MAY THE BENCH OF `seat` HEAR `matter` AS FAR AS A COUNCIL'S COUNT GOES -- true for a matter that asks none; for one that does, only where `seat` sits over the room it waits at, so no lord
    licenses a levy on land his council does not hold. Asked by `parties_before` (formation) and `_eff_determine` (the mint)."""
    return not asks_count(w, matter) or sits_over(w, w.offices[seat], waits_at(w, matter))


def bench_seats(w: World, p: Person) -> tuple:
    """THE OFFICES `p` HOLDS LIVE THAT GRANT `determine` (his bench seats), custody not asked."""
    return tuple(w.offices[t.object] for t in p.tenures if t.kind == "hold" and t.live and t.object in w.offices and BENCH_BASIS in t.granted_acts)


def accused_before(w: World, p: Person) -> tuple:
    """S-R04.c3.02 (B27.32) -- THE ACCUSED A LIVE DOCKET ITEM NAMES BEFORE A BENCH OF `p`'S: each person `docket_question` reaches for him (a matter whose docketing his own ledger holds a claim of, the one admission) that
    is a living person other than himself and lies in the place a seat he holds live granting `determine` sits over (`sits_over`, `determine`'s own reach), in docket order, each once. Stamped by `questions_for` as `Docketed`,
    the class only `warrant` declares. `()` for a man in custody, a man who sits no bench, and one whose ledger holds no docketing."""
    if in_custody(p.tenures):
        return ()
    benches = bench_seats(w, p)
    if not benches:
        return ()
    found = {m for _, ms in _docketed_in_ledger(w, p) for m in ms}
    live = (d["matter"] for d in w.docket if d.get("matter") is not None)
    return tuple(m for m in dict.fromkeys(live) if m in found and m != p.id and m in w.persons and not asks_count(w, m)      # v18: a man asking for a count is accused of nothing
                 and any(sits_over(w, seat, place_of(w, m), m) for seat in benches))


def _docketing_ref(w: World, e) -> Optional[str]:
    """THE `subject` OF THE ACT BEHIND DOCKETING EVENT `e` -- the matter, or the petition it rose from -- or `None`
    for no Event, an Event that is no docketing one (`DOCKETING_KINDS`), or an act whose payload names none.
    Read by `docketed_by` and `lapsing_items`, which match an item to its Event by it."""
    if e is None or e.kind not in DOCKETING_KINDS:
        return None
    if e.kind in ACTORLESS_DOCKETING_KINDS:      # S-R04.c3.01: MATTER's own docketing has no act behind it; its anchor is the petition it put before the room
        return anchor_of(w, e)
    act = causing_act(w, e)
    return act.payload.get("subject") if act is not None and isinstance(act.payload, dict) else None


def docketed_by(w: World, claim) -> tuple:
    """THE DOCKETED MATTERS THE DOCKETING EVENT `claim` IS A CLAIM OF PUT BEFORE A ROOM, or `()` (v10
    CP-T05-04). A claim is OF an Event when its predicate is that Event's kind (`Claim.predicate` is
    `e.kind` at the deposit) and the Event is one `occasioned_by` returns for it, the cause of the deposit
    that put it in a ledger; the other claims WITNESS deposits for the same Event (`seen`, the `purview:`
    read) are not, so they name nothing. The Event must be a docketing one (`DOCKETING_KINDS`), and the
    matters are the docket items its ACT put there: the act's `subject` is the matter itself (`open_case`
    dockets its subject) or the petition the matter rose from (`carry` dockets the petition's terms, and
    the item names the petition under `DOCKET_PETITION`), so an item is the act's when its `matter` or its
    `petition` is that subject. WHY THE ACT AND NOT THE CLAIM'S OWN SUBJECT, as `sittings_before` reads a
    firing's: the claims a `case.opened` leaves name its actor and the case file
    (`epistemic.claim_subjects`: the Event's anchor and its changes), never the matter, which only the
    act's payload and the docket hold. A matter since taken off the docket (`determine` writes it back to
    `None`) is not named. Resolver-side and read-only; `event_by_id` scans the log, so it is reached only
    by a claim that passes the predicate test, which is nearly none."""
    if claim.predicate not in DOCKETING_KINDS:
        return ()
    probe = Question(f"q:docket:{claim.id}", "claim_landed", (), claim.id)
    out: dict = {}
    for eid in occasioned_by(w, probe):
        e = event_by_id(w, eid)
        ref = _docketing_ref(w, e)
        if ref is None:
            continue
        out.update((d["matter"], None) for d in w.docket
                   if d.get("matter") is not None and ref in (d["matter"], d.get(DOCKET_PETITION)))
    return tuple(out)


def _docketed_in_ledger(w: World, p: Person) -> list:
    """`[(claim, matters), ...]`: THE CLAIMS IN `p`'S OWN LEDGER OF A DOCKETING EVENT (`DOCKETING_KINDS`) and the docketed matters each puts
    before a room (`docketed_by`), in ledger order -- `docket_question`'s gate and (v12 B11.08, `08_FI_01` edit 5) `matters_awaiting`'s:
    a matter is known docketed to the persons whose ledger holds a claim of its docketing."""
    return [(c, ms) for c in p.ledger if c.predicate in DOCKETING_KINDS and (ms := docketed_by(w, c))]


def docket_question(w: World, p: Person) -> Optional[Question]:
    """THE QUESTION A DOCKETING EVENT'S WITNESS IS ASKED (v10 CP-T05-04, B10-05, home T05 §2 CP-T05-04
    (b); [ASSUMPTION; medium; Jordan to correct]): ONE standing question per person, whose `Matter`-CLASSED
    REFERENTS (v12 B25.03, below) are the docketed matters whose docketing Event his OWN LEDGER holds a claim of
    (`docketed_by`; `sittings_before`'s ledger test: ADMISSION is the claim in his own ledger, though the
    matters it names are read off `w.docket`), `None` when there is none. The sitting question's sibling (`questions_for`): the same
    `claim_landed` source, no source added, `about` the claim (the newest he holds, `LedgerReader`'s
    comparator, so an act formed from it cites the docketing through `occasioned_by`). STANDING, as the
    sitting question is: the matter waits on the docket until a determination clears it. WHAT IT
    REACHES THAT THE SITTING QUESTION DOES NOT: a matter docketed with no sitting (`open_case` and
    `carry` append a dateless item), to a person who need not sit on a bench -- the opener and the
    others present at the opening -- so `speak` and `determine` reach it (`determine`'s own conjuncts still
    decide whether he may). CARRIED AS `classes` `(m, "Matter")`, not as plain referents (v12 B25.03, S2A
    edits 1 and 3): `referents` is `()` and the matter's id is still the party (a person), so `determine`'s
    `party` conjunct reads it unchanged, and only `speak` and `determine` (`referent_class: Matter`) form on
    it -- a row declaring no class no longer forms on a docketed matter through this question, and
    `open_case`'s `Person` stamp (`own_referents_of_class`, plain referents only) no longer reaches it here.
    THE CLASS DECIDES FORMATION, NOT WHAT THE QUESTION IS ABOUT: `Matter` is a `rosters.yaml:
    question_own_classes` member, so `Question.asked_about` still names the matters, and `attention_key`
    orders this question by them exactly as it ordered the plain referents (the hearing's accuser, whose
    charge is about the accused, ranks it tier 0, after the sitting he is summoned to: B25.26's summons is the
    sitting question's alone), and an act on one keeps this question's occasion
    (`_occasion_ids`, `_occasion_claim`). ⚠ ONE LIMIT, READ AT THE EXIT NOT FIXED (`-08` AM-D-05):
    `question_aggregation_rule="first"` (`data/fixtures.py`) delivers `out[0]` alone, so this question reaches
    the person only when it sorts first by `attention_key`.
    REVERT: restore plain referents, delete the two `referent_class: Matter` columns and `question_own_classes`."""
    reached = _docketed_in_ledger(w, p)
    if not reached:
        return None
    found = {m for _, ms in reached for m in ms}
    matters = tuple(m for m in dict.fromkeys(d["matter"] for d in w.docket if d.get("matter") is not None)
                    if m in found)
    about = _reader_at(w, [c for c, _ in reached]).belief_among()
    return _stamped(Question(f"q:docket:{'|'.join(matters)}", "claim_landed", (), about.id,
                             classes=tuple((m, MATTER_CLASS) for m in matters)), (), w,
                    named=tuple((i, "citable") for m in matters for i in citable_to(w, p, m)))


def opening_event_of(w: World, case: Optional[str]) -> Optional[str]:
    """B27.34 -- THE `case.opened` EVENT THAT MINTED THE CASE FILE `case`, or `None`: the latest such Event whose changes name the file. The antecedent a determination of the matter cites, so the chain
    from `matter.determined` runs through the case to what the case's filed claims were about."""
    if case is None:
        return None
    return next((e.id for _, e in reversed(w.log.of_kinds(("case.opened",))) if any(c.subject == case for c in e.changes)), None)


def docketing_event_of(w: World, paper: str) -> Optional[str]:
    """HEAR/2 -- THE EVENT THAT PUT `paper` (a petition or a case file) BEFORE A ROOM, or `None`: the latest docketing Event of an act on the paper (`_docketing_ref`: a `carry`, or MATTER's own) or whose
    changes name it (an opened case mints its file). What a ruling on that paper is prompted by."""
    return next((e.id for _, e in reversed(w.log.of_kinds(DOCKETING_KINDS)) if (_docketing_ref(w, e) == paper or any(c.subject == paper for c in e.changes))), None)


def lapsing_items(w: World, lapse: Optional[int]) -> list[tuple]:
    """THE DOCKET ITEMS HELD BEYOND `lapse` SEASONS, with the Event that put each there --
    `[(item, docketing Event id or None), ...]` in docket order; `[]` when `lapse` is
    `None` (v11 CR-55, `Fixtures docket_lapse`; the control: nothing lapses). The one owner of *how
    long has this item been before a room*, read by MATTER's lapse pass. AN ITEM DOCKETED IN SEASON `t` IS
    HEARD IN SEASONS `t` TO `t + lapse` AND LAPSES AT THE BARRIER OPENING `t + lapse + 1`: MATTER precedes
    DELIBERATE, so `>=` would take a matter from a bench in the very season its count ran out.
    NOTHING IS STORED: an item
    carries no age, so the age is read where the item's beginning is already written --
      * an item naming a matter: the latest docketing Event (`DOCKETING_KINDS`) whose act's `subject`
        is the matter or the petition it rose from, as `docketed_by` matches them; failing that, the
        Date its slot was formed for (`due_at`);
      * an empty slot: its Date's `due_at`, the `docket.formed` CALENDAR wrote for it is the cause.
    An item neither reaches (a hand-planted dateless one with no Event, or a dateless item a
    determination emptied (`_eff_determine` sets `matter` None; it never lapses)) has no beginning to count
    from, so it does not lapse: an unknown age is not an old one. A dead party, a venue that seats no
    bench and a matter that is no person all hold their item the same way and lapse by the same
    count; the rule does not ask why `determine` has not cleared it."""
    if lapse is None or not w.docket:
        return []
    by_ref: dict = {}
    formed: dict = {}
    for e in w.log:
        if e.kind in DOCKETING_KINDS:
            ref = _docketing_ref(w, e)
            if ref is not None:
                by_ref[ref] = e
        elif e.kind == "docket.formed":
            formed.setdefault((anchor_of(w, e), e.emitted_at), e)
    out = []
    for item in w.docket:
        date = w.dates.get(item.get("date")) or {}
        ev = None
        if item.get("matter") is not None:
            # THE LATER of the two: a `carry`'s act subject is the petition, an `open_case`'s the matter, and a matter
            # carried after an older `open_case` of it must age from the carry, not from the stale case.
            cands = [by_ref[r] for r in (item["matter"], item.get(DOCKET_PETITION)) if r is not None and r in by_ref]
            ev = max(cands, key=lambda c: c.emitted_at) if cands else None
        since = ev.emitted_at if ev is not None else date.get("due_at")
        if ev is None and since is not None:
            ev = formed.get((slot_venue(w, item), since))
        if since is not None and w.tick - since > lapse:
            out.append((item, ev.id if ev is not None else None))
    return out


def docketed_under(w: World, matter: Optional[str]) -> set:
    """THE ARRANGEMENT ROWS THE DOCKET HEARS `matter` UNDER -- every `DOCKET_ARRANGEMENT` named by an
    item `docketed` lists for it, `None` included for an item that names none. One element in every
    world an act built (`open_case` declines a matter already docketed); more than one only in a
    hand-planted docket, which `_eff_determine` declines rather than choosing between."""
    return {d.get(DOCKET_ARRANGEMENT) for d in docketed(w, matter)}


def petitioned_seat(w: World, matter: Optional[str], disposes: str = SEAT_DISPOSAL) -> Optional[str]:
    """v11 CR-35 (B21c.02) step 5: THE SEAT A DOCKETED ELECTION OR CONTESTED SUCCESSION IS ABOUT -- for the first item `docketed` lists for
    `matter` whose arrangement row `disposes:` a `hold` (`state/gate.py::SEAT_DISPOSAL`), the `terms` of the petition it names
    (`DOCKET_PETITION`; `person_q.ABOUT_KEYS`, the one owner of a Record kind's about-key) where they name an Office; else `None`. The seat is
    the petition's terms: no ninth operand, no payload key. Read by `judging_set` (the electorate), `declared_votes_by_member` (what a vote
    names), the precondition's `bench` stem and `_eff_determine` (where the `hold` opens), so the four cannot name two seats. `None` for
    every computed item (`open_case` writes no arrangement, `H-80`), so no realm reading moves on it.
    v11 CR-36 (B21c.04): `disposes` asks the same of a row disposing another kind -- `_eff_determine` passes `RECORD_DISPOSAL` for the seat a
    nomination's `resolution` names; the four readers above keep the default, so the electorate rule never reads a nomination."""
    for item in docketed(w, matter):
        row = ARRANGEMENTS.get(item.get(DOCKET_ARRANGEMENT))
        if row is None or row["disposes"] != disposes:
            continue
        return petition_seat(w, item.get(DOCKET_PETITION), disposes)
    return None


def petition_seat(w: World, petition: Optional[str], disposes: str = SEAT_DISPOSAL) -> Optional[str]:
    """THE OFFICE A PETITION'S `terms` NAME -- the about-key content (`person_q.ABOUT_KEYS`) of Record `petition` where it is an Office id;
    else `None` (no such Record, content that is no dict, or terms naming no Office). The one reader `petitioned_seat` asks per docket item
    and `loop/effects_information.py::_eff_open_case` asks before it docks a seat-filling or resolution-minting row.
    B50.02 (B50.01 (5.2)): for a `disposes` of `RECORD_DISPOSAL` ONLY, the terms may also name a rung that needs a count (`needs_count`) -- the object of the
    `resolution` a determination mints for an owner's act -- so `_eff_open_case`'s decline and `_eff_determine`'s mint read one answer; every other disposal reads an Office alone."""
    rec = w.records.get(petition)
    said = rec.subject_matter if rec is not None and isinstance(rec.subject_matter, dict) else {}
    seat = said.get(ABOUT_KEYS.get(rec.kind)) if rec is not None else None
    if isinstance(seat, str) and (seat in w.offices or (disposes == RECORD_DISPOSAL and needs_count(w, seat))):
        return seat
    return None


def proceeding_row(w: World, act) -> tuple:
    """B24p.16: THE PROCEEDING AN ACT OF A VERB THAT PROCEEDS OPENS -- `(row dict, form, move, item)`, the first entry of the verb row's `proceeds` whose
    `when` holds (RD §D.1). `hearer: cohort` asks `is_cohort` of the person the act addresses (the row's `opponent_operand`, as the fold names its
    target); `docketed: True` asks `docketed(w, subject)`. A `row` that is an arrangement id is that arrangement; `docket` is the arrangement the docket
    hears the matter under (`DOCKET_ARRANGEMENT` of the first item `docketed` lists); `form: abridged` is `abridged(row)`, the same row with one turn
    and the speech's own close. A verb that does not proceed, an act no entry answers, or a matter on no docket is refused naming the verb:
    there is no row to proceed under. A docketed matter whose item names no arrangement (a computed case) makes `docket` fall through to the next entry. READ-ONLY; the seam reads it at B24p.19."""
    row = VERB_TABLE.get(act.verb)
    entries = getattr(row, "proceeds", ())
    payload = act.payload if isinstance(act.payload, dict) else {}
    subject, hearer = payload.get("subject"), w.persons.get(payload.get(row.opponent_operand() if row is not None else "subject"))
    held = {"hearer": lambda v: hearer is not None and hearer.is_cohort, "docketed": lambda v: bool(docketed(w, subject))}
    for when, rid, form, move, item in entries:
        if all(held[key](value) for key, value in when):
            if rid == PROCEEDS_DOCKET:
                items = docketed(w, subject)
                if not items:
                    raise Unspecified(f"{act.verb!r} proceeds under the docket's row, and {subject!r} is on no docket", "world_q.proceeding_row",
                                      needs="a docketed matter", law="B24p.16, RD §D.1")
                rid = items[0].get(DOCKET_ARRANGEMENT)
                if rid is None:     # a computed case names no arrangement (`_eff_open_case`: none is derived): the next entry answers
                    continue
            arrangement = ARRANGEMENTS[rid]
            return in_form(arrangement, form), form, move, item
    raise Unspecified(f"{act.verb!r} has no `proceeds` entry that holds for this act", "world_q.proceeding_row",
                      needs="a verb row carrying `proceeds:`, its last entry holding for any act", law="B24p.16, RD §D.1")


# ---------------------------------------------------------------------------------------------------------------------------------------
# B24p.20 -- A PROCEEDING'S ENDING, READ BACK (`rosters.yaml: proceeding_endings`; the one writer is `loop/resolve.py::_proceeding_ending`). Pure
# readers over `Event.ending`: they hold nothing and decide nothing, and an Event no proceeding wrote answers empty.
# ---------------------------------------------------------------------------------------------------------------------------------------
#: A written beat: `written(Beat)` in declared order (`terms`, the true values, and the board's cells, which are not a beat's cells: `queries/inputs.py::UNWRITTEN`, are left out) and `mood` read as `stance` (its band, named
#: only where the room turns; `None` at the beats that leave it as it was; the clamped number is not in the record).
EndedBeat = namedtuple("EndedBeat", [("stance" if name == "mood" else name) for name in written(Beat)])


def _tagged(event, tag: str) -> list:
    """The tuples of `event.ending` that begin with `tag` (`()` for an Event with no ending, or a single roll's: its elements are pairs of keys)."""
    return [x for x in getattr(event, "ending", ()) if x and x[0] == tag]


def ending_beats(event) -> tuple:
    """The beats a proceeding's Event holds, in order, each an `EndedBeat` of milli-unit whole numbers where the beat held reals."""
    return tuple(EndedBeat(*x[1:]) for x in _tagged(event, ENDING_BEAT))


def ending_sitting(event) -> Optional[Sitting]:
    """THE WRITTEN SITTING, as a `Sitting` (what a resume passes as `Input.state`: it continues the count and the issue reached, with no replay), its
    reals read back from milli-units; `None` for an Event holding none. A sitting that ended `yielded` is refused at `Input`, not here."""
    held = _tagged(event, ENDING_SITTING)
    if not held:
        return None
    _, n, issue, points, live, tracks, cond, used, last_voice, ended = held[0]
    unit = lambda pairs: tuple((who, v / MARGIN_SCALE) for who, v in pairs)
    return Sitting(n=n, issue=issue,
                   # [canonical: engine/season/loop/resolve.py §_proceeding_ending -- a written point is its six fields then its `held` pairs: an index, not a tuned value]
                   points=tuple(Point(*x[:6], held=unit(x[6])) for x in points), live=tuple(live), tracks=unit(tracks),
                   cond=tuple((who, Cond(c[0], c[1] / MARGIN_SCALE, c[2] / MARGIN_SCALE, c[3], c[4] / MARGIN_SCALE)) for who, c in cond),
                   used=tuple(used), last_voice=tuple(last_voice), ended=ended)


#: The card's public cells a sitting's Event holds (B24p.22): who decided, who tilted the forum, how far (a real again) and against which side, and a played
#: adjudicator's departures `((decider, how far his ruling departed from his own track), ...)`.
EndedCard = namedtuple("EndedCard", ["decided_by", "arranged_by", "tilt", "tilted_against", "ruled"])


def ending_card(event) -> Optional[EndedCard]:
    """The card's public cells as the sitting wrote them (reals read back from milli-units); `None` for an Event no proceeding wrote."""
    held = _tagged(event, ENDING_CARD)
    if not held:
        return None
    _, decided_by, arranged_by, tilt, tilted_against, ruled = held[0]
    return EndedCard(tuple(decided_by), arranged_by, tilt / MARGIN_SCALE, tilted_against, tuple((who, d / MARGIN_SCALE) for who, d in ruled))


def ending_exchanges(event) -> tuple:
    """`((kind, item id), ...)`: the items a sitting entered and struck, as its Event listed them (B24.14; `queries/inputs.py::exchanges` is the value
    `_eff_determine` appends to the case file's `Record.stages`); `()` for an Event that lists none."""
    return tuple((x[1], x[2]) for x in _tagged(event, ENDING_EXCHANGE))


def adjourned_by(beats) -> Optional[str]:
    """B24.38 -- WHO ADJOURNED THE SITTING: the mover of the last of `beats` (a `Beat` of the Outcome, or an `EndedBeat` of an Event) where that beat's move has the effect `adjourn`
    (`proceeding_moves`: the bench's own move, which ends the sitting `budget` and holds the stage to the next sitting), else `None`. The one owner of the reading:
    `loop/effects_information.py::_eff_determine` writes the stage by it and `harness/governance_spine.py::hearing_ending` reads the ending by it."""
    last = beats[-1] if beats else None
    return last.mover if last is not None and PROCEEDING_MOVES[last.move]["effect"] == EFFECT_ADJOURN else None


def ending_bench(event) -> tuple:
    """B24.29: `((seat, sign), ...)`, the public lean of each seat who decided a sitting, `sign` +1 for the motion and -1 against it (the sign of his live commits,
    `declared_votes_by_member`), as the sitting wrote it; `()` for an Event that holds none (every sitting of a bench with no public commit)."""
    held = _tagged(event, ENDING_BENCH)
    return tuple((seat, sign) for seat, sign in held[0][1]) if held else ()


def ending_arrangement(event) -> Optional[str]:
    """The id of the arrangement row a sitting was held under (its head's second cell); `None` for an Event no proceeding wrote."""
    held = _tagged(event, ENDING_HEAD)
    return held[0][1] if held else None


def ending_rattles(event, person: str) -> int:
    """How many rattles landed on `person` in the sitting this Event wrote: the beats that name him `rattled`."""
    return sum(1 for b in ending_beats(event) if b.rattled == person)


def rattled_since(w: World, person: str) -> tuple:
    """`(scenes since, ...)`, one for each rattle that landed on `person` in a proceeding THIS SEASON, freshest first: what `person_q.strain_carried` reads
    (V2 p2 §A.4, a derived read of his own acts' endings). A scene is a proceeding act in which he sat (the sitting's `cond` holds him); an act's Events
    are one scene, counted once. Read off `w.log` newest first, stopping where the season ends; stores nothing."""
    out, scenes, seen = [], 0, set()
    for e in reversed(w.log.ended()):
        if e.emitted_at < w.tick:
            break
        if e.causes[0] in seen:
            continue
        sitting = ending_sitting(e)
        if sitting is None:
            continue
        seen.add(e.causes[0])
        if any(who == person for who, _c in sitting.cond):
            out.extend([scenes] * ending_rattles(e, person))
            scenes += 1
    return tuple(out)


# ===========================================================================
# THE WORKS -- plan position `24e` (WORKS & FOUNDING), r2 `04_MATTER_AND_WORKS.md` §A.6. RESOLVER-SIDE
# Queries, World first, owned by nobody and storing nothing (`AX` T-a).
# ===========================================================================

# THE `record_kinds` MEMBER A WORKS IS. r2 §A.6's ruling: *"a `works` IS A `Record` KIND WITH
# ACT-DECLARED STAGES, OPENED BY THE `create_record` THAT ALREADY RUNS"* -- so it is named once here,
# `DOCKET_KIND`'s shape, for its four readers (`works_for` below, and `create_record`'s one-per-target
# decline, `found` and `build` in `loop/effects.py`). Refused at import if the roster stops carrying
# it: every works Query would otherwise match nothing forever and read as an honest absence.
WORKS_KIND = "works"
if WORKS_KIND not in RECORD_KINDS:
    raise Unspecified(
        f"record kind {WORKS_KIND!r} is not a `record_kinds` member ({sorted(RECORD_KINDS)})",
        "rosters.yaml -- record_kinds",
        needs=f"a `{WORKS_KIND}: [plan, at]` row, or every works reader retired with it",
        law="r2 04 §A.6 -- a works is a Record KIND; a reader keyed on a kind the roster does not "
            "carry answers 'none' for every world, which is a dead reader wearing a query's clothes")


def works_target(kind: Optional[str], content) -> tuple:
    """`(plan, at)` -- WHAT A WORKS MAKES AND WHERE -- read off a document of `kind` saying
    `content` (a Record's `kind` and `subject_matter`, or an act's declared ones before the mint), or
    `(None, None)` for a document that is no works or whose content is malformed.

    `plan` is a KIND (a `rung_kinds` member for `found`, a `site_kinds` member for `build`) and `at`
    is a RUNG id, so a works reads *"a <plan> at <at>"* (`rosters.yaml: record_kinds`' note says why
    r2's `{plan: {as, kind}}` was not taken). The key set is `Record.__post_init__`'s to refuse; this
    only declines to read what is not there, so a hand-planted Record cannot crash a reader -- and a
    `plan` or `at` that is not a plain id (r2's nested `{as, kind}`, a list) reads as no target at
    all, since every reader looks both up in a keyed store and an unhashable one would raise inside
    RESOLVE (`WorldReader.read`'s own unhashable-subject rule, one reader over)."""
    if kind != WORKS_KIND or not isinstance(content, dict):
        return (None, None)
    plan, at = content.get("plan"), content.get("at")
    if not isinstance(plan, str) or not isinstance(at, str):
        return (None, None)
    return (plan, at)


def made_id(rec, plan: str) -> str:
    """The id of what the works `rec` makes -- `<plan>:<works id>`, readable in a trace as *the hearth of works rec:...*, and the one owner for `found` and `build`
    (`loop/effects_founding.py` calls it) and for `works_unmade` (B12c.19, which `places_in_need` reads: a works is unmade while this id names no rung and no site)."""
    return f"{plan}:{rec.id}"


def ladder_distance(w: World, a: Optional[str], b: Optional[str]) -> int:
    """THE COUNT OF `contain` EDGES ON THE LADDER PATH FROM RUNG `a` TO RUNG `b` (B12c.12, OBS member 20's raw; U5c C-21): up from `a` to the lowest rung holding both, and down to
    `b`. 0 for the same rung and where either is no rung (the term then weighs nothing). Two rungs on no common ladder are as far as their two walks to their roots, the longest
    path the two trees give them. The walk is `containment.ancestry`, the one owner of the chain; it traces nothing."""
    if a is None or b is None or a == b or a not in w.rungs or b not in w.rungs:
        return 0
    up_a, up_b = ancestry(w, a), ancestry(w, b)
    pos = {r: i for i, r in enumerate(up_a)}
    return next((pos[r] + j for j, r in enumerate(up_b) if r in pos), len(up_a) + len(up_b) - 2)


def works_for(w: World, at: Optional[str], plan: Optional[str]) -> list:
    """EVERY LIVE WORKS PLANNING A `plan` AT `at` -- the one owner of *which works names this*.

    LIVE means HELD: a works whose master's `hold` has ended (he died -- `World.remove_person` closes
    it -- or he destroyed the Record) bounds nothing and plans nothing, r2 §A.6.3's *"a works with no
    master is not a bound"*. `hold_force` is the reader of *who holds this*, and it RAISES on two
    holders rather than choosing. The kind and target are compared FIRST, so a world with no works
    reaches no `hold_force` scan at all.

    ⚠ THE TARGET IS THE PAIR `(at, plan)`, AND ONE LIVE WORKS PER TARGET IS KEPT AT ITS ONE PRODUCER.
    r2 §A.6.3 rules *"one works per target"* and has `ceiling` RAISE on two, because a Query that
    picked one of two would answer *plausibly and wrongly, forever* (`AX` ID-5). r2 put the guard on
    `found`'s precondition as a `cardinality` conjunct -- but `cardinality` has no implementation
    (`data/requires.py`), and the thing that could make a second works is `create_record`, not
    `found`. So `_eff_create_record` declines a works whose target already has a live one (the
    grammar has no negation to spell it in the row), and `ceiling`'s raise is unreachable from any
    act -- a backstop against a hand-built world, not a refusal a season can meet."""
    if at is None or plan is None:
        return []
    return [r for r in (w.records[k] for k in sorted(w.records))
            if works_target(r.kind, r.subject_matter) == (plan, at)
            and hold_force(w, r.id) is not None]


# `matured_terms` -- HOW MANY OF A RECORD'S DECLARED TERMS HAVE RIPENED, counted off the log -- is owned by
# `state/attribution.py` (the `anchor_of` cover read asks it, and `state/` imports nothing from
# `queries/`); imported above and read here by `_fabric_ceiling_input`.


def ceiling(w: World, site: Site) -> int:
    """HOW FAR A FABRIC MAY BE RAISED NOW -- r2 `04` §A.6.3's `ceiling`, DECIDED OFF THE EMISSION LOG:
    `condition_scale x matured // declared` for the one live works naming the site, and the full
    scale when none does (or when it declares no terms).

    *"Progress is the condition and PERMISSION TO PROGRESS is the ceiling, so nothing needs
    counting"* (r2 §A.6.1, which refused a `stage` key on the works for that reason). So
    *"you cannot hurry mortar"*: a fabric at its ceiling is raised by nobody until another term
    ripens, which is arithmetic, not a cooldown (r2 §A.6.6's TERM-STALL).

    A works NAMES a site when it plans that site's KIND at that site's RUNG (`works_for`), so one
    works bounds both the fabric it builds (`build` makes a `<plan>` at `<at>`) and the fabric of
    that kind already standing there -- which is r2's *"building and repairing are one act at
    different bands"* without a second matching rule.

    ⚠ MULTIPLY FIRST, DIVIDE LAST: `scale * n // d`, so a 2-of-3 works reads 666 and not 0 -- the
    fixed-point discipline `condition` is kept in (S48). `min(matured, declared)` makes the ratio
    total if a later act shortened the declared list below what the log has seen ripen.

    ⚠ IT IS A BOUND ON THE RISE AND NEVER A CUT. A clamp of `min(ceiling, condition +
    total)` would LOWER a standing fabric the moment a works naming it was declared (0 terms
    ripe: ceiling 0) and any delta was staged. The fold's one clamp (`loop/resolve.py::resolve`)
    therefore takes `max(condition, ceiling)` as its upper bound: a ceiling below a fabric's
    condition stops it rising, and takes nothing away that stands.

    ⚠ THE ARITHMETIC IS THE `settlements` MODULE'S (v9 IN-07 E5, A-25): `settlements.fabric`
    (`modules/settlements/fabric.py`, `entry: query`). This wrapper projects the ceiling half
    (`_fabric_ceiling_input`, which keeps the two-live-works `Forbidden`, design A6)."""
    return _entry(FABRIC)(_fabric_ceiling_input(w, site)).ceiling


def share(w: World, site: Site) -> tuple:
    """`share(w, ...)` -- DECLARED in `holonic_ARCHITECTURE.md` §17's resolver-side roster (`:600`).
    An actor's share of a fabric as a RATIO,
    `(1, n)`, where `n` is how many persons stand at its rung (`presence`), floored at one so a
    fabric nobody stands at is not divided by zero.

    r2 `04` §A.6.4, RULED: *"an actor's share of a fabric is one over the number of persons present
    at its rung. It is derived from a live edge, needs no field, and is the reading that keeps the
    commons."* NOT `Site.drawers` (deleted at `18a`; nothing could write it) and NOT `1` (mandatory
    single holdership, which makes single-act closure of a commons possible -- r2 cites
    `proposals/2026-08-31-ideal/10_SUPERSEDING.md:1275-1279`). ⚠ r2 DECLARES A SWEEP
    (`presence_reciprocal, holders_reciprocal, one`) and it is NOT built: a sweep is a fixture with a
    register row, and no measurement here needs a second arm yet -- the shape is ruled, the reading
    is the default, and `H-164` carries the unbuilt arms.

    The ratio is `settlements.fabric`'s (v9 IN-07 E5); this wrapper projects the share half
    (`_fabric_share_input`)."""
    return _entry(FABRIC)(_fabric_share_input(w, site)).share


def _fabric_share_input(w: World, site: Site) -> FabricInput:
    """THE SHARE HALF of the projection `settlements.fabric` reads (v9 IN-07 E5): `presence` at the
    site's rung (which traces), and nothing else. The ceiling half is `None`."""
    return FabricInput(scale=None, live_works=None, declared=None, matured=None,
                       present=len(presence(w, site.rung)))


def _fabric_ceiling_input(w: World, site: Site) -> FabricInput:
    """THE CEILING HALF of the projection `settlements.fabric` reads (v9 IN-07 E5):
    `condition_scale`, `works_for` (refusing two live works, A6), the works'
    declared terms and -- only when it declares any -- `matured_terms`' log scan. `live_works` is
    always an int here, which is how the module tells this half was projected. The share half is
    `None`."""
    scale = w.fixtures.get("condition_scale")
    live = works_for(w, site.rung, site.kind)
    if len(live) > 1:
        raise Forbidden(
            f"{len(live)} live works plan a {site.kind!r} at {site.rung!r}: "
            f"{[r.id for r in live]}", "S15",
            law="r2 04 §A.6.3 -- one works per target, `hold_force`'s cardinality reading one "
                "object up; `create_record` declines a second, so this world was built by hand")
    declared = len(live[0].stages) if live else 0
    matured = matured_terms(w, live[0].id) if declared else 0
    return FabricInput(scale, len(live), declared, matured, present=None)


def judging_set(w: World, venue: str, matter: Optional[str] = None) -> list[str]:
    """`H-32` (`21_RECONCILIATION.md` PHASE 2 step 7 / `03_PARAMETERS.md` §D's `bench_basis`):
    THE BENCH AT `venue`. Live holders of a `hold` Tenure GRANTED the bench's
    basis AND whose Office's `scope_rung` CONTAINS `venue` -- the containment walk
    `ancestry(w, venue)` already owns (§8: the walk is a rule, lives once), not a bare equality,
    which is the "a purview walk one rung up still finds it" falsifier: a seat scoped one rung
    above `venue` still governs it. EMPTY SET -> the date fires and lapses; no forced decision
    (S61 -- *"nothing is decided at a sitting"* by fiat of this Query, only by who is actually
    seated).

    ⚠ THE GRANT, NOT THE OFFICE'S OWN FIELD (`Tenure.granted_acts`, `H-71` arm 2). *"An office whose
    remit changes does so by an ACT ... a hand-mutation reaches nobody."* Reading `off.remit_acts`
    here would let a bare attribute edit change who may judge without a `confer`/`establish` ever
    running. `test_13e_no_remit_acts_attribute_read_outside_the_three_allow_listed_sites` is the
    AST guard that catches a reader of that field; this one reads the Tenure's own snapshot
    instead, the same as `person_side_eligible`.

    ⚠ `matter` names the electorate of an elected matter and, where it is a person, is the accused whose land a Church seat's bench must reach (REA-1,
    `sits_over`). IT DOES NOT CHOOSE THE REMIT ACT. The signature is `judging_set(w, venue, matter)` partly
    because a per-arrangement `bench_basis` (`engine/season/arrangements.yaml`) is meant to select
    the remit act a matter's disposal reads, and the basis here is `H-32`'s own swept default
    (`BENCH_BASIS`, `"determine"`), because every seeded row's `bench_basis` is `determine`, so
    wiring `bench_basis_of` would change no bench. `open_case` puts a matter on `World.docket`
    (`docketed`, above), a docket item names its arrangement (`DOCKET_ARRANGEMENT`,
    `docketed_under`; a computed `open_case` names `None`), `_eff_determine` reads the row's
    `disposes:`, and `determine` asks this function -- through `WorldReader`'s `bench.size` stem --
    for the bench at the matter's PLACE (`place_of`). Wiring `matter` through is one line
    (`basis = bench_basis_of(w, matter) or "determine"`) the day a row declares another basis,
    and is NOT invented before (§0.05).

    ⚠ A SEAT WITH NO `scope_rung` REACHES NOTHING. `off.scope_rung is None` is not only the
    office-cluster case (S6.2, `off.rung is None`, which has no ground to be contained on):
    `carriers.py::Office.__post_init__` auto-sets `scope_rung` ONLY for a TITLED post
    (`title_domain(self.post)` non-`None`), so a seated, RANKED, non-titled office gets none from
    the constructor, and `offices.yaml`'s optional `scope:` key (v12 B24a.04: the three church seats that grant `determine`) is what supplies a
    `scope_rung` other than the row's own `rung`. A seat's `scope_rung` is set by whoever BUILDS it: the realm (`boot/realm.py::seat_scope`) sets it
    to the row's `scope:` anchor where it has one and to `rung` otherwise, and `corpus_run._seat_office` leaves an untitled seat at the titled-only default.
    This function excludes a seat left at `None` from EVERY bench, silently.
    `state/gate.py::purview_reaches` asks the same containment question of `off.rung` (always set
    for a seated office) and would not exclude it. This function reads `scope_rung` rather than
    `rung`/`purview_reaches` by `H-32`'s own ruled default (`hole_register.yaml`, H-32).

    ⚠ THE TWO RULES THIS LOOP APPLIES ARE NAMED AND OWNED IN `state/gate.py`: the basis
    (`BENCH_BASIS`) and the containment test (`sits_over`). The write gate's `determination` basis
    (`may_determine`) asks both of the seat a determination is exercised through, and a bench
    listed here by one reading and admitted there by another is the disagreement §8 forbids.
    `test_field_deletions.py`/`test_stress_proceedings_rehost.py` pin them, and `ancestry` stays
    trace-free.

    v11 CR-35 (B21c.02) step 3: `matter` IS WIRED FOR A ROW DISPOSING `hold`. Where the docket hears `matter` under such a row
    (`petitioned_seat` names its seat S), the bench is THE ELECTORATE: the live holders of a seat granted `BENCH_BASIS` whose faction is S's
    (`seat_faction`, the one owner), S excluded -- and NO CONTAINMENT WALK (`venue` is not read): the seat is his faction's wherever the
    candidate stands, the reading the gate's election arm (`may_elect`) takes. Every other matter (every computed one) is benched as before."""
    TRACE.query("judging_set", "resolver")
    elected = petitioned_seat(w, matter)
    faction = seat_faction(w, elected) if elected is not None else None
    seats: list[str] = []
    for t in edges_all(w, "hold"):
        if not t.live or BENCH_BASIS not in t.granted_acts:
            continue
        off = w.offices.get(t.object)
        if off is None:
            continue
        if elected is not None:
            if off.id == elected or faction is None or seat_faction(w, off.id) != faction:
                continue
        elif not sits_over(w, off, venue, matter):
            continue
        if restrained(w, t.subject, DETAIN_KIND):      # B21.11: a detained holder exercises no seat, `may_determine` asks the same (`_seat_grants`)
            continue
        seats.append(t.subject)
    return seats


def declared_votes_by_member(w: World, matter: str, row: dict) -> dict:
    """B24.11 (`U5c_SC_proceedings_residue.md` §6 item 2): THE LIVE COMMITS EACH MEMBER OF THE BENCH AT `matter`'S PLACE HOLDS ON THE MOTION to dispose
    of the matter as the declared `row` does, SIGNED -- `{member: n}`, `n` the count of his live commits to an OUGHT Proposition whose subject is the
    matter (the party) and whose predicate names the kind the row `disposes:` (`ban` for `excommunication_deliberation`), less the count of his live
    commits to the NEGATION of it (the same Proposition with `value` false: *he ought not be banned*). `n` is positive for the motion, negative against
    it, and a member with no commit on it is absent. The host reads it as where each seat's track STARTS (`sigma._present`: one `lean_level` a commit),
    never as a gate and never as a leverage source at the close.
    COMPUTED WHEN READ AND STORED NOWHERE (`commit_count_guard`'s shape): `ambitions` is the one owner of *a live `commit` to an OUGHT* and returns
    live edges only, each Proposition once, so an ended commit counts for nothing and two edges to one Proposition are one; the bench is `judging_set`'s,
    counted as distinct persons. THE SUBJECT TEST IS THE RULE, NOT AN ADDENDUM: a commit to a faction creed has the faction's LEADER as its subject
    (`boot/realm.py`'s creed Propositions), so a member's loyal creed counts for nobody unless the leader is the one on trial -- and then only if the
    creed's predicate names the disposal, which it does not. `names` is equality with the kind [ASSUMPTION; medium; Jordan to correct; revert: any
    Proposition about the party]. A commit is public where it is a `commit` edge, which every edge is here [HOOK: no edge carries a privacy]. A matter
    with no place has no bench: `{}`.
    v11 CR-35 (B21c.02) step 7, A-14 (the vote is a draw on the voter; this is where his track starts, never a second count): FOR A ROW
    DISPOSING `hold` the predicate names THE VACANT SEAT -- an elector's commit counts only if it is to an OUGHT whose subject is the candidate
    and whose predicate is the seat the docketed petition's terms name (`petitioned_seat`) [ASSUMPTION; medium; Jordan to correct; revert: any
    Proposition about the party]; a row whose petition names no seat reads `{}`."""
    venue = court_of(w, matter)
    if venue is None:
        return {}
    named = petitioned_seat(w, matter) if row["disposes"] == SEAT_DISPOSAL else row["disposes"]    # the predicate a counted commit names
    if named is None:
        return {}
    signed = {}
    for member in dict.fromkeys(judging_set(w, venue, matter)):
        p = w.persons.get(member)
        if p is None:
            continue
        n = sum((1 if w.propositions[i].value else -1) for i in ambitions(w, p)
                if w.propositions[i].subject == matter and w.propositions[i].predicate == named)
        if n:
            signed[member] = n
    return signed


# ===========================================================================
# THE ROOM READS YOU -- v9 SC-02 `22a`, proceedings `19_PLAN.md` PHASE 3 steps 17, 18 and 20 (intent).
# RESOLVER-SIDE Queries, World first, storing nothing. ⚠ NEVER IMPORTABLE FROM DECISION CODE: a person
# deciding whether to speak may not read the bench's ledgers or his opponent's -- he GUESSES them, and
# that guess is the game (`19_PLAN.md` step 18). `decision/` cannot name this module at all
# (`test_decision_package_never_names_world_anywhere_under_it`), and
# `engine/season/tests/test_sc02_reception.py` holds these two by name as well. The host input builder
# (`seam/wrappers/sigma.py::contest_input`) is their one caller; the obstacle they move is composed by
# the social contest module alone (`modules/social_contest/roll.py::obstacle`, ED-SC-0033 clause (3)).
# ===========================================================================

def remove_weight(source: str) -> float:
    """HOW MUCH A CLAIM HELD UNDER `source` COUNTS, by the ordinal of remove (`data/rosters.py::
    REMOVE_ORDINAL`, `19_PLAN.md`'s *firsthand > knot-sourced > told > inferred*):

        remove_weight = (K - k) / K,   k = the source's rank (0 strongest), K = the ranks

    1 firsthand, falling by `1/K` a rank, so every rank counts and a farther one strictly less.
    `1 - remove_distance(source)`: the one spacing of the ordinal (`H-199`), so the most removed rank
    still counts."""
    return 1.0 - remove_distance(source)


_UNREAD = object()      # `reception`'s "not read yet" marker (None is a legitimate reading: no bluff called)


def _live_commit_propositions(w: World, who: str) -> list:
    """THE PROPOSITIONS `who` IS PUBLICLY BOUND TO: the object of each live `commit` Tenure he owns, in edge order, that names a Proposition the world holds
    (a commit to a faction or to nothing names none). A World edge, read off the committer's own edge list and in nobody's ledger
    (`_eff_commit` writes it; `Proposition` is immutable), so reading it reads no person's ledger: `reception` and `proofs` ask no other."""
    p = w.persons.get(who)
    if p is None:
        return []
    return [w.propositions[t.object] for t in p.tenures if t.kind == "commit" and t.live and t.object in w.propositions]


def reception(w: World, target: str, audience: tuple, actor: str) -> float:
    """HOW THE `audience` RECEIVES `target` -- `19_PLAN.md` step 17, the room reading the person it is asked about (for a `speak`, the speaker; `actor`
    is `claimants[0]`, `contest_input`'s). Signed: above zero the bench is disposed toward him, below it against him. It stores nothing.

    F8 HOLDS (`04_CODE_ARCHITECTURE.md` §B.2; SC-02, option B, ED-SC-0040; B24.02): THE FOLD MAY ASK THE ACTOR'S OWN LEDGER AND NO OTHER, so the
    sum has two terms and no judge's ledger is read for any `h != actor`:

        reception = Σ_h∈bench, h≠actor  Σ_P∈commits_h(target)  deed_valence(projected_axes(h), P)        THE COMMIT TERM
                  + Σ_c∈deeds_actor(target)  remove_weight(c.source) · present_confidence(c)/full · v_actor(c)      THE OWN TERM

      * the AUDIENCE is the tuple of persons `seam/wrappers/sigma.py::audience_of` names for the room the prize row says hears the act (B07.04; the
        bench is `judging_set(w, venue)`, the one owner of who sits over a rung) -- each person once, never the target himself (a man does not receive
        himself);
      * THE COMMIT TERM: each other member's LIVE `commit` Tenures (`_live_commit_propositions`) whose Proposition is `mood == "HOLDS"` and has
        `subject == target` -- *he did `predicate`*, bound to in public -- each valued by `person_q.deed_valence`, the one valuation owner (it reads a
        Proposition's `.predicate` and `.value` as it reads a claim's), so a predicate outside `DEED_KINDS`, a `value` other than `True` and a
        `PAIRED_KINDS` predicate count 0 as they do for a claim. A live commit is a firsthand claim at full confidence: weight 1 (`remove_weight("firsthand")`).
        One judge's commits to two Propositions of one `(predicate, value)` count once. An `OUGHT` commit counts 0 (it is what he wants done, and `determine`'s
        `vote` conjunct counts it: one commit in two operands of one verdict is refused). No reconstruction from the log, and no sighting, so no erosion.
        [ASSUMPTION; medium; Jordan to correct; revert: the commit term counts 0 -- `reception` reads the own term alone.]
      * THE OWN TERM is the actor's, where he sits in the audience and is not the target (for a `speak` the speaker is the target, so it is empty):
        `person_q.attributed_deeds` over `w.persons[actor].ledger`, each claim `remove_weight(c.source) · present_confidence(...)/full · v(c)` with `v` =
        `person_q.deed_term` -- the actor's own projected pursuits against the alignment of the act's kind (`data/verbs.py::align_kind`), the valence
        `regard` already reads. ⚠ THE VALENCE SOURCE IS ARM 1 (step 17's swept choice), the existing alignment table, SHIPPED BY DEFAULT, NOT BY WINNING.
        Arm 2, the dedicated regard table the plan names, is not authored; `hole_register.yaml` H-215 carries the sweep's numbers and says it is open.
        `full` is `confidence_default`, so a claim decayed to half counts half.

    STEP 20, ROUTE EROSION, INSIDE THE OWN TERM ALONE: an actor who holds, UNTOLD, a `dominance`-route deed done TO the target by somebody else
    (`person_q.suffered_deeds`; `rosters.yaml: standing_routes`) has called his bluff: every `dominance`-route deed of the target's that actor holds no
    newer (`(when, lap)`) than the latest such sighting counts zero. ⚠ `(when, lap)` IS THE CLAIM'S DEPOSIT TIME, NOT THE DEED'S: a told or found copy
    is stamped with the tick it was deposited (`loop/witness.py`), so an actor told after the bluff of a deed from before it keeps that copy at full
    weight; no field carries the deed's own tick on a copy (`H-215`'s named limit). One success against him is enough, and only the witnesses who saw it
    are moved. A later coercive deed counts again. COST, STATED: a commit is not a sighting, so step 20 no longer reaches a `speak`'s bench.

    An empty audience (a placeless target has no bench), an unknown target -> 0.0: nobody is in the room."""
    TRACE.query("reception", "resolver")
    if target not in w.persons:
        return 0.0
    bench = [h for h in dict.fromkeys(audience) if h in w.persons and h != target]
    if not bench:
        return 0.0
    full = float(w.fixtures.get("confidence_default"))
    decay = w.fixtures.claim_decay()
    shift, hold, mass = w.fixtures.get("scar_weight_shift"), w.fixtures.get("scar_hold"), w.fixtures.get("scar_primary_mass")
    total = 0.0
    for hid in bench:
        h = w.persons[hid]
        axis_w = None
        if hid != actor:                       # THE COMMIT TERM: what `h` has bound himself to in public, never `h.ledger`
            counted = set()
            for prop in _live_commit_propositions(w, hid):
                if prop.mood != "HOLDS" or prop.subject != target or (prop.predicate, prop.value) in counted:
                    continue
                if axis_w is None:
                    axis_w = projected_axes(h, shift, hold=hold, mass=mass)
                v = deed_valence(axis_w, prop)
                if v:
                    counted.add((prop.predicate, prop.value))
                    total += v
            continue
        called = _UNREAD                       # THE OWN TERM: the actor's own ledger. The latest bluff called, read on the first dominance-route deed
        # B28.05 (S1-D §2): a deed of the target's the actor has forgiven counts at its mark's factor (`person_q.attributed_deeds`' `mark`, his own marks).
        for c, factor in attributed_deeds(h.ledger, target, forgiven_since(h, target)):
            if c.predicate in DOMINANCE_KINDS:
                if called is _UNREAD:
                    called = max(((s.when, s.lap) for s in suffered_deeds(h.ledger, target)
                                  if s.predicate in DOMINANCE_KINDS), default=None)
                if called is not None and (c.when, c.lap) <= called:
                    continue
            if axis_w is None:
                axis_w = projected_axes(h, shift, hold=hold, mass=mass)
            total += remove_weight(c.source) * (present_confidence(c.confidence, c.when, w.tick, decay) / full) * deed_term(h, axis_w, c) * factor
    return total


def proofs(w: World, actor: str, opponent: Optional[str], audience: tuple, admitted: Optional[tuple] = None) -> float:
    """THE PROOFS `actor` CAN SPEND AGAINST `opponent`, weighed by remove and discounted by the mirror
    -- `19_PLAN.md` step 18. Each deed claim in the actor's OWN ledger (`actor` is `claimants[0]`: for a `speak` the speaker) recording an act of
    the opponent's (`person_q.attributed_deeds`) counts `remove_weight(c.source)`, UNLESS THE OPPONENT CAN MIRROR IT.

    F8 HOLDS (SC-02, option B; B24.02): THE MIRROR IS THE OPPONENT'S COMMITS, NOT HIS LEDGER. He mirrors a proof by having answered it on the record: a live
    `commit` Tenure of his (`_live_commit_propositions`) to a Proposition with the proof's `(subject, predicate)`, any value (a denial answers a charge as
    well as an assent does) and any mood, and then it counts exactly zero. A non-person opponent owns no edges and mirrors nothing. THE MIRROR IS NO LONGER
    TOTAL: at the base WITNESS deposited a doer's own act to him, so it zeroed every proof in computed play (`H-216` (4)); now it zeroes only a pair
    he has committed on. `audience` is the persons of the room that hears the actor (`reception`'s): with nobody in it besides him there is no one to
    spend a proof on, and the answer is 0.0, the rule `reception` states.

    `admitted` (B05.21, T13 edit 4; `H-427`) is the docketed row's `proofs:` column, PASSED IN by the host builder -- this query reads no
    arrangement itself -- or `None` (no filter: nothing docketed, or `Fixtures.proof_admission` `off`). Given, a claim counts only if the kind of
    proof it is (`person_q.proof_kind`, derived from the claim and not from how it came to be held: a told deed is `testimony`, a confession `confession`) is among them;
    given, a claim that is no proof (`proof_kind` is `None`: a withheld confession) counts 0; with `admitted` `None` it counts as any attributed deed does.

    ⚠ NAMED LIMITS (`H-216`): every attributed deed counts, creditable or not and whatever the matter
    docketed (the plan's text asks for neither); and the mirror keys on (subject, predicate) alone.

    ⚠ WHAT IS TOLD IS EVERY SUCH CLAIM THE ACTOR HOLDS, AND THAT IS A NAMED LIMIT, NOT THE DESIGN: the
    design spends proofs one at a time inside a nested run (`21_RECONCILIATION.md` step 15, unbuilt),
    which is where hoarding one becomes a choice; one `speak` is one act, so it spends its whole
    inventory."""
    TRACE.query("proofs", "resolver")
    who = w.persons.get(actor)
    if who is None or opponent is None or opponent == actor:
        return 0.0
    held = list(attributed_deeds(who.ledger, opponent))
    if not held or not any(hid != actor for hid in audience):
        return 0.0
    mirror = {(prop.subject, prop.predicate) for prop in _live_commit_propositions(w, opponent)}
    return ltr_sum(remove_weight(c.source) for c in held
               if (c.subject, c.predicate) not in mirror
               and (admitted is None or proof_kind(c) in admitted))


def place_of(w: World, x: Optional[str], homes: Optional[dict] = None) -> Optional[str]:
    """`ARCH §F.14`'s OWN NAME (r2 `01_ATTENTION_AND_REACH.md` §A.3).
    The rung a THING is at, for ANY id. `event_place(w, e)`, below, is the Event's.

    ⚠ PERSON BEFORE RUNG, AND THE ORDER IS THE WHOLE OF THIS FUNCTION'S CORRECTNESS: testing
    `x in w.rungs` FIRST would answer a person's own same-id `person`-kind Rung, and
    `Query.presence` on THAT answers "who is contained in themselves" -- nobody. A channel BROKEN
    CLOSED, not merely narrow (`epistemic.py`, `_ch_co_located`'s docstring).

    The limbs, plus the NO SILENT DEFAULT floor (`ID-5`):
      * person  -> `home_of(w)[x]` -- the single owner, not a hand-rolled `contain` scan.
      * site    -> `Site.rung`, the maintained side (S12).
      * record  -> its live holder's place (`hold_force` -- S15's cardinality-1 guard makes this
                   total), else the record's own `Record.rung` (non-optional).
      * date    -> `venue` -- `_eff_convene` always sets one, and `_req_convene` requires
                   `venue in w.rungs`, so this limb is total for every date the engine can mint.
      * rung    -> itself.
      * anything else, including `None` -> `None`. Absence maps to the refusal, never to a
                   plausible guess.

    ⚠ MAY NOT READ A LEDGER (`AX-2`) and MAY NOT BE CALLED FROM `decision/` -- world-first,
    `queries/world_q` only (`ARCH §A.2`: reads *any store, via `World`*). It answers ONE place; a
    multi-rung actorless Event (a plague spanning many rungs) is a named LIMIT this does not
    solve (`01` §A.3.1) -- `_ch_co_located`'s membership test stays exactly that, not an
    intersection, and widening the signature is `ARCH §F.14`'s own ruling text to amend, not an
    edit to make here."""
    if x in w.persons:
        if homes is None:
            return home_of_one(w, x)
        # `homes` is the barrier's `cache.home_index(w)`: the same map `home_of(w)` would build, read without
        # rebuilding it per call. The row `home_of` would have traced is still written.
        TRACE.query("home_of", "resolver")
        return homes.get(x)
    if x in w.sites:
        return getattr(w.sites[x], "rung", None)
    if x in w.records:
        h = hold_force(w, x)
        return place_of(w, h.subject, homes) if h is not None else w.records[x].rung
    if x in w.dates:
        return w.dates[x].get("venue")
    if x in w.rungs:
        return x
    return None


def event_place(w: World, e, homes: Optional[dict] = None) -> Optional[str]:
    """WHERE AN EVENT HAPPENED -- `place_of` of the causing act's actor for an act-caused Event, else of
    `anchor_of(w, e)` (v9 IN-12 step 10: a cover's anchor is not where anyone stood), the one expression the tree used for
    it at WITNESS (`epistemic._ch_co_located` and `epistemic.seen_subject`), now owned once, plus one
    limb `place_of` cannot carry: A DEATH HAS A PLACE (H-206).

    `World.remove_person` takes the dead out of `w.persons` and closes every edge naming him in the
    write that kills him, and WITNESS runs after. An Event no act caused (a death at MATTER) anchors
    on the removed person (`state/attribution.py`, tier 2), `place_of` of a person is `home_of(w)`'s
    LIVE `contain` edge, and so it answers `None` -- the event would find no observer under any channel
    that needs a place, and a dead seat-holder would be reported to nobody. A death at RESOLVE anchors on
    the killer, who is alive.

    The limb, for an ACTORLESS Event (no act among its causes; one act-caused case, below): when the
    anchor is a person the
    world NO LONGER HOLDS, his place is where he stood when
    `remove_person` took him out, if that was this Event's own tick (`World.departed_from`) -- the
    enclosing rung on the `contain` edge the cascade closed. It cannot be read off `w.tenures`: a Tenure is
    owned by its subject, so his own edge left the store with him.
    It is NOT `place_of`'s person limb, deliberately: `place_of` is also asked about the dead by
    `reach` (a claim about a dead man), and answering there would move every reader of an old
    claim; only an EVENT's own tick has a place for him. ⚠ NOT FOR EVERY ACT-CAUSED EVENT: without
    a clause the limb would also place the refusals of a victim's own acts later in the killing tick
    (`act.ineligible`, `travel.blocked`, ... anchored on the dead ACTOR, tier 1); the class is reproduced by
    `test_h206_an_act_caused_event_of_the_dead_actor...`. `None` otherwise.

    ONE ACT-CAUSED CASE IS PLACED (D2): an Event one of whose `changes` names a
    removed actor as its subject (a felled attacker's `person.died`, CP-T03-00's per-party band; also an earlier act
    of his in that tick that moved him) -- is placed where he stood when he was taken out, by the same
    `departed_from`. That is the discriminator: a refusal carries no receipt (`Act.changes` defaults to
    `[]`), so the victim's later refusals stay unplaced. LIMIT: an Event of
    such an act that carries no receipt OF THE ACTOR -- the wounded subject's `body.changed` in a mixed fight, the
    felled attacker's seat `tenure.closed` (per-kind carriage) -- stays unplaced when its actor is gone, so no
    co-located person witnesses it at `all_five`. Placing every executed act's Event (`e.changes` non-empty, not
    only one naming the actor) is not taken: it moves `test_go07_canonical_digest` and `test_season_weather`'s pins.

    The limb places every ACTORLESS Event anchored on a person removed in that Event's own tick, so
    at MATTER also the same dying cohort's `body.changed` and its tier-3 `condition.band_crossed`
    (reachable only at `body_step > 0`, unmeasured; H-206), and an actorless MATTER Event about a
    person killed at RESOLVE later in the same tick (H-206)."""
    # AN ACT-CAUSED EVENT IS PLACED WHERE ITS ACTOR STOOD, NOT WHERE ITS ANCHOR IS.
    # A cover's anchor is the cover's id, and `place_of` of a Record is its LIVE holder's place
    # (or, once the holder's hold closed, `Record.rung` -- the actor's own id for a computed
    # `conceal`, which `remove_person` pops). Uncovered, the anchor IS the actor (tier 1).
    # v17 M.C: WITNESS runs once a stretch, when the actor may have moved on: an Event of this season is placed by where people stood on its own day,
    # a man who died on a later one included (`place_of` answers for the living alone).
    then = w.places_on(e) or {}
    homes = then or homes
    a = causing_act(w, e)
    who = a.actor if a is not None else anchor_of(w, e)
    if who in then:
        return then[who]
    if a is not None:
        here = place_of(w, a.actor, homes)
        if here is None and any(c.subject == a.actor for c in e.changes):
            u = getattr(w.persons.get(a.actor), "under_way", None)
            if u is not None and u.act.id == a.id:               # v17 M.D1: read as he sets out, before the day is kept: he was where he left
                return u.origin
            return w.departed_from(a.actor, e.emitted_at)     # the act's own receipt on a felled actor
        return here
    here = place_of(w, who, homes)
    if here is not None:
        return here
    return w.departed_from(who, e.emitted_at)     # `departed_from(None, t)` is None


def ever_named(w: World, eid: str) -> bool:
    """Has the world held or recorded this id? `class_of` has no `dates` and forgets the dead, so
    "unheld" is not "never was": a date is held (`place_of` admits it as a referent), and a recorded
    id is one a logged Event's change already names -- the death names the dead (`person.died`), the
    convening names the date. (A log scan: the cost a tombstone set on `World` would remove, and a
    carrier change, so not here.)"""
    return (w.class_of(eid) is not None or eid in w.dates
            or any(c.subject == eid for e in w.log for c in e.changes))


def demanded_person(w: World, a) -> Optional[str]:
    """v9 SE-01 (`24g`) / `H-51` -- P3: THE PERSON AN ACT DEMANDS, or `None`.

    An act DEMANDS a person when its `subject` operand names an id THE WORLD DOES NOT HOLD -- the
    order to a clerk nobody has individuated. `World.class_of` is the one resolver of *which
    collection holds this id*, and its `None` is documented as *"NOT YET, NOT NOT A THING"*, which is
    exactly what a demand is: a person not yet individuated. ⚠ AN ID THE WORLD HOLDS AS SOMETHING
    ELSE IS NOT A DEMAND: a `dispatch` naming a building asks for no person, so it
    individuates nobody. An act naming no subject at all demands nobody either.

    Read through `binding_from_act`, the one reader of an act's operands, so this and the fold's
    `subject` are one value. Read twice: by the fold, which earns `person.demanded` on the refusal
    of a row that declares it (`loop/resolve.py`), and by CENSUS, which individuates the id it names
    (`loop/census.py`) -- one owner of the PREDICATE. They agree because of stratum order, not
    because there is one owner: the fold reads the log before this RESOLVE's Events are appended,
    CENSUS after, so a death folded earlier in the same RESOLVE pass would be invisible to the first
    and visible to the second (unreachable today: `dispatch` is a binding decision and resolves
    before the contested physical acts that kill)."""
    s = binding_from_act(a).get("subject")
    return s if isinstance(s, str) and s and not ever_named(w, s) else None


def reach(w: World, p: Person) -> set[str]:
    """`01_ATTENTION_AND_REACH.md` §A.4 -- the ids a question may be ABOUT for this person. A
    FILTER over what a WITNESS channel already deposited, and never a fan (§A.4.4, LB-2b): it is
    not called from `witness`, `observers_for` is untouched, and `questions_for`'s Q2 still reads
    only `p.ledger` -- so a claim not already in this person's own ledger cannot become a question
    no matter how wide `reach` is. World-first, owns nothing, stored nowhere, recomputable at any
    barrier (`ARCH §A.2`).

    FOUR LIMBS, none of them a new rule -- each composes on an existing owner (§A.4.2):
      1. me                  -- `{p.id}`, today's first Q2 disjunct.
      2. mine                -- every live Tenure's object -- `questions_for`'s own `mine`, read
                                 the same way.
      3. the ladder above me -- `ancestors-or-self` of `home_of(w)[p.id]`, via `parent_of` -- the
                                 walk `ancestry` (below) owns.
      4. purview             -- `{seat.rung} | descendants(seat.rung)` over every live `hold` on
                                 an Office with a rung. `descendants` EXCLUDES its own rung
                                 (`state/containment.py`), so the seat's own rung must be unioned
                                 in explicitly, or a Duke seated at his own duchy would never be
                                 reached by a claim about the duchy itself -- LB-2e, the
                                 inclusive-walk falsifier. Since B21b.21 the limb is the
                                 seat's whole purview (`gate.purview_of`): that ground UNION
                                 the ground a sworn holder brings (the oblige clause).

    ⚠ MAY NOT READ A LEDGER, NOT EVEN `p`'S OWN (`AX-2`): a reach computed from beliefs would make
    "what I may be asked about" a function of what I believe, and a false belief would silently
    widen the world I can act on (`01` §A.4.3). It answers for `p` alone: another person's tenures
    are read only as limb 4's oblige clause reads them -- the live oaths sworn to a seat `p` holds
    and the swearers' held seats (B21b.21; `own_purview`)."""
    TRACE.query("reach", "resolver")
    R = {p.id}
    R |= own_purview(w, p)                                       # limbs 2 and 4
    cur, seen = home_of(w).get(p.id), set()
    while cur is not None and cur not in seen:
        R.add(cur); seen.add(cur); cur = parent_of(w, cur)
    return R


def own_purview(w: World, p: Person) -> set[str]:
    """`reach`'s limbs 2 and 4, extracted ONCE (v9 IN-57, `CLAUDE.md` §8) so `reach` and
    `attention_key`'s tier 1 read one rule: every live Tenure's object (`mine`), and, over every
    live `hold` on an Office, the rungs that seat's purview reaches -- `state/gate.py::purview_of`,
    the SET FORM of `purview_reaches` (B21b.21, CR-09 with `H-101`): the seat's own ground
    `{seat.rung} | descendants(seat.rung)` (the inclusive walk, LB-2e) UNION the ground of each seat
    a non-imposed swearer to it holds (the oblige clause, `gate.sworn_seats`). So for a holder of
    one seat, `rung in own_purview(w, p) == purview_reaches(w, seat, rung)` over every rung his
    other edges do not name, and the predicate and the set read one rule
    (`test_in40_oblige_purview.py`). Before B21b.21 this re-derived the own-ground walk and missed
    the clause, so a superior was deposited his vassal's ground (`governors_of`) and no question of
    his admitted it. It imports the clause's recorded unbounded over-reach (`H-101` cite).

    ⚠ IT READS ANOTHER PERSON'S TENURES, AND ONLY THESE: the live `oblige` edges whose object is a
    seat `p` holds, and the swearers' live `hold`s -- the world's relations INTO `p`'s own seat, never
    a ledger (`reach`'s AX-2 note stands: what `p` believes widens nothing). Writes no TRACE row of
    its own, but `descendants`, which it calls, writes a `TRACE.query` (`state/containment.py`), and
    `reach` and `attention_key` each compute it, so one `questions_for` walks a seat's subtree
    twice. Handing one computation to both moves `runs/TRACE.txt` and `results.json`'s QUERY count
    (no game state moves), which is why the two calls stand."""
    P = set()
    for t in p.tenures:
        if not t.live:
            continue
        P.add(t.object)
        if t.kind == "hold" and t.object in w.offices:
            P |= purview_of(w, w.offices[t.object])
    return P


def governors_of(w: World, rung_id: Optional[str]) -> list[str]:
    """v9 IN-22 (#457 `CARRY-SHORTFALL`, `H-160` limit 2) -- THE PERSONS WHOSE SEAT'S PURVIEW REACHES
    `rung_id`: every live `hold` on an Office for which `state/gate.py::purview_reaches` answers
    True, by its holder, sorted. `[]` for a rung no seat reaches and for `None`; a rungless seat's
    holder is listed only through `purview_reaches`' oblige clause (v9 IN-40), never by its own ground.

    ⚠ THE SAME RELATION AS `reach`'s LIMB 4, ASKED FROM THE RUNG'S SIDE. Limb 4 unions
    `gate.purview_of` over the person's own holds, the set form of `purview_reaches` (B21b.21: the
    seat's own ground and the oblige clause's, one rule), so a person this lists -- by his own ground
    or, since B21b.21, through a sworn holder's -- has `rung_id` in `reach(w, p)`, and a claim about
    `rung_id` deposited into his ledger is admitted by `questions_for`'s clause 1. (Before B21b.21 a
    superior listed only through the oblige clause was deposited a claim no question of his admitted;
    IN-40 named that and B21b.21 closed it.) That is what makes the WITNESS route that calls this
    (`loop/witness.py`, the purview deposit) end in a question rather than in a silent ledger slot.

    ⚠ A WORLD READ, AND NOT A FAN BY ITSELF. It reads `w.tenures`/`w.offices`/the containment tree
    and no ledger (`AX-2`). WHO RECEIVES WHAT is `loop/witness.py`'s rule, which narrows this to an
    actorless Event's reads; `reach` stays a filter over what a deposit already put in a ledger
    (`01` §A.4.4) and is not called from WITNESS."""
    if rung_id is None:
        return []
    return sorted({t.subject for t in edges_all(w, "hold")
                   if t.live and t.subject in w.persons
                   and t.object in w.offices
                   and purview_reaches(w, w.offices[t.object], rung_id)})


def cohorts_told_of(w: World, o) -> list[str]:
    """B11F1.10 (v14 D-20 (3), c_famine BS-5, CHOOSER-034; [ASSUMPTION; medium; Jordan to correct; revert: return `[]`) -- THE COHORTS OF THE SIBLING SETTLEMENTS WHO ARE TOLD A STOCKED LARDER'S REPORT:
    for an Observation `o` of `stores:<kind>` about a settlement that `requisitionable` (the one owner of the stocked test) reads stocked at the level it reports, every cohort (`Person.is_cohort`)
    living under another settlement of the same territory (`enclosing_territory`), sorted; `[]` for any other read. `loop/witness.py`'s seat-purview deposit adds them to `governors_of`'s, so a
    short cohort holds a claim about a stocked neighbour and `places_named` can name it. STOCKED ONLY, so a fed cohort is never told the short town and offered to settle in the famine (CHOOSER-034's
    inversion); a rung's own cohorts are in the fan as witnesses already. `requisitionable` reads the `default_store_kind`, so only that kind's report qualifies; once it does, the sibling cohorts are in the fan for EVERY Observation about that settlement on the Event (the deposit filters by subject), `held_by` of an arrival's report included."""
    stem, _sep, kind = str(o.predicate).partition(":")
    rung = w.rungs.get(o.subject)
    if stem != STOCK_PREDICATE or rung is None or rung.kind != SETTLEMENT_KIND or not requisitionable(w, o.subject, {kind: o.value}):
        return []                                          # the cheap tests first: this runs for every Observation of every actorless Event
    terr = enclosing_territory(w, o.subject)
    if terr is None:
        return []
    return sorted(pid for pid, home in residence_of(w).items()
                  if w.persons[pid].is_cohort and terr in ancestry(w, home) and o.subject not in ancestry(w, home))


def named(c) -> tuple:
    """CLAUSE 3's `named(c)` -- position `15c`, r2 `01_ATTENTION_AND_REACH.md` §A.5.3/§A.5.4 and
    `02_THE_WRIT_AND_THE_WORD.md` §A.9.1. The id set inside a `content:<kind>` claim's value, so
    that a writ can name someone into a question WITHOUT a place query -- `holonic §37.3`'s
    *"scope enumerates EXECUTORS, not places."*

    ⚠ **RULED: read from `record_kinds`, never from the value's strings.** `RECORD_CONTENT`'s
    `addressee` key (`rosters.yaml: record_kinds.content`) names the ONE key, shared by every
    kind that has one, under which an addressee id list sits -- `to`, for `dispensation` and
    `petition` alike. A generic *"every id anywhere in the value"* would make a `works` plan's
    site ids into addressees and a petition's `from` into a summons; this reads the roster that
    types the schema, which is one owner for both facts. A kind with no such key (`works`,
    `text`) simply has no `to` entry, so this returns `()` for it without a second branch.

    `()` -- never `None`, so a bare caller need not guard -- for a claim whose `predicate` does
    not start `content:`, or whose `value` names nobody. Takes a `Claim`, not a `World`: it reads
    one object already in hand, the same shape as `place_of(w, c.subject)` beside it in `Q2`, and
    is not a second read of `p.ledger` (`AX-2` stays satisfied by the caller's own loop)."""
    said = content_said(c)           # `person_q`'s one reader of the content claim's shape
    if said is None:
        return ()
    ids = said.get(RECORD_CONTENT.get("addressee"))
    return tuple(ids) if ids else ()


def season_of_year(w: World, tick: Optional[int] = None) -> int:
    """v9 IN-21: which season of the year `w.tick` falls in -- read off `tick` and the declared year
    (`rosters.yaml: seasons_of_year`, `SEASONS_OF_YEAR`), so no field stores it and the answer is never
    `None`. `season_factor_draw`, when declared, holds one entry per season of that year. `tick` (default `w.tick`) asks a PAST season, as a
    reading after the run does (B21s.01)."""
    return (w.tick if tick is None else tick) % len(SEASONS_OF_YEAR)


def season_term(w: World, term: str, tick: Optional[int] = None):
    """B12b.01 / CP-T10-03: the number `rosters.yaml: season_terms` gives `term` (`yield`, `want`, `illness` or `hardship`) for the season of the
    year `w.tick` (or `tick`, a past season) falls in. THE ONE READ of the row, so a reader names the term and never the season (`season_factor_of`, `_larder_parts`)."""
    return SEASON_TERMS[SEASONS_OF_YEAR[season_of_year(w, tick)]][term]


def drought_on(w: World, territory: str, tick: int) -> Optional[str]:
    """THE `card.spell` EVENT THAT MAKES `territory`'s next harvest poor at `tick`: the newest fallen on it since the last harvest, at or before `tick`, or `None`. Read back
    from the log, newest first and no further than the season after that harvest; nothing is stored, and a territory no such card ever fell on is answered by the
    log's own index. `season_spell` reads it for the term and MATTER for the cause of the smaller harvest."""
    if w.last_emission_of(CARD_SPELL, territory) is None:
        return None
    last = harvest_tick(w, tick - 1)
    first = 0 if last is None else last + 1
    for _, e in reversed(w.log.of_kinds((CARD_SPELL,))):
        if e.emitted_at < first:
            break
        if e.emitted_at <= tick and any(o.subject == territory for o in e.observed):
            return e.id
    return None


def season_spell(w: World, territory: Optional[str] = None, tick: Optional[int] = None) -> float:
    """B12b.03 (R-27): the SPELL TERM over `territory` this year, the obstacle term `season_factor_of` adds to the season's `hardship`: one keyed draw
    on `(world_seed, year, region)` picking from `season_spell_draw` (0 when that is `()`, nothing drawn). `year = tick // len(SEASONS_OF_YEAR)` (the
    year's one owner) and `region` is the territory's parent rung (`"world"` where it has none), so every territory under one region reads one
    spell for the whole year, the next year may read another, and no state is stored. A territory a drought card fell on reads the largest term instead,
    from that season to the next harvest (`drought_on`)."""
    spells = w.fixtures.get("season_spell_draw")
    if not spells:
        return 0
    if territory and drought_on(w, territory, w.tick if tick is None else tick):
        return max(spells)
    year = (w.tick if tick is None else tick) // len(SEASONS_OF_YEAR)
    region = (parent_of(w, territory) if territory else None) or "world"
    return draw_factory(w.world_seed, lambda: year)(region, "season_spell").pick(spells)


def without_material(w: World, rung_id: str, material: str) -> Optional[str]:
    """v19 MATERIALS (ED-SE-0105): WHY A WORKS AT `rung_id` CANNOT HAVE `material`, or `None` where it can. A territory with `some` or `lots` has its own; one with
    `none` gets it from a territory with `lots` that an open road reaches (`_beyond_towns`: war cuts it); a works in no town is served by any town of its territory.
    A rung in no territory of the geography file (a duchy, the realm, a hand-built world) is not asked. One line a player can read."""
    levels = geo_data.material_levels()
    here = territory_id_of(enclosing_territory(w, rung_id))
    if here not in levels or levels[here][material] != "none":
        return None
    town = settlement_at(w, rung_id)
    towns = [town] if town is not None else _towns_of(w, enclosing_territory(w, rung_id))
    reach = _beyond_towns(w)
    if any(levels.get(territory_id_of(enclosing_territory(w, t)), {}).get(material) == "lots" for s in towns for t in (reach.get(s) or ()) if w.rungs[t].kind == HUNGER_KIND):
        return None
    return f"no {material} here, and no open road to any"


def material_map(w: World, pid: str) -> Optional[str]:
    """v19 MATERIALS: what the map says where `pid` stands -- his territory's fixed wood and iron levels, and `a smithy offers arms` where a sound one stands and iron can be
    had; `None` for a man in no town or no mapped territory. WHO READS WHAT (`04` §C.11, `AX-2`): the holder of the town or of its territory is told off the reading `build`
    asks (`without_material`, open roads and war, now); anyone else only off what the map itself holds, a territory's own iron."""
    town = home_settlement(w, pid)
    land = None if town is None else enclosing_territory(w, town)
    levels = geo_data.material_levels().get(territory_id_of(land))
    if levels is None:
        return None
    words = [{"lots": f"lots of {m}", "some": f"{m} enough", "none": f"no {m} here"}[levels[m]] for m in MATERIALS]
    if any(x.kind == "smithy" and x.condition > 0 and settlement_at(w, x.rung) == town for x in w.sites.values()):
        holds = any(h is not None and h.subject == pid for h in (hold_force(w, town), hold_force(w, land)))
        if (without_material(w, town, "iron") is None) if holds else levels["iron"] != "none":
            words.append("a smithy offers arms")
    return "map: " + " · ".join(words)


def harvest_tick(w: World, tick: Optional[int] = None) -> Optional[int]:
    """THE LAST SEASON THAT BROUGHT A HARVEST IN, at or before `tick` (default `w.tick`): the newest one whose `season_terms` `yield` is above 0, which is autumn
    (ED-SE-0106). `None` where no harvest has come yet."""
    at = w.tick if tick is None else tick
    return next((t for t in range(at, max(-1, at - len(SEASONS_OF_YEAR)), -1) if season_term(w, "yield", t) > 0), None)


def season_band_of(w: World, territory: Optional[str] = None, tick: Optional[int] = None) -> Optional[str]:
    """THE WEATHER OF THIS TICK'S SEASON OVER `territory` -- `"good"`, `"ordinary"` or `"bad"` (ED-SE-0106), the key of `season_band_factors` -- or `None` with
    `season_factor_draw` at `()` (the control: nothing is drawn). THE ONE OWNER of the draw `season_factor_of` reads its factor by. The draw is keyed
    `(world_seed, tick, territory, "season_factor")`, so asking twice agrees and no ordinal moves, and it is one draw on the one ladder read as three kinds
    (`data/rosters.py::WEATHER_OF_BAND`). Refuses a swept arm that is no year. `tick` (default `w.tick`) recomputes a
    PAST season's draw from its key: nothing is recorded during the run."""
    at = w.tick if tick is None else tick
    table = w.fixtures.get("season_factor_draw")
    check_season_weather(table, w.fixtures.get("season_spell_draw"))      # a swept arm is refused where it is read (the load reads the shipped one)
    if not table:
        return None
    pool = _sigma_leverage.pool_of(w.fixtures.get("season_endurance"), 0, w.fixtures.get("pool_add"), w.fixtures.get("pool_floor"))
    draw = draw_factory(w.world_seed, lambda: at)("world" if territory is None else territory, "season_factor")
    return WEATHER_OF_BAND[degree_from_net(_sigma_leverage.roll_net_continuous(pool, rng=draw), season_term(w, "hardship", at) + season_spell(w, territory, at))]


def territory_yield_scale_of(w: World, territory: Optional[str] = None) -> float:
    """B12b.45 (CL-EVENTS commit (3)): THE SCALE A TENSION CARD PUT ON `territory`'s season factor, `Fixtures territory_yield_scale`'s row for that
    territory rung (`((rung id, scale), ...)`), and 1.0 for a territory no row names and for no territory (`None`). THE ONE READ of the fixture: the
    unscaled factor is multiplied by exactly 1.0, so the shipped `()` moves nothing."""
    return dict(w.fixtures.get("territory_yield_scale")).get(territory, 1.0)


def season_factor_of(w: World, territory: Optional[str] = None, tick: Optional[int] = None) -> float:
    """v9 IN-21 / `H-26`: the multiplier on this season's `yield` in `territory`. THE ONE OWNER of the
    term MATTER's yield step scales by.

    `season_factor` is the constant (swept 0.5 / 1 / 2). An EMPTY `season_factor_draw` is the control arm and
    returns the constant times the season's `yield` term, drawing nothing (`test_season_weather.py` holds the
    three-hash equality). NON-EMPTY, it is the switch of the DRAWN FORM (B12b.03, A-54: one draw on the
    one ladder, `degree_from_net`, never a table of multipliers):

      * the SPELL: one keyed draw on `(world_seed, year, region)` picks a term of `season_spell_draw`
        (0 when that is `()`); `year = tick // len(SEASONS_OF_YEAR)` and `region` is the territory's PARENT
        rung (`"world"` for a place in none), so every territory under one region reads one spell for a
        whole year and nothing is stored: the spell is a function of its key, save where a drought card fell (`drought_on`, the largest term);
      * the POOL is the place's endurance (`season_endurance`) and the steward's levels (0: no row names the
        site `settlement_effect` yet), made a pool by the one rule `pool_of`; the OBSTACLE is the season's
        `hardship` (`season_terms`) plus the spell; the roll is keyed `(world_seed, tick, territory, "season_factor")`;
      * the band the net clears the obstacle by chooses `season_band_factors[band]`, and the return is
        `season_factor` times it times the season's `yield` term;
      * on EVERY return path the result is multiplied by the territory's scale (`territory_yield_scale_of`, B12b.45: a Tensions card's, 1.0 where none).

    Their season draws are independent (the key holds the territory); their spell term is shared when they
    share a parent rung. `territory` is a `territory` rung's id (`enclosing_territory`'s answer); `None` is a
    place that lies in none (a Site at the realm or a duchy) and keys the draw on `"world"`. `tick` (B21s.01) defaults to `w.tick`: given, it is the
    draw of that past season, recomputed from its key (the territory's scale is today's: the fixture is not time-keyed)."""
    base = w.fixtures.get("season_factor")
    band = season_band_of(w, territory, tick)       # `None` at the control: nothing drawn, the bare constant
    scale = territory_yield_scale_of(w, territory)       # B12b.45: a Tensions card's scale, 1.0 where none names the territory
    return base * (1 if band is None else SEASON_BAND_FACTORS[band]) * season_term(w, "yield", tick) * scale


def _site_rungs(w: World) -> list:
    """Every rung some Site stands on that `w.rungs` holds, sorted: the rungs `settlements.produce` yields
    at (a rung with no Site yields nothing, and a Site's rung that is not in `w.rungs` was never iterated).
    ONE OWNER of that set, read by `produce_input` (`stores`) and `season_factors_by_rung` (`factor`), so
    the two records `ProduceInput` carries per rung cover the same rungs."""
    return sorted({s.rung for s in w.sites.values()} & w.rungs.keys())


def labour(w: World, rung_id: str, under: Optional[dict] = None, here: Optional[dict] = None) -> float:
    """THE HANDS AT A RUNG (v19 FIELDS): the free crowd heads `presence` lists at `rung_id` (the exact rung), a cohort's weight less the share of him under arms
    (`under_arms_exact`: a soldier is not a farmer while he is a soldier). Heads, not health: a hungry town brings in as much as a fed one of its size, and only
    losing people (a levy, a plague, death, flight) leaves it short. `under` and `here` (`presence_map`) are a caller's own reads, taken once over many rungs.

    ⚠ THE READ/WRITE ASYMMETRY (CLAUDE.md §0.1 pt 1): the yield reads presence and weight, so every writer of a `contain` edge and of `Person.weight` moves output."""
    under = under_arms_exact(w) if under is None else under
    there = presence(w, rung_id) if here is None else here[rung_id]
    return ltr_sum(max(0, w.persons[pid].weight - under.get(pid, 0)) for pid in there if w.persons[pid].is_cohort)


def labour_ratios(w: World) -> tuple:
    """SHORT OF HANDS (v19 FIELDS, ED-SE-0106): `((rung, ratio), ...)` for every rung a Site stands on (`_site_rungs`), the ONE state that makes a town bring in
    less. `ratio` is `min(1, hands now / heads at its founding)` (`Fixtures hands_at_founding`); under 1 the town is short of hands. A rung founded with no crowd
    (or first built on in play) reads 1 with anyone there and 0 with no one. A hand-built world names no founding and gets `()`, which reads 1 at every rung.
    `MATTER` calls it once a season and hands it to `produce_input`."""
    founded = dict(w.fixtures.get("hands_at_founding"))
    if not founded:
        return ()
    under, here = under_arms_exact(w), presence_map(w)
    out = []
    for rid in _site_rungs(w):
        need = founded.get(rid, 0)
        out.append((rid, min(1, labour(w, rid, under, here) / need) if need else int(bool(here[rid]))))
    return tuple(out)


def season_factors_by_rung(w: World) -> tuple:
    """v10 CL-EVENTS (1): THE PER-RUNG FACTOR `ProduceInput.factor` carries -- `((rung, factor), ...)`,
    sorted by rung, one entry per rung a Site stands on (`_site_rungs`), each the `season_factor_of` of
    that rung's `enclosing_territory` (`None` where it lies in none). MATTER reads it ONCE a season and
    hands it to `produce_input`; the port reads the per-rung factor from here, the same owner. Two rungs
    in one territory read one factor (the draw is keyed on the territory, so asking twice agrees); with
    `season_factor_draw` at `()` every rung reads one factor (the constant times the season's `yield`) and nothing is drawn -- and no
    containment walk is made for it either (the answer would be discarded), nor, with the draw on, more than
    one `season_factor_of` per territory. A territory scale (B12b.45) makes the answer differ by territory, so the shortcut is for `()` alone."""
    rungs = _site_rungs(w)
    if not rungs:
        return ()
    if not w.fixtures.get("season_factor_draw") and not w.fixtures.get("territory_yield_scale"):
        base = season_factor_of(w)
        return tuple((rid, base) for rid in rungs)
    by_territory: dict = {}
    out = []
    for rid in rungs:
        territory = enclosing_territory(w, rid)
        if territory not in by_territory:
            by_territory[territory] = season_factor_of(w, territory)
        out.append((rid, by_territory[territory]))
    return tuple(out)


def age_of(w: World, pid: str) -> int:
    """v9 IN-34: how many seasons old `pid` is -- `w.tick - Person.born`. READ OFF THE CLOCK, never
    stored (IN-21's `season_of_year` precedent), so no write is needed for anyone to age. This and
    `body_hazard` are the only readers of `Person.born` (ID-13)."""
    return w.tick - w.persons[pid].born


def settlement_at(w: World, rung_id: Optional[str]) -> Optional[str]:
    """The settlement at or above a rung, `None` for a place in none and for no place."""
    return next((r for r in ancestry(w, rung_id) if r in w.rungs and w.rungs[r].kind == HUNGER_KIND), None) if rung_id is not None else None


def home_settlement(w: World, pid: str) -> Optional[str]:
    """R04.c2d B37.02: THE SETTLEMENT `pid` STANDS IN -- the first rung of kind `HUNGER_KIND` on the walk up from his own live `contain` rung, or `None` when he has none."""
    return settlement_at(w, containing_rung_of(w.persons[pid]))


def body_hazard(w: World, pid: str, draw: Optional[dict] = None) -> float:
    """v9 IN-34 FORCE-BODIES, R04.c2d B37.02 (`HAP_A` edit 2): THE CHANCE A SPELL STRIKES `pid` THIS SEASON. The one owner of the term MATTER's bodies pass draws
    against; a Query over `Person.born` (ID-13: a hazard is a reader over a field, never a stored value).

        min(1, illness_rate x season_term x want_term  +  age_step x max(0, age_of - age_onset))

    `season_term` is `season_term(w, 'illness')`, the one read of `rosters.yaml: season_terms`. `want_term` is `Fixtures.spell_want_factor[band]` for `hunger` of the
    settlement he stands in (the rung of kind `HUNGER_KIND` in the ancestry of his own `contain` rung, `containing_rung_of`: where he is, not `residence_of`, where he lives); a band the factor omits, and `{}`, are 1 (the control), and a
    person with no such settlement reads 1. Sickness follows dearth in the town though a named person does not eat from the larder (ED-IN-0255 stands). Below `age_onset`
    age adds nothing. Both rates at 0 return 0 and MATTER takes no draw. A rate outside [0, 1] raises (`telling_privacy`'s rule, `H-190`): a NaN or a negative chance
    must refuse, not answer.

    ⚠ A COHORT HAS NO HAZARD, AND THAT IS THE RECORDED POPULATION BOUND, NOT A SPECIAL CASE. A cohort is a population (S9, `Person.is_cohort`; `ED-IN-0255`), and what
    bounds a population is E-1's answer as recorded -- matter plus hearth capacity (`ED-SE-0051`, RR-2) -- not one person's old age. It is `SE-01`'s split from the
    other side: only a cohort goes hungry, only an individual ages."""
    age_step = float(w.fixtures.get("age_step"))
    illness = float(w.fixtures.get("illness_rate"))
    for name, rate in (("age_step", age_step), ("illness_rate", illness)):
        if not 0 <= rate <= 1:        # `not ... <=`, so a NaN is refused too
            raise ValueError(f"{name} {rate} is not a chance in [0, 1] (H-208)")
    p = w.persons[pid]
    if p.is_cohort or (age_step == 0 and illness == 0):
        return 0.0
    want = w.fixtures.get("spell_want_factor")
    if any(not (isinstance(v, (int, float)) and 0 <= v < float("inf")) for v in (want or {}).values()):     # `not ... <=`: a NaN or negative factor is refused, not read as 1
        raise ValueError(f"spell_want_factor {want!r} holds a value that is not a finite non-negative number (H-1244)")
    want_term = 1
    if illness and want:
        settlement = home_settlement(w, pid)
        if settlement is not None:
            want_term = want.get(hunger(w, settlement, draw)[0], 1)      # `draw`: the barrier's one `subsistence_draw`, so the larder is not re-walked per person
    age = _seasons_past_onset(w, pid)
    return min(1.0, illness * season_term(w, "illness") * want_term + age_step * age)


def _seasons_past_onset(w: World, pid: str) -> int:
    """`pid`'s age less `age_onset`, in seasons, 0 below it: the one reading the hazard's age arm, a spell's recorded terms and its obstacle step share."""
    return max(0, age_of(w, pid) - w.fixtures.get("age_onset"))


def spell_input(w: World, pids, endurance_of) -> SpellInput:
    """R04.c2d B37.04: WHO A SPELL STRUCK AND THEIR ODDS -- one `(pid, pool, obstacle, draw_key)` per person of `pids`, in the order given. `(pool, obstacle)` are
    `mortal_terms(w, pid, "spell", endurance_of(person))`'s (the caller's `party_end`, handed in because this module may not import `seam`); the key is the
    keyed draw `(world_seed, tick, pid, "spell")` through the one owner (A-30). A read, storing nothing."""
    keyed = draw_factory(w.world_seed, lambda: w.tick)
    return SpellInput(tuple((pid, *mortal_terms(w, pid, "spell", endurance_of(w.persons[pid])), keyed(pid, "spell").key) for pid in pids))


def spell_terms(w: World, pid: str, draw: Optional[dict] = None) -> tuple:
    """R04.c2d B37.04: WHAT A SPELL READ OF `pid`, as `Observation`s for the `body.changed` it writes -- `spell:season` the season of the year, `spell:want` the
    `hunger` band of his home settlement (`none` where he has none), `spell:age` his seasons past `age_onset` -- so the cause is on the record, not in a comment."""
    settlement = home_settlement(w, pid)
    return (Observation(pid, f"{SPELL_STEM}:season", SEASONS_OF_YEAR[season_of_year(w)]),
            Observation(pid, f"{SPELL_STEM}:want", hunger(w, settlement, draw)[0] if settlement is not None else "none"),
            Observation(pid, f"{SPELL_STEM}:age", _seasons_past_onset(w, pid)))


def mortal_terms(w: World, pid: str, cause: str, endurance: float) -> tuple:
    """B15.06 (`HAP_A` edit 3): `(pool, obstacle)` OF THE DRAW THAT DECIDES WHETHER A FELLED OR STRICKEN BODY DIES --
    the one owner of how hard a body is to kill, so a wound and an illness are one ladder for one quantity.

    `pool` is the one pool rule on the untrained default (A-6): `sigma_leverage.pool_of(pool_default, 0, pool_add,
    pool_floor)` (no addends: the rolled addends are the caller's). `obstacle` is `Fixtures.mortal_wound_ob[cause]`, and for `spell` that plus one step per `spell_age_every` seasons
    past `age_onset` of `pid`'s age (B37.03). A `cause` outside `rosters.yaml: mortal_causes` is refused by `data/rosters.py::require_mortal_cause`.

    ⚠ `endurance` IS AN OPERAND OF NEITHER NUMBER. It is the caller's `party_end(person, fixtures)` -- the governing attribute
    the caller turns into a level (A-7) and adds where it rolls -- computed there because this module may import neither
    `party_end` nor `body_band_penalty` (nothing here imports `seam` or `decision`). It stays in the signature so the fight's
    caller (B15.07) and the spell's (B37) pass one shape [ASSUMPTION: the endurance argument is the governing attribute's
    operand -- basis: PHY_A "Standing (R4 7b.0 (4))": "the governing attribute as levels (A-7)"]. `pid` is likewise the
    caller's: the untrained default reads no one's body. Called by `seam/wrappers/combat.py::_mortal_operands` (B15.07)."""
    require_mortal_cause(cause)
    fx = w.fixtures
    pool = _sigma_leverage.pool_of(fx.get("pool_default"), 0, fx.get("pool_add"), fx.get("pool_floor"))
    if cause == "spell":      # R04.c2d B37.03 (`HAP_A` edit 3): one step of obstacle per `spell_age_every` seasons past `age_onset`
        return pool, fx.get("mortal_wound_ob")["spell"] + _seasons_past_onset(w, pid) // fx.get("spell_age_every")
    return pool, fx.get("mortal_wound_ob")[cause]


def subsistence_draw(w: World) -> dict:
    """THE LARDER DRAW, AS A RECORD: `{person id: (home rung, {kind: (want, take, source)})}` -- what
    every housed eater asks of the larder ladder this season, what the ladder gives them, and from
    which rung. Read-only; it writes nothing. Plan position `19d`.

    ⚠ ONE OWNER OF *what an eater wants, and what the walk gives them*: `demanded`/`delivered` below
    need the same arithmetic as MATTER's larder pass, and with two copies MATTER could feed a person
    whom the Queries report as hungry (§8). MATTER calls `settlements.subsist` (`subsist_input`), which
    runs the same `larder_draw`; this projection serves tests and bare-world callers, and the two Queries
    sum it over a subtree. So the Queries cannot disagree with the draw that actually runs.

    ⚠⚠ ONLY A COHORT EATS (plan position `24f`, `ED-IN-0255`, Jordan 2026-09-18: *"NPC synecdoches
    that just represent the overall population affected ... i don't think having lords and guild
    members etc worry about subsistence is worthwhile"*; *"it's a territorial issue"*). A person at
    `weight == 1` -- a named individual, the office-holder the ruling names -- is NOT IN THE RECORD:
    he wants nothing, draws nothing, is never short, and so MATTER never falls his body for dearth.
    The test is `Person.is_cohort`, S9's own sentence, owned once on the carrier. It is HERE, in the
    one owner, and not at MATTER's loop, so `demanded`/`delivered` and the body write cannot
    disagree about who eats (§8). WHO EATS INSTEAD is `cohorts.yaml`: authored `weight > 1` rows,
    one per populated rung, seated by `boot/realm.py::build_realm` at world-gen
    (`ED-WR-0011` option A -- nothing mints one at run time). `Person.weight` defaults to 1, so a
    world no builder seated a cohort in has an empty record. A world with no authored cohort -- the corpus's `build_at`, `tiny_world`,
    `headless`, the spine -- therefore has no eater, and `H-171` says so.
    REJECTED, each for a reason: exempting by OFFICE (a seat is not what the ruling measures -- a
    guild member holds none, and an unseated lord is still a lord); exempting at MATTER only (the
    Queries would then report a hunger the draw no longer feeds); keeping the individual in the
    record at `want = 0` (a row that can never be short is noise every reader must skip).

    ⚠ THE ARITHMETIC IS THE `settlements` MODULE'S (v9 IN-07 E1, A-25): `settlements.larder_draw`
    (`modules/settlements/larder.py`, `entry: query`) owns the cohort exemption, the walk up the
    ladder over the running view, and `take = min(want, held)`; its docstring keeps every clause's
    reason. This is the host half: `larder_input` projects `World` into the typed record, the entry
    computes, and this turns the `DrawRecord` back into the dict shape its callers read, row order
    and kind order kept (both reach `Rung.stores`' insertion order, which the content hash no longer
    reads: GO-07 folds a mapping sorted by its encoded keys).

    ⚠ IT DOES NOT `TRACE`, on `ancestry`'s rule: a helper extracted to remove duplication must be
    INVISIBLE to its callers. The `home_of` call inside it traces. The walk traces no per-eater
    `nearest_store` rows (IN-07 E1's assumption A4: no committed artifact carries one, and
    `test_w15_report_py_reproduces_every_committed_artifact_byte_for_byte` is the control), and the
    `demanded`, `delivered` and `descendants` rows per drained rung are `settlements.subsist`'s,
    untraced."""
    return _draw_dict(_entry(LARDER_DRAW)(larder_input(w)))


def cohort_ration(w: World, pid: str) -> tuple:
    """`(asked, taken)`: THE UNITS THE COHORT `pid` WANTS OF THE LARDER AND THE UNITS THE LADDER GIVES IT, summed over the kinds of its row in
    `subsistence_draw` (B12b.42, `16_PESSIMIST_SE_A` edit 4). The cohort's UNFED GAP is `asked - taken`, and `tend`'s `fed` conjunct admits it
    where that is 0 (`taken >= asked`: `take <= want`, so the two say one thing). A person who is no eater (`weight == 1`, not in the draw's record) asks nothing
    and takes nothing, so his gap is none: the cell never refuses an individual for a hunger he does not have. Read-only, from the present world; the
    draw's own arithmetic, so the Query cannot disagree with what MATTER feeds (`subsistence_draw`'s one-owner reason)."""
    row = subsistence_draw(w).get(pid)
    cells = row[1].values() if row is not None else ()
    return sum(want for want, _take, _src in cells), sum(take for _want, take, _src in cells)


#: v9 IN-07 E1: the module entries this file calls, `(role, entry kind)`. THE HOST'S HALF OF *"two
#: owners say which module is called"*: the composition row says WHICH module provides a role, and
#: this says the host NEEDS it. `manifest/registrar.py::require_entries` refuses at driver
#: construction a role here that `MODULE_ENTRIES` does not hold, or holds under another kind -- the
#: refusal a deleted or stripped `query` row would otherwise never meet in a fresh process, since no
#: role roster names these rows (`proposals/2026-10-07-unplugged-systems-replug.md` §4).
LARDER_DRAW = "settlements.larder_draw"
DRAWN_UNDER = "settlements.drawn_under"
#: v9 IN-07 E4..E6: `population`/`capacity`, `ceiling`/`share` and `fortification_of`'s rules. One role
#: per pair of public names, each returning both halves (`queries/inputs.py`'s E4..E6 records).
HOUSING = "settlements.housing"
FABRIC = "settlements.fabric"
FORTIFICATION = "settlements.fortification"
#: v9 IN-52: the levy-to-field feed's query. Its caller is the field adapter
#: (`seam/wrappers/mass_battle.py::resolve`, which reads the role from here), not a wrapper in this file;
#: it is declared here so the one host need the driver checks stays one tuple.
PROVISION = "settlements.provision"


def field_ration(w: World) -> dict:
    """B12b.47 (U5d_SE §4), THE RATION A FIELD EATS: `subsistence_weight` cut to the kinds the `field_ration_kinds` fixture lists, so a
    kind bounds a field only if the fixture lists it AND `subsistence_weight` weights it. The one reader: `provision_input` (the bound
    and the debit) and the driver's `field_provisioning` refusal read it, so neither can name a kind the other does not."""
    listed = set(w.fixtures.get("field_ration_kinds"))
    return {k: r for k, r in w.fixtures.get("subsistence_weight").items() if k in listed}


#: ED-IN-0306 phase 2: the army record's command entry, called by the four army verbs (`loop/effects_army.py`).
ARMY = "mass_battle.army"
#: ED-IN-0306 phase 3: the army record -> the order of battle one field fights with, called by the field adapter.
ARMY_ORDER = "mass_battle.army_order"
#: ED-IN-0306 phase 5b: what a player may ask of an army and what is wrong with it, called by the military menu.
ARMY_OPTIONS = "mass_battle.army_options"
#: ED-IN-0306 phase 5c: the commands that raise and organise an army for a faction nobody plays.
ARMY_PRESET = "mass_battle.army_preset"
#: B22.14: how many weight units of each cohort stand under arms, the army module's own count of its Records, called by `under_arms_exact`.
UNDER_ARMS = "mass_battle.under_arms"
#: B12b.02 (CP-T10-01): terrain at a point, the one owner (`modules/mass_battle/terrain.py::terrain_type_at`), called by `route`.
TERRAIN_TYPE_AT = geo_data.TERRAIN_TYPE_AT       # B12b.04: defined with its reader, `data/geography.py::route_over`
QUERY_ENTRIES = ((LARDER_DRAW, "query"), (DRAWN_UNDER, "query"), (HOUSING, "query"),
                 (FABRIC, "query"), (FORTIFICATION, "query"), (PROVISION, "query"), (ARMY, "query"),
                 (ARMY_ORDER, "query"), (ARMY_OPTIONS, "query"), (ARMY_PRESET, "query"), (TERRAIN_TYPE_AT, "query"), (UNDER_ARMS, "query"))


def _entry(role: str):
    """A module entry by role string, through `composition.require` (cached per process). Not
    `MODULE_ENTRIES`: `subsistence_draw`, `demanded`, `delivered` and `capacity` have driverless callers
    (`boot/realm.py`: `capacity` at world-gen; tests on a bare world), and the table fills only
    at driver construction."""
    return composition.require(role)


def larder_input(w: World) -> LarderInput:
    """THE PROJECTION `settlements.larder_draw` reads: the weights, every housed person, each home's
    ladder and the stores on it. Read-only.

      * `eaters` are every person `home_of` houses, in sorted id order, cohort or not -- the module
        applies the exemption and the carrier supplies `is_cohort` (`Person.is_cohort`, S9).
      * a ladder is `ancestry(home)` cut at the first id that is not a rung (`ancestry` itself
        returns `[id]` for an unknown id); one per cohort eater's home.
      * `stores` is each ladder rung's `Rung.stores` in its own order (`None` read as empty).
    No weights registered projects no eaters and calls no `home_of`, so the trace is MATTER's
    `if weights:`."""
    return _larder_parts(w)[0]


def _larder_parts(w: World) -> tuple:
    """`(LarderInput, chains)`: `larder_input`'s projection and, from the same `ancestry` walks, each
    COHORT home's whole chain uncut (`SubsistInput.chains`, IN-07 E2). It calls `home_of` once and walks
    only the homes a cohort eater lives at: every eater stays in `eaters` (the module applies the
    exemption), but `larder_draw` skips a non-cohort eater and `subsist` reads `chains` and `stores` only
    for the cohort rows and the rungs they debit, so a ladder for any other home is never read."""
    weights = w.fixtures.get("subsistence_weight")
    if not weights:
        return LarderInput((), (), (), ()), ()
    homes = home_of(w)
    eaters, ladders, chains, stores, seen = [], [], [], [], set()
    # B22.16 (`standing_ration`): A HEAD EATS ONCE -- the weight units of a cohort abroad under arms eat from the treasury of the march (`loop/matter.py`), not from its larder.
    abroad = away(w) if w.fixtures.get("standing_ration") else {}
    for pid in sorted(homes):
        person = w.persons[pid]
        eaters.append(Eater(pid, homes[pid], max(0, person.weight - abroad.get(pid, (0, None))[0]), person.is_cohort))
    for home in sorted({h for pid, h in homes.items() if w.persons[pid].is_cohort}):
        chain = tuple(ancestry(w, home))
        ladder = []
        for rid in chain:
            if rid not in w.rungs:
                break
            ladder.append(rid)
            if rid not in seen:
                seen.add(rid)
                stores.append((rid, tuple((w.rungs[rid].stores or {}).items())))
        ladders.append((home, tuple(ladder)))
        chains.append((home, chain))
    # B12b.01 (CP-T10-03, E5 C29): THE SEASON'S `want` TERM IS APPLIED HERE and nowhere else, to each weight, rounded half up to a whole number, so
    # `demanded`, `hunger` and MATTER's draw (all read `_larder_parts`) cannot disagree; `larder_draw` and `subsist` are unedited.
    want = season_term(w, "want")
    scaled = tuple(sorted((kind, math.floor(weight * want + 0.5)) for kind, weight in weights.items()))
    walk = w.fixtures.get("larder_walk")
    # ED-SE-0098: under `through` a home's ladder ends at its own town, and what feeds the town from outside follows it. `first`, the control, reads the whole ancestry and nothing else.
    beyond = []
    if walk == "through":
        reach, own = _beyond_towns(w), []
        for home, ladder in ladders:
            at = next((i for i, r in enumerate(ladder) if w.rungs[r].kind == HUNGER_KIND), None)
            if at is None:                                       # a home in no town: its ancestry is all it has
                own.append((home, ladder))
                continue
            own.append((home, ladder[:at + 1]))
            lands = reach.get(ladder[at], ladder[at + 1:])         # a town the map does not hold has only the stores above it
            if lands is None:                                    # the town itself is cut off, from the stores above it too
                continue
            beyond.append((home, lands))
            for rid in beyond[-1][1]:
                if rid not in seen:
                    seen.add(rid)
                    stores.append((rid, tuple((w.rungs[rid].stores or {}).items())))
        ladders = own
    return (LarderInput(scaled, tuple(eaters), tuple(ladders), tuple(stores),
                        walk, _larder_order(w, [e.pid for e in eaters if e.is_cohort]), tuple(beyond)),
            tuple(chains))


def _beyond_towns(w: World) -> dict:
    """`{town rung: (rung, ...)}`: WHAT REACHES EACH TOWN FROM OUTSIDE BY ITSELF (ED-SE-0098): the towns the open roads of the settlement map lead to
    (`data/geography.py::settlement_neighbours`), nearest first, then the lords' stores above it and above them. `None` for a town that is itself CUT OFF; a town the map does not hold is
    absent. Nobody orders, carries or sells: a Query, and MATTER's debit is the only write. CUT OFF, by war [ASSUMPTION; Jordan to correct]: a field was fought or a siege pressed in its
    territory this season or the last, or an army of another faction marched in, holds it (`troubles`' `occupation`) and stands there: one that has marched off shuts nothing while it is on the road (v17 M.D1). Nothing passes into, out of or through such a town, and a town gets nothing from or through land
    whose holder its own is at war with, nor from a store only such factions' seats keep."""
    near, rung_of = geo_data.settlement_neighbours(), {c: r for r, c in geo_data.settlement_by_rung(geo_data.geography()).items() if r in w.rungs}
    fought = _war_territories(w, tuple(VERB_TABLE["march"].emits_at(band)[0] for band in (WON, LOST, DRAWN, INVESTED)))
    taken = {t.place for t in troubles(w) if t.kind == "occupation" and t.closed is None and mustered(w, t.place, t.sides[0])} if w.log.of_kinds((ARMY_ARRIVED_KIND,)) else set()
    shut = {c for c, r in rung_of.items() if enclosing_territory(w, r) in fought or taken.intersection(ancestry(w, r))}
    side: dict = {}
    foes: dict = {}                # faction -> the factions it is at war with; nothing is asked where nobody is at war
    keepers: dict = {}             # rung -> the factions whose seats sit there
    if any(p.mood == WAR_MOOD for p in w.propositions.values()):
        side = {c: holder_faction_of(w, r) for c, r in rung_of.items()}
        parties = sorted(faction_props(w))
        foes = {a: {b for b in parties if b != a and at_war(w, a, b)} for a in {s for s in side.values() if s is not None}}
        for oid, o in w.offices.items():
            keepers.setdefault(o.rung, set()).add(seat_faction(w, oid))
    above = {r: [x for x in ancestry(w, r)[1:] if x in w.rungs] for r in rung_of.values()}
    out: dict = {}
    for start, rung in rung_of.items():
        if start in shut:
            out[rung] = None
            continue
        against = foes.get(side.get(start), frozenset())
        found = [start]
        for here in found:         # breadth first: `found` grows as it is read
            found += [c for c in near.get(here, ()) if c in rung_of and c not in shut and c not in found and side.get(c) not in against]
        towns = [rung_of[c] for c in found]
        stores = (x for r in towns for x in above[r] if not (keepers.get(x) and keepers[x] <= against))
        out[rung] = tuple(dict.fromkeys((*towns[1:], *stores)))
    return out


#: Why a town goes hungry, `hunger_cause`'s three answers: food it cannot be reached by, a harvest that failed, or more mouths than the land in reach feeds.
HUNGER_CAUSE = "hunger_cause"          # the predicate `hunger.began` carries it under
CUT_OFF, HARVEST_FAILED, TOO_MANY_MOUTHS = "cut off by war", "the harvest failed", "more mouths than food"


def hunger_cause(w: World, rung_id: str, draw: dict, reach: Optional[dict] = None) -> Optional[str]:
    """WHY THE TOWN `rung_id` IS HUNGRY under `draw`, or `None` where it is not (ED-SE-0098: the player can see which). Each answer must cover what is missing in the land that feeds it, of a kind
    it is short of: `CUT_OFF` where the lords' stores and other towns' surplus over their own people's want that war keeps from it would (a town the map does not hold is never cut off); else
    `HARVEST_FAILED` where what the last failed harvests lost there would; else `TOO_MANY_MOUTHS`. `reach` is a caller's own `_beyond_towns`. [ASSUMPTION; Jordan to correct: the first that holds, in that order]"""
    want, got = demanded(w, rung_id, draw), delivered(w, rung_id, draw)
    short = {k for k in want if want[k] > got.get(k, 0)}
    if not short:
        return None
    reach = _beyond_towns(w) if reach is None else reach
    fed_by = {rung_id, *(reach.get(rung_id) or ())}
    cells = [row for home, row in draw.values() if settlement_at(w, home) in fed_by]
    missing = {k: sum(row[k][0] - row[k][1] for row in cells if k in row) for k in short}
    if rung_id in reach:
        kept = dict.fromkeys(short, 0)
        for r in {x for t in reach for x in ancestry(w, t) if x in w.rungs} - fed_by:
            need = demanded(w, r, draw) if r in reach else {}
            for k in short:
                kept[k] += max(0, (w.rungs[r].stores or {}).get(k, 0) - need.get(k, 0))
        if any(kept[k] >= missing[k] for k in short):
            return CUT_OFF
    at = harvest_tick(w)
    hands, scale = dict(labour_ratios(w)), w.fixtures.get("condition_scale")
    lost: dict = {}
    for s in w.sites.values():
        ground = enclosing_territory(w, s.rung) if s.rung in fed_by and at is not None else None
        if ground is None or season_band_of(w, ground, at) != "bad":
            continue
        for k, base in (SITE_YIELD.get(s.kind) or {}).items():
            if k in GROWN_KINDS:
                lost[k] = lost.get(k, 0) + base * max(0, s.condition) / scale * hands.get(s.rung, 1) * max(0.0, 1 - season_factor_of(w, ground, at))
    return HARVEST_FAILED if any(lost.get(k, 0) >= missing[k] for k in short) else TOO_MANY_MOUTHS


def _larder_order(w: World, cohort_pids: list) -> tuple:
    """B12b.39: `LarderInput.order`, the cohorts' pids in this season's DRAWN order, the order the units a short rung's shares leave over go out in.
    One keyed stream `(world_seed, tick, "larder", "remainder")` through `draw_factory` (a Query's draw advances no ordinal), a Fisher-Yates over the
    sorted pids with `Draw.below` (the one primitive: `Draw` has no `sample`), so asking twice in a season agrees and the next season may draw another."""
    order, d = sorted(cohort_pids), draw_factory(w.world_seed, lambda: w.tick)("larder", "remainder")
    for i in range(len(order) - 1, 0, -1):
        j = d.below(i + 1)
        order[i], order[j] = order[j], order[i]
    return tuple(order)


def subsist_input(w: World) -> SubsistInput:
    """THE PROJECTION `settlements.subsist` reads (v9 IN-07 E2): the larder projection, each home's
    chain, the `body_step` fixture and every eater's `Person.body`. Read-only; it writes nothing and
    traces what `larder_input` traces (`home_of`), so MATTER's trace is the draw's, less those rows (the
    `demanded`, `delivered` and `descendants` rows `subsistence_draw`'s A4 note names). MATTER calls the
    entry with it once a season and makes every write from the outcome. `severity` is `_hunger_severity`'s (B12a.61): `()` at the control
    `hunger_severity_draw: False` (the shipped arm is True since B12a.62), else one keyed multiple per eater short.
    `per_head` is the fixture `hunger_loss` (B12b.35): `"per_head"` divides the loss by the eater's weight, `"per_cohort"` (the control) does not; `per_head` ships since B98.31."""
    larder, chains = _larder_parts(w)
    bodies = tuple((e.pid, w.persons[e.pid].body) for e in larder.eaters)
    # B12b.40: `short_before` is the LAST barrier's record (`World._subsistence_shortfall`, which MATTER overwrites AFTER this projection, not before); `once_held` is
    # the kinds each rung's `stores` carries a key for. Together they let `subsist` report a first dearth once, at the crossing, never every season it lasts.
    short_before = tuple(sorted((pid, tuple(sorted(kinds))) for pid, kinds in w._subsistence_shortfall.items()))
    once_held = tuple(sorted((rid, tuple(sorted(k for k, _ in items))) for rid, items in larder.stores if items))
    return SubsistInput(larder, chains, w.fixtures.get("body_step"), bodies, _hunger_severity(w, larder, bodies),
                        w.fixtures.get("hunger_loss") == "per_head", short_before, once_held)


def _hunger_rows(w: World) -> tuple:
    """`(band_steps, body_pool, depth_obstacle)`, the three rows of the hunger draw (B12a.57's conversion, `H-530` to `H-532`), each refused naming
    the row when it does not stand: a body or depth row left `None`, or a `hunger_band_steps` whose keys are not exactly the ladder's band names
    (`DEGREE_LABEL`'s four), which would index a missing band or leave one dead (the draw refuses rather than reading a default)."""
    steps, pool, depth = (w.fixtures.get(name) for name in ("hunger_band_steps", "hunger_body_pool", "hunger_depth_obstacle"))
    for name, value in (("hunger_body_pool", pool), ("hunger_depth_obstacle", depth)):
        if value is None:
            raise Unspecified(f"`hunger_severity_draw` is on and the fixture `{name}` is unset", "B12a.61 / H-531, H-532",
                              needs=f"a value for `{name}`; the control is `hunger_severity_draw: False`")
    if set(steps or ()) != set(DEGREE_LABEL.values()):
        raise Unspecified(f"`hunger_severity_draw` is on and the fixture `hunger_band_steps` has keys {sorted(steps or ())}, not the ladder's "
                          f"bands {sorted(DEGREE_LABEL.values())}", "B12a.61 / H-530",
                          needs="one multiple per band name of `dice_engine.DEGREE_LABEL`; the control is `hunger_severity_draw: False`")
    return steps, pool, depth


def _hunger_severity(w: World, larder: LarderInput, bodies: tuple) -> tuple:
    """`SubsistInput.severity` (B12a.61, `16_PESSIMIST_GAME_the_world_draws` edit 3): `((pid, multiplier), ...)` for each eater short this season, in
    the record's order, `()` at the control (`hunger_severity_draw: False`: nothing is drawn). WHO IS SHORT is read by running `larder_draw` on the
    SAME `LarderInput` the projection built, `subsist`'s own first step, so the depth the draw reads and the loss `subsist` writes cannot disagree.
    Per short eater ONE keyed draw `(world_seed, tick, pid, "hunger_severity")` through `draw_factory` (a Query's draw advances no ordinal:
    `season_factor_of`'s precedent), rolled on the one sampler with the cohort's own body as the pool (`pool_of`, the shared `pool_add` and
    `pool_floor`, B12a.57 s1) against an obstacle of `hunger_depth_obstacle` times the share of its want the larder fell short (s2), graded on the one
    ladder; the band names the multiple, `hunger_band_steps[band]`."""
    if not w.fixtures.get("hunger_severity_draw"):
        return ()
    steps, pool_k, depth_k = _hunger_rows(w)
    scale, pool_add, pool_floor = (w.fixtures.get(name) for name in ("condition_scale", "pool_add", "pool_floor"))
    keyed, body, out = draw_factory(w.world_seed, lambda: w.tick), dict(bodies), []
    for row in _entry(LARDER_DRAW)(larder).rows:
        want = sum(cell[1] for cell in row.cells)
        short = sum(cell[1] - cell[2] for cell in row.cells)
        if short <= 0:
            continue
        pool = _sigma_leverage.pool_of(pool_k * body[row.pid] / scale, 0, pool_add, pool_floor)
        net = _sigma_leverage.roll_net_continuous(pool, rng=keyed(row.pid, "hunger_severity"))
        out.append((row.pid, steps[DEGREE_LABEL[degree_from_net(net, depth_k * short / want)]]))
    return tuple(out)


def produce_input(w: World, scale, factor, larder_after: tuple, labour: tuple = ()) -> ProduceInput:
    """THE PROJECTION `settlements.produce` reads (v9 IN-07 E3): the `SITE_YIELD` table, every Site
    (sorted by id) with its kind, own `rung` and `condition`, and the stores as they stand of every
    rung some Site stands on (a rung with no Site yields nothing, and a Site's rung that is not in
    `w.rungs` was never iterated) -- read by MATTER BEFORE its per-rung loop writes this season's
    debit, so the module overlays `larder_after` (`SubsistOutcome.larder_after`, E2) itself. `scale`
    and `factor` are MATTER's own reads (`condition_scale`; `season_factors_by_rung`, the per-territory
    draw of the season, v10 CL-EVENTS (1)), handed through unchanged, and so is `labour` (`labour_ratios`).
    Read-only; it writes and traces nothing."""
    return ProduceInput(
        tuple((site_kind, tuple((bases or {}).items())) for site_kind, bases in SITE_YIELD.items()),
        scale, factor,
        tuple((s.id, s.kind, s.rung, s.condition) for s in sorted(w.sites.values(), key=lambda x: x.id)),
        tuple((rid, tuple((w.rungs[rid].stores or {}).items())) for rid in _site_rungs(w)),
        larder_after, GROWN_KINDS, labour)


def _draw_dict(record: DrawRecord) -> dict:
    """`DrawRecord` -> `{pid: (home, {kind: (want, take, source)})}`, in the record's order."""
    return {r.pid: (r.home, {k: (want, take, src) for k, want, take, src, _parts in r.cells})
            for r in record.rows}


def _draw_record(draw: dict) -> DrawRecord:
    """The inverse of `_draw_dict`, for a caller holding the dict (the `draw=` argument; tests). The dict's cell names the first
    source only, so `parts` is rebuilt as `((source, take),)` (`()` where there is no source): exact under `larder_walk` `first`,
    and under `through` a cell split across rungs reads as one part -- harmless to the one reader (`drawn_under` sums `want`/`take`)."""
    return DrawRecord(tuple(DrawRow(pid, home, tuple((k, *cell, ((cell[2], cell[1]),) if cell[2] is not None else ())
                                                     for k, cell in row.items()))
                            for pid, (home, row) in draw.items()))


def under_input(w: World, rung_id: str, draw: Optional[dict], column: str) -> Under:
    """THE PROJECTION `settlements.drawn_under` reads: `rung_id`'s subtree, the draw (MATTER's own
    when given, else the one the stores as they stand would give) and the column. The subtree is
    read before the draw."""
    here = frozenset(_subtree(w, rung_id))
    record = _entry(LARDER_DRAW)(larder_input(w)) if draw is None else _draw_record(draw)
    return Under(record, here, column)


def demanded(w: World, rung_id: str, draw: Optional[dict] = None) -> dict:
    """`{kind: units}`: WHAT THE PEOPLE UNDER `rung_id` NEED FROM THE LARDER IN A SEASON. It is the
    sum of every housed eater's `want` whose home is `rung_id` or any rung beneath it -- and an
    eater is a COHORT (`subsistence_draw`), so this is the TERRITORIAL quantity `ED-IN-0255`
    asks for: the need of the population synecdoches under a rung, never a lord's. Plan position
    `19d`, the retirement plan's G3: *"two new read-only queries (`demanded`, `delivered`)"*.

    ⚠ A NEED IS A QUERY, NOT A THING A PLACE HAS. `01_AXIOMS.md` §D.10 (ratified): *"a need | a Query (for a
    settlement, `world_q.hunger`; REM-50) plus the shortfall claims a person holds about it"*, and *"every aggregate | a Query, owned by Nobody (T-a)"*. A Rung owns
    *"arrangements, not wants"* (probe `F19`'s law, S36.1), so this Query is not a demand the place
    makes. Nobody files it. It is the arithmetic of the mouths under a roof, and something happens
    about it only when a person learns of it and acts: `loop/matter.py` records the gap on the
    drained larder's own write, WITNESS deposits it as a claim, and
    `decision/options.py::_from_shortfall_claim` reads that claim into a `transfer`.

    ⚠ AN R-1 AGGREGATE OVER THE CONTAINMENT SUBTREE (`_subtree`: the rung and its descendants), and
    §22.4 clause 2 does not bar it. That clause forbids a Query that sums a per-person TALLY across
    holders, which is a monotone counter in a ledger. `want` is `Person.weight` (a cohort's head
    count, `T-l`) times a registered table, so this is `density`'s weighted HEADCOUNT and not a
    tally. It reads live `contain` edges only, through `home_of` (clause 3).

    ⚠ `draw` is a caller's own record when given, so the numbers are that record's. When it
    is omitted, it is the draw the stores AS THEY NOW STAND would give. For `demanded` the two agree
    anyway: `want` reads no store. Kinds are those `subsistence_weight` registers with a positive
    want; `delivered` returns the same keys.

    REJECTED READINGS, each for a reason:
      * THE STORES THEMSELVES (`Rung.stores` against some notion of population). A store is supply,
        not need; a rung holding nothing still has mouths under it.
      * THE EATERS WHOSE WALK *ENDS* AT `rung_id`. That set depends on which rungs hold stock, so an
        empty settlement would demand nothing: the need would vanish exactly where it is unmet."""
    TRACE.query("demanded", "resolver")
    return dict(_entry(DRAWN_UNDER)(under_input(w, rung_id, draw, "want")))


def delivered(w: World, rung_id: str, draw: Optional[dict] = None) -> dict:
    """`{kind: units}`: WHAT THE LARDER LADDER DELIVERS AGAINST `demanded(w, rung_id)`. It is the sum
    of the same eaters' `take`, from whichever larder the walk found. So
    `demanded - delivered`, per kind, is exactly the unmet subsistence of the people under the rung.
    That is the shortfall. Plan position `19d`, G3's second Query.

    ⚠ IT IS THE DRAW ITSELF, NOT A LEDGER OF WHAT ARRIVED. Given MATTER's record (`draw`), this is
    what MATTER delivered. Without it, this is what MATTER's draw would deliver from the stores as
    they now stand: the arithmetic of the next draw, read without writing. It is never stored.
    `Rung.__setattr__` refuses an aggregate field (*"L3 -- every aggregate is a function, never a
    field"*).

    REJECTED READINGS, each for a reason:
      * MATTER DELIVERED IN BY `transfer` (G3's phrase *"delivery between settlements"*, read
        literally as the `transfer.made` receipts landing on the rung). A transfer lands in STORES,
        and the draw already reads stores. Counting both measures one flow twice. A count over past
        receipts is also monotone in the log, which is §22.4 clause 3's ratchet. The act restocks
        the larder, and the larder feeds the people: r2 `04` §A.3, *"MATTER STAYS WHERE IT IS
        PRODUCED. IT MOVES ONLY BY `transfer`. EATERS DRAW UP THE CONTAINMENT LADDER, AND THE WALK
        IS THE WHOLE MECHANISM."*
      * `World._subsistence_shortfall` subtracted from `demanded`. That field was census-only until B12b.40, which
        reads it as `short_before` (the loop's input). It is also a snapshot of the last MATTER, so
        subtracting it from a LIVE demand mixes two instants. A person who moved since would count
        in one term and not the other."""
    TRACE.query("delivered", "resolver")
    return dict(_entry(DRAWN_UNDER)(under_input(w, rung_id, draw, "take")))


def presence(w: World, rung_id: str) -> list[str]:
    """S28 -- the PRESENCE INDEX the global fan-out reads."""
    TRACE.query("presence", "resolver")
    return [t.subject for t in edges_to(w, "contain", rung_id) if t.live and t.subject in w.persons]


def presence_map(w: World) -> dict:
    """`{rung: presence(w, rung)}` for every rung of `w.rungs`, from ONE scan of `w.tenures` instead of one per
    rung. Same predicate as `presence`, same order (tenure order), a
    fresh list per rung. It writes no trace row: `queries/cache.py::presence_index`, its one caller, writes the
    rows `presence` per rung wrote, so the stream is unchanged."""
    by: dict = {}
    for t in w.tenures:
        if t.kind == "contain" and t.live and t.subject in w.persons:
            by.setdefault(t.object, []).append(t.subject)
    return {r: by.get(r, []) for r in w.rungs}


def guard_weight(w: World, rung_id: str, *, besides: Optional[str] = None) -> int:
    """v9 IN-60 (RS-26) -- THE SWORN WEIGHT PRESENT AT A RUNG: the summed `Person.weight` of the persons
    `presence` lists at `rung_id` (the exact rung, never a descendant) who owe a live, sworn `oblige`
    (`sworn_to`, IN-40's walk) to a seat HELD by a person ALSO present there. Cohorts (`weight > 1`)
    are the guard forces (`cohorts.yaml: guards`, written by `boot/realm.py`'s `build_realm(guards=True)`). Its reader is
    IN-59 (b)'s `audience` limb, *an unguarded place is open*, which reads `== 0`.

    COMPUTE-ON-DEMAND, STORED NOWHERE (T-a): read off live tenures every call, so ending one swearer's
    `oblige` (or the principal leaving the rung) drops it with no other write. A seat adds no modifier
    (`04` §B.7: *"NEVER: who holds it · who serves it · a modifier of any kind"*): a duke is easier to
    reach than a king only because less sworn weight stands at his home -- data, not a table.

    ⚠ THE PRINCIPAL'S OWN PLACE [ASSUMPTION; medium; Jordan to correct; revert: any seat whose
    purview reaches the rung]: the attack gate (IN-59 (a)) puts an attacker at the victim's own place,
    so a guard counted anywhere else never stands on the path to him; and the purview reading would
    let one Crown obligee living at an inn make the inn guarded against everyone. A sworn resident
    with no principal present therefore reads 0.
      * EACH PERSON ONCE, however many present seats he is sworn to: the sum is over persons.
      * AN IMPOSED OBLIGE IS NOT AN OATH (`Tenure.imposed`), skipped exactly as `purview_reaches`'
        oblige clause skips it: a man sentenced to serve the bench does not guard it.
    WHO is counted is `guards_at`'s, the one roster; this is its sum (`besides` passed through)."""
    TRACE.query("guard_weight", "resolver")
    return sum(w.persons[p].weight for p in guards_at(w, rung_id, besides=besides))


def guards_at(w: World, rung_id: str, *, besides: Optional[str] = None) -> list[str]:
    """B37.11 (`HAP_C` edit 7) -- THE ROSTER OF WHO GUARDS A PLACE, the one owner of the person set `guard_weight`
    sums: the persons `presence` lists at `rung_id` who owe a live, sworn, not imposed `oblige` (`sworn_to`) to a
    seat held by a person also present there. Each person once. ORDER: the present seats in `w.tenures` order of
    their `hold` edges, each seat's oaths in `sworn_to`'s order (`w.tenures` order), a person at his first edge
    [ASSUMPTION; medium; Jordan to correct; revert: one `w.tenures`-order pass over every edge to any present
    seat]; the two readings agree wherever one present seat is sworn to. The first member is the guard who acts
    (edit 4). `[]` where nobody stands. It writes no trace row; `guard_weight` writes its own.
    `besides`: a person left off the roster, order kept -- the attacker an access draw is taken against (`loop/encounter.py::_access`,
    `sigma.py::access_margin`), who is no guard against himself even where he is sworn to a seat present there, and whose own seats
    are guarded by nobody against him (a man sworn only to the attacker's seat is his retainer, not his target's guard). `None`: everyone."""
    return [p for p in _guard_posts(w, rung_id, besides) if p != besides]


def guard_post(w: World, rung_id: str, pid: str, *, besides: Optional[str] = None) -> Optional[str]:
    """B37.14 (`HAP_C` edit 4): THE SEAT A GUARD STANDS FOR AT A PLACE -- the present seat at which `guards_at` first lists him
    (the walk's own order, `besides` as there), or `None` for a man who guards nothing there. The formed `capture`'s `via`: the seat he is sworn to."""
    return _guard_posts(w, rung_id, besides).get(pid)


def _guard_posts(w: World, rung_id: str, besides: Optional[str] = None) -> dict:
    """`{guard: the seat he was first listed at}`, in `guards_at`'s order (the one walk both readers share). A seat `besides` holds is
    no seat guarded against him, so it is not walked."""
    here = set(presence(w, rung_id))
    if not here:                       # nobody stands there: no seat to read, no oath to walk
        return {}
    seats = dict.fromkeys(t.object for t in edges_all(w, "hold")
                          if t.live and t.subject in here and t.subject != besides and t.object in w.offices)
    out: dict = {}
    for s in seats:
        for t in sworn_to(w, s):
            if t.sworn and t.subject in here and not held_in_place(w, t.subject):          # `Tenure.sworn`: a guard is a sworn man; a sentence is none, nor (B28.03) an obedience to the seat's writ
                out.setdefault(t.subject, s)
    return out


def issuing_seat(w: World, rid: str, verb: Optional[frozenset] = None) -> Optional[str]:
    """THE SEAT THAT ISSUED THE WRIT `rid` -- the `via` of the Act that caused the Record's CREATING
    Event (#453 §9.1 / K-52: *"read through `state/attribution.py::causing_act` on the warrant Record's
    creating Event -- that Act's `via`"*), or `None` when no Event wrote it (a hand-planted Record), no
    act caused that Event, or the act exercised no seat in `w.offices` (existence in the table; not that
    the issuer still holds it). The creating Event is the
    FIRST in the log whose changes name the Record (`loop/matter.py`'s `prior` reads the last, for a
    different question). `arrest` and the `audience` stem's writ limb both ask it, and `queries/` may not
    import `loop/`, so the one owner sits where both readers reach it. `verb` (v10 PC-10b), when given, asks only
    for a Record one of those verbs' acts minted (a collection; the writ limb passes `WRIT_MINTING_VERBS`); `None` is every
    creating act."""
    act = _creating_act(w, rid)
    if verb is not None and getattr(act, "verb", None) not in verb:
        return None
    via = getattr(act, "via", None)
    return via if via in w.offices else None


def _creating_act(w: World, rid: str):
    """THE ACT THAT CAUSED THE EVENT FIRST NAMING `rid` (`issuing_seat`'s read; the
    `audience` stem's writ limb asks the act's VERB of the same act), or `None` (a hand-planted Record, or an
    Event no act caused)."""
    made = w.first_event_naming(rid)
    return causing_act(w, made) if made is not None else None


def order_destination(w: World, rid) -> Optional[str]:
    """B21.57 (`IS-B3-FA-05`, CP-T09-08): THE PLACE AN ORDER SENDS ITS ADDRESSEE TO -- the Rung the Record `rid`'s `at` key
    names (`dispensation`'s place of discharge, `rosters.yaml: record_kinds`), or `None` for a Record that is not a
    dispensation, one naming no place, or one naming a place the world does not hold. Read-only, and the ONE reading of
    *an order whose content names a destination*: `loop/effects_migration.py::_eff_comply` relocates the man who answers it."""
    rec = w.records.get(rid) if isinstance(rid, str) else None
    content = getattr(rec, "subject_matter", None)
    if rec is None or rec.kind != "dispensation" or not isinstance(content, dict):
        return None
    dest = content.get("at")
    return dest if isinstance(dest, str) and dest in w.rungs else None


def minting_verb(w: World, rid: str) -> Optional[str]:
    """THE VERB OF THE ACT THAT MADE THE RECORD `rid` -- `_creating_act`'s, the read `issuing_seat` filters on -- or `None` (a
    hand-planted Record, or an Event no act caused). B21.18: `loop/witness.py::addressee_reads` asks it of a document, since
    `rosters.yaml: read_to_addressee` and `proclaimed` cover a kind as one verb mints it (`covenant` mints `issue`'s
    `dispensation` through `issue`'s body, and only `issue`'s is proclaimed, A-21)."""
    return getattr(_creating_act(w, rid), "verb", None)


# THE VERBS WHOSE MINT IS AN INVITATION (v10 PC-10b; H-240's carried point): `admits_audience`'s writ limb reads
# a held, addressed Record as a licence to enter only when `issue` made it. `writs_addressed` stamps every
# `RECORD_REFERENT_KINDS` member, and PC-10b's `challenge` joins that set (`accept`'s row), so without this
# narrowing a challenge addressed to a man would be read as a writ admitting him to a court. A VERB, not a kind:
# H-240 names the creating act's verb, and a `covenant`'s dispensation (`_eff_issue`'s body, another verb) is an
# instrument, not an invitation [ASSUMPTION; medium; Jordan to correct; revert: any `dispensation`-kind Record].
# B21.18 (`06_FA_decree_binds` edit 2): THE LIST IS DATA -- the verbs `rosters.yaml: proclaimed` lists (a writ made public is
# the seat's instrument, A-21), so `issue` is named once, there, and refused at import by its loader if no row mints the kind
# (`data/verbs.py::_check_record_verb_minting`). ⚠ The roster's revert (`proclaimed: {}`) empties this set too, closing the
# limb that before B21.18 opened on an `issue`-minted writ; the limb is unreached in computed play (`admits_audience`, limb 4).
WRIT_MINTING_VERBS = frozenset().union(*PROCLAIMED.values())


def record_names(w: World, rid, operand: str, value):
    """v10 PC-10b (H-240 route (1)) -- THE `names:<operand>` STEM'S ANSWER: does the Record `rid` name `value`
    under the content key its kind maps for `operand` (`rosters.yaml: record_sourced_operands`, the one map of
    what a document says, read through `data/requires.py::RECORD_SOURCED_OPERANDS`)? `True`/`False`, or
    UNKNOWN for a subject that is no Record or a kind that maps nothing for `operand` -- a question nobody can
    answer refuses, never a guessed reading (`ID-5`). An id list (the addressee shape) names each member."""
    r = w.records.get(rid) if isinstance(rid, str) else None
    if r is None:
        return UNKNOWN
    key = RECORD_SOURCED_OPERANDS.get(r.kind, {}).get(operand)
    if key is None or not isinstance(r.subject_matter, dict):
        return UNKNOWN
    said = r.subject_matter.get(key)
    return value in said if isinstance(said, (list, tuple)) else said == value


def stakes_of(w: World, rid) -> Optional[str]:
    """v10 PC-10b -- THE TERM A STANDING CHALLENGE NAMES: the `stakes` of the `challenge` Record `rid`, or `None`
    for anything else (no Record, another kind, or a challenge naming no stakes -- a computed one). Read by
    `seam/wrappers/combat.py::combat_input` into `PersonalCombatInput.terms`, CP-T03-09's one path; `None`
    falls through to the verb's `duel_terms` line (`accept: blood`, v11 CR-87), and a verb the roster does not name
    stays at the field's `'death'` default."""
    r = w.records.get(rid) if isinstance(rid, str) else None
    if r is None or r.kind != CHALLENGE_KIND or not isinstance(r.subject_matter, dict):
        return None
    return r.subject_matter.get(STAKES_KEY)


def admits_audience(w: World, actor: str, rung: str) -> bool:
    """v9 IN-59 (b) (RS-26) -- MAY `actor` ENTER `rung`? The `audience` stem's answer
    (`WorldReader.read`), asked of a `move`'s or a `migrate`'s destination. Any one of FOUR LIMBS admits,
    each a property of the mover read off live state (compute-on-demand, stored nowhere, T-a), in the
    order the code asks them:

      1. NOBODY GUARDS IT: `guard_weight(w, rung) == 0` (IN-60) -- an unguarded place is open. That is
         every rung of the realm as built, and a rung closes wherever a
         live sworn `oblige` stands with its principal, so the gate binds where guards stand, whatever
         put them there.
      2. HIS OWN SEAT: he is among `governors_of(w, rung)` -- a live `hold` on a seat whose purview
         reaches the rung (`purview_reaches`) -- a king walks into his court. ⚠ ANY HELD SEAT, NOT
         `Act.via`: `architecture/meta/04_CODE_ARCHITECTURE.md:350` says purview is asked of the seat
         EXERCISED, through `via`; `move` and `migrate` are `own`-eligible and carry no seat, and a
         `relation` reads only the actor and the rung, so "the seat he exercises" is read as every seat
         he sits in [ASSUMPTION; medium; Jordan to correct; revert: none short of a `via` on movement
         acts, which the grammar does not carry].
      3. AN OATH: a live `oblige` he owes to a seat that reaches the rung -- sworn men enter. The scan is
         over his own obliges (`sworn_to` is keyed by seat, the inverse question), and an IMPOSED oblige
         is a sentence, not an oath (`Tenure.imposed`): skipped as `guard_weight` and `purview_reaches`'
         oblige clause skip it.
      4. A WRIT: he holds a live writ addressed to him (`writs_addressed(..., held=True)`) whose issuing seat
         (`issuing_seat`, K-52) reaches the rung -- an invitation, minted by `issue`. A hand-planted
         writ has no creating Event and therefore no issuer, and opens nothing. ⚠ Any addressed
         `dispensation` counts: its content, its `at` and the issuer's continued tenure are not read
         [ASSUMPTION; medium; Jordan to correct; revert: read them]; and a writ reaches its addressee
         only by `give` (`ED-IN-0292` (1), RULED NO), so the limb is built but unreached in computed play.
         ⚠ v10 PC-10b: ONLY A RECORD `issue` MINTED (`WRIT_MINTING_VERBS`, read off the creating act): `writs_addressed`
         stamps a held `challenge` too, and a challenge is not an invitation.

    ⚠ LIMIT, STATED: no limb admits a person to the rung where he LIVES (`residence_of`). Where a live sworn
    `oblige` stands with its principal, limb 1 reads `> 0` and an unsworn, seatless, writless household member
    who steps out cannot `move` or `migrate` back. Inert while `guards` is OFF and no such oath stands at a
    principal's home (in the built realm no rung reads above 0); a fifth limb
    extends RS-26's four, which the plan carries as an assumption [ASSUMPTION; medium; Jordan to correct]."""
    TRACE.query("admits_audience", "resolver")
    if guard_weight(w, rung) == 0:
        return True
    if actor in governors_of(w, rung):
        return True
    # Limbs 3 and 4 ask `purview_reaches` of ONLY the seats the actor is sworn to / holds a writ from, not of
    # every office in the table (each call walks `w.tenures`, so the all-offices set was offices x tenures).
    # Limb 3 asks an OATH (`Tenure.sworn`): an obedience to the seat's writ (B28.03) is no oath -- the writ he holds is limb 4's.
    if any(t.sworn and t.live and t.subject == actor
           and t.object in w.offices and purview_reaches(w, w.offices[t.object], rung)
           for t in w.tenures):
        return True
    p = w.persons.get(actor)
    if p is None:
        return False
    # v10 PC-10b: NARROWED TO RECORDS `issue` MINTED (`WRIT_MINTING_VERBS`), so `challenge` joining
    # `RECORD_REFERENT_KINDS` does not widen the gate (a challenge is minted by an `own` act, and is no invitation).
    # B21.22: the HELD writs alone (`held=True`) -- entry on a writ is the paper's, not the terms'.
    for rid in writs_addressed(w, p, held=True):
        seat = issuing_seat(w, rid, WRIT_MINTING_VERBS)
        if seat is not None and purview_reaches(w, w.offices[seat], rung):
            return True
    return False


# ===========================================================================
# RESIDENCE -- plan position `19c` (MIGRATE). Where a person LIVES, as distinct from where they ARE.
# ===========================================================================

# THE `tenure_kinds` MEMBER A RESIDENCE IS, named once for its readers here and for the builders that
# mint one per person (`WORKS_KIND`'s shape). `loop/effects_migration.py::_eff_migrate` spells the literal at
# its one `Tenure(...)` construction, because `data/verbs.py::_derive_openers_from_effects` reads a
# kind off that call as a string CONSTANT. Refused at import if the roster stops carrying it: every
# residence Query would otherwise match nothing and read as a world where nobody lives anywhere.
if RESIDE_KIND not in TENURE_KINDS:
    raise Unspecified(
        f"tenure kind {RESIDE_KIND!r} is not a `tenure_kinds` member ({sorted(TENURE_KINDS)})",
        "rosters.yaml -- tenure_kinds",
        needs=f"a `{RESIDE_KIND}` member, or every residence reader retired with it",
        law="plan position `19c` -- a residence is a Tenure; a reader keyed on a kind the roster "
            "does not carry answers 'nobody lives here' for every world")


def residence_of(w: World) -> dict:
    """`{person id: the rung they LIVE in}` for every person with a live `reside` edge -- `home_of`'s
    mirror, and the reason the two are separate Queries is the whole of plan position `19c`.

    `home_of` reads `contain`: WHERE A PERSON IS (`04_CODE_ARCHITECTURE.md` §B, *"its contain edge is
    where they are"*), which `move` re-homes. This reads `reside`: WHERE THEY LIVE, which only
    `migrate` changes (`_eff_migrate`'s docstring carries the design and the rejected carriers). Every
    world builder mints a `reside` beside each person's first `contain`, so at build the two agree
    and they diverge exactly when somebody travels without settling.

    ⚠ A PERSON WITH NO LIVE `reside` IS ABSENT FROM THE MAP, NEVER DEFAULTED TO WHERE THEY STAND. A
    fallback to `contain` would make every writer of `contain` a silent writer of residence -- the
    read/write asymmetry `CLAUDE.md` §0.1 pt 1 names -- and a `move` would then re-home everyone a
    builder did not mint for. Absent means of no fixed abode (a hand-built world, today), and such a
    person counts toward no rung's `population`.

    ⚠ TWO LIVE `reside` EDGES FOR ONE PERSON RAISE, on `hold_force`'s rule: `_eff_migrate` closes the
    old edge in the same write that opens the new, so two can only come from a hand-built world, and
    a Query that picked one would answer plausibly and wrongly forever (`AX` ID-5)."""
    TRACE.query("residence_of", "resolver")
    out: dict = {}
    for t in edges_all(w, RESIDE_KIND):
        if not t.live or t.subject not in w.persons:
            continue
        if t.subject in out:
            _refuse_two_residences(t.subject, out[t.subject], t.object)
        out[t.subject] = t.object
    return out


def held_in_place(w: World, pid: Optional[str]) -> bool:
    """WOUNDS: `carriers.confined` asked by id -- can this person leave where they are? One question for custody and the sick bed."""
    p = w.persons.get(pid) if pid is not None else None
    return p is not None and confined(p, w.fixtures.get("band_floors")["body"])


def restrained(w: World, person: Optional[str], kind: str, at: Optional[str] = None) -> bool:
    """DOES `person` OWN A LIVE EDGE OF THE RESTRAINT `kind` -- a `detain` (he is in custody) or a
    `ban` (he is excluded)? v9 SC-03a (#453 §10.4 step 3, K-53): the ONE read behind every reader
    the two kinds ship with, so *is this man a prisoner* cannot mean one thing to `move` and another
    to a muster: `_eff_move`/`_eff_migrate` and `loop/sides.py` ask it of `DETAIN_KIND`,
    `_req_oblige`, `_req_succeed` and `_eff_confer` of `BAN_KIND`.

    `at` (B21.02): a RUNG, asked of `BAN_KIND` only -- with it, the answer is whether some live ban's
    seat (the edge's object) REACHES that rung (`state/gate.py::purview_reaches`, the one owner), so a
    ban bars only the seats within the banning seat's reach. Without it the answer is as it was: ANY
    live edge of the kind. A ban does not close seats already held (no reader here asks it of a hold).
    [ASSUMPTION; medium; Jordan to correct; revert: drop the argument at the four call sites]
    A `detain` is never scoped (custody holds a man everywhere: he is not free to travel to a place
    the detaining seat does not govern), so `at` with `DETAIN_KIND` is a caller defect and raises.
    A kind off `RESTRAINT_KINDS` is a caller defect -- every other kind has a reader of its own -- and
    raises rather than answer False."""
    if kind not in RESTRAINT_KINDS:
        raise InstrumentDefect(
            f"`restrained` asked of {kind!r}, not a restraint kind ({sorted(RESTRAINT_KINDS)})")
    if at is not None and kind != BAN_KIND:
        raise InstrumentDefect(f"`restrained` scoped `at` {at!r} for {kind!r}: only a ban is scoped to a purview")
    if person is None:
        return False
    if kind == BAN_KIND:
        return ban_reaches(w, person, at)
    return any(t.live for t in edges_of(w, kind, person))


def population(w: World, rung_id: str, residence: Optional[dict] = None) -> int:
    """HOW MANY LIVE UNDER `rung_id`: the summed `Person.weight` of everyone whose `residence_of` is
    the rung or any rung beneath it. RR-2's capacity bounds POPULATION (its floor is *"applied here
    to births rather than acts"*), and this is the population it bounds. Plan position `19c`.

    RESIDENTS, NOT PERSONS PRESENT: a traveller standing in a town lives elsewhere and does not fill
    it, which is what makes `migrate` -- the act that makes someone a resident -- the one a full rung
    refuses, and `move` the one it does not (`_eff_migrate`'s docstring). `weight`, not a head count,
    because *"a cohort IS a Person at weight > 1"* (`state/carriers.py`): a household of two hundred
    fills two hundred places, as it eats for two hundred at the larder (`subsistence_draw`).
    ⚠ THE INDIVIDUAL STILL COUNTS HERE, THOUGH HE DOES NOT EAT AT THE LARDER. The exemption is
    the larder's (`ED-IN-0255`: a lord does not worry about subsistence), not the roof's: a named
    person occupies a dwelling whether or not he draws on the granary, so housing and eating are two
    Queries and read `weight` two ways on purpose.

    ⚠ AN R-1 AGGREGATE AND §22.4 DOES NOT BAR IT, on `density`'s and `demanded`'s ground: a weighted
    headcount over live `reside` edges, not a per-person tally summed across holders (clause 2), and
    no ended edge is read (clause 3). Population is counted through `weight`, the one owner (A-115);
    the territorial population is carried by authored cohort PERSONS (`cohorts.yaml`, S9's one class).

    `residence` -- a precomputed `residence_of(w)`, for a caller (`_eff_migrate`) that already built
    one this same act and would otherwise pay the full-Tenure scan twice. `None` computes it here.

    ⚠ THE SUM IS THE `settlements` MODULE'S (v9 IN-07 E4, A-25): `settlements.housing`
    (`modules/settlements/housing.py`, `entry: query`); this wrapper projects the population half."""
    TRACE.query("population", "resolver")
    return _entry(HOUSING)(_housing_population_input(w, rung_id, residence)).population


def _housing_population_input(w: World, rung_id: str, residence: Optional[dict]) -> HousingInput:
    """THE POPULATION HALF of the projection `settlements.housing` reads (v9 IN-07 E4): the subtree, then every `residence_of` entry (the caller's
    precomputed map when given) with its `Person.weight`. The capacity half is `None`."""
    here = frozenset(_subtree(w, rung_id))
    residents = residence_of(w) if residence is None else residence
    return HousingInput(here, tuple((pid, home, w.persons[pid].weight)
                                    for pid, home in residents.items()),
                        dwelling_rungs=None, floor=None)


def _housing_capacity_input(w: World, rung_id: str) -> HousingInput:
    """THE CAPACITY HALF of the projection `settlements.housing` reads (v9 IN-07 E4): the subtree, then each `dwelling` Site's own rung and the
    `capacity_floor` fixture. The population half is `None`."""
    here = frozenset(_subtree(w, rung_id))
    dwellings = tuple(s.rung for s in w.sites.values() if s.kind == DWELLING_KIND)
    return HousingInput(here, residents=None, dwelling_rungs=dwellings,
                        floor=w.fixtures.get("capacity_floor")[DWELLING_KIND])


# THE `site_kinds` MEMBER `capacity` COUNTS -- Jordan's `ED-SE-0055` (2026-09-25): *"add a `dwelling`
# SITE KIND; `build_realm` mints one dwelling Site per hearth rung; `capacity(w, rung)` queries
# descendant Sites of that kind"*. Named once, `WORKS_KIND`'s shape, and refused at import if the
# roster stops carrying it: `capacity` would otherwise count nothing and every rung would read its
# floor forever.
DWELLING_KIND = "dwelling"
if DWELLING_KIND not in SITE_KINDS:
    raise Unspecified(
        f"site kind {DWELLING_KIND!r} is not a `site_kinds` member ({sorted(SITE_KINDS)})",
        "rosters.yaml -- site_kinds",
        needs=f"a `{DWELLING_KIND}` member, or `capacity` retired with it",
        law="ED-SE-0055 -- capacity counts the rung's dwelling Sites; a count keyed on a kind the "
            "roster does not carry is a dead reader wearing a query's clothes")


def capacity(w: World, rung_id: str) -> int:
    """`ED-SE-0051` / RR-2, RULED: *"a `capacity(w, rung)` QUERY over the rung's dwelling Sites,
    with a FLOOR -- never a fixture table"*. Plan position `24d-ii`; its first caller is
    `19c`'s `migrate` (a Query nobody calls is `ID-13`'s shape).

        capacity(w, rung) = max( floor[dwelling],  the dwelling Sites at `rung` and below it )

    * THE DERIVED QUANTITY IS THE SITES THEMSELVES: what one dwelling houses is not a cell (plan
      `24d-ii`) -- a per-kind *houses N* is the `hearth_capacity` fixture RR-2
      refused. So `found` + `build` (`24e`) GROW capacity by standing a dwelling, and a `migrate` into
      a rung whose `population` would pass it is REFUSED -- RR-2's *"`found` is the throttle"*, read
      as the lever that lifts the bound rather than an act the bound refuses (`24d`'s reading).
    * THE FLOOR is `rosters.yaml: capacity_floor` (`H-167`, swept), read through the fixtures so a
      sweep reaches it. A lower bound on the derived count, `W5`'s floor-of-1 shape RR-2 cites: a rung
      with no dwelling at all still houses the floor, never zero.
    * THE RUNG'S OWN SITES COUNT: `descendants` EXCLUDES its own rung (`state/containment.py`), and a
      hearth's own dwelling hangs off the hearth by `Site.rung`, so the rung is unioned in explicitly
      (`_subtree`) -- a hearth counts its dwelling, and every ancestor counts it again. That is what
      makes one more dwelling under a rung raise its capacity and every ancestor's by the same step.
    * NOTHING IS STORED: `Rung.__setattr__` refuses an aggregate field, and this is recomputed at
      every call (`AX` T-a).

    ⚠ THE COUNT AND FLOOR ARE THE `settlements` MODULE'S (v9 IN-07 E4, A-25): `settlements.housing`;
    this wrapper projects the capacity half (`_housing_capacity_input`)."""
    TRACE.query("capacity", "resolver")
    return _entry(HOUSING)(_housing_capacity_input(w, rung_id)).capacity


def has_room(w: World, person: str, dest: str, residence: Optional[dict] = None) -> bool:
    """IS THERE ROOM UNDER `dest` FOR `person` -- RR-2's throttle (plan `24d-ii`), the ONE owner (v10
    REM-29, B10-06). False only for a NEWCOMER whose weight would take `population(dest)` past
    `capacity(dest)`; a person who already lives under `dest` (settling from his hearth into its
    settlement) is in its population before and after, so the move grows nothing and nothing
    throttles it (`_eff_migrate`'s docstring argues the newcomer rule and the rejected coarser census).

    TWO READERS, ONE RULE: `WorldReader.read` answers the `room` stem with it (`migrate`'s `room`
    conjunct, so the fold refuses AT ADMISSION and the read `(dest, "room:<person>", False)` rides the
    refusal's `Event.observed` -- the person learns by failing), and `_eff_migrate`'s capacity decline
    calls it (for a caller that runs the effect without the fold's admission). `person` must be a Person (the reader answers UNKNOWN first otherwise).

    `residence` -- a precomputed `residence_of(w)`, `population`'s parameter and for its reason
    (`_eff_migrate` already built one for its own-residence decline). `None` computes it here."""
    TRACE.query("has_room", "resolver")
    residence = residence_of(w) if residence is None else residence
    home = residence.get(person)
    newcomer = home is None or dest not in ancestry(w, home)
    return not (newcomer and population(w, dest, residence) + w.persons[person].weight
                > capacity(w, dest))


# THE RUNG KIND `hunger` IS DEFINED FOR, and its bands: `rosters.yaml: hunger_bands` is the one owner, most
# severe first: `starving` is `unmet > 0`. `fed` and `empty` are read BY NAME, not by position (B12b.37).
# Refused at import if the roster stops carrying the kind (`witness.SEAT_CHANNEL`'s shape).
HUNGER_KIND = "settlement"
HUNGER_FED, HUNGER_EMPTY = "fed", "empty"
for _band in (HUNGER_FED, HUNGER_EMPTY):
    require_member(_band, HUNGER_BANDS, f"hunger band {_band!r} is not a `HUNGER_BANDS` member", "rosters.yaml -- hunger_bands",
                   law="`hunger` names `fed` and `empty` by name; a roster without either cannot read a settlement's band")
HUNGER_STARVING = HUNGER_BANDS[0]
require_member(HUNGER_KIND, RUNG_KINDS,
               f"rung kind {HUNGER_KIND!r} is not a `RUNG_KINDS` member",
               "rosters.yaml -- rung_kinds",
               law="`hunger` is defined for the settlement rung only; a kind the roster does not carry is a "
                   "dead reader wearing a query's clothes (ID-13)")


def _cohort_resides_under(w: World, rung_id: str) -> bool:
    """Does any cohort have a live `reside` at `rung_id` or a rung beneath it? `hunger`'s `empty` test (B12b.37)."""
    here = _subtree(w, rung_id)
    return any(w.persons[pid].is_cohort and home in here for pid, home in residence_of(w).items())


def hunger(w: World, rung_id: str, draw: Optional[dict] = None) -> tuple:
    """`(band, cover, unmet)`: HOW WELL FED THE PEOPLE UNDER A SETTLEMENT ARE. S is `rung_id`, which must be a
    `settlement` rung (`HUNGER_KIND`); any other id or kind RAISES `InstrumentDefect` (`restrained`'s
    precedent). Plan REM-50, as repaired by AM-A-04.

        D = Σ_k demanded(w, S, draw)[k]       what the cohorts under S need of the larder this season
        G = Σ_k delivered(w, S, draw)[k]      what the draw gives them (the next draw, when `draw` is None)
        A = Σ stores of S and every rung beneath it (`_subtree`), of the kinds `demanded` names
            (coin and arms are stored and not eaten, `rosters.yaml: subsistence_weight`)

      * `unmet` = D − G, in UNITS: what the draw leaves unfed under S. It is NOT `census`'s `eaters_short`,
        which COUNTS the persons short in the LAST MATTER's record (`World._subsistence_shortfall`);
        `census` reads the NEXT draw (taken once for all its settlements), so at build `eaters_short` is 0
        while every populated settlement reads `starving`.
      * `cover` = A / D, an exact `fractions.Fraction`: SEASONS OF FOOD ON HAND (a ratio, unrelated to the
        `cover` Record kind of `conceal`; likewise the band `lean` is not `person_q`'s pursuit `lean`);
        `Fraction(0)` when D = 0. A `Fraction` and not `density`'s
        `(A, D)` pair, because the pair cannot say "0" for D = 0; no float.
      * `band`: `"starving"` if `unmet > 0`; `"empty"` when D = 0 and NO cohort resides under S (`residence_of`: no one lives
        there to be fed); else `"fed"`. A TOWN IS FED OR IT IS NOT (ED-SE-0097): how thin its own stock is names no band, because
        it eats what reaches it (`_beyond_towns`), not only what it holds.

    ⚠ A DERIVED QUERY, OWNED BY NOBODY (T-a): it writes no World store and appends no Event, and reuses
    `demanded` and `delivered`, so the band cannot disagree with the draw that runs (§8). THE LOOP READS IT
    THROUGH `body_hazard` and `spell_terms` (R04.c2d B37.02, one call per person, each with its own `subsistence_draw`) and, once a season per settlement, `loop/matter.py::_hardship_crossings` (v17 HARDSHIP/1) and its growth block (FEED/1). ID-13 (a Query nobody calls) WAS WAIVED: REM-51, its first game caller, is CUT (AM-A-03), so its
    other reader is `harness/populated.py::census` until CP-T10-05's `illness_by_hunger` lands (CP-T10-03 reads
    its `cover` in a falsifier; CP-T08-06's `unrest` shares this band method, AM-E-17, and does not call it),
    and `tests/test_hunger.py` is what catches a wrong band. The band names are `rosters.yaml: hunger_bands`.

    ⚠ TWO LIMITS OF `cover`, which no band reads:
      * A COUNTS STORES THE EATERS NEVER DRAW. Eaters draw at S and ABOVE (the walk is `ancestry(home)`,
        upward from a cohort's home to the first id that is not a rung, taking from the first rung that holds
        any: `_larder_parts`, `larder_input`), while hearths and communities sit BENEATH S (in the default
        `boot/realm.py::build_realm`, `guards=False`, every cohort is homed AT a settlement; `guards=True` posts guard
        cohorts where their principals stand), and A sums `_subtree`. So a store under S on no cohort's
        ladder is counted though never drawn, and one ABOVE S, which a draw does reach, is not counted.
        `unmet` (the draw itself) is exact; `cover` inherits the mismatch.
      * A and D sum UNLIKE kinds, as the plan's `Σ_k` does, while the draw substitutes none
        (`settlements.larder_draw` walks kind by kind). A surplus of one eaten kind can lift `cover` over a
        floor another kind sits under: grain 20 and salt 1000 against a want of grain 20 and salt 10 read
        `fed` at cover 34; `unmet` is per kind, so it never hides `starving`.
    A settlement with no cohort residing under it reads `empty`, not `fed` (B12b.37); D = 0 with a cohort residing there still reads `fed`. (`demanded` walks `contain`,
    the band's `empty` test walks `reside`: a cohort standing in a town it does not live in feeds there and does not populate it.)"""
    TRACE.query("hunger", "resolver")
    rung = w.rungs.get(rung_id)
    if rung is None or rung.kind != HUNGER_KIND:
        raise InstrumentDefect(
            f"`hunger` asked of {rung_id!r}, " + ("not a rung" if rung is None else
            f"a {rung.kind!r} rung, not a {HUNGER_KIND!r} (defined for that kind only)"))
    if draw is None:        # one walk of the ladder, not one in `demanded` and another in `delivered`
        draw = subsistence_draw(w)
    need = demanded(w, rung_id, draw)
    D, G = sum(need.values()), sum(delivered(w, rung_id, draw).values())
    A = sum(v for rid in _subtree(w, rung_id) if rid in w.rungs
            for kind, v in (w.rungs[rid].stores or {}).items() if kind in need)
    unmet = D - G
    if unmet > 0:
        band = HUNGER_STARVING
    elif D == 0 and not _cohort_resides_under(w, rung_id):
        band = HUNGER_EMPTY
    else:
        band = HUNGER_FED
    return band, (Fraction(A, D) if D else Fraction(0)), unmet


def failed_harvest_at(w: World, rung_id: str) -> bool:
    """DTH-1 (v17, K02): HAS THE HARVEST FAILED HERE WITH TOO LITTLE PUT BY? True where the weather of the last harvest over the settlement's territory was
    bad (`season_band_of` at `harvest_tick`, what MATTER's yield was scaled by) and, for some grown kind its people eat (`demanded`, `rosters.yaml:
    grown_kinds`), the stores at and beneath it hold fewer than `Fixtures dearth_store_seasons` seasons of that need. Exactly that many seasons is enough, and a place with nobody to feed has
    none. Any rung that is not a settlement raises, `hunger`'s rule.

    GROWN KINDS ONLY, KIND BY KIND, unlike `hunger`'s pooled `cover`: the draw substitutes none, so a town out of grain is short however much salt
    it holds; and a failed season scales no other kind, so salt it lacks is not the harvest's doing. [ASSUMPTION; Jordan to correct] The harvest
    is the territory's: a town with no field of its own still counts.

    Read it inside a season, after MATTER: it asks the newest harvest season at or before this tick, so between seasons (the tick already advanced
    into a harvest season) it reads the harvest not yet taken. A Query: it writes nothing, and it is not the realm-wide `dearth` of `rosters.yaml: era_conditions`. No caller yet: OCC-1's `dearth`
    occasion row is its reader. LIMIT, `hunger`'s: a treasury ABOVE the settlement, which a draw can reach, is not counted."""
    rung = w.rungs.get(rung_id)
    if rung is None or rung.kind != HUNGER_KIND:
        raise InstrumentDefect(f"`failed_harvest_at` asked of {rung_id!r}, which is not a {HUNGER_KIND!r} rung")
    at = harvest_tick(w)
    if at is None or season_band_of(w, enclosing_territory(w, rung_id), at) != "bad":
        return False
    stores = [w.rungs[rid].stores or {} for rid in _subtree(w, rung_id) if rid in w.rungs]
    seasons = w.fixtures.get("dearth_store_seasons")
    return any(sum(held.get(kind, 0) for held in stores) < seasons * need for kind, need in demanded(w, rung_id).items() if kind in GROWN_KINDS)


def price_of(w: World, rung_id: str, kind: str, draw: Optional[dict] = None) -> int:
    """WHAT A PLACE ASKS OF ONE KIND, as a whole number in the unit `price_base` is stated in: `price_base[kind] x (need + 1) // (stock + 1)` (B12c.16, CP-T08-05 items 1-2 as AM-E-16
    repairs it [ASSUMPTION; medium; Jordan to correct; revert: equal `price_base` and `price_horizon` 0, then the Query]). HIGHER WHERE IT HAS LITTLE AND NEEDS MUCH. A price is a ratio
    between two kinds and only the ratio is read (`effects_economy._eff_exchange`), so the unit cancels; STORED NOWHERE (EC M10's shape), read when asked.

        need  = demanded(w, rung_id, draw)[kind] x Fixtures.price_horizon     the seasons of the people's want the place counts as need (0: the term is `1`)
        stock = the stores of `kind` at `rung_id` and every rung beneath it (`_subtree`), the sum `hunger` reads as A, restricted to the one kind
        base  = `rosters.yaml: price_base` (`bases:`), one value per matter kind

    ONE OWNER OF THE READS, NO SECOND RATIO: `demanded` and `Rung.stores` over the `_subtree` are what `hunger` reads (REM-50), and `draw` is the same optional record `hunger` takes, so a caller
    with one pays for one walk. Integer floor division: a price is 0 only where the stock outweighs `base x (need + 1)`, and a caller dividing by it reads that (`_eff_exchange` refuses).
    A ZERO STOCK IS NOT A DIVISION BY ZERO: `stock + 1`.

    ⚠ AT `price_horizon` 0 THE NEED TERM IS 1 BUT THE STOCK TERM STANDS: two kinds are equally priced at a place only where it holds equal stocks of them. `exchange_terms` is par when scaled by
    1000; this Query is what par is made of. A kind `price_base` names no row for, or a rung the World does not hold, RAISES (`hunger`'s refusal), never reads 0."""
    TRACE.query("price_of", "resolver")
    if rung_id not in w.rungs:
        raise InstrumentDefect(f"`price_of` asked of {rung_id!r}, which is not a rung")
    bases = roster_map("price_base", "bases")
    if kind not in bases:
        raise Unspecified(f"`price_of` asked of {kind!r}, which `rosters.yaml: price_base` names no base for", "rosters.yaml: price_base",
                          needs="a `bases:` row for the matter kind")
    horizon = w.fixtures.get("price_horizon")
    if isinstance(horizon, bool) or not isinstance(horizon, int) or horizon < 0:
        raise Forbidden(f"fixture price_horizon is {horizon!r}", "B12c.16", needs="a whole, non-negative number of seasons (H-558's sweep is 0 / 1 / 2)",
                        law="a need counted in fractions or in negative seasons would price a place below its base where it is hungry")
    need = demanded(w, rung_id, draw).get(kind, 0) * horizon if horizon else 0
    stock = sum((w.rungs[rid].stores or {}).get(kind, 0) for rid in _subtree(w, rung_id) if rid in w.rungs)
    return bases[kind] * (need + 1) // (stock + 1)


# ===========================================================================
# §14.2 -- THE POLITY QUERIES. "A faction IS a Proposition plus its `commit` edges."
#
# §22's `Nobody` row assigns FACTION, LEADERS, PRESENCE, DENSITY and FOOTPRINT to nobody, as
# Queries stored nowhere, and §17 names each in the resolver-side list. They are written here
# rather than in a new module because `04 §A.2` types `queries/` as
# `world_q · person_q · cache` -- a `polity_q.py` for THESE functions would be a fourth member and
# a conformance defect, and these are world-first reads like every other function in this file.
#
# ⚠ `faction_q.py` IS NOT A COUNTEREXAMPLE TO THIS RULE; IT IS A DIFFERENT CASE, DISTINGUISHED AT
# ITS OWN SITE. This paragraph's "no fourth module" holds for functions §A.2 does not name outside
# this file -- exactly the case for `members`/`leaders`/`footprint` below, and for `WorldReader`.
# `faction_q.resolve` is named by its OWN dotted path in §B.6.1 and
# §C.5.1, both ratified, neither touched by this docstring's reasoning; see `faction_q.py`'s and
# `queries/__init__.py`'s own docstrings for why that is a genuinely different ambiguity, named
# rather than resolved the same way.
#
# ⚠ THE SEMANTICS ARE NOT TRANSCRIBED, BECAUSE §17 GIVES ONLY `name(w, ...)`. What IS transcribed
# is the definition each rests on -- §14.2 for membership, §15's cardinality table for the edge
# kinds, §22.4's three L3 clauses for what an aggregate may compose over. Where the argument list
# or the denominator is this module's choice, the docstring says so in those words.
#
# ⚠ EVERY ONE READS LIVE EDGES ONLY. §22.4 clause 3 REFUSES any aggregate monotone in the ENDED
# edge set -- `count{commit}` over live AND ended rows is "members ever", which is a ratchet built
# out of structural edges. `t.live` is not a filter for tidiness; dropping it changes the kind of
# thing the function is.
# ===========================================================================

def members(w: World, faction: str) -> list[str]:
    """Everyone with a LIVE `commit` to this Proposition. §14.2: *"Membership is `commit`."*

    ⚠ THIS IS THE WHOLE OF MEMBERSHIP AND THERE IS NO SECOND ROUTE: holding an Office whose `body`
    resolves to a faction is not membership. A `commit` needs no office, so a faction has a laity,
    a rank-and-file and a congregation."""
    TRACE.query("members", "resolver")
    return sorted(t.subject for t in edges_to(w, "commit", faction) if t.live and t.subject in w.persons)


ADMISSION_MOOD = "OUGHT"   # the mood an admission Proposition is uttered in -- `commit`'s own cause-shape (`boot/realm.py`'s creeds)


def admission_stands(w: World, person: str, faction: str) -> bool:
    """DOES AN ADMISSION OF `person` INTO `faction` STAND? (B21.63, `16_PESSIMIST_FA_B` edit 3, R-02.) An admission is a Proposition of mood
    `OUGHT` whose `subject` is the joiner and whose `value` is the faction Proposition's id, `commit`ted to (live) by a member who may admit
    (`gate.may_admit`: the faction's head seat or a confer-granting seat of it, or any member where it has none). It is `covenant`'s shape --
    two commits make it in force -- with no new carrier: `utter` makes the Proposition, `commit` is the admitting member's yes, and releasing
    the commit withdraws it. `person` and the admitter may be one man only if he may admit himself (a head seat's holder joining his own
    faction needs no one: he is already a member)."""
    return any(q.mood == ADMISSION_MOOD and q.subject == person and q.value == faction
               and any(t.live and may_admit(w, t.subject, faction) for t in edges_to(w, "commit", q.id))
               for q in w.propositions.values())


def admitted_to(w: World, person: str, prop: str) -> bool:
    """MAY `person`'S `commit` TO `prop` STAND AS A JOINING? (B21.63, `16_PESSIMIST_FA_B` edit 3; `admitted`, the `requires` stem.) A
    membership is a unilateral sentence nowhere: it is an offer the faction answers. TRUE when
      * `prop` is no rostered faction Proposition (`FACTION_BY_PROP`) -- a cause, a creed of nobody's, any other `commit` is not a joining; or
      * `prop` is a rostered faction with no live member -- the first to join founds it (a faction nobody belongs to has nobody to answer); or
      * `person` is already a live member of it -- a re-commit is no joining; or
      * an admission stands (`admission_stands`) AND `person` belongs to no rostered faction incompatible with it
        (`data/rosters.py::factions_compatible`: two different factions are incompatible unless `rosters.yaml: factions.compatible_with`
        pairs them) -- a man leaves one faction by his own `release` before an admission into another serves.
    Leaving stays the member's own `release` (AX-1); nothing here ends an edge."""
    TRACE.query("admitted_to", "resolver")
    name = FACTION_BY_PROP.get(prop)
    if name is None:
        return True
    live = members(w, prop)
    if not live or person in live:
        return True
    if not admission_stands(w, person, prop):
        return False
    return all(factions_compatible(name, FACTION_BY_PROP[other]) for other in FACTION_BY_PROP
               if other != prop and person in members(w, other))


def marching(p: Person) -> Optional[Act]:
    """v17 M.D7: the `march` whose road `p` is on, or `None`: he stands in no place until the day it is fought (`loop/encounter.py`)."""
    u = p.under_way
    return u.act if u is not None and u.act.verb == "march" and u.until != NO_END else None


def on_road(p: Person, a: Act) -> bool:
    """v17 M.D1: whether `p` is on a road, and `a` is not what set him on it: whatever else he had meant to do, he is not there to do."""
    return p.under_way is not None and p.under_way.place is None and p.under_way.act.id != a.id


def _road_of(w: World, u: Underway) -> list:
    """The towns of the road the army `u` is on, from the one it left to where it is going; of a land with towns in it, the nearest, as `army_days` reckons its road."""
    _days, a, b = min(_army_roads(w, u.origin, u.to), default=(0, u.origin, u.to))
    return list(route(w, a, b)[0]) or [settlement_at(w, a) or a, settlement_at(w, b) or b]


def _met_after(w: World, u: Underway, v: Underway) -> Optional[int]:
    """The day, counted from this season's first, on which the travellers `u` and `v`, going opposite ways along one leg, come face to face on it, or `None`. Each goes at an even pace."""
    def legs(x):
        road, begun, until = _road_of(w, x), day_from(w.fixtures, w.tick, x.begun), day_from(w.fixtures, w.tick, x.until)
        pace = Fraction(until - begun, len(road) - 1)
        return begun, {(a, b): begun + pace * i for i, (a, b) in enumerate(zip(road, road[1:]))}, pace
    (set_out, mine, pace), (they_set_out, theirs, their_pace) = legs(u), legs(v)
    for (a, b), at in mine.items():
        if (b, a) not in theirs or not pace or not their_pace:
            continue
        other = theirs[b, a]
        day = (1 + at / pace + other / their_pace) / (1 / pace + 1 / their_pace)
        if max(at, other) <= day <= min(at + pace, other + their_pace) and day > max(set_out, they_set_out):
            return math.ceil(day)
    return None


def gives_way(w: World, p: Person) -> set:
    """v18 DAYS/1: THE DAYS, counted from this season's first, ON WHICH THE ARMY `p` IS ON MEETS AN ENEMY'S COMING THE OTHER WAY AND TURNS BACK, one for each such host on its road: two armies of factions at war do not pass each other.
    The host of the faction the war was declared ON gives way: it goes home to hold the place it left, and the declarer's comes on and is fought there on the day its own road ends
    (`loop/encounter.py`), or finds nobody and enters. `effects_migration.turning_back` ends the march; `calendar.due_days` folds the day.
    [ASSUMPTION; Jordan to correct: who gives way. The smaller host would be another rule, and a battle on the open road a third.]"""
    a = marching(p)
    mine = seat_faction(w, a.via) if a is not None else None
    met: set = set()
    for on in () if mine is None else {q.under_way.act.id: q.under_way for q in w.persons.values() if marching(q) is not None and q.under_way.act.id != a.id}.values():
        theirs = seat_faction(w, on.act.via)
        war = war_between(w, mine, theirs) if theirs is not None and theirs != mine else None
        if war is not None and war.value == mine and (day := _met_after(w, p.under_way, on)) is not None:
            met.add(day)
    return met


def marches_into(w: World, target: str, by: Optional[str] = None) -> Optional[tuple]:
    """`(nth, cap)` -- THE MARCH CAP'S TWO READINGS FOR A MARCH ON `target` (B21b.01, IN-36 (a), A-103; the `march.nth` and `march.cap` stems, one owner).
    `nth` is how many marches the current `w.tick` has ADMITTED into `target`'s territory, with the one asked; `cap` is `Fixtures march_cap_per_territory`.
    A march is ADMITTED when the log holds its `march.declared` (`march`'s `Declared` kind, read off the row; RESOLVE's deferral fold emits it only past
    `_admits`), and it lies in a territory by its act's `subject`, the target the act named, which counts against `enclosing_territory` (a settlement for the
    territory that contains it, a territory for itself; a target with no territory above it is its own count). `0` or `None` is NO CAP and reads `(0, 0)`:
    nothing is counted and `0 <= 0` holds. `None` for a `target` that is no rung (the stems read UNKNOWN, `ID-5`).
    ⚠ THE LOG TAKES A DAY'S EVENTS AT THE DAY'S END (`loop/driver.py`), so two marches folded on ONE day both read `nth` 1: the cap binds across the season's days
    and not within one (H-620's STATED REACH). A march counts in the season it is DECLARED, whenever it is fought (v17 M.D7). A march on a settlement razed since is not counted (its subject is no rung)."""
    TRACE.query("marches_into", "resolver")
    if target not in w.rungs:
        return None
    cap = w.fixtures.get("march_cap_per_territory")
    if not cap:
        return (0, 0)
    if by in w.persons and marching(w.persons[by]) is not None:
        return (0, cap)                 # v17 M.D7: `by` asks it of the march he is on, admitted the day it was declared: nobody on a road declares another
    here = enclosing_territory(w, target) or target
    n = sum(1 for _a, subj in _march_acts_this_tick(w, DECLARED)
            if subj in w.rungs and (enclosing_territory(w, subj) or subj) == here)
    return (n + 1, cap)


def leaders(w: World, faction: str) -> list[str]:
    """The members who hold an Office belonging to this faction. §17 · §22's `Nobody` row.

    ⚠ IT IS THE INTERSECTION AND NOT EITHER HALF, which is the claim worth stating: an
    office-holder who has not committed is staff, not a leader, and a committed member holding no
    office is a member. Both readings were available and this one is what §14.2 leaves room for --
    the faction is the Proposition plus its commits, so leadership has to be read THROUGH
    membership rather than beside it.

    ⚠ `Office.faction` IS DERIVED AT CONSTRUCTION from `body` (`Office.__post_init__`), so this
    never re-derives it and cannot disagree with the constructor.

    ⚠⚠ TWO IDENTIFIERS NAME ONE FACTION. `members` keys on the PROPOSITION ID
    (`fac_hafenmark`) because that is what a `commit` edge points at; `Office.faction` carries the
    FACTION NAME (`Hafenmark`) because that is what `rosters.yaml: factions` holds and what
    `office_faction` validates against. So a translation is needed, and WHERE IT READS THE NAME
    FROM is the whole question.

    It reads `FACTION_BY_PROP`, which `data/rosters.py` DERIVES from the roster, so there is no
    field to guess and no mood to dispatch on: `Proposition.subject` is the LEADER'S PERSON ID for
    every faction that has a creed, and the name is in `value`. ⚠ A WRONG TRANSLATION IS
    INVISIBLE: `[]` is a plausible answer for a faction with no office-holders, so nothing
    raises, and a test asserting `leaders <= members` is satisfied by the empty
    set. `test_leaders_are_found_for_every_faction_that_holds_a_seat` asserts the non-empty case."""
    TRACE.query("leaders", "resolver")
    name = FACTION_BY_PROP.get(faction, faction)
    held = {t.object: t.subject for t in edges_all(w, "hold") if t.live}
    inside = set(members(w, faction))
    return sorted(who for oid, who in held.items()
                  if who in inside
                  and oid in w.offices and w.offices[oid].faction == name)


def footprint(w: World, faction: str) -> list[str]:
    """Every rung the faction REACHES: the rungs it holds, plus the rungs its members sit in.

    ⚠ THE UNION IS THIS MODULE'S CHOICE AND THE TWO HALVES ARE DIFFERENT CLAIMS. Holding is
    title; presence is reach. A faction with members in a city it does not hold has a footprint
    there and no claim to it, which is the distinction the strategic layer turns on, so collapsing
    to either half alone would answer a different question. §14.2 names `footprint` beside
    `presence` and `density` without defining any of the three.

    ⚠ A FACTION HOLDS A RUNG AS THE `hold` SUBJECT, WHICH §15's TABLE TYPES AS `Person -> ...`.
    §14.2's own closing note is the licence and the warning: *"A Proposition may be a `hold`
    subject and is never destroyed, so a memberless faction leaves territory held by a banner
    nobody carries."* That defect is declared there and is not repaired here. Every realm hold is
    in fact person-subject (`faction_holding`, `provinces_of`), so the hold half reads the faction's
    own subject OR a member's: the membership `faction_q.resolve` uses."""
    TRACE.query("footprint", "resolver")
    inside = set(members(w, faction))
    out = {t.object for t in w.tenures
           if t.kind == "hold" and (t.subject == faction or t.subject in inside)
           and t.live and t.object in w.rungs}
    out |= {t.object for t in w.tenures
            if t.kind == "contain" and t.live and t.subject in inside and t.object in w.rungs}
    return sorted(out)


def _subtree(w: World, rung_id: str) -> set:
    """`rung_id` plus everything under it, by containment (`descendants`): the one owner of
    `{rung_id, *descendants(w, rung_id)}`, read by `density`, `mustered` and `fortification_of`."""
    return {rung_id, *descendants(w, rung_id)}


def _present_in(w: World, here: set) -> list:
    """The subjects of every live `contain` whose object is in `here` (a `_subtree`), in `w.tenures` order: who stands in that ground. The one
    read `mustered` and `seat_people_at` filter."""
    return [t.subject for t in edges_all(w, "contain") if t.live and t.object in here]


def density(w: World, rung_id: str, faction: str) -> tuple[int, int]:
    """`(members of this faction present, persons present)` over the containment subtree.

    An R-1 aggregate: computed on demand over descendants, never received and never stored
    (§22.4 clause 1's licensed shape). It counts PEOPLE, never anything a person holds inside
    them -- clause 2 bars a Query that sums a per-person tally across holders, and a headcount is
    not one.

    ⚠ THE DENOMINATOR IS PERSONS PRESENT, NOT THE FACTION'S TOTAL MEMBERSHIP, so this reads as
    *"how much of this place is theirs"* rather than *"how much of them is in this place"*. The
    other denominator is the other question; both are one line, and the caller should say which
    it means rather than this returning a bare ratio."""
    TRACE.query("density", "resolver")
    here = _subtree(w, rung_id)
    inside = set(members(w, faction))
    present = [t.subject for t in edges_all(w, "contain")
               if t.live and t.object in here and t.subject in w.persons]
    return sum(1 for p in present if p in inside), len(present)


@kept_while_reading
def mustered(w: World, rung_id: str, faction: str) -> list[str]:
    """M4 (`ED-IN-0279` clause (a)). This faction's members present in `rung_id`'s subtree --
    settlement plus everything under it, Jordan's ruling on what "present at the target" means
    for a march (planning round 2). `density`'s own composition, one line above, minus the count:
    person containment seldom terminates AT a settlement rung in the seeded corpus -- every person's
    `contain` targets a `home` building beneath one (`boot/realm.py`) -- so a literal exact-rung
    read finds nobody home, and the subtree is the only reading that finds anyone at all. (Since v9
    IN-13 an ARRIVED army's `contain` DOES terminate at the settlement rung, `_eff_march`'s legs.)

    Who a march may draw on at its origin, and who a field battle's defending side draws from at
    its target -- both the same query, the faction and the rung simply swapped. `04 §C.5.1`'s own
    pseudocode: *"squad combat: the squad is `members ∩ present-at-rung`"*.

    B22.35 (A-23; `U5b_VERBS_military_physical_residue` §4): A MAN IN CUSTODY MUSTERS NOWHERE -- a member holding a live `detain` (`restrained`, the one read) is not counted, so a captured commander is
    on neither side of a field and an army whose holder is detained is fielded as a headcount line. One conjunct at the one owner: both sides are covered (`seat_people_at` and `standing_at` ask it too)."""
    TRACE.query("mustered", "resolver")
    here = _subtree(w, rung_id)
    inside = set(members(w, faction))
    return sorted(p for p in _present_in(w, here) if p in inside and not held_in_place(w, p))


@kept_while_reading
def seat_people_at(w: World, via: str, rid: str) -> list[str]:
    """B21.79 (CP-T09-07 (b), AM-F-13). A SEAT'S PEOPLE PRESENT AT `rid`: `mustered(rid, seat_faction(via))` -- its faction's
    members present in `rid`'s subtree -- UNION the seat's OBLIGEES present there and not in custody (`establishment_of(via)`,
    each with a live `contain` in the same subtree), the faction's own first in `mustered`'s order and the obligees after, in `w.tenures` order, none
    twice. Retainers fight; a vassal's oath yields men. An obligee need not belong to the seat's faction: the oath is the tie.
    A seat with no faction has no members to muster and still has its sworn; a seat with no obligee present reads `mustered`
    exactly. Read-only: the openers of `oblige` are untouched. Readers: `loop/sides.py::sides_of` (the army a march musters at a
    settlement) and `world_q.occupying_faction` (the presence that licenses occupying one)."""
    TRACE.query("seat_people_at", "resolver")
    faction = seat_faction(w, via)
    people = mustered(w, rid, faction) if faction else []
    sworn = [t.subject for t in sworn_to(w, via) if t.sworn and t.subject in w.persons    # `Tenure.sworn`: an IMPOSED oblige (a sentence) is no oath, nor (B28.03) an obedience to the seat's writ
             and not held_in_place(w, t.subject)]                                                  # B22.35: a man in custody musters nowhere, sworn or a member (WOUNDS: nor one near death)
    if sworn:
        present = set(_present_in(w, _subtree(w, rid)))
        people += [p for p in dict.fromkeys(sworn) if p in present and p not in people]
    return people


def _marched_in(w: World) -> dict:
    """`{person: (rung, faction)}`: WHERE A MARCH BROUGHT EACH SOLDIER, and whose march it was (the marching seat's faction: a man of another house sworn into it does not thereby make his own house an occupier), for those still to be found there (decision A1: "only soldiers who marched in occupy it"; living in a town, or visiting it, is
    not occupying it). Read off the log in order: an `army.arrived` of a `march` puts those it shows at the march's target there; any later arrival of theirs that leaves them outside that
    rung takes them off the list, however they came to go, and so does their settling anywhere. A march onto ground their own side held then (`held_by`, the arrival's own report) is coming
    home and lists nobody (his faction is read at that season, `_faction_at`: a change of house later in the same season, or a holder since dead, is a stated limit). Setting out is not yet going: a man on a road stands in no place (`_leave`), and where he comes to decides.
    STATED LIMITS: the log takes a day's Events at the day's end, so an army occupies from the day after it arrives; an army that was already standing at the target and won its
    field made no journey, and keeps only what an earlier march gave it. A march's declaration is logged, but not who set out on it, nor a beaten army's return to where it set out from, so a man
    who marched in, marched off, was beaten and later walks back keeps what the first march gave him."""
    log = w.log
    key = f"marched_in:{len(log)}"
    got = w.barrier_cache_get(key)
    if got is None:
        got = {}
        for _, e in log.of_kinds(MOVING_KINDS):
            a = causing_act(w, e) if e.kind in (ARMY_ARRIVED_KIND, RESIDENCE_CHANGED_KIND) else None
            if e.kind == RESIDENCE_CHANGED_KIND:          # he has settled, and lives there: a resident is no soldier who marched in
                for who in (*_whereabouts(e, a, None), a.actor if a is not None else None):
                    got.pop(who, None)
                continue
            for who, to in _whereabouts(e, a, None).items():
                if a is not None and to == subject_of(a):       # only a `march` emits `army.arrived`
                    whose = seat_faction(w, a.via) or faction_of(w, a.actor)     # `_occupation_opens`' own reading of an act that names no seat
                    held_by = next((o.value for o in e.observed if o.subject == to and o.predicate == HELD_BY_PREDICATE), None)
                    if held_by is None or _faction_at(w, held_by, e.emitted_at, faction_props(w)) != whose:
                        got[who] = (to, whose)
                    else:
                        got.pop(who, None)
                elif who in got and got[who][0] not in ancestry(w, to):
                    del got[who]
        if not w._in_parallel_map:
            w.cache_at_barrier(key, lambda: got)
    return got


def _soldiers_at(w: World, rung_id: str, people, faction: str) -> list[str]:
    """Those of `people` (already present at `rung_id`) whom a march of `faction`'s brought there or beneath it (`_marched_in`)."""
    if not people:
        return []
    brought = _marched_in(w)
    return [p for p in people if p in brought and brought[p][1] == faction and rung_id in ancestry(w, brought[p][0])]


def _under_accord(w: World, rung_id: str, faction: str, holder: str) -> bool:
    """Is `faction` on `holder`'s land by an accord between them (`accords_in_force`, asked from whichever of the two heads the realm), and so there by leave? BOTH WAYS, and never between two at war.
    The land is `holder`'s by a territory above the rung, `_occupation_opens`' own condition, over the holder of today."""
    bound = holder in accords_in_force(w, faction) or faction in accords_in_force(w, holder)
    return bound and not at_war(w, faction, holder) and holder_faction_of(w, enclosing_territory(w, rung_id)) == holder


@kept_while_reading
def occupies(w: World, rung_id: str, faction: str) -> bool:
    """ED-IN-0306 phase 4. Does `faction` OCCUPY `rung_id`? Occupation is what `seize` and `raze` license on, and
    it is SOLDIERS WHO MARCHED IN (decision A1; `_marched_in`), never a member who lives there or passes through,
    and never a title (R-6: a won field writes presence).
      * a rung of a `subtree_occupation_kinds` kind (a settlement): soldiers of the faction who marched in are
        `mustered` anywhere beneath it -- OR it occupies the place the settlement is held through (the next bullet), because an army that has taken
        a territory has taken the settlements in it ("occupy that territory alongside its settlements");
      * any other `march_target_kinds` kind (a territory): soldiers of the faction whom a `march` onto the territory
        itself brought are still somewhere on it. Soldiers who marched onto one of its towns do not occupy it.
    A rung of no march-target kind is never occupied (occupation is defined where a march can arrive).
    B23.05 (U5d-LAND edit 3; A-68, A-70): on land ANOTHER faction holds, presence is not occupation when the faction stands there by the
    holder's leave (`passage_granted`, or an accord) or when its latest arrival there was read as a trespass (`entry_reading`, the entry draw's). Unheld
    land and the faction's own are read as before."""
    TRACE.query("occupies", "resolver")
    if not is_field_kind(w, rung_id):
        return False
    rung = w.rungs[rung_id]
    if rung.kind in SUBTREE_OCCUPATION_KINDS:
        if _soldiers_at(w, rung_id, mustered(w, rung_id, faction), faction) and _not_by_leave_or_trespass(w, rung_id, faction):
            return True
        # An army that has taken a territory has taken the settlements held THROUGH it. A settlement with a hold of
        # its own (a seizure, a founding) stands on its own and is occupied only by standing in it.
        held = governing_hold(w, rung_id)
        return held is not None and held.object != rung_id and occupies(w, held.object, faction)
    # whoever a march put on the land occupies it while anywhere on it, a town of it included
    present = mustered(w, rung_id, faction)
    brought = _marched_in(w) if present else {}
    return any(brought.get(p) == (rung_id, faction) for p in present) and _not_by_leave_or_trespass(w, rung_id, faction)


def _not_by_leave_or_trespass(w: World, rung_id: str, faction: str) -> bool:
    """`occupies`' conjuncts of leave and of trespass, asked only of a faction PRESENT at `rung_id`: True unless another faction holds it and `faction` is there by
    its leave (`passage_granted`, or an accord: `_under_accord`) or its latest march there (an arrival, or a field it won standing there) carries a trespass reading against the
    place's present holder (`entry_reading`)."""
    holder = holder_faction_of(w, rung_id)
    if holder is None or holder == faction:
        return True
    return not passage_granted(w, faction, holder, rung_id) and not _under_accord(w, rung_id, faction, holder) and entry_reading(w, rung_id, faction, _MARCH_ENTRY_KINDS) != ENTRY_TRESPASS


def _enemies_in(w: World, a: str, b: str, terms: Proposition) -> bool:
    """Do `a` and `b` fight for the two different parties of the war `terms` (`side_in`)? An ally, or a man on no known side, is no enemy; `False` where `terms` is no war."""
    sides = {side_in(w, w.persons[pid], terms.id) for pid in (a, b) if pid in w.persons} - {None} if terms.mood == WAR_MOOD else ()
    return len(sides) > 1


def passage_granted(w: World, faction: str, holder_faction: str, rung: str) -> bool:
    """B23.05 (U5d-LAND D5, A-70's plain reading [ASSUMPTION, reversible]): IS `faction` ON `holder_faction`'S LAND BY LEAVE? True when a live `covenant`
    stands between a seat of each: a `dispensation` Record `covenant` minted (`minting_verb`), its issuing seat (`issuing_seat`) of one of the two
    factions and an addressee who HOLDS A LIVE SEAT OF THE OTHER (`World.seat_holds`, `seat_faction`; membership alone is not a seat, so an unseated
    member cannot lift his faction's defence of its land), whose `terms` Proposition names `faction` or `rung` (its `subject` or `value`; CP-T09-03's
    alliance and passage shape), in force while the maker and that addressee both hold a live `commit` to the terms (`_eff_covenant`: "in force when both
    holders are committed"); either's `release` closes it. A peace grants none, nor does any paper between two who fight on the two sides of the war it names: their
    commits are to the war and no consent to the paper. Computed when asked, stored nowhere; False in every world no covenant has been made in."""
    TRACE.query("passage_granted", "resolver")
    pair = {faction, holder_faction}
    for rid, rec in w.records.items():          # an any-reading: the order of the records cannot move the answer
        if rec.kind != "dispensation":
            continue
        content = rec.subject_matter
        if not isinstance(content, dict) or content.get(FORM_KEY) in PEACE_FORMS:      # a peace offers to end a war: the oaths on its terms are the war's
            continue
        terms = w.propositions.get(content.get("terms"))
        if terms is None or not ({terms.subject, terms.value} & {faction, rung}):
            continue
        maker = _creating_act(w, rid)
        if getattr(maker, "verb", None) != "covenant":
            continue
        seat = issuing_seat(w, rid)
        mine = seat_faction(w, seat) if seat is not None else None
        if mine not in pair:
            continue
        if _covenant_strength(w, rid) <= 0:       # v19 AGREEMENTS: by leave only where the paper is in force -- a word older than it, or from a man it never reached, grants none
            continue
        if any(not _enemies_in(w, maker.actor, pid, terms) and any(seat_faction(w, t.object) in pair - {mine} for t in w.seat_holds(pid)) for pid in addressees_of(content)):
            return True
    return False


#: B23.05 (U5d-LAND D6, A-68): THE TWO READINGS OF AN UNOPPOSED ENTRY ONTO HELD LAND and the tag `Event.ending` carries the reading under, beside the
#: draw's `band`, its pool `levels` and its obstacle `terms` (the margin shape, `rosters.yaml: margin_endings`). One owner.
ENTRY_TAG, ENTRY_AGGRESSION, ENTRY_TRESPASS = "entry", "aggression", "trespass"
#: The tag the ending carries the faction the draw was taken against under (the place's holder then; `entry_reading` ignores a reading against another).
ENTRY_HOLDER = "holder"
#: D6's band map [ASSUMPTION; medium; Jordan to correct]: Overwhelming and Success read aggression; Partial (a trespass the holder may cite) and Failure (a tolerated one) trespass.
ENTRY_AGGRESSION_BANDS = frozenset((DEGREE_LABEL[Degree.OVERWHELMING], DEGREE_LABEL[Degree.SUCCESS]))
#: The Event kinds `entry_reading` reads: the arrival (the last of `march`'s `Unopposed` kinds) and the won field (the first of its `Won` kinds).
_MARCH_ENTRY_KINDS = frozenset((VERB_TABLE["march"].emits_at(UNOPPOSED)[-1], VERB_TABLE["march"].emits_at(WON)[0]))
#: F2: the kind an armed `move`'s arrival is read at (the last of `move`'s `Success` kinds, the one every band shares), and every kind `entry_reading` looks at.
_MOVE_ARRIVAL = VERB_TABLE["move"].emits_at(DEGREE_LABEL[Degree.SUCCESS])[-1]
_ENTRY_EVENT_KINDS = _MARCH_ENTRY_KINDS | {_MOVE_ARRIVAL}


def entry_reading(w: World, rung_id: str, faction: str, kinds: frozenset = _ENTRY_EVENT_KINDS) -> Optional[str]:
    """B23.05 (U5d-LAND edit 3): the reading `ENTRY_TAG` on `faction`'s LATEST `march` at `rung_id` that arrived there or won a field there (the
    arrival kind is the last of `march`'s `Unopposed` kinds, the won field's the first of its `Won` kinds; the act's `subject` is the place and its
    seat's faction the marcher's), or `None` where it has none or that Event carries no reading (a `Won` field's, or an entry at `entry_draw: off`).
    `kinds` are the Events looked at: every arrival by default; an occupation asks of marches alone (`_not_by_leave_or_trespass`; decision A1), so a lone traveller's draw neither grants nor cancels an army's.
    A won field counts because an army that already stood under the place wins it with no journey, publishing `field.won` and no arrival (`_band_kind`):
    the field, not an older entry, is then the latest word on how it stands there. A reading drawn against a holder who no longer holds the place
    (its `ENTRY_HOLDER`, the holder the draw was taken against) reads `None`: it was a trespass on another's land. The LATEST counts, so a later
    entry's own draw replaces an earlier one (a reinforcement read as a trespass undoes an aggression's occupation, and the reverse): intended.
    F2 (the draw belongs to the ARRIVAL, not the verb): an armed man's `move` onto the place (`travel.moved`, `payload["to"]`, the mover's faction) is
    an arrival too, but only one that CARRIES a reading counts (a move that drew nothing -- an unarmed man, his own land, leave -- is no word on how
    his faction stands there, so it never shadows an army's reading). Read off `w.log`, latest first."""
    for e in reversed(w.log):
        if e.kind not in kinds or (e.kind == _MOVE_ARRIVAL and not _tagged(e, ENTRY_TAG)):
            continue                                       # a `travel.moved` that drew nothing is no reading: skip it before the act lookup
        a = causing_act(w, e)
        if a is None or not isinstance(a.payload, dict):
            continue
        if a.verb == "march":
            if e.kind not in _MARCH_ENTRY_KINDS or a.via is None or a.payload.get("subject") != rung_id or seat_faction(w, a.via) != faction:
                continue
        elif a.verb == "move":
            # the entrant's faction is read NOW (`faction_holding`, the mover's sole commit): a mover who changed faction since the draw no longer matches his reading
            if (e.kind != _MOVE_ARRIVAL or not _tagged(e, ENTRY_TAG) or rung_id not in ancestry(w, a.payload.get("to"))
                    or faction_holding(w, a.actor) != faction):                 # a journey to a place UNDER `rung_id` (a hearth, a building) is an entry onto `rung_id`
                continue
        else:
            continue
        drawn_against = next((x[1] for x in _tagged(e, ENTRY_HOLDER)), None)
        if drawn_against is not None and drawn_against != holder_faction_of(w, rung_id):
            return None
        return next((x[1] for x in _tagged(e, ENTRY_TAG)), None)
    return None


def bears_arms(w: World, pid: str) -> bool:
    """F2: DOES `pid` GO ARMED? He does when `kit_of` names him a weapon other than the fist (`_combat_kit.UNARMED`): the stores of his holdings and
    his residence stock an `arms_kinds` weapon. The one reading of "armed men" the entry draw asks of a lone traveller; a march's army is not asked (it is
    the muster). Writes nothing."""
    TRACE.query("bears_arms", "resolver")
    return kit_of(w, pid)[0] != _combat_kit.UNARMED


def arrival_entry(w: World, act_id: str, entrant: str, target: str, entrant_faction: "str | None") -> tuple:
    """B23.05, F2: THE ENTRY DRAW OF AN ARRIVAL ONTO LAND ANOTHER FACTION HOLDS, whoever arrives by whatever verb (`_eff_march`'s unopposed entry, `_eff_move`'s
    armed journey): `entry_ending`'s `Event.ending` where `entry_draw` is on, the place has a holder, the entrant has a faction other than the holder's and no
    leave stands (`passage_granted`: an entry the holder's leave covers is no entry against his will); `()` otherwise, which carries no reading. Writes nothing."""
    TRACE.query("arrival_entry", "resolver")
    if w.fixtures.get("entry_draw") != ENTRY_DRAW_ON:
        return ()
    holder_fac = holder_faction_of(w, target)
    if holder_fac is None or entrant_faction is None or holder_fac == entrant_faction or passage_granted(w, entrant_faction, holder_fac, target):
        return ()
    return entry_ending(w, act_id, entrant, target, entrant_faction, holder_fac)


def open_strands_between(w: World, a: str, b: str) -> int:
    """D6's first level: how many strife strands of the world reading (`flows_in`) are open (not ended: `strand_ended`, B51.05) and have a party of each faction among
    their parties (`faction_of`). Computed when asked."""
    TRACE.query("open_strands_between", "resolver")
    known = lazy_known(w)
    return sum(1 for s in _world_strands(w, _StrifeReading(w))
               if {a, b} <= {faction_of(w, p) for p in s.parties} and not strand_ended(w, s, known))


def entry_ending(w: World, act_id: str, entrant: str, target: str, entrant_faction: str, holder_faction: str) -> tuple:
    """B23.05 (U5d-LAND D6, A-68 (2), (3)): THE ONE GRADED DRAW AN UNOPPOSED ENTRY ONTO `holder_faction`'S LAND TAKES, as the `Event.ending` the arrival
    carries: `((ENTRY_TAG, reading), ("band", band), ("levels", ((name, n), ...)), ("terms", ((name, n), ...)), (ENTRY_HOLDER, holder_faction))`. Keyed on the act
    (`draw_factory(...)(act_id, "entry")`), rolled by the one roller and graded on the one ladder (`_site_band_degree`'s precedent).
    POOL (tension), each a named level of `Fixtures entry_draw_levels`: `strands` per open strand naming both factions (`open_strands_between`), `regard`
    when the place's holder (`governing_hold`) regards the entrant below zero (`person_q.regard`), `war` when the two are `at_war` (a large level, not a
    bypass); summed through the one pool rule (`pool_of`). D6's fourth level, the realm's strife (A-85), is NOT BUILT: it reads nothing until B38.
    OBSTACLE (peace), the terms of `Fixtures entry_draw_ob`: `base`, `parliament` while `parliament_sits`, `peace` while no war stands.
    Every level, term and the band map (`ENTRY_AGGRESSION_BANDS`) is [ASSUMPTION; medium; Jordan to correct] (H-1301). Writes nothing."""
    TRACE.query("entry_ending", "resolver")
    fx = w.fixtures
    lv, ob = fx.get("entry_draw_levels"), fx.get("entry_draw_ob")
    war = at_war(w, entrant_faction, holder_faction)
    held = governing_hold(w, target)
    holder = w.persons.get(held.subject) if held is not None else None
    levels = (("strands", lv["strands"] * open_strands_between(w, entrant_faction, holder_faction)),
              ("regard", lv["regard"] if holder is not None and regard(holder, entrant, fx) < 0 else 0),
              ("war", lv["war"] if war else 0))
    terms = (("base", ob["base"]), ("parliament", ob["parliament"] if parliament_sits(w) else 0), ("peace", 0 if war else ob["peace"]))
    pool = _sigma_leverage.pool_of(sum(n for _, n in levels), 0, fx.get("pool_add"), fx.get("pool_floor"))
    net = _sigma_leverage.roll_net_continuous(pool, rng=draw_factory(w.world_seed, lambda: w.tick)(act_id, "entry"))
    band = DEGREE_LABEL[degree_from_net(net, sum(n for _, n in terms))]
    return ((ENTRY_TAG, ENTRY_AGGRESSION if band in ENTRY_AGGRESSION_BANDS else ENTRY_TRESPASS), ("band", band), ("levels", levels), ("terms", terms),
            (ENTRY_HOLDER, holder_faction))


def aftermath_band(w: World, who: str, purpose: str, obstacle: float, at: Optional[int] = None, levels: float = 0) -> str:
    """B22.04 and B22.05 (`27_MB_E`): THE BAND ONE AFTERMATH DRAW LANDS IN -- `"Overwhelming"`, `"Success"`, `"Partial"` or `"Failure"`, the key of `references/troops.yaml: aftermath`'s four share
    tables. The one sampler and the one ladder, as `entry_ending` and `season_band_of` roll them: `levels` through the one pool rule (`pool_of`, on the field's own addition and floor), the net rolled
    on the stream `draw_factory(world_seed, at)(who, purpose)` -- keyed `(seed, season, who, purpose)`, so asking twice agrees -- and graded against `obstacle`. `at` (default this season) asks a PAST
    season's draw from its key, as `season_band_of` does. Writes nothing."""
    TRACE.query("aftermath_band", "resolver")
    when = w.tick if at is None else at
    pool = _sigma_leverage.pool_of(levels, 0, w.fixtures.get("pool_add"), w.fixtures.get("pool_floor"))
    return DEGREE_LABEL[degree_from_net(_sigma_leverage.roll_net_continuous(pool, rng=draw_factory(w.world_seed, lambda: when)(who, purpose)), obstacle)]


def parliament_sits(w: World) -> bool:
    """B23.05 (U5d-LAND D7; A-76 (B), ruled): "THE KINGDOM PARLIAMENT IS FUNCTIONAL". True when a matter was determined (`DISPOSAL_EVENTS["determine"]`)
    within the last declared year (`SEASONS_OF_YEAR`'s length, this season included) through a seat scoped on a `realm` rung, whose bench there
    (`judging_set`) has at least `bench_quorum` live members now. Reads acts, stores nothing; False in a world where no realm bench has determined.
    `parliament_reading: bench` (SHIPPED) is A-76's stand-in, any working realm bench; `body` is the Court Parliament's own state (H-90), unbuilt, so it
    reads the same bench [ASSUMPTION: the `body` arm's reader is B21c's CR-38 bench state -- basis: D7's "until the Court Parliament (H-90) is built"].
    [ASSUMPTION; medium; Jordan to correct: D7's "an arrangement of `disposal_reach: realm`" -- the key was deleted (B27.16), so the realm reach is read
    off the determining seat's `scope_rung`.]"""
    TRACE.query("parliament_sits", "resolver")
    require_member(w.fixtures.get("parliament_reading"), PARLIAMENT_READINGS, "`Fixtures parliament_reading` is not a reading", "B23.05",
                   law="A-76 (B) -- an unknown reading would read the stand-in silently")
    since = w.tick - len(SEASONS_OF_YEAR)
    quorum = w.fixtures.get("bench_quorum")
    for e in reversed(w.log):
        if e.emitted_at <= since:
            break
        if e.kind != _DETERMINATION:
            continue
        off = w.offices.get(getattr(causing_act(w, e), "via", None))
        venue = getattr(off, "scope_rung", None)
        if venue in w.rungs and w.rungs[venue].kind == REALM_KIND and len(set(judging_set(w, venue))) >= quorum:
            return True
    return False


def _load_body_members() -> dict:
    """`rosters.yaml: office_bodies.members` as `{body: the lowest rung kind a member's seat sits on}`. Refuses at import a body that is no `office_bodies`
    member, a rule with any key but `seat_rung_at_least`, and a kind that is no `rung_kinds` member: each would seat nobody, or somebody else, silently."""
    out = {}
    for body, rule in roster_map("office_bodies", "members").items():
        require_member(body, BODY_FACTION, f"`office_bodies.members` names {body!r}, which is no body", "rosters.yaml -- office_bodies", law="a body is a member of `office_bodies.faction`")
        kind = rule.get("seat_rung_at_least") if isinstance(rule, dict) and set(rule) == {"seat_rung_at_least"} else None
        require_member(kind, RUNG_KINDS, f"`office_bodies.members` row {body!r} is not `{{seat_rung_at_least: <rung kind>}}`: {rule!r}", "rosters.yaml -- office_bodies",
                       law="the one membership rule there is")
        out[body] = kind
    return out


_BODY_MEMBERS = _load_body_members()
PARLIAMENT = "Court Parliament"      # `ED-IN-0353`: the realm has one


def members_of(w: World, body: str) -> tuple:
    """WHO SITS IN `body` (v17 PAR-1; `ED-IN-0353`, "One parliament."), sorted by id: every living person with the live `hold` on a seat whose own rung is of
    the kind `rosters.yaml: office_bodies.members` names for `body` or a higher one. Derived from the seats on each call, never stored; a seat with no rung
    sits nowhere. A body with no rule there refuses rather than answering an empty roll."""
    TRACE.query("members_of", "resolver")
    require_member(body, _BODY_MEMBERS, f"`office_bodies.members` gives no rule for {body!r}", "rosters.yaml -- office_bodies", law="an empty roll would read as nobody sits")
    floor = RUNG_KINDS.index(_BODY_MEMBERS[body])
    seats = {oid for oid, off in w.offices.items() if off.rung in w.rungs and RUNG_KINDS.index(w.rungs[off.rung].kind) >= floor}
    return tuple(sorted({t.subject for t in edges_all(w, "hold") if t.live and t.object in seats and t.subject in w.persons}))


def standing_at(w: World, rung_id: str, faction: str) -> list:
    """ED-IN-0306 phase 5. The members of `faction` whose live `contain` is AT `rung_id` itself, not anywhere beneath it:
    who an army that has arrived at a territory is made of. `mustered` is the subtree reading (a settlement's people
    stand in buildings under it); a territory's is this. A man in custody is left out, as `mustered` leaves him out (B22.35)."""
    TRACE.query("standing_at", "resolver")
    inside = set(members(w, faction))
    return sorted(t.subject for t in edges_to(w, "contain", rung_id)
                  if t.live and t.subject in inside and not held_in_place(w, t.subject))


def raisable_by(w: World, cohort_id: str, faction: str) -> bool:
    """ED-IN-0306 phase 5. May `faction` raise troops from this cohort? A faction raises the people it governs: the
    cohort lives in a place `faction` holds (`holder_faction_of` its residence, the nearest held rung at or above), or
    it is committed to `faction`. The shipped realm seats its cohorts with no commit, so membership alone left every
    faction without a levy. [ASSUMPTION; medium; Jordan to correct; revert: members only.]"""
    TRACE.query("raisable_by", "resolver")
    if cohort_id in members(w, faction):
        return True
    home = residence_of(w).get(cohort_id)
    return home is not None and holder_faction_of(w, home) == faction


def levy_cohorts(w: World, person: str) -> tuple:
    """B22.19: `((cohort id, weight, {site kind: best condition}), ...)`, in id order -- THE COHORTS `person` MAY LEVY FOR THE FACTION HE COMMITS TO, the fact the army module's `recruit_limit` needs about
    a place. A cohort is listed when the faction may raise it (`raisable_by`) AND a seat of his that grants the muster act may levy it (`state/gate.py::may_levy`, B21.59: the seat is the exercise, never the
    membership). The one owner: `army_state` and `boot/army_presets.py::cohorts_raisable` both read it."""
    TRACE.query("levy_cohorts", "resolver")
    faction = faction_holding(w, person) if person in w.persons else None
    if faction is None:
        return ()
    seats = [t.object for t in w.persons[person].tenures if t.kind == "hold" and t.live and t.object in w.offices and MUSTER_ACT in t.granted_acts]
    return tuple((p.id, p.weight, training_sites(w, p.id))
                 for _id, p in sorted(w.persons.items())
                 if p.is_cohort and p.weight > 1 and raisable_by(w, p.id, faction) and any(may_levy(w, person, s, p.id, faction) for s in seats))


def at_war_anywhere(w: World, faction: str) -> bool:
    """B22.25: WHETHER `faction` IS AT WAR WITH ANY FACTION the world holds (`at_war`, the one reader of a war, each rostered faction's Proposition against it)."""
    TRACE.query("at_war_anywhere", "resolver")
    return any(at_war(w, faction, other) for other in sorted(FACTION_BY_PROP) if other != faction and other in w.propositions)


def army_state(w: World, rid: str, actor: str, record: Optional[dict] = None) -> dict:
    """B22.19, B22.25 (`14_VERBS_MILITARY_C` Edit 2, `14_VERBS_MILITARY_D` Edit 2): THE ARMY `rid` AS `actor` MAY COMMAND IT -- the module's `options` (`mass_battle.army_options`) over the army as read this
    season (`army_read`), the cohorts the actor may levy (`levy_cohorts`: `may_levy` through his muster seat, never `raisable_by` alone), the condition scale, the other armies' records, and the
    footing its faction's war wants (`war` where `at_war_anywhere`, else `peace`: with FA's war living in seats that is a seat's word). The one reader the army rows' stems (`ARMY_STATE_STEMS`) ask
    and `harness/military_menu.py::menu` calls. `record`, where given, is the army as an act is about to leave it (`loop/effects_army.py` reads the state AFTER its write): read as it stands, not read again."""
    TRACE.query("army_state", "resolver")
    rec = w.records[rid]
    read = army_read(w, rec)[0] if record is None else record
    return _entry(ARMY_OPTIONS)(ArmyOptionsQuery(read, levy_cohorts(w, actor), w.fixtures.get("condition_scale"), other_army_records(w, rid),
                                                 "war" if at_war_anywhere(w, rec.subject_matter["faction"]) else "peace"))


def other_army_records(w: World, rid: str) -> tuple:
    """ED-IN-0306 phase 5. The `subject_matter` of every `army` Record but `rid`, in id order: what a recruit adds to
    the cohort's cap so that one cohort cannot be raised to its limit into two armies."""
    TRACE.query("other_army_records", "resolver")
    return tuple(army_read(w, r)[0] for _id, r in sorted(w.records.items())      # B22.22: each as the season reads it, an unheld army's dispersal included
                 if _id != rid and r.kind == "army" and isinstance(r.subject_matter, dict))


def fortification_of(w: World, rung_id: str) -> float:
    """M4 (`ED-IN-0279` clause (a)). A settlement's defensive strength, `0.0` to `1.0`, read off
    the `garrison` Site(s) in `rung_id`'s subtree -- `H-38`'s *"`Site.condition` is the model"*
    applied to fortification, Jordan's choice over a cohort-Person alternative (planning round 2).
    `0.0` with no garrison in the subtree: an unfortified settlement, not a refusal -- absence of
    a garrison Site is a legitimate world state (`boot/realm.py`'s M4 build step 11 seeds
    one per settlement, but nothing enforces that it must).

    ⚠ MULTIPLE GARRISONS COMPOUND, THEY DO NOT SUM OR AVERAGE: one per settlement is what step 11 ships; the module
    returns the complement of the product of each garrison's shortfall, so the return stays in `[0.0, 1.0]` and a
    second wall never lowers the first (B12b.23).

    ⚠ ITS CALLER IS THE BATTLE PATH (plan position `20-iv`, `H-150`).
    `seam/wrappers/mass_battle.py::resolve()` reads it at the march target and passes it to
    `massbattle.resolve_field` as `fort_level`, where any positive value makes the field A.9's
    WALLS row (`terrain.py::terrain_row_for_territory`). This Query decides none of that.

    ⚠ THE RULE IS THE `settlements` MODULE'S (v9 IN-07 E6, A-25): `settlements.fortification`
    (`modules/settlements/fortification.py`, `entry: query`); this stays the wrapper the adapter calls."""
    TRACE.query("fortification_of", "resolver")
    return _entry(FORTIFICATION)(fort_input(w, rung_id))


def fort_input(w: World, rung_id: str) -> FortInput:
    """THE PROJECTION `settlements.fortification` reads (v9 IN-07 E6): every `garrison` Site's condition
    in the subtree, in `World.sites` order, and `condition_scale` -- read only when there is a garrison
    (a no-garrison world reads no fixture)."""
    conditions = tuple(s.condition for s in garrison_sites(w, rung_id))
    return FortInput(conditions, w.fixtures.get("condition_scale") if conditions else None)


def garrison_sites(w: World, rung_id: str) -> list:
    """EVERY `garrison` Site in `rung_id`'s subtree, in `World.sites` order -- the walls `fortification_of` compounds
    (`fort_input`) and the walls a `besiege` march wears (CP-T04-06, `loop/effects_combat.py::_eff_march`). One owner for
    which Sites are a settlement's garrison, so what a siege lowers is exactly what a storm then reads."""
    here = _subtree(w, rung_id)
    return [s for s in w.sites.values() if s.kind == "garrison" and s.rung in here]


def _march_acts_this_tick(w: World, band: str):
    """`(act, subject)` FOR EACH `march` ACT WHOSE `band` KIND (`march`'s row, read off it, never spelt here) THE LOG HOLDS FOR THIS `w.tick`, latest first:
    the scan of `w.log` that `marches_into` (`Declared`, the cap's count) asks; what a won field licenses is `_march_acts_lately`'s. An Event carries no payload, so the place is the causing act's `subject`. The log is
    monotone in `emitted_at`, so the walk stops at the first earlier tick. ⚠ `w.log` takes a day's Events at the day's END (`loop/driver.py`): the tick's
    EARLIER days are read, never the day folding now."""
    kind = VERB_TABLE["march"].emits_at(band)[0]
    for e in reversed(w.log):
        if e.emitted_at < w.tick:
            break
        if e.kind != kind:
            continue
        a = causing_act(w, e)
        if a is not None and a.verb == "march" and isinstance(a.payload, dict):
            yield a, a.payload.get("subject")


def _march_acts_lately(w: World, band: str) -> tuple:
    """v17 M.D7: `_march_acts_this_tick`'s pairs, latest first, FOR THE LAST SEASON'S LENGTH OF DAYS, over the season's end: ninety days back from the day of the last Event logged. What
    a won field licenses and what a beaten man may flee are read by day, so a field won on a season's last day counts in the next as one won on its first counts to its last."""
    log = w.log
    if not len(log):
        return ()
    today = next((e.day if e.emitted_at == w.tick else 0 for e in reversed(log) if e.day or e.emitted_at < w.tick), 0)     # an Event of the day being folded has no day yet
    key = f"marches_lately:{band}:{len(log)}"
    got = w.barrier_cache_get(key)
    if got is None:
        kind, found = VERB_TABLE["march"].emits_at(band)[0], []
        for _, e in reversed(log.of_kinds((kind,))):
            if e.emitted_at < w.tick - 1:
                break
            if e.emitted_at < w.tick and e.day <= today:
                continue
            a = causing_act(w, e)
            if a is not None and a.verb == "march" and isinstance(a.payload, dict):
                found.append((a, a.payload.get("subject")))
        got = tuple(found)
        if not w._in_parallel_map:
            w.cache_at_barrier(key, lambda: got)
    return got


@kept_while_reading
def occupying_faction(w: World, via: str, rid: str, unheld: bool = False) -> Optional[str]:
    """THE LICENCE OF OCCUPATION (#453 §10.4 steps 8 and 11), the one reading `seize` (a Rung) and `raze` share:
    the faction of the exercised seat `via`, when it OCCUPIES the place `rid` (`world_q.occupies`, the one
    reading of that: soldiers who marched in, and a taken territory's settlements
    with it) and the place is held by ANOTHER faction (`holder_faction_of`).
    `unheld=True` (`seize`'s Rung half; `09_WR_world_motion` edit 2) also passes a place NOBODY holds, on the same
    occupation: the rule for held land is the rule for unheld land. `raze` leaves it `False` and keeps its decline.
    `None` -- the licence fails -- for a subject that is no Rung or no `march_target_kinds` kind, a seat with
    no faction, a place nobody holds (H-166: who holds an unheld place is unruled; passed when `unheld`) or the seat's own
    faction holds, or a faction that does not occupy it. A defended territory therefore stays its holder's AGAINST A
    MARCH: one that lost never arrived, so nothing occupies and nothing is seized. Occupation is SOLDIERS WHO
    MARCHED IN (decision A1; `_marched_in`), never a member who lives there, passes through or walks in, and not presence by the holder's leave nor an entry the draw read as a trespass
    (`occupies`, B23.05; A-68, A-70). A held TOWN taken
    without a won field of its own this lap goes to the faction with strictly more heads (`Person.weight`) mustered there (CP-T09-04 (b), Pax Pamir's rule);
    after a won field the licence is unchanged; a territory's is `occupies` alone. BOTH SIDES ARE COUNTED IN MEN (A1): a person's weight as the troops the field reads it as (`under_arms_cap`), and a commander's army with him (`army_men`, which counts its absent men too: a stated limit).
    The town's own people -- the cohorts that live in it and stand there -- count with whoever stands against the army. An UNHELD town (`unheld=True`) has no holder to outnumber, so the seat's
    people there must be strictly more than EVERY other faction's `mustered` there (B21b.06, CP-T09-04 (a); HR-4's first residue: every mustered faction counts;
    its second, two armies arriving at one empty target, is a stated limit -- the licence goes to the one faction that outnumbers). B21b.04, the limit: "a won field" is a `field.won` in `w.log` within the last season's length of days whose causing
    `march` named the place (`_march_acts_lately`; an Event carries no payload, the act's `subject` is the field's rung), and the log takes a day's
    Events at the day's END (`loop/driver.py`), so it reads EARLIER days, never the day folding now -- which a `seize` of the same day precedes,
    RESOLVE before ENCOUNTER, so it could not have read it either. The seat's side is `seat_people_at` (the faction's members and the seat's sworn there), the
    holder's `mustered`; for a settlement held through a taken territory the territory is read too (either place licenses). THE WON FIELD IS READ BY DAY, over the season's end (v17 M.D7, `_march_acts_lately`); a seizure meets the plurality against defenders the win did not remove. Every decline is a `NO_CHANGE` at the effect, so the order of these tests is not observable; a caller adds its own declines (`seize`: the actor must be
    committed to the seat's faction, and `may_seize` over the hold it replaces)."""
    rung = w.rungs.get(rid)
    mine = seat_faction(w, via)
    if rung is None or rung.kind not in MARCH_TARGET_KINDS or mine is None:
        return None
    holder = holder_faction_of(w, rid)
    if holder == mine or (holder is None and not unheld):
        return None
    # B21.79 (CP-T09-07 (b)): the seat's sworn men present at a settlement are presence as its faction's members are
    # (`world_q.seat_people_at`); a territory is occupied by standing AT it, which the union does not widen.
    town = rung.kind in SUBTREE_OCCUPATION_KINDS
    people = _soldiers_at(w, rid, seat_people_at(w, via, rid), mine) if town else []
    # B23.05: the sworn men's presence is presence, so it too is no licence on land held by leave or entered on a trespass reading (`occupies`' conjuncts).
    if not (occupies(w, rid, mine) or (people and _not_by_leave_or_trespass(w, rid, mine))):
        return None
    # B21b.04, a TOWN: the plurality is read at the town and, for a town held only THROUGH a taken territory (`occupies`' held-through limb), also at that
    # territory, where the army stands; either place licenses, so more presence never revokes a licence. A won field at either place exempts it. The count at
    # the territory is the subtree's (the holder's people in the territory's other towns count against the army), a harder test than seizing the territory
    # itself, which `occupies` alone licenses [ASSUMPTION; medium; Jordan to correct; revert: the plurality at every held place, or at the town alone].
    if town:
        per_weight = _module_of_role(ARMY_ORDER).under_arms_cap(1)

        by_type, rolls = _module_of_role(ARMY_ORDER).by_type, [read for _rec, read in _armies(w)]

        def men(ids, faction: Optional[str]) -> int:    # WAR/2 (W6): PEOPLE ARE COUNTED BY `Person.weight`, the troops each stands for, never by entries in a list; with their commander's army
            army, _ = army_commander(w, faction, ids)
            # a cohort's men on any army's roll are counted with that army, where its commander is, and not a second time under the cohort's weight
            own = sum(max(0, w.persons[p].weight * per_weight - sum(n for r in rolls for n in by_type(r, p).values())) for p in ids)
            return own + (army_men(army_read(w, w.records[army])[0]) if army else 0)

        held = governing_hold(w, rid)
        places = [rid] + ([held.object] if held is not None and held.object != rid and occupies(w, held.object, mine) else [])
        # B21b.06 (CP-T09-04 (a), HR-4's first residue; [ASSUMPTION; medium; Jordan to correct; revert: an unheld town's rival count 0, one seat person licenses it]): an
        # UNHELD town (`unheld`, B12a) has no holder's people to outnumber, so the seat's people there must outnumber EVERY other faction mustered there --
        # the rival is the most of them (`faction_props`, the one owner of what a faction is); a held town's rival is still the holder's alone.
        # THE TOWN'S OWN PEOPLE are on the town's side (decision A1): the cohorts that live in it and stand there, over and above the holder's members present; the seat's own faction's and sworn are not.
        here, residence = _subtree(w, rid), residence_of(w)
        crowd = [p for p in dict.fromkeys(_present_in(w, here)) if p in w.persons and w.persons[p].is_cohort and residence.get(p) in here]

        def rivals(at: str) -> int:
            sworn = set(seat_people_at(w, via, at))
            ours = set(members(w, mine)) | sworn
            def side(faction: Optional[str]) -> int:
                ids = [p for p in (mustered(w, at, faction) if faction else []) if p not in sworn]     # a man sworn to the seat is counted for it, and not against it too
                return men(ids + [p for p in crowd if p not in ours and p not in ids], faction)
            if holder:
                return side(holder)
            return max((side(f) for f in faction_props(w) if f != mine), default=side(None))
        def won(at: str) -> bool:               # a field this side won there within the last season's length of days (`_march_acts_lately`), and has not since lost to the holder (at an unheld town, to anyone)
            for march, place in _march_acts_lately(w, WON):
                by = seat_faction(w, march.via) if place == at else None
                if by is not None and (by == mine or holder is None or by == holder):
                    return by == mine
            return False
        if not any(won(at) or men(people if at == rid else _soldiers_at(w, at, seat_people_at(w, via, at), mine), mine) > rivals(at)
                   for at in places):
            return None
    return mine


def place_seizable_by(w: World, via: str, rid: str) -> Optional[str]:
    """B23.04: THE LICENCE `seize_place` IS STAMPED (`places_occupied`), ADMITTED (`purview_or_occupation`'s occupation arm) AND RESISTED (its Partial band) ON:
    the occupying faction (`occupying_faction`, `unheld=True` as `_seize_rung` asks it) where the place carries NO hold of its own (a town held through its
    territory: there is no holder's `hold` for the gate's `seizure` to close) or the seat's purview reaches it (`may_seize`'s third conjunct alone; a territory
    always carries a hold). `None` otherwise. IT IS NARROWER THAN SUCCESS: it does not ask `may_seize`'s other conjuncts (the seat's grant carrying
    `SEIZURE_ACT`; a holder who is a person other than the actor) nor the actor's commitment to the seat's faction, so `_seize_rung` may still decline
    (`seize.refused`) a place this names -- one the actor already holds among them."""
    mine = occupying_faction(w, via, rid, unheld=True)
    if mine is None or hold_force(w, rid) is None:
        return mine
    return mine if purview_reaches(w, w.offices[via], rid) else None


def siege_pressed_by(w: World, place: str):
    """THE THREAT A `surrender` ANSWERS (CP-T04-07, AM-C-12): the `march` Act whose `Invested` band pressed a siege on `place`
    AND STILL STANDS -- its commander is in the middle of it (v17 M.D7: `Person.under_way`, `at_work`), in this season or a later one -- or `None`; of several, the one begun last. The Act, not its actor: the actor is who receives the place, and `via`
    names the seat he pressed it through. Read-only; the declared unfought `march` (CP-T04-04, held) joins it here when it lands."""
    TRACE.query("siege_pressed_by", "resolver")
    on = [u for p in w.persons.values() if p.under_way is not None and p.under_way.until == NO_END and (u := at_work(w, p)) is not None and subject_of(u.act) == place]
    return max(on, key=lambda u: (u.begun, u.act.id)).act if on else None


def training_sites(w: World, person_id: str) -> dict:
    """ED-IN-0306 phase 2. `{site kind: the best Site condition}` for each kind of Site the person's residence has,
    anywhere in its subtree -- what `troop_types/recruitment.py::recruit_limit` reads as the training infrastructure
    of the place a cohort is raised from (it reads only the kinds that train a troop type, and an absent kind as 0).
    A person with no `reside` edge contributes none."""
    TRACE.query("training_sites", "resolver")
    home = residence_of(w).get(person_id)
    if home is None:
        return {}
    here = _subtree(w, home)
    out: dict = {}
    for s in w.sites.values():
        if s.rung in here:
            out[s.kind] = max(out.get(s.kind, 0), s.condition)
    return out


def army_of(w: World, faction: str) -> Optional[str]:
    """ED-IN-0306 phase 2. The id of the HELD `army` Record whose `subject_matter` names `faction`, or `None`; the
    lowest id when several do (a second is refused at its mint, `_eff_create_record`). An army whose holder died is
    nobody's to command (every army verb needs the holder) and so is not the faction's army: its slot is free to
    mint again, rather than locked forever by a record no one can change."""
    TRACE.query("army_of", "resolver")
    ids = sorted(r.id for r in w.records.values()
                 if r.kind == "army" and isinstance(r.subject_matter, dict) and r.subject_matter.get("faction") == faction
                 and hold_force(w, r.id) is not None)
    return ids[0] if ids else None


def army_commander(w: World, faction: Optional[str], side) -> tuple:
    """`(army Record id, its commander's person id)` for `faction`'s army when its commander is among `side` (the persons of one side of a field), else
    `(None, None)`. AN ARMY IS WHERE ITS COMMANDER IS: the Record's holder is its commander. The one owner of the pair: the field's order of battle
    (`seam/wrappers/mass_battle.py`) and the loser's grudge (`_eff_march`, B23.18, H-342) read it here."""
    rid = army_of(w, faction) if faction is not None else None
    held = hold_force(w, rid) if rid is not None else None
    return (rid, held.subject) if held is not None and held.subject in side else (None, None)


DISCHARGED_STEM = "army:discharged"   # B22.26: the men a disbanded unit's Partial sent home, a count on the disband's Event (`DESERTED_STEM`'s kind: a named predicate, no member of `observation_terms`)
DESERTED_STEM = "army:deserted:"      # B22.05: the named predicate of the strike (`<stem><unit>`, value the count), `BROKE_STEM`'s precedent: not a member of `observation_terms`, which is `epistemic.Seen`'s field list


def army_read(w: World, rec) -> tuple:
    """B22.05 (`27_MB_E` 27E-4; `U3_CONFLICT_LEDGER` C3-L11: computed when read, no MATTER row, no clock): THE ARMY AS READ AT THIS SEASON, `(subject_matter, deserted)` -- the Record's own
    `subject_matter` with the men who came back added to their units and the men past their window struck from `absent`, and `deserted`, `((unit, cohort, count), ...)`, the fled among those
    struck. THE ONE READER every consumer of an army's strength calls (`army_strength`; `seam/wrappers/mass_battle.py::_order_of_battle`; `harness/military_menu.py`; each army verb's write-through,
    `loop/effects_army.py`, which writes this read before its own command). Under `aftermath.recuperation: off` (shipped) it is the Record untouched, and nothing is read.

    For each absent entry `(cohort, kind, count, tick[, through])` and each season `s` from the one after `through` (the loss's own, else) to this one, no later than `aftermath.window` seasons after the loss, ONE
    KEYED GRADED DRAW `aftermath_band(rid, "return:unit:cohort:kind:tick", at=s)`, the one sampler and ladder, keyed `(seed, army, loss, season)`: the band selects `recover_share` (the injured) or
    `regroup_share` (the fled) of the count still absent as returned; the rest stay absent and are drawn again for the next season. The POOL is the season's endurance (`season_endurance`, A-54's pool);
    the OBSTACLE is the season's `hardship` (`season_term`, and the spell over the world) and, for the injured, `terms.injured_routed` where the unit also lost fled men to the same field; for the fled,
    `terms.fled_far` where the army's commander stands off the cohort's home (neither's home within the other's ancestry) and `terms.fled_hostile` where the cohort regards him below zero. An entry
    `aftermath.window` or more seasons old that still holds men is struck: the injured did not mend, the fled are DESERTED. `return: off` returns nobody. It writes nothing: a pure function of the Record, the
    season and the seed, so a second read at one season is one value, and a read after the same men were written back (`armyrecord.restore`, which stamps `through`) adds nothing new.
    NOT DONE (their readers are not on this tree): a healer's `tend` on the army as a level of the injured draw; the army's march and a short ration, the unit in arrears and the part ridden down by horse
    as terms of the obstacle."""
    TRACE.query("army_read", "resolver")
    record, deserted = _absent_read(w, rec)
    return _dispersed(w, rec, record), deserted


def _absent_read(w: World, rec) -> tuple:
    """`army_read`'s first half (B22.05): the men who came back, the men past their window struck. `(subject_matter, deserted)`."""
    record = rec.subject_matter
    cfg = _troops.aftermath()
    if cfg["recuperation"] != "on" or not any(sf.get("absent") for sf in record["units"]):
        return record, ()
    armyrecord = _module_of_role(ARMY_ORDER)
    fx, now, window = w.fixtures, w.tick, cfg["window"]
    held = hold_force(w, rec.id)
    commander = held.subject if held is not None else None
    homes = home_of(w)
    deserted = []
    for sf in record["units"]:
        name, lost_fled = sf["name"], {(e[0], e[3]) for e in sf.get("absent", ()) if e[1] == "fled"}
        for cohort, kind, count, tick, *rest in tuple(sf.get("absent", ())):
            through = rest[0] if rest else tick
            left = count
            for s in range(through + 1, min(now, tick + window) + 1):
                if left <= 0 or cfg["return"] != "unprompted":
                    break
                if kind == "injured":
                    ob = season_term(w, "hardship", s) + season_spell(w, None, s) + (cfg["terms"]["injured_routed"] if (cohort, tick) in lost_fled else 0)
                    table = cfg["recover_share"]
                else:
                    far = (cohort in homes and commander in homes and homes[cohort] not in ancestry(w, homes[commander]) and homes[commander] not in ancestry(w, homes[cohort]))
                    hostile = cohort in w.persons and commander is not None and regard(w.persons[cohort], commander, fx) < 0
                    ob = season_term(w, "hardship", s) + season_spell(w, None, s) + cfg["terms"]["fled_far"] * far + cfg["terms"]["fled_hostile"] * hostile
                    table = cfg["regroup_share"]
                band = aftermath_band(w, rec.id, f"return:{name}:{cohort}:{kind}:{tick}", ob, at=s, levels=fx.get("season_endurance"))
                left -= round(left * table[band])
            back = count - left
            if back:
                record = armyrecord.restore(record, name, cohort, kind, back, tick, now)
            if left and now - tick >= window:
                record = armyrecord.strike(record, name, cohort, kind, left, tick)
                if kind == "fled":
                    deserted.append((name, cohort, left))
    return record, tuple(deserted)


def unheld_since(w: World, rid: str) -> Optional[int]:
    """B22.22: THE SEASON AN ARMY RECORD WAS LAST HELD, or `None` where it is held, was never in the log, or has a commander the log does not show gone. A dead holder's `hold` leaves the Tenure store with him
    (`World.remove_person`), so the clock is the log's: the last Event naming the Record is the last act of the man who held it (`actor_of`), and the season `person.died` names him after it, if one does, is the
    season it fell leaderless; else that last act's own. Stored nowhere: read each time, so a read twice at one tick is one value."""
    TRACE.query("unheld_since", "resolver")
    if hold_force(w, rid) is not None:
        return None
    named = w.log.naming((rid,))        # the log's index by the subject of a change
    if not named:
        return None
    last = named[-1][1]
    holder = actor_of(w, last)
    died = next((e.emitted_at for _i, e in reversed(w.log.of_kinds((PERSON_DIED,))) if e.emitted_at >= last.emitted_at
                 and holder is not None and any(c.subject == holder for c in e.changes)), None)
    return last.emitted_at if died is None else died


def _dispersed(w: World, rec, record: dict) -> dict:
    """B22.22 (`14_VERBS_MILITARY_C` Edit 6; `U3_CONFLICT_LEDGER` C3-L11: computed when read, no MATTER pass, no `army.dispersed` Event): `record` AS AN ARMY NOBODY HOLDS HAS THINNED, season by season since it
    became unheld (`unheld_since`). For each season `s` after it, up to this one, ONE KEYED GRADED DRAW `aftermath_band(rec, "army.disperse", at=s)` -- the one sampler and ladder, keyed `(seed, rec, s)` --
    at `Fixtures leaderless_dispersal` as its obstacle: the share that holds is the band's `task_fraction` (the one share table: Success holds all, Partial half, Failure none), so the rest go home, each man
    of every cohort, rounded up, through the module's own `discharge` step (the unassigned first, then the units' men released). Composed in season order. `leaderless_dispersal` None is the control: nothing
    disperses. A held army is read as it stands. The next act on the Record writes this value first (`loop/effects_army.py`, `loop/effects_information.py::_eff_create_record`), and the army is held
    after it, so no season is drawn twice."""
    obstacle = w.fixtures.get("leaderless_dispersal")
    since = None if obstacle is None else unheld_since(w, rec.id)
    if since is None:
        return record
    for s in range(since + 1, w.tick + 1):
        go = 1 - task_share(aftermath_band(w, rec.id, "army.disperse", obstacle, at=s))
        if go:
            record = _entry(ARMY)(ArmyCommand(record, "discharge", {"cohorts": (), "full": w.fixtures.get("condition_scale"), "others": (), "share": go}))
    return record


def army_men(record: dict) -> int:
    """B22.26: THE MEN A RECORD HOLDS in all (`mass_battle.army_order`'s module `by_type`: trained, assigned and absent), a count -- what a disband's Partial is read against."""
    return sum(_module_of_role(ARMY_ORDER).by_type(record).values())


def present_strength(w: World, rid: str) -> dict:
    """B22.22: `{troop type: men}` THE ARMY `rid` HAS AT THIS SEASON -- `army_read`'s record (the returned men back, the deserted struck, an unheld army's dispersal taken) counted by the module's own `by_type` (the absent
    men, alive and still their cohort's, counted). Read-only, and a second read at one tick is the first."""
    TRACE.query("present_strength", "resolver")
    return dict(_module_of_role(ARMY_ORDER).by_type(army_read(w, w.records[rid])[0]))


def army_strength(w: World, rec, unit: str) -> int:
    """B22.05: THE MEN OF `unit` THE ARMY `rec` (the Record) HAS AT THIS SEASON -- `assigned` plus the recovered share of each `absent` entry (`army_read`), computed when read. A name that is no unit of the
    record has none."""
    return sum(n for sf in army_read(w, rec)[0]["units"] if sf["name"] == unit for _c, n in sf["assigned"])


def _module_of_role(role: str):
    """The module a composition role's callable lives in, found by the role (`engine/` names no subsystem by import)."""
    import sys
    return sys.modules[composition.require(role).__module__]


def march_origin(w: World, person: str) -> Optional[str]:
    """CP-T04-02 (lifted out of `loop/sides.py::sides_of`, which now calls it): THE PLACE A PERSON MARCHES FROM -- the
    nearest rung of a `march_target_kinds` kind in his home's ancestry (`ancestry`, the one walk): a settlement for anyone
    housed in one, the territory itself for an army that has arrived at it and so lives there. `None` for a person with
    no home or none such above it. The one owner of *the attacker's place* (v17 ARMY/3: a standing order is read about the place marched ON, not this one)."""
    home = home_of(w).get(person)
    chain = ancestry(w, home) if home is not None else []
    return next((r for r in chain if w.rungs.get(r) is not None and w.rungs[r].kind in MARCH_TARGET_KINDS), None)


def seat_treasury(w: World, via: Optional[str]) -> Optional[str]:
    """v9 IN-52: THE TREASURY A SEAT FILLS -- the rung of the office a marching act is exercised through (`Act.via`), the treasury `requisition` fills
    (`loop/effects_governance.py::_eff_requisition`'s `seat.rung`), or `None` for an act exercising no seat or a rungless seat. The one owner: the field adapter's
    attacker treasury (`seam/wrappers/mass_battle.py`) and `away`'s read it here."""
    office = w.offices.get(via) if via else None
    rid = office.rung if office is not None else None
    return rid if rid in w.rungs else None


def _armies(w: World) -> list:
    """`(Record, its subject_matter as `army_read` reads it at this season)` for every `army` Record, in id order -- the one place the host reads the army Records for the
    cohorts under arms (`under_arms_exact`, `away`)."""
    return [(r, army_read(w, r)[0]) for _id, r in sorted(w.records.items()) if r.kind == "army" and isinstance(r.subject_matter, dict)]


def under_arms_exact(w: World, reads: Optional[list] = None) -> dict:
    """`{cohort id: weight units}`, the troops each cohort has under arms as a share of a unit, unrounded (v19 HEADCOUNT): what the fields lose (`labour`). `reads` is the
    army Records to count, as `army_read` reads them; `None` is every army. All of a cohort's men in them are summed by the army module's own entry (`mass_battle.under_arms`)
    before the division. `{}` when they hold no troops."""
    TRACE.query("under_arms", "resolver")
    return dict(_entry(UNDER_ARMS)(tuple(read for _r, read in _armies(w)) if reads is None else tuple(reads)))


def under_arms(w: World, reads: Optional[list] = None) -> dict:
    """B22.14 (`07_SE_campaign_supply_and_muster` (b)): `{cohort id: weight units}` -- `under_arms_exact` rounded up to whole weight units, the whole heads a ration is counted in,
    the strength the Record has NOW (`army_read`: a field's losses are out and the recoverable share is back, to the Record and never to `Person.weight`). Read-only."""
    return {c: math.ceil(u) for c, u in under_arms_exact(w, reads).items()}


def _marched_through(w: World, holder: str) -> Optional[str]:
    """The treasury of the march that brought `holder`'s army where it stands: the latest `army.arrived` in the log whose causing act is a `march` by `holder`, read at that
    act's `via` seat (`seat_treasury`, what the field adapter debited at field time). `None` when the log holds none or the act exercised no seat. No state is added to the Record."""
    for e in reversed(w.log):
        if e.kind != ARMY_ARRIVED_KIND:
            continue
        a = causing_act(w, e)
        if a is not None and a.verb == "march" and a.actor == holder:
            return seat_treasury(w, a.via)
    return None


def away(w: World) -> dict:
    """B22.14 (`07_SE_campaign_supply_and_muster` (b)): `{cohort id: (weight units, treasury rung)}` -- the part of `under_arms` that stands in an army whose commander (the Record's
    holder) marches from a place `holder_faction_of` gives to ANOTHER faction than the army's own (`march_origin`: where he stands now), with the treasury of the march that
    brought it there (`_marched_through`). An army whose march names no treasury is not read as away (its men keep eating at their cohort's larder: a head eats once). A cohort
    in two armies abroad has its men summed, then rounded once, under the first's treasury. `{}` when no army is abroad. Read-only."""
    TRACE.query("away", "resolver")
    abroad, treasuries = [], {}
    for rec, read in _armies(w):
        held = hold_force(w, rec.id)
        on = marching(w.persons[held.subject]) if held is not None and held.subject in w.persons else None
        if on is None:
            place = march_origin(w, held.subject) if held is not None else None
            theirs = holder_faction_of(w, place) if place is not None else None
            if theirs is None or theirs == read["faction"]:
                continue
        treasury = _marched_through(w, held.subject) if on is None else seat_treasury(w, on.via)        # v17 M.D7: an army on its road is abroad, and eats of the march it is on
        if treasury is None:
            continue
        abroad.append(read)
        for cohort in under_arms_exact(w, [read]):
            treasuries.setdefault(cohort, treasury)
    return {c: (n, treasuries[c]) for c, n in under_arms(w, abroad).items()} if abroad else {}


def standing_order(w: World, faction: Optional[str], place: Optional[str]):
    """CP-T04-02 (AM-C-09): THE STANDING ORDER `faction`'s line fights `place` under, or `None` -- the live
    `standing_order` Record about `place` (its `at` key) held by a seat of `faction`, the one whose HOLDER EDGE has the
    greatest `since`; a tie goes to the later in `w.tenures` (the read-only owner-first view: the last-write rule of
    `containment.home_of`). `Record` has no creation tick, so the edge's `since` -- opened at
    `w.tick` by `_makers_hold` -- is the order's age. OLDER ORDERS ARE IGNORED, NOT DELETED. A holder is `a seat of
    that faction` when he holds a live `hold` on an Office `seat_faction` reads as `faction`; a Record held by anyone else, or about
    another place, or already closed, is not the faction's order here. `None` for no faction or no place: the field as it was."""
    TRACE.query("standing_order", "resolver")
    if faction is None or place is None:
        return None
    # The Records first: `w.tenures` is a rebuilt view (O(persons + tenures)), and a world that holds no order about
    # `place` (every shipped one, `marshal` being withheld) has nothing to find in it.
    about = {rid for rid, r in w.records.items()
             if r.kind == ORDER_KIND and isinstance(r.subject_matter, dict) and r.subject_matter.get(ORDER_AT_KEY) == place}
    if not about:
        return None
    best = None
    for i, t in enumerate(edges_all(w, "hold")):
        if not t.live or t.object not in about:
            continue
        key = (t.since, i)
        if best is not None and key < best[0]:
            continue                            # cannot win, so the holder walk below is skipped
        holder = w.persons.get(t.subject)
        if holder is None or not any(h.kind == "hold" and h.live and seat_faction(w, h.object) == faction
                                     for h in holder.tenures):
            continue
        best = (key, w.records[t.object])
    return None if best is None else best[1]


def enclosing_territory(w: World, rung_id: Optional[str]) -> Optional[str]:
    """v9 IN-35: the first `territory` rung on `rung_id`'s containment walk up (`ancestry`, the one
    walk; the rung itself included), or `None` where the walk meets none -- a Site at the realm or a
    duchy, or a rung outside the tree. Read by `loop/matter.py::_lattice_strain`, which couples a Site
    to the Sites of its own and the bordering territories (`data/geography.py::adjacent_territories`),
    and by `season_factors_by_rung` when `season_factor_draw` declares a year (at `()` it is not called).
    Traces nothing, as `ancestry` traces nothing: calling it moves no log and no hash."""
    for r in ancestry(w, rung_id) if rung_id else ():
        rung = w.rungs.get(r)
        if rung is not None and rung.kind == "territory":
            return r
    return None


def _town(w: World, rung_id: Optional[str]) -> Optional[str]:
    """The settlement geography id at or above a rung, `None` for one in no settlement on the map and for no rung."""
    by_rung = geo_data.settlement_by_rung(geo_data.geography())
    return next((by_rung[r] for r in ancestry(w, rung_id) if r in by_rung), None)


def route(w: World, a: str, b: str) -> Optional[tuple]:
    """B12b.02 (CP-T10-01): THE ROUTE FROM RUNG `a` TO RUNG `b`, `(path, cost)`, or `None` where the journey is blocked. THE ONE OWNER of a
    journey's path and price (the computation is `data/geography.py::route_over`); in the loop, a sent document's road is read off it (`loop/witness.py::letter_taker`).

    A rung's NODE is the settlement at or above it (`ancestry`, the one walk: the rung itself if it is a settlement, a hearth or Site
    below one reads that settlement). `path` is the tuple of settlement RUNG ids from `a`'s node to `b`'s, both included. Each step
    over a `settlement_adjacency` edge costs `terrain_cost_matrix[t]`, `t` the terrain at the coords of the settlement ENTERED
    (`mass_battle.terrain_type_at`, the one owner of terrain at a point, reached by its `query` role; `plains` where no polygon holds
    the point), summed by `data/geography.py::shortest_path` (ties by sorted ids, so the path is deterministic). A settlement
    whose ground costs the matrix's `mountain` entry may not be entered: where `b` cannot be reached without entering one the answer is
    `None` and the journey is `travel.blocked`, as a border is. A rung with no settlement at or above it (a territory, a duchy, the
    realm) and a journey inside one settlement have no road to go by, `((), 0.0)`.
    `None` too where a node has no edge in the graph. Read-only; traces nothing."""
    geo = geo_data.geography()
    na, nb = _town(w, a), _town(w, b)
    if na is None or nb is None or na == nb:
        return ((), 0.0)
    found = geo_data.route_over(na, nb, geo)        # the one owner of the path and its price
    if found is None:
        return None
    path, cost = found
    return tuple(settlement_rung_id(s) for s in path), cost


def road_days(w: World, a: Optional[str], b: str, kind: str = "traveller") -> Optional[int]:
    """v17 M.D1: THE DAYS OF THE ROAD FROM RUNG `a` TO RUNG `b` for `kind` (`data/geography.py::days_between`, between the settlements they are in): 0 inside one settlement and
    `None` where the road is blocked. A rung in no settlement on the map (a territory, a hand-built place), and no place at all, read one leg. A hearth is its settlement."""
    here, there = settlement_at(w, a), settlement_at(w, b)
    if a == b or (here is not None and here == there):
        return 0
    na, nb = _town(w, a), _town(w, b)
    if na is None or nb is None:
        return w.fixtures.get(f"days_per_leg_{kind}")
    return geo_data.days_between(na, nb, kind, fixtures=w.fixtures)


def army_days(w: World, a: Optional[str], b: str) -> Optional[int]:
    """v17 M.D7: THE DAYS OF AN ARMY'S ROAD from rung `a` to rung `b`: `road_days`, and where either is a land with towns in it (a territory, which stands in no settlement), the road
    between the nearest of its towns: 0 where the two share one. `None` where every road is blocked."""
    return min((n for n, _x, _y in _army_roads(w, a, b)), default=None)


def _war_territories(w: World, kinds: tuple) -> frozenset:
    """THE TERRITORIES A FIELD WAS FOUGHT IN THIS TICK OR THE LAST: the territory enclosing where each Event of `kinds` was placed (`event_place`).
    `w.log` is monotone in `emitted_at`, so the walk stops at the first Event older than the tick before this one."""
    out = set()
    for _, e in reversed(w.log.of_kinds(kinds)):
        if e.emitted_at < w.tick - 1:
            break
        act = causing_act(w, e)          # a march's field is where it marched ON (its `subject`), and `event_place` answers where the marcher stands
        territory = enclosing_territory(w, subject_of(act) if act is not None and act.verb == "march" else event_place(w, e))
        if territory is not None:
            out.add(territory)
    return frozenset(out)


def _towns_of(w: World, rid: Optional[str]) -> list:
    """The places a road to `rid` may end: itself where it is a town or in one, else each town of that land; itself for a land with none, and for no place."""
    if rid is None or settlement_at(w, rid) is not None:
        return [rid]
    return sorted(r for r in _subtree(w, rid) if r in w.rungs and w.rungs[r].kind == HUNGER_KIND) or [rid]


def _army_roads(w: World, a: Optional[str], b: str) -> list:
    """`(days, from, to)` of each open road an army may take from `a` to `b`, one for each pair of their towns."""
    return [(n, x, y) for x in _towns_of(w, a) for y in _towns_of(w, b) if (n := road_days(w, x, y, "army")) is not None]


def closed_uses(w: World, rung_id: str) -> dict:
    """v9 IN-35, THE CALAMITY'S EFFECT PER TERRITORY, AS A QUERY OVER BAND FLOORS (#457 `:131`):
    `{site id: (the site-use verbs it has fallen below, sorted)}` for every Site in `rung_id`'s
    containment subtree that is below at least one floor of its kind. Composed on `verbs` (S12.1's one
    owner of *condition gates verbs*) against `band_floors` keyed by the Site's kind. ⚠ THE BAND TABLE
    KEYS ON SITE KIND AND THIS QUERY KEYS IT ON A TERRITORY BY CONTAINMENT, so no territory-keyed floor
    is needed and none is written (`H-38`: one band scheme). Computed on demand and never stored (L3).

    ⚠ ITS READER IS A REPORT, `harness/populated.py::census` (`uncontrolled`'s precedent: a report, not
    a rule). No decision reads it: what a person meets is the crossing itself, an Event `_crossings`
    emits and WITNESS fans out, and the use it closed, which `yield` already reads
    off `Site.condition`. Empty where nothing in the subtree is below a floor."""
    floors_all = w.fixtures.get("band_floors") or {}
    here = _subtree(w, rung_id)
    out: dict = {}
    for sid in sorted(w.sites):
        s = w.sites[sid]
        if s.rung not in here:
            continue
        floors = floors_all.get(s.kind, {})
        shut = tuple(sorted(set(floors) - verbs(w, s, floors)))
        if shut:
            out[sid] = shut
    return out


def sovereign_fraction(w: World, rung_id: str) -> tuple[float, int]:
    """§17's one Query with a DECLARED return type: `-> (fraction, undetermined_count)`.

    Over the rungs of the subtree: the share held by the single largest holder, and how many are
    held by nobody. The signature is the architecture's; the denominator -- DETERMINED rungs only,
    so an unheld rung lowers nothing and is reported separately -- is this module's reading of why
    §17 bothered to return the second number at all. A fraction over all rungs would make
    `undetermined_count` derivable and therefore pointless.

    ⚠ `0.0, 0` FOR A SUBTREE OF ONE UNHELD RUNG IS THE HONEST ANSWER AND NOT A FAILURE. Nobody
    holds anything, so no fraction is sovereign; the caller distinguishes that from a contested
    subtree by the second number, which is what it is for.

    ⚠ PERSON-KIND RUNGS ARE EXCLUDED. `descendants` walks
    `contain`, and a person's own rung is contained like everything else, so a realm with four
    inhabitants reported four more `undetermined` places than it has. Counting heads in the
    denominator makes a populous duchy look less determined than an empty one. The exclusion is
    this module's reading and is stated rather than silent -- §10's ladder does put `person` on it,
    and `own` eligibility is "a person governing themselves", so the other reading exists and is
    simply not what this Query answers.

    ⚠⚠ `undetermined_count` IS NOT "UNHELD TERRITORY". EVERY OTHER rung
    kind in the denominator is GOVERNABLE: `offices.yaml: titles: domains:` declares a title for
    each (`TITLE_DOMAINS`/`title_domain` in `data/rosters.py` read it), and `Family Head` governs
    `community`, `Mayor` governs `settlement`, `Lord` territory, `Duke`/`Duchess` duchy,
    `King`/`Queen` realm. So an unheld hearth is a governable seat nobody holds, not noise.

    The shape of the count is the WORLD's, not this Query's: the built realm seats no office below
    territory, so most of what it counts is hearths and communities. A caller wanting unheld TERRITORY filters `w.rungs[r].kind` itself; this number is
    every governable rung in the subtree that nobody holds, which is what §17 asked for."""
    TRACE.query("sovereign_fraction", "resolver")
    here = [r for r in [rung_id, *descendants(w, rung_id)]
            if r in w.rungs and w.rungs[r].kind != "person"]
    holder_of: dict[str, str] = {}
    for t in w.tenures:
        if t.kind == "hold" and t.live and t.object in w.rungs:
            holder_of[t.object] = t.subject
    held = [holder_of[r] for r in here if r in holder_of]
    undetermined = len(here) - len(held)
    if not held:
        return 0.0, undetermined
    top = max(held.count(h) for h in set(held))
    return top / len(held), undetermined


def provinces_of(w: World, rung_id: str) -> dict:
    """`{faction Proposition id: [territory ids]}` — the provinces that EXIST right now.

    ⭐ `systems/settlements/reference/scale_hierarchy_v1.md` §2, **RATIFIED, direct Jordan ruling
    2026-07-13**: *"Provinces are only formed if the same faction holds the constituent
    territories … territories are the fixed geographic units; a province is an emergent aggregation
    that exists only while its constituent territories share a common faction holder."* It replaces
    PP-726 §2.3's fracturing state-machine: *"A province isn't a container that sometimes breaks —
    it's a name for 'these territories, right now, cohering under one faction.'"*

    ⚠⚠ SO A PROVINCE IS A QUERY AND NOT A RUNG, AND THAT IS THE RULING ARRIVING AT THE SAME PLACE
    §22 DOES FROM THE OTHER SIDE. §22.1's reason for giving every aggregate to Nobody — *"if the
    aggregate is a function it cannot go stale, and it cannot be initialised and then forgotten"* —
    is exactly what an existence-conditional province needs: the moment a territory changes hands
    the province it was part of stops existing, and nothing has to be told. `province` stays a
    declared `rung_kind` (the ladder names it, and `contain_ascends` permits `territory -> duchy`
    directly), and `boot/realm.py` builds none.

    ⚠ NO MINIMUM SIZE IS IMPOSED, BECAUSE CANON STATES NONE. A single territory held alone comes
    back as a group of one. Jordan's title note — a Count governs ONE province, a Lord may govern
    several territories *"that have not been assembled into a province"* — implies a threshold
    exists without giving it, so the caller decides and this does not invent one.

    ⚠ LIVE `hold` EDGES ONLY, like every aggregate here (§22.4 clause 3).

    ⚠⚠ THE ROOT RUNG IS NOT IN ITS OWN SUBTREE HERE, AND IT IS IN `sovereign_fraction`'s. Both
    docstrings say "the subtree" and they mean different sets -- `descendants(w, rung_id)` versus
    `[rung_id, *descendants(...)]` -- so `provinces_of(w, 'terr_T1')` is `{}` while
    `sovereign_fraction(w, 'terr_T1')` is `(1.0, 33)` for the same held territory.

    THE REASON IS WHAT EACH QUESTION IS ABOUT. Sovereignty is a property OF the rung asked about,
    so its own holder belongs in its own answer. A province is an aggregation of the territories
    BENEATH one, so the rung asked about is the aggregating rung and not a member."""
    TRACE.query("provinces_of", "resolver")
    here = {r for r in descendants(w, rung_id)
            if r in w.rungs and w.rungs[r].kind == "territory"}
    holder_of: dict[str, str] = {}
    for t in w.tenures:
        if t.kind != "hold" or not t.live or t.object not in here:
            continue
        fac = faction_holding(w, t.subject)
        if fac is not None:
            holder_of[t.object] = fac
    out: dict = {}
    for terr, holder in sorted(holder_of.items()):
        out.setdefault(holder, []).append(terr)
    return out


@kept_while_reading
def faction_props(w: World) -> frozenset:
    """THE ONE OWNER OF "IS THIS A FACTION" (B21b.05, IN-30): the faction Proposition ids -- the roster's
    (`data/rosters.py::FACTION_BY_PROP`) and every `w.propositions` id whose mood and predicate are
    `rosters.yaml: factions.creed`'s (`FACTION_CREED`). An EMERGED creed is a faction while a Proposition of the
    shape exists: a person who `utter`s one about himself and `commit`s to it founds a faction, and its display
    name is its founder's (the Proposition's `subject`); a rostered faction's stays the roster's. Stores nothing,
    counts nothing, no threshold (IN-30: "No threshold, counter or stored entity."); membership is the existing
    `commit` (`members`). A roster id whose Proposition the world lacks (a foreign faction not seated) is still in
    the set, as `FACTION_BY_PROP` always answered; a caller that needs the Proposition tests `w.propositions` too.
    ⚠ NO `TRACE.query` ROW: `faction_holding` reads it on `endings_reached`'s route, which must write none."""
    return frozenset(FACTION_BY_PROP).union(pid for pid, q in w.propositions.items() if is_faction_proposition(pid, q))


def faction_holding(w: World, subject: str) -> "str | None":
    """WHICH FACTION A `hold`'s SUBJECT COHERES UNDER — the faction Proposition id, or `None`.

    ⚠⚠ A RUNG `hold`'S SUBJECT IS A PERSON, NOT A FACTION PROPOSITION. `holonic §15` makes `hold` a
    PERSON's edge, and `01_BUILD_ORDER` item 16 enforced it -- so a filter of
    `t.subject in w.propositions` over rung holds matches nothing; the faction is read through the
    holder.

    ⚠ **THE RATIFIED SENTENCE IS PRESERVED RATHER THAN AMENDED, AND THAT IS THE WHOLE POINT.**
    `scale_hierarchy_v1.md` §2 (RATIFIED, direct Jordan ruling 2026-07-13) says a province exists
    *"only while its constituent territories share a common FACTION holder."* A person holding land
    is a member of a faction, so "the same faction holds these territories" is still exactly the
    question -- it is now answered through the holder rather than read off the edge. Grouping by
    the PERSON instead would have quietly replaced a ratified rule with a different game (a
    magnate's demesne, not a faction's province) by way of a data change.

    ⚠ MEMBERSHIP HAS ONE OWNER AND THIS DOES NOT MINT A SECOND. §14.2: *"Membership is `commit`"*,
    and `members()` above reads exactly this edge from the other end. A subject that is itself a
    faction Proposition answers for itself.

    ⚠ NONE AND MANY BOTH RETURN `None`, AND NEITHER IS A DEFAULT. A holder committed to no faction
    holds land that coheres into no province -- which is the same reading `Uncontrolled` already
    gets, and a thing to play for. A holder committed to two is a genuine question this Query does
    not get to answer by picking one: canon states no precedence between a magnate's two
    allegiances, so inventing one here would put a ruling in a Query.

    B21b.05 (IN-30): "a faction" is `faction_props`' answer, so a holder committed to an EMERGED creed holds land
    under it and that land is not `uncontrolled`."""
    factions = faction_props(w)
    if subject in w.propositions and subject in factions:
        return subject
    if subject not in w.persons:
        return None
    facs = {t.object for t in w.persons[subject].tenures
            if t.kind == "commit" and t.live and t.object in factions}
    return next(iter(facs)) if len(facs) == 1 else None


def holder_faction_of(w: World, rung_id: str) -> Optional[str]:
    """M4 (`ED-IN-0279` clause (a)). Which faction holds `rung_id` -- the faction Proposition id,
    or `None` -- read up its own ancestry, since a SETTLEMENT is the object of a `hold` Tenure only
    after a `seize` (v9 IN-13) or a `found` (v9 IN-28); `hold_force` on a seeded one returns `None`:
    every seeded live `hold` targets a `territory` or an `Office`, and the walk takes the nearest held rung either way.
    The larder walk's shape (`modules/settlements/larder.py`), applied to holding rather than to a larder: the nearest rung AT OR
    ABOVE `rung_id` that IS held, then `faction_holding` on ITS holder (a person) -- never on
    `rung_id` itself, which `faction_holding` cannot answer
    for at all (`subject not in w.persons` returns `None` immediately; it takes the HOLDER, not
    the held object).

    ⚠ `None` FOR "NOBODY HOLDS ANY RUNG UP THIS CHAIN" IS A SHORTFALL, NOT AN ERROR --
    the larder walk's own reading of an empty root. What a `march` targeting an unheld
    (`Uncontrolled`) settlement means is `march`'s own eligibility to decide, not this Query's.

    ⚠ THE WALK IS `ancestry`, NOT A HAND-ROLLED COPY (`governing_hold` walks it)."""
    TRACE.query("holder_faction_of", "resolver")
    t = governing_hold(w, rung_id)
    return faction_holding(w, t.subject) if t is not None else None


provide_land_holder(holder_faction_of)      # REA-1: the gate asks whose land an accused stands on and may not import this module


def governing_hold(w: World, rung_id: str) -> Optional[Tenure]:
    """The live `hold` that governs `rung_id` -- on the nearest rung AT OR ABOVE it that is held
    (`ancestry`), or `None`. `holder_faction_of`'s walk, its one owner; `endings_reached` reads the
    Tenure itself, for the act that opened it."""
    for cur in ancestry(w, rung_id):
        t = hold_force(w, cur)
        if t is not None:
            return t
    return None


def treasury_above(w: World, rung_id: str) -> Optional[str]:
    """B12a.52 (`07_SE_treasury_granary_B` R-SE-28): The nearest rung strictly above `rung_id` at which some Office sits, or None. The one
    owner of *whose treasury relieves this place*; read-only; traces as a resolver. `ancestry` includes `rung_id` itself, so `[1:]` is
    "strictly above". A stock held at a rung no Office names has no keeper (`loop/effects_governance.py`: the treasury is the seat's rung)."""
    TRACE.query("treasury_above", "resolver")
    seated = {o.rung for o in w.offices.values() if o.rung is not None}
    return next((r for r in ancestry(w, rung_id)[1:] if r in seated), None)


def faction_of(w: World, subject: str) -> Optional[str]:
    """WHICH FACTION `subject` COHERES UNDER, whatever it is -- the faction Proposition id, or `None`.
    The one dispatch over the two owners below it, by `World.class_of` (which tries `Person` BEFORE
    `Rung`: every person also has a `person`-kind rung of the same id, so a man committed to no
    faction must not answer with the faction that holds the ground he stands on):
      * a RUNG that is not a person -- `holder_faction_of`, *who holds this valley*;
      * anything else -- `faction_holding`: a faction's own Proposition answers for itself, a person
        for the one faction he is committed to.
    The dispatch is HERE and not a Rung branch inside `faction_holding`, because `holder_faction_of`
    calls `faction_holding` on a holder and would recurse."""
    if w.class_of(subject) == "Rung":
        return holder_faction_of(w, subject)
    return faction_holding(w, subject)


def uncontrolled(w: World, rung_id: str) -> list[str]:
    """THE REVOLT QUERY (plan position `24h` P5). The territories at or under `rung_id` that no
    faction holds -- GD-3's *Uncontrolled* status, what a revolt leaves behind -- sorted. A read:
    it takes no token, stores nothing, and is recomputed at every call (`AX` T-a).

    ⚠ ITS ORACLE WAS CODE, NOW RETIRED: `check_insurgency_triggers` began
    from every territory with `is_uncontrolled()` (`owner is None`). This is that line with one season-native stand-in, `holder_faction_of(w, r)
    is None`: the single owner of *which faction holds this rung*, which the march path
    (`loop/sides.py`, `loop/effects_combat.py`) also asks, so the two cannot disagree about who
    holds a place. (`faction_q.resolve(...).holdings` is a second reading with no ancestry walk: a
    two-faction holder's land is in both factions' holdings and uncontrolled here.) Three readings
    come with it, none the oracle's:
      * no live `hold` on the territory or any rung above it -> uncontrolled. `boot/realm.py`'s
        geography value `Uncontrolled` writes no edge; nor does faction land with no authored head,
        and a holder's death closes his `hold` (`remove_person`), so a succession gap reads the same;
      * a holder committed to NO rostered faction, or to MORE THAN ONE -> uncontrolled, because
        `faction_holding` returns `None` for both (read as `provinces_of` reads it; a Proposition
        that is no faction counts as none, `faction_props`: an emerged creed is one, B21b.05);
      * an unheld territory beneath a faction-held rung -> NOT uncontrolled: `holder_faction_of`
        walks `ancestry`, so the nearest held title governs (the oracle had no cascade).

    ⚠ IT IS SMALLER THAN THE ORACLE ON PURPOSE: contiguity (the oracle grouped by `ADJACENCY`, which
    the season does not carry), the two-season streak (a counter the oracle wrote) and promotion
    (the retired stat vectors) have no season stand-in, and inventing one would put a rule in a
    Query. `rung_id` SCOPES the answer, as `provinces_of` and `density` take theirs; it is not
    contiguity. `H-186` registers what is missing and why.

    ⚠ ITS CALLERS: `harness/populated.py::census` counts it over each realm, and, since B21b.06 (IN-30's EXIT), `uncontrolled_in_purview` --
    which `questions_for` stamps as a `Rung` occasion, so the loop and the chooser ask it. `engine/season/tests/test_revolt_query.py` is the
    report's falsifier. (v9 IN-30 found no caller: no verb then took unheld land, `seize` declined it -- since `09_WR_world_motion` edit 2
    it does not -- and the `Rung` stamp reached only rows that read no holding; `H-186` registers what is still missing.)"""
    TRACE.query("uncontrolled", "resolver")
    return sorted(r for r in _subtree(w, rung_id)
                  if r in w.rungs and w.rungs[r].kind == "territory"
                  and holder_faction_of(w, r) is None)


def uncontrolled_in_purview(w: World, p: Person) -> tuple:
    """B21b.06 (v11 CP-T09-04 (d), IN-30's production caller; `[ASSUMPTION: the name]`; [ASSUMPTION; medium; Jordan to correct; revert: drop the term in
    `questions_for`]). THE UNHELD TERRITORIES `p`'S SEAT MAY TAKE, sorted by id: for each live `hold` of `p` on a seat whose grant carries a `seize` remit act
    (`data/verbs.py::SEIZE_REMIT_ACTS`, read off the row), the rungs `uncontrolled(w, seat.rung)` returns that `state/gate.py::purview_reaches` admits and where
    the seat's own faction is `mustered` (`seat_faction`) -- a seat's faction with nobody standing in an empty territory has no occasion to take it. The occasion only:
    `questions_for` stamps them as `Rung`; whether an act forms on one, and whether it is licensed (`occupying_faction`), is the row's and the fold's. `()` for a
    person with no such seat, which is nearly everyone, so nothing else is read for him. `uncontrolled` is asked of the seat's own rung, so a rung reached only by
    `purview_reaches`' oblige clause (a sworn seat's ground) is not offered here."""
    seats = [w.offices[o] for o in dict.fromkeys(
        t.object for t in p.tenures
        if t.kind == "hold" and t.live and t.object in w.offices
        and not SEIZE_REMIT_ACTS.isdisjoint(t.granted_acts))]
    out: set = set()
    for s in seats:
        faction = seat_faction(w, s.id)
        if faction is None or s.rung is None:
            continue
        out.update(r for r in uncontrolled(w, s.rung) if purview_reaches(w, s, r) and mustered(w, r, faction))
    return tuple(sorted(out))


@dataclass(frozen=True)
class EndingReached:
    """One reached ending, as `endings_reached` reports it: the row's id and `victory`, the hold ids its
    condition reads, and its antecedents -- the opening Events' ids and their acts' ids. Sorted tuples."""
    ending: str
    victory: bool
    holds: tuple
    events: tuple
    acts: tuple


def endings_reached(w: World, season: Optional[int] = None) -> list:
    """v9 IN-27 (H-176, GD-1; #457 D6: *"a Query over holds and seats that the season reports -- never
    an actor"*). The `rosters.yaml: endings` rows the realm has reached, in file order, each an
    `EndingReached`: the hold ids its condition reads, and its ANTECEDENTS -- the logged Events that
    opened the edges the condition stands on, and the acts that caused them. A read: it takes no token,
    stores nothing, emits nothing, and is recomputed at every call (`T-a`).

    A ROW'S CONDITION: every hold its `holds:` selects is live (a `post` selects every Office with that
    post, `hold_force`; a `rung_kind` every rung of that kind UNDER A `realm` RUNG, `governing_hold`),
    and every holder coheres under `under:` (`faction_holding`; `one_faction`: all under the same one; land an accord in force binds counts for the faction it is
    bound to, `_counts_for`).
    Nothing selected is not reached: "every King is a Church man" is vacuously true of a realm with no
    King. ⚠ UNDER A REALM, by `ancestry`, the walk `harness/populated.py::census` sums its
    `uncontrolled_in_realm` over: `boot/realm.py::build_realm` leaves `terr_T16`, Schoenland's foreign territory, a
    root rung outside the realm on purpose and held by nobody, so a selector over every territory
    would ask a hold no person can ever take and the victory row would be unreachable by construction.

    ⚠ `T-b`: WHAT IS BUILT IS *AN ACT OPENED AT LEAST ONE EDGE THE CONDITION STANDS ON*. The edges the
    condition reads are the selected `hold`s and each person-holder's live `commit` to the faction he
    coheres under, WHEN IT IS HIS SOLE LIVE COMMIT TO IT (`faction_holding` reads that edge, so a king
    who converts reaches the row by his own act; a second commit to a faction he already coheres under
    is an edge the condition does not fail without, so an act minting it changed nothing and is not
    credited -- `_eff_commit` mints a fresh edge every time). Each selected hold is the one live hold on
    its object, so it needs no such rule. An edge's antecedent is the first logged Event naming it whose
    causing act (`causing_act`) is of a verb that opens its kind (`data/verbs.py`'s derived opener
    table) -- so a re-grant or a closure naming the edge is not its opening (a proxy on the causing
    verb; `opened_by_acts` says why it holds). The realm AS BUILT
    therefore reaches nothing, even where a row's condition already holds at build: a seeded edge has
    no opening Event, and nor does an edge planted by hand. One such act suffices, and THE CROSSING
    ITSELF MAY BE AUTHORLESS: an old `commit` act is credited while a MATTER death (no act) is what
    completes the condition, and no pure read can locate the crossing, because the moment the
    condition was last false is not stored (`T-a`) [ASSUMPTION; medium; Jordan to correct]. It is NOT
    "reached only with a person's act among the crossing's antecedents". Revert: every edge the
    condition reads opened by an act -- under which every seeded territory hold must be re-opened by
    an act, so `peninsular_sovereignty` becomes unreachable by construction (`terr_T15`, unheld at build
    and settled by no verb, `H-186`, is excluded from the edges by `settled: true`).

    ⚠ NO `TRACE.query` ROW OF ITS OWN (`troubles` writes `holder_faction_of`'s where an army has arrived), `ambitions`' reason: `SeasonDriver.season` calls this once per season, the
    probe corpus runs seasons, and a row here moved the committed `runs/TRACE.txt` and `results.json`
    (`test_w15_report_py_reproduces_every_committed_artifact_byte_for_byte`) -- a read-only
    step must move no artifact. It reads through `governing_hold`, not `holder_faction_of`, for the same
    reason.

    v17 S8 (R21, R28): AN ENDING IS COUNTED, NEVER ROLLED. An eligible row is reached once no major trouble stands and `Fixtures era_quiet_seasons`
    seasons have passed since the later of the last major resolution and the last change of control (`_settled`). `season` is the last season PLAYED:
    `None` for the season's own report (read before the clock moves on); a reader between seasons passes `w.tick - 1`.

    B12b.05: A `site_band` ROW IS A LOSS AND IS DRAWN (`_ending_verdict`): it is eligible when a Site of its kinds is at or
    below the band, no act among its antecedents (`_band_crossings`: the crossing Events), and a Failure reaches it."""
    return _reached_rows(w, season)


def _reached_rows(w: World, season: Optional[int] = None) -> list:
    return [_reached(name, row, edges, opened)
            for name, row, edges, opened in _eligible_endings(w)
            if _ending_verdict(w, name, row, edges, opened, season) == "reached"]


@dataclass(frozen=True)
class EndingNear:
    """One ending not yet reached, as `endings_near` reports it: the row's id, who holds what of the places it asks for (`((faction, (place ids)),
    ...)`, by name), and the major troubles that stand (`((kind, place), ...)`). Never one figure."""
    ending: str
    places: tuple
    troubles: tuple


def endings_near(w: World) -> list:
    """v17 S8: EACH ENDING ROW NOT REACHED, IN FILE ORDER, as an `EndingNear`: the places held (by faction) and the major troubles standing. A
    `site_band` row (a loss) is listed only where its draw reads Partial, with its fallen Sites. A read like `endings_reached`: no token, no Event,
    no write; the season reports it as `near` and nothing reads it back."""
    reached = {e.ending for e in _reached_rows(w)}
    standing = tuple(sorted((t.kind, t.place or "") for t in troubles(w) if t.major and t.closed is None))
    out: list = []
    for name, row in ENDINGS.items():
        if name in reached:
            continue
        if row.holds[0] == "site_band":
            fallen = _ending_edges(w, row)
            if fallen and _site_band_degree(w, name, row) is Degree.PARTIAL:
                out.append(EndingNear(name, ((None, tuple(s.id for s in fallen)),), ()))
            continue
        held: dict = {}
        selected = _ending_selected(w, row)
        for (place, _), faction in zip(selected, _counts_for(w, selected)[0]):
            if faction is not None:
                held.setdefault(FACTION_BY_PROP.get(faction, faction), []).append(place)
        out.append(EndingNear(name, tuple((f, tuple(sorted(p))) for f, p in sorted(held.items())), standing))
    return out


def _words_replaced(w: World, t: Tenure) -> tuple:
    """THE OLDER WORDS OF THE SAME MAN ON THE SAME THING THAT `t` TOOK THE PLACE OF, closed in the very write that opened it (`_eff_commit`'s answer to a later covenant on the same terms): the edges
    the Event first naming `t` names before it, for that write names the word it opens last. `()` for a word given to nothing older: one released and given again, in one season too, is two writes."""
    made = w.first_event_naming(t.id)
    named = [c.subject for c in made.changes] if made is not None else []
    if not named or named[-1] != t.id or t.subject not in w.persons:
        return ()
    return tuple(u for u in w.persons[t.subject].tenures if u.id in named[:-1] and u.kind == t.kind and u.object == t.object)


def _stood_on_an_accord(w: World, t: Tenure) -> bool:
    """WAS THE WORD `t` A PARTY'S TO AN ACCORD: his who drew one up on its terms, or an answer to one addressed to him (`_word_answers`) that he had in hand while the word stood, or read by post, as `accords_in_force`
    asks? Any other word on those terms bound no land."""
    had = {h.object for h in w.persons[t.subject].tenures if h.kind == "hold" and (t.until is None or h.since <= t.until)}
    return any(w.records[rid].subject_matter.get(FORM_KEY) == ACCORD_FORM
               and (issuer_of(w, rid) == t.subject or (t.subject in addressees_of(w.records[rid].subject_matter) and (rid in had or paper_read(w.persons[t.subject], rid)) and _word_answers(w, t, made_at(w, rid), _made_day(w, rid))))
               for rid in _covenants_on(w, t.object) if t.until is None or made_at(w, rid) <= t.until)


def _word_since(w: World, t: Tenure) -> int:
    """SINCE WHEN THE WORD `t` HAS STOOD ON AN ACCORD: its own season, or, where it took the place of one that stood on an accord in one write (`_words_replaced`, `_stood_on_an_accord`), that one's. A word
    given again to a second accord moves no control; one given up and given anew does, and so does the first accord on terms he had sworn to for another paper."""
    return min((_word_since(w, u) for u in _words_replaced(w, t) if _stood_on_an_accord(w, u)), default=t.since)


def _settled(w: World, edges: tuple, opened: dict, season: Optional[int] = None) -> bool:
    """Is the condition SETTLED (v17 S8): no major trouble stands, and `Fixtures era_quiet_seasons` seasons have passed since the later of the last
    major resolution and the last change of control, the latest opening Event among the edges the condition stands on that an act opened (the
    holds, and the commits that make their holders one faction) `[ASSUMPTION; Jordan to correct: a conversion is a change of control]`."""
    major = [t for t in troubles(w) if t.major]
    if any(t.closed is None for t in major):
        return False
    # control also passes when a holder gives up a second oath (`faction_holding` then answers one faction), so a holder's ended commit restarts it too
    # (to a faction: an aim, a war or a treaty's terms he gives up moves no control)
    holders = [w.persons[s] for s in sorted({x.subject for x in edges if x.kind == "hold"}) if s in w.persons]
    factions = faction_props(w)
    since = max([t.closed_season for t in major] + [opened[x.id][0].emitted_at if x.kind != "commit" or x.object in factions else _word_since(w, x) for x in edges if x.id in opened]
                + [t.until for p in holders for t in p.tenures if t.kind == "commit" and t.object in factions and t.until is not None], default=0)
    return (w.tick if season is None else season) - since >= w.fixtures.get("era_quiet_seasons")


def _ending_verdict(w: World, name: str, row, edges: tuple, opened: dict, season: Optional[int] = None) -> str:
    """`"reached"` or `"none"` for one eligible row. A `site_band` row (B12b.05, `09_WR_B_weather_with_memory_and_the_year` edit 4) is drawn
    (`_site_band_degree`) and is a LOSS: Failure reaches it. Any other row is reached when `_settled`, and no draw is taken."""
    if row.holds[0] == "site_band":
        return "reached" if _site_band_degree(w, name, row) is Degree.FAILURE else "none"
    return "reached" if _settled(w, edges, opened, season) else "none"


def _reached(name: str, row, edges: tuple, opened: dict) -> EndingReached:
    """`holds` is the ids the condition reads: the selected `hold`s, or the fallen Sites of a `site_band` row. `acts` is the opening acts, none where
    nobody acted (a Site's crossing is MATTER's)."""
    return EndingReached(name, row.victory,
                         tuple(sorted(t.id for t in edges if isinstance(t, Site) or t.kind == "hold")),
                         tuple(sorted({e.id for e, _ in opened.values()})),
                         tuple(sorted({a.id for _, a in opened.values() if a is not None})))


def _eligible_endings(w: World) -> list:
    """`[(name, row, edges, opened)]` for each row whose condition stands (`_ending_edges`) with an act among its antecedents (`opened_by_acts`), in
    file order: the eligibility `endings_reached` has always read (A-47: the selector is eligibility)."""
    out: list = []
    for name, row in ENDINGS.items():
        edges = _ending_edges(w, row)
        if not edges:
            continue
        if row.holds[0] == "site_band":     # a Site's condition is eligibility alone: no act need be among its antecedents (MATTER wears it)
            out.append((name, row, edges, _band_crossings(w, edges)))
            continue
        opened = opened_by_acts(w, edges)
        if not opened:
            continue
        out.append((name, row, edges, opened))
    return out


def _band_crossings(w: World, sites: tuple) -> dict:
    """`{site id: (the latest `condition.band_crossed` Event anchored on it, its causing Act or None)}` for each of `sites` that has one: the Events
    that took a fallen Site there, as `endings_reached`'s antecedents. A Site that stands below the band with no crossing logged (planted, or built so)
    has none, and is still a fallen Site. The Event names no band, so the latest crossing of ANY floor is read [ASSUMPTION; medium; Jordan to correct]."""
    wanted = {s.id for s in sites}
    out: dict = {}
    for e in w.log:
        if e.kind == "condition.band_crossed":
            site = anchor_of(w, e)
            if site in wanted:
                out[site] = (e, causing_act(w, e))
    return out


def _site_band_sites(w: World, row) -> tuple:
    """`(selected, fallen, below)` for a `site_band` row (B12b.05): the Sites under a `realm` rung of the kinds `of:` names (`all`: every kind whose floors
    name the band), in id order; the ones whose condition stands AT or below that kind's floor for the band; and the number of bands below the named one
    (the kind's floors under its floor for the band; of `all`, the most over the kinds). Read off the fixture `band_floors`, the table MATTER's crossings read."""
    band, of = row.holds[1], row.of
    floors = w.fixtures.get("band_floors")
    kinds = {k for k, cell in floors.items() if band in (cell or {}) and of in (ENDING_ALL_KINDS, k)}
    selected = tuple(w.sites[i] for i in sorted(w.sites) if w.sites[i].kind in kinds
                     and any(a in w.rungs and w.rungs[a].kind == "realm" for a in ancestry(w, w.sites[i].rung)))
    fallen = tuple(s for s in selected if s.condition <= floors[s.kind][band])
    below = max((sum(1 for f in floors[k].values() if f < floors[k][band]) for k in kinds), default=0)
    return selected, fallen, below


def _site_band_degree(w: World, name: str, row) -> Degree:
    """The band of a `site_band` row's ONE keyed draw `(world_seed, tick, "realm", "ending:<name>")` (a Query's draw advances no ordinal: `season_factor_of`'s
    precedent), rolled by the one roller and graded on the one ladder. The pool is the selected Sites still above the band times the fixture
    `site_band_pool_scale`, by the one pool rule (`pool_of`: never below `pool_floor`, so a realm with every Site fallen still rolls); the obstacle is the
    Sites at or below the band plus one per band below the named one. A restored Site moves from the obstacle to the pool [CALIBRATE: pool scale and
    per-Site obstacle, joint calibration, OWED §B]."""
    selected, fallen, below = _site_band_sites(w, row)
    fx = w.fixtures
    pool = _sigma_leverage.pool_of((len(selected) - len(fallen)) * fx.get("site_band_pool_scale"), 0, fx.get("pool_add"), fx.get("pool_floor"))
    net = _sigma_leverage.roll_net_continuous(pool, rng=draw_factory(w.world_seed, lambda: w.tick)("realm", f"ending:{name}"))
    return degree_from_net(net, len(fallen) + below)


def _ending_selected(w: World, row) -> list:
    """`[(place id, live `hold` or None)]` for each place an `endings` row asks for: every Office with a `post`, or every realm rung of a
    `rung_kind` (only SETTLED ones where the row says `settled`, B12a.09: a peopled `settlement` among its descendants, read as the ancestry of every
    peopled settlement rung (MAP-1: nobody can hold an `unpeopled` ruin for a faction, so none is asked for), since `descendants` writes a `TRACE.query` row and this read writes none)."""
    sel, val = row.holds
    if sel == "post":
        return [(o, hold_force(w, o)) for o in sorted(w.offices) if w.offices[o].post == val]
    if sel == "rung_kind":
        ruins = {settlement_rung_id(sid) for sid in geo_data.ruins()}
        settled = {a for r in w.rungs if w.rungs[r].kind == "settlement" and r not in ruins for a in ancestry(w, r)} if row.settled else None
        return [(r, governing_hold(w, r)) for r in sorted(w.rungs) if w.rungs[r].kind == val
                and any(a in w.rungs and w.rungs[a].kind == "realm" for a in ancestry(w, r))
                and (settled is None or r in settled)]
    # the loader admits `ENDING_SELECTORS` only; a third must be given a branch here
    raise Forbidden(f"ending selector {sel!r} has no enumerator", "queries/world_q.py::_ending_selected",
                    f"a branch for it, beside `ENDING_SELECTORS`' three")


def _counts_for(w: World, selected: list) -> tuple:
    """`([faction or None, ...], [Tenure, ...])` for `_ending_selected`'s places: the faction each counts for -- its holder's, or, for LAND an accord in force binds to the
    faction in the realm's highest office, that one (R21: treaties count; a seat is never bound) -- and the edges those accords stand on, whose opening is a change of control."""
    top = hold_force(w, seat) if (seat := realm_head_seat(w)) is not None else None
    crown = faction_holding(w, top.subject) if top is not None else None
    accords, own = accords_in_force(w, crown), [faction_holding(w, t.subject) if t is not None else None for _, t in selected]
    bound = [f in accords and r in w.rungs for (r, _), f in zip(selected, own)]
    return [crown if b else f for b, f in zip(bound, own)], [x for f in sorted({f for b, f in zip(bound, own) if b}) for x in accords[f]]


def _ending_edges(w: World, row) -> tuple:
    """The live edges an `endings` row's condition reads, or `()` when it does not hold (`_ending_selected`; `terr_T15`, unsettled, is not asked
    for: no verb holds it, `H-186`). A `site_band` row (B12b.05) reads the Sites at or below its band: its edges are the fallen Sites, `()` when
    none is (eligibility; `endings_reached` says what then decides)."""
    if row.holds[0] == "site_band":
        return _site_band_sites(w, row)[1]
    selected = _ending_selected(w, row)
    holds = [t for _, t in selected]
    if not holds or any(t is None for t in holds):
        return ()
    counted, treaties = _counts_for(w, selected)
    want = {counted[0]} if row.under == ENDING_ANY_ONE else {faction_prop_id(row.under)}
    if None in counted or set(counted) != want:
        return ()
    commits = []
    for t in holds:
        own = faction_holding(w, t.subject)     # his own faction, on bound land too: his changing it moves control
        mine = [c for c in (w.persons[t.subject].tenures if t.subject in w.persons else ())
                if c.kind == "commit" and c.live and c.object == own]
        if len(mine) == 1:                  # the SOLE commit: one the condition fails without
            commits += mine
    return tuple({t.id: t for t in holds + commits + treaties}.values())


def opened_by_acts(w: World, edges: tuple) -> dict:
    """`{edge id: (opening Event, its Act)}` for each edge an act opened (`endings_reached` says how).
    ⚠ A PROXY: an Event "opens" an edge it names when the verb that CAUSED it opens that edge's kind,
    not by anything the Event records, which is true only because `establish`, `release` and `revoke`
    -- which name a hold edge they re-stamp or close -- are not `hold` openers (`loop/effects_governance.py`
    constructs a `Tenure(` only at its three opener sites: `confer`'s hold, `revoke`'s ban, `oblige`)."""
    kind_of = {t.id: t.kind for t in edges}
    out: dict = {}
    for e in w.log:
        for c in e.changes:
            if c.subject not in kind_of or c.subject in out:
                continue
            a = causing_act(w, e)
            if a is not None and a.verb in _OPENERS_FROM_EFFECTS.get(kind_of[c.subject], ()):
                out[c.subject] = (e, a)
    return out


def establishment_of(w: World, office_id: str) -> list[str]:
    """§11 -- *"the named persons the office employs. Finite, contested, durable."* -- AS A QUERY
    OVER LIVE `oblige` TENURES, the persons obliged to this seat, in `w.tenures` order.

    ⚠ `Office.establishment` IS NOT A FIELD (plan position `17a`; r2 item 9, `03_SEATS_AND_CONTENT.md`
    §A.9; `ARCH §B.7` call 2): *"`establishment` is a Query over `oblige`, not a field. A set of
    persons on a seat is two homes for one fact. A person joins by `oblige : Person -> Seat` and
    leaves by `release`."* This is the one home. A council is one seat whose members oblige
    (`AX §E.2.5`).

    ⚠ WITH A CALLER, OR NOT AT ALL (r2 `05` §A.1.5 RULED (d)): a Query with no consumer is a false
    N-line. Its consumer is
    `epistemic._ch_post_remit`, the obligee channel, which asks it rather than re-deriving the set --
    so the witness layer and anything else that asks *who serves this seat* get one answer.

    It is NOT the holder: §22 is explicit that an Office never owns *who holds it* -- that is a
    `hold` Tenure -- so this returns those who serve and `hold_force` returns the seat's occupant.
    `_req_oblige` refuses the holder obliging to his own seat, so the two do not overlap by an act.

    ⚠ `H-34`'s *"establishment size per office kind"* is no longer a number anybody must supply:
    the size is however many have obliged. `ARCH §B.7` call 2 rejected that number by name (*"a
    number nobody can source"*); closed in `hole_register.yaml` at `17a`."""
    TRACE.query("establishment_of", "resolver")
    # v9 IN-40: the walk is `sworn_to`'s (`state/gate.py`, re-exported at the import block), shared with
    # `purview_reaches`' oblige clause, so *who is sworn to this seat* has one answer.
    return list(dict.fromkeys(t.subject for t in sworn_to(w, office_id) if t.subject in w.persons))      # v19 COURT: once, though an oath and a sentence may both stand


def commands(w: World, actor: Optional[str], via: Optional[str], person_id: str) -> bool:
    """THE COMMAND BASIS: WHOM A SEAT MAY ORDER (A-22). May `actor`, exercising `via`, order `person_id`?
    Read-only; three classes, one disjunct each, every one composed on the relation that already owns it:

      (i)   THE SWORN -- a live `oblige` to this seat (`establishment_of`), wherever he lives;
      (ii)  THE HOLDER OF A SEAT THIS SEAT MAY DISMISS -- `may_dismiss` over each seat he holds other than `via`
            itself, so whom a seat may order and whom it may dismiss are one relation;
      (iii) AN UNSEATED PERSON IN ITS LAND -- he holds no seat and the seat's purview reaches the place he lives
            (`purview_reaches` of `place_of`).

    A seated resident who is none of the three is NOT commanded by living in the seat's land: where a person
    lives no longer decides whose man he is, and an order to a superior is a petition, not a writ. This is the
    word *command basis* -- *whom a seat may order* -- and not *purview* (the rung a seat's ground covers,
    `purview_reaches`, which `may_fill` and the rung referents keep).

    ⚠ CALLERS: `issue`'s `basis: command` (B21.20, `WorldReader.read`'s `command` stem); `_req_dispatch` (B21.21);
    `writs_addressed`'s terms clause (B21.22: a decree forms an answer only for an addressee the seat commands). `actor` is
    asked only by `may_dismiss` (through `may_revoke`), which refuses an actor not seated in `via`; the sworn and the land disjuncts read
    the seat `via` names alone, as `purview_reaches` does (`04:332`: purview is asked of the seat exercised)."""
    TRACE.query("commands", "resolver")
    if via not in w.offices:
        return False
    seat = w.offices[via]
    if commands_a_seated(w, actor, via, person_id):         # (i) and (ii): B21.59 moved their one body to the gate (`may_levy` asks it too)
        return True
    return not w.seat_holds(person_id) and purview_reaches(w, seat, place_of(w, person_id))


def under(w: World, giver: Optional[str], via: Optional[str], addressee: Optional[str]) -> bool:
    """M.B3 / X21 (v17 DAYS-DATA/2): IS `addressee` UNDER `giver`, EXERCISING `via` -- so that what is sent is an order and costs the giver nothing? Read-only.

    True where the giver sits in `via` and the addressee is sworn or retained to it, or holds an office beneath it that the giver may dismiss
    (`commands_a_seated`, `commands`' first two classes, one body); or where `addressee` is the army Record the giver holds, an army being where its
    commander is [ASSUMPTION; Jordan to correct: a unit is addressed as its army]. `commands`' third class, the unseated who live on the seat's
    ground, is NOT under him. The giver is not under themselves."""
    TRACE.query("under", "resolver")
    if addressee is None or addressee == giver:
        return False
    rec = w.records.get(addressee)
    if rec is not None:
        held = hold_force(w, addressee)
        return rec.kind == "army" and held is not None and held.subject == giver
    return seat_hold(w, giver, via) is not None and commands_a_seated(w, giver, via, addressee)


def other_party(w: World, verb: str, payload: Any) -> Optional[str]:
    """v17 M.C: WHOM OR WHAT AN ACT IS DONE WITH OR SENT TO: the operand its row names as `counterparty:`, else its subject; a seat is whoever sits in it. `None`: it names nothing."""
    other = aimed_at(verb, payload)
    if other in w.offices:
        held = hold_force(w, other)
        return held.subject if held is not None else other
    return other


def at_work(w: World, p: Person) -> Optional[Underway]:
    """v17 M.D8: the long work or the watch `p` is in the middle of, while it still holds him: until he is taken into custody, or no longer stands where it held him (carried off, or the
    place is gone), or the Site he works at is gone. `None`: nothing holds him. A paper worked from that is gone is found on the last day, when the act is folded and refused."""
    u = p.under_way
    if u is None or u.place is None or confined(p, w.fixtures.get("band_floors")["body"]) or place_of(w, p.id) != u.place:
        return None
    if u.until == NO_END:               # M.D7: A SIEGE stands while somebody of another faction holds the place; its commander lifts it by going elsewhere, or by beginning something that holds him
        holder = holder_faction_of(w, subject_of(u.act)) if subject_of(u.act) in w.rungs else None
        return u if holder is not None and holder != seat_faction(w, u.act.via) else None
    site = u.act.payload.get("site") if isinstance(u.act.payload, dict) else None
    return u if site is None or site in w.sites else None


def held_until(w: World, p: Person) -> int:
    """v17 M.D8: the last day `at_work` holds `p`, counted from this season's first; 0 where nothing does. A siege has no last day and bars him from nothing: to leave it is to lift it."""
    u = at_work(w, p)
    return 0 if u is None or u.until == NO_END else day_from(w.fixtures, w.tick, u.until)


def letters_sent(w: World) -> dict:
    """v17 M.C (X5): `{(writer, addressee, matter): (sent, come)}`, each the place in the act store of the last piece the one sent the other about that matter (the act's subject) in writing,
    or -1: `come` counts only what is no longer on its way to him (`World.under_way`), since nobody answers what he has not read
    (`data/days.py::LETTERS`; one turned away was none, X2: the driver takes its form off it). What `reach_query` reads a first reply off. Built once a stretch, before anyone chooses; read-only."""
    riding = {(x.event, x.to) for x in w.under_way if not x.place and x.about is None}
    due = {event for event, _to in riding}
    causes = {e.id: e.causes[0] for e in w.log if e.id in due and e.causes} if due else {}
    unread = {(causes[event], to) for event, to in riding if event in causes}
    out: dict = {}
    for n, a in enumerate(w.acts):
        if a.form in LETTERS:
            key = (a.actor, a.sent_to, subject_of(a))
            out[key] = (n, out.get(key, _NO_LETTER)[1] if (a.id, a.sent_to) in unread else n)
    return out


_NO_LETTER = (-1, -1)


def _bound_for(w: World, p: Person, verb: str, payload: Any) -> Optional[str]:
    """v17 M.D1: where an act of `p`'s would take him: the place a journey names, or the one an order to him names that he would obey (`order_destination`); `None` for any other act."""
    named = payload if isinstance(payload, dict) else {}
    if verb in JOURNEY_VERBS:
        return None if held_in_place(w, p.id) else named.get("to") or named.get("subject")
    return ordered_to(w, p.id, named.get("subject")) if verb == "comply" else None


def ordered_to(w: World, pid: str, rid) -> Optional[str]:
    """v17 M.D1: where the order `rid` sends `pid` if he obeys it, `None` where it sends him nowhere: it names no place, it is not addressed to him, he is there, or he cannot go: in custody, a rung only an
    army is placed at, or one the §10 ladder will not seat him in. `loop/effects_migration.py::_eff_comply` sends him there."""
    dest = order_destination(w, rid)
    if (dest is None or not addressed_to(w.records[rid].subject_matter, pid) or held_in_place(w, pid) or arrival_only(w, dest)
            or dest == place_of(w, pid) or not w.contain_ascends(pid, dest)):
        return None
    return dest


def reach_query(w: World, p: Person, letters: dict, courts: list = ()) -> Callable:
    """v17 M.C: `reach(verb, payload, via) -> Reach`, HOW AN ACT OF `p`'S WOULD REACH TODAY: the world's half of `data/verbs.py::reach_of` (the row's half), bound to him. It answers
    where the other party stands (in the settlement he stands in, or not; a thing with no place, a Proposition, is reached in writing unless it is only spoken), whether they are
    under him (`under`), and whether this is his first reply to them: a piece about a matter (the act's subject) on which they wrote to him and he has not written back since (X5: a
    reply answers what was asked) [ASSUMPTION; Jordan to correct: one matter is one subject, and `utter`, which addresses nobody, is spoken where he stands and is no written piece]. `letters` is `letters_sent(w)`.
    `courts` (M.D6): the sittings of this stretch he will be at (`courts_of`): what he does there takes none of his free days, those three being promised already. A summons is an
    order where everyone else it calls is under him, and one written piece otherwise, however many it calls (X6)."""
    stands = containing_rung_of(p)
    mine = settlement_at(w, stands)
    towns: dict = {}
    courts_opened: dict = {}         # venue -> (whom a court there calls, whether it can sit this season)
    officers = officers_heard_of(w, p)

    def town(x: str) -> Optional[str]:
        if x not in towns:
            towns[x] = settlement_at(w, place_of(w, x))
        return towns[x]

    def reach(verb: str, payload: Any, via: Optional[str] = None) -> Reach:
        r = by_row(verb, payload, via)
        # v17 M.D9 (X8), NEWS (v19): who holds an office above the speaker's is reached only as a caller. `utter` addresses nobody: whom it is of is not spoken to.
        if r.form != SMALL or not (VERB_TABLE[verb].counterparty or VERB_TABLE[verb].how == "person"):
            return r
        if r.other in w.persons and town(r.other) != mine:
            return r._replace(form=OWN)         # nobody stands there to be spoken to: no part of a day among those who do
        return r._replace(form=MET) if r.other in officers and r.other != p.id else r          # to practise alone is to call on nobody

    def by_row(verb: str, payload: Any, via: Optional[str]) -> Reach:
        if put_off(payload):
            return Reach(OWN, 0, None, True)        # v17 M.D5: word sent back takes no day
        row, other = VERB_TABLE.get(verb), other_party(w, verb, payload)
        to = _bound_for(w, p, verb, payload)
        if to is not None and (days := road_days(w, stands, to)) != 0:
            return Reach(OWN, 0, other) if days is None else Reach(ROAD, days, other)       # a blocked road: he is refused at no cost, and does what else he would
        if row is not None and row.how == "sitting" and courts and isinstance(payload, dict) and (on := court_day(w, payload.get("subject"), courts)) is not None:
            return Reach(SITTING, 0, other, True, on)
        if row is not None and SITS in row.writes and isinstance(payload, dict):
            venue = payload.get("subject")                       # a court that can sit in the next season at the soonest is one of that season's five (`courts_called`)
            if venue not in courts_opened:
                called = called_to(w, venue)
                priced = {*judging_set(w, venue), *waiting_matters(w, venue)}        # v19 COURT: whoever only brought a case is told, and is no part of whether the summons is an order
                courts_opened[venue] = priced, earliest_sitting(w, p.id, venue, opening(w), called)[0] == w.tick
            called, calls = courts_opened[venue]
            return reach_of(verb, other=other, via=via, here=False, order=all(under(w, p.id, via, pid) for pid in called if pid != p.id))._replace(calls=calls)
        if row is not None and row.how == "sitting" and isinstance(payload, dict) and _is_person_id(w, matter := payload.get("subject")):
            items = docketed(w, matter)        # v19 COURT (D2): a docketed matter is spoken to and ruled on at its court on its day, and nowhere else. A date nobody called is left as it was.
            if items and not any("called" not in w.dates.get(d["date"], {"called": ()}) for d in items if d.get("date") is not None):
                return reach_of(verb, other=other, via=via)._replace(shut=True)
        if row is None or row.how not in ("either", "writing"):
            sent = order_destination(w, payload.get("subject")) if row is not None and row.days == "ordered" and isinstance(payload, dict) else None
            r = reach_of(verb, other=other, via=via, here=other not in w.persons or town(other) == mine, stays=sent is None or sent == place_of(w, p.id))
            return r._replace(marches=True) if verb == "march" and other in w.rungs and army_days(w, march_origin(w, p.id), other) else r
        here = other == p.id or (mine is not None and other is not None and town(other) == mine) or (row.small and not row.counterparty)
        if row.how == "either" and here:
            return reach_of(verb, other=other, via=via)
        matter = payload.get("subject") if isinstance(payload, dict) else None
        return reach_of(verb, other=other, via=via, here=False, order=under(w, p.id, via, other),
                        reply=letters.get((other, p.id, matter), _NO_LETTER)[1] > letters.get((p.id, other, matter), _NO_LETTER)[0])
    return reach


def officers_heard_of(w: World, p: Person) -> frozenset:
    """v17 M.D9, NEWS (v19): WHOM `p` BELIEVES TO STAND ABOVE THEM: the holder, in their newest `held_by` claim (`person_q.believed_holder`), of a seat ranking above every seat they hold
    (`data/rosters.py::seat_rank`). Someone with no office stands below every office. It may be wrong, and stays wrong until they hear."""
    holds = any(t.kind == "hold" and t.live and t.object in w.offices for t in p.tenures)
    own = own_station(p) if holds else -1
    seats = {c.subject for c in p.ledger if c.predicate == HELD_BY_PREDICATE and c.subject in w.offices}
    return frozenset(h for seat in seats if seat_rank(seat) > own and (h := believed_holder(p, seat)) is not None)


def approached(w: World, a: Act) -> Optional[str]:
    """v17 M.D3: WHOSE DAY A MEETING ASKS FOR: the living person the act is done with, where the two stand in one settlement. `None` where nobody is asked: the act is no meeting, or is
    done by force; it is aimed at himself or at nobody; they are not there (the fold turns it away); or he holds them in custody."""
    row = VERB_TABLE.get(a.verb)
    if a.form != MET or row is None or row.how == "force" or a.actor not in w.persons:
        return None
    who = other_party(w, a.verb, a.payload)
    if who == a.actor or who not in w.persons or not stand_together(w, a.actor, who):
        return None
    seats = {t.object for t in w.persons[a.actor].tenures if t.kind == "hold" and t.live}
    return None if any(t.kind == DETAIN_KIND and t.live and t.object in seats for t in w.persons[who].tenures) else who


def callers_heard(w: World, pid: str) -> int:
    """v17 M.D4 (R3): HOW MANY CALLERS `pid` HEARS IN ONE DAY: the most any office they hold allows, by the kind of rung it sits at (`Fixtures callers_heard_at`); one, with no such office,
    and one in custody, which suspends a holder's every seat (A-23)."""
    if in_custody(w.persons[pid].tenures):
        return 1
    at = w.fixtures.get("callers_heard_at")
    seats = (w.offices[t.object] for t in w.persons[pid].tenures if t.kind == "hold" and t.live and t.object in w.offices)
    return max((at.get(w.rungs[o.rung].kind, 1) for o in seats if o.rung in w.rungs), default=1)


def stand_together(w: World, a: str, b: str) -> bool:
    """v17 M.D3: do two living persons stand in one settlement? One who died earlier in the stretch, with a meeting still before him, does not."""
    if a not in w.persons or b not in w.persons:
        return False
    at = home_settlement(w, a)
    return at is not None and at == home_settlement(w, b)


def in_the_same_town(w: World, a: str, b: str) -> bool:
    """Can two living persons be face to face today: both stand somewhere (one on a road stands nowhere, M.D1), and no road lies between the two places (the same rung, or one settlement)."""
    here, there = place_of(w, a), place_of(w, b)
    return here is not None and there is not None and road_days(w, here, there) == 0


def missing_from(w: World, asker: str, asked: str, at: Optional[str]) -> list:
    """v17 M.D3: `[(person, why)]` for each of two people who cannot now meet as they were to in the settlement `at`: `dead`, or `elsewhere`. `[]` where they can."""
    gone = [(who, "dead") for who in (asked, asker) if who not in w.persons]
    if gone or stand_together(w, asker, asked):
        return gone
    return [(who, "elsewhere") for who in (asked, asker) if home_settlement(w, who) != at]


def lapse_reads(missing: list) -> tuple:
    """v17 M.D3: what `approach.lapsed` says: who was missing and why, and of the dead that they are."""
    return tuple(o for who, why in missing
                 for o in (Observation(who, APPROACH_LAPSED, why), *((Observation(who, "exists:Person", 0),) if why == "dead" else ())))


# -- COURTS BY DAY (v17 M.D6) ------------------------------------------------
# A `Date` carries whom its caller called (`called`, himself first, `caller`) beside its day. Who has heard, who can come and who came is worked out here and stored nowhere.
COURT_DAYS = VERB_TABLE["determine"].days          # what a sitting takes of whoever attends


def in_court(w: World, pid: str, venue: Optional[str], places: Optional[dict] = None) -> bool:
    """Does `pid` stand where a court at `venue` sits: in its settlement, or, for a court of a wider place, anywhere in it. `places`: where everyone stood on another day."""
    at = place_of(w, pid, places)
    if at is None or venue is None:
        return False
    town = settlement_at(w, at)
    return venue in ancestry(w, at) or (town is not None and town == settlement_at(w, venue))


def court_of(w: World, matter: Optional[str]) -> Optional[str]:
    """Where `matter` is heard: the court it is before (`sits_at`), else where the matter waits (`waits_at`)."""
    return sits_at(w, matter) or waits_at(w, matter)


def bench_present(w: World, bench: list, matter: Optional[str]) -> list:
    """Those of `bench` who are where `matter` is heard. A seat's electorate is asked for no presence: it sits wherever its members stand (`judging_set`) [ASSUMPTION; Jordan to correct]."""
    if petitioned_seat(w, matter) is not None:
        return list(bench)
    return [pid for pid in bench if in_court(w, pid, court_of(w, matter))]


def sits_at(w: World, matter: Optional[str]) -> Optional[str]:
    """v19 COURT: the court `matter` is before -- the one its docket item stores, else the venue of the sitting it is dated to; `None` for a matter before no court."""
    return stored_court(w, matter) or next((v for v in (slot_venue(w, d) for d in docketed(w, matter)) if v is not None), None)


def public_of(w: World, court: str, matter: str) -> list[str]:
    """v19 COURT: THE PUBLIC OF A TRIAL, read from the court's room and not the accused's: whoever stands in the town the court sits in; for a court of a wider place, in the towns where its judges stand
    [ASSUMPTION; Jordan to correct: a wider court has no one room, and its whole land is not in it]."""
    town = settlement_at(w, court)
    towns = ({town} if town else {settlement_at(w, place_of(w, j)) for j in judging_set(w, court, matter) if in_court(w, j, court)}) - {None}
    return [x for x in w.persons if settlement_at(w, place_of(w, x)) in towns]


def enemy_on_road(w: World, pid: str, road, but: tuple) -> Optional[str]:
    """THE FIRST PERSON HOLDING A PLACE ON `road` WHOSE FACTION IS AT WAR WITH `pid`'s, passing over `but`; `None` on a road with no such holder. Asked of a letter's road (`loop/witness.py::letter_taker`, NOTICE/4)
    and of a ride's (`loop/effects_migration.py::_delay_reason`, D7)."""
    ours = faction_of(w, pid)
    for place in road:
        held = governing_hold(w, place)
        holder = held.subject if held is not None else None
        theirs = faction_holding(w, holder) if holder in w.persons and holder not in but else None
        if ours and theirs and at_war(w, ours, theirs):
            return holder
    return None


def bringer_of(w: World, matter: Optional[str]) -> Optional[str]:
    """WHO BROUGHT THE DOCKETED `matter`, a person the world holds, else `None`: the `accuser` its case file names (`case_file_for`; S-R04.c3.04: `open_case` writes the opener), else, for a carried petition
    (its own case file, which names no accuser), the person who holds it (`hold_force`: the petitioner holds his petition, #453). A matter on no docket, or a file nobody holds, has none."""
    filed = case_file_for(w, matter)
    if filed is None:
        return None
    said = w.records[filed].subject_matter
    named = said.get("accuser") if isinstance(said, dict) else None
    if named is None:
        held = hold_force(w, filed)
        named = held.subject if held is not None else None
    return named if named in w.persons else None


def court_over(w: World, did: str, now: Optional[tuple] = None) -> bool:
    """v19 COURT: HAS THE COURT `did` CLOSED, or sat out its days as of `now` (`(season, day)`; else the last day folded). A matter it did not dispose of waits for another court to be called, save one the court
    adjourned or held over, which has moved to that court's new day (`loop/effects_information.py::_held_over`). [ASSUMPTION; Jordan to correct: a matter nobody could rule on waits for another call]"""
    d = w.dates[did]
    if d.get("closed"):
        return True
    if not d.get("fired"):
        return False
    if now is None:
        now = (w.tick, max(w._kept_days, default=FIRST_DAY))
    return day_after(w.fixtures, (d["due_at"], due_day(d)), COURT_DAYS) <= now


def undrawn(w: World, item: dict, now: Optional[tuple] = None) -> bool:
    """Is docket `item` on no court that is still to sit or sitting: it has no date, or its court is over (`court_over`)."""
    return item.get("date") not in w.dates or court_over(w, item["date"], now)


def list_waits(w: World, did: str, lapsing: set) -> bool:
    """v19 COURT: is any matter still on the court `did` -- a docket item dated to it that names a person."""
    return any(d.get("date") == did and _is_person_id(w, d.get("matter")) and id(d) not in lapsing for d in w.docket)      # `lapsing`: MATTER runs after CALENDAR and takes these


def waiting_matters(w: World, venue: Optional[str]) -> list[str]:
    """v19 COURT: THE MATTERS THAT WAIT FOR A COURT AT `venue`: each person whose docket item is on no court (`undrawn`), whose matter may be heard there (`courts_over`) and who is on no court's list still to sit."""
    if venue is None:
        return []
    return list(dict.fromkeys(d["matter"] for d in _unlisted_items(w) if venue in courts_over(w, d["matter"], waits_at(w, d["matter"]))))


def _unlisted_items(w: World) -> list[dict]:
    """v19 COURT: the docket items that name a person, are on no court (`undrawn`) and on no court's list still to sit."""
    listed = {m for d in w.dates.values() if not d.get("fired") for m in d.get("list", ())}
    return [d for d in w.docket if _is_person_id(w, d.get("matter")) and d["matter"] not in listed and undrawn(w, d)]


def called_to(w: World, venue: Optional[str]) -> list[str]:
    """Whom a court at `venue` calls (v19 COURT, D2: the list is the summons): its bench, each person whose matter waits to be heard there (`waiting_matters`), and whoever brought it (`bringer_of`).
    An elected matter's bench is its electorate (`judging_set`)."""
    waiting = waiting_matters(w, venue)
    electors = [x for m in waiting if petitioned_seat(w, m) is not None for x in judging_set(w, venue, m)]
    return list(dict.fromkeys([*judging_set(w, venue), *electors, *waiting, *(b for m in waiting if (b := bringer_of(w, m)) is not None)]))


def tried_before(w: World, p: Person, hearings: tuple) -> tuple:
    """ED-SC-0105: OF THE PERSONS `p` MAY HEAR NOW (`hearings_before`), THOSE BEFORE THEM AS A BROUGHT CASE: filed at a court (`stored_court`), dated to a called sitting of that court, and brought by another
    (`bringer_of`). Judging such a one is the office's duty and no attack on a fellow officer (`decision/options.py`'s duty decline lets it through; `_eff_determine` then asks that the matter was spoken to)."""
    return tuple(m for m in dict.fromkeys(m for m, _seat, _paper in hearings) if bringer_of(w, m) not in (None, p.id) and (at := stored_court(w, m)) is not None
                 and any(w.dates.get(d.get("date"), {}).get("venue") == at and "list" in w.dates[d["date"]] for d in docketed(w, m)))


def spoken_to(w: World, matter: str) -> bool:
    """ED-SC-0105: has a speech on `matter` been made since the day its court opened (a row of `FILING_VERBS`, emitted and not refused)."""
    d = next((w.dates[i["date"]] for i in docketed(w, matter) if "list" in w.dates.get(i.get("date"), {})), None)
    if d is None:
        return False
    opened = (d["due_at"], due_day(d))
    kinds = tuple(k for v in sorted(FILING_VERBS) for k in VERB_TABLE[v].emits)
    return any((e.emitted_at, e.day or FIRST_DAY) >= opened and any((a := w.acts.get(c)) is not None and a.verb in FILING_VERBS and subject_of(a) == matter for c in e.causes) for _, e in w.log.of_kinds(kinds))


def _heard_of_court(w: World, pid: str, did: str) -> bool:
    """Did word of the court `did` reach `pid`: he called it, or his own ledger holds it."""
    p = w.persons.get(pid)
    return w.dates[did].get("caller") == pid or (p is not None and any(tells_of_sitting(w, c, did) for c in p.ledger))


def _room_allows(w: World, judge: str, matter: str) -> bool:
    """v19 COURT: WHAT THE ROOM ASKS BEFORE `judge` MAY RULE ON `matter`, beside his seat and his presence -- asked by `determine`'s `sitting` conjunct and by no warrant or pardon:
      * where the matter is on a called court's list, word of that court reached the man it is about (`_heard_of_court`); told and staying away, he is ruled on the papers. A date nobody called asks nothing;
      * and of whoever brought it: standing there, or holding word of it;
      * a second person stands where the court sits -- another judge of its bench, the man it is about, or whoever brought it (A-139: a judge alone decides nothing);
      * and a judge who brought the case does not rule it while another judge of it who can sit at that court stands there.
    [ASSUMPTION; Jordan to correct: "in the room" is standing where the court sits (`in_court`), as the bench is already counted; a man in the town who did not come counts.]"""
    did = next((d["date"] for d in docketed(w, matter) if "called" in w.dates.get(d.get("date"), {})), None)
    if did is not None and not _heard_of_court(w, matter, did):
        return False
    if did is not None and w.dates[did].get("adjourned_from") and not w.dates[did].get("fired"):
        return False      # v19 COURT: an adjourned matter is not ruled on before its new day comes
    court, bringer = court_of(w, matter), bringer_of(w, matter)
    if did is not None and bringer not in (None, judge) and not (in_court(w, bringer, court) or _heard_of_court(w, bringer, did)):
        return False
    row = (docketed_row(w, matter) or {}).get("id")
    judges = [x for x in bench_present(w, judging_set(w, court, matter), matter) if x not in (judge, matter)]
    if judge == bringer:
        others = judges if did is None else [x for x in judges if any(k == did for k, _ in courts_of(w, w.persons[x], (w.dates[did]["due_at"], due_day(w.dates[did]))))]
        if any(may_determine(w, x, s.id, matter, row) and sits_over(w, s, court) for x in others for s in bench_seats(w, w.persons[x])):
            return False
    return bool(judges) or any(x is not None and x != judge and in_court(w, x, court) for x in (matter, bringer))


def road_to_sitting(w: World, at: Optional[str], venue: Optional[str]) -> tuple:
    """`(days, town)`: THE ROAD FROM `at` TO A COURT AT `venue`. A court of a wider place hears whoever stands anywhere in it (`in_court`), and nobody rides to a territory or a duchy itself (`arrival_only`): he goes
    to the nearest of its towns by days, then by id. `days` is `None` where every road is blocked."""
    roads = [(n, town) for town in _towns_of(w, venue) if (n := road_days(w, at, town)) is not None] if at is not None else []
    return min(roads, default=(None, venue))


def earliest_sitting(w: World, caller: str, venue: Optional[str], now: tuple, called: list) -> tuple:
    """THE EARLIEST LAWFUL DAY of a court `caller` calls at `venue` on `now`: for each one called, the day the summons is with him, then the opening of the next stretch, when he next
    chooses, then his road; the latest of these. Whoever is on a road, held, or at long work somewhere else is called and not waited for. The caller is reckoned as one who has heard."""
    fx, ready = w.fixtures, []
    here = place_of(w, caller)
    for pid in dict.fromkeys([caller, *called]):
        p = w.persons.get(pid)
        at = place_of(w, pid) if p is not None else None
        if at is None or in_custody(p.tenures) or (held_in_place(w, pid) and not in_court(w, pid, venue)) or (pid != caller and (u := at_work(w, p)) is not None and not in_court(w, pid, venue)):
            continue
        rides, goes = road_days(w, here, at, "rider"), 0 if in_court(w, pid, venue) else road_to_sitting(w, at, venue)[0]
        if rides is None or goes is None:
            continue                                        # no road brings him
        ready.append(day_after(fx, next_opening(fx, day_after(fx, now, rides)), goes))
    return max(ready, default=next_opening(fx, now))


def tells_of_sitting(w: World, c, did: str) -> bool:
    """Is claim `c` word of the court `did`: of its calling, or of a court it was adjourned from (v19 COURT: word of a court is word of its new day). [ASSUMPTION; Jordan to correct: an adjournment is not told again]"""
    return c.predicate == SCHEDULED_KIND and (c.subject == did or c.subject in w.dates[did].get("adjourned_from", ()))


def first_court_day(w: World, caller: str, lawful: tuple) -> tuple:
    """The first day from `lawful` on which `caller` has the days of a sitting free (`(season, day)`): the one reckoning, for a court he calls and for one he adjourns."""
    return first_free(w.fixtures, booked_days(w).get(caller, set()) | days_called(w, caller), lawful, COURT_DAYS)


def opening(w: World) -> tuple:
    """`(season, day)` this stretch opened on: the one after the last day anything was folded on. Asked at DELIBERATE."""
    return next_opening(w.fixtures, (w.tick, max(w._kept_days))) if w._kept_days else (w.tick, FIRST_DAY)


def courts_of(w: World, p: Person, now: Optional[tuple] = None) -> list[tuple]:
    """`[(date id, (season, day)), ...]`, THE SITTINGS `p` WAS CALLED TO, HAS HEARD OF, AND WILL BE AT, from `now` on (the stretch's opening at DELIBERATE; the day itself while days are folded): those three days are promised. He goes where he can still arrive in time;
    one that falls on days he has promised already, or on those of a court he heard of first, he does not attend; nor any other than where he works while long work holds him."""
    fx, now, out = w.fixtures, opening(w) if now is None else now, []
    called = [(did, d) for did, d in w.dates.items() if p.id in d.get("called", ()) and not d.get("closed") and (d["due_at"], due_day(d)) >= now]
    if not called or in_custody(p.tenures):
        return out
    called = [(did, d) for did, d in called if not held_in_place(w, p.id) or in_court(w, p.id, d["venue"])]       # WOUNDS: from their bed they attend only where they lie
    taken = set(booked_days(w).get(p.id, ()))
    heard = []
    for did, d in called:
        told = min(((c.when, c.lap) for c in p.ledger if tells_of_sitting(w, c, did)), default=None)
        if told is not None:
            heard.append((told, (d["due_at"], due_day(d)), did, d["venue"]))
    u, at = p.under_way, place_of(w, p.id)
    for _told, when, did, venue in sorted(heard):
        if u is not None and u.place is None:
            comes = u.until <= when and u.to is not None and (venue in ancestry(w, u.to) or settlement_at(w, u.to) == settlement_at(w, venue))
        elif in_court(w, p.id, venue):
            comes = True
        else:
            road = road_to_sitting(w, at, venue)[0]
            sets_out = first_free(fx, taken, _last_opening(w, now, road, when), 1) if road is not None else None
            back = min((day for day in taken if day > when), default=None)          # what he has promised already is here, and he must be back for it
            comes = (sets_out is not None and at_work(w, p) is None and day_after(fx, sets_out, road) <= when and not any(sets_out <= day <= when for day in taken)
                     and (back is None or day_after(fx, when, COURT_DAYS + road) <= back))
        days = span(when, COURT_DAYS)
        if comes and not days & taken:
            taken |= days
            out.append((did, when))
    return sorted(out, key=lambda x: x[1])


def _last_opening(w: World, now: tuple, road: int, when: tuple) -> tuple:
    """The last opening of a stretch, from `now` on, at which whoever sets out on a road of `road` days is there by `when`; `now` where there is none."""
    while day_after(w.fixtures, nxt := next_opening(w.fixtures, now), road) <= when:
        now = nxt
    return now


def leaves_for_court(w: World, p: Person, courts: list) -> Optional[str]:
    """The town `p` must set out for in this stretch to be at a court (`road_to_sitting`), or arrive too late if he waits for the next; `None` where he need not."""
    now = opening(w)
    for did, when in courts:
        venue = w.dates[did]["venue"]
        if p.under_way is not None or in_court(w, p.id, venue):
            continue
        road, town = road_to_sitting(w, place_of(w, p.id), venue)
        if _last_opening(w, now, road, when) == now:
            return town
    return None


def days_called(w: World, pid: str) -> set:
    """The days of every sitting that `pid` was called to, whether or not he has heard."""
    return {day for d in w.dates.values() if pid in d.get("called", ()) and not d.get("closed") for day in span((d["due_at"], due_day(d)), COURT_DAYS)}


def courts_called(w: World, pid: str) -> int:
    """How many of `pid`'s five meetings of this season are courts he called: those still to sit, and those he came to."""
    now = opening(w)
    return sum(1 for d in w.dates.values() if d.get("caller") == pid and d["due_at"] == w.tick and not d.get("closed")
               and ((w.tick, due_day(d)) >= now or in_court(w, pid, d["venue"], w.places_at(due_day(d)))))


def court_day(w: World, matter: Optional[str], courts: list) -> Optional[int]:
    """The day of the season on which `matter` is heard at one of `courts` (`courts_of`), `None` where it waits before none of them."""
    days = dict(courts)
    return next((days[d["date"]][1] for d in docketed(w, matter) if d.get("date") in days), None)


def booked_days(w: World) -> dict:
    """v17 M.D3: `{person: {(season, day), ...}}`, the days each has promised to a meeting not yet held. A cohort that is asked is many people and gives no day (`settle_requests`)."""
    out: dict = {}
    for b in w.booked:
        for who in (b["asker"], b["asked"]):
            out.setdefault(who, set()).update(span((b["season"], b["day"]), b["days"]))
    return out


def upkeep_of(w: World, office_id: str) -> int:
    """`Office.upkeep`'S READER -- plan position `17b` (the ratified `04
    §B.7` `Seat := ( …, upkeep, dates[], exists )` declares the field). WHAT THIS SEAT PAYS EACH PERSON
    OBLIGED TO IT, PER TERM: the seat's own declared amount, or the fixture `default_upkeep`
    (`H-158`) when it declares none. The ONE place that fallback is read, so no caller carries a
    number of its own -- `_eff_transfer` asks it to count how many obligees a payment covers.

    `F.18` is the gap it answers: *"upkeep's source -- 'out of the office's stake', and `stake` was
    retired ... no economic pressure on any office. A MATTER payment would be a fourth clock, so the
    repair is a verb."* The verb is the existing `transfer` (the plan's Contradiction-1 box, and the
    retirement plan's G2: *"treasury = `Rung.stores` at the office's own rung; payment = the
    existing `transfer` verb"*), so this Query supplies the amount and nothing moves on its own.

    ⚠ UNITS OF WHATEVER MATTER THE PAYING `transfer` CARRIES -- A LIMIT, STATED. `04 §B.7` names the
    field and no document names its matter kind, so a grain payment and a salt payment count alike
    here. Keying upkeep by kind (`{grain: 2}`) would need a kind nobody has ruled and a second
    schema for one Seat field; the int is the smallest type that makes a payment countable, and
    `H-158`'s row carries the kind question rather than this body deciding it."""
    TRACE.query("upkeep_of", "resolver")
    off = w.offices[office_id]
    if off.upkeep is not None:
        return off.upkeep                 # `Office.__post_init__` already refused a bad declaration
    v = w.fixtures.get("default_upkeep")
    # THE FIXTURE GETS THE SAME REFUSAL THE FIELD DOES, here at its one reader: a sweep arm of `0.5`
    # or `-1` would otherwise count fractional or negative obligees and renew a number nobody set.
    if isinstance(v, bool) or not isinstance(v, int) or v < 0:
        raise Forbidden(
            f"fixture default_upkeep is {v!r}", "ARCH §B.7",
            needs="a whole, non-negative amount per obligee per term (H-158's sweep is 0 / 1 / 3)",
            law="ARCH §B.7 / F.18 -- upkeep counts how many obligees a payment covers; "
                "`Office.__post_init__` refuses the same value on the field")
    return v


def ambitions(w: World, p: Person, at: Optional[int] = None) -> list:
    """WHAT THIS PERSON IS COMMITTED TO AS AN OUGHT: the Proposition ids on `p`'s own LIVE `commit`
    edges whose Proposition (looked up in `w.propositions`) is mood OUGHT, in the order the edges
    were opened, each once. Plan position `17`; `R-06`'s *"a READ over it"*. A belief is a `commit`
    to an OUGHT, not a field (`04` PART D row 44), so this READS the edge and keeps nothing: it is
    computed when asked and never stored. `at` reads the edges as they stood in that season,
    released since or not (`harness/spans.py`); every decision passes none and reads the live ones.

    ⚠ IT LIVES HERE, NOT IN `person_q`, BECAUSE IT READS A STORE. A `commit` edge's object is only
    an id, and the same edge kind also binds a person to a faction, a treaty and a WAR, so the edge
    cannot say whether it is an ambition; the Proposition's MOOD can, and the Proposition is in
    `w.propositions`. `04` §A.2 admits a `PersonInterior` snapshot only (no store handle) to
    `person_q`, and admits any store, via `World`, to this module.
    It reads only the keys `p`'s own edges name and never enumerates the store.

    ⚠ FACTION MEMBERSHIP IS NOT A HOLDS THAT THE MOOD FILTERS OUT, FOR SIX OF THE NINE FACTIONS.
    `boot/realm.py` mints each creed as an OUGHT Proposition (Jordan, 2026-09-13, *"Faction
    creed as an ought: sure"*, subject the faction's authored leader) and membership is a `commit`
    to it, so `ambitions` DOES return a member's `fac_*` creed. Only the three factions with no leader or
    template in canon (`Guilds`, `Schoenland`, `faction x`) keep HOLDS and are filtered by mood -- and `Altonia`
    (v9 IN-36), which has a head and no template, in a `foreign=True` world.

    ⚠ ONE OWNER OF *"a live `commit` to an OUGHT"*. `questions_for`'s Q4 source reads this rather
    than restating it, so the ambition mechanism `R-06` names exists once. A proposition id that is
    not in `w.propositions` is NOT an ambition (absent is the refusal, not a default); an ended edge
    (`until` set) is not one either; two live edges to one Proposition are one ambition. No TRACE
    row is written: `TRACE.query` rows are folded into the committed `runs/TRACE.txt` per call, and
    Q4 calls this once per person per deliberation."""
    out: list = []
    for t in p.tenures:
        held = t.live if at is None else t.since <= at and (t.until is None or at <= t.until)
        if t.kind != "commit" or not held or t.object in out:
            continue
        prop = w.propositions.get(t.object)
        if prop is not None and str(prop.mood).upper() == "OUGHT":
            out.append(t.object)
    return out


def goal_referents(w: World, p: Person, prop) -> tuple:
    """WHO OR WHAT AN AMBITION IS ABOUT, read when the question forms (v9 IN-67, A-31 / ED-IN-0293
    (8)) -- THE ONE OWNER Q4 asks instead of `(prop.subject,)`, and `attention_key`'s tier 0 with it,
    so a goal's tier-0 claims are about its referents and never about the id of a seat. `()` forms no
    question (`boot/realm.py`'s rule, *an OUGHT about nobody is not a motive*, now at read).

    The Proposition's id IS the goal's id (`data/goals.py`, the row mints it), so a Proposition no goal
    names -- every creed, tie and want, and every Proposition a goal row does not mint -- reads
    `(prop.subject,)`. A goal reads by the kind of its `object:` (`_goal_referents`):

      * `person`, `rung` -> `(prop.subject,)`: seeding (IN-68) minted the Proposition about them;
      * `seat_holders` -> the persons `p`'s OWN ledger names as holding any listed seat (`person_q.holders_named`,
        in seat order), so the referent FOLLOWS A SUCCESSION once he has heard of it, and a seat he has heard
        nothing of names nobody;
      * `deed_doers` -> `person_q.deed_doers` over `p`'s OWN ledger (its three forms; `against: <goal>`
        takes that goal's referents, resolved by this same read);
      * `orientation` -> `()`: a pure condition has no referent, and mints no Proposition.

    ⚠ `seat_holders` READS THE ASKER'S OWN CLAIMS, NOT THE WORLD (v12 B11.08, `08_FI_01` R-02). It was a world read -- whoever
    sat on a throne `p` may never have been told of -- on the ground that ED-IN-0292 (2) took that precedent for `vacancies`;
    that row (ED-IN-0292's last, A1-02) was answered the other way: a vacancy, like a holder, reaches a person as a claim deposited
    through the channels, not as a world stamp. What the ledger holds at build is `boot/realm.py::seed_seat_news`'s, so the
    realm does not start blind. It may name a man who no longer holds the seat; the fold refuses him. `deed_doers` reads
    nothing of the world either.

    No TRACE row is written (`ambitions`' reason): Q4 calls this once per ambition per person."""
    goal = _goals.goal(prop.id, w.fixtures)
    if goal is None:
        return (prop.subject,)
    return _goal_referents(w, p, goal, prop, frozenset())


def _goal_referents(w: World, p: Person, goal, prop, path: frozenset) -> tuple:
    """`goal_referents` for a loaded `goal` whose Proposition is `prop` (None if the world minted none);
    `path` the goal ids on the way down. ⚠ `against:` NAMES ANOTHER GOAL, whose referents are themselves
    computed, and
    the loader does not refuse a cycle among them (A against B, B against A): a goal met twice on the
    path yields `()` -- the looping goal has no referent -- so the read terminates. A target goal with
    no Proposition in the world has no subject: `person`/`rung` read `()` for it, the other kinds need
    none."""
    if goal.id in path:
        return ()
    obj, kind = goal.object, goal.object["kind"]
    subject = prop.subject if prop is not None else None
    if kind in ("person", "rung"):
        return (subject,) if subject is not None else ()
    if kind == "seat_holders":
        # The Office ids seeding recorded (`Proposition.scope`; since v10 CP-T02-02 a seat a row stands for
        # is built under that row's id, so the scope is the listed ids; a seat with no row keeps its slug);
        # a world that minted no scope reads the listed ids as Office ids.
        seats = tuple(prop.scope) if prop is not None and prop.scope else tuple(obj["seats"])
        # v12 B11.08 (`08_FI_01` edit 2, R-02): THE PERSONS HIS OWN CLAIMS NAME AS HOLDING A LISTED SEAT, in seat order, each once --
        # `person_q.holders_named`, never the live `hold`s. A man who has not heard a seat changed hands is still aimed at its old holder
        # (the fold refuses what no longer holds); one who has is aimed at the new.
        return _persons_named(w, dict.fromkeys(h for s in seats for h in holders_named(p.ledger, s)))
    if kind != "deed_doers":
        return ()
    against = ()
    if "against" in obj:
        target = _goals.goal(obj["against"], w.fixtures)
        if target is not None:
            against = _goal_referents(w, p, target, w.propositions.get(target.id), path | {goal.id})
    return deed_doers(p.ledger, obj, p.id, against)


def current_stage(w: World, p: Person, ambition, weigh=None) -> Optional[dict]:
    """WHERE `p` STANDS ON AN AMBITION'S STAGES, READ FROM WHAT HE HOLDS (CL-THRUST B3.1, R1): for each
    referent of the ambition (`goal_referents`), the FIRST stage of its `goal_stages` row whose `predicate`
    is not TRUE of that referent -- `{referent: Stage}`, in the referents' order, a referent that has
    passed every stage absent. `None` where nothing is left to climb: the ambition has no `goal_stages`
    row (every shipped ambition today), it names no referent, or every referent has passed every stage.
    `ambition` is a Proposition id, as `ambitions(w, p)` returns it (the goal's id, `data/goals.py`); an
    id with no Proposition in `w.propositions` is no ambition and reads `None`, `ambitions`' refusal.

    COMPUTED WHEN ASKED AND STORED NOWHERE (`ambitions`' discipline): no stage counter, no progress
    field, no TRACE row (Q4 calls `goal_referents` once per ambition per person, and so would this).
    ITS ONE CALLER IS `open_stages` (CL-THRUST B3.2, R2), which `stage_referents` (the question's classed
    referents) and `attention_key`'s `salience` (the stage's pursuits) both read.

    ⚠ PERSON-SIDE, AND THAT IS THE POINT (AX-2): the stage's cell is evaluated through `data/requires.py::
    evaluate` against `LedgerReader(p.ledger)` -- the reader `epistemic.belief_contradicts` asks the same
    cells of -- never `WorldReader`. A person acts on what he BELIEVES his progress is: a stage the world
    satisfies and his ledger does not hold reads as not passed, and a false belief that it is passed
    reads as passed (a story, not a defect). The binding is `binding_of(p.id, {"subject": referent})`:
    `subject := the referent`, and `actor := p.id` because a relation cell (`held_by`) needs both. An
    operand a cell names that the binding does not carry reads UNKNOWN. ⚠ UNKNOWN IS NOT TRUE: a stage
    is passed only on a cell that evaluates to TRUE, so a ledger with no claim on the cell's predicate
    leaves the stage open (`belief_contradicts` declines a candidate on known-FALSE alone; a stage is
    passed on known-TRUE alone). B09.07 `weigh`: the closure the ONE comparator reads his ledger by
    (`queries/person_q.py::ledger_weigh`, a closure the caller builds and passes in, as
    `LedgerReader` takes it), handed to the reader, so the stage he thinks he has passed is the belief he acts on and says.
    `None` is the plain comparator. It comes from `open_stages`, its one caller; `open_stages`' own callers
    (`stage_referents`, `attention_key`) pass none yet -- the shipped state has no `goal_stages` row, so this reader is
    dormant, and where the season loop would supply the closure is B09.07's open question.

    ⚠ A STAGE ASKING `claim.held` (an `own_ledger` cell) CAN NEVER BE PASSED HERE: `LedgerReader.read`
    answers a stem from a claim whose predicate IS that stem and WITNESS deposits no `claim.held` claim
    (`LEDGER_DERIVED_STEMS`): it reads UNKNOWN for everyone, and so does not pass. The loader
    (`data/goals.py::_predicate`) therefore refuses the form, so no stage can be authored over it."""
    goal = _goals.goal(ambition, w.fixtures)
    prop = w.propositions.get(ambition)
    if goal is None or goal.stages is None or prop is None:
        return None
    reader = _reader_at(w, p.ledger, weigh)
    out: dict = {}
    for referent in goal_referents(w, p, prop):
        if referent is None:
            continue
        binding = binding_of(p.id, {"subject": referent})
        for stage in goal.stages.stages:
            if evaluate(stage.predicate, reader, binding).value is not True:
                out[referent] = stage
                break
    return out or None


def believed_met(w: World, p: Person, ambition) -> bool:
    """B10.71 (U5a `CHAR` owed amendments §3 (a)): DOES `p` BELIEVE THE AMBITION MET -- his OWN ledger reads every stage of
    its `goal_stages` row as passed, for every referent (`current_stage` reads `None` with a row and a referent: nothing
    left to climb). A want with no row has no content a ledger can read, so it reads `False` and Q4 is unchanged for it;
    so does one naming no referent (nothing is passed on nobody). Person-side (`current_stage`'s reader), so a want he
    believes met that the world does not hold met reads `True`: a false belief at work, which the source intends. It
    stands BESIDE `aim_state`, which reads the world (a rung its org holds), and neither reads the other. Stored nowhere."""
    goal = _goals.goal(ambition, w.fixtures)
    prop = w.propositions.get(ambition)
    if goal is None or goal.stages is None or prop is None:
        return False
    return any(r is not None for r in goal_referents(w, p, prop)) and current_stage(w, p, ambition) is None


def opens_mandatory(w: World, p: Person, ambition) -> bool:
    """B10.71 (A-47): IS `p`'S QUESTION ON THIS AMBITION ONE HE MAY NOT PASS OVER FOR ANOTHER -- its `goal_stages` row says
    `opens: mandatory` and, for some referent, the stage `current_stage` stands him on is the row's LAST. `False` for an
    ambition with no row, a row that opens `ordinary`, a person who has not reached the last stage, and one who has passed
    it (that is `believed_met`: no question is raised). It reads where he stands and chooses no act."""
    goal = _goals.goal(ambition, w.fixtures)
    if goal is None or goal.stages is None or goal.stages.opens != _goals.OPENS_MANDATORY:
        return False
    cur = current_stage(w, p, ambition)
    return cur is not None and any(s.id == goal.stages.stages[-1].id for s in cur.values())


def _aim_held_by_org_member(w: World, goal) -> bool:
    """`rung`'s aim rule: the goal's rung is governed (`governing_hold`, the nearest held rung at or above it) by a
    person committed to the goal's organization's faction (`faction_holding`, the one owner of *which faction a person
    coheres under*; `data/goals.py::org_faction` the org's faction). A faction held by `None` (no commit, or two) or
    an org with no faction is never met. The two readers `endings_reached` and the march path already share."""
    t = governing_hold(w, goal.object["rung"])
    fac = _goals.org_faction(goal.org_kind, goal.org)
    return t is not None and fac is not None and faction_holding(w, t.subject) == faction_prop_id(fac)


#: `rosters.yaml: goal_object_kinds.aim` names a rule per kind; these are the rules. A rule is a predicate over
#: `(w, goal)` and reads live `hold`s, `commit`s and the `contain` walk `governing_hold` takes (T-a): nothing stored,
#: so a rung lost un-meets the aim.
AIM_RULES = {"held_by_org_member": _aim_held_by_org_member}


def _aim_rule(rule):
    """`AIM_RULES[rule]`, or REFUSED: a kind's aim rule is a named rule of `AIM_RULES` (the one raise site)."""
    if not isinstance(rule, str) or rule not in AIM_RULES:
        raise Unspecified(
            f"rosters.yaml: goal_object_kinds.aim names the rule {rule!r}", "rosters.yaml -- goal_object_kinds.aim",
            needs=f"one of {sorted(AIM_RULES)}", law="CP-T02-03 -- a kind's aim rule is a named rule of world_q.AIM_RULES")
    return AIM_RULES[rule]


def check_aim_rules() -> None:
    """REFUSED AT IMPORT (04 §B.13: a declared value that reaches no code is refused at load, not at the first
    ask): every rule `rosters.yaml: goal_object_kinds.aim` names is a rule of `AIM_RULES`. `data/goals.py::_aim_kinds`
    checks the kind side at parse; the rule side is here because `AIM_RULES` is a `queries/` fact `data/` cannot
    import, as `state/gate.py::check_successions` does for `SUCCESSIONS`. Callable again so a test can watch it refuse."""
    for rule in roster_map("goal_object_kinds", "aim").values():
        _aim_rule(rule)


check_aim_rules()


def aim_state(w: World, p: Person, prop) -> str:
    """CP-T02-03 (B10-09; v10 AM-B-09, which narrowed the home to rung goals): `"met"` or `"open"` for the ambition
    `prop` (a Proposition, as `questions_for` reads it) -- whether it still has work. `"met"` only where the goal's
    object kind has a row in `rosters.yaml: goal_object_kinds.aim` (`rung` alone) and that kind's rule holds; EVERY
    OTHER KIND, and every Proposition no goal names (a creed, a tie, a want), is `"open"`. There is no `"breached"`:
    a vacated seat reaches a person as `tenure.closed` (CP-T02-01), not as a state of the aim.

    `p` is the asker; the shipped rule reads the world, AND (v12 B11.08, `08_FI_01` edit 4) `"met"` ALSO NEEDS THE ASKER TO HAVE HEARD: the
    rung's governing holder is among `person_q.holders_named(p.ledger, rung)`. He keeps working until he hears. No state is stored and
    no TRACE row is written
    (Q4 asks once per ambition per person, `goal_referents`' reason). AX-6 clause 3: the rule reads live edges and
    is undone by an act (a rung lost), so it is not monotone in the ended-edge set. An unknown rule name REFUSES."""
    goal = _goals.goal(prop.id, w.fixtures)
    if goal is None:
        return "open"
    rule = roster_map("goal_object_kinds", "aim").get(goal.object["kind"])
    if rule is None or not _aim_rule(rule)(w, goal):
        return "open"
    governing = governing_hold(w, goal.object["rung"])
    if governing is None:
        return "open"
    # HEARD: his own live `hold` on the very rung that governs (a man knows his own lands, R-03: an own-edge read), else his own claims name its
    # holder (`holders_named` over the GOVERNING hold's object -- `governing_hold` walks `ancestry`, so that is the goal's rung or one above it).
    own = governing.subject == p.id
    return "met" if own or governing.subject in holders_named(p.ledger, governing.object) else "open"


# A `deed_doers` goal's referents are the doers it acts AGAINST: every authored form names them so --
# "threats" (`against:`), "corruption" (`kinds:`), "heresy" (`engaging:`) -- and the row carries no
# `stance:` of its own. So a goal engaging a pole without a `stance:` takes the opposed side.
# [ASSUMPTION; medium; Jordan to correct -- v9 IN-70; revert: a goal with no `stance:` engages no side,
# and the affiliation term reads 0 for every authored faction.]
_DEED_DOERS_SIDE = -1


def engaged_poles(faction: str, fx=None) -> tuple:
    """THE AFFILIATION POLES A FACTION'S OWN GOALS ENGAGE, and the side each takes: `((affiliation,
    sign), ...)` in `goals.yaml` order, one pair per goal (v9 IN-70's affiliation term). A goal engages
    a pole when its `object:` is a `deed_doers` naming it (`engaging: <affiliation>`, IN-67's form); its
    side is the goal's `stance:` where authored, else `_DEED_DOERS_SIDE`. `faction` is the faction's
    NAME, as `goals.yaml`'s `org: {faction: ...}` and `data/goals.py::expected` key it; its bodies' and
    seats' goals are theirs, not the faction's (`expected`'s scope). Then the faction's creed poles
    (`rosters.yaml: factions.creed.poles`, B38.14), in roster order, each pair not already present; a faction
    with none reads the goal pairs alone. [ASSUMPTION; medium; Jordan to correct; revert: drop the `creed`
    pairs, the goal pairs alone]. Reads the one goals loader; no World. `fx` (B47.08): the world's `Fixtures`, whose drawn Tension rows are its goals too
    (`data/goals.py::world_rows`)."""
    pairs = tuple((g.object["engaging"], g.stance if g.stance is not None else _DEED_DOERS_SIDE)
                  for g in _goals.world_rows(fx)
                  if (g.org_kind, g.org) == ("faction", faction)
                  and g.object["kind"] == "deed_doers" and "engaging" in g.object)
    return pairs + tuple(pair for pair in (FACTION_CREED.get("poles") or {}).get(faction, {}).items() if pair not in pairs)


#: B21b.08 (CP-T09-01): THE INDIFFERENCE POINT, NAMED ONCE -- `opinion_of`'s zero, every term's midpoint (`person_q.opinion`). The one sign test
#: three readers share: IN-70's gate (`opinion_referents`: below it turns `p` toward a doer's faction), the leave body (`leave_referents`: his own
#: faction below it) and the join filter (`joinable`: a rival creed passes only above it).
INDIFFERENCE = 0.0


def opinion_of(w: World, p: Person, faction: str) -> float:
    """v9 IN-70 (RS-23, RS-24; ED-IN-0293 (6)): `p`'s OPINION OF THE FACTION whose Proposition id is
    `faction`, on `[-3, +3]`, computed when asked and stored nowhere (A-29, T-a). The formula and its
    three normalisations are `person_q.opinion`'s (`04` §A.2: the person-side family reads a
    `PersonInterior` only); THIS reads what that family cannot -- the World half -- and hands it down:

      * what the faction expects of its members: `data/goals.py::expected("faction", name)` (IN-69's
        owner: its role template plus its faction goals' pursuits);
      * the poles its goals and creed engage: `engaged_poles`;
      * whom `p` regards on its behalf: its PRESENT head -- `head(w, faction)`, the holder of its head seat as
        the world stands (B21.65: a succession moves it) -- or, where it has none, the subject of its creed
        Proposition (the authored leader `boot/realm.py` subjects the creed on), where that is a living person -- then every
        doer `p`'s OWN ledger names (`person_q.deed_doers` over every deed kind: a paired deed's doer
        by the `seen.who` pairing, any other by its subject) who is a live member of it (`members`:
        membership is `commit`, a World read of other persons' edges: the `seat_holders` precedent it cited was reversed at v12 B11.08, and
        this read is `opinion_referents`' own and untouched, an open residual of `08_FI_01`'s R-03). `p` himself never;
      * (B43.09) the faction's own id, as one more referent, when `p` holds a nonzero NET stance on it (`stance_toward` sums valence x weight over every row: rows that cancel read as none): `regard` reads it like a person. Three
        writers make such a row, and each now moves this opinion: a lost field's grudge (`loop/effects_combat.py`, the winner's faction), a loser's own-faction
        morale row (the same site, the loser's faction) and the build's creed-loyalty row (`boot/realm.py`, `loyalty_toward_creed`). The readers moved with it:
        `joinable`'s bar, `war_targets`, `leave_referents` and `seam/wrappers/sigma.py`'s hostility term (`_opinion_hostility_of`). Where his existing regard is below the
        row's value the mean can RISE.

    `Unspecified` for an id that is no faction's Proposition (`faction_props`): a non-faction has no opinion,
    and none is guessed. An EMERGED creed (B21b.08) is one: it expects nothing and engages no pole, so its opinion
    is the regard term alone (`faction_regarded`: its founder, the creed's subject, and the members his ledger names).

    [ASSUMPTION; medium; Jordan to correct; revert: the entry's own wording, a SUM of the three terms'
    inputs rather than the affiliation and regard MEANS: a term then leaves `[-1, +1]` with the number
    of poles or regarded persons] The affiliation and regard terms are MEANS, so each stays on `[-1, +1]`."""
    name = FACTION_BY_PROP.get(faction)
    if name is None and not (faction in w.propositions and faction in faction_props(w)):
        raise Unspecified(f"{faction!r} is not a faction's Proposition", "rosters.yaml: factions",
                          needs="a faction Proposition id (`faction_props`)",
                          law="v9 IN-70 -- an opinion is of a faction")
    # an EMERGED creed (B21b.08; `faction_props`) has no roster name, so it expects nothing and engages no pole: its opinion is the regard term alone
    expected, poles = (_goals.expected("faction", name, w.fixtures), engaged_poles(name, w.fixtures)) if name is not None else ({}, ())
    # B43.09 (WAR-054, c_war BS-2): A nonzero NET stance `p` holds on the faction's OWN id (rows that cancel read as none) counts in the regard mean beside the persons -- a lost field's grudge
    # (`field_grudge_weight`), a loser's own-faction morale row (`loop/effects_combat.py`) and the build's creed-loyalty row (`boot/realm.py`) alike -- one more regarded
    # referent, read by `regard` like each of them. The ADMISSION test reads the stored stance alone (`stance_toward`), but `regard` then reads all four of its addends for the faction id
    # (stance, `judged_gain` x judged deeds, `told_valence_gain` x told deeds, heritage): a played `proposition.uttered` naming the faction is a deed about it. So a net-0 stance admits nothing
    # while a 0.01 row admits the deed claims too (a step, Jordan's weight with B43.09). A person with no row reads exactly as before (the mean's length is unchanged); where his regard of the persons is below the row's value the mean can rise.
    regarded = faction_regarded(w, p, faction)
    if stance_toward(p, faction):
        regarded += (faction,)
    return opinion(p, expected, poles, regarded, w.fixtures)


def faction_regarded(w: World, p: Person, faction: str) -> tuple:
    """WHOM `p` REGARDS ON A FACTION'S BEHALF -- `opinion_of`'s regard term's input, and the persons whose mention turns `p` toward it (B21b.08's leave
    body asks the same set; a member known only through forgotten deeds is one of `p.remembered`, so one whose forgotten deed weighed nothing leaves
    the set, a stated limit): the faction's PRESENT head (`head`, a succession moves it) or, where it has none, the subject of its creed Proposition (a
    living person), then every doer `p`'s OWN ledger names (`person_q.deed_doers` over every deed kind) who is a live member of it. `p` himself never."""
    inside = set(members(w, faction))
    creed = w.propositions.get(faction)
    name = FACTION_BY_PROP.get(faction)
    present = head(w, faction)
    # the creed's subject leads only a faction with NO head seat; a headed faction whose seat stands vacant has no leader (B21.65)
    leader = (present if present is not None and present in w.persons
              else creed.subject if (creed is not None and HEAD_SEAT.get(name) is None and creed.subject in w.persons) else None)
    return tuple(x for x in dict.fromkeys(
        ((leader,) if leader is not None else ())
        + tuple(d for d in deed_doers(p.ledger, {"kinds": DEED_KINDS}, p.id) if d in inside)
        + tuple(d for d in p.remembered if d in inside))
        if x != p.id)


def opinion_referents(w: World, p: Person, c, memo: Optional[dict] = None) -> tuple:
    """WHOM A DEED DONE TO SOMEONE TURNS `p` TOWARD, read when the question forms (v9 IN-70, RS-23: *"the
    members of the faction whose member killed my lord"*) -- the faction-level referents of the
    question `c` raises. `c` is a claim `p` holds. For an untold `PAIRED_KINDS` deed claim that `p`
    JUDGES -- `person_q.paired_deed_term`, the ONE scorer (IN-58, IN-72): his pursuits lean on its kind
    (the authored `deed:` cells, a death or a wound) and its `seen.who` pairing names one doer, never a
    guess -- whose doer coheres under exactly one faction (`faction_holding`) and of which `p`'s
    `opinion_of` is BELOW INDIFFERENCE (`< INDIFFERENCE`, 0, every term's midpoint): the doer, then every other live
    member of that faction, `members` order, `p` himself never. `()` otherwise -- a hidden hand, a deed
    `p` does not judge (a `finding.made`), a doer of no single faction (LIMIT: a DEAD doer is in no
    `members` and so in no faction -- `faction_holding` reads a living person's `commit` edges), a
    faction `p` is indifferent to or favours.

    So ALLEGIANCE decides it, not the deed alone: two witnesses of one killing with the same pursuits
    read different referents when one is the victim's ally (his regard of the killer falls through
    IN-58's `_bond`) or holds the pole the killer's faction hunts (the affiliation term). It ADMITS
    nothing: `questions_for` adds these to a question it already formed from `c` (Q2, through `reach`),
    so a claim `reach` refuses -- a dead victim's death claim, H-209 -- raises no faction either.

    [ASSUMPTION; medium; Jordan to correct; revert: no gate, the referents form whatever the sign] The
    gate is `opinion_of < 0`: a faction `p` is indifferent to or favours is not turned toward.
    [ASSUMPTION; medium; Jordan to correct; revert: only the members `p`'s own ledger names, `opinion_of`'s
    `regarded` set] The referents are every live member of the doer's faction, the RS-23 text
    ("the members of the faction whose member killed my lord"); membership is world truth read by this
    function, not a belief `p` holds (the `seat_holders` precedent this cited, ED-IN-0292 (2), was reversed at v12 B11.08: that read is now his
    ledger's; this one is untouched and stays a World read of other persons' faction edges).

    `memo` is the caller's per-`p`, per-call cache: `questions_for` asks this once per claim in `p`'s
    ledger, and the pursuit axes, the `seen.who` index (each O(ledger)), `opinion_of` and `members` (each a
    scan of every Tenure) do not change between claims, so each is computed once per call (axes and index)
    or per faction, and not once per claim."""
    if c.predicate not in PAIRED_KINDS:
        return ()
    if memo is None:
        memo = {}
    if "axes" not in memo:
        memo["axes"] = projected_axes(p, w.fixtures.get("scar_weight_shift"), hold=w.fixtures.get("scar_hold"), mass=w.fixtures.get("scar_primary_mass"))

    def _seen():                           # built once, and only if some claim's lean asks for it
        if "seen" not in memo:
            memo["seen"] = _seen_index(p.ledger)
        return memo["seen"]
    doer, _term = paired_deed_term(p, memo["axes"], c, _seen)
    if doer is None or doer == p.id:
        return ()
    faction = faction_holding(w, doer)
    if faction is None:
        return ()
    if ("opinion", faction) not in memo:
        memo[("opinion", faction)] = opinion_of(w, p, faction)
    if memo[("opinion", faction)] >= INDIFFERENCE:
        return ()
    if ("members", faction) not in memo:
        memo[("members", faction)] = members(w, faction)
    return (doer,) + tuple(m for m in memo[("members", faction)] if m not in (doer, p.id))


def own_factions(w: World, p: Person) -> tuple:
    """THE FACTIONS `p` BELONGS TO, sorted: the objects of his own live `commit` Tenures that are faction Propositions (`faction_props`). One for nearly
    everyone; none for a person in no faction; two where he joined before leaving (`faction_holding` then reads `None`, B21b.08: declared, not prevented)."""
    factions = faction_props(w)
    return tuple(sorted({t.object for t in p.tenures if t.kind == "commit" and t.live and t.object in factions}))


def joinable(w: World, p: Person, heard: tuple) -> tuple:
    """`heard` (`propositions_heard`'s output) WITH THE CREEDS HE DOES NOT FAVOUR TAKEN OUT (B21b.08, CP-T09-01 (rulings sheet R9): *join is a filter,
    not a route*; [ASSUMPTION; medium; Jordan to correct; revert: `questions_for` appends `propositions_heard` unfiltered]). A rival creed -- a faction
    Proposition (`faction_props`, the roster's and an emerged one) of a faction he is not in -- passes iff `opinion_of(p, F) > max(INDIFFERENCE,
    opinion_of(p, own))`, `own` the best of his own factions' opinions and `INDIFFERENCE` for a person in none; so `commit` forms only on a creed he
    favours over his own. Every other Proposition, and a creed of a faction he is already in (`held_edge_declines` answers that one), passes
    untouched and in order. Computed when asked, stored nowhere. Read by `questions_for` only: the term itself (`propositions_heard`) is unchanged."""
    factions = faction_props(w)
    mine = own_factions(w, p)
    rivals = [o for o in heard if o in factions and o not in mine]
    if not rivals:
        return heard
    bar = max((INDIFFERENCE,) + tuple(opinion_of(w, p, f) for f in mine))
    keep = {o for o in rivals if opinion_of(w, p, o) > bar}
    return tuple(o for o in heard if o not in rivals or o in keep)


def declares_for(w: World, p: Person) -> tuple:
    """THE FACTIONS `p` MAY DECLARE WAR FOR (WAR/1, v18), sorted: those of the seats he holds that `gate.may_declare` admits him for. The one gate of `declare`'s
    three occasions below. Mostly one he belongs to; not always, for a head seat inherited brings no membership. `()` for nearly everyone."""
    seats = {seat_faction(w, t.object) for t in p.tenures if t.kind == "hold" and t.live} - {None}
    return tuple(sorted(f for f in seats if may_declare(w, p.id, f)))


def war_targets(w: World, p: Person, heard: tuple) -> tuple:
    """THE RIVAL CREEDS THE HEAD OF A FACTION MAY DECLARE WAR ON (B21b.11, CP-T09-02 (a), AM-F-11's re-base check; [ASSUMPTION; medium; Jordan to correct;
    revert: `questions_for` appends no `war_targets`, and `declare` forms only on a creed some other term already stamps]): of `heard`
    (`propositions_heard`'s output) the rostered factions' Propositions (`FACTION_BY_PROP`) he is not a member of and READS BELOW INDIFFERENCE (`opinion_of`),
    for a person who may declare for a faction (`declares_for`, WAR/1 (v18)) -- `joinable`'s mirror, the creeds he favours over his own being its.
    `questions_for` adds them as `Proposition`-classed referents (`_stamped`), so `declare` (and the class-wide `commit` and `argue`, the declared widening)
    form on them; whether the act then passes is the fold's (`_eff_declare`). Computed when asked, stored nowhere; `()` for a man who may not declare."""
    rivals = [o for o in heard if o in FACTION_BY_PROP]
    if not rivals:
        return ()
    led = declares_for(w, p)
    if not led:
        return ()
    mine = (*own_factions(w, p), *led)
    return tuple(o for o in rivals if o not in mine and opinion_of(w, p, o) < INDIFFERENCE)


WOUND_KIND = "body.changed"        # the Event kind a wound deposits (`person_q.PAIRED_KINDS`: a death is the other, and H-209 holds its claim back)


def grievance_creeds(w: World, p: Person, doers: tuple) -> tuple:
    """THE CREEDS A WOUND TURNS THE HEAD OF A FACTION'S ANGER TOWARD (B21b.12, CP-T09-02 (b), the grievance occasion; [ASSUMPTION; medium; Jordan to correct;
    revert: `questions_for` appends no `grievance_creeds`, and `declare` forms on a rival's creed only through `war_targets` or a creed he has heard]): of `doers`
    -- the doers of the WOUNDS (`WOUND_KIND`) whose questions `opinion_referents` turned toward a faction (`questions_for` collects them: a wound `p` judges,
    by a doer whose faction `p` regards below indifference, the gate that function owns) -- each doer's faction (`faction_holding`) he is not a member of,
    for a person who may declare for a faction (`declares_for`, WAR/1 (v18)), in `doers` order, none twice. Stamped as `Proposition`, so `declare` forms
    on a creed no one told him of (and, the declared widening, `commit` and `argue`, as `war_targets`). A KILLING RAISES NOTHING: a dead victim's claim never reaches a
    question (H-209), so no death is a doer here until it does. Computed when asked, stored nowhere; `()` for a man who may not declare."""
    if not doers:
        return ()
    led = declares_for(w, p)
    if not led:
        return ()
    mine = (*own_factions(w, p), *led)
    return tuple(dict.fromkeys(f for f in (faction_holding(w, d) for d in doers) if f in FACTION_BY_PROP and f not in mine))


def war_fields(w: World, p: Person) -> tuple:
    """THE WAR'S TARGET SET, `at_war`'s FIRST PRODUCTION READER (B21b.12, CP-T09-02 (c); [ASSUMPTION; medium; Jordan to correct; revert: `questions_for` appends no
    `war_fields`: a seat's targets are the towns its own ledger names]): for each live `hold` of `p` on a seat granting `MUSTER_ACT` or `SEIZURE_ACT` (`dispatch`
    or `issue`), when the seat's own faction (`seat_faction`) is one of the two parties of a war that is LIVE (`at_war`: a declaration and a seated committer), the
    settlements the OTHER party holds (`holder_faction_of`), sorted by id -- EVERY one, for a seat whose own faction is a party (B43.10, GOVERN-048, f5 D-16;
    [ASSUMPTION; medium; Jordan to correct; revert: restore `gate.purview_reaches` for the parties' seats]); only those the seat's purview reaches
    (`gate.purview_reaches`), for an ally's seat. The seat decides the side, as
    `sides_of` and `occupying_faction` do; for a seat of a THIRD faction whose holder accepted a covenant on the war (his own live `commit` to it) the side is `side_in`'s (B21b.14, CP-T09-03). As `Rung` referents they are read by EVERY row that forms on a Rung (B43.10, Phase 3): `march`, and also `requisition` (refused `requisition.unauthorized` where no seat of his reaches the rung) and `migrate`; `seize` forms only on a subject a warrant names (`warrant_sourced`), whatever the marcher's ledger names: war widens a seat's targets from the towns it was told of to every enemy town a party's seat holds against, or every one its purview reaches for an ally's. When every committer has released the war `at_war` reads False and the term withdraws. Nothing is refused (a march needs no war). Computed when asked,
    stored nowhere; `()` for a man in no such seat, which is nearly everyone, and in every world with no declared war.
    B21b.13 (CR-91 (2), A-103; [ASSUMPTION; medium; Jordan to correct; revert: drop the `claimed` branch]): A WAR DECLARED ON A CLAIM TO A TERRITORY HAS THE CLAIMED RUNGS
    FOR ITS TARGET SET -- for the declaring side's seats (the war's `subject`), where `claimed_rungs` names any, the target set from that war is those rungs (of any kind
    the claim names) that the seat's purview reaches, in place of every enemy town. The claim is the war's occasion and context, never a gate on `march`."""
    seats = [w.offices[o] for o in dict.fromkeys(
        t.object for t in p.tenures
        if t.kind == "hold" and t.live and t.object in w.offices and not WAR_REMIT_ACTS.isdisjoint(t.granted_acts))]
    if not seats:
        return ()
    wars = [x for x in w.propositions.values() if x.mood == WAR_MOOD and x.subject != x.value]
    if not wars:
        return ()
    out: set = set()
    for s in seats:
        own = seat_faction(w, s.id)
        foes: set = set()
        party_foes: set = set()          # B43.10: the foes of a war the seat's own faction is a party to
        for x in wars:
            if not at_war(w, x.subject, x.value):
                continue
            party = own in (x.subject, x.value)
            side = own
            if not party:
                # B21b.14 (CP-T09-03 (a), (b); [ASSUMPTION; medium; Jordan to correct; revert: drop this branch]): AN ALLY FIGHTS ON THE SIDE THAT INVITED HIM -- a seat of a third
                # faction whose holder ACCEPTED a covenant on the war (his own live `commit` to it) takes `side_in`'s party for his side.
                side = side_in(w, p, x.id) if any(t.kind == "commit" and t.object == x.id and t.live for t in p.tenures) else None
                if side is None:
                    continue
            claimed = claimed_rungs(w, x) if x.subject == side else ()
            if claimed:
                out.update(r for r in claimed if purview_reaches(w, s, r))
            else:
                (party_foes if party else foes).add(x.value if x.subject == side else x.subject)
        if foes or party_foes:
            for r in w.rungs.values():
                if r.kind != "settlement":
                    continue
                h = holder_faction_of(w, r.id)
                if h in party_foes or (h in foes and purview_reaches(w, s, r.id)):
                    out.add(r.id)
    return tuple(sorted(out))


# --- B21b.13 (CR-91 (1), (2), (4); A-103): A CLAIM TO A TERRITORY, AS AN OCCASION AND AS CONTEXT ---------------------------------------------------------------
# A claim to a territory is a Proposition on the war/creed shape: mood `CLAIM_MOOD`, `subject` the claimant faction's Proposition, `value` the rung claimed, id
# `claim_id(faction, rung)`, `claim:<faction>:<rung>`. It is minted by `utter` (`loop/effects_information.py::_eff_utter`) and admitted only on a ground of the closed
# roster `rosters.yaml: casus_grounds` (`loop/predicates.py::_req_utter`, through `casus_ground` below). It is NEVER A GATE ON `march` (A-103; `IS-B3-FA-04` (4)):
# `declare` takes a held one as its occasion (`claim_creeds`) and a war declared on one has the claimed rungs for its target set (`war_fields`, `claimed_rungs`).

CLAIM_MOOD = "CLAIM"            # the mood a claim to a territory is uttered in (B21b.13, CR-91 (1)) [ASSUMPTION: the name; the source gives the shape `claim:<faction>:<rung>`]
_SEIZED_RUNG_KIND = VERB_TABLE["seize"].emits[1]                    # `rung.seized`, the Rung half's kind (ground (i))
_SUCCESSION_REFUSED_KIND = VERB_TABLE["succeed"].emits_on_refusal[0]     # `succession.refused`, the flat row's one refusal (ground (iii))


def claim_id(faction: str, rung: str) -> str:
    """THE ID OF A CLAIM TO A TERRITORY, `claim:<faction>:<rung>` (CR-91 (1)): one Proposition per claimant faction and rung, so a second utterance of it is
    refused as any id already uttered is (`_eff_utter`) and a second claimant `commit`s to the first."""
    return f"claim:{faction}:{rung}"


def _seized_from_faction(w: World, actor: str, faction: str, rung: str) -> bool:
    """GROUND (i): A `rung.seized` IN THE LOG TOOK `rung` FROM `faction`. The Event names the edges it moved (`Subject.edge`, by Tenure id): the hold it CLOSED is
    the dispossessed's, and he was the faction's (`faction_holding`); a seizure that closed no hold on the rung itself (a town held through its territory, `holder_faction_of`'s
    walk) took it from the faction the rung is still held through, `holder_faction_of` of its parent [ASSUMPTION; medium; Jordan to correct]."""
    holds = {t.id: t for t in w.tenures if t.kind == "hold" and t.object == rung}
    if not holds:
        return False
    for e in w.log:
        if e.kind != _SEIZED_RUNG_KIND:
            continue
        moved = [holds[c.subject] for c in e.changes if c.subject in holds]
        if not moved:
            continue
        taker = getattr(causing_act(w, e), "actor", None)
        lost = [t for t in moved if t.subject != taker]
        if lost:
            if faction_holding(w, lost[0].subject) == faction:
                return True
        else:
            above = ancestry(w, rung)[1:]
            if above and holder_faction_of(w, above[0]) == faction:
                return True
    return False


def _seat_once_held(w: World, actor: str, faction: str, rung: str) -> bool:
    """GROUND (ii): THE UTTERER ONCE HELD `rung` -- an ENDED `hold` of his own on it (his holding, the seat of his house) [ASSUMPTION; medium; Jordan to correct: CR-91
    says 'his seat once held it'; a seat (an Office) holds no rung in this tree, a person does]."""
    p = w.persons.get(actor)
    return p is not None and any(t.kind == "hold" and t.object == rung and not t.live for t in p.tenures)


def _succession_refused(w: World, actor: str, faction: str, rung: str) -> bool:
    """GROUND (iii): A SUCCESSION OF HIS TO `rung` WAS REFUSED -- a `succession.refused` in the log whose causing act is the utterer's `succeed` on a seat sitting at the
    rung (`Office.rung`)."""
    for e in w.log:
        if e.kind != _SUCCESSION_REFUSED_KIND:
            continue
        a = causing_act(w, e)
        seat = a.payload.get("subject") if a is not None and isinstance(a.payload, dict) else None
        if a is not None and a.actor == actor and seat in w.offices and w.offices[seat].rung == rung:
            return True
    return False


def _church_under_theocratic_war(w: World, actor: str, faction: str, rung: str) -> bool:
    """GROUND (iv): THE CHURCH'S GROUND, a Church seat in the rung's subtree, ONLY UNDER A HELD THEOCRATIC DECLARATION. That declaration is a theocratic WAR
    Proposition nothing mints before B21d (CR-89 commit (3)), so the ground holds nowhere until then; `False` here is that fact, not a stub that hides one."""
    return False


#: `casus_grounds` member -> its reader `(w, actor, faction, rung) -> bool`. THE ONE OWNER OF WHAT EACH MEMBER MEANS; the roster names the members and their order.
CASUS_GROUND_READERS = {
    "seized_from_faction": _seized_from_faction,
    "seat_once_held": _seat_once_held,
    "succession_refused": _succession_refused,
    "church_under_theocratic_war": _church_under_theocratic_war,
}
if set(CASUS_GROUNDS) - set(CASUS_GROUND_READERS):
    raise Unspecified(
        f"rosters.yaml `casus_grounds` names {sorted(set(CASUS_GROUNDS) - set(CASUS_GROUND_READERS))!r}, which no reader means", "rosters.yaml -- casus_grounds",
        needs="a reader in `queries/world_q.py::CASUS_GROUND_READERS` for the member, or drop the member",
        law="B21b.13 (CR-91 (1)) -- a closed roster of grounds; a member no code reads would admit or refuse nothing")


def casus_ground(w: World, actor: str, faction: str, rung: str) -> Optional[str]:
    """THE GROUND ON WHICH `actor` MAY UTTER A CLAIM OF `faction` TO `rung` (B21b.13, CR-91 (1)): the first member of `rosters.yaml: casus_grounds` (in its order) whose
    reader holds, or `None` -- and `None` for every claim while the roster is empty (`CASUS_GROUNDS`), so no claim to a territory is admitted. Read at RESOLVE by
    `loop/predicates.py::_req_utter`; read-only."""
    TRACE.query("casus_ground", "resolver")
    return next((g for g in CASUS_GROUNDS if CASUS_GROUND_READERS[g](w, actor, faction, rung)), None)


# v12 B21d.02 (CR-89 commit (1); ED-IN-0343): THE CLOCKS, read world-side. A clock is a row (`data/rosters.py::clocks`) plus one fold
# (`queries/clock.py::clock_fold`) over the log; these readers attribute the log's Events and hand them to it. Nothing here stores anything.
_CLAIM_DEPOSITED = "claim.deposited"     # the kind WITNESS's one gated deposit emits, caused by the witnessed Event (`loop/witness.py::_deposit`)


def _faction_at(w: World, pid: str, tick: int, factions) -> Optional[str]:
    """THE FACTION `pid` WAS COMMITTED TO AT `tick` -- the one faction Proposition (`factions`) on which he held a membership `commit` live then (`since <= tick`,
    `until` unset or after it), or `None` for none or several: `faction_holding`'s reading, taken at a past tick instead of now."""
    p = w.persons.get(pid)
    if p is None:
        return None
    facs = {t.object for t in p.tenures
            if t.kind == "commit" and t.object in factions and t.since <= tick and (t.until is None or tick < t.until)}
    return next(iter(facs)) if len(facs) == 1 else None


def clock_events(w: World, events) -> list:
    """`events` (Events of `w.log`) AS A CLOCK READS THEM: one `queries/clock.py::ClockEvent` per Event an act caused (`causing_act`), in their order; an Event no act
    caused is left out -- nobody did it, so it moves no clock (CR-89's falsifier). `actor_faction` is the faction of the causing act's actor at the Event's tick
    (`_faction_at`); `against` is every faction the Event acted ON, read off `Event.changes` (the channel naming what it touched, `anchor_of`'s tier 2): for a changed
    Tenure, its object where that is a faction Proposition (a commitment made or ended on a creed), else its subject's faction at the tick where the subject is not the
    actor (the holder of a hold the Event closed, a man arrested); for a changed Person other than the actor, his faction at the tick
    [ASSUMPTION; medium; Jordan to correct: the reading of `against` -- `rosters.yaml: tables.clocks`' note]. Read-only."""
    TRACE.query("clock_events", "resolver")
    factions = faction_props(w)
    tenure = {t.id: t for t in w.tenures}
    out = []
    for e in events:
        a = causing_act(w, e)
        if a is None:
            continue
        t, against = e.emitted_at, set()
        for c in e.changes:
            edge = tenure.get(c.subject)
            if edge is not None:
                if edge.object in factions:
                    against.add(edge.object)
                elif edge.subject != a.actor:
                    against.add(_faction_at(w, edge.subject, t, factions))
            elif c.subject != a.actor and c.subject in w.persons:
                against.add(_faction_at(w, c.subject, t, factions))
        against.discard(None)
        out.append(ClockEvent(e.id, t, e.kind, _faction_at(w, a.actor, t, factions), frozenset(against)))
    return out


def clock(w: World, name: str, tick: Optional[int] = None) -> float:
    """THE CLOCK `name` (a row of `rosters.yaml: tables.clocks`) AS THE LOG STANDS: `clock_fold` over every act-caused Event of `w.log` (`clock_events`), or over those
    emitted at or before `tick`. Computed when asked, stored nowhere; an Event counts once because the log holds it once. A name with no row raises `KeyError`."""
    TRACE.query("clock", "resolver")
    row = clock_rows()[name]
    kinds = {f.kind for f in row.feeders}
    logged = [e for e in w.log if e.kind in kinds and (tick is None or e.emitted_at <= tick)]
    return clock_fold(clock_events(w, logged), row)


def clock_events_by_claim(w: World) -> dict:
    """`{claim id: ClockEvent}` -- FOR EACH CLAIM WITNESS DEPOSITED, THE EVENT IT WAS DEPOSITED FROM, attributed (`clock_events`), where that Event is act-caused and of a
    kind some clock's feeder names. A Claim carries no Event id; the log does: every deposit emits `claim.deposited`, its change the claim's id and its first cause the
    witnessed Event (`loop/witness.py::_deposit`). Built once for a reader of many persons (`person_q.believed_clock`'s `of_claim`). Read-only."""
    TRACE.query("clock_events_by_claim", "resolver")
    kinds = {f.kind for row in clock_rows().values() for f in row.feeders}
    fed = {e.id: e for e in w.log if e.kind in kinds}
    return _by_claim(w, {ce.event: ce for ce in clock_events(w, fed.values())})


def _by_claim(w: World, read: dict) -> dict:
    """`{claim id: read[event id]}` for each claim WITNESS deposited from an Event `read` holds: every deposit emits `claim.deposited`, its change the
    claim's id and its first cause the witnessed Event (`loop/witness.py::_deposit`). The one Claim-to-Event link the clocks and the sittings read."""
    out = {}
    for e in w.log:
        if e.kind == _CLAIM_DEPOSITED:
            # the LAST cause `read` holds: a witnessed deposit names the Event alone; a FOUND one (ED-FI-0002, `_deposit(..., also=(f.id,))`) names the
            # finding Event first and the trail Event it uncovered second, and the claim reports the second (so where both are in `read`, the second).
            src = next((x for x in reversed(e.causes) if x in read), None)
            if src is not None:
                for c in e.changes:
                    out[c.subject] = read[src]
    return out


# v12 B21d.03 (CR-89 commit (2); ED-IN-0341): THE BREAKING POINT, read world-side. A SITTING is one act a proceeding resolved: the proceeding is written
# on EVERY Event the act emits (`loop/resolve.py::_proceeding_ending`, B24p.20), its head naming the arrangement (`ending_arrangement`), so its Events are
# the ones whose first cause is that act. It DISPOSES OF NOTHING when none of them is the determination, the kind `determine`'s disposal earns
# (`data/verbs.py::DISPOSAL_EVENTS`): `matter.undetermined` (the Failure band), a refusal after the sitting, an adjournment. A refusal BEFORE any sitting
# (`determine.refused` at the `quorum` clause, the Fixture `bench_quorum`; `convene.refused`) carries no proceeding and is no sitting.
_DETERMINATION = DISPOSAL_EVENTS["determine"]


def sitting_events(w: World, events) -> list:
    """`events` (Events of `w.log`) AS THE BREAKING POINT READS THEM: one `queries/clock.py::SittingEvent` per Event a proceeding wrote (its ending has
    a head), in their order; every other Event is left out. Read-only."""
    TRACE.query("sitting_events", "resolver")
    out = []
    for e in events:
        row = ending_arrangement(e)
        if row is not None and e.causes:
            out.append(SittingEvent(e.id, e.causes[0], e.emitted_at, e.kind, row, e.kind == _DETERMINATION))
    return out


def sitting_events_by_claim(w: World) -> dict:
    """`{claim id: SittingEvent}` -- for each claim WITNESS deposited from an Event a proceeding wrote, that Event as `sitting_events` reads it
    (`_by_claim`). Built once for a reader of many persons (`person_q.believed_sittings_failed`'s `of_claim`). Read-only."""
    TRACE.query("sitting_events_by_claim", "resolver")
    return _by_claim(w, {se.event: se for se in sitting_events(w, w.log)})


def events_by_claim(w: World) -> dict:
    """`{claim id: Event}` -- for each claim WITNESS deposited, the Event it was deposited from (`_by_claim` over every Event of the log): the one Claim-to-Event link for a reader that
    wants the Event itself (`harness/play_surface.py::reveal`). Read-only."""
    TRACE.query("events_by_claim", "resolver")
    return _by_claim(w, {e.id: e for e in w.log})


def claimed_rungs(w: World, war) -> tuple:
    """THE RUNGS A WAR WAS DECLARED ON A CLAIM TO (B21b.13, CR-91 (2); [ASSUMPTION; medium; Jordan to correct]): the `value`s of the claims to a territory
    (`CLAIM_MOOD`) of the war's declaring faction (its `subject`) uttered no later than the war (`Proposition.when`) whose rung the other party (`value`) holds
    (`holder_faction_of`), sorted. A war is 'declared on a claim' when this is non-empty; a claimed rung retaken leaves it, and with every one retaken the war's
    target set is `war_fields`' ordinary one again. Computed when asked, stored nowhere."""
    return tuple(sorted(c.value for c in w.propositions.values()
                        if c.mood == CLAIM_MOOD and c.subject == war.subject and c.when <= war.when and isinstance(c.value, str)
                        and holder_faction_of(w, c.value) == war.value))


def claim_creeds(w: World, p: Person) -> tuple:
    """THE CREEDS A HELD CLAIM TO A TERRITORY TURNS THE HEAD OF A FACTION TOWARD (B21b.13, CR-91 (2), CP-T09-02 (b)'s occasion; [ASSUMPTION; medium; Jordan to
    correct; revert: `questions_for` appends no `claim_creeds`]): for each claim to a territory he HOLDS (a live `hold` -- the utterer's own -- or `commit` on it) of a
    faction he belongs to or may declare for, the faction holding the claimed rung (`holder_faction_of`) where it is not his, in his tenures' order, none twice; for a person who may
    declare for a faction (`declares_for`, WAR/1 (v18)), as `grievance_creeds`. Stamped as `Proposition`, so `declare` forms on the holder's creed. The claim is the
    occasion; no opinion is asked of it. Computed when asked, stored nowhere; `()` for a man holding no claim."""
    claims = [w.propositions[t.object] for t in p.tenures
              if t.live and t.kind in ("hold", "commit") and t.object in w.propositions and w.propositions[t.object].mood == CLAIM_MOOD]
    if not claims:
        return ()
    led = declares_for(w, p)
    if not led:
        return ()
    mine = (*own_factions(w, p), *led)
    return tuple(dict.fromkeys(f for f in (holder_faction_of(w, c.value) for c in claims if c.subject in mine and isinstance(c.value, str))
                               if f in FACTION_BY_PROP and f not in mine))


def leave_referents(w: World, p: Person, refs: tuple, memo: Optional[dict] = None) -> tuple:
    """THE FACTIONS HE WOULD LEAVE, as referents of a question about the people he regards (B21b.08, CP-T09-01's leave body; [ASSUMPTION; medium; Jordan to
    correct; revert: `questions_for` appends no `leave_referents`]): for each faction `p` belongs to (`own_factions`) whose `opinion_of` is BELOW
    INDIFFERENCE, the faction's id when some referent of the question is a person he regards on its behalf (`faction_regarded`: its head, or the doers his
    own ledger names who are its members). `release` forms on a referent he holds a releasable edge toward (`rosters.yaml: own_edge_declines`), so the
    faction's id there is what offers him his own `commit`'s release; the score is untouched (`decision/choose.py`). `()` for a person in no faction, for
    a faction he favours or is indifferent to, and for a question about nobody he regards. A cohort answers no question, so none reaches it; a person with
    no pursuits reads a cosine of 0 (`pursuit_cosine_axes`). `memo` is `opinion_referents`' per-call cache, shared."""
    if memo is None:
        memo = {}
    out = []
    for f in own_factions(w, p):
        if ("opinion", f) not in memo:
            memo[("opinion", f)] = opinion_of(w, p, f)
        if memo[("opinion", f)] >= INDIFFERENCE:
            continue
        if ("regarded", f) not in memo:
            memo[("regarded", f)] = faction_regarded(w, p, f)
        if any(r in memo[("regarded", f)] for r in refs):
            out.append(f)
    return tuple(out)


def sworn_holdings(w: World, p: Person, refs: tuple, memo: Optional[dict] = None) -> tuple:
    """THE LAND HE HOLDS, as plain referents of a question about a man sworn to his seat (B21b.10, CP-T09-05, AM-F-14: land rewards the sworn; [ASSUMPTION;
    medium; Jordan to correct; revert: `questions_for` appends no `sworn_holdings`]): `holdings_of` `p` (every rung a live `hold` of his names) when some
    referent of the question is a person with a live `oblige` to a seat `p` holds (`establishment_of`), `()` otherwise -- for a man who holds no seat or no
    land, for a question about nobody sworn to him. PLAIN referents (`opinion_referents`' shape), so the unclassed `give` forms on them; its `to` is
    `give`'s own (every person he knows, the sworn man among them: the occasion is bounded, the receiver is not, and `to` is not bound to the referent).
    The reward arm (the grantee's regard of the giver rising on `rung.ceded`) is absent: it needs IN-08's `deed:rung.ceded` cell pair, content. `memo` is
    `opinion_referents`' per-call cache, shared."""
    if memo is None:
        memo = {}
    if "sworn" not in memo:
        seats = dict.fromkeys(t.object for t in p.tenures if t.kind == "hold" and t.live and t.object in w.offices)
        memo["sworn"] = frozenset(x for s in seats for x in establishment_of(w, s)) if seats else frozenset()
    if not memo["sworn"] or not any(r in memo["sworn"] for r in refs):
        return ()
    return holdings_of(w, p.id)


def creed_occasion(w: World, p: Person) -> bool:
    """IS THE CREED `utter` HIS TO OFFER (B21b.08, IN-30's occasion; [ASSUMPTION; medium; Jordan to correct; revert: `questions_for` stamps no `Founder`]):
    he has left a faction (a closed `commit` Tenure on a faction Proposition), belongs to none now, holds no creed he uttered already (a live `hold` on a
    creed-shaped Proposition whose subject is he), and holds a seat or land (a live `hold` on an Office, or on a territory or a settlement). Read off his own
    Tenures and the world's class of each object; stores nothing."""
    factions = faction_props(w)
    mood, predicate = FACTION_CREED["mood"], FACTION_CREED["predicate"]
    left = False
    seated = False
    for t in p.tenures:
        if t.kind == "commit":
            if t.object in factions:
                if t.live:
                    return False
                left = True
        elif t.kind == "hold" and t.live:
            q = w.propositions.get(t.object)
            if q is not None and q.mood == mood and q.predicate == predicate and q.subject == p.id:
                return False
            if t.object in w.offices or (t.object in w.rungs and w.rungs[t.object].kind in ("territory", "settlement")):
                seated = True
    return left and seated


def _persons_named(w: World, ids) -> tuple:
    """THE IDS OF `ids` THAT ARE NOT KNOWN TO BE SOMETHING ELSE, in order (v12 B11.08): `person_q.holders_named` cannot tell a person from
    the seat it was deposited beside, and a World can say what an id is NOT -- an Office, a Rung, a Site, a Record, a Proposition -- without
    saying anything of a person's state. A person the world no longer holds (`class_of` is `None`) stays: that he is gone is a fact
    the asker has not been told, and the fold refuses a referent that no longer exists."""
    return tuple(x for x in ids if w.class_of(x) in (None, Person.__name__))


def _is_person_subject(w: World, subject, known: frozenset) -> bool:
    """WHETHER A CLAIM'S `subject` IS A PERSON FOR `questions_for`'s CLAIM LOOP: an id the world holds as a Person, or one it holds as nothing
    that the ASKER'S OWN ledger holds as a person (`known` is his `person_q.known_persons`: a truthy `exists:Person` claim, a sighting, a
    teller) -- a death with no Event leaves the id held by nobody, and he has not been told. An id the world holds as a Rung, Office,
    Site, Record or Proposition, or as nothing and he knows no person by it (a date, a Tenure's own id, a document destroyed), is a thing,
    and `reach` and `place_of` admit it as before. ⚠ BOUND: a person deleted with no Event whom the asker holds claims of but no
    acquaintance, sighting or teller for reads as a thing, so what the old clauses admitted of him is all he is admitted by."""
    return _class_as_asker_holds(w, subject, known) == Person.__name__


def _class_as_asker_holds(w: World, ref, known: frozenset):
    """THE COLLECTION `ref` IS IN AS THE ASKER HOLDS IT: `World.class_of`, or `Person` where the world holds nothing under the id and the asker's own ledger holds a person by it
    (`known`, his `person_q.known_persons`) -- the one reading `_is_person_subject` and `_of_stamped_class` share (B44.03, H-492). An id nobody holds and he knows no person by is `None`."""
    cls = w.class_of(ref)
    return Person.__name__ if cls is None and ref in known else cls


def _believed_gone(ledger) -> frozenset:
    """THE PERSONS WHOSE NEWEST `exists:Person` CLAIM (`rosters.yaml: known_person_operands.claim`) IN `ledger` READS FALSE -- he was told, saw, or
    was refused to learn that somebody is no more. `known_persons` reads the same claim's truthy half. A person he holds no such claim of is not gone."""
    predicate = KNOWN_PERSON_CLAIM.get("predicate")
    newest: dict = {}
    for c in ledger:
        if c.predicate == predicate and (c.subject not in newest or (c.when, c.lap) >= newest[c.subject][0]):
            newest[c.subject] = ((c.when, c.lap), c.value)
    return frozenset(s for s, (_, v) in newest.items() if not v)


def vacancies(w: World, p: Person) -> tuple:
    """THE VACANT SEATS `p` MAY FILL (IN-53, H-207 'VACANCY AS NEED'), sorted by id: every Office his OWN ledger holds
    empty (`person_q.vacant_named` over `ledger_names`: the newest claim about it that says somebody came to hold it or
    ceased to is a ceasing -- v12 B11.08, `08_FI_01` edit 3) for which `may_fill` holds through some seat of `p`'s own live `hold`s
    whose grant carries `confer` (`Tenure.granted_acts`, the one owner of the grant's shape). `()` for a person granted no
    `confer`, which is nearly everyone, so the store is read only for a conferrer. THE WORLD'S 'NO LIVE `hold`' TEST IS REMOVED: a man
    who wrongly believes a seat empty forms the `confer`, and `_req_confer` refuses him (§F1's asymmetry, `belief_contradicts`'
    rule); one who has not heard it empty forms none.

    Resolver-side and read-only: it supplies seat IDS, which `questions_for` adds to the question
    the person answers, as classed referents (D1); whether the conferral then passes is the fold's (`_req_confer`). It asks the
    write gate's own `may_fill` (his own seat's authority, an own-edge read), so it names no seat the gate would refuse to have filled
    through that seat. `confer` is named here because it is the remit act the predicate it mirrors serves.
    ⚠ THAT PROMISE IS THIS FUNCTION'S, NOT THE CLASS'S: the seats a person was told of
    (`seats_named`) ride the same `Office` class and `confer` does not declare `referent_named`, so
    it forms on a told-of seat `may_fill` would refuse (or one he holds) too, and the fold refuses it
    there at the cost of a scene (H-207). A seat he holds himself is refused as
    a no-op by `_req_confer` (conferring a seat on its own holder).
    v11 CR-36: A SEAT WHOSE BASIS IS IN `CONFIRMED_BASES` (`nominated`) is offered only to a conferrer who HOLDS a live `resolution` whose `terms`
    is that seat (`RESOLUTION_KIND`, `RESOLUTION_SEAT_KEY`), so no `confer` forms that `_req_confer`'s `nomination` conjunct refuses for want of
    any resolution; which resolution licenses which conferee is the fold's (`confirming_resolutions`, below)."""
    seats = [t.object for t in p.tenures
             if t.kind == "hold" and t.live and t.object in w.offices and "confer" in t.granted_acts]
    if not seats:
        return ()
    out, resolved = [], None        # the held resolutions' seats, read the first time a confirmed seat is met
    for o in sorted(ledger_names(p.ledger)):
        if o not in w.offices or not vacant_named(p.ledger, o):
            continue
        if w.offices[o].conferral in CONFIRMED_BASES:
            if resolved is None:
                resolved = {w.records[r].subject_matter.get(RESOLUTION_SEAT_KEY) for r in held_resolutions(w, p.id)}
            if o not in resolved:
                continue
        if any(may_fill(w, p.id, s, w.offices[o]) for s in seats):
            out.append(o)
    return tuple(out)


def peace_offered(w: World, p: Person) -> tuple:
    """THE WARS HE IS COMMITTED TO ON WHICH PEACE IS OFFERED HIM (v17 PROMPTS/8; [ASSUMPTION; medium; Jordan to correct; revert: drop the term in `questions_for` and the
    `peace_offered` row]): each war of his own live `commit` for which he holds a peace addressed to him (the paper on his `hold`, or a letter's text in his ledger,
    `peace_letters`) or his ledger holds a claim that a peace on it was accepted (`PEACE_ACCEPTED_KIND`). His own edges and ledger; the store only says which of them are wars."""
    wars = {t.object for t in p.tenures if t.kind == "commit" and t.live and getattr(w.propositions.get(t.object), "mood", None) == WAR_MOOD}
    if not wars:
        return ()
    accepted = {c.subject for c in p.ledger if c.predicate == PEACE_ACCEPTED_KIND}     # the claim names the `commit` given up, not the war
    offered = set(peace_letters(p))
    for t in w.tenures if accepted else ():       # BY THE OTHER SIDE: an ally's own acceptance offers `p` nothing
        if t.id in accepted and t.object in wars and t.subject in w.persons:
            theirs = side_in(w, w.persons[t.subject], t.object)
            if theirs is None or theirs != side_in(w, p, t.object):
                offered.add(t.object)
    for t in p.tenures:
        rec = w.records.get(t.object) if t.kind == "hold" and t.live else None
        said = rec.subject_matter if rec is not None and rec.kind == "dispensation" else None
        if isinstance(said, dict) and said.get(FORM_KEY) in PEACE_FORMS and addressed_to(said, p.id):
            offered.add(said.get("terms"))
    return tuple(sorted(wars & offered))


def _in_person(said: "dict | None") -> bool:
    """Is a paper saying `said` of a form made only with both there (`instruments.yaml: in_person`)? Its text alone, however it came, stands for no paper in his hand."""
    form = INSTRUMENTS.get((said or {}).get(FORM_KEY))
    return form is not None and form.in_person


def terms_in_hand(w: World, p: Person) -> tuple:
    """A PAPER PUT IN HIS HAND, OR SENT TO HIM, ASKS FOR AN ANSWER (v19 AGREEMENTS, DELIVERED; [ASSUMPTION; medium; Jordan to correct; revert: drop the term in `questions_for` and the `terms_held` row]):
    for each paper of terms addressed to him, on his own live `hold` or read by post and never in his hand, that he has read and has not answered, its TERMS (which `commit` answers: he gives his word) and the PAPER
    (which `destroy_record` answers: he tears it up); holding it to think is doing neither. A peace is `peace_offered`'s and asks only once. Answered: a live `commit` of his on the
    terms no older than his reading. Refused: his own lost or refused `commit` on them since. Void: the paper is gone from his hand, or is no more. One read by post
    stamps its terms alone: there is nothing of his to tear up. His own edges and ledger; never the World's
    reading of who made it or whether it binds."""
    held = held_record_ids(w, p)
    posted = {c.subject for c in posted_claims(p) if c.subject in w.records}
    out = set()
    lost = frozenset((*VERB_TABLE["commit"].emits_on_refusal, *VERB_TABLE["commit"].draw_kinds))
    for c in p.ledger:
        said = content_said(c) if c.subject in held or (c.subject in posted and not _in_person(content_said(c))) else None
        form = INSTRUMENTS.get((said or {}).get(FORM_KEY))
        if form is None or form.made_by not in TERMS_DRAFTED or said.get(FORM_KEY) in PEACE_FORMS or not addressed_to(said, p.id):
            continue
        terms = said.get("terms")
        if w.class_of(terms) is None:
            continue
        words = [t for t in p.tenures if t.kind == "commit" and t.live and t.object == terms]
        # a war he already wages is `peace_offered`'s to ask about, never for a second word
        if words and getattr(w.propositions.get(terms), "mood", None) == WAR_MOOD:
            continue
        # answered as the fold reads it (`_word_answers`: a word held since the world was built answers no paper); refused or lost, by his own claims from the moment he read it on
        since = [d for d in p.ledger if d.doer == p.id and (d.when, d.lap) >= (c.when, c.lap)]
        failed = {(d.when, d.lap) for d in since if d.predicate in lost}      # it names him and no terms: the terms are what else that act taught him, at the same moment
        if any(_word_answers(w, t, c.when) for t in words) or any(d.subject == terms and (d.when, d.lap) in failed for d in since):
            continue
        out.update((terms, c.subject) if c.subject in held else (terms,))
    return tuple(sorted(out))


def hands_own_terms(w: World, a: Act) -> bool:
    """IS `a` THE MAKER HANDING A PAPER OF TERMS TO THE PERSON IT IS ADDRESSED TO -- the one hand-over `give`'s contest does not try (v19 AGREEMENTS; D5, `ED-SC-0102`: "the paper passes
    into the other's hands in that meeting, and they accept, refuse or take it away to think about")? A delivery verb (`rosters.yaml: delivery_sourced`) on a Record a `terms_drafted`
    verb minted, its actor that Record's maker, its `to` among the addressees. Every other `give` -- a gift, a ceded place, a forgery, another's paper -- is drawn as before. One rule,
    read by the fold (`loop/resolve.py::_contest`) and by the chooser's odds (`seam/wrappers/sigma.py::_rolled_as`)."""
    d = a.payload if isinstance(a.payload, dict) else {}
    rec = w.records.get(d.get("subject")) if isinstance(d.get("subject"), str) else None
    if a.verb not in DELIVERY_SOURCED or rec is None or d.get("to") not in addressees_of(rec.subject_matter):
        return False
    # the act that made it: the log's reading, or, for a paper drawn earlier this same day (its Events not yet logged), the act its Record id names (`_mint_document`'s `rec:<act id>`)
    maker = _creating_act(w, rec.id) or w.acts.get(rec.id.removeprefix("rec:"))
    return maker is not None and maker.verb in TERMS_DRAFTED and maker.actor == a.actor


def terms_to_hand(w: World, p: Person) -> tuple:
    """A PAPER OF TERMS HE DREW UP AND STILL HOLDS, ADDRESSED TO SOMEONE WHO NOW STANDS IN HIS TOWN (v19 AGREEMENTS; D5: the agreement is made when both are present; [ASSUMPTION; medium;
    Jordan to correct; revert: drop the term in `questions_for` and the `terms_to_hand` row]), each as the Record, which `give` answers. His own live `hold`, the paper he wrote and who
    stands before him; silent once it has left his hand. Not a crowd, which can answer nothing. `()` for nearly everyone."""
    out = []
    for rid in held_record_ids(w, p):
        said = w.records[rid].subject_matter
        if (w.records[rid].kind != FORM_KIND or not isinstance(said, dict) or said.get(FORM_KEY) == PEACE_LETTER
                or minting_verb(w, rid) not in TERMS_DRAFTED or issuer_of(w, rid) != p.id or covenant_in_force(w, rid) > 0):
            continue
        if any(t != p.id and t in w.persons and not w.persons[t].is_cohort and in_the_same_town(w, p.id, t) for t in addressees_of(said)):
            out.append(rid)
    return tuple(sorted(out))


def recalls(w: World, p: Person) -> tuple:
    """THE RECALL OCCASION (B21.23, `06_FA_decree_binds` edit 4; rulings A-24, A-47), `vacancies`' shape: for each person `other`
    whose `person_q.suspicions` in `p`'s own ledger has reached `Fixtures recall_suspicion`, `other` (stamped `Person`) and each seat
    he holds that `may_dismiss` admits through one of `p`'s own seats (stamped `Office`), in that order, each person's seats by id.
    Suspicion counts only the answers of persons the writ's issuing seat commands (`commands`, the A-22 basis `writs_addressed`
    asks): `admit` hands it the command basis, so a writ to someone the seat does not command enters no count. `()` at
    `recall_suspicion: None` (the revert), for a person with no seat of his own, and for nearly everyone else.

    ⚠ IT OPENS THE ISSUER'S QUESTION AND DECIDES NOTHING (A-24, A-47): the recall itself is `revoke`'s resistible draw, the fold's. It
    asks the gate's own `may_dismiss` (`may_revoke`, less a seat strippable only with a carried motion), so it names no SEAT the gate
    would refuse to have stripped through that seat. THE PERSON IS NAMED EITHER WAY (the edit's own words: *"the person and each seat
    he holds that `may_revoke` admits"*): a defier none of whose seats `p` may strip is an occasion with no `revoke` candidate on him. Resolver-side and read-only, as `vacancies`."""
    threshold = w.fixtures.get("recall_suspicion")
    if threshold is None:
        return ()
    mine = [t.object for t in w.seat_holds(p.id)]
    if not mine:
        return ()

    def commanded(other, writ):
        return commands(w, p.id, issuing_seat(w, writ), other)
    out = []
    for other, n in suspicions(p, commanded).items():
        if n < threshold or other not in w.persons:
            continue
        seats = sorted({t.object for t in w.seat_holds(other) if any(may_dismiss(w, p.id, s, w.offices[t.object]) for s in mine)})
        out += [other, *seats]
    return tuple(out)


def faction_seats(w: World, p: Person, seats: tuple) -> tuple:
    """THE SEATS OF `seats_named` THAT BELONG TO A FACTION `p` IS A MEMBER OF (R08.in, S-R08.02; `own_factions`, `state/gate.py::seat_faction`), in `seats`' order: a man's own
    cause is the reason to swear to a seat (the occasion `faction_seat`, which `rosters.yaml: occasion_answers` gives `oblige` with `narrows: true`). Without it `oblige` formed
    on every seat his ledger names (about 28 at build, A-32's seat news told to everyone; H-493: about half of all attempted acts). `()` for a man in no faction.
    CONSEQUENCE, SAID PLAINLY: nobody can now choose `oblige` on a seat of a faction he is not in, and a man in no faction cannot choose it at all; a sworn man who is no member of the seat's faction (`may_muster`'s case, `sigma._rival_tie_of`'s price) is reachable only through `retain`. [ASSUMPTION; Jordan to correct.]
    [ASSUMPTION; medium; Jordan to correct -- the content is the faction's seats; revert: delete the `faction_seat` row, and `oblige` forms on every seat told of again.]"""
    mine = own_factions(w, p)
    return tuple(s for s in seats if seat_faction(w, s) in mine)


def seats_named(w: World, p: Person, named: Optional[frozenset] = None) -> tuple:
    """THE SEATS `p` HAS BEEN TOLD OF (IN-10 (a), #453 K-25 / `:524`), sorted by id: the Offices
    among `person_q.ledger_names(p.ledger)` -- a claim about the seat (chiefly the `tenure.opened`
    claim a witness of a conferral holds, `epistemic.claim_subjects`' Tenure expansion) or a held
    document whose `terms` names it. `()` for nearly everyone WAS TRUE UNTIL v12 B11.08 and IS NOT NOW: `boot/realm.py::seed_seat_news` tells
    every person of every seat of his realm at build (A-32), so a realm person names ~31 seats from the first season (H-203 recorded the
    old premise; the `oblige` formation this feeds is H-207's, IN-10 (a), and `hole_register.yaml`'s B11.08 row records its cost).

    Reads `p`'s OWN LEDGER, never the store's Records (AX-2: a document's content is what the person
    holding it believes); the World is asked only which ids are seats (`w.offices`), the class
    `_stamped` stamps. Resolver-side and read-only, `vacancies`' shape: it supplies seat IDS, which
    `questions_for` adds to the question the person answers as CLASSED referents, and whether an act
    on one passes is the fold's (`_req_oblige`, `_req_confer`). `named` is `ledger_names(p.ledger)`
    when the caller already holds it (`questions_for` asks it once for the three readers)."""
    if named is None:
        named = ledger_names(p.ledger)
    return tuple(sorted(o for o in named if o in w.offices))


class Continuation(NamedTuple):
    """One person who could carry on a seated person's line, and BY WHICH TIE (`rosters.yaml:
    continuation_ties`). `continuations` iterates the roster itself, and `check_continuation_ties` closes the roster
    against its readers at import, so a result tagged with an unrostered kind cannot be returned."""
    tie: str
    person: str


def _heir_title_holders(w: World, p: Person) -> list:
    """`heir_title`: the live holders of any title of each seat `p` holds (`state/gate.py::claim_titles`,
    what IN-61's claim reads), seats in `p`'s store order and titles in list order -- an order for the OFFER only (B21.16:
    the list is eligibility, never a ranking of who succeeds)."""
    out = []
    for s in w.seat_holds(p.id):
        for title in claim_titles(w, s.object):
            out += [t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == title]
    return out


def _sworn_retainers(w: World, p: Person) -> list:
    """`sworn`: the persons with a live, SWORN `oblige` to a seat `p` holds, by `state/gate.py::sworn_to` (the walk
    `establishment_of` composes on). An IMPOSED oblige is a sentence, not an oath (`state/carriers.py` `Tenure.imposed`;
    `state/gate.py` filters it too): a person sentenced to serve a seat is not offered as its holder's continuation."""
    return [t.subject for s in w.seat_holds(p.id) for t in sworn_to(w, s.object) if t.sworn]     # `Tenure.sworn`: nor (B28.03) an obedience to the seat's writ


#: One reader per `rosters.yaml: continuation_ties` member: `(w, p) -> [person id]`. The roster fixes WHICH ties
#: and their ORDER; this fixes only what each one reads. `check_continuation_ties` refuses a mismatch.
_TIE_READERS = {"sworn": _sworn_retainers, "heir_title": _heir_title_holders}


def check_continuation_ties() -> None:
    """REFUSED AT IMPORT (04 §B.13), `check_aim_rules`' shape: every `continuation_ties` member has a reader in
    `_TIE_READERS` (a member that is no known tie kind) and every reader has a member (a tie no roster offers).
    Callable again so a test can watch it refuse."""
    unread = [t for t in CONTINUATION_TIES if t not in _TIE_READERS]
    unrostered = sorted(t for t in _TIE_READERS if t not in CONTINUATION_TIES)
    if unread or unrostered:
        raise Unspecified(
            f"rosters.yaml: continuation_ties and world_q._TIE_READERS disagree (no reader: {unread}; "
            f"no member: {unrostered})", "rosters.yaml -- continuation_ties",
            needs="one reader per member and one member per reader",
            law="CP-T02-06 -- a closed roster: a member that is no known tie kind is refused at load")


check_continuation_ties()


def continuations(w: World, p: Person) -> tuple:
    """CP-T02-06 (B10-10; M7 taken (b)): THE LIVING PERSONS WHO WOULD CARRY ON `p`'s LINE, as
    `Continuation(tie, person)` pairs in the order of `rosters.yaml: continuation_ties` (all `heir_title`
    before any `sworn`; within a tie, the reader's own order), a person appearing once, at the earlier tie.
    `()` is the line extinct. `p` himself is never one.

    A QUERY ON THE LIVING, read each season while `p` lives: the seat-holds and the edges `p` owned leave the
    owner-first `w.tenures` view when he is popped (`World.remove_person`), so a dead `p` reads `()` and the
    client keeps its LAST reading (`harness/play_surface.py::carry_on`). Persons only: a retainer or heir is
    listed only while `w.persons` holds him. Reads `hold`, `oblige` and `successions`; writes nothing, and no
    draw. Whom the client then seats is its own offer and the player's choice, never this Query's."""
    TRACE.query("continuations", "resolver")
    out, seen = [], {p.id}
    for tie in CONTINUATION_TIES:
        for who in _TIE_READERS[tie](w, p):
            if who not in seen and who in w.persons:
                seen.add(who)
                out.append(Continuation(tie, who))
    return tuple(out)


# THE EVENT KINDS THAT ANSWER A WRIT (B21.22, `06_FA_decree_binds` edit 3): a claim of one of them, of the holder's own
# doing (`Claim.doer`), on a writ means he has answered it, and `writs_addressed` no longer offers it. A won `construe` is
# one (`terms.construed`, ORDERS/3); a lost one (`construal.failed`) is not, and he may still comply or defy. Refused at import unless each is emitted by a row answering a writ kind (`data/verbs.py::RECORD_SUBKINDS_BY_VERB`),
# so a renamed emission cannot leave the net reading a kind no answer writes.
_unanswering = WRIT_ANSWERED_KINDS - {k for v, kinds in RECORD_SUBKINDS_BY_VERB.items()
                                      if kinds & RECORD_REFERENT_KINDS for k in VERB_TABLE[v].emits}
if _unanswering:
    raise Unspecified(
        f"`WRIT_ANSWERED_KINDS` names {sorted(_unanswering)}, which no row answering a writ kind emits",
        "verb_table.yaml -- emits",
        needs="kinds the rows of `rosters.yaml: writ_answers` emit, or the net retired with them",
        law="B21.22 (`06_FA_decree_binds` edit 3) -- an answered writ is one the actor's own ledger holds his answer to")


def answered_writs(p: Person) -> set:
    """THE WRITS `p` HAS ANSWERED (complied with, defied, or read otherwise and won), by his own ledger (`WRIT_ANSWERED_KINDS`, his own doing): `writs_addressed` nets them and the `awaiting` stem refuses a second answer."""
    return {c.subject for c in p.ledger if c.predicate in WRIT_ANSWERED_KINDS and c.doer == p.id}


def _answered_already(w: World, pid: str, rid: str) -> bool:
    """HAS `pid` ANSWERED THE WRIT `rid` ON AN EARLIER DAY OF THIS SEASON -- his own act's logged Event of `WRIT_ANSWERED_KINDS`. What he chose to do in a stretch is folded day by day and
    witnessed at its end (v17 M.C), so an answer of day 3 is in the log and not yet in his ledger when his reading of the same order comes up on day 4 (ORDERS/3: only one of them stands)."""
    for e in reversed(w.log):
        if e.emitted_at < w.tick:
            break
        if e.kind in WRIT_ANSWERED_KINDS and (a := causing_act(w, e)) is not None and a.actor == pid and subject_of(a) == rid:
            return True
    return False


def writs_addressed(w: World, p: Person, held: bool = False) -> tuple:
    """THE WRITS ADDRESSED TO `p` THAT ARE HIS TO ANSWER (B21.22, `06_FA_decree_binds` edit 3, rulings A-21, A-22;
    was `writs_held`, v9 IN-09, H-203), sorted by id: the Records of a `RECORD_REFERENT_KINDS` kind
    (`data/verbs.py`, derived off the rows declaring `referent_class: Record`: `dispensation`, `challenge`) whose
    addressee list names him (`person_q.addressed_to`, the one owner of the addressee test) and that reach him by
    either of two clauses, minus those he has already answered:

      1. THE PAPER -- he holds it, on his own live `hold` edge. #453 `:502`: *"the executor holds the writ ...
         `comply` forms on the held writ"*. A writ is minted into its maker's hand (ED-IN-0292 (1), RULED NO), so a
         holder who is not an addressee is the issuer or a custodian, and is offered nothing.
      2. THE TERMS -- his own ledger holds a content claim on it (`person_q.content_said`) whose addressee key names
         him, the writ's kind and minting verb are proclaimed (`rosters.yaml: proclaimed`, A-21: whoever learns of a
         decree holds its terms), and the issuing seat COMMANDS him (`commands`, A-22): `issuer` and seat read off the
         creating act (`_creating_act`, `issuing_seat`). A writ whose addressee the seat does not command is a petition
         to him, not an order, and forms no answer. A challenge is not proclaimed, so `accept`'s kind reaches a
         person here only by the paper (`challenges_heard` stamps the one he has heard of). A bystander who knows the
         terms is not an addressee and is offered nothing [ASSUMPTION: A-21's "and may answer it without holding
         paper" is read as the answer of those the decree binds -- basis: A-21 answers how a decree reaches its
         addressee, A-22 whom a seat binds; revert: drop the addressee conjunct of this clause].
      3. LESS THE ANSWERED -- a writ on which his own ledger holds a `WRIT_ANSWERED_KINDS` claim of his own doing
         (`Claim.doer`, stamped by WITNESS on the actor's own deposits) is not offered again: the standing scene tax
         `writs_held` recorded ("NO 'ALREADY ANSWERED' DECLINE", H-203) is closed. A witnessed answer of another
         person on the same writ is not his. Nor is a SPENT challenge (`is_spent`, B28.07): the paper a `give` put in
         the challenged man's hand stays there after he fought it, and offers no second `accept`.

    `held=True` asks clause 1 alone and nets nothing: `admits_audience`'s writ limb, since entry on a writ is the
    paper's, and holding the invitation still admits him once he has answered it [ASSUMPTION: the net is the
    formation's, not the gate's -- basis: edit 3, "`admits_audience` keeps asking for a *held* writ"; revert: net
    there too].

    A STANDING OCCASION, `vacancies`' shape: resolver-side and read-only, it supplies Record IDS, which
    `questions_for` adds to the question the person answers as CLASSED referents, and whether the act then passes is
    the fold's (the rows' typed cells: the actor's own ledger holds a claim on the writ). It reads `p`'s own edges and
    ledger, the store for the kinds and content of the Records they name, and the log for a proclaimed writ's creating
    act. `()` for nearly everyone."""
    out = {t.object for t in p.tenures
           if t.kind == "hold" and t.live and t.object in w.records
           and w.records[t.object].kind in RECORD_REFERENT_KINDS
           and addressed_to(w.records[t.object].subject_matter, p.id)}
    if held:
        return tuple(sorted(out))
    tried = set()
    for c in p.ledger:
        rec = w.records.get(c.subject)
        if (rec is None or c.subject in out or c.subject in tried or rec.kind not in RECORD_REFERENT_KINDS
                or rec.kind not in PROCLAIMED or not addressed_to(content_said(c), p.id)):
            continue
        tried.add(rec.id)
        seat = issuing_seat(w, rec.id, frozenset(PROCLAIMED[rec.kind]))
        if seat is not None and commands(w, getattr(_creating_act(w, rec.id), "actor", None), seat, p.id):
            out.add(rec.id)
    # ED-FA-0059: nor a lapsed writ -- `comply` and `evade / defy` ask `stage_open`, so it could never be answered and would be offered for ever. A challenge closes by its own read.
    return tuple(sorted(rid for rid in out - answered_writs(p) if (challenge_open(w, w.records[rid], p.id) if w.records[rid].kind == CHALLENGE_KIND else
                                                                  not is_spent(w.records[rid]) and (not w.records[rid].stages or a_stage_unmatured(w, w.records[rid])))))


#: B28.02 (S1-B §1): THE KINDS A TENDER OF A DOCUMENT IS WITNESSED AS -- every kind the `rosters.yaml: delivery_sourced` rows emit at any band (`give`: the hold taken,
#: the protest, the tender declined at Failure), derived off the rows and never spelt here. A ceded rung's kind is among them and names a rung, never a Record, so `served` never reads it.
TENDER_KINDS = frozenset(k for v in DELIVERY_SOURCED for k in VERB_TABLE[v].emits)
#: WAR/1: WHAT THE CHALLENGED HEARS WHEN HE IS CALLED OUT TO HIS FACE -- the call-out made (`challenge.issued`) or laughed off (`challenge.failed`),
#: the first kind of each of those bands of the row. A firsthand claim of either on the challenge's Record serves it (`served_at`).
CHALLENGE_SPOKEN_KINDS = frozenset(VERB_TABLE["challenge"].emits_at(DEGREE_LABEL[d])[0] for d in (Degree.SUCCESS, Degree.FAILURE))


def served(w: World, rid, pid) -> bool:
    """IS THE DOCUMENT `rid` SERVED ON `pid` (B28.02, S1-B §1; the glossary's *service*) -- `pid` is among its addressees (`person_q.addressees_of`, the one owner of the
    addressee key, read off the Record's own `subject_matter`) and his own ledger holds a FIRSTHAND claim of a tender of it: a claim on `rid` of a `TENDER_KINDS` kind, which
    WITNESS deposits to whoever stood by the hand-over as for any Event naming the Record. Whether he took it does not matter: at Failure the hold does not move and the claim of the
    declined tender is service all the same. The answer windows (a challenge's, a writ's evasion) start from it. It is no finer than its claim: a `TENDER_KINDS` claim carries neither its degree nor the person tendered to, so any refusal of a `give` of the Record (`give.refused` is the kind of every clause refusal too) that `pid` stood by counts. A told copy is not service (the paper was not put before him), nor is
    a claim held by a man the paper does not name. `False` for a Record the store lacks. B28.06: `served_at`'s answer, not `None`."""
    return served_at(w, rid, pid) is not None


def served_at(w: World, rid, pid) -> Optional[int]:
    """THE TICK THE DOCUMENT `rid` WAS FIRST SERVED ON `pid` (B28.06, S1-D §3: the answer window starts from it), or `None` where it is not served (`served`'s reading,
    of which this is the one body): the earliest `when` among his firsthand claims of a tender of it, and for a challenge of having heard it in person
    (`CHALLENGE_SPOKEN_KINDS`, WAR/1)."""
    rec = w.records.get(rid) if isinstance(rid, str) else None
    p = w.persons.get(pid) if isinstance(pid, str) else None
    if rec is None or p is None or pid not in addressees_of(rec.subject_matter):
        return None
    kinds = TENDER_KINDS | CHALLENGE_SPOKEN_KINDS if rec.kind == CHALLENGE_KIND else TENDER_KINDS
    return min((c.when for c in p.ledger if c.subject == rid and c.predicate in kinds and c.firsthand), default=None)


def challenge_declined_by(w: World, rid: str) -> Optional[str]:
    """THE CHALLENGED MAN WHOSE CHALLENGE `rid` NOW READS AS DECLINED (B28.06, S1-D §3; C3-C7: declined is computed when read, D-48's precedent), or `None`. Asked by WITNESS
    when MATTER ripens a stage of the Record (`term.matured`), so the reading is stored nowhere but in the ledgers it reaches. All must hold: `rid` is a `challenge`
    Record not laughed off, its challenger alive; it was served on its addressee (`served_at`) at least `Fixtures.challenge_answer_ticks` ticks ago; his own ledger holds no claim of his own doing about it of
    a kind that answers it (`CHALLENGE_ANSWER_KINDS`: he never accepted); and no earlier ripening of it at or after that due tick has already read it (a ripening of
    an earlier tick in the log; one decline per challenge). Resolver-side and read-only."""
    rec = w.records.get(rid) if isinstance(rid, str) else None
    if rec is None or rec.kind != CHALLENGE_KIND or rec.subject_matter.get("force") == DEGREE_LABEL[Degree.FAILURE]:
        return None                                    # WAR/1: a call-out laughed off costs its refuser nothing
    if any(held_in_place(w, who) and w.persons[who].hurt_at != w.tick for who in (rec.subject_matter.get(CHALLENGER_KEY), *addressees_of(rec.subject_matter))):
        return None                                    # WOUNDS: nobody declines who cannot fight, or whose challenger cannot; a blow at this barrier came after the window
    if _call_out_void(w, rec):
        return None                                    # nobody declines a dead man: the chance to answer him went with him
    return _served_unanswered(w, rec, CHALLENGE_ANSWER_KINDS)


def _served_unanswered(w: World, rec, answers: frozenset) -> Optional[str]:
    """THE ONE BODY of `challenge_declined_by` and `citation_lapsed_by`: the first addressee of `rec` it was served on (`served_at`) at least `Fixtures.challenge_answer_ticks`
    ticks ago whose own ledger holds no claim of his own doing about it of a kind in `answers`, and whose window no earlier ripening of the Record has already read; else `None`."""
    rid = rec.id
    for pid in addressees_of(rec.subject_matter):
        at = served_at(w, rid, pid)
        if at is None:
            continue
        due = at + w.fixtures.get("challenge_answer_ticks")
        p = w.persons.get(pid)
        if p is None or due > w.tick or any(c.doer == pid and c.subject == rid and c.predicate in answers for c in p.ledger):
            continue
        if any(x.kind == STAGE_MATURED_KIND and due <= x.emitted_at < w.tick and any(c.subject == rid for c in x.changes) for x in w.log):
            continue
        return pid
    return None


def is_citation(w: World, rec) -> bool:
    """v16 R04.c3 B28.33 (CR-61's citation clause): IS `rec` A CITATION -- a `dispensation` whose `terms` names a case file (a Record of `CASE_KIND`), which `open_case` draws up
    beside the file, addressed to the party (`loop/effects_information.py::_eff_open_case`). Read off the Record's own content, never off the verb that made it."""
    content = getattr(rec, "subject_matter", None)
    terms = content.get("terms") if getattr(rec, "kind", None) == "dispensation" and isinstance(content, dict) else None
    return isinstance(terms, str) and getattr(w.records.get(terms), "kind", None) == CASE_KIND


def citation_lapsed_by(w: World, rid: str) -> Optional[str]:
    """THE PARTY WHOSE CITATION `rid` NOW READS AS LAPSED (v16 R04.c3 B28.33; CR-61: "an unserved warrant lapses visibly"), or `None` -- `challenge_declined_by`'s reading on a
    citation (`is_citation`): served on him at least `challenge_answer_ticks` ago, and no answer of his own doing to it (`WRIT_ANSWERED_KINDS`: he neither complied nor
    evaded or defied it, each of which is a deed already). Asked by WITNESS when MATTER ripens a stage of the Record. [ASSUMPTION; medium; Jordan to correct -- basis: one
    window for a served paper's answer, the challenge's; revert: a window of its own.]"""
    rec = w.records.get(rid) if isinstance(rid, str) else None
    if rec is None or not is_citation(w, rec):
        return None
    return _served_unanswered(w, rec, WRIT_ANSWERED_KINDS)


def writs_inherited(w: World, p: Person) -> tuple:
    """THE WRITS HIS PREDECESSOR ISSUED THROUGH A SEAT `p` NOW HOLDS (B21.66, `IS-B3-FA-06`, replacing `U5d_FA_owed_edits` §9; rulings
    A-21, `04` §C.2 reading (i)), sorted by id: the Records of a `PROCLAIMED` kind whose issuing seat (`issuing_seat`, read off the
    creating act) is a seat of `p`'s own live `hold`s, whose creating act `p` did not do himself, and whose terms `p`'s OWN ledger
    holds a content claim of that is not his own doing (`content_said`; A-21: a decree is proclaimed, so whoever heard it knows its
    terms). The occasion for his CONFIRMATION: `questions_for` stamps the Propositions these writs order, the existing `issue` row forms
    on them with the predecessor's terms as its content, and the `issue` he then draws is the confirmation. No new verb, no new basis.

    ⚠ NOTHING HERE DECIDES AND NOTHING IS PASSED ON: the writ is not carried over to him (`04` §C.2's enumeration is complete); a writ he
    does not confirm has no holder, its addressees still hold its terms as claims, and a `comply` or `evade / defy` on it is answered by
    nobody until he issues. A writ he HAS confirmed is the one his own `issue` minted, issued by his own act, so it is not listed
    here. Resolver-side and read-only, `writs_addressed`'s shape (his own edges and ledger, the store for the kind, the log for the
    creating act); `()` for nearly everyone, and for a person with no seat of his own."""
    mine = {t.object for t in w.seat_holds(p.id)}
    if not mine:
        return ()
    out, tried = set(), set()
    for c in p.ledger:
        rec = w.records.get(c.subject)
        if (rec is None or c.subject in tried or c.doer == p.id or rec.kind not in PROCLAIMED
                or content_said(c) is None):
            continue
        tried.add(rec.id)
        seat = issuing_seat(w, rec.id, frozenset(PROCLAIMED[rec.kind]))
        if seat in mine and getattr(_creating_act(w, rec.id), "actor", None) != p.id:
            out.add(rec.id)
    return tuple(sorted(out))


def inherited_terms(w: World, p: Person) -> tuple:
    """THE PROPOSITIONS THE WRITS `writs_inherited` NAMES ORDER (B21.66), sorted by id, each once: the writ's `terms`
    (`person_q.ABOUT_KEYS`, the one owner of what a document is about) where that is a Proposition (`World.class_of`) -- `issue`'s
    `referent_class` (B21.54), so what `questions_for` stamps is what the confirming `issue` forms on. A writ whose terms name a
    person (a `dispatch`'s order, the man sent) or anything else is the predecessor's act to make again by his own row, not a
    Proposition to confirm, and names none."""
    terms = {w.records[r].subject_matter.get(ABOUT_KEYS.get(w.records[r].kind)) for r in writs_inherited(w, p)
             if isinstance(w.records[r].subject_matter, dict)}
    return tuple(sorted(t for t in terms if isinstance(t, str) and w.class_of(t) == "Proposition"))


def addressed_records(w: World, p: Person, kind: str, named: Optional[frozenset] = None) -> tuple:
    """THE RECORDS OF `kind` ADDRESSED TO `p` THAT HE HAS HEARD OF (B11 lane A, carrying
    `proposals/2026-11-12-subsystem-audit-suite/proposals/14_VERBS_PHYSICAL_A_custody_and_force.md` A0 [ASSUMPTION;
    medium; Jordan to correct; revert: return `()`]), sorted by id: each Record of that kind whose addressee list
    names him (`person_q.addressed_to`, the one owner `writs_addressed` asks too) and whose id his own ledger names
    (`person_q.ledger_names`: he saw it made, or was told of it). A document addressed to a man who has not heard of it
    is not his business. No mint and no custody: the Record stays in its maker's hand (ED-IN-0292 (1), RULED NO, stands).
    `named` is `ledger_names(p.ledger)` when the caller holds it already. Resolver-side, read-only."""
    told = ledger_names(p.ledger) if named is None else named
    return tuple(sorted(rid for rid, r in w.records.items()
                        if r.kind == kind and rid in told and addressed_to(r.subject_matter, p.id)))


#: B28.07 (S1-D edit 6a): THE STAGE A FOUGHT CHALLENGE CARRIES, `(tick, SPENT_STAGE, the accept's act id, the band it was fought to)`, written by
#: `loop/effects_combat.py::_eff_kill` and read by `challenges_heard`: a challenge already fought licenses no second fight. Four cells, never a
#: clock's three (`state/carriers.py::is_clock_stage`), so MATTER ripens nothing for it. [ASSUMPTION: the name -- U3 §11 hands it to U1, undecided]
SPENT_STAGE = "spent"

#: B28.06 step 3 (S1-D §3): THE LABEL OF A CHALLENGE'S ANSWER WINDOW, the clock stage `(served tick + challenge_answer_ticks, ANSWER_STAGE, the give's act id)` that
#: `loop/effects_information.py::_eff_give` winds when the hand-over serves the challenge on its addressee. Three cells (`state/carriers.py::is_clock_stage`), so MATTER
#: ripens it at its due tick and WITNESS asks `challenge_declined_by` then, however late after the mint the challenge was served.
ANSWER_STAGE = "answer"


def is_spent(rec) -> bool:
    """DOES RECORD `rec` CARRY THE `SPENT_STAGE` (B28.07)? The one test both routes an `accept` forms by ask -- `challenges_heard` (the challenge
    heard of) and `writs_addressed`' net (the paper held, once a `give` has put it in the challenged man's hand) -- so neither offers a fought
    challenge again."""
    return any(isinstance(st, tuple) and len(st) > 1 and st[1] == SPENT_STAGE for st in rec.stages)


def _call_out_void(w: World, rec) -> bool:
    """Is the man who called it out gone from the world (`World.remove_person`; one who has only walked away is not), or has he called the same man out anew (`_call_outs`)?"""
    challenger = rec.subject_matter.get(CHALLENGER_KEY)
    return challenger not in w.persons or any(_call_outs(w, challenger, who)[-1:] != [rec] for who in addressees_of(rec.subject_matter))


def _call_outs(w: World, challenger, who) -> list:
    """`challenger`'s challenges of `who`, the newest last: a newer one takes the place of one he never heard (`challenge_stands`), so only the last can be open."""
    return sorted((r for r in w.records.values() if r.kind == CHALLENGE_KIND and r.subject_matter.get(CHALLENGER_KEY) == challenger
                   and who in addressees_of(r.subject_matter)), key=lambda r: made_at(w, r.id) or 0)


def challenge_open(w: World, rec, pid: str) -> bool:
    """WAR/1: IS CHALLENGE `rec` STILL `pid`'s TO ANSWER -- the one reading, asked by the prompt (`challenges_heard`, `writs_addressed`), by `accept`'s cell
    (`answerable`) and by a second `challenge` (`challenge_stands`). Closed once its challenger is dead or has called him out anew (`_call_out_void`), once fought (`is_spent`), once his own ledger holds an answer of his (a duel that
    ended untouched spends nothing), or once the answer window has passed since it was served on him (`served_at` + `challenge_answer_ticks`). The season
    the window ends in stays open until the ripening is read: once his ledger holds his own `challenge.declined` of that season, later laps find it closed."""
    if is_spent(rec) or _call_out_void(w, rec):
        return False
    p = w.persons.get(pid)
    declared = VERB_TABLE["accept"].emits_at(DECLARED)     # an `accept` only declared may yet be refused at the fight, and then nothing was answered
    if p is not None and any(c.doer == pid and c.subject == rec.id and c.predicate in CHALLENGE_ANSWER_KINDS and c.predicate not in declared
                             for c in p.ledger):
        return False
    at = served_at(w, rec.id, pid)
    if at is None:
        return True
    due = at + w.fixtures.get("challenge_answer_ticks")
    return w.tick < due or (w.tick == due and not any(c.predicate == CHALLENGE_DECLINED_KIND and c.doer == pid and c.when == due for c in p.ledger))


def challenge_stands(w: World, challenger: str, who) -> bool:
    """Has `challenger` a call-out of `who` still open (`challenge_open`), landed or laughed off? A second to the same man is refused while it is (`_eff_challenge`), and so not
    offered (`disputes_held`). One he never heard (either of them left before the lap was witnessed) stands for the answer window from the day it was spoken."""
    last = _call_outs(w, challenger, who)[-1:]
    return any(challenge_open(w, r, who) and (served_at(w, r.id, who) is not None or w.tick <= (made_at(w, r.id) or 0) + w.fixtures.get("challenge_answer_ticks")) for r in last)


def challenges_heard(w: World, p: Person, named: Optional[frozenset] = None) -> tuple:
    """THE CHALLENGES ADDRESSED TO `p` THAT HE HAS HEARD OF (`addressed_records`, `CHALLENGE_KIND`), the occasion
    `accept` forms on (14_VERBS_PHYSICAL_A A4): a challenge is minted into the challenger's hand and reaches the
    challenged by his hearing it spoken (WAR/1), or by a `give`. Stamped by `questions_for` as `Record` (`World.class_of`); `accept`'s cell asks
    nothing of holding (`names:to`, `names:actor`, `answerable`, `with`, `individual`). `()` for nearly everyone.
    B28.07 (S1-D edit 6a), widened by WAR/1: a challenge no longer open to him (`challenge_open`: fought, answered or lapsed) is not heard."""
    return tuple(rid for rid in addressed_records(w, p, CHALLENGE_KIND, named) if challenge_open(w, w.records[rid], p.id))


def warrants_for(w: World, actor: str, named: str, verb: str = "arrest") -> tuple:
    """THE WARRANTS `actor` MAY ACT ON, NAMING `named`, for `verb` (B29.01, `14_VERBS_PHYSICAL_A_custody_and_force` A1 [ASSUMPTION; medium;
    Jordan to correct; revert: the held half alone]) -- the ids of the Records of `verb`'s warrant kind
    (`rosters.yaml: warrant_sourced`, `data/verbs.py::WARRANT_SOURCED`) whose about-key content (`person_q.ABOUT_KEYS`) says `named` and that
    are EITHER on his own live `hold` edges, in tenure order, OR ADDRESSED TO HIM AND HEARD OF (`addressed_records`), in id order: a warrant
    reaches the man it orders by the paper in his hand or by the order he was told. Each id once. World-side, read-only: the effect owns the
    licence because the gate never reads a Record's content (K-52); the person-side twin is `decision/options.py::opening_set`'s `warranted`,
    on his own ledger. `arrest` and `seize` read it (`loop/effects_information.py`), each its own kind (today the same one)."""
    kind = WARRANT_SOURCED[verb]
    key = ABOUT_KEYS[kind]
    out = []
    for t in w.tenures:
        if t.kind != "hold" or not t.live or t.subject != actor or t.object not in w.records:
            continue
        rec = w.records[t.object]
        sm = rec.subject_matter
        if rec.kind == kind and is_warrant(kind, sm) and sm.get(key) == named:
            out.append(t.object)
    p = w.persons.get(actor)
    if p is not None:
        out.extend(rid for rid in addressed_records(w, p, kind) if is_warrant(kind, w.records[rid].subject_matter) and w.records[rid].subject_matter.get(key) == named)
    return tuple(dict.fromkeys(out))


def held_resolutions(w: World, person: Optional[str]) -> tuple:
    """THE RESOLUTIONS `person` HOLDS (v11 CR-36, B21c.04) -- the ids, in tenure order and each once, of the Records of `RESOLUTION_KIND` on
    his own live `hold` edges whose content is a dict (`RESOLUTION_SEAT_KEY` names the seat). `()` for no such person. Read by `vacancies`
    (the seats a conferrer may confirm) and `confirming_resolutions`, below (which of them licenses a conferee)."""
    p = w.persons.get(person)
    if p is None:
        return ()
    return tuple(dict.fromkeys(
        t.object for t in p.tenures
        if t.kind == "hold" and t.live and t.subject == person and t.object in w.records
        and w.records[t.object].kind == RESOLUTION_KIND and isinstance(w.records[t.object].subject_matter, dict)))


# The verb whose act mints a `resolution` (`loop/effects_information.py::_eff_determine`'s Record disposal site): a `resolution` another
# verb made -- a `create_record` declaring the kind -- is no body's decision and confirms nothing.
_NOMINATING_VERBS = frozenset({BENCH_BASIS})


def confirming_resolutions(w: World, actor: Optional[str], via: Optional[str], seat: Optional[str], conferee: Optional[str] = None) -> tuple:
    """v11 CR-36 (B21c.04) step 4: THE RESOLUTIONS THAT LICENSE `actor`'S `confer` OF `seat` ON `conferee` THROUGH `via` -- the ids, in tenure
    order, of the `resolution` Records (`data/rosters.py::RESOLUTION_KIND`) on `actor`'s own live `hold` edges whose `terms` is `seat` and
    whose addressee list names `conferee`, and whose CREATING ACT was a determination exercised through a seat other than `via` (the
    two-seat clause: one body names, another seat confirms). The creating Act is read as `_eff_arrest` reads a warrant's
    (`issuing_seat`: the `via` of the act that caused the Event first naming the Record), because a Record carries no field naming
    its maker (the step-6 SITE check): a Record no logged Event names -- a hand-planted one -- has no readable creating act and licenses
    nothing. `warrants_for`'s shape (`warrant_sourced`), read world-side because the gate never reads a Record's content (K-52).
    Asked by `_req_confer` (`nomination`) and again by `_eff_confer` (the decline), for a seat whose basis is in `CONFIRMED_BASES`; and
    (v11 CR-37, B21c.05) by `_req_revoke` (`concurrence`) and again by `_eff_revoke`, `conferee` then the seat's current holder, for a seat
    whose revocation basis is in `CONCURRED_BASES` (the carried motion a concurring body's `revoke` needs). v12 B24a.01 (CR-58): a `conferee`
    of `None` asks no addressee, and a `via` of `None` (an owner's act through no seat) no two-seat clause -- `consented`'s reading of *a
    resolution naming this object*; this moved here from `loop/predicates.py` so the `consent` stem and the preconditions read ONE reader."""
    addressee = RECORD_CONTENT.get("addressee")
    return tuple(rid for rid in held_resolutions(w, actor)
                 if _confirms(w, rid, seat, via) and (conferee is None or conferee in (w.records[rid].subject_matter.get(addressee) or ())))


def _confirms(w: World, rid: str, obj: Optional[str], via: Optional[str]) -> bool:
    """DOES THE RESOLUTION `rid` NAME `obj`, MADE BY A DETERMINATION THROUGH A SEAT OTHER THAN `via` (the two-seat clause): the one test `confirming_resolutions` and `consented` both ask."""
    return w.records[rid].subject_matter.get(RESOLUTION_SEAT_KEY) == obj and issuing_seat(w, rid, _NOMINATING_VERBS) not in (None, via)


def needs_count(w: World, obj) -> bool:
    """B50.02: IS `obj` A RUNG OF A KIND `rosters.yaml: consent_acts` LISTS -- *a rung that needs a council's count*, the one predicate `consented` and `petition_seat` (at `RECORD_DISPOSAL`) both ask."""
    r = w.rungs.get(obj) if isinstance(obj, str) else None
    return r is not None and r.kind in CONSENT_RUNG_KINDS


def leave_stands(w: World, rid: str, verb: Optional[str]) -> bool:
    """v18 COUNCIL/2 [ASSUMPTION; Jordan to correct (the coordinator's decision); revert: return True]: DOES THE RESOLUTION `rid` STILL LICENSE `verb` -- a council's leave covers ONE levy, and only the act
    it was asked for. Read off the log, nothing stored on the paper:
      * ITS PURPOSE is the act the man it names had last been refused for want of a count when his request was docketed (`refusals`, the reading MATTER docketed it by): leave asked for a levy cedes no
        land, whatever he was refused while he waited. A request no refusal preceded asks for a levy; a resolution no request preceded (a hand-planted one) names no purpose, and `verb` `None` asks none;
      * SPENT once a man it names, or one who has held it (never its maker), has TAKEN a levy on its object since it was made, where a levy is what it was for. A levy the town resisted took nothing and
        spends nothing, and a levy spends no leave to cede."""
    said, maker, made = w.records[rid].subject_matter, issuer_of(w, rid), w.first_event_naming(rid)
    obj, named = said.get(RESOLUTION_SEAT_KEY), set(addressees_of(said))
    at = next((n for n, e in enumerate(w.log) if made is not None and e.id == made.id), len(w.log))
    docked = next((n for n in range(at - 1, -1, -1) if w.log[n].kind in DOCKETING_KINDS and (pet := _docketing_ref(w, w.log[n])) is not None
                   and petition_matter(w, pet) == obj and issuer_of(w, pet) in named), None)
    before = refusals(w.log[:at if docked is None else docked], w)
    purpose = next((before[(who, obj)] for who in sorted(named) if (who, obj) in before), None if docked is None else "requisition")
    if verb is not None and purpose not in (None, verb):
        return False
    users = (named | {t.subject for t in w.tenures if t.kind == "hold" and t.object == rid}) - {maker}
    return not any(e.kind in LEVY_TAKEN and purpose in (None, "requisition") and (a := causing_act(w, e)) is not None and a.actor in users and subject_of(a) == obj for e in w.log[at:])


def refusals(events, w: World) -> dict:
    """v18 COUNCIL/2: `{(who, what): verb}`, THE ACT EACH MAN WAS LAST REFUSED FOR WANT OF A COUNCIL'S COUNT among `events` (`UNLICENSED_KINDS`). The one owner of *what is his request for*: MATTER dockets a
    request by it (`dock_petitions`) and `leave_stands` reads the leave's purpose by it."""
    return {(a.actor, subject_of(a)): a.verb for e in events if e.kind in UNLICENSED_KINDS and (a := causing_act(w, e)) is not None}


def _levy_standing(w: World, actor: Optional[str], obj, via: str) -> tuple:
    """v19 LEVY: `(own, officer)` for a levy on `obj` through the seat `via`. THE SEAT'S LORD is the holder of the ground the seat sits on where someone else holds it (the actor is then an
    OFFICER, and serves him only if the seat is of the lord's faction), else the actor himself. `own`: the land is held (`governing_hold`) by the actor or by that lord. A SWORN VASSAL'S LAND IS THE
    VASSAL'S, not the lord's: a rung with a holder of its own is that holder's, and taking from it needs the council's leave (an order the vassal may defy is ORDERS')
    [ASSUMPTION; Jordan to correct: who an officer serves]."""
    seat = w.offices.get(via)
    ground = governing_hold(w, seat.rung) if seat is not None and seat.rung is not None else None
    officer = ground is not None and ground.subject != actor
    lord = ground.subject if officer else actor
    if officer and seat_faction(w, via) != faction_holding(w, lord):
        lord = None
    held = governing_hold(w, obj)
    return held is not None and held.subject in (actor, lord), officer


def consented(w: World, actor: Optional[str], obj, via: Optional[str] = None, verb: Optional[str] = None) -> bool:
    """v12 B24a.01 (CR-58): DOES THE ACTOR HOLD THE COUNCIL'S COUNT THE ACT ON `obj` NEEDS -- the `consent` stem's one answer. True for an `obj` that is
    no rung of a kind `rosters.yaml: consent_acts` lists (a handed Record, a seat, a hearth: nothing to count), else true when
    `confirming_resolutions` finds a resolution naming it in the actor's hand, or (v18, below) one addressed to him has been heard of. Which ACTS ask it is each verb row's `licence` conjunct; the empty list is
    the pre-item world. B50.02 (B50.01 (5.4)): `via` is the seat the act is exercised through, given to the two-seat clause -- a count the actor's own determination minted through that
    same seat is no licence for an act through it (one body names, another confirms); `None` (an act through no seat, a cession, the occasion `matters_awaiting` reads) asks no clause.
    v18 COUNCIL/2 [ASSUMPTION; Jordan to correct; revert: the held half alone]: OR A RESOLUTION ADDRESSED TO HIM THAT HE HAS HEARD OF (`addressed_records`; `warrants_for`'s rule for a warrant), the paper
    staying in its maker's hand (the two-seat clause is asked of it too); and NEVER ONE HE DETERMINED HIMSELF, through whichever seat he now acts, so no council licenses the man who sat it.
    AND A LEAVE IS FOR ONE ACT (`leave_stands`): `verb` is the act that asks, and `None` asks no purpose.
    v19 LEVY: A LEVY (`requisition`) ON THE SEAT'S LORD'S OWN LAND NEEDS NO LEAVE, AND AN OFFICER HAS NONE TO GET FOR ANY OTHER (`_levy_standing`); only a lord levying land that is not his asks a
    count. With no `via` (what he may petition or convene about) every seat of his that may `issue` is read: nothing is lacking if one levies the land freely, or if all are an officer's."""
    p = w.persons.get(actor)
    if verb == "requisition" and p is not None and obj in w.rungs:      # before `needs_count`: an officer's limit holds on a household's store too, which needs no count
        seats = [via] if via is not None else [t.object for t in w.seat_holds(actor) if not LARDER_REMIT_ACTS.isdisjoint(t.granted_acts) and purview_reaches(w, w.offices[t.object], obj)]
        standing = [_levy_standing(w, actor, obj, s) for s in seats]
        if any(own for own, _ in standing):
            return True
        if standing and all(officer for _, officer in standing):
            return via is None
    if not needs_count(w, obj):
        return True
    known = dict.fromkeys((*held_resolutions(w, actor), *(addressed_records(w, p, RESOLUTION_KIND) if p is not None else ())))
    return any(_confirms(w, rid, obj, via) and issuer_of(w, rid) != actor and leave_stands(w, rid, verb) for rid in known)


def _warrant_custody_seat(w: World, actor: str, prisoner: str, verb: str = "arrest") -> Optional[str]:
    """THE SEAT A CUSTODY OF `prisoner` GOES TO: the issuing seat (`issuing_seat`) of the first warrant `warrants_for` reads for `actor`
    (held in tenure order, then addressed and heard of by id) whose seat's holder could close it (`_may_close_custody`); `None` where none
    does. The one owner of `arrest`'s rule, which `capture`'s custody reads too (`14_VERBS_PHYSICAL_A` A1, A2)."""
    return next((s for s in (issuing_seat(w, rid) for rid in warrants_for(w, actor, prisoner, verb))
                 if s is not None and _may_close_custody(w, s, prisoner)), None)


def _nearest_custody_seat(w: World, via: str, prisoner: str) -> Optional[str]:
    """WAR/5: THE NEAREST SEAT AT OR ABOVE THE EXERCISED SEAT `via` WHOSE HOLDER COULD CLOSE A CUSTODY OF `prisoner` (`_may_close_custody`): `via` itself,
    then the seats anchored on its rung and on each rung above (`containment.ancestry`), in id order at each; `None` where none can. `capture`'s custody,
    and what a refusal before the fight asks. WOUNDS (CRT-008): of the exercised seat's own faction first, else of one not at war with it."""
    if _may_close_custody(w, via, prisoner):
        return via
    seat = w.offices.get(via)
    if seat is None or seat.rung is None:
        return None
    own = seat_faction(w, via)
    above = [oid for rung in ancestry(w, seat.rung) for oid in sorted(o for o, off in w.offices.items() if off.rung == rung)]
    for allowed in (lambda f: f == own, lambda f: own is None or f is None or not at_war(w, own, f)):     # own faction first, never an enemy's court
        for oid in above:
            if allowed(seat_faction(w, oid)) and _may_close_custody(w, oid, prisoner):
                return oid
    return None


def _may_close_custody(w: World, seat: str, prisoner: str) -> bool:
    """Could the seat's LIVE HOLDER close a `detain` the prisoner owns on it -- `may_determine`, the
    predicate `state/gate.py`'s `determination` clause closes a restraint under (`pardon`'s basis)? An
    unheld seat closes nothing."""
    held = hold_force(w, seat)
    return held is not None and may_determine(w, held.subject, seat, prisoner)


def custody_seat(w: World, actor: str, via: Optional[str], prisoner: str) -> Optional[str]:
    """REFUSE/2: THE SEAT A CAPTURE OF `prisoner` BY `actor` THROUGH `via` WOULD HOLD HIM ON, or `None` where the fight could hold nobody: he is already in custody
    (`restrained`), the exercised seat may not take him (`may_warrant`), or no warrant's court (`_warrant_custody_seat`) and no seat at or above `via`
    (`_nearest_custody_seat`) could close the custody. One owner, asked by `capture`'s cell before the fight (`holdable`) and by `_eff_capture` after it."""
    if via is None or restrained(w, prisoner, DETAIN_KIND) or not may_warrant(w, actor, via, prisoner):
        return None
    return _warrant_custody_seat(w, actor, prisoner) or _nearest_custody_seat(w, via, prisoner)


def keeps_store(w: World, actor: str, via: Optional[str], rung: str) -> bool:
    """REFUSE/3: MAY `actor` GIVE OUT OF THE STORE AT `rung` -- it is his own (`keeper_of`'s first case), he lives in it (`lives_in`, never where he merely stands), holds the rung
    (`hold_force`), or governs it through the seat the act names (`via`: a seat he sits in, `seat_hold`, whose purview reaches it, `purview_reaches`). A seat the act does not name
    lends nothing, and a man in custody spends neither his land's store nor his seat's (`gate._seat_grants`' rule): a lord often holds the ground his treasury stands on."""
    p, held = w.persons[actor], hold_force(w, rung)
    if rung == actor or lives_in(p) == rung:
        return True
    return not in_custody(p.tenures) and ((held is not None and held.subject == actor) or (seat_hold(w, actor, via) is not None and purview_reaches(w, w.offices[via], rung)))


def holds_against(w: World, p: Person, who: str) -> bool:
    """REFUSE/2: DOES `p` HOLD ANYTHING AGAINST `who` TO FORGIVE -- a stance row of his own (`held_against`) or a wrong (`holds_dispute`, at the World's fixtures). One owner,
    asked by `forgive`'s cell (`forgivable`) and by `_eff_forgive`."""
    fx = w.fixtures
    return bool(held_against(p, who)) or holds_kept(p, who) or holds_dispute(p, who, fx.get("scar_weight_shift"), fx.get("sworn_bond"), fx.get("deed_counterparty"), fx.get("scar_hold"),
                                                       fx.get("scar_primary_mass"), fx.get("kin_bond"), grievance_fade(fx, w.tick))     # B51.08: faded


def warrants_heard(w: World, p: Person) -> tuple:
    """THE PERSONS A WARRANT ADDRESSED TO `p` AND HEARD OF NAMES (B29.01, A1), sorted, each once: the about-key content
    (`person_q.ABOUT_KEYS`) of each `addressed_records(w, p, <the `arrest` warrant kind>)` that is a person (`World.class_of`) and not `p`
    himself. The occasion `arrest` forms on (`questions_for` stamps them as `Person`, the one pair per question `_stamped` keeps): a man named
    by an order he was told of is not a referent of any question he answers. A named Record, Proposition or place is `seize`'s or `commit`'s
    and stamps nothing here. `()` for nearly everyone."""
    kind = WARRANT_SOURCED["arrest"]
    key = ABOUT_KEYS[kind]
    named = {w.records[rid].subject_matter.get(key) for rid in addressed_records(w, p, kind) if is_warrant(kind, w.records[rid].subject_matter)}
    return tuple(sorted(n for n in named if isinstance(n, str) and n != p.id and w.class_of(n) == "Person"))


def records_held_for_holding_rows(w: World, p: Person) -> tuple:
    """THE RECORDS `p` HOLDS THAT A ROW ASKING HIM TO HOLD THEM ANSWERS (v10 REM-25, B10-05, AM-A-10; M19
    taken, [ASSUMPTION; medium; Jordan to correct]), sorted by id: the Records on `p`'s own live `hold`
    edges whose kind is one a `referent_class: Record` row whose typed cell asks `held_by` of `subject`
    asks `existence` of (`data/verbs.py::HOLDING_RECORD_KINDS`: `carry`'s `petition`, `found`'s and
    `build`'s `works`). The second half of the `Record` term, beside `writs_addressed`: THE ADDRESSEE TEST
    IS NOT HERE, because these rows ask only that the actor HOLD the document (a petitioner holds his
    petition from the mint and is not its addressee), while a writ reaches the person it orders (the
    addressee test is `comply`'s, kept in `writs_addressed`). `()` for nearly everyone.

    A STANDING OCCASION, `writs_addressed`'s shape: resolver-side and read-only, it supplies Record IDS,
    which `questions_for` adds to the question the person answers as CLASSED referents, and whether the
    act then passes is the fold's (the rows' typed cells). It reads `p`'s own edges and the store only
    for the kinds of the Records they name. ⚠ THE CLASS IS SHARED, as `Office` is between `confer` and
    `oblige`: a held petition is a `Record` for `comply` too (which forms on a Record his own ledger
    names and the fold refuses on `exists:dispensation`), and a held writ is a `Record` for `carry`.
    ⚠ NO 'ALREADY CARRIED' DECLINE, the scene tax `writs_addressed` had until B21.22 netted the answered: a holder who carried a petition is offered it again while he holds it (the fold's
    `docketed` decline refuses a second carry of one matter only while it stays on the docket; a
    `determine` ends the item and the holder may carry again). REVERT: drop the term in
    `questions_for` (and the three rows' `referent_class`)."""
    return papers_held(w, p, HOLDING_RECORD_KINDS - {WORKS_KIND})


def held_record_ids(w: World, p: Person) -> set:
    """THE RECORDS ON `p`'S OWN LIVE `hold` EDGES, as a set of ids: the one scan `papers_held`, `papers_damning`, `papers_consulted` and `papers_warranted` read
    (`p.tenures` are his own edges -- a Tenure is homed under its subject -- so no `subject` test is needed)."""
    return {t.object for t in p.tenures if t.kind == "hold" and t.live and t.object in w.records}


def papers_held(w: World, p: Person, kinds) -> tuple:
    """THE RECORDS ON `p`'S OWN LIVE `hold` EDGES WHOSE KIND IS IN `kinds`, sorted by id (v12 B26.09, `14_VERBS_MATERIAL_D` §3 [ASSUMPTION; medium; Jordan to correct; revert: drop the term in `questions_for`,
    the `Paper` class and `forge`'s `referent_class`]). Stamped by `questions_for` over `rosters.yaml: forgeable_kinds` as `Paper` (`data/verbs.py::PAPER_CLASS`, no collection, `Market`'s shape): `forge`
    alone declares it, so a held writ, sheet, account or case file is a thing he may copy and no other row forms on it (the Record is NOT also stamped `Record`: a held writ is `comply`'s only by
    `writs_held`'s addressee test). A STANDING OCCASION: resolver-side and read-only, his own edges and the store for the kinds; the fold's `existence` and `held_by` stay the checks. `()` for nearly everyone."""
    return tuple(sorted(rid for rid in held_record_ids(w, p) if w.records[rid].kind in kinds))


def papers_damning(w: World, p: Person) -> tuple:
    """THE PAPERS `p` HOLDS THAT NAME HIM, sorted by id (v12 B26.10, `14_VERBS_MATERIAL_D` §5 [ASSUMPTION; medium; Jordan to correct; revert: drop the term in
    `questions_for`, the `Damning` class and `destroy_record`'s `referent_class`, and withhold the verb again]): a Record on his own live `hold` edge whose content, AS HIS
    OWN `content:<kind>` CLAIM ON IT HOLDS IT, names him -- as its addressee (`named`, clause 3 of Q2's reader) or as what it is about (`person_q.ABOUT_KEYS`, the one
    owner of "what a document is about": an account or a case file on him). A paper whose content he does not hold names nobody to him. Stamped by `questions_for` as
    `Damning` (`data/verbs.py::DAMNING_CLASS`), which `destroy_record` alone declares, so a man burns only a paper he has read and that names him. A STANDING OCCASION:
    his own edges and his own ledger; the fold's `existence` and `held_by` stay the checks. `()` for nearly everyone."""
    held = held_record_ids(w, p)
    out = set()
    for c in p.ledger:
        if c.subject not in held or c.subject in out:
            continue
        said = content_said(c)
        if said is None:
            continue
        if p.id in named(c) or said.get(ABOUT_KEYS.get(content_kind(c))) == p.id:
            out.add(c.subject)
    return tuple(sorted(out))


def papers_consulted(w: World, p: Person, homes: Optional[dict] = None) -> tuple:
    """THE PAPERS `p` HAS HEARD OF THAT LIE WHERE HE STANDS, sorted by id (v12 B26.12, `14_VERBS_MATERIAL_E` §2 [ASSUMPTION; medium; Jordan to correct; revert: drop the term in
    `questions_for` and `OCCASION_TERMS`]): a Record he holds a claim about (any claim whose subject it is: a deed that made it, a told `content:<kind>`, a `held_by`), that he does not hold
    himself, and that is at his own rung (`place_of`: a paper is where its holder is). Stamped by `questions_for` as the bare `Record` and no `Record.<kind>`, which `research` alone keeps
    (`rosters.yaml: referent_classes`), so he may read a paper he knows of and `comply`, `carry`, `found` and `build` do not form on it. A STANDING OCCASION: his own ledger, the
    world's record store and its place; the cell's `existence` and `present_at` stay the checks. `()` for nearly everyone. `homes` is `home_map(w)` where the caller already
    built it (`questions_for`): `place_of` then reads it instead of rebuilding it per call, and still writes the trace row it would have."""
    here = place_of(w, p.id, homes)
    if here is None:
        return ()
    mine = held_record_ids(w, p)
    return tuple(sorted({c.subject for c in p.ledger
                         if c.subject in w.records and c.subject not in mine and place_of(w, c.subject, homes) == here}))


def sites_here(w: World, p: Person, homes: Optional[dict] = None) -> tuple:
    """THE SITES AT THE RUNG `p` STANDS IN, sorted by id (v12 B26.14, `14_VERBS_PHYSICAL_C` C1 [ASSUMPTION; medium; Jordan to correct; revert: drop the term in `questions_for` and
    `OCCASION_TERMS`]): each Site whose `rung` is `place_of(w, p.id)`. Stamped by `questions_for` as `Site`, so `examine` (a Site inquiry) forms on the place where he stands and may uncover,
    through `trail_of`'s written side, a deed done TO it (`site.damaged`, `covert_kinds`). `Paper`'s shape: rides a question he already has and never raises one (a place he stands in is
    no occasion to ask). The world's own sites and where he stands; `()` where he stands at no Site. `homes`: `papers_consulted`'s."""
    here = place_of(w, p.id, homes)
    if here is None:
        return ()
    return tuple(sorted(s.id for s in w.sites.values() if s.rung == here))


def place_here(w: World, p: Person, homes: Optional[dict] = None) -> tuple:
    """THE RUNG `p` STANDS IN, as a one-tuple, or `()` where he stands nowhere (v12 B26.15, `14_VERBS_PHYSICAL_C` C2 [ASSUMPTION; medium; Jordan to correct; revert: drop the term in
    `questions_for` and `OCCASION_TERMS`, and `surveil`'s `referent_class`]): `place_of(w, p.id)`. Stamped by `questions_for` as its own class (`Vantage`), so `surveil` (a Rung inquiry,
    which asks that the watcher be present at the place) forms on the place where he stands. `sites_here`' shape: rides a question he already has and never raises one. `homes`:
    `papers_consulted`'s."""
    here = place_of(w, p.id, homes)
    return () if here is None else (here,)


def papers_warranted(w: World, p: Person) -> tuple:
    """THE PAPERS A WARRANT `p` HOLDS REACHES, sorted by id (v12 B26.11, `14_VERBS_MATERIAL_D` §6, the Record half [ASSUMPTION; medium; Jordan to correct; revert: drop the term in
    `questions_for`, the `Warranted` class and `seize`'s `referent_class`]): for each `seize` warrant on his own live `hold` edge (`rosters.yaml: warrant_sourced`, its about-key
    `person_q.ABOUT_KEYS`), the Record it names, and, where it names a PERSON, the Records his own ledger says that person holds (`person_q.holders_named`, the one reader of who holds
    a thing as a person believes it). A paper he holds himself is none. Stamped by `questions_for` as `Warranted` (`data/verbs.py::WARRANTED_CLASS`), which `seize` alone declares; the
    effect (`_eff_seize`, through `_held_warrant_names`) reads the same licence world-side. His own edges and his own ledger, the store for the warrant's content as `warrants_for`
    reads it. `()` for nearly everyone."""
    kind = WARRANT_SOURCED["seize"]
    key = ABOUT_KEYS[kind]
    mine = held_record_ids(w, p)
    named_ids = {w.records[rid].subject_matter.get(key) for rid in mine
                 if w.records[rid].kind == kind and is_warrant(kind, w.records[rid].subject_matter)}
    named_ids.discard(None)
    if not named_ids:
        return ()
    out = {n for n in named_ids if n in w.records}
    persons = {n for n in named_ids if w.class_of(n) == "Person" and n != p.id}
    if persons:
        for rid in dict.fromkeys(c.subject for c in p.ledger if c.subject in w.records):
            if persons & set(holders_named(p.ledger, rid)):
                out.add(rid)
    return tuple(sorted(out - mine))


def works_unmade(w: World, p: Person) -> tuple:
    """`((works id, plan kind), ...)` FOR THE WORKS RECORDS ON `p`'S OWN LIVE `hold` EDGES WHOSE MADE THING (`made_id`) IS NOT YET IN `w.rungs` / `w.sites` (B12c.19,
    `14_VERBS_MATERIAL_C` §3 (a); [ASSUMPTION; medium; Jordan to correct; revert: `records_held_for_holding_rows` stamps the works kind again, drop this term in `questions_for` and
    `rosters.yaml: works_verbs`]), in id order, each once. His own paper and what his own works has made: the own-edge clause of FI-01's R-03. A works whose plan is no plain id reads
    as no works (`works_target`).

    A STANDING OCCASION, `records_held_for_holding_rows`' shape, which it leaves the works kind to: `questions_for` stamps the ids as `Record` (`found` and `build` declare the class)
    and carries each plan on the question (`Question.works`), so `decision/options.py::opening_set` forms `found` or `build` on a works whose plan the verb makes
    (`rosters.yaml: works_verbs`), and on no other Record. ⚠ NO 'CAN THE RUNG PAY' DECLINE: a works whose paying rung holds less than the price is formed and refused by the fold's `write`
    clause, the cost named and not prevented (B12c.20's question is what tells him). `places_in_need` reads the same pairs for the rung the works is paid from (B12c.12)."""
    out = {}
    for t in p.tenures:
        if t.kind != "hold" or not t.live or t.object in out:
            continue
        rec = w.records.get(t.object)
        plan = works_target(rec.kind, rec.subject_matter)[0] if rec is not None else None
        if plan is not None and (made := made_id(rec, plan)) not in w.rungs and made not in w.sites:
            out[t.object] = plan
    return tuple(sorted(out.items()))


def works_question(w: World, p: Person, rid: str) -> Question:
    """THE STANDING QUESTION A MASTER OF AN UNMADE WORKS IS ASKED (B12c.20, `14_VERBS_MATERIAL_C` §3 (a)(ii); [ASSUMPTION; medium; Jordan to correct; revert: drop (ii) -- the call in
    `questions_for` -- and the works waits on a referent coincidence]): `q:works:{rid}`, `claim_landed`, the works the one plain referent, `about` the newest content claim of it his OWN ledger holds
    (`content_said`: the deposit WITNESS makes for a Record its holder has come to hold), the docket question's shape -- a matter that waits until it is disposed of, the works until it is made. A
    master whose ledger holds no such claim (the authored works, minted with no Event) gets the `need` form `q:need:{rid}`, `about` the works itself, as a person with a vacancy and no question does.
    No source is added. Which verb forms on it is `opening_set`'s (`Question.works`), never this question's."""
    own = [c for c in p.ledger if c.subject == rid and content_said(c) is not None]
    if not own:
        return Question(f"q:need:{rid}", "need", (rid,), rid)
    return Question(f"q:works:{rid}", "claim_landed", (rid,), _reader_at(w, own).belief_among().id)


def works_sites(w: World, p: Person) -> tuple:
    """THE SITES A WORKS `p` HOLDS NAMES (v10 IN-45 (ii), B10-06; M5 option (B), [ASSUMPTION; medium; Jordan to
    correct; revert: drop the term in `questions_for`, and `work` forms only on a Site a question already names]),
    sorted by id: for each `works` Record on `p`'s own live `hold` edges, the Sites standing at the works' `at` rung
    whose kind is its `plan` -- `ceiling`'s own match (`works_for`: a works names a site when it plans that site's KIND
    at that site's RUNG), read from the works' side. H-165 limit 2's *'a person-side channel for a works'
    `{plan, at}`'*: `work` declares `referent_class: Unfinished` (B12c.22; was `Site`) and `opening_set` forms it on an
    `Unfinished`-classed referent only, and no question a master answers is about the fabric his works names, so without
    this term `work` forms for nobody even with a works held. A `plan` that is a Rung kind (a `hearth`) names no Site
    and yields none.

    A STANDING OCCASION, `records_held_for_holding_rows`' shape: resolver-side and read-only, it reads `p`'s own edges
    and the Sites the works names, and supplies Site IDS that `questions_for` adds to the question he answers as
    CLASSED referents (`questions_for` stamps them `Unfinished`, B12c.22); whether the act then passes is the fold's (`work`'s typed cell and eligibility: he is present at the site; `_eff_work`: the works' rise, which a
    site already at its ceiling stages as zero and the fold refuses as `work.unavailable`). ⚠ THE CLASS IS NO LONGER SHARED
    with `restore` (`Worn`, B12c.07): a fabric is offered `work` for the works his hand holds and `restore` for the fall he
    has heard of, by the same formula, `_rise`. ⚠ NO 'ALREADY AT ITS CEILING' DECLINE: a Site the works names
    that stands at full condition is offered and refused until the fabric the works builds is raised -- the cost is
    named, not prevented. REVERT: drop the term in `questions_for`."""
    targets = {works_target(w.records[t.object].kind, w.records[t.object].subject_matter)
               for t in p.tenures if t.kind == "hold" and t.live and t.object in w.records}
    # GOODS/1: ONLY WHERE HE STANDS, as `fabric_known` reads it. `work` asks presence, so a fabric offered to a man away from it is refused and teaches him that he is not there
    # (`present_at` False in his own ledger), which then keeps him from it after he arrives.
    here = place_of(w, p.id) if targets else None
    return tuple(sorted(s.id for s in w.sites.values() if s.rung == here and (s.kind, s.rung) in targets))


#: v12 B12a.66 (`16_PESSIMIST_WR_B` edit 4): the Event kinds WITNESS deposits as a claim whose subject is the Site that crossed or broke.
CROSSING_KINDS = frozenset(("condition.band_crossed", "site.ruptured"))


def crossed_sites(w: World, p: Person, since: Optional[tuple] = None) -> tuple:
    """THE SITES AT HIS OWN RUNG THAT A CROSSING OR A BREAK HAS JUST BEEN WITNESSED OF (v12 B12a.66, `16_PESSIMIST_WR_B` edit 4, [ASSUMPTION; medium;
    Jordan to correct; revert: drop the term in `questions_for`]), sorted by id: each Site that a claim NEW to `p` (`landing_floor`, the boundary Q2 reads)
    holds a `CROSSING_KINDS` Event of, where the Site stands at the rung `p` does (`place_of`, `with`'s one owner). A STANDING OCCASION, `works_sites`'
    shape: `questions_for` adds the ids to the question he answers as CLASSED referents (`_stamped`, `Site`), so a row declaring `Site` forms for him (`restore` declares `Worn`, `fabric_known`'s). Without it the
    Site reaches a question's classes only as the plain referent of its own `claim_landed` question, and only when that question sorts first.
    Resolver-side and read-only: `p`'s own ledger, and where the Site and he stand. `()` for a man who has witnessed no crossing beside him."""
    floor = landing_floor(w, since)
    seen = sorted({c.subject for c in p.ledger
                   if c.predicate in CROSSING_KINDS and (c.when, c.lap) >= floor and c.subject in w.sites})
    if not seen:
        return ()
    here = place_of(w, p.id)
    return tuple(s for s in seen if here is not None and place_of(w, s) == here)


def places_named(w: World, p: Person, named: Optional[frozenset] = None) -> tuple:
    """THE PLACES `p` HAS BEEN TOLD OF AND COULD SETTLE IN (v9 IN-45 `migrate`, H-168 limit 1,
    [ASSUMPTION; medium; Jordan to correct]), sorted by id: the Rungs among
    `person_q.ledger_names(p.ledger)` -- a claim about the place (a `stores.changed` larder he saw
    drawn, a `rung.founded` hearth, a seat's town a deposit names) or a held document whose
    `terms` names it -- that the §10 ladder will seat him in (`World.contain_ascends`, the one
    owner: never another person's rung) and that he does NOT ALREADY LIVE UNDER (his live `reside`
    edge and every rung above it, `ancestry`). H-168's design order, *"a question whose referent is
    ANOTHER place a person could live in"*: the destination channel `migrate`'s `to` binds, carried
    on the question he answers as `Rung`-classed referents (`_stamped`), so `to` still binds a
    referent and no operand is coined.

    `seats_named`' shape, one class over: reads `p`'s OWN LEDGER and his OWN `reside` edge; the World
    is asked only which ids are rungs (`World.class_of`, the class `_stamped` stamps, so a person's
    own `person`-kind rung, classed `Person`, is never stamped as a place) and what the ladder and
    the containment walk say. ⚠ ROOM IS NOT READ HERE: whether the place has room is the fold's
    (`migrate`'s `room` conjunct at admission, `world_q.has_room`, v10 REM-29; `verb_table.yaml`'s `migrate`
    note), so a person who wrongly hopes a full hearth has space still tries and is refused. ⚠ WHY
    NOT WHAT HE LIVES UNDER: a settler who already lives under `dest` changes no population and
    settles nowhere new (`_eff_migrate`'s newcomer rule), and his own residence is the refusal H-168
    limit 1 names. REVERT: exclude the residence alone, and a settler may re-seat himself at the
    town above his hearth. `named` is `ledger_names(p.ledger)` when the caller holds it already.
    The cheap tests run first (class, ladder, his own hearth) and the ancestry walk only for a
    survivor; `ancestry` includes its start, so a hearth is `under` itself."""
    if named is None:
        named = ledger_names(p.ledger)
    cands = [r for r in named if w.class_of(r) == "Rung" and w.contain_ascends(p.id, r)]
    if not cands:
        return ()
    homes = {t.object for t in p.tenures if t.kind == RESIDE_KIND and t.live}
    cands = [r for r in cands if r not in homes]
    if not cands:
        return ()
    under = {r for h in homes for r in ancestry(w, h)}
    return tuple(sorted(r for r in cands if r not in under))


def arrival_only(w: World, rung_id) -> bool:
    """ED-IN-0306 phase 5: is `rung_id` a rung only an arriving army is placed at (`rosters.yaml: arrival_only_kinds`)? The one reading of the roster for `_eff_move`'s decline, `Haven`'s stamp and `withdrawal_rung`'s bar."""
    rung = w.rungs.get(rung_id)
    return rung is not None and rung.kind in ARRIVAL_ONLY_KINDS


def is_hidden(w: World, rung: str) -> bool:
    """B12c.10 (`IS-B3-SE-06` (4), `proposals/v12_B11_finding_what_is_hidden.md`): IS THIS RUNG A HIDDEN PLACE -- one of `World.hidden_places`, the authored datum. The reader of the datum for the tests and the content item; the witness, epistemic and notice sites read `w.hidden_places` directly (an empty set is their early exit)."""
    return rung in w.hidden_places


def hidden_unnamed(w: World, rung: str, p: Person) -> tuple:
    """THE HIDDEN RUNGS BELOW `rung` THAT NO CLAIM IN `p`'S OWN LEDGER NAMES, sorted -- what a search of `rung` can find for him (B12c.10, (6), (9)). `()` where nothing is hidden anywhere
    (the control, one empty-set test) or where he holds a claim naming each: a place found once is not found again. Reads `p`'s own ledger only (`ledger_names`)."""
    if not w.hidden_places:
        return ()
    named = ledger_names(p.ledger)
    return tuple(sorted(h for h in w.hidden_places if h != rung and h not in named and rung in ancestry(w, h)))


def withheld_from(w: World, p: Person, c: Claim) -> bool:
    """B12c.10 (`IS-B3-SE-06` (4)): IS THIS DEPOSIT WITHHELD FROM `p` -- a claim naming a hidden rung (its SUBJECT is one), reaching a person by a witness channel, who holds no claim
    naming it, does not stand in it or below it, and does not keep it (a live `hold` on the rung, or a cover on it). A keeper's `tell` is the intended leak and is not withheld: a told
    claim carries a `chain`. The check reads both sides, every channel that deposits and the person who would hold it, at the one gated deposit (`loop/witness.py::_deposit`)."""
    h = c.subject
    if h not in w.hidden_places or c.chain:
        return False
    if any(x.subject == h for x in p.ledger) or any(t.kind == "hold" and t.live and t.object == h for t in p.tenures):
        return False
    here = place_of(w, p.id)
    if here is not None and h in ancestry(w, here):
        return False
    return not any(holder == p.id for holder, _rec in covers_on(w, h))


def is_field_kind(w: World, rung: str) -> bool:
    """A RUNG A FIELD CAN BE FOUGHT FOR (B22.29): `rung` exists and is of a `rosters.yaml: march_target_kinds` kind. The reading `field_defender`'s first test and
    `loop/sides.py::sides_of`'s refusal of a target outside it (H-149) share."""
    r = w.rungs.get(rung)
    return r is not None and r.kind in MARCH_TARGET_KINDS


def field_defender(w: World, via: str, rung: str) -> Optional[str]:
    """THE ONE OWNER OF WHO DEFENDS THIS GROUND AGAINST THIS SEAT (B22.29, `14_VERBS_PHYSICAL_B` B1; `U5b_VERBS_military_physical_residue` §2 edit 1), with no war test:
    `None` unless `rung` is a field kind (`is_field_kind`) and the seat `via` has a faction; the HOLDER faction when it is not the marcher's AND NO LEAVE STANDS
    (B23.10, RES-V §2 row 1: `passage_granted(w, marcher, holder, rung)`, B23.05's one reading of a live covenant, U5d decision 5); when the holder is the marcher's own
    faction, or nobody, or has given leave, the faction MUSTERED there that the marcher's faction is `at_war` with, if any (a relief), else `None`. So a march under a
    live covenant arrives with no field unless an enemy stands on the ground. `loop/sides.py::sides_of` (who is opposed) and `fields_in_reach` (who may be marched
    on) both ask this, so a march is formed on exactly the ground it would be opposed on."""
    mine = seat_faction(w, via)
    if mine is None or not is_field_kind(w, rung):
        return None
    holder = holder_faction_of(w, rung)
    if holder is not None and holder != mine and not passage_granted(w, mine, holder, rung):
        return holder
    return next((f for f in sorted(faction_props(w)) if f != mine and at_war(w, mine, f) and mustered(w, rung, f)), None)


def _muster_seats(w: World, p: Person) -> list:
    """THE SEATS `p` HOLDS WHOSE GRANT CARRIES `MUSTER_ACT` (B22.29, B22.30): the one filter `field_occasions` (so `fields_in_reach`) and `towns_occupied` share."""
    return [t.object for t in w.seat_holds(p.id) if MUSTER_ACT in t.granted_acts]


def fields_in_reach(w: World, p: Person, named: Optional[frozenset] = None) -> tuple:
    """THE PLACES `p` MAY MARCH ON (B22.29; [ASSUMPTION; medium; Jordan to correct; revert: `march` declares `Rung` again and drop the term in `questions_for`]), sorted by id: the
    war's target set (`war_fields`, which names enemy towns his ledger never did, and stays the one owner of them) and the Rungs `field_occasions` offers him on an occasion of
    `rosters.yaml: march_occasions` (B23.12: `war`, `claim`, `grievance`, A-74). Stamped by `questions_for` as `Field`, occasion-only, so `places_named`' own `Rung` stamp
    never reaches `march`. `()` for a man who holds no seat granting `MUSTER_ACT` and is party to no war."""
    out = set(war_fields(w, p)) | set(uncontrolled_in_purview(w, p))
    out.update(field_occasions(w, p, named))
    return tuple(sorted(out))


def fronts_known(w: World, p: Person) -> tuple:
    """THE PLACES WHERE `p`'S SIDE MAY FIGHT, as far as his OWN LEDGER says (B23.13, BIND-E commit E1, `14_VERBS_BINDING_E_war_seats`; [ASSUMPTION; medium; Jordan to correct; revert:
    `marshal` declares `Rung` again and the `front` term in `questions_for` goes), sorted by id, each once: a place a `march.declared` claim of his ledger names (the claim's subject
    is the march's target; its `doer`, where the deposit carried one, is the man who marched) such that, for a seat he holds granting `MUSTER_ACT` (`_muster_seats`) whose purview
    reaches it, the target is HELD BY THE SEAT'S FACTION (`holder_faction_of`) or the MARCHING SIDE is the seat's faction (`faction_holding(doer)`; a claim that names no doer says
    no side, so only the first arm reads it). It reads no army, no field and no other man's ledger -- what he has heard of marches is what he knows of fronts -- and the purview
    conjunct is `marshal`'s own `authority` clause, so a front is never offered a place the fold would refuse as `marshal.unauthorized`. `()` for a man who holds no such seat
    or has heard of no march, and then the output is byte-identical.

    WAR/2 (change 20): OF SEVERAL CLAIMS ABOUT ONE PLACE THE NEWEST THAT NAMES AN ATTACKER IS READ, so a later one naming none does not hide the front."""
    kind = VERB_TABLE["march"].emits_at(DECLARED)[0]
    named = {c.subject: c for c in sorted((c for c in p.ledger if c.predicate == kind and c.subject in w.rungs),     # newest by when heard, not by
                                          key=lambda c: (c.doer is not None, c.when, c.lap))}                           # ledger position, which eviction re-sorts
    if not named:
        return ()
    out: set = set()
    for oid in _muster_seats(w, p):
        seat, own = w.offices[oid], seat_faction(w, oid)
        if own is None:
            continue
        for rid, c in named.items():
            if purview_reaches(w, seat, rid) and (holder_faction_of(w, rid) == own or (c.doer is not None and faction_holding(w, c.doer) == own)):
                out.add(rid)
    return tuple(sorted(out))


def seats_on(w: World, rid: str, faction: Optional[str]) -> tuple:
    """B23.02 (U5d-LAND D2): THE SEATS A SEIZED PLACE CARRIES (MOVED here from `loop/effects_information.py` at B23.12, which re-exports it: the march's `claim` occasion reads it too) -- `(office_id, live hold)` for each `Office` anchored on `rid` ITSELF, whose `revocation:` is
    `holder_of_rung` and whose `seat_faction` is the dispossessed holder's `faction` (`None` for an unheld place: nobody's seat closes). ONLY THE
    SEIZED RUNG: the gate admits the closure under `holder_of_rung` (`state/gate.py::REVOCATION_RULES`, `in_holdings`) for the EXACT rung the seizer then
    holds, so a seat on a town beneath a seized territory, carried here, would make the gate refuse the whole write; D2's descent to the rungs beneath is
    not built. A seat on a duchy or the realm is never taken this way."""
    if faction is None:
        return ()
    out = []
    for oid, off in w.offices.items():
        if off.rung == rid and off.revocation == "holder_of_rung" and seat_faction(w, oid) == faction:
            out.extend((oid, t) for t in w.tenures if t.kind == "hold" and t.object == oid and t.live)
    return tuple(out)


def _occasion_war(w: World, p: Person, r: str, defender: str, ctx: dict) -> bool:
    """`war` (B22.29): the defender is a faction he knows his own is at war with (`_wars_known`)."""
    if "foes" not in ctx:
        ctx["foes"] = _wars_known(w, p)
    return defender in ctx["foes"]


def _occasion_claim(w: World, p: Person, r: str, defender: str, ctx: dict) -> bool:
    """`claim` (B23.12, IS-B3-FA-04 (2); A-74, A-103): HE HAS A CLAIM TO `r` -- (i) a title he holds that `rosters.yaml: successions` lists for a seat anchored on `r`
    (`seats_on`, B23.02's anchoring, of the holder's faction); (ii) an ENDED `hold` of his on such a seat (one anchored on `r` with `revocation: holder_of_rung`,
    of any faction) that another's `seize`, `seize_place` or `revoke` closed (the log's Event naming the edge, its causing act another's) [ASSUMPTION; medium; Jordan
    to correct: IS-B3-FA-04 reads it off his ledger; read here off the store, a man knows the seat he lost]; (iii) a live `hold` or `commit` of his, or of his faction's
    head (`head`), on his faction's `claim:<faction>:<r>` (`claim_id`, B21b.13; `claim_creeds`' two kinds). AN OCCASION, NEVER AN ADMISSION (A-103)."""
    if "titles" not in ctx:
        ctx["titles"] = {t.object for t in w.seat_holds(p.id)}
        ctx["mine"] = faction_holding(w, p.id)
    titles = ctx["titles"]
    if titles and any(set(claim_titles(w, o)) & titles for o, _ in seats_on(w, r, holder_faction_of(w, r))):
        return True
    rungs = {r, *(x for x in descendants(w, r) if w.rungs.get(x) is not None and w.rungs[x].kind in MARCH_TARGET_KINDS)}
    lost = {t.id for t in p.tenures if t.kind == "hold" and not t.live and t.object in w.offices
            and w.offices[t.object].rung in rungs and w.offices[t.object].revocation == "holder_of_rung"}
    if lost:
        for e in w.log:
            if any(c.subject in lost for c in e.changes):
                a = causing_act(w, e)
                if a is not None and a.actor != p.id and a.verb in ("seize", "seize_place", "revoke"):
                    return True
    mine = ctx["mine"]
    claim = w.propositions.get(claim_id(mine, r)) if mine is not None else None
    if claim is None or claim.mood != CLAIM_MOOD:
        return False
    if "head" not in ctx:
        ctx["head"] = head(w, mine)
    who = {p.id, ctx["head"]} - {None}
    return any(t.live and t.kind in ("hold", "commit") and t.object == claim.id and t.subject in who for t in w.tenures)


def _occasion_grievance(w: World, p: Person, r: str, defender: str, ctx: dict) -> bool:
    """`grievance` (B23.12, IS-B3-FA-04 (2), (3); A-74, A-47): his regard (`person_q.regard`, read with the realm's gains) for the PERSON whose hold governs `r`
    (`governing_hold`) is below `Fixtures.march_grievance_regard` [ASSUMPTION; medium; Jordan to correct: 'the holder' read as the person who holds the place;
    revert: his regard for the holder faction]. `None` (the control) answers false. The threshold opens the occasion and decides nothing."""
    floor = w.fixtures.get("march_grievance_regard")
    if floor is None:
        return False
    held = governing_hold(w, r)
    if held is None or held.subject == p.id:
        return False
    memo = ctx.setdefault("regard", {})
    if held.subject not in memo:
        memo[held.subject] = regard(p, held.subject, w.fixtures)
    return memo[held.subject] < floor


#: B23.12: WHAT EACH `rosters.yaml: march_occasions` MEMBER MEANS, one reader per member, `(w, p, rung, defender, ctx) -> bool`. An unknown member is refused here.
MARCH_OCCASION_READERS = {"war": _occasion_war, "claim": _occasion_claim, "grievance": _occasion_grievance}
if set(MARCH_OCCASIONS) - set(MARCH_OCCASION_READERS):
    raise Unspecified(
        f"rosters.yaml `march_occasions` names {sorted(set(MARCH_OCCASIONS) - set(MARCH_OCCASION_READERS))!r}, which no reader means", "rosters.yaml -- march_occasions",
        needs="a reader in `queries/world_q.py::MARCH_OCCASION_READERS` for the member, or drop the member",
        law="B23.12 (IS-B3-FA-04 (1)) -- a closed roster of occasions; a member no code reads would offer no march")


def field_occasions(w: World, p: Person, named: Optional[frozenset] = None) -> dict:
    """`{rung: occasion}` -- THE PLACES `places_named` READS FROM `p`'S OWN LEDGER THAT HE MAY MARCH ON, AND ON WHICH OCCASION (B23.12; B22.29's war arm, generalised):
    for each, a live seat of his granting `MUSTER_ACT` gets a `field_defender` (someone defends the ground against that seat), and the first member of `rosters.yaml:
    march_occasions`, in its order, whose reader (`MARCH_OCCASION_READERS`) holds against that defender names the occasion. A place nobody defends against him is not
    here (`uncontrolled_in_purview` and `war_fields` reach their own). `{}` for a man who holds no such seat."""
    seats = _muster_seats(w, p)
    if not seats:
        return {}
    ctx, out = {}, {}   # each occasion reader memoises its own per-asker reads here (`foes`, `titles`/`mine`/`head`, `regard`)
    for r in places_named(w, p, named):
        defenders = list(dict.fromkeys(d for v in seats if (d := field_defender(w, v, r)) is not None))
        occasion = next((o for o in MARCH_OCCASIONS if any(MARCH_OCCASION_READERS[o](w, p, r, d, ctx) for d in defenders)), None) if defenders else None
        if occasion is not None:
            out[r] = occasion
    return out


def withdrawal_rung(w: World, target: str, pid: str, home: Optional[str], enterable: bool = False) -> Optional[str]:
    """B20.14 (SCN section G), the one owner (S-R04.c4.05) of the fold's re-home and the beaten man's own
    `move`: WHERE A BEATEN DEFENDER STANDING AT `home` UNDER THE FIELD `target` GOES, or `None` where he stays. The rung is the nearest one his own faction holds
    ABOVE the field on his own chain (`governing_hold`, read from each rung above `target` in `ancestry(home)`, the first whose hold is his faction's): not one at or
    under `target`, which would leave him on the field. Failing that, a rung one of his faction's seats sits at (the seats its members hold, `faction_q.resolve`'s
    reading; the first by id whose rung is not under `target`). A person committed to no faction, or one with no home, has neither and stays. `enterable`: a rung
    of an `arrival_only_kinds` kind is never the answer, since only a march is placed there (`_eff_move` declines it): where the chain's held rung is one, the
    first town beneath it by id that his faction governs and that is not the field stands for it [ASSUMPTION; medium; Jordan to correct]. The fold's re-home passes `False`."""
    fac = faction_holding(w, pid)
    chain = ancestry(w, home) if home is not None else ()
    if fac is None or target not in chain:
        return None
    def barred(rung: str) -> bool:
        return enterable and arrival_only(w, rung)
    for rung in chain[chain.index(target) + 1:]:
        t = governing_hold(w, rung)
        if t is None or t.object not in w.rungs or faction_holding(w, t.subject) != fac:
            continue
        if not barred(t.object):
            return t.object
        town = next((r for r in sorted(descendants(w, t.object)) if r in w.rungs and w.rungs[r].kind in MARCH_TARGET_KINDS and not barred(r)
                     and target not in ancestry(w, r) and holder_faction_of(w, r) == fac), None)
        if town is not None:
            return town
    inside = set(members(w, fac))
    seats = sorted({t.object for t in w.tenures if t.kind == "hold" and t.live and t.subject in inside and t.object in w.offices})
    return next((o.rung for o in (w.offices[i] for i in seats)
                 if o.rung is not None and o.rung in w.rungs and target not in ancestry(w, o.rung) and not barred(o.rung)), None)


def withdrawals(w: World, p: Person) -> tuple:
    """THE PLACE `p` MAY WITHDRAW TO FROM A FIELD HIS SIDE LOST (S-R04.c4.05; findings R-S-R04c-4, -5; [ASSUMPTION; medium; Jordan to correct; revert: drop the term
    in `questions_for`]): `(rung,)` when a `march` was `Won` in the last season's length of days on a field `target` above where he stands (`_march_acts_lately`,
    the one scan), by a seat of a faction not his that stands there still (`mustered`), and his faction held the field or is at war with the victor (he was
    of the beaten side); the rung is `withdrawal_rung`'s, `enterable`. Else `()`. THE BEATEN MAN'S OWN `move` IS THE RETREAT: the victor's march re-homes only a man
    its seat may muster (`state/gate.py::may_muster`, K-33/K-52, unchanged), so a rival's flight is his own act (`T-m`), formed on this as on any `Rung` he names.
    READ BY DAY, over the season's end (v17 M.D7, `_march_acts_lately`)."""
    mine = faction_holding(w, p.id)
    here = place_of(w, p.id)
    if mine is None or here is None:
        return ()
    won = _march_acts_lately(w, WON)
    if not won:
        return ()
    chain = ancestry(w, here)
    for a, target in won:
        if target not in chain:
            continue
        victor = seat_faction(w, a.via)
        if victor is None or victor == mine or not mustered(w, target, victor):
            continue
        if holder_faction_of(w, target) != mine and not at_war(w, mine, victor):
            continue
        dest = withdrawal_rung(w, target, p.id, here, enterable=True)
        if dest is not None and dest != here:
            return (dest,)
    return ()


def may_ruin(w: World, via: str, rid: str) -> bool:
    """THE LICENCE `raze` ASKS, for formation (`towns_occupied`) and, from B22.31, for the effect: one owner (B22.30, `U5b_VERBS_military_physical_residue` §3, A-73). The seat's faction is
    `mustered` at `rid`, a `raze_target_kinds` kind, AND EITHER it occupies it (`occupying_faction`: another faction holds it) OR it holds it by a hold whose opening Event is a `rung.seized`
    caused by an act of a seat of that faction (`attribution.causing_act`: *what he took, while it is in his hand*). Once he confers the place onward, or it passes from him, the
    holder arm closes for him: the hold he holds then was opened by another act. Resolver-side only (`04` §B.9)."""
    mine = seat_faction(w, via)
    if mine is None or rid not in w.rungs or w.rungs[rid].kind not in RAZE_TARGET_KINDS:
        return False
    if holder_faction_of(w, rid) != mine:                    # the cheap tests first; `mustered` is the dear one
        return occupying_faction(w, via, rid) is not None and any(_marched_in(w).get(p, (None, None))[1] == mine for p in mustered(w, rid, mine))     # soldiers there to do it, not a member who lives there
    held = governing_hold(w, rid)
    if held is None:
        return False
    opened = w.first_event_naming(held.id)          # the hold's opening Event, from the log's index: no walk of the log
    a = causing_act(w, opened) if opened is not None and opened.kind == "rung.seized" else None
    return a is not None and seat_faction(w, a.via) == mine and mustered(w, rid, mine)


def towns_occupied(w: World, p: Person) -> tuple:
    """THE TOWNS A SEAT OF `p`'S GRANTING `MUSTER_ACT` MAY RUIN (B22.30; [ASSUMPTION; medium; Jordan to correct; revert: drop the term in `questions_for` and `raze`'s `referent_class`]),
    sorted by id: the `raze_target_kinds` Rungs for which `may_ruin` holds. Stamped by `questions_for` as `Occupied`, occasion-only. `()` for everyone who holds no such seat and for every
    realm in which no army stands in a town."""
    seats = _muster_seats(w, p)
    if not seats:
        return ()
    return tuple(sorted(r.id for r in w.rungs.values() if r.kind in RAZE_TARGET_KINDS and any(may_ruin(w, v, r.id) for v in seats)))


def places_occupied(w: World, p: Person) -> tuple:
    """THE PLACES A SEAT OF `p`'S OCCUPIES (B23.04, MAT-D §6; [ASSUMPTION; medium; Jordan to correct; revert: drop the term in `questions_for` and `seize_place`'s
    `referent_class`]), sorted by id: the `march_target_kinds` Rungs for which `place_seizable_by` -- occupation (`occupying_faction`, `unheld=True` as `_seize_rung`
    asks it), with the seat's purview where the place carries a hold of its own -- names the faction of a seat he holds. Stamped by `questions_for` as `Occupied` (B22.30's class, B23.03), occasion-only. `()` for everyone who holds no
    seat and for every realm in which no army stands on another's land.
    B23.08 (WAR-B edit 6; A-57, A-58, A-66, A-68, A-70, A-85): THE OCCASION OF A-66's TAKING: land the seat's faction occupies by aggression (a won field as
    aggressor, or an entry read as aggression). `occupies` is that restriction: presence by the holder's leave (`passage_granted`) and an entry read as a
    trespass (`entry_reading`) occupy nothing and offer no taking. Unheld rungs reach here on presence (`unheld=True`); `uncontrolled_in_purview` keeps them too."""
    seats = [t.object for t in w.seat_holds(p.id)]
    if not seats:
        return ()
    return tuple(sorted(r.id for r in w.rungs.values() if r.kind in MARCH_TARGET_KINDS
                        and any(place_seizable_by(w, v, r.id) is not None for v in seats)))


def propositions_heard(w: World, p: Person) -> tuple:
    """THE PROPOSITIONS `p` HAS HEARD OF FROM ANOTHER (v11 CR-28, G-04 (a); CP-T02-05's re-take folded in;
    [ASSUMPTION; medium; Jordan to correct; revert: drop the term in `questions_for`]), sorted by id: the
    Propositions (`World.class_of`) among `person_q.ledger_names` of the claims in `p`'s OWN ledger that
    do NOT record his own act (`Claim.doer != p.id`) -- an `utter` he witnessed or was told of, another's
    `commitment.made`, a held document whose `terms` name one, a goal or creed some claim of his names.
    `seats_named`' shape, one class over: his own ledger, the World asked only which ids are Propositions.

    (1) THE LEDGER IS THE ONE SOURCE: a Proposition reaches this term only through a claim he holds, never
    off the goals and creeds he is committed to by his own edges (H-156). (2) THE OWN-ACT
    SCREEN'S TEST (`attention_key`'s, CR-10): a claim recording his own act is not news, so it does not
    feed this term -- what he uttered he holds (`_eff_utter`'s maker's hold), and its claim reaches him as
    a tier-1 question CR-10 spares, whose own Proposition REM-21's own-referent term already stamps.
    (3) THE 'ALREADY COMMITTED' DECLINE is NOT here and need not be: `rosters.yaml: held_edge_declines`
    (D3) declines `commit` person-side on any object he holds a live `commit` edge on,
    over every route that carries the referent. `argue`, the other row declaring
    the class, forms on a cause he holds too, as D3 intends.

    Resolver-side and read-only: it supplies Proposition IDS, which `questions_for` adds to the question
    the person answers as CLASSED referents (`_stamped`), so only a row declaring `Proposition` (`commit`,
    `argue`) forms on them; whether the act then passes is the fold's (`commit`'s `existence` cell).
    `()` for an unseated person at build: no ledger names a Proposition before a season is witnessed, except that `boot/realm.py::seed_creed_news`
    (B43.08) gives every SEATED person the claims naming each rostered faction's Proposition, so for him it names the creeds at build."""
    heard = ledger_names([c for c in p.ledger if c.doer != p.id])
    out = {o for o in heard if w.class_of(o) == "Proposition"}
    # B21.63 (`16_PESSIMIST_FA_B` edit 3): AN ADMISSION HE HAS HEARD OF -- an `OUGHT` naming him and a faction, which stands
    # (`admission_stands`) -- carries the faction's Proposition into his question too, so a joiner so told forms `commit` on the faction
    # (the admission is the occasion; `commit`'s `admitted` cell is the fold's answer). Nothing is added for a person no admission names.
    out |= {q.value for q in (w.propositions.get(o) for o in out)
            if q is not None and q.mood == ADMISSION_MOOD and q.subject == p.id and q.value in FACTION_BY_PROP
            and admission_stands(w, p.id, q.value)}
    return tuple(sorted(out))


def conclusions_held(w: World, p: Person) -> tuple:
    """THE DOERS A CONCLUSION `p` HAS COMMITTED TO NAMES (v12 B11.78; `proposals/v12_B11_a_conclusion_acted_on.md` §1, option (c); [ASSUMPTION; medium; Jordan to correct;
    revert: drop the term in `questions_for`]), sorted: the `value` of each Proposition on `p`'s own live `hold` edges whose mood is `HOLDS` and whose predicate is a
    `concluded:<deed kind>` stem, where that value is a person the world holds other than `p` -- the one `reconstruct` named and his `utter` asserted. `questions_for` adds
    them as `Person`-classed referents, `writs_held`'s shape one class over (and, since v12 B25.05, `complaints_held` as `Complaint`, so a computed `petition` names the
    accused as its `subject` and a seat-holder over him as its `to`), `carry` dockets him and `determine`'s `party` admits him; every row declaring `Person` forms on him too (`dispatch`, `capture`,
    `open_case`, `tend`), the price of a class-wide stamp.

    WHAT IT IS KEYED ON IS THE COMMITMENT, NOT THE INFERENCE: the `concluded:` claim alone stamps nothing, so a person who reasons and does not utter keeps his inference
    private. A `Partial` conclusion withholds the hand (its value is `True`), names no person and stamps nothing. Resolver-side and read-only: it reads `p`'s own edges and,
    for their objects only, the Proposition store, as `writs_held` reads the Record store. `()` for nearly everyone -- and for everyone in the realm until B25 types `utter`
    (no computed act makes a `HOLDS` Proposition today)."""
    return tuple(sorted({prop.value for t in p.tenures
                         if t.kind == "hold" and t.live and (prop := w.propositions.get(t.object)) is not None
                         and prop.mood == "HOLDS" and str(prop.predicate).startswith(f"{CONCLUDED_STEM}:")
                         and isinstance(prop.value, str) and prop.value in w.persons and prop.value != p.id}))


def requisitionable(w: World, rung_id: str, stores: Optional[dict] = None) -> bool:
    """IS THIS LARDER WORTH A REQUISITION (v10 CR-23, M17 taken (a), [ASSUMPTION; medium; Jordan to
    correct]): it holds a positive amount of the matter a computed requisition carries, and at least
    that amount -- `held > 0 and held >= amount`, the kind and amount the fixtures' (`default_store_kind`,
    `default_transfer_amount`, H-121 / H-94), which is what `decision/options.py::_derive_operand` puts on
    a classed `requisition` carries before a share is chosen (v19 LEVY: it then asks a share of the stock he believes). THE ONE OWNER OF THE STOCKED TEST: `larders_in_purview` asks it of every named
    rung, and `loop/matter.py`'s stock report asks it before and after MATTER's writes to a rung, so the
    larder a seat is offered and the crossing that tells the seat of it are one predicate.
    `stores` is the rung's stores to read, by default its own (`Rung.stores`); MATTER passes the level its
    last write to the rung is about to leave, because the report rides that write's own Event. The
    `held > 0` half is not redundant: at `default_transfer_amount = 0` (H-94's control) `held >= 0` holds
    of an empty larder. REVERT: inline it back into `larders_in_purview` and drop CR-23's report."""
    if stores is None:
        stores = w.rungs[rung_id].stores
    kind, amount = w.fixtures.get("default_store_kind"), w.fixtures.get("default_transfer_amount")
    held = (stores or {}).get(kind, 0)
    return held > 0 and held >= amount


def stock_thirds_asked(w: World, p: Person, rung: str, kind: str, amount) -> int:
    """HOW MANY THIRDS OF THE STOCK `p` KNOWS `rung` HOLDS AN ASK OF `amount` OF `kind` IS, `1..3`, and `0` for an ask of nothing (B12c.13; [ASSUMPTION; medium; Jordan to correct; revert:
    drop `sigma.py`'s `stake_thirds` and `stakes_ob.requisition`]). THE KNOWN STOCK is the newest `stores:<kind>` claim in his OWN ledger about the rung, read at the world's tick through the one
    comparator (`_reader_at`; CR-23's stock report is what deposits it, and `decision/options.py::_amount_of_share` sizes a chosen share off the lesser of this claim and the believed one); where he holds none the rung's own stores
    stand in (a hand-built act of a man who was never told), and a larder that holds nothing is asked of whole, `3`. Resolver-side and read-only. THE ASK IS ROUNDED UP: `ceil(3 x amount / known)`."""
    thirds = 3         # [canonical: proposals/2026-11-12-subsystem-audit-suite/proposals/14_VERBS_MATERIAL_B_stores.md §4] "per third of the known stock asked": the word's own; the size of a third is `Fixtures stakes_ob`'s
    if isinstance(amount, bool) or not isinstance(amount, int) or amount <= 0:
        return 0
    known = _reader_at(w, p.ledger).read(rung, f"stores:{kind}")
    if isinstance(known, bool) or not isinstance(known, int):
        held = w.rungs.get(rung)
        known = (held.stores or {}).get(kind, 0) if held is not None else 0
    if known <= 0:
        return thirds
    return min(thirds, -(-thirds * amount // known))


def larder_reach_of(w: World, seat) -> str:
    """HOW THIS SEAT'S HOLDER LEARNS WHAT A LARDER UNDER HIM HOLDS (B12c.30, A-116): `report` or `residence`, a member of `rosters.yaml: larder_reaches`.
    THE ONE OWNER: the seat's row `larder_reach:` (`data/rosters.py::SEAT_LARDER_REACH`, keyed by row id, which an authored seat's `Office.id` is --
    `boot/realm.py` builds `Office(row["id"], ...)`), else `report`. A seat no row authors (a minted seat, a hand-built world's) reads `report`.
    World-gen content read at runtime as `state/gate.py` reads `SEAT_ROW_BY_ID`: no `Office` field carries it, so no encoding moves."""
    return SEAT_LARDER_REACH.get(seat.id, "report")


def larders_in_purview(w: World, p: Person, named: Optional[frozenset] = None) -> tuple:
    """THE LARDERS `p`'S SEAT MAY REQUISITION (v9 IN-49 `requisition`, H-163 limit 3, [ASSUMPTION; medium; Jordan
    to correct]), sorted by id: the Rungs among `person_q.ledger_names(p.ledger)` (he has been told of
    the place -- chiefly the deposit a witnessed `stores.changed` leaves) that hold a positive amount
    of the matter a computed requisition carries, at least that amount, and that the purview of some seat of
    his own live `hold`s granting a `Rung` row's remit act reaches (`data/verbs.py::RUNG_REMIT_ACTS`;
    `state/gate.py::purview_reaches`, the one owner `requisition`'s `authority` conjunct asks) WITHOUT BEING
    THAT SEAT'S OWN RUNG: the seat's rung is its treasury, and a requisition of the treasury into itself
    moves nothing (`loop/effects_governance.py::_eff_requisition`, G4's `NoOpReceipt` -> `requisition.refused`):
    `places_named`' residence rule, one effect over (a settler who lives under the place changes nothing
    there). H-163 limit
    3's design order, #453's *"a question whose referent is a full larder in purview (a positive
    `stores.changed`)"*: the subject `requisition` binds, carried on the question he answers as
    `Rung`-classed referents (`_stamped`), so `subject` still binds a referent and no operand is
    coined.

    `places_named`' shape, one occasion over: `p`'s OWN LEDGER says which places he knows of and his
    OWN `hold` edges which seats he sits in; the World is asked which ids are rungs (`World.class_of`),
    what a rung holds (`Rung.stores`, through `requisitionable`, the one owner of the stocked test since
    v10 CR-23) and whether the seat reaches it. ⚠ THE STORES ARE READ HERE,
    UNLIKE `places_named`' ROOM, and that is `vacancies`' precedent (it asks the write gate's own
    `may_fill`), not an oversight: an empty larder is an occasion for nothing, and a requisition question
    raised over one is the refusal H-163 limit 3 names (`requisition.refused` on the `stores` conjunct).
    The person still learns nothing he did not hold; a scarcity between this read and the fold (two
    requisitions on one larder) is the fold's (`requisition.refused`, §27.1).
    B12c.32 (A-116, `Fixtures.larder_stock_read`, `rosters.yaml: larder_stock_reads`): THE STORES ARE READ IN ONE OF TWO PLACES, and the arm is the same for every seat whose reach is `report`
    (`larder_reach_of`). At `world` (the control; `believed` ships since B12c.34) the level judged is the World's, `Rung.stores`, exactly as above. At `believed` it is the level the ASKER'S OWN ledger holds of the rung
    (`stores:<default_store_kind>`, the newest claim by the one comparator: the report the seats over it were sent, or a told value), judged by the same `requisitionable` through its `stores=`;
    a rung he holds no such claim on (`UNKNOWN`, or a value that is no count) is offered nothing, so a lord kept uninformed is offered no larder, a stale report offers an emptied store and a
    told falsehood offers or withholds on the told value. A seat whose reach is not `report` reads the World's level at either arm. The fold still judges the World's stock.
    B12c.33 (A-116, J-02 option B): A SEAT WHOSE REACH IS `residence` IS OFFERED THE LARDERS UNDER THE RUNG IT HOLDS (`descendants`) WHETHER OR NOT HIS LEDGER NAMES THEM -- candidates `named | descendants(s.rung)`,
    the World's level, `purview_reaches` still asked. `questions_for` carries `added` as the question's own occasion (`need:<first>` where his ledger raised none), so the offer needs no claim to form on.
    ⚠ THE STAMP'S AMOUNT AND KIND are the fixtures' (`default_store_kind`, `default_transfer_amount`, H-94 /
    H-121): a claim the question is about does not re-aim `requisition`'s classed referent. The ACT's kind is the same; its amount is the taking rung's coming
    shortfall where he holds a claim of one (`_derive_operand`), capped at the stock he believes, else the fixtures'. ⚠ PURVIEW IS ASKED LAST, only of a
    named, stocked rung: `purview_reaches` walks `w.tenures` for its oblige clause when the seat's own
    ground does not reach (the gate's walk, not a new one here). `()` for a person granted no such
    act, which is nearly everyone, so nothing else is read for him. REVERT: drop the term in
    `questions_for` (or `requisition`'s `referent_class`, which only removes `issue` from `RUNG_REMIT_ACTS`, the union over the `Rung` rows). `named` is
    `ledger_names(p.ledger)` when the caller holds it already.
    B12c.13: THE SEATS ARE THOSE GRANTING `RUNG_REMIT_ACTS | LARDER_REMIT_ACTS` -- `requisition` declares `Larder` now and `issue` left `RUNG_REMIT_ACTS` with it, so the union is what the
    `Rung` stamp has always asked, and `migrate`, `march` and `convene` do not move. `larders_to_requisition` asks the same walk of `LARDER_REMIT_ACTS` alone."""
    return _larders_reached(w, p, named, RUNG_REMIT_ACTS | LARDER_REMIT_ACTS)


def larders_to_requisition(w: World, p: Person, named: Optional[frozenset] = None) -> tuple:
    """THE LARDERS A SEAT OF `p`'S THAT GRANTS THE REQUISITION'S OWN ACT REACHES (B12c.13, `14_VERBS_MATERIAL_B` §4 "Stamp"; [ASSUMPTION; medium; Jordan to correct; revert: drop the term in
    `questions_for` and `requisition`'s `referent_class: Rung`]): the subset of `larders_in_purview` reached through a seat granting an act of `data/verbs.py::LARDER_REMIT_ACTS` (read off the
    rows that declare `Larder`, `requisition`'s own `eligibility`; never spelt here), stamped by `questions_for` as `Larder`. Measured need (the source): at seed 2 four of ten computed
    requisitions were `requisition.unauthorized`, each formed for a seat granting `dispatch` or `convene` only. `()` where no such row, or no such seat."""
    return _larders_reached(w, p, named, LARDER_REMIT_ACTS)


#: B12c.32 (`H-563`): the arms of `Fixtures.larder_stock_read`, `rosters.yaml: larder_stock_reads`.
LARDER_STOCK_READS = roster("larder_stock_reads")


def _larders_reached(w: World, p: Person, named: Optional[frozenset], acts: frozenset) -> tuple:
    """`larders_in_purview`'s walk over the seats of `p` granting any of `acts`: the one body of the two stamps."""
    if not acts:
        return ()
    seats = [w.offices[o] for o in dict.fromkeys(
        t.object for t in p.tenures
        if t.kind == "hold" and t.live and t.object in w.offices
        and not acts.isdisjoint(t.granted_acts))]
    if not seats:
        return ()
    if named is None:
        named = ledger_names(p.ledger)
    mode = w.fixtures.get("larder_stock_read")
    require_member(mode, LARDER_STOCK_READS, f"larder stock read {mode!r} is not in the roster", "H-563",
                   law="§G -- declare it, default it, sweep it; an unknown arm silently reading `world` would make the sweep report the control twice")
    believed = mode == "believed"
    kind = w.fixtures.get("default_store_kind")
    told = _reader_at(w, p.ledger) if believed else None

    def stocked(s, r) -> bool:
        # v10 CR-23: the stocked test is `requisitionable`'s, never a copy here (its docstring). B12c.32: at `believed`, a `report` seat judges the level he was told of.
        if told is None or larder_reach_of(w, s) != "report":
            return requisitionable(w, r)
        v = told.read(r, f"stores:{kind}")
        return not isinstance(v, bool) and isinstance(v, int) and requisitionable(w, r, {kind: v})

    # B12c.33 (A-116, J-02 option B): A SEAT WHOSE REACH IS `residence` ALSO HAS THE PLACES UNDER ITS OWN RUNG AS CANDIDATES (`descendants`, the one walk; it excludes the seat's own rung), named or
    # not: he holds the place he resides over and finds what is there. `stocked` already reads the World's level for him (a non-`report` reach), and `purview_reaches` is still asked of every
    # candidate, as of a named one. A `report` seat reads only what he was told of, as B12c.32 leaves him. The walk is made only for a residence seat, so a world with none reads as before.
    under = {s.id: frozenset(descendants(w, s.rung)) for s in seats if s.rung is not None and larder_reach_of(w, s) == "residence"}
    candidates = named.union(*under.values()) if under else named
    out = []
    for r in sorted(candidates):
        if w.class_of(r) != "Rung":
            continue
        if any(r != s.rung and (r in named or r in under.get(s.id, ())) and stocked(s, r) and purview_reaches(w, s, r) for s in seats):    # purview last: the stocked test is the cheap one
            out.append(r)
    return tuple(out)


def founds_over(w: World, actor: Optional[str], seat, rung: Optional[str]) -> bool:
    """MAY `actor`, EXERCISING `seat`, FOUND AN OFFICE OVER `rung`? (v11 CR-25, CR-11's design §1; [ASSUMPTION;
    medium; Jordan to correct; revert: drop `holdings_to_found` and the derivation].) The four conjuncts, each a
    refusal, ONE owner with two readers: `loop/predicates.py::office_founded_by` (the precondition and the
    effect) and `holdings_to_found` (the stamp), so what a person is offered and what the fold admits cannot
    disagree. It lives here and not in `state/gate.py` because (iii) is `state/world.py::rung_kind_ascends` and
    the gate may not import the World module; every conjunct is still the gate's or the World's own function.

      (i)   `rung` is one of the actor's HOLDINGS (`state/gate.py::in_holdings`);
      (ii)  it lies inside the seat's PURVIEW (`purview_reaches`, asked of the seat exercised, `04:332`);
      (iii) its kind is strictly below the seat's rung's kind (`rung_kind_ascends`, the §10 ladder's one owner);
      (iv)  the seat sits on its PARENT (`seat_on_parent_of`, `seated_on_the_rung_above_structure`'s body), so
            `rung_above_in_holdings` is satisfiable by the founder through this same seat (H-90 message 2).

    ⚠ (iv) IS ASKED OF THE SEAT EXERCISED, NOT OF ANY SEAT OF THE HOLDER (the design's 'card and tree differ'
    section): the card's prose accepts any of his seats on the parent, the named function the seat alone. Under
    it (ii) and (iii) follow from (iv) -- the parent is the seat's own ground, and `contain` ascends strictly --
    and they stay named refusals, as the card lists them. A rungless seat founds nothing."""
    if seat is None or seat.rung is None or seat.rung not in w.rungs or rung is None or rung not in w.rungs:
        return False
    return (in_holdings(w, actor, rung)                                                  # (i)
            and purview_reaches(w, seat, rung)                                           # (ii)
            and rung_kind_ascends(w.rungs[rung].kind, w.rungs[seat.rung].kind)           # (iii)
            and seat_on_parent_of(w, seat, rung))                                        # (iv)


def kit_of(w: World, pid: str) -> tuple:
    """WHAT A PERSON FIGHTS WITH, `(weapon, secondary, armor)` (v11 CP-T03-03; `-08` AM-C-04; B18.08; [ASSUMPTION; medium; Jordan to
    correct; revert: drop `PersonalCombatInput.kits` and the `kits` fill in `seam/wrappers/combat.py::combat_input`]).
    B18.08, A LOADOUT IS A KIT WITH A SECONDARY: `secondary` is the weapon he carries and does not hold, the next-ranked DISTINCT weapon
    kind his rungs stock after the primary (his holdings' kinds best first, then his residence's: the order is by SOURCE, as the primary's fallback already is field by field, so a secondary the
    residence stocks can outrank a primary his holdings stock; ranking across both sources would change the primary, which "instead of one" rules out), `None` where he stocks one kind or none
    (and for the unarmed, and for the default kit): `weapon` is the kind it was before the secondary, so a person stocking one weapon kind
    is the kit he was. B18.09's switch reads `secondary` (`wrapper.round_switchers`: a host's `switch` answer puts it in hand, the engine has no trigger of its own; only a fight whose party carries one), and the carry of it rides `PersonalCombatInput.short`.
    PER COMBATANT FIELD, the HIGHEST-RANKED arms kind (`rosters.yaml: arms_kinds`) with a positive count in the stores
    of the rungs the person `hold`s (his HOLDINGS, `state/gate.py::holdings_of`: a live `hold` whose object is a rung),
    ELSE of the rung he `reside`s in (`lives_in`), else the Combatant's own default
    (`engine/substrate/combat_kit.py::DEFAULTS`, read off `Combatant.__init__` by the exporter, never copied) for armour
    and, ONCE `arms_kinds` is non-empty, `combat_kit.UNARMED` for the weapon (B18.03: a person who holds no weapon fights
    with none). The
    fallback is per field, as the home states it: a holder whose holdings stock armour and no weapon takes the
    holdings' armour and his residence's weapon; the residence is read for a field his holdings leave unfilled and, for the secondary, whenever
    he stocks fewer than two weapon kinds in them (so `lives_in` is asked of every person with a roster, and a second `reside` edge raises).
    The field is the kind's, its key the kind's `key`, and the kit is READ, NEVER CONSUMED: nothing here or at the
    fight writes a store.
    ⚠ ONE KIT PER PERSON, NOT PER SIDE OF A FIGHT: the caller asks it of each party by his own id, so a party's kit
    never depends on who he fights or who acts. With `arms_kinds` EMPTY (the control; B18.04 ships seven kinds) it
    returns the default for everyone and reads nothing else. A person the world does not hold is asked about the same
    way (his default): a kit is a fact about stores, not a gate on being a person."""
    kit = dict(_combat_kit.DEFAULTS)
    p = w.persons.get(pid)
    if not ARMS_KINDS or p is None:
        return kit["weapon"], None, kit["armor"]
    held = _ranked_arms(w, holdings_of(w, pid))
    home = lives_in(p)
    there = _ranked_arms(w, (home,)) if home in w.rungs else {}
    kit["armor"] = next(iter(held.get("armor") or there.get("armor") or ()), kit["armor"])
    weapons = list(dict.fromkeys((*held.get("weapon", ()), *there.get("weapon", ()))))
    # B18.08: the PRIMARY is the one weapon kit_of always named (holdings first, else the residence; B18.03: none stocked is the fist),
    # the SECONDARY the next-ranked DISTINCT kind across the same two sources, in that order; none if one kind (or none) is stocked.
    return (weapons[0] if weapons else _combat_kit.UNARMED), (weapons[1] if len(weapons) > 1 else None), kit["armor"]


def _ranked_arms(w: World, rungs) -> dict:
    """`{Combatant field: [keys, highest-ranked first]}` -- per field, the key of every `arms_kinds` member with a positive count
    in the stores of `rungs`, best first (`kit_of`'s one ranking, asked of the holdings and then of the residence). A rank is
    unique within a field (the loader refuses a tie), so the order is the roster's, never the stores'."""
    held = {k for r in rungs for k, n in (w.rungs[r].stores or {}).items() if n > 0}
    ranked: dict = {}
    for kind in held & set(ARMS_KINDS):
        field, key, rank = ARMS_KINDS[kind]
        ranked.setdefault(field, []).append((rank, key))
    return {field: [key for _rank, key in sorted(ks, reverse=True)] for field, ks in ranked.items()}


def founded_office_id(rung: str, post: str) -> str:
    """The id a computed founding gives the office it founds: deterministic from (rung, post), so the same
    founding forms the same id and a repeat meets `_req_establish`'s clause 4 on its existing-id arm. The ONE
    owner of the id rule: `holdings_to_found` (the stamp) and `loop/predicates.py::office_founded_by` (the
    derivation) both read it here."""
    return f"off_{post.strip().lower().replace(' ', '_')}_{rung}"


def founded_post(w: World, rung: str) -> Optional[str]:
    """The post a computed founding over `rung` gives its office: the first post in `offices.yaml: titles.domains`'
    authored order (`TITLE_DOMAINS`, post -> kind) whose kind is the rung's kind, `None` where no post names it or
    the rung is not in the world. Data read in reverse, never a branch on a kind; the ONE owner of the post rule,
    asked by `holdings_to_found` and `loop/predicates.py::office_founded_by`."""
    if rung not in w.rungs:
        return None
    kind = w.rungs[rung].kind
    return next((post for post, k in TITLE_DOMAINS.items() if k == kind), None)


def holdings_to_found(w: World, p: Person) -> tuple:
    """THE HOLDINGS `p` MAY FOUND AN OFFICE OVER (v11 CR-25, CR-11's design; [ASSUMPTION; medium; Jordan to
    correct; revert: drop the term in `questions_for` and `establish`'s `referent_class`]), sorted by id: every
    rung a live `hold` edge of his names (his HOLDINGS, `state/gate.py::holdings_of`, read over `w.tenures`, so an
    edge not yet re-homed onto him counts; the SEATS below are his own edges) that
    `founds_over` admits through some seat of his own live `hold`s whose grant carries an act `establish` is
    eligible by (`data/verbs.py::FOUNDING_REMIT_ACTS`) and whose office is NOT YET FOUNDED (B21.08, VB-A: its derived id,
    `founded_office_id(rung, founded_post(w, rung))`, is not in `w.offices`; the id rule has one owner, above). A `Rung`
    stamper term, `larders_in_purview`'s shape and
    `vacancies`' standing-occasion reading: world-read over his own edges and NOT gated on his ledger (a man knows
    his own lands), resolver-side and read-only. `questions_for` stamps the ids onto the question he answers twice: as
    `Rung` (`_stamped`), so `migrate`, `requisition`, `march` and `convene` are unmoved, and as `Holding`
    (`data/verbs.py::HOLDING_CLASS`), the class `establish` alone declares, so `establish` forms on them with the holding
    as `subject` and on nothing else; `loop/predicates.py::office_founded_by` derives the office from that subject and
    `Act.via`.
    ⚠ THE `Rung` CLASS IS SHARED (the `Rung` note in `rosters.yaml: referent_classes`): `migrate`, `requisition`,
    `march` and `convene` form on a stamped holding too, and the fold disposes. `()` for a person whose seats grant
    none of the acts, which is nearly everyone, so nothing else is read for him."""
    if not FOUNDING_REMIT_ACTS:
        return ()
    live = [t for t in p.tenures if t.kind == "hold" and t.live]
    seats = [w.offices[o] for o in dict.fromkeys(
        t.object for t in live if t.object in w.offices and not FOUNDING_REMIT_ACTS.isdisjoint(t.granted_acts))]
    if not seats:
        return ()
    return tuple(r for r in holdings_of(w, p.id)
                 if (post := founded_post(w, r)) is not None and founded_office_id(r, post) not in w.offices
                 and any(founds_over(w, p.id, s, r) for s in seats))


# ⚠ `04` §A.2:133 and §B.10-§B.12:460 name `faction_q.at_war(w, a, b) -> bool`. DEFINED HERE (v11 CR-87) because
# `faction_q` imports `world_q` and `enemies_heard` below reads `at_war`, so a definition in `faction_q` is an import
# cycle. `layer-conformance` B4, third disposition, picked: the rows decide the NAME and the signature, which
# `faction_q.py`'s re-export carries exactly; neither decides the defining module. `04` is not edited.
# `faction_q` re-exports both. `Proposition.mood`
# is a plain string with no roster of allowed values (`OUGHT`/`HOLDS` are the two the tree already
# mints, `boot/realm.py`); `WAR` is a third, idiomatic value of the SAME field, never
# a new one -- `_eff_utter` already writes whatever `payload["mood"]` names, so this needs no new
# verb and no matrix row. Declared once, beside the one function that reads it, the way `SHEET_KIND`
# is declared beside `resolve`.
WAR_MOOD = "WAR"


def at_war(w: World, a: str, b: str) -> bool:
    """`04` §B.10-§B.12 :460's signature and docstring (defined here, named `faction_q.at_war` by re-export): *"over live `commit`s to a WAR Proposition.
    NEVER a stored flag."* `D-48`: *"war is a `WAR` Proposition with an `utterer` (AX-6) plus
    `commit` edges owned by their subjects; `at_war` is a Query over the live ones ... There is no
    boolean between two factions to set, because there is no faction record to hold one."*

    A `WAR_MOOD` Proposition names its two parties directly, the same shape a creed's `OUGHT`
    Proposition names its leader (`subject`) and faction (`value`, `boot/realm.py`):
    `subject` and `value` are the two factions, UNORDERED (a war has no "first" side), so this
    compares `{p.subject, p.value}` as a set against `{a, b}` rather than picking a slot for
    either. `at_war` asks whether that Proposition still has a live `commit` WHOSE SUBJECT WAGES
    IT (B21.58, A-20: `gate.may_wage` -- the subject holds a seat of `p.subject`'s faction or of
    `p.value`'s whose grant carries `MUSTER_ACT`): a war lives in the seats that wage it, so a
    commit by an unseated member, or by the declarer after he releases his seat's `hold`, keeps
    no war alive. Peace is still the commit's own release -- `until` written on that edge by its
    owner, exactly as a faction's own membership commits close -- and a second wager's commit
    keeps the war alive after the first's release. B21b.11 (CP-T09-02 (a)): and the Proposition was minted by a `declare` -- the creating Event's causing act
    (`_creating_act`, `causing_act` of the first Event naming it) is a `declare`, the second conjunct beside `may_wage`. WAR/1 (v18), A-20: a head who musters nobody (the Confessor) declares and no war stands
    until a holder of a muster seat of either party, a member of it, commits to it (the membership conjunct is B21.62's, narrower than A-20's words).
    A WAR PASSES WITH THE SEAT (v19; `_war_inherited`): whoever takes the mustering seat it was declared through wages it, with no commit of their own. `04` §B.10's
    "over live `commit`s" above is narrower than this since A-20's own words ("it passes to his successor"); `04` is not edited.
    A-20 is Jordan's ruling and overrides the provisional `10_decisions.md` V6 where V6 would have the Confessor's word alone make a war. The commit the declaration itself opened counts where its owner `may_wage` for his own party,
    member or not (a Duchess who inherits the throne declares for the Crown and is no member of it).

    ⚠ A WAR UTTERED AND COMMITTED TO BY HAND IS NO WAR (B21b.11): `_eff_utter` (generic over `mood`) and `_eff_commit` still mint such a chain through the real
    fold, and it reads `False`; only `declare` (`loop/effects_information.py::_eff_declare`, the one mint plus the declarer's own `commit`) makes a war. No
    world-generation code (`cast`, `boot/realm.py`'s `build_realm`, the corpus overlays) authors a declaration, so a world reads `False` for every pair until the
    head of a faction (or a member who musters, in a faction with no head seat) chooses one. The falsifiers (`test_faction_q.py`, `test_cp_t09_declare.py`) drive the real fold rather than planting a Tenure by hand."""
    TRACE.query("at_war", "resolver")
    return war_between(w, a, b) is not None


def war_between(w: World, a: str, b: str) -> Optional[Proposition]:
    """THE LIVE `WAR` PROPOSITION BETWEEN TWO FACTIONS, or `None` (`at_war` says what makes one live): its `subject` is the faction that declared it, its `value` the one it was declared on."""
    pair = {a, b}
    return next((p for p in w.propositions.values() if p.mood == WAR_MOOD and {p.subject, p.value} == pair and _war_waged(w, p)), None)


def _war_waged(w: World, p: Proposition) -> bool:
    """IS THE WAR PROPOSITION `p` LIVE: a declaration, not replaced by a newer one, and someone to wage it (`at_war` says who). The one predicate `war_between` and
    `troubles` ask."""
    # B21b.11 (CP-T09-02 (a), AM-F-10; A-20): ONLY A DECLARATION OPENS A WAR -- the Proposition's creating act is a `declare`, so a WAR `utter` plus a
    # `commit` (a hand-built chain, or an oath sworn to a rumour) is no war however seated its committer.
    if getattr(_creating_act(w, p.id), "verb", None) != "declare" or _war_replaced_by(w, p) is not None:
        return False
    opened = {c.subject for c in w.first_event_naming(p.id).changes}     # WAR/1 (v18): what the declaration wrote, the declarer's commit among it
    return (any(t.kind == "commit" and t.object == p.id and t.live
                and ((t.id in opened and may_wage(w, t.subject, p.subject))     # WAR/1: the declarer's own seat, membership or not
                     or (t.subject in members(w, p.subject) and may_wage(w, t.subject, p.subject))     # B21.62: the declarer's own party's seat
                     or (t.subject in members(w, p.value) and may_wage(w, t.subject, p.value)))
                for t in w.tenures)
            or _war_inherited(w, p))


def _war_replaced_by(w: World, p: Proposition) -> Optional[str]:
    """THE NEWER DECLARATION BETWEEN THE SAME TWO THAT REPLACES THE WAR `p`, or `None`: one that mustered when it was made, or a call by a head who musters nobody
    that somebody has since answered. One war stands for a pair."""
    later = list(w.propositions)
    rd = None
    for q in map(w.propositions.get, later[later.index(p.id) + 1:]):
        if q.mood != WAR_MOOD or {q.subject, q.value} != {p.subject, p.value} or minting_verb(w, q.id) != "declare":
            continue
        rd = rd or _StrifeReading(w)
        act = _creating_act(w, q.id)
        if not _call_only(rd, act, act.actor, q.subject) or _war_waged(w, q) or any(      # answered, and since made peace: still answered
                e.kind in (CREED_RELEASE_KIND, PEACE_ACCEPTED_KIND) and (a := causing_act(w, e)) is not None and a.actor != act.actor
                and isinstance(a.payload, dict) and a.payload.get("subject") == q.id for e in w.log):
            return q.id
    return None


def _war_inherited(w: World, p: Proposition) -> bool:
    """A WAR PASSES TO WHOEVER TAKES THE SEAT IT WAS DECLARED THROUGH (v19 WAR'S HEIRS; A-20, ED-FA-0101, ED-FA-0115). That seat musters, and someone who is not the
    declarer now holds it and may wage: they wage this war with no `commit` of their own. An empty seat waits for nobody (the war is off until it is taken), and a war
    a sitter gave up is not inherited (`_war_seat_replay`)."""
    act = _creating_act(w, p.id)
    seat = hold_force(w, act.via) if act.via in w.offices else None
    if seat is None or seat.subject == act.actor or MUSTER_ACT not in seat.granted_acts or not may_wage(w, seat.subject, p.subject):
        return False
    return _war_seat_replay(w, p)[1] is None


def _war_seat_replay(w: World, p: Proposition) -> tuple:
    """`_replay_war_seat`, asked once for each length of the log (the barrier cache, as `_march_acts_lately`): `at_war` is asked per person and per pair."""
    key = f"war_seat:{p.id}:{len(w.log)}"
    got = w.barrier_cache_get(key)
    if got is None:
        got = _replay_war_seat(w, _StrifeReading(w), p)
        if not w._in_parallel_map:
            w.cache_at_barrier(key, lambda: got)
    return got


def _replay_war_seat(w: World, rd: "_StrifeReading", p: Proposition) -> tuple:
    """`(((log position, does the declaring seat wage), ...), position a sitter gave the war up or None)`: the seat `p` was declared through, replayed from its
    declaration (`_rule_replay`'s shape). It wages while it musters, someone sits who is not in custody, and no sitter has given the war up: a `release` or an accepted
    peace of theirs while sitting, until a sitter's `commit` takes it up again. Who sat is read off the acts too, so a sitter since dead is remembered. `((), None)` for
    a declaration naming no seat. STATED LIMIT: a declarer who loses this seat and wages on from another is not replayed here (their `commit` still counts)."""
    made = w.first_event_naming(p.id)
    act = causing_act(w, made)
    via = act.via
    if via not in w.offices:
        return (), None
    musters = not _call_only(rd, act, act.actor, p.subject)
    log = w.log
    start = next(i for i, e in enumerate(log) if e.id == made.id)
    holder, captive, given = act.actor, False, None
    sat_by = None           # the id of the hold an Event opened on the seat: a term's lapse names it after its holder has died
    turns = [(start, musters)]
    for i in range(start + 1, len(log)):
        e = log[i]
        if e.kind in (CREED_RELEASE_KIND, PEACE_ACCEPTED_KIND, COMMITMENT_MADE_KIND):
            a = causing_act(w, e)
            if a is None or not isinstance(a.payload, dict) or a.payload.get("subject") != p.id:
                continue
            # a captive may still make peace (ED-FA-0115); the store also says who sat, for a seating no Event of these kinds records (a bench, a hand-built world)
            sat = a.actor == holder or any(t.kind == "hold" and t.object == via and t.subject == a.actor and t.since <= e.emitted_at
                                           and (t.until is None or e.emitted_at < t.until) for t in rd.tenures.values())
            if not sat:
                continue
            given = None if e.kind == COMMITMENT_MADE_KIND else i
        elif e.kind in (*SEAT_OPENING_KINDS, TENURE_CLOSED):
            named, t = _seat_named(rd, e, via)
            a = causing_act(w, e)
            d = a.payload if a is not None and isinstance(a.payload, dict) else {}
            about = (d.get("office") or d.get("subject")) == via          # a taker or leaver whose edge left the store with them is read off the act
            if e.kind == TENURE_CLOSED:
                if t is not None:
                    if t.subject != holder or t.until != e.emitted_at:
                        continue
                elif not (named or (about and a is not None and a.verb in ("release", "revoke")) or sat_by in {c.subject for c in e.changes}):
                    continue
                holder, captive = None, False
            elif t is not None:
                holder, captive, sat_by = t.subject, False, t.id
            elif a is not None and (about or H(w.world_seed, e.emitted_at, d.get("to") or a.actor, f"hold:{via}") in {c.subject for c in e.changes}):
                holder, captive = d.get("to") or a.actor, False             # the second test: one `succeed` opens several seats and names one
                sat_by = H(w.world_seed, e.emitted_at, holder, f"hold:{via}")
            else:
                continue
        elif e.kind == PERSON_DIED:
            if holder not in {c.subject for c in e.changes}:
                continue
            holder, captive = None, False
        elif e.kind in (ARREST_KIND, DETENTION_ENDED_KIND, CAPTURED_KIND, TAKEN_KIND):
            if not any(c.subject in rd.tenures and rd.tenures[c.subject].kind == DETAIN_KIND and rd.tenures[c.subject].subject == holder for c in e.changes):
                continue
            captive = e.kind != DETENTION_ENDED_KIND
        else:
            continue
        waged = musters and holder is not None and not captive and given is None
        if waged != turns[-1][1]:
            turns.append((i, waged))
    return tuple(turns), given


def war_called(w: World, person: str, own: str, target: str) -> bool:
    """WAR/1 (v18): IS `person` STILL COMMITTED TO A CALL FOR WAR BY `own` ON `target` -- a live `commit` of his, as declarer or since, to a WAR Proposition of those
    two that a `declare` made? A call nobody who musters has answered is no war (`at_war`), and is not made a second time."""
    mine = w.persons[person].tenures if person in w.persons else ()
    return any(t.kind == "commit" and t.live and (p := w.propositions.get(t.object)) is not None and p.mood == WAR_MOOD
               and (p.subject, p.value) == (own, target) and minting_verb(w, p.id) == "declare" for t in mine)


def side_in(w: World, p: Person, W: str) -> Optional[str]:
    """WHICH PARTY OF THE WAR `W` (a `WAR_MOOD` Proposition's id) `p` FIGHTS FOR (B21b.14, CP-T09-03 (a), AM-F-12; [ASSUMPTION; medium; Jordan to correct; revert:
    drop `side_in` and the ally branch of `war_fields`]): `p`'s own faction where it is `W`'s `subject` or `value` (his own `commit`, `own_factions`); else the faction of
    the seat that ISSUED a dispensation, no peace, he holds, is addressed by and whose `terms` is `W` (`writs_addressed(held=True)`; the issuing seat through `issuing_seat`, the
    one reader `arrest` and the writ limb ask) -- an ally fights on the side that invited him -- where that faction is one of `W`'s two parties (a covenant from a
    third faction's seat names no side); else `None`. A pure read of what he holds: it does not ask that he accepted (`war_fields` asks his `commit`) nor that the war is
    live (`at_war`). The same instrument held by an enemy committer is a peace offer, not a side: his own faction answers first, and his `release` is his own act.
    A-20 (B21's `may_wage`): the war ends when no seated muster-holder of either party is committed, so a peace accepted by an unseated committer releases his de
    facto commit and ends nothing -- `at_war` counts only the seats that wage. Computed when asked, stored nowhere; `None` for nearly everyone."""
    war = w.propositions.get(W)
    if war is None or war.mood != WAR_MOOD:
        return None
    parties = (war.subject, war.value)
    mine = own_factions(w, p)
    own = next((f for f in parties if f in mine), None)
    if own is not None:
        return own
    for rid in writs_addressed(w, p, held=True):
        rec = w.records[rid]
        content = rec.subject_matter
        if rec.kind != "dispensation" or not isinstance(content, dict) or content.get("terms") != W or content.get(FORM_KEY) in PEACE_FORMS:
            continue
        seat = issuing_seat(w, rid)
        side = seat_faction(w, seat) if seat is not None else None
        if side in parties:
            return side
    return None


def head(w: World, prop: str) -> "str | None":
    """F.4's first reader (plan position `20-ii`): the subject of the live `commit` Tenure to
    `prop` carrying a non-`None` `Tenure.degree`; among more than one, the one `w.tenures` places
    LAST (see the no-cross-domain-ladder note below for why "last", never "highest"). Per
    `04 §F.34`'s *"if `Tenure.degree` gets a reader the head resolves with it"*.

    DEFINED HERE (B21.65), NAMED `faction_q.head` BY RE-EXPORT, the `at_war` precedent just above (v11 CR-87):
    `opinion_of` regards a faction's PRESENT head and `faction_q` imports this module, so a definition in
    `faction_q` is an import cycle. The body is the one it was; `faction_q.head` is this function object.

    ⚠ `None` TODAY, FOR A NAMED REASON, NOT BY CONSTRUCTION. `commit`'s own
    `verb_table.yaml` row declares `contests: ""` (empty -- `VERB_TABLE["commit"].contests` is
    falsy), and `04 PART D` row 30a types `writes` as Degree-keyed only for a verb that declares
    `contests:`, so an uncontested `commit` never reaches a fold branch that could write one. The
    world-builder's `commit` opener (`boot/realm.py`) mints every membership edge
    with the dataclass default -- so no live `commit` Tenure this tree can build ever carries a
    non-`None` `degree`. This is a real gap for the MB lane to pick up (`Faction.head`/`resolve_field`'s
    `morale_start` candidate), not a Jordan escalation -- `commit` staying uncontested is this tree's
    own design, not an open question.

    ⚠ NO CROSS-DOMAIN DEGREE RANK IS INVENTED HERE. `Tenure.degree` carries whichever band the verb
    that graded it uses (`FELLED/WOUNDED/UNTOUCHED` for combat, `DECLARED/WON/LOST/UNOPPOSED` for a
    field contest, ...) and no ratified ladder orders those bands against each other (`seam/ladder`
    owns ONE ladder, `D-30`, and it is the dice-engine `Degree` enum -- `OVERWHELMING/SUCCESS/
    PARTIAL/FAILURE` -- a different vocabulary again). Building a "which degree wins" comparator
    across families would be the speculative, scale-local dialect `CLAUDE.md` §10 forbids. So on
    the day more than one live `commit` carries a degree, this picks the one `w.tenures` places
    LAST -- `state/containment.py::home_of`'s own precedent for the identical ambiguity (more than
    one live edge where the model expects one): *"LAST WRITE WINS ... the incumbent behaviour of
    every site this replaces, preserved deliberately rather than quietly tightened here."*"""
    TRACE.query("head", "resolver")
    # Unreachable until something writes a degree on a `commit` (see the note above).
    graded = [t for t in edges_to(w, "commit", prop) if t.live and t.degree is not None]
    if graded:
        return graded[-1].subject
    # CR-86 (ED-IN-0342): a faction whose `rosters.yaml: factions` row names a `head_seat` is headed by that
    # seat's live holder -- the King for Valorsmark. A graded `commit` (above) stays the more specific
    # reading and wins where one exists [CHOICE: none is built today, so the order moves nothing].
    seat = HEAD_SEAT.get(FACTION_BY_PROP.get(prop))
    if seat is None:
        return None
    held = [t.subject for t in edges_to(w, "hold", seat) if t.live]
    return held[-1] if held else None


def commit_weight(w: World, t: Tenure) -> float:
    """HOW STRONG A COMMITMENT IS (B28.08, S1-D §4): `Fixtures.degree_weight` at the band the `commit` edge `t` was given (`Tenure.degree`, written by `_eff_commit` from the draw's band).
    THE ONE READER of a commitment's strength: `faction_q.weight` multiplies a member's weight by it, and `argue`'s `commitment` term (B28.10) and `covenant_in_force` (B28.09) read the same.
    An edge with `degree` `None` (a seeded one, pre-change) weighs 1.0, as does a band the table names no weight for. [ASSUMPTION; medium; Jordan to correct; revert: `1.0`.]"""
    return 1.0 if t.degree is None else float(w.fixtures.get("degree_weight").get(t.degree, 1.0))


#: B28.09 (S1-B §3): A COVENANT'S `force` BY THE BAND ITS DRAFTING REACHED -- the ladder's own ordinal (`DEGREE_ORDINAL`: Overwhelming 3, Success 2, Partial 1, Failure 0), so no band table is written here and a lost draw's
#: Failure, which mints no Record, would be 0. An instrument with no band (`force` `None`: an undrawn fold) reads as Success.
_FORCE_BY_BAND = {DEGREE_LABEL[d]: n for d, n in DEGREE_ORDINAL.items()}
_UNDRAWN_FORCE = _FORCE_BY_BAND[DEGREE_LABEL[Degree.SUCCESS]]


def _word_answers(w: World, t: Tenure, drawn: int, day: int = 0) -> bool:
    """IS THE `commit` `t` NO OLDER THAN A PAPER DRAWN AT TICK `drawn`? By season and, within one, by `day` where the caller gives the paper's (`_made_day`; v19 DELIVERED: a paper now travels, so a
    word given before it was drawn must not bind him to it); not by the lap (no edge carries it). One held since the world was built, which no act opened (one may have closed it, a `commit` that took its place among them), does not -- the first season's papers are drawn at the build's own tick."""
    if t.since != drawn or getattr(_creating_act(w, t.id), "verb", None) not in _OPENERS_FROM_EFFECTS["commit"]:
        return t.since > drawn
    first = w.first_event_naming(t.id)      # his word's opening, or the write that closed one held since the build
    if (first.day or 0) < day:
        return False
    return not any(t in _words_replaced(w, u) for u in (w.persons[t.subject].tenures if t.subject in w.persons else ()) if w.first_event_naming(u.id) is first)


def _made_day(w: World, rid) -> int:
    """The day of its season the paper `rid` was made, `0` where no Event made it."""
    return getattr(w.first_event_naming(rid), "day", 0) or 0


def _covenants_on(w: World, terms) -> list:
    """The covenants drawn on `terms`: the ids of the `dispensation` Records a `rosters.yaml: terms_drafted` verb made that name them."""
    return [rid for rid, rec in w.records.items() if rec.kind == "dispensation" and isinstance(rec.subject_matter, dict) and rec.subject_matter.get("terms") == terms
            and getattr(_creating_act(w, rid), "verb", None) in TERMS_DRAFTED]


def offers_answered(w: World, act: "Act | None", e: Event) -> frozenset:
    """WHO DREW THE PAPERS OF TERMS THAT EVENT `e` OF `act` ANSWERS (v19 DELIVERED): the living makers of the covenants on the terms a `rosters.yaml: pledge_sourced` verb gave or refused its
    word on, among those addressed to the actor that he has read. Empty for every other act, and for a precondition refusal, which answers nothing. Resolver-side and read-only."""
    if act is None or act.verb not in PLEDGE_SOURCED or e.degree is None:
        return frozenset()
    terms, who = (act.payload or {}).get("subject"), w.persons.get(act.actor)
    if who is None:
        return frozenset()
    made = (issuer_of(w, rid) for rid in _covenants_on(w, terms) if act.actor in addressees_of(w.records[rid].subject_matter) and paper_read(who, rid))
    return frozenset(m for m in made if m is not None and m != act.actor)


def covenant_asks(w: World, pid: str, terms: str) -> bool:
    """DOES A COVENANT ON `terms` STILL ASK `pid` FOR HIS WORD: one addressed to him, whose terms are no faction's creed and no war, that no live `commit` of his answers (`_word_answers`)?
    The fold's question where he holds an older word (`loop/effects_information.py::_eff_commit`): given again, it answers the paper."""
    prop = w.propositions.get(terms)
    if prop is None or prop.mood == WAR_MOOD or is_faction_proposition(terms, prop):
        return False
    words = [t for t in edges_to(w, "commit", terms) if t.subject == pid and t.live]
    return any(pid in addressees_of(w.records[rid].subject_matter) and not any(_word_answers(w, t, made_at(w, rid), _made_day(w, rid)) for t in words) for rid in _covenants_on(w, terms))


def _covenant_strength(w: World, rid, at: "int | None" = None) -> float:
    """THE ONE BODY OF `covenant_in_force` AND `breach_strength`: `force x min(commit_weight)` over the parties of the covenant Record `rid`, `0.0` where it is none (no Record, a kind that is no dispensation, an
    instrument no act of a `rosters.yaml: terms_drafted` verb made, terms that name no Proposition) or where a party holds no `commit` on its terms. The parties are its maker (`issuer_of`) and each man its `to` names;
    a party's commit is his strongest one on the terms that is live, or, for `at` a tick, live or closed at that tick (the moment of a release, `breach_strength`). BONDS/3 (v17, change 6): a party
    other than the maker counts only a commit no older than the paper -- a word given before the terms were drawn up is no answer to it. v19 AGREEMENTS: and only where he has held the paper or (DELIVERED) read its text (`person_q.paper_read`; an `in_person` form needs the paper, and a peace by letter is not asked). It reads each party's ledger for whoever asks, as `order_ignored_by` does."""
    rec = w.records.get(rid) if isinstance(rid, str) else None
    content = getattr(rec, "subject_matter", None)
    if rec is None or rec.kind != "dispensation" or not isinstance(content, dict):
        return 0.0
    terms, to = content.get("terms"), content.get("to")
    act = _creating_act(w, rid)
    if terms not in w.propositions or getattr(act, "verb", None) not in TERMS_DRAFTED:
        return 0.0
    parties = {act.actor, *((to,) if isinstance(to, str) else to or ())}
    words = [t for t in edges_to(w, "commit", terms) if t.subject in parties and (t.live if at is None else t.until in (None, at))]
    # a word another took the place of that season was not his word at the release: the newer one was
    past = {u.id for t in words for u in _words_replaced(w, t)}
    held = {}
    for t in words:
        if t.id not in past and (t.subject == act.actor or _word_answers(w, t, made_at(w, rid), _made_day(w, rid))):
            held[t.subject] = max(held.get(t.subject, 0.0), commit_weight(w, t))
    if set(held) != parties:
        return 0.0
    # v19 AGREEMENTS: NOBODY IS HELD TO TERMS THAT NEVER REACHED HIM -- each party but the maker has held the paper, holds it now, or has read it as it was sent (DELIVERED; a peace by letter is not asked)
    unhanded = parties - {act.actor, *(t.subject for t in edges_to(w, "hold", rid))}
    if unhanded and content.get(FORM_KEY) != PEACE_LETTER and (_in_person(content) or not all(x in w.persons and paper_read(w.persons[x], rid) for x in unhanded)):
        return 0.0
    force = _FORCE_BY_BAND.get(content.get("force"), _UNDRAWN_FORCE)
    return float(force * min(held.values()))


def covenant_in_force(w: World, rid) -> float:
    """HOW STRONGLY A COVENANT BINDS (B28.09, S1-B §3): `0.0` unless both its parties hold a live `commit` on its terms (and the other party has had it: `_covenant_strength`), else its `force` (the drafting draw's band, 3 / 2 / 1) times the weaker of the two commitments'
    weights (`commit_weight`, the band each gave his word at). THE ONE READER of *in force*; its consumers -- FA's tribute `_renewals`, MB's `mustered`, B32.04's reading -- are named and not wired here. A reading, computed
    on demand and stored nowhere. [ASSUMPTION; medium; Jordan to correct -- basis: S1-B §3 names `force x min(degree_weight)` and no unit; an instrument with no band reads as Success. revert: `force` 1.]"""
    return _covenant_strength(w, rid)


def breach_strength(w: World, e) -> float:
    """HOW STRONG THE COVENANT WAS THAT AN EVENT BROKE (B28.09, S1-B §3, "Breach"): for a `commitment.ended` Event, the largest `covenant_in_force` of a covenant whose terms are the Proposition the `release` that caused it named and of which its
    actor is a party, read AT THE MOMENT OF THE RELEASE (his own edge closed that tick still counts: `_covenant_strength`'s `at`); `0.0` for any other Event or a release that broke no covenant. Read by WITNESS to weigh the deposit."""
    if e.kind != CREED_RELEASE_KIND:
        return 0.0
    act = causing_act(w, e)
    terms = (getattr(act, "payload", None) or {}).get("subject") if act is not None else None
    if terms not in w.propositions:
        return 0.0
    return max((_covenant_strength(w, rid, e.emitted_at) for rid in _covenants_on(w, terms) if _party_to(w, rid, act.actor)), default=0.0)


def _party_to(w: World, rid, who: str) -> bool:
    """IS `who` THE MAKER OR AN ADDRESSEE OF THE COVENANT RECORD `rid`?"""
    to = w.records[rid].subject_matter.get("to")
    return who in ((to,) if isinstance(to, str) else to or ()) or getattr(_creating_act(w, rid), "actor", None) == who


# ---------------------------------------------------------------------------
# v12 B32.04 (COL_A edits 5, 7; SYN_A §4 rows 1-3): THE READERS OF AN INSTRUMENT -- a `dispensation` whose content names an `instruments.yaml` form (`FORM_KEY`).
# They store nothing. `dues` and `breaches` are standing occasions in `vacancies`' shape, spliced by `questions_for`; each asks `in_force` and nothing else
# whether the instrument still binds. SYN_A's `owed` (an amount less what was paid) is NOT here: no act writes an amount into an instrument yet (`amounts`),
# so a due is met by one deed of its kind in its period.
# ---------------------------------------------------------------------------

def instrument_of(w: World, record_id) -> "Optional[Form]":
    """THE FORM A DISPENSATION NAMES (COL_A edit 5), or `None` -- no Record, another kind, or content naming no form the registry holds (a bare decree)."""
    rec = w.records.get(record_id) if isinstance(record_id, str) else None
    content = getattr(rec, "subject_matter", None)
    if rec is None or rec.kind != FORM_KIND or not isinstance(content, dict):
        return None
    return INSTRUMENTS.get(content.get(FORM_KEY))


def bound_to(w: World, faction: str) -> tuple:
    """THE TERRITORIES BOUND TO `faction` BY AN ACCORD IN FORCE (ACCORD, v17 part 2 S7), sorted; `()` for nearly every faction. `faction` must be that of the person holding
    the realm's highest office (`realm_head_seat`), who drew the accord up; each addressee who heads their own faction keeps their lands, and those lands -- the territories
    `governing_hold` gives their faction now, no stored list -- are bound. In force is the covenant's own reading (`covenant_in_force`): a `release` ends it.
    [ASSUMPTION; medium; Jordan to correct: the accepted side is the maker, both sides are heads of factions, and it lapses when the maker loses the office.]"""
    acceptors = set(accords_in_force(w, faction))
    if not acceptors:
        return ()
    return tuple(sorted(r for r, g in w.rungs.items() if g.kind == "territory" and holder_faction_of(w, r) in acceptors))


def accords_in_force(w: World, faction: Optional[str]) -> dict:
    """`{accepting faction: the edges its accord with `faction` stands on}` (`bound_to` says which accords bind): the two parties' live `commit`s on the terms, and the `hold`s
    on the two seats it needs, the realm's highest and the acceptor's own faction's head. Of several with one faction, the one that has stood longest: a second changes nothing.
    `{}` where `faction`'s person does not hold the highest office."""
    seat = realm_head_seat(w)
    top = hold_force(w, seat) if seat is not None else None
    if top is None or faction is None or faction_of(w, top.subject) != faction:
        return {}
    out: dict = {}
    for rid, rec in w.records.items():
        said = rec.subject_matter
        if not (isinstance(said, dict) and said.get(FORM_KEY) == ACCORD_FORM) or issuer_of(w, rid) != top.subject or covenant_in_force(w, rid) <= 0:
            continue
        for pid in addressees_of(said):
            theirs = faction_of(w, pid)
            head = hold_force(w, HEAD_SEAT[FACTION_BY_PROP[theirs]]) if theirs != faction and FACTION_BY_PROP.get(theirs) in HEAD_SEAT else None
            if head is not None and head.subject == pid:
                edges = [top, head, *(t for t in w.tenures if t.kind == "commit" and t.live and t.object == said.get("terms") and t.subject in (top.subject, pid))]
                out[theirs] = min(out.get(theirs, edges), edges, key=lambda ts: max(_word_since(w, t) if t.kind == "commit" else t.since for t in ts))
    return out


def made_at(w: World, record_id) -> Optional[int]:
    """THE TICK AN INSTRUMENT WAS MADE: its creating Event's (`World.first_event_naming`, `issuing_seat`'s read), `None` for a Record no Event made."""
    e = w.first_event_naming(record_id) if isinstance(record_id, str) else None
    return e.emitted_at if e is not None else None


def clauses_binding(w: World, record_id, pid) -> tuple:
    """THE `due` CLAUSES OF AN INSTRUMENT THAT BIND `pid` (COL_A edit 5): those whose `by:` side he stands on -- the grantor its maker (`issuer_of`), the grantee
    each person its `to` names (`person_q.instrument_parties`, the one reading of the sides). `()` for a Record that names no form."""
    form = instrument_of(w, record_id)
    if form is None:
        return ()
    sides = instrument_parties(w.records[record_id].subject_matter, issuer_of(w, record_id))
    return tuple(c for c in form.due if pid in sides[c.by])


def in_force(w: World, record) -> bool:
    """DOES THE INSTRUMENT STILL BIND (SYN_A §4 row 2; COL_A edit 7): the one reading `dues` and `breaches` ask.
      * A covenant-made form binds while its parties keep their word (`covenant_in_force` above 0, B28.09's one reader of *in force*).
      * Its term: with a `term`, it runs `term` seasons from its making; with none, a covenant runs while the word is kept and a writ while a stage of the
        Record is unmatured (`a_stage_unmatured`: `Record.stages` is the writ's term, matured at MATTER; no MATTER pass is added).
      * Once the term has run, a form whose `lapse` is `stands` still binds; one whose `lapse` is `reverts` does not -- re-making it is a new instrument.
    `False` for a Record that names no form or that no Event made. [ASSUMPTION; medium; Jordan to correct -- basis: SYN_A's "unmatured `Record.stages` for an
    issue-made one" read as the term of a form that states none; revert: ignore `term`.]"""
    rec = record if not isinstance(record, str) else w.records.get(record)
    form = instrument_of(w, getattr(rec, "id", None))
    made = made_at(w, getattr(rec, "id", None))
    if form is None or made is None:
        return False
    covenant = form.made_by == "covenant"
    if covenant and covenant_in_force(w, rec.id) <= 0:
        return False
    if form.term is not None:
        running = w.tick < made + form.term
    else:
        running = covenant or a_stage_unmatured(w, rec)
    return running or form.lapse == "stands"


def _instruments_known(w: World, p: Person) -> tuple:
    """THE FORMED INSTRUMENTS `p` KNOWS OF, sorted (FA-P1's `writs_addressed` test, COL_A edit 5): those he holds on a live `hold`, and those whose content claim his
    own ledger holds."""
    ids = {t.object for t in p.tenures if t.kind == "hold" and t.live and t.object in w.records}
    ids |= {c.subject for c in p.ledger if content_kind(c) == FORM_KIND and c.subject in w.records}
    return tuple(sorted(rid for rid in ids if instrument_of(w, rid) is not None))


def _due_place(rec, clause) -> Optional[str]:
    """THE PLACE A `due` CLAUSE IS DONE TO: `grantor_rung` the rung the instrument was drawn up at (`Record.rung`, the exercised seat's), `grant_ground` the place
    its `at` names (`person_q.instrument_ground`); `None` where it names none."""
    if clause.to == "grantor_rung":
        return rec.rung
    return next(iter(sorted(instrument_ground(clause.to, rec.subject_matter))), None)


def _deed_done(w: World, pid, kind: str, target: str, lo: int, hi) -> bool:
    """IS THERE A MATCHING DEED (COL_A edit 5): an Event of `kind`, emitted in `[lo, hi)`, whose causing act's actor is `pid` and whose act names `target` among its
    operands (an act's place is one of its operands -- `transfer`'s `to`, a `found`'s `at` -- so no verb is named here)."""
    for e in w.log:
        if e.kind != kind or e.emitted_at < lo or (hi is not None and e.emitted_at >= hi):
            continue
        act = causing_act(w, e)
        if act is not None and act.actor == pid and target in (act.payload or {}).values():
            return True
    return False


def _due_class(w: World, kind: str, target: str) -> Optional[str]:
    """THE CLASS A DUE'S PLACE IS STAMPED AS: the class the row that does the deed forms on (`KIND_VERB`'s row's `referent_class`: `Needy` for `transfer.made`, so
    `transfer` forms on the place he owes), where that is a formation class and not a qualified Record class; else the collection the world holds it in
    (`World.class_of`). [ASSUMPTION; medium; Jordan to correct -- basis: COL_A's "classed by `referent_classes`" read as the class the performing verb declares,
    `upkeep_due`'s `Needy` precedent; revert: stamp `World.class_of` alone.]"""
    row = VERB_TABLE.get(KIND_VERB.get(kind))
    cls = getattr(row, "referent_class", None)
    if cls and record_qualifier(cls) is None and cls in REFERENT_CLASSES:
        return cls
    return w.class_of(target)


def dues(w: World, p: Person) -> tuple:
    """WHAT `p` OWES AND HAS NOT YET DONE THIS PERIOD (COL_A edit 5; SYN_A §4 row 1), `vacancies`' shape: for each instrument he knows of (`_instruments_known`) that
    is in force (`in_force`), each `due` clause binding him (`clauses_binding`) with no matching deed of his in its current period -- `[made + k*every,
    made + (k+1)*every)`, or `[made, ...)` for `once` -- the place it is owed to, as `(id, class)` (`_due_class`). Whether he performs is his own choice;
    the deed is the performing verb's own draw. `()` for nearly everyone."""
    out = []
    for rid in _instruments_known(w, p):
        rec = w.records[rid]
        binding = clauses_binding(w, rid, p.id)
        if not binding or not in_force(w, rec):
            continue
        made = made_at(w, rid)
        for clause in binding:
            target = _due_place(rec, clause)
            if target is None or w.class_of(target) is None:
                continue
            if clause.every is None:
                lo, hi = made, None
            else:
                lo = made + max(0, w.tick - made) // clause.every * clause.every
                hi = lo + clause.every
            if not _deed_done(w, p.id, clause.kind, target, lo, hi):
                out.append((target, _due_class(w, clause.kind, target)))
    return tuple(dict.fromkeys(out))


def breaches(w: World, p: Person) -> tuple:
    """THE OTHER PARTY OF EACH INSTRUMENT `p` READS AS BROKEN (COL_A edit 5), sorted: for each instrument in force that he is party to -- its maker, or a person its
    `to` names -- and whose content claim his own ledger holds, where `person_q.kept` over that claim's content is below 0, the parties on the other side.
    The judgement is his own ledger's alone (`kept`); the world supplies only who made it and when. A bystander, whatever he has heard, is party to nothing.
    The conferred seat COL_A also names is not stamped: no form here confers one (`instruments.yaml`'s header)."""
    out = set()
    for rid in _instruments_known(w, p):
        rec = w.records[rid]
        content = next((content_said(c) for c in reversed(p.ledger) if c.subject == rid and content_kind(c) == FORM_KIND), None)
        maker = issuer_of(w, rid)
        if content is None or not in_force(w, rec):
            continue
        sides = instrument_parties(content, maker)
        others = sides["grantee"] if p.id in sides["grantor"] else sides["grantor"] if p.id in sides["grantee"] else ()
        if others and kept(p, content, maker, made_at(w, rid), w.tick) < 0:
            out.update(o for o in others if o != p.id and o in w.persons)
    return tuple(sorted(out))


def breach_par(w: World) -> float:
    """THE STRENGTH OF A PLAIN COVENANT (B28.09): an instrument drafted at Success between two men who gave their word at Success. A breach of one weighs in full; of a weaker one, in proportion. [ASSUMPTION; medium; Jordan to correct; revert: the weight is `confidence_default` for every breach.]"""
    return float(_UNDRAWN_FORCE * w.fixtures.get("degree_weight").get(DEGREE_LABEL[Degree.SUCCESS], 1.0))


def _restrained_under(w: World, p: Person, acts, kinds) -> tuple:
    """The one body of `detainees_held` and `restrained_on_seats`: the living persons, sorted by id, who own a live tenure of one of `kinds` whose object is a seat `p` holds a live `hold` on that grants
    one of `acts`. `()` where `acts` is empty or `p` holds no such seat."""
    if not acts:
        return ()
    seats = {t.object for t in p.tenures
             if t.kind == "hold" and t.live and t.object in w.offices
             and not acts.isdisjoint(t.granted_acts)}
    if not seats:
        return ()
    return tuple(sorted({t.subject for t in w.tenures
                         if t.kind in kinds and t.live and t.object in seats
                         and t.subject in w.persons and t.subject != p.id}))


def detainees_held(w: World, p: Person) -> tuple:
    """THE PRISONERS `p`'s SEATS HOLD (v10 IN-12 step 5, H-226 route (a) with H-232's formation-filter
    shape [ASSUMPTION; medium; Jordan to correct; revert: drop the term in `questions_for`, and
    `interrogate` declares `Person`]), sorted by id: every living person who owns a LIVE `detain`
    (`DETAIN_KIND`, `restrained`'s kind) whose object is a seat `p` holds a live `hold` on that grants
    one of `data/verbs.py::DETAINEE_REMIT_ACTS` (the remit acts of the rows declaring the class:
    `interrogate`'s `determine`). A STANDING OCCASION, `vacancies`' shape: world-read, gated on the seat's
    grant and NOT on what the asker was told (`larders_in_purview` is ledger-gated; this is not), resolver-side
    and read-only. That shape is the tree's own `in tension with AX-7` shape (`loop/matter.py`, `vacancies`, `detainees_held`; `04` has no AX-7 row, so it grades CONVENTION). `sittings_before`'s reason (an item on a room's docket is the room's business) does not carry to an UNDATED item, which is before no room: the precedent covers the shape, not the reason:
    no ledger deposit occurs, so AX-7's falsifier (a deposit) is not tripped; the reason it is a world stamp and
    not a claim is H-231 limit 3 (a custody Receipt names no one, so no claim can carry the prisoner). It supplies Person ids, which
    `questions_for` stamps onto the question he answers as the `Detainee` class (`DETAINEE_CLASS`, named
    there because no collection answers it), so only a row declaring that class forms on them; whether
    the act then passes is the fold's (`loop/predicates.py::_req_interrogate`: custody again, and the
    charge). THE SEAT IS THE CUSTODY'S OWN OBJECT: a man detained to another seat is not offered (the
    predicate's custody clause asks the same: the `detain`'s object is the seat the act is exercised through, B25.11). `()` for a person granted no such act, or
    whose seats hold nobody -- every person in the realm while no `detain` is open."""
    return _restrained_under(w, p, DETAINEE_REMIT_ACTS, (DETAIN_KIND,))


def restrained_on_seats(w: World, p: Person) -> tuple:
    """B32.25 (VB-B) -- THE PERSONS HELD UNDER A RESTRAINT ON `p`'s SEATS, sorted by id: `detainees_held`'s body with every restraint kind (`RESTRAINT_KINDS`: a custody and a ban) for the one it reads. A living
    person with a live restraint whose OBJECT is a seat `p` holds a live `hold` on that grants one of `RESTRAINED_REMIT_ACTS` (the remit acts of the rows declaring `Restrained`: `pardon`'s `determine`).
    `questions_for` stamps them as `Restrained`, so `pardon` forms on a man restrained on the seat it is exercised through and on no other. World-read and gated on the seat's grant, as `detainees_held` is
    (the shape it records). `()` while no restraint is live, and then the output is byte-identical."""
    return _restrained_under(w, p, RESTRAINED_REMIT_ACTS, RESTRAINT_KINDS)


def rungs_lacking(w: World, p: Person) -> list:
    """B50.02 (factored out of `matters_awaiting`, B24a.01's term; B50.01 (5.1) (a)): THE RUNGS HIS OWN LEDGER SAYS HE WAS REFUSED FOR WANT OF A COUNCIL'S COUNT (`UNLICENSED_KINDS`, the claim a `<verb>.unlicensed` leaves with
    the actor, its subject the act's object, firsthand and his own doing) AND STILL LACKS (`consented`), each once, in the order his ledger holds them. The one reader of *what he was refused a count for*: `matters_awaiting`
    (the tier of a council he may convene) and `complaints_held` (what he may petition about)."""
    last: dict = {}                                                    # the act he was last refused on each rung: the one a request now would be for (`refusals`)
    for c in p.ledger:
        if c.predicate in UNLICENSED_KINDS and c.doer == p.id and c.firsthand and c.subject in w.rungs and (c.subject not in last or c.when >= last[c.subject].when):
            last[c.subject] = c
    return [s for s, c in last.items() if not consented(w, p.id, s, verb=KIND_VERB[c.predicate])]


def matters_awaiting(w: World, p: Person) -> tuple:
    """v19 COURT: a matter waits where its item is on no court (`undrawn`) and on no court's list; a tier is offered only where something waits there (`waiting_matters`), and a judge is offered ground he
    judges though no seat of his stands there. What follows is the older account, read with those three changes.

    THE TIERS WHERE A MATTER WAITS THAT `p` MAY CONVENE (v11 CR-56, reasons-to-convene RL1 [ASSUMPTION;
    medium; Jordan to correct; revert: drop the term in `questions_for`]): for each undated person-matter on
    the docket (`undated_matters`, oldest first), the LOWEST rung that contains the matter's place (`waits_at`,
    walking `ancestry` up, the start included) among the rungs of `p`'s own seats -- live `hold`s on an Office
    granting one of `data/verbs.py::CONVENING_REMIT_ACTS`, the remit acts of the rows that write a Date's
    `due_at` -- each rung once, in the order its first matter waits. A STANDING OCCASION, `detainees_held`'
    shape: world-read, gated on the seat's grant, resolver-side and read-only, in the tree's `in tension with
    AX-7` list beside `vacancies` and `sittings_before` (what waits on a room's docket is the room's business).
    It supplies rung ids, which `questions_for` stamps onto the question he answers as `Rung` (`World.class_of`,
    `_stamped`), beside `places_named`, so `convene` (`referent_class: Rung`) forms on them and `subject` binds
    the venue through the unchanged referent rule. THE CLASS IS SHARED (`migrate`, `march`, `requisition` form
    on a stamped tier too and the fold disposes, H-163's measured cost). WHAT IT ADDS TO `places_named`: his own
    seat's rung where he lives under it (a duke at home in his duchy), which the places-to-settle stamp never
    offers. ⚠ RL2 (convene stops forming on `places_named`) IS NOT TAKEN: `convene`'s score is
    content-blind, so with only the tier stamp a lord almost never convenes (`verb_table.yaml`'s `convene`
    note has the reading).
    WHY THE SEAT'S RUNG AND THE LOWEST ONE: a sitting's tier is its jurisdiction (reasons-to-convene §1), and a
    seat's rung is the tier it holds; `slot_for` walks up from the matter, so a sitting at any rung containing
    the matter takes it, and of his own seats' the lowest is the narrowest room that can hear it (a man who
    sits for a territory and for the realm convenes the territory). "Lowest rung of the seat's tier" is
    read as the seat's own rung, never a rung below it inside its purview, which would stamp the hearth tier
    REM-28's stamp convened at. A MATTER OUTSIDE EVERY SEAT OF HIS IS NOT STAMPED: nothing contains it. A seat
    with no rung (`Office.rung` None, the cluster seat) contains nothing. `()` for a person granted no such
    act, or while no person-matter waits undated."""
    seats = [(w.offices[t.object], BENCH_BASIS in t.granted_acts) for t in p.tenures
             if t.kind == "hold" and t.live and t.object in w.offices
             and not CONVENING_REMIT_ACTS.isdisjoint(t.granted_acts)]
    rungs = {o.rung for o, _judges in seats} - {None}
    if not rungs and not any(judges for _o, judges in seats):
        return ()
    items = _unlisted_items(w)
    # v12 B24a.01 (CR-58): A RUNG HIS OWN LEDGER SAYS HE WAS REFUSED FOR WANT OF A COUNCIL'S COUNT (`UNLICENSED_KINDS`, the claim a `<verb>.unlicensed`
    # leaves with the actor, its subject the act's object) AND STILL LACKS (`consented`): the tier of a council that could license the act is stamped
    # as a matter's is, the object's own place the start of the walk up. [ASSUMPTION; medium; Jordan to correct; revert: drop the term.]
    lacking = rungs_lacking(w, p)
    if not items and not lacking:
        return ()
    # v12 B11.08 (`08_FI_01` edit 5): A MATTER IS ADMITTED ONLY WHERE HIS OWN LEDGER HOLDS A CLAIM OF ITS DOCKETING EVENT (`docket_question`'s
    # gate): a man who has not heard it docketed is not offered a venue for it.
    known = {m for _, ms in _docketed_in_ledger(w, p) for m in ms} if items else set()
    # v19 COURT: AND WHAT IS FILED AT A COURT IS KNOWN TO A JUDGE OF IT WHO STANDS THERE (`sittings_before`: a room's docket is the room's business, and its bench is told). One away from it learns as anyone does.
    known |= {i["matter"] for i in items if (at := stored_court(w, i["matter"])) is not None and in_court(w, p.id, at) and any(judges and sits_over(w, o, at, i["matter"]) for o, judges in seats)}
    out: dict = {}
    for matter in [i["matter"] for i in items if i["matter"] in known] + lacking:
        place = waits_at(w, matter)      # v18 COUNCIL/2: a request for a count is waiting at its council's room
        if place is None:
            continue
        over = courts_over(w, matter, place)
        lowest = next((r for r in over if r in rungs), None)
        if lowest is None:      # v19 COURT (D2): a judge may call a court over the ground he judges, not only where his seat stands -- the lowest town or wider place there [ASSUMPTION; Jordan to correct: his seat's own rung first]
            lowest = next((r for r in over if r in w.rungs and RUNG_KINDS.index(w.rungs[r].kind) >= RUNG_KINDS.index(SETTLEMENT_KIND)
                           and any(judges and sits_over(w, o, r, matter) for o, judges in seats)), None)
        if lowest is not None and (matter not in lacking or waiting_matters(w, lowest)):       # v19 COURT: a court is called only where something waits (a docketed item's own tier always has it)
            out.setdefault(lowest, None)
    return tuple(out)


def _wars_known(w: World, p: Person) -> frozenset:
    """THE FACTIONS AT WAR WITH `p`'S, OVER A WAR HE KNOWS OF (B22.29, factored out of `enemies_heard`, its one other reader `fields_in_reach`): a `WAR_MOOD`
    Proposition naming `p`'s faction (`faction_holding`) and another, `at_war` between the two, whose id is among `ledger_names` of his own ledger or on a live edge
    of his. `frozenset()` for a person in no faction and in every world with no war Proposition."""
    wars = [x for x in w.propositions.values() if x.mood == WAR_MOOD]
    if not wars:
        return frozenset()
    mine = faction_holding(w, p.id)
    if mine is None:
        return frozenset()
    known = None
    foes = set()
    for x in wars:
        if mine not in (x.subject, x.value):
            continue
        other = x.value if x.subject == mine else x.subject
        if other == mine or not at_war(w, mine, other):
            continue
        if known is None:
            known = ledger_names(p.ledger) | {t.object for t in p.tenures if t.live}
        if x.id in known:
            foes.add(other)
    return frozenset(foes)


def enemies_heard(w: World, p: Person) -> tuple:
    """THE PERSONS OF A FACTION AT WAR WITH `p`'s, OVER A WAR HE KNOWS OF (v11 CR-87, the WAR context of
    `rosters.yaml: violence_contexts` [ASSUMPTION; medium; Jordan to correct; revert: `()`, and `war` names
    nobody]), sorted by id. A war is a `WAR_MOOD` Proposition naming `p`'s faction (`faction_holding`, the one
    owner of *which faction a person coheres under*) and another, `at_war` (the one owner of *live*) between
    the two; he KNOWS OF it when its id is among `person_q.ledger_names` of his own ledger (he saw it uttered,
    was told of it, holds a document naming it) or he holds a live edge on it (he uttered it, or committed):
    a man who has not heard of the war does not fight in it. The enemy is every OTHER person who coheres under
    the other party. `detainees_held`' shape and its tension with AX-7, for its reason: no claim carries a
    person's faction, so membership is world-read, resolver-side and read-only, and stamped by
    `questions_for` as the `Enemy` class (`ENEMY_CLASS`), which no row forms on: the `fight` decline
    (`decision/options.py::opening_set`) reads it. `()` for a person in no faction (or two) and in every world
    with no war Proposition -- every world this tree's world-gen builds before CR-91 -- and then
    `questions_for`' output is byte-identical."""
    foes = _wars_known(w, p)
    if not foes:
        return ()
    return tuple(sorted(q for q in w.persons if q != p.id and faction_holding(w, q) in foes))


def own_referents_of_class(w: World, q: Question, classes: Optional[frozenset] = None, known: frozenset = frozenset()) -> tuple:
    """THE QUESTION'S OWN REFERENTS OF A STAMPED CLASS (v10 REM-21, AM-A-06, [ASSUMPTION; medium;
    Jordan to correct]): the plain `referents` of `q` -- the question the person answers, `out[0]`
    in `questions_for` -- whose collection (`World.class_of`) is in `classes`, in their order. One
    more term of the splice, so `_stamped` carries them on that same question as that class and a row
    declaring it forms on the thing the question is about, not on the referents of every other kind.

    NOT A STANDING OCCASION: it reads the question and never the person's ledger or edges, so a
    person who knows fifty people is offered none of them unless his question names one. `classes`
    defaults to the one domain `questions_for` stamps: every
    class a row declares (`data/verbs.py::DECLARED_CLASSES`) less `rosters.yaml: occasion_only_classes`,
    read at call time, so no class literal lives here; while no row declares a class outside that list
    the set is empty and this returns `()`. A caller may pass another set. Resolver-side and read-only.
    A WRIT IS NOT STAMPED HERE (the B10-05 close, [ASSUMPTION; medium; Jordan to correct]): a Record of a
    writ kind (`data/verbs.py::RECORD_REFERENT_KINDS`) reaches a question only through `writs_addressed`,
    whose addressee test is `comply`'s whole formation (its cell asks a claim on the writ, which any
    witness of the issue holds). Since REM-2C released `Record` to this term, a bystander whose question
    names the writ would be offered `comply` and the fold would execute it; the kinds `writs_addressed` owns are
    skipped, so he is offered none, and no row forms on a writ for a non-addressee. The petition and
    works kinds are NOT skipped: `carry`, `found` and `build` form on an unheld one and the fold refuses
    it on `held_by`, REM-2C's shared-class cost. REVERT: drop the term in `questions_for`
    (or, for the writ alone, the `RECORD_REFERENT_KINDS` test below).
    `known` is the asker's own `person_q.known_persons` (B44.03, H-492): a referent the world holds as nothing (a person deleted with no Event) that he still holds as a person is
    stamped `Person`, so what he is offered does not depend on a death he has not been told of; the fold's `existence` conjunct then refuses and teaches him."""
    return _of_stamped_class(w, q.referents, classes, known)


def _of_stamped_class(w: World, referents: tuple, classes: Optional[frozenset] = None, known: frozenset = frozenset()) -> tuple:
    """`own_referents_of_class`'s body over a bare `referents` tuple (CL-THRUST B3.2 reads a stage's referents
    through it, so a stage referent meets the SAME class test and the SAME writ skip as a question's own, never
    a second copy of them): those of `referents` whose collection is in `classes` (default: every class a row
    declares less `occasion_only_classes`) and that are no writ. `known` (default none) is the asker's own persons: see `own_referents_of_class`."""
    if classes is None:
        classes = DECLARED_CLASSES - OCCASION_ONLY_CLASSES
    if not classes:
        return ()
    return tuple(r for r in referents
                 if _class_as_asker_holds(w, r, known) in classes
                 and not (r in w.records and w.records[r].kind in RECORD_REFERENT_KINDS))


def open_stages(w: World, p: Person, ambition, weigh=None) -> dict:
    """THE STAGES `p` HAS NOT PASSED ON AN AMBITION HE STILL HAS WORK ON (CL-THRUST B3.2, R2): `current_stage`'s
    `{referent: Stage}`, or `{}` where it reads `None` or the ambition's aim is met (`aim_state` gates first:
    a met aim asks nothing, so it carries no stage either). The ONE read both consumers below take, so the
    referents a stage adds and the pursuits it weighs are never of two different stages. Person-side
    (`current_stage`'s reader): no World fact beyond the aim rule Q4 already asks. `weigh` is `current_stage`'s (B09.07)."""
    cur = current_stage(w, p, ambition, weigh)
    if not cur or aim_state(w, p, w.propositions[ambition]) == "met":
        return {}
    return cur


def stage_referents(w: World, p: Person, ambs: Optional[list] = None) -> tuple:
    """THE REFERENTS OF THE STAGES `p` HAS NOT PASSED, AS CLASSED REFERENTS OF THE QUESTION HE ANSWERS (CL-THRUST
    B3.2, R2 only; [ASSUMPTION; medium; Jordan to correct; revert: drop the term in `questions_for` and
    `open_stages`' use in `attention_key`, delete the `goal_stages` and `axis:` keys and the roster]). In
    `ambs`' order (default `ambitions(w, p)`), each ambition's `open_stages` referents, never twice, kept to those
    `_of_stamped_class` keeps: a class some verb row declares, no occasion-only class, no writ -- a stage
    referent reaches `_stamped` on the SAME test a question's own referent does, so an unclassed verb does not form
    on it and `confer` forms only on an Office-classed one.

    WHAT A STAGE'S REFERENT IS, WITH THE SCHEMA AS BUILT (`data/goals.py::Stage` carries `id`, `term`, `predicate`
    and `pursuits`, and no referent field): the referent `current_stage` keyed it by, which is a referent of the
    ambition (`goal_referents`). The plain referents of his `need` question already name it; what this adds is
    that it is stamped (as the class `World.class_of` gives it) onto the question he answers, `out[0]`, which
    is the ambition's own `need` question only when that one sorts first (tier 3, `attention_key`). `()` for
    everyone while `goal_stages` is `[]`, the shipped state. Resolver-side and read-only: it reads `p`'s own
    ledger through `current_stage` and asks the World only for ids' classes."""
    out: list = []
    for pid in (ambitions(w, p) if ambs is None else ambs):
        out.extend(r for r in open_stages(w, p, pid) if r not in out)
    return _of_stamped_class(w, tuple(out))


#: v11 CP-T03-08: the predicate of a body Observation -- `Person`'s own field name. The one spelling: CP-T03-02
#: (`loop/effects_combat.py::body_observed`) writes it and `wounded_with` reads it.
BODY_STEM = "body"


def wounded_with(w: World, p: Person) -> tuple:
    """THE WOUNDED `p` MAY TEND (v11 CP-T03-08, the home's `wounded_with(..., cls="Person")` [ASSUMPTION; medium; Jordan
    to correct; revert: drop the term in `questions_for` and `tend`'s `referent_class`]): `p` himself when his OWN body
    is below his OWN ceiling (`Person.body_ceiling`, CP-T03-07), then, sorted by id, each OTHER living person `with`
    him (`place_of`, `with`'s one owner, as the `with` stem reads it) whom HE BELIEVES below whole: the newest
    `(person, "body", v)` claim his own ledger holds about that person (CP-T03-02's Observation, or a told copy of it;
    newest by `(when, lap)`, a later ledger position breaking a tie) under `v < condition_scale`. ⚠ The tie-break
    is by LEDGER POSITION, and position is NOT arrival order: `state/ledgers.py::evict_over_cap` sorts the ledger in
    place by eviction key, so a tie between two same-`(when, lap)` claims goes to whichever the last sort left later.

    THE LAWFUL-INPUT RULE: IT READS NO OTHER PERSON'S TRUE BODY -- only `p.body`, `p.body_ceiling`, `p.ledger`, and
    where the others stand. So it does not repeat the AX-7 tension `vacancies` carries (H-207): a wounded man whom
    nobody saw hurt is stamped only for himself. Ceiling, not scale, for himself (he knows his own mark); scale for
    another (a believed value names no ceiling).
    ⚠ A TEND CLEARS A BELIEVED WOUND, AND SO DOES MATTER'S RECOVERY (R04.c2d B37p.05). `_eff_kill` and (B12a.69,
    U5d_WR §3) `_eff_tend` write a `(pid, "body", v)` Observation, a tend's `v` the MENDED body, so the tender's claim of
    the wound is superseded by a claim of the mended body (newest by `(when, lap)`); the named person's recovery at MATTER
    writes the same Observation on its rising write. STATED LIMIT: A MARKED survivor sitting at his ceiling stays stamped for his believers (his written body is
    clamped at or under the mark while this comparison is against `condition_scale`): `tend` forms on him and is refused at
    its write as a no-op (`_eff_tend`'s `NoOpReceipt`) each season. Carrying the ceiling with the body Observation is the
    repair, deferred. [GAP: a believed ceiling is not carried] MEASURED (realm, seeds 0 to 2, PYTHONHASHSEED=0), `tend`
    executions on a man already whole by another person (one season / two): 1, 0, 0 / 1, 0, 1 before and after B12a.69,
    and no `tend` heals anybody in either arm (`body.tended` 0 at every seed), so the Observation is never written in the
    realm and the pairs forming `tend` on a healed man read 0 at every seed (the earlier 0, 3, 9 is not reproduced). Stamped by `questions_for`
    as `Wounded` (B12c.06; `data/verbs.py::WOUNDED_CLASS`, no collection), the class `tend` alone declares, so no other `Person`-classed row forms on a man because he is
    hurt (it was `Person` before, and each of them formed on him). Resolver-side and read-only. `()` for a whole man who
    holds no belief of a wounded body beside him."""
    out = [p.id] if p.body < p.body_ceiling else []
    newest: dict = {}
    for i, c in enumerate(p.ledger):
        if c.predicate != BODY_STEM or c.subject == p.id or not isinstance(c.value, (int, float)):
            continue
        key = (c.when, c.lap, i)
        if c.subject not in newest or key > newest[c.subject][0]:
            newest[c.subject] = (key, c.value)
    if not newest:
        return tuple(out)
    scale = w.fixtures.get("condition_scale")
    homes = home_map(w)       # once: `place_of(w, x)` alone rebuilds it from `w.tenures` per call; its trace row is unchanged
    here = place_of(w, p.id, homes)
    if here is None:
        return tuple(out)
    out += [q for q in sorted(newest)
            if newest[q][1] < scale and q in w.persons and place_of(w, q, homes) == here]
    return tuple(out)


def _fabric_news_of(w: World, p: Person) -> dict:
    """`{site: kind}`: the newest claim of a `fabric_news` kind `p` holds about each Site, by `(when, lap, ledger position)`, `wounded_with`'s rule."""
    news = FABRIC_NEWS["lowers"] | FABRIC_NEWS["raises"] | FABRIC_NEWS["begun"]
    newest: dict = {}
    for i, c in enumerate(p.ledger):
        if c.predicate not in news or c.subject not in w.sites:
            continue
        key = (c.when, c.lap, i)
        if c.subject not in newest or key > newest[c.subject][0]:
            newest[c.subject] = (key, c.predicate)
    return {sid: kind for sid, (_key, kind) in newest.items()}


def worn_known(w: World, p: Person) -> frozenset:
    """v19 FIELDS: THE RUNGS WHERE `p` KNOWS A BUILT THING THAT PRODUCES (a kind with a `site_yield` cell) WAS LEFT WORSE, by his own newest news of it. It reads no condition."""
    return frozenset(w.sites[sid].rung for sid, kind in _fabric_news_of(w, p).items() if kind in FABRIC_NEWS["lowers"] and SITE_YIELD.get(w.sites[sid].kind))


def fabric_known(w: World, p: Person) -> tuple:
    """((site, class), ...) FOR THE SITES STANDING AT THE RUNG `p` STANDS IN (B12c.07, `14_VERBS_MATERIAL_A` §3 [ASSUMPTION; medium; Jordan to correct; revert: drop the term in
    `questions_for` and `restore`'s `referent_class`]) about which the NEWEST claim of a `fabric_news` kind (`rosters.yaml: fabric_news`) in his OWN ledger is a `lowers` kind
    (class `Worn`: what `restore` mends) or a `begun` kind (class `Unfinished`: what `work` will advance). A `raises` kind newest stamps nothing: a fabric he has heard rose is
    no longer known worn. Sorted by site id. Newest by `(when, lap, ledger position)`, `wounded_with`'s rule (and its caveat: position is not arrival order).

    THE LAWFUL-INPUT RULE: IT READS NO SITE'S CONDITION -- only the ledger `p` holds and where he and the Site stand (`Site.rung`, the maintained side, against `place_of(p)`).
    A fabric that fell with nobody to see it is stamped for nobody (FI-01 R-03), and one he heard of at another rung is stamped when he stands there. The claim must be
    about a Site (`(site, kind, True)`, the deposit WITNESS makes of the Event's subject); a claim about anything else is no news of a fabric. Resolver-side and read-only.
    `()` for a person who has heard of no fabric, and with `fabric_news.lowers` and `begun` empty (the control arm)."""
    lowers, raises = FABRIC_NEWS["lowers"], FABRIC_NEWS["raises"]
    newest = _fabric_news_of(w, p)
    here = place_of(w, p.id) if newest else None       # `place_of` alone rebuilds `home_map` per call: asked only of a man who holds news
    if here is None:
        return ()
    return tuple((sid, WORN_CLASS if kind in lowers else UNFINISHED_CLASS)
                 for sid, kind in sorted(newest.items())
                 if kind not in raises and w.sites[sid].rung == here)


def fabric_resented(w: World, p: Person) -> tuple:
    """((site, class), ...) FOR THE SITES STANDING AT THE RUNG `p` STANDS IN whose holder `p`'s OWN ledger names and he resents (B12c.08, `14_VERBS_MATERIAL_A` §5 [ASSUMPTION; medium;
    Jordan to correct; revert: drop the term in `questions_for` and `sabotage`'s `referent_class`]), as class `Resented` -- what `sabotage` is aimed at. The rung is the first of his place's
    ancestry (the place itself, then the one above it) of which his ledger names a holder (`person_q.holders_named`, FI-01 edit 1; persons only, `_persons_named`); the holder is resented
    where `p` holds a stance row against him (`person_q.held_against`) or he is among `enemies_heard`. Sorted by site id.

    THE LAWFUL-INPUT RULE: IT READS NO SITE'S CONDITION and no live `hold` -- only the claims `p` holds, his own stance and where he and the Site stand (`Site.rung`, the maintained side,
    against `place_of(p)`); the `enemies_heard` read is the world-read `Enemy` is stamped by, as `plot_targets`' is. A man who has not heard who holds the rung resents nobody there.
    Resolver-side and read-only. `()` for a person with no grievance and no war, who stands at no Site, or who has heard no holder named, and then the output is byte-identical."""
    foes = enemies_heard(w, p)
    if not foes and not any(len(row) >= 3 and float(row[1]) < 0 for row in p.stance):
        return ()
    here = place_of(w, p.id)
    sites = [] if here is None else sorted(sid for sid, s in w.sites.items() if s.rung == here)
    if not sites:
        return ()
    for rung in ancestry(w, here):
        named = tuple(h for h in _persons_named(w, holders_named(p.ledger, rung)) if h != p.id)
        if named:
            if any(held_against(p, h) or h in foes for h in named):
                return tuple((sid, RESENTED_CLASS) for sid in sites)
            return ()
    return ()


def places_wanting(w: World, p: Person) -> frozenset:
    """`places_in_need`'s clause (a) alone: the rungs `p` has heard are going without -- short of a kind, or holding none of it -- newest claim per (rung, kind)."""
    newest: dict = {}
    for i, c in enumerate(p.ledger):
        stem, sep, kind = str(c.predicate).partition(":")
        if sep and kind and stem in (SHORTFALL_PREDICATE, "stores") and c.subject in w.rungs:     # `f"{scalar}:{key}"` of the `stores` form (`decision/options.py::store_kind_of`'s stem)
            key = (c.when, c.lap, i)
            if (c.subject, c.predicate) not in newest or key > newest[(c.subject, c.predicate)][0]:
                newest[(c.subject, c.predicate)] = (key, stem, c.value)
    return frozenset(rung for (rung, _pred), (_key, stem, value) in newest.items()
                     if isinstance(value, int) and not isinstance(value, bool) and (value > 0 if stem == SHORTFALL_PREDICATE else value == 0))


def places_in_need(w: World, p: Person) -> tuple:
    """THE RUNGS `p` HAS A REASON TO SEND STORES TO (B12c.12, `14_VERBS_MATERIAL_B` §2 [ASSUMPTION; medium; Jordan to correct; revert: drop the term in `questions_for` and
    `transfer`'s `referent_class` to `Rung`]), sorted, each once, from his OWN ledger and OWN edges, never a rung he would give from (where he stands, `place_of`; or a held seat's
    `seat_rung`, a seat's treasury: `person_q.containing_rung_of` and `decision/options.py::treasury_of`, which `queries/` may not import):

      (a) a rung his newest claim of a `shortfall:<kind>` predicate is about (a positive amount short), or his newest `stores:<kind>` claim puts at 0 -- newest per
          (rung, kind), by `(when, lap, ledger position)`, `wounded_with`'s rule (and its caveat: position is not arrival order);
      (b) `Record.rung` of an unmade works on his own live `hold` whose plan `works_cost` prices -- the rung `loop/effects_founding.py::_cost` pays from: its made thing (`made_id`) is no rung and no site yet (`works_unmade`);
      (c) where a person he knows to be obliged to a seat he holds stands: a live `oblige` on a seat of his live `hold`s, its subject among `ledger_names` of his ledger, at the
          rung `home_of` gives it.

    Only a rung the World classes `Rung` is stamped (`World.class_of`: a person's own `person`-kind rung is a Person). Stamped by `questions_for` as `Needy`
    (`data/verbs.py::NEEDY_CLASS`, no collection): `transfer` alone declares it. Resolver-side and read-only. `()` for a man who has heard of no place short, holds no unmade
    works and no seat with a known obligee, which is nearly everyone."""
    held = [t for t in p.tenures if t.kind == "hold" and t.live]
    out: set = set(places_wanting(w, p))
    out.update(w.records[rid].rung for rid, plan in works_unmade(w, p) if plan in (w.fixtures.get("works_cost") or {}))
    seats = {t.object for t in held if t.object in w.offices}
    if seats:
        known = ledger_names(p.ledger)
        homes = home_map(w)
        # B28.03: NOT an obedience (`Tenure.obeyed`): `_renewals` renews none, so its man's place is no upkeep owed. A sentence stays as it was (`_renewals` clause 4 reads it).
        out.update(homes[t.subject] for t in w.tenures
                   if t.kind == "oblige" and not t.obeyed and t.live and t.object in seats and t.subject in known and t.subject in homes)
    if not out:
        return ()
    giving = _giving_rungs(w, p, held)
    return tuple(sorted(r for r in out if r not in giving and w.class_of(r) == "Rung"))


def _giving_rungs(w: World, p: Person, held: Optional[list] = None) -> set:
    """THE RUNGS `p` WOULD GIVE FROM (B12c.12, `places_in_need`'s reading; one body with `markets_known`, B12c.14): where he stands (`place_of`) and the rung of each live seat he holds (`Tenure.seat_rung`, a seat's
    treasury) -- `person_q.containing_rung_of` and `decision/options.py::treasury_of`, which `queries/` may not import. `held` is his live `hold` tenures where the caller has them."""
    if held is None:
        held = [t for t in p.tenures if t.kind == "hold" and t.live]
    giving = {t.seat_rung for t in held if t.seat_rung}
    here = place_of(w, p.id)
    if here is not None:
        giving.add(here)
    return giving


def markets_known(w: World, p: Person) -> tuple:
    """THE RUNGS, OTHER THAN THE ONE HE WOULD GIVE FROM, ABOUT WHICH `p`'S NEWEST `stores:<kind>` CLAIM FOR SOME KIND IS POSITIVE (B12c.14, `14_VERBS_MATERIAL_B` §3, CR-49 [ASSUMPTION; medium; Jordan to
    correct; revert: drop the term in `questions_for` and `exchange`'s `referent_class` to `Rung`]), sorted, each once -- a place he has heard holds stores, so one he could trade with. HIS OWN LEDGER ONLY:
    the newest claim per `(rung, kind)` by `(when, lap, ledger position)`, `places_in_need`'s rule (and its caveat: position is not arrival order), positive meaning a whole number above 0. Never a rung he
    would give from (`_giving_rungs`), and only a rung the World classes `Rung` (a person's own `person`-kind rung is a Person). Stamped by `questions_for` as `Market` (`data/verbs.py::MARKET_CLASS`,
    no collection): `exchange` alone declares it, so a trade is formed with a place he knows has stock and no longer with whatever his question is about. Resolver-side and read-only. `()` for a man who
    has heard of no stocked place beside his own."""
    newest: dict = {}
    for i, c in enumerate(p.ledger):
        stem, sep, kind = str(c.predicate).partition(":")
        if sep and kind and stem == STOCK_PREDICATE and c.subject in w.rungs:
            key = (c.when, c.lap, i)
            if (c.subject, kind) not in newest or key > newest[(c.subject, kind)][0]:
                newest[(c.subject, kind)] = (key, c.value)
    out = {rung for (rung, _kind), (_key, v) in newest.items() if isinstance(v, int) and not isinstance(v, bool) and v > 0}
    if not out:
        return ()
    giving = _giving_rungs(w, p)
    return tuple(sorted(r for r in out if r not in giving and w.class_of(r) == "Rung"))


SETTLEMENT_KIND = "settlement"        # the highest rung kind a cohort may settle in (B12c.14); `HUNGER_KIND`'s own spelling, a second reading of the one roster member
require_member(SETTLEMENT_KIND, RUNG_KINDS, f"rung kind {SETTLEMENT_KIND!r} is not a `RUNG_KINDS` member", "rosters.yaml -- rung_kinds",
               law="`migrate` settles in a rung of the settlement's scale or below it; a kind the roster does not carry would stamp nobody")
SETTLING_KINDS = frozenset(RUNG_KINDS[:RUNG_KINDS.index(SETTLEMENT_KIND) + 1])      # `rung_kinds` is ordered low to high: person, hearth, community, settlement


def settlements_named(w: World, p: Person, named: Optional[frozenset] = None) -> tuple:
    """THE PLACES `p` HAS BEEN TOLD OF AND COULD SETTLE IN THAT ARE OF THE SETTLEMENT'S SCALE OR BELOW IT (B12c.14, `U5d_SE_owed_edits` §2 [ASSUMPTION; medium; Jordan to correct; revert: drop the term in
    `questions_for` and `migrate`'s `referent_class` to `Rung`; THE STRICT READING, rungs of kind `settlement` alone, is `SETTLING_KINDS` cut to it, and drops every hearth and community a person may settle
    in, which the capacity throttle (`test_migrate_capacity`) was built on]), sorted: `places_named`, the one owner of *a place he could settle in*, read to the rungs of kind `settlement`, `community` and
    `hearth` -- a cohort may not `migrate` into a territory, a duchy or the realm (485, 76 and 1 such open pairs, the pessimist's reading), and a province is no place to live either. The restriction is HERE,
    at the stamper that forms it, never a test of a verb's name. Stamped by `questions_for` as `Settlement` (`data/verbs.py::SETTLEMENT_CLASS`, no collection), the same rung ALSO stamped `Rung` as before,
    so `move` forms as it did. `places_named` already leaves out the rung he lives under, so a settler is never offered his own residence: `_eff_migrate`'s `already lives there` decline is a hand-built
    act's alone."""
    return tuple(r for r in places_named(w, p, named) if w.rungs[r].kind in SETTLING_KINDS)


def havens_among(w: World, stamped: tuple, known: frozenset = frozenset()) -> tuple:
    """THE `Rung`-STAMPED PLACES A PERSON MAY BE PLACED AT BY HIS OWN GOING (S-R04.c6.01 part 2, H-1347 [ASSUMPTION; medium; Jordan to correct; revert: drop the term in `questions_for`, `Haven`
    from `rosters.yaml` and `move`'s `referent_class` to `Rung`]), each once, in stamp order: `stamped` (the ids `questions_for`'s splice carries as `Rung`) less every rung of a kind
    `rosters.yaml: arrival_only_kinds` names, which only a march's arrival places a person at (`_eff_move` declines it, ED-IN-0306 phase 5). The filter is HERE, at the stamper that forms the
    class, keyed by the roster and never a verb's name: `Rung` is shared and keeps every place, so `march` (a `Field`), `convene`, `seize` and the rest form as they did. Stamped as `Haven`
    (`data/verbs.py::HAVEN_CLASS`, no collection): `move` alone declares it. `()` where no `Rung` is stamped."""
    return tuple(dict.fromkeys(o for o in stamped if _class_as_asker_holds(w, o, known) == "Rung" and not arrival_only(w, o)))


def home_when_away(w: World, p: Person) -> tuple:
    """`(reside object,)` WHEN `p`'S LIVE `contain` OBJECT IS ANOTHER RUNG (14-VM-A, B22.06; [ASSUMPTION; medium; Jordan to correct; revert: drop the term in `questions_for` and
    `move`'s two stamp terms]): a man away from the rung he lives in is offered it as a place to go to, as `Rung`, which `move` forms on. Resolver-side and read-only, `larders_in_purview`'s shape:
    his OWN edges alone (`p.tenures`: his live `contain` is where he stands, his live `reside` is `lives_in`'s rung); `()` for a man of no fixed abode, a man standing in his own residence,
    or one standing nowhere."""
    home = lives_in(p)
    stood = [t.object for t in p.tenures if t.kind == "contain" and t.live]
    if home is None or not stood or stood[-1] == home or w.class_of(home) != "Rung":
        return ()
    return (home,)


# B22.07: THE PREDICATE OF A CLAIM SAYING WHERE A PERSON IS -- `(mover, AT_STEM, dest)`, which a journey's Event carries (`loop/effects_migration.py::at_observed`) and
# `whereabouts_named` reads back. One owner, read by both.
AT_STEM = "at"

# S-R04.c6.01: THE PREDICATES OF THE TWO REASONS A DECLINE GIVES ON ITS REFUSAL EVENT (`state/gate.py::declined`), one owner each for the effect that names it and the test that reads it.
# `(works, PRICED_STEM, False)`: no `works_cost` row prices the works' plan (`loop/effects_founding.py::_eff_found`). `(rung, LIVED_IN_STEM, False)`: the rung is a kind nobody settles
# in (`loop/effects_migration.py::_eff_migrate`). `(place, f"{LACKS_STEM}:{material}", True)`: a works there cannot get the material (`_eff_build`, `without_material`).
PRICED_STEM = "priced"
LACKS_STEM = "lacks"
LIVED_IN_STEM = "lived_in"


def whereabouts_named(w: World, p: Person, persons: tuple) -> tuple:
    """FOR EACH PERSON ID IN `persons` (the question's own Person referents): THE VALUE OF THE NEWEST `at` CLAIM ABOUT HIM IN `p`'S OWN LEDGER, IF IT IS A RUNG THE LADDER WOULD SEAT `p` IN
    (`contain_ascends`) AND `p` IS NOT ALREADY THERE (14-VM-A, B22.06; [ASSUMPTION; medium; Jordan to correct; revert: drop the term in `questions_for`]), sorted, each once. *Go to where I
    heard he is*: the destination `move` forms on is the PLACE the claim gives, never the person (H-329). `p`'s own ledger and own edges only; a claim naming no Rung (a value that is no rung id)
    is no place. Newest is `(when, lap, ledger index)`, `markets_known`'s order."""
    if not persons:
        return ()
    want = set(persons) - {p.id}          # his own ledger's `at` claims about HIMSELF are his own journeys, stale once anything else moves him (`comply`, a march): never a place to go to
    if not want:
        return ()
    newest: dict = {}
    for i, c in enumerate(p.ledger):
        if c.predicate == AT_STEM and c.subject in want:
            key = (c.when, c.lap, i)
            if c.subject not in newest or key > newest[c.subject][0]:
                newest[c.subject] = (key, c.value)
    stood = [t.object for t in p.tenures if t.kind == "contain" and t.live]
    here = stood[-1] if stood else None
    return tuple(sorted({v for _k, v in newest.values()
                         if isinstance(v, str) and v != here and w.class_of(v) == "Rung" and w.contain_ascends(p.id, v)}))


#: THE KIND A PAYMENT OF UPKEEP RENEWS BY, as `transfer`'s row emits it beside `transfer.made` (`loop/effects_economy.py::_eff_transfer`, one per edge it renews).
TERM_RENEWED = VERB_TABLE["transfer"].emits[1]


def upkeep_due(w: World, p: Person) -> tuple:
    """THE UPKEEP `p` IS ASKED TO PAY, as `((place, seat, amount), ...)` sorted (B12c.18, CP-T08-08 as AM-E-19 repairs it [ASSUMPTION; medium; Jordan to correct; revert: drop the call in `questions_for`,
    `Question.owed` and `Fixtures.upkeep_lead`]). Built from his OWN held claims (AX-2): each `duty.taken` claim in his ledger, not told him, about an `oblige` edge to a seat he holds (an oath's second claim is
    about the edge it opened, `epistemic.claim_subjects`' `per_change`; the World is asked which seat and who, since the claim itself names neither) whose claimed season plus `oblige_term` for every term he
    holds a `term.renewed` claim on that edge to have wound on (one more per renewal, so the NEXT lapse is the one counted) falls within `upkeep_lead` seasons of his newest claim (the only clock he holds).
    Grouped by where the obligee is (`home_map`, the owner of *where a person is*: the place `_renewals` clause 4 pays to, and not his residence -- H-174's other reading; the claim carries no place, so the world's
    reading of where the man stands now is the last-known place), one entry per (seat, place): `amount` is obligees x `upkeep_of`, of the kind `default_store_kind` (at least 1: an upkeep of 0 renews every
    obligee by any payment). A group is skipped where its place is the seat's own rung (`_renewals` clause 3 renews nothing there) and where that rung holds less than the amount of the kind (a bare treasury forms nothing).

    The seats are those whose grant carries a remit act `transfer` declares on `Needy` (`NEEDY_REMIT_ACTS`) and which have a rung -- the seats a payment out of a treasury is exercised through. `()` while `upkeep_lead` is
    `None`, as shipped (nothing is read past the fixture), while `oblige_term` is `None` (no term to run out), and for a man holding no claim of an oath. Resolver-side and read-only; stamped by `questions_for` as `Needy`
    and carried on the question as `Question.owed`, which `decision/options.py::_derive_operand` reads for the amount."""
    lead = w.fixtures.get("upkeep_lead")
    if lead is None:
        return ()
    if not is_season_count(lead):
        raise Forbidden(f"fixture upkeep_lead is {lead!r}", "B12c.18", needs="None (the source off) or a whole number of seasons >= 1 (H-559's sweep is None / 1 / 2)",
                        law="CP-T08-08 as AM-E-19 repairs it -- a window of 0 seasons pays only a term that has already lapsed")
    term = w.fixtures.get("oblige_term")
    oaths = [c for c in p.ledger if c.predicate in DUTY_OATHS and c.value is True and not c.chain]
    seats = {t.object: t.seat_rung for t in p.tenures
             if t.kind == "hold" and t.live and t.seat_rung and t.object in w.offices and NEEDY_REMIT_ACTS & set(t.granted_acts)}
    if term is None or not oaths or not seats:
        return ()
    edges = {t.id: t for t in w.tenures if t.kind == "oblige" and t.live and t.term is not None and t.object in seats}
    newest = max(c.when for c in p.ledger)
    wound: dict = {}                                    # edge id -> the seasons he holds a renewal of it in
    for c in p.ledger:
        if c.predicate == TERM_RENEWED and c.subject in edges:
            wound.setdefault(c.subject, set()).add((c.when, c.lap))
    homes = home_map(w)
    group: dict = {}
    for c in oaths:
        t = edges.get(c.subject)
        if t is None or c.when + (max(1, term // 2) if c.predicate == DUTY_PROBATION else term) * (1 + len(wound.get(t.id, ()))) - newest > lead:     # a probation oath (the Partial's) matures at HALF the term (`_new_oblige_term`)
            continue
        place = homes.get(t.subject)
        if place is not None and place != seats[t.object]:
            group.setdefault((place, t.object), set()).add(t.subject)
    kind = w.fixtures.get("default_store_kind")
    out = []
    for (place, seat), men in sorted(group.items()):
        amount = max(1, len(men) * upkeep_of(w, seat))
        if getattr(w.rungs.get(seats[seat]), "stores", {}).get(kind, 0) >= amount:
            out.append((place, seat, amount))
    return tuple(out)


def disputes_held(w: World, p: Person, held: Optional[tuple] = None) -> tuple:
    """THE PERSONS `p` HOLDS A DISPUTE WITH (B11 lane A, the duel chain's second link [ASSUMPTION; medium; Jordan to
    correct; revert: drop the term in `questions_for`]), sorted by id: each living person, other than `p`, whom his own
    ledger names (`person_q.ledger_names`, or a doer seen or a teller, `known_persons`) and of whose deeds his own
    judgement scores against him -- `person_q.holds_dispute`, the ONE owner the fold's `dispute` stem and the
    `challenge` decline ask too. A grievance is a standing occasion, `wounded_with`'s shape: the
    question a holder answers almost never names the man he holds the wrong against. Stamped by
    `questions_for` as `Disputant` (`data/verbs.py::DISPUTANT_CLASS`, a class of its own: stamped as `Person`, the
    shared class, `capture` would form on the same men), so
    `challenge` (`referent_class: Disputant`) and no other row forms on it. ONLY A MAN BESIDE HIM (`place_of`, `with`'s one
    owner), `wounded_with`'s precedent: the occasion is the grievance and the man together; without the
    filter a `challenge` on the stamp is refused `with=False`; nor a man he has already called out (`challenge_stands`), whom the fold would refuse. The cell's
    `with` stays world-only (IN-59): a challenge formed on a question's own referent is still the fold's to refuse.
    Resolver-side and read-only: it reads `p`'s own ledger and pursuits, which ids are living persons, where they
    stand and his own open call-outs. `()` for a man who holds no grievance beside him, and for a cohort, on either side (`challenge`'s `individual`
    conjuncts: a population neither calls out nor is called out). `held` is `accusables_held(w, p)` where the caller already holds it (`questions_for`): one scan, not two."""
    held = accusables_held(w, p) if held is None else held          # the one owner of the dispute; a cohort holds none (`challenge`'s `individual` of `actor`)
    if not held:
        return ()
    homes = home_map(w)
    here = place_of(w, p.id, homes)
    return tuple(r for r in held if here is not None and place_of(w, r, homes) == here and not challenge_stands(w, p.id, r))


def accusables_held(w: World, p: Person) -> tuple:
    """THE PERSONS `p` HOLDS A DISPUTE WITH, WHEREVER THEY STAND (B27.30, c_justice BS-1, the justice chain's J3 [ASSUMPTION; medium; Jordan to correct; revert: drop the term in
    `questions_for` and `open_case`'s `referent_class: Person`]), sorted by id: `disputes_held` before its beside-him filter (`disputes_held` composes on this), so a duel (a man beside him) and a case
    (opened from afar, by the seat that judges) are two occasions over the one owner of the dispute, `person_q.holds_dispute`. `p` himself is excluded, and a cohort on either side
    (a population opens no case, and none is opened on one). Stamped by `questions_for` as `Accusable` (`data/verbs.py::ACCUSABLE_CLASS`, a class of its own), so `open_case`
    (`referent_class: Accusable`) forms on a man he holds a wrong of and no other row forms on it. Resolver-side and read-only: it reads `p`'s own ledger and pursuits and which
    ids are living persons. `()` for a man who holds no dispute."""
    if p.is_cohort:
        return ()
    shift, sworn, kin = w.fixtures.get("scar_weight_shift"), w.fixtures.get("sworn_bond"), w.fixtures.get("kin_bond")
    arm, hold, mass = w.fixtures.get("deed_counterparty"), w.fixtures.get("scar_hold"), w.fixtures.get("scar_primary_mass")
    fade = grievance_fade(w.fixtures, w.tick)         # B51.08: the deeds are read at the tick, faded, while `grievance_fades` is on
    named = (set(ledger_names(p.ledger)) | set(known_persons(p.ledger, p.id))) - {p.id}
    return tuple(r for r in sorted(named)
                 if r in w.persons and not w.persons[r].is_cohort and holds_dispute(p, r, shift, sworn, arm, hold, mass, kin, fade))


# --- B21b.18 (CP-T09-09, AM-F-17): A PLOT WITH BACKERS, AS AN OCCASION --------------------------------------------------------------------------------------------
# A plot is a Proposition on the creed shape (`state/gate.py::is_plot`: mood OUGHT, `subject` the target seat's holder, `predicate` `plot:<seat>`), minted by the first
# `conspire` (`loop/effects_information.py::_eff_conspire`) with the plotter's own `commit`. Because a `commit` to an OUGHT is an ambition (`ambitions`) and an ambition's
# referent is tier 0 (`goal_referents`: `(prop.subject,)`), every conspirator attends to his target first with no code of its own here; what is built here is the FIRST act's
# occasion (`plot_targets`) and the reading of a plot held (`plot_held`).


def plot_id(plotter: str, seat: str) -> str:
    """THE ID OF A PLOT, `plot:<plotter>:<seat>` (B21b.18): one Proposition per plotter and target seat, so a second minting of it is declined as any id already
    uttered is (`_eff_utter`), and every man he recruits `commit`s to the one."""
    return f"{PLOT_PREDICATE}:{plotter}:{seat}"


def target_seat(w: World, holder: str) -> Optional[str]:
    """THE SEAT A PLOT AGAINST `holder` NAMES: the seat he holds that stands on the highest rung kind (`RUNG_KINDS`' order), ties by id; `None` for a man who holds none
    (a plot is against a seat's holder). [ASSUMPTION; medium; Jordan to correct; revert: the plot names every seat he holds -- `FA §3.3` S7 says *'the target seat'*
    and a man may hold several]."""
    best = None
    for t in w.seat_holds(holder):
        office = w.offices[t.object]
        r = w.rungs.get(office.rung) if office.rung is not None else None
        key = (RUNG_KINDS.index(r.kind) if r is not None else -1, t.object)
        if best is None or key[0] > best[0] or (key[0] == best[0] and key[1] < best[1]):
            best = key
    return None if best is None else best[1]


def plot_held(w: World, p: Person) -> Optional[Proposition]:
    """THE PLOT `p` HOLDS, or `None` (B21b.18): the plot Proposition of his own live `hold` (the maker's, `_mint_utterance`) AND live `commit` (a plotter who has
    `release`d his commit holds no plot: `may_recruit`'s own reading), by id when he holds several. ONE PLOT PER PLOTTER IS READ, not enforced: the plan's *'no plot
    held'* is this read, so the first `conspire` of a man who holds none mints, and every later one recruits to the plot he holds."""
    held = {t.object for t in p.tenures if t.kind == "hold" and t.live}
    for t in p.tenures:
        if t.kind == "commit" and t.live and t.object in held and is_plot(w.propositions.get(t.object)):
            return w.propositions[t.object]
    return None


def plot_targets(w: World, p: Person) -> tuple:
    """THE SEAT-HOLDERS A PLOT OF `p`'S MAY BE AGAINST, as the occasion of a `conspire` (B21b.18; CP-T09-09's *'a question about a seat-holder H for whom p's own
    `legitimacy(p, H)` is below 0'*; [ASSUMPTION; medium; Jordan to correct; revert: drop the term in `questions_for` and `conspire`'s `referent_class`]), each once:

      * a man who HOLDS A PLOT is offered the plot's own target, whatever he now reads of him -- he has committed, and recruits (the fold refuses what no longer holds a
        seat, as `seat_holders`' aim does: a silent change of the seat is no change of what he is asked, R-7);
      * a man who holds none is offered each man his OWN ledger names (`ledger_names`, `known_persons`: the sources `disputes_held` reads) AS HOLDING A SEAT
        (`holders_named`, his claims, never the live `hold`s: v12 B11.08, R-7) and whom he reads below 0: `person_q.legitimacy(p, H, window, ...)`, his stance and the deeds of H he holds claims of, at the realm's own window and scar fixtures
        (`storybar.estimates` reads the same five). A man he reads at or above 0 is no occasion.
    Resolver-side and read-only. `()` for a cohort (a population plots nothing: its guard sits in no choice)."""
    if p.is_cohort:
        return ()
    mine = plot_held(w, p)
    if mine is not None:
        return (mine.subject,) if mine.subject in w.persons and mine.subject != p.id else ()
    fx = w.fixtures
    window, shift, hold, mass = fx.get("estimate_window_seasons"), fx.get("scar_weight_shift"), fx.get("scar_hold"), fx.get("scar_primary_mass")
    named = (set(ledger_names(p.ledger)) | set(known_persons(p.ledger, p.id))) - {p.id}
    seated = {h for s in w.offices for h in holders_named(p.ledger, s)}
    return tuple(h for h in sorted(named & seated)
                 if h in w.persons and not w.persons[h].is_cohort
                 and legitimacy(p, h, window, shift, hold, mass) < 0)


def complaints_held(w: World, p: Person) -> tuple:
    """THE MATTERS `p` MAY PETITION ABOUT (v12 B25.05, v14 D-21 (a); c_famine BS-6 (a), c_justice BS-3), as `Complaint`: from his OWN ledger, the store asked only to
    class an id (B48.02's D-6). Two kinds, in this order:
      * WHERE HE STANDS, if he is short there (`short_here`: a crowd on its own shortfall, a named person on a claim he holds): a short cohort complains of its town;
      * EVERY PERSON HIS LEDGER NAMES AS THE DOER OF A COVERT DEED (`person_q.deed_doers` over `rosters.yaml: covert_kinds`, the investigator's suspects' reading,
        `harness/scenarios.py::inquiry_goal`): a witness accuses the forger; and every doer a conclusion he has committed to names (`conclusions_held`, B11.78's
        accusation, which formed `petition` on a `Person` stamp before this class). Persons only, never himself, each once.
      * B50.02 (B50.01 (5.1) (a)): AND EVERY RUNG HIS OWN LEDGER SAYS HE WAS REFUSED FOR WANT OF A COUNCIL'S COUNT AND STILL LACKS (`rungs_lacking`, `matters_awaiting`'s own reader): a lord whose requisition
        was `unlicensed` petitions for the count, the precedent B25.05's shortfall complaint (the occasion for a petition).
    [ASSUMPTION; medium; Jordan to correct; revert: drop the term and `petition` declares `Person`.] A burden writ and a grievance creed are not matters here (the
    row's `referent_class_note`). Resolver-side and read-only."""
    here = short_here(w, p)
    accused = tuple(dict.fromkeys(x for x in deed_doers(p.ledger, {"kinds": sorted(COVERT_KINDS)}, p.id) + conclusions_held(w, p)
                                  if x in w.persons and x != p.id))
    return unfiled_matters(w, p, tuple(dict.fromkeys(((here,) if here is not None else ()) + accused + tuple(rungs_lacking(w, p)))))


def short_here(w: World, p: Person) -> Optional[str]:
    """WHERE `p` STANDS, IF HE IS SHORT THERE, else `None` (v16 B38.84; B38.51 §2: `complaints_held`'s first half, factored so the `restive` stamp reads it without
    `unfiled_matters`' tail, which would withhold the stamp exactly while his petition goes unanswered). The place is `person_q.containing_rung_of`.
    v19 OWN HUNGER: A CROWD IS SHORT WHEN IT WENT SHORT ITSELF, at the last MATTER (`World._subsistence_shortfall`, his own empty belly, which he knows with no claim)
    and has not since settled or lodged elsewhere. A claim about some store is not it: MATTER reports a dearth once, about the larder that ran dry, often the duchy's, and a
    remembered one outlasts the hunger. A named person still reads his recent ledger (`person_q.recent_claims` over `Fixtures.estimate_window_seasons`,
    `occasion_of`'s): a claim whose predicate's stem is `data/requires.py::SHORTFALL_PREDICATE` about where he stands. Resolver-side and read-only."""
    here = containing_rung_of(p)
    if here is None:
        return None
    if p.is_cohort:
        went_short = p.id in w._subsistence_shortfall and not any(t.kind in (RESIDE_KIND, "contain") and t.until == w.tick for t in p.tenures)
        return here if went_short else None
    short = any(c.subject == here and str(c.predicate).partition(":")[0] == SHORTFALL_PREDICATE
                for c in recent_claims(p.ledger, w.fixtures.get("estimate_window_seasons")))
    return here if short else None


def place_destroyed(w: World, pid: str) -> bool:
    """HAS `pid` NO PLACE BECAUSE IT WAS DESTROYED: no live `contain`, and the one that ended last names a rung the world no longer holds. Having no location is not enough
    (a person on a road stands in no place and their last place still stands)."""
    p = w.persons.get(pid)
    if p is None:
        return False
    edges = [t for t in p.tenures if t.kind == "contain"]
    if not edges or any(t.live for t in edges):
        return False
    return max(reversed(edges), key=lambda t: t.until).object not in w.rungs       # two closed in one season (an army that arrives and razes): the later edge


def uprooted(w: World, p: Person) -> bool:
    """IS `p` HUNGRY, HOMELESS OR IN DANGER (Jordan, 2026-12-24, ruled: the common people move only then) -- three facts that already stand, read off `p`'s own ledger and edges:
      * HUNGRY: `short_here`, the complaint's and the riot's test (for a crowd, his own shortfall at the last MATTER);
      * HOMELESS: no live `contain` (where he is) or no live `reside` (`lives_in`, where he lives) -- a razing closes both; or lodged off the ground he lives on (a Partial `migrate`
        moves `contain` and leaves `reside`, and he may settle from where he stands);
      * IN DANGER: his recent ledger (`short_here`'s window) holds a `march.declared` claim about the ground he stands or lives on, that rung or one above it -- an army has
        marched there. `fronts_known`'s fact, read without its muster seat.
    `questions_for` is its one caller. A march claim counts for `Fixtures.estimate_window_seasons` (20 shipped), so one march frees him for that long; hunger is this season's only.
    [ASSUMPTION; medium; Jordan to correct: "in danger" is a march heard of on his ground, whoever's army it is; a
    wound, a plague or a ravaged site is not counted. Revert: drop the term, `OCCASION_TERMS`' `uprooted` and the `occasion_answers` row.]"""
    here, home = containing_rung_of(p), lives_in(p)
    if p.under_way is not None and p.under_way.place is None:
        return False                    # v17 M.D1: a man on a road stands in no place because he is going to one
    if here is None or home is None or short_here(w, p) is not None:
        return True
    if home not in ancestry(w, here) and here not in ancestry(w, home):
        return True
    marched = VERB_TABLE["march"].emits_at(DECLARED)[0]
    named = {c.subject for c in recent_claims(p.ledger, w.fixtures.get("estimate_window_seasons")) if c.predicate == marched}
    return bool(named) and not named.isdisjoint(set(ancestry(w, here)) | set(ancestry(w, home)))


def riot_place(w: World, p: Person) -> Optional[str]:
    """THE ONE PLACE `p` MAY RISE AT (v16 B38.84; B38.51 D1, parity M2: one subject per (person, place), never a Site), or `None`: where he is short
    (`short_here`), and, for a crowd, it has asked and been ignored and has not yet risen over this hunger (`has_asked_and_not_risen`), provided some seat's purview reaches it (`seats_over(w, here)`): the place IS where he stands, not the rung of the seat over it. (The first
    build named the nearest seat's rung; read at four seasons, `fortification_of` over a seat's whole subtree was 1.0 at 31 of 34 offices of `build_realm(1)`, so the
    `garrison` obstacle was past any pool and every riot failed: R01.motion/1's Phase 4, T2.) `None` for a man not short where he stands, or under no seat. The ONE owner of the riot's place: the `restive` term of
    `questions_for` stamps it as `Restive`. Resolver-side and read-only.
    [ASSUMPTION; medium; Jordan to correct; revert: drop the `restive` term and `riot`'s row.]"""
    here = short_here(w, p)
    if here is None or not seats_over(w, here) or p.is_cohort and not has_asked_and_not_risen(w, p, here):
        return None
    return here


def hunger_since(w: World, town: Optional[str]) -> Optional[int]:
    """THE SEASON `town`'S STANDING HUNGER BEGAN, read off the log, or `None` where none stands: the last `hunger.began` MATTER wrote about it with no `hunger.ended` after
    it (`loop/matter.py::_hardship_crossings`, one of each per hunger). `troubles` folds the same Events over the whole log; this reads only the two kinds. Stored nowhere."""
    since = None
    for _i, e in w.log.of_kinds((HUNGER_BEGAN, HUNGER_ENDED)):
        if e.observed[0].subject == town:
            since = e.emitted_at if e.kind == HUNGER_BEGAN else None
    return since


def has_asked_and_not_risen(w: World, p: Person, here: str) -> bool:
    """v19 OWN HUNGER (RISING, part 1): A CROWD ASKS BEFORE IT RIOTS, AND RISES ONCE FOR EACH HUNGER. Over the hunger now standing in its town (`hunger_since`): a petition
    of its own about `here` still unanswered (`petition_ignored_by`; no lord can refuse one yet) has stood a season, and it has not risen since the hunger began, won, put down or
    refused. A plea filed since the hunger began has stood a season the season after (`petition.ignored`'s boundary). One filed before it stands as well (it is what keeps the
    crowd from filing another) and must stand through a full season of this hunger: MATTER writes `hunger.began` about the NEXT draw, so the first short season is the one after. `False` where no town is above it or its town reads no hunger. Read from the log, stored nowhere."""
    since = hunger_since(w, settlement_at(w, here))
    if since is None:
        return False
    asked = False
    riots = (*VERB_TABLE["riot"].emits, *VERB_TABLE["riot"].emits_on_refusal)      # a rising the fold refused (nothing left to lose or wear) was still its one try
    for _i, e in w.log.of_kinds((VERB_TABLE["petition"].emits[0], *riots)):
        if e.kind in riots and e.emitted_at < since:
            continue
        a = causing_act(w, e)
        if a is None or a.actor != p.id:
            continue
        if e.kind in riots:
            return False
        asked = asked or w.tick > (e.emitted_at if e.emitted_at >= since else since + 1) and any(
            c.subject in w.records and petition_ignored_by(w, c.subject) is not None and _petition_terms(w.records[c.subject].subject_matter) == here
            for c in e.changes)
    return asked


def unfiled_matters(w: World, p: Person, matters: tuple) -> tuple:
    """`matters` LESS THE ONES HE HAS FILED AND HIS LORD HOLDS STILL UNANSWERED (the tail of `complaints_held`, one owner now that B51.04's `aggrieved` matters read it too).
    v12 B25.24: A MATTER HE HAS FILED TO ITS LORD, WHICH THE LORD HOLDS STILL UNANSWERED, IS NOT RAISED AGAIN: his own ledger records the filing (a petition content
    claim of his own doing, `Claim.doer`, on those terms, to that lord), and the lord's `petitions_held` still names the terms, or the letter has not reached him. An answered or lost one is raised anew."""
    if not matters:
        return matters
    filed = {(_petition_terms(content_said(c)), a): c.subject for c in p.ledger
             if c.doer == p.id and content_kind(c) == PETITION_RECORD_KIND for a in addressees_of(content_said(c))}
    if not filed:
        return matters
    sent = {(x.event, None if x.taken else x.to) for x in w.under_way if x.about is None}       # v17 M.D2: a petition still on its way stands unanswered too; one taken on the road, he cannot know of

    def on_its_way(m, lord):
        made = w.first_event_naming(filed[m, lord]) if sent else None
        return made is not None and not sent.isdisjoint({(made.id, lord), (made.id, None)})
    lords, still = governors_named(w, p), {}
    def held_by(a):
        if a not in still:
            still[a] = petitions_held(w, w.persons[a]) if a in w.persons else ()
        return still[a]
    return tuple(m for m in matters
                 if (lord := petition_addressee(lords, m)) is None or (m, lord) not in filed or not (m in held_by(lord) or on_its_way(m, lord)))


def governors_named(w: World, p: Person) -> tuple:
    """THE SEAT-HOLDERS `p` CAN PETITION (v12 B25.05, S2B §3 copied: *the holders `person_q.holders_named` gives for the seats over the petitioner's home*; v14
    D-21 (b)), as `Governor`, NEAREST FIRST (v12 B25.24): for every seat whose purview reaches where he stands (`person_q.containing_rung_of`, the place the petition rises from -- the gate's own line, `every to holds a seat reaching the petition's from`; `state/gate.py::purview_reaches`, the one owner; the store asked only to gate a seat), the persons his OWN ledger names as holding it
    (`holders_named`, never the live `hold`: what he believes), less himself. THE ORDER IS THE ANSWER: the seats rank by how soon the walk up from his home
    (`ancestry`) reaches their rung -- the lowest seat first -- then by the roster's seat order (`SEAT_ROW_BY_ID`; an unrostered seat after, by id), never a draw; a
    seat's holders keep `holders_named`' order (newest first); a man who holds two of the seats is named once, at the first. `person_q.petition_addressee` takes the
    first that is not the matter, so a matter goes to ONE lord. `()` for a man whose ledger names no such holder, and then he forms no petition (S2B's falsifier
    §3). [ASSUMPTION; medium; Jordan to correct; revert: sort the ids and fan over all of them, as B25.05 built.]"""
    here = containing_rung_of(p)
    if here is None:
        return ()
    return tuple(dict.fromkeys(h for s in seats_over(w, here) for h in holders_named(p.ledger, s) if h in w.persons and h != p.id))


@kept_while_reading
def seats_over(w: World, here: str) -> list:
    """THE SEATS WHOSE PURVIEW REACHES `here` (`state/gate.py::purview_reaches`, the one owner), NEAREST FIRST: by how soon the walk up from `here` (`ancestry`) reaches their rung,
    then by the roster's seat order (`SEAT_ROW_BY_ID`; an unrostered seat after), then by id -- `governors_named`'s order, now shared with `aggrieved_at` (B51.04)."""
    chain = ancestry(w, here)
    roster = {s: i for i, s in enumerate(SEAT_ROW_BY_ID)}
    return sorted((s for s, off in w.offices.items() if purview_reaches(w, off, here)),
                  key=lambda s: (chain.index(w.offices[s].rung) if w.offices[s].rung in chain else len(chain), roster.get(s, len(roster)), s))


def aggrieved_at(w: World, p: Person) -> tuple:
    """THE HOLDERS `p` IS AGGRIEVED TOWARD (v14 B51.04; J-4, J-5; R-1, R-3, R-24), sorted by id: each person his OWN ledger names as holding a seat whose purview reaches where
    he stands (`seats_over`; named by `holders_named` or by the `held_by` claim B38.04/B38.05 deposit, `believed_holder`, which is all a commoner holds of the seat over him),
    less himself, toward whom `person_q.aggrieved_toward(p, H, Fixtures aggrieved_threshold, w.fixtures, w.tick)` holds -- the one predicate, over the wrongs his own ledger
    attributes to H (`grievance_against`, `.deeds`). The occasion `questions_for` stamps as `aggrieved`: the holder is put before HIM, as a matter to petition; the holder is
    never stamped by his subjects' grievance (nothing here reads another person's ledger, AX-2; no sum crosses holders, `holonic` §22.4). `()` while the threshold is `None`
    (the control and the revert), before any ledger is read. Resolver-side and read-only. [ASSUMPTION; medium; Jordan to correct; revert: `aggrieved_threshold` `None`.]"""
    bar = w.fixtures.get("aggrieved_threshold")
    here = containing_rung_of(p)
    if bar is None or here is None:
        return ()
    held = {h for s in seats_over(w, here) for h in (*holders_named(p.ledger, s), believed_holder(p, s)) if h in w.persons and h != p.id}
    return tuple(h for h in sorted(held) if aggrieved_toward(p, h, bar, w.fixtures, w.tick, named=True))


def unrest_governors(w: World, p: Person) -> tuple:
    """THE GOVERNORS OF A TOWN `p` HOLDS A SIGN OF UNREST ABOUT (v14 D-33, B21s.03; c_famine BS-9's first half; ECONOMY-033), as `Person`: where he stands
    (`person_q.containing_rung_of`) and `person_q.stability` of it over his ledger's window (`Fixtures.estimate_window_seasons`, `complaints_held`'s) reads below 0 -- a
    shortfall claim about it, or a deed of an `UNREST_KINDS` kind whose subject it is -- the holders his OWN ledger names over it (`governors_named`: `holders_named` through the
    seats whose purview reaches where he stands, nearest first, less himself), so `stability` is read where a famine reaches the people who live in it. A stamp, no occasion: no
    `occasion_answers` row names it (what the people make of their governor is regard's, v14 D-8); it only puts him before them as a `Person`, the class the person-forming
    rows read. A man who holds no sign of unrest about his own town, or whose ledger names no holder, is asked about nobody. Resolver-side and read-only; `stability` stays
    person-side (AX-2). [ASSUMPTION; medium; Jordan to correct: ON, at below 0 -- one sign is enough, `stability`'s own zero; revert: drop the `unrest` term of `questions_for` and its
    `OCCASION_TERMS` name.]"""
    here = containing_rung_of(p)
    if here is None or stability(p, here, w.fixtures.get("estimate_window_seasons")) >= 0:
        return ()
    return governors_named(w, p)


def _petition_terms(said) -> Optional[str]:
    """What a petition SAYS it is about (`ABOUT_KEYS['petition']`, its `terms`), `None` for no dict."""
    return said.get(ABOUT_KEYS[PETITION_RECORD_KIND]) if isinstance(said, dict) else None


def _deposit_order(w: World, ids) -> dict:
    """`{claim id: its place in the log}` for each of `ids` WITNESS deposited -- the position of its `claim.deposited` Event (`_by_claim`'s link: a Claim names no
    Event, the log does), larger for later; an id the log holds no deposit of is absent. Read newest first and stopped when all are found, so a same-season question
    reads the log's tail. Read-only."""
    want, out = set(ids), {}
    for back, e in enumerate(reversed(w.log)):
        if e.kind == _CLAIM_DEPOSITED:
            for c in e.changes:
                if c.subject in want:
                    out[c.subject] = -back
        if len(out) == len(want):
            break
    return out


@functools.lru_cache(maxsize=None)
def _petition_answer_kinds() -> frozenset:
    """THE EVENT KINDS THAT ANSWER A PETITION: what the verbs `rosters.yaml: occasion_answers.petition_held.answered_by` names emit. Static after import, so read once."""
    return frozenset(k for v in OCCASION_ANSWERS.get("petition_held", {}).get("answered_by", ()) for k in VERB_TABLE[v].emits)


def _council_done(w: World, rid) -> bool:
    """v18 COUNCIL/2: HAS A COUNCIL DONE WITH THE REQUEST FOR A COUNT `rid` -- it was docketed and no docket item holds it now (granted, dismissed or lapsed), so it waits on no lord's answer (`_answered`)
    and the man who asked may ask again."""
    return (_counted_rung(w, rid) and rid in docketed_petitions(w)
            and not any(d.get(DOCKET_PETITION) == rid and d.get("matter") is not None for d in w.docket))


def docketed_petitions(w: World) -> frozenset:
    """THE PETITIONS A DOCKETING EVENT NAMES (S-R04.c3.01; one owner for MATTER's `dock_petitions` and `_council_done`): by its ref (a `carry`'s subject, MATTER's anchor) or, for an act's Event, by the
    petition its payload names (an `open_case` whose subject is the matter, never the petition). Scanned once a log length (a barrier index kept here, not in `queries/cache`, which imports this module)."""
    def scan() -> frozenset:
        out: set = set()
        for _, e in w.log.of_kinds(DOCKETING_KINDS):
            out.add(_docketing_ref(w, e))
            act = causing_act(w, e)          # `None` for MATTER's own Event: its cause is an Event id, not an act
            if act is not None and isinstance(act.payload, dict):
                out.add(act.payload.get(DOCKET_PETITION))
        return frozenset(out - {None})
    return w.cache_at_barrier(f"docketed_petitions:{len(w.log)}", scan)


def _answered(w: World, ledger, pid: str, terms, held) -> bool:
    """HAS `pid` ANSWERED A PETITION ON `terms` (v12 B25.05, `writs_addressed`' clause 3 shape): his own ledger holds a claim of his own doing (`Claim.doer`), about
    `terms`, of a kind a verb `rosters.yaml: occasion_answers.petition_held` names emits -- the roster row, the one owner of what answers it -- THAT WAS DEPOSITED
    AFTER THE PETITION'S (v12 B25.24: LOG ORDER, not the season: a relief made earlier in the season the petition was filed in is no answer to it). `held` is
    the petition's content claim(s) in his ledger. An answer of a later season is later; at the filing's season the two claims' `claim.deposited` Events are
    placed in the log (`_deposit_order`), and a claim the log holds no deposit of (planted) reads as after, as before this item.
    v18 COUNCIL/2: a request for a council's count is answered by the council too (`_council_done`), whoever it was addressed to."""
    if any(_council_done(w, c.subject) for c in held):
        return True
    kinds = _petition_answer_kinds()
    since = min(c.when for c in held)
    mine = [c for c in ledger if c.doer == pid and c.subject == terms and c.predicate in kinds and c.when >= since]
    if any(c.when > since for c in mine):
        return True
    if not mine:
        return False
    first = [c for c in held if c.when == since]
    at = _deposit_order(w, [c.id for c in (*mine, *first)])
    start = min((at[c.id] for c in first if c.id in at), default=None)
    return any(c.id not in at or start is None or at[c.id] > start for c in mine)


def petitions_held(w: World, p: Person) -> tuple:
    """THE PETITIONS ADDRESSED TO `p` THAT HE HOLDS AND HAS NOT ANSWERED (v12 B25.05, v14 D-21 (d); `writs_addressed`' shape, GOVERN-012), each as its TERMS -- the
    matter a granting act is done on (`rosters.yaml: occasion_answers.petition_held` matches a candidate's `subject` to it), sorted, each once. From his OWN ledger:
    a content claim of kind `petition` (WITNESS's delivery, `rosters.yaml: read_to_addressee`) whose addressee list names him, on a Record that still exists,
    and no answer of his since he took it (`_answered`). A man who holds no claim of a petition is stamped nothing. Resolver-side and read-only."""
    out = set()
    for c in p.ledger:
        terms = _petition_terms(content_said(c)) if content_kind(c) == PETITION_RECORD_KIND else None
        if terms is not None and w.class_of(terms) is not None and c.subject in w.records and addressed_to(content_said(c), p.id) and not _answered(w, p.ledger, p.id, terms, [c]):   # R08.in/1: a matter the world no longer holds (a man who died since) is no referent
            out.add(terms)
    return tuple(sorted(out))


#: v12 B25.05: the kind a neglected petition is read as (`verb_table.yaml: petition`'s `emits_note`), and the kind MATTER ripens a Record's stage with
#: (`loop/matter.py`'s spelling). Refused at import unless some verb row declares the first, so it is a deed kind (`data/verbs.py::DEED_KINDS`).
PETITION_IGNORED_KIND, STAGE_MATURED_KIND = "petition.ignored", "term.matured"
if not any(PETITION_IGNORED_KIND in r.emits for r in VERB_TABLE.values()):
    raise Unspecified(f"no verb row declares {PETITION_IGNORED_KIND!r}", "verb_table.yaml -- petition", needs="the kind in `petition`'s `emits:`",
                      law="v12 B25.05 -- a neglect read as a deed is a kind the table declares")


#: ED-FA-0059: what counts as not staying silent -- each `writ_answers` row's own answer kind, and the lost try of a row that OBEYS (opens an `oblige`: he set out to do
#: it and botched it). ORDERS/3: a lost try to defy is no answer, so the order stands and, run out, counts against him.
_ORDER_ANSWER_KINDS = frozenset(k for v in WRIT_ANSWERS for k in (VERB_TABLE[v].emits[0], *(VERB_TABLE[v].draw_kinds if v in _OPENERS_FROM_EFFECTS.get("oblige", ()) else ())))


def order_ignored_by(w: World, rid: str) -> Optional[tuple]:
    """ED-FA-0059: `(issuer, addressee)` WHERE THE ORDER `rid` HAS RUN OUT UNANSWERED, else `None`: a proclaimed writ (`rosters.yaml: proclaimed`; a warrant or a citation is no order) to one
    person its issuing seat commands (`writs_addressed`' offer), every declared stage ripened, whose text had reached him (his ledger holds its content claim) and on which he has done nothing:
    no claim of his own doing of an answer or a lost try at one. Read by WITNESS when a stage ripens. Resolver-side and read-only."""
    rec = w.records.get(rid) if isinstance(rid, str) else None
    if rec is None or rec.kind not in PROCLAIMED or not rec.stages or a_stage_unmatured(w, rec):
        return None
    to = addressees_of(rec.subject_matter)
    made = minting_verb(w, rid)
    if len(to) != 1 or made not in PROCLAIMED[rec.kind]:
        return None
    issuer, addressee = issuer_of(w, rid), to[0]
    q = w.persons.get(addressee)
    if issuer is None or issuer == addressee or q is None or not commands(w, issuer, issuing_seat(w, rid), addressee):
        return None
    if not any(c.subject == rid and content_kind(c) == rec.kind for c in q.ledger):
        return None
    if any(c.subject == rid and c.doer == addressee and c.predicate in _ORDER_ANSWER_KINDS for c in q.ledger):
        return None
    return issuer, addressee


def petition_ignored_by(w: World, rid: str) -> Optional[str]:
    """THE ADDRESSEE WHO HOLDS THE PETITION `rid` AND HAS ANSWERED NOTHING (v12 B25.05, v14 D-21 (e)), or `None`: the first addressee in the Record's own list whose
    ledger holds its content claim (`petitions_held`' reading, guard included: a petition whose matter is a man the world no longer holds is moot in both) and no answer of his since (`_answered`). Read by WITNESS when the petition's first stage matures, so
    `petition.ignored` is computed when read and stored nowhere but in the ledger of the man it reaches. Resolver-side and read-only."""
    rec = w.records.get(rid)
    terms = _petition_terms(rec.subject_matter) if rec is not None and rec.kind == PETITION_RECORD_KIND else None
    if terms is None or w.class_of(terms) is None:      # a petition whose matter the world no longer holds is moot, as `petitions_held` reads it
        return None
    for a in addressees_of(rec.subject_matter):
        q = w.persons.get(a)
        held = [c for c in q.ledger if c.subject == rid and content_kind(c) == PETITION_RECORD_KIND] if q is not None else []
        if held and not _answered(w, q.ledger, a, terms, held):
            return a
    return None


def heirs_named(w: World, p: Person) -> tuple:
    """THE SEATS `p` MAY TAKE BY THE CLAIM OF A TITLE HE HOLDS THAT HIS OWN LEDGER HOLDS EMPTY (v14 B43.07, c_succ BS-2), sorted: the seats
    `state/gate.py::claimable_seats` names for the titles of his own live `hold`s (`may_claim`: the basis, a listed title, and NO live `hold`
    on the seat) for which `person_q.vacant_named` holds over his OWN ledger -- he has heard it empty. Both must hold: `claimable_seats` keeps
    the store's vacancy test (`vacancies` dropped it on purpose), so a man who wrongly believes a HELD seat empty carries no `heir` (his
    `succeed` still forms and the fold refuses it), and one who has not heard forms none. `vacancies` serves a conferrer only, so no producer
    gave a claimant his seat as an occasion. `()` for a man holding no seat while no death is recorded (a kin heir needs none). Resolver-side and read-only: it supplies seat IDS, which
    `questions_for` stamps as the occasion `heir` (`rosters.yaml: rosters.occasion_answers`: `succeed` answers it)."""
    titles = {t.object for t in p.tenures if t.kind == "hold" and t.live}
    if not titles and not w.estates:       # no title and nobody's heir: nothing to claim
        return ()
    return tuple(s for s in claimable_seats(w, p.id, titles) if vacant_named(p.ledger, s))


def leads_named(p: Person) -> tuple:
    """WHAT HIS LEADS ARE ABOUT (v12 B26.18; SOCIAL-026, EPISTEMIC-020): the subject of each deed claim his own ledger names no doer for (`person_q.leads_held`), in ledger
    order, each once -- the one a deed was done to (a `PAIRED_KINDS` claim's subject, its patient), which is what the answering inquiry takes as its `subject`: `interview`
    asks the man it was done to, `reconstruct` reasons about him, and a lead about a Site, a Record or a Rung is `examine`'s, `research`'s or `surveil`'s (each row forms
    on its own class only, so one id answers the row of its class). Stamped by `questions_for` as the occasion `lead` (`rosters.yaml: rosters.occasion_answers`), NAMED
    ONLY: it adds no classed referent, so it forms nothing and is read only by the occasion's worth. Standing, as `vacancies` is, not bounded by `since`: a lead is an
    occasion while he holds it unanswered (EPISTEMIC-020). His own ledger only (D-6, AX-2); `()` for a man who holds no lead."""
    return tuple(dict.fromkeys(c.subject for c in leads_held(p.ledger, p.id)))


def inherited_from(w: World, actor: Optional[str], obj: str) -> Optional[str]:
    """THE DEAD MAN WHOSE ESTATE `actor` MAY TAKE `obj` FROM BY THE `inheritance` CLAIM (B37p.03), or `None`: `obj` lies in a recorded estate
    (`World.estates`), nobody holds it (`hold_force` is `None`: 'unclaimed' is read, not stored), and `actor` is its `heir_of` or, where no kin
    lives to take it, holds the head seat of a house whose seat the dead man held (v19: it goes back to the house). ONE PREDICATE, TWO
    READERS, `may_claim`'s shape: `loop/predicates.py::_req_succeed` asks it before the write and `_eff_succeed` again inside it, so the two cannot
    disagree. The gate's own `T-m` admits a person opening his own `hold` on a non-seat object; this is what makes the estate his to open."""
    if actor is None or hold_force(w, obj) is not None:
        return None
    for dead in sorted(w.estates):
        objects = w.estates[dead]["objects"]
        # v19: IT ALL GOES WITH THE SEAT: while a great seat they died in still waits, its claim is the one way to what they held.
        if obj not in objects or any(o in w.offices and hold_force(w, o) is None and claim_titles(w, o) for o in objects):
            continue
        heir = heir_of(w, dead, obj)
        if heir == actor or (heir is None and any(seat_hold(w, actor, HEAD_SEAT.get(w.offices[o].faction)) is not None
                                                  for o in objects if o in w.offices)):
            return dead
    return None


def estates_named(w: World, p: Person) -> tuple:
    """THE ESTATE OBJECTS `p` MAY CLAIM AND KNOWS OF (B37p.03, AM-F-02), sorted: each object of a recorded estate (`World.estates`) whose
    `inherited_from` is `p` AND whose dead man `p`'s OWN LEDGER holds a `person.died` claim of, from any source (`places_named`' `told` shape). A seat
    in an estate is claimed as a seat (`heirs_named`), not here. Stamped by `questions_for` as the occasion `estate`, each as the class
    `World.class_of` gives it (`Record` or `Rung`). `()` for nearly everyone."""
    if not w.estates:
        return ()
    heard = {c.subject for c in p.ledger if c.predicate == PERSON_DIED and c.value is True}
    return tuple(sorted(o for dead, entry in w.estates.items() if dead in heard for o in entry["objects"]
                        if o not in w.offices and inherited_from(w, p.id, o) == dead))


# v14 B48.01: THE NAME OF EACH TERM OF `questions_for`'s SPLICE, in the order the splice reads them for a person (the `added` terms, then the classed `held` terms; only membership is read): the
# fourteen producers B48.02's step 0 considered (the rostered ones are the rows of `rosters.yaml: rosters.occasion_answers`) -- `vacancy`, `recall`, `writ`, `challenge`, `warrant`, `matter`, `works`, `crossed`, `holding`, `war_field`, `war_target`,
# `grievance_creed`, `claim_creed`, `detainee` -- and every other term by its producer's noun in the singular. `Question.occasions` carries these.
OCCASION_TERMS = (
    "asked", "vacancy", "recall", "seat", "writ", "challenge", "warrant", "record", "place", "matter", "larder", "holding", "territory",
    "own_referent", "works", "crossed", "joinable", "war_target", "inherited", "standing", "stage", "wounded", "conclusion", "peace_offered", "flow_stake",
    "grievance_creed", "war_field", "claim_creed", "tally", "heir",
    "detainee", "dispute", "accusable", "plot_target", "founder", "enemy",
    "fabric", "resented", "needy", "upkeep", "market", "settlement", "haven",
    "complaint", "governor", "petition_held", "terms_held", "terms_to_hand", "field", "occupied", "front",   # B23.13: the places his ledger's `march.declared` claims name where his side may fight (`fronts_known`)
    "paper", "damning", "warranted", "consulted", "site", "here",   # v12 B26.09-B26.15: the classed terms the material and physical verbs added (each name its producer's noun)
    "lead",                                        # v12 B26.18: a deed whose doer he does not know, named only (`leads_named`)
    "estate", "uprooted",                          # B37p.03: a dead kinsman's estate object he is heir to (`estates_named`)
    "errand", "faction_seat",                      # R08.in (S-R08.02): the seats of a faction he belongs to (`faction_seats`); v16 S-R04.c2.01: `errands`, `dispatch`'s occasion
    "unrest",      # B21s.03: the governors of a town he holds a sign of unrest about
    "own_hunger",     # v19 OWN HUNGER: the town a crowd is short in, as the matter of a petition; its own belly, no claim about a store
    "uncounted",      # v18 COUNCIL/1: the rungs he was refused for want of a council's count and still lacks (`rungs_lacking`), as the matter of a petition
    "aggrieved",      # v14 B51.04: the holders his own ledger says wronged him past the bar, as the matter of a petition (`aggrieved_at`)
    "restive",        # v16 B38.84: the one place a man short where he stands may rise at (`riot_place`), as `Restive`
    "citable",                                     # v17 OFFER/5: the claims and papers a speech on the matter before him could file (`citable_to`)
    "home_away", "whereabouts",                    # B22.06: where a man stands when away from home, and where his ledger puts a person he was told of
    "occupation", "withdrawal", "held",            # B23.04, S-R04.c4.05, B23.17 (below)
    "party", "restrained", "accused",              # S-R04.c3.02, B32.24, B32.25 (below)
    "tried",                                       # ED-SC-0105: a matter before this bench as a brought case (`tried_before`)
    "suit",                                        # v19 COURT: a matter he brought, or that is about him, at a court of this stretch (`suits_before`)
    "breach", "due", "errand_at", "mend_at")                   # v12 B32.04: the other party of an instrument he reads as broken (`breaches`), and the places one has him owe a deed (`dues`)
    # S-R04.c3.02: the accused a docket item names before his bench (`accused_before`); B32.24, B32.25: the persons before his bench (`parties_before`), and those restrained on his seats (`restrained_on_seats`)
    # B22.29: the places he may march on (`fields_in_reach`); B12c: the classed terms the material verbs added (each name its producer's noun); B25.05: the petition's matter, its addressees, and a petition held by its addressee
    # B23.17: the rungs he holds (`holdings_of`), which he may give; S-R04.c4.05: the place a beaten man withdraws to (`withdrawals`); B23.04: the places his seat occupies (`places_occupied`)
# v14 B48.02: the roster `rosters.yaml: rosters.occasion_answers` names occasions by these terms, so a key that names none is refused at import.
_OCCASION_TERM_SET = frozenset(OCCASION_TERMS)
if set(OCCASION_ANSWERS) - _OCCASION_TERM_SET:
    raise Unspecified(f"`rosters.occasion_answers` names {sorted(set(OCCASION_ANSWERS) - _OCCASION_TERM_SET)!r}, which no term of `OCCASION_TERMS` writes",
                      "rosters.yaml -- rosters.occasion_answers", needs=f"one of {OCCASION_TERMS!r}",
                      law="v14 B48.02 (D-5) -- an occasion row answers a name some producer writes")


def _commission_addressees(p: Person) -> tuple:
    """ORDERS/2: WHOM THE DOCUMENTS HE HAS READ NAME AS ADDRESSEE (`rosters.yaml: record_sourced_operands`' `to` keys, off his own content claims): a held commission
    seats its addressee whether or not he knows the man, so a vacancy names him beside the persons he knows. His ledger only (AX-2); `may_sit` filters the rest."""
    keys = tuple(dict.fromkeys(m["to"] for m in RECORD_SOURCED_OPERANDS.values() if "to" in m))
    out = []
    for c in p.ledger:
        said = content_said(c)
        for key in keys if said else ():
            v = said.get(key)
            out += [x for x in (v if isinstance(v, tuple) else (v,)) if isinstance(x, str)]
    return tuple(dict.fromkeys(out))


def _stamped(q: Question, added: tuple, w: World, classed: tuple = (), named: tuple = (), known: frozenset = frozenset()) -> Question:
    """`q` carrying the ids in `added` as CLASSED referents (IN-53, DECISION 2026-10-13 D1) -- the
    one stamp site. Each id's class is the collection the World holds it in (`World.class_of`:
    `Office` for a seat in `w.offices`, `Record` for a document in `w.records` since IN-09), never a
    literal, and `Question` refuses a class `rosters.yaml: referent_classes` does not declare. The
    plain `referents` are untouched (the class is a partition).
    ONE PAIR PER QUESTION, THE FIRST (v10 REM-21 (iv-b)): `Question` refuses an `(id, class)` pair
    carried twice, and two terms of the splice may name one id (a seat he may fill that he was also
    told of; a place he could settle in that is also a larder in purview; a question's own referent
    beside a standing occasion's stamp), so each pair is kept at its first position -- `q`'s own,
    then `added` in splice order -- and never refused. REVERT: the concatenation, and every term
    pair that can overlap filters by hand again.
    `classed` (v10 IN-12): `(id, class)` pairs whose class is NO collection (`Detainee`), appended after
    `added`; the class is the term's, since `class_of` cannot answer it. Empty: the stamp is unchanged.
    `known` (B44.03): the asker's own persons, so an id the world holds as nothing that he holds as a person is stamped `Person` (`_class_as_asker_holds`).
    `named` (v14 B48.01): `(id, name)` pairs, each id the `OCCASION_TERMS` term that named it; the stamp now keeps which producer named each id
    (`Question.occasions`, the same first-position dedup, so an id two terms name keeps both pairs), and nothing reads it while `occasion_steps` is 0."""
    if named and {n for _, n in named} - _OCCASION_TERM_SET:        # a splice literal no term of the tuple spells would match no roster row for ever
        raise Unspecified(f"`_stamped` was given occasion names {sorted({n for _, n in named} - _OCCASION_TERM_SET)!r}, which `OCCASION_TERMS` does not list",
                          "queries/world_q.py -- OCCASION_TERMS", needs="the splice's names and the tuple's, spelled once each", law="v14 B48.01 -- an occasion name is one a roster row can match")
    return replace(q, classes=tuple(dict.fromkeys(
        q.classes + tuple(pair for o in added for pair in _class_pairs(w, o, known)) + tuple(classed))),
        occasions=tuple(dict.fromkeys(q.occasions + tuple(named))))


def _class_pairs(w: World, o: str, known: frozenset = frozenset()) -> tuple:
    """THE CLASS PAIRS ONE STAMPED ID CARRIES (v12 B25.15, S2A edit 2; C-19, C-28): `(o, <its collection>)`, and for a Record the pair BESIDE it, `(o, Record.<its kind>)` -- the kind the
    WORLD's own record says (`w.records[o].kind`; `opening_set` still never asks, L2), so a row declaring `Record.<kind>` forms on the documents of that kind and no other, and the rows
    that keep the bare `Record` (`research`) form on every Record as before. Bare first: `loop/resolve.py::_opening_of` asks in this order."""
    cls = _class_as_asker_holds(w, o, known)         # `known`: the asker's own persons (B44.03), so the stamp and `_of_stamped_class` read one class
    if cls == RECORD_CLASS:
        return ((o, cls), (o, record_subclass(w.records[o].kind)))
    return ((o, cls),)


_SOURCE_ORDER = {src: i for i, src in enumerate(QUESTION_SOURCES)}


def attention_key(w: World, p: Person, ambs: Optional[list] = None,
                  refs_of: Optional[dict] = None, sittings: Optional[list] = None, stakes: tuple = ()) -> Callable[[Question], tuple]:
    """THE ORDER `p` ANSWERS HIS QUESTIONS IN (v9 IN-57, RS-22: *"sorted by saliency to
    ambition/needs then office/tenure then then convictions"*) -- a sort key over `questions_for`'s
    output, built once per call. Five tiers, the first that holds:

      0. HEADING IT, A SUMMONS (v12 B25.26): a question whose `about` is the claim by which `p` heard a sitting
         fire whose bench he sits on, and which is about a matter before that sitting -- both read off
         `sittings_before` (`sittings`, else computed here), the one reader of which fired sittings name `p` on
         their bench (`judging_set` at the Date's venue, the docket items its Date formed, his own `date.fired`
         claim) -- keyed `(0, -inf)`, so no ambition's salience lifts another question over it. The world's
         records decide it, never the question's class: the docket question (`about` a docketing claim) keeps
         the tier below, so a witness who merely saw a matter docketed is not pulled to it, and a claim question
         about the same firing names no matter and is not summoned [ASSUMPTION; medium; Jordan to correct;
         revert: drop the summons line in `key` (the sitting question then takes its matters' tier, as at B25.03)].
         Otherwise a question, not the `need` question, whose referent is a referent of one of `p`'s own
         ambitions (`ambitions`, the one owner of the live-`commit`-to-an-OUGHT rule;
         `goal_referents`, the one owner of what an ambition is about -- its subject, or v9 IN-67's
         goal referents);
      1. a referent among `p`'s own live-tenure objects or inside a seat's purview (`own_purview`,
         `reach`'s limbs 2 and 4), the larger recorded shortfall first (B10.70, below);
      2. a question whose `about` is a deed claim in `p`'s own ledger with nonzero valence under
         `p`'s pursuits, ordered by -|valence|: an unpaired kind by `deed_valence(projected_axes(p,
         scar_weight_shift), c)`; a `PAIRED_KINDS` claim (a death or wound -- `deed_valence` is 0 for
         it, IN-58) by `|lean * bond|` for the doer its `seen.who` pairing names
         (`person_q.paired_deed_term`, the ONE scorer `deeds_judged` sums too; v9 IN-72, RS-23). A
         paired claim whose pairing names no doer (no `seen`, `who` withheld, ambiguous) scores 0 and
         stays in tier 4, so a hidden actor stays hidden [ASSUMPTION; medium; Jordan to correct -- v9
         IN-72; revert: paired claims at tier 4]. LIMIT: a dead victim's `person.died` never reaches the
         question set (`reach` admits a claim by its subject's place, and a dead man has none: H-209), so
         in play this tier scores wound (`body.changed`) and `contest.undecided` claims;
      3. the `need` question -- the standing ambition question, PLAN `W5`'s quiet-season fallback;
         (v17 PROMPTS/2: an `asked` question, `q.source`, comes just below the summons of tier 0, keyed `(0, -2.0)`)
      4. the rest -- AND every question whose claim records HIS OWN act (`Claim.doer == p.id`,
         stamped by WITNESS) that would otherwise be tier 0, 2 or 4: the echo of his own deed is not
         news. A tier-1 own-act claim (CR-10, arm D2, A1-05) is spared the screen and stays tier 1.

    SALIENCE ORDERS WITHIN TIERS 0 AND 3, DESCENDING, NEVER ACROSS TIERS (v9 IN-69, ED-IN-0293 (10)): the
    key's second slot is `-salience`, the cosine (`data/pursuits.py::pursuit_cosine`, the owner `cast.loyalty`
    calls) of `p`'s `crisis_weights` against what the ambition's organization expects of its members: an
    org goal -> `expected(org) + goal.pursuits`, the faction creed -> `expected(faction)` (`data/goals.py::
    expected`: the role template plus the org's goals' pursuits); `p`'s own want (every other ambition)
    -> `0.0`, indifference. A `need` question takes its own ambition's salience, a tier-0 claim the
    maximum over the ambitions whose `goal_referents` contain its referent. So a member whose pursuits
    point with his faction answers the org goal that fits him best first, and one who points against it
    answers his own want first. Tier 2 keeps -|valence|; tier 4 carries 0. Salience is `p`'s own
    state against the stores his edges name (AX-2). An org that expects nothing (no template, no goal)
    reads `0.0`.

    A STAKE ORDERS INSIDE TIERS 0, 2 AND 3 (v12 B11F2.08, CR-101; `H-1594`, `Fixtures flow_salience_gain`, SHIPPED 0.5 [ASSUMPTION; medium; Jordan to correct; revert: tiers 0 and 3 only, which
    leaves the term inert for a stake that is neither an ambition referent nor the need question, or gain 0]): `stakes` is the ids `questions_for` stamps as the `flow_stake` term -- what is at stake
    in the flows he holds open (`flow_stakes`) and, with `Fixtures stamp_flow_within`, in those he lives within (`flow_stakes_within`) -- handed in once, never read again here. A question
    in tier 0, 2 or 3 with a referent among them has the gain subtracted from its second slot (ascending, so it sorts earlier), WITHIN the tier: the first slot is untouched, so a stake
    cannot lift a stranger's matter over a person's own ambition (tier 0 over tier 1 over the rest stays), and tiers 1 and 4 carry no bump. This widens IN-69's "within tiers 0 and 3" to tier 2,
    named here; a stake on a tier-4 own-act echo (the screen demotes it) stays tier 4, and a tier-1 question is spared as the screen spares it. At gain 0, or with no `stakes`, no key moves.

    S-R04.c3.01: IN TIER 1 A DOCKETED MATTER BEFORE HIS BENCH COMES BEFORE AN UNMET NEED -- the question about a docketing claim whose docketed matter a seat of his granting `determine` sits over
    (`judges_over`: `sits_over` the matter's home, so it reads where that man stands as the summons tier reads a room's docket). He holds no seat in custody (`in_custody`).

    INSIDE TIER 1 (BEHIND THAT) AN UNMET NEED IS ATTENDED FIRST, THE LARGER FIRST (B10.70): the key's second slot is
    `-need`, where `need` is the held claim's value when its predicate's stem is
    `data/requires.py::SHORTFALL_PREDICATE` (MATTER writes it; `decision/options.py::_from_shortfall_claim`
    reads it) and `0.0` otherwise, so a steward who holds a shortfall claim about his own granary answers
    it before a routine claim about the same store, and the 15 short before the 8. The other tier-1
    claims tie at `0.0`. [ASSUMPTION; medium; Jordan to correct; revert: `(1, 0.0)`.]

    `(order[source], q.id)` stays the final tiebreak, so within a tier
    (and a salience, and a need) the old order holds. A source added later
    takes its tier from its referents (`asked` excepted, above), so `question_sources`' order is not edited. `ambs` is
    `ambitions(w, p)` where the caller already holds it (`questions_for`); `None` computes it. `sittings`
    is `sittings_before(w, p)` where the caller already holds it (`questions_for`); `None` computes it once, when
    first asked.

    ⚠ READS ONLY THE QUESTION, `p`'S OWN STATE AND `stakes`: his edges, ledger (a held claim's `doer` among it)
    and pursuits, the stores those edges name (a proposition's subject, a seat's rung and its
    descendants) and the scar-shift arm (`Fixtures.scar_weight_shift`, the value `choose` projects
    with). And the summons (B25.26): the docket and dates of a room whose bench he sits on, which
    `sittings_before` reads world-side by its own construction (*what is on the room's docket is the room's
    own business, and its bench is told*). And, since B11F2.08, `stakes`, whose within half reads the LOG: `flow_stakes_within` reads the strands off the log through the driver's `flows`
    and no ledger, so an unaware person's order follows a flow he has heard nothing of. That is lawful -- `world_q` reads any store (`04:168`), and `decision/` still receives only the sorted
    `Question[]` -- but the key is no longer a function of the person alone while the gain is above 0 and `Fixtures stamp_flow_within` is on; shipped, both are on and it is not. It is read by
    `questions_for`, which computes `stakes` once for the term and the key, never by the key. Never the log otherwise, never another person EXCEPT through the aim rule of an open stage (B3.2:
    `salience` -> `open_stages` -> `aim_state` reads who holds the rung; dormant while `goal_stages` is empty), never how
    important an event is (intent:
    `07_DYNAMICS.md` §7).
    [ASSUMPTION; medium; Jordan to correct -- the five membership tests and the own-act screen.
    The entry's tier 0 put the `need` question first; that arm (measured, `build_realm(0)`, two
    seasons: events 21,735 -> 15,738, `news.told` 14 -> 7; first-season chained told claims 0 at
    every seed 0..39; corpus executed verbs 21 -> 12) starved news, so the standing question ranks
    after the salient claims. Without the own-act screen a person answered the echo of his own act
    on his ambition's subject -- chiefly its refusal (`release.refused`, `migrate.refused`,
    `travel.blocked`) -- and acted on that subject again: 80% of first claim questions were his own
    act's echo (34% before IN-57), and the corpus's R3 propagation fell 46 -> 43 of 46 NPC cases and
    97 -> 91 of 97 ARC cases; the screen restored 46/46 and 97/97 at IN-57; with CR-10's arm D2 the corpus reads 38 / 43 / 39 of 46 at seeds 0-2 (R3 ARC 87 -> 86 at seed 2). With the screen the corpus
    still shows combat high (felled 82, wounded 116 against base 47/66), through `accept` forming
    with no challenge behind it (HANDOFF_IN's accept residue): the screen did not restore that.
    Revert: the screen off (B), the
    entry's tier 0 literal (`need` in tier 0), or before IN-57 the `(source, id)` key.]
    [CR-10, A1-05's arm D2 (answered): the screen's scope is tiers 0, 2 and 4; tier 1 (his own
    tenure's object or his seat's purview) is spared. [ASSUMPTION; medium; Jordan to correct: tier 2
    own-act claims stay screened, since A1-05 names tier 0 as demoted and tier 1 as spared and no
    more. Revert: the screen first again, before the tier-0 test (every tier screened).]]"""
    if ambs is None:
        ambs = ambitions(w, p)
    if refs_of is None:
        refs_of = {pid: set(goal_referents(w, p, w.propositions[pid])) - {None} for pid in ambs}
    aims = set().union(*refs_of.values())
    mine = own_purview(w, p)
    held_by_id = {c.id: c for c in p.ledger}

    def unmet_need(held) -> float:
        """The size of an unmet need `held` records -- the value of a claim whose predicate's stem is
        `SHORTFALL_PREDICATE` (the amount short, MATTER's write) -- else `0.0`: no claim, another
        predicate, or a value that is no positive number (the reading `options._from_shortfall_claim`
        gives its `amount`)."""
        if held is None or str(held.predicate).partition(":")[0] != SHORTFALL_PREDICATE:
            return 0.0
        v = held.value
        return float(v) if isinstance(v, (int, float)) and not isinstance(v, bool) and v > 0 else 0.0

    @functools.cache
    def axis_w() -> dict:
        return projected_axes(p, w.fixtures.get("scar_weight_shift"), hold=w.fixtures.get("scar_hold"), mass=w.fixtures.get("scar_primary_mass"))

    @functools.cache
    def seen_of() -> tuple:
        return _seen_index(p.ledger)

    @functools.cache
    def benches() -> tuple:
        """The offices `p` holds live that grant `determine` (his bench seats), for the docket tier below."""
        return () if in_custody(p.tenures) else bench_seats(w, p)

    def judges_over(matter: str) -> bool:
        place = place_of(w, matter)
        return any(sits_over(w, seat, place, matter) for seat in benches())

    @functools.cache
    def summoned() -> dict:
        """`{claim id: matters}`: for each fired sitting whose bench `p` sits on (`sittings_before`), the claim by which he heard it fire and
        the matters before it (B25.26, tier 0's summons)."""
        return {c.id: frozenset(ms) for _did, c, ms in (sittings_before(w, p) if sittings is None else sittings)}

    @functools.cache
    def salience(pid: str) -> float:
        """How far the ambition `pid` points where `p` does, `[-1, +1]` (v9 IN-69): an org goal against
        `expected(org) + goal.pursuits`, a faction's creed against `expected(faction)`, `p`'s own want
        (any other ambition) `0.0` -- indifference, the cosine's midpoint. `pursuit_cosine_axes` is `None` for an
        organization expecting nothing (no template, no goal) and for a `p` with no pursuits: `0.0`."""
        goal = _goals.goal(pid, w.fixtures)
        if goal is not None:
            target = _goals.expected(goal.org_kind, goal.org, w.fixtures)
            for name, wt in goal.pursuits.items():
                target[name] = target.get(name, 0.0) + float(wt)
            # CL-THRUST B3.2 (R2): the stages he has not passed weigh in as the goal's own pursuits do, each
            # distinct stage once (two referents at one stage are one stage). [ASSUMPTION; medium; Jordan to
            # correct; revert: drop this loop.] No ladder, no stage: the target is the goal's alone.
            for stage in {s.id: s for s in open_stages(w, p, pid).values()}.values():
                for name, wt in stage.pursuits.items():
                    target[name] = target.get(name, 0.0) + float(wt)
        elif pid in FACTION_BY_PROP:
            target = _goals.expected("faction", FACTION_BY_PROP[pid], w.fixtures)
        else:
            return 0.0
        cosine = pursuit_cosine_axes(axis_w(), to_axes(target))
        return 0.0 if cosine is None else cosine

    gain = float(w.fixtures.get("flow_salience_gain")) if stakes else 0.0
    at_stake = frozenset(stakes)

    def bump(about) -> float:
        """B11F2.08 (CR-101): the gain, for a question one of whose referents is at stake for `p`, else `0.0`; subtracted from the SECOND slot of tiers 0, 2 and 3, never the first."""
        return gain if gain and any(r in at_stake for r in about) else 0.0

    def key(q: Question) -> tuple:
        tie = (_SOURCE_ORDER[q.source], q.id)
        # v17 PROMPTS/2: A QUESTION PUT TO HIM COMES JUST BELOW A SITTING HE MUST JUDGE (the summons' `-inf`) and above every ambition (salience is in [-1, +1]).
        if q.source == ASKED_SOURCE:
            return (0, -2.0) + tie
        # Salience orders WITHIN tiers 0, 2 and 3, descending (second slot is ascending); across tiers the
        # first slot decides, so no salience lifts a question over another tier's.
        if q.source == "need":
            return (3, (-salience(q.about) if q.about in refs_of else 0.0) - bump(q.asked_about())) + tie
        # v12 B25.03: the tiers read what the question is ABOUT (`Question.asked_about`: its plain referents and the `Matter`s a
        # docket or sitting question carries in place of them), not which rows form on it. REVERT: `q.referents` again.
        about = q.asked_about()
        # v12 B25.26: A SUMMONS HEADS TIER 0 -- about a matter before a sitting whose bench he sits on, cited by the claim he heard it fire by
        # (`summoned`, off `sittings_before`); no echo screen, the firing being CALENDAR's and the summons the room's. REVERT: drop these two lines.
        if not summoned().get(q.about, frozenset()).isdisjoint(about):
            return (0, -math.inf) + tie
        held = held_by_id.get(q.about)
        own = held is not None and held.doer == p.id
        # CR-10, arm D2 (A1-05): the own-act screen demotes a tier-0 echo and tiers 2 and 4 as ever, and
        # SPARES a tier-1 one -- a claim recording his own act on his own tenure's object or inside his
        # seat's purview is answered as tier 1.
        if any(r in aims for r in about):
            if own:
                return (4, 0.0) + tie
            return (0, -max(salience(pid) for pid, refs in refs_of.items()
                            if any(r in refs for r in about)) - bump(about)) + tie
        # S-R04.c3.01 [ASSUMPTION; medium; Jordan to correct; revert: drop this branch and `benches`/`judges_over` above]: A DOCKETED MATTER HEADS TIER 1 FOR THE JUDGE WHOSE BENCH SITS OVER IT -- the
        # question about a docketing claim (`DOCKETING_KINDS`) whose docketed matter (`docketed_by`, never the claim's own subjects) is a person other than himself that a seat of his granting
        # `determine` sits over (`sits_over`); AFTER the aims test, so an ambition's tier 0 stands. `question_aggregation_rule` is `first`, so a docket question below tier 1 reaches nobody
        # and `determine` forms on no matter. It ranks before an unmet need in tier 1: a matter before his bench is answered ahead of his stewardship.
        if held is not None and not own and held.predicate in DOCKETING_KINDS and any(m in about and m in w.persons and m != p.id and judges_over(m) for m in docketed_by(w, held)):
            return (1, -math.inf) + tie
        if any(r in mine for r in about):
            return (1, -unmet_need(held)) + tie
        if own or held is None:
            return (4, 0.0) + tie
        # IN-72: a paired claim (death, wound) scores `|lean · bond|` for the doer its `seen.who`
        # pairing names, `person_q.paired_deed_term` -- the scorer `deeds_judged` sums; unpaired: 0.
        v = deed_valence(axis_w(), held) or paired_deed_term(p, axis_w(), held, seen_of)[1]
        return ((2, -abs(v) - bump(about)) if v else (4, 0.0)) + tie
    return key


def landing_floor(w: World, since: Optional[tuple] = None) -> tuple:
    """THE `(tick, day)` A CLAIM MUST HAVE LANDED AT OR AFTER TO BE NEW: `since` (the person's last
    deliberation, `U2`), else `(w.tick - 1, 0)` -- last season's WITNESS. `questions_for` reads it as
    Q2's boundary and `loop/matter.py::_standing_crossings` as the cut between the past claims and all
    of them (v9 SC-02 `22b` step 23), so the two agree on what *new* means."""
    return since if since is not None else (w.tick - 1, 0)


def standing_crossing_id(w: World, pid: str) -> str:
    """The id of `pid`'s standing crossing at this tick -- one per person per MATTER barrier, minted by
    `loop/matter.py::_standing_crossings` and looked up by `questions_for` through the log's id set."""
    return H(w.world_seed, w.tick, pid, "crossing:standing")


def standing_crossed(w: World, p: Person, since: Optional[tuple] = None) -> Optional[Question]:
    """v9 SC-02 `22b` STEP 23: THE QUESTION A STANDING CROSSING RAISES, ABOUT THE PEOPLE WHOSE CLAIMS MADE IT.

    `p`'s crossing this season (MATTER's record, `standing_crossing_id`), when it is new to him -- it
    precedes lap 0, so it is new unless he has deliberated this season (`landing_floor`). Its
    REFERENTS are every person on the `chain` of a told claim among the crossing's causes (the claims
    whose `claim.deposited` it cites), origin first, `p` himself excepted: the people who TOLD, by
    the claim (`Claim.chain`, `T3b`), including an origin who never spoke to `p` -- *"who may have said
    nothing"*. Its `about` is the crossing, which `occasioned_by` returns, so an act formed from it
    cites the crossing. A `claim_landed` question (`11a`'s fold: no third source), as the bench
    question is (`sittings_before`, below). `None` when there is no crossing or no teller.

    ⚠ IT READS AND WRITES NOTHING ELSE: `p`'s own ledger, the log's id set, and the one record."""
    xid = standing_crossing_id(w, p.id)
    if not w.log.has_id(xid) or not landing_floor(w, since) < (w.tick, 0):
        return None
    ev = event_by_id(w, xid)
    causes = set(ev.causes) if ev is not None else set()
    tellers: list = []
    for c in p.ledger:
        if c.chain and w.last_emission_of("claim.deposited", c.id) in causes:
            tellers.extend(t for t in c.chain if t != p.id and t not in tellers)
    return Question(f"q:claim:{xid}", "claim_landed", tuple(tellers), xid) if tellers else None


def contradicted_tellers(w: World, p: Person, since: Optional[tuple] = None) -> list:
    """v12 B11.78 (`08_FI_03` §4; `proposals/v12_B11_a_conclusion_acted_on.md` §3; [ASSUMPTION; medium; Jordan to correct; revert: drop the call in `questions_for`]): A CAUGHT
    LIAR IS A QUESTION -- `standing_crossed`'s sibling, about the people whose word a look has contradicted.

    For each firsthand CELL claim `c` that landed in `p`'s own ledger since he last deliberated (`landing_floor`, the boundary `questions_for`'s Q2 and `standing_crossed` read), the
    tellers of a claim of his on the same cell that `c` disagrees with (`person_q.contradicts`, `record`'s own pairing step) and whose `record(p, teller)` is BELOW NEUTRAL (the
    hearer's reading of the liar, `record`'s owner) are the referents of ONE `claim_landed` question whose `about` is `c`: `tell`, `petition`, `challenge`, `forgive` then form on
    the liar by the ordinary rows. No new deposit, source or Event kind, and nothing is stored: the price of a lie is the hearer's own grading of the teller (CR-83, design §3).
    The id is its own (`q:liar:<claim>`), so the claim's own Q2 question beside it is neither replaced nor doubled. AND, from the other side
    (v17 NEWS/5), each cell newly TOLD him that his own sighting of this season contradicts raises one about its teller (`q:liar:<the told claim>`). `[]` for a person to whom neither has
    landed, and at `record_gain` 0, where a contradicted teller reads neutral. ⚠ IT READS `p`'S OWN LEDGER AND WRITES NOTHING."""
    floor = landing_floor(w, since)
    fresh = [c for c in p.ledger if c.firsthand and is_cell(c) and (c.when, c.lap) >= floor]
    heard = [t for t in p.ledger if t.teller is not None and t.teller != p.id and is_cell(t) and (t.when, t.lap) >= floor]
    if not fresh and not heard:
        return []
    tick, below = w.tick, {}                  # `below`: teller -> is his record under neutral (read once per teller)

    def caught(teller) -> bool:
        if teller not in below:
            below[teller] = record_of(p, teller, w.fixtures, tick) < 1.0
        return below[teller]
    out, asked = [], set()
    cells = {(c.subject, c.predicate) for c in fresh}
    told = [t for t in p.ledger if t.teller is not None and t.teller != p.id and (t.subject, t.predicate) in cells]
    for c in fresh:
        tellers: list = []
        for t in told:
            if (t.subject, t.predicate) == (c.subject, c.predicate) and contradicts(t, c) and caught(t.teller):
                asked.add(t.id)
                if t.teller not in tellers:
                    tellers.append(t.teller)
        if tellers:
            out.append(Question(f"q:liar:{c.id}", "claim_landed", tuple(tellers), c.id))
    # v17 NEWS/5: A LIE MET BY WHAT HE ALREADY SAW -- each newly told cell against his belief among his own firsthand claims of it observed no earlier than the season he
    # heard it (a sighting of an earlier season may be stale, and an honest teller is not caught over it). A claim stores no time of observation, so neither a teller's own stale figure nor a
    # change since the hearer looked, this season, is told apart from a lie.
    raised = set()      # one question to a teller and a cell, however many ways he told it
    for t in heard:
        if t.id in asked or (t.teller, t.subject, t.predicate) in raised:
            continue
        mine = [c for c in p.ledger if c.firsthand and (c.subject, c.predicate) == (t.subject, t.predicate) and c.when >= t.when]
        if mine and contradicts(t, LedgerReader(mine, tick=tick).belief_among()) and caught(t.teller):
            raised.add((t.teller, t.subject, t.predicate))
            out.append(Question(f"q:liar:{t.id}", "claim_landed", (t.teller,), t.id))
    return out


def asked_questions(w: World, p: Person) -> tuple:
    """v12 B25.14 (`14_VERBS_SOCIAL2_C_case_question_confession` §3; CP-T06-05 [ASSUMPTION; medium; Jordan to correct; revert: drop the call in `questions_for`]):
    A PERSON ASKED A QUESTION ATTENDS TO IT. For each `interview.asked` claim (`ASKED_KIND`) his own ledger holds OF HIMSELF, deposited this tick or the last
    (a question put on day 88 is otherwise never heard), firsthand and not of his own act, and NOT YET ANSWERED (v17 PROMPTS/2: no claim of his own doing
    that he told or lied about the topic, `news.told`/`news.untold`, since [ASSUMPTION; medium; Jordan to correct; revert: the `answered` skip and `w.tick - 1`]), one Question `q:asked:<claim id>` of source `asked`, about the claim, whose plain referent is the TOPIC the interview carried (`TOPIC_OPERAND`,
    fixed at the asker's CHOOSE by `decision/options.py::_derive_operand`; else himself) and which carries the man who asked as `Asker` -- the act's actor -- so
    a row that answers a question (`tell`, `lie`: `rosters.yaml: occasion_answers`) fans to the asker alone (`decision/options.py::operand_bags`): he answers him by his own `tell` or `lie`, each its own draw,
    or keeps silent. The claim is the generic event-kind deposit (`(him, interview.asked, True)`, `loop/witness.py`, not edited), which names neither; the act it
    reports names both, and is read as `standing_crossed` reads a crossing's causes: the claim's `claim.deposited` Event, the witnessed Event among its causes, the
    act among that one's (`causing_act`). What he reads is what was put to his face -- who asked and about what -- never the asker's ledger.
    RETURNS `(questions, superseded)`: `superseded` is the ids of every claim THE ASKING ACT'S EVENTS deposited in him (the `interview.asked` claim itself, the
    `seen` of the rung he was asked at, an observation read, the `interview.pressed` or `interview.disclosed` beside it), which
    `questions_for` raises no `claim_landed` question on -- THE ACT THAT ASKED HIM RAISES ONE QUESTION IN HIM, THE ASKED ONE. Without it the `seen` of his own home rung, a tier-1 question (`attention_key`: his own tenure's object) the asking itself deposits,
    outranks the asked question at every deliberation and he never answers (measured at the build: the CP-T06-05 world, 0 of 40 draws; S2C §3's own words, *a
    person asked a question attends to it*). A bystander's questions are untouched. [ASSUMPTION; medium; Jordan to correct; revert: `superseded` empty -- the
    asked question then stands beside the claim questions.] `([], frozenset())` for a person who holds no open question (none asked this tick or the last, or all answered).
    ⚠ READS HIS OWN LEDGER AND THE LOG, AND WRITES NOTHING."""
    out: list = []
    acts: set = set()
    asked = [c for c in p.ledger if c.predicate == ASKED_KIND and c.subject == p.id and c.when >= w.tick - 1 and not c.chain and c.doer != p.id]
    if not asked:
        return out, frozenset()
    beside = set(telling_hearers(p.ledger, p.id, w.fixtures)) - _believed_gone(p.ledger)
    for c in asked:
        dep = w.last_emission_of("claim.deposited", c.id)
        dep_ev = event_by_id(w, dep) if dep is not None else None
        heard = next((e for e in (event_by_id(w, k) for k in dep_ev.causes) if e is not None), None) if dep_ev is not None else None
        act = causing_act(w, heard) if heard is not None else None
        if act is None or act.actor == p.id:
            continue
        if act.actor not in beside or heard_dead(p.ledger, act.actor, (c.when, c.lap)):     # he has gone on, or found his asker gone, or heard he is dead: an answer is given to a man's face, so the question would only hold his attention
            continue
        pay = act.payload if isinstance(act.payload, dict) else {}
        on = pay.get(TOPIC_OPERAND) or p.id
        # an answer is a telling he landed after he next chose (`next_opening`, v17 M.C): one of the same stretch was chosen before he heard the question. And a man who holds no claim on the
        # topic cannot answer (`tell`'s and `lie`'s cell), so no question is raised that would only hold his attention.
        if not any(a.subject == on for a in p.ledger) or any(a.doer == p.id and a.subject == on and a.predicate in ("news.told", "news.untold") and (a.when, a.lap) >= next_opening(w.fixtures, (c.when, c.lap)) for a in p.ledger):
            continue
        out.append(Question(f"q:asked:{c.id}", ASKED_SOURCE, (on,), c.id, classes=((act.actor, ASKER_CLASS),)))
        acts.add(act.id)
    if not out:
        return out, frozenset()
    heard_ids = {e.id for e in w.log if not acts.isdisjoint(e.causes)}
    mine = {c.id for c in p.ledger}
    superseded = frozenset(ch.subject for e in w.log if e.kind == "claim.deposited" and not heard_ids.isdisjoint(e.causes)
                           for ch in e.changes if ch.subject in mine)
    return out, superseded | {q.about for q in out}


def questions_for(w: World, p: Person, since: Optional[tuple] = None, flows: Optional[Flows] = None) -> list[Question]:
    """§F1's `q` producer -- TWO sources, resolver-side, at the DELIBERATE barrier, plus the
    STANDING OCCASIONS stamped onto the first question as classed referents (`_stamped`, below the
    sort): the vacant seats the person may fill (`vacancies`, IN-53), the seats he has been told of
    (`seats_named`, v9 IN-10 (a)), the writs addressed to him (`writs_addressed`, v9 IN-09, B21.22; widened at v10 REM-25 by
    the Records he holds that a row asking him to hold them answers, `records_held_for_holding_rows`:
    the same `Record` term, not another occasion), the places he has
    been told of and could settle in (`places_named`, v9 IN-45 `migrate`) and the larders his seat
    may requisition (`larders_in_purview`, v9 IN-49 `requisition`); and, since v10 IN-45 (ii), appended last, the
    Sites a works he holds names (`works_sites`, `work`'s channel). They are not
    sources: no id or source changes; a person with one of them and no question gets one `need`
    question carrying them. Stamped after those, and no occasion: that first question's own plain referents
    of a class a row declares and `rosters.yaml: occasion_only_classes` does not hold back
    (`own_referents_of_class`, v10 REM-21). And, since v9 SC-01's fired-slot step, one
    `claim_landed` question per fired sitting whose docket holds a matter and whose bench he sits on (`sittings_before`; the loop
    after Q4 says why it is no third source). And, since v10 CP-T05-04, one `claim_landed` question on
    the docketed matters whose docketing Event (`case.opened`, `petition.carried`) his own ledger holds a
    claim of (`docket_question`, the sitting question's sibling). And, since v9 SC-02 `22b` step 23, one
    `claim_landed` question on his own standing crossing this season, about the people who told
    (`standing_crossed`).

    ⚠ THIS IS THE PRODUCER OF `q` (`H-04`, §61's `NoProducer`): `assemble(person, question)` needs one,
    and DELIBERATE's declared entry point is this function, so `opening_set` has a set to compute FROM.

    ⚠ TWO SOURCES (r2 `01_ATTENTION_AND_REACH.md` §A.2, `05_LEDGER_AND_BUILD.md` §A.4.1 item 2).
    `date_due` and `band_crossed` fold into `claim_landed`, because `04 §B.13` `ID-13` treats a declared
    source that reaches no code as the defect. A fired date and a band crossing are each already an
    Event that WITNESS already deposits as a claim, so the fold is entirely in what admits that claim
    as a question, not in what produces it. `date_due`'s half needs CALENDAR to emit `date.fired`
    (`loop/calendar.py`'s write carries `emits="date.fired"`) AND that emission to reach WITNESS:
    `calendar()` returns its own Events and `season()` hands them to `witness()` in lap 0 beside
    MATTER's, so a fired date deposits a claim. `band_crossed`'s half needs nothing further, because `_crossings`
    (`loop/matter.py`) already emits a witnessable Event whose claim's subject is the site
    (`epistemic.claim_subjects`'s anchor fallback) -- `reach`/`place_of`, below, are what let a claim
    about a place reach someone who was never at that place: a seat's own purview, the ladder above
    their home.

    Q4 `need` (PLAN `W5`, #353 `:509`, `:605`, `:1297`) survives untouched: a live `commit` to an
    OUGHT Proposition generates a standing question every season, and without it "an NPC with a
    standing ambition and a quiet season forms no candidates at all", which is most of the NPC
    corpus. The order the person answers them in is `attention_key`'s (v9 IN-57); `rosters.yaml`'s
    `question_sources` order is its tiebreak within a tier.

    Resolver-side by construction: it takes a `World`. §F1 says both are "already produced by the
    loop" -- no new step, no new carrier, no clock -- and that is what this reads.

    ⚠ `since` IS `U2`'s ONE ADDITION AND IT GENERALISES Q2 EXACTLY. §F1 Q2 is *a claim LANDING in
    the holder's ledger*, and while a season was ONE PASS "landing" could be read off `when` alone:
    the previous season's WITNESS stamped `when = tick - 1` and DELIBERATE read it at `tick`. Once
    a season is several laps, a claim can land in lap 1 and be new to a person deliberating in
    lap 2 of the SAME tick, which `when` cannot express. `since` is the driver-owned
    `(tick, day)` of that person's LAST deliberation, and `Claim.lap`, which holds the day, is the field that makes
    the pair comparable.
    ⚠ THE DEFAULT IS THE SINGLE-PASS READING. `since=None` means `(w.tick - 1, 0)`; every claim carries
    `when <= tick - 1` at DELIBERATE, because WITNESS stamps `when = t` and the tick advances after it
    -- so `(c.when, c.lap) >= (tick - 1, 0)` selects exactly the claims `c.when == w.tick - 1` selects.
    The one-lap arm of `H-124`'s sweep is the executed control for that claim.

    `flows` (v12 B11F2.07, CR-100) is the world reading (`flows_in(w)`) the driver passes once per barrier while `Fixtures stamp_flow_within` is on; with it, the `flow_stake` term
    also carries `flow_stakes_within(w, p, flows)`. `None`, the default and the shipped call, leaves every question byte-identical."""
    TRACE.query("questions_for", "resolver")
    out: list[Question] = []

    # Q2 -- a claim landing in p's own ledger, ADMITTED THROUGH `reach` (`01` §A.4-§A.5): the
    # claim's own subject is something REACH covers (today's test, generalised -- `me`/`mine`
    # subsume `c.subject == p.id or c.subject in mine`), OR the claim's subject is AT a place
    # REACH covers. `since_tick` is the season boundary: "landing" is new.
    # ⚠ THE PREVIOUS SEASON'S WITNESS, NOT THIS ONE'S. §F1 Q2 is "a claim LANDING in the
    # holder's ledger AT WITNESS", and WITNESS runs at the END of a season: the deposit is
    # stamped `when = t` and DELIBERATE reads it at `t + 1`. Testing `c.when == w.tick` would
    # therefore match nothing, ever.
    # `U2`: the boundary is *since this person last deliberated*, which is the season boundary
    # when nothing else is supplied. See the docstring for why the two readings coincide at R = 1.
    #
    # ⚠ THE PLACE CLAUSE IS A FILTER, NOT A FAN (`01` §A.4.4, LB-2b): `reach(w, p)` is read-only
    # over `p`'s own tenures and the world's tenure/office/rung stores, `observers_for` is untouched
    # and unaware `reach` exists, and this loop still reads only `p.ledger`. Widening `R` changes
    # which of THIS PERSON'S ALREADY-LANDED claims become a question; it cannot put a claim in a
    # ledger it was never witnessed into. `place_of` may return `None` (a Proposition-subject claim
    # has no place), and `None in R` must be impossible -- the walrus binds it once so the `is not
    # None` guard is written rather than relied on by accident (`01` §A.5.2, `AR-6`).
    #
    # ⚠ CLAUSE 3 (`named(c)`, the id set inside a `content:`-predicate claim) is position `15c`
    # (r2 `01` §A.5.3/§A.5.4, `02` §A.9.1): a `content:<kind>` claim carries the Record's real
    # `subject_matter` (`loop/witness.py`'s content deposit).
    # ⚠ NOT A FOURTH SOURCE (§A.5.4). One `Question` shape, one `source` string ("claim_landed",
    # unchanged), one `occasioned_by` route. Clause 3 only ADMITS the claim into `out`; it does not
    # change what the Question is ABOUT: that is `(c.subject,)`, widened only by v9 IN-70's
    # `opinion_referents` (below), when the holder's opinion of the doer's faction is under 0.
    # `requires_operands` is untouched by this clause for exactly that reason.
    # ⚠ v12 B11.08 (`16_PESSIMIST_FI_C` edit 4, C-20): A PERSON SUBJECT IS ADMITTED ON WHAT THE ASKER HOLDS OF HIM, NEVER ON WHERE THE WORLD
    # PUTS HIM OR WHETHER IT STILL HOLDS HIM. Clause 1 (`reach`) keeps the Rungs and what he holds -- a man knows his own chain of seats and
    # lands (`08_FI_01`'s R-03) -- and clause 2 (`place_of`) the Sites, Records and Dates; for a person, clauses 1 and 2 are replaced by
    # the person-side test: the claim has landed since `floor` (the loop's own test below, so a landed claim about him passes it whether or not he
    # is among `present_persons`, those he has SEEN since he last moved -- `08_FI_02` edit 5's reader, which this loop therefore never asks) and his
    # newest `exists:Person` claim on him, if any, is not 0 (`gone`). The fold's `with` and `kind` conjuncts refuse what is no longer possible and the refusal's
    # `exists` observation teaches him. A person subject is a Person the world holds, or an id it no longer holds that he knows for a person
    # (a death with no Event is the case): `_is_person_subject`.
    R = reach(w, p)
    floor = landing_floor(w, since)
    gone = _believed_gone(p.ledger)
    known = frozenset(known_persons(p.ledger, p.id))
    # v12 B25.14 (S2C §3): THE QUESTIONS HE WAS ASKED AND HAS NOT ANSWERED (`asked_questions`). The claim that raised each raises no `claim_landed` question beside it: one
    # claim, one question, and the asked one is about the topic, not about himself. REVERT: drop `asked`, the skip below and the `extend` after Q2.
    asked, asked_ids = asked_questions(w, p)
    opinions: dict = {}                    # `opinion_referents`' per-call memo of `opinion_of` by faction
    wound_doers: list = []                 # B21b.12 (b): the doers of the wounds that turned him toward a faction (`grievance_creeds`)
    for c in p.ledger:
        if (c.when, c.lap) < floor:
            continue
        # B11.83: WHAT A REFUSED `with` TAUGHT HIM -- THAT A MAN WAS NOT WHERE HE STOOD (`rosters.yaml: absence_claim`) -- IS NOT NEWS TO DELIBERATE ABOUT HIM: a
        # question on the absent man is one he forms the same refused act on (`test_t4_a_with_read_is_observed_and_never_deposited...`'s own ground for the `with` read).
        if c.predicate == ABSENT_PREDICATE or c.id in asked_ids:
            continue
        if _is_person_subject(w, c.subject, known):
            admitted = c.subject not in gone or any(x in R for x in named(c))
        else:
            admitted = (c.subject in R                                       # clause 1 -- the thing itself
                        or ((pl := place_of(w, c.subject)) is not None and pl in R)   # clause 2 -- where it is
                        or any(x in R for x in named(c)))                # clause 3 -- whom the CONTENT names
        if admitted:
            # v9 IN-70: a paired deed's question also turns `p` toward the doer's faction where his
            # opinion of it is below indifference (`opinion_referents`); the subject stays first, and
            # admission (the three clauses above) is untouched. REVERT: `(c.subject,)` alone.
            drawn = opinion_referents(w, p, c, opinions)
            extra = tuple(x for x in drawn if x != c.subject)
            # B21b.12 (CP-T09-02 (b)): the wound's doer (`drawn[0]`, `opinion_referents`' first) is collected for the splice below.
            if drawn and c.predicate == WOUND_KIND:
                wound_doers.append(drawn[0])
            # B21b.08 (CP-T09-01's leave body): AND A QUESTION ABOUT A PERSON HE REGARDS ON HIS OWN FACTION'S BEHALF carries that faction where his opinion of it is
            # below indifference, so `release` forms on his own `commit`. After the subject and the opinion referents; never twice. REVERT: drop these two lines.
            leave = tuple(x for x in leave_referents(w, p, (c.subject,) + extra, opinions) if x != c.subject and x not in extra)
            # B21b.10 (CP-T09-05, AM-F-14): AND, AFTER THOSE, THE LAND HE HOLDS where the question is about a man sworn to one of his seats (`sworn_holdings`), as
            # plain referents, so `give` forms on them; never twice. REVERT: drop the `land` line and `+ land`.
            land = tuple(x for x in sworn_holdings(w, p, (c.subject,) + extra + leave, opinions) if x != c.subject and x not in extra and x not in leave)
            out.append(Question(f"q:claim:{c.id}", "claim_landed", (c.subject,) + extra + leave + land, c.id))

    # v9 SC-02 `22b` STEP 23: A STANDING CROSSING IS A QUESTION ABOUT THE PEOPLE WHO TOLD (`standing_crossed`,
    # above). It is the person-keyed crossing, which no witness carries. Still `claim_landed`, no source added: the claims that
    # landed are what crossed. REVERT: drop these two lines; MATTER's record then raises nothing.
    if (sq := standing_crossed(w, p, since)) is not None:
        out.append(sq)
    # v12 B11.78 (`08_FI_03` §4): ITS SIBLING -- A TELLER WHOSE WORD A FRESH FIRSTHAND CELL CONTRADICTS, AND WHOSE RECORD WITH HIM IS UNDER NEUTRAL, IS A QUESTION ABOUT HIM
    # (`contradicted_tellers`). Still `claim_landed`; no source added. REVERT: drop these two lines.
    out.extend(contradicted_tellers(w, p, since))
    # v12 B25.14 (S2C §3): AND THE QUESTIONS PUT TO HIM, source `asked` (`asked_questions`, read above), each stamped `asked` on its topic (v17 PROMPTS/2). `attention_key` puts
    # them just below a summons. REVERT: drop this line.
    out.extend(_stamped(q, (), w, named=tuple((r, "asked") for r in q.referents)) for q in asked)

    # Q4 -- `need`. A live `commit` Tenure whose object is an OUGHT Proposition is a STANDING
    # question: it recurs every season until the commitment ends, which is what makes an NPC with
    # an ambition act in a quiet season.
    # `17`: the live-`commit`-to-an-OUGHT rule is `ambitions`' alone (above; R-06's READ), so this
    # asks it rather than restating it; one Question per ambition, in edge order.
    ambs = ambitions(w, p)
    # v9 IN-67: what the ambition is ABOUT is `goal_referents`' (a goal's, else the subject);
    # an ambition about nobody forms no question.
    refs_of: dict = {}                     # handed to `attention_key`, which reads the same referents
    standing: list = []                    # the ambitions that raised a question: B21.54 stamps these as `Proposition`
    for pid in ambs:
        refs = goal_referents(w, p, w.propositions[pid])
        refs_of[pid] = set(refs) - {None}
        # CP-T02-03: a MET aim (a rung goal whose rung its org already governs) has no work to ask for. Its
        # referents stay in `refs_of`: they still orient `attention_key`; only the standing question is not formed.
        # B10.71 (U5a `CHAR` §3 (a)): nor has a want he BELIEVES met (`believed_met`, his own ledger), where either reads met
        # [ASSUMPTION; medium; Jordan to correct; revert: drop `believed_met` -- the world's aim state alone gates it].
        # And a row opening `mandatory` marks the question of its last stage (`opens_mandatory`; sorted first below).
        if refs and aim_state(w, p, w.propositions[pid]) != "met" and not believed_met(w, p, pid):
            out.append(Question(f"q:need:{pid}", "need", refs, pid, mandatory=opens_mandatory(w, p, pid)))
            standing.append(pid)

    # v9 SC-01 FIRED-SLOT STEP (H-163 limit 2, #453 pass-1 step 4): A JUDGE IS ASKED ABOUT THE
    # MATTERS BEFORE A SITTING HE SITS ON. One question per fired sitting (`sittings_before`: a docket
    # slot its Date formed holds a matter, he is on the bench at its venue, and he holds the
    # `date.fired` claim), whose REFERENTS ARE THE DOCKETED MATTERS and whose `about` is that claim --
    # so `determine`'s `subject` binds the party by the unchanged referent rule
    # (`decision/options.py::_derive_operand`, which is person-side and World-free and so cannot read
    # a docket itself), and an act formed from it cites the firing (`occasioned_by`'s `claim_landed`
    # route: the deposit's cause is CALENDAR's Event). NOT A THIRD SOURCE: `11a` folded `date_due`
    # into `claim_landed` (`rosters.yaml: question_sources`), and this is that fold's sitting half.
    # STANDING, not "new since he last deliberated": the matter waits on the docket until a
    # determination clears it (`docketed`), as an ambition waits (Q4), so a slot filled after the
    # firing's claim landed is still asked. Several matters ride one question (`H-94`'s single
    # referent widened for this source only; `H-54`'s `first` rule delivers it only when it sorts
    # first, `attention_key` deciding -- and since v12 B25.26 it does: a summons heads tier 0 for the
    # bench `sittings_before` names, read once here and handed to `attention_key`). REVERT: drop this loop -- no question names a docketed
    # matter, and a determination needs a referent coincidence again (H-163 limit 2).
    # THE ID NAMES THE MATTERS: a slot emptied and refilled (even in one RESOLVE) is a new question.
    sittings = sittings_before(w, p)
    suits = {did: (c, matters) for did, c, matters in suits_before(w, p)}       # v19 COURT: whoever brought a case before a court, or answers it, is asked on its stretch to speak
    heads = [*sittings, *((did, c, matters) for did, (c, matters) in suits.items() if did not in {d for d, _c, _m in sittings})]
    for did, c, matters in heads:
        # B25.03 (S2A edits 1, 3): the matters ride as `Matter`, so `referents` is `()`; REVERT: plain referents again.
        out.append(_stamped(Question(f"q:sitting:{did}:{'|'.join(matters)}", "claim_landed", (), c.id,
                                     classes=tuple((m, MATTER_CLASS) for m in matters)), (), w,
                            named=(*((i, "citable") for m in matters for i in citable_to(w, p, m)), *((m, "suit") for m in suits.get(did, (None, ()))[1]))))

    # v10 CP-T05-04 (B10-05, AM-D-05; [ASSUMPTION; medium; Jordan to correct]): THE SITTING QUESTION'S
    # SIBLING -- ONE STANDING QUESTION PER PERSON ABOUT THE DOCKETED MATTERS WHOSE DOCKETING EVENT HIS
    # OWN LEDGER HOLDS A CLAIM OF (`docket_question`), so a matter docketed with no sitting (`open_case`
    # and `carry` append a dateless item, which `sittings_before` never asks about) is a question's plain
    # referents for the people who saw it docketed. Same `claim_landed` source, no source added. THE
    # LIMIT IS THE SITTING QUESTION'S OWN, and is read at the exit, not lifted: `first` delivers it
    # only when it sorts first, `attention_key` deciding (B25.03: its matters ride as `Matter`). REVERT: drop this call -- no question names a matter docketed
    # without a sitting, and `speak`/`determine` reach one by referent coincidence again.
    if (dq := docket_question(w, p)) is not None:
        out.append(dq)

    # B12c.20 (`14_VERBS_MATERIAL_C` §3 (a)(ii); [ASSUMPTION; medium; Jordan to correct; revert: drop these three lines, and the works waits on a referent coincidence]): A MASTER OF AN UNMADE WORKS IS ASKED ABOUT
    # IT -- one standing question per works he holds that is not yet made (`works_unmade`, read once here and below for the plan carried on the head), `claim_landed` about his own content claim on it, or the `need`
    # form where he holds none (the authored works; `works_question`). No source is added; `attention_key` sorts it (a held works is among his own live-tenure objects: tier 1).
    works = works_unmade(w, p)
    out.extend(works_question(w, p, rid) for rid, _plan in works)

    # v9 IN-57: the order is `attention_key`'s tiered read of the person's own state; the
    # `(source, q.id)` key is its final tiebreak (hole_register H-54).
    # B10.71 (A-47): a MANDATORY question sorts ahead of every other, `attention_key` ordering within each side; with none
    # marked the key is `False` throughout and the order is `attention_key`'s alone.
    # v12 B11F2.08 (CR-101): WHAT IS AT STAKE FOR HIM, read once -- his own ledger's flows (`flow_stakes`, while `stamp_flow_stakes` is on) and the flows he lives within (`flow_stakes_within`, when
    # `flows` is passed) -- is the `flow_stake` term below AND the ids `attention_key` orders by (`flow_salience_gain`, shipped 0). `()` leaves both as they stood.
    flow_stake_ids = (flow_stakes(w, p) if w.fixtures.get("stamp_flow_stakes") else ()) + (flow_stakes_within(w, p, flows) if flows is not None else ())
    order = attention_key(w, p, ambs, refs_of, sittings, flow_stake_ids)
    out.sort(key=lambda q: (not q.mandatory, order(q)))
    # IN-53 (H-207, DECISION 2026-10-13 D1): A VACANT SEAT THE PERSON MAY FILL IS A STANDING
    # OCCASION, AND IT RIDES ON WHATEVER QUESTION HE ANSWERS. After the sort, so it displaces
    # nothing: `out[0]` -- the question every aggregation rule delivers (`first` returns it; `all`/
    # `one_per_source` keep its id and source) -- carries the vacancies as CLASSED referents
    # (`_stamped`), which only a row declaring that class forms on (`Question.referents_for`, a
    # partition: its plain `referents` are untouched). A person with vacancies and no question gets
    # one `need` question carrying them (the 'no ambition' case). No source added, no id or source
    # changed (`H-54`); with no vacancy the output is byte-identical.
    # IN-10 (a) (H-203, DECISION 2026-10-13 [ASSUMPTION; medium; Jordan to correct]): AND SO DO THE
    # SEATS HE HAS BEEN TOLD OF (`seats_named`: a deposit about the seat, or a held document whose
    # `terms` names it -- #453 K-25), by IN-53 D1's precedent, after his vacancies and never twice.
    # The class is `Office` either way, so every row declaring it (`confer`, `oblige`) forms on both;
    # whether a seat is held is the fold's question, not the referent's.
    # IN-09 (H-203, DECISION 2026-10-13 [ASSUMPTION; medium; Jordan to correct]): AND SO DO THE WRITS
    # HE HOLDS (`writs_held`), after the seats, as `Record` -- only `comply` declares that class, so
    # no other row's formations move. REVERT: drop the term. B21.22 (A-21, A-22): renamed `writs_addressed`, and
    # widened to the proclaimed writs his own ledger holds the terms of, where the issuing seat commands him, less
    # those he has answered.
    # B11 lane A (14_VERBS_PHYSICAL_A A4, [ASSUMPTION; medium; Jordan to correct]): AND, BESIDE THEM, THE CHALLENGES
    # ADDRESSED TO HIM THAT HE HAS HEARD OF (`challenges_heard`), as `Record` -- `accept` forms on them. REVERT: drop.
    # v10 REM-25 (AM-A-10, [ASSUMPTION; medium; Jordan to correct]): AND THE RECORDS HE HOLDS THAT A
    # ROW ASKING HIM TO HOLD THEM ANSWERS (`records_held_for_holding_rows`), directly after the writs,
    # as `Record` -- the same class, widened: `carry`, `found` and `build` declare it beside `comply`,
    # so a held petition is a Record those rows form on. B12c.19: THE WORKS KIND LEFT THIS TERM FOR `works_unmade`, stamped beside it as `Record` (and, B25.15, `Record.works`, as every Record's two pairs are) with the plan carried on the question
    # (`Question.works`), so `found` and `build` form only on a works that plans their own family. REVERT: drop the term.
    # v9 IN-45 `migrate` (H-168 limit 1, [ASSUMPTION; medium; Jordan to correct]): AND SO DO THE
    # PLACES HE HAS BEEN TOLD OF AND COULD SETTLE IN (`places_named`), as `Rung`. REVERT: drop the term.
    # v11 CR-56 (reasons-to-convene RL1, [ASSUMPTION; medium; Jordan to correct; revert: drop the term]): AND,
    # DIRECTLY AFTER THE PLACES, THE TIERS WHERE A MATTER WAITS THAT HE MAY CONVENE (`matters_awaiting`), as `Rung`
    # -- `convene` forms on them. A tier that is also a place named keeps the place's pair (`_stamped`'s dedup), so
    # where the two coincide the output is byte-identical. After the sort, so it displaces no question.
    # v9 IN-49 `requisition` (H-163 limit 3, [ASSUMPTION; medium; Jordan to correct]): AND SO DO THE
    # LARDERS HIS SEAT MAY REQUISITION (`larders_in_purview`), last, as `Rung`, never twice. The class is
    # `Rung` either way, so every row declaring it forms on both: whether a place
    # has room, or a seat reaches it, is then the fold's (`vacancies`/`seats_named`' Office precedent,
    # H-207; H-163 records what the cross-reading costs). No source is added, so no `question_sources`
    # order moves (IN-57: the occasion rides the question he answers). REVERT: drop the term.
    # v11 CR-25 (CR-11's design; [ASSUMPTION; medium; Jordan to correct; revert: drop the term]): AND, DIRECTLY
    # AFTER THE LARDERS, THE HOLDINGS HE MAY FOUND AN OFFICE OVER (`holdings_to_found`), as `Rung` --
    # `establish` forms on them; "never twice" is `_stamped`'s REM-21 (iv-b) dedup, so a holding that is also
    # a larder in purview or a place named keeps its first pair.
    # v11 CP-T09-04 (d) (B21b.06; [ASSUMPTION; medium; Jordan to correct; revert: drop the term]): AND, BESIDE THEM, THE UNHELD TERRITORIES HIS SEAT MAY TAKE THAT
    # HIS FACTION STANDS IN (`uncontrolled_in_purview`), as `Rung`, never twice. REVERT: drop the term.
    # v10 REM-21 (AM-A-06, [ASSUMPTION; medium; Jordan to correct]): AND, AFTER THOSE, THE QUESTION'S OWN
    # PLAIN REFERENTS OF EVERY CLASS A ROW DECLARES BUT `rosters.yaml: occasion_only_classes`
    # (`own_referents_of_class`) -- no standing occasion, the question he answers read for its own
    # kinds. "Never twice" is `_stamped`'s one dedup (the first pair kept), not a filter per term
    # pair, so a later term composes by being appended. REVERT: drop the term.
    # v10 IN-45 (ii) (B10-06; M5 option (B), [ASSUMPTION; medium; Jordan to correct]): AND THE SITES A WORKS HE HOLDS NAMES (`works_sites`) --
    # the channel from a held works to the fabric `work` raises, which no question a master answers carried. Since B12c.22 they are stamped `Unfinished`, below, beside `fabric_known`. REVERT: drop the term.
    # v12 B12a.66 (`16_PESSIMIST_WR_B` edit 4; [ASSUMPTION; medium; Jordan to correct; revert: drop the term]): AND, BESIDE THEM, THE SITES AT HIS RUNG A
    # CROSSING OR A BREAK HAS JUST BEEN WITNESSED OF (`crossed_sites`), as `Site` (`restore` forms on `Worn`, not on these). A world with no crossing is byte-identical.
    # v11 CR-28 (G-04 (a); CP-T02-05's re-take; [ASSUMPTION; medium; Jordan to correct]): AND, APPENDED, THE
    # PROPOSITIONS HE HAS HEARD OF FROM ANOTHER (`propositions_heard`), as `Proposition` -- `commit` and `argue`
    # form on them; `commit` is declined on a cause he already holds (`rosters.yaml: held_edge_declines`).
    # REVERT: drop the term.
    # B21.54 (14_VERBS_BINDING_D D1, A-21; [ASSUMPTION; medium; Jordan to correct; revert: drop `tuple(standing)` from the splice
    # and `issue`'s `referent_class`]): AND, BESIDE THEM, THE PROPOSITIONS HE IS COMMITTED TO AS AN OUGHT (`ambitions`, the one
    # owner, read once above as `ambs`) THAT STILL RAISE A STANDING QUESTION (`standing`: not a met aim, not a want he believes
    # met -- CP-T02-03's and B10.71's gates, so a met ambition raises no `need` question by this stamp either), as
    # `Proposition` -- what a writ orders is an ambition's terms, so `issue` forms on them. DECLARED WIDENING: `argue`, the other `Proposition`-classed row, forms on them too; `commit` does not
    # (`held_edge_declines`: he already holds a live `commit` on each).
    # CL-THRUST B3.2 (R2; [ASSUMPTION; medium; Jordan to correct; revert: drop the term]): AND, APPENDED LAST, THE
    # REFERENTS OF THE STAGES HE HAS NOT PASSED (`stage_referents`), through the same class test as a question's own
    # referent. `()` while `goal_stages` is `[]`, so with no ladder the output is byte-identical.
    # v11 CP-T03-08: THE WOUNDED HE MAY TEND (`wounded_with`) were APPENDED HERE as `Person`; B12c.06 moves the term to the classed tuple below (`held`), as `Wounded`.
    # v12 B11.78 (`proposals/v12_B11_a_conclusion_acted_on.md` §1; [ASSUMPTION; medium; Jordan to correct; revert: drop the term]): AND, APPENDED AFTER THEM, THE DOERS A
    # CONCLUSION HE HAS UTTERED NAMES (`conclusions_held`), as `Person` -- `petition` (the accusation, addressed to the accused), `capture`, `open_case`, `dispatch` and
    # `tend` form on them. `()` for everyone while no computed act makes a `HOLDS` Proposition (B25's typed `utter`), so the output is byte-identical.
    # v11 CR-78 (`strife-00` §5, the stamp; [ASSUMPTION; medium; Jordan to correct; revert: ship off]): AND, APPENDED
    # LAST, WHAT IS AT STAKE IN THE FLOWS HE HOLDS OPEN (`flow_stakes`: the rungs, persons and offices each open
    # strand names), as the classes `World.class_of` gives them within `FLOW_STAKE_CLASSES` -- no `Flow` class, and
    # no chooser reads a flow's opening kind or last move. Read only when `Fixtures stamp_flow_stakes` is on (it
    # SHIPS ON, H-274; off, the output is byte-identical). "Never twice" is `_stamped`'s dedup.
    # B29.01 (`14_VERBS_PHYSICAL_A` A1 [ASSUMPTION; medium; Jordan to correct; revert: drop `warrants_heard` from the splice]): AND THE
    # PERSONS A WARRANT ADDRESSED TO HIM AND HEARD OF NAMES (`warrants_heard`), as `Person` (a class-wide stamp: `capture`, `dispatch`, `open_case`, `petition` and `tend` form on it too) -- `arrest` forms on them
    # (`decision/options.py::opening_set`, which reads his own ledger for which of the question's `Person`s are those). The occasion, once per
    # season on the head question; the arrest is the officer's draw.
    # B21.66 (`IS-B3-FA-06`; A-21, `04` §C.2 reading (i); [ASSUMPTION; medium; Jordan to correct; revert: drop `inherited_terms` from the splice]):
    # AND, BESIDE THE PROPOSITIONS HE HAS HEARD OF, THE ONES THE WRITS HIS PREDECESSOR ISSUED THROUGH HIS SEAT ORDER
    # (`writs_inherited`; `inherited_terms`), as `Proposition` -- `issue` forms on them, and the `issue` he draws is the confirmation.
    # Appended after `propositions_heard`, so a Proposition both name keeps that term's pair (`_stamped`'s dedup).
    # B21.23 (`06_FA_decree_binds` edit 4; A-24, A-47 [ASSUMPTION; medium; Jordan to correct; revert: `recall_suspicion` `None`,
    # the occasion off]): AND, BESIDE THE VACANCIES, THE PERSONS WHOSE DEFIANCE OF HIS WRITS HAS REACHED THE THRESHOLD AND THE SEATS HE
    # MAY STRIP FROM THEM (`recalls`), as `Person` and `Office`. The occasion only; the recall is `revoke`'s draw.
    # B12b.13 (`09_WR_provided_arcs` edit 1; A-47, A-48, L5; [ASSUMPTION; medium; Jordan to correct; revert: drop `reached` from the splice]): AND, LAST, THE REFERENTS HE HAS FILLED A TALLY OF (`tally_reached`: at least `at` claims of an authored
    # axis's kinds about one referent in his OWN ledger), as the class `World.class_of` gives each -- the rows declaring that class form on
    # them -- AND (until B51.04 deleted the unread mark) THE QUESTION HE ANSWERS WAS MARKED `mandatory`: it is already first on his slate (it is `out[0]`), and the mark said it may
    # not be passed over for another. It opens a scene and DECIDES NOTHING (L5). `()` while `tally_axes` is empty, as shipped, so the output is byte-identical.
    reached = tally_reached(w, p)
    told = ledger_names(p.ledger)
    # B21b.11 (CP-T09-02 (a), AM-F-11's re-base check; [ASSUMPTION; medium; Jordan to correct; revert: drop `war_targets` from the splice]): AND, BESIDE `joinable`,
    # THE RIVAL CREEDS THE HEAD OF A FACTION READS BELOW INDIFFERENCE (`war_targets`), as `Proposition` -- `declare` forms on them (and `commit` and `argue`, the declared widening).
    heard_props = propositions_heard(w, p)
    founding = holdings_to_found(w, p)
    # v14 B48.01: THE SPLICE AS NAMED TERMS, in the order it stood (`OCCASION_TERMS`): `added` is their ids concatenated, so it, and `classes`, are unchanged;
    # the pairs `(name, ids)` are what `_stamped` keeps as `Question.occasions`. Each term is read once, left to right, as the concatenation read it.
    seats = seats_named(w, p, told)      # read once: the `seat` term and `faction_seat`'s source
    writs = writs_addressed(w, p)        # read once: the `writ` term and `Question.issuers`
    errand_rows = _errand_rows(w, p)
    terms = (("vacancy", vacancies(w, p)), ("recall", recalls(w, p)), ("seat", seats), ("writ", writs),
             ("challenge", challenges_heard(w, p, told)), ("warrant", warrants_heard(w, p)),
             ("record", records_held_for_holding_rows(w, p)),
             ("place", places_named(w, p, told)),
             # B22.06 (14-VM-A Edit 2; [ASSUMPTION; medium; Jordan to correct; revert: drop these two terms and their names in `OCCASION_TERMS`]): BESIDE THE PLACES, THE RUNG HE LIVES IN WHILE HE IS AWAY FROM IT
             # (`home_when_away`) AND THE RUNGS HIS OWN LEDGER'S NEWEST `at` CLAIM GIVES FOR THE PERSONS THE QUESTION NAMES (`whereabouts_named`), as `Rung` -- `move` forms on them. They are `Rung`, never
             # `Settlement`: `migrate`'s settlement-only restriction is `settlements_named`, read off `places_named` alone, and sits at its own stamp below.
             ("home_away", home_when_away(w, p)),
             ("whereabouts", whereabouts_named(w, p, tuple(r for r in out[0].referents if r in w.persons) if out else ())),
             ("matter", matters_awaiting(w, p)), ("larder", larders_in_purview(w, p, told)),
             ("holding", founding),
             ("territory", uncontrolled_in_purview(w, p)),
             ("own_referent", own_referents_of_class(w, out[0], known=known) if out else ()),
             ("works", tuple(rid for rid, _plan in works)),      # B12c.19: the works he holds that are not yet made, as `Record` (their plan rides `Question.works`)
             ("crossed", crossed_sites(w, p, since)), ("joinable", joinable(w, p, heard_props)),
             ("war_target", war_targets(w, p, heard_props)), ("inherited", inherited_terms(w, p)), ("standing", tuple(standing)),
             ("stage", stage_referents(w, p, ambs)),
             ("conclusion", conclusions_held(w, p)),
             # v12 B11F2.07 (CR-100; `H-1593`, [ASSUMPTION; medium; Jordan to correct; revert: ship `Fixtures stamp_flow_within` off, which it ships]): AND, AFTER IT, WHAT IS AT STAKE
             # IN THE FLOWS HE LIVES WITHIN WHETHER OR NOT HE HOLDS ANY MOVE OF THEM (`flow_stakes_within`), under the same name and the same closed classes. `flows` is the driver's
             # world reading, passed only while `Fixtures stamp_flow_within` is on (`loop/driver.py::_questions_at_barrier`); `None` computes nothing, and the output is byte-identical.
             ("flow_stake", flow_stake_ids),
             # B21b.12 (CP-T09-02 (b), (c); [ASSUMPTION; medium; Jordan to correct]), APPENDED LAST, one term per sub-edit. (d), THE RALLY, IS NO TERM: the `war.declared` claim's subject is the WAR Proposition, so `propositions_heard` already stamps it as `Proposition` for every hearer and `commit` forms on it for a defender as for a declarer (`test_cp_t09_declare.py`).
             # (b) THE CREEDS A WOUND HE JUDGES TURNS THE HEAD OF A FACTION AGAINST (`grievance_creeds`), as `Proposition` -- `declare` forms on them. REVERT: drop the term.
             ("grievance_creed", grievance_creeds(w, p, tuple(wound_doers))),
             # (c) THE ENEMY TOWNS OF A LIVE WAR (`war_fields`: every one for a party's seat since B43.10, those his purview reaches for an ally's), as `Rung` -- every Rung-forming row reads them, `seize` through `warrant_sourced`. REVERT: drop the term.
             ("war_field", war_fields(w, p)),
             # B21b.13 (CR-91 (2); [ASSUMPTION; medium; Jordan to correct]): AND THE CREEDS OF THE FACTIONS HOLDING THE RUNGS HE HOLDS A CLAIM TO (`claim_creeds`), as
             # `Proposition` -- a held claim to a territory is `declare`'s occasion. (c)'s branch for a war declared on a claim is inside `war_fields`. REVERT: drop the term.
             ("claim_creed", claim_creeds(w, p)),
             ("tally", reached),
             # v14 B43.07 (c_succ BS-2; [ASSUMPTION; medium; Jordan to correct; revert: drop this term and the `heir` row of `occasion_answers`]), APPENDED LAST:
             # THE SEATS HE MAY CLAIM BY A TITLE HE HOLDS AND HAS HEARD EMPTY (`heirs_named`), as the class `World.class_of` gives each -- `succeed` forms on them already; the name is the occasion.
             ("heir", heirs_named(w, p)),
             # v12 B25.05 (v14 D-21 (d) [ASSUMPTION; medium; Jordan to correct; revert: drop the term and its `occasion_answers` row]), APPENDED LAST: THE PETITIONS
             # ADDRESSED TO HIM THAT HE HOLDS AND HAS NOT ANSWERED (`petitions_held`), each as its terms, as the class `World.class_of` gives it -- the occasion
             # `petition_held`, which `transfer` (on a short rung) and `open_case` (on an accused man) answer. `()` for a man who holds no petition.
             ("petition_held", petitions_held(w, p)),
             ("terms_held", terms_in_hand(w, p)),     # v19 AGREEMENTS: a paper of terms in his hand, unanswered
             ("terms_to_hand", terms_to_hand(w, p)),     # v19 AGREEMENTS: a paper of terms he drew, its addressee now in his town
             # B37p.03 (CP-T10-07, AM-F-02; [ASSUMPTION; medium; Jordan to correct; revert: drop the term]), APPENDED LAST: THE ESTATE OBJECTS OF A DEAD
             # KINSMAN HE IS HEIR TO AND HAS HEARD DEAD (`estates_named`), as the class `World.class_of` gives each. `()` while nobody's estate names him.
             ("estate", estates_named(w, p)),
             # v16 S-R04.c2.01 ([ASSUMPTION; Jordan to correct; revert: drop the term and its `occasion_answers` row]), APPENDED LAST: THE MEN A SEAT OF HIS
             # GRANTING `dispatch` MAY ORDER, WHERE HIS OWN LEDGER HOLDS A PLACE IN ITS PURVIEW IN NEED (`errands`), as `Person` -- the occasion `errand`, which `dispatch` answers.
             ("errand", tuple(dict.fromkeys(m for m, r, _ in errand_rows if r))),
             # R08.in (S-R08.02 [ASSUMPTION; medium; Jordan to correct; revert: drop this term and the `faction_seat` row]), APPENDED LAST: THE SEATS HE WAS TOLD OF THAT ARE HIS OWN FACTION'S
             # (`faction_seats`), as the class `World.class_of` gives each -- `oblige` forms only on these (`narrows: true`); the id also rides the `seat` term, so `confer` and the rest are unchanged.
             ("faction_seat", faction_seats(w, p, seats)),
             # S-R04.c4.05 ([ASSUMPTION; medium; Jordan to correct; revert: drop the term]), APPENDED LAST: THE PLACE HE MAY WITHDRAW TO FROM A FIELD HIS SIDE LOST THIS
             # SEASON (`withdrawals`), as the class `World.class_of` gives it (`Rung`) -- `move` forms on it. `()` in every season no field was won, and then the output is byte-identical.
             ("withdrawal", withdrawals(w, p)),
             # v14 B21s.03 (D-33; c_famine BS-9 [ASSUMPTION; medium; Jordan to correct; revert: drop the term and `OCCASION_TERMS`' `unrest`]), APPENDED LAST: THE GOVERNORS OF THE TOWN HE
             # HOLDS A SIGN OF UNREST ABOUT (`unrest_governors`: `person_q.stability` below 0 -- the one reader of unrest, fed here), as `Person`; no `occasion_answers` row.
             ("unrest", unrest_governors(w, p)),
             # v12 B32.04 (COL_A edit 5 [ASSUMPTION; medium; Jordan to correct; revert: drop the term, the `due` term and both `OCCASION_TERMS` names]), APPENDED LAST: THE OTHER PARTY OF
             # EACH INSTRUMENT HE READS AS BROKEN (`breaches`: `person_q.kept` below 0 over his own ledger), as `Person`. Empty for a man party to no formed instrument, and then the output is byte-identical.
             ("breach", breaches(w, p)))
    added = tuple(i for _, ids in terms for i in ids)
    # v10 IN-12 step 5 ([ASSUMPTION; medium; Jordan to correct]): AND, LAST, THE PRISONERS HIS SEATS HOLD
    # (`detainees_held`), as `Detainee` -- the restrained-persons class, named here because it is no
    # collection; only `interrogate` declares it. Empty while no live `detain` names his seat, and then
    # the output is byte-identical. REVERT: drop the term.
    held_terms = [("detainee", tuple((d, DETAINEE_CLASS) for d in detainees_held(w, p)))]
    # B21.08 (VB-A commit A2 [ASSUMPTION; medium; Jordan to correct; revert: `establish`'s `referent_class: Rung`, drop this
    # term]): AND THE HOLDINGS HE MAY FOUND AN OFFICE OVER, AGAIN AS `Holding`, the class `establish` alone declares. The
    # `Rung` stamp above is kept, so `migrate`, `requisition`, `march` and `convene` form as they did.
    held_terms.append(("holding", tuple((r, HOLDING_CLASS) for r in founding)))
    # B12c.13 (`14_VERBS_MATERIAL_B` §4 "Stamp"; [ASSUMPTION; medium; Jordan to correct; revert: drop this line and `requisition`'s `referent_class` to `Rung`]): AND THE LARDERS A SEAT OF HIS
    # GRANTING THE REQUISITION'S OWN ACT REACHES (`larders_to_requisition`), AGAIN AS `Larder`, the class `requisition` alone declares. The `Rung` stamp above is kept, exactly as it was, so
    # `migrate`, `march` and `convene` form as they did; the larder reached through a `dispatch`- or `convene`-only seat is no longer offered a requisition.
    held_terms.append(("larder", tuple((r, LARDER_CLASS) for r in larders_to_requisition(w, p, told))))
    # v11 CR-87 ([ASSUMPTION; medium; Jordan to correct]): AND, AFTER THEM, THE ENEMIES OF A WAR HE KNOWS OF
    # (`enemies_heard`), as `Enemy` -- no row forms on it; the `fight` decline reads it as the war context. It
    # rides a question he already has and never raises one of its own (a war is a context, not a question). Empty
    # while no war Proposition is live, and then the output is byte-identical. REVERT: drop the term.
    # B11 lane A ([ASSUMPTION; medium; Jordan to correct; revert: drop the term]): AND THE MEN BESIDE HIM HE HOLDS A
    # DISPUTE WITH (`disputes_held`), as `Disputant` -- `challenge` forms on them. Empty for a man who holds no
    # grievance beside him, and then the output is byte-identical. A grievance raises a question of its own when he
    # has none (the `need` head below), as a prisoner does: it is an occasion, not a context.
    accused = accusables_held(w, p)
    held_terms.append(("dispute", tuple((d, DISPUTANT_CLASS) for d in disputes_held(w, p, accused))))
    # B27.30 ([ASSUMPTION; medium; Jordan to correct; revert: drop this line]): AND THE MEN HE HOLDS A DISPUTE WITH, BESIDE HIM OR NOT (`accusables_held`), as `Accusable` --
    # `open_case` forms on them, a case being opened from afar. Empty for a man who holds no dispute, and then the output is byte-identical.
    held_terms.append(("accusable", tuple((d, ACCUSABLE_CLASS) for d in accused)))
    # B12c.06 (`14_VERBS_MATERIAL_A` §6; [ASSUMPTION; medium; Jordan to correct; revert: move `wounded_with` back into the `added` splice and `tend`'s `referent_class` to `Person`]): AND THE WOUNDED HE
    # MAY TEND (`wounded_with`: himself below his ceiling, and those beside him he BELIEVES hurt), as `Wounded` -- no collection, `Disputant`'s shape; `tend` alone declares it, so the
    # other `Person`-classed rows no longer form on a man only because he is hurt. Empty for a whole man who holds no belief of a wound beside him, and then the output is byte-identical.
    held_terms.append(("wounded", tuple((x, WOUNDED_CLASS) for x in wounded_with(w, p))))
    # B12c.07 (`14_VERBS_MATERIAL_A` §3; [ASSUMPTION; medium; Jordan to correct; revert: drop this line and `restore`'s `referent_class` to `Site`]): AND THE FABRICS AT HIS RUNG HE HAS HEARD FELL OR WERE
    # BEGUN (`fabric_known`), as `Worn` and `Unfinished` -- no collection, `Wounded`'s shape; `restore` alone declares `Worn`, and `work` (B12c.22) `Unfinished`. Empty for a man who has heard of no
    # fabric at his rung, and then the output is byte-identical.
    held_terms.append(("fabric", fabric_known(w, p)))
    # B12c.22 (`14_VERBS_MATERIAL_A` §4; [ASSUMPTION; medium; Jordan to correct; revert: put `works_sites(w, p)` back as the `works` term of the `added` splice as `Site`, and `work`'s `referent_class` to `Site`]):
    # AND THE SITES A WORKS HE HOLDS NAMES (`works_sites`), as `Unfinished` beside `fabric_known`'s `begun` pairs -- `work` alone declares it. The `Site` stamp they had is no longer made; `crossed_sites`
    # keeps its own. Empty for a man who holds no works naming a standing Site, and then the output is byte-identical.
    held_terms.append(("works", tuple((s, UNFINISHED_CLASS) for s in works_sites(w, p))))
    # B12c.08 (`14_VERBS_MATERIAL_A` §5; [ASSUMPTION; medium; Jordan to correct; revert: drop this line and `sabotage`'s `referent_class` to `Site`]): AND THE FABRICS AT HIS RUNG WHOSE HOLDER HE
    # RESENTS (`fabric_resented`), as `Resented` -- no collection, `Wounded`'s shape; `sabotage` alone declares it. Empty for a man with no grievance and no war, and then the output is byte-identical.
    held_terms.append(("resented", fabric_resented(w, p)))
    # B12c.12 (`14_VERBS_MATERIAL_B` §2; [ASSUMPTION; medium; Jordan to correct; revert: drop this line and `transfer`'s `referent_class` to `Rung`]): AND THE PLACES HE HAS A REASON TO SEND STORES TO
    # (`places_in_need`: a shortfall or an empty larder he has heard of, an unmade works he holds, where a man obliged to his seat stands), as `Needy` -- no collection, `Wounded`'s shape; `transfer` alone declares
    # it, and never the rung he would give from. Empty for a man who has heard of no place in need, and then the output is byte-identical.
    held_terms.append(("needy", tuple((r, NEEDY_CLASS) for r in places_in_need(w, p))))
    # B12c.18 (CP-T08-08 as AM-E-19 repairs it; [ASSUMPTION; medium; Jordan to correct; revert: drop these three lines, `Question.owed` and the `owed` read in `decision/options.py::_derive_operand`]): AND THE PLACES WHERE AN OBLIGEE
    # IS DUE HIS UPKEEP (`upkeep_due`), as `Needy` -- `transfer` forms on them through the seat -- with the amount carried on the question (`Question.owed`). Empty while `upkeep_lead` is `None`, as shipped, and
    # then the output is byte-identical.
    owed = upkeep_due(w, p)
    held_terms.append(("upkeep", tuple((place, NEEDY_CLASS) for place, _seat, _amount in owed)))
    # B12c.14 (`14_VERBS_MATERIAL_B` §3, `U5d_SE_owed_edits` §2; [ASSUMPTION; medium; Jordan to correct; revert: drop these two lines and `exchange`'s and `migrate`'s `referent_class` to `Rung`]): AND THE STOCKED
    # PLACES HE HAS HEARD OF BESIDE HIS OWN (`markets_known`), as `Market`, which `exchange` alone declares; AND THE PLACES HE HAS BEEN TOLD OF THAT ARE SETTLEMENTS (`settlements_named`), as `Settlement`, which `migrate`
    # alone declares. The `Rung` stamp above is kept, exactly as it was, so `move`, `march` and `convene` form as they did. Each is empty for a man who has heard of no such place, and then the output is byte-identical.
    held_terms.append(("market", tuple((r, MARKET_CLASS) for r in markets_known(w, p))))
    held_terms.append(("settlement", tuple((r, SETTLEMENT_CLASS) for r in settlements_named(w, p, told))))
    # S-R04.c6.01 part 2 (H-1347; [ASSUMPTION; medium; Jordan to correct; revert: drop this line and `move`'s `referent_class` to `Rung`]): AND EVERY PLACE STAMPED `Rung` ABOVE THAT A PERSON MAY BE PLACED AT BY
    # HIS OWN GOING (`havens_among`: the splice's rungs less the `arrival_only_kinds`), as `Haven`, which `move` alone declares -- so `move` is no longer formed on a territory it always declined. The `Rung`
    # stamp is kept, so `march` (`Field`), `convene`, `seize` and the rest form as they did. Empty where no rung is stamped.
    held_terms.append(("haven", tuple((r, HAVEN_CLASS) for r in havens_among(w, added, known))))
    # B22.29 (`14_VERBS_PHYSICAL_B` B1; [ASSUMPTION; medium; Jordan to correct; revert: drop this line and `march`'s `referent_class` to `Rung`]): AND THE PLACES HE MAY MARCH ON (`fields_in_reach`), as `Field`, which `march`
    # alone declares and `places_named`' `Rung` stamp no longer reaches. Empty for a man who has heard of no war his faction is in, and then the output is byte-identical.
    held_terms.append(("field", tuple((r, FIELD_CLASS) for r in fields_in_reach(w, p, told))))
    # B22.30 (`14_VERBS_PHYSICAL_B` B2; [ASSUMPTION; medium; Jordan to correct; revert: drop this line and `raze`'s `referent_class`]): AND THE TOWNS HIS SEAT OCCUPIES OR TOOK (`towns_occupied`), as `Occupied`, which `raze` alone
    # declares. Empty for a man whose seat grants no muster and for every realm in which no army stands in a town, and then the output is byte-identical.
    held_terms.append(("occupied", tuple((r, OCCUPIED_CLASS) for r in towns_occupied(w, p))))
    # B23.13 (BIND-E commit E1; [ASSUMPTION; medium; Jordan to correct; revert: drop this line and `marshal`'s `referent_class` to `Rung`]): AND THE PLACES HIS LEDGER'S `march.declared` CLAIMS NAME WHERE HIS SIDE MAY FIGHT
    # (`fronts_known`), as `Front`, which `marshal` alone declares. Empty for a man who holds no seat granting `dispatch` or has heard of no march, and then the output is byte-identical.
    held_terms.append(("front", tuple((r, FRONT_CLASS) for r in fronts_known(w, p))))
    # B23.04 (MAT-D §6; [ASSUMPTION; medium; Jordan to correct; revert: drop this line and `seize_place`'s `referent_class`]): AND THE PLACES HIS SEAT OCCUPIES (`places_occupied`), under the
    # same class, which `seize_place` declares beside `raze`. Empty for every realm in which no army stands on another's land, and then the output is byte-identical.
    held_terms.append(("occupation", tuple((r, OCCUPIED_CLASS) for r in places_occupied(w, p))))
    # B21b.18 (CP-T09-09, AM-F-17; [ASSUMPTION; medium; Jordan to correct; revert: drop this line]): AND THE SEAT-HOLDERS HE MAY PLOT AGAINST (`plot_targets`: one he reads
    # below 0 by his own `legitimacy`, or the target of the plot he holds), as `Target` -- `conspire` forms on them. Empty for a man who reads no holder below 0 and holds
    # no plot, and then the output is byte-identical.
    held_terms.append(("plot_target", tuple((h, TARGET_CLASS) for h in plot_targets(w, p))))
    # v12 B25.05 (S2B §3; v14 D-21 (a), (b) [ASSUMPTION; medium; Jordan to correct; revert: drop these lines, `petition` declares `Person`]): AND THE MATTERS HE MAY
    # PETITION ABOUT (`complaints_held`: a shortfall where he stands, the doer of a covert deed he holds), as `Complaint` -- `petition` forms on them -- and, only
    # beside one, THE SEAT-HOLDERS HIS LEDGER NAMES OVER WHERE HE STANDS (`governors_named`), as `Governor` -- `petition`'s `to` fans over them. Empty for a man
    # with no complaint, and then the output is byte-identical.
    complaints = complaints_held(w, p)
    held_terms.append(("complaint", tuple((x, COMPLAINT_CLASS) for x in complaints)))
    held_terms.append(("uncounted", tuple((x, COMPLAINT_CLASS) for x in (rungs_lacking(w, p) if complaints else ()) if x in complaints)))      # v18 COUNCIL/1: of those, the levies refused for want of a count, by the reason that answers them
    mine = short_here(w, p) if p.is_cohort else None
    held_terms.append(("own_hunger", ((mine, COMPLAINT_CLASS),) if mine in complaints else ()))      # v19 OWN HUNGER: silent while its plea on the town already stands (`unfiled_matters`)
    # v14 B51.04 (J-4, J-5; R-1, R-3; [ASSUMPTION; medium; Jordan to correct; revert: `aggrieved_threshold` `None`, which empties `aggrieved_at`; delete the `aggrieved` term, its
    # `OCCASION_TERMS` name and its `occasion_answers` row]): A PERSON'S OWN GRIEVANCE IS AN OCCASION -- the holders his own ledger says wronged him past the bar (`aggrieved_at`), less a
    # matter he has filed that his lord holds unanswered (`unfiled_matters`, `complaints_held`'s own rule), as `Complaint`, the class `petition` forms on (the row's `referent_class`; a
    # `Person` stamp would form nothing that answers), and beside one the governors he may address it to. The holder is stamped only on the question of the person aggrieved, by that
    # person's own ledger: never by his subjects' (T-b: it opens a question and decides nothing). `()` while `aggrieved_threshold` is `None`.
    aggrieved = unfiled_matters(w, p, aggrieved_at(w, p))
    held_terms.append(("governor", tuple((g, GOVERNOR_CLASS) for g in governors_named(w, p)) if complaints or aggrieved else ()))
    # B23.17 (H-229 limit 1; [ASSUMPTION; medium; Jordan to correct; revert: drop this line, `Held` and the `rosters.yaml: class_sourced` roster]): AND THE RUNGS HE HOLDS
    # (`holdings_of`, the one owner: every rung a live `hold` of his names; a man knows his own lands, so no ledger gate), as `Held` -- no collection, `Founder`'s shape;
    # no row declares it, and `decision/options.py::opening_set` offers the unclassed `give` on it, so a holder may give a place he holds. Not `Rung`: every `Rung` row
    # would form on his own lands. Empty for a man who holds no rung, and then the output is byte-identical.
    held_terms.append(("held", tuple((r, HELD_CLASS) for r in holdings_of(w, p.id))))
    # B21b.08 (IN-30's occasion; CP-T09-01): AND, LAST, HIMSELF AS A FOUNDER where he has left a faction and holds a seat or land (`creed_occasion`), as `Founder` --
    # no collection, `Detainee`'s shape; `decision/options.py::opening_set` offers the creed `utter` on it. REVERT: drop these two lines.
    if creed_occasion(w, p):
        held_terms.append(("founder", ((p.id, FOUNDER_CLASS),)))
    # B32.24 / B32.25 (VB-B commits B2, B3; [ASSUMPTION; medium; Jordan to correct; revert: drop these two lines, `determine`'s `referent_class` to `Matter`, `pardon`'s to none]): AND THE PERSONS BEFORE HIS BENCH
    # (`parties_before`: at a fired sitting he heard, or docketed to his hearing), as `Party` -- `determine` forms only on them -- AND THE PERSONS RESTRAINED ON HIS SEATS (`restrained_on_seats`), as `Restrained` -- `pardon` forms only on them. Empty for a man
    # on no fired sitting's bench and a seat holding nobody, and then the output is byte-identical.
    hearings = hearings_before(w, p, parties_before(w, p, sittings))
    held_terms.append(("party", tuple((m, PARTY_CLASS) for m in dict.fromkeys(m for m, _seat, _paper in hearings))))
    held_terms.append(("restrained", tuple((x, RESTRAINED_CLASS) for x in restrained_on_seats(w, p))))
    held_terms.append(("accused", tuple((m, DOCKETED_CLASS) for m in accused_before(w, p))))        # S-R04.c3.02: the accused a live docket item names before his bench, as `Docketed`; `warrant` forms only on them
    if out or added or any(pcs for _, pcs in held_terms):
        held_terms.append(("enemy", tuple((e, ENEMY_CLASS) for e in enemies_heard(w, p))))
        # v12 B26.09 (`14_VERBS_MATERIAL_D` §3; [ASSUMPTION; medium; Jordan to correct; revert: drop this line and `forge`'s `referent_class` to `Record`]): AND THE PAPERS OF A FORGEABLE KIND HE HOLDS (`papers_held`), as `Paper`, which `forge`
        # alone declares. Rides a question he already has, as `Enemy` does, and never raises one (a held paper is a thing to copy, not an occasion to ask). The Record is not also stamped `Record`.
        held_terms.append(("paper", tuple((r, PAPER_CLASS) for r in papers_held(w, p, FORGEABLE_KINDS))))
        # v12 B26.10 (`14_VERBS_MATERIAL_D` §5; [ASSUMPTION; medium; Jordan to correct; revert: drop this line and withhold `destroy_record` again]): AND THE PAPERS HE HOLDS THAT NAME
        # HIM (`papers_damning`), as `Damning`, which `destroy_record` alone declares. `Paper`'s shape: rides a question he already has and never raises one.
        held_terms.append(("damning", tuple((r, DAMNING_CLASS) for r in papers_damning(w, p))))
        # v12 B26.11 (`14_VERBS_MATERIAL_D` §6; [ASSUMPTION; medium; Jordan to correct; revert: drop this line, `seize` declares no class]): AND THE PAPERS A WARRANT HE HOLDS
        # REACHES (`papers_warranted`), as `Warranted`, which `seize` alone declares. `Paper`'s shape: rides a question he already has and never raises one.
        held_terms.append(("warranted", tuple((r, WARRANTED_CLASS) for r in papers_warranted(w, p))))
        # v12 B26.12 (`14_VERBS_MATERIAL_E` §2; [ASSUMPTION; medium; Jordan to correct; revert: drop this line]): AND THE PAPERS HE HAS HEARD OF THAT LIE WHERE HE STANDS (`papers_consulted`), as the
        # bare `Record`, which `research` alone keeps. `Paper`'s shape: rides a question he already has and never raises one.
        homes = home_map(w)       # once for the three readers below: `place_of(w, x)` alone rebuilds it per call; the trace rows are unchanged
        held_terms.append(("consulted", tuple((r, RECORD_CLASS) for r in papers_consulted(w, p, homes))))
        # v12 B26.14 (`14_VERBS_PHYSICAL_C` C1; [ASSUMPTION; medium; Jordan to correct; revert: drop this line]): AND THE SITES WHERE HE STANDS (`sites_here`), as `Site`, which `examine` declares
        # (`examine` alone declares `Site`). `Paper`'s shape: rides a question he already has and never raises one.
        held_terms.append(("site", tuple((s, w.class_of(s)) for s in sites_here(w, p, homes))))
        # v12 B26.15 (`14_VERBS_PHYSICAL_C` C2; [ASSUMPTION; medium; Jordan to correct; revert: drop this line]): AND THE PLACE WHERE HE STANDS (`place_here`), as its own class (`Vantage`), which `surveil`
        # alone declares: NOT `Rung`, which `move`, `convene` and `march` declare, so none of them forms on the rung its asker stands on (H-329; close finding, measured at seed 0: 4 of 9 computed `move` on
        # the own rung). `Paper`'s shape: rides a question he already has and never raises one.
        held_terms.append(("here", tuple((r, VANTAGE_CLASS) for r in place_here(w, p, homes))))
    held_terms.append(("aggrieved", tuple((h, COMPLAINT_CLASS) for h in aggrieved)))      # v14 B51.04, APPENDED LAST
    # v16 B38.84 (B38.51 §2 [ASSUMPTION; medium; Jordan to correct; revert: drop these two lines, `OCCASION_TERMS`' `restive` and `riot`'s row]), APPENDED LAST: THE ONE PLACE HE
    # MAY RISE AT where he is short (`riot_place`), as `Restive` -- `riot` forms on it. No `occasion_answers` row (J-6: a stamp is no lean). Empty for a man not short, and then the output is byte-identical.
    place = riot_place(w, p)
    held_terms.append(("restive", ((place, RESTIVE_CLASS),) if place is not None else ()))
    # v12 B32.04 (COL_A edit 5 [ASSUMPTION; medium; Jordan to correct; revert: drop this line, the `breach` term and both `OCCASION_TERMS` names]), APPENDED LAST: THE PLACES AN
    # INSTRUMENT HE IS BOUND BY HAS HIM OWE A DEED THIS PERIOD (`dues`), each as the class the performing verb forms on (`_due_class`: `Needy` for a payment, which `transfer`
    # forms on). No `occasion_answers` row (`upkeep`'s precedent). Empty while he knows of no formed instrument in force that binds him, and then the output is byte-identical.
    held_terms.append(("due", dues(w, p)))
    # v19 COURT: AND THE MATTERS HE BROUGHT, OR THAT ARE ABOUT HIM, AT A COURT OF THIS STRETCH (`suits`) ride the question he answers, as `Matter`, with what he could file on each: a `need` of his sorts
    # above the court's question and only the head reaches him, so without this he stands in the room and is never offered a speech.
    brought = tuple(dict.fromkeys(m for _c, ms in suits.values() for m in ms))
    held_terms.append(("suit", tuple((m, MATTER_CLASS) for m in brought)))
    held = tuple(pc for _, pcs in held_terms for pc in pcs)
    if added or held or (errand_rows and out):
        first = added[0] if added else held[0][0]
        head = out[0] if out else Question(f"q:need:{first}", "need", (), first)
        # ORDERS/2: AND, BESIDE A VACANCY, THE PERSONS HE KNOWS OF (OR IS) WHO MAY SIT AT ALL (`state/gate.py::may_sit`: a population holds no seat), named only,
        # under the same occasion (one the world no longer holds stays, as in `_persons_named`, until he learns they are gone) -- the conferee `confer`'s `to` is to range over. No class pair, so nothing forms on them; `occasion_answers` matches `vacancy` on the seat slot alone.
        sitters = tuple((i, "vacancy") for i in (*known_persons(p.ledger, p.id), p.id, *_commission_addressees(p)) if i not in gone and (w.class_of(i) is None or may_sit(w, i))) if any(n == "vacancy" and ids for n, ids in terms) else ()
        stamped = _stamped(head, added, w, held,
                           tuple((i, n) for n, ids in terms for i in ids) + tuple((i, n) for n, pcs in held_terms for i, _ in pcs) + sitters
                           + tuple((i, "citable") for m in brought for i in citable_to(w, p, m))
                           + tuple((m, "tried") for m in tried_before(w, p, hearings))
                           + tuple((ERRAND_SEP.join(row), "errand_at") for row in errand_rows)
                           + (tuple((rid, "mend_at") for rid in sorted(worn_known(w, p))) if errand_rows else ()), known)     # v17 OFFER/4: the place each errand is for, and the seat it is for
        out[:1] = [stamped]      # v14 B51.04: the post-sort `mandatory` mark of `reached` / `occasion` is deleted -- no reader in `decision/`, `loop/`, `seam/`, `harness/` or `boot/` (the pre-sort `opens_mandatory` stays)
    # v12 B26.18 (SOCIAL-026, EPISTEMIC-020; [ASSUMPTION; medium; Jordan to correct; revert: drop these lines and the `lead` row of `occasion_answers`]), APPENDED LAST: WHAT HIS LEADS
    # ARE ABOUT (`leads_named`), as the occasion `lead`, NAMED ONLY: no classed referent is added, so formation is untouched and only the occasion's worth reads it. Rides the question
    # he answers and never raises one (`Paper`'s shape).
    if out and p.is_cohort and uprooted(w, p):
        # (Jordan, 2026-12-24) THE COMMON PEOPLE'S NEED, NAMED ONLY, as `lead`: no classed referent, and the id is the person's own, so no candidate's subject matches it and it adds no
        # worth. `rosters.yaml: occasion_answers`' `uprooted` row (`cohorts_only`) has a cohort form `migrate` only on a question that names it.
        out[0] = _stamped(out[0], (), w, named=((p.id, "uprooted"),))
    # v17 PROMPTS/8: AND A PEACE OFFERED HIM, NAMED ONLY on the question he answers: `release` forms on his own commit already, so no class is stamped.
    if out and (offered := peace_offered(w, p)):
        out[0] = _stamped(out[0], (), w, named=tuple((i, "peace_offered") for i in offered))
    if out and (lead := leads_named(p)):
        out[:1] = [_stamped(out[0], (), w, (), tuple((i, "lead") for i in lead))]
    if out and hearings:      # HEAR/2: and, for each man before his bench, the seat that may hear him and the paper (`Question.hearings`)
        out[:1] = [replace(out[0], hearings=hearings)]
    # ED-FA-0059: AND THE SEAT THAT SENT EACH WRIT HE MAY ANSWER rides the question (`Question.issuers`), so the answer's regard is read toward who he believes holds it.
    if out and (issuers := tuple((rid, seat) for rid in writs if (seat := issuing_seat(w, rid)) is not None)):
        out[:1] = [replace(out[0], issuers=issuers)]
    # B12c.18: AND THE UPKEEP HE IS ASKED TO PAY rides the question he answers (`Question.owed`); `()` for every man while `upkeep_lead` is `None`.
    if out and owed:
        out[:1] = [replace(out[0], owed=owed)]
    # B12c.19 (`14_VERBS_MATERIAL_C` §3 (a); [ASSUMPTION; medium; Jordan to correct; revert: drop this stamp, `Question.works` and the `works_verbs` read in `decision/options.py::opening_set`]): AND THE PLAN
    # KIND OF EACH UNMADE WORKS HE HOLDS rides the question he answers (`Question.works`), as `bands` and `owed` do: the works are stamped `Record` and `Record.works` above (B25.15: `_stamped`'s two pairs replaced the interim class), and
    # `found` and `build` form only on those whose plan their `works_verbs` roster holds. `()` for every man who holds no unmade works.
    if out and works:
        out[:1] = [replace(out[0], works=works)]
    return out


def occasioned_by(w: "World", q: Optional["Question"]) -> list:
    """What EVENT occasioned a question — the antecedent an act formed from it must cite.

    ⚠ THIS IS `N3`'s EDGE: which Event made the act. An act emits `causes=[a.id]`, so the graph
    knows which act made an Event; this says which Event made the act (`R3`: an act by one person
    caused by an act of another). The chain Reading 07 §4 calls *"the one that is actually the
    game"* — a claim lands in a ledger, raises a question, forms a candidate, becomes an act, emits
    an Event, is witnessed, deposits in SOMEONE ELSE'S ledger — runs through it.

    **ONE ROUTE, since position `11a` folded `date_due` and `band_crossed` out of
    `question_sources` (`01_ATTENTION_AND_REACH.md` §A.2, `05_LEDGER_AND_BUILD.md` §A.3.1):**

      * `claim_landed` — the deposit Event names the claim in its `changes[]`; its `causes[]`
        name the Event the claim is ABOUT. **The originating Event is returned, not the deposit.**
        The claim IS a belief about that Event — `Claim.predicate` is literally `e.kind` at the
        deposit — so citing the transport instead would put the postman in the arc. The deposit
        stays in the graph on its own `causes[]`; nothing is lost by not naming it twice.
      * `need` — **empty, on purpose.** A standing commitment to an OUGHT is interior; no Event
        caused it this season, and `ID-5`'s polarity says absence maps to the refusal rather than
        to a plausible default. An act taken out of a standing ambition genuinely has no
        antecedent but the actor, and `[ROOT]` is what the design already has for that.

    ⚠ **THERE IS NO `date_due` OR `band_crossed` BRANCH** (`05` §A.3.1). `date_due` was dead because
    CALENDAR emitted no Event for a fired Date; `band_crossed` was dead because the Question it built
    carried the crossing's **verb** — `"work"` — where an id belongs, so the id search could never
    match (`H-110`). Both fold into `claim_landed`, and a route's liveness is a property of its
    PRODUCER, which this function cannot see.

    ⚠ **IT RETURNS IDS AND WRITES NOTHING.** Resolver-side, read-only over `w.log`, callable from
    a test without a driver — which is `ID-10`: a check that cannot observe the failure it
    excludes is absent, and this one can be asked directly what it found."""
    if q is None:
        return []
    about = str(getattr(q, "about", "") or "")
    if not about or q.source == "need":
        return []
    if q.source == "claim_landed":
        dep = w.last_emission_of("claim.deposited", about, written=True)          # the last deposit that names it
        if dep is not None:
            return [x for x in (event_by_id(w, dep).causes or []) if x != ROOT]
        # v9 SC-02 `22b` step 23: a standing crossing's question is about the crossing itself, which no
        # deposit names (nobody witnesses it), so the occasion IS that record -- whose own causes are the
        # deposits. Reached only after the deposit search finds nothing, so no earlier route moves.
        if w.log.has_id(about):
            ev = event_by_id(w, about)
            if ev is not None and ev.kind == STANDING_CROSSED:
                return [about]
        return []
    if q.source == ASKED_SOURCE:
        # v12 B25.14: an asked question is about the `interview.asked` claim he holds, so its occasion is what caused that claim's deposit (the act that
        # asked him, through the witnessed Event), as a `claim_landed` question's is the deposit's causes.
        dep = w.last_emission_of("claim.deposited", about)
        dep_ev = event_by_id(w, dep) if dep is not None else None
        return [x for x in (dep_ev.causes or []) if x != ROOT] if dep_ev is not None else []
    # ⚠ NOT A BARE `else`, AND STILL DEFENCE IN DEPTH RATHER THAN THE FIRST GATE. An undeclared
    # source reaching here would otherwise need a branch nobody wrote, which the polarity `ID-5`
    # refuses: zero evidence maps to the verdict AGAINST the thing measured, never to a quiet
    # default. `Question.__post_init__` already refuses a source outside `question_sources`, so
    # this raise is unreachable from a rostered question and fires only if that constructor is
    # bypassed, or the roster grows a source this function is not taught a route for.
    raise Unspecified(
        f"no occasion route for question source {q.source!r}", "ID-16",
        needs=f"a route here, or one of {sorted(QUESTION_SOURCES)}",
        law="ID-5 -- refuse, don't default. A new question source silently taking a plausible "
            "default would answer wrongly for every question it raised")


# ---------------------------------------------------------------------------
# `WorldReader` (ED-IN-0206). `04 §A.2` enumerates three `queries/` modules, and `WorldReader` asks THE
# WORLD -- it takes a `World` and reads the actor's own ledger through it -- so it belongs in the
# World-first module; `LedgerReader` takes claims and nothing else, and is in `person_q`.
# ---------------------------------------------------------------------------

class WorldReader:
    """§F.24a's questions asked OF THE WORLD, with every read recorded as an `Observation`.

    ⚠ THE ACTOR'S OWN LEDGER AND NO OTHER, STRUCTURALLY. `04_CODE_ARCHITECTURE.md` §B.2's
    corrected row (`F8`): *"the carve-out is exact and it is not a widening: the fold may ask the
    ACTOR'S OWN ledger ... and no other. A Query taking a ledger and an asker who is not its
    holder still does not exist."* This reader is constructed with ONE actor id, so there is no
    argument by which a caller could name somebody else's claims -- the same move the
    `valoria-critic` agent definition makes against a read-only promise written in a prompt.

    ⚠ THE `if stem ==` CHAIN IS NOT THE ROUTER `G2` FORBIDS. It enumerates the GRAMMAR'S OWN
    predicates -- the strings `Observation` derives from the seven forms -- not verbs, entities or
    outcomes. A predicate it does not know is UNKNOWN, so an unanswerable question refuses."""

    def __init__(self, w, actor: str, waived: bool = False, via: Optional[str] = None, verb: Optional[str] = None):
        # B27.01: `waived` reads the `fresh` conjunct as met -- the act brings something new (`something_new`); the one reader that builds it so is the fold (`loop/resolve.py::_admits`)
        # B50.02: `via` is the seat the act is exercised through, the `consent` stem's two-seat clause (`consented`); `None` for an act through no seat and for a reader built with no act
        self._w, self._actor, self._waived, self._via, self._verb = w, actor, waived, via, verb

    def _ancestry(self, start: str) -> list:
        return ancestry(self._w, start)

    def look(self, subject, read: str) -> tuple:
        """B11.71 (`08_FI_03` §2, FRES §8): THE OBSERVATIONS A LOOK AT `subject` TAKES FOR ONE `rosters.yaml: look_reads` MEMBER, as `(subject, predicate,
        value)` in the vocabulary the clause-4 reader and `record` read, each the one value its owner answers (`stores` and `held_by` as `read` does, `content`
        as a holder's deposit mints it, `person_q.content_value`). `()` for a subject of the wrong class, or one with nothing to read; never UNKNOWN, since a
        look gates nothing and an absent read deposits nothing. `stores` of a Site is the rung it stands in (`Site.rung`) and is reported at that rung; `held_by`
        is one `(thing, held_by:<holder>, True)` per live `hold`, held WITHOUT taking it. The dispatch is the roster's own members, and a member it does not
        answer raises: a read the roster names that this reader never takes is a dead column, not an empty look."""
        w = self._w
        try:
            hash(subject)
        except TypeError:
            return ()
        if read == "condition":
            s = w.sites.get(subject)
            return () if s is None else (Observation(subject, "condition", s.condition),)
        if read == "stores":
            at = w.sites[subject].rung if subject in w.sites else subject
            r = w.rungs.get(at)
            return () if r is None else tuple(Observation(at, f"stores:{k}", n) for k, n in sorted((r.stores or {}).items()))
        if read == "held_by":
            if subject not in w.rungs and subject not in w.records:
                return ()
            return tuple(Observation(subject, f"held_by:{h}", True)
                         for h in sorted({t.subject for t in w.tenures if t.kind == "hold" and t.object == subject and t.live}))
        if read == "holds":
            # B24.34 (ARCS item 4): WHO HAS A RECORD IN HIS KEEPING, said of the holder -- `(holder, holds, record)` per person on a live `hold` Tenure over it
            # (a Record's holder is that Tenure, `state/carriers.py::Record` carries no holder field), as `hold_force` reads it. A Record only: a Rung's holders are `held_by`'s.
            if subject not in w.records:
                return ()
            return tuple(Observation(h, "holds", subject)
                         for h in sorted({t.subject for t in w.tenures if t.kind == "hold" and t.object == subject and t.live and t.subject in w.persons}))
        if read == "content":
            rec = w.records.get(subject)
            said = None if rec is None else content_value(rec.subject_matter)
            return () if said is None else (Observation(subject, f"{RECORD_CONTENT.get('predicate')}:{rec.kind}", said),)
        raise InstrumentDefect(f"`rosters.yaml: look_reads` names {read!r} and `WorldReader.look` answers no such read")

    def looks(self, row, binding: dict) -> tuple:
        """B11.71: EVERY OBSERVATION THE ROW'S `observes:` TAKES for an act binding `binding` (`binding_from_act`), in the row's order. An operand the act
        does not carry looks at nothing. The fold attaches them to the act's Events after the gating reads; WITNESS deposits those the Event's band lists."""
        return tuple(o for lk in row.observes if binding.get(lk.of) is not None for o in self.look(binding[lk.of], lk.read))

    def read(self, subject, predicate: str):
        w = self._w
        # ⚠ AN UNHASHABLE SUBJECT IS A QUESTION ABOUT NO ONE THING, AND IT REFUSES RATHER THAN CRASHES
        # (plan position `19`). Every stem below looks the subject up in a keyed store, and a LIST
        # would raise `TypeError` from inside `_admits`, ending the season where the row's refusal should
        # emit. It is reachable when `issue`'s cell reads `to`: a hand-built writ may name several
        # executors (r2 §A.3 types the addressee as a list), and a cell that asks about ONE id cannot
        # say which. UNKNOWN is the grammar's answer to an operand it cannot read (§42.2's polarity).
        try:
            hash(subject)
        except TypeError:
            return UNKNOWN
        stem, _, arg = str(predicate).partition(":")
        if stem == "exists":
            # An EDGE kind is a `tenure_kinds` member and an OBJECT class is one of `World`'s own
            # collections. Both are DATA -- neither is a list written here.
            if arg in TENURE_KINDS:
                return sum(1 for t in w.tenures
                           if t.kind == arg and t.object == subject and t.live)
            # A RECORD KIND is a `record_kinds` member, and asks for a Record OF THAT KIND -- plan
            # position `15`, where `Petition` stopped being a collection of its own and became a
            # kind of `Record` (`04 §B.5`). `carry`'s cell is the reader. The two vocabularies are
            # disjoint by a load-time refusal (`data/rosters.py`), so this order decides nothing.
            if arg in RECORD_KINDS:
                r = w.records.get(subject)
                return 1 if r is not None and r.kind == arg else 0
            # ⚠ THE `docket` BRANCH (plan position `19`; `21_RECONCILIATION.md` PHASE 2 step 10:
            # *"a `docket` reader branch so `exists:DocketItem` evaluates"*, whose falsifier is *"the
            # cell still returns UNKNOWN"*: `DocketItem` is a SEQUENCE of dicts, not
            # one of `_STATE_COLLECTIONS`, so the fallback below would read `docketitems` and answer
            # UNKNOWN in every world). It counts the docket items naming `subject` as their matter,
            # through `docketed`, the one owner of that question.
            if arg == DOCKET_KIND:
                return len(docketed(w, subject))
            attr = arg.lower() + "s"
            if attr in World._STATE_COLLECTIONS:
                return 1 if subject in getattr(w, attr) else 0
            return UNKNOWN
        if stem == "stores":
            r = w.rungs.get(subject)
            return UNKNOWN if r is None else (r.stores or {}).get(arg, 0)
        if stem == "condition":
            s = w.sites.get(subject)
            return UNKNOWN if s is None else s.condition
        if stem == "contain.path":
            # (Jordan, 2026-12-24) A PERSON WHOSE PLACE WAS DESTROYED (a razing, H-228) MAY SET OUT FOR ANY RUNG -- there is no ground to have no road from, so
            # this includes a rung across the border (a separate root). `audience` and `room` are still asked of the destination.
            if subject in w.persons and place_destroyed(w, subject):
                return True if arg in w.rungs else UNKNOWN
            if subject not in w.rungs or arg not in w.rungs:
                return UNKNOWN
            if subject == arg:
                return False           # a node is not a path to itself
            return bool(set(self._ancestry(subject)) & set(self._ancestry(arg)))
        if stem == "held_by":
            return any(t.kind == "hold" and t.subject == arg and t.object == subject and t.live
                       for t in w.tenures)
        if stem == "present_at":
            s = w.sites.get(subject)
            # B11.13 (`08_FI_04` §2): a RECORD is where its holder is -- `place_of`'s record limb, the one owner
            # (`research`'s cell; a Record is no Site and no rung, so the two limbs above answered UNKNOWN for it).
            place = (s.rung if s is not None else subject if subject in w.rungs
                     else place_of(w, subject) if subject in w.records else None)
            return UNKNOWN if place is None else (arg in presence(w, place))
        if stem == "with":
            # Telling workplan `T4`: TWO PERSONS IN ONE PLACE -- `subject` (the cell's `of:`, a
            # telling's hearer) and `arg` (the actor). Through `place_of`, the one owner of where a
            # thing is, whose person-before-rung order is the trap `epistemic._ch_co_located`'s
            # docstring records (a person's same-id `person`-kind Rung answers *nobody is here*). The
            # hearing channel reads the same `place_of`, so a hearer this admits is one WITNESS can
            # reach. UNKNOWN for a side that is no person or has no place: absence refuses, never a
            # guessed place (`ID-5`). The person side never answers this (`WORLD_ONLY_STEMS`).
            if subject not in w.persons or arg not in w.persons:
                return UNKNOWN
            here, there = place_of(w, subject), place_of(w, arg)
            return UNKNOWN if here is None or there is None else here == there
        if stem == "audience":
            # v9 IN-59 (b) (RS-26): MAY THE ACTOR (`arg`) ENTER THE RUNG `subject` -- `with`'s shape,
            # asked of a destination instead of a second person. `admits_audience` is the one owner of
            # the four limbs. UNKNOWN for a subject that is no rung or an actor who is no person: a
            # destination nobody can name refuses, never a guessed admission (`ID-5`). The person
            # side never answers this (`WORLD_ONLY_STEMS`).
            if subject not in w.rungs or arg not in w.persons:
                return UNKNOWN
            return admits_audience(w, arg, subject)
        if stem == "individual":
            # v10 CP-T03-01 (B10-11): IS `subject` ONE PERSON AND NOT A COHORT -- `Person.is_cohort`
            # (`weight > 1`), the one owner of the test. `arg` (the actor, a `relation` cell's second
            # side) is not read: the cell asks of `subject` alone, and the same cell with `of: actor`
            # asks it of the actor. UNKNOWN for a side that is no person (`ID-5`). The person side never
            # answers this (`WORLD_ONLY_STEMS`).
            p = w.persons.get(subject)
            return UNKNOWN if p is None else not p.is_cohort
        if stem == "at_liberty":
            # REFUSE/2: IS `subject` NOT IN CUSTODY (`in_custody`, the reading `_seat_grants` asks). `arg` is not read. UNKNOWN for a side that is no person (`ID-5`).
            p = w.persons.get(subject)
            return UNKNOWN if p is None else not in_custody(p.tenures)
        if stem == "holdable":
            # REFUSE/2: WOULD SOME SEAT HOLD `subject` IF THE ACTOR TOOK HIM THROUGH THE EXERCISED SEAT (`custody_seat`, `_eff_capture`'s own question). `arg` is the actor. UNKNOWN for a side that is no person.
            # AT ENCOUNTER IT ANSWERS AS IT STOOD WHEN THE CAPTURE WAS DECLARED, which is True: the fight is fought by then, and a man another took meanwhile must not erase its wounds.
            return UNKNOWN if arg != self._actor or subject not in w.persons else w.step is Step.ENCOUNTER or custody_seat(w, arg, self._via, subject) is not None
        if stem == "keeps":
            # REFUSE/3: MAY `arg` (the actor) GIVE OUT OF THE STORE AT `subject` (`keeps_store`). UNKNOWN for a side that is no rung, or an `arg` who is not this reader's actor or no person.
            return UNKNOWN if arg != self._actor or arg not in w.persons or subject not in w.rungs else keeps_store(w, arg, self._via, subject)
        if stem == "answerable":
            # REFUSE/2: IS THE CHALLENGE `subject` STILL `arg`'s TO ANSWER (`challenge_open`, WAR/1). UNKNOWN for a subject that is no Record or an `arg` who is no person.
            rec = w.records.get(subject)
            return UNKNOWN if rec is None or arg not in w.persons else challenge_open(w, rec, arg)
        if stem == "forgivable":
            # REFUSE/2: DOES THE ACTOR HOLD ANYTHING AGAINST `subject` (`holds_against`, `_eff_forgive`'s own question; a person since dead included). Never another's (`arg` is the actor).
            p = w.persons.get(self._actor)
            return UNKNOWN if p is None or arg != self._actor else holds_against(w, p, subject)
        if stem == "untied":
            # v12 B25.28: HAS THE ACTOR (`arg`) NO LIVE `tie` TO `subject` -- `tie_live` negated, the one owner. The grammar has no `not`, so the negation is the stem's (`case_file`'s and
            # `stage_open`'s shape: a positive name for an absence). UNKNOWN for a side that is no person (`ID-5`). The person side never answers this (`WORLD_ONLY_STEMS`): whether a bond is
            # live NOW is the world's to decide, and the person forms the Candidate and the fold refuses it (`tie.refused`, keyed `already`).
            if subject not in w.persons or arg not in w.persons:
                return UNKNOWN
            return not tie_live(w, arg, subject)
        if stem == "awaiting":
            # ED-FA-0059: IS THE WRIT `subject` ADDRESSED TO THE ACTOR (`arg`) AND NOT YET ANSWERED BY HIM -- the addressee key off the Record (`person_q.addressed_to`) and no answer of
            # his own doing in his ledger (`WRIT_ANSWERED_KINDS`, as `writs_addressed` nets) or in the log of this season's earlier days (`_answered_already`). UNKNOWN for an actor who is not this reader's, or a subject that is no Record (`ID-5`).
            rec = w.records.get(subject)
            if arg != self._actor or arg not in w.persons or rec is None:
                return UNKNOWN
            return addressed_to(rec.subject_matter, arg) and subject not in answered_writs(w.persons[arg]) and not _answered_already(w, arg, subject)
        if stem == "reads_otherwise":      # `data/requires.py::READS_OTHERWISE_STEM`, spelt out: the stem closure reads a reader's source for the literal (`test_wa_an_unknown_predicate_stem_refuses_at_load`)
            # v12 B25.16 (S2B §2, steps 1-2 asked before the draw): DOES THE ACTOR (`arg`) READ THE WRIT `subject`'S TERMS OTHERWISE -- `construal`, the one owner: the terms
            # name a Proposition and his OWN ledger's newest claim on its cell holds another value (F8: this reader's own actor, and no other's ledger). UNKNOWN for an actor
            # who is not this reader's or no person, or a subject that is no Record (`ID-5`). WORLD-ONLY (`WORLD_ONLY_STEMS`): the terms' value is the writ's, which his
            # ledger need not hold, so the person forms the Candidate and the fold refuses it before the draw (`construal.impossible`).
            if arg != self._actor or arg not in w.persons or subject not in w.records:
                return UNKNOWN
            return construal(w, arg, subject) is not None
        if stem == "case_file":
            # v12 B24a.05 (CR-61): IS THE CASE FILE THE MATTER'S DOCKET ITEM NAMES STILL HELD -- `case_file_held`, the one owner, over every item docketed for `subject` (a matter on
            # no docket reads true: `determine`'s `docket` conjunct is the one that asks it). The actor `arg` is not asked: the file is held by whoever holds it. WORLD-ONLY.
            return all(case_file_held(w, i) for i in docketed(w, subject))
        if stem == "sitting":
            # v12 B27.01 (PRES §4.4): HAS THE BENCH NOT YET FAILED THE MATTER AT THIS SITTING -- `sitting_asked`, the one owner, negated. The actor `arg` is not asked. UNKNOWN for a subject that is no id
            # (`ID-5`). WORLD-ONLY: which sitting a failure fell in is the world's to decide, no witness's belief.
            # v19 COURT: and what the room asks of this judge (`_room_allows`), an elected matter aside. `determine` alone reads this stem.
            return UNKNOWN if not isinstance(subject, str) else (not sitting_asked(w, subject) and (petitioned_seat(w, subject) is not None or _room_allows(w, self._actor, subject)))
        if stem == "fresh":
            # v12 B27.01 (PRES §4.5): IS THE MATTER FREE TO BE PUT BEFORE A ROOM AGAIN -- no dismissal or lapse bars it (`reopening_barred`, the one owner), or the act brings something new (`waived`). The actor `arg` is
            # not asked. UNKNOWN for a subject that is no id (`ID-5`). WORLD-ONLY, as `sitting`.
            return UNKNOWN if not isinstance(subject, str) else (True if self._waived else not reopening_barred(w, subject))
        if stem == "consent":
            # v12 B24a.01 (CR-58): HAS THE ACTOR (`arg`) THE COUNCIL'S COUNT THE ACT ON `subject` NEEDS -- `consented`, the one owner (vacuously
            # true off the rungs `rosters.yaml: consent_acts` lists). UNKNOWN for an actor who is no person (`ID-5`). The person side never answers
            # this (`WORLD_ONLY_STEMS`): who holds which resolution NOW is the world's to decide.
            return UNKNOWN if arg not in w.persons else consented(w, arg, subject, self._via, self._verb)
        if stem == "stage_open":
            # v12 B11.17 (`08_FI_04` §4): HAS A DECLARED STAGE OF THE RECORD `subject` NOT YET MATURED --
            # `a_stage_unmatured`, the one owner of that reading. A writ ends when its last declared stage
            # matures, so `comply`'s conjunct refuses a lapsed one. A Record declaring no stage has none to
            # mature and is open (it can never lapse). `arg` (the actor) is not read. UNKNOWN for a subject
            # that is no Record (`ID-5`). The person side never answers this (`WORLD_ONLY_STEMS`).
            rec = w.records.get(subject)
            return UNKNOWN if rec is None else (not rec.stages or a_stage_unmatured(w, rec))
        if stem == "admitted":
            # B21.63 (`16_PESSIMIST_FA_B` edit 3): MAY THE ACTOR (`arg`) JOIN THE PROPOSITION `subject` -- `admitted_to`, the one owner.
            # UNKNOWN for a subject that is no Proposition or an actor who is no person (`ID-5`). The person side never answers this
            # (`WORLD_ONLY_STEMS`): who may admit, and who belongs where, is the world's to decide NOW.
            if subject not in w.propositions or arg not in w.persons:
                return UNKNOWN
            return admitted_to(w, arg, subject)
        if stem in ("march.nth", "march.cap"):
            # v12 B21b.01 (IN-36 (a), A-103): THE MARCH CAP'S TWO READS: `march.nth` is `marches_into`'s (the one owner), `march.cap` the fixture. UNKNOWN for a subject that is
            # no rung (`ID-5`). The person side never answers either (`WORLD_ONLY_STEMS`): the count is the lap's, not a belief.
            if subject not in w.rungs:
                return UNKNOWN
            return marches_into(w, subject, self._actor)[0] if stem == "march.nth" else (w.fixtures.get("march_cap_per_territory") or 0)
        if stem in ("ration.asked", "ration.taken"):
            # v12 B12b.42 (`16_PESSIMIST_SE_A` edit 4): THE COHORT `subject`'S UNFED GAP, as `march.nth`/`march.cap`'s pair -- `cohort_ration`, the one owner, `(asked, taken)`
            # from `subsistence_draw`; `tend`'s `fed` conjunct holds `taken >= asked`. UNKNOWN for a subject that is no person (`ID-5`). The person side never answers either
            # (`WORLD_ONLY_STEMS`): what the larder gives NOW is the world's to decide, not a belief.
            if subject not in w.persons:
                return UNKNOWN
            return cohort_ration(w, subject)[0 if stem == "ration.asked" else 1]
        if stem == "names":
            # v10 PC-10b (H-240 route (1)): DOES THE RECORD `subject` NAME THE VALUE OF ONE OPERAND, under
            # the content key its kind maps for that operand -- `arg` is `<operand>:<value>`, the
            # operand-named relation's predicate (`data/requires.py::Relation`). `record_names` is the one
            # owner. The person side never answers this (`WORLD_ONLY_STEMS`).
            operand, _, value = arg.partition(":")
            return record_names(w, subject, operand, value)
        if stem == "room":
            # v10 REM-29 (B10-06): IS THERE ROOM UNDER THE RUNG `subject` FOR THE ACTOR (`arg`) --
            # `audience`'s shape, through `has_room`, the one owner `_eff_migrate` calls too. UNKNOWN
            # for a subject that is no rung or an actor who is no person (`ID-5`). NOT world-only: the
            # read is deposited to the actor and his ledger answers it next time (`data/requires.py`).
            if subject not in w.rungs or arg not in w.persons:
                return UNKNOWN
            return has_room(w, arg, subject)
        if stem in ("muster_room", "surplus", "unformed", "unassigned", "understrength", "off_doctrine"):     # `ARMY_STATE_STEMS`, spelt as `READS_OTHERWISE_STEM`'s branch is: the stem closure reads the literals
            # B22.19, B22.25: DOES THE ARMY `subject` HAVE ROOM TO RAISE MORE (`muster_room`), OR MEN TO SPARE (`surplus`), AND THE FOUR ORGANISING STEMS, FOR THE ACTOR (`arg`) -- `room`'s shape, through `army_state`, the one
            # owner the menu reads too. UNKNOWN for a subject that is no army Record or an actor who is no person (`ID-5`). NOT world-only: the read is deposited to the actor.
            rec = w.records.get(subject)
            if rec is None or rec.kind != "army" or arg not in w.persons:
                return UNKNOWN
            return army_state(w, subject, arg)[stem]
        if stem == "claim.held":
            p = w.persons.get(self._actor)
            return UNKNOWN if p is None else any(c.subject == subject for c in p.ledger)
        if stem == "dispute":
            # v11 CR-87: DOES THE ACTOR HOLD A DEED CLAIM OF `subject` HIS OWN JUDGEMENT SCORES AGAINST HIM --
            # `person_q.holds_dispute`, the one owner, over the ACTOR'S OWN ledger (`claim.held`'s carve-out; `arg` is
            # the actor, the relation's second side). UNKNOWN for a side that is no person (`ID-5`). The person side
            # never answers this (`WORLD_ONLY_STEMS`).
            p = w.persons.get(self._actor)
            if p is None or arg != self._actor or subject not in w.persons:
                return UNKNOWN
            return holds_dispute(p, subject, w.fixtures.get("scar_weight_shift"), w.fixtures.get("sworn_bond"),
                                 w.fixtures.get("deed_counterparty"), w.fixtures.get("scar_hold"), w.fixtures.get("scar_primary_mass"),
                                 w.fixtures.get("kin_bond"), grievance_fade(w.fixtures, w.tick))
        if stem == "rank":
            # `21_RECONCILIATION.md` PHASE 2 step 9 / `03_PARAMETERS.md` §C.1 -- THE ORDINAL, NOT
            # A KIND CHECK. `rung_kinds` is an ORDERED roster (`person` first), so a rung's rank
            # is its own kind's position in it -- correct if a sub-settlement tier is ever added,
            # where an enumerated kind list would not be (§C.2's falsifier: change the roster's
            # membership and see what breaks). A Person's own rung carries kind `"person"`
            # (`tiny_world`'s `w.rungs[pid] = Rung(pid, "person")`), so this stem answers for a
            # person address exactly as for any other rung, at rank 0.
            r = w.rungs.get(subject)
            return UNKNOWN if r is None else RUNG_KINDS.index(r.kind)
        # ⚠ PLAN POSITION `19` -- THE FOUR STEMS OF THE REMIT VERBS' CELLS. The first two are
        # `Basis`'s (§F.24a form 7, *"a basis lookup on the exercised seat"*): the argument is THE
        # SEAT (`purview:<via>`), which the form reads off the binding (`Act.via`, structural like
        # the actor), so each answer is a fact about one seat and one subject. Neither is a rule
        # of this reader's: each ASKS the write gate's own predicate, so the precondition refuses
        # exactly what the gate would (`_req_confer`/`may_fill`'s one-owner shape, `CLAUDE.md` §8).
        if stem == "purview":
            # Ruling (4), `04:330`: the seat's purview reaches the place the subject is AT --
            # `place_of`, the one owner of *the rung a thing is at*. A thing with no place (a
            # Proposition) is reached by nothing, which `purview_reaches` answers `False`.
            seat = w.offices.get(arg)
            return UNKNOWN if seat is None else purview_reaches(w, seat, place_of(w, subject))
        if stem == "purview_or_occupation":
            # B23.04 (v14 f5 D-18; GOVERN-047): `purview`'s read OR the seat's faction occupies the subject where no direct hold needs the purview
            # (`place_seizable_by`, the one owner) -- `seize_place`'s authority, so the precondition admits what the effect and the gate would.
            seat = w.offices.get(arg)
            if seat is None:
                return UNKNOWN
            return purview_reaches(w, seat, place_of(w, subject)) or place_seizable_by(w, arg, subject) is not None
        if stem == "scope":
            # B24a.04 (CR-60): `purview`'s sibling over the seat's SCOPE -- `sits_over`, the bench's ground (`Office.scope_rung`, which a church seat holds wider
            # than its `rung`), the one test `judging_set` and `may_determine` ask. `open_case` asks it; `arrest`, `seize` and `issue` keep `purview`.
            seat = w.offices.get(arg)
            return UNKNOWN if seat is None else scope_reaches(w, seat, place_of(w, subject), subject)
        if stem == "command":
            # B21.20 (`16_PESSIMIST_FA_C` edit 2, A-22): MAY THE SEAT (`arg`) ORDER THE PERSON `subject` -- `purview`'s
            # dispatch over `commands`, the one owner. The actor is asked only by `may_revoke` inside it. UNKNOWN for a
            # seat that does not exist or a subject that is no person (`ID-5`). WORLD-ONLY (`data/requires.py`).
            return UNKNOWN if arg not in w.offices or subject not in w.persons else commands(w, self._actor, arg, subject)
        if stem == "bench":
            # `may_determine`, the `determination` basis whole: the seat is a judging seat the ACTOR
            # sits in, and its bench's ground holds the subject's home. Actor-relative through
            # `seat_hold`, which is why this reader holds the one actor it was built for.
            # v11 CR-35 (B21c.02): a matter docketed under a row disposing `hold` is judged by the gate's ELECTION arm instead
            # (`may_elect` of the seat its petition names), so the fold refuses what that arm would raise.
            if arg not in w.offices:
                return UNKNOWN
            elected = petitioned_seat(w, subject)
            if elected is not None:
                return may_elect(w, self._actor, arg, subject, w.offices[elected])
            row = docketed_row(w, subject)          # B24a.04: the authority of the row the matter is docketed under (None: a computed matter, asked none)
            # v17 M.D6: and he is where the court is: a judge who did not come is not on that bench.
            court = stored_court(w, subject)        # v19 COURT NAMED: a stored court is ruled by a seat that sits over it -- a duke's does not hear the King's case
            return (may_determine(w, self._actor, arg, subject, row["id"] if row is not None else None) and in_court(w, self._actor, court_of(w, subject))
                    and (court is None or sits_over(w, w.offices[arg], court)))
        if stem == "bench.size":
            # `determine`'s quorum, the LEFT side: how many persons sit on the bench for the
            # subject's place -- `judging_set`, the one owner of the bench (`H-32`). Distinct
            # PERSONS, the design's *"members of the bench"*; a seat held twice by one person is not
            # two members. A subject with no court has no bench to count: UNKNOWN, which refuses. v19 COURT (CRT-064): the court's ground, not where the accused stands -- on a road they stand nowhere.
            venue = court_of(w, subject)
            return UNKNOWN if venue is None else len(set(bench_present(w, judging_set(w, venue, subject), subject)))        # v17 M.D6: those of them who came
        if stem == "quorum":
            # The RIGHT side, a second read on the same subject: the fixture
            # `bench_quorum` (`H-161`), the stand-in for an arrangement's own `quorum:` until a
            # docketed matter maps to its arrangement row. The same for every subject today.
            return w.fixtures.get("bench_quorum")
        if stem in SENSITIVITY_STEMS:     # B10.59: `held_by`, `dispute` and `individual` are answered above, from the world
            # v9 PC-06 K-3 (`H-85`): `thread_sensitivity` and its gate, through
            # `person_q.OwnStateReader` -- the one answerer, which the person's own formation asks
            # too, so the fold and the person cannot read it apart. ⚠ BUILT ON THIS READER'S OWN
            # ACTOR, NOT ON THE CELL'S SUBJECT (`claim.held`'s precedent, above): the reader's
            # `subject == self._p.id` test then holds at the fold as on the person side, so a cell
            # naming another person (`of: subject`) reads UNKNOWN and refuses -- a person reads
            # nobody else's. An actor that is no person has no sensitivity: UNKNOWN, which refuses.
            p = w.persons.get(self._actor)
            return UNKNOWN if p is None else OwnStateReader(p, w.fixtures).read(subject, predicate)
        return UNKNOWN


# ---------------------------------------------------------------------------
# CP-T01-02 (B10-08): THE PRACTICE ADDEND -- doing well makes you better, for a while.
# ---------------------------------------------------------------------------

#: B22.13 (14-VM-B Edit 4): THE KINDS A LESSON LEAVES BEHIND THAT COUNT AS A GOOD RESULT FOR THE LEARNER -- `train`'s `Partial` emit (`verb_table.yaml`), read off its row and never spelt.
_LESSON_KINDS = frozenset(VERB_TABLE["train"].emits_at("Partial"))


def practice(w: World, p: Person, verb: str) -> int:
    """Whole dice `p` has earned in `verb`'s capability key from what he did: the number of his own acts in
    that key that resolved at Success or better in the last `practice_window` CLOSED seasons, divided by
    `practice_step` (floor), capped at `practice_cap`. A pool addend: `seam/wrappers/sigma.py` registers it.

    DERIVED FROM `w.log` AND STORES NOTHING (no field on any carrier). An Event reaches its act through
    `causing_act` (the first cause that resolves to an act) and carries the roll's `degree`; one act emits
    several Events, so the acts are counted by id, not the Events. The key is `VERB_CAPABILITY[verb]`, so
    `tell` and `speak` (`copying`) count toward each other; a verb that names no key has none to practise, and
    answers 0 (`research`, `surveil`, `examine` and `argue` name none until REM-30 lands their rows).
    "Success or better" is `DEGREE_STEP` at or above the `Success` band's, read off the ladder's owner.

    THE LESSON BRANCH (B22.13): a `train` that only PRACTISED (its Partial emit, `_LESSON_KINDS`) is a good result credited to the LEARNER, the
    lesson's `subject`, in the skill the act carried (`rosters.yaml: vocation_sourced`), never to its teacher; it is read by kind, since its band is below Success.

    ⚠ ONLY SEASONS BEFORE `w.tick` COUNT, so a pool is a function of the closed past: an act resolved earlier
    in THIS barrier does not raise the pool of one resolved later in it, so THIS ADDEND does not move between a
    choice and its roll (what else can, `odds_of` lists). The window is
    `[w.tick - practice_window, w.tick - 1]`.

    ⚠ A `conviction.moved` EVENT IS NEVER COUNTED: it names the scarring act in `causes` and carries the OBSERVER'S crisis band as `degree` (`resolve._drawn_crisis`), so
    credited here an observer's Success would raise the scarring actor's pool.

    ⚠ IT RAISES THE ACTOR'S POOL ONLY. `_opposition_of` reads the held key and never `faculty`, so the Ob
    against a practised person does not move. `practice_cap` 0 is the control and answers 0 before the log is
    read: the realm is then byte-equal to the tree without this reader. The three fixtures are assumptions
    (`H-245`, `H-246`, `H-247`); a step or window below 1 raises `Unspecified` (below)."""
    fx = w.fixtures
    cap = int(fx.get("practice_cap"))
    key = VERB_CAPABILITY.get(verb)
    if cap <= 0 or not key:
        return 0
    window, step = int(fx.get("practice_window")), int(fx.get("practice_step"))
    if window < 1 or step < 1:
        raise Unspecified(
            f"practice_window {window} / practice_step {step}", "CP-T01-02",
            needs="a window of at least one season and a step of at least one good result per die",
            law="ID-5 -- refuse, don't default: a zero step divides and a zero window is the arm off "
                "under another name, which is `practice_cap` 0's to say")
    return min(cap, len(practice_index(w).get((p.id, key), ())) // step)


def practice_index(w: World) -> dict:
    """`_practice_credits`, kept for the barrier under the tick and the window (it reads only seasons that are over, which nothing a barrier logs can add to). Inside a parallel map nothing may be built, so the driver asks for it before DELIBERATE;
    a caller that did not reads the log."""
    key = f"practice:{w.tick}:{w.fixtures.get('practice_window')}"
    built = w.barrier_cache_get(key)
    if built is not None:
        return built
    return _practice_credits(w) if w._in_parallel_map else w.cache_at_barrier(key, lambda: _practice_credits(w))


def _practice_credits(w: World) -> dict:
    """`{(person, capability key): the ids of the acts `practice` credits him}`, over the closed seasons of the window: `practice`'s one reading of the log, taken once a barrier
    instead of once a question. It reads only seasons before `w.tick`, so nothing a barrier does can change it."""
    first, good = w.tick - int(w.fixtures.get("practice_window")), DEGREE_STEP["Success"]
    lessons = _LESSON_KINDS                              # B22.13 (14-VM-B Edit 4): the lesson that did not take, read off `train`'s own Partial emit
    out: dict = {}
    for e in (*w.log.graded(), *(x for _, x in w.log.of_kinds(lessons) if x.degree is None)) if w.tick else ():
        if not first <= e.emitted_at < w.tick or e.kind == CONVICTION_MOVED:
            continue
        if e.kind in lessons:
            # THE LEARNER'S CREDIT, in the skill the causing act carried: the subject of the lesson, not its teacher.
            a = causing_act(w, e)
            if a is not None and (key := (a.payload or {}).get(VOCATION_SOURCED.get(a.verb))):
                out.setdefault(((a.payload or {}).get("subject"), key), set()).add(a.id)
            continue
        if DEGREE_STEP.get(e.degree, 0) < good:
            continue
        a = causing_act(w, e)
        if a is not None and VERB_CAPABILITY.get(a.verb):
            out.setdefault((a.actor, VERB_CAPABILITY[a.verb]), set()).add(a.id)
    return out


# ===========================================================================
# STRIFE: THE WORLD READING (CR-76, workplan v11 batch B11-S3; design home `proposals/2026-11-04-strife-flows/
# 00_MASTER.md` §4, §5, §7, reference only). World first, OWNING NOTHING AND STORING NOTHING (T-a; ED-IN-0225,
# R15: a derived reading is not an arc carrier): every function below recomputes from the Event log, the act
# store, the containment tree and the live tenures, takes no token, and has NO CONSUMER IN THE LOOP -- the
# harness (`harness/strife.py`'s reading block) and the tests read it. `04` §A.2 names four `queries/` members,
# so no `situation_q.py` is created; `04` §B.9: an Event has no actor, so the doer is reached only through
# `causes[]` into the act store (`state/attribution.py::actor_of`, `causing_act`).
#
# WHAT A MOVE IS HERE. An Event whose kind is in `rosters.yaml: strife_kinds` `opens` or `joins` (CR-75). It
# OPENS a strand when its kind is in `opens`, or by the world reading's side-aware and content openers below
# (`strife-01` §4, §6 rulings 4 and 5); a `joins` move attaches only to a strand it links to, and a `joins` move
# that links to none is ordinary civic life and is not a move of any flow.
# ===========================================================================

from ..data import affiliations as _aff
from .person_q import ABOUT_KEYS
from ..data.rosters import DEARTH_BEGAN, DEARTH_ENDED, HUNGER_BEGAN, HUNGER_ENDED
from ..data.rosters import ERA_CAPTIVE, ERA_CONDITIONS, ERA_HELD, ERA_TROUBLED, ERA_VACANT, FLOW_STAKE_CLASSES, FOREIGN_FACTION_IDS, RECORD_KIND_KEYS, STRAND_LINK_RULES, STRIFE_KINDS
from ..state.gate import TENURE_CLOSED
from ..state.containment import home_map
from ..state.gate import PERSON_DIED

# THE WORLD READING'S OPENERS BEYOND THE KIND LIST, one owner (`strife-01` §4, ratified with the kind list,
# ED-IN-0316). Each kind is a `joins` kind at the person reading; the world reading, which has the act, the verb
# and the side, opens on it in these cases only:
#   * a `march.declared` whose marching faction is a challenger (R) or an outside power (O) -- `side_against`;
#   * a `person.died` caused by one of `OPENING_DEATH_VERBS` (a lethal `fight`, KL or XE; an accepted duel, KL);
#   * the SECOND of a `CONTENT_OPENING_KINDS` kind on one matter (`_content_matter`): two claims on one seat, two
#     petitions on one matter (ruling 4: a lone claim or petition is civic life, the second is the movement).
# NOT BUILT, AND WHY (CR-76's named gap): ruling 5's burden opener, a `dispensation.issued` whose terms are a
# burden. `record_kinds: dispensation` keys `[terms, to, at]`; `terms` names a Person, a Record, a Rung or a
# Proposition, and none of the three keys tells a burden from a grant, so the opener rides CR-67 (B10-19: which
# taxes exist is its design and Jordan's content).
OPENING_MARCH_KIND = "march.declared"
OPENING_MARCH_VERB = "march"   # the verb whose act `march_side` reads
OPENING_DEATH_KIND = PERSON_DIED   # `state/gate.py`'s one spelling of the death kind
OPENING_DEATH_VERBS = frozenset({"fight", "accept"})
PETITION_RECORD_KIND = "petition"
# A-46 (B12a.05): the one `never` kind `flows_in` admits as a move, keyed (`_creed_released`): the vow-break a
# `release` of a creed `commit` earns (`verb_table.yaml: release` emits `commitment.ended` when an edge it closes is
# a `commit`). A head seat's release is already a move through `joins` (`tenure.closed`).
CREED_RELEASE_KIND = RELEASE_KIND
PEACE_ACCEPTED_KIND = "peace.accepted"   # BONDS/4: a war commit given up by accepting a peace
# What a petition is about: `person_q.ABOUT_KEYS`, the one owner of what a document is about (`_eff_petition`
# mints it from the act's `subject`). `.get`, so a lost row reaches `check_strife_openers`'s refusal, not a KeyError.
PETITION_MATTER_KEY = ABOUT_KEYS.get(PETITION_RECORD_KIND)


def _claimed_seat(rd, e, a) -> Optional[tuple]:
    """The SEAT a `succession.claimed` opens a `hold` on, else the act's `subject` operand."""
    seats = sorted(t.object for c in e.changes for t in [rd.tenures.get(c.subject)]
                   if t is not None and t.kind == "hold")
    if not seats and a is not None and isinstance(a.payload, dict):
        seats = [a.payload.get("subject")] if isinstance(a.payload.get("subject"), str) else []
    return (e.kind, seats[0]) if seats else None


def _petitioned_matter(rd, e, a) -> Optional[tuple]:
    """The `terms` of the `petition` Record a `petition.filed` minted (read from `Record.subject_matter`: an Event
    cannot say "same matter", `strife-01` §4)."""
    for c in e.changes:
        rec = rd.w.records.get(c.subject)
        if rec is not None and rec.kind == PETITION_RECORD_KIND and isinstance(rec.subject_matter, dict):
            m = rec.subject_matter.get(PETITION_MATTER_KEY)
            return (e.kind, m) if m is not None else None
    return None


# Each content-opening kind and how its matter is read (`_content_matter`).
_MATTER = {"succession.claimed": _claimed_seat, "petition.filed": _petitioned_matter}
CONTENT_OPENING_KINDS = tuple(_MATTER)
OPENS_KINDS = STRIFE_KINDS["opens"]
MOVE_KINDS = OPENS_KINDS | STRIFE_KINDS["joins"]
CONCLUDING_KINDS = STRIFE_KINDS["concludes"]
# B38.60 (`09_WR_B_draws_not_thresholds` edit 4): the drawn degrees a closing move may conclude its strand on. `concludes` kinds are only ELIGIBLE: an
# Event of one concludes a strand when the roll that resolved it (`Event.degree`) was a Success or an Overwhelming; a Partial leaves the strand open (a
# contested settlement, which a later act may reopen), a Failure is no terminal move, and a kind whose verb resolves with no roll (`degree` `None`)
# concludes nothing and is the verb owner's to make roll.
CONCLUDING_DEGREES = (DEGREE_LABEL[Degree.SUCCESS], DEGREE_LABEL[Degree.OVERWHELMING])
COVENANT_OFFERED_KIND = "covenant.offered"


def concludes_when_eligible(w: World, e) -> bool:
    """B38.60's ELIGIBILITY CLAUSE, THE ONE PREDICATE `flows_in` reads beside the drawn degree (`Move.terminal`): an Event of any kind other than `covenant.offered` is eligible as it stands; a `covenant.offered` is
    eligible only where the covenant Record its Event names (a `change` subject that is a Record) has `covenant_in_force` above 0 AT THE READING -- both parties hold a live `commit` on its terms. An offer
    nobody has accepted, or one a party has since released, is a tender and not a settlement, so it closes no strand. The harness's `terminal_for` is the kind-and-code test passed to `flows_in` and
    is not a second reading of this: the clause sits in `flows_in`, so every caller reads it. STATED LIMIT: strands and commitments are read live and stored nowhere, so the clause reads the
    commitments as they stand when asked, not as they stood when the offer was made (a strand reads concluded while the covenant holds and open again when a party releases). [ASSUMPTION; medium; Jordan to
    correct; revert: drop the clause (this function and its call in `flows_in`).]"""
    return e.kind != COVENANT_OFFERED_KIND or any(covenant_in_force(w, c.subject) > 0 for c in e.changes)
# Every kind a strand can open on in the world reading, one list: the `opens` kinds, then the openers above (the
# harness's route check reads it, so an opener added here cannot be left out of the check).
OPENING_KINDS = (*sorted(OPENS_KINDS), OPENING_MARCH_KIND, OPENING_DEATH_KIND, *CONTENT_OPENING_KINDS)


def check_strife_openers(joins, verb_table, record_keys) -> None:
    """REFUSED AT IMPORT, `Unspecified` (as `check_aim_rules`): every opener beyond `opens` is a `joins` kind, no
    content-opening kind (`CONTENT_OPENING_KINDS`) is also a concluding kind (`CONCLUDING_KINDS`: the claim that
    begins a movement ends nothing, B12a.05, A-45), every opener verb (`OPENING_MARCH_VERB`,
    `OPENING_DEATH_VERBS`) is a row of `verb_table`, and the `petition` record kind still keys
    `PETITION_MATTER_KEY`. Callable so a test can plant each refusal."""
    for k in OPENING_KINDS[len(OPENS_KINDS):]:
        if k not in joins:
            raise Unspecified(
                f"world reading opener {k!r} is not a `strife_kinds.joins` kind", "rosters.yaml -- strife_kinds",
                needs=f"{k!r} in `joins`, or the opener dropped", law="CR-75 -- the world reading opens on joins kinds only")
    for k in CONTENT_OPENING_KINDS:
        if k in CONCLUDING_KINDS:
            raise Unspecified(
                f"content-opening kind {k!r} is also a `strife_kinds.concludes` kind", "rosters.yaml -- strife_kinds",
                needs=f"{k!r} out of `concludes`", law="A-45 -- a content opener concludes nothing at the person reading")
    for v in (OPENING_MARCH_VERB, *sorted(OPENING_DEATH_VERBS)):
        if v not in verb_table:
            raise Unspecified(
                f"world reading opener verb {v!r} is not in verb_table.yaml", "verb_table.yaml",
                needs=f"a `{v}` row", law="CR-75 -- an opener verb is a verb the table declares")
    if PETITION_MATTER_KEY not in (record_keys.get(PETITION_RECORD_KIND) or ()):
        raise Unspecified(
            f"`record_kinds: {PETITION_RECORD_KIND}` no longer keys {PETITION_MATTER_KEY!r}", "rosters.yaml -- record_kinds",
            needs=f"{PETITION_MATTER_KEY!r} among the `{PETITION_RECORD_KIND}` keys",
            law="CR-75 -- the petition opener reads the matter off that key")


check_strife_openers(STRIFE_KINDS["joins"], VERB_TABLE, RECORD_KIND_KEYS)


def governors(w: World, rung: Optional[str]) -> list:
    """Factions governing `rung`, nearest first and without repeats: the faction of the live `hold` on each rung
    from `rung` up to the root (`ancestry` includes `rung` itself). THE SIDE READ'S ONE OWNER (`harness/strife.py`
    imports it): `world_q` may not import the harness, and two copies of the side
    rule would be `CLAUDE.md` §8's defect. NOT `governors_of`, which lists the PERSONS whose seat reaches a rung."""
    out: list = []
    for cur in ancestry(w, rung) if rung is not None else ():
        t = hold_force(w, cur)
        f = faction_holding(w, t.subject) if t is not None else None
        if f is not None and f not in out:
            out.append(f)
    return out


# THE SIDE LETTERS, one owner (`side_against` returns these and nothing else; `harness/strife_data.py` validates a
# signature's `attacker` against `SIDES`): the authority acting, a challenger, an outside (foreign) power.
SIDE_AUTHORITY = "A"
SIDE_CHALLENGER = "R"
SIDE_OUTSIDE = "O"
SIDES = (SIDE_AUTHORITY, SIDE_CHALLENGER, SIDE_OUTSIDE)
# The sides whose march opens a strand (the authority marching is not the trouble).
OPENING_MARCH_SIDES = frozenset({SIDE_CHALLENGER, SIDE_OUTSIDE})


def side_against(attacker: Optional[str], gov: list, foreign=FOREIGN_FACTION_IDS) -> Optional[str]:
    """`O` if `attacker` is a foreign faction (`foreign`, by default `rosters.yaml: foreign_factions`; a test may
    plant another set); else `A` if it is the nearest governor or a governor above
    it, `R` if it governs nothing in `gov`, `None` when there is no governor or no attacker to compare."""
    if attacker is None:
        return None
    if attacker in foreign:
        return SIDE_OUTSIDE
    if not gov:
        return None
    return SIDE_AUTHORITY if attacker in gov else SIDE_CHALLENGER


def march_side(w: World, a) -> Optional[str]:
    """The side of a `march` act against the governors of the rung it marches on, or `None` (not a march, or no
    side can be told). The act's `subject` operand is the rung marched on.
    A STATED LIMIT: the governors are read from the LIVE `hold` tenures at reading time, not at the march's
    tick, so a seizure after a march changes how the march reads (an `R` march can read `A` once the marcher
    holds the rung). The real fix is to read the holds as they stood at the Event's tick (the log tick)."""
    if a is None or a.verb != OPENING_MARCH_VERB:
        return None
    rung = a.payload.get("subject") if isinstance(a.payload, dict) else None
    return side_against(faction_of(w, a.actor), governors(w, rung))


REALM_KIND = RUNG_KINDS[-1]        # the top of the ordered `rung_kinds` roster: the era's one scope


def rung_ordinal(kind: str) -> int:
    """B11F2.02 (CR-104, D6): THE ONE POSITION OF A RUNG KIND IN THE ORDERED `rung_kinds` ROSTER, counted from the bottom: the lowest kind 1, the realm `len(RUNG_KINDS)`.
    The influence ordinal where a number is needed (CR-102) is this; `flow_capacity` counts from the top through it. No table from kind to weight."""
    return RUNG_KINDS.index(kind) + 1


def flow_capacity(kind: str) -> int:
    """How many flows a reading presents at a rung of `kind` (A1, R4, R5): position in `rung_kinds` read from the
    top, so realm 1, duchy 2, then each rung one more than the rung above ("n+1"). No second table. B11F2.02: counted through `rung_ordinal`, the one position."""
    return len(RUNG_KINDS) + 1 - rung_ordinal(kind)


def lowest_covering(ancestry_of, places) -> Optional[str]:
    """B11F2.02 (CR-104): THE ONE OWNER OF 'LOWEST COVERING RUNG' -- the first rung of the first place's ancestry that every non-`None` place's ancestry holds; `None` where there is
    no place. `ancestry_of(rung id) -> sequence` is the walk up from a rung, the rung itself first (`state/containment.py::ancestry`, or a reading's cached copy of it), so
    `Strand.rung` (`_StrifeReading.lowest_covering`) and `faction_q.influence_rung` cover by one rule."""
    first, common = None, None
    for p in places:
        if p is None:
            continue
        a = ancestry_of(p)
        if first is None:
            first, common = a, set(a)
        else:
            common &= set(a)
    return next((r for r in first if r in common), None) if first is not None else None


# B38.62 (`30_WR_C` commit 1a): how many of a strand's LAST moves a joining move may share a referent with, besides its subject. The study's own window for a
# windowed link, inherited and not fitted (`harness/strife.py::LINK_WINDOW` is this name).
STRAND_RECENT = 3  # [JUSTIFIED: the study's window for a windowed link, inherited, not fitted]


def link_rule(w: World) -> str:
    """WHICH LINKING RULE THE READINGS USE: `Fixtures strand_links`, a member of `rosters.yaml: strand_link_rules` (`all`, the control; `subject_recent`),
    refused outside it. Read once per reading by `flows_in` and `flows_known`."""
    rule = w.fixtures.get("strand_links")
    require_member(rule, STRAND_LINK_RULES, f"strand link rule {rule!r} is not in the roster", "B38.62", law="rosters.yaml -- strand_link_rules")
    return rule


class Move(NamedTuple):
    """One strife move as a reading reads it. `index` is its position in claim order (the log's, or his landing
    order's among his move claims)."""
    event: str
    index: int
    kind: str
    doer: Optional[str]
    referents: frozenset   # what it names, the realm rung never among them (linking never passes through it)
    place: Optional[str]   # the lowest rung covering its referents, else its doer's place (set by `_strand_of`)
    opens: bool
    terminal: bool


class Strand(NamedTuple):
    """A connected chain of moves (A9). IDENTITY: the Event id of its EARLIEST move (`moves[0]`, claim order), so
    a strand read twice from one log is the same strand, and two strands merged by a later linking move keep the
    older one's id. `moves[0]` need not be the move it opened on (`opens`): a content opener's pulled prior is
    placed by its index and can be the earliest move, and so a strand read before and after the content opener
    landed can carry two ids (a stated limit). The kind it opened on is its first `opens` move's kind."""
    id: str
    rung: Optional[str]    # the lowest rung covering its moves' places: its stakes
    moves: tuple
    referents: frozenset
    parties: frozenset     # the persons among its referents, and its doers
    subject: frozenset = frozenset()   # B38.62: what it is ABOUT, the referents of its opening moves (`_Chain.take`, `mv.opens`); a non-opening move that joins never changes it


class Era(NamedTuple):
    """THE ERA (B38.57; v17 S4): a named stretch of the realm, a SCOPE over the strand moves between two turns, not a connected
    component (R4, R11). Its rung is the realm. The realm is at peace or it is not (`_peace_cuts`); nothing else cuts an era, and there is
    always one, the first opening at the built realm (`opened_by` `None`)."""
    id: str                # the Event id of its first move, else of the Event that opened it, else `ERA_BUILT`
    moves: tuple
    strands: tuple         # ids of the strands with a move inside it
    concluded: bool        # a turn ended it (`closed_by`); the last era reads `False`
    rule: tuple = ()       # `(standing, holder)`: a `rosters.yaml: era_rule_standings` member and the head seat's holder as the replay stood at its end
    conditions: tuple = () # the `rosters.yaml: era_conditions` kinds of `troubles` that stood at any point inside it, in roster order (never `hunger`)
    opened_by: Optional[str] = None   # the Event id it is dated to; `None` for the first
    closed_by: Optional[str] = None   # the Event id the next era is dated to; `None` while it stands
    name: str = "peace"    # an `ERA_NAMES` member; it decides nothing
    begins: float = -1.0   # the log position it starts at: half past `opened_by`'s for a peace, whose dating Event is the old era's last


#: v17 S4: the names a stretch may take (`telling.yaml: era_names` holds a row for each).
ERA_WAR, ERA_PEACE, ERA_CHANGE = "war", "peace", "change"
ERA_NAMES = (ERA_WAR, ERA_PEACE, ERA_CHANGE)


class Flows(NamedTuple):
    strands: tuple
    eras: tuple


class _StrifeReading:
    """One reading's memo of the containment walk and the tenure index, each built on first use. A local of a
    reading's call, dropped with it: nothing is stored on the World (T-a)."""

    def __init__(self, w: World):
        self.w = w
        self.realm = frozenset(r for r, g in w.rungs.items() if g.kind == REALM_KIND)
        self._anc: dict = {}
        self.memo: dict = {}           # what `ERA_CONDITION_READERS` carry from one Event to the next (B38.59): a local of the reading, as the rest

    def once(self, name: str, key, read: Callable):
        """`read(self, key)`, asked once in this reading: the World does not change under one, and the log holds hundreds of Events that ask the same of the same town."""
        got = self.memo.setdefault(("once", name), {})
        if key not in got:
            got[key] = read(self, key)
        return got[key]

    @functools.cached_property
    def homes(self) -> dict:
        return home_map(self.w)

    @functools.cached_property
    def tenures(self) -> dict:
        return {t.id: t for t in self.w.tenures}

    @functools.cached_property
    def hold_moves(self) -> dict:
        """`{held id: [(log position, the hold that Event ended, or `None`)]}`, in log order. Read off the Tenures and NOT the receipt's `field`: one write names one field, so the
        edge a taking opens says `until` too. That edge is the first a taking or hand-over names (`_take_hold`'s order); any other hold an Event names is one it ended, if it has ended."""
        out: dict = {}
        for i, x in self.w.log.naming(t.id for t in self.tenures.values() if t.kind == "hold"):
            here: dict = {}
            for k, t in enumerate(self.tenures.get(c.subject) for c in x.changes):
                if t is None or t.kind != "hold":
                    continue
                if k == 0 and x.kind in (SEIZED_KIND, *HANDED_KINDS):
                    here[t.object] = None
                elif t.until is not None:
                    here[t.object] = t
            for held, ended in here.items():
                out.setdefault(held, []).append((i, ended))
        return out

    @functools.cached_property
    def head_seat(self) -> Optional[str]:
        """`realm_head_seat`, read once for the reading (B38.57)."""
        return realm_head_seat(self.w)

    @functools.cached_property
    def prisoners(self) -> frozenset:
        """B27.03: the persons who are the SUBJECT of a restraint edge (`RESTRAINT_KINDS`), ever -- a kind and a subject never change, so no liveness is read (`open_referents_known`)."""
        return frozenset(t.subject for t in self.tenures.values() if t.kind in RESTRAINT_KINDS)

    def ancestry(self, r: str) -> tuple:
        a = self._anc.get(r)
        if a is None:
            a = self._anc[r] = tuple(ancestry(self.w, r))
        return a

    def parent(self, r: str) -> Optional[str]:
        if r not in self.w.rungs:
            return None
        a = self.ancestry(r)
        return a[1] if len(a) > 1 and a[1] not in self.realm else None

    def place(self, x: Optional[str], known_only: bool = False) -> Optional[str]:
        """An office by `Office.rung`; else, for the world reading, `place_of`. `known_only` is the person
        reading's place: CONTAINMENT REFERENTS ONLY -- a person by `home_map`, an office, a rung as itself. A
        record, a site or a date has no place there (`None`): `place_of` reads a record's live holder, a site's
        rung and a date's venue, world state that moves with no claim landing, and writes a TRACE row. A PERSON
        moves with no claim landing too: `home_map` is his live home, so his place follows him when he travels
        (a stated limit, the CR-77 header's `[ASSUMPTION]`; revert: `None` for a person here)."""
        if x is None:
            return None
        if known_only and x in self.w.persons:
            return self.homes.get(x)
        if x in self.w.offices:
            return self.w.offices[x].rung
        if known_only:
            return x if x in self.w.rungs else None
        return place_of(self.w, x, self.homes)

    def lowest_covering(self, places) -> Optional[str]:
        return lowest_covering(self.ancestry, places)


def _move_referents(rd: _StrifeReading, e, a) -> frozenset:
    """What a move NAMES: each change's subject, what a document is about (its `person_q.ABOUT_KEYS` key, only
    for a kind that has one), and the causing act's `subject` operand (a
    `march.declared` writes nothing, so its target is read off the act). The realm rung is dropped: linking
    never passes through it. A Tenure's own id is read as its two ends, the holder and the held, FOR EVERY
    TENURE KIND -- wider than H-71's reading, which `epistemic.py` scopes to `hold` (the deposit rule reads any
    other edge by its own id), so the world reading links through a `detain` or a `commit` edge's ends where a
    witness's claims do not. An office is a referent like any other, the crown's included: its `Office.rung` is
    the realm, which is dropped, but the office id is kept, so two moves naming the crown's seat link where two
    naming the realm rung do not `[ASSUMPTION; medium; Jordan to correct]`."""
    out: set = set()
    for c in e.changes:
        s = c.subject
        if not s:
            continue
        t = rd.tenures.get(s)
        if t is not None:
            out.update((t.subject, t.object))
            continue
        out.add(s)
        rec = rd.w.records.get(s)
        about = ABOUT_KEYS.get(rec.kind) if rec is not None else None
        if about is not None and isinstance(rec.subject_matter, dict) and isinstance(rec.subject_matter.get(about), str):
            out.add(rec.subject_matter[about])
    pay = a.payload if a is not None else None
    subj = pay.get("subject") if isinstance(pay, dict) else None
    if isinstance(subj, str):
        out.add(subj)
    return frozenset(out - rd.realm)


def _content_matter(rd: _StrifeReading, e, a=None) -> Optional[tuple]:
    """`(kind, matter)` for a content-opening kind (`CONTENT_OPENING_KINDS`, each read by its `_MATTER` reader),
    else `None`."""
    read = _MATTER.get(e.kind)
    return read(rd, e, a) if read is not None else None


def _creed_released(rd: _StrifeReading, e) -> bool:
    """A-46: is `e` a `commitment.ended` whose closed edge is a `commit` to a faction's creed Proposition
    (`faction_props`, B21b.05: an emerged creed too)? The closed edge is the Tenure a change of `e` names on `until` (what `_eff_release`
    writes); the key is that edge's kind and object, never the releaser's id. A `commit` to any other Proposition
    (a cause, a war) is a routine release and no move."""
    if e.kind != CREED_RELEASE_KIND:
        return False
    for c in e.changes:
        t = rd.tenures.get(c.subject)
        if c.field == "until" and t is not None and t.kind == "commit" and t.object in faction_props(rd.w):
            return True
    return False


def _parents(rd: _StrifeReading, refs) -> set:
    """The rungs one step above `refs` (`_StrifeReading.parent`), the realm never among them."""
    return {p for p in (rd.parent(r) for r in refs) if p is not None}


class _Chain:
    """A strand while a reading builds it: its moves and the three sets `_links` reads. A local of the call."""

    def __init__(self):
        self.moves: list = []
        self.refs: set = set()
        self.parents: set = set()
        self.doers: set = set()
        self.openers: set = set()      # the doers of its opening moves (`opened_by`)
        self.subject: set = set()      # B38.62: the referents of its opening moves, and the rungs one step above them
        self.subject_parents: set = set()

    def take(self, rd: "_StrifeReading", mv: Move) -> None:
        self.moves.append(mv)
        self.refs |= mv.referents
        self.parents |= _parents(rd, mv.referents)
        if mv.opens:
            self.subject |= mv.referents
            self.subject_parents |= _parents(rd, mv.referents)
        if mv.doer is not None:
            self.doers.add(mv.doer)
            if mv.opens:
                self.openers.add(mv.doer)

    def recent(self, n: int) -> set:
        """The referents of its last `n` moves by `index` (B38.62)."""
        return set().union(*(m.referents for m in sorted(self.moves, key=lambda m: m.index)[-n:]))

    def opened_by(self, doer: str) -> bool:
        """True when `doer` did one of the chain's opening moves (A-45: the same-doer link is bounded by it)."""
        return doer in self.openers

    def absorb(self, other: "_Chain") -> None:
        self.moves += other.moves
        self.refs |= other.refs
        self.parents |= other.parents
        self.doers |= other.doers
        self.openers |= other.openers
        self.subject |= other.subject
        self.subject_parents |= other.subject_parents


def _links(m: Move, up: set, s: _Chain, rule: str) -> bool:
    """`strife-00` §4's linking rule (A9), ONE OWNER FOR BOTH READINGS: a shared referent; a referent the parent
    or child of one of the strand's, one rung step apart (`up` is the move's `_parents`, read once per move by the
    caller); or the same doer (`Move.doer`), bounded (A-45): the doer must have opened the strand, or the move must
    itself be an opener. Never through the
    realm rung (it is in no referent set and no parent set); never by who holds a rung (no holder is read).
    THE SAME-DOER CLAUSE READS `Move.doer` AND NOTHING ELSE; who fills it decides what it reaches. The world
    reading fills it from the act store (`causing_act(...).actor`, `actor_of`'s body), so there it links any two
    deeds of one doer. The person reading (`flows_known`) fills it from `Claim.doer`, which is only ever the
    holder's own id on his own act's deposits, so there the clause reduces to the one person-side remnant, two
    of his own deeds, and reaches no act store (`04` §B.9). No parameter is needed to drop it. A witness's
    claims of two acts by one stranger still link, through the SHARED-REFERENT clause: each act-caused Event's
    deposit names its actor, so both claims carry the actor's id as a referent -- a lawful same-doer effect
    from what he saw, not a read of the act store.

    B38.62 (`30_WR_C` 1a, `rule`): at `all` the clauses above are the rule, every referent the strand has ever named; at `subject_recent` a move
    links when it shares a referent with the strand's SUBJECT (the referents of its opening moves) or one rung step from it, or with one of its last
    `STRAND_RECENT` moves, so a referent named once long ago no longer merges two strands; the same-doer clause is unchanged.
    `[ASSUMPTION; medium; Jordan to correct; revert: `strand_links: all`]`."""
    if rule == "all":
        if m.referents & s.refs or up & s.refs or m.referents & s.parents:
            return True
    else:
        near = s.subject | s.recent(STRAND_RECENT)
        if m.referents & near or up & near or m.referents & s.subject_parents:
            return True
    return m.doer is not None and m.doer in s.doers and (m.kind in OPENS_KINDS or s.opened_by(m.doer))


def _merge(live: list, s0: _Chain, others) -> _Chain:
    """Absorb each of `others` into `s0` and drop it from `live`."""
    for s in others:
        s0.absorb(s)
        live.remove(s)
    return s0


def _attach(rd: _StrifeReading, live: list, m: Move, rule: str) -> Optional[_Chain]:
    """THE LINKING STEP, one owner for both readings: the chain `m` belongs to, or `None`. A move linking to one or
    more live chains joins them (merged into the oldest, `_merge`) and that one is returned; a move linking to
    none starts a new chain only if it opens (`m.opens`), else `None`. The caller takes the move into the chain
    (`_Chain.take`), so the world reading can take a content opener's earlier moves with it."""
    up = _parents(rd, m.referents)
    hit = [s for s in live if _links(m, up, s, rule)]
    if hit:
        return _merge(live, hit[0], hit[1:])
    if not m.opens:
        return None
    s0 = _Chain()
    live.append(s0)
    return s0


def _parties(w: World, referents, doers) -> frozenset:
    """The persons among `referents`, and the doers (a `None` doer is no one)."""
    return frozenset({r for r in referents if r in w.persons} | {d for d in doers if d is not None})


def _move_place(rd: _StrifeReading, m: Move, known_only: bool = False) -> Optional[str]:
    """The lowest rung covering a move's referents, else its doer's place (`_StrifeReading.place`)."""
    return rd.lowest_covering(rd.place(r, known_only) for r in m.referents) or rd.place(m.doer, known_only)


def _strand_of(rd: _StrifeReading, s: _Chain, known_only: bool = False) -> Strand:
    """A built chain as a `Strand`, its moves placed (`_move_place`) and in claim order."""
    moves = tuple(sorted((m._replace(place=_move_place(rd, m, known_only)) for m in s.moves),
                         key=lambda m: m.index))
    return Strand(moves[0].event, rd.lowest_covering(m.place for m in moves), moves, frozenset(s.refs),
                  _parties(rd.w, s.refs, s.doers), frozenset(s.subject))


def default_terminal(e, a) -> bool:
    """The kind-level terminal test: a kind every code of which is terminal (`strife_kinds.concludes`, CR-75).
    The harness passes the code-level test (`harness/strife.py`), which knows a field outcome's, a march's and a
    death's code through the verb and side; this module may not import the registry that holds the codes."""
    return e.kind in CONCLUDING_KINDS


def restraint_openers(w: World) -> dict:
    """`{Tenure id: (the restraint Tenure, the Event that opened it)}` for every `detain` and `ban` the store still carries, live or ended:
    the first Event in the log that names it and does not end it. A dead person's tenures are gone, so theirs are not listed (the store's limit);
    a `ban` a `revoke` writes rides no Event (`_eff_revoke`), so it is listed by no opening and holds nothing open."""
    held = {t.id: t for t in w.tenures if t.kind in RESTRAINT_KINDS}
    out: dict = {}
    for _, e in w.log.naming(held):
        for c in e.changes:
            if c.subject in held and c.subject not in out and c.field != "until":
                out[c.subject] = (held[c.subject], e)
    return out


def open_referents(w: World, parties, referents, moves: frozenset = frozenset()) -> list:
    """What keeps a flow open (`strife-00` §4, A10; S3d), each as a tuple: a live `detain` or `ban` THAT THE FLOW'S OWN ACTS MADE (`moves` are its
    Events: the restraint was opened by one of them), a pair of the parties' factions `at_war`, a referent `docketed`. A restraint from any other
    cause holds nothing open. Read from the world AS IT STANDS AT THE READING -- each owner reads live state only (the docket keeps no history),
    so a past era is judged by today's restraints. Empty means no open referent remains."""
    out: list = []
    if moves and any(t.kind in RESTRAINT_KINDS and t.live for t in w.tenures):
        out = sorted({(t.kind, t.subject) for t, e in restraint_openers(w).values() if t.live and e.id in moves})
    factions = faction_props(w)
    facs = sorted({f for f in (faction_of(w, x) if x in w.persons else
                               (x if x in factions and x in w.propositions else None)
                               for x in set(parties) | set(referents)) if f is not None})
    for i, fa in enumerate(facs):
        for fb in facs[i + 1:]:
            if at_war(w, fa, fb):
                out.append(("at_war", fa, fb))
    for r in sorted(referents):
        if docketed(w, r):
            out.append(("docketed", r))
    return out


def _deaths(w: World) -> dict:
    """`{person id: (log position, the Event that named their death)}`."""
    return {c.subject: (i, e) for i, e in w.log.of_kinds((PERSON_DIED,)) for c in e.changes if c.subject not in w.persons}


def _wiped_out(w: World, side, deaths: dict, against=frozenset()) -> bool:
    """A SIDE WITH NOBODY LEFT (S3d): it names someone, every one of them is dead (`deaths`), and nobody carries them on, which is a living
    person's (never one of those `against` them) `kin` edge naming the dead that stood at the death (`remove_person` closes it in that season; one released earlier is forfeit,
    `heir_of`'s rule). STATED LIMITS: only kin carry a person (no successor of a seat, and no faction: a dead person's `commit` edges leave with them), and a
    faction is never read as wiped out, for the same reason."""
    if not side or any(x not in deaths for x in side):
        return False
    return not any(t.kind == "kin" and t.object in side and (t.until is None or t.until >= deaths[t.object][1].emitted_at)
                   for p in w.persons.values() if p.id not in against for t in p.tenures)


def _quarrel_sides(w: World, strand: Strand) -> tuple:
    """THE TWO SIDES OF A QUARREL, read off its FIRST opening move: who did it, and the persons (living or gone) it names besides them. A later
    blow struck back changes no side. Empty where the strand has no opening move with a doer."""
    first = next((m for m in strand.moves if m.opens and m.doer is not None), None)
    if first is None:
        return (frozenset(), frozenset())
    mine = frozenset((first.doer,))
    others = frozenset(r for r in first.referents
                       if r in w.persons or not (r in w.offices or r in w.records or (r in w.rungs and w.rungs[r].kind != "person"))) - mine
    return mine, others


def strand_wiped_out(w: World, strand: Strand) -> Optional[tuple]:
    """`(log position, Event)` of the first death that left one side of the quarrel with nobody (`_wiped_out`, `_quarrel_sides`) with no opening
    move after it (a later one reopens), or `None`. Cheap where both sides have someone alive: the log is scanned for deaths only when an id named
    is in no store."""
    mine, others = _quarrel_sides(w, strand)
    if not any(side and all(x not in w.persons for x in side) for side in (mine, others)):
        return None
    deaths = _deaths(w)
    ends = []
    for side, against in ((mine, others), (others, mine)):
        dead = frozenset(x for x in side if x in deaths or x in w.persons)   # an id in neither is nobody (a dead man's Tenure, a Site)
        if dead and _wiped_out(w, dead, deaths, against):
            ends.append(max((deaths[x] for x in dead), key=lambda d: d[0]))
    open_after = [m.index for m in strand.moves if m.opens]
    ends = [e for e in ends if not any(i > e[0] for i in open_after)]
    return min(ends, key=lambda d: d[0]) if ends else None


def _latest_move(strand: Strand) -> Move:
    """The strand's latest move that bears on whether it is over: letting a prisoner go (`KNOWN_RESTRAINT_ENDED_KINDS`) settles nothing and
    reopens nothing (S3d: releasing the captive is how a settled quarrel closes)."""
    return next((m for m in reversed(strand.moves) if m.terminal or m.kind not in KNOWN_RESTRAINT_ENDED_KINDS), strand.moves[-1])


def strand_closing(w: World, strand: Strand) -> Optional[Event]:
    """The Event that closed a concluded strand, for dating it: the terminal move that settled it, else the death that left a side with
    nobody (`strand_wiped_out`) where that came first."""
    last = _latest_move(strand)
    wiped = strand_wiped_out(w, strand)
    if wiped is not None and (not last.terminal or wiped[0] < last.index):
        return wiped[1]
    return next((e for e in w.log if e.id == last.event), None)


def _own_moves(w: World, strand: Strand) -> frozenset:
    """`strand`'s own acts for the restraint test (S3d): its moves, and any taking by force (`person.captured`) between its two sides since it
    opened, which is no move (`rosters.yaml`) `[ASSUMPTION; Jordan to correct: any capture between the sides, not only one on a field]`."""
    moves = _move_events(strand)
    mine, others = _quarrel_sides(w, strand)
    if not mine or not others or not any(t.kind == DETAIN_KIND and t.live and t.subject in mine | others for t in w.tenures):
        return moves
    start = strand.moves[0].index
    takings, openers = set(), restraint_openers(w)
    for i, e in w.log.of_kinds((CAPTURED_KIND, TAKEN_KIND)):
        if i < start:
            continue
        a = causing_act(w, e)
        held = {t.subject for t, opened in openers.values() if opened.id == e.id}
        if e.kind == TAKEN_KIND:           # a field's: the captor is the seat that holds them, never the act's marcher
            captors = {t.id: seat_faction(w, t.object) for t, opened in openers.values() if opened.id == e.id}
            sides = [(mine, others), (others, mine)]
            if any(t.subject in side and captors[t.id] in {faction_of(w, p) for p in other}
                   for t, opened in openers.values() if opened.id == e.id for side, other in sides):
                takings.add(e.id)
        elif a is not None and ((a.actor in mine and held & others) or (a.actor in others and held & mine)):
            takings.add(e.id)
    return moves | takings


def _move_events(strand: Strand) -> frozenset:
    return frozenset(m.event for m in strand.moves)


def _concluded(strand: Strand, open_fn: Callable) -> bool:
    """`strife-00` §4 rule (b) (A10), ONE OWNER FOR BOTH READINGS: a strand is concluded while its LATEST move is
    terminal and no open referent remains (`open_fn()`, asked only then, is empty); a later conflict move reopens
    it (it is then the latest). Never on its own opening move: a strand of one move is open whatever that move is."""
    if len(strand.moves) < 2 or not _latest_move(strand).terminal:
        return False
    return not open_fn()


def concluded(w: World, strand: Strand) -> bool:
    """Rule (b) (`_concluded`) over a strand of the world reading, against `open_referents`; or one of its sides has nobody left (`strand_wiped_out`,
    which ends it with no terminal move `[ASSUMPTION; Jordan to correct]`)."""
    return strand_wiped_out(w, strand) is not None or _concluded(strand, lambda: open_referents(w, strand.parties, strand.referents, _own_moves(w, strand)))


def flows_in(w: World, terminal: Optional[Callable] = None) -> Flows:
    """THE WORLD READING (`strife-00` §4, §5): the strands in the log, and the eras over them. `terminal(e, a)`
    says whether an Event (with its causing act, or `None`) is a terminal move; default `default_terminal`.

    STRANDS. Moves are read in log order; a move is an Event of a `MOVE_KINDS` kind, or a creed's release
    (`_creed_released`, A-46: a `commitment.ended` closing a `commit` to a faction's creed). A move linking to one or more strands joins them (merged, the oldest id
    kept: new events fold into existing flows, R3); a move linking to none starts a strand only if it opens one.
    A content opener's earlier same-matter moves that no strand holds are taken into the strand it opens (the
    first petition belongs to the movement the second makes), whether the opener started a strand or linked to
    one; and every other strand a taken earlier move links to is merged in, as `_attach` merges for the move
    itself. An OPENING move (by kind, by side, by death verb or by content), and each earlier move a content
    opener takes, is never terminal, though its kind may be in `concludes` (two petitions start the movement;
    neither ends it). An authority's march (side A) does not open and stays terminal where its code is. A strand is read at the lowest rung
    covering its moves (it zooms).

    A STATED LIMIT: a march's side (`march_side`) and every referent's parent (`_StrifeReading.parent`) are read
    from the LIVE tenures at reading time, not as they stood at the move's tick, so a seizure after a march
    changes how the march reads (whether it opens, what it links to). The real fix is a read at the log tick.

    THE ERA. Cut by `_eras` (B38.57, v17 S4): the peace rule over `troubles`; the strand moves under the realm
    fall in the era they stand in. `Flows.eras` is that reading; the old rule (a first move opens an era, a realm terminal concludes it) is gone."""
    rd = _StrifeReading(w)
    strands = _world_strands(w, rd, terminal)
    return Flows(strands, _eras(w, rd, strands))


def _world_strands(w: World, rd: _StrifeReading, terminal: Optional[Callable] = None) -> tuple:
    """`flows_in`'s strands alone, in first-move order: what `troubles` reads, since the eras are cut off `troubles` (v17 S4)."""
    term = terminal or default_terminal
    rule = link_rule(w)
    live: list = []
    held: set = set()
    earlier: dict = {}
    for i, e in enumerate(w.log):
        if e.kind not in MOVE_KINDS and (e.kind != CREED_RELEASE_KIND or not _creed_released(rd, e)):     # the kind first: no call for the rest
            continue
        a = causing_act(w, e)
        refs = _move_referents(rd, e, a)
        opens = (e.kind in OPENS_KINDS
                 or (e.kind == OPENING_MARCH_KIND and march_side(w, a) in OPENING_MARCH_SIDES)
                 or (e.kind == OPENING_DEATH_KIND and a is not None and a.verb in OPENING_DEATH_VERBS))
        matter = _content_matter(rd, e, a)
        prior = earlier.setdefault(matter, []) if matter is not None else None
        content_opens = bool(prior)
        opening = opens or content_opens
        m = Move(e.id, i, e.kind, a.actor if a is not None else None, refs, None, opening,
                 bool(term(e, a)) and not opening and e.degree in CONCLUDING_DEGREES and concludes_when_eligible(w, e))
        s0 = _attach(rd, live, m, rule)
        if s0 is None:
            if prior is not None:
                prior.append(m)
            continue
        # a pulled prior is one of the movement's opening moves, so never terminal (its kind is in `concludes`)
        pulled = [p._replace(terminal=False) for p in prior if p.event not in held] if content_opens else []
        for mv in [m] + pulled:
            s0.take(rd, mv)
            held.add(mv.event)
        for p in pulled:
            up = _parents(rd, p.referents)
            _merge(live, s0, [s for s in live if s is not s0 and _links(p, up, s, rule)])
        if prior is not None:
            prior.append(m)
    return tuple(sorted((_strand_of(rd, s) for s in live), key=lambda s: s.moves[0].index))


# The opened twin of `state/gate.py::TENURE_CLOSED` (the gate spells only the closing kind), and the custody kinds a rule turn reads.
TENURE_OPENED = "tenure.opened"
# A SEAT IS TAKEN BY AN OPENING (`confer`'s `tenure.opened`) OR BY AN HEIR'S CLAIM (`_eff_succeed` opens its `hold` under `succession.claimed`, never `tenure.opened`).
SEAT_OPENING_KINDS = (TENURE_OPENED, "succession.claimed")
ARREST_KIND, DETENTION_ENDED_KIND = "arrest.made", "detention.ended"
CAPTURED_KIND = "person.captured"
TAKEN_KIND = "person.taken"        # WOUNDS: a prisoner of a lost field (`loop/effects_combat.py::TAKEN`)
ERA_BUILT = "era@built"            # the id of the first era while it holds no move (every other id is an Event's)


class Turn(NamedTuple):
    """One turn of the era: the Event that turned it, its log position, WHAT turned (`"rule"` or an `era_conditions` member), and the value
    before and after (`(standing, holder)` for the rule; a `bool` for a condition, `True` standing)."""
    event: str
    index: int
    fact: str
    before: object
    after: object


def realm_head_seat(w: World) -> Optional[str]:
    """THE HEAD SEAT OF THE FACTION THAT RULES THE REALM, as an Office id, or `None`. The faction that holds the realm rung
    (`governing_hold`, then `faction_holding`) reads its seat off `HEAD_SEAT`, the roster `faction_q.head` reads; where the realm rung
    is unheld (the built realm: its King holds `off_king`, no rung) the sovereign's faction answers (`person_q.SOVEREIGN_FACTION`).
    The seat is read from the live tenures once per reading; who holds it is not (`_rule_replay`). `[ASSUMPTION; medium; Jordan to
    correct; revert: the realm-rung hold only, which reads `None` in the built realm]`: the source reads the realm-rung hold alone."""
    realm = sorted(r for r, g in w.rungs.items() if g.kind == REALM_KIND)
    t = governing_hold(w, realm[0]) if realm else None
    if t is None:
        return HEAD_SEAT.get(SOVEREIGN_FACTION)
    return HEAD_SEAT.get(FACTION_BY_PROP.get(faction_holding(w, t.subject)))      # a holder of no rostered faction has no head seat to read


def _seat_named(rd: _StrifeReading, e, seat: str) -> tuple:
    """`(named, tenure)`: whether `e` has a change naming `seat` (a death's `Subject.seat` receipt) or a `hold` Tenure on it, and that Tenure."""
    named, held = False, None
    for c in e.changes:
        named = named or c.subject == seat
        t = rd.tenures.get(c.subject)
        if t is not None and t.kind == "hold" and t.object == seat:
            named, held = True, t
    return named, held


def _rule_replay(w: World, rd: _StrifeReading, seat: Optional[str] = None) -> tuple:
    """`((standing, holder), [Turn, ...])`: the head seat's rule as the LOG says it stood at the start, and each turn of it, by one replay (the
    holder is a local; the Tenures an Event names are read from the live store, so a holder who has since DIED is not found (`state/world.py` drops a dead person's tenures): A STATED LIMIT: a missed rule turn is missed by the era's `rule` and by a peace's count of changes of hand). A turn is an Event of `tenure.opened` or `tenure.closed` naming the seat, or an `arrest.made` /
    `detention.ended` whose `detain` edge's subject is the seat's holder at that point of the replay; a closing and an opening of one act
    (a conferral) are ONE turn, at the later Event. The start is the seat's `hold` Tenure no log Event opened, else vacant, else, when the
    first Event on the seat is a closing, a holder the log never names. `[ASSUMPTION; medium; Jordan to correct; revert: rule turns on
    tenure Events only]` for the two custody kinds. A-86's conversion turn is B38.17's (`creed_bodies`) and not built here."""
    seat = seat or realm_head_seat(w)
    if seat is None:
        return (ERA_VACANT, None), []
    seen = {c.subject for e in w.log if e.kind in SEAT_OPENING_KINDS for c in e.changes}
    built = min((t for t in rd.tenures.values() if t.kind == "hold" and t.object == seat and t.id not in seen),
                key=lambda t: (t.since, t.id), default=None)
    first = next((e.kind for e in w.log if e.kind in (*SEAT_OPENING_KINDS, TENURE_CLOSED) and _seat_named(rd, e, seat)[0]), None)
    holder, held, captive = (built.subject if built is not None else None), built is not None or first == TENURE_CLOSED, False

    def standing() -> tuple:
        return (ERA_VACANT if not held else ERA_CAPTIVE if captive else ERA_HELD), holder

    start = before = standing()
    turns: list = []
    last = None
    for i, e in enumerate(w.log):
        if e.kind in (*SEAT_OPENING_KINDS, TENURE_CLOSED):
            named, t = _seat_named(rd, e, seat)
            if not named:
                continue
            if e.kind == TENURE_CLOSED and t is not None and holder is not None and t.subject != holder:
                continue                                     # the closing of a hold the replay's holder does not hold (a conferral's displaced one, named after the new opening)
            held, captive = e.kind != TENURE_CLOSED, False
            holder = t.subject if held and t is not None else None
        elif e.kind in (ARREST_KIND, DETENTION_ENDED_KIND, CAPTURED_KIND, TAKEN_KIND):      # WOUNDS: a ruler taken in a fight or a field is a captive
            t = next((rd.tenures[c.subject] for c in e.changes if c.subject in rd.tenures and rd.tenures[c.subject].kind == DETAIN_KIND
                      and holder is not None and rd.tenures[c.subject].subject == holder), None)
            if t is None or not held:
                continue
            captive = e.kind != DETENTION_ENDED_KIND
        else:
            continue
        after = standing()
        if turns and turns[-1].event == last.id and e.causes != [ROOT] and (last.causes, last.emitted_at) == (e.causes, e.emitted_at):
            before = turns.pop().before                      # one act's closing and opening: one turn
        if after != before:
            turns.append(Turn(e.id, i, "rule", before, after))
        before, last = after, e
    return start, turns


def _faction_name_at(w: World, pid: str, season: int) -> Optional[str]:
    """The faction `pid` was committed to in `season`, by its roster name (`_faction_at` answers its Proposition), or `None`."""
    prop = _faction_at(w, pid, season, faction_props(w))
    return FACTION_BY_PROP.get(prop, prop)


def regimes(w: World) -> list:
    """THE REGIMES OF THE REALM (v17 S5; R5, R26): `[(faction, log position, season)]`, the first at the built realm (`-1`, 0). A regime is cut
    where another faction takes the realm's highest office or the form of rule changes, and nowhere else. The form of rule is the constitution the holder's faction
    selects (`constitution_of`), so a seated holder's conversion cuts one where it selects another. The first is read off the faction of whoever holds the sovereign faction's head seat,
    turn by turn (`_rule_replay`), and, where someone holds the realm rung itself, that holder's faction: at the start for a hold the build made, else from
    the hold's first mention. A
    successor of the same faction cuts none and an empty seat ends none. STATED LIMITS: a ruler of no one faction cuts nothing until they have one; a
    dead holder's tenures are gone (that turn is missed); and a realm hold since closed is not read."""
    realm = next(iter(sorted(r for r, g in w.rungs.items() if g.kind == REALM_KIND)), None)
    rd = _StrifeReading(w)
    start, turns = _rule_replay(w, rd, HEAD_SEAT.get(SOVEREIGN_FACTION))
    hold = governing_hold(w, realm) if realm else None
    at, opened = next(((i, e.emitted_at) for i, e in enumerate(w.log) for c in e.changes if hold is not None and c.subject == hold.id), (-1, 0))
    held = _faction_name_at(w, hold.subject, opened) if hold is not None else None
    faction = (held if at < 0 else None) or (_faction_name_at(w, start[1], 0) if start[1] else None) or SOVEREIGN_FACTION
    cuts, holder, last, factions = [(faction, -1, 0)], start[1], faction, faction_props(w)
    taken = {turn.index: turn.after[1] for turn in turns if turn.after[1] != turn.before[1]}      # not a change of standing (an arrest, a release): nobody took the office
    for i, e in enumerate(w.log):
        if i in taken:
            holder = taken[i]
        elif (at < 0 and hold is not None and hold.subject != holder) or not any(t is not None and t.kind == "commit" and t.subject == holder and t.object in factions
                                                                               for c in e.changes for t in [rd.tenures.get(c.subject)]):
            continue                                                  # no conversion of the ruler: another holds the realm rung since the build, or no faction was joined or left
        f = _faction_name_at(w, holder, e.emitted_at) if holder else None
        if f is not None:
            if f != last if i in taken else constitution_of(f) != constitution_of(last):
                cuts.append((f, i, e.emitted_at))
            last = f                                                  # the last holder's faction, which a conversion that cuts nothing still moves
    if held is not None and at >= 0:                              # a realm taken in play outranks the head seat from then on
        cuts = [c for c in cuts if c[1] < at]
        if cuts[-1][0] != held:
            cuts.append((held, at, opened))
    return cuts


# --- B38.59: the era's named conditions, one reader row each ---------------------------------------------------------------------
WAR_DECLARED_KIND, COMMITMENT_MADE_KIND, ARMY_ARRIVED_KIND, SEIZED_KIND = "war.declared", "commitment.made", "army.arrived", "rung.seized"
#: A place handed over rather than taken (`give`'s Rung half, `surrender`): it moves the `hold` as `rung.seized` does, so the occupation readers ask it too.
HANDED_KINDS = ("rung.ceded", "place.surrendered")
RAZED_KIND = "rung.razed"
#: The Events that say where they left people: an arrival and a field (its movers and its beaten, `loop/effects_combat.py`), and a person's own journeys, from the day he sets out (v17 M.D1).
SETTING_OUT_KINDS = ("travel.set_out", "travel.ordered")
RESIDENCE_CHANGED_KIND = "residence.changed"
MOVING_KINDS = (ARMY_ARRIVED_KIND, "field.won", "field.lost", *SETTING_OUT_KINDS, "travel.moved", "travel.turned_back", RESIDENCE_CHANGED_KIND)


def _claims_standing(rd: _StrifeReading) -> list:
    return rd.memo.setdefault("claims", [])


class Opening(NamedTuple):
    """What an opening row of `ERA_CONDITION_READERS` says it opened (S3c): `matter` tells one trouble of a kind from another
    while it stands (a closing row answers the same key), `place` the rung it is at or `None`, `sides` who stands against whom."""
    matter: str
    place: Optional[str]
    sides: tuple


def _contested_opens(e, a, rd: _StrifeReading) -> Optional[Opening]:
    """`contested` opens on the SECOND `succession.claimed` on the head seat (`_claimed_seat`, `_content_matter`'s reader): one claim is a claim."""
    if e.kind != "succession.claimed" or rd.head_seat is None:
        return None
    hit = _claimed_seat(rd, e, a)
    if hit is None or hit[1] != rd.head_seat:
        return None
    claims = _claims_standing(rd)
    claims.append(a.actor if a is not None else None)
    if len(claims) != 2:
        return None
    office = rd.w.offices.get(rd.head_seat)
    return Opening(rd.head_seat, office.rung if office is not None else None, tuple(dict.fromkeys(x for x in claims if x is not None)))


def _contested_closes(e, a, rd: _StrifeReading) -> tuple:
    """`contested` closes when a holder is seated on the head seat (`SEAT_OPENING_KINDS`: a conferral's `tenure.opened`, or an heir's `succession.claimed`), so no claim stands."""
    if e.kind not in SEAT_OPENING_KINDS or rd.head_seat is None or not _seat_named(rd, e, rd.head_seat)[0]:
        return ()
    claims = _claims_standing(rd)
    was, claims[:] = len(claims) >= 2, []
    return (rd.head_seat,) if was else ()


def _war_commit(rd: _StrifeReading, e, a) -> Optional[tuple]:
    """`(commit edge id, WAR Proposition, who waged)` a `war.declared` or `commitment.made` Event names (the edge `declare` writes beside the Proposition), else `None`.
    A declarer since dead took the edge out of the store: the Event still names it and the Proposition, and its act the declarer."""
    for c in e.changes:
        t = rd.tenures.get(c.subject)
        p = rd.w.propositions.get(t.object) if t is not None and t.kind == "commit" else None
        if p is not None and p.mood == WAR_MOOD:
            return t.id, p, t.subject
    if e.kind == WAR_DECLARED_KIND and a is not None and a.actor not in rd.w.persons:
        named = [c.subject for c in e.changes]
        war = next((p for p in map(rd.w.propositions.get, named) if p is not None and p.mood == WAR_MOOD), None)
        edge = next((x for x in named if war is not None and x != war.id), None)
        if edge is not None:
            return edge, war, a.actor
    return None


def _war_side(p) -> str:
    """The war's side by `FOREIGN_FACTION_IDS`: a party that is a foreign faction makes it `foreign_war`, two domestic parties `civil_war`.
    A-103: no claim is read -- a foreign march is occasioned by a claim, war or grievance like anyone's and needs none to be admitted."""
    return "foreign_war" if any(f in FOREIGN_FACTION_IDS for f in (p.subject, p.value)) else "civil_war"


def _call_only(rd: _StrifeReading, a, who: str, faction: str) -> bool:
    """WAR/1 (A-20): WAS THIS DECLARATION ONLY A CALL -- made through a seat whose grant musters nobody, by a man who musters nobody now? The grant is the holder's own
    `Tenure.granted_acts` on the seat he acted through, open or closed; a declarer since dead left no Tenure, and the authored seat row answers (a founded seat has
    none and grants no `confer`, so a declaration through it was admitted by `dispatch`: no call). A hand-built act naming no seat is read as a declaration, as before."""
    if a is None or a.via not in rd.w.offices or may_wage(rd.w, who, faction):
        return False
    grants = [t.granted_acts for t in rd.tenures.values() if t.kind == "hold" and t.object == a.via and t.subject == who]
    if not grants:
        row = SEAT_ROW_BY_ID.get(a.via)
        return row is not None and MUSTER_ACT not in row.get("remit_acts", ())
    return not any(MUSTER_ACT in g for g in grants)


def _war_opens(side: str) -> Callable:
    def opens(e, a, rd: _StrifeReading) -> Optional[Opening]:
        """A commit to a WAR Proposition wages the war it is: the declarer's own, as `declare` writes it (`war.declared`), unless it was only a call
        (`_call_only`: a head who musters nobody, A-20), or a `commitment.made` by a member who `may_wage` NOW (a stated live-state limit). THE WAR IS ITS PROPOSITION (S3c): it
        opens on the first counted commit while none stands, and a further one is the same war. `declare` mints a Proposition per act, so a new
        declaration after the war ended is another. Its sides are the Proposition's two factions; it is at no one rung."""
        if e.kind not in (WAR_DECLARED_KIND, COMMITMENT_MADE_KIND):
            return None
        hit = _war_commit(rd, e, a)
        wars = rd.memo.setdefault("wars", {})          # counted commit edge -> (side, its war's Proposition, who waged)
        if hit is None or _war_side(hit[1]) != side or hit[0] in wars:
            return None
        edge, p, who = hit
        if e.kind == WAR_DECLARED_KIND and _call_only(rd, a, who, p.subject):
            return None
        if e.kind == COMMITMENT_MADE_KIND and not any(who in members(rd.w, f) and may_wage(rd.w, who, f) for f in (p.subject, p.value)):
            return None
        stood = any(war == p.id for _, war, _ in wars.values())
        wars[edge] = (side, p.id, who)
        return None if stood else Opening(p.id, None, (p.subject, p.value))
    return opens


def _war_closes(side: str) -> Callable:
    def closes(e, a, rd: _StrifeReading) -> tuple:
        """The closing of a counted commit (`commitment.ended` or, BONDS/4, `peace.accepted`: the owner's own `until`), or the death of the person who waged by it: the war stands while any one does."""
        if e.kind not in (CREED_RELEASE_KIND, PEACE_ACCEPTED_KIND, PERSON_DIED):
            return ()
        wars, named = rd.memo.setdefault("wars", {}), {c.subject for c in e.changes}
        gone = [edge for edge, (s, _, who) in wars.items() if s == side and (who if e.kind == PERSON_DIED else edge) in named]
        ended = {wars.pop(g)[1] for g in gone}
        return tuple(sorted(ended - {war for _, war, _ in wars.values()}))
    return closes


def _whereabouts(e, a, rd: _StrifeReading) -> dict:
    """`{person: the rung `e` left them at}` for an Event of `MOVING_KINDS`: its own `at` observations, the arrival's `subject` operand for the commander who marched, and
    `None` for one who set out on a road that takes days: he is in no place until he arrives (v17 M.D1), and the arrival is an Event of its own."""
    went = {o.subject: o.value for o in e.observed if o.predicate == AT_STEM}
    if a is None:
        return went
    if e.kind in SETTING_OUT_KINDS:
        return {a.actor: None, **went}
    to = subject_of(a) if e.kind == ARMY_ARRIVED_KIND else None
    return {**went, a.actor: to} if to else went


def _occupation_opens(e, a, rd: _StrifeReading) -> Optional[Opening]:
    """`occupation` opens on an army's arrival (`army.arrived`) at a rung held by a faction other than its own commander's. The rung is the arrival
    act's `subject` operand, as `march_side` reads it; the holder is who governed it then (`_governor_at`)."""
    if e.kind != ARMY_ARRIVED_KIND or a is None or not isinstance(a.payload, dict) or not isinstance(a.payload.get("subject"), str):
        return None
    rung = a.payload["subject"]          # a rung the world may no longer hold: a razing ends an occupation (`_occupation_closes`), it does not unmake it
    # HIS SIDE is his seat's, which outlives him and his changing sides; a hand-built act names none, and then it is his own faction today
    holder, mine = _governor_at(rd, rung, rd.memo["at"]), seat_faction(rd.w, a.via) or faction_of(rd.w, a.actor)
    occ = rd.memo.setdefault("occupying", {})          # person -> the matter they stand in, `(faction, rung)`: the commander and everyone he brought
    if holder is None or mine is None or holder == mine:
        return None
    if holder in accords_in_force(rd.w, mine) and any(_governor_at(rd, r, rd.memo["at"]) == holder for r in _land_above(rd, rung) if r in rd.w.rungs and rd.w.rungs[r].kind == "territory"):
        return None                                          # ACCORD (v17): on land bound to his faction he is there by leave, and occupies nothing. The accord read is today's, not the arrival's (a stated limit)
    stood = (mine, rung) in occ.values()
    occ.update((who, (mine, rung)) for who, to in _whereabouts(e, a, rd).items() if to == rung)
    return None if stood else Opening(_occupation_matter(mine, rung), rung, (mine, holder))


def _held_at(rd: _StrifeReading, rung: str, at: int) -> Optional[Tenure]:
    """The `hold` ON `rung` itself as it stood after log position `at`, or `None`: the next Event that moved a `hold` on it (`rd.hold_moves`) answers with the edge it ended, or `None` where
    it ended none. No such Event: today's hold; for a rung since razed, the last it had (`_held_last`: a razing closes the edge and keeps it in the store)."""
    for i, ended in rd.hold_moves.get(rung, ()):
        if i > at:
            return ended
    return rd.once("held", rung, _held_last)


def _held_last(rd: _StrifeReading, rung: str) -> Optional[Tenure]:
    """Today's hold on `rung`, or, razed, the last it had."""
    if rung in rd.w.rungs:
        return hold_force(rd.w, rung)
    return max((t for t in rd.tenures.values() if t.kind == "hold" and t.object == rung and t.until is not None), key=lambda t: t.until, default=None)


def _land_above(rd: _StrifeReading, rung: Optional[str]) -> tuple:
    """`_walk_above`, walked once a rung in one reading."""
    return rd.once("above", rung, lambda rd, rung: tuple(_walk_above(rd, rung)))


def _walk_above(rd: _StrifeReading, rung: Optional[str]):
    """`rung` and each rung containing it, nearest first; where nothing contains one now, the containment it last had (a razing closes the edges of the town and of what stood in it)."""
    seen: set = set()
    while rung is not None and rung not in seen:
        yield rung
        seen.add(rung)
        above = next(iter(rd.ancestry(rung)[1:]), None)
        if above is None and rung not in rd.realm:
            last = max((t for t in rd.tenures.values() if t.kind == "contain" and t.subject == rung and t.until is not None), key=lambda t: t.until, default=None)
            above = last.object if last is not None else None
        rung = above


def _governor_at(rd: _StrifeReading, rung: str, at: int) -> Optional[str]:
    """The faction governing `rung` as it stood after log position `at`: the holder of the nearest held rung at or above it (`holder_faction_of`'s walk, over `_held_at`), or `None`."""
    t = next((t for r in _land_above(rd, rung) for t in [_held_at(rd, r, at)] if t is not None), None)
    return rd.once("faction", t.subject, lambda rd, who: faction_holding(rd.w, who)) if t is not None else None


def _moved_with(rd: _StrifeReading, rung: str, land: str, at: int) -> bool:
    """Does `rung` change hands with `land`: is `land` it, or above it with no nearer hold between (as of log position `at`)? A town is mostly held through the land above it, so
    taking or ceding that land moves the town too."""
    return next((r for r in _land_above(rd, rung) if r == land or _held_at(rd, r, at) is not None), None) == land


def _occupation_matter(faction: str, rung: str) -> str:
    return f"{faction}@{rung}"


def _occupation_closes(e, a, rd: _StrifeReading) -> tuple:
    """`occupation` closes when the last of the people who arrived has left the rung (`_whereabouts`: marched to another, or gone anywhere not beneath it), settled or died; when the rung itself
    is seized or razed; or when a seizure, cession, surrender or release leaves the occupying faction its holder, of the rung or of the land it is held through -- the land's going to
    anyone else leaves the army standing in the town. It is ONE matter per faction and rung, however many of that faction's people stand there."""
    occ = rd.memo.setdefault("occupying", {})
    if not occ:
        return ()
    if e.kind == PERSON_DIED:
        gone = {c.subject for c in e.changes if c.subject in occ}
    elif e.kind in MOVING_KINDS:
        gone = {who for who, to in _whereabouts(e, a, rd).items()
                if who in occ and (e.kind == RESIDENCE_CHANGED_KIND or occ[who][1] not in ((to,) if e.kind == ARMY_ARRIVED_KIND else _land_above(rd, to)))}
    else:
        at, itself = rd.memo["at"], subject_of(a) if e.kind in (SEIZED_KIND, RAZED_KIND) else None
        taker = seat_faction(rd.w, a.via) if e.kind == SEIZED_KIND and a is not None else None      # off the act: a taker since dead has left no edge to read
        gone = {who for who, (mine, rung) in occ.items()
                if rung == itself or _governor_at(rd, rung, at) == mine or (taker == mine and _moved_with(rd, rung, itself, at - 1))}
    left = {occ.pop(who) for who in gone}
    return tuple(sorted(_occupation_matter(*m) for m in left - set(occ.values())))


def _hardship_opens(kind: str) -> Callable:
    """A row whose Event IS its own turn: MATTER writes one where a hardship begins (`loop/matter.py::_hardship_crossings`), naming the place in `observed`. One matter per place, between no one."""
    def opens(e, a, rd: _StrifeReading) -> Optional[Opening]:
        place = e.observed[0].subject if e.kind == kind else None
        return Opening(place, place, ()) if place is not None else None
    return opens


def _hardship_closes(kind: str) -> Callable:
    """The end MATTER writes where a hardship's shortage is over: it closes the matter of the place it names."""
    return lambda e, a, rd: (e.observed[0].subject,) if e.kind == kind else ()


#: B38.59: THE ONE TABLE OF THE ERA'S NAMED CONDITIONS, `{condition: (opens(e, a, rd) -> Opening | None, closes(e, a, rd) -> (matter, ...))}`, read by
#: `_reader_marks` over the log in order (`rd.memo` carries what a row remembers). `troubled` has no row (no trouble of `troubles` is it; `person_q.era_known` reads it from a ledger). `schism` has none
#: (`faction_q.influence_rung` exists now; no row reads a schism from it yet), so it reads `n/a`, never absent
#: (`era_condition_na`). `minority` is a rule standing, B39's. A-86's conversion turn needs B38.17's `creed_bodies` and is not read here.
ERA_HUNGER = "hunger"                  # one settlement's: read, and never an era's cut
ERA_CONDITION_READERS = {
    "contested": (_contested_opens, _contested_closes),
    "civil_war": (_war_opens("civil_war"), _war_closes("civil_war")),
    "foreign_war": (_war_opens("foreign_war"), _war_closes("foreign_war")),
    "occupation": (_occupation_opens, _occupation_closes),
    "dearth": (_hardship_opens(DEARTH_BEGAN), _hardship_closes(DEARTH_ENDED)),
    ERA_HUNGER: (_hardship_opens(HUNGER_BEGAN), _hardship_closes(HUNGER_ENDED)),
}
for _c in ERA_CONDITION_READERS:
    require_member(_c, ERA_CONDITIONS, f"era condition reader {_c!r} is not in the roster", "B38.59", law="rosters.yaml -- era_conditions")
del _c
#: The Event kinds each row reads, so `era_condition_na` can say a kind no verb row or MATTER pass emits (`data/verbs.py::EVENT_KINDS`).
_ERA_EMITS = {
    "contested": ("succession.claimed", TENURE_OPENED),
    "civil_war": (WAR_DECLARED_KIND, COMMITMENT_MADE_KIND, CREED_RELEASE_KIND, PEACE_ACCEPTED_KIND, PERSON_DIED),
    "foreign_war": (WAR_DECLARED_KIND, COMMITMENT_MADE_KIND, CREED_RELEASE_KIND, PEACE_ACCEPTED_KIND, PERSON_DIED),
    "occupation": (*MOVING_KINDS, PERSON_DIED, SEIZED_KIND, RAZED_KIND, TENURE_CLOSED, *HANDED_KINDS),
    "dearth": (DEARTH_BEGAN, DEARTH_ENDED),
    ERA_HUNGER: (HUNGER_BEGAN, HUNGER_ENDED),
}


def era_condition_na() -> tuple:
    """The era conditions the instrument reads `n/a`: a roster member with no reader row, or whose row reads a kind no verb row or MATTER pass emits."""
    return tuple(c for c in ERA_CONDITIONS if c != ERA_TROUBLED
                 and (c not in ERA_CONDITION_READERS or any(k not in EVENT_KINDS for k in _ERA_EMITS.get(c, ("<no kind>",)))))


def _reader_marks(w: World, rd: _StrifeReading):
    """Each `ERA_CONDITION_READERS` row over the log, in order, a closing then an opening per Event: `(position, Event, condition, matter, Opening)`,
    one per matter opened or closed; `Opening` is `None` for a closing."""
    kinds = frozenset(k for c in ERA_CONDITION_READERS for k in _ERA_EMITS.get(c, ()))
    for i, e in enumerate(w.log):
        if e.kind not in kinds:
            continue
        a = causing_act(w, e)
        rd.memo["at"] = i
        for cond, (opens, closes) in ERA_CONDITION_READERS.items():
            for matter in closes(e, a, rd):
                yield i, e, cond, matter, None
            opening = opens(e, a, rd)
            if opening is not None:
                yield i, e, cond, opening.matter, opening


#: S3c: the kinds of trouble that are MAJOR: while one stands the realm does not enter peace and the game does not end (v17 S4, S8; only a war ENDS a
#: standing peace, `COORD/20_reconciled.md` N4). `troubled` by itself is not major; a hardship of one place is not.
MAJOR_TROUBLES = ("contested", "civil_war", "foreign_war", "occupation", "dearth", "schism")
for _c in MAJOR_TROUBLES:
    require_member(_c, ERA_CONDITIONS, f"major trouble {_c!r} is not in the roster", "B38.59", law="rosters.yaml -- era_conditions")
del _c


class Trouble(NamedTuple):
    """One matter that has troubled the realm (S3c): its kind (an `ERA_CONDITION_READERS` row), where and between whom, the Event and
    season that opened it, and those that closed it, `None` while it stands. `sides` are read at the opening: the two claimants (person ids)
    of a `contested`, faction ids for every other kind."""
    kind: str
    place: Optional[str]
    sides: tuple
    opened: str
    opened_season: int
    closed: Optional[str]
    closed_season: Optional[int]
    major: bool


def troubles(w: World, strands: Optional[tuple] = None) -> list:
    """`_read_troubles`, with its LAST answer kept while the world has not moved: no write, no Event, no tie added, removed or edited, the same season.
    Held as `state/containment.py::_view` holds the tie view: in the barrier's cache (so `discard_caches` drops it, and a world edited by hand
    must be discarded), checked against a stamp, read and never built inside a parallel map. A caller that hands its own `strands` is read afresh."""
    if strands is not None:
        return _read_troubles(w, strands)
    stamp = (w.tick, len(w.log), len(w.writes), w.tenure_extent(), sum(t._v for t in w.tenures))     # `_v`: a tie edited in place counts
    kept = (w.barrier_cache_get("troubles") or []) if w.in_parallel_map else w.cache_at_barrier("troubles", list)
    if kept and kept[0] == stamp:
        return list(kept[1])
    out = _read_troubles(w)
    if not w.in_parallel_map:
        kept[:] = (stamp, out)
    return list(out)


def _read_troubles(w: World, strands: Optional[tuple] = None) -> list:
    """THE ONE READING OF THE TROUBLES (S3c): one `Trouble` per matter, in the log order of its opening, computed when read, stored nowhere but `troubles`' last answer.
    STATED LIMITS, each of the live world read over the old log. The Tenures an Event names are read from the live store, and a dead person's
    are dropped (`state/world.py`): the commit of a dead joiner is not read, nor a captive who died held (the trouble then dates from its closing act). A WAR's row is
    open while `at_war`'s predicate holds it live (`_war_row`), its heir included; a closed one may be held open for a captive (S3d).
    An occupation is its commander's seat's (`_occupation_opens`); its holder is
    read back across every later taking, hand-over and release of the town or of the land above it (`_governor_at`), by today's faction of the man who held it, but not across a conferral,
    nor past the holder's own death (his edges go with him). A joiner's commit counts only while he `may_wage`."""
    out: list = []
    standing: dict = {}                       # (kind, matter) -> its row's position in `out`
    wars: dict = {}                           # war Proposition -> its latest row's position in `out`
    replays: dict = {}
    for i, e, cond, matter, opening in _reader_marks(w, _StrifeReading(w)):
        if opening is None:
            at = standing.pop((cond, matter))
            out[at] = out[at]._replace(closed=e.id, closed_season=e.emitted_at)
        else:
            if cond in _WAR_KINDS and matter in wars:       # a word given while the seat already waged it is the same war, not a second row
                if matter not in replays:
                    replays[matter] = _war_seat_replay(w, w.propositions[matter])[0]
                if next((waged for at, waged in reversed(replays[matter]) if at < i), False):
                    standing[(cond, matter)] = wars[matter]
                    continue
            standing[(cond, matter)] = len(out)
            out.append(Trouble(cond, opening.place, opening.sides, e.id, e.emitted_at, None, None, cond in MAJOR_TROUBLES))
            if cond in _WAR_KINDS:
                wars[matter] = standing[(cond, matter)]
    for matter, at in wars.items():
        out[at] = _war_row(w, out[at], w.propositions[matter])
    return _trouble_over(w, out, strands)


def _war_row(w: World, t: Trouble, p: Proposition) -> Trouble:
    """A WAR'S ROW IS OPEN WHILE THE WAR IS LIVE (`_war_waged`); `_trouble_over`'s held-captive rule (S3d) may still hold a closed one open. The log's closings are of
    the committers, and a war passes on past them: it is over at the latest of that closing, the declaring seat ceasing to wage it, and a sitter giving it up. A
    declaration naming no seat is left as the log reads it. A state edited by hand, with no Event, is dated by the hold closed or the custody opened.
    STATED LIMIT: a war that lay dormant and is waged again reads as one that never stopped, so a peace era read in the gap is withdrawn."""
    if _war_waged(w, p):
        return t._replace(closed=None, closed_season=None)
    via = getattr(_creating_act(w, p.id), "via", None)
    if via not in w.offices:
        return t
    log = w.log
    at = {e.id: i for i, e in enumerate(log)}
    turns, given = _war_seat_replay(w, p)
    newer = _war_replaced_by(w, p)
    logged = at.get(t.closed)
    off = turns[-1][0] if len(turns) > 1 and not turns[-1][1] else None
    if logged is not None and off is not None and off < logged and _declarer_had_left(w, p, log[logged], log[off].emitted_at):
        logged = None
    ends = [i for i in (logged, off, given, at[w.first_event_naming(newer).id] if newer and t.closed is None else None) if i is not None]
    if ends:
        e = log[max(*ends, at[t.opened])]
    else:
        words = {c.subject for c in w.tenures if c.kind == "commit" and c.object == p.id and c.live}
        ticks = [h.until for h in w.tenures if h.kind == "hold" and h.object == via and h.until is not None]
        ticks += [d.since for d in w.tenures if d.kind == DETAIN_KIND and d.subject in words and d.live]
        last = max(ticks, default=t.opened_season)
        e = next(e for e in reversed(log) if e.emitted_at <= last or e.id == t.opened)
    return t._replace(closed=e.id, closed_season=e.emitted_at)


def _declarer_had_left(w: World, p: Proposition, closing, season: int) -> bool:
    """IS `closing`, THE LOG'S END OF THE WAR `p`, ONLY ITS DECLARER DYING OR LETTING GO OF A WORD THAT NO LONGER WAGED IT: they had lost the declaring seat in `season`
    and held no other muster seat of their faction after it. A war is left once."""
    who = _creating_act(w, p.id).actor
    a = causing_act(w, closing)
    mine = (closing.kind == PERSON_DIED and who in {c.subject for c in closing.changes}) or (a is not None and a.actor == who)
    via = _creating_act(w, p.id).via
    return mine and not any(h.kind == "hold" and h.subject == who and h.object != via and h.object in w.offices and MUSTER_ACT in h.granted_acts
                            and seat_faction(w, h.object) == p.subject and (h.until is None or h.until > season) for h in w.tenures)


def _own_restraints(w: World, t: Trouble, strands: tuple, openers: dict, at: dict) -> list:
    """The restraints the closed trouble `t`'s own acts made (S3d): the act that opened each is a move of a strand that also holds one of the trouble's Events,
    or it was a taking by force (`person.captured`) between its two sides while it stood `[ASSUMPTION; Jordan to correct]`: a side is a
    faction, or for a contest a claimant. *While it stood* is read by the log's order (`at`, each Event's position), so a taking after the peace of one season is not its own."""
    # a death that closed it may belong to a private quarrel of the dead; a war's row closed by its seat emptying may name an arrest that is no part of the war
    foreign = (w.log[at[t.closed]].kind == PERSON_DIED
               or (t.kind in _WAR_KINDS and w.log[at[t.closed]].kind not in (CREED_RELEASE_KIND, PEACE_ACCEPTED_KIND)))
    mine = {t.opened} if foreign else {t.opened, t.closed}
    events = frozenset(m.event for s in strands if mine & _move_events(s) for m in s.moves)
    out = []
    for tenure, e in openers.values():
        if e.id in events and at[e.id] <= at[t.closed]:                # a later act of the same strand does not reopen an old trouble
            out.append(tenure)
        elif e.kind == TAKEN_KIND and at[t.opened] <= at[e.id] <= at[t.closed]:
            captor, captive = seat_faction(w, tenure.object), faction_of(w, tenure.subject)
            if captive in t.sides and captor != captive and captor in t.sides:
                out.append(tenure)
        elif e.kind == CAPTURED_KIND and at[t.opened] <= at[e.id] <= at[t.closed]:
            a = causing_act(w, e)
            if a is None:
                continue
            captor, captive = (x if x in t.sides else faction_of(w, x) for x in (a.actor, tenure.subject))
            if captive in t.sides and (a.actor not in w.persons or (captor != captive and captor in t.sides)):
                out.append(tenure)
    return out


def _trouble_over(w: World, rows: list, strands: Optional[tuple] = None) -> list:
    """WHEN IT IS OVER (S3d). A row its reader closed stands on while a restraint its own acts made is in force, and is closed by the Event that
    ended the last of them; a contest one of whose claimants is wiped out (`_wiped_out`) is over at that death. Silence closes nothing."""
    if not rows:
        return []
    openers = restraint_openers(w)
    if openers and strands is None:
        strands = _world_strands(w, _StrifeReading(w))
    deaths = _deaths(w)
    at = w.log.positions
    out = []
    for t in rows:
        if t.closed is not None and openers:
            own = _own_restraints(w, t, strands, openers, at)
            if any(x.live for x in own):
                t = t._replace(closed=None, closed_season=None)
            else:
                ids = {x.id for x in own}
                for i, e in w.log.naming(ids):
                    if i > at[t.closed] and any(c.subject in ids and c.field == "until" for c in e.changes):
                        t = t._replace(closed=e.id, closed_season=e.emitted_at)
        gone = [x for x in t.sides if t.kind == "contested" and _wiped_out(w, frozenset((x,)), deaths)]
        if gone:                                                 # nobody left on a side: over at that death, held captives or not
            pos = max(min(deaths[x][0] for x in gone), at[t.opened])   # a claimant dead before the second claim: over as it opens
            if t.closed is None or pos < at[t.closed]:
                t = t._replace(closed=w.log[pos].id, closed_season=w.log[pos].emitted_at)
        out.append(t)
    return out


_WAR_KINDS = ("civil_war", "foreign_war")


def _peace_cuts(w: World, majors: list, at: dict) -> tuple:
    """THE ONE ERA RULE (v17 S4; R18, R19, R29; `COORD/20_reconciled.md` N4): `(at peace at the start, [(log position, Event id, at peace after)])`.
    Only a WAR ends a peace, once it has stood `Fixtures era_war_seasons` seasons, dated to its opening. A peace begins when no major trouble
    has stood for `Fixtures era_quiet_seasons` seasons, dated to the last resolution. The start is peace unless a major trouble stood before
    the first season. A trouble has stood `last - opened + 1` seasons; the realm has been quiet `season - last resolution`."""
    if not majors:
        return True, []                                          # nothing to cut: neither the clock nor a setting is read
    need, quiet = w.fixtures.get("era_war_seasons"), w.fixtures.get("era_quiet_seasons")
    horizon = max([w.tick, *(t.opened_season for t in majors), *(t.closed_season or 0 for t in majors)])
    peace = not any(t.opened_season < 0 and (t.closed_season is None or t.closed_season >= 0) for t in majors)
    start, cuts = peace, []
    for season in range(horizon + 1):
        if peace:
            wars = [t for t in majors if t.kind in _WAR_KINDS and t.opened_season <= season and (t.closed_season is None or season <= t.closed_season)
                    and season - t.opened_season + 1 >= need]
            if wars:
                first = min(wars, key=lambda t: at[t.opened])
                cuts.append((at[first.opened], first.opened, False))
                peace = False
        # only what opened BEFORE this season holds a peace off or restarts its quiet: eras are read every lap, so a peace recognised this season must not vanish when something opens (and ends) later in it
        elif not any(t.opened_season < season and (t.closed_season is None or t.closed_season > season) for t in majors):
            ended = [t for t in majors if t.opened_season < season and t.closed_season is not None and t.closed_season <= season]
            if ended:
                last = max(ended, key=lambda t: (t.closed_season, at[t.closed]))
                if season - last.closed_season >= quiet:
                    cuts.append((at[last.closed] + 0.5, last.closed, True))
                    peace = True
    return start, cuts


def _changes_of_hand(turns: list, start: Optional[str]) -> int:
    """How many times the head seat passed to a new holder over `turns`, from `start`'s."""
    n, last = 0, start
    for t in turns:
        holder = t.after[1]
        if holder is not None and holder != last:
            n, last = n + 1, holder
    return n


def _eras(w: World, rd: _StrifeReading, strands: tuple) -> tuple:
    """THE ERAS (B38.57; v17 S4): the strand moves within the realm in log order, cut by `_peace_cuts`. A war's opening starts the next era with
    it; the Event a peace is dated to stays in the era it ends. The first era opens at the built realm and there is always one."""
    owner = {m.event: s.id for s in strands for m in s.moves}
    at = {e.id: i for i, e in enumerate(w.log)}
    rows = [t for t in troubles(w, strands) if t.kind != ERA_HUNGER]  # a settlement's hunger is one place's: it cuts no era and names none
    peace, cuts = _peace_cuts(w, [t for t in rows if t.major], at)
    rule0, ruled = _rule_replay(w, rd)
    moves = sorted((m for s in strands for m in s.moves if m.place is not None and rd.realm & set(rd.ancestry(m.place))),
                   key=lambda m: m.index)
    edges = [(-1.0, None, peace), *cuts]
    out: list = []
    for n, (low, opened_by, at_peace) in enumerate(edges):
        high, closed_by = (edges[n + 1][0], edges[n + 1][1]) if n + 1 < len(edges) else (float("inf"), None)
        cur = [m for m in moves if low <= m.index < high]
        before = [t for t in ruled if t.index < low]
        inside = [t for t in ruled if low <= t.index < high]
        rule = (inside or before or [None])[-1]
        rule = rule.after if rule is not None else rule0
        stood = [t for t in rows if at[t.opened] < high and (t.closed is None or at[t.closed] >= low)]
        if not at_peace:
            name = ERA_WAR if any(t.kind in _WAR_KINDS for t in stood) else ERA_CHANGE
        else:
            start = (before[-1].after if before else rule0)[1]
            name = ERA_CHANGE if _changes_of_hand(inside, start) >= 3 else ERA_PEACE
        out.append(Era(cur[0].event if cur else (opened_by or ERA_BUILT), tuple(cur), tuple(dict.fromkeys(owner[m.event] for m in cur)),
                       closed_by is not None, rule, tuple(c for c in ERA_CONDITIONS if c in {t.kind for t in stood}), opened_by, closed_by, name, low))
    return tuple(out)


def open_era(flows: Flows) -> Era:
    """The era the realm is in now: the last of `flows.eras`, which always holds one (B38.57)."""
    return flows.eras[-1]


def slot_rank(s: Strand) -> tuple:
    """A2's ranking of a strand for a scarce slot, smallest first: the most distinct rungs its moves reach below its
    own; then the most moves; then the most recent; ties by claim order (its first move's log position)."""
    below = {m.place for m in s.moves if m.place is not None and m.place != s.rung}
    return (-len(below), -len(s.moves), -s.moves[-1].index, s.moves[0].index)


def presented(w: World, flows: Flows) -> tuple:
    """`(slots, grouped)`: which OPEN strands a reading presents at each rung, and where each other open strand is
    grouped (A1, A2; `strife-00` §4 "identity and presentation"). `slots` is `{rung id: (strand id, ...)}`;
    `grouped` is `{strand id: host}`, the host the nearest ancestor rung presenting a flow, else the open era's id
    (there is always one: `open_era` answers the built era when no turn has cut it). A strand at the realm rung is of the era and grouped under it. At a duchy the
    two slots are typed: a TRIBUTARY (shares a referent with the era's realm-rung moves) and an ISOLATE (does not).
    Ranking decides presentation only; a strand's rung and moves are untouched."""
    rd = _StrifeReading(w)
    era = open_era(flows)
    era_refs = frozenset().union(*(m.referents for m in era.moves if m.place in rd.realm))
    by_rung: dict = {}
    known = lazy_known(w)                          # B51.05: a strand `strand_ended` reads ended (concluded, or lapsed) holds no slot
    for s in flows.strands:
        if s.rung is not None and not strand_ended(w, s, known):
            by_rung.setdefault(s.rung, []).append(s)
    slots, grouped = {}, {}
    for rung, ss in by_rung.items():
        ss.sort(key=slot_rank)
        kind = w.rungs[rung].kind if rung in w.rungs else None
        if kind is None or kind == REALM_KIND:
            continue
        if kind == RUNG_KINDS[-2]:                 # the rung below the realm (a duchy): its two slots are typed
            assert flow_capacity(kind) == 2        # one tributary and one isolate fill exactly its capacity
            trib = [s for s in ss if s.referents & era_refs][:1]
            iso = [s for s in ss if not (s.referents & era_refs)][:1]
            slots[rung] = tuple(s.id for s in sorted(trib + iso, key=slot_rank))
        else:
            slots[rung] = tuple(s.id for s in ss[:flow_capacity(kind)])
    for rung, ss in by_rung.items():
        for s in ss:
            if s.id in slots.get(rung, ()):
                continue
            host = next((r for r in rd.ancestry(rung)[1:] if slots.get(r)), None)
            grouped[s.id] = host if host is not None else era.id
    return slots, grouped


def _person_within(rd: _StrifeReading, rung: str, pid: str) -> bool:
    """B11F2.07 (CR-100): `within`'s person limb, ONE OWNER -- `pid`'s own rung has `rung` in its ancestry. `flow_stakes_within` asks it of the one person."""
    return rung in rd.ancestry(pid)


def within(w: World, rung: str) -> tuple:
    """`(persons, offices, factions)` WITHIN a flow at `rung` (`strife-00` §5, R9, R12): a person whose own rung
    has `rung` in its ancestry, an office whose `Office.rung` does, a faction one of whose members holds a rung
    that does. STRUCTURAL, and awareness is not read: a person whose ledger holds none of the flow's moves is
    within it all the same. The foreign root has no parent in the realm, so the foreign nations are never within."""
    rd = _StrifeReading(w)
    persons = tuple(sorted(p for p in w.persons if _person_within(rd, rung, p)))
    offices = tuple(sorted(o for o, off in w.offices.items()
                           if off.rung is not None and rung in rd.ancestry(off.rung)))
    facs = {faction_holding(w, t.subject) for t in w.tenures
            if t.kind == "hold" and t.live and t.object in w.rungs and rung in rd.ancestry(t.object)}
    return persons, offices, tuple(sorted(f for f in facs if f is not None))


def commensurate(w: World, a: str, b: str) -> int:
    """`{-1, 0, +1}` over two persons' HELD affiliations (`person_q.stands_for`, at `Fixtures held_reading`), read from
    `data/affiliations.py::INCOMPATIBILITY` (every keyed pair to `true`, `false` or `null`; an unkeyed pair is
    `null`). An affiliation BOTH hold is a compatible pair (the loader refuses a self-pair: an affiliation cannot
    strain against itself). -1 if any cross pair is `true`; +1 if none is and at least one is `false` or shared;
    0 if either holds none or every cross pair is `null`. A4 against A12: `null` never makes a pair incompatible,
    and a grade that raises credit rests on a recorded compatibility, never on the absence of a source
    `[ASSUMPTION; medium; Jordan to correct; revert: read null as compatible, A4 literally, so all-null reads +1]`.
    Two persons are COMMENSURATE (A4's boolean) when this is not -1. A person no longer in `w.persons` (died or
    removed between RESOLVE and WITNESS, a telling whose teller was felled in the same lap) holds none: 0."""
    if a not in w.persons or b not in w.persons:
        return 0
    ha, hb = _held(w, a), _held(w, b)
    if not ha or not hb:
        return 0
    if _strains(ha, hb):
        return -1
    if ha & hb or any(_aff.INCOMPATIBILITY.get(frozenset((x, y))) is False for x in ha for y in hb if x != y):
        return 1
    return 0


def _held(w: World, pid: str) -> set:
    """A person's HELD affiliations: `person_q.stands_for`, at `Fixtures held_reading`."""
    return set(stands_for(w.persons[pid], w.fixtures.get("held_reading")))


def _strains(ha: set, hb: set) -> bool:
    """Whether a cross pair of two held sets is `true` (`data/affiliations.py::INCOMPATIBLE`, the true half of
    `INCOMPATIBILITY`): `commensurate`'s -1."""
    return any(frozenset((x, y)) in _aff.INCOMPATIBLE for x in ha for y in hb if x != y)


def incompatible_span(w: World, strand: Strand) -> bool:
    """A5: whether an incompatible pair (`commensurate` -1) spans the strand's living parties."""
    held = [_held(w, p) for p in sorted(strand.parties) if p in w.persons]
    return any(_strains(x, y) for i, x in enumerate(held) for y in held[i + 1:])


# ===========================================================================
# STRIFE: THE PERSON READING (CR-77, workplan v11 batch B11-S3; design home `strife-00` §4 last paragraph, §5,
# reference only). `flows_known(w, p)` and `concluded_known(w, p, strand)` read `p.ledger` and the containment
# tree ONLY (`_StrifeReading.place(x, known_only=True)`: `home_map`, `w.rungs`, `Office.rung`; a record, site or date referent
# has no place here, since `place_of` would read its live holder, rung or venue), the cast roster `w.persons`
# (to tell a person id from another referent), and the `w.tenures` index for a referent's KIND only
# (`open_referents_known`: is this id a restraint edge; ids and kinds never change, so no liveness is read);
# never the Event
# log and NEVER THE ACT STORE (`04` §B.9, "no person-side Query reaches it"; `01` AX-7: a character holds a
# reading of the world, never the world). CR-78's stamp (`flow_stakes`, `questions_for`) is the first consumer in the loop.
# A STATED LIMIT: the containment tree is read LIVE. A person referent is placed by his live home (`home_map`),
# linked through his live `contain` parent (`_parents`), and told a party by the live cast (`_parties` reads
# `w.persons`), so when an arrester travels or dies his holder's `Strand.rung`, links and parties change with no
# claim landing (`tests/test_strife_flows.py` pins the travel). `[ASSUMPTION; medium; Jordan to correct; revert:
# place person referents None person-side and rely on the parties]`.
#
# WHAT A MOVE IS HERE. A claim in his ledger whose predicate (an event-kind deposit carries `predicate =
# e.kind, value = True`, `loop/witness.py`) is a `strife_kinds` `opens` or `joins` kind (CR-75), read at the
# KIND LEVEL ONLY: a Claim carries its kind, its subject and, on his own deeds, `doer` -- no verb, no degree,
# no faction, no side. Its one referent is the claim's subject. A claim valued anything but `True` (a told
# denial) is not a move. A strand opens only on an `opens` kind; a `joins` kind attaches through `_links`
# (shared with the world reading; its same-doer clause, fed from `Claim.doer`, links only two of HIS OWN
# deeds); it concludes only on a `concludes` kind, so a field outcome or an amnesty he holds does not end it
# for him (AX-7: he may believe a war on after it ended). No era object exists in his reading. The world
# reading's side-aware and content openers are NOT read here: they need the act, the verb and the record.
#
# LIMITS, STATED (read off the deposit rule, `epistemic.claim_subjects` under the shipped `both`):
#   * One Event deposits SEVERAL claims (its anchor, each change's subject with a `hold` read as its two
#     ends, the act's `subject`), each a move with one referent, and a claim id does not say which Event it
#     came from. They join one strand only when their subjects link, so he may read as two strands what the
#     world reads as one (a `field.lost` naming two settlements in two duchies).
#   * A witness's claims of two acts by one STRANGER still link: each act-caused Event's deposit names its actor
#     (the anchor), so both claims share the actor's id as a referent and link through `_links`'s shared-referent
#     clause -- a lawful same-doer effect from what he saw, not the same-doer clause and not the act store.
#   * NAMED GAP (2), person-side attachment of a joining claim to a world-held strand (`strife-01` §6
#     ruling 4): SETTLED, NOT ATTACHABLE TO THE WORLD'S STRAND. His reading holds no strand a content opener
#     opened (no content opener is read here, and the world's strand is built from the act store). What a
#     joining claim carries, read off `claim_subjects`: a `succession.claimed` deposit names the SEAT (the
#     `hold` it opens, read as its two ends), so it joins a strand of HIS that names the seat; a
#     `petition.filed` deposit names the filer and the minted petition Record and NOT the matter (the act's
#     `subject` is added only for an Event that wrote nothing; the `terms` reach him only in the
#     `content:petition` claim, which is no move), so a petition joins nothing on its matter. He learns of
#     a rival succession only through an `opens` claim naming the seat, and of a petition movement only
#     through an `opens` claim naming the petition Record or its filer. A stated limit, never a widened
#     list (`tests/test_strife_flows.py` pins both halves).
# ===========================================================================

# NAMED GAP (1), THE PERSON-SIDE OPEN-REFERENT TEST, settled by reading what each arm's emitters deposit
# (`epistemic.claim_subjects`, shipped `both`: an act-caused Event names its ACTOR and each change's subject,
# a `hold` edge read as its two ends and every other edge by its own Tenure id; the act's `subject` only when
# the Event changed nothing):
#   * RESTRAINT -- KEPT, keyed on THE PRISONER (B27.03: `epistemic._public_edge_ends` reads a restraint edge as its two ends). `arrest.made`
#     (`_eff_arrest`) deposits the arrester, the prisoner and the seat; `detention.ended` / `ban.ended` (`_eff_pardon`, one kind per
#     closed edge) deposit the pardoner, the prisoner and the seat. The subject the two share is the prisoner, so "on the same
#     party" is on the same person: an `arrest.made` claim on a referent that is the subject of a restraint edge (`_StrifeReading.prisoners`:
#     a `RESTRAINT_KINDS` Tenure's subject, told by the edge's kind and never by whether the arrester still lives), with no later
#     release claim on him. The ARRESTER is not restrained and is not read as one: he is no edge's subject, and where he was once a
#     prisoner too, a claim his own ledger holds of the lap he was SEEN acting in (`seen.who` names him) is not read as a
#     restraint of him. A restraint a bench imposed earns only `matter.determined`, which does not say a restraint opened, and
#     a revocation's ban rides no Event (`_eff_revoke`), so neither is a source.
#   * DOCKET -- DROPPED PERSON-SIDE, NO LEDGER SOURCE NAMES THE MATTER. `case.opened` (`_eff_open_case`) mints
#     the case file, so it deposits the opener and the file, not the matter docketed; `petition.carried`
#     (`_eff_carry`) re-stages the petition, so it deposits the carrier and the petition, not its `terms`;
#     `matter.determined` deposits the judge and the disposal edge. An OPENER is reachable by composition (a
#     `petition.carried` claim on the petition plus the holder's `content:petition` claim, which names its
#     `terms`); the arm is dropped because no CLOSING claim names the matter, so nothing he holds says the
#     docket on it ended.
#   * WAR -- DROPPED PERSON-SIDE, NO LEDGER SOURCE. `at_war` reads live `commit`s to a `WAR_MOOD` Proposition;
#     the deposits of its making (`proposition.uttered`, `commitment.made`) name the Proposition and the
#     actor and never its mood, and no claim kind says "war".
# For the two dropped arms the person concludes on the terminal claim (and a live restraint) alone; no world
# read is substituted.
# The kinds an opened custody earns: the `arrest` row's `emits:` at the degrees whose `writes:` open the edge (its
# Failure, `arrest.resisted`, writes nothing); the kinds a closed restraint earns: the `pardon` row's `emits:`
# (`loop/effects_governance.py` reads `_DETENTION_ENDED, _BAN_ENDED` the same way). Both read off the table, so no
# kind is spelt twice; an empty derivation would silence the arm, so it refuses.
_ARREST = VERB_TABLE.get("arrest")     # `.get`: a lost row reaches `check_restraint_kinds`, not a KeyError
KNOWN_RESTRAINT_KINDS = frozenset(k for d, ks in (_ARREST.emits_by_degree.items() if _ARREST else ())
                                  if _ARREST.writes_by_degree.get(d) for k in ks)
# `pardon` is undrawn (v17 L6 (ED-FA-0080)), so `emits_at` reads its one column whatever band is asked; every kind in it ends a restraint
KNOWN_RESTRAINT_ENDED_KINDS = frozenset(VERB_TABLE["pardon"].emits_at(DEGREE_LABEL[Degree.SUCCESS]) if "pardon" in VERB_TABLE else ())


def check_restraint_kinds(opened, ended, move_kinds=MOVE_KINDS) -> None:
    """REFUSED AT IMPORT, `Unspecified` (as `check_aim_rules`): the restraint arm reads at least one kind off each of
    `arrest` and `pardon`, and every restraint kind is a move kind (`move_kinds`: a kind in `never` passes every
    kind check and would silence the arm). Callable so a test can plant each refusal."""
    if not opened or not ended:
        raise Unspecified(
            "the person reading's restraint arm reads no kind off `arrest` or `pardon`", "verb_table.yaml -- arrest, pardon",
            needs="an `arrest` degree that writes and emits, and a `pardon` that emits",
            law="CR-75 -- an empty derivation would silence the arm, so it refuses")
    stray = sorted(set(opened) - set(move_kinds))
    if stray:
        raise Unspecified(
            f"restraint kind(s) {stray} are not `strife_kinds` `opens` or `joins` kinds", "rosters.yaml -- strife_kinds",
            needs=f"{stray} in `opens` or `joins`",
            law="CR-75 -- a restraint the person reading keys on must be a move, or the arm is silent")


check_restraint_kinds(KNOWN_RESTRAINT_KINDS, KNOWN_RESTRAINT_ENDED_KINDS)


def _ledger_in_order(p: Person, keep: Callable) -> list:
    """His claims `keep` accepts, in the order they landed: `(when, lap)`, then ledger position (eviction
    re-sorts the ledger, so position alone is not the order). Filtered before it is sorted."""
    return [c for _, c in sorted(((i, c) for i, c in enumerate(p.ledger) if keep(c)),
                                 key=lambda ic: (ic[1].when, ic[1].lap, ic[0]))]


def _known_moves(rd: _StrifeReading, p: Person) -> list:
    """His move claims as `Move`s, in landing order. `Move.event` is the claim's id, `Move.doer` his own id on
    his own deed and else `None` (`Claim.doer`; never `actor_of`)."""
    claims = _ledger_in_order(p, lambda c: c.predicate in MOVE_KINDS and c.value is True)
    return [Move(c.id, i, c.predicate, p.id if c.doer == p.id else None, frozenset({c.subject}) - rd.realm, None,
                 c.predicate in OPENS_KINDS, c.predicate in CONCLUDING_KINDS) for i, c in enumerate(claims)]


def flows_known(w: World, p: Person, rd: Optional[_StrifeReading] = None) -> tuple:
    """THE PERSON READING (`strife-00` §4 last paragraph, §5): the strands `p`'s own ledger holds, as `Strand`s
    (identity: the id of the claim that opened it), in the order their first claims landed. Moves are read in
    landing order and linked by `_attach`/`_links`, the world reading's step and rule. Open or concluded is
    `concluded_known`'s. An empty ledger, or one holding no `opens` claim, reads `()`. `rd`: the caller's one reading, shared with `strand_facts_known`."""
    rd = rd or _StrifeReading(w)
    rule = link_rule(w)
    live: list = []
    for m in _known_moves(rd, p):
        s0 = _attach(rd, live, m, rule)
        if s0 is not None:
            s0.take(rd, m)
    return tuple(sorted((_strand_of(rd, s, known_only=True) for s in live), key=lambda s: s.moves[0].index))


def strand_facts_known(w: World, p: Person, strands: tuple, rd: Optional[_StrifeReading] = None) -> tuple:
    """THE WORLD HALF OF A STORY, handed down on `View.strand_facts` (B38.75): for each of `strands` (`flows_known(w, p)`'s, in its order),
    `(strand id, concluded_known, it sits at a realm rung, flow_capacity of its rung's kind)`; a strand placed at no rung reads capacity 0.
    Plain values, so `decision/sheet.py::stories` reads them with no World. One reading's memo (`_StrifeReading`) serves every strand."""
    rd = rd or _StrifeReading(w)
    return tuple((s.id, concluded_known(w, p, s, rd), s.rung in rd.realm,
                  flow_capacity(w.rungs[s.rung].kind) if s.rung is not None else 0) for s in strands)


def open_referents_known(w: World, p: Person, referents, rd: Optional[_StrifeReading] = None, moves: frozenset = frozenset()) -> list:
    """The person-side A10 test, AS HIS LEDGER HOLDS IT (named gap (1), above): each referent he holds under a
    live restraint THAT THE FLOW'S OWN ACTS MADE (S3d; `moves` are its claims), as `("restrained", x)` -- an `arrest.made` claim on `x`, `x` a PRISONER (the subject of a
    `RESTRAINT_KINDS` Tenure, B27.03) not seen acting in that lap, and no release claim on `x` landed after it. The docket and war
    arms have no ledger source and are dropped. `w` is read for the tenure index only (`rd`'s, when a reading
    passes one), and only for an edge's kind and subject (immutable): never whether the edge, or anyone on it, is live. Empty
    means no open referent he knows of remains. `rd` is for ONE reading only: its tenure index is built on first
    use, so an `rd` reused after `w.tenures` grows misses a new custody edge."""
    refs = frozenset(referents) & (rd or _StrifeReading(w)).prisoners
    if not refs:
        return []
    # the arrester, once a prisoner himself, is not restrained by the arrest he made: a claim on `x` is not read where the holder SAW `x` act in its lap, and at the kind's own stratum (`person_q.deed_doer`'s own test of a doer: seeing him give or speak is not seeing the arrest)
    acting = _seen_index(p.ledger)[1]
    live: set = set()
    for c in _ledger_in_order(p, lambda c: c.subject in refs and c.value is True):
        if c.predicate in KNOWN_RESTRAINT_KINDS:
            if c.id in moves and not any((c.subject, st) in acting.get((c.when, c.lap), ()) for st in _KIND_STRATA[c.predicate]):
                live.add(c.subject)
        elif c.predicate in KNOWN_RESTRAINT_ENDED_KINDS:
            live.discard(c.subject)
    return [("restrained", x) for x in sorted(live)]


def concluded_known(w: World, p: Person, strand: Strand, rd: Optional[_StrifeReading] = None) -> bool:
    """`concluded`'s rule (b) (`_concluded`) over HIS strand (one `flows_known(w, p)` returned), against
    `open_referents_known`: a `concludes` kind latest, nothing open he knows of. A strand of the world reading is
    refused, before anything else is read: its moves are Events he may not hold, and judging one by his ledger
    would read the world through him. `rd`, when passed, is for one reading only (`open_referents_known`)."""
    missing = {m.event for m in strand.moves}
    for c in p.ledger:
        if not missing:
            break
        missing.discard(c.id)
    if missing:
        raise InstrumentDefect(f"concluded_known: strand {strand.id!r} is not {p.id}'s reading "
                               "(read his strands with `flows_known`)")
    return _concluded(strand, lambda: open_referents_known(w, p, strand.referents, rd, _move_events(strand)))


# B38.64 (`30_WR_C` commit 2): a strand's STATE in the world reading. Landed here, not in the harness, so a loop step may read it (B51.05's lapse).
STRAND_OPEN, STRAND_CONCLUDED, STRAND_DORMANT, STRAND_LAPSED = "open", "concluded", "dormant", "lapsed"


def held_by_anyone(w: World, strand: Strand, known: dict, rd: Optional[_StrifeReading] = None) -> bool:
    """IS A STRAND OF THE WORLD READING HELD OPEN BY SOME LIVING PERSON: does any person in `known` (`{person id: flows_known(w, p)}`, computed once per
    reading by the caller) have a strand of his own reading that he does not read concluded (`concluded_known`) and whose referents meet `strand.subject`?
    `known` names only persons the world holds, so a dead man's reading is not asked. `rd` is one reading's memo (`concluded_known`'s)."""
    rd = rd if rd is not None else _StrifeReading(w)
    for pid, strands in known.items():
        p = w.persons.get(pid)
        if p is not None and any(s.referents & strand.subject and not concluded_known(w, p, s, rd) for s in strands):
            return True
    return False


def strand_state(w: World, strand: Strand, known: dict, rd: Optional[_StrifeReading] = None) -> str:
    """`concluded` (the world reading's `concluded`); else `open` when some living person holds an open strand sharing its subject (`held_by_anyone`);
    else `lapsed` when `_passed_out_of_use` (B51.05: no open referent and silent for `Fixtures strand_lapse` seasons; never at `None`); else `dormant`: open in the world and held
    by no one, as a dormant volcano is still there and quiet. A strand that was dormant (or lapsed) and gains a move in a later season is REVIVED, a reading across seasons
    that the instrument takes (`harness/storybar.py::life_summary`), not a state."""
    if concluded(w, strand):
        return STRAND_CONCLUDED
    if held_by_anyone(w, strand, known, rd):
        return STRAND_OPEN
    return STRAND_LAPSED if _passed_out_of_use(w, strand) else STRAND_DORMANT


def _passed_out_of_use(w: World, strand: Strand) -> bool:
    """B51.05 (J-2): THE TWO CONJUNCTS OF A LAPSE THAT NEED NO PERSON'S READING -- `Fixtures strand_lapse` is set; the strand has NO OPEN REFERENT (`open_referents`, the test `concluded` applies, called
    and not copied: no live restraint its own acts made, no `at_war` among their factions, no docketed matter on its referents); and its LAST MOVE is `strand_lapse` or more seasons old (`Event.emitted_at`
    against `w.tick`; the count starts at the last move and a new move resets it). `strand` is of the world reading (`flows_in(w)`), whose `Move.index` is a position in `w.log`.
    A last move the log does not hold at that index (a hand-planted strand) has no beginning to count from and does not lapse: an unknown age is not an old one (`lapsing_items`' precedent).
    The third conjunct, that no living person holds it (`held_by_anyone`), is the caller's: it is the dear one."""
    lapse = w.fixtures.get("strand_lapse")
    if lapse is None:
        return False
    last = max(strand.moves, key=lambda m: m.index)
    if not 0 <= last.index < len(w.log) or w.log[last.index].id != last.event:
        return False
    return w.tick - w.log[last.index].emitted_at >= lapse and not open_referents(w, strand.parties, strand.referents, _own_moves(w, strand))


def lazy_known(w: World) -> Callable:
    """`strand_ended`'s `known` for a loop over strands (B51.05): a zero-argument reader of `{person id: flows_known(w, p)}` that builds it on its first call and keeps it for the loop's own
    life, so a loop whose strands never reach the held-by-anyone test (none lapsed: always, at `strand_lapse` `None`) reads no person."""
    box: list = []

    def get() -> dict:
        if not box:
            box.append({pid: flows_known(w, p) for pid, p in w.persons.items()})
        return box[0]
    return get


def strand_ended(w: World, strand: Strand, known=None, rd: Optional[_StrifeReading] = None) -> bool:
    """B51.05 (J-2): HAS A STRAND OF THE WORLD READING ENDED -- `concluded`, or `lapsed` (`strand_state`'s two ended states): THE ONE PREDICATE THE PRESENT-TENSE READERS OF A STRAND'S OPENNESS CALL
    (`presented`'s slot, `flow_stakes_within`'s concluded test). `known` is `{person id: flows_known(w, p)}` or a zero-argument reader of it (`lazy_known`); `None` builds it here, when a lapse is
    reached. Cheap conjuncts first: a strand `concluded`, or one that has not passed out of use, never reads a person. `era_turns` does not call it: it replays by index, and who remembered a
    strand at a past index has no carrier (the stated limit above `era_turns`)."""
    if concluded(w, strand):
        return True
    if not _passed_out_of_use(w, strand):
        return False
    if known is None:
        known = lazy_known(w)
    if callable(known):
        known = known()
    return not held_by_anyone(w, strand, known, rd)


def flow_stakes(w: World, p: Person, classes: frozenset = FLOW_STAKE_CLASSES) -> tuple:
    """WHAT IS AT STAKE IN THE FLOWS `p` HOLDS OPEN (v11 CR-78, `strife-00` §5 "the stamp" [ASSUMPTION; medium;
    Jordan to correct; revert: ship off, `Fixtures stamp_flow_stakes`]), as ids `questions_for` stamps onto the
    question he answers (`_stamped`), each as the class `World.class_of` gives it. For each strand of
    `flows_known(w, p)` that he does not read concluded (`concluded_known`: it reads the strand's last move's kind,
    `Strand.moves[-1].terminal`, so from this term a loop step reads the `concludes` set), in his reading's order,
    its referents and parties sorted by id: the rungs, persons and offices among them. Never twice (the first
    kept); never `p` himself (a stake he is is no occasion to act on himself: `detainees_held`' and
    `enemies_heard`' own exclusion [ASSUMPTION; medium; Jordan to correct; revert: keep him]). Each id meets
    `_of_stamped_class(w, ..., classes)`: a class outside `classes` (default `FLOW_STAKE_CLASSES`, `rosters.yaml: flow_stake_classes`) is refused, and
    so is the writ skip a question's own referent meets. `Strand.rung` is NOT stamped: it is computed from the
    live home of every person a strand names (CR-77's stated limit, above `flows_known`), so stamping it would
    hand a person the place where another man lives now, and a realm-wide strand's rung is the realm root.

    WHAT IT DOES NOT READ: a flow's opening kind, or any World fact beyond the person reading's own (`flows_known`:
    his ledger, and the live containment tree under CR-77's stated limit, which also fixes a strand's `parties`
    by the live cast) and which collection holds an id. Which verb forms on a stamped referent, and whether it is
    chosen, is the person's own (R10): two persons in one flow choose differently, and none is told what the flow
    does next. Resolver-side and read-only (`04` §A.2: the stamp arrives as Questions, so `decision/` reads
    nothing new and holds no World). `()` for a person whose ledger holds no `opens` claim, which is every person
    after one season of the realm `boot/realm.py` builds, at the default configuration (CR-77's control).

    ⚠ A SHARED-CLASS COST, ACCEPTED ON `holdings_to_found`'s PRECEDENT (the fold disposes): a named settlement the
    person lives under is a stake, and `migrate` (`own`-eligible) forms on it and is refused at `write`
    (`places_named` exists to avoid exactly that, but the plan's EXIT requires his own settlement stamped).
    H-274 records the refused count on against off."""
    rd = _StrifeReading(w)
    return _stakes_of(w, p, flows_known(w, p), lambda s: concluded_known(w, p, s, rd), classes)


def _stakes_of(w: World, p: Person, strands, is_concluded: Callable, classes: frozenset) -> tuple:
    """B11F2.07 (CR-100): THE LOOP BODY `flow_stakes` AND `flow_stakes_within` SHARE, one owner -- for each strand of `strands` that `is_concluded` does not read concluded,
    in the order given, its referents and parties sorted by id, never `p` himself, never twice, each through `_of_stamped_class(w, ..., classes)`."""
    out: list = []
    for s in strands:
        if is_concluded(s):
            continue
        out.extend(x for x in sorted(s.referents | s.parties) if x != p.id)
    return _of_stamped_class(w, tuple(dict.fromkeys(out)), classes)


def flow_stakes_within(w: World, p: Person, flows: Flows, classes: frozenset = FLOW_STAKE_CLASSES) -> tuple:
    """WHAT IS AT STAKE IN THE FLOWS `p` LIVES WITHIN, WHETHER OR NOT HE HOLDS ANY MOVE OF THEM (v12 B11F2.07, CR-100, `strife-00` §5 R9: *awareness is not required to be within
    a flow* [ASSUMPTION; medium; Jordan to correct; revert: ship `Fixtures stamp_flow_within` off, which it ships]), as ids `questions_for` stamps beside `flow_stakes`'s. For each
    strand of `flows` (the WORLD reading, `flows_in(w)`, read at the kind-level terminal, so a strand the harness's `terminal_for` reads concluded may still be stamped: CR-97 (g) measures the
    strands the two disagree on) that is PRESENTED (`presented`: the slots `flow_capacity` bounds, so a strand grouped under the flow above stamps nothing, and L2's damping
    reaches L5 by construction) at a rung `p` is within (`_person_within`, `within`'s person limb), or is a realm-rung strand of the open era, and is not `concluded`: its
    referents and parties, through `_stakes_of`, as `flow_stakes` reads a strand of his own. Reads the log through `flows` and no ledger, so a person who has heard of nothing
    is stamped what a witness is (the within half of L5). Resolver-side and read-only; applies to every person alike (ID-17): the inputs are containment, the log and the closed class set."""
    rd = _StrifeReading(w)
    known = lazy_known(w)                          # B51.05: the concluded test is `strand_ended` (concluded, or lapsed)
    return _stakes_of(w, p, within_stamped(w, rd, flows, p.id), lambda s: strand_ended(w, s, known), classes)


def within_stamped(w: World, rd: "_StrifeReading", flows: Flows, pid: str, shown=None, era=None) -> list:
    """THE STRANDS THE WITHIN-STAMP READS FOR `pid`, before the concluded test: those of `flows` at a rung he is within that `presented` shows (at most `flow_capacity`
    per rung below the realm), plus every strand of the open era at a realm-kind rung (`presented` skips the realm kind, so the era's realm strands are stamped whole,
    bounded by the era's cut and by conclusion alone). One owner: `flow_stakes_within` and the harness's (g) dose both call it. `shown` and `era` may be passed
    to read them once for many persons."""
    if shown is None:
        slots, _grouped = presented(w, flows)
        shown = frozenset(i for ids in slots.values() for i in ids)
    era = frozenset(open_era(flows).strands) if era is None else era
    return [s for s in flows.strands
            if s.rung is not None and _person_within(rd, s.rung, pid) and (s.id in shown or (s.rung in rd.realm and s.id in era))]


def constitution_of(faction: Optional[str]) -> str:
    """The `arrangements.yaml: context.constitutions` key `faction` (a roster name) selects: the row whose own authority (`own_authority`) is its authority
    (`AUTHORITY_BY_FACTION`), and the first row where no row's is (no faction, or one a row does not name)."""
    authority = AUTHORITY_BY_FACTION.get(faction)
    return next((rid for rid, row in CONTEXT["constitutions"].items() if authority is not None and own_authority(row) == authority), next(iter(CONTEXT["constitutions"])))


def constitution_in_force(w: World) -> str:
    """B51.01 (R-5, R-26): THE CONSTITUTION IN FORCE -- the `arrangements.yaml: context.constitutions` key the proceeding is tried under. A Query
    computed when read: no stored field, no map from a faction to a constitution, no token. In one fixed order: the row the faction the
    head seat's holder answers to (`realm_head_seat`, `hold_force`, `faction_holding`) selects (`constitution_of`); else, the head seat held by nobody (or the realm having none), `Fixtures default_constitution`, which no held seat reads. A first
    branch, a Record that changes the law, is B51.52's to add before these two; nothing is read for it here."""
    seat = realm_head_seat(w)
    t = hold_force(w, seat) if seat is not None else None
    if t is None:
        return w.fixtures.get("default_constitution")
    return constitution_of(FACTION_BY_PROP.get(faction_holding(w, t.subject)))


def lawful(w: World, row: dict, in_force: Optional[str] = None) -> bool:
    """B51.02 (J-1, J-5; R-6): IS A PROCEEDING'S ARRANGEMENT `row` LAWFUL UNDER THE CONSTITUTION IN FORCE -- false where its `unlawful` names the row's id, or the row's rite and the row is not
    of the constitution's own authority (`own_authority`: the one it weighs most; a rite it names stays lawful in a row of that authority, V2 p4 §L 12). It never reads `consented`: the
    licence is B24a.01's. `in_force` is the constitution a caller has read already (`proceeding_input`), so the seat is read once. A verb-level list (which acts a constitution forbids at
    formation) is not built: the lists name arrangement and rite ids, no verb row (H-1147)."""
    c = CONTEXT["constitutions"][in_force or constitution_in_force(w)]
    return row["id"] not in c["unlawful"] and not (row["rite"] in c["unlawful"] and row["authority"] != own_authority(c))


def strife_in_force(w: World) -> Optional[str]:
    """B51.06 (J-3; R-8): THE STRIFE ROW A COURT READS -- the `arrangements.yaml: context.strife` key of the conditions standing NOW, or `None` where none of them is mapped (the caller's
    own `peace`). A Query computed when read, nothing stored (T-a): the kinds of the `troubles` still open (S3c; a trouble that has closed is not read, though the era it stood in runs
    on), each mapped by `context.strife_of` (a condition the map does not name, `contested`, `occupation`, reads nothing); where several map, the row with the highest `unrest`, the first in
    the roster's order on a tie `[ASSUMPTION; medium; Jordan to correct; revert: the first standing]`. The age is not read here: it stays `plain` (R-7).

    ONE READING SERVES EVERYONE WHO CHOOSES (v17 M.C): the driver asks it once before DELIBERATE (`keep_strife`), whose world is frozen, and a chooser inside the map is answered from that;
    anyone else, and a caller whose driver did not ask, reads the log."""
    if w._in_parallel_map and (kept := w.barrier_cache_get("strife")) is not None:
        return kept[0]
    standing = {t.kind for t in troubles(w) if t.closed is None}
    rows = [CONTEXT["strife_of"][c] for c in ERA_CONDITIONS if c in standing and c in CONTEXT["strife_of"]]
    return max(rows, key=lambda r: CONTEXT["strife"][r]["unrest"]) if rows else None


def keep_strife(w: World) -> None:
    """`strife_in_force`, kept for the barrier (`(answer,)`, since the answer may be `None`)."""
    w.cache_at_barrier("strife", lambda: (strife_in_force(w),))


def errands(w: World, p: Person) -> tuple:
    """v17 OFFER/4: `((man, place), ...)`, sorted -- the men `p` has an errand for and the place in need that prompted each (`_errand_rows`, less the seat)."""
    return tuple(dict.fromkeys(row[:2] for row in _errand_rows(w, p) if row[1]))


def _errand_rows(w: World, p: Person) -> tuple:
    """v17 OFFER/4: `((man, place, seat), ...)`, sorted, one seat a pair -- the man, the place in need that prompted the errand and the seat to order him by; a pair `p` has already ordered and, by his own ledger, not had answered drops out (`_orders_standing`).
    THE MEN `p` HAS AN ERRAND FOR (v16 S-R04.c2.01, `dispatch`'s occasion; `vacancies`' and `heirs_named`' shape), sorted, each once: for each seat of
    his own live `hold`s whose grant carries `dispatch` (`Tenure.granted_acts`, the one owner of the grant's shape) and whose purview reaches a place his OWN
    ledger holds in need (`places_in_need`, the one reader of a known shortfall), the men that seat may order -- those he reads as commanded through it
    (`person_q.commanded_read(p, seat)`: his sworn men and the holders he names of other seats, his own ledger) and that the fold's own basis admits
    (`commands`, the rule `_req_dispatch` asks, so no man is named whom the order would be refused for). The ids come from his own ledger; the store is
    asked only to gate them (`purview_reaches`, `commands`), D-6. `()` for a man granted no `dispatch`, or who has heard of no need in its purview.

    IT OPENS THE QUESTION AND DECIDES NOTHING (A-47): `questions_for` stamps the men as `Person` (`dispatch`'s class) under the occasion `errand`
    (`rosters.yaml: rosters.occasion_answers`: `dispatch` answers it), and whether he sends one is his draw. ⚠ TWO LIMITS, STATED: (1) the order's deed rides
    the act and is not written on the Record; (2) a SHARED-CLASS COST, `recalls`'
    precedent: the other `Person`-classed rows (`capture`, `retain`, `interview`, `tie`) form on the stamped men too, and the fold disposes.
    [ASSUMPTION; Jordan to correct; revert: drop the `errand` term in `questions_for`, its `occasion_answers` row and its `OCCASION_TERMS` member.]
    Resolver-side and read-only."""
    seats = [t.object for t in p.tenures if t.kind == "hold" and t.live and t.object in w.offices and "dispatch" in t.granted_acts]
    if not seats:
        return ()
    hungry, worn = places_wanting(w, p), worn_known(w, p)
    needy = tuple(sorted({*places_in_need(w, p), *worn}))
    if not needy:
        return ()
    out: set = set()
    for s in seats:
        # a place only an arriving army is placed at is none a complying man could be found in (`arrival_only`)
        reached = [r for r in needy if not arrival_only(w, r) and purview_reaches(w, w.offices[s], r)]
        places = [r for r in reached if r in hungry] or [r for r in reached if r in worn] or reached      # a town going without comes first, then a damaged harbour
        if places:
            men = [x for x in commanded_read(p, s) if x in w.persons and commands(w, p.id, s, x)]
            out.update((x, r, s) for x in men for r in places if place_of(w, x) != r)      # a man already there has nowhere to be sent
    standing = _orders_standing(w, p) if out else set()
    first: dict = {}          # ONE SEAT A PAIR: a holder of two seats that both reach and command would otherwise order the same man there twice
    for row in sorted(out):
        if row[:2] not in standing:
            first.setdefault(row[:2], row)
    # A man whose every pair is standing is named with no place, so no order at all forms on him while one stands (`options._opening_set`): a bare one would send him with no place, again and again.
    waiting = {m for m, r, _ in out if (m, r) in standing} - {m for m, _ in first}
    return tuple(first.values()) + tuple((m, "", "") for m in sorted(waiting))


def _orders_standing(w: World, p: Person) -> set:
    """THE `(man, place)` PAIRS OF `p`'s OWN ORDERS THAT STILL STAND: a `dispensation` naming a place that `p`'s own `dispatch` made (he may have handed the paper over), not lapsed, on which his own ledger holds no answer."""
    answered = {c.subject for c in p.ledger if c.predicate in WRIT_ANSWERED_KINDS}
    out: set = set()
    for rid, rec in w.records.items():
        if rec.kind != "dispensation" or order_destination(w, rid) is None or rid in answered or (rec.stages and not a_stage_unmatured(w, rec)):
            continue
        made = _creating_act(w, rid)
        if getattr(made, "actor", None) == p.id and made.verb == "dispatch":
            out.add((rec.subject_matter.get("terms"), rec.subject_matter["at"]))
    return out

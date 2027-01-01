"""`season.loop.effects_information` -- records, propositions, matters: create_record, issue,
covenant, conceal, open_case, carry, determine, argue, petition, survey, forge, give, seize, arrest,
destroy_record, utter, construe, commit, challenge, marshal, surrender.

Holds the document/proposition/
matter cluster: the one mint (`_mint_document`) that `create_record`, `issue`, `petition` and
`open_case` share, plus its own small readers (`_content_of`, `_addressed`, `_seat_rung`) -- all four
stay local, since nothing outside this file's own verbs calls any of them. See `effects_shared.py`
for `effect_for`, `_operand` and the cross-file helper this file's `determine` calls
(`_new_oblige_term`).
"""

from __future__ import annotations

from copy import deepcopy
from math import ceil
from dataclasses import asdict, replace
from typing import Optional

from engine.dice_engine.dice_engine import DEGREE_LABEL, Degree
from engine.substrate import composition

from ..data.arrangements import ARRANGEMENTS, RITES, adjourns, kind_at, kinds_of
from ..data.content import untried         # v19 SENTENCE: what the offence list gives a court
from ..data.days import FIRST_DAY
from ..data.instruments import ACCORD_FORM, INSTRUMENTS, PEACE_FORMS     # v12 B32.05: the forms `_mint_dispensation` admits on a writ or a covenant
from ..data.rosters import SHOWN_KEY
from ..data.rosters import NAMES_VOTE_KEY
from ..data.rosters import FORM_KEY                         # v12 B32.05: the content key naming one
from ..data.rosters import is_stand_in
from ..state.gate import held_by_name
from ..data.rosters import AMENDS_KEY, WARRANT_MARK, factions_compatible, faction_prop_id, seat_rank, CAUSE_FACTIONS, SERVES, LETTER_ANSWER_KEY, WHERE_REFUSED         # v17 NOTICE/2: the mark `warrant`'s effect writes; an upheld complaint's order
from ..data.rosters import is_faction_proposition
from ..data.affiliations import AFFILIATION_CEILING, AFFILIATION_FLOOR
from ..data.rosters import church_creed, church_faction, old_faith      # v19 HOLY PLACES: a sermon
from ..queries.person_q import conviction_stand
from ..queries.world_q import flock, home_settlement, shrine_open
from ..data.rosters import AUTHORITY_BY_FACTION, HEAD_SEAT      # v19 COURT NAMED: whose court a seat opens a case in
from ..data.matrix import matrix_row
from ..data.requires import BROUGHT_KEY, HEARING_KEY, REQUIRES_OPERANDS, Observation
from ..data.rosters import (
    DEGREE_STEP, MATTERS, task_share,
    ACCOUNT_KIND, ACCOUNT_SAID_KEY, CASE_KIND, CHALLENGE_KIND, FORGEABLE_KINDS, FORGED_KEY, CHALLENGE_TERMS, CHALLENGER_KEY, GROUNDS_KEY, COVER_AS, COVER_KEY, COVER_KIND, FACTION_BY_PROP, ORDER_AT_KEY, ORDER_KIND,
    ORDER_RETREAT_AT, ORDER_RETREAT_KEY, RECORD_CONTENT, RECORD_KIND_KEYS, RESOLUTION_KIND, RESOLUTION_SEAT_KEY,
    RIG_KEY, RIG_LEVELS, STAKES_KEY, SUBTREE_OCCUPATION_KINDS, forge_quality_at, pressed)
from ..gaps import Forbidden
from ..data.verbs import CITES_KEY, CONFESSION_MATTER, DEED_KINDS, DISPOSING_BANDS, SAID_KEY, TERMS_DRAFTED, VERB_TABLE
from ..queries import faction_q, world_q
from ..queries.inputs import (ACCEPTED_STAGE, ADJOURNED_STAGE, ANSWERED_STAGE, DECLINED_STAGE, DISMISSED_STAGE, FAILED_STAGE, FILED_STAGE, STRUCK_CAUSE, VOIDED_KIND, VOIDED_STAGE, ArmyCommand, Outcome, exchanges,
                              is_dismissed, is_failed)
from ..seam.ladder import degree_of
from ..seam.wrappers.sigma import _rank_gap_of, _witnesses_of
from ..queries.person_q import ABOUT_KEYS, addressed_to, addressees_of, argued_pursuits, attributed_deeds, charge_offence, consequence_pursuits, dispute_grounds, grievance_fade, serious_wrong, held_cites, listed_wrong, PAIRED_KINDS, PERSON_SUBJECT_KINDS, lossy_copy, peace_letters, posted_claims
from ..queries.world_q import admitted_to, faction_props, members      # v19 JOINING: the one reading of a joining, asked again where the act names its admitter
from ..queries.world_q import names_town
from ..queries.world_q import (asker_of, works_under_way,
    reception,
    covenant_asks,
    _warrant_custody_seat,
    may_take_in_person, occupying_faction, place_seizable_by, hold_rung,
    ARMY, BAN_KIND, DETAIN_KIND, DOCKET_ARRANGEMENT, DOCKET_ARRANGER, DOCKET_CASE, DOCKET_PETITION, DOCKET_RIG, army_of, docketed, docketed_under,
    occasioned_by, opening_event_of, adjourned_by, case_file_for, case_file_held, faction_holding, filings, faction_of, garrison_sites, new_items_malformed, hold_force, army_read, holder_faction_of, issuing_seat, place_of, restrained,
     siege_pressed_by, side_of, slot_for, carried_slot, carried_matter, petition_venue, FALLBACK_ROW, tie_live, warrants_for, works_for, works_target, WAR_MOOD, war_called,
    CLAIM_MOOD, claim_id, petition_seat, petitioned_seat, plot_held, plot_id, target_seat,
    HOLDS_MOOD, construal,                                 # v12 B25.16: a reading of a writ's terms, the one owner of S2B §2's steps 1-2
    seats_on,                                              # B23.12: MOVED to `world_q` (the march's `claim` occasion reads it); re-exported, `faction_q.head`'s precedent
    ANSWER_STAGE, served_at,                               # B28.06 step 3: a challenge's answer window, wound at its service (`_eff_give`)
    challenge_stands,                                      # WAR/1: a second call-out of a man while the first is open
    is_citation,                                           # v16 R04.c3 B28.33: a citation's answer window, wound as a challenge's
    _word_answers, made_at, minting_verb,  # v19 AGREEMENTS
    DOCKET_VENUE, bringer_of, ground_of, judging_set, lawful,  # v19 COURT NAMED
    charged_offence, excused_harms, sentenced_row,         # v19 SENTENCE
    HELD_OVER_KIND, earliest_sitting, first_court_day,      # v19 COURT: a matter held over, and the court's new day
    spoken_to,
    commands, in_the_same_town, maker_of, residence_of, road_days, settlement_at,
    refused_this_season,
    petition_asks, pleads_for,                                          # v19 PLEA
    AT_STEM, held_in_place, realm_head_seat,               # v19 ARREST: the claim saying where a person is; who can go; who is sovereign
)
from ..state.carriers import Proposition, Question, Record, Said, Tenure, is_clock_stage, subject_of
from ..data.fixtures import UTTER_CONTENT_ON             # B25.06: the shipped arm of `utter_content`
from .predicates import _req_utter, charged_file         # B25.06: B21.62's and B21b.13's clauses, now this effect's decline; B25.10: the file a charge is on
from ..state.carriers import ARRANGEMENT, DETERMINED_BY
from ..state.gate import (
    WARRANT_ACT, purview_reaches,
    DETERMINABLE_DISPOSALS, NO_CHANGE, PETITIONED_DISPOSALS, PLOT_MOOD, PLOT_PREDICATE, RECORD_DISPOSAL, SEAT_DISPOSAL, UNDECLARED_DISPOSAL, Change, Subject, may_cede,
    may_determine, may_seize,
    may_declare, may_warrant, may_wage, seat_faction, TENURE_CLOSED,
)
from ..state.ids import H

from .effects_shared import _new_oblige_term, _operand, effect_for
from .effects_economy import _fall                       # B23.04: `seize_place`'s Partial, `raze`'s formula

# v9 SC-02 `22b` step 24: the kind a pursuit write earns, read off its matrix row (`write_matrix.yaml`
# `(Person, pursuits)`, `emits:`), never spelt here; a row emitting other than one kind fails at import.
PURSUIT_MOVED, = matrix_row("Person", "pursuits").emits


@effect_for("create_record")
def _eff_create_record(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """§E3: `create_record` writes `(Record, exists)` and `(Record, stages)`. `H-63` is why the
    VALUES are here and not in the table.

    ⚠ THE STAGES COME FROM THE ACT, NOT FROM A DEFAULT. #353 `:1043` (§54 item 14) makes the
    stage list ACT-DECLARED -- "the act DECLARES the stages and their terms" -- so an act that
    names none creates a record with none, and the instrument does not invent a ladder. That is
    what makes Carin's season the case `PLAN.md` §6.1 chose: a Record with act-declared stages is
    the largest ruled row in the corpus and nothing about it needs a default.

    G4 -- WHAT IT NAMES: THE RECORD, whole -- what it always reported; the maker's `hold` is not
    named (a second receipt on every `record.created` would move every hash that has one). A new
    id always moves (absent -> present). The one no-op is an act naming an id that ALREADY holds
    an identical Record: the Record does not move, the gate refuses, and the `hold` the write
    opened beside it is PUT BACK with the refusal -- so the maker does not end up holding a second
    edge on a record the act did not make. A DIFFERING Record on an existing id is DECLINED
    since v12 B24a.05 (`_mint_document` declines any taken id, as `utter` refuses the same
    case for a Proposition by immutability, S14); it was an overwrite before.

    ⚠ PLAN POSITION `15`: THE MINT IS `_mint_document`, SHARED BY `issue` AND `petition`. What this
    verb adds is only its own reading of the act: the kind the act declares (else `text`), the
    content the act carries verbatim, and the rung the act names (else the actor -- r2 `02` §A.4
    records that default as a defect and leaves it to `place_of`'s owner).

    ⚠ PLAN POSITION `24e`: THIS IS THE `works`' PRODUCER, AND IT DECLINES A SECOND LIVE WORKS ON ONE
    TARGET. r2 `04` §A.6.2's moment 1 -- *"DECLARE the works: `create_record` -- exists, RUNS"* -- so
    the kind needed no new verb: an act declaring `kind: works` and `subject_matter: {plan, at}`
    mints one, with the maker's `hold` that makes him its master. The one thing added is r2 §A.6.3's
    *"one works per target"*: `queries/world_q.py::ceiling` cannot say which of two works bounds a
    fabric, so a works whose `(plan, at)` a live works already plans is `NO_CHANGE` -- the refusal
    the fold emits for any declined mint (`act.refused`, this row declaring no kind of its own;
    `F.20b`). r2 put the guard on `found` as a `cardinality` conjunct; see `works_for` for why it
    lives at the producer instead. A computed act carrying `said` (its `holds` conjunct copied it at
    CHOOSE, v12 B26.07) writes an ACCOUNT (below); every other kind, and an act declaring none and
    carrying no `said`, mints as a plain document (`text`)."""
    d = a.payload if isinstance(a.payload, dict) else {}
    # v12 B26.07 (`14_VERBS_MATERIAL_D` §2): AN ACT THAT DECLARES NO `kind` AND CARRIES `said` -- every computed act, whose named `holds` conjunct
    # copied it at CHOOSE -- WRITES AN ACCOUNT (`_account_of`); a declared kind mints as below. A lost draw never reaches here (the fold's `draw` clause).
    # The PAYLOAD's key is the act's `SAID_KEY` (`data/verbs.py`); `ACCOUNT_SAID_KEY` is the account RECORD's content key (`_account_of`), a different carrier.
    if d.get("kind") is None and isinstance(d.get(SAID_KEY), Said):
        return _mint_document(w, a, ACCOUNT_KIND, _account_of(w, a, d[SAID_KEY], res), d.get("rung") or a.actor, earns="record.created")
    kind = d.get("kind") or "text"
    plan, at = works_target(kind, d.get("subject_matter"))      # (None, None) for any other kind
    if works_for(w, at, plan) or (at is not None and d.get("subject") == at and works_under_way(w, at)):      # v19 PLANS: a town raises one building at a time (a plan drawn in play)
        return NO_CHANGE
    if kind == "army":
        if not _army_mintable(w, a.actor, d.get("subject_matter")):
            return NO_CHANGE
        taken = _army_taken_up(w, a)
        if taken is not None:
            return taken
    if kind == ORDER_KIND:      # a standing order is minted by `marshal` alone: its closed role / retreat_at sets, its purview conjunct, its withheld arm
        return NO_CHANGE
    return _mint_document(w, a, kind, d.get("subject_matter"), d.get("rung") or a.actor, earns="record.created")


def _army_taken_up(w: "World", a: "Act") -> Optional[Change]:
    """B22.22 (`14_VERBS_MILITARY_C` Edit 6; A-15): A LEADER OF A FACTION WHOSE ARMY STANDS UNHELD TAKES UP ITS ROLL, and mints nothing. The lowest-id `army` Record of his faction that nobody holds (`army_of` counts the held
    only, which is why `_army_mintable` admitted him) is the one: his `hold` opens on it and `record.taken_up` is what the act earns. THE WRITE-THROUGH: the Record's `subject_matter` is written as
    `world_q.army_read` says it stands -- the men who went while it was leaderless, through the module's own `discharge` -- before the hold opens, so the next read starts from the written value and adds nothing
    (the army is held now, and no season is drawn twice). `None` where no unheld army of his faction exists: the act mints, as it did."""
    faction = a.payload["subject_matter"]["faction"] if isinstance(a.payload, dict) else None
    unheld = sorted(r.id for r in w.records.values() if r.kind == "army" and isinstance(r.subject_matter, dict)
                    and r.subject_matter.get("faction") == faction and hold_force(w, r.id) is None)
    if not unheld:
        return None
    rec = w.records[unheld[0]]
    read = army_read(w, rec)[0]
    held = _makers_hold(w, a.actor, rec.id)

    def perform() -> None:
        rec.subject_matter = read
        w.add_tenure(held)
    return Change((Subject.edge(held, earns="record.taken_up"), Subject.entity("records", rec.id, earns="record.taken_up")), perform)       # the hold always moves; the Record only where the roll thinned


def _account_of(w: "World", a: "Act", said: Said, res: "Resolution | None") -> dict:
    """v12 B26.07: WHAT AN ACCOUNT SAYS -- `terms` the act's `subject` (`_content_of`, `content.read_from`), `said` the writer's `Said` as a dict
    (`case`'s `charge` precedent). At a band whose `task_share` is short of whole (`Partial`) the value is copied lossily by the told copy's rule (`person_q.lossy_copy`: one dropped addressee
    or one drifted amount), keyed on a hash of the act and spending no draw; at every other band it is copied as he holds it. ITS `chain` ENDS IN
    THE WRITER: the paper names who wrote it, so its holder's told deposit (`loop/witness.py`) reads the chain off the paper, never off the act store."""
    value = said.value
    if task_share(res.degree if res is not None else None) < 1:      # a share short of whole -- `Partial`, read through the one fraction (B07.02)
        sel = int(H(w.world_seed, w.tick, a.actor, f"account:{a.id}"), 16)
        value = lossy_copy(value, str(said.predicate).partition(":")[0], sel, w.fixtures.get("told_drift_band"),
                           ceiling=w.fixtures.get("condition_scale"))
    content = _content_of(a, ACCOUNT_KIND)
    content[ACCOUNT_SAID_KEY] = said._replace(value=value, chain=tuple(said.chain) + (a.actor,))._asdict()
    if said.subject in w.persons and said.subject != a.actor:       # v17 NEWS/3: whom it concerns (`record_kinds.optional.account`)
        content[RECORD_CONTENT["addressee"]] = [said.subject]
    return content


def _army_mintable(w: "World", actor: str, content) -> bool:
    """ED-IN-0306 phase 2. An `army` Record is minted whole and well formed (`mass_battle.army`'s `validate`), for a
    faction Proposition the world holds, BY A MEMBER OF THAT FACTION (`faction_holding`: anyone else minting it
    would lock the faction out of its own army) WHO SITS IN A MUSTER SEAT OF IT (B21.59, `06_FA_levy_through_the_seat_B` edit 4:
    `gate.may_wage`, B21.58 -- a faction's army is not its first minter's), and ONE PER FACTION (`world_q.army_of`, which counts HELD armies
    only): a second would leave two records claiming to be one faction's army, with no rule for which the battle
    reads."""
    if not isinstance(content, dict) or not isinstance(content.get("faction"), str) \
            or content["faction"] not in FACTION_BY_PROP or content["faction"] not in w.propositions:
        return False
    if faction_holding(w, actor) != content["faction"]:        # a faction's army is raised by one of its own
        return False
    if not may_wage(w, actor, content["faction"]):             # B21.59 (edit 4): ... through a muster seat of it (`may_wage`, B21.58)
        return False
    if army_of(w, content["faction"]) is not None:
        return False
    try:
        composition.require(ARMY)(ArmyCommand(content, "validate", {}))
    except (ValueError, KeyError, TypeError):
        return False
    # MINTED EMPTY: troops come in through `recruit` (its cap, its Sites, its membership) and units through
    # `form_unit`, so a record minted already holding either would bypass the recruiting rule.
    return not content["trained"] and not content["units"]


def _content_of(a: "Act", kind: str) -> Optional[dict]:
    """WHAT A DOCUMENT OF `kind` SAYS, READ OFF THE ACT THAT MINTS IT -- `None` for a kind with no
    keys (`text`), which is what every Record minted before `record_kinds` already carries.

    ONE RULE FOR EVERY KEY, AND THE RULE IS DATA (`rosters.yaml: record_kinds.content`): a key is
    read from the act's operand of the same name unless `read_from` names another (`terms` is the
    act's `subject` -- what the document is ABOUT). A source that is a `requires_operands` member
    goes through `_operand`, so a missing one is the caller defect it is everywhere else in this
    file; a source that is NOT an operand (`at`, r2 `02` §A.6's place of discharge, which the closed
    vocabulary cannot carry) is read as declared and may be absent. Nothing here names a kind's
    keys: they come from the roster the constructor refuses against, so the two cannot disagree."""
    keys = RECORD_KIND_KEYS[kind]
    if not keys:
        return None
    read_from = RECORD_CONTENT.get("read_from") or {}
    d = a.payload if isinstance(getattr(a, "payload", None), dict) else {}
    out = {}
    for key in keys:
        src = read_from.get(key, key)
        out[key] = _operand(a, src) if src in REQUIRES_OPERANDS else d.get(src)
    return out


def _addressed(content):
    """`content` with its addressee key (`record_kinds.content.addressee`) as an id LIST. The one
    owner of that shape: the mint stores it."""
    addr = RECORD_CONTENT.get("addressee")
    if not isinstance(content, dict) or content.get(addr) is None:
        return content
    v = content[addr]
    return {**content, addr: list(v) if isinstance(v, (list, tuple)) else [v]}


def _makers_hold(w: "World", actor: str, obj: str) -> Tenure:
    """THE MAKER'S `hold`: the edge a maker keeps on what they made (S13 -- possession is a `hold`
    Tenure owned by the holder, never a field on the thing held), opened `since` this tick. The one
    owner of its construction: `_mint_document`'s Record and `_eff_utter`'s Proposition both mint it
    here. The id is `H(seed, tick, actor, f"hold:{obj}")`, unsalted by the act (a maker makes one
    thing per id). ⚠ `"hold"` STAYS A STRING LITERAL IN THIS FILE: `data/verbs.py::OPENERS-DERIVE`
    walks a decorated effect into the same-file helpers it calls and reads the kind off the literal,
    so the minters reaching this call -- `create_record`, `issue`, `open_case`, `petition`, `survey`,
    `forge` (through `_mint_document`), `utter` (through `_eff_utter`) and, since B25.16, `construe` (through `_mint_utterance`) -- remain `hold`'s openers.

    ⚠ NONE OF THEM DECLARES `Tenure.since` IN ITS `writes:`. The hold opens inside the declared
    `Proposition.exists` / `Record.exists` write, and only the authority check (`refuse_unauthored`)
    sees it. CONVENTION against `04` §C.2/§C.4 and PART D's rows on matrix and step: no scan sees it.
    Declaring it would add a gated write and move the hash, so it is not done."""
    return Tenure(H(w.world_seed, w.tick, actor, f"hold:{obj}"), actor, obj, "hold", since=w.tick)


def _declared_stages(w: "World", a: "Act", labels=None) -> list:
    """THE STAGES AN ACT WINDS ON A DOCUMENT: the act's declared `stages`, else `H-80`'s default (`labels`, where given, replace the `stageN` names and
    the count with theirs: a case file's are its rite's issues, `[]` winding none).
    The one owner of that rule -- `_mint_document` winds them on a Record it mints, and `carry` on
    the petition it puts before the room (IN-45).

    `H-80`, DECLARED AND SWEPT. The act SHOULD declare these (#353 §13.1) and a computed act cannot:
    §F1's Candidate is `(verb, subject, why)` with no operand channel. Refusing instead would make
    `(Record, stages)` -- a Part D row -- unreachable from any person's decision, so the honest form
    is §G's declare-default-sweep rather than either an invention or a blocker. Each stage is
    `(due_tick, label, the act that wound the clock)`."""
    d = a.payload if isinstance(a.payload, dict) else {}
    stages = list(d.get("stages") or [])
    if not stages:
        if labels is None:
            labels = [f"stage{i + 1}" for i in range(w.fixtures.get("record_stages_default"))]
        term = w.fixtures.get("record_stage_term")
        stages = [(w.tick + (i + 1) * term, label, a.id) for i, label in enumerate(labels)]
    return stages


# v12 B24a.05 (CR-61): THE ROW A DOCKET ITEM NAMING NONE IS HEARD UNDER -- `determine`'s last `proceeds` entry (`verb_table.yaml`), whose rite is the default one; read off the
# verb table so the fall-through is spelt once.
_FALLBACK_ROW = FALLBACK_ROW                  # B28.04: `world_q.FALLBACK_ROW`, the one owner, which `petition_venue` also reads


def _determinable(row_id: str) -> bool:
    """B24.31 (NEG edit 5, C-07) -- WHETHER A DETERMINATION MAY DISPOSE OF `row_id`: its `disposes:` is a Tenure kind `determine` can open (`DISPOSABLE_KINDS`) AND its close is
    not `consent`. A `consent` row's agreement is each party's own (`close: consent`: nothing is adjudicated, `bench_basis: none`), so an edge a bench opened on it would be opened under
    the judge's act, not the act of the party it binds; its `oblige` is opened by that party's own act (the `oblige` verb, `own`-eligible, `_eff_oblige`). `open_case` asks it before it docks
    and `_eff_determine` before it opens, so a matter is never docked for a determination that declines it forever. v11 CR-35 (B21c.02): or its
    `disposes:` is `SEAT_DISPOSAL`, the `hold` a determination opens on the seat the docketed petition names (`election`, `succession`).
    v11 CR-36 (B21c.04): or `RECORD_DISPOSAL`, the `resolution` a determination mints (`parliamentary_debate`, `council_of_state`)."""
    row = ARRANGEMENTS[row_id]
    return kinds_of(row) <= DETERMINABLE_DISPOSALS and row["close"] != "consent"      # B27.02: every kind a band-mapped row may dispose; a scalar row's one, as before


def _docket_item(matter, arrangement, petition, date=None, arranger=None, rig=0.0, case=None, venue=None) -> dict:
    """ONE DOCKET ITEM AS AN ACT WRITES IT -- `World.docket`'s shape, the one owner for the two
    acts that put a matter before a room (`open_case` by remit, `carry` by right) and for MATTER's `dock_petitions` (S-R04.c3.01). `date` is the
    sitting's Date when the matter fills a slot CALENDAR formed (`_eff_open_case`, v9 SC-01
    fired-slot step), else `None`: no sitting was convened for it. `arranger` and `rig` (B24p.24,
    V2 p2 §H) are who arranged its sitting and how hard, a `rig_levels` member: the builder reads
    them (`seam/wrappers/sigma.py::arranged_by`); `carry` arranges nothing and writes `None`, `0`. `case` (B24.01, `IS-B2-SC-02`) is the
    `Record` `open_case` minted for the matter (`DOCKET_CASE`); `carry` mints none and writes `None`, the carried petition being its own file.
    Read it through `world_q.case_file_of`, never by the key. v19 COURT NAMED: `venue` is the court a case opened in play waits at (`world_q.DOCKET_VENUE`, its opener's seat rung), written only
    where there is one, so an item `carry` or MATTER writes is unchanged."""
    item = {"date": date, "matter": matter,
            DOCKET_ARRANGEMENT: arrangement, DOCKET_PETITION: petition,
            DOCKET_ARRANGER: arranger, DOCKET_RIG: rig, DOCKET_CASE: case}
    if venue is not None:
        item[DOCKET_VENUE] = venue
    return item


def _mint_document(w: "World", a: "Act", kind: str, content, rung: str,
                   forgery_quality: int = 0, earns: Optional[str] = None, stages=None) -> Change:
    """THE ONE MINT: a `Record` of `kind` saying `content`, drawn up at `rung`, and the maker's
    `hold` on it -- `create_record`, `issue` and `petition` are three readings of an act onto this
    body, which is r2 `02` §A.6's *one function, three registrations* with the kind supplied by the
    verb that knows it rather than by a table beside the effects (`OPENERS-DERIVE`'s precedent: the
    construction is the single owner of what a verb makes).

    ⚠ THE ADDRESSEE KEY IS STORED AS AN ID LIST, whatever the act carried (`record_kinds.content.
    addressee`, r2 §A.9.1), so a petition to one person and a writ to five executors spell the
    same key one way. The kind's KEY SET is not checked here: `Record.__post_init__` refuses a wrong one
    (⊕L35), before anything is written, and a refusal written twice is two rules.

    `forgery_quality` (v9 SC-02 `22b` step 25, `H-210`): `0` for every document but a forgery, whose
    quality `_eff_forge` passes -- the one writer of `Record.forgery_quality`, so the field is written
    where the Record is made and nowhere else.

    `earns` (v12 B25.05): the one kind of the row's `emits:` the mint earns, `None` for all of them (`state/gate.py::Subject`'s contract) --
    `petition` declares `petition.ignored`, which WITNESS reads later and the mint never earns.

    v12 B24a.05 (CR-61): AN ID ALREADY TAKEN IS DECLINED (`NO_CHANGE`, no subjects), never overwritten -- the one decline, where `open_case` and `determine`'s Record disposal
    each kept their own and `create_record` kept none. `stages` is the caller's list where it has one (a case file's is the rite's), else `_declared_stages`."""
    d = a.payload if isinstance(a.payload, dict) else {}
    rid = d.get("record") or f"rec:{a.id}"
    if rid in w.records:
        return NO_CHANGE
    content = _addressed(content)
    rec = Record(rid, rung, kind, subject_matter=content, stages=_declared_stages(w, a) if stages is None else stages,
                 forgery_quality=forgery_quality)
    held = _makers_hold(w, a.actor, rid)

    def perform() -> None:
        w.records[rid] = rec
        w.add_tenure(held)
    return Change((Subject.entity("records", rid, earns=earns),), perform)


def _seat_rung(w: "World", a: "Act") -> str:
    """WHERE A SEAT-BORNE DOCUMENT IS DRAWN UP: the rung of the seat the act exercises (r2 `03`
    §A.10 -- *a seat-borne act draws on the SEAT's rung, and that is `Act.via`'s job*). `Record.rung`
    is required, so the answer is decided here rather than defaulted: the seat named by `Act.via`.
    A seat with no rung (an office-cluster, `rung? = null`, S6.2) has no place to draw a document up
    in -- and a hand-built act may name no seat at all -- and only then does the mint fall back to
    `create_record`'s own reading of the act, the one existing default rather than a new one.

    ⚠ ONE OWNER (§8): `_eff_issue` AND `_eff_open_case` DRAW A DOCUMENT UP THE SAME WAY. For both, the fallback is no longer
    guaranteed unreachable from an ADMITTED act: each row's `purview` conjunct (`data/requires.py::
    Basis`) refuses a rungless seat only by its OWN ground, and since v9 IN-40 a rungless seat passes
    when a sworn holder brings ground (`state/gate.py::purview_reaches`' oblige clause). Such a seat
    reaches the mint with no rung of its own, and the fallback draws the case file up at the act's
    declared `rung` or the actor's id. It also serves the hand-built act that skips the precondition."""
    seat = w.offices.get(a.via) if a.via else None
    d = a.payload if isinstance(a.payload, dict) else {}
    return seat.rung if seat is not None and seat.rung is not None else (d.get("rung") or a.actor)


@effect_for("issue")
def _eff_issue(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """§37.1: a DISPENSATION IS A `Record` OF KIND `dispensation`, minted with the issuer's `hold`
    -- r2 `02` §A.3's schema `{terms, to, at}`: the OUGHT it carries (the act's `subject`), the
    executors it names (`to`), and where it is discharged (`at`, absent unless declared).

    ⚠ REACHABLE SINCE PLAN POSITION `19`, WHICH GAVE `issue` ITS EVALUABLE CELL -- the executor
    exists and is a person, and the issuing seat's purview reaches him (`verb_table.yaml`'s `issue`
    row). The rung is `_seat_rung` (`_eff_open_case` draws up the same way).

    ⚠ `terms` IS THE REFERENT AND `to` AN EXECUTOR: since plan position IN-10 `to` fans over the
    persons the issuer knows (the row's `terms` conjunct binds `subject`, #453 §10.1).
    `petition`'s row keeps the single-referent limit (`H-94`).

    B21.56 (`14_VERBS_BINDING_D` commit D3, edit 9; A-81): THE WRIT IS DRAWN (`contests: "a standing"`) AND MINTED AT EVERY
    BAND; the band its draw reached is written into the content as `force` (`rosters.yaml: record_kinds.dispensation`), so how
    strongly it binds travels with the document and with every claim of its content. Written HERE and nowhere else: a hand-built
    act's own `force` operand is overwritten, and an undrawn fold (`res` None) writes `None`."""
    named = {NAMES_VOTE_KEY: True} if names_town(w, a.actor, a.payload) else None      # v19 PARLIAMENT: only the holder's own paper is so marked
    return _mint_dispensation(w, a, None if res is None else res.degree, marks=named)


#: B21.56: the `dispensation` content key the issuing draw's band is written to (`rosters.yaml: record_kinds.dispensation`).
FORCE_KEY = "force"
LAUGHED_KEY = "laughed"     # v19 DUELS: why a call-out was laughed off
if FORCE_KEY not in RECORD_KIND_KEYS["dispensation"]:
    raise Forbidden(f"`rosters.yaml: record_kinds.dispensation` lacks {FORCE_KEY!r}, which `_eff_issue` writes (B21.56)")


def _mint_dispensation(w: "World", a: "Act", force, marks: dict | None = None) -> Change:
    """`issue`'s and `covenant`'s one body: a `dispensation` read off the act, its `force` the caller's.

    v12 B32.05 (COL_A edit 4): AND THE FORM THE ACT CHOSE, where it chose one (`decision/options.py::_form_fan`; the payload's `form`), written into the content
    under `FORM_KEY` (`rosters.yaml: record_kinds.optional`), so the instrument's clauses are read off it (`queries/world_q.py::instrument_of`). An act naming no
    form mints the bare decree it always minted, key for key. A form the registry does not hold, or one another verb makes, is declined (`NO_CHANGE`, the row's
    `write` refusal): a hand-built act cannot mint a covenant's form by `issue`."""
    content = {**(_content_of(a, "dispensation") or {}), FORCE_KEY: force, **(marks or {})}
    form = (a.payload or {}).get(FORM_KEY) if isinstance(a.payload, dict) else None
    if form is not None:
        if getattr(INSTRUMENTS.get(form), "made_by", None) != a.verb:
            return NO_CHANGE
        content[FORM_KEY] = form
    return _mint_document(w, a, "dispensation", content, _seat_rung(w, a))


def last_known(w: "World", issuer: str, wanted: str) -> Optional[str]:
    """WHERE `issuer` LAST KNEW `wanted` TO BE, never where they are: the town of the newest place their own ledger holds of them (an `at` claim, or `stands_at`, what a refusal for want of reach
    leaves), else their home."""
    p = w.persons.get(issuer)
    held = [(c.when, c.lap, i, c.value) for i, c in enumerate(p.ledger if p is not None else ()) if c.predicate in (AT_STEM, WHERE_REFUSED) and c.subject == wanted and w.class_of(c.value) == "Rung"]
    at = max(held, key=lambda h: h[:3])[3] if held else residence_of(w).get(wanted)
    town = settlement_at(w, at) if at is not None else None
    if town is None and (home := residence_of(w).get(wanted)) is not None:      # last heard of in no town (on a march, say): their home
        town = settlement_at(w, home)
    return town


def _officer_for(w: "World", judge: str, seat: str, wanted: str, town: Optional[str]) -> Optional[str]:
    """WHO A BENCH'S OWN WARRANT IS ADDRESSED TO: one the judge's seat commands who can make the arrest there, at liberty and holding a seat that may arrest and whose purview reaches that town; never
    the judge, the wanted person or the sovereign. One already in the town is preferred, then the nearest by road. `None`: nobody, and the warrant names nobody."""
    def can(x):
        return any(t.kind == "hold" and t.live and t.object in w.offices and WARRANT_ACT in t.granted_acts and (town is None or purview_reaches(w, w.offices[t.object], town))
                   for t in w.persons[x].tenures)
    seated = realm_head_seat(w)
    sovereign = None if seated is None else hold_force(w, seated)
    barred = {judge, wanted, None if sovereign is None else sovereign.subject}
    able = [x for x in w.persons if x not in barred and can(x) and not held_in_place(w, x) and commands(w, judge, seat, x)]

    def how_far(x):
        here = ground_of(w, x)
        days = road_days(w, here, town) if here is not None and town is not None else None
        return (settlement_at(w, here) != town, days is None, days or 0, x)
    return min(able, key=how_far, default=None)


@effect_for("warrant")
def _eff_warrant(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """S-R04.c3.02 (B27.32; H-945, H-951 (a)) -- A WARRANT IS A WRIT WHOSE `terms` IS THE ACCUSED: `issue`'s body exactly (`_mint_dispensation`), drawn at the same standing, the man the act names in `subject`
    (a `Docketed` referent) the writ's `terms` and `to` the executor. What makes it a warrant rather than a writ is the mark it is minted with (`rosters.yaml: warrant_sourced.mark`, read by `data/rosters.py::is_warrant`), not what its `terms` names; the row
    is `issue`'s with the class H-945 names and kinds of its own."""
    return _mint_dispensation(w, a, None if res is None else res.degree, marks={WARRANT_MARK["dispensation"]: True, "at": last_known(w, a.actor, _operand(a, "subject"))})


@effect_for("covenant")
def _eff_covenant(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """v9 IN-12 step 7 (#453 §9.2, the `covenant` row; K-54): A COVENANT'S INSTRUMENT IS A `Record` OF
    KIND `dispensation` -- `issue`'s body exactly: `terms` the Proposition the act names (`subject`),
    `to` the counterparty, drawn up at the exercised seat's rung, minted with the maker's `hold`. No
    new kind (K-11): what makes it a covenant rather than a writ is what its `terms` names, and what
    the row asks (a Proposition, a counterparty across purview), not the document.

    THE MINT HOLDS ONLY THE MAKER (`_mint_document`). WHERE HE DREW IT IN A MEETING WITH THE COUNTERPARTY, his own `give` of the paper is the next act he packs
    (`decision/choose.py::pack_scenes`; v19 AGREEMENTS, D5, `ED-SC-0102`), a hand-over of a maker's own terms being undrawn; holding it binds nobody, only his own word does. He learns the terms
    when he holds the Record (#453 K-54) or, for a form not `in_person`, when its text reaches him (BONDS/4; v19 DELIVERED).
    His
    acceptance is his own `commit` to the Proposition, formed from the held dispensation
    (`rosters.yaml: terms_sourced`, `decision/options.py::opening_set`). The instrument is in force
    when both holders are committed: `queries/world_q.py::covenant_in_force` reads it; its consumers (tribute through `_renewals`, allied sides through
    `mustered`) are named and not yet wired (#453 §10.4 step 7).

    BONDS/2 (v17): THE MAKER IS BOUND BY WHAT HE DRAFTS. His own `commit` to the terms opens in the same write (`_commit_edge`, as `_eff_conspire` does for a plotter's plot),
    unless he already holds a live one, the terms are a war, or they are a faction's creed."""
    terms = _operand(a, "subject")
    form, on_a_war, creed = a.payload.get(FORM_KEY) if isinstance(a.payload, dict) else None, w.propositions[terms].mood == WAR_MOOD, is_faction_proposition(terms, w.propositions[terms])
    # BONDS/4: a peace is drawn up on a war and on nothing else. An accord on neither a war nor a creed: to give one's word to it would be to join the war against him, or his faction, and not to accept him.
    if form in PEACE_FORMS and on_a_war:      # v19 WAR AND PEACE: a peace is made between the two sides' heads and nobody else
        war, to = w.propositions[terms], next(iter(addressees_of(_addressed(_content_of(a, "dispensation")))), None)
        if not any(world_q.speaks_for(w, a.actor, x) and world_q.speaks_for(w, to, y) for x, y in ((war.subject, war.value), (war.value, war.subject))):
            return NO_CHANGE
    if (form in PEACE_FORMS and not on_a_war) or (form == ACCORD_FORM and (on_a_war or creed)):
        return NO_CHANGE
    made = _mint_dispensation(w, a, None)
    # His word opens only where it is a word of his own to give: not a war (`at_war` reads a live commit as waging it, so offering terms on a war would join him to it), and not a
    # faction's creed, rostered or founded in play (`is_faction_proposition` -- a drafted paper enrols nobody; a member already holds his `commit`).
    if made is NO_CHANGE or _holds_commit(w, a.actor, terms) or on_a_war or creed:
        return made
    own = _commit_edge(w, a.actor, terms, a.id)

    def perform() -> None:
        made.apply()
        w.add_tenure(own)
    return Change((*made.subjects, Subject.edge(own)), perform)


@effect_for("conceal")
def _eff_conceal(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """v9 IN-12 step 10 (#453 §9.3; K-19): A COVER IS A `Record` OF KIND `cover` WHOSE `terms` KEY NAMES THE
    ACTOR -- written HERE, whatever the act's `subject` (a computed act's `subject` is its question's
    referent, which a cover is not about), so `_content_of`'s `read_from` (`terms` <- `subject`) is not
    asked. The Record's own id is the alias. Minted through `_mint_document`, the one mint: the maker's
    `hold` opens with it and the stages it winds are the mint's (`_declared_stages`), which MATTER
    matures. Drawn up where `create_record` draws a document an act names no seat for (the act's
    declared `rung`, else the actor's id); `place_of` reads a held Record at its holder's place either way.

    B11.64 (CP-T06-07): THE COVER'S SECOND KEY, `COVER_AS`, IS THE NAME IT BORROWS: the act's payload source `content.read_from`
    declares for it (a non-operand, read as declared; `None` for a plain cover), written whole like `terms`. Where it names a
    person, `cover_at_logging` anchors his covered acts on THAT PERSON. Its `forgery_quality` is the one `forge_quality_at` gives the
    act's band, the field `sigma.py::contest_input` reads as the obstacle of an examination of the cover (no second quality field).

    What the cover DOES is not here: `state/attribution.py::anchor_of` reads it (`live_cover`)."""
    d = a.payload if isinstance(a.payload, dict) else {}
    # B07.02 (18-A edit 5): a DRAWN cover carries its band's `forge_quality` (the examining draw reads it as obstacle), and a band
    # with no row (Failure) makes no cover. B11.64 (U-9): the value is `_mint_sheet`'s for a forgery, so an act with no band
    # reads the `Success` row as a forged sheet does (it wrote `0` before): one quality for one field, whichever document carries it.
    quality = forge_quality_at(None if res is None else res.degree)
    if quality is None:
        return NO_CHANGE
    content = {COVER_KEY: a.actor, COVER_AS: d.get(RECORD_CONTENT["read_from"][COVER_AS])}
    return _mint_document(w, a, COVER_KIND, content, d.get("rung") or a.actor, forgery_quality=quality)


def _laughed_off(w: "World", a: "Act", who: str) -> "str | None":
    """v19 DUELS: WHY A CALL-OUT IS LAUGHED OFF, or `None` where nothing lets the room laugh. `room`: those present receive the challenged better than the challenger
    (`world_q.reception`). `rank`: the challenged stands above the challenger's seat, which shields them from a small wrong only -- over a serious one the room must side with them too.
    [ASSUMPTION; Jordan to correct]"""
    seen = _witnesses_of(w, a.actor, who)
    if reception(w, who, seen, a.actor) > reception(w, a.actor, seen, who):
        return "room"
    p = w.persons.get(a.actor)
    above = _rank_gap_of(w, None, who) > _rank_gap_of(w, None, a.actor)     # each man's highest seat (`via=None` reads that rank whole); a call-out names no seat of the challenger's
    if p is not None and above and not serious_wrong(p, who, w.fixtures, w.tick):
        return "rank"
    return None


@effect_for("challenge")
def _eff_challenge(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """v10 PC-10b (RS-25; H-240 route (1)): A CHALLENGE IS A `Record` OF KIND `challenge`, minted with the
    challenger's `hold` through `_mint_document`, the one mint. Its keys (`rosters.yaml: record_kinds`):
    `terms` -- whom it challenges, the act's `subject` (`content.read_from`); `to` -- the same person as its
    ADDRESSEE, so `world_q.writs_held` stamps it on his question once he holds it (a `give`, H-229); `stakes`
    -- the term the duel is fought under, the act's own `stakes` when it carries one, else `None` (a computed
    challenge carries no payload, and the duel is then fought under `duel_terms`' `accept` line, `blood`, v11 CR-87;
    `PersonalCombatInput.terms`' own `'death'` is the term of a verb the roster does not name); `challenger` -- the actor, written here whatever the payload (`conceal`'s
    precedent for a key no operand fills). `accept` binds to it (`names:to`, `names:actor`).

    ⚠ A `stakes` OUTSIDE `challenge_terms` IS REFUSED BEFORE ANYTHING IS WRITTEN, naming the roster -- a hand-built
    act's caller defect, as `duel_terms_of` refuses a roster term the engine does not name. `challenge_terms` is
    held equal to the engine's `DUEL_TERMS` by a test, never imported here.

    v19 ROLLS: THE CALL-OUT IS NOT DRAWN. Where `_laughed_off` names a reason it is written `force: Failure` (`FORCE_KEY`, the writ's key) and the mint earns
    `challenge.failed`; otherwise `force` is `None` and it earns `challenge.issued`. A computed challenge carries its `stakes` (`rosters.yaml: choice_sourced`).
    `challenge.declined` is read at WITNESS when a stage of the Record ripens (`queries/world_q.py::challenge_declined_by`), off the clock the mint winds
    (`_declared_stages`) and the answer stage its service winds (`_eff_give`, `world_q.ANSWER_STAGE`), as `petition.ignored` is.

    WAR/1: SPOKEN FACE TO FACE IT STANDS EVEN WHERE IT IS LAUGHED OFF. The row's cell asks the challenged be where the challenger is: the Record is minted all the
    same, and refusing it costs nothing (`challenge_declined_by`). Hearing it serves it (`served_at`); the ripening that reads it declined is one of the mint's own
    default stages (`record_stages_default` x `record_stage_term` covers every swept `challenge_answer_ticks`). A SECOND CHALLENGE OF THE SAME PERSON BY THE
    SAME CHALLENGER IS DECLINED while the first is open (`challenge_stands`).

    B28.38 (v14 D-23; c_feud BS-8): THE RECORD NAMES ITS GROUNDS -- `grounds` (`GROUNDS_KEY`), the challenger's deed-claim ids his dispute with the
    challenged rests on (`person_q.dispute_grounds`, one per distinct deed, at the World's fixtures as the `dispute` conjunct reads them), so wrong
    -> challenge -> accept is read off the Record; `[]` where no wrong stands (a challenge the conjunct was answered for by hand)."""
    d = a.payload if isinstance(a.payload, dict) else {}
    stakes = d.get(STAKES_KEY)
    if stakes is not None and stakes not in CHALLENGE_TERMS:
        raise Forbidden(
            f"a `challenge` by {a.actor!r} names stakes {stakes!r}, not one of `challenge_terms` "
            f"{tuple(CHALLENGE_TERMS)}", "rosters.yaml -- challenge_terms",
            needs="a term `rosters.yaml: challenge_terms` names, or no `stakes` (the duel is then fought under `duel_terms`' `accept` line)",
            law="PC-10b -- a challenge names a term of the engine's closed set, read from one roster")
    # `terms` through the mint's own `read_from` (the act's `subject`), never spelt; the addressee is the same
    # person; the two keys no operand fills, the effect's.
    read_from = RECORD_CONTENT.get("read_from") or {}
    content = {key: _operand(a, src) for key, src in read_from.items()
               if key in RECORD_KIND_KEYS[CHALLENGE_KIND]}
    content.update({RECORD_CONTENT.get("addressee"): _operand(a, "subject"),
                    STAKES_KEY: stakes, CHALLENGER_KEY: a.actor, FORCE_KEY: None})
    who = _operand(a, "subject")
    if challenge_stands(w, a.actor, who):
        return NO_CHANGE
    p, fx = w.persons.get(a.actor), w.fixtures
    content[GROUNDS_KEY] = [] if p is None else list(dispute_grounds(
        p, _operand(a, "subject"), fx.get("scar_weight_shift"), fx.get("sworn_bond"), fx.get("scar_hold"),
        fx.get("scar_primary_mass"), fx.get("kin_bond"), grievance_fade(fx, w.tick), own=True))     # B51.08: faded, as the `dispute` stem that admits it reads it
    content[LAUGHED_KEY] = _laughed_off(w, a, who)      # v19 ROLLS: no die -- a call-out the room or the rank shields them from is laughed off
    if content[LAUGHED_KEY]:
        content[FORCE_KEY] = DEGREE_LABEL[Degree.FAILURE]
    landed, failed = VERB_TABLE["challenge"].emits[:2]
    earns = failed if content[LAUGHED_KEY] else landed
    return _mint_document(w, a, CHALLENGE_KIND, content, d.get("rung") or a.actor, earns=earns)


@effect_for("marshal")
def _eff_marshal(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """v11 CP-T04-02 (B10-12): A STANDING ORDER IS A `Record` OF KIND `standing_order`, minted with the
    marshal's `hold` through `_mint_document`, the one mint. Its keys (`rosters.yaml: record_kinds`): `at` -- the
    settlement it is read about, the act's `subject` (the place marched on: `field_input` reads each side's order about it,
    v17 ARMY/3); `retreat_at` -- an `order_retreat_at` member, the share of its strength at which each subunit of the line
    falls back (`massbattle.resolve_field`, CP-T04-03). B22.32 (H-361): THE ORDER CARRIES NO `role` -- a unit's role is its army's (`order_unit`). ⚠ `retreat_at` COMES FROM THE PAYLOAD,
    NOT FROM AN OPERAND (`challenge`'s `stakes` shape): a computed `marshal` carries it because `decision/options.py::operand_bags` ranges it over its closed set
    (`rosters.yaml: choice_sourced`).

    ⚠ A VALUE OUTSIDE ITS CLOSED SET, OR ABSENT, IS REFUSED BEFORE ANYTHING IS WRITTEN, naming the roster -- a hand-built
    act's caller defect, as `_eff_challenge` refuses `stakes`. The Record is written once and never changed: a newer
    order is a second Record, and `field_input` reads the newest per side; this effect deletes and closes nothing."""
    d = a.payload if isinstance(a.payload, dict) else {}
    if d.get(ORDER_RETREAT_KEY) not in ORDER_RETREAT_AT:
        raise Forbidden(
            f"a `marshal` by {a.actor!r} names {ORDER_RETREAT_KEY} {d.get(ORDER_RETREAT_KEY)!r}, not one of {tuple(ORDER_RETREAT_AT)}",
            "rosters.yaml -- order_retreat_at",
            needs=f"a {ORDER_RETREAT_KEY} the mass-battle module names (`engine/engine_params/battle_orders.json`)",
            law="CP-T04-02 -- a standing order names a retreat point from the module's closed set")
    content = {ORDER_AT_KEY: _operand(a, "subject"), ORDER_RETREAT_KEY: d[ORDER_RETREAT_KEY]}
    return _mint_document(w, a, ORDER_KIND, content, _seat_rung(w, a))


#: v19 COURT NAMED: the row a computed case names, by the authority of the seat that opens it. [ASSUMPTION; medium; Jordan to correct; what the court then does is the charge's (`arrangements.sentenced`)]
_COURT_BY_AUTHORITY = {"polity": "legal_trial", "church": "inquisition_hearing"}
_COURT_OF_THE_HEAD = {"church": "excommunication_deliberation"}      # from the authority's head seat (the Confessor)


def _court_for(w: "World", a: "Act", matter: str, offence: Optional[str] = None) -> tuple:
    """`(row, venue, why_not)` for a case `a` opens on the person `matter`: the row by the opening seat's authority, the court the seat's rung. `why_not` is the sentence a player reads where that court may
    not judge the accused (`gate.may_determine`) or has fewer judges able to sit than the row's `quorum` -- then `row` and `venue` are `None`. All `None` for a seat with no authority or rung.
    v19 SENTENCE: or where the offence list gives a court of that authority no sentence for `offence` (CN's "none")."""
    seat = w.offices.get(a.via) if a.via else None
    authority = AUTHORITY_BY_FACTION.get(seat.faction) if seat is not None else None
    row = _COURT_OF_THE_HEAD.get(authority) if HEAD_SEAT.get(getattr(seat, "faction", None)) == a.via else None
    row = row or _COURT_BY_AUTHORITY.get(authority)
    if row is None or seat.rung is None:
        return None, None, None
    if offence in untried(authority):
        return None, None, f"The {authority} has no sentence for this."
    at = ground_of(w, matter)
    if not may_determine(w, a.actor, a.via, matter, row, at=at) or not lawful(w, ARRANGEMENTS[row]):
        return None, None, f"No {authority} court may judge this accused where they stand."
    able = {p for p in judging_set(w, seat.rung, matter) if p != matter and any(may_determine(w, p, t.object, matter, row, at=at) for t in w.persons[p].tenures if t.kind == "hold" and t.live and t.object in w.offices)}
    if len(able) < (ARRANGEMENTS[row].get("quorum") or 1):
        return None, None, f"The {authority} court has too few judges to sit on this."
    return row, seat.rung, None


@effect_for("open_case")
def _eff_open_case(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """PLAN POSITION `19` -- A CASE IS OPENED: the matter goes on the docket, and a case file is
    drawn up at the opening seat's rung. The plan's `19`: *"`open_case` gains `writes:
    DocketItem.matter` and the world reader a `docket` branch: a proceeding with zero authored acts
    needs somebody to have put the matter before the room, and no step did that."* CALENDAR forms
    docket SLOTS (`matter: None`, `loop/calendar.py`); this is the act that puts a matter before a bench (filling a slot where one exists, below), and `determine`'s docket conjunct is the act that needs it.

    WHAT IT WRITES, IN ONE `apply`:
      * THE CASE FILE -- `_mint_document`, the one mint (`create_record`/`issue`/`petition`'s), so
        the row's `Record.exists`/`Record.stages` are written exactly as `create_record` writes them:
        the act's declared stages, else the RITE'S (`_declared_stages`, the rite's issues as its labels; v12 B24a.05, CR-61: the `H-80` labels are gone from this kind). Kind `case`, its content `{terms: <the matter>, charge: <the opener's `said`, as a dict>, arrangement:
        <the row the act named, else the opener's court's (`_court_for`), else None>}` (v12 B25.09, S2C §1; `rosters.yaml: record_kinds.case`). Opening is a remit act and is not drawn: whether the case is won is `determine`'s draw.
      * THE DOCKET ITEM -- `{"date": ..., "matter": <subject>, DOCKET_ARRANGEMENT: ...,
        DOCKET_PETITION: ...}`, `World.docket`'s own shape. v9 SC-01 FIRED-SLOT STEP (#453 pass-1
        step 4): WHERE A SITTING WHOSE VENUE HOLDS THE MATTER HAS AN EMPTY SLOT (`world_q.slot_for`:
        a Date that fired with a holder -- `_eff_convene` now gives it the convener's seat -- and
        CALENDAR formed `{"date": <id>, "matter": None}` for it), THE NEAREST SUCH SLOT IS FILLED in
        place, keeping its `date`; only where none exists is a dateless item appended, as before.
        [ASSUMPTION; medium; Jordan to correct -- Jordan names another key] THE VENUE IS THE MATCH
        KEY, walked up from the matter's place (`slot_for`'s docstring has the reading and its
        REVERT: append the dateless item always, the pre-step shape, and every slot stays empty).
        v19 COURT NAMED: a case on a person that names no row is heard by the opener's court, at
        the opening seat's rung, and fills only that court's slot (`_court_for`).

    G4 -- WHAT IT NAMES: THE CASE FILE, whole, as `create_record` names its Record; it always moves
    (a new id). ⚠ THE DOCKET APPEND IS NOT A NAMED SUBJECT AND CANNOT BE ONE: `Subject`'s three shapes
    are an entity in a `_STATE_COLLECTIONS` member, an edge, and a staged cell, and `docket` is a
    SEQUENCE (`World._STATE_SEQUENCES`), which the gate has no `get()` for. So the append rides on
    the Record's receipt, the way `create_record`'s maker's `hold` does -- and, like that hold, a
    refused write would NOT put it back (the gate restores Tenures only). Two declines therefore come
    FIRST, before anything is built: a matter whose docket item names a case file that is still there (`case_file_held`, the one owner --
    it is before the room already, and a second item would let it be determined twice; an item whose file is gone is cleared and the matter restarts), and an id
    already taken (`_mint_document`'s decline, the only way the mint could be a no-op).

    Where it is drawn up: `_seat_rung`, as `issue`. `via.scope`'s ground (`Office.scope_rung`, B24a.04: `sits_over`)
    holding the matter is the row's precondition (`Basis`, `scope`), asked before this runs.

    B24.01 (`IS-B2-SC-02`): THE ITEM ALSO NAMES THE CASE FILE IT WAS OPENED WITH (`DOCKET_CASE`, the minted Record's id), a filled slot and an
    appended item alike. Declared MOVER, SC-03a's precedent below: every world in which `open_case` executes gains the key.

    ⚠ v9 SC-03a (#453 §10.4 step 2b, K-55): THE ITEM NAMES THE ARRANGEMENT ROW THE MATTER IS HEARD
    UNDER AND THE PETITION IT ROSE FROM, read off the act under the item's own key names
    (`world_q.DOCKET_ARRANGEMENT`/`DOCKET_PETITION`, `TERM_KEY`'s shape: payload keys no typed cell
    binds). Two readers answer `_eff_determine`'s old objection to a key *"nobody else reads"*: the
    determination reads the row's `disposes:`, and `interrogate`/the contested bench will read the
    petition's charge (#453 step 5). A COMPUTED `open_case` carries neither (no operand channel names
    them, `H-80`/§F1), so it names no petition. TWO MORE DECLINES, before
    anything is built, so a docket never names what does not exist: an arrangement no
    `arrangements.yaml` row carries, and a petition that is not a Record of kind `petition`.
    v19 COURT NAMED: where the act names no arrangement and the matter is a person, the row follows the authority of the seat that opens it (`_court_for`).

    v12 B24a.05 (CR-61): A RESTART IS A NEW CASE. A matter whose docket item names a case file that is gone (burned: `case_file_held`) is not before the room -- the opening is
    admitted, the dead item's matter is cleared as a determination clears one, and a new file is minted and named."""
    matter = _operand(a, "subject")
    d = a.payload if isinstance(a.payload, dict) else {}
    if new_items_malformed(a):        # B27.01 (PRES §4.5 (b)): `new_items` that is no list of ids is refused before anything is built, as the payload keys below are
        return NO_CHANGE
    arrangement, petition = d.get(DOCKET_ARRANGEMENT), d.get(DOCKET_PETITION)
    rig = d.get(RIG_KEY, 0)
    # A NAMED arrangement must be a row id (`str` first: a list or dict payload is unhashable and
    # `in ARRANGEMENTS` would raise) whose `disposes:` is a kind `determine` can open
    # (`DETERMINABLE_DISPOSALS`) and that is not a `consent` row (`_determinable`) -- else the matter would dock and `determine` decline it forever, and
    # `docketed` would block any second `open_case` (a wedge). `None` -- every computed case -- is
    # the realm's path, unchanged.
    if arrangement is not None and not (
            isinstance(arrangement, str) and arrangement in ARRANGEMENTS and _determinable(arrangement)):
        return NO_CHANGE
    if petition is not None and not (
            isinstance(petition, str) and getattr(w.records.get(petition), "kind", None) == "petition"):
        return NO_CHANGE
    # v11 CR-35/CR-36: A ROW THAT FILLS A SEAT OR MINTS A RESOLUTION ABOUT ONE docks only a petition whose `terms` name an Office -- else
    # `_eff_determine` (through `petitioned_seat`) declines the matter forever, the wedge `_determinable`'s docstring promises never to dock.
    if arrangement is not None and ARRANGEMENTS[arrangement]["disposes"] in PETITIONED_DISPOSALS and petition_seat(w, petition) is None:
        return NO_CHANGE
    # B24p.24: THE OPENER'S ARRANGEMENT -- he arranges the sitting of the case he opens, `rig` a `rig_levels` member (a level outside it, or one that
    # is no number, is declined like a bad arrangement: the item would carry a rig no builder can read).
    if isinstance(rig, bool) or not isinstance(rig, (int, float)) or rig not in RIG_LEVELS:
        return NO_CHANGE
    items = docketed(w, matter)
    if any(case_file_held(w, i) for i in items):
        return NO_CHANGE
    # v12 B25.09 (S2C §1): THE FILE CARRIES THE CHARGE -- the opener's own claim about the party, the `Said` the row's named `charge` conjunct copied out of his ledger at CHOOSE (v17 CRT-1: or, where that is a wrong no row lists, the listed one he holds, below)
    # (`d["said"]`, as a dict; `None` for a hand-built act that carried none), beside the matter and the arrangement the act named (`None` for a computed case).
    said = d.get("said")
    # v17 CRT-1: THE CHARGE NAMES AN OFFENCE. Where what he would say is a wrong no row lists, the charge is the listed wrong he holds against the accused; where he holds none, the case is refused (`case.refused`).
    ledger = w.persons[a.actor].ledger
    admitted, offence = charge_offence(ledger, matter, said)
    if not admitted or offence is not None:
        # v19 SENTENCE: formation picks the gravest wrong held (CRT-039, `decision/options.py`); here a charge is replaced only where it is refused, excused (a wound of an accepted challenge, CRT-017,
        # `excused_harms`) or one this court has no sentence for, by the gravest listed wrong left.
        excused = excused_harms(w, matter)
        if offence is not None and (said.predicate, said.subject) in excused:
            admitted = False
        authority = AUTHORITY_BY_FACTION.get(getattr(w.offices.get(a.via), "faction", None))
        no_sentence = untried(authority)
        if not admitted or offence in no_sentence:
            wrong = listed_wrong(ledger, matter, excused, no_sentence)
            if wrong is not None:
                said, offence = wrong
            elif not admitted:
                return NO_CHANGE
    # S-R04.c3.04: the file records its accuser, the opener. B27.33: and rests on what he can cite -- his held claims about the accused, entered as `filed` stages by the one filer (`_filed_stages`).
    content = {"terms": matter, "charge": said._asdict() if isinstance(said, Said) else None, "arrangement": arrangement, "accuser": a.actor, "offence": offence}
    # v19 COURT NAMED (`ED-SC-0100`): A CASE NAMES ITS COURT. Where the act named no row and the accused is a person, the row follows the authority of the seat that opens it and the court is that
    # seat's rung; a court that may not judge the accused, or has too few judges to sit, is not named: the file says so in words and the matter is not left waiting.
    venue, unheard = None, None
    if arrangement is None and matter in w.persons:
        arrangement, venue, unheard = _court_for(w, a, matter, offence)
    if venue is not None or unheard is not None:
        content.update({"arrangement": arrangement, **({"unheard": unheard} if unheard else {})})
    if unheard is not None and any(r.kind == CASE_KIND and isinstance(r.subject_matter, dict) and (r.subject_matter.get("accuser"), r.subject_matter.get("terms"), r.subject_matter.get("unheard")) == (a.actor, matter, unheard)
                                   for r in w.records.values()):
        return NO_CHANGE      # he has been told this already, and nothing about the court has changed
    filed, cited = _opener_cites(w, a, matter)
    made = _mint_document(w, a, CASE_KIND, content, _seat_rung(w, a),
                          stages=[*_declared_stages(w, a, RITES[ARRANGEMENTS[arrangement or _FALLBACK_ROW]["rite"]]["issues"]), *filed], earns=_CASE_OPENED)
    if not made.subjects:             # the id is taken (`_mint_document`'s decline)
        return NO_CHANGE
    case = made.subjects[0].id        # the minted Record's id: the item names the file it was opened with (B24.01, `IS-B2-SC-02`)
    citation = None if unheard is not None else _citation(w, a, matter, case)     # v16 R04.c3 B28.33: the party's summons, beside the file

    def perform() -> None:
        made.apply()
        for dead in items:            # a restart: the matter's items whose file is gone leave the docket, as a determination takes a matter off it
            dead["matter"] = None
        if citation is None:          # no court to sit: the file alone, with its reason, and nothing on the docket
            return
        citation.apply()
        # read at the write, so two cases never share one slot; a case with a court takes a slot of that court's sittings alone (a petition to the King is not heard by a duke)
        slot = carried_slot(w, matter, venue) if venue is not None else slot_for(w, matter)
        arranger, level = a.actor, float(rig)
        if slot is not None:              # the sitting's slot, filled where it stands (`date` kept)
            # an opener who rigged nothing leaves the forum to the one who convened the sitting, where he rigged it (`_eff_convene`)
            convened = w.dates.get(slot.get("date")) or {}
            if level == 0 and convened.get(RIG_KEY):
                arranger, level = convened.get(DOCKET_ARRANGER), float(convened[RIG_KEY])
            slot.pop(DOCKET_VENUE, None)      # a reused slot keeps no earlier case's court
            slot.update(_docket_item(matter, arrangement, petition, slot.get("date"), arranger, level, case, venue))
        else:
            w.docket.append(_docket_item(matter, arrangement, petition, None, arranger, level, case, venue))
    return Change(made.subjects if citation is None else made.subjects + citation.subjects, perform, causes=cited)      # B27.34: the Events the filed claims were occasioned by


#: v16 R04.c3 B28.33: the one kind an opening earns, for the case file and the citation alike -- the row's first `emits:` (`case.opened`), read off the table; its other kind
#: (`citation.lapsed`) is WITNESS's reading, never the mint's (`_eff_challenge`'s shape).
_CASE_OPENED = VERB_TABLE["open_case"].emits[0]
#: the id the citation is minted under: the act's, beside the file's `rec:<act>` (`_mint_document`'s default), so one opening mints two Records without a collision.
CITATION_PREFIX = "cite:"


def _citation(w: "World", a: "Act", matter, case: str) -> Change:
    """v16 R04.c3 B28.33 (CR-61's citation clause): THE PARTY IS CITED -- a `dispensation` addressed to the matter's person, its `terms` the case file just minted (`world_q.is_citation`
    reads it so), its `at` the rung the file is drawn up at (where he is summoned to appear: `comply` on it takes him there, `_eff_comply`, and owes the opening seat the obedience),
    `force` `None` (opening is not drawn), minted through the one mint into the OPENER's hand with the H-80 stages of a computed act (`_declared_stages`). The writ-to-addressee mint stays
    refused: the party holds its text at the mint (`rosters.yaml: read_to_addressee`, ED-FA-0059) but not the paper, which the opener serves by `give`, winding its answer window (`_eff_give`); unanswered past it, WITNESS deposits `citation.lapsed`.
    `NO_CHANGE` where the matter is no person of the world (no party to cite). [ASSUMPTION; medium; Jordan to correct -- basis: CR-61, "the citation is a `dispensation` addressed to the
    party and served by ... `give`"; `at` read as the file's rung; revert: no citation, and `open_case` mints the file alone.]"""
    if matter not in w.persons:
        return NO_CHANGE
    d = a.payload if isinstance(a.payload, dict) else {}
    rung = _seat_rung(w, a)                   # the file's own rung (`_eff_open_case` draws it up there; it is not yet written when this is built)
    content = {"terms": case, RECORD_CONTENT.get("addressee"): [matter], "at": rung, FORCE_KEY: None}
    summons = replace(a, payload={**d, "record": f"{CITATION_PREFIX}{a.id}"})
    return _mint_document(w, summons, "dispensation", content, rung, earns=_CASE_OPENED)


def _opener_cites(w: "World", a: "Act", matter: str) -> tuple:
    """B27.33 -- WHAT THE OPENER OF A CASE CAN CITE ON ITS ACCUSED: `(stages, causes)`. Each claim `person_q.held_cites` gives from his OWN ledger about `matter` is offered, in ledger order, to `world_q.filings`
    (the one admission: kind, contradiction) as a `cites` of a would-be speech by him on `matter`, and kept where it is admitted together with those kept before it; the kept items are entered as the
    `filed` stages `_eff_speak` writes (`_filed_stages`, full share: opening is not drawn). `causes` are the Events that occasioned the kept claims (`world_q.occasioned_by`, B27.34), each once.
    `([], ())` where he holds no cite, so the file is as it was."""
    p = w.persons.get(a.actor)
    if p is None:
        return [], ()
    d = a.payload if isinstance(a.payload, dict) else {}
    kept: list = []
    for c in held_cites(p.ledger, matter):
        if filings(w, replace(a, payload={**d, "subject": matter, CITES_KEY: [*kept, c.id]})).refused is None:
            kept.append(c.id)
    if not kept:
        return [], ()
    f = filings(w, replace(a, payload={**d, "subject": matter, CITES_KEY: kept}))
    why = (e for cid in kept for e in occasioned_by(w, Question(f"q:cite:{cid}", "claim_landed", (), cid)))
    return _filed_stages(w, a, f, None), tuple(dict.fromkeys(why))


def _filed_stages(w: "World", a: "Act", f, band) -> list:
    """THE `filed` STAGES OF ONE FILER'S ITEMS AT `band`: `(tick, "filed", side, rung, ref, weight x the band's share, origin, act)`, the ninth cell `True` at the top band (first heard); none
    where the band's share is nothing: a turned speech files nothing and throws nothing out (v19 COURT). The one shape `_eff_speak` and `_opener_cites` write, so a cited claim is entered the same
    way by a speech and by the opening of a case."""
    share = task_share(band)
    top = max(DEGREE_STEP, key=DEGREE_STEP.get)
    new = []
    for it in f.items if share else ():
        st = (w.tick, FILED_STAGE, f.side, it.rung, it.ref, it.weight * float(share), it.origin, a.id)
        new.append(st + (True,) if band == top else st)
    return new


def _dock(w: "World", matter, row, petition, slot_of) -> None:
    """PUT A PETITION'S MATTER ON THE DOCKET: in the open slot `slot_of()` names, whose sitting's arranger keeps its forum (as `open_case`'s filling does), or dateless where there is none. `carry`'s write and MATTER's
    `dock_petitions`'."""
    slot = slot_of()
    if slot is None:
        w.docket.append(_docket_item(matter, row, petition))
        return
    convened = w.dates.get(slot.get("date")) or {}
    rigged = convened.get(RIG_KEY)
    slot.pop(DOCKET_VENUE, None)
    slot.update(_docket_item(matter, row, petition, slot.get("date"), convened.get(DOCKET_ARRANGER) if rigged else None, float(rigged or 0)))


@effect_for("carry")
def _eff_carry(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """v9 IN-45 -- A HELD PETITION IS PUT BEFORE THE ROOM: the one route by which someone without a
    seat dockets a matter (`open_case` dockets by remit). Built on `_eff_open_case`'s body, on the
    gate's EXISTING `entity` shape -- no fourth `Subject` shape, so `state/gate.py` is untouched.

    WHAT IT WRITES, IN ONE `apply`:
      * THE PETITION'S STAGES (`Record.stages`) -- re-wound by THIS act (`_declared_stages`: the
        act's declared stages, else `H-80`'s default from this tick). The petition is its own case
        file: where `open_case` mints a case file and winds its clock, a carried petition already is
        the document, so the carriage winds the clock on it, and MATTER's maturation of those stages
        cites the carriage (`loop/matter.py`'s `prior` is the last Event whose changes name the
        petition, which is this act's). THE CLOCK IS REPLACED, not appended: an appended list could
        repeat a `(due, label)` the filing wound on the same tick; the stages that are no clock (a
        sitting's `filed`, `entered`, `struck`, `answered`, `adjourned`) are KEPT, after
        the new clock. [ASSUMPTION; medium; Jordan to correct; revert: append the carriage's stages
        to the filing's.]
      * THE DOCKET ITEM -- `_docket_item(<terms>, <row>, <petition>, <date>)`: the matter is the petition's
        `terms`, what it is ABOUT (`rosters.yaml: record_kinds.content`: `terms` is the filing act's
        `subject`), and the item names the petition it rose from (v9 SC-03a, K-55). Precedent:
        `open_case` dockets its subject, the party `determine` binds through `docketed`, and an
        accusation petition's `terms` names the accused.
        [ASSUMPTION; medium; Jordan to correct; revert: the matter is the petition's own id.]
      * B28.04 (S1-D §1; A-81): A DRAWN CARRIAGE TO A NAMED ROOM. `world_q.petition_venue` names the room before the draw
        (the venue and the arrangement row the item then NAMES; none declines, `carry.refused`). The band is the draw's (`graded_tasks`,
        `task_share`): at a winning band the item is dated to the room's next sitting (`carried_slot`: a whole share the first open
        slot, a part of one the second; no slot, or a matter no person, leaves it dateless); at a lost draw -- the one band whose share is
        nothing, which `rosters.yaml: petition_carried` lets reach this effect -- ONLY the petition's `declined` stage is written
        (`queries/inputs.py::DECLINED_STAGE`), nothing is docketed and the petition stays its holder's.

    G4 -- WHAT IT NAMES: THE PETITION, whole (`Subject.entity("records", ...)`, `create_record`'s
    shape). The receipt names the petition id, and the docket item this write appends names that
    same id under `DOCKET_PETITION`, so the receipt names the record the append is keyed by. The
    append itself rides on that receipt, as `open_case`'s rides on its case file -- the docket is a
    SEQUENCE the gate has no `get()` for, and a refused write would NOT put it back (the gate restores
    Tenures only). So every decline comes FIRST, before anything is built: a subject that is not a
    petition `Record`; a petition with no `terms` to docket; a matter the docket already HOLDS (`docketed`)
    (`docketed`, the one owner -- `open_case`'s decline); and stages that would read the same after
    as before (the only way the named subject could fail to move).

    ⚠ THE STAGES DECLINE, BY ARM. At `record_stages_default` >= 1
    it never fires for a computed carry: every wound stage names THIS act's id, so the list differs
    from the filing's; only a declared `stages` equal to the petition's trips it. At
    `record_stages_default` = 0 -- arm 0 of `H-80`'s declared sweep -- filing and carriage both wind
    `[]`, so it REFUSES EVERY CARRY and nothing a petition says reaches the docket. Registered at
    `H-80` and pinned by `test_in45_carry.py`; latent (the shipped arm is 3) and NOT wound to
    `max(n, 1)`. [ASSUMPTION; medium; Jordan to correct.]

    Who may carry: the row's typed cell -- the petition exists, and the ACTOR HOLDS IT (`held_by`,
    `found`'s cell): the petitioner, or whoever `give` handed it to."""
    pid = _operand(a, "subject")
    rec = w.records.get(pid) if isinstance(pid, str) else None
    if rec is None or rec.kind != "petition" or new_items_malformed(a):      # B27.01 (PRES §4.5 (b)): a malformed `new_items` is declined like the other payload keys
        return NO_CHANGE
    # What the petition is ABOUT, by `person_q.ABOUT_KEYS`' key for its kind.
    # `carried_matter`, the one reader (the draw's room term asks it too): the petition's `terms`, or nothing where they need Parliament's leave.
    matter = carried_matter(w, pid)
    if matter is None or docketed(w, matter):
        return NO_CHANGE
    # B28.04: THE ROOM IT IS CARRIED TO, named before anything is written; none up the addressee's chain (v17 COURTS/1, `petition_venue`) declines the carriage (`carry.refused`, no room).
    room = petition_venue(w, a.actor, pid)
    if room is None:
        return NO_CHANGE
    venue, row = room
    share = task_share(None if res is None else res.degree)
    if not share:
        # A-81: THE ROOM DID NOT TAKE IT -- the lost draw writes the paper's own history and nothing else; the petition stays held and nothing is docketed.
        st = (w.tick, DECLINED_STAGE, a.id, venue)

        def decline() -> None:
            rec.stages = [*rec.stages, st]
        return Change((Subject.entity("records", pid),), decline)
    stages = _declared_stages(w, a)
    # THE CLOCK IS RE-WOUND, THE FILE IS KEPT: a case file's `stages` also hold what a sitting wrote (`filed`, `entered`, `struck`, `answered`, `adjourned`: no clock,
    # `is_clock_stage`), and a petition carried again after a `determine` took its matter off the docket must not lose them. The clock first, the writes after in their order (as a filing
    # leaves them), so an index a later `answers` names stays where it was while the clock keeps its length.
    kept = [st for st in rec.stages if not is_clock_stage(st)]
    if stages == [st for st in rec.stages if is_clock_stage(st)]:
        return NO_CHANGE

    def perform() -> None:
        rec.stages = stages + kept
        # THE SITTING IS THE BAND'S: a whole share takes the room's next sitting and a part of one the sitting after (`task_share`, the one band table, so no band is named here); no such sitting
        # (or a matter no person) leaves the item dateless, as every carriage was.
        _dock(w, matter, row, pid, lambda: carried_slot(w, matter, venue, ceil(1 - float(share))))
    return Change((Subject.entity("records", pid),), perform)


@effect_for("determine")
def _eff_determine(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """PLAN POSITION `19` -- A DETERMINATION DISPOSES OF A MATTER: it binds the party to the bench,
    and takes the matter off the docket. `21_RECONCILIATION.md:575`, the plan's corrected observable:
    *"a determination opens the disposal Tenure on its subject via the seat"*.

    THE DISPOSAL TENURE, AND WHY IT IS THIS ONE -- each choice named with the reading it rejects:
      * ⚠ v9 SC-03a (#453 §10.4 steps 2b/3, K-55): THE KIND IS THE DOCKETED ARRANGEMENT'S. The docket
        item names the row the matter is heard under (`world_q.docketed_under`, written by
        `open_case`), and the edge opened is the kind that row `disposes:` -- `oblige`, `detain` or
        `ban` -- through ONE LITERAL `Tenure(...)` SITE PER KIND (`_disposal`, below), so the derived
        opener map reads `determine` beside each and C-1's report stays empty. An item naming NO row
        -- every computed case -- disposes `state/gate.py::UNDECLARED_DISPOSAL`, the `oblige` the
        bullet below argues, so every world without a declared arrangement determines as before.
        A row disposing a `Record` MINTS a `resolution` into the determiner's hand (v11 CR-36,
        B21c.04: the Record disposal site below; `Record.exists` is on the opening bands' `writes:`).
        A row disposing `none` DECLINES, and so does a docket naming two rows for one
        matter (only a hand-planted docket can), rather than choose between them. The bullet below
        is the `oblige` case's reasoning:
      * KIND `oblige`. Five of `arrangements.yaml`'s seven seeded rows dispose a Tenure kind (`oblige`
        for `arbitration`, `detain` and `ban` for the SC-03a rows); the other two dispose a `Record`.
        This bullet is the `oblige` case: C-1 (`21_RECONCILIATION.md:167`,
        RULED A there): *"who owns the Tenure a determiner opens: its SUBJECT ... exactly `confer`,
        which opens a `hold` whose subject is the conferee"*. ⚠ THE PRICE C-1 STATED (*"the subject
        may `release` what the finding opened (T-m) ... a convict can discharge his own penance"*, `oblige`
        being in `release`'s domain) IS OVERWRITTEN BY A-37 (Jordan; VRES §4 edit 2): an imposed service ends
        by its term maturing at MATTER (`_eff_pardon` closes only a restraint, never an `oblige`), and a party
        does not release it -- `loop/predicates.py::_req_release` refuses an edge this act opened, and
        `opening_set` forms no `release` on one (`rosters.yaml: own_edge_declines`). The gate basis for
        closing a disposal stays `determination`, through the seat that is the edge's object. The kind is a LITERAL
        here because `data/verbs.py::_derive_openers_from_effects` reads a `Tenure(...)` site's kind
        off its string literal (`_eff_commit`'s docstring records what factoring it cost), and
        that derivation is what `data/verbs.py::arrangements_without_a_disposal_opener`
        (C-1's load check, REPORTED) reads: `arbitration` leaves that report with this line.
        REJECTED: a `hold` on a seat -- `04 §B.7`'s *"conferral: ... determine by <judging seats>"*,
        a determination FILLING a seat -- because a computed act carries one referent and that
        reading needs two (whom, and which seat): `confer`'s 100% refusal at `★` is that trap. v11 CR-35 (B21c.02) answers it for a
        row that `disposes: hold`: the second referent is the docketed petition's `terms` (`world_q.petitioned_seat`), and the `hold` opens
        on THAT seat (`_disposal`'s `hold` literal), by the gate's election arm (`may_elect`) -- a hand-built route while no computed
        docket item names an arrangement (`H-80`).
      * OWNED BY THE SUBJECT, the party the matter names -- C-1's owner, and `_eff_oblige`'s edge
        shape exactly (`subject` a person, `object` a seat).
      * ON THE SEAT EXERCISED (`via`) -- *"via the seat"*: the party is bound to the bench that bound
        him, and so joins its `establishment_of` like any obligee. REJECTED: the seat that opened
        the case -- the docket item does not record it, and adding a key nobody else reads would be
        a field for one reader.
      * (`oblige` only -- `detain` and `ban` open with NO term, `_disposal`'s assumption.) CARRYING
        `_eff_oblige`'s TERM (`oblige_term`, `H-159`), declared by THIS act (T-n: *"the
        opening act declares the terms"*), so a disposal lapses at MATTER like any unpaid service,
        citing the determination that wound it (AX-5). `None` (the control) opens it with none.
      * THE EDGE'S `degree` IS THE BAND THE CONTEST DECIDED (v9 SC-03b, H-162's producer). `determine`
        is a CONTESTED act now (`contests: a proposition`, the `social_contest` provider), so the fold
        arrives here with a `Resolution` whose `degree` is the ladder's reading of the judge's margin
        (`seam/ladder.py::degree_of`), and the disposal is opened WITH it (`Overwhelming`, `Success` or
        `Partial`: the row's keyed `writes:`). At `Failure` the row writes `[]`, the fold never calls this
        body, and nothing opens. ⚠ THE GATE ADMITS A `degree` ON AN EDGE ONLY WHEN THE SAME WRITE OPENS IT
        (`determination` asks `opened` first: authority to bind is not authority to re-grade), which is
        why the degree is set on the edge being OPENED, not written to one already live. `res` is `None`
        only for a hand-built call of this body with no contest, and the edge then carries no degree.
        `Partial` declares the same three pairs as `Success` (the row's `writes_note`), and
        opens the disposal graded `Partial`.

    AND IT TAKES THE MATTER OFF THE DOCKET: every item naming the party is written back to
    `matter: None` -- the row's `DocketItem.matter` -- so the slot a sitting formed survives and the
    matter leaves it. That is what makes a second determination of one matter in one fold REFUSE
    (the docket conjunct reads 0), §27.1's scarcity on a docket as `requisition`'s is on a larder.

    v19 COURT: A RULING ON A MAN WHO ALREADY SERVES THE SEAT IS A RULING: the sentence's edge is opened beside his oath (or an earlier sentence), so it is recorded, told and closes the case
    (`establishment_of` lists him once; a pardon closes every restraint the seat has on him). A decline
    this body carried -- the party is the actor, a judge binding himself -- was already DEAD: the
    `bench` conjunct's `may_determine` refuses it first (`determine.refused`, flattened at v9 SC-03b), and an act
    naming no subject dies at `party`, so the fold's `counterparty` clause (`loop/resolve.py::
    _admits`, plan position `14`, on this row's `counterparty: subject`) is asked of neither and
    cannot fire for this row.

    B24.31 (NEG edit 5; C-07, `04` PART D row 10a) -- A `consent` ROW IS NEVER DETERMINED: a negotiation's agreement is each party's own, so this body writes NO EDGE under the determiner's act for
    it (it declines like the two arrangement declines above, and `open_case` docks no matter under such a row). Each party's `oblige` is opened by that party's own act -- the `oblige` verb (`own`
    eligibility, `_eff_oblige`; the gate's `T-m` admits an owner's own edge and no other), so the `Act.actor` of an agreement's edge is the party it binds. ⚠ WHAT THIS DOES NOT DO, AND THE ENTRY
    ASKED: link the acceptance to the two acts. An effect returns a `Change` under ITS act's actor and gate; the Acts a fold resolves are minted at DELIBERATE and enter `w.acts` at RESOLVE
    alone, so no effect can form or fold a party's act, and the tree has no `accepted` field (an accept is `Outcome.ended == "yielded"`, `ended_by` its accepter) nor a verb that hosts a
    consent sitting (NEG edit 6, B28). Named, not built.

    G3 -- THE EDGE IS SOMEBODY ELSE'S, AND ITS BASIS IS `determination` (`state/gate.py::
    may_determine`, the EIGHTH): a judging seat the actor sits in, whose bench's ground holds the
    party's home. The row's `bench` conjunct asks that same function first, so the fold refuses (and
    emits) before this runs rather than meeting `NotYours` here. ⚠ The docket write is not a Tenure
    and the gate does not restore it: were the gate ever to refuse this write, the matter would be
    off the docket with no edge opened. The shared predicate is what keeps that unreachable.

    G4 -- WHAT IT NAMES: THE EDGE, which always moves (absent -> present).

    B24.14 (HEAR_B edit 7) -- THE SITTING IS WRITTEN ON THE CASE FILE, ITS OWN RECEIPT: where the contest was a sitting that entered or struck items, each is
    appended to `Record.stages` of the file the docket item names (`world_q.case_file_of`) as a two-cell stage `(kind, item id)`, `kind` an `inputs.
    EXCHANGE_CELLS` name -- the list `inputs.exchanges` returns, which `loop/resolve.py::_proceeding_ending` carries on the Event's `ending` too. A stage of
    a clock is `(due, label, act)` and MATTER ripens only a stage of three cells (`loop/matter.py`), so an item-stage ripens nothing and is read by its length.
    Nothing is appended where no item was entered or struck (every sitting at `sitting_exchanges` 0), where the item names no case file (a computed or calendar
    item: its list is on the Event alone), or at `Failure` (`_failed` writes the file's own `failed`/`dismissed` stages and returns before this body).

    v19 COURT (v17 M.B4, B24.38) -- AN ADJOURNED MATTER IS HELD OVER (`_held_over`): where the sitting's last move was the bench's `adjourn` (`world_q.adjourned_by`), or the room held a motion over (a
    `Record` row at a band that mints nothing), NOTHING IS DISPOSED, the matter stays docketed and moves to the court's new day, and the act emits `matter.undetermined`, not a refusal. That holds at every band: a bench that adjourned
    decided nothing, so nothing is counted against the matter. No computed sitting reaches the bench's `adjourn` today (`proceed` gives a seat that decides without a side no turn).

    ⚠ v9 SC-02 `22b` STEP 24 -- AND THE DETERMINER'S OWN PURSUITS, BY CONSEQUENCE (`19_PLAN.md` step 24,
    *"Conviction moves by consequence"*; the plan's `convictions` is `(Person, pursuits)` since
    `ED-IN-0261` item 1 -- `Person.conviction`, IN-08's affiliations, is another field). The same write
    moves the ACTOR'S `pursuits` by `person_q.consequence_pursuits` -- each held pursuit by
    `pursuit_shift x DEGREE_STEP[band] x pursuit_lean(determine, e)`: `Overwhelming` twice as far as
    `Success`, `Partial` (the held matter) not at all -- and the band's `writes:` names `Person.pursuits`
    beside the edge. It is the actor's own act at RESOLVE, owner-clean (the writer is the actor), never a
    witness's: WITNESS does not write the field. The pursuit subject earns `pursuit.moved` (the matrix
    row's kind) and the edge the band's own kind BY NAME, so a judge whose pursuits do not move (none
    held, none leaning, or `pursuit_shift` 0, the control) publishes exactly what he did before -- the
    edge earning `None` would earn the band's whole `emits:`, `pursuit.moved` included, a move that did
    not happen. ⚠ NOT AT `Failure`, WHERE THE PLAN MOVES HIM
    AGAINST HIS AXIS (`H-221`): `_failed` (B27.01) returns before this body and calls no `consequence_pursuits`, so a failed hearing moves no pursuit. Named, not built."""
    party, seat = _operand(a, "subject"), a.via
    if (chosen := (a.payload or {}).get(HEARING_KEY)) is not None and chosen != case_file_for(w, party):
        return NO_CHANGE                              # HEAR/2: the paper he chose to rule on has left the docket (a charge took its place): his ruling is on that paper and lands on no other
    rows = docketed_under(w, party)
    sat = res.result.get("proceeding") if res is not None and isinstance(res.result, dict) else None
    if isinstance(sat, Outcome) and sat.voided:
        return _voided(w, a, party)                   # B27.12 (VERD edit 3): a sitting whose bearing side has nothing left standing could not lawfully decide, at WHATEVER band the draw fell: no disposal, no failure counted
    if isinstance(a.payload, dict) and a.payload.get(BROUGHT_KEY) and not spoken_to(w, party):
        return NO_CHANGE                              # ED-SC-0105: only the brought case lets this judge rule a fellow officer, and it has not been spoken to
    if isinstance(sat, Outcome) and (bench := adjourned_by(sat.beats)) is not None:
        return _held_over(w, a, party, sat, bench)    # v19 COURT: the bench adjourned (v17 M.B4) -- no disposal
    if res is not None and res.degree not in DISPOSING_BANDS:
        return _failed(w, a, party, rows, res)       # B27.01 (ACQ edit 2, H-162 (c)): the band whose `writes:` opens no edge is branched on FIRST, before any disposal is built
    if seat is None or len(rows) > 1:
        return NO_CHANGE
    row = next(iter(rows), None)
    if row is not None and (row not in ARRANGEMENTS or not _determinable(row)):
        return NO_CHANGE                  # a hand-planted item naming no row `open_case` admits, or a `consent` row (B24.31: no edge under the judge's act)
    # B27.02 (ARR edit 2): THE KIND IS THE BAND'S -- `kind_at` the margin's band; a hand-built call with no contest takes the row's `Success` entry (a scalar row's one kind, unchanged). A band-mapped row that
    # names none at this band opens nothing: the determination declines, as it does for any row it cannot dispose.
    degree = None if res is None else res.degree
    kind = _verdict_kind(w, party, row, degree)
    if kind is None:
        return NO_CHANGE
    # B27.11 (PRES §8 part 1, SC_C item 4; A-38): A ROW THAT `disposes_to: petition` OPENS ITS `oblige` ON THE SEAT THE DOCKETED PETITION'S `terms` NAME (`petition_seat`, read off the item's `DOCKET_PETITION`: the item
    # already names the petition, so it carries nothing more), the one served, where it names one; else the seat exercised, as today. No new edge kind and no new basis: the writer is still the determining judge
    # (`state/gate.py`'s `determination`). A restraint (`detain`, `ban`) keeps the bench's seat.
    if kind == UNDECLARED_DISPOSAL and row is not None and ARRANGEMENTS[row]["disposes_to"] == "petition":
        seat = next((s for s in (petition_seat(w, i.get(DOCKET_PETITION)) for i in docketed(w, party)) if s is not None), seat)
    # v11 CR-35 (B21c.02): A SEAT-FILLING ROW OPENS ITS `hold` ON THE SEAT THE DOCKETED PETITION NAMES (`petitioned_seat`), not on the seat
    # exercised, and declines where that seat is held by anyone (one per object: a claim that executed first takes it) or names no seat.
    made = None
    if kind == SEAT_DISPOSAL:
        seat = petitioned_seat(w, party)
        if (seat is None or held_by_name(w, seat)
                or restrained(w, party, BAN_KIND, at=w.offices[seat].rung)):      # a ban bars the conferee's standing, as `_eff_confer`'s
            return NO_CHANGE
    elif kind == RECORD_DISPOSAL:
        # v11 CR-36 (B21c.04) step 3: THE RECORD DISPOSAL SITE. A row that `disposes: Record` mints, through `_mint_document` (the one
        # mint), a `resolution` whose `terms` is the docketed petition's `terms` (the seat) and whose addressee is the party (the nominee),
        # HELD BY THE DETERMINING ACTOR -- ED-IN-0292 (1), RULED NO, bars minting a newborn Record's hold to anyone else; delivery is a
        # `give`. At a band the disposal table adjourns (`adjourns`: Partial's `docket:adjourned`) nothing
        # is minted and the matter is held over. Declines where the petition
        # names no seat. The creating Act's seat (`world_q.issuing_seat`) is what `confer`'s confirmation reads: the receipt names the Record.
        seat = petitioned_seat(w, party, RECORD_DISPOSAL)
        if seat is None:
            return NO_CHANGE
        if res is not None and adjourns(kind, res.degree):
            return _held_over(w, a, party, sat, a.actor)          # v19 COURT: a motion the room held over says so, and is heard again
        made = _mint_document(w, a, RESOLUTION_KIND, {RESOLUTION_SEAT_KEY: seat, RECORD_CONTENT["addressee"]: party}, _seat_rung(w, a))
        if not made.subjects:                                       # `_mint_document` declines an id already taken
            return NO_CHANGE
    # v19 SENTENCE (D3): A SENTENCE OF CUSTODY ON A MAN THE JUDGE IS NOT WITH HOLDS NOBODY -- he is WANTED: the judge draws up a warrant naming him, issued through his seat, which an officer may act on
    # (`arrest`). Present is `with`'s reading (one place).
    if kind == DETAIN_KIND and not restrained(w, party, DETAIN_KIND) and not in_the_same_town(w, party, a.actor):      # one already held is held on [ASSUMPTION: a second custody beside the first]
        town = last_known(w, a.actor, party)
        made = _mint_document(w, a, "dispensation", {"terms": party, "to": [officer] if (officer := _officer_for(w, a.actor, seat, party, town)) is not None else None, "at": town, FORCE_KEY: degree, WARRANT_MARK["dispensation"]: True},
                              _seat_rung(w, a))
        if not made.subjects:
            return NO_CHANGE
    # v19 SENTENCE: A COMPLAINT BETWEEN PEOPLE UPHELD OPENS NO SERVICE -- the judge orders the one complained of to go to the complainant's town and answer there. Going is obeying it, read from
    # their being there (`world_q.order_ignored_by`); no goods change hands. [ASSUMPTION; Jordan to correct.]
    town = _complainants_town(w, party) if kind == UNDECLARED_DISPOSAL else None
    if town is not None:
        made = _mint_document(w, a, "dispensation", {"terms": party, "to": party, "at": town, FORCE_KEY: degree, AMENDS_KEY: True}, _seat_rung(w, a))
        if not made.subjects:
            return NO_CHANGE
    nt = _disposal(w, a, party, seat, kind, degree, row) if made is None else None
    if nt is None and made is None:
        return NO_CHANGE
    # v19 SENTENCE (CRT-030): A SENTENCE OF SERVICE ASKS SOMETHING -- with it goes an order to the man it binds to come to the court's seat, which he answers as any order (`comply`, `evade / defy`).
    # [ASSUMPTION; Jordan to correct: what a sentence of service asks is that he come.]
    order = None
    if nt is not None and nt.kind == UNDECLARED_DISPOSAL:
        at = settlement_at(w, place_of(w, a.actor)) or place_of(w, a.actor)     # a territory is nobody's destination: its nearest town (a man on a road: from where he set out)
        content = {"terms": party, "to": party, "at": at, FORCE_KEY: degree}
        order = _mint_document(w, a, "dispensation", content, _seat_rung(w, a))
    items = docketed(w, party)
    judge = w.persons.get(a.actor)
    moved, case, listed = None, None, ()
    rid = made.subjects[0].id if made is not None else None

    def _named(earns=None):
        return Subject.edge(nt, earns=earns) if made is None else Subject.entity("records", rid, earns=earns)
    subjects = (_named(),)                # a hand-built call with no contest: the edge (or the minted resolution), as before
    if res is not None:
        if judge is not None:
            moved = consequence_pursuits(judge, a.verb, res.degree, w.fixtures.get("pursuit_shift"))
        # THE EDGE EARNS THE BAND'S OWN KIND BY NAME, ALWAYS: an edge earning `None` earns every kind
        # the band declares (`loop/resolve.py`), and `pursuit.moved` is declared on the moving bands
        # -- so a judge whose pursuits did not move (the `0` control arm) would publish a
        # move that did not happen. The pursuit subject alone earns `pursuit.moved`.
        band_kind = VERB_TABLE[a.verb].emits_at(res.degree)[0]
        subjects = (_named(band_kind),)
        if moved is not None:
            subjects += (Subject.entity("persons", a.actor, earns=PURSUIT_MOVED,
                                        fields=("pursuits",)),)
        # B24.14 -- THE SITTING IS WRITTEN ON THE CASE FILE: the exchange list (`queries/inputs.py::exchanges`, the value the Event's `ending` carries too) is
        # appended to the file the docket item names (`case_file_for`) as its own receipt, so the stages and the Event are one list. Nothing is appended -- and no
        # receipt is named -- where no beat entered or struck an item (every sitting at `sitting_exchanges` 0), or where the item has no case file.
        listed = tuple(exchanges(sat.beats)) if isinstance(sat, Outcome) else ()
        case = case_file_for(w, party) if listed else None
        if case is not None:
            subjects += (Subject.entity("records", case, earns=band_kind, fields=("stages",)),)

    if order is not None:        # the order rides the same Event as the sentence, earning the same kind
        subjects += tuple(replace(x, earns=subjects[0].earns) for x in order.subjects)

    gone = [t for t in w.tenures if t.kind == "hold" and t.live and t.object == nt.object and is_stand_in(t.subject)] if made is None and kind == SEAT_DISPOSAL else []      # ED-FA-0126: they give way
    subjects += tuple(Subject.edge(t, earns=subjects[0].earns) for t in gone)

    def perform() -> None:
        for t in gone:
            t.until = w.tick
        if made is None:
            w.add_tenure(nt)
        else:
            made.apply()
        if order is not None:
            order.apply()
        for item in items:
            item["matter"] = None
        if moved is not None:
            judge.pursuits = moved
        if case is not None:
            w.records[case].stages = [*w.records[case].stages, *listed]
    opened = opening_event_of(w, case_file_for(w, party))          # B27.34: the determination cites the opening of its matter's case
    return Change(subjects, perform, causes=(opened,) if opened is not None else ())


def _complainants_town(w: "World", party: str) -> Optional[str]:
    """THE TOWN OF WHOEVER COMPLAINED OF `party`, where the matter before the bench is a petition about that person (not one naming a seat, and no case opened on it): where its maker lives, else answers to, else where the
    paper rose from (or that ground itself where it lies in no town). `None` for every other matter."""
    for item in docketed(w, party):
        rid = item.get(DOCKET_PETITION)
        said = w.records[rid].subject_matter if rid in w.records else None
        who = maker_of(w, rid)
        if item.get(DOCKET_CASE) is None and isinstance(said, dict) and said.get("terms") == party and who != party:      # a case opened on it is a case, not a complaint
            at = residence_of(w).get(who) or (ground_of(w, who) if who in w.persons else None)      # where they LIVE: they may have ridden to the court
            return settlement_at(w, at) or settlement_at(w, said.get("from")) or at or said.get("from")
    return None


def _verdict_kind(w: "World", party: str, row: Optional[str], degree: Optional[str]) -> Optional[str]:
    """v19 COURT: WHAT A VERDICT DOES, the one call `_eff_determine` asks -- the disposal kind the docketed `row` gives at the band (`kind_at`), `UNDECLARED_DISPOSAL` where the docket names no row,
    `None` where the row names none at this band. v19 SENTENCE: the row is read as it disposes of the charge (`world_q.sentenced_row`), and a court the offence list gives no sentence for it opens nothing."""
    if row is not None and charged_offence(w, party) in untried(ARRANGEMENTS[row]["authority"]):
        return None                               # reached by a hand-named court only: `_court_for` names none
    return kind_at(sentenced_row(w, party, ARRANGEMENTS[row]), degree) if row is not None else UNDECLARED_DISPOSAL


def _held_over(w: "World", a: "Act", party: str, sat: "Optional[Outcome]", by: str) -> Change:
    """v19 COURT (v17 M.B4) -- THE ROOM HEARD THE MATTER AND PUT IT OFF: no edge, no paper, the matter stays on the docket. The case file takes the sitting's exchanges and one `(ADJOURNED_STAGE, by)`
    stage, earning `matter.undetermined`; AND THE COURT IT WAS HEARD AT GETS A NEW DAY: a second Date of the same venue and seat, the first its judge has free that everyone called can reach
    (`world_q.earliest_sitting`), listing this matter alone, which the docket item moves to. CALENDAR fires it as any called court. It names no `caller`, so it is none of the judge's five meetings, and it
    costs no summons: word of the court it was adjourned from is word of it (`world_q.tells_of_sitting`). A matter dated to no court has no day to move and waits for another call.
    [ASSUMPTION; Jordan to correct: the new day is the earliest lawful one; an adjournment is told by the Event and not by a second summons.]
    Declines (`NO_CHANGE`) where the matter has no case file to write on."""
    case = case_file_for(w, party)
    if case is None:
        return NO_CHANGE
    stages = [*(exchanges(sat.beats) if sat is not None else ()), (ADJOURNED_STAGE, by)]
    items = docketed(w, party)
    was = next((i["date"] for i in items if i.get("date") in w.dates), None)
    new = None
    if was is not None:
        old = w.dates[was]
        called = tuple(dict.fromkeys(y for y in (*judging_set(w, old["venue"], party), a.actor, party, bringer_of(w, party)) if y is not None))      # this matter's own people, no other's
        due = first_court_day(w, a.actor, earliest_sitting(w, a.actor, old["venue"], (w.tick, a.day or FIRST_DAY), called))
        did = H(w.world_seed, w.tick, a.actor, f"adjourn:{was}:{a.id}")
        # roster-exempt: MECHANISM -- a Date's own field names, the shape `_eff_convene` writes.
        new = {"id": did, "venue": old["venue"], "holder": old["holder"], "due_at": due[0], "due_day": due[1], "called": called, "list": (party,),
               "adjourned_from": (was, *old.get("adjourned_from", ()))}

    def perform() -> None:
        w.records[case].stages = [*w.records[case].stages, *stages]
        if new is not None:
            w.dates[new["id"]] = new
            for item in items:
                item["date"] = new["id"]
    return Change((Subject.entity("records", case, earns=HELD_OVER_KIND, fields=("stages",)),), perform)


def _failed(w: "World", a: "Act", party: str, rows: set, res: "Resolution") -> Change:
    """B27.01 (ACQ edits 1-3, PRES §4.2-§4.3; H-162 clause (c)) -- A FAILED DETERMINATION IS COUNTED ON THE CASE FILE, AND DISMISSES AT THE FILE'S `ballots`-TH. The bench heard the matter and did not carry
    it: NO TENURE OPENS and `consequence_pursuits` is not called (H-221 stands). Instead a `failed` stage `(tick, "failed", act, party)` (`queries/inputs.py::FAILED_STAGE`) is appended to the case file the
    docket item names (`world_q.case_file_for`, B24.01: an `open_case`d matter's own file, a carried petition its own), and where the file now carries `ballots` `failed` stages since its last `dismissed` one
    (the row's `ballots`, `arrangements.yaml`; the arbitration row's where the item names none, `_FALLBACK_ROW`; an `opened` stage is written by no act in this tree, so a `dismissed` stage is the count's start)
    a `dismissed` stage too, and every docket item naming the party is written back to `matter: None` as a disposal does (the slot survives). With `ballots` 1 the first Failure dismisses (`ED-IN-0288`'s intent).

    EACH KIND IS EARNED BY ITS OWN RECEIPT (`_eff_pardon`'s pattern): the receipt names the case file, `fields=("stages",)`, and earns `matter.undetermined` where the failure left the matter docketed and
    `matter.dismissed` where it took it off -- never both, so one determination is one Event (the row's `emits:` at `Failure`, read off the table, not spelt). Declines (`NO_CHANGE`, `determine.refused` on
    the `write` clause) where the docket names two rows for one matter (a hand-planted docket, as the disposal declines) or the item names no case file the world still holds: a failure with no file to count on has
    nowhere to be written, and an arrangement row naming none is read as the fallback. A hand-built call with no contest (`res` None) is a `Success`-shaped one and never reaches here."""
    row = next(iter(rows), None)
    if len(rows) > 1 or (row is not None and row not in ARRANGEMENTS):
        return NO_CHANGE
    case = case_file_for(w, party)
    if case is None:
        return NO_CHANGE
    stages = w.records[case].stages
    since = max((n for n, st in enumerate(stages) if is_dismissed(st)), default=-1)
    dismisses = sum(1 for st in stages[since + 1:] if is_failed(st)) + 1 >= ARRANGEMENTS[row or _FALLBACK_ROW]["ballots"]
    undetermined, dismissed, _voided_kind = VERB_TABLE[a.verb].emits_at(res.degree)
    new = [(w.tick, FAILED_STAGE, a.id, party)] + ([(w.tick, DISMISSED_STAGE, a.id, party)] if dismisses else [])
    items = docketed(w, party)

    def perform() -> None:
        w.records[case].stages = [*w.records[case].stages, *new]
        if dismisses:
            for item in items:
                item["matter"] = None
    return Change((Subject.entity("records", case, earns=dismissed if dismisses else undetermined, fields=("stages",)),), perform)


def _voided(w: "World", a: "Act", party: str) -> Change:
    """B27.12 (VERD R-19-07 (b), edit 3) -- A SITTING THAT COULD NOT DECIDE LEAVES A `voided` STAGE, THE HOST'S WRITE. `evidence.standing` found every item the bearing side filed struck origin-wide by an `Overwhelming`
    impeachment and said so (`Outcome.voided`, the one reader of that fact); the draw was already made, and it decides nothing here: NO TENURE OPENS, no failed ballot is counted (so the matter is not dismissed) and `consequence_pursuits` is not
    called. One stage `(tick, "voided", "struck", act)` (`queries/inputs.py::VOIDED_STAGE`) is appended to the case file the docket item names, its receipt earning `matter.voided`, and the matter STAYS DOCKETED (another sitting re-hears it: v19 COURT, once its court's
    days are over it waits for a new call, `world_q.court_over`). Declines (`NO_CHANGE`, `determine.refused` on the `write` clause) where the item names no case file the world still holds: a void with no file to be written on has nowhere to go, as a failure's has not."""
    case = case_file_for(w, party)
    if case is None:
        return NO_CHANGE

    def perform() -> None:
        w.records[case].stages = [*w.records[case].stages, (w.tick, VOIDED_STAGE, STRUCK_CAUSE, a.id)]
    return Change((Subject.entity("records", case, earns=VOIDED_KIND, fields=("stages",)),), perform)


@effect_for("speak")
def _eff_speak(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """B24.25 (EVID_B "Exact edits" 4 with ADM edit 3) -- THE CITING SPEECH FILES ITS ITEMS BY ITS OWN BAND, on the case file the docket item names (`world_q.case_file_of`). Writes
    `(Record, stages)`; at `Failure` only an `answered` stage. No second roll: the band is the one the speech drew (`seam/ladder.py::degree_of`, floored by `world_q.speech_band`).

        Failure        no cited item is written: none is filed and none thrown out, and it can be cited again (v19 COURT). The room still heard it said (the told copy the told channel deposits
                       is `witness.py`'s and fires at every band). A party citing a true paper never draws this band (`world_q.speech_band`)
        Partial        `(tick, "filed", side, rung, ref, weight x its share, origin, act)`, the share the band's `task_fraction` (one half): entered contested
        Success        the same at its derived weight
        Overwhelming   the same at its derived weight, with the ninth cell `True`: first heard (`inputs.is_first`; B24.26 reads it)

    AN `answers` ACT also writes `(tick, "answered", target, band, impeached, act)` for each stage it names, at every band: the band is the target's `answered_band`, which the host reads when it builds
    the exhibits (`sigma._exhibits_of`) and which `evidence.standing` acts on; the band decides the answer, and the answering speech's OWN items are entered, or not, by the same band (a failed answer
    does not enter the item it cited). What may be cited, what each weighs and what each answers is `world_q.filings`'s, read before the draw, so no refusal reaches here.

    Declines (`NO_CHANGE`) where the act cites and answers nothing (a hand-built act: a computed one always cites, OFFER/5) or the matter names no case file: `rosters.yaml: write_optional` lists the verb, so the fold
    answers it by the band's own kind and not as a refusal, and the speech is the Event it always was. `res` is `None` only for a hand-built call with no contest: the full share, no `answered` stage.
    G4 -- WHAT IT NAMES: THE CASE FILE, `fields=("stages",)`, earning the band's own kind (the speech's `emits:` at its band), as `determine`'s listed exchange does."""
    f = filings(w, a)
    if f.refused is not None or f.case is None:
        return NO_CHANGE
    band = res.degree if res is not None else None
    new = _filed_stages(w, a, f, band)
    if band is not None:
        new.extend((w.tick, ANSWERED_STAGE, idx, band, impeached, a.id) for idx, impeached in f.answers)
    if not new:
        return NO_CHANGE
    earns = VERB_TABLE[a.verb].emits_at(band)[0] if band is not None else None

    def perform() -> None:
        w.records[f.case].stages = [*w.records[f.case].stages, *new]
    return Change((Subject.entity("records", f.case, earns=earns, fields=("stages",)),), perform)


@effect_for("interrogate")
def _eff_interrogate(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """B25.10 (S2C §5; H-226 route (b)) -- A CONFESSION IS FILED BY DEGREE. The fold runs this only at a band whose `writes:` is `Record.stages` (Overwhelming, Success, Partial); `Failure`
    writes `[]`, so nothing is filed there and the Event it emits (`confession.withheld`) is no proof (`person_q.proof_kind`, B24.23). The questioner files ONE `filed` stage on the case file the
    charge is on (`predicates.charged_file`, the one reading `_req_interrogate`'s clause 3 admitted the act on), in B24.25's shape (`queries/inputs.py`, the one owner; U-3: not S2C's literal
    `proof:confession` tuple, which no reader reads):

        `(tick, "filed", side, rung, ref, weight, origin, act)`
            side    the speech's own (`world_q.side_of`: `for`, the questioner is not the accused)
            rung    the issue rung the `confession` matter bears on (`rosters.yaml: matters`)
            ref     the prisoner's `confession.*` deed at the band the draw gave (the kind the row emits there), as a `Said` of his, so `proof_kind` reads it as `confession`
            weight  `task_fraction[degree]` (rosters.yaml): Overwhelming and Success 1.0, Partial 0.5
            origin  the prisoner: the admission is his, so a second confession of his corroborates nothing

    NO SECOND ROLL: the band is the one the interrogation drew (`res.degree`). The odds are the host's (`seam/wrappers/sigma.py` composes the obstacle before the draw); this effect reads none of
    them. The case file's standing `proofs` level is leverage on the roll (`modules/social_contest/roll.py` never enters it in `obstacle`), and no `custody` level reaches the roll: OBS §3
    names one and none is built (B25.10's note: the sources were not confirmed to reach the stages). Declines (`NO_CHANGE`, refused at the fold,
    F9) where no file names him, which a predicate-admitted act never reaches, and where there is no resolution (a hand-built call with no contest has no band to file at, and the kind is the band's).
    [ASSUMPTION; medium; Jordan to correct; revert: S2C's tuple -- basis: origin the prisoner and the 8-cell shape with no first-heard mark (S2C names no origin, and `is_first` is a speech's)]"""
    prisoner = subject_of(a)
    case = charged_file(w, prisoner) if prisoner else None
    if case is None or res is None:
        return NO_CHANGE
    if not _founded_confession(w, prisoner, case):
        return NO_CHANGE                # S-R04.c3.05 (H-310): there is nothing to confess, so the dice make no confession of it
    band = res.degree
    kind = VERB_TABLE[a.verb].emits_at(band)[0]
    said = Said(prisoner, kind, True, w.fixtures.get("confidence_default"))
    stage = (w.tick, FILED_STAGE, side_of(a.actor, prisoner), MATTERS[CONFESSION_MATTER]["bears_on"], said, float(task_share(band)), prisoner, a.id)
    cost = _press_cost(w, a)                       # B26.01: a press costs the questioner one step of the prisoner's regard, beside the stage

    def perform() -> None:
        w.records[case].stages = [*w.records[case].stages, stage]
        if cost is not None:
            cost[0].stance = cost[1]
    subjects = (Subject.entity("records", case, earns=kind, fields=("stages",)),)
    if cost is not None:
        subjects += (Subject.entity("persons", cost[0].id, earns=kind, fields=("stance",)),)      # `earns=kind`: a `Change` may not mix named and plain subjects (H-141)
    return Change(subjects, perform)


def _press_cost(w: "World", a: "Act") -> "Optional[tuple]":
    """B26.01 (R-19-11): THE COST OF A PRESS, `(the questioned person, his stance rows with one more)` or `None`. At `questioning: press` the questioned man's regard of the questioner falls by one
    step: one stance row `(questioner, -1.0, 1.0)` -- valence times weight is the stored half of `person_q.regard` (`stance_toward`), and a step is one unit of valence (`regard_units`' `stance`). At
    `calm` (the default), with no questioned person the world holds, or the questioner himself, nothing is written. [ASSUMPTION; medium; Jordan to correct; revert: return `None`.]"""
    who = w.persons.get(subject_of(a))
    if who is None or who.id == a.actor or not pressed(a.payload):
        return None
    return who, [*who.stance, (a.actor, _PRESSED_VALENCE, _PRESSED_WEIGHT)]


@effect_for("interview")
def _eff_interview(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """B26.01 (R-19-11) -- A PRESSED INTERVIEW COSTS THE QUESTIONER ONE STEP OF THE QUESTIONED MAN'S REGARD (`_press_cost`). The fold runs this only at a band whose `writes:` is `Person.stance`
    (Overwhelming, Success, Partial: the man engaged); a `calm` interview declines (`NO_CHANGE`), which `rosters.yaml: write_optional` answers with the band's own kinds and no refusal. The product
    of the interview is still a deposit and a question (`interview.asked`, B25.14); this is its one write."""
    cost = _press_cost(w, a)
    if res is None or cost is None:
        return NO_CHANGE

    def perform() -> None:
        cost[0].stance = cost[1]
    return Change((Subject.entity("persons", cost[0].id, fields=("stance",)),), perform)


def _founded_confession(w: "World", prisoner: str, case: str) -> bool:
    """S-R04.c3.05 (H-310) -- DID THE PRISONER DO THE DEED HE IS CHARGED WITH, BY HIS OWN LEDGER? A confession reads the confessor's OWN claim of his own act (`Claim.doer`, stamped on what he did and on nothing he
    saw or was told): the charge the file carries (the `Said` the opener copied out of his ledger, `charge`; B25.09) names a deed (`<deed kind>`, its value), and the confession is founded only where the prisoner
    holds that deed as his own doing -- about the man the charge names, where it names another. ARREST: a deed he merely heard of, or saw another do, is confessed by nobody, and a charge about a third person is
    asked the same as one about himself. A file whose charge names no deed (a hand-built file with none, a petition's charge, a kind that is no deed) is founded as it was. Without his claim the interrogation
    draws and writes nothing. [ASSUMPTION; medium; Jordan to correct; revert: return True, and a confession is graded by the dice alone, H-310's measure]"""
    rec = w.records.get(case)
    charge = rec.subject_matter.get("charge") if rec is not None and isinstance(rec.subject_matter, dict) else None
    p = w.persons.get(prisoner)
    if p is None or not isinstance(charge, dict) or charge.get("predicate") not in DEED_KINDS:
        return True
    whom = charge.get("subject")
    # their own doing: a claim stamped with them as doer, or one they hold first hand that names them as the doer though another acted (an arrest they resisted, a blow they struck back)
    theirs = [c for c in p.ledger if c.doer == prisoner] + [c for c in attributed_deeds(p.ledger, prisoner) if c.doer is None and c.firsthand]
    return any(c.predicate == charge["predicate"] and c.value == charge.get("value") and whom in (prisoner, c.subject) for c in theirs)


@effect_for("argue")
def _eff_argue(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """v9 IN-12 step 9 (#453 §9.4; K-21) -- A WON ARGUMENT MOVES THE HEARER'S `Person.pursuits`; B27.07 -- A LOST ONE MOVES THE ARGUER'S.

    The row is contested (`contests: a proposition`, the social contest module's roll), so this body runs
    only on a band whose `writes:` names `Person.pursuits` (`Overwhelming`, `Success`, and since B27.07
    `Failure`); `Partial` writes `[]` (`argument.held`: the position stood) and the fold never calls it there.
    The hearer is the row's counterparty (`to`). At a band above `Partial` his held pursuits move toward the
    ARGUER's own by `queries/person_q.py::argued_pursuits`; at `Failure` the same rule runs with the two
    persons exchanged, the arguer moving toward the hearer by `|DEGREE_STEP[Failure]| x argue_backstep`
    steps (`_argued`). Either is the ARGUMENT half of the row's *'moved by argument and consequence'*,
    `determine`'s consequence write one verb over, and like it the write is the actor's act at RESOLVE,
    never a witness's.

    G4 -- WHAT IT NAMES: THE PERSON MOVED, read as his `pursuits` alone; it earns every kind the band declares
    (`argument.won` or `argument.lost`, and `pursuit.moved`), because the only change the band makes IS the
    moved pursuit. An argument that moves nothing (the mover already where the other stands, no pursuit held,
    or `pursuit_shift` or, at Failure, `argue_backstep` 0) is `NO_CHANGE` -> `argument.moot` at its write
    (F9): an Event over an unmoved mind would be a deed that did not happen.

    B24p.20 -- UNDER A `hearers` CLOSE (an address to a crowd, the rally) THE EFFECT RUNS ONCE PER VERDICT, AT THAT HEARER'S OWN BAND: each man of the
    cohort who heard is moved by what his own draw read, and none the sitting did not carry; a hearer whose own draw read `Failure` moves the ARGUER
    (B27.07). The arguer who lost to several hearers moves once per lost verdict, in verdict order, each from where the one before left him -- no lost
    verdict overwrites another (`_argued`'s `pending`). [B27.07, CLAUDE.md §0's ladder step 5: the moves compose rather than the last winning, because
    every verdict is a decided argument and the row's falsifier is a decided argument that moved nobody; revert: keep the move of the first lost
    verdict only.] The act's own band (the weight-mean of the verdicts, `act_band`) still chooses the row's `emits` and whether this effect runs at all.
    Any other close is as it was: one hearer, the act's band; and so is a sitting a yield decided (`result["read"]` is empty: no verdict decided it,
    the yield's band is the act's).

    DECLINES: no resolution (a hand-built call with no contest), no hearer, no arguer, or nothing moves."""
    hearer, arguer = w.persons.get(_operand(a, "to")), w.persons.get(a.actor)
    if res is None or hearer is None or arguer is None:
        return NO_CHANGE
    held = res.result if isinstance(res.result, dict) else {}
    out = held.get("proceeding")
    rally = isinstance(out, Outcome) and getattr(held.get("card"), "close", None) == "hearers" and held.get("read")     # a yield that decided is the act's band, not a draw
    # v19 HOLY PLACES: a sermon reads the preached crowd's own verdict, never the room's mean
    own = next((degree_of(dict(net=m.net, ob=m.ob, settled_margin=m.net - m.ob)) for who, m in out.verdicts if who == hearer.id), None) if rally else res.degree
    preached = _sermon(w, a, own, hearer)
    if rally:
        moves = {}
        for who, m in out.verdicts:
            heard = w.persons.get(who)
            mover, new = (None, None) if heard is None else _argued(w, heard, arguer, degree_of(dict(net=m.net, ob=m.ob, settled_margin=m.net - m.ob)), held.get("topic"), moves)
            if new is not None:
                moves[mover.id] = new        # the arguer, lost to several hearers, moves on from where the last left him (`_argued`'s `pending`)
        if not moves and preached is None:
            return NO_CHANGE

        def perform_each() -> None:
            for who, new in moves.items():
                w.persons[who].pursuits = new
            if preached is not None:
                _convert(w, a, hearer, preached)
        return Change(_argued_subjects(a, res, tuple(moves), hearer.id if preached is not None else None), perform_each)
    who, moved = _argued(w, hearer, arguer, res.degree, held.get("topic"))
    if moved is None and preached is None:
        return NO_CHANGE

    def perform() -> None:
        if moved is not None:
            who.pursuits = moved
        if preached is not None:
            _convert(w, a, hearer, preached)
    return Change(_argued_subjects(a, res, () if moved is None else (who.id,), hearer.id if preached is not None else None), perform)


def _convert(w: "World", a: "Act", hearer, held: dict) -> None:
    """The sermon lands: the crowd's faith, and the town marked for the season."""
    hearer.conviction = held
    w._faith_moved.add((w.tick, home_settlement(w, a.actor)))


def _argued_subjects(a: "Act", res, moved: tuple, converted: "Optional[str]") -> tuple:
    """What an argument wrote, one Subject a person: the pursuits it moved (earning the band's kinds), and the faith a sermon moved (those and `faith.moved`)."""
    kinds = tuple(k for k in VERB_TABLE[a.verb].emits_at(res.degree) if k != FAITH_MOVED)
    out = [Subject.entity("persons", who, earns=kinds, fields=("pursuits",)) for who in moved if who != converted]
    if converted is not None:
        fields = ("pursuits", "conviction") if converted in moved else ("conviction",)
        won = kinds if converted in moved else tuple(k for k in kinds if k != "pursuit.moved")
        out.append(Subject.entity("persons", converted, earns=(*won, FAITH_MOVED), fields=fields))
    return tuple(out)


_SUCCESS, _OVERWHELMING = DEGREE_LABEL[Degree.SUCCESS], DEGREE_LABEL[Degree.OVERWHELMING]
FAITH_MOVED = "faith.moved"     # v19 HOLY PLACES: a sermon moved a crowd's faith (`argue`'s own kind)


def _sermon(w: "World", a: "Act", degree, hearer) -> "Optional[dict]":
    """v19 HOLY PLACES: A SERMON MOVES PART OF A TOWN ONE STEP. The crowd's new `conviction`, or `None`. It is a sermon when the argument is won (above Partial), its subject is the
    CHURCH's creed, and the hearer is a crowd of the speaker's own flock. One point of one affiliation: the Church's faith rises until the crowd stands for it; after that the old faith
    falls, unless its shrine in the town stands open. Never a whole town at once: a town with one crowd is not moved, and a town is moved at most once a season.
    [ASSUMPTION; Jordan to correct: each of the three limits]"""
    pay = getattr(a, "payload", None)
    if degree not in (_OVERWHELMING, _SUCCESS) or not isinstance(pay, dict) or pay.get("subject") != church_faction():
        return None
    crowds = flock(w, a.actor)
    if hearer.id not in crowds:
        return None
    town = home_settlement(w, a.actor)      # the speaker's own town: `flock` is its townspeople
    if len(crowds) < 2 or (w.tick, town) in w._faith_moved:
        return None
    faith, old = church_creed(), old_faith()
    held = dict(hearer.conviction or {})
    if conviction_stand(hearer, faith) <= 0:
        held[faith] = min(AFFILIATION_CEILING, held.get(faith, AFFILIATION_FLOOR) + 1)
    elif held.get(old, AFFILIATION_FLOOR) > AFFILIATION_FLOOR and not shrine_open(w, town):
        held[old] = held[old] - 1
    else:
        return None
    return held


def _argued(w: "World", hearer, arguer, degree, topic, pending: "Optional[dict]" = None) -> "tuple[Optional[Person], Optional[dict]]":
    """B27.05 -- WHO MOVES, AND TO WHERE, when an argument reads `degree`: `(person, new pursuits)`, the new map `None` when nothing moves.
    A band above `Partial` moves the hearer toward the arguer by `DEGREE_STEP` steps at the world's `pursuit_shift`; a band below it
    is the arguer's loss, and he is the one who moves (B27.07): `argued_pursuits(arguer, hearer, abs(step) * argue_backstep, gain)`, the
    same rule with the two persons exchanged, sized by `Fixtures.argue_backstep` (`H-695`). `Partial` (step 0) moves nobody: the position
    held. `pending` is the pursuits already moved earlier in THIS act, keyed by person id (a `hearers` close: see `_eff_argue`); a mover
    found there moves on from where the earlier verdict left him, never from his stored map. `topic` is passed on and read by nobody:
    `[ASSUMPTION: which pursuits a topic bears on is B27.05's edit; this item delivers the operand it needs]`."""
    step = DEGREE_STEP.get(degree, 0)
    if step == 0:
        return None, None
    mover, toward, steps = (hearer, arguer, step) if step > 0 else (arguer, hearer, abs(step) * w.fixtures.get("argue_backstep"))
    start = replace(mover, pursuits=pending[mover.id]) if pending and mover.id in pending else mover   # a copy to read from; the person returned is the stored one
    return mover, argued_pursuits(start, toward, steps, w.fixtures.get("pursuit_shift"))


def _disposal(w: "World", a: "Act", party: str, seat: str, kind: str,
              degree: Optional[str] = None, row: Optional[str] = None) -> Optional[Tenure]:
    """THE DISPOSAL EDGE OF `kind`, owned by `party` on `seat` -- one LITERAL `Tenure(...)` per
    disposable kind, because `data/verbs.py::_derive_openers_from_effects` reads an opener's kind off
    the literal (and walks this same-file helper as if inlined). `None` for any other kind -- a
    `Record` or `none` disposal, or a Tenure kind a future row names with no site here -- so the
    effect declines rather than open an edge the row did not ask for.

    `oblige` carries `_eff_oblige`'s declared term (`H-159`), exactly as before SC-03a, and its id is
    byte-identical to the pre-SC-03a one (`oblige:<seat>:<act>`). `detain` and `ban` carry NO term
    [ASSUMPTION; medium; SC-03a; revert: pass `term=_new_oblige_term(w, a)` to both]: #453 §8.1
    writes both as lasting *"until pardon"* / *"until released"*, `oblige_term` is the length of a
    SERVICE (`H-159`), not of a sentence, and a restraint lapsing at MATTER would make the bench's
    custody a timer nobody declared.
    `degree` is the band the contest decided (`_eff_determine`), `None` for a hand-built call.
    B24a.03 (CR-59): a `detain` or `ban` opened under a docketed `row` carries its id (`ARRANGEMENT`), the one fact the gate's `appeal` basis
    reads to find who may hear an appeal from it (`Tenure.arranged_under`); `None` (no row docketed, every computed `open_case`) writes none. B24a.04 (CR-60): so does an
    `oblige`, the fact `may_determine`'s authority conjunct reads at the gate."""
    tid = H(w.world_seed, w.tick, party, f"{kind}:{seat}:{a.id}")
    arranged = None if row is None else {ARRANGEMENT: row}
    if kind == UNDECLARED_DISPOSAL:
        # `payload={"determined_by": a.id}` marks the edge as IMPOSED, not sworn: `state/gate.py::
        # purview_reaches`' oblige clause reads an OATH and skips an edge carrying this key (a sentence
        # must not hand the bench the convict's own seat ground). `establishment_of` still lists him.
        return Tenure(tid, party, seat, "oblige", since=w.tick, term=_new_oblige_term(w, a),
                      payload={DETERMINED_BY: a.id, **(arranged or {})}, degree=degree)
    if kind == DETAIN_KIND:
        return Tenure(tid, party, seat, "detain", since=w.tick, degree=degree, payload=arranged)
    if kind == BAN_KIND:
        return Tenure(tid, party, seat, "ban", since=w.tick, degree=degree, payload=arranged)
    if kind == SEAT_DISPOSAL:
        # v11 CR-35 (B21c.02) step 2, moved here from IN-61: the seat-`hold` an election or a contested succession opens -- `seat` is the
        # seat FILLED (the petition's `terms`), never the bench's; `World.add_tenure` stamps its grant; the gate's election arm admits it.
        return Tenure(tid, party, seat, "hold", since=w.tick, degree=degree)
    return None


@effect_for("petition")
def _eff_petition(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """§36.1 / #353 §26.3: A PETITION IS A `Record` OF KIND `petition`, minted with the
    petitioner's `hold` -- `{terms, to, from}`: what it is about (the act's `subject`), the person
    it is addressed to (`to`), and the place it rises from (`from`). Drawn up where it rises from,
    so `Record.rung` is a place and not the petitioner's id.

    ⚠ TWO-SIDED (`ED-IN-0210` ruling 2 -- *withdraw (petitioner) or deny (receiver)*): the row's
    typed cell makes both sides EXIST, `opening_set` never forms a Candidate addressed to its own
    petitioner (the row's `counterparty:`), and the FOLD refuses the same case for a HAND-BUILT act
    (`loop/resolve.py::_admits`'s counterparty clause, plan position `14`) before this body runs.
    ⚠ WHAT THIS DOES NOT BUILD: the two closers. Ruling 2's
    WITHDRAW and DENY both close `(Record, exists)`, whose one closer is `destroy_record` -- which
    declines on both its eligibility alternatives today (`H-75`; the row's `formation_decline_note`), and which the receiver
    can only reach once `give` (position `16`) puts the petition in his hand. The fold makes both
    sides NAMEABLE on the document; neither side can yet end it.

    v12 B25.05: the mint earns the row's FIRST kind (`petition.filed`) alone; `petition.ignored` is read at WITNESS (the row's `emits_note`). Who learns what it
    says -- the addressee too, H-299 -- is WITNESS's (`rosters.yaml: read_to_addressee`), never a deposit made here: an effect writes no ledger (`04` §A.2)."""
    content = _content_of(a, "petition")
    # v19 PLEA: AND WHY, AND WHAT IS ASKED -- read here off the World the petitioner lives in (the hunger's cause on record) and the addressee's own seats; written only where there is something to ask
    filer = w.persons.get(a.actor)
    to = next(iter(addressees_of(_addressed(content))), None)
    if filer is not None and to is not None:
        # AND, AGAINST A MAN, THE WRONG THE ASKER HOLDS (`person_q.listed_wrong`, the newest an offence lists), its chain closed with the asker as an account's is: told to whoever reads the paper, proved by nothing
        # ONLY A WRONG ITS READER CAN CHARGE ON BEING TOLD: a deed claimed of both its ends (a killing, a taking) is charged by one who saw the hand (`charge_offence`), which no paper gives
        held = None
        if content.get("terms") in w.persons and not pleads_for(w, filer, content.get("terms")):      # v19 STRAWS: a friend's plea carries no complaint of the friend
            unseen = PAIRED_KINDS | PERSON_SUBJECT_KINDS
            held = listed_wrong([c for c in filer.ledger if c.predicate not in unseen], content.get("terms"))
        if held is not None:
            content = {**content, ACCOUNT_SAID_KEY: held[0]._replace(chain=tuple(held[0].chain) + (a.actor,))._asdict()}
        below = w.records.get((a.payload or {}).get("plea"))      # v19 PLEA: a paper sent up keeps the cause of the one below it
        asker = filer if below is None else w.persons.get(asker_of(w, below.id), filer)      # and is asked on behalf of whoever first asked
        cause, wanted = petition_asks(w, content.get("terms"), to, asker, carried=held is not None, sent=None if below is None else (below.subject_matter or {}).get("cause"))
        content = {**content, **({"cause": cause} if cause else {}), **({"asks": list(wanted)} if wanted else {})}
    return _mint_document(w, a, "petition", content, _operand(a, "from"), earns=VERB_TABLE[a.verb].emits[0])


@effect_for("survey")
def _eff_survey(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """PLAN POSITION `20-iii` -- THE INFORMATION CLUSTER (narrative #14 §F; `D1-a` of
    `proposals/2026-09-27-mc-v18-retirement-plan/PROPOSAL.md`: *"A Record whose `subject_matter` is a
    frozen `faction_q.resolve(...)` snapshot, commissioned by an act, read free by holders, forgeable
    and destructible"*). A SURVEY IS COMMISSIONED: a `Record` of kind `faction_q.SHEET_KIND` whose
    content is `faction_q.resolve`'s five-field view of one faction, RESOLVED AT THE MOMENT OF WRITING,
    minted through `_mint_document` -- the one mint -- with the surveyor's `hold`. Proposal 14
    (`proposals/2026-09-12-emergent-narrative-primitives-v2/01_THE_TEN.md`): *"a faction sheet is
    those Queries, resolved at the moment of writing and frozen into a `Record`"*; and the attack it
    survived, which is why an act is spent here and nowhere else: *"The cost belongs to COMMISSIONING
    ... Free to read, costly to obtain, stale by construction."*

    WHICH FACTION -- `world_q.faction_of(w, subject)` (through `_resolved_sheet`), THE ONE DISPATCH OVER
    THE OWNERS OF *which faction does this cohere under*. `faction_holding` answers for a faction's own
    Proposition (itself, if the roster carries it) and for a person (the one faction he is committed
    to; `None` for none or for two, where canon states no precedence). So the literal reading --
    survey the Crown -- and the reachable one -- survey the faction of the man you were asked about --
    are ONE read, and no referent-to-faction rule is written here. ⚠ AND A RUNG, SINCE v9 IN-12
    (`survey` + Rung, H-169 limit 6): *who holds this valley* is `world_q.holder_faction_of`, the
    owner the march path and `uncontrolled` already ask, so a survey of a place reads the faction that holds it as `loop/sides.py` reads its defender
    (`_resolved_sheet` dispatches on `World.class_of`). The sheet is the same five-field view, so the
    sheet consumer (`rosters.yaml: record_sourced_operands.faction_sheet`) reads it unchanged.
    REJECTED, each with its reason:
      * THE SUBJECT IS THE FACTION AND NOTHING ELSE (`commit`'s cell, `existence` of `subject`, kind
        `Proposition`). No computed act's referent is ever a Proposition -- `questions_for`'s clause
        1 admits a claim only if its subject is in the asker's `reach`, and `place_of` of a
        Proposition is `None` (BO-9/BO-10's gap) -- so a survey would be formed on every
        referent and refused on every one: a fourth instance of `H-156`'s scene tax, and a
        mechanism that runs in no shipped world.
      * `create_record` DECLARING `kind: faction_sheet` (`works`' route at `24e`). Three reasons,
        any one sufficient. (a) A sheet's content is RESOLVED, and `create_record` stores what the
        act carries VERBATIM (r2 `02` §A.4, *verbatim or not at all*): a sheet whose maker supplies
        its content is a forgery by construction, and teaching `create_record` to resolve for one
        kind is a kind-keyed branch changing what a generic verb means. (b) A COMPUTED
        `create_record` carries nothing -- the row is untyped, so `operands_for` returns `{}` -- and
        could never say WHICH faction; it mints `text`. (c)
        `issue`'s and `petition`'s precedent: one mint, the kind supplied by the verb that knows it
        (r2 `02` §A.6's *one function, several registrations*).

    WHAT IT WRITES -- `asdict(faction_q.resolve(...))`: a fresh mapping of fresh lists, so nothing
    done to the world afterwards reaches the document (and `loop/witness.py::content_value` freezes it
    again, as tuples, for a holder's ledger). The keys are `Faction`'s fields, which `faction_q.py`
    checks against `rosters.yaml: record_kinds` at import. No date is written into it: the
    document-side date proposal 14 asks for (*"dated"*) has no key -- `at` is a PLACE in every kind
    that has it -- and is `H-169`'s; a holder's belief carries its own `when`.
    WHERE IT IS DRAWN UP -- where the surveyor stands, `world_q.place_of(actor)`, the one owner of
    *the rung a thing is at* (`give`'s reading of the same person). ⚠ NOT `create_record`'s default,
    the actor's own id, which r2 `02` §A.4 records as a defect; that default is kept only for an actor
    standing nowhere, where there is no rung to name.

    DECLINES (`NO_CHANGE` -> `survey.refused`, the `write` clause): the subject coheres under no single
    faction -- a person committed to none or to two, a rung nobody up its chain holds (or whose holder
    coheres under none), a site, an office, a document, an unrostered Proposition. The cell has already
    asked that the surveyor has heard of the subject (`own_ledger`).

    ⚠ WHAT THIS DOES NOT BUILD, each registered (`H-169`): proposal 14.1's bound -- *what the sheet
    can contain is bounded by who you have* (the seats you have filled) -- so every survey is
    complete and exact, and anyone may commission one; `destroy_record` declines for every actor
    (`H-75`), so no act burns one. (A false sheet is `_eff_forge`'s, below, since v9 IN-45.)

    G3 -- THE `hold` IS THE SURVEYOR'S OWN, `T-m`, exactly `create_record`'s. G4 -- WHAT IT NAMES: THE
    RECORD, whole, earning `faction.surveyed`; a new id always moves (absent -> present)."""
    return _mint_sheet(w, a, res=res)


def _mint_sheet(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """THE BODY `survey` MINTS A SHEET WITH: the resolved sheet (`NO_CHANGE` where the subject coheres under no faction), minted through `_mint_document` where the maker stands.
    A share short of whole (`Partial`, v12 B26.08) draws up a THIN SHEET -- the faction and its head, the lists of who it has, what it holds and what it seats left empty (the key set stays exact).
    (v12 B26.09: `forge` no longer shares this body; it copies a held paper, `_eff_forge`.) `"hold"` still opens inside `_mint_document`, so the opener derivation reaches it."""
    sheet = _resolved_sheet(w, a)
    if sheet is None:
        return NO_CHANGE
    if task_share(None if res is None else res.degree) < 1:       # v12 B26.08
        for key in _THIN_SHEET_LISTS:
            sheet[key] = []
    return _mint_document(w, a, faction_q.SHEET_KIND, sheet, place_of(w, a.actor) or a.actor)


#: THE SHEET KEYS A THIN SURVEY LEAVES EMPTY (B26.08): `Faction`'s three lists; `proposition` and `head` are what the surveyor names it by.
_THIN_SHEET_LISTS = ("members", "holdings", "seats")


def _resolved_sheet(w: "World", a: "Act") -> Optional[dict]:
    """WHAT A SHEET ON THE ACT'S `subject` SAYS TODAY -- `faction_q.resolve`'s view of the one faction
    the subject coheres under, as a fresh mapping (`asdict`), or `None` when it coheres under none.
    `survey` mints it as it is. (`forge` no longer reads it, v12 B26.09: it copies a held paper.)

    WHICH FACTION: `world_q.faction_of`, the one dispatch by the subject's class (`World.class_of`):
      * a RUNG -- `holder_faction_of`, *who holds this valley*: the faction of the holder of the
        nearest held rung at or above it (`ancestry`), `None` where nobody up the chain holds or the
        holder coheres under no single faction. v9 IN-12 `survey` + Rung (H-169 limit 6).
      * anything else -- `faction_holding`: a faction's own Proposition answers for itself, a person
        for the one faction he is committed to.
    A dead man's rung leaves with him (`World.remove_person`), so `class_of` answers `None` and the
    sheet declines."""
    subject = _operand(a, "subject")
    prop = faction_of(w, subject)
    return None if prop is None else asdict(faction_q.resolve(w, prop))


@effect_for("forge")
def _eff_forge(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """FORGERIES (ED-FA-0160): A LETTER THAT SAYS WHAT SERVES ITS FORGER, in the hand of whoever wrote the paper he copies (`issuer_of` the act's `subject`): an `account` of the act's `to`, saying the
    act's `said` (`person_q.words_worth_forging`), made for the act's `show`. Whoever reads it may believe it (`loop/witness.py`).
    Declined, beyond what every forgery is, where nobody or the forger wrote the copied paper, or the one it is made for, who knows their own hand.

    An act carrying no `said` (built by hand; the realm forms none) makes the older forgery, below.

    v12 B26.09 (`14_VERBS_MATERIAL_D` §3) -- A FALSE COPY OF A PAPER THE FORGER HOLDS: the exemplar (the act's `subject`) copied whole, its one key `rosters.yaml: forged_key` names set to
    the act's `to` (the person the false paper names -- a sheet's `head`, a writ's, petition's, account's or case file's `terms`), and the copy minted through `_mint_document`, the one mint, as a Record of
    the exemplar's own kind, in the forger's hand, carrying the band's `rosters.yaml: forge_quality` (an examination's roll reads it as its obstacle, `seam/wrappers/sigma.py::contest_input`;
    a better forgery is harder to find). The rest is TRUE AT THE MOMENT OF COPYING: a forgery a reader could check against the world on every key but one is the convincing kind. The copy winds no
    stage -- a forged paper keeps no clock -- and is no docket item's file (`case_file_of` names only what `open_case` minted).
    [ASSUMPTION; medium; Jordan to correct; revert: v9 IN-45's sheet-only body (the forger as head) and the case-file branch of v12 B24a.05.]

    DECLINES (`NO_CHANGE` -> `forge.refused`, the `write` clause): the exemplar is gone, is not a Record of a forgeable kind (`rosters.yaml: forgeable_kinds`), is not on the forger's own live `hold` (the cell's
    `held_by` asks it first; a hand-built act may skip the cell), or `to` already is the value of the key -- a copy that lies about nothing is no forgery. A band with no `forge_quality` row (Failure) makes no paper.

    ⚠ A HOLDER STILL CANNOT TELL IT: *"a forged writ and a genuine writ are indistinguishable in every executor's ledger -- by construction, not by a flag"* (r2 `02` §A.15), so the content deposit
    (`loop/witness.py`) hands a holder the same claim either way; what the forgery does downstream is its false key and how hard it is to find out. The forger holds it, so he is its first holder and the
    deposit hands him what it says (no attribution, r2 §A.9). G3 -- THE FORGER'S OWN `hold`, `T-m`. G4 -- WHAT IT NAMES: THE RECORD, whole, earning `record.forged`; a new id always moves."""
    rec = w.records.get(_operand(a, "subject"))
    to = _operand(a, "to")
    if (rec is None or rec.kind not in FORGEABLE_KINDS or not isinstance(rec.subject_matter, dict) or to is None
            or not any(t.subject == a.actor and t.object == rec.id and t.kind == "hold" and t.live for t in w.tenures)):
        return NO_CHANGE
    said = a.payload.get(SAID_KEY)
    if isinstance(said, Said):      # FORGERIES: a letter that says what serves him, in the hand of whoever wrote the paper he copies
        quality, held = forge_quality_at(None if res is None else res.degree), rec.subject_matter.get(ACCOUNT_SAID_KEY)
        # a forged letter's hand is its feigned writer's: who truly made it is nobody's to know by it
        writer = held["chain"][-1] if world_q.forged(w, rec.id) and isinstance(held, dict) and held.get("chain") else world_q.issuer_of(w, rec.id)
        if quality is None or writer in (None, a.actor, a.payload.get(SHOWN_KEY)):
            return NO_CHANGE
        return _mint_document(w, a, ACCOUNT_KIND, {**_content_of(a, ACCOUNT_KIND), "terms": to, ACCOUNT_SAID_KEY: said._replace(chain=(writer,))._asdict()}, rec.rung, forgery_quality=quality, stages=[])
    key = FORGED_KEY[rec.kind]
    if _as_ids(rec.subject_matter.get(key)) == _as_ids(to):
        return NO_CHANGE
    quality = forge_quality_at(None if res is None else res.degree)
    if quality is None:
        return NO_CHANGE
    return _mint_document(w, a, rec.kind, {**deepcopy(rec.subject_matter), key: to}, rec.rung, forgery_quality=quality, stages=[])


def _as_ids(v) -> tuple:
    """A content value as a tuple of ids, so a stored addressee LIST and a bare id compare as the same person (`_addressed`'s shape)."""
    return tuple(v) if isinstance(v, (list, tuple)) else (v,)


# The kind each half of `give` earns: the `give` row's `emits:` in its declared order (`verb_table.yaml`,
# Record then Rung), read off the table so neither kind is spelt here -- `_SEIZED_RECORD`'s shape. B28.02: the row is band-keyed, so the
# pair is the Success band's, and the protest the one kind Partial adds to it.
_GIVE_TAKES, _GIVE_PROTESTED, _GIVE_WARMED = DEGREE_LABEL[Degree.SUCCESS], DEGREE_LABEL[Degree.PARTIAL], DEGREE_LABEL[Degree.OVERWHELMING]
_GIVEN_RECORD, _GIVEN_RUNG = VERB_TABLE["give"].emits_at(_GIVE_TAKES)
(_PROTESTED,) = tuple(k for k in VERB_TABLE["give"].emits_at(_GIVE_PROTESTED) if k not in (_GIVEN_RECORD, _GIVEN_RUNG))
# B28.02 (S1-B §1): THE ROW AN OVERWHELMING HAND-OVER LEAVES IN THE RECEIVER TOWARD THE GIVER, `(referent, valence, weight)` (`person_q.stance_toward`'s row):
# "+1", one step of valence at one of weight -- 1 of `STANCE_MAX` [ASSUMPTION; medium; Jordan to correct -- basis: S1-B says "+1 stance row" and names no weight;
# revert: no row].
_WARMED_VALENCE, _WARMED_WEIGHT = 1.0, 1.0
# B26.01 (R-19-11): THE ROW A PRESS LEAVES IN THE QUESTIONED MAN TOWARD THE QUESTIONER (`_press_cost`), the same shape: one step of valence down at one of weight
# [ASSUMPTION; medium; Jordan to correct; revert: `_press_cost` returns `None`].
_PRESSED_VALENCE, _PRESSED_WEIGHT = -1.0, 1.0


@effect_for("give")
def _eff_give(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """Plan position 16 (`H-84`): the actor's `hold` on the Record ENDS and the receiver's OPENS, in
    ONE write -- the first verb that moves a Record to another person.

    CLOSE, THEN OPEN, INSIDE ONE `apply`, AND THE ORDER IS THE GATE'S CONDITION RATHER THAN THIS
    BODY'S DISCIPLINE. The giver's close is `T-m`; the receiver's open is admitted only under the
    `handover` basis (`state/gate.py::tenure_write_basis`), which requires the actor to have ended
    their own live `hold` on the same object in the SAME write. So a `give` that forgot the release
    is `NotYours` with both edges put back -- `hold_force` never sees two holders -- and one that
    released in an earlier write finds no licence in this one.

    WHICH EDGE CLOSES: the ONE live `hold` on the Record, read through `hold_force` (the owner of
    *who holds this*, which raises on two rather than choosing), and only if it is the ACTOR's --
    `_eff_confer` closes every hold on its object because a conferral displaces the incumbent;
    a gift displaces nobody but the giver, and closing another person's edge here would be
    refused by the gate anyway. Anything else declines (`NO_CHANGE` -> `give.refused`). Whether the
    receiver may be given it at all is asked first and not twice: a person standing here is the
    row's typed cell (`with`, plan position `14`, which retired `_req_give`), and not the giver is
    the fold's `counterparty` clause.

    v9 IN-12 (`give` + Rung, #453 §9.6): THE OBJECT MAY BE A RUNG -- a CESSION, the one consensual route by
    which title moves. Same two-hold write, same gate basis (`handover` is general over every non-seat
    `hold`); the kind earned is `rung.ceded` there and `record.given` for a Record. A rung whose `hold` the
    actor does not carry (nobody holds it, or somebody else does) declines, as a Record does.

    G4 -- WHAT IT NAMES: the two edges, OPENED FIRST as `_eff_confer` names them. Both are `edge`
    subjects the tenure diff judges, and both earn the object's kind (`record.given`, or `rung.ceded`). The receipts
    therefore name TENURES, not the Record -- `_eff_confer`'s lesson on what a receipt may assert --
    and every reader that wants the Record goes through `epistemic._public_edge_ends`, which is
    `claim_subjects`' and `seen_subject`'s route and, since this position, WITNESS's deposit rule's.

    THE RECEIVER'S EDGE ID carries the act (`hold:<record>:<act>`): a Record handed A -> B -> A
    inside one tick would otherwise re-mint A's first `hold` id, and two Tenures sharing an id is
    what `World._tenure_changes` tolerates rather than wants."""
    rid, to = _operand(a, "subject"), _operand(a, "to")
    # B28.02 (S1-B §1): THE HAND-OVER IS DRAWN (`contests: "a standing"`, against `to`). Failure never reaches this body (the row writes nothing there, and the fold
    # emits the band's `give.declined`: the receiver declined it); every other band takes. An undrawn act (no `res`: a hand-built fold) takes as before.
    band = None if res is None else res.degree
    # v9 IN-12 (`give` + Rung, #453 §9.6): THE OBJECT IS A RECORD OR A RUNG, and the cell no longer says
    # which (the grammar has no disjunction), so the kind is asked HERE. Anything else -- a seat, a person
    # -- declines (`NO_CHANGE` -> `give.refused`); the gate's `handover` would refuse a seat regardless.
    # The kind earned follows the object: a ceded rung publishes `rung.ceded`, never `record.given`.
    if rid in w.records:
        earns = _GIVEN_RECORD
    elif rid in w.rungs:
        earns = _GIVEN_RUNG
    else:
        return NO_CHANGE
    held = hold_force(w, rid)
    if held is None or held.subject != a.actor:
        return NO_CHANGE
    nt = Tenure(H(w.world_seed, w.tick, to, f"hold:{rid}:{a.id}"), to, rid, "hold", since=w.tick)
    # B28.02: a Partial hand-over is taken over the receiver's protest -- the edges earn the protest beside the gift, so its Event names the Record too
    # (a reluctance deed WITNESS deposits to whoever stood by); an Overwhelming one leaves him a +1 row toward the giver (`Person.stance`, his own field).
    earned = (earns, _PROTESTED) if band == _GIVE_PROTESTED and earns == _GIVEN_RECORD else earns
    receiver = w.persons.get(to) if band == _GIVE_WARMED and to != a.actor else None
    subjects = (Subject.edge(nt, earned), Subject.edge(held, earned))
    if receiver is not None:
        subjects += (Subject.entity("persons", to, fields=("stance",), earns=earns),)
    # B28.06 step 3 (S1-D §3): A CHALLENGE HANDED TO ITS ADDRESSEE IS SERVED ON HIM, AND ITS ANSWER WINDOW IS WOUND HERE -- one clock stage
    # `(served tick + challenge_answer_ticks, world_q.ANSWER_STAGE, this act)`, the served tick his first service (`served_at`; this hand-over's tick where
    # none came before), once per challenge. MATTER ripens it at its due tick and WITNESS then asks `challenge_declined_by`, so a challenge served after
    # its mint's own stages ripened still reads declined. R05.del/1 (ED-IN-0453) left `(Record, stages)` no kind, so the subject earns the hand-over's own
    # kind (`earns`, `record.given`), as the receiver's stance subject above does and `_eff_determine`'s case file earns its act's: the window rides the
    # gift's Event, which already names this Record. LIMIT, stated: a REFUSED tender (Failure) writes nothing and winds no window.
    rec = w.records.get(rid)
    window = None
    # v16 R04.c3 B28.33 (CR-61): A CITATION HANDED TO ITS PARTY IS SERVED THE SAME WAY, and its window wound the same (`world_q.citation_lapsed_by` reads it).
    if (rec is not None and (rec.kind == CHALLENGE_KIND or is_citation(w, rec)) and to in addressees_of(rec.subject_matter)
            and not any(is_clock_stage(st) and st[1] == ANSWER_STAGE for st in rec.stages)):
        at = served_at(w, rid, to)
        window = [*rec.stages, ((w.tick if at is None else at) + w.fixtures.get("challenge_answer_ticks"), ANSWER_STAGE, a.id)]
        subjects += (Subject.entity("records", rid, earns=earns, fields=("stages",)),)

    def perform() -> None:
        held.until = w.tick                # the giver's release, FIRST
        w.add_tenure(nt)                   # then the receiver's hold
        if receiver is not None:
            receiver.stance = list(receiver.stance or []) + [(a.actor, _WARMED_VALENCE, _WARMED_WEIGHT)]
        if window is not None:
            rec.stages = window
    return Change(subjects, perform)


# WHICH RECORD KIND IS A WARRANT FOR A VERB, and WHICH OF ITS CONTENT KEYS NAMES WHAT IT AUTHORIZES: the kind is `data/verbs.py::WARRANT_SOURCED`'s
# (`rosters.yaml: warrant_sourced`, the one loader both the person side and `world_q.warrants_for` import), the key `person_q.ABOUT_KEYS`' (the one
# owner of "what a document is about"), never spelt here. v9 IN-12 step 5: `arrest` reads the same map as `seize`; B29.01: the one reading is
# `world_q.warrants_for`, the Records the actor HOLDS naming it or that are ADDRESSED TO HIM and heard of (`14_VERBS_PHYSICAL_A_custody_and_force` A1).
def _held_warrant_names(w: "World", actor: str, rid: str) -> bool:
    """DOES A WARRANT THE ACTOR HOLDS, OR ONE ADDRESSED TO HIM THAT HE HAS HEARD OF, NAME RECORD `rid` -- OR THE PERSON WHO HOLDS IT (`hold_force`)? -- `seize`'s
    licence (IN-12 step 6; v12 B26.11, `14_VERBS_MATERIAL_D` §6: a warrant on a man reaches his papers [ASSUMPTION; medium; Jordan to correct; revert: the
    Record alone]), read through `warrants_for`, the one reading `arrest` shares (`14_VERBS_PHYSICAL_A_custody_and_force` A1)."""
    held = hold_force(w, rid)
    return bool(warrants_for(w, actor, rid, "seize")) or (held is not None and bool(warrants_for(w, actor, held.subject, "seize")))


# The kind each half earns: the `seize` row's Success band in its declared order (`verb_table.yaml`, Record
# then Rung), read off the table so neither kind is spelt here. B26.11: the row is band-keyed (`give`'s shape, B28.02), and
# the Overwhelming band is the one whose taking names the holder's other papers (`_eff_seize`).
_SEIZE_TAKES, _SEIZE_CLEAN = DEGREE_LABEL[Degree.SUCCESS], DEGREE_LABEL[Degree.OVERWHELMING]
_SEIZED_RECORD, _SEIZED_RUNG = VERB_TABLE["seize"].emits_at(_SEIZE_TAKES)[:2]


def _take_hold(w: "World", a: "Act", obj: str, held: Optional[Tenure], earns: str,
               to: Optional[str] = None, seats: tuple = ()) -> Change:
    """THE TAIL BOTH HALVES OF `seize` SHARE, AND `surrender`'S (CP-T04-07): the actor -- or `to`, when a cession names the
    one who receives it -- OPENS a `hold` on `obj`, and the `hold` it
    displaces (`held`, or `None` when nobody held it) CLOSES, in ONE write, and so does the live `hold` of each
    `(office, hold)` in `seats` (B23.02: the seats anchored on a seized place, `seats_on`; empty for a Record and a cession).
    THE NEW EDGE'S ID carries the act (`hold:<obj>:<act>`), `_eff_give`'s salting. G4 -- WHAT IT NAMES: the opened edge
    first, then the displaced one and the seats' holds, every one earning `earns`. The closes are written FIRST, then the open.
    ⚠ THE `Tenure` KIND IS A STRING LITERAL HERE ON PURPOSE, NOT A PARAMETER: `data/verbs.py::
    _derive_openers_from_effects` reads which verb opens which kind off that literal, walking same-file
    helpers from the registered effect, so `seize` stays a `hold` opener through this helper (the
    `_eff_commit` note below records what a parameterised kind did to the walk)."""
    taker = a.actor if to is None else to
    nt = Tenure(H(w.world_seed, w.tick, taker, f"hold:{obj}:{a.id}"), taker, obj, "hold", since=w.tick)

    def perform() -> None:
        if held is not None:
            held.until = w.tick            # the dispossessed holder's hold, FIRST
        for _, sat in seats:
            sat.until = w.tick             # the seats the place carries, with it
        w.add_tenure(nt)                   # then the seizer's
    return Change(tuple(Subject.edge(e, earns=earns) for e in (nt, held, *(t for _, t in seats)) if e is not None), perform)


@effect_for("seize")
def _eff_seize(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """v9 IN-12 step 6 (#453 §10.4, the `seize` row), THE RECORD HALF: the previous holder's `hold` on a
    Record ENDS and the actor's OPENS, in ONE write, WITHOUT the holder's consent -- `give`'s body, the
    one other verb that moves a Record, with the licence that `give` takes from the giver's own edge
    replaced by a warrant and a seat.

    WHAT LICENSES IT, IN THE ORDER IT IS ASKED, each one owner of its rule: (1) the Record exists and
    one other person holds it (`hold_force`, the owner of *who holds this*); (2) the actor HOLDS, OR HAS HEARD OF AS ADDRESSED TO HIM, A
    WARRANT NAMING IT (`_held_warrant_names`) -- the effect's, because it is a Record's content;
    (3) the exercised seat may seize from that holder (`may_seize`, the gate's own predicate, so an act
    the precondition admitted is never killed at the gate by a disagreement about the holder's home).
    Anything else declines (`NO_CHANGE` -> `seize.refused`). A Record the actor already holds, or that
    nobody holds, moves nothing.

    THE GATE: the close is `seizure` (`state/gate.py`), the open is `T-m` (the actor opening a non-seat
    `hold` for himself). A SEAT IS NEVER SEIZED: the gate's `seizure` clause admits only a Record or a
    Rung, so a hand-built act that skipped the precondition is `NotYours`, not a taking. ⚠ SINCE v9
    IN-13 the row's `existence` conjunct is gone (the object widened to a Rung, `verb_table.yaml`'s
    `requires_typed_note`): an Office has no place, so the `authority` conjunct refuses it first
    (`seize.unauthorized`); planted past it, a seat is no Record and no settlement and `_seize_rung`
    declines it; and the gate still admits neither half on an Office. A subject that is no Record goes
    to `_seize_rung`, the Rung half.

    G4 -- WHAT IT NAMES: the two edges, the opened one first as `_eff_give` and `_eff_confer` name
    theirs; both earn the Record half's kind, `record.seized` (the Rung half earns `rung.seized`). The receipts name TENURES, not the Record.
    THE NEW EDGE'S ID carries the act (`hold:<record>:<act>`), `_eff_give`'s salting, so a Record taken
    and taken back inside one tick does not re-mint the first `hold` id."""
    rid = _operand(a, "subject")
    if rid not in w.records:
        return _seize_rung(w, a, rid)
    held = hold_force(w, rid)
    if held is None or held.subject == a.actor:
        return NO_CHANGE
    if not _held_warrant_names(w, a.actor, rid) or not may_seize(w, a.actor, a.via, held.subject):
        return NO_CHANGE
    taken = _take_hold(w, a, rid, held, _SEIZED_RECORD)
    if res is None or res.degree != _SEIZE_CLEAN:
        return taken
    # B26.11 (`14_VERBS_MATERIAL_D` §6 step 5 [ASSUMPTION; medium; Jordan to correct; revert: return `taken`]): AN OVERWHELMING TAKING TURNS UP THE HOLDER'S OTHER PAPERS -- one
    # `held_by` Observation per other Record the dispossessed man holds, riding the opened edge, so whoever witnesses the seizure holds where they lie (WITNESS's mode).
    others = tuple(Observation(t.object, "held_by", held.subject) for t in w.tenures
                   if t.kind == "hold" and t.live and t.subject == held.subject and t.object in w.records and t.object != rid)
    if not others:
        return taken
    first, *rest = taken.subjects
    return Change((replace(first, observed=tuple(first.observed) + others), *rest), taken.apply)


def _seize_rung(w: "World", a: "Act", rid: str) -> Change:
    """v9 IN-13 (#453 §10.4 step 8), `seize`'S RUNG HALF: the actor opens a `hold` on an OCCUPIED
    SETTLEMENT, and whatever `hold` it already carries closes -- the town's one hold, written on its land where the two are one place (`world_q.hold_rung`)
    (#453 §9.1: a hold on the settlement itself shadows a territory hold in
    `holder_faction_of`'s walk). The ROW is keyed as IN-12 step 6; the halves split HERE, on
    what the subject is (a Record, or not), and share the gate's `seizure` basis for the closure and
    `T-m` for the opening.

    WHO MAY SEIZE: with no hold on the town, the seat's authority comes only from the fold's precondition
    (eligibility `remit:issue` via `seat_hold`, plus the `authority` purview conjunct); the Record half
    calls `may_seize` in the effect, so the gate does not later refuse an act the precondition admitted.

    THE LICENCE IS OCCUPATION, read at the effect as `raze`'s will be (#453 §10.4 steps 8 and 11): the
    exercised seat's FACTION (`faction_prop_id` of its display faction) `mustered` at the settlement
    (`world_q.mustered`, the one query of who stands there), the settlement held by ANOTHER faction or by
    nobody (`holder_faction_of`). It asks nothing of the defenders AFTER A WON FIELD: an opposed `Won` that removed nobody still
    leaves the attacker mustered there, so the seizure is admitted (#453 exit (vii)); a held TOWN taken with no field won this season goes to the
    strictly larger party (`occupying_faction`, B21b.04, CP-T09-04 (b)). DECLINES
    (`NO_CHANGE` -> `seize.refused`, the `write` clause), each one change from an admitted seizure:
      * the subject is not a Rung of a `march_target_kinds` kind (a seat, a person's own rung, a
        hearth; a territory IS one since ED-IN-0306 phase 4) [ASSUMPTION; medium; Jordan to correct: occupation is defined at the
        places a march arrives at; revert: any Rung kind, the licence still occupation];
      * the actor is not committed to the seat's faction (`faction_holding`; the title written is his own
        hold) [ASSUMPTION; medium; Jordan to correct; revert: drop the decline];
      * the seat's faction does not occupy it (`world_q.occupies`: mustered beneath a settlement, standing AT a
        territory, or holding the territory a settlement is held through);
      * the seat's own faction already holds it (nothing to take). A PLACE NOBODY HOLDS IS NO LONGER A
        DECLINE (`09_WR_world_motion` edit 2; it was H-166's *who holds an unheld place is unruled*): occupation
        alone licenses it, `occupying_faction(..., unheld=True)`, the one place the unheld admission lives
        (`raze` keeps its decline, the helper's default). With no hold to close the write is the opening alone,
        `T-m`; `held` is `None` and `_take_hold` closes nothing;
      * the actor already holds it, or the closure's holder is one the seat may not seize from
        (`may_seize` with the rung as the place, so an act the precondition admitted is never killed
        at the gate; asked only when `hold_force` returns a holder to seize from).
    ⚠ THE RUNG HALF'S FORMATION AND EXECUTION LICENCES DIFFER: it forms person-side wherever a held
    warrant's (`is_warrant`) `terms` names the rung (`rosters.yaml: warrant_sourced`; `test_season_shape.py` plants
    one on a hearth), but at the effect it licenses on OCCUPATION, not on the warrant. No computed source
    of such a warrant has been measured -- a named residue, not a wiring gap in this effect."""
    mine = occupying_faction(w, a.via, rid, unheld=True)
    if mine is None or not may_take_in_person(w, a.via, a.actor, rid):
        return NO_CHANGE
    # The title written is the ACTOR'S OWN hold, and a hold coheres under the faction its holder is
    # committed to (`faction_holding`; `None` for no commit or two): an actor not committed to the seat's
    # faction would take the town for a faction that is not his [ASSUMPTION; medium; Jordan to correct;
    # revert: drop the decline].
    if faction_holding(w, a.actor) != mine:
        return NO_CHANGE
    land = hold_rung(w, rid)          # a town is taken with its land, on the one hold the place has
    held = hold_force(w, land)
    if held is not None and (held.subject == a.actor
                             or not may_seize(w, a.actor, a.via, held.subject, land)):
        return NO_CHANGE
    seats = tuple(x for r in dict.fromkeys((land, rid)) for x in seats_on(w, r, holder_faction_of(w, land)))          # the town's seats and the land's
    return _take_hold(w, a, land, held, _SEIZED_RUNG, seats=seats)


# B23.04: the kind a resisted seizure earns, `seize_place`'s Partial band read off its row (never spelt here).
_SEIZE_RESISTED, = VERB_TABLE["seize_place"].emits_by_degree[DEGREE_LABEL[Degree.PARTIAL]]


@effect_for("seize_place")
def _eff_seize_place(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """B23.04 (MAT-D §6, the Rung half; A-58, A-66): A SEAT TAKES THE PLACE ITS FACTION OCCUPIES, ONE DRAW OVER FOUR BANDS (`contests: "a task"`, `raze`'s shape). At
    Overwhelming and Success (and a flat fold, `res` None) it is `_seize_rung`, the one tail: the seizer's `hold` opens, the holder's closes, and each seat
    anchored on the place itself whose row carries `revocation: holder_of_rung` closes with it (`seats_on`, B23.02; the seats stand vacant; a seat on a rung beneath is not carried). At Partial each garrison Site of the place
    (`world_q.garrison_sites`, the one owner) falls by `_fall` (`raze`'s Partial; `_fall` already scales by the band), on the licence its Success would pass
    (`place_seizable_by`: an occupier the seat's purview does not carry to a place's own hold is refused title, so it damages nothing either): the place resisted. Failure is the fold's (`seize.resisted`, no Change). A place the seat's faction holds is declined, as `_seize_rung` declines it."""
    rid = _operand(a, "subject")
    if res is None or res.degree != DEGREE_LABEL[Degree.PARTIAL]:
        return _seize_rung(w, a, rid)
    if place_seizable_by(w, a.via, rid) is None or not may_take_in_person(w, a.via, a.actor, rid):
        return NO_CHANGE
    falls = [(s, n) for s in garrison_sites(w, rid) if (n := _fall(w, s, res)) > 0]
    if not falls:
        return NO_CHANGE

    def perform() -> None:
        for s, n in falls:
            s.condition = max(0, s.condition - n)
    return Change(tuple(Subject.entity("sites", s.id, earns=_SEIZE_RESISTED, fields=("condition",)) for s, _ in falls), perform)


_SURRENDERED = VERB_TABLE["surrender"].emits[0]


@effect_for("surrender")
def _eff_surrender(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """v11 CP-T04-07 (B10-12; AM-C-12 REPAIR): THE HOLDER YIELDS A THREATENED SETTLEMENT ON TERMS, or (v19) one another power has demanded of them. A `hold` on the place OPENS
    to the person who pressed the siege, and the yielding seat's live `hold` on it, if any, CLOSES, in ONE write
    (`_take_hold`, `seize`'s pair, `to` naming the receiver). Nobody is fought: no body, no stance and no leg is written, and
    `holder_faction_of(subject)` is afterwards the receiver's faction, so a pending march resolves `Unopposed` by
    `sides_of`'s own rule. Emits `place.surrendered`, a cession under arms, distinct from `rung.seized`.

    WHAT LICENSES IT, IN THE ORDER IT IS ASKED, each one owner of its rule: (1) the subject is a settlement (a
    `subtree_occupation_kinds` Rung) that somebody holds (`holder_faction_of`; H-166: an unheld place is unruled); (2) a
    siege of it was pressed and still stands (`world_q.siege_pressed_by`), and the act that pressed it is the RECEIVER's -- a
    living person committed to a faction other than the holder's; (3) THE CESSION BASIS'S PREDICATE (`may_cede`, `may_warrant`'s
    shape, asked in the effect as `_eff_arrest` asks it -- no new `requires` stem, `data/requires.py` has none for a seat's faction): the seat the actor exercises
    (`a.via`) BELONGS TO `holder_faction_of(subject)`, with the purview and the grant; (4) the yielding hold, if the place
    is held directly, is one the same seat may close (`may_cede` with `yielder`; a hold the actor owns himself is his
    to release). Anything else declines (`NO_CHANGE` -> `surrender.refused`, the `write` clause): THE COST, STATED,
    is that Candidates form and are refused for seats of the wrong faction.

    THE GATE: `cession` (`state/gate.py`) -- the receiver's opening and the yielder's closure each. `data/verbs.py::
    _derive_openers_from_effects` reads this effect a `hold` opener through `_take_hold`'s literal.
    G4 -- WHAT IT NAMES: the two edges, `_take_hold`'s, both earning `place.surrendered`."""
    rid = _operand(a, "subject")
    rung = w.rungs.get(rid)
    if rung is None or rung.kind not in SUBTREE_OCCUPATION_KINDS:
        return NO_CHANGE
    holder = holder_faction_of(w, rid)
    threat = siege_pressed_by(w, rid)
    asked = world_q.demands_on(w, w.persons[a.actor]).get(rid)      # v19 WAR AND PEACE: or a power that has demanded it; a siege comes first
    if holder is None or (threat is None and asked is None):
        return NO_CHANGE
    receiver = threat.actor if threat is not None else asked
    rfac = faction_holding(w, receiver)
    if receiver not in w.persons or rfac is None or rfac == holder or receiver == a.actor:
        return NO_CHANGE
    land = hold_rung(w, rid)
    if not may_cede(w, a.actor, a.via, land, to=receiver, holder_faction=holder):
        return NO_CHANGE
    held = hold_force(w, land)
    if held is not None and held.subject != a.actor and not may_cede(
            w, a.actor, a.via, land, yielder=held.subject, holder_faction=holder):
        return NO_CHANGE
    return _take_hold(w, a, land, held, _SURRENDERED, to=receiver)


@effect_for("arrest")
def _eff_arrest(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """v9 IN-12 step 5 (#453 §9.1, the `arrest` row): A `detain` EDGE OPENS, the prisoner (the act's
    `subject`) -> THE SEAT THAT ISSUED THE WARRANT the actor holds, or has heard of as addressed to him, naming him (`issuing_seat`, K-17/K-52):
    the enforcement seat (`Act.via`) acts but does not own the custody, so the issuing seat's bench is
    who may `pardon` it (`state/gate.py`'s `determination` closes a restraint only through the seat that
    is its object). The row is contested (`a standing`); the fold calls this body on `Overwhelming`,
    `Success` and `Partial` only, each opening the same edge (#453: no degraded magnitude for an edge).

    WHAT LICENSES IT, IN THE ORDER IT IS ASKED, each one owner of its rule: (1) the subject is a person
    and not already in custody (`world_q.restrained`, the restraint's one read -- one live `detain` per
    prisoner, #453 §8.1 Custody [ASSUMPTION; medium; Jordan to correct; revert: a second bench's
    warrant opens a second custody, "relaxation to the secular arm"]); (2) the actor HOLDS A WARRANT
    NAMING HIM, held or addressed to him and heard of (`world_q.warrants_for`, `seize`'s reading; `14_VERBS_PHYSICAL_A_custody_and_force` A1); (3) the warrant's issuing seat is readable
    (`issuing_seat`) AND ITS LIVE HOLDER COULD CLOSE THE CUSTODY (`may_determine` over the prisoner,
    the gate's own predicate for `determination`, which `pardon` closes under): a custody is opened only
    on a seat whose bench could `pardon` it, so a warrant from an issue-only seat, or from a seat whose
    ground does not hold the prisoner, opens nothing
    [ASSUMPTION; medium; Jordan to correct; revert: arrest opens a custody on any issuing seat and a
    custody nothing can close is a recorded limit]; (4) the exercised seat may take him (`may_warrant`,
    the gate's own predicate, so an act the precondition admitted is never killed at the gate). Anything
    else declines (`NO_CHANGE` -> `arrest.refused`, the `write` clause). Several warrants: the first (those he holds in
    tenure order, then those addressed to him by id) whose issuing seat is readable and could close it.

    THE GATE: `warrant` (`state/gate.py`: an opened `detain` whose object is a seat, owned by another
    person, by a seat granted `WARRANT_ACT` whose purview reaches his home). The kind is a LITERAL so
    `data/verbs.py::_derive_openers_from_effects` reads `arrest` as a `detain` opener.
    G4 -- WHAT IT NAMES: the edge, which always moves (absent -> present)."""
    prisoner = _operand(a, "subject")
    # v17 M.D1: nobody is met on a road: a man in no place is taken by no one.
    if prisoner not in w.persons or prisoner == a.actor or restrained(w, prisoner, DETAIN_KIND) or place_of(w, prisoner) is None:
        return NO_CHANGE
    seat = _warrant_custody_seat(w, a.actor, prisoner, a.verb)
    if seat is None or not may_warrant(w, a.actor, a.via, prisoner):
        return NO_CHANGE
    nt = Tenure(H(w.world_seed, w.tick, prisoner, f"detain:{seat}:{a.id}"), prisoner, seat, "detain",
                since=w.tick)
    return Change((Subject.edge(nt),), lambda: w.add_tenure(nt))


@effect_for("destroy_record")
def _eff_destroy_record(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """§E3: writes `(Record, exists)`. The Record goes, and every `hold` on it ends -- S15.3's
    rule that a tenure dies THROUGH the death of what it is over, never beside it.

    G4 -- WHAT IT NAMES: THE RECORD, whose existence is the whole of the declared write; it always
    moves (present -> absent), so a destruction that finds its record is never a no-op and one that
    does not declines (`NO_CHANGE` -> `destroy.refused`, as the old `None` did). The closed holds
    are the cascade -- F3 admits each as `destroy's cascade` because this same write removed the
    id -- and are not named, as they were never reported.

    v9 IN-26 (BOUND-PAPER, `A-13`): THE RECORD IS THE BOUND `subject` -- the row's typed cell binds it
    (`existence` kind `Record`, `held_by` the actor) and a computed Candidate carries it; the `record`
    payload key this read before no Candidate carried, so it is gone rather than kept as a second
    spelling. It is the SINK for paper the verb-coverage survey found none for: a holder burns what he holds. Whether anybody FORMS it is `opening_set`'s
    (the `Damning` class, v12 B26.10: a paper he holds that names him), never this body's; whether it is SEEN is the row's draw (`contests: "a task"`:
    Partial and Failure emit `destroy.seen`, Failure writes nothing so this body is not run). A Proposition
    is never a subject here: §14 makes it undestroyable, and the cell's `existence` conjunct refuses
    one before this runs."""
    d = a.payload if isinstance(a.payload, dict) else {}
    rid = d.get("subject")
    if rid is None or rid not in w.records:
        return NO_CHANGE

    def perform() -> None:
        del w.records[rid]
        for t in w.tenures:
            if t.object == rid and t.live:
                t.until = w.tick
    return Change((Subject.entity("records", rid),), perform)


def _held_cites(w: "World", actor: str, cites) -> "tuple | None":
    """THE IDS AN `utter` CITES -- the act's `cites` in the order given, `()` for an act that cites none, and `None` (the
    act is refused) when any one is not HELD by the utterer at the act: a claim id is held when it is in his OWN ledger (`Claim.id`, §20: nobody else's), a
    Record id (or any object) when he owns a live `hold` Tenure on it. HELD, NEVER TRUE (`OwnLedger`'s reading, `T3`): a mistaken or lying ledger cites
    what it holds. A `cites` that is no list or tuple of ids is refused, not split into characters. [ASSUMPTION; medium; Jordan to correct; revert: `tuple(cites)`
    unchecked, and a Proposition may cite what its utterer never held (FRES §7's falsifier).]

    ⚠ WHY HERE AND NOT IN A CELL (`R-19-03`: *"each refused at the cell before the draw"*): the grammar's forms are closed and a cell binds a SCALAR operand
    (`requires_operands`), where `cites` is a list; a registered predicate would put a new refusal kind on a row that declares none. `utter` rolls no draw and writes
    nothing until this effect returns, so the refusal is `act.refused` (the fold's own kind, the row declaring none) with the world untouched, and the held
    reading is the OWN-state one a cell would make."""
    if cites is None:
        return ()
    if not isinstance(cites, (list, tuple)):
        return None
    p = w.persons.get(actor)
    if p is None:
        return None
    claims = {c.id for c in p.ledger}
    held = {t.object for t in p.tenures if t.kind == "hold" and t.live}
    return tuple(cites) if all(isinstance(c, str) and (c in claims or c in held) for c in cites) else None


@effect_for("utter")
def _eff_utter(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """§E3: writes `(Proposition, exists)`. §14: a Proposition is IDENTITY-BEARING AND IMMUTABLE,
    fixed at utterance and never destroyed -- `Proposition` is a frozen dataclass, so that is
    structural here rather than asserted.

    G4 -- WHAT IT NAMES: THE PROPOSITION, whole; it always moves (absent -> present), because an
    id already uttered is declined before anything is built (`NO_CHANGE` -> `act.refused`, the
    fold's own kind, since the row declares no refusal -- as the old `None` produced).

    v9 IN-11 (#453 §10.4 step 2) -- THE UTTERER HOLDS WHAT HE UTTERED. Beside the Proposition the
    effect opens a `hold` Tenure owned by the actor whose object is the new Proposition, the
    maker's-hold shape `_mint_document` already gives a Record (S13: possession is a `hold`, never
    a field; `rosters.yaml: hold_object_kinds` admits a Proposition). It is what makes `commit`
    reachable from computed play: a Proposition has no place (`world_q.place_of` answers `None`),
    so until it is somebody's own edge no question can be ABOUT it -- `reach`'s limb 2 (every live
    Tenure's object) is the one route, and Q2 then raises the utterer's own claim about the
    Proposition as a question whose referent `commit`'s cell (`existence` of `subject` kind
    `Proposition`) admits. The edge is the actor's own (`T-m`), like the Record maker's. NOT
    NAMED as a subject, on `_mint_document`'s precedent: the receipt this write mints is the
    Proposition's (`Proposition.exists`, the row's first pair), and naming the edge would mint a
    `(tenure, Proposition.exists)` receipt for a write that pair never made (`_eff_confer`'s
    ID-9 note); G3's tenure observation still judges it. What a hold costs is `H-92`'s (it buys
    budget, `decision/budget.py`) -- registered, not decided here.

    v12 B11.74 (R-19-03) -- THE ACT'S `cites` (`data/verbs.py::CITES_KEY`) MUST EACH BE HELD by the utterer at the act (`_held_cites`), else the act is declined whole
    (`NO_CHANGE`, nothing written, no hold opened).

    B21b.13 (CR-91 (1)): A CLAIM TO A TERRITORY (`CLAIM_MOOD`) IS MINTED UNDER ITS OWN ID, `claim:<faction>:<rung>` (`world_q.claim_id` of its subject and value),
    whatever the act names, so one claimant faction has one claim to a rung and a second utterance of it is declined as any id already uttered is. Its ground is
    `loop/predicates.py::_req_utter`'s, asked before this effect runs. [ASSUMPTION; medium; Jordan to correct; revert: drop the `CLAIM_MOOD` branch.]

    v12 B25.06 (S2B §1) -- AN UTTERANCE SAYS WHAT HE HOLDS. Typed in: the act's `said` (`Said | None`: what the row's named `holds` conjunct copied out of his own
    ledger at CHOOSE) and `mood` (`str | None`: `rosters.yaml: utter_mood_by_source`'s for the question's source). At `Fixtures utter_content: on` (shipped) the
    Proposition's subject, predicate and value are the `said`'s and its mood the act's; a payload key the act states outright (`predicate`, `value`, `mood`: the
    founder's creed, `FACTION_CREED`, or a hand-built act) wins over the `said`, and the old defaults (`OUGHT`, the act's subject, `''`, `None`) stand only for an act
    with neither. At `off` (the control) both are ignored, today's behaviour. Every band mints (that he said it is not in doubt); whether the room believes it is the
    draw's, and the told deposit is WITNESS's (`rosters.yaml: told_on_kinds`). Out: `Change` naming the Proposition. The mint is `_mint_utterance`, the one mint
    `_eff_declare` shares. AND B21.62's AND B21b.13's CLAUSES ARE ASKED HERE (`loop/predicates.py::_req_utter`, no longer a registered predicate now the row is typed):
    a refused WAR or CLAIM utterance is declined (`NO_CHANGE`, `utter.refused` on the `write` clause)."""
    d = a.payload if isinstance(a.payload, dict) else {}
    if not _req_utter(w, a).ok:
        return NO_CHANGE                  # a malformed WAR or CLAIM utterance (B21.62, B21b.13): declined, nothing minted
    on = w.fixtures.get("utter_content") == UTTER_CONTENT_ON
    said = d.get("said") if on and isinstance(d.get("said"), Said) else None
    # AT `off` A COMPUTED ACT (one carrying `said`) IS READ AS ONE CARRYING NEITHER: its table mood is dropped too, unless the act states its content outright
    # (`predicate`: the creed), so the mint is the one it was before B25.06. An act with no `said` (hand-built) is read as it always was, at either arm.
    mood = d.get("mood") if on or "said" not in d or "predicate" in d else None
    pid = (claim_id(d.get("subject"), d.get("value")) if d.get("mood") == CLAIM_MOOD
           else d.get("proposition") or f"prop:{a.id}")
    if pid in w.propositions:
        return NO_CHANGE                  # immutable: an utterance never overwrites one
    if _held_cites(w, a.actor, d.get(CITES_KEY)) is None:
        return NO_CHANGE                  # a cite he does not hold: refused whole, before any write
    prop, held = _mint_utterance(w, a.actor, pid, mood or "OUGHT",
                                 d.get("subject") or (said.subject if said is not None else None) or a.actor,
                                 d.get("predicate") or (said.predicate if said is not None else ""),
                                 d.get("value") if "value" in d or said is None else said.value)

    def perform() -> None:
        w.propositions[pid] = prop
        w.add_tenure(held)
    return Change((Subject.entity("propositions", pid),), perform)


def _mint_utterance(w: "World", actor: str, pid: str, mood: str, subject: str, predicate: str, value) -> tuple:
    """THE ONE MINT OF A UTTERED PROPOSITION (B21b.11): the immutable `Proposition` and the maker's `hold` on it, as `(prop, held)`, nothing written. `_eff_utter`
    mints every mood through it and `_eff_declare` the WAR one, so a Proposition and its maker's hold are built in one place. The caller decides whether `pid` is
    free and writes both in its own `perform`. `"hold"` stays a literal in `_makers_hold`, which the opener walk reads through this call."""
    return Proposition(pid, mood, subject, predicate, value, w.tick), _makers_hold(w, actor, pid)


@effect_for("construe")
def _eff_construe(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """v12 B25.16 (S2B §2): A READING OF AN ORDER, made once chosen. Writes `(Proposition, exists)`. Typed in: the act's `subject`, a writ (`Record.dispensation`). The construer attempts a `HOLDS` reading of the writ's terms' subject
    and predicate with his own held value; it takes; THE WRIT IS UNCHANGED (H-36: what refracts is the premise, minted per receiver, never the
    emission). Steps 1-2 are `world_q.construal`'s, the one owner, which the row's `reads_otherwise` conjunct asked first: here it is asked again of the
    fold's world, and where the terms name no Proposition or his value is now theirs the act is declined (`NO_CHANGE` -> `construal.impossible`). Step 3: the reading
    is minted through `_mint_utterance`, the one mint of a Proposition and its maker's `hold` (`_eff_utter`'s and `_eff_declare`'s; S2B's `_mint_proposition` would
    be a second owner), as `prop:<act id>` in `HOLDS_MOOD`; an id already minted is declined (immutable, §14). Out: `Change` naming the Proposition, whose receipt
    earns the row's kind. [ASSUMPTION; medium; Jordan to correct; revert: delete this effect and the row's `writes:`.]"""
    read = construal(w, a.actor, _operand(a, "subject"))
    pid = f"prop:{a.id}"
    if read is None or pid in w.propositions:
        return NO_CHANGE
    terms, his = read
    prop, held = _mint_utterance(w, a.actor, pid, HOLDS_MOOD, terms.subject, terms.predicate, his)

    def perform() -> None:
        w.propositions[pid] = prop
        w.add_tenure(held)
    return Change((Subject.entity("propositions", pid),), perform)


def _holds_commit(w: "World", actor: str, prop_id: str) -> bool:
    """Does `actor` hold a live `commit` to `prop_id`? (BONDS/2, v17: one person, one thing, one live word.)"""
    person = w.persons.get(actor)
    return person is not None and any(t.kind == "commit" and t.object == prop_id and t.live for t in person.tenures)


def _peace_held(w: "World", actor: str, war: str) -> Optional[str]:
    """The peace on the war `war` that `actor`, addressed to him, holds -- the paper in his hand, or a letter whose text he holds -- or `None` (BONDS/4, v17)."""
    person = w.persons.get(actor)
    if person is None:
        return None
    if (letter := peace_letters(person).get(war)) is not None:
        return letter
    for t in person.tenures:
        rec = w.records.get(t.object) if t.kind == "hold" and t.live else None
        said = rec.subject_matter if rec is not None and rec.kind == "dispensation" else None
        if (isinstance(said, dict) and said.get(FORM_KEY) in PEACE_FORMS and said.get("terms") == war
                and addressed_to(said, actor)):
            return t.object
    return None


def headed_houses(w: "World", pid: str) -> list:
    """THE HOUSES (not causes, `rosters.yaml: cause_templates`) WHOSE HEAD SEAT `pid` HOLDS, as their Propositions."""
    mine = {t.object for t in w.persons[pid].tenures if t.kind == "hold" and t.live}
    return [faction_prop_id(f) for f, seat in HEAD_SEAT.items() if f not in CAUSE_FACTIONS and seat in mine]


def house_left(w: "World", a: "Act", houses: list) -> tuple:
    """WHAT LEAVING `houses` (their Propositions) TAKES WITH IT (v19 JOINING; Jordan, ED-FA-0122): `(edges to close, edges to open)`. The leaver's posts of those houses are laid down -- a head's headship
    with them -- and, where the land they hold reads as one of those houses' (the house they head, else the one they are of), it passes to a member of it in the same act, so none is left nobody's:
    to its head, else to the highest seated member (`handover`'s basis, `state/gate.py`). A house with no other member takes nothing back. [ASSUMPTION; medium; Jordan to correct: who receives the land.]"""
    if not houses:
        return [], []
    held = [t for t in w.persons[a.actor].tenures if t.kind == "hold" and t.live]
    closes, opens = [t for t in held if seat_faction(w, t.object) in houses], []
    owner = next(iter(headed_houses(w, a.actor)), None) or faction_holding(w, a.actor)
    if owner in houses:
        head_seat = HEAD_SEAT.get(FACTION_BY_PROP.get(owner))

        def standing(pid: str) -> tuple:
            seats = [t.object for t in w.persons[pid].tenures if t.kind == "hold" and t.live and seat_faction(w, t.object) == owner]
            return (head_seat not in seats, -max(map(seat_rank, seats), default=0), pid)

        heir = min((m for m in members(w, owner) if m != a.actor and faction_holding(w, m) == owner), key=standing, default=None)
        for t in held if heir is not None else []:
            rung = w.rungs.get(t.object)
            if rung is not None and rung.kind != "person":
                closes.append(t)
                opens.append(replace(t, id=H(w.world_seed, w.tick, heir, f"left:{t.object}:{a.id}"), subject=heir, since=w.tick))
    return closes, opens


def _commit_edge(w: "World", actor: str, prop_id: str, act_id: str) -> Tenure:
    """THE `commit` EDGE an act opens, salted on the object and the act (`_eff_commit`'s docstring says why): the one construction `_eff_commit` and
    `_eff_declare` (the declarer's own commit, so a war is never 'of one') share. ⚠ `"commit"` IS A LITERAL HERE: the opener walk
    (`data/verbs.py::_derive_openers_from_effects`) reads the kind off it through every helper a registered effect calls."""
    return Tenure(H(w.world_seed, w.tick, actor, f"commit:{prop_id}:{act_id}"), actor, prop_id, "commit", since=w.tick)


def _paper_unanswered(w: "World", actor: str, terms: str, words: list) -> bool:
    """IS THERE A COVENANT IN `actor`'S OWN HAND, OR READ BY POST, ADDRESSED TO HIM, ON `terms`, THAT NONE OF HIS `words` ANSWERS (each older than the paper)? v19 AGREEMENTS: a renewed word counts,
    on a house's creed too, which `world_q.covenant_asks` leaves out; a war is `_peace_held`'s."""
    if w.propositions[terms].mood == WAR_MOOD:
        return False
    p = w.persons[actor]
    for rid in [t.object for t in p.tenures if t.kind == "hold" and t.live] + [c.subject for c in posted_claims(p)]:
        rec = w.records.get(rid)
        said = rec.subject_matter if rec is not None and rec.kind == "dispensation" else None
        if (isinstance(said, dict) and said.get("terms") == terms and addressed_to(said, actor) and minting_verb(w, rec.id) in TERMS_DRAFTED
                and not any(_word_answers(w, word, made_at(w, rec.id)) for word in words)):
            return True
    return False


@effect_for("declare")
def _eff_declare(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """B21b.11 (CP-T09-02 (a), AM-F-10, `06_FA_war_lives_in_seats_B` edit 1; A-20): A WAR IS OPENED BY A DECLARATION. The head of a faction, through the seat
    he exercises (`Act.via`), declares war on another faction: the WAR Proposition (`WAR_MOOD`; `subject` the seat's faction,
    `value` the target, unordered as `at_war` reads it) is minted through `_mint_utterance`, `_eff_utter`'s one mint, and the declarer's own `commit` to it opens
    in the SAME write (`_commit_edge`, `_eff_commit`'s construction), so a war is never of one man's utterance and no other party (FA-G03). `at_war` asks
    that this very act made the Proposition (`causing_act` of its creating Event is a `declare`): a hand-built WAR `utter` plus a `commit` is no war.
    DECLINES (`NO_CHANGE` -> `declare.refused`, nothing minted and no edge opened): the seat has no faction; the target is the seat's own faction or no
    rostered faction's Proposition (`FACTION_BY_PROP`) or one nobody belongs to; the declarer may not declare
    for his seat's faction (`may_declare`, WAR/1 (v18): its head, where some seat of it wages); his own call on that faction already stands (`war_called`: a head who musters
    nobody declares, and no war stands until a muster-holder of either party commits, A-20); the two are already at war (`faction_q.at_war`: a second declare would mint a second WAR
    Proposition and a second `war.declared` for the one war, B21b.99's close); the id was already uttered.
    G4 -- WHAT IT NAMES: THE PROPOSITION, whole, and the edge. Both always move (absent -> present), and each earns the row's one kind, `war.declared`.
    [ASSUMPTION; medium; Jordan to correct; revert: delete the row and this effect, `at_war` back to B21's `may_wage` conjunct alone.]"""
    target = _operand(a, "subject")
    own = seat_faction(w, a.via)
    if (own is None or target == own or target not in FACTION_BY_PROP or target not in w.propositions
            or faction_q.at_war(w, own, target) or war_called(w, a.actor, own, target)
            or not faction_q.members(w, target) or not may_declare(w, a.actor, own)):
        return NO_CHANGE
    stage = world_q.war_stage(w, w.persons[a.actor], own, target)
    if stage not in (world_q.WAR_ASK, world_q.WAR_OPEN):
        return NO_CHANGE
    war, asked = VERB_TABLE[a.verb].emits
    aim, why = world_q.war_ground(w, w.persons[a.actor], own, target)
    if stage == world_q.WAR_ASK:      # v19 WAR AND PEACE: they say what they want of the other power, before everyone, and wait
        did = f"demand:{a.id}"
        demand, kept = _mint_utterance(w, a.actor, did, world_q.DEMAND_MOOD, own, why, aim)

        def ask() -> None:
            w.propositions[did] = demand
            w.add_tenure(kept)
        return Change((Subject.entity("propositions", did, earns=asked),), ask)
    pid = f"prop:{a.id}"
    if pid in w.propositions:
        return NO_CHANGE
    prop, held = _mint_utterance(w, a.actor, pid, WAR_MOOD, own, "", target)
    prop = replace(prop, scope=aim)      # what the war is for
    edge = _commit_edge(w, a.actor, pid, a.id)

    def perform() -> None:
        w.propositions[pid] = prop
        w.add_tenure(held)
        w.add_tenure(edge)
    return Change((Subject.entity("propositions", pid, earns=war), Subject.edge(edge, war)), perform)


#: The two kinds `conspire` earns, each by the subject that makes it (`Subject(earns=)`): the plot laid (the first act) and a man joined to it. The row declares both on every
#: band that writes; spelt here once and refused at import if the row stops declaring either (the row's `Failure` kind, `plot.declined`, is no effect's).
PLOT_LAID, PLOT_JOINED = "plot.laid", "plot.joined"
if not any({PLOT_LAID, PLOT_JOINED} <= set(kinds) for kinds in VERB_TABLE["conspire"].emits_by_degree.values()):
    raise Forbidden(f"no band of `conspire` declares both {PLOT_LAID!r} and {PLOT_JOINED!r}", "verb_table.yaml",
                    needs="the row's Won-band `emits:` to name the two kinds `_eff_conspire` earns", law="B21b.18 -- an effect earns only kinds its row declares")


@effect_for("conspire")
def _eff_conspire(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """B21b.18 (CP-T09-09, AM-F-17; `FA §3.3` S7): A PLOT WITH BACKERS. The plotter (`own`: any person) invites the man named on `to` to a plot against the holder of the seat
    the act is about (`subject`, a `Target`-classed holder, `world_q.plot_targets`). The invitation was a draw on the invitee (`contests: "a standing"`, the obstacle the social
    roll's, `invitee_tie_to_target` and `regard_of_target` among its terms); this body runs only on a band that writes, so a lost invitation opens nothing and the row emits
    `plot.declined`.

    A PLOTTER WHO HOLDS NO PLOT (`world_q.plot_held`: no live `hold` and `commit` of a plot of his own) LAYS ONE: the plot Proposition (mood OUGHT, `subject` the target's
    holder, `predicate` `plot:<seat>` for the takeable seat he holds that stands highest, `world_q.target_seat`) is minted through `_mint_utterance`, `_eff_utter`'s one mint, and
    the plotter's own `commit` to it opens in the SAME write (`_commit_edge`, as `_eff_declare`'s declarer's does), so a plot is never of no man's ambition. BONDS/2 (v17): the
    invited person, whose draw was won, is a backer from the same write (`plot.laid`, one deed for the one act). A PLOTTER WHO HOLDS ONE RECRUITS: the invitee's own `commit` to it opens, under
    `state/gate.py::RECRUITMENT` (`may_recruit`: the plotter holds and is committed to the plot; the edge is the invitee's, so `T-m` cannot admit it) (`plot.joined`). Because a
    `commit` to an OUGHT is an ambition (`world_q.ambitions`) and an ambition's referent is tier 0, the plotter and every backer then attend to the target first, and the hostile acts
    already on the table form on him: nothing here reads or writes the reader.

    DECLINES (`NO_CHANGE` -> `plot.refused`, nothing minted and no edge opened): an operand that is no person, a cohort on either side, the plotter, the invitee and the
    target not three men; the target holds no seat; the plot's id was already uttered; on a held plot, an invitation about another man than the plot's target, or to a man
    already committed to it. G4 -- WHAT IT NAMES: the first act names the Proposition, the plotter's edge and the invited person's, all earning `plot.laid`; a later
    recruit names the invitee's edge (`plot.joined`). [ASSUMPTION; medium; Jordan to correct; revert: delete the row and this effect.]"""
    target, invitee = _operand(a, "subject"), _operand(a, "to")
    plotter, man, mark = w.persons.get(a.actor), w.persons.get(invitee), w.persons.get(target)
    if (any(map(is_stand_in, (a.actor, invitee, target))) or plotter is None or man is None or mark is None or plotter.is_cohort or man.is_cohort or len({a.actor, invitee, target}) < 3):
        return NO_CHANGE
    held = plot_held(w, plotter)
    if held is None:
        seat = target_seat(w, target)
        pid = plot_id(a.actor, seat, target) if seat is not None else None
        if seat is None or pid in w.propositions:
            return NO_CHANGE
        prop, hold = _mint_utterance(w, a.actor, pid, PLOT_MOOD, target, f"{PLOT_PREDICATE}:{seat}", None)
        edge = _commit_edge(w, a.actor, pid, a.id)
        joined = _commit_edge(w, invitee, pid, a.id)      # BONDS/2: the invitation that won the draw opens the invited person's word too

        def perform() -> None:
            w.propositions[pid] = prop
            w.add_tenure(hold)
            w.add_tenure(edge)
            w.add_tenure(joined)
        return Change((Subject.entity("propositions", pid, earns=PLOT_LAID), Subject.edge(edge, earns=PLOT_LAID), Subject.edge(joined, earns=PLOT_LAID)), perform)      # one act, one deed: `plot.laid`, not a second `plot.joined`
    if held.subject != target or any(t.kind == "commit" and t.object == held.id and t.live for t in man.tenures):
        return NO_CHANGE
    joined = _commit_edge(w, invitee, held.id, a.id)
    return Change((Subject.edge(joined, earns=PLOT_JOINED),), lambda: w.add_tenure(joined))


@effect_for("commit")
def _eff_commit(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """§E3 `:426`: commits the actor to a Proposition -- a new `commit` Tenure opens, subject the
    actor, object the Proposition the act names (`Act.subject`, the row's typed precondition:
    *the Proposition exists, immutable, §14*). Plan position `7a`. `commit` is a `tenure_kinds`
    member (`rosters.yaml`) and this effect is its opener (`_OPENERS_FROM_EFFECTS`,
    `resolvable_verbs()` in `loop/driver.py`), per §E3's `writes: ["Tenure.since"]`.

    ⚠ THE BAREST OPENER IN THIS FILE: no seat, no closure, no per-kind branch. `commit` is
    `own`-eligible with `beneficiary: actor` and carries no `via`, so the edge it opens names the
    actor as its own subject and is admitted under `T-m` (`state/gate.py::tenure_write_basis`) --
    the same basis `_eff_confer`'s new `hold` and `_eff_release`'s closures stand on. Read
    `_eff_confer` above for the general shape (name the edge, defer the mint into the closure);
    its seat/incumbent-closure logic does not apply here: no `via` is read, and what closes is his own
    earlier word (an accepted peace, a word given again to a covenant).

    G4 -- WHAT IT NAMES: THE EDGE, whole -- the one write the row declares. A second live word to one thing is the effect's own decline (BONDS/2, v17: `commitment.refused`); any other
    refusal (the Proposition does not exist) is the typed precondition's, asked before this ever runs.

    THE ID SALTS ON THE OBJECT AND THE ACT, `_eff_give`'s `f"hold:{rid}:{a.id}"` pattern (`H`'s
    `subject_id` slot is the new Tenure's own subject, its `purpose` is `f"{kind}:{object}:{act}"`):
    an actor who releases a `commit` and re-commits to the SAME Proposition within the same tick
    would otherwise mint the identical id as the now-closed one -- the collision `_eff_give`'s own
    docstring names and salts against. `commit` executes in computed play (`utter` mints the
    utterer's hold, Q2 raises the Proposition as a referent) and `release` closes it, so the path
    is reachable and the salt is load-bearing.

    ⚠ NOT FACTORED WITH `_eff_oblige` BELOW, THOUGH THE TWO BODIES ARE IDENTICAL BUT FOR ONE STRING:
    `_derive_openers_from_effects` (`data/verbs.py::OPENERS-DERIVE`) is an AST walk over
    THIS FILE's own source that reads which verb opens which `tenure_kinds` member off a STRING
    LITERAL at each `Tenure(...)` call site, by design (its docstring: *"every site today names
    `kind` as a STRING LITERAL"*). A shared helper taking `kind` as a parameter makes that literal
    disappear from this file's source, and the walker stops seeing `commit`/`oblige` as
    openers at all (`test_obligees.py::test_17a_oblige_is_resolvable_and_takes_releases_route`).
    The duplication is real and the fix is not -- this is `create_record`/`issue`/`petition`'s
    `_mint_document` in reverse: that helper is safe to share because all three name the SAME
    literal kind (`hold`) inside it; `commit` and `oblige` do not, so nothing here can be factored
    without either losing the literal or hand-editing the derived roster back into a second copy.
    B21b.11: `_commit_edge` is the one construction of THIS row's edge, `"commit"` a literal inside it, so `_eff_declare` shares it and the walk still reads
    `commit`'s openers (`declare` joins them).

    v19 ROLLS: THE WORD IS NOT DRAWN and has no strength: it is given or it is not. How far he leans against the Proposition weighs in whether he chooses to give it
    (`decision/choose.py::score_terms`). The `"commit"` literal stays in `_commit_edge`, for the opener walk."""
    prop_id = _operand(a, "subject")
    older = [t for t in w.persons[a.actor].tenures if t.kind == "commit" and t.object == prop_id and t.live]
    # BONDS/4 (v17, change 17): HIS ANSWER TO A PEACE IN HIS HAND IS TO STOP, NOT TO JOIN. His own live commits to that war close and none opens (`at_war` reads any live
    # one as waging it). The maker's stay his to release: the gate admits only the owner's closure (`T-m`). Holding none, there is nothing to give up.
    if w.propositions[prop_id].mood == WAR_MOOD and (paper := _peace_held(w, a.actor, prop_id)) is not None:
        war = w.propositions[prop_id]
        maker = world_q.issuer_of(w, paper)
        ends = any(world_q.speaks_for(w, a.actor, x) and world_q.speaks_for(w, maker, y) for x, y in ((war.subject, war.value), (war.value, war.subject)))      # v19 WAR AND PEACE: the two sides' own heads

        def give_up() -> None:
            for t in older:
                t.until = w.tick
            if ends:
                w.records[paper].stages = [*w.records[paper].stages, (w.tick, ACCEPTED_STAGE, prop_id, a.id)]
        return Change((*(Subject.edge(t, "peace.accepted") for t in older), *((Subject.entity("records", paper, earns="peace.accepted", fields=("stages",)),) if ends else ())), give_up)
    if refused_this_season(w, a.actor, prop_id):      # v19 DECLINE: no yes to what he has just said no to (`commitment.refused`)
        return NO_CHANGE
    if older and not (covenant_asks(w, a.actor, prop_id) or _paper_unanswered(w, a.actor, prop_id, older)):     # BONDS/2: a second live word to one thing changes nothing (`commitment.refused`)
        return NO_CHANGE
    # v19 JOINING: A PLEDGE TO THE LORD YOUR HOUSE SERVES IS NO JOINING: you serve them already, and keep your house (`factions.serves`).
    mine = [*headed_houses(w, a.actor), *(t.object for t in w.persons[a.actor].tenures if t.kind == "commit" and t.live)]
    if not older and prop_id in FACTION_BY_PROP and any(SERVES.get(FACTION_BY_PROP.get(h)) == FACTION_BY_PROP[prop_id] for h in mine):
        return NO_CHANGE
    # v19 JOINING: THE ADMITTER THE ACT NAMES MUST BE ONE (the precondition reads no payload), and joining ends a pledge to any house this one is not compatible with.
    to = a.payload.get("to")
    heads = prop_id in FACTION_BY_PROP and any(t.kind == "hold" and t.live and t.object == HEAD_SEAT.get(FACTION_BY_PROP[prop_id]) for t in w.persons[a.actor].tenures)
    joined = not older and not heads and prop_id in FACTION_BY_PROP and bool(members(w, prop_id) or to is not None)
    if joined and (to is None or a.payload.get(LETTER_ANSWER_KEY) is not None or not admitted_to(w, a.actor, prop_id, to)):
        return NO_CHANGE
    houses = faction_props(w)        # a house founded in play is left as a rostered one is
    # A head who takes up a CAUSE keeps their seat and every post of the house that goes with it; a head who joins another HOUSE lays every headship down.
    cause = FACTION_BY_PROP.get(prop_id) in CAUSE_FACTIONS
    headed = headed_houses(w, a.actor) if prop_id in FACTION_BY_PROP and not older else []
    left = [t for t in w.persons[a.actor].tenures if t.kind == "commit" and t.live and t.object in houses and t.object != prop_id
            and not (t.object in FACTION_BY_PROP and factions_compatible(FACTION_BY_PROP[prop_id], FACTION_BY_PROP[t.object]))] if not older and prop_id in FACTION_BY_PROP else []
    nt = _commit_edge(w, a.actor, prop_id, a.id)
    # the posts and land of a house left go back to it
    laid, handed = house_left(w, a, [x for x in dict.fromkeys((*(t.object for t in left), *(() if cause else headed))) if x != prop_id and not (cause and x in headed)])

    # HIS WORD GIVEN AGAIN, TO A COVENANT DRAFTED SINCE HE LAST GAVE IT (`world_q.covenant_asks`; the older word is no answer to it): the new edge takes the older one's place in one
    # write, so he holds one live word and has broken none. [ASSUMPTION; medium; Jordan to correct; revert: `if older: return NO_CHANGE`.]
    def give() -> None:
        for t in (*older, *left, *laid):
            t.until = w.tick
        for t in (nt, *handed):
            w.add_tenure(t)
    return Change((*(Subject.edge(t, "commitment.made") for t in older), *(Subject.edge(t, "commitment.ended") for t in left),     # a house left is left in the open
                   *(Subject.edge(t, "rung.ceded") for t in handed), *(Subject.edge(t, TENURE_CLOSED) for t in laid),                   # the post is heard empty, the land handed over
                   Subject.edge(nt, "commitment.made")), give)


@effect_for("tie")
def _eff_tie(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """B25.19 (S2D edit 3): A CHOSEN BOND, THE ACTOR'S OWN. Opens one `tie` Tenure, subject the actor, object the partner `to`, `degree` the band the
    draw reached (`Tenure.degree`, the field `determine`'s `_disposal` fills too); the contest that gave the band is the seam's (`contests: "a standing"`),
    so the effect runs only where the bond took (`writes:` is empty at Failure, which folds as `bond.refused`).

    THE EDGE IS HIS ALONE (`state/gate.py`'s `T-m`: the owner opens his own, as `_eff_commit`'s does), and NO EDGE IS OPENED FOR THE PARTNER: `tie` is
    directed (`architecture/meta/04_CODE_ARCHITECTURE.md` §A.3 row 9), so a tie by A to B changes nothing B owns and nothing B holds of A.
    `release`'s `domain:` closes it.

    A live `tie` of his to the same partner is `NO_CHANGE`: he owns one already, and a second would be two edges for one bond. B25.28: A COMPUTED OR HAND-BUILT `tie` NEVER REACHES THIS
    WITH ONE LIVE (the cell's `already` conjunct refuses it before the draw); the decline stays as the effect's own guard.

    THE ID SALTS ON THE PARTNER AND THE ACT, `_eff_commit`'s pattern: a man who releases a `tie` and ties again to the same partner in one tick would
    otherwise mint the closed edge's id. The `"tie"` literal sits at this `Tenure(...)` call, where `data/verbs.py::_derive_openers_from_effects` walks
    (it is not factored into a helper taking `kind`: the walker would lose the literal, `_eff_commit`'s note)."""
    to = _operand(a, "to")
    if res is None or to not in w.persons:
        return NO_CHANGE
    if tie_live(w, a.actor, to):
        return NO_CHANGE
    edge = Tenure(H(w.world_seed, w.tick, a.actor, f"tie:{to}:{a.id}"), a.actor, to, "tie", since=w.tick, degree=res.degree)
    return Change((Subject.edge(edge),), lambda: w.add_tenure(edge))

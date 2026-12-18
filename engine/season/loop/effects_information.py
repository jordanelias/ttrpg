"""`season.loop.effects_information` -- records, propositions, matters: create_record, issue,
covenant, conceal, argue, petition, survey, forge, give, seize_place, utter, commit, challenge,
marshal, surrender.

Holds the document/proposition/
matter cluster: the one mint (`_mint_document`) that `create_record`, `issue` and `petition`
share, plus its own small readers (`_content_of`, `_addressed`, `_seat_rung`). See `effects_shared.py`
for `effect_for`, `_operand` and the cross-file helpers.
"""

from __future__ import annotations

from copy import deepcopy
from dataclasses import asdict, replace
from typing import Optional

from engine.dice_engine.dice_engine import DEGREE_LABEL, Degree
from engine.substrate import composition

from ..data.instruments import INSTRUMENTS                  # v12 B32.05: the forms `_mint_dispensation` admits on a writ or a covenant
from ..data.rosters import FORM_KEY                         # v12 B32.05: the content key naming one
from ..data.matrix import matrix_row
from ..data.requires import REQUIRES_OPERANDS
from ..data.rosters import (
    DEGREE_STEP, task_share,
    ACCOUNT_KIND, ACCOUNT_SAID_KEY, CHALLENGE_KIND, FORGEABLE_KINDS, FORGED_KEY, CHALLENGE_TERMS, CHALLENGER_KEY, GROUNDS_KEY, COVER_AS, COVER_KEY, COVER_KIND, FACTION_BY_PROP, ORDER_AT_KEY, ORDER_KIND,
    ORDER_RETREAT_AT, ORDER_RETREAT_KEY, RECORD_CONTENT, RECORD_KIND_KEYS,
    STAKES_KEY, SUBTREE_OCCUPATION_KINDS, forge_quality_at, pressed)
from ..gaps import Forbidden
from ..data.verbs import CITES_KEY, SAID_KEY, VERB_TABLE
from ..queries import faction_q
from ..queries.inputs import ArmyCommand, Outcome
from ..seam.ladder import degree_of
from ..queries.person_q import addressees_of, argued_pursuits, dispute_grounds, grievance_fade, lossy_copy
from ..queries.world_q import (
    occupying_faction, place_seizable_by,
    ARMY, DOCKET_ARRANGEMENT, DOCKET_ARRANGER, DOCKET_CASE, DOCKET_PETITION, DOCKET_RIG, army_of,
    faction_holding, faction_of, garrison_sites, hold_force, army_read, holder_faction_of, place_of,
    siege_pressed_by, tie_live, works_for, works_target, WAR_MOOD,
    CLAIM_MOOD, claim_id, plot_held, plot_id, target_seat,
    seats_on,                                              # B23.12: MOVED to `world_q` (the march's `claim` occasion reads it); re-exported, `faction_q.head`'s precedent
    ANSWER_STAGE, served_at,                               # B28.06 step 3: a challenge's answer window, wound at its service (`_eff_give`)
    is_citation,                                           # v16 R04.c3 B28.33: a citation's answer window, wound as a challenge's
)
from ..state.carriers import Proposition, Record, Said, Tenure, is_clock_stage, subject_of
from ..data.fixtures import UTTER_CONTENT_ON             # B25.06: the shipped arm of `utter_content`
from .predicates import _req_utter                        # B25.06: B21.62's and B21b.13's clauses, now this effect's decline
from ..state.gate import (
    NO_CHANGE, PLOT_MOOD, PLOT_PREDICATE, Change, Subject, may_cede,
    may_seize, may_wage, seat_faction,
)
from ..state.ids import H

from .effects_shared import _operand, effect_for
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
        return _mint_document(w, a, ACCOUNT_KIND, _account_of(w, a, d[SAID_KEY], res), d.get("rung") or a.actor)
    kind = d.get("kind") or "text"
    plan, at = works_target(kind, d.get("subject_matter"))      # (None, None) for any other kind
    if works_for(w, at, plan):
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
        value = lossy_copy(value, str(said.predicate).partition(":")[0], sel, w.fixtures.get("told_drift_band"))
    content = _content_of(a, ACCOUNT_KIND)
    content[ACCOUNT_SAID_KEY] = said._replace(value=value, chain=tuple(said.chain) + (a.actor,))._asdict()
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



def _docket_item(matter, arrangement, petition, date=None, arranger=None, rig=0.0, case=None) -> dict:
    """ONE DOCKET ITEM AS AN ACT WRITES IT -- `World.docket`'s shape, the one owner for the two
    acts that put a matter before a room (`open_case` by remit, `carry` by right) and for MATTER's `dock_petitions` (S-R04.c3.01). `date` is the
    sitting's Date when the matter fills a slot CALENDAR formed (`_eff_open_case`, v9 SC-01
    fired-slot step), else `None`: no sitting was convened for it. `arranger` and `rig` (B24p.24,
    V2 p2 §H) are who arranged its sitting and how hard, a `rig_levels` member: the builder reads
    them (`seam/wrappers/sigma.py::arranged_by`); `carry` arranges nothing and writes `None`, `0`. `case` (B24.01, `IS-B2-SC-02`) is the
    `Record` `open_case` minted for the matter (`DOCKET_CASE`); `carry` mints none and writes `None`, the carried petition being its own file.
    Read it through `world_q.case_file_of`, never by the key."""
    return {"date": date, "matter": matter,
            DOCKET_ARRANGEMENT: arrangement, DOCKET_PETITION: petition,
            DOCKET_ARRANGER: arranger, DOCKET_RIG: rig, DOCKET_CASE: case}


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
    return _mint_dispensation(w, a, None if res is None else res.degree)


#: B21.56: the `dispensation` content key the issuing draw's band is written to (`rosters.yaml: record_kinds.dispensation`).
FORCE_KEY = "force"
if FORCE_KEY not in RECORD_KIND_KEYS["dispensation"]:
    raise Forbidden(f"`rosters.yaml: record_kinds.dispensation` lacks {FORCE_KEY!r}, which `_eff_issue` writes (B21.56)")


def _mint_dispensation(w: "World", a: "Act", force) -> Change:
    """`issue`'s and `covenant`'s one body: a `dispensation` read off the act, its `force` the caller's.

    v12 B32.05 (COL_A edit 4): AND THE FORM THE ACT CHOSE, where it chose one (`decision/options.py::_form_fan`; the payload's `form`), written into the content
    under `FORM_KEY` (`rosters.yaml: record_kinds.optional`), so the instrument's clauses are read off it (`queries/world_q.py::instrument_of`). An act naming no
    form mints the bare decree it always minted, key for key. A form the registry does not hold, or one another verb makes, is declined (`NO_CHANGE`, the row's
    `write` refusal): a hand-built act cannot mint a covenant's form by `issue`."""
    content = {**(_content_of(a, "dispensation") or {}), FORCE_KEY: force}
    form = (a.payload or {}).get(FORM_KEY) if isinstance(a.payload, dict) else None
    if form is not None:
        if getattr(INSTRUMENTS.get(form), "made_by", None) != a.verb:
            return NO_CHANGE
        content[FORM_KEY] = form
    return _mint_document(w, a, "dispensation", content, _seat_rung(w, a))


@effect_for("covenant")
def _eff_covenant(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """v9 IN-12 step 7 (#453 §9.2, the `covenant` row; K-54): A COVENANT'S INSTRUMENT IS A `Record` OF
    KIND `dispensation` -- `issue`'s body exactly: `terms` the Proposition the act names (`subject`),
    `to` the counterparty, drawn up at the exercised seat's rung, minted with the maker's `hold`. No
    new kind (K-11): what makes it a covenant rather than a writ is what its `terms` names, and what
    the row asks (a Proposition, a counterparty across purview), not the document.

    THE MINT HOLDS ONLY THE MAKER (`_mint_document`), and this body hands it to nobody: the
    counterparty learns the terms only when he holds the Record (#453 K-54), which is `give`'s. His
    acceptance is his own `commit` to the Proposition, formed from the held dispensation
    (`rosters.yaml: terms_sourced`, `decision/options.py::opening_set`). The instrument is in force
    when both holders are committed: `queries/world_q.py::covenant_in_force` reads it (its `force` times
    the weaker commitment's weight); its consumers (tribute through `_renewals`, allied sides through
    `mustered`) are named and not yet wired (#453 §10.4 step 7).

    B28.09 (S1-B §3): THE DRAFTING IS DRAWN (`rosters.yaml: graded_tasks`), AND THE BAND IS THE INSTRUMENT'S `force` -- written as `issue` writes it (`_eff_issue`), the key B21.56 added. A lost draw
    folds to `covenant.failed` before this effect and mints no Record; an undrawn fold (`res` None, the arm `off`) writes `None`, which `covenant_in_force` reads as Success."""
    return _mint_dispensation(w, a, None if res is None else res.degree)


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


#: B28.06: the one kind a challenge's mint earns -- the first of the row's Success band (`challenge.issued`), read off the table, never spelt; the band's other
#: kind (`challenge.declined`) is WITNESS's reading, never the mint's.
_CHALLENGE_ISSUED = VERB_TABLE["challenge"].emits_at(DEGREE_LABEL[Degree.SUCCESS])[0]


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

    B28.06 (S1-D §3): THE ISSUE IS DRAWN (`contests: "a standing"`, against the challenged). Failure never reaches this body (the row writes
    nothing there and the fold emits `challenge.failed`: he laughed it off); every other band mints, and the band is written into the content as
    `force` (`FORCE_KEY`, the writ's key and spelling, `_eff_issue`'s), `None` for an undrawn fold. A computed challenge now carries its `stakes`
    (`rosters.yaml: choice_sourced`). The mint earns `challenge.issued` alone: `challenge.declined` is read at WITNESS when a stage of the Record
    ripens (`queries/world_q.py::challenge_declined_by`), off the clock the mint winds (`_declared_stages`) and the answer stage its service winds
    (`_eff_give`, `world_q.ANSWER_STAGE`), as `petition.ignored` is.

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
                    STAKES_KEY: stakes, CHALLENGER_KEY: a.actor, FORCE_KEY: None if res is None else res.degree})
    p, fx = w.persons.get(a.actor), w.fixtures
    content[GROUNDS_KEY] = [] if p is None else list(dispute_grounds(
        p, _operand(a, "subject"), fx.get("scar_weight_shift"), fx.get("sworn_bond"), fx.get("deed_counterparty"), fx.get("scar_hold"),
        fx.get("scar_primary_mass"), fx.get("kin_bond"), grievance_fade(fx, w.tick)))     # B51.08: faded, as the `dispute` stem that admits it reads it
    return _mint_document(w, a, CHALLENGE_KIND, content, d.get("rung") or a.actor, earns=_CHALLENGE_ISSUED)


@effect_for("marshal")
def _eff_marshal(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """v11 CP-T04-02 (B10-12): A STANDING ORDER IS A `Record` OF KIND `standing_order`, minted with the
    marshal's `hold` through `_mint_document`, the one mint. Its keys (`rosters.yaml: record_kinds`): `at` -- the
    settlement it is read about, the act's `subject` (the side's place when the field is fought: the attacker's origin,
    the defender's target); `retreat_at` -- an `order_retreat_at` member, the share of its strength at which each subunit of the line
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
    if isinstance(out, Outcome) and getattr(held.get("card"), "close", None) == "hearers" and held.get("read"):   # a yield that decided is the act's band, not a draw
        moves = {}
        for who, m in out.verdicts:
            heard = w.persons.get(who)
            mover, new = (None, None) if heard is None else _argued(w, heard, arguer, degree_of(dict(net=m.net, ob=m.ob, settled_margin=m.net - m.ob)), held.get("topic"), moves)
            if new is not None:
                moves[mover.id] = new        # the arguer, lost to several hearers, moves on from where the last left him (`_argued`'s `pending`)
        if not moves:
            return NO_CHANGE

        def perform_each() -> None:
            for who, new in moves.items():
                w.persons[who].pursuits = new
        return Change(tuple(Subject.entity("persons", who, fields=("pursuits",)) for who in moves), perform_each)
    who, moved = _argued(w, hearer, arguer, res.degree, held.get("topic"))
    if moved is None:
        return NO_CHANGE

    def perform() -> None:
        who.pursuits = moved
    return Change((Subject.entity("persons", who.id, fields=("pursuits",)),), perform)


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
    return _mint_document(w, a, "petition", _content_of(a, "petition"), _operand(a, "from"),
                          earns=VERB_TABLE[a.verb].emits[0])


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
    """v12 B26.09 (`14_VERBS_MATERIAL_D` §3) -- A FALSE COPY OF A PAPER THE FORGER HOLDS: the exemplar (the act's `subject`) copied whole, its one key `rosters.yaml: forged_key` names set to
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
    # emits the band's `give.refused`: the receiver declined it); every other band takes. An undrawn act (no `res`: a hand-built fold) takes as before.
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


# The kind `_seize_rung` earns: `seize_place`'s Success band (`verb_table.yaml`), read off the table so it is not spelt here.
_SEIZED_RUNG, = VERB_TABLE["seize_place"].emits_at(DEGREE_LABEL[Degree.SUCCESS])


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


def _seize_rung(w: "World", a: "Act", rid: str) -> Change:
    """v9 IN-13 (#453 §10.4 step 8), `seize`'S RUNG HALF: the actor opens a `hold` on an OCCUPIED
    SETTLEMENT, and whatever `hold` it already carries closes -- one town changing hands without its
    territory (#453 §9.1: a hold on the settlement itself shadows a territory hold in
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
    dispensation's `terms` names the rung (`rosters.yaml: warrant_sourced`; `test_season_shape.py` plants
    one on a hearth), but at the effect it licenses on OCCUPATION, not on the warrant. No computed source
    of such a warrant has been measured -- a named residue, not a wiring gap in this effect."""
    mine = occupying_faction(w, a.via, rid, unheld=True)
    if mine is None:
        return NO_CHANGE
    # The title written is the ACTOR'S OWN hold, and a hold coheres under the faction its holder is
    # committed to (`faction_holding`; `None` for no commit or two): an actor not committed to the seat's
    # faction would take the town for a faction that is not his [ASSUMPTION; medium; Jordan to correct;
    # revert: drop the decline].
    if faction_holding(w, a.actor) != mine:
        return NO_CHANGE
    held = hold_force(w, rid)
    if held is not None and (held.subject == a.actor
                             or not may_seize(w, a.actor, a.via, held.subject, rid)):
        return NO_CHANGE
    return _take_hold(w, a, rid, held, _SEIZED_RUNG, seats=seats_on(w, rid, holder_faction_of(w, rid)))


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
    if place_seizable_by(w, a.via, rid) is None:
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
    """v11 CP-T04-07 (B10-12; AM-C-12 REPAIR): THE HOLDER YIELDS A THREATENED SETTLEMENT ON TERMS. A `hold` on the place OPENS
    to the person who pressed the siege, and the yielding seat's live `hold` on it, if any, CLOSES, in ONE write
    (`_take_hold`, `seize`'s pair, `to` naming the receiver). Nobody is fought: no body, no stance and no leg is written, and
    `holder_faction_of(subject)` is afterwards the receiver's faction, so a pending march resolves `Unopposed` by
    `sides_of`'s own rule. Emits `place.surrendered`, a cession under arms, distinct from `rung.seized`.

    WHAT LICENSES IT, IN THE ORDER IT IS ASKED, each one owner of its rule: (1) the subject is a settlement (a
    `subtree_occupation_kinds` Rung) that somebody holds (`holder_faction_of`; H-166: an unheld place is unruled); (2) a
    `siege.pressed` names it THIS SEASON (`world_q.siege_pressed_by`), and the act that pressed it is the RECEIVER's -- a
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
    if holder is None or threat is None:
        return NO_CHANGE
    receiver = threat.actor
    rfac = faction_holding(w, receiver)
    if receiver not in w.persons or rfac is None or rfac == holder or receiver == a.actor:
        return NO_CHANGE
    if not may_cede(w, a.actor, a.via, rid, to=receiver, holder_faction=holder):
        return NO_CHANGE
    held = hold_force(w, rid)
    if held is not None and held.subject != a.actor and not may_cede(
            w, a.actor, a.via, rid, yielder=held.subject, holder_faction=holder):
        return NO_CHANGE
    return _take_hold(w, a, rid, held, _SURRENDERED, to=receiver)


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


def _commit_edge(w: "World", actor: str, prop_id: str, act_id: str, degree: Optional[str] = None) -> Tenure:
    """THE `commit` EDGE an act opens, salted on the object and the act (`_eff_commit`'s docstring says why): the one construction `_eff_commit` and
    `_eff_declare` (the declarer's own commit, so a war is never 'of one') share. ⚠ `"commit"` IS A LITERAL HERE: the opener walk
    (`data/verbs.py::_derive_openers_from_effects`) reads the kind off it through every helper a registered effect calls. B28.08: `degree` is the band the word was given at
    (`Tenure.degree`, read by `world_q.commit_weight`); `None` for a commit no draw gave (`declare`'s, `conspire`'s: an edge written with the act that mints its Proposition, or a plot's own)."""
    return Tenure(H(w.world_seed, w.tick, actor, f"commit:{prop_id}:{act_id}"), actor, prop_id, "commit", since=w.tick, degree=degree)


@effect_for("declare")
def _eff_declare(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """B21b.11 (CP-T09-02 (a), AM-F-10, `06_FA_war_lives_in_seats_B` edit 1; A-20): A WAR IS OPENED BY A DECLARATION. A seated muster-holder, through the seat
    he exercises (`Act.via`, a seat granting `dispatch`), declares war on another faction: the WAR Proposition (`WAR_MOOD`; `subject` the seat's faction,
    `value` the target, unordered as `at_war` reads it) is minted through `_mint_utterance`, `_eff_utter`'s one mint, and the declarer's own `commit` to it opens
    in the SAME write (`_commit_edge`, `_eff_commit`'s construction), so a war is never of one man's utterance and no other party (FA-G03). `at_war` asks
    that this very act made the Proposition (`causing_act` of its creating Event is a `declare`): a hand-built WAR `utter` plus a `commit` is no war.
    DECLINES (`NO_CHANGE` -> `declare.refused`, nothing minted and no edge opened): the seat has no faction; the target is the seat's own faction or no
    rostered faction's Proposition (`FACTION_BY_PROP`) or one nobody belongs to; the declarer belongs to no part of his seat's faction or sits in no seat of it
    that wages (`may_wage`: a war he opens must be one `at_war` can read live); the two are already at war (`faction_q.at_war`: a second declare would mint a second WAR
    Proposition and a second `war.declared` for the one war, B21b.99's close); the id was already uttered.
    G4 -- WHAT IT NAMES: THE PROPOSITION, whole, and the edge. Both always move (absent -> present), and each earns the row's one kind, `war.declared`.
    [ASSUMPTION; medium; Jordan to correct; revert: delete the row and this effect, `at_war` back to B21's `may_wage` conjunct alone.]"""
    target = _operand(a, "subject")
    own = seat_faction(w, a.via)
    pid = f"prop:{a.id}"
    if (own is None or target == own or target not in FACTION_BY_PROP or target not in w.propositions or pid in w.propositions
            or faction_q.at_war(w, own, target)
            or a.actor not in faction_q.members(w, own) or not faction_q.members(w, target) or not may_wage(w, a.actor, own)):
        return NO_CHANGE
    prop, held = _mint_utterance(w, a.actor, pid, WAR_MOOD, own, "", target)
    edge = _commit_edge(w, a.actor, pid, a.id)

    def perform() -> None:
        w.propositions[pid] = prop
        w.add_tenure(held)
        w.add_tenure(edge)
    return Change((Subject.entity("propositions", pid), Subject.edge(edge)), perform)


#: The two kinds `conspire` earns, each by the subject that makes it (`Subject(earns=)`): the plot laid (the first act) and a man joined to it. The row declares both on every
#: band that writes; spelt here once and refused at import if the row stops declaring either (the row's `Failure` kind, `plot.refused`, is no effect's).
PLOT_LAID, PLOT_JOINED = "plot.laid", "plot.joined"
if not any({PLOT_LAID, PLOT_JOINED} <= set(kinds) for kinds in VERB_TABLE["conspire"].emits_by_degree.values()):
    raise Forbidden(f"no band of `conspire` declares both {PLOT_LAID!r} and {PLOT_JOINED!r}", "verb_table.yaml",
                    needs="the row's Won-band `emits:` to name the two kinds `_eff_conspire` earns", law="B21b.18 -- an effect earns only kinds its row declares")


@effect_for("conspire")
def _eff_conspire(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """B21b.18 (CP-T09-09, AM-F-17; `FA §3.3` S7): A PLOT WITH BACKERS. The plotter (`own`: any person) invites the man named on `to` to a plot against the holder of the seat
    the act is about (`subject`, a `Target`-classed holder, `world_q.plot_targets`). The invitation was a draw on the invitee (`contests: "a standing"`, the obstacle the social
    roll's, `invitee_tie_to_target` and `regard_of_target` among its terms); this body runs only on a band that writes, so a lost invitation opens nothing and the row emits
    `plot.refused`.

    A PLOTTER WHO HOLDS NO PLOT (`world_q.plot_held`: no live `hold` and `commit` of a plot of his own) LAYS ONE: the plot Proposition (mood OUGHT, `subject` the target's
    holder, `predicate` `plot:<seat>` for the seat he holds that stands highest, `world_q.target_seat`) is minted through `_mint_utterance`, `_eff_utter`'s one mint, and
    the plotter's own `commit` to it opens in the SAME write (`_commit_edge`, as `_eff_declare`'s declarer's does), so a plot is never of no man's ambition. The invitee is
    not yet a backer: there was no plot when he was invited (`plot.laid`). A PLOTTER WHO HOLDS ONE RECRUITS: the invitee's own `commit` to it opens, under
    `state/gate.py::RECRUITMENT` (`may_recruit`: the plotter holds and is committed to the plot; the edge is the invitee's, so `T-m` cannot admit it) (`plot.joined`). Because a
    `commit` to an OUGHT is an ambition (`world_q.ambitions`) and an ambition's referent is tier 0, the plotter and every backer then attend to the target first, and the hostile acts
    already on the table form on him: nothing here reads or writes the reader.

    DECLINES (`NO_CHANGE` -> `plot.refused`, nothing minted and no edge opened): an operand that is no person, a cohort on either side, the plotter, the invitee and the
    target not three men; the target holds no seat; the plot's id was already uttered; on a held plot, an invitation about another man than the plot's target, or to a man
    already committed to it. G4 -- WHAT IT NAMES: the first act names the Proposition and the plotter's edge, the recruit the invitee's edge; each earns the one kind
    it made. [ASSUMPTION; medium; Jordan to correct; revert: delete the row and this effect.]"""
    target, invitee = _operand(a, "subject"), _operand(a, "to")
    plotter, man, mark = w.persons.get(a.actor), w.persons.get(invitee), w.persons.get(target)
    if (plotter is None or man is None or mark is None or plotter.is_cohort or man.is_cohort or len({a.actor, invitee, target}) < 3):
        return NO_CHANGE
    held = plot_held(w, plotter)
    if held is None:
        seat = target_seat(w, target)
        pid = plot_id(a.actor, seat) if seat is not None else None
        if seat is None or pid in w.propositions:
            return NO_CHANGE
        prop, hold = _mint_utterance(w, a.actor, pid, PLOT_MOOD, target, f"{PLOT_PREDICATE}:{seat}", None)
        edge = _commit_edge(w, a.actor, pid, a.id)

        def perform() -> None:
            w.propositions[pid] = prop
            w.add_tenure(hold)
            w.add_tenure(edge)
        return Change((Subject.entity("propositions", pid, earns=PLOT_LAID), Subject.edge(edge, earns=PLOT_LAID)), perform)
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
    its seat/incumbent-closure logic does not apply here, because nothing closes and no `via` is
    read.

    G4 -- WHAT IT NAMES: THE EDGE, whole -- the one write the row declares. It always moves
    (absent -> present: `add_tenure` mints a fresh Tenure, never overwrites one), so a `commit`
    that reaches this effect is never a no-op; the row's one refusal (the Proposition does not
    exist) is the typed precondition's, asked before this ever runs, and there is nothing left for
    the effect itself to decline.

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

    B28.08 (S1-D §4): THE WORD IS DRAWN AND ITS BAND IS ITS STRENGTH. The act is a `graded_tasks` row, so its band arrives on `res` (a lost draw folds to `commitment.failed`
    before this effect, `loop/resolve.py::_fold`, and opens no edge); the edge carries it as `Tenure.degree` (`determine`'s `_disposal` fills the same field), which
    `queries/world_q.py::commit_weight` reads through `Fixtures.degree_weight`. An act with no band (the arm `off`, a fold by hand) opens an edge with `degree` `None`, which weighs 1.0
    (the edge as before B28.08). The `"commit"` literal stays in `_commit_edge`, for the opener walk."""
    prop_id = _operand(a, "subject")
    nt = _commit_edge(w, a.actor, prop_id, a.id, None if res is None else res.degree)
    return Change((Subject.edge(nt),), lambda: w.add_tenure(nt))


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

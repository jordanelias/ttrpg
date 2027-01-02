"""`decision/` -- THE CHARACTER SHEET AS THREE SPACES (v10 REM-30, plan position IN-47): creation,
development, chronicling. Design: `proposals/2026-10-07-character-sheet-spaces.md` and its
`## Review at B-H` -- reference, RATIFIED (Jordan, 2026-11-05, ED-IN-0349); nothing here ratifies it.

A management space *"reads the player's own `View`/`Question`/`Candidate` and emits acts, owning no
game state"* (A-25). In code each space is at most a `choose` callable, or a part of the one handed
to `SeasonDriver.season(choose, ...)` for the player's person; DELIBERATE calls it inside a map that
holds no token (`loop/deliberate.py`), so it cannot write -- `04` §A.2: *"a module with no token
cannot write"*. **No space here writes a `Person` field.** Every carrier change the player causes is
an act's, folded at RESOLVE (and the fold's two post-outcome writes, `_scar_witnesses` and
`_conviction_crisis`, which move OTHER persons' `scar`/`conviction` too).

  CREATION (arm C1)  `creation_sheet(persons)` reads the persons the world builder ALREADY SEATED;
                     `seat(rows, person_id, space)` is the player's pick, returned as the `overrides`
                     mapping `harness/play_surface.py::dispatching_chooser` reads -- the playable
                     `choose` dispatches on `p.id`. **No act, no write.** There is no cast-entry arm:
                     the corpus cast shape is closed (`corpus_run.TEMPLATE_CAST_KEYS`, no `pursuits` key), so
                     C1 is the review's fallback. `person_id=None` is THE ARM SWITCHED OFF and ships:
                     the mapping is `{}` and the run is the automated run (the control).
                     Arm C2 (a mid-campaign person) is CENSUS's `(Person, exists)` and is not built here.
  DEVELOPMENT        `development_space(fx, mint, pick, ...)` is a play-surface callback. It shows the
                     player `DevelopmentSheet` -- his own fields, View, Question, and the candidate set
                     `make_ranker` orders for him -- and packs the INDICES he picks through `release`,
                     the automated chooser's own packing step. **It ranks and selects; it never forms**:
                     an index outside the set is refused, so there is no second option generator. A pick
                     of every index in order IS `make_chooser` (the control); any other pick is a mover.
  CHRONICLING        `chronicle(p, fx=None)` -- **no act, no write**: the person's own `ledger` as held, his belief
                     per subject through `LedgerReader` (its comparator, not a copy; weighed when `fx` is given, B09.07), his `threads`
                     (B09.17: each `seen` claim paired with the claim its `why` names, where he holds both), and the PRESENT
                     values of `scar` and `conviction`. **It shows a scar as no event of its own, and a crisis as none**:
                     `_scar_witnesses` records its write in one `scar.taken` Event, appended to the
                     log and kept out of the list WITNESS reads (so no deposit), and the `fight`
                     row still withholds `scar.taken` from its own `emits:`; `_conviction_crisis`
                     writes `conviction` with no Event at all. So the sheet reads the PRESENT
                     values, never a history: no `causes[]` edge or WITNESS deposit records when or
                     by whose act a count rose or a creed folded. Giving it that history is a
                     writer's change (`loop/resolve.py`), never a space's.

THE SHEET HOLDS COPIES, SHALLOW EXCEPT WHERE IT MATTERS. Every field a sheet carries is a read-only copy of the
person's own carrier (`MappingProxyType`, tuples), so a client's `pick` is never handed a `Person` and cannot reach
one. `DevelopmentSheet.candidates` are DEEP copies and `release` packs the originals by the picked indices, so a
`pick` that mutated a `Candidate` changes nothing that is packed. Two contents are still live objects:
`Chronicle.ledger` (the `Claim`s) and `DevelopmentSheet.view` (`View.odds` closes over the World; named at
`loop/deliberate.py`, a CONVENTION).
The space functions themselves do hold `p`; the falsifier for a space that writes it is the G2 spy
(`tests/test_g2_token.py::test_g2_deliberate_mutates_no_store_by_any_route`, its spaces arm).

AX-2 binds this file like every file under `decision/`: no `World`, as an import, a name, an
attribute or a string (`tests/test_season_shape.py`, by path).
"""
from __future__ import annotations

import copy
import math
from dataclasses import dataclass, replace
from typing import Any, Callable, Iterable, Mapping, Optional, Sequence

from ...substrate.descriptors import ATTRIBUTE_GLOSSES, CAPABILITIES, attribute_key
from ..data.days import MET, Reach
from ..data.fixtures import DEFAULT_FIXTURES
from ..data.verbs import ASKED_KIND, KIND_VERB, TOPIC_OPERAND, spends_form
from ..data.rosters import (AFFILIATIONS, PERSON_DIED, PORTENT_DUE_LAPSING, PORTENT_ENEMY_PLACED, PORTENT_FAILING, PORTENT_GONE_QUIET, PORTENT_KINDS, PORTENT_UNREST,
                            SEASONS_OF_YEAR, SEEN_PREDICATE, STRIFE_KINDS)
from ..gaps import Forbidden
from ..queries.person_q import (
    BODY_KIND, HELD_BY_PREDICATE, HOLD_CLOSE_KINDS, HOLD_OPEN_KINDS, SEAT_FOUNDING_KINDS, LedgerReader, Value, attributed_deeds, believed_holder, believed_holder_claim,
    containing_rung_of, conviction_stand, decisiveness, era_known, era_seat, kind_engagement_sign, recognised, regard, unrest_signs)
from ..queries.person_q import account as _account
from ..state.carriers import Candidate, Claim, Person, PersonInterior, Question, View, fade_of, frozen
from ..state.ledgers import present_confidence
from .choose import TERM_NAMES, Ranked, chance_well, _payload_of, make_ranker, release, road_to_court
from .budget import row_reach
from .options import ledger_weigh, seat_of

def describe(key: str) -> str:
    """The gloss of a skill or an attribute: the leaf's text, no `World` (B04.02, DEF Edit 1). A skill is read by
    its name (`inquiry`), an attribute by its key, name or alias (`attr.mind.acuity`, `Reason`, `Cognition`).
    Raises `ValueError` for a name that is neither."""
    if key in CAPABILITIES:
        return CAPABILITIES[key].gloss
    attr = attribute_key(key)
    if attr is not None:
        return ATTRIBUTE_GLOSSES[attr]
    raise ValueError(f"{key!r} is neither a defined skill ({', '.join(CAPABILITIES)}) nor one of the ten attributes")


_LAW = ("IN-47 / A-25 -- a management space ranks and selects among the candidates the opening set "
        "formed and the persons the builder seated; it forms none and writes nothing")


# ---------------------------------------------------------------------------------------------------
# CREATION -- arm C1: the player picks a person the world builder already seated. No act, no write.
# ---------------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class CreationRow:
    """One seated person as the creation sheet shows him: the person-side fields world-gen wrote once
    (`capability` by `build_at`; `pursuits` by `build_at` or the realm builder; `conviction` by the realm
    builder only, `{}` on shipped data; `attributes` by the realm builder: a cast row's `stats:` over the sheet
    `state/carriers.py::generated_attributes` draws, when its `cast_attributes` switch is on, `{}` otherwise -- CR-20, the ten registry keys). A copy: the player
    reads it and picks an `id`."""
    id: str
    name: str
    cohort: bool             # `Person.is_cohort`, the carrier's own predicate, copied: a population row, not a single person
    capability: Mapping
    pursuits: Mapping
    conviction: Mapping
    attributes: Mapping
    holdings: tuple          # ((tenure kind, object id), ...): his own live Tenures, `holdings_pairs(p.tenures)`, the pairs `Situation.holdings` shows


def creation_sheet(persons: Iterable[Person]) -> tuple:
    """The creation sheet: one `CreationRow` per seated person, in id order (a pick list, not a ranking).
    `persons` is what the caller already holds (`w.persons.values()` before the first season). A row's `holdings` are
    `holdings_pairs(p.tenures)` (a seat's place in the world is the first thing a player weighs): every person Tenure is
    appended to its subject's `Person.tenures` (`state/world.py::add_tenure`), the list `Situation` and `DevelopmentSheet`
    read, so no World and no caller's reader is needed. Writes nothing."""
    return tuple(CreationRow(p.id, p.name, p.is_cohort, frozen(p.capability), frozen(recognised(p, p.pursuits)),
                             frozen(p.conviction), frozen(p.attributes), holdings_pairs(p.tenures))
                 for p in sorted(persons, key=lambda q: q.id))


def seat(rows: Sequence[CreationRow], person_id: Optional[str], space: Callable[..., list]) -> dict:
    """THE CREATION ARM: the player's pick, as the `overrides` mapping `dispatching_chooser(auto, overrides)`
    reads -- `{person_id: space}`. `None` is the arm switched off (`{}`, the automated run).

    A `person_id` the creation sheet does not hold is REFUSED: C1 seats a person the builder already seated
    and mints none (a minted person is H-51's / CENSUS's, arm C2, and a cast entry has no shape to take)."""
    if person_id is None:
        return {}
    if person_id not in {r.id for r in rows}:
        raise Forbidden(f"creation seated {person_id!r}, which the world builder did not seat",
                        "IN-47 C1", law=_LAW)
    return {person_id: space}


# ---------------------------------------------------------------------------------------------------
# DEVELOPMENT -- the player's own View/Question/Candidate into the chooser slot.
# ---------------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class DevelopmentSheet:
    """What the player sees for his person at one deliberation. `candidates` is `make_ranker`'s order, then the `held` --
    the shipped policy's ranking over his own candidate set -- shown, never imposed; `budget` is his
    season remainder (`ask_budget()`). The own-field copies are the inputs `make_chooser` admits
    (`pursuits`, `stance`, `conviction`, `scar`) plus `body` and `capability`, and (B04.13) `attributes`, `thread_sensitivity`, `heritage` and `tenures` (his live edges as
    `(kind, object)`: seats, oaths, commits, residence); derived lines
    (`crisis_weights`' shifted weights) stay derived and are not stored here, with one line SHOWN
    that the person does not hold: `decisiveness`, `person_q.decisiveness(p, scar_weight_shift)` read once when the
    sheet is built -- how firmly his pursuits point one way, the length of his projected pursuit vector, which the
    draw's temperature is read against. The person stores nothing."""
    person_id: str
    view: View
    question: Question
    candidates: tuple
    budget: int
    capability: Mapping
    pursuits: Mapping
    stance: tuple
    conviction: Mapping
    scar: Mapping
    body: int
    # B04.13 (CAP A8): the person's own state the play surface shows, copies only. No derived pool is stored: the play surface
    # asks `View.odds` per candidate, as the chooser does.
    attributes: Mapping
    thread_sensitivity: Optional[int]
    heritage: Optional[str]
    tenures: tuple
    decisiveness: float          # derived, B10.27: `person_q.decisiveness(p, fx.get("scar_weight_shift"))`
    asked_index: int = 0         # B34.16: the place in `View.questions` of the question the sheet is ranked for (`question` is that question; 0 is the shipped ranking)
    terms: tuple = ()            # v19 PAGE: the `score_terms` of each candidate, as that ranking summed them; `offer` reads them here and does not rank again
    withheld: tuple = ()         # v19 PAGE: what that walk declined on his own state, `(verb, subject, unmet)`
    ruled_out: tuple = ()        # v19 OFFERS: what it ruled out on what he believes, `(verb, subject, the clause that stops it)`
    lines: tuple = ()            # `ED-IN-0606` D: the acts that are lines of theirs (`Person.lines`); nothing is ever left off `candidates` for one
    held: int = 0                # how many of `candidates`, the last, a line of theirs struck: what they would not do of themselves


def holdings_pairs(tenures: Sequence[Any]) -> tuple:
    """`((tenure kind, object id), ...)` of the LIVE Tenures in `tenures`, in the order given: the one spelling of what a person holds that `DevelopmentSheet.tenures`,
    `Situation.holdings` and `CreationRow.holdings` all show, so the three are equal."""
    return tuple((t.kind, t.object) for t in tenures if t.live)


class Picks(list):
    """A player's picks, and where they go round the town they are in, whom they call on first and on what (`calls`, a `choose.FollowUp`): one scene and one day, which holds whatever else they
    picked that a visit can, and the questions they go on to ask (`loop/resolve.py::_follow_ups`)."""
    calls: Any = None


def development_space(fx: Any, mint: Callable[[str, str, str], str],
                      pick: Callable[[DevelopmentSheet], Sequence[int]],
                      verbs: Optional[frozenset] = None,
                      draw: Optional[Callable[[str, str], Any]] = None,
                      ask: Optional[Callable[["Situation"], int]] = None) -> Callable[..., list]:
    """A play-surface callback `(p, v, s, ask_budget, auto) -> list[Scene]` for the player's person; `p` is the
    `PersonInterior` DELIBERATE hands `choose` (B03.58), the same type, so the space cannot assign to the person.

    `pick(sheet)` returns INDICES into `sheet.candidates`, in the order the player would spend his
    budget. The space refuses an index out of range or repeated (`Forbidden`), then packs the picked
    candidates through `release` -- the same step, the same `fx`/`mint` the automated chooser
    uses -- so a player's act has the automated act's shape. `auto` (the delegate) is not called: the
    sheet already carries what it would rank. Build it with the arguments the caller gave
    `make_chooser`; a different `verbs` or `draw` is a different candidate set, not this space's control.

    `ask(situation) -> int` (B34.16) is his pick of one of the questions asked of him, an index into `situation.asked` (`View.questions`, in attention order).
    A pick past the first RANKS ON THAT QUESTION (`rank` over the View `_asked_on` rebuilds on it, as `opening_set` reads its referents from `View.question`): the
    candidates are the ones the picked question forms, the sheet's `question` is the one picked and the Scenes his pick packs are occasioned by it (at `ask` 0 under the `all` / `one_per_source` aggregation rules `sheet.question` is the
    synthetic aggregate `questions.py` builds, `q:agg:...`, not `situation.asked[0]`). `None`, or a pick of the first question, is the shipped ranking: the automated
    chooser is untouched, and a space built with no `ask` is `make_chooser`'s control as before. An index outside `asked` is refused (`Forbidden`)."""
    watched: list = []
    declined: list = []
    ruled: list = []
    rank = make_ranker(fx, verbs, draw, lambda _p, _q, ranked, terms, _sampled: watched.append((ranked, terms)), declined, ruled)

    def space(p: PersonInterior, v: View, s: Any, ask_budget: Callable[[], int], auto: Any = None) -> list:
        q = getattr(v, "question", None)
        if q is None:
            return []
        n = ask_budget()
        at = 0
        if ask is not None:
            at = int(ask(situation(p, v, lambda: n)))
            if not 0 <= at < max(len(v.questions), 1):
                raise Forbidden(f"{p.id}'s pick of question {at} is not one of the {len(v.questions)} asked of him", "IN-47 rule 1", law=_LAW)
        if at > 0:
            q = v.questions[at]
        watched.clear()
        declined.clear()
        ruled.clear()
        ranked = road_to_court(rank(p, _asked_on(v, q) if at > 0 else v), getattr(n, "court", None), p, n, fx)
        # `ED-IN-0606` D: what the person's own lines struck from their order is offered all the same, last, and may be chosen
        held = ranked.held
        cands = [*ranked, *(c for c, _ in held)]
        terms_of = {id(c): t for c, t in (*(zip(*watched[-1]) if watched else ()), *held)}
        sheet = DevelopmentSheet(p.id, v, q, tuple(copy.deepcopy(c) for c in cands), n, frozen(p.capability),
                                 frozen(recognised(p, p.pursuits)), tuple(p.stance), frozen(p.conviction),
                                 frozen(p.scar), p.body, frozen(p.attributes), p.thread_sensitivity, p.heritage,
                                 holdings_pairs(p.tenures),
                                 decisiveness(p, fx.get("scar_weight_shift"), hold=fx.get("scar_hold"), mass=fx.get("scar_primary_mass")), at,
                                 tuple(tuple(terms_of.get(id(c)) or (0.0,) * len(TERM_NAMES)) for c in cands),
                                 tuple(d for d in declined if verbs is None or d[0] in verbs),
                                 tuple(d for d in ruled if verbs is None or d[0] in verbs), p.lines, len(held))
        picks = pick(sheet)
        calls = getattr(picks, "calls", None)
        chosen = [int(i) for i in picks]
        if len(set(chosen)) != len(chosen) or any(not 0 <= i < len(cands) for i in chosen):
            raise Forbidden(f"{p.id}'s pick {chosen} is not a selection from the {len(cands)} candidates "
                            f"his opening set formed", "IN-47 rule 1", law=_LAW)
        # v17 M.C: to take the ranking whole, in its order (`take_ranked`: every row but what a line of theirs held), is to let the shipped policy decide, so it IS the ranker's order, with all it carries (`Ranked`: `leans`, and `decide`, which
        # `World.booked` carries over a season's end). Anything he picks out himself is what he means to do and is asked nothing; it keeps only what the ranker's strike kept
        # (`Ranked.forgone_of`, B10.24), so a Scene it packs names what their own lines struck, and what it crosses, as the automated chooser's does, and `decide` stays off (a pick is no
        # sampled order).
        if chosen == list(range(len(ranked))):
            picked = ranked
        else:
            picked = Ranked(cands[i] for i in chosen)
            picked.forgone_of = ranked.forgone_of
        if calls is not None:
            picked = Ranked((Candidate(KIND_VERB[ASKED_KIND], calls.who, {TOPIC_OPERAND: calls.on}), *picked))
            picked.forgone_of, picked.visit = ranked.forgone_of, True
        return release(p, picked, n, fx, mint, q)
    return space


def take_ranked(sheet: DevelopmentSheet) -> range:
    """The pick that takes the shipped ranking whole -- the development space's CONTROL: seated with it,
    the player's person decides exactly as `make_chooser` would (same scenes, same `content_hash`): what a line of theirs holds is not in it."""
    return range(len(sheet.candidates) - sheet.held)


# ---------------------------------------------------------------------------------------------------
# SITUATION AND OFFER (B34.02) -- what is in front of him and what he may do. Readers: no act, no write, no draw of their own.
# ---------------------------------------------------------------------------------------------------

def _occasion_of(asked: Sequence[Question], subject: Optional[str]) -> Optional[str]:
    """The id of the first of `asked` that names `subject` among its referents (plain or classed): a candidate's occasion, `OfferRow.occasion`'s one owner. `None` for no subject, or a subject no question names (a standing candidate)."""
    if subject is None:
        return None
    return next((a.id for a in asked if subject in a.referents or subject in {r for r, _ in a.classes}), None)


def _asked_on(v: View, q: Question) -> View:
    """`v` rebuilt on the question `q` (one of `v.questions`): `View` is a slotted class, not a dataclass, and `opening_set` reads the referents from `View.question`,
    so a pick of a later question ranks on this View. Same holder, ids, questions, odds query and handed-down surfaces (`strands`, `calendar`, `head_seats`, `strand_facts`); `k` is the ids it already holds."""
    return View(v.holder, list(v.claim_ids), max(len(v.claim_ids), 1), q, v.questions, v.odds,
                v.strands, v.calendar, v.head_seats, v.strand_facts)


@dataclass(frozen=True)
class AskedRow:
    """One question that demands his attention, as `View.questions` carries it (`questions_for`'s, in `attention_key` order), and the claim of HIS
    that its `about` names where that is one of his own (`None` otherwise: a seat, a record, a place).
    B38.75 (the slate, A-48): `ground` is the name of the first occasion `Question.occasions` carries (the circumstance that raised it: an `OCCASION_TERMS` member), `None` where it carries
    none; `mandatory` is `Question.mandatory` (he may not pass it over); `story` is the id of the first of his stories (`StoryRow.id`) whose subject or referents hold a referent of the
    question, `None` where none does. All three are defaulted, so a row built by hand reads as it did."""
    question: Question
    claim: Optional[Claim]
    ground: Optional[str] = None
    mandatory: bool = False
    story: Optional[str] = None


@dataclass(frozen=True)
class Situation:
    """WHAT IS IN FRONT OF HIM NOW: his budget, his own fields (copies, as `DevelopmentSheet`'s), what he holds, and the questions asked of him.
    `holdings` is `((tenure kind, object id), ...)` of his own live Tenures -- the same read `DevelopmentSheet.tenures` makes (`OwnStateReader` answers
    `held_by` of one object and enumerates nothing, so the person's own `tenures` are read here as they are there). `asked` is `View.questions`,
    which `questions_for` sorted by `attention_key`: no second generator. Lane 28's readings (who occupies him, which petitions wait) join in B28."""
    person_id: str
    budget: int
    body: int
    capability: Mapping
    pursuits: Mapping
    stance: tuple
    conviction: Mapping
    scar: Mapping
    holdings: tuple
    asked: tuple


def situation(p: PersonInterior, v: View, ask_budget: Callable[[], int]) -> Situation:
    """The `Situation` of `p` at the deliberation `v` was built for; `ask_budget()` is the season remainder, as the chooser asks it. Writes nothing."""
    return Situation(p.id, ask_budget(), p.body, frozen(p.capability), frozen(recognised(p, p.pursuits)), tuple(p.stance),
                     frozen(p.conviction), frozen(p.scar), holdings_pairs(p.tenures),
                     _asked_rows(p, v))


@dataclass(frozen=True)
class OfferRow:
    """One candidate he may take, in `make_ranker`'s order. `candidate` is a deep copy; `occasion` the id of the first `asked` question that names
    `candidate.subject` among its referents (plain or classed), `None` for a standing candidate; `terms` the `score_terms` tuple the chooser summed
    (`make_ranker`'s `watch` hook is its one source); `odds` what he BELIEVES of doing it well (`choose.chance_well`:
    a chance, or `None` where nothing prices the candidate), which may be wrong; `reach` how it would reach and the days it takes
    (`data/days.py::Reach`: a meeting and a written piece each spend one of a five; `spends` says which)."""
    candidate: Candidate
    occasion: Optional[str]
    terms: tuple
    odds: Optional[float]
    reach: Reach
    spends: str = ""            # v19 FREE WORDS: which of his counts beginning it spends (`data/verbs.py::spends_form`; a court, one of the five)
    line: bool = False          # `ED-IN-0606` D: a line of theirs (`Person.lines`); doing it crosses it

    def value(self, which: str) -> Value:
        """The `pursuit` or `stance` term of this row as the player met it, for `person_q.explain` (the index is `choose.TERM_NAMES`', its one owner)."""
        return Value(which, self.candidate.subject, self.candidate.verb, float(self.terms[TERM_NAMES.index(which)]))


@dataclass(frozen=True)
class WithheldRow:
    """A verb his OWN state declined (`opening_set`'s own-state decline, shown): `unmet` names the own-state conjunct of its cell that read False."""
    verb: str
    subject: Optional[str]
    unmet: str


@dataclass(frozen=True)
class Offer:
    rows: tuple          # make_ranker's order
    withheld: tuple      # own-state declines only
    ruled_out: tuple = ()      # v19 OFFERS: ruled out by belief (`WithheldRow`, `unmet` the clause that stops it)
    held: int = 0              # how many of the last rows they would not take of themself: a line of theirs holds them back, or the thing would not come to their mind (ED-IN-0656)


def offer(p: PersonInterior, sheet: DevelopmentSheet, reach: Callable[..., Reach] = row_reach) -> Offer:
    """WHAT HE MAY DO, read off the `sheet` of this deliberation: its candidates in its order (so `[i]` is the index a pick names), each with the terms that ranking summed, his
    believed chance of doing it well, and how it reaches (its form and days: `reach` is his allowance's own, `Allowance.reach`, else what the row alone says); and the verbs his
    own state withheld from that walk. Forms nothing, ranks nothing and writes nothing."""
    v = sheet.view
    odds = getattr(v, "odds", None)
    asked = tuple(v.questions)
    reaches = [reach(c.verb, _payload_of(c), seat_of(p, c)) for c in sheet.candidates]
    rows = tuple(OfferRow(copy.deepcopy(c), _occasion_of(asked, c.subject), tuple(t),
                          None if odds is None else chance_well(p, c, odds), r, MET if r.calls else spends_form(r.form, c.verb), c.verb in sheet.lines)
                 for c, t, r in zip(sheet.candidates, sheet.terms, reaches, strict=True))
    return Offer(rows, tuple(WithheldRow(*d) for d in dict.fromkeys(sheet.withheld)), tuple(WithheldRow(*d) for d in dict.fromkeys(sheet.ruled_out)), sheet.held)


# ACCOUNT (B34.03) -- what he has learned since a point, from his own ledger and nothing else. `AccountRow` and `account` live in `queries/person_q.py`
# (B36.08: the journal, a person-side Query, is built over them and `person_q` may not import `decision/`); `account` here wraps it for the older
# callers (`play_surface` and tests) and, given his View or the settings, fills the two fields B38.75 added (below).


def account(p: PersonInterior, since: tuple, v: Optional[View] = None, fx: Any = None) -> tuple:
    """`person_q.account(p, since)`, and, where handed his View `v` or the settings `fx` (B38.75, surface 3), each row's `story` (the id of the first of his stories the claim belongs to:
    the claim is one of its moves, or its subject is one of its referents) and `firmness` (`firmness(present confidence, fx)`; `fx` defaults to `DEFAULT_FIXTURES`, as `journal`'s bound
    does). Handed neither, the rows are `person_q.account`'s, untouched. Reads his ledger and the View's strands; writes nothing."""
    rows = _account(p, since)
    if v is None and fx is None:
        return rows
    fx = DEFAULT_FIXTURES if fx is None else fx
    index = _story_index(p, v) if v is not None else ()
    tick, decay = fade_of(p)
    return tuple(replace(r, story=_story_of(r.claim, index),
                         firmness=firmness(present_confidence(r.claim.confidence, r.claim.when, tick, decay), fx)) for r in rows)


# ---------------------------------------------------------------------------------------------------
# THE PLOT AS HE IS SHOWN IT (B38.75, `30_GO_F`): the marker, his stories, the portents, the recap, and how he stands to another. Every reader is person-side:
# his own ledger, own state and own edges, and the plain values the resolver handed down on his View (`strands`, `strand_facts`, `calendar`, `head_seats`). None takes
# the containment tree, draws, writes or holds a token, and the chooser reads none of them, so the automated run is unmoved.
# ---------------------------------------------------------------------------------------------------

#: THE THREE NAMES OF HOW FIRMLY HE HOLDS A BELIEF (a firmness grade, `U1`'s word: not a band). `firmness` is their one owner.
FIRMNESS_GRADES = ("firm", "half", "doubted")
#: THE THREE NAMES OF HIS REGARD FOR ANOTHER, as the marker shows it. `regard_band` is their one owner; `B38.76`'s `telling.yaml` keys on these.
REGARD_BANDS = ("well", "indifferent", "ill")
#: HOW HE STANDS TO ANOTHER MAN (surface 8). `standing_to` is their one owner.
STANDINGS_TO = ("of_your_mind", "apart", "against", "unknown")


def firmness(confidence: int, fx: Any) -> str:
    """HOW FIRMLY A BELIEF OF CONFIDENCE `confidence` IS HELD, named in three grades: `firm` from two thirds of `Fixtures confidence_default` up, `half` from one third, `doubted` below.
    The cuts and the names are `[ASSUMPTION; low; Jordan to correct; revert: show the number]`: no banding of confidence exists in the tree (`descriptor_registry.yaml` leaves a band's
    names unauthored), so this is the one place they are written. Integer arithmetic, so the two cuts are exact."""
    top = int(fx.get("confidence_default"))
    if 3 * confidence >= 2 * top:
        return FIRMNESS_GRADES[0]
    return FIRMNESS_GRADES[1] if 3 * confidence >= top else FIRMNESS_GRADES[2]


def regard_band(amount: float) -> str:
    """THE BAND OF A REGARD (`person_q.regard`'s number): `well` above 0, `ill` below 0, `indifferent` at 0 [ASSUMPTION; low; Jordan to correct; revert: show the number]. The sign is
    the one test `enemy_placed` already reads (*regards below 0*), so the marker and the portent cannot disagree about who is an enemy."""
    return REGARD_BANDS[0] if amount > 0 else REGARD_BANDS[2] if amount < 0 else REGARD_BANDS[1]


def _now(p: Any, v: View) -> int:
    """THE TICK HE IS AT: `year * len(SEASONS_OF_YEAR) + season` of the handed `calendar` (`loop/deliberate.py` builds it as `(tick // len, tick % len)`), else the tick his claims are read at."""
    return v.calendar[0] * len(SEASONS_OF_YEAR) + v.calendar[1] if len(v.calendar) == 2 else fade_of(p)[0]


@dataclass(frozen=True)
class EraMarker:
    """SURFACE 1: the year and season, and the era as he holds it. `holder` is who he BELIEVES holds the realm's head seat (`person_q.era_known`: his newest `held_by` claim, so a dead king
    is still served by a man no claim has reached, A-33), `standing` a `rosters.yaml: era_rule_standings` member or `unknown`, `conditions` the `era_conditions` he holds an open
    realm-placed strand of. `as_of` is `(when, lap)` of the newest claim the reading rests on (the `held_by` claim of the seat read, and the opening claims of the strands that trouble the realm),
    `()` where he holds none: the reading is that old. `regard` is the band of his regard for `holder` (`regard_band`; `indifferent` where there is no holder). `year` and `season` are
    `0` where the View was handed no `calendar`."""
    year: int
    season: int
    holder: Optional[str]
    standing: str
    conditions: tuple
    as_of: tuple
    regard: str


def marker(p: PersonInterior, v: View, fx: Any = None) -> EraMarker:
    """THE MARKER OF `p` AT `v` (surface 1). `fx` is the settings `regard` reads (`DEFAULT_FIXTURES` when not handed, the shipped reading). Reads his ledger and his View; the realm-placed
    strands he reads open are `v.strand_facts`', so a View handed none reads no condition. Writes nothing."""
    fx = DEFAULT_FIXTURES if fx is None else fx
    held = {c.id: c for c in p.ledger}
    facts = {f[0]: f for f in v.strand_facts}
    troubling = [s for s in v.strands if s.id in facts and facts[s.id][2] and not facts[s.id][1]]
    holder, standing, conditions = era_known(p, v.head_seats, tuple(m.kind for s in troubling for m in s.moves))
    rests = []
    seat = era_seat(p, v.head_seats)
    if seat is not None:
        rests.append(believed_holder_claim(p, seat))
    if conditions:
        rests.extend(held[m.event] for s in troubling for m in s.moves if m.kind in STRIFE_KINDS["opens"] and m.event in held)
    as_of = max(((c.when, c.lap) for c in rests), default=())
    year, season = v.calendar if len(v.calendar) == 2 else (0, 0)
    return EraMarker(year, season, holder, standing, conditions, as_of, regard_band(regard(p, holder, fx)) if holder is not None else REGARD_BANDS[1])


@dataclass(frozen=True)
class StoryRow:
    """SURFACE 2: one strand he holds. `id` is the strand's id (`Strand.id`: the id of its EARLIEST move, which is not always the claim that opened it: a content opener's pulled prior can come first); `opened_on` the kind it opened on; `subject` what it is about (`Strand.subject`, sorted);
    `rung` where it sits; `parties` the persons he knows in it, sorted; `own` that one of its moves is his own deed; `last` the claim of its last move; `concluded` that he reads it over
    (`View.strand_facts`; `False` where none was handed); `slot` the rung that presents it, `None` where it is not presented (its rung holds only `flow_capacity` of them, open ones before concluded, the newest first; nothing groups the rest under a rung above)."""
    id: str
    opened_on: str
    subject: tuple
    rung: Optional[str]
    parties: tuple
    own: bool
    last: Claim
    concluded: bool
    slot: Optional[str]


def opened_on(strand: Any) -> str:
    """THE KIND A STRAND OPENED ON: its first opening move's kind (`moves[0]` can be a content opener's pulled prior, which did not open it), else its first move's, else `""` for a strand of no move.
    The one reading: `StoryRow.opened_on`'s, `harness/chronicle.py`'s telling's and `harness/strife.py`'s."""
    return next((m.kind for m in strand.moves if m.opens), next((m.kind for m in strand.moves), ""))


def _story_index(p: PersonInterior, v: View) -> tuple:
    """`((StoryRow, Strand), ...)` in `v.strands`' order: the one build of his stories, which `stories`, the slate and the account read. A strand whose last claim his ledger no longer holds is
    not shown (a View built from another ledger shows nothing of it)."""
    held = {c.id: c for c in p.ledger}
    facts = {f[0]: f for f in v.strand_facts}
    built = []
    for s in v.strands:
        last = held.get(s.moves[-1].event)
        if last is not None:
            built.append((s, last, bool(facts[s.id][1]) if s.id in facts else False))
    at_rung: dict = {}
    for i, (s, last, _concluded) in enumerate(built):
        if s.rung is not None and s.id in facts:
            at_rung.setdefault(s.rung, []).append(i)
    slotted: dict = {}
    for rung, idxs in at_rung.items():
        capacity = max(facts[built[i][0].id][3] for i in idxs)
        idxs.sort(key=lambda i: (built[i][2], -built[i][1].when, -built[i][1].lap, built[i][0].id))
        slotted.update({i: rung for i in idxs[:capacity]})
    return tuple((StoryRow(s.id, opened_on(s), tuple(sorted(s.subject)), s.rung, tuple(sorted(s.parties)),
                           any(m.doer == p.id for m in s.moves), last, concluded, slotted.get(i)), s)
                 for i, (s, last, concluded) in enumerate(built))


def _story_of(c: Claim, index: tuple) -> Optional[str]:
    """The id of the story of `index` that claim `c` belongs to: the first of which it is one of the moves; where it is a move of none, the first of whose referents its subject is."""
    return (next((row.id for row, s in index if c.id in {m.event for m in s.moves}), None)
            or next((row.id for row, s in index if c.subject in s.referents), None))


def stories(p: PersonInterior, v: View) -> tuple:
    """SURFACE 2: his stories, one `StoryRow` per strand `v.strands` hands him, in the order their first claims landed. Reads his ledger and the View; writes nothing."""
    return tuple(row for row, _s in _story_index(p, v))


def _asked_rows(p: PersonInterior, v: View) -> tuple:
    """`AskedRow` of each question in `v.questions`, in order (SURFACE 4, the slate): `situation`'s one build."""
    mine = {c.id: c for c in p.ledger}
    index = _story_index(p, v)
    return tuple(AskedRow(q, mine.get(q.about), q.occasions[0][1] if q.occasions else None, q.mandatory,
                          next((row.id for row, s in index if (s.referents | s.subject) & set(q.asked_about())), None)) for q in v.questions)


@dataclass(frozen=True)
class PortentRow:
    """SURFACE 6: a sign he reads from what he holds that something is coming. `kind` is a `rosters.yaml: portent_kinds` member; `subject` the person, rung, seat or story it is about;
    `basis` the ids of the claims, or of his own edges, it is read from (never empty: a portent with no basis is not emitted); `firmness` a grade of the weakest claim in the basis (`firm` where
    it rests on his own edges alone). It is a reading of his beliefs and may be false, as an omen is."""
    kind: str
    subject: str
    basis: tuple
    firmness: str


def portents(p: PersonInterior, v: View, fx: Any = None) -> tuple:
    """SURFACE 6: the portents he reads, in `portent_kinds` order and then by subject. `fx` is the settings `regard` and the estimate window read (`DEFAULT_FIXTURES` when not handed). Each kind's
    reading is its own, below; every one reads his ledger, his own edges and his View, and cites what it read. Writes nothing."""
    fx = DEFAULT_FIXTURES if fx is None else fx
    window = fx.get("estimate_window_seasons")
    tick, decay = fade_of(p)
    now = _now(p, v)
    mk = marker(p, v, fx)
    referents = tuple(dict.fromkeys(r for q in v.questions for r in q.asked_about() + tuple(r for r, _c in q.classes)))
    found: dict = {}                       # (kind, subject) -> [claims, edge ids]

    def sign(kind: str, subject: str, claims=(), edges=()) -> None:
        if claims or edges:
            into = found.setdefault((kind, subject), ([], []))
            into[0].extend(c for c in claims if c not in into[0])
            into[1].extend(e for e in edges if e not in into[1])

    # failing: his claims of `body.changed` on the man he believes holds the head seat, or a seat his questions are about
    for x in dict.fromkeys(h for h in [mk.holder] + [believed_holder(p, r) for r in referents] if h is not None and h != p.id):
        sign(PORTENT_FAILING, x, [c for c in p.ledger if c.subject == x and c.predicate == BODY_KIND])
    # due_lapsing: his own termed edge whose term ends within a year of now
    for t in p.tenures:
        if t.live and t.term is not None and now <= t.term.matures_at <= now + len(SEASONS_OF_YEAR):
            sign(PORTENT_DUE_LAPSING, t.object, edges=[t.id])
    # enemy_placed: a believed holder of a seat his questions are about, whom he regards below 0
    for r in referents:
        h = believed_holder(p, r)
        if h is not None and h != p.id and regard(p, h, fx) < 0:
            sign(PORTENT_ENEMY_PLACED, h, [believed_holder_claim(p, r)])
    # unrest: signs of unrest he holds on the rung he lives in and the rungs his stories sit at (`person_q.stability` below 0 is `unrest_signs` non-empty). NOT narrowed to the rungs of his own ancestry:
    # the View carries no containment tree, so a story's rung is read as it sits, wherever that is.
    for rung in dict.fromkeys([containing_rung_of(p)] + [s.rung for s in v.strands]):
        if rung is not None:
            sign(PORTENT_UNREST, rung, unrest_signs(p, rung, window))
    # gone_quiet: a story he reads open whose last claim is older than the estimate window
    for row in stories(p, v):
        if not row.concluded and now - row.last.when > window:
            sign(PORTENT_GONE_QUIET, row.id, [row.last])
    order = {k: i for i, k in enumerate(PORTENT_KINDS)}
    return tuple(PortentRow(kind, subject, tuple(c.id for c in claims) + tuple(edges),
                            firmness(min(present_confidence(c.confidence, c.when, tick, decay) for c in claims), fx) if claims else FIRMNESS_GRADES[0])
                 for (kind, subject), (claims, edges) in sorted(found.items(), key=lambda kv: (order[kv[0][0]], kv[0][1])))


@dataclass(frozen=True)
class Recap:
    """SURFACE 5: what changed since `since`. `marker_before` is the marker the caller held then, `marker_after` the one now; `opened`, `turned` and `closed` are `StoryRow.id`s (a story
    opened since, one that took a move since and stands, one that took its concluding move since; a story opened and concluded since is in `opened` and in `closed`); `deaths` and `seats` are `AccountRow`s kept apart (A-33: a death is learned apart from a seat's
    change, so a death and a vacancy are two lines); `waits` the questions he may not pass over (`AskedRow.mandatory`); `unattributed` the number of changes he learned of with no author. His own
    appointments and waiting petitions are not in `waits`: no carrier of either has landed (`28`'s visitor rows)."""
    marker_before: EraMarker
    marker_after: EraMarker
    opened: tuple
    turned: tuple
    closed: tuple
    deaths: tuple
    seats: tuple
    waits: tuple
    unattributed: int


def recap(p: PersonInterior, v: View, since: tuple, before: EraMarker, fx: Any = None) -> Recap:
    """SURFACE 5: the recap of `p` since `since` (`(tick, lap)`, `account`'s key) against the marker `before`. Composed on `marker`, `stories`, `account` and `situation`'s slate; writes nothing."""
    since = tuple(since)
    rows = account(p, since, v, fx)
    held = {c.id: c for c in p.ledger}
    opened, turned, closed = [], [], []
    for row, s in _story_index(p, v):
        landed = (row.last.when, row.last.lap) >= since
        began = held.get(s.id)
        if began is not None and (began.when, began.lap) >= since:
            opened.append(row.id)
        elif landed and not row.concluded:
            turned.append(row.id)
        if landed and row.concluded:
            closed.append(row.id)
    seat_news = HOLD_OPEN_KINDS | HOLD_CLOSE_KINDS | SEAT_FOUNDING_KINDS | {HELD_BY_PREDICATE}
    return Recap(before, marker(p, v, fx), tuple(opened), tuple(turned), tuple(closed),
                 tuple(r for r in rows if r.claim.predicate == PERSON_DIED),
                 tuple(r for r in rows if r.claim.predicate in seat_news and r.claim.predicate != PERSON_DIED),
                 tuple(a for a in _asked_rows(p, v) if a.mandatory), sum(1 for r in rows if r.unattributed))


def standing_to(p: PersonInterior, other: str) -> str:
    """SURFACE 8: HOW HE STANDS TO `other`, one of `STANDINGS_TO`, from his own claims of `other`'s deeds (`person_q.attributed_deeds`) whose kind engages an affiliation
    (`affiliation_engagement`): over each such (deed, affiliation) pair the term is `conviction_stand(p, affiliation)` times the sign of the kind's cell, and the answer is the sign of their mean
    (`of_your_mind` above 0, `against` below, `apart` at 0: he stands on none of what they engage, or it cancels); `unknown` where no claim of his engages one. It takes `other`'s id and reads
    only HIS vector and ledger, never `other`'s `conviction`."""
    terms, signs = [], {}
    for c in attributed_deeds(p.ledger, other):
        for a in sorted(AFFILIATIONS):
            if (c.predicate, a) not in signs:
                signs[c.predicate, a] = kind_engagement_sign(c.predicate, a)
            if signs[c.predicate, a]:
                terms.append(conviction_stand(p, a) * signs[c.predicate, a])
    if not terms:
        return STANDINGS_TO[3]
    mean = math.fsum(terms) / len(terms)
    return STANDINGS_TO[0] if mean > 0 else STANDINGS_TO[2] if mean < 0 else STANDINGS_TO[1]


# ---------------------------------------------------------------------------------------------------
# CHRONICLING -- a reader of the person's own record. No act, no write.
# ---------------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class Chronicle:
    """A person's own record as he holds it. `ledger` is his claims in the order he holds them (unknowns
    stay unknown, false beliefs stay believed); `beliefs` is, per subject he holds a claim on (first
    held first), the one claim `LedgerReader.latest_about` would offer -- recency then confidence, the
    reader's comparator, no salience.

    `scar` is split as the review's display rules require: (a) the pursuit side and the affiliation side
    are two rosters, never one list; (b) a count on a HELD affiliation is live, on an unheld one is
    history (a crisis rewrites only `conviction`). These are PRESENT values: no field records when, or by
    whose act, a count rose or a creed folded or was destroyed -- see the module docstring.

    B09.17: `threads` is, for each `seen` claim he holds whose `why` names a claim he still holds, the pair `(that claim's id,
    the id its `why` names)` -- the reader `Seen.why` lacked, what a person saw of one thing as the answer to another he saw. In
    ledger order. `()` wherever no `why` was deposited, which is every person at `Fixtures connection_chance` 0.0 (the control; 0.6 ships, B98.06)."""
    person_id: str
    ledger: tuple
    beliefs: tuple
    conviction: Mapping
    scar_pursuits: Mapping
    scar_affiliations_held: Mapping
    scar_affiliations_history: Mapping
    threads: tuple


def chronicle(p: Person, fx: Any = None) -> Chronicle:
    """The chronicling space over one person. Reads `p`'s own `ledger`, `scar` and `conviction`; writes
    nothing, emits nothing, and leaves `content_hash` unchanged whether or not it is called.

    B09.07: given the `fx` the caller already holds, `beliefs` reads through the ONE comparator -- `LedgerReader` with
    `queries/person_q.py::ledger_weigh(p, fx, tick)`, the `weigh` `opening_set` and `belief_contradicts` read his ledger by --
    so the sheet shows what he acts on and says. Without `fx` (a hand-built read) it is the plain comparator, as before.
    B09.17: `threads` pairs each `seen` claim he holds with the claim its `why` names, where he still holds both."""
    tick, decay = fade_of(p)                        # B09.01: the claims he would offer are ranked as he holds them now
    reader = LedgerReader(p.ledger, ledger_weigh(p, fx, tick) if fx is not None else None, tick=tick, decay=decay)
    subjects = list(dict.fromkeys(c.subject for c in p.ledger))     # first held first, each once
    aff = {k: n for k, n in (p.scar or {}).items() if k in AFFILIATIONS}
    held = set(p.conviction or {})
    held_ids = {c.id for c in p.ledger}
    threads = tuple((c.id, c.value.why) for c in p.ledger
                    if c.predicate == SEEN_PREDICATE and getattr(c.value, "why", None) in held_ids)
    return Chronicle(
        p.id, tuple(p.ledger),
        tuple((subj, reader.latest_about(subj)) for subj in subjects),
        frozen(p.conviction),
        frozen(recognised(p, {k: n for k, n in (p.scar or {}).items() if k not in AFFILIATIONS})),
        frozen({k: n for k, n in aff.items() if k in held}),
        frozen({k: n for k, n in aff.items() if k not in held}),
        threads)

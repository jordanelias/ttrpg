"""`queries/person_q.py` -- the ASKER-FIRST Query family, `04_CODE_ARCHITECTURE.md` §A.1's AX-2
row and §A.2's table.

> `queries/`  ownerless functions: world_q (World first) · **person_q (asker first)** · cache
>
> `queries/person_q` | owns **nothing** | may read **a `PersonInterior` snapshot only** | -- | --

⚠ **WHICH FUNCTIONS ARE HERE.** `budget` and `opening_set` are named BY `04:133` as `decision/`'s OWN
members -- *"`decision/` AX-2's island: questions · opening_set · choose · budget"* -- and `assemble` is
the `questions` member, same line. Nearly every function in
`world_q.py` takes `w: World` first; the helpers `named` and `_stamped` do not (04:116 splits the two
families by module, not by first parameter), and no check enforces the first-parameter rule: there is
no misfiled person-first Query in the world-side module, and the person-side scan below is what holds
the line.

⚠ **§A.3 ROW 2's PROPERTY IS THE POINT, NOT THE FILE COUNT.** *"one `Query` class holding both
families"* becomes *"two modules; the second cannot import the first"*, forced by T-f: *"in one
class, a person-side function calls a resolver-side one with no import to scan."* Splitting by
module makes that checkable: `test_person_q_cannot_reach_the_world_side` is the scan.

`decision/` MAY import this module (`04 §C.3`: *"`decision/` imports `person_q` and `data/`"*), and
does: `choose` and `options` read `stance_toward` and `said_of` from here. The AX-2 by-path scan
(`test_decision_package_never_names_world_anywhere_under_it`) is an allow-list: it forbids
`queries` from `decision/` and admits `queries.person_q` only; this module's own scan
(`test_person_q_cannot_reach_the_world_side`) still forbids `decision`, so the edge runs one way.
"""

from __future__ import annotations

import copy
import functools
import math
import operator
from collections import OrderedDict
from fractions import Fraction
from dataclasses import dataclass, replace
from typing import Any, Callable, NamedTuple, Optional

from engine.dice_engine.dice_engine import DEGREE_LABEL, Degree
from engine.dice_engine.fmath import ltr_sum
from engine.substrate.descriptors import CAPABILITIES
from engine.substrate.descriptors import (
    AFFILIATION_CONCERNS, HELD_LOW, HERITAGES, PEOPLE_OF, PURSUITS, about_mid, scale_of,
)

from ..data import requires as _requires
from ..data import verbs as _verbs
from ..data import affiliations as _aff
from ..data.content import gravity, offences              # v17 CRT-1: the offence rows a charge is read against; v19 SENTENCE: which is graver
from ..data.fixtures import DEFAULT_FIXTURES
from ..data.affiliations import AFFILIATION_CEILING, AFFILIATION_FLOOR, conviction_map, engagement
from ..data.instruments import ACCORD_FORM, ALSO_KEY, PEACE_LETTER, PROMISED_DEED, forborne, owed, HOMAGE_FORM
from ..data.rosters import GROWN_KINDS, PROMISE_SIGNS, SEASONS_OF_YEAR, territory_rung_id, BROKEN_OATH
from ..data.rosters import DEED_SHOWS, DEED_SMALL, KEPT_KINDS, ORDERING_ACTS, FEAR_PROOFS, FEAR_TAKES, FEELING_WORTH, SEEN_OF, SEEN_WORDS, THEIRS_WORTH      # ED-FA-0172: fear and respect
from ..data.rosters import WARNING_KINDS, is_warrant
from ..data.states import state_line
from ..data.rosters import ERA_HELD, ERA_TROUBLED, ERA_UNKNOWN, ERA_VACANT, STANCE_MAX, STRIFE_KINDS, require_member, roster
from ..data.rosters import AMBITION_KINDS, AXIS_SIDES, GOAL_DEEDS, REALM_HOUSES, SUCCESSIONS, FOREIGN_CAST, roster_list, slug          # ED-IN-0606: the deeds that serve an ambition, and who stands where
from ..data.rosters import BESIEGED_KINDS, CHALLENGE_WRONGS, ENDING_KINDS, HARM_GRADES, HINTS, OWN_WORTH, PLOT_PREDICATE, TAKEN_KINDS, TOWN_TAKEN, crowd_of, ERRAND_SEP
from ..data.rosters import ACCOUNT_FURTHER_KEY, ACCOUNT_SAID_KEY, ACCOUNT_TONGUE_KEY, UNKNOWN_HAND      # LITERATURE: what a paper says, and who by (`paper_words`)
from ..data.rosters import FAULT_SCALE, WORD_FAULTS
from ..data.rosters import NEVER_NEWS                        # v17 NEWS/2: what `said_of` never passes on
from ..data.rosters import PROCLAIMED                       # the verbs that proclaim an order (`ORDER_GIVEN_KINDS`)
from ..data.rosters import FORM_KEY                          # v12 B32.03: the content key naming an instrument's form (`kept`)
from ..data.instruments import INSTRUMENTS                   # v12 B32.01: the forms `kept` reads an instrument's clauses off
from ..data.pursuits import _AXES, pursuit_cosine_axes, to_axes   # `_AXES`: the sorted axis order, owned once
from ..data.requires import (
    CELL_STEMS, KNOWN_PERSON_CLAIM, OWN_STATE_STEMS, Observation, SHORTFALL_PREDICATE,
    UNKNOWN, WORLD_ONLY_STEMS, binding_of, evaluate,
)
from ..data.days import WROTE
from ..data.verbs import CLEARS_KEY, CONDEMNED_KIND, CONDEMNS_KEY, DENIES_KEY, NOT_SO, NO_PRECONDITION, VERB_TABLE
from ..data.rosters import (
    ABSENT_PREDICATE, AFFILIATIONS, CHANNEL_CLAIM_SOURCE, CLAIM_SOURCES, COUNTERPARTY_KINDS, COVERT_KINDS, DOER_SUBJECT_KINDS, FALSIFYING_KINDS, FORGED_KEY, PERSON_PREDICATES, matter_of_record, remove_distance, CRISIS_BANDS, DEGREE_STEP, DOMINANCE_KINDS, MATTERS, PERSON_DIED, PURSUIT_AXES, RECORD_CONTENT, REGARD_UNITS, SCAR_HOLDS, SEEN_PREDICATE, SELF_BELIEVED, capability_rows, require_use_site,
    roster, roster_map, task_share, ladder_ordinals, title_ordinal,
)
from ..data.rosters import APPROACH_REFUSED, SEASONS_OF_YEAR
from ..data.rosters import DONE_TO_HOLDER                    # v12 B25.23: the kinds whose untold claim is a deed done to its holder (`done_to_holder`)
from ..data.rosters import FACTION_BY_PROP, factions_compatible, known_by_its_people, HEAD_SEAT, HEAD_SEATS, faction_prop_id, is_faction_proposition, RUNG_KINDS, SEAT_ROW_BY_ID, SOVEREIGN_FACTION, seat_rank     # B21d.05: the seats, their faction and rank (`grievance_against`, `officers_named`)
from ..data import goals as _goals
from ..data.geography import on_ground
from ..data.goals import org_faction         # B21d.05: a seat's faction, the one rule (`office_factions`)
from ..data.cast import MEMBER_BAND          # B21d.05: CR-87's one-step bound on a build-time disaffection (`grievance_against`'s grudge)
from ..state.carriers import Claim, Person, PersonInterior, Said, fade_of
from .inputs import SIDE_SIGN, Item
from ..state.ledgers import present_confidence
from ..trace_log import TRACE

# B14.16, B42.13: THE OBSERVATION THAT NAMES THE HAND THAT STRUCK THE ACT'S ACTOR -- who struck him, the other party of a two-party fight.
# `loop/effects_combat.py::hand_observed` puts `(actor, "struck_by", <the other party>)` on the actor's `person.died` Event (the
# party left standing) or, where he is only wounded, on his `body.changed` Event (his opponent); WITNESS deposits it as an ordinary
# claim, and `deed_doer` reads it for both kinds. Was `fell_to_hand` (B14.16, for a felled man alone); renamed where it widened,
# since a wounded man did not fall to anyone (CLAUDE.md §4). The one spelling; the writer imports it from here.
HAND_PREDICATE = "struck_by"
HAND_KINDS = ("person.died", "body.changed", "arrest.made")      # the deeds a `struck_by` claim names the doer of


# THE READERS' CONTROL for `scar_hold` and `scar_primary_mass`, read off the one owner (`DEFAULT_FIXTURES`), never a literal here. A reader that holds the
# fixtures (`fx`, `w.fixtures`) passes its own; a hand-built read with none gets the control, as `scar_shift`'s `0.0` does.
_CONTROL_SCAR_HOLD = DEFAULT_FIXTURES.get("scar_hold")                 # [canonical: engine/season/data/fixtures.py §scar_hold (H-466)]
_CONTROL_SCAR_MASS = DEFAULT_FIXTURES.get("scar_primary_mass")         # [canonical: engine/season/data/fixtures.py §scar_primary_mass (H-469)]


#: `rosters.yaml: held_readings` (B38.01): the arms of `Fixtures.held_reading`, which `stands_for` takes.
HELD_READINGS = roster("held_readings")


def stance_toward(p: Person, referent: str) -> float:
    """§F2's second term, from `p`'s OWN stance rows. #353 `:333`: `(referent, valence -5..+5,
    weight 0..5)`. Valence times weight, summed over the rows naming this referent -- weight is
    what `:333` supplies it for, and dropping it would make a 5-weight conviction and a 0-weight
    one count alike."""
    total = 0.0
    for row in p.stance:
        if len(row) >= 3 and row[0] == referent:
            total += float(row[1]) * float(row[2])
    return total


#: What fading and forgiving leave of a kept opinion that is only rounding: a row at or under it is dropped.
NOTHING_LEFT = 1e-9         # [GROUNDED: float residue of the products in `_kept` and `fade_kept`, not a tuned value; opinions are of order 0.01 to 5]


def _kept(p: Person, referent: str, i: int) -> float:
    """Number `i` of `Person.remembered`'s `(value, season, marks, grudge)` row for `referent`, times the factor of each forgiveness mark `p`
    made after `marks` of them (those before are already in the number)."""
    row = p.remembered.get(referent)
    if row is None:
        return 0.0
    x = row[i]
    for _key, factor in forgiven_since(p, referent)[row[2]:]:
        x *= factor
    return x


def kept_opinion(p: Person, referent: str) -> float:
    """MEMORY (`ED-IN-0320`, D11 step 3): the regard of `referent` that deeds `p` has forgotten still give him. It joins the stored half in
    `regard_parts` and not `stance_toward`, which also weighs how much a deed done to someone matters to `p`, and so would move a third
    person's standing."""
    return _kept(p, referent, 0)


def kept_grudge(p: Person, referent: str) -> float:
    """The wrong (`_deed_grievance`, in stance steps) that deeds `p` has forgotten still count against `referent`."""
    return _kept(p, referent, 3)


def holds_kept(p: Person, referent: str) -> bool:
    """Is there anything from forgotten deeds that `p` could forgive `referent`?"""
    return kept_opinion(p, referent) < -NOTHING_LEFT or kept_grudge(p, referent) > NOTHING_LEFT


def tied_to(p: Person) -> set:
    """WHOM AND WHAT `p` IS TIED TO: himself, the referents of his stance rows, what his live Tenures name and those he holds a bond of."""
    return ({p.id} | {row[0] for row in p.stance if len(row) >= 3 and not _is_mark(row)} | {t.object for t in p.tenures if t.live}
            | {c.subject for c in p.ledger if c.predicate.startswith(BOND_STEM)})


def answers_had(p: Person) -> dict:
    """`{person: how often they obeyed `p`, less how often they refused}`, of the orders `p` gave, as `p` remembers: the paper in `p`'s own memory says who was charged, and the newest word of it how they answered."""
    charged = {c.subject: addressees_of(said) for c in p.ledger if (said := content_said(c)) and said.get("by") == p.id}
    last: dict = {}
    for c in p.ledger:
        if c.subject in charged and c.predicate in (COMPLIANCE_GIVEN, COMPLIANCE_WITHHELD) and (c.subject not in last or (c.when, c.lap) >= (last[c.subject].when, last[c.subject].lap)):
            last[c.subject] = c
    out: dict = {}
    for rid, c in last.items():
        for who in charged[rid]:
            out[who] = out.get(who, 0) + (1 if c.predicate == COMPLIANCE_GIVEN else -1)
    return out


def sent_after(p: Person, tick: int) -> list:
    """`[(whom, the officers sent), ...]`: WHOM `p` HAS SOMEBODY OUT TO ARREST, as `p` remembers: each warrant of `p`'s own, of this season or the last, that `p` has not heard was refused, nor heard since of any
    arrest of them tried."""
    out = {c.subject: (said.get("terms"), addressees_of(said), (c.when, c.lap)) for c in p.ledger
           if tick - c.when <= 1 and (said := content_said(c)) and said.get("by") == p.id and said.get("warrant") and addressees_of(said)}
    over = {c.subject for c in p.ledger if c.subject in out and c.predicate == COMPLIANCE_WITHHELD}
    last = {}
    for c in p.ledger:
        if c.predicate.startswith("arrest.") and c.touched in (None, c.subject):        # an arrest of them, and none they made
            last[c.subject] = max((c.when, c.lap), last.get(c.subject, (c.when, c.lap)))
    return [(x, sent) for rid, (x, sent, since) in out.items() if rid not in over and not last.get(x, (-1, 0)) > since]


def _was_dear(p: Person, x: Optional[str], when: int) -> bool:
    """Was `x`, whom something was done to in season `when`, `p` themself, their kin, or a person they were tied to or sworn with (`BOUND_KINDS`, as `world_q.bereaved_by` reads it) or liked? The tie as it stood THEN:
    a death ends every tie to the dead, and is the last thing to forget."""
    return x is not None and (x == p.id or x in _filed(p.ledger).kin_and_sworn[0] or (x not in FACTION_BY_PROP and stance_toward(p, x) > 0)
                              or any(t.object == x and t.kind in BOUND_KINDS and (t.live or t.until >= when) for t in p.tenures))


BOUND_KINDS = ("kin", "tie", "knot", "oblige")


def held_longer(p: Person, cited, tick: int, over=frozenset(), house=frozenset()) -> "Callable":
    """`evict_over_cap`'s rank over `p`'s ledger: 0 for an earlier season's claim that touches nobody he is tied to; 1 for one that does, and
    for this season's (news is not dropped the day it arrives, or nobody could pass it on); 2 for what a paper or a case rests on (`cited`:
    claim ids, and `(subject, predicate, str(value))` of a case's charge and filings), with its sighting and hand, and for the newest marked
    sighting of each person, which `heritage_regard` reads. v19 WAR AND PEACE: 2 also for word of a war, until its peace is
    known (`over`: the wars the holder has heard are over), and for the newest word of who leads each power (what `thought_to_hold` reads of a `HEAD_SEATS` seat): a head who forgot either
    could not offer terms. And 2 for the newest word of each post, of the house each person joined or left, and of each oath seen sworn: a lord does not forget his own officers, nor that a post stands empty, nor for a year who turned one down. And 2, for a year, for an order given to them that they have yet to answer; and for an order they gave, whether it was obeyed or refused, and the word one sent to see sent back. A leader or a war that is past is forgotten like anything else. ED-IN-0636: and by WHOM A DEED WAS DONE TO (`_done_to`), for a graded harm or a kindness: 2, with its sighting and hand, where
    that is the holder, their kin or somebody they were tied to or liked (`_was_dear`), so an idle sight goes long before who struck them; 1 for somebody of their `house`, its dead among them, and for their home or a place in their charge (`own_by`). After three seasons nobody held more than nine of the first,
    so they cannot fill a memory. [ASSUMPTION; Jordan to correct: these ranks.]"""
    tied = tied_to(p)

    def touches(c) -> bool:
        return c.predicate in HARM_GRADES or DEED_TOUCHES.get(c.predicate, {}).get("weigh") == "kindness"

    def is_cited(c) -> bool:
        return (touches(c) and _was_dear(p, _done_to(c), c.when)) or c.id in cited or (c.subject, c.predicate, str(c.value)) in cited or (c.subject, c.predicate) in cited
    moments = {(c.subject, c.when, c.lap) for c in p.ledger if is_cited(c)}
    newest = {who: key for who, (key, _mark) in _filed(p.ledger).heritages.items()}
    seating = HOLD_OPEN_KINDS | HOLD_CLOSE_KINDS
    last: dict = {}                       # `{head seat: when its newest change of hands was heard of}`
    for c in p.ledger:
        if c.subject in HEAD_SEATS and (c.predicate in opening_kinds(c.subject) or c.predicate in HOLD_CLOSE_KINDS):
            last[c.subject] = max(last.get(c.subject, (c.when, c.lap)), (c.when, c.lap))
    sides: dict = {}                      # `{person: when they were last heard to join a house or leave one}`
    for c in p.ledger:
        if _names_a_house(c):
            sides[c.subject] = max(sides.get(c.subject, (c.when, c.lap)), (c.when, c.lap))
    changed = set(last.values())
    held = {id(c): c.value for s in HEAD_SEATS if (c := believed_holder_claim(p, s)) is not None}
    leaders = {c.subject for c in p.ledger if c.predicate in seating and (c.when, c.lap) in changed} | set(held.values())
    past = {(c.when, c.lap, c.chain) for c in p.ledger if c.predicate == WAR_DECLARED_KIND and c.subject in over}
    posts = {}                            # nobody forgets who serves under them: of each post, the newest word of each sort, filled or emptied; and of each person, the newest oath seen sworn
    for c in p.ledger:
        if c.subject in SEAT_ROW_BY_ID and (c.predicate in ("hold", HELD_BY_PREDICATE) or c.predicate in seating or c.predicate in SEAT_FOUNDING_KINDS) or c.predicate in DUTY_OATHS and not c.chain:
            was = posts.get((c.subject, c.predicate))
            if was is None or (c.when, c.lap) >= (was.when, was.lap):
                posts[c.subject, c.predicate] = c
    for seat in {s for s, _ in posts}:      # a holder since replaced, or a post since emptied, is not kept as its holder
        held_, later = posts.get((seat, "hold")), [c for (s, k), c in posts.items() if s == seat and (k in HOLD_CLOSE_KINDS or k == HELD_BY_PREDICATE and c.value != getattr(posts.get((seat, "hold")), "value", None))]
        if held_ is not None and any((c.when, c.lap) > (held_.when, held_.lap) for c in later):
            del posts[seat, "hold"]
    served = {id(c) for c in posts.values()}
    given, sent = {}, {}                  # for a year: the orders they gave, each by its paper; and of those GO AND SEE, `{(whom one of theirs was sent to ask after, who was sent): the paper}`
    for c in p.ledger:
        said = content_said(c) if tick - c.when < len(SEASONS_OF_YEAR) else None
        if said and said.get("by") == p.id:
            given[c.subject] = c
            sent.update({(said["about"], who): c for who in addressees_of(said)} if said.get("about") is not None else {})
    served |= {id(c) for c in given.values()} | {id(c) for c in p.ledger if c.subject in given and c.predicate in (COMPLIANCE_GIVEN, COMPLIANCE_WITHHELD)
                                                 or c.chain and (c.subject, c.chain[-1]) in sent and c.when >= sent[c.subject, c.chain[-1]].when}
    owing = {c.subject for c in p.ledger if tick - c.when < len(SEASONS_OF_YEAR) and (said := content_said(c)) and addressed_to(said, p.id) and is_order(p.ledger, c.subject)} - answered_writs(p)
    served |= {id(c) for c in p.ledger if c.subject in owing and (content_said(c) or c.predicate == COMPLIANCE_DEFERRED or c.predicate in ORDER_GIVEN_KINDS)}      # ED-FA-0172: and for a year, an order given to them that they have not answered

    faulted = _filed(p.ledger).faults
    dealt: dict = {}                      # and one thing a season from each whose fault they know, a false one before a true: how they have dealt since (`relied_on`)
    for c in p.ledger:
        if c.chain and c.teller in faulted and ((c.teller, c.when) not in dealt or shown_false(p, c)):
            dealt[c.teller, c.when] = id(c)

    def rank(c) -> int:
        if id(c) in served or c.predicate in WORD_FAULTS or c.chain and dealt.get((c.teller, c.when)) == id(c):
            return 2
        if c.predicate in POST_DECLINED_KINDS and c.doer == p.id and c.when >= tick - len(SEASONS_OF_YEAR):      # who turned a post down, for as long as they are not asked again (`declined_post`)
            return 2
        if c.predicate == WAR_DECLARED_KIND and (c.when, c.lap, c.chain) not in past:
            return 2
        if id(c) in held or (c.predicate in seating and (c.when, c.lap) in changed) or (c.subject in leaders and c.predicate in (KNOWN_PERSON_CLAIM.get("predicate"), PERSON_DIED)):
            return 2
        if _names_a_house(c) and sides[c.subject] == (c.when, c.lap):
            return 2
        if is_cited(c) or (c.predicate in (SEEN_PREDICATE, HAND_PREDICATE) and (c.subject, c.when, c.lap) in moments):
            return 2
        if c.predicate == SEEN_PREDICATE and not c.chain and newest.get(getattr(c.value, "who", None)) == (c.when, c.lap):
            return 2
        return int(c.when >= tick or c.subject in tied or getattr(c.value, "who", None) in tied or c.doer == p.id or done_to_holder(c) or (touches(c) and (_done_to(c) in house or _done_to(c) is not None and own_by(p, _done_to(c), c.when)[0] != "")))
    return rank


def opinions_resting_on(p: Person, going) -> list:
    """WHOM `p`'S OPINION MAY REST ON THE CLAIMS `going`: the subject and the doer of every deed he holds of a moment one of them was laid down,
    everyone he saw at that moment (a sighting pairs a deed to its hand by `(when, lap)`), and the holder a leaving `held_by` claim names. Sorted, never
    himself."""
    when = {(c.when, c.lap) for c in going}
    filed = _filed(p.ledger)
    seen = filed.seen
    out: set = set()
    # ED-IN-0606: to forget who sat in a seat is to forget whom a deed was done to, and so whether it was for one's house or against it
    posts = any(c.predicate in HOLD_OPEN_KINDS or c.predicate in HOLD_CLOSE_KINDS for c in going)
    for c in p.ledger:
        if posts and c.predicate in AMBITION_KINDS and is_deed(c):
            out |= {c.subject, deed_doer(c, seen)}
        if (c.when, c.lap) not in when:
            continue
        if is_deed(c):
            out.add(c.subject)
            out.add(deed_doer(c, seen))
            out.add(order_refuser(c, filed))
        elif c.predicate == SEEN_PREDICATE:
            out.add(getattr(c.value, "who", None))
        elif c.predicate == CONDEMNS_KEY:            # ED-FA-0144: whose deed a judgment was on
            out.add(c.subject)
        elif c.predicate == BESTED:                  # v19 OWN DEED: the mark a forgotten defeat left is kept too
            out.add(c.subject)
    for c in going:
        if c.predicate == HELD_BY_PREDICATE:
            out.add(c.value)
        else:        # a paper forgotten un-names whoever refused it
            out.add(sole_addressee(c))
    return sorted(r for r in out if isinstance(r, str) and r != p.id)


def fade_kept(p: Person, tick: int, fade: float) -> None:
    """Every kept number fades by `fade` for each season since its row was stamped (the rate a held claim's confidence fades at, so an old
    grudge wears down and is never fixed at full strength). A row left at nothing is dropped. [ASSUMPTION; Jordan to correct: the rate, by
    season and in proportion, and 0.001 as nothing.]"""
    out = {}
    for referent, row in p.remembered.items():
        worn = (1.0 - fade) ** max(0, tick - row[1])
        value, grudge = kept_opinion(p, referent) * worn, kept_grudge(p, referent) * worn
        if abs(value) > 1e-3 or abs(grudge) > 1e-3:
            out[referent] = (value, tick, len(forgiven_since(p, referent)), grudge)
    p.remembered = out


def keep_opinions(p: Person, lost: dict, tick: int) -> None:
    """Adds what a forgetting took, `lost[referent] = (regard, grudge)`, into `Person.remembered`."""
    out = dict(p.remembered)
    for referent, (value, grudge) in lost.items():
        out[referent] = (kept_opinion(p, referent) + value, tick, len(forgiven_since(p, referent)), kept_grudge(p, referent) + grudge)
    p.remembered = dict(sorted(out.items()))


def held_against(p: Person, referent: str) -> tuple:
    """THE ROWS `p` HOLDS AGAINST `referent`: his OWN stance rows naming it with a valence below zero,
    in order (v9 IN-12 step 13, #453 §9.4 `forgive`). A stance row is `(referent, valence, weight)` and
    carries no kind (K-49), so a field's grudge, a lost field's morale row toward one's own faction and a
    seeded disloyalty are alike here. One owner for two readers: `forgive`'s effect
    (`loop/effects_combat.py::_eff_forgive`, which removes these rows) and its person-side
    decline (`decision/options.py::opening_set`, `rosters.yaml: own_stance_declines`, which forms the verb
    where this is non-empty or `holds_dispute` holds)."""
    return tuple(row for row in p.stance
                 if len(row) >= 3 and row[0] == referent and float(row[1]) < 0)


def forgiveness_mark(p: Person, referent: str, factor: float, tick: int) -> tuple:
    """THE FORGIVENESS MARK ROW (`forgiven_since`'s layout and its reach rule, both written here): `(referent, 0.0, 0.0, when, factor, lap)`, where `(when, lap)` is the landing
    order of the newest deed of `referent` that `p` holds NOW (`tick` and lap -1 where he holds none), so a wrong that lands after it, in a later lap of the same season too, is no
    wrong forgiven: WITNESS deposits after each lap's RESOLVE, so everything he holds when the effect runs landed before it. The effect cannot read the lap itself
    (`SeasonDriver.lap` is a driver local)."""
    held = [*attributed_deeds(p.ledger, referent), *_filed(p.ledger).bested.get(referent, ())]
    when, lap = max([*((c.when, c.lap) for c in held), *(at for _made, at in posts_denied(p, referent))], default=(tick, -1))
    return (referent, 0.0, 0.0, when, float(factor), lap)


def holds_mark(p: Person, referent: str) -> bool:
    """DOES `p` STILL CARRY A CONTEST `referent` BEAT HIM IN (`rosters.yaml: contest_marks`), or a post they promised him and did not give (ED-FA-0188), not yet forgiven whole: a thing to let go, though no wrong."""
    lost = [*_filed(p.ledger).bested.get(referent, ()), *(replace(made, when=at[0], lap=at[1]) for made, at in posts_denied(p, referent))]
    if not lost:
        return False
    marks = forgiven_since(p, referent)
    return any(_mark_factor(c, marks) for c in lost)


def _is_mark(row) -> bool:
    """A FORGIVENESS MARK: the one stance row of length >= 5 (`forgiven_since`); every other row is `(referent, valence, weight)`."""
    return len(row) >= 5


def forgiven_since(p: Person, referent: str) -> tuple:
    """THE FORGIVENESS MARKS `p` HOLDS TOWARD `referent` (B28.05, S1-D §2), oldest first, as a tuple of `((when, lap), factor)` (empty where he has forgiven him nothing).

    The mark is the stance row a `forgive` leaves (`loop/effects_combat.py::_eff_forgive`): `(referent, 0.0, 0.0, when, factor, lap)`, where `(when, lap)` is
    the landing order (`Claim.when`, `Claim.lap`) of the newest deed of the referent he held when he forgave, so a wrong that lands after it, in a later lap of the
    same season, is no wrong forgiven. `stance_toward` and `held_against` read a row's valence and weight, 0 x 0, and move nothing; `care` skips it (`_is_mark`);
    this function alone reads its tail. [ASSUMPTION; convention: a row read by its length; the alternative, a `Person.forgiven` field, would add a field to `04`
    §B.2's `Person` and is not taken.] All of them, not the newest: `attributed_deeds`' `mark`,
    so a deed forgiven twice is held at the product of the two factors and a later, grudging forgiveness never revives what an earlier one ended [ASSUMPTION:
    the product -- S1-D reads the newest; revert: pass `((key, factor),)` of the newest alone, or `()`]. A deed first HEARD after the mark (a told copy is stamped
    with the tick of its deposit) is a later claim and counts in full: the one-triple limit `_deed_grievance` already states. Person-side (AX-2)."""
    marks = tuple(((int(row[3]), int(row[5]) if len(row) > 5 else -1), float(row[4])) for row in p.stance if _is_mark(row) and row[0] == referent)
    return marks


def deeds_judged(p: Person, referent: str, scar_shift: float = 0.0, sworn_bond: float = 0.0,
                 hold: str = _CONTROL_SCAR_HOLD, mass: float = _CONTROL_SCAR_MASS, kin_bond: float = 0.0, impeach_gain: float = 0.0) -> tuple:
    """`(judged, told)`: WHAT `p` MAKES OF THE DEEDS THEY HOLD ABOUT `referent`, by `p`'s OWN
    pursuits (v9 IN-18 `G1`, telling workplan §3's `regard` row). A deed claim is an event-kind
    claim `(referent, <kind>, True)` -- WITNESS's first deposit, or a told copy of one -- with
    `<kind>` in `data/verbs.py::EMITTED_KINDS`. Each is scored as `choose`'s score term 1 scores a
    verb, one owner per factor: `Σ_axis to_axes(crisis_weights(p, scar_shift))[axis] ·
    align_kind(kind, axis)`, so a deed that leans the way `p`'s pursuits point reads positive and
    one that leans against them negative. `judged` sums the deed claims `p` holds FIRSTHAND
    (an empty `chain`, source `firsthand`); `told` sums every other deed claim -- the told valence. Neither weighs the teller
    (§3: *"`judged` has no relation factor, so regard never calls weigh"*), so `regard` cannot
    recurse through `teller_weight`.

    ⚠ A KIND SEVERAL ROWS EMIT (`PAIRED_KINDS`: no `KIND_VERB`) IS NEVER JUDGED BY ITS CLAIM'S
    SUBJECT, unless the claim says whom its subject did it to (`Claim.touched`; a judgment, an arrest): `person.died`, `body.changed`, `contest.undecided` among them. Those are exactly the
    kinds whose claim subject may be the PATIENT (WITNESS's `both` rule deposits one claim per changed
    subject), so a victim is not judged for dying. v9 IN-58 (RS-23, RS-24) judges such a deed ONCE,
    FOR ITS DOER, through the `seen.who` pairing (`deed_doer`): a deed claim `(s, kind, True)` whose
    pairing names `x` adds `lean · bond` to `p`'s judgement of `x` -- `lean` the deed's pursuit
    valence (`_lean`, read off the authored `deed:<kind>` cells, RS-29) and `bond` the judge's
    allegiance to the patient `s` (`_bond`, the STORED half `stance_toward(p, s)` only; never
    `regard`, which calls this function). The killer-subject claim of such a kind scores nothing, so
    the killer is counted once; an unpaired claim (no `seen`, `who` withheld, ambiguous) scores
    nothing, so a hidden actor stays hidden. A paired deed lands in `judged` or `told` by the deed
    claim's own `firsthand`, as every deed does.
    THE SWORN-TO HALF IS BUILT, AT CONTROL (IN-58, B09.20; `sworn_bond`, H-459, shipped 0.0: "it ships OFF").
    A judge's own live, un-`imposed` `oblige` to a seat `S` is in `p.tenures` and outlives the victim, and
    the PAIRING that was missing -- a claim saying the victim sat in `S` -- is B09.22's: a seat closed by a
    death reaches the ledger of whoever WITNESS deposits it to (`observation_deposit_mode`) as `(S, hold,
    <the dead holder>)` (`state/gate.py::Subject.seat`), beside `(S, tenure.closed, True)` and `(victim,
    person.died, True)`. That claim is the pairing, never the two claims' shared `when` and `lap`, which this
    module does not read as one (`deed_doer`: it does not guess). `_bond` adds `sworn_bond` to the allegiance
    `a` for a patient the judge is so sworn to (`sworn_to_holder`), and only for the paired-deed term
    (`lean · bond`), so it scales a pursuit's lean and nothing else; a caller that holds `fx` passes
    `fx.get("sworn_bond")`, one holding none reads the control. At the shipped `actor` mode only the killer
    holds `(S, hold, victim)`, so the arm is reached by few judges until another mode or a telling carries the
    claim. FACTION-LEVEL grievance is v9 IN-70's: `opinion` here, its World half and its referents in
    `world_q` (`opinion_of`, `opinion_referents`).
    [ASSUMPTION, H-192: a deed's claim subject is read as its doer for every other kind; the sum is
    unnormalised.] Person-side, no World (AX-2).
    ⚠ v9 SC-02 `22a`: WHICH claims are `referent`'s deeds is `attributed_deeds`' and WHAT each is worth
    is `deed_term`'s; this function sums them by `firsthand`, and `world_q.reception` sums the same two
    by remove and confidence, so the two readers cannot disagree on either at the shipped `sworn_bond` 0.0
    (`deed_term` itself reads the control: `reception` and this sum part when it is non-zero).
    `kin_bond` is `Fixtures kin_bond` (B42.12, H-942; `0.0` is the control): `_bond` adds it, as it adds `sworn_bond`, for a judge who holds a `bond:kin` claim of the patient."""
    axis_w = None
    judged = told = 0.0
    marks = forgiven_since(p, referent)      # B28.05: each claim's worth is multiplied by its forgiveness factor
    for c, factor in attributed_deeds(p.ledger, referent, marks):
        if axis_w is None:
            axis_w = projected_axes(p, scar_shift, hold=hold, mass=mass)
        v = deed_term(p, axis_w, c, sworn_bond, kin_bond=kin_bond, impeach_gain=impeach_gain) * factor
        # FIRSTHAND only is judged (`dissents`' and `record`'s precedent, `decision/options.py`):
        # a `told_by` claim whose chain is empty is still hearsay, and lands in `told`.
        if c.firsthand:
            judged += v
        else:
            told += v
    for c in _filed(p.ledger).bested.get(referent, ()):       # v19 OWN DEED: a contest lost to `referent` leaves its mark (`rosters.yaml: contest_marks`), forgiven as any wrong is
        judged += CONTEST_MARK * _mark_factor(c, marks)
    return judged, told


def sentenced_deeds(p: Person, referent: str, regard_gain: float = 0.0) -> float:
    """THE SENTENCES `p` HOLDS OF `referent`, each worth `0 - relation`, once for its kind (ED-IN-0606: ten sentences are not ten wrongs), at its furthest from 0. A sentence is a deed claim `(referent, k, True)` with `k` in
    `counterparty_kinds` (`matter.determined`, `arrest.made`: `referent` is the one it was done TO, B27.03). `relation = 1 + regard_gain x clamp(stance_toward(p, judge) / STANCE_MAX, -1, 1)`
    where the claim's `seen.who` pairing names the judge (`deed_doer`: never `referent` himself, so no case is skipped for the doer being the party), and `1` where it names none (a told copy
    carries no sighting unless `Fixtures.told_pairing` is on). The judge's STORED half is used, so nothing recurses through `regard`. Rule: Δ regard(p, x) = 0 - sentence_gain x relation(p, judge).
    Person-side (AX-2). `regard_parts` is the one reader (B27.04, SC_C edit 3): a sentence is not a deed OF `referent` (`attributed_deeds` never reads it) but the judge's word about him, and `regard` adds `sentence_gain x sentenced`. `regard_gain` is `Fixtures regard_gain` (H-179); the default `0.0` is the control (every relation 1)."""
    filed = _filed(p.ledger)      # filed once a ledger: a chooser asks this of every person it weighs
    seen, worst = functools.cache(lambda: _seen_index(p.ledger)), {}
    for c in filed.sentences.get(referent, ()):
        if _given(filed, c, referent):      # a seat a bench GAVE him is no sentence
            continue
        if _done_to(c) != referent:
            continue                # `referent` passed it, or made the arrest: a sentence is held of the one it was done TO, whom the claim names
        judge = deed_doer(c, seen())
        relation = 1.0 if judge is None else 1.0 + regard_gain * max(-1.0, min(1.0, stance_toward(p, judge) / STANCE_MAX))
        worst[c.predicate] = max(worst.get(c.predicate, 0.0), relation)
    return 0.0 - ltr_sum(worst.values())


def own_by(p: Person, x: str, then: Optional[int] = None, gone: bool = False) -> tuple:
    """`(what makes `x` `p`'s own, how much)` (ED-IN-0606; `rosters.yaml: own_worth`): the largest of kin, home (their house, quarter, town and its crowd), a place in their charge (one they hold, or that
    a seat they hold governs) and a friend, or `("", 0.0)`. `then` is a season: the ties that stood in it are read, and none made since; `gone` reads every tie there ever was to it, for one dead or razed is mourned
    whenever the news comes, a friend once given up among them. `p`'s own edges, and kin their ledger names (AX-2)."""
    if x == p.id:
        return "", 0.0
    by = {"kin"} if x in _filed(p.ledger).kin_and_sworn[0] else set()
    for t in p.tenures:
        if (t.live or gone or then is not None and t.until >= then) and (then is None or t.since <= then):
            if t.kind == "reside" and (x == t.object or x in t.places or any(crowd_of(r, x) for r in (t.object, *t.places))):
                by.add("home")
            elif t.kind == "hold" and x in t.places:
                by.add("charge")
            elif t.kind == "kin" and x == t.object:
                by.add("kin")
            elif t.kind == TIE_KIND and x == t.object:
                by.add("friend")
    return max(((k, OWN_WORTH[k]) for k in sorted(by)), key=lambda kv: kv[1], default=("", 0.0))


def own_worth(p: Person, x: str) -> float:
    """What being `p`'s own adds to what `p` feels for `x`, in stance steps: a floor under a written liking, not an addition to it. A written dislike is set against it by the sum it joins."""
    return _over(stance_toward(p, x), own_by(p, x)[1])


def _over(liking: float, worth: float) -> float:
    """How far `worth` stands above a written `liking`."""
    return worth - max(0.0, min(liking, worth))


def _done_to(c) -> Optional[str]:
    """Whom the claim `c` itself says its deed was done to: the one it touched, or a paired deed's patient; `None` where it names nobody."""
    return c.touched if c.touched is not None else c.subject if c.predicate in PAIRED_KINDS else None


def _duel_hurt(c, filed) -> bool:
    """v19 DUELS: is the claim `c` a wound or death taken in a duel the hurt person accepted? It is no wrong, and starts no next one."""
    return c.predicate in BODILY_HARM and (c.subject, c.when, c.lap, c.chain) in filed.duels


def harm_deeds(p: Person, referent: str):
    """`(kind, whom it was done to, claim, what forgiveness leaves of it)` for each graded harm (`rosters.yaml: harm_grades`) `p` holds that `referent` did to someone else. What a duel accepted cost is none."""
    filed, marks = _filed(p.ledger), forgiven_since(p, referent)
    deeds = [(c.predicate, _done_to(c), c, factor)
             for c, factor in attributed_deeds(p.ledger, referent, marks) if not _duel_hurt(c, filed)]
    deeds += [("rung.seized", c.subject, c, _mark_factor(c, marks)) for c in filed.taken.get(referent, ())]       # word to whoever a town is owed to names the taker in its own claim
    return [d for d in deeds if d[1] not in (None, referent) and d[3] and d[0] in HARM_GRADES]


def harms_known(p: Person) -> tuple:
    """`((doer, kind, whom it was done to, claim), ...)`: every harm `p` has seen or heard of and not forgiven, whoever did it to whomever, `p`'s own deeds aside."""
    filed = _filed(p.ledger)
    return tuple((x, kind, to, c) for x in sorted({*filed.deeds, *filed.taken} - {p.id, None}, key=str) for kind, to, c, _left in harm_deeds(p, x))


def put_right(p: Person, doer: str, kind: str, to: str, since: tuple) -> bool:
    """ED-FA-0144: HAS `doer`, AS `p` HAS HEARD, PUT RIGHT SINCE `(when, lap)` THE WRONG `kind` THEY DID `to`: helped them (`USE_HELPS`), built up again what was damaged, or, for land taken, given land up. [ASSUMPTION; Jordan to correct:
    any help counts, however small, and only one to whoever was wronged. STATED LIMIT: word of land given up does not say which land]"""
    return any((c.when, c.lap) > since and (c.predicate in USE_HELPS | {"site.restored"} and _done_to(c) == to or kind == "rung.seized" and c.predicate == "rung.ceded") for c in attributed_deeds(p.ledger, doer))


def helpers_named(p: Person) -> tuple:
    """Everybody `p` holds a deed of, by id."""
    return tuple(sorted(x for x in _filed(p.ledger).deeds if isinstance(x, str) and x != p.id))


def answered_for(p: Person, doer: str, since: tuple, killing: bool, fx) -> bool:
    """ED-FA-0144: HAS `doer`, AS `p` HAS HEARD, ANSWERED FOR A GRAVE WRONG SINCE `(when, lap)`: a court has judged them, or they are dead; or, where the wrong was no killing, they have lost a post and hold none now. An arrest alone is no answer.
    [ASSUMPTION; Jordan to correct]"""
    filed = _filed(p.ledger)
    after = [c for c in p.ledger if (c.when, c.lap) > since]
    closed = {(c.when, c.lap) for c in after if c.predicate in HOLD_CLOSE_KINDS and c.subject in SEAT_ROW_BY_ID}
    return (any(c.predicate == DETERMINED_KIND and _done_to(c) == doer and not _given(filed, c, doer) for c in after) or believed_dead(p, doer, fx)
            or not killing and any(c.subject == doer and c.predicate in HOLD_CLOSE_KINDS and (c.when, c.lap) in closed for c in after) and not any(doer in holders_named(p.ledger, s) for s in SEAT_ROW_BY_ID))


def made_good(p: Person, doers, whom: frozenset, since: tuple) -> bool:
    """ED-FA-0144: has any of `doers`, as `p` has heard, done any of `whom` a good turn since `(when, lap)` (`USE_HELPS`), or built up again what was broken there: any help counts, however small, as in `put_right`."""
    return any((c.when, c.lap) > since and c.predicate in USE_HELPS | {"site.restored"} and (_done_to(c) in whom or c.subject in whom and c.predicate == "site.restored") for x in doers for c in attributed_deeds(p.ledger, x))


def heard_held(p: Person, whom: str, since: Optional[int] = None) -> bool:
    """Whether the last `p` heard, in the season `since` or later, is that `whom` was taken and not since let go."""
    words = [(c.when, c.lap, c.predicate) for c in p.ledger if c.subject == whom and (since is None or c.when >= since) and c.predicate in QUARRY_TAKEN | QUARRY_FREED]
    return bool(words) and max(words, key=lambda x: x[:2])[2] in QUARRY_TAKEN


def judged_wrongs(p: Person, x: str) -> tuple:
    """ED-FA-0144, CHURCHMEN REMEMBER: `((what it was, whom it was done to, what forgiveness leaves of it), ...)` for each deed of `x`'s that, as `p` gave out or heard, somebody of a house of `p`'s declared wrong (`deed.condemned`), and that `x` has not put
    right since (`put_right`). Their own ledger (AX-2)."""
    judged = _filed(p.ledger).judged_deeds.get(x)
    if judged is None:
        return ()
    mine, marks = _member_of(p), forgiven_since(p, x)
    ours = {(c.when, c.lap) for c in p.ledger if c.predicate == CONDEMNED_KIND and c.touched == x and not mine.isdisjoint(_houses_of(p, c.subject, (c.when, c.lap)))}
    deeds = {c.value: c for c in judged if (c.when, c.lap) in ours}
    cleared = _filed(p.ledger).cleared.get(x, {})          # ED-FA-0144: taken back in their hearing
    return tuple((kind, to, _mark_factor(c, marks)) for key, c in sorted(deeds.items()) for _x, kind, to, _when in (key.split(ERRAND_SEP),) if key not in cleared and not put_right(p, x, kind, to, (c.when, c.lap)))


def judgments_kept(p: Person) -> frozenset:
    """ED-FA-0144: the claims neither the one judged nor whoever judged them forgets: which deed it was, until it has been taken back."""
    return frozenset(c.id for x, claims in _filed(p.ledger).judged_deeds.items() for c in claims if p.id in (x, c.doer) and c.value not in _filed(p.ledger).cleared.get(x, ()))


def denied_truly(p: Person, key: str) -> Optional[bool]:
    """ED-FA-0144, A LIE SHOWN FALSE: may `p` say that the judged deed `key` was not so, and truly: `True` for the one judged who holds no such deed of their own, or whoever saw somebody else do it; `False` for the one judged
    who did it, and would be lying; `None` for anybody else. Their own ledger (AX-2)."""
    doer, kind, to, when = key.split(ERRAND_SEP)
    seen = _filed(p.ledger).seen
    own = [c for c in p.ledger if c.predicate == kind and not c.chain and is_deed(c) and to in (c.subject, c.touched) and (not when or c.when == int(when))]
    if doer == p.id:
        return not any(p.id in (c.doer, c.subject) for c in own)
    did = {deed_doer(c, seen) if kind in PAIRED_KINDS else c.subject if c.subject != to else None for c in own} - {None}          # who saw that it was done and not by whom has nobody to name
    return True if did and doer not in did else None


def denial_sent(act) -> Optional[str]:
    """ED-FA-0144: whom a denial of a judgment went to by letter, or `None`. Any other telling is face to face."""
    return act.sent_to if act is not None and act.form == WROTE and isinstance(act.payload, dict) and act.payload.get(DENIES_KEY) else None


def takes_back(p: Person, key: str, fx, tick: int) -> Optional[tuple]:
    """ED-FA-0144: DOES WHOEVER JUDGED THE DEED `key` NOW BELIEVE IT WAS NOT SO: `(the denial's claim, who first told them the story, or None)`, where the best denial they have been told weighs more with them than the best of the
    stories it was judged by, each as any word is weighed (`teller_weight`), with no roll; else `None`. What they saw themself has no teller, and hardly any word outweighs it."""
    doer, kind, to, when = key.split(ERRAND_SEP)
    weigh = teller_weight(p, fx, tick)
    denials = [c for c in p.ledger if c.predicate == NOT_SO and c.subject == doer and c.value == key]
    told = [c for k, x, c, _left in harm_deeds(p, doer) if (k, x) == (kind, to) and (not when or c.when >= int(when))]
    best = max(denials, key=weigh, default=None)
    story = max(told, key=weigh, default=None)
    if best is None or weigh(best) <= (0.0 if story is None else weigh(story)):
        return None
    return best, next((t for t in story.chain[:1] if t != UNKNOWN_HAND), None) if story is not None else None


QUARREL_STEM = "quarrel:"      # of what is held of an old quarrel (`deck/quarrels.yaml`)


def quarrels_kept(p: Person) -> frozenset:
    """ED-FA-0171: what nobody forgets of an old quarrel of theirs: what each side said of it before the first season, and a plea of theirs then left unanswered (the deeds done to a house are `world_q.harms_kept`'s). News of it passed on to others in play is forgotten like any."""
    return frozenset(c.id for c in p.ledger if c.when < 0 and (str(c.predicate).startswith(QUARREL_STEM) or is_deed(c) and done_to_holder(c)))


def oaths_kept(p: Person) -> frozenset:
    """ED-FA-0144: what nobody forgets of a homage of theirs that stands: that it was sworn; nor of a post promised (ED-FA-0188), by them or to them."""
    return frozenset((c.subject, c.predicate) for _maker, _post, _to, c in posts_promised(p)) | frozenset((t.object, "commitment.made") for t in p.tenures if t.kind == "commit" and t.live and t.object.startswith(f"{HOMAGE_FORM}:"))


PROMISED_POST = "promised_post"      # ED-FA-0188: `promised_post:<post>`, a claim about whoever gave their word, its value whom they promised it to


def posts_promised(p: Person) -> tuple:
    """ED-FA-0188: `((who promised it, the post, whom to, the claim), ...)`: each promise of a post `p` made or was made, as they remember it."""
    return tuple((c.subject, c.predicate.partition(":")[2], c.value, c) for c in _filed(p.ledger).promised)


def promise_state(p: Person, maker: str, post: str, to: str, made) -> tuple:
    """ED-FA-0188: WHAT BECAME, AS `p` HAS HEARD, OF `maker`'S WORD THAT `to` SHOULD HAVE `post`: `("kept", None)` once `to` is named to it, for good; `("declined", None)` once `to` has turned it down; `("broken", (season, lap))`
    where `maker` has named somebody else, or `p` knows it to have stood empty for a year since the word was given or the post fell empty, though `maker` could have filled it (they hold a post that fills others; the
    year is told by the newest thing `p` knows); else `("waits", None)`. A post of which they have heard nothing is not taken to be empty. Read off what `p` holds, and stored nowhere."""
    filed, now = _filed(p.ledger), thought_to_hold(p, post)
    given = lambda who, x: x in who and (len(who) == 1 or now == x)      # of several posts given in one moment, this one is whoever's they take it to be
    named = [(key, who) for key, who in filed.seated.get(post, ()) if key > (made.when, made.lap)]
    if any(given(who, to) for _key, who in named):
        return "kept", None
    if any(c.subject == post and c.predicate in POST_DECLINED_KINDS and c.touched == to for c in p.ledger):
        return "declined", None
    gave = [(c.when, c.lap) for c in p.ledger if c.subject == maker and c.predicate in SEAT_OPENING_KINDS and any(key == (c.when, c.lap) and given(who, c.touched) for key, who in named)]
    if gave:
        return "broken", min(gave)
    said = believed_holder_claim(p, post)
    if now is not None or not (vacant_named(p.ledger, post) or said is not None and said.value is None):
        return "waits", None
    year = max(0, made.when, *(key[0] for key in filed.emptied.get(post, ()))) + len(SEASONS_OF_YEAR)
    idle = year <= max(c.when for c in p.ledger) and any("confer" in (row.get("remit_acts") or ()) and maker in holders_named(p.ledger, s) for s, row in SEAT_ROW_BY_ID.items())
    return ("broken", (year, 0)) if idle else ("waits", None)


def posts_denied(p: Person, x: str) -> list:
    """ED-FA-0188: `[(the promise, when it was broken), ...]`: the posts `x` promised `p` and, as `p` has heard, did not give."""
    return [(made, at) for maker, post, to, made in posts_promised(p) if maker == x and to == p.id and (at := promise_state(p, maker, post, to, made)[1]) is not None]


def oaths_broken(p: Person, x: str) -> list:
    """ED-FA-0144, HOMAGE IS A PROMISE AND NO BAR: the claims `p` holds of each deed `x` did to them, or to what they hold, that the two's homage has `x` swear not to do, while it stood as `p` knows it: from the yes on, for
    a lord who has heard it, and until either's word is given up. Their own ledger and ties."""
    deeds = None
    out = []
    for claims in _filed(p.ledger).papers.values():
        content = content_said(claims[-1])
        if not isinstance(content, dict) or content.get(FORM_KEY) not in BROKEN_OATH:
            continue
        lord, man = (str(content.get("terms")).split(":") + ["", ""])[1:3]
        if {lord, man} != {p.id, x} or not any(t.kind == "commit" and t.live and t.object == content["terms"] for t in p.tenures):
            continue
        words = [(c.predicate, (c.when, c.lap)) for c in p.ledger if c.subject == content["terms"]]
        sworn = min((at for kind, at in words if kind == "commitment.made"), default=None)
        ended = min((at for kind, at in words if kind == "commitment.ended"), default=(math.inf, 0))
        if sworn is None:
            continue
        mine = {p.id} | {y for t in p.tenures if t.kind == "hold" and t.live for y in (t.object, *t.places)}
        kinds = {c.kind for c in INSTRUMENTS[content[FORM_KEY]].forbears if c.by == ("grantor" if x == lord else "grantee")}
        deeds = list(attributed_deeds(p.ledger, x)) if deeds is None else deeds
        out += [(c, BROKEN_OATH[content[FORM_KEY]]) for c in deeds if c.predicate in kinds and sworn <= (c.when, c.lap) < ended and not mine.isdisjoint((c.touched, c.subject))]
    return out


def _harms(p: Person, referent: str) -> tuple:
    """`(seen, told)`: WHAT `referent`'S HARMS TO `p` AND THEIRS COST THEM IN `p`'S EYES (ED-IN-0606), in stance steps at or below 0: for each kind of deed and each one it was done to, once, at its gravest,
    the kind's grade (`rosters.yaml: harm_grades`) by how dear that one was to `p` when it was done: 5 for `p` themself, else how much `p`'s own they were and how far liked (the written liking, never `regard`,
    which reads this). The head of `p`'s own house taken from it counts as their lord does (`theirs_worth: sworn_lord`) at the least [ASSUMPTION; Jordan to correct]. Whom a deed was done to is what the claim itself says (`Claim.touched`), or a paired deed's patient; never the others of its day."""
    if referent == p.id:          # nobody holds a wrong against themself
        return 0.0, 0.0
    worst: dict = {}
    fellows = None
    for kind, x, c, factor in harm_deeds(p, referent):
        worth = None
        if x != p.id:
            by, worth = own_by(p, x, c.when, kind in ENDING_KINDS)
            if by == "charge":            # what an officer of their own house does to a place they only govern is their own side's business
                fellows = officers_named(p, _houses(p)) if fellows is None else fellows
                if referent in fellows:
                    continue
            if kind in TAKING_NEWS and any(f in HEAD_SEAT and x in _sat(p, HEAD_SEAT[f], (c.when, c.lap)) for f in _houses(p)):      # whoever takes the head of a house wrongs everybody of it
                worth = max(worth, THEIRS_WORTH["sworn_lord"])
        cost = HARM_GRADES[kind] * how_dear(p, x, worth) * factor * relied_on(p, c.teller)
        if cost > worst.get((kind, x), (0.0, True))[0]:
            worst[kind, x] = (cost, bool(c.firsthand))
    marks = forgiven_since(p, referent)
    for c, grade in oaths_broken(p, referent):
        cost = grade * OWN_WORTH["self"] * _mark_factor(c, marks) * relied_on(p, c.teller)
        if cost > worst.get((c.predicate, _done_to(c)), (0.0, True))[0]:
            worst[c.predicate, _done_to(c)] = (cost, bool(c.firsthand))
    for made, (when, lap) in posts_denied(p, referent):
        worst[made.predicate, p.id] = (BROKEN_OATH[PROMISED_POST] * OWN_WORTH["self"] * _mark_factor(replace(made, when=when, lap=lap), marks), True)
    judged = [HARM_GRADES[kind] * OWN_WORTH["friend"] * factor for kind, _to, factor in judged_wrongs(p, referent)]          # ED-FA-0144: each deed their own house has judged and that still stands weighs as if done to a friend
    return tuple(0.0 - ltr_sum([*(cost for cost, seen in worst.values() if seen is half), *(judged if not half else ())]) for half in (True, False))


def beset(p: Person, place: str, window: int) -> bool:
    """DOES `p` KNOW OF `place` THAT ANOTHER POWER LAST TOOK OR BESIEGED IT (ED-IN-0606): the newest of their claims within `window` (`recent_claims`) of a siege pressed, a seizure or a fall, on it or on the
    land by which they hold it (a siege of a land shuts in its towns, and the claim names the land), names somebody who is neither `p` nor an officer of a house of theirs. Their own ledger and holds alone (AX-2)."""
    ground = {place, *(t.places[0] for t in p.tenures if t.kind == "hold" and t.live and place in t.places)}
    news = [c for c in recent_claims(p.ledger, window) if c.predicate in WAR_ON_PLACES and not ground.isdisjoint((c.subject, c.touched))]
    by = None
    for c in sorted(news, key=lambda c: (c.when, c.lap)):
        by = (c.value if c.predicate == TOWN_TAKEN else c.subject if c.subject not in ground else deed_doer(c, _filed(p.ledger).seen)) or by
    return by is not None and by not in {p.id, *officers_named(p, _houses(p))}


def _member_of(p: Person) -> frozenset:
    """THE FACTIONS WHOSE AMBITIONS ARE `p`'S TOO: whose cause they are committed to or whose post they hold. Not one they are only sworn to: a duke owes the King, and wants the crown for himself."""
    return office_factions(p) | {FACTION_BY_PROP[t.object] for t in p.tenures if t.live and t.kind == "commit" and t.object in FACTION_BY_PROP}


def _sat(p: Person, seat: str, before=None, guess: bool = True) -> tuple:
    """WHO SAT IN `seat` WHEN A DEED WAS DONE, AS `p`'S LEDGER HAS IT: whoever last came to hold it by `before` (a claim's `(when, lap)`; `None`, now) and had not left it or died sooner. Where `p` had not yet
    heard who, whoever they have heard of since (`guess`). The one who gave the post is not its holder (`holders_named` names both)."""
    filed = _filed(p.ledger)
    out: list = []
    for key, names in reversed(filed.seated.get(seat, ())):
        if before is not None and key > before:
            continue
        if not any(key < end and (before is None or end < before) for end in filed.emptied.get(seat, ())):
            out += [x for x in names if not any(key < end and (before is None or end < before) for end in filed.died.get(x, ()))]
        if key != before:             # a post given at that very moment: whoever lost it held it too
            break
    return tuple(dict.fromkeys(out)) if out or before is None or not guess else _sat(p, seat)


def _houses_of(p: Person, x: str, before=None) -> frozenset:
    """THE FACTIONS `x` ACTED FOR, AS `p` KNOWS IT: a faction itself, a seat's, their own where `x` is `p`, else those whose seat `p`'s ledger names `x` in when the deed was done (`_sat`)."""
    if x in FACTION_BY_PROP:
        return frozenset({FACTION_BY_PROP[x]})
    if x in SEAT_ROW_BY_ID:
        return frozenset({org_faction("seat", x)} - {None})
    if x == p.id:
        return _member_of(p)
    kept = _filed(p.ledger).officers
    if before not in kept:
        kept[before] = {}
        for house, seats in SEATS_OF_FACTION.items():
            for h in {h for seat in seats for h in _sat(p, seat, before)}:
                kept[before].setdefault(h, set()).add(house)
    return frozenset(kept[before].get(x, ()))


def _about(p: Person, goal, fx, before=None, asked: frozenset = frozenset()) -> frozenset:
    """WHOM OR WHAT A GOAL IS ABOUT, AS `p`'S LEDGER HAS IT when the deed was done: `world_q.goal_referents`' answer without a World, for the one weighing a deed, with the seat itself beside whoever sat in it."""
    obj, kind, filed = goal.object, goal.object["kind"], _filed(p.ledger)
    kept = filed.about_doers if kind == "deed_doers" else filed.about
    if (goal.id, before) not in kept:
        out = ()
        if kind == "seat_holders":
            out = (*obj["seats"], *(h for s in obj["seats"] for h in _sat(p, s, before)))
        elif kind == "person":
            out = (f"p_{slug(obj['case'])}",)
        elif kind == "rung":
            out = (obj["rung"],)
        elif kind == "deed_doers":
            target = _goals.goal(obj["against"], fx) if "against" in obj and goal.id not in asked else None
            out = deed_doers(p.ledger, obj, p.id, () if target is None else _about(p, target, fx, before, asked | {goal.id}))
        kept[goal.id, before] = frozenset(out)
    return kept[goal.id, before]


def _bears_on(p: Person, goal, house: str, doer: str, x: str, fx, before=None) -> bool:
    """DOES A DEED OF `doer`'S TO `x` TOUCH WHAT THE GOAL IS ABOUT, as far as `p` knows (`rosters.yaml: goal_deeds`)?"""
    where = GOAL_DEEDS[goal.deeds].get("any")
    if where == "own":                # the house, one of its post-holders, or a holy place
        return house in _houses_of(p, x, before) or x.startswith("s_") and x.rpartition("_")[2] in _HOLY
    if where == "realm":              # two lords of different houses, or one of them and the King
        crown = HEAD_SEAT[house]
        kings, ours, theirs = {crown, *_sat(p, crown, before)}, _houses_of(p, doer, before) & REALM_HOUSES, _houses_of(p, x, before) & REALM_HOUSES
        return bool(ours) and bool(theirs) and doer != x and (ours.isdisjoint(theirs) or not kings.isdisjoint((doer, x)))
    if goal.object["kind"] == "rung":
        return on_ground(goal.object["rung"], x)
    return x in _about(p, goal, fx, before)


def _broke_first(p: Person, goal, house: str, x: str, fx, before) -> bool:
    """HAD `x`, OR WHOEVER HEADS THEM, HURT THIS SAME AMBITION BEFORE (`before`, a `(when, lap)`; `None`, ever)? To answer a breach is no breach, nor is an answer one, nor what `p` has wholly forgiven."""
    seat = HEAD_SEAT.get(FACTION_BY_PROP[x]) if x in FACTION_BY_PROP else x if x in SEAT_ROW_BY_ID else None
    for who in (x,) if seat is None else _sat(p, seat, before):
        for c, left in attributed_deeds(p.ledger, who, forgiven_since(p, who)):
            at = c.when, c.lap
            if left and c.predicate in GOAL_DEEDS[goal.deeds]["hurts"] and (before is None or at < before) and (to := _touched_by(p, c)) is not None \
                    and _bears_on(p, goal, house, who, to, fx, at) and not _broke_first(p, goal, house, to, fx, at):
                return True
    return False


def _touched_by(p: Person, c) -> Optional[str]:
    """Whom a deed was done to: what its claim says (`_done_to`), `p` themself for one done to its holder, or its doer for one done for themself. A post closed counts only as the oath given up that names its lord: a dismissal is told by its own kind."""
    if done_to_holder(c):
        return p.id
    return c.touched if c.predicate == TENURE_CLOSED else c.subject if c.predicate in DONE_FOR_SELF else _done_to(c)


def _claimed_for(p: Person, doer: str, before=None) -> frozenset:
    """FOR WHICH HOUSES `doer` CLAIMED THE THRONE (ED-FA-0144): those whose seats `p`'s ledger had them in just before (`before`, the claim's `(when, lap)`), never guessed from what they came to hold by it; none where
    what was claimed was no throne (a seat `successions` names), but a dead kinsman's book or a post of their own house. Their own houses, for a claim `p` weighs (`None`: the chooser asks only of a throne) or made."""
    if before is not None and not any(key == before and doer in names for seat in SUCCESSIONS for key, names in _filed(p.ledger).seated.get(seat, ())):
        return frozenset()
    if doer == p.id:
        return _member_of(p)
    just = before and (before[0], before[1] - 0.5)
    return frozenset(house for house, seats in SEATS_OF_FACTION.items() if any(doer in _sat(p, seat, just, guess=False) for seat in seats))


def ambition_side(p: Person, goal, kinds: frozenset, doer: str, x: str, fx, before=None) -> int:
    """ED-IN-0606: DOES A DEED OF `kinds`, DONE BY `doer` TO `x`, SERVE THE GOAL (1), HURT IT (-1) OR NEITHER (0), AS FAR AS `p` KNOWS whom it touches. The kinds are the goal's `deeds:` row's
    (`rosters.yaml: goal_deeds`, whose note is the rule). `before` is when it was done, `None` for one being weighed. A claim made on the throne (`DONE_FOR_SELF`) serves the house its maker stood for just before it
    (`_claimed_for`), so a duke who takes it has served the duchy's aim and not the Crown's. Their own ledger, tenures and the map; no World."""
    row = GOAL_DEEDS[goal.deeds]
    if not kinds.isdisjoint(DONE_FOR_SELF):
        return int(not kinds.isdisjoint(row.get("serves", ())) and org_faction(goal.org_kind, goal.org) in _claimed_for(p, doer, before))
    arms, serves, hurts = (not kinds.isdisjoint(row.get(at, ())) for at in ("arms", "serves", "hurts"))
    house = org_faction(goal.org_kind, goal.org)
    if not (arms or serves or hurts) or not _bears_on(p, goal, house, doer, x, fx, before):
        return 0
    if not kinds.isdisjoint(row.get("to_head", ())) and x not in (HEAD_SEAT[house], *_sat(p, HEAD_SEAT[house], before)):
        return 0
    if not kinds.isdisjoint(row.get("to_house", ())) and x not in FACTION_BY_PROP:
        return 0
    if arms:
        if house in _houses_of(p, doer, before):
            return 1 if row.get("ends") else 0
        if row.get("ends"):          # two others fighting over it is no blow to whoever would have it
            return 0
        if doer == p.id:          # to march on a place another holds or besieges is to relieve it
            return 0 if beset(p, x, fx.get("estimate_window_seasons")) else -1
        return 0 if any(c.predicate in WAR_ON_PLACES and x in (c.subject, c.touched) and doer not in (c.subject, c.value) and before is not None and (c.when, c.lap) < before
                        for c in p.ledger) else -1
    if serves:
        return 1
    return 0 if "any" in row and _broke_first(p, goal, house, x, fx, before) else -1


def ambition_pull(p: Person, kinds: frozenset, about, fx) -> float:
    """WHAT THE AMBITIONS OF `p`'S OWN HOUSES ADD TO A DEED THEY WEIGH, in stance steps: the most that any gains by it less the most that any loses, at `Fixtures ambition_steps` for a post-holder of the house
    and `ambition_steps_member` for anybody else in it. A body's or a seat's goal is felt by whoever holds that post alone. What would serve the other side of a quarrel their house has a side in counts
    against it too, by how strong that side is; what would hurt that side is no aim of theirs, and adds nothing. A post-holder also weighs what whoever it touches last did to their house (`_use_side`); toward a rival for the throne that spares a helper and does not favour them,
    since what raises a rival costs as much. A house chooses nothing: its aim weighs, and a head may act against it."""
    houses, posts = _member_of(p), office_factions(p)
    if not houses:
        return 0.0
    gain = loss = 0.0
    used = frozenset(h for goal in (_goals.world_rows(fx) if posts else ()) if goal.deeds and GOAL_DEEDS[goal.deeds].get("follows") and org_faction(goal.org_kind, goal.org) in houses for h in _about(p, goal, fx))
    for x in about if posts else ():
        worth = _use_side(p, kinds, x, used) * fx.get("ambition_steps")
        gain, loss = max(gain, worth), min(loss, worth)
    mild = fx.get("side_mild") / fx.get("side_strong") if fx.get("side_strong") else 0.0
    for goal in _goals.world_rows(fx):
        house = org_faction(goal.org_kind, goal.org)
        if goal.deeds is not None and house not in houses:          # what would serve the other side of a quarrel their house has a side in
            sign, strength = _stake(p, houses, goal)[0]
            if sign < 0 and any(ambition_side(p, goal, kinds, p.id, x, fx) > 0 for x in about):
                loss = min(loss, -fx.get("ambition_steps" if posts else "ambition_steps_member") * (1.0 if strength == "strong" else mild))
            continue
        if goal.deeds is None or GOAL_DEEDS[goal.deeds].get("follows") or goal.org_kind != "faction" and not any(
                t.kind == "hold" and t.live and goal.org in (t.object, (SEAT_ROW_BY_ID.get(t.object) or {}).get("body")) for t in p.tenures):
            continue
        if goal.axis is not None and p.sides.get(goal.axis[0], goal.axis[1]) != goal.axis[1]:
            continue                                  # their house's aim and not their own: they take another side in it, or none
        for x in about:
            if side := ambition_side(p, goal, kinds, p.id, x, fx):
                worth = side * fx.get("ambition_steps" if house in posts else "ambition_steps_member")
                gain, loss = max(gain, worth), min(loss, worth)
    return gain + loss


def last_use(p: Person, x: str) -> int:
    """ED-FA-0144: WHAT `x` LAST DID TO `p`, TO ANYBODY WHO THEN ACTED FOR A HOUSE OF THEIRS, TO THE HOUSE ITSELF OR TO A PLACE IN `p`'S CHARGE: a help (1), a harm (-1), or neither that `p` knows of (0). The newest deed
    `p` holds; of two at one moment, the harm. A harm wholly forgiven is none, and a help stays one. A bench that gave somebody a seat has passed no sentence on them (`_given`). Their own ledger (AX-2)."""
    houses, filed, found = _member_of(p), _filed(p.ledger), [(-math.inf, -math.inf, 0)]
    mine = {(c.when, c.lap, c.chain) for c in filed.sentences.get(p.id, ()) if not _given(filed, c, p.id)}          # the one sentenced sees the judge beside the court's seat, and not beside themself
    for c, left in attributed_deeds(p.ledger, x, forgiven_since(p, x)):
        sign = -1 if c.predicate in USE_HARMS else 1 if c.predicate in USE_HELPS else 0
        if not sign or not left and sign < 0 or (to := _touched_by(p, c)) is None:
            continue
        if c.predicate in COUNTERPARTY_KINDS:
            if _given(filed, c, to):
                continue
            to = p.id if (c.when, c.lap, c.chain) in mine else to
        if to == p.id or not houses.isdisjoint(_houses_of(p, to, (c.when, c.lap))) or own_by(p, to, c.when)[0] == "charge":
            found.append((c.when, c.lap, -sign))
    for c in filed.sentences.get(x, ()):          # sentenced in their absence: they saw nobody's hand, and word of the verdict names two people, themself and the judge
        at = c.when, c.lap, c.chain
        if at in mine and not any(y.startswith("p_") and any((d.when, d.lap, d.chain) == at for d in said) for y, said in filed.sentences.items() if y not in (x, p.id)):
            found.append((c.when, c.lap, 1))
    return -max(found)[2]


def _given(filed, c, who: str) -> bool:
    """Is the verdict `c` a seat given to `who`, and no sentence on them (`given_seats`)?"""
    return c.predicate == DETERMINED_KIND and (c.when, c.lap, c.chain) in filed.given_seats.get(who, ())


def _use_side(p: Person, kinds: frozenset, x: str, used: frozenset) -> int:
    """DOES A DEED OF `kinds` TO `x` SUIT WHAT THEY LAST DID TO `p`'S HOUSE: to favour whoever helped it does (1) and to hurt them does not (-1). The other way about, for whoever harmed it, only where a goal says they are
    to be used (`used`): a wrong is otherwise weighed by what `p` feels of it."""
    who = next(iter(_sat(p, x)), None) if x in SEAT_ROW_BY_ID else x
    if who is None or not _member_of(p).isdisjoint(_houses_of(p, who)):
        return 0
    last = last_use(p, who)
    if not last or last < 0 and who not in used:
        return 0
    row = GOAL_DEEDS["rule"] if last > 0 else GOAL_DEEDS["against"]          # to curb them is no blow struck
    return (not kinds.isdisjoint(row["serves"])) - (not kinds.isdisjoint(row["hurts"]))


def _stake(p: Person, houses: frozenset, goal) -> tuple:
    """`(what it is to `p`, one of `houses`, that the goal is served, that it is hurt)`, as `(sign, strength)` pairs: by the side they take themself in its quarrel, mildly, or nothing where they have decided on none
    (`Person.sides`); else their house's own ambition strongly, and another's by the side their body takes on its axis (`rosters.yaml: political_axes`). On `throne` what hurts one house is no help to the others, and `nobody` is against whoever is raised."""
    if goal.axis is not None and goal.axis[0] in p.sides:
        sign = 0 if (own := p.sides[goal.axis[0]]) is None else 1 if own == goal.axis[1] else -1
        return (sign, "mild"), (-sign, "mild")
    if org_faction(goal.org_kind, goal.org) in houses:
        return (1, "strong"), (-1, "strong")
    best = (0, "mild"), (0, "mild")
    if goal.axis is not None:
        axis, side = goal.axis
        for body in sorted(houses):
            for mine, strength in AXIS_SIDES.get(body, {}).get(axis, {}).items():
                here = (1, -1) if mine == side else (-1, 0) if axis == "throne" and mine != "nobody" else (-1, 1)
                if not best[0][0] or strength == "strong":
                    best = tuple((s, strength) for s in here)
    return best


def _cause(p: Person, referent: str, fx) -> float:
    """WHAT `referent`'S DEEDS DID FOR OR AGAINST WHAT `p`'S HOUSE HAS A SIDE IN (ED-IN-0606, ED-IN-0611), in stance steps: each deed `p` holds a claim of, once for its kind and each one it touched, by every ambition
    it served or hurt; of several on one axis, the one that says most. A strong side counts `Fixtures side_strong`, a mild one `side_mild`. Forgiveness lessens it as it does any wrong."""
    if referent == p.id:
        return 0.0
    done: dict = {}
    for c, factor in attributed_deeds(p.ledger, referent, forgiven_since(p, referent)):
        factor *= relied_on(p, c.teller) if c.predicate in AMBITION_KINDS else 1.0
        if c.predicate in AMBITION_KINDS and (x := _touched_by(p, c)) is not None and factor > done.get((c.predicate, x), (0.0, None))[0]:
            done[c.predicate, x] = factor, (c.when, c.lap)
    houses = _member_of(p) if done else ()
    if not houses:
        return 0.0
    worth = {"strong": fx.get("side_strong"), "mild": fx.get("side_mild")}
    most: dict = {}
    for goal in _goals.world_rows(fx):
        if goal.deeds is None:
            continue
        served, hurt = _stake(p, houses, goal)
        if not (served[0] or hurt[0]):
            continue
        for (kind, x), (factor, when) in done.items():
            if side := ambition_side(p, goal, frozenset({kind}), referent, x, fx, when):
                sign, strength = served if side > 0 else hurt
                felt, at = sign * worth[strength] * factor, (kind, x, goal.axis[0] if goal.axis else goal.id)
                if abs(felt) > abs(most.get(at, 0.0)):
                    most[at] = felt
    return ltr_sum(most[k] for k in sorted(most))


def deeds_judged_steps(p: Person, referent: str, scar_shift: float = 0.0, sworn_bond: float = 0.0,
                       hold: str = _CONTROL_SCAR_HOLD, mass: float = _CONTROL_SCAR_MASS, kin_bond: float = 0.0, impeach_gain: float = 0.0) -> tuple:
    """`(judged, told)`: WHAT `p`'S PURSUITS MAKE OF `referent`'S DEEDS, in stance steps (`deed_steps`; `Fixtures regard_unit` `stance`), split by `firsthand` as `deeds_judged` splits them.
    ED-IN-0606 (change C): a deed counts once for its kind and each one it touched, at its furthest from 0, and one that touched nobody once for its kind: a hundred letters are not a hundred wrongs.
    A lost contest leaves one mark, however many were lost. What a deed HARMED is `_harms`'."""
    axis_w, cosines = None, {}
    best: dict = {}
    marks = forgiven_since(p, referent)
    for c, factor in attributed_deeds(p.ledger, referent, marks):
        if axis_w is None:
            axis_w = projected_axes(p, scar_shift, hold=hold, mass=mass)
        key = c.predicate, _done_to(c)
        if key[1] == p.id and c.predicate in HARM_GRADES:
            continue                # a harm to `p` themself is weighed as the harm it was (`_harms`), and not again as the kind of deed it is
        v = deed_steps(p, axis_w, c, sworn_bond, kin_bond=kin_bond, impeach_gain=impeach_gain, cosines=cosines) * factor * relied_on(p, c.teller)
        if key not in best or abs(v) > abs(best[key][0]):
            best[key] = v, bool(c.firsthand)
    judged, told = (ltr_sum(v for v, seen in best.values() if seen is half) for half in (True, False))
    lost = _filed(p.ledger).bested.get(referent)
    if lost:
        judged += CONTEST_MARK * max(_mark_factor(c, marks) for c in lost)
    return judged, told


def holds_dispute(p: Person, referent: str, scar_shift: float = 0.0, sworn_bond: float = 0.0,
                  hold: str = _CONTROL_SCAR_HOLD, mass: float = _CONTROL_SCAR_MASS, kin_bond: float = 0.0, fade: tuple = (0, 0), own: bool = False) -> bool:
    """v11 CR-87 (the DISPUTE, `challenge`'s conjunct; `data/requires.py`'s `dispute` stem): DOES `p` HOLD A WRONG `referent` DID HIM --
    the deed half of `grievance_against` above zero (B21d.05, CR-88 (4): re-pointed from `deeds_judged`' net sum below zero). AGAINST ONLY: a
    deed he approves cancels none he condemns, and one deed counts once however often it is told (`_deed_grievance`). The deed half and not
    the total: a grudge or a rival creed alone opens no duel (they reach the duel's choice through `regard`, A-47's shape). The weigh's
    `confidence_default` is the control's: a support is above zero iff some claim of the deed has a confidence above zero, so the answer is
    the same at any positive `confidence_default`. Person-side; the fold asks it of the actor's own ledger. [ASSUMPTION; medium; Jordan to
    correct; revert: drop the conjunct from `challenge`'s cell.] It reads `p.tenures`
    too (a deed on a seat he holds is done to him: `harness/loops.py`'s `dispute` row declares it). B51.08: `fade` is `grievance_fade(fx, tick)`,
    the `(tick, decay)` his claims are read at when `Fixtures grievance_fades` is on; the default `(0, 0)` reads them as stored."""
    if own:      # v19 (part 11 §2 step 6): a CHALLENGE needs a wrong done to him or his (`dispute_grounds`); every other reader takes any wrong
        return bool(dispute_grounds(p, referent, scar_shift, sworn_bond, hold, mass, kin_bond, fade, own=True))
    return _deed_grievance(p, referent, scar_shift, sworn_bond, hold, mass, _CONTROL_CONFIDENCE, kin_bond, *fade) > 0.0


#: v19 DUELS: the kinds that hurt a body, the kind a duel accepted leaves beside them (`verb_table.yaml`'s `accept` row), and a march's arrival and the field it came to.
BODILY_HARM = frozenset(("person.died", "body.changed"))
DUEL_FOUGHT = "duel.fought"
MARCH_ARRIVED, MARCH_FIELDS = "army.arrived", frozenset(("field.won", "field.unopposed"))
MARCHES = MARCH_FIELDS | {MARCH_ARRIVED}


def worst_bodily_wrong(p: Person, against: str, fx) -> float:
    """THE WEIGHT OF THE WORST SINGLE UNANSWERED DEATH OR WOUND `against` did `p` or their kin, as it was done (`serious_wrong`, which says what counts); 0 where there is none."""
    own = {p.id} | (_kin(p) if fx.get("kin_bond") else set())
    worst = max((weight for claims, weight in
                 _own_wrongs(p, against, fx.get("scar_weight_shift"), fx.get("sworn_bond"), fx.get("scar_hold"), fx.get("scar_primary_mass"),
                             1, fx.get("kin_bond"))       # weighed at 1 for any confidence above 0: they believe it or do not, and doubt does not shrink it
                 if claims[0].predicate in BODILY_HARM and claims[0].subject in own), default=0.0)
    # [canonical: ED-SC-0106] the digits only clear floating-point dust from a sum
    return round(worst, 6)


def serious_wrong(p: Person, against: str, fx, tick: int) -> bool:
    """v19 DUELS (ED-SC-0106): has `against` done `p` or theirs a serious wrong that is unanswered? THE SINGLE WORST ONE, AS IT WAS DONE: one deed of `_deed_wrongs`' measure that
    was a death or a wound to them or their kin (`_own_wrongs`; nothing else is serious), unfaded and undiscounted for doubt (the deed as done, to anyone who
    holds a claim of it at all), at `Fixtures.serious_wrong`. A court's judgement answers nothing here yet: no claim says which wrong was judged. Many small ones do not add up to it, and it does not wear off (fading goes on governing regard,
    forgiveness and who bothers to call out); it is answered by being forgiven or fought over (the forgiveness mark, `forgiven_since`), and a grudge kept after the deed is
    forgotten is no one deed. Rounded so a wrong that comes to the line by addition reaches it. `tick` is taken for the readers' one shape."""
    return worst_bodily_wrong(p, against, fx) >= fx.get("serious_wrong")


TENURE_CLOSED = "tenure.closed"             # a hold, an oath or a commitment ended
LAND_BOUND = "rung.ceded"                   # what an accord does with the giver's land, as a deed (`terms_worth`)
RELEASE_KIND = "commitment.ended"           # `release`'s kind: a commitment let go (`data/verbs.py` holds its row)
JOINED_KIND = "commitment.made"             # `commit`'s: a commitment taken up
GIVEN_UP_KINDS = frozenset(("commit", "oblige", "hold", "tie", "knot", "succeed"))     # the edges `release` closes, by kind

_CONTROL_CONFIDENCE = DEFAULT_FIXTURES.get("confidence_default")     # [canonical: engine/season/data/fixtures.py §confidence_default]


def _deed_grievance(p: Person, referent: str, scar_shift: float, sworn_bond: float, hold: str, mass: float,
                    confidence_default: float, kin_bond: float = 0.0, tick: int = 0, decay: int = 0) -> float:
    """B21d.05 (CR-88 (2), the deed half of `grievance_against`): `Σ over DISTINCT deed triples t of max(0, -steps(t)) · support(t)`, in stance steps.

    A triple is `(subject, predicate, value)` among `attributed_deeds(p.ledger, referent)`, in ledger order. `steps` is `deed_steps` (B10.09's
    unit), its worst claim; a paired deed whose patient is an object of `p`'s own live `hold` is read with `p` as its patient (`_bond`'s self
    rule), so a condemned seizure of his seat weighs double. `support` is `LedgerReader._support` over the triple's claims at the weigh
    `min(1, confidence / confidence_default)`: a noisy-OR over DISTINCT origins (`claim_origin`), one origin once at its highest weight
    (ED-IN-0322: corroboration firms one deed toward its full step and stops there; only distinct deeds add up). `confidence` is read at `tick`
    less `decay` per season elapsed (`state/ledgers.py::present_confidence`, the one owner of the fade; B51.08, ED-IN-0408 overwriting ED-IN-0322's
    stored-confidence reading, CR-83's measurement being that grievance then only rises). The caller hands `(tick, decay)` from `grievance_fade`:
    `(0, 0)` while `Fixtures grievance_fades` is off, where `present_confidence` is the stored value, so there is no second branch here. Never
    `teller_weight`. LIMIT, inherited (B11.02 §10 (4)): two deeds of one kind by `referent` are one triple.
    B28.05 (S1-D §2): a claim's wrong is multiplied by its forgiveness factor (`attributed_deeds`' `mark`, as `deeds_judged` reads it), so a deed
    forgiven at an ending band is no wrong and the dispute ends, and a deed of the same kind done after the mark is a wrong in full."""
    total = 0.0
    for _claims, weight in _deed_wrongs(p, referent, scar_shift, sworn_bond, hold, mass, confidence_default, kin_bond, tick, decay):
        total += weight
    return total


def dispute_grounds(p: Person, referent: str, scar_shift: float = 0.0, sworn_bond: float = 0.0,
                    hold: str = _CONTROL_SCAR_HOLD, mass: float = _CONTROL_SCAR_MASS, kin_bond: float = 0.0, fade: tuple = (0, 0), own: bool = False) -> tuple:
    """B28.38 (v14 D-23; c_feud BS-8): THE GROUNDS OF `p`'s DISPUTE WITH `referent` -- one claim id per distinct deed triple `holds_dispute` counts
    as a wrong (`_deed_wrongs`, the one walk, at its weigh), the triple's first claim in ledger order, so a deed told him twice is one ground. Empty
    exactly where `holds_dispute` is False at the same `fade` (B51.08: `grievance_fade(fx, tick)`, as `holds_dispute` takes it). `_eff_challenge`
    writes it into the challenge it mints (`grounds`). Person-side (AX-2)."""
    walk = (p, referent, scar_shift, sworn_bond, hold, mass, _CONTROL_CONFIDENCE, kin_bond, *fade)
    return tuple(claims[0].id for claims, weight in (_own_wrongs(*walk) if own else _deed_wrongs(*walk)) if weight > 0.0)


def _own_wrongs(p: Person, referent: str, *rest):
    """`_deed_wrongs`, KEPT TO THE CLAIMS THAT CAN THEMSELVES GROUND A FIGHT, so a wrong's weight, its forgiveness and its ground all come from claims that touched `p` or theirs: another deed of
    the same kind that did not, answered or not, lends nothing."""
    mine = house = None

    def touches(c) -> bool:
        nonlocal mine, house
        if c.predicate not in CHALLENGE_WRONGS:        # a gift, a decree, a question: harms nobody (`rosters.yaml: challenge_wrongs`)
            return False
        filed = _filed(p.ledger)
        if c.predicate in MARCHES:                     # a field one of their own house won or came to is no wrong to them
            house = officers_named(p, _houses(p)) if house is None else house
            if referent in house:
                return False
            if c.predicate == "field.won" and (c.subject, c.when) not in filed.arrivals:
                return False                            # the Event names the beaten too: only who came to the place did the field
        mine = _theirs(p) if mine is None else mine
        return bool((_touched(p, c, filed) - {referent}) & mine)

    yield from _deed_wrongs(p, referent, *rest, only=touches)


def _houses(p: Person) -> frozenset:
    """THE FACTIONS `p` IS OF: whose seat they hold, whose cause they are committed to, and whose seat they are sworn to (their own Tenures; AX-2)."""
    mine = office_factions(p)
    for t in p.tenures:
        if t.live and t.kind == "commit" and t.object in FACTION_BY_PROP:
            mine |= {FACTION_BY_PROP[t.object]}
        elif t.live and t.sworn and (f := org_faction("seat", t.object)) is not None:
            mine |= {f}
    return mine


def _kin(p: Person) -> set:
    """`p`'s kin: a live tie of theirs, or one their ledger names."""
    return {t.object for t in p.tenures if t.live and t.kind == "kin"} | _filed(p.ledger).kin_and_sworn[0]


def _theirs(p: Person) -> set:
    """`p` AND THEIRS (part 11 §2 step 6), as their own state names them: themself; what a live tie of theirs reaches (a seat or thing held, a house or cause committed to, a seat sworn to, a tie, a knot, kin);
    kin their ledger names; the holder of a seat they are sworn to; and, for a seat-holder, those they know to have sworn (`duty.taken`). Person-side (AX-2).
    [ASSUMPTION; medium; Jordan to correct: their house is the faction itself, not every man of it.]"""
    mine = {p.id} | {t.object for t in p.tenures if t.live and t.kind in GIVEN_UP_KINDS}
    _, sworn = _filed(p.ledger).kin_and_sworn
    mine |= _kin(p) | {h for t in p.tenures if t.sworn and t.live for h in holders_named(p.ledger, t.object)}
    if any(t.kind == "hold" and t.live for t in p.tenures):
        mine |= sworn
    return mine


def _touched(p: Person, c, filed=None) -> set:
    """WHOM OR WHAT THE DEED CLAIM `c` RECORDS IT TOUCHED, the doer among them: the subjects of the claims of its kind, day and telling (what was changed or given up; a paired deed's patient);
    the one the doer was seen to act on (`deed_counterparty`); `p`, where the deed was done to the claim's holder; and whom a paper so named is addressed to or about, where `p` holds what it says.
    A claim that records none of these touched nobody `p` can name. Person-side (AX-2)."""
    filed = _filed(p.ledger) if filed is None else filed
    if c.touched is not None:          # OWN DEED: the claim says itself whom it touched, and that alone
        hit = {c.touched}
    else:
        # a paired deed's claim is about its patient; only a claim that names nobody is matched with the others of its day
        hit = {c.subject} if c.predicate in PAIRED_KINDS else set(filed.days.get((c.predicate, c.when, c.lap, c.chain), ()))
        who = deed_counterparty(c, filed.seen)
        if who is not None:
            hit.add(who)
    if done_to_holder(c):
        hit.add(p.id)
    for rid in hit & filed.papers.keys():
        for d in filed.papers[rid]:
            said = content_said(d) or {}
            hit.update(addressees_of(said))
            if isinstance(said.get(ABOUT_KEYS.get(content_kind(d))), str):
                hit.add(said[ABOUT_KEYS[content_kind(d)]])
    return hit


def _deed_wrongs(p: Person, referent: str, scar_shift: float, sworn_bond: float, hold: str, mass: float,
                 confidence_default: float, kin_bond: float = 0.0, tick: int = 0, decay: int = 0, only=None):
    """`_deed_grievance`'s walk (B28.38 split it out, unchanged): `(claims, wrong · support)` for each distinct deed triple whose wrong is above
    zero, in ledger order of its first claim, each claim's confidence read at `(tick, decay)` (B51.08, `_deed_grievance`'s docstring). Its two
    readers are the sum (`_deed_grievance`) and the grounds (`dispute_grounds`)."""
    groups: dict = {}
    factors: dict = {}
    given = filed = kin = None            # NEWS (v19): the releases of a commitment that touch `p`, by their day and telling; read only if one is judged
    for c, factor in attributed_deeds(p.ledger, referent, forgiven_since(p, referent)):
        if c.predicate == RELEASE_KIND:
            if given is None:
                given = _released_touching(p)
            if c.touched != p.id and all(who == c.subject for who in given.get((c.when, c.lap, c.chain), ())) and c.touched not in {t.object for t in p.tenures if t.live}:
                continue        # a commitment given up that was nothing to `p` is news of the man's character, no wrong done to them
        row = DEED_TOUCHES.get(c.predicate, {}) if c.touched is not None else {}
        if row.get("weigh") == "kindness" or not row.get("wrong", True):
            continue            # a kindness, a yield, a pardon or a failed nursing moves regard and is no wrong done
        if _duel_hurt(c, filed := filed or _filed(p.ledger)):
            continue
        if c.predicate == MARCH_ARRIVED and (c.subject, c.when) in (filed := filed or _filed(p.ledger)).fields:
            continue        # v19 DUELS: one march is one wrong; the field it came to is that wrong
        if only is not None and not only(c):
            continue
        groups.setdefault((_done_to(c) if c.predicate in PAIRED_KINDS else c.subject, c.predicate, c.value), []).append(c)      # three of theirs condemned by one judge are three wrongs
        factors[id(c)] = factor
    if not groups:
        return
    axis_w, cosines = projected_axes(p, scar_shift, hold=hold, mass=mass), {}
    held = {t.object for t in p.tenures if t.kind == "hold" and t.live}
    reader = LedgerReader(p.ledger, lambda c: min(1.0, present_confidence(c.confidence, c.when, tick, decay) / confidence_default))
    for (subject, kind, _value), claims in groups.items():
        patient = p.id if kind in PAIRED_KINDS and subject in held else None
        wrong = max(max(0.0, 0.0 - deed_steps(p, axis_w, c, sworn_bond, patient=patient, kin_bond=kin_bond, cosines=cosines)) * factors[id(c)] for c in claims)
        if kind in BODILY_HARM and (subject == p.id or (kin_bond and subject in (kin := _kin(p) if kin is None else kin))):     # `kin_bond` 0: kinship reads nothing
            # v19 DUELS: a death or a wound done to them or their kin is a full step whatever they hold dear (a full one is `_bond` at full condemnation)
            wrong = max(wrong, _bond(p, subject, -1.0, sworn_bond, kin_bond) * max(factors[id(c)] for c in claims))
        if wrong:
            yield claims, wrong * reader._support(claims)[0]


def _released_touching(p: Person) -> dict:
    """`{(when, lap, chain): {what was released}}` of the releases `p` holds word of that touch them: the thing given up is `p`, or something `p` is committed, sworn, seated or tied to (their house, their
    creed, their lord's seat). A release names both who let go and what was let go (`epistemic.claim_subjects`). [ASSUMPTION; medium; Jordan to correct: `about` them is read only as the thing being them; what
    a sworn matter is about is not on the claim.]"""
    mine = {p.id} | {t.object for t in p.tenures if t.live and t.kind in GIVEN_UP_KINDS}
    return {day: hit for day, what in _filed(p.ledger).releases.items() if (hit := what & mine)}


class GrievanceParts(NamedTuple):
    """THE ADDENDS OF `grievance_against`, on one unit (the stance row's valence step), and their sum `total = (deeds + stance) + creed`."""
    deeds: float
    stance: float
    creed: float
    total: float


def strongest_wrong(p: Person, fx, tick: int, among) -> Optional[tuple]:
    """AFTERMATH (v19): `(referent, ((subject, predicate, value), ...))`: whom, of the persons `among` (a quarrel is with a person), `p` holds the most against (`grievance_against`'s deed half) on claims
    they still hold, and those claims: the grounds (`dispute_grounds`) with the sighting or blow that names their doer (`deed_doer`'s); or `None`. Read at their death, for whoever takes up their quarrel."""
    ranked = sorted(((grievance_against(p, r, fx, tick).deeds, r) for r in _filed(p.ledger).deeds if r in among and r != p.id), reverse=True)
    for worth, r in ranked:
        if worth <= 0.0:
            break
        grounds = set(dispute_grounds(p, r, fx.get("scar_weight_shift"), fx.get("sworn_bond"), fx.get("scar_hold"), fx.get("scar_primary_mass"),
                                      fx.get("kin_bond"), grievance_fade(fx, tick)))
        ground = [c for c in p.ledger if c.id in grounds]
        if ground:
            at = {(c.subject, c.when, c.lap, c.chain) for c in ground}
            named = [c for c in p.ledger if c.predicate in (SEEN_PREDICATE, HAND_PREDICATE) and (c.subject, c.when, c.lap, c.chain) in at]
            return r, tuple(dict.fromkeys((c.subject, c.predicate, c.value, c.touched) for c in ground + named))
    return None


def grievance_fade(fx, tick: int) -> tuple:
    """B51.08: `(tick, decay)`, what a grievance reader (`_deed_grievance`, `holds_dispute`, `grievance_against`) reads his claims at: `tick` and
    `Fixtures.claim_decay()` while `Fixtures grievance_fades` is on, else `(0, 0)` (a claim reads as deposited, the control and the revert).
    `fx` `None` reads the control."""
    return (tick, fx.claim_decay()) if fx is not None and fx.get("grievance_fades") else (0, 0)


def wrong_size(p: Person, referent: str, fx, tick: int) -> float:
    """HOW LARGE A WRONG `p` HOLDS AGAINST `referent`, in stance steps (B28.05, S1-D §2; v19 ROLLS: read by the choice of an act whose row `weighs_wrong`): the larger of the
    grudge he keeps (`held_against`: `-valence x weight`) and the wrongs his own ledger holds (`_deed_grievance` and `kept_grudge`; each deed counts once however often it was
    told, one he approves lessens none, a deed forgiven weighs at its factor). A GRUDGE AND THE DEEDS THAT MADE IT ARE ONE WRONG, never a sum. Where his scars sharpen it
    (`Fixtures.scar_weight_shift`) the sharper reading stands."""
    rest = (*(fx.get(k) for k in ("sworn_bond", "scar_hold", "scar_primary_mass", "confidence_default", "kin_bond")), *grievance_fade(fx, tick))
    felt = -sum(float(row[1]) * float(row[2]) for row in held_against(p, referent))
    size = lambda shift: max(felt, _deed_grievance(p, referent, shift, *rest) + kept_grudge(p, referent))
    plain, shift = size(0.0), fx.get("scar_weight_shift")
    return max(plain, size(shift)) if shift else plain


def grievance_against(p: Person, q: str, fx=None, tick: Optional[int] = None) -> GrievanceParts:
    """THE BETRAYAL READING (B21d.05, CR-88 (2); ED-IN-0322, ED-IN-0335): the wrongs `p` holds `q` did him, computed when read and stored nowhere.

      * `deeds` -- `_deed_grievance`: each distinct deed of `q`'s his pursuits, kin and holdings score against him, firmed by its distinct origins;
      * `stance` -- his stance rows toward `q` as a grudge, `min(-MEMBER_BAND, max(0, -stance_toward))`: at most ONE step, CR-87's bound on a
        build-time disaffection (a stance row carries no provenance, K-49, so a grudge earned in play is capped alike);
      * `creed` -- 1 where he and `q` share a faction by seat (he holds a seat of F and his own ledger names `q` holding one, `officers_named`) and
        he holds a live `commit` to a faction Proposition (`FACTION_BY_PROP`) of another faction; else 0.

    Every build-time ingredient together reads at most 2.0, and `Fixtures betrayal_band` is refused below 2.0 where it is read
    (`decision/options.py`), so a betrayal needs deeds. NOT BUILT, the gap recorded: deeds by F's officers acting through `q`'s seat (no carrier
    says a deed was done through another man's seat; `Seen.why` ships at chance 0.0). `fx` supplies the readers' fixtures as `regard_parts`
    reads them (`scar_weight_shift`, `sworn_bond`, `kin_bond`, `scar_hold`, `scar_primary_mass`) and `confidence_default`; `None`
    reads the controls. Person-side, no World (AX-2). B51.08: `tick` is what the deeds are read at when `Fixtures grievance_fades` is on (`grievance_fade`);
    omitted, an interior's own (`carriers.fade_of`), so a caller holding a stored `Person` (a world reader) passes `w.tick`."""
    get = (lambda k: DEFAULT_FIXTURES.get(k)) if fx is None else fx.get
    shift, sworn, kin = (0.0, 0.0, 0.0) if fx is None else (fx.get("scar_weight_shift"), fx.get("sworn_bond"), fx.get("kin_bond"))
    deeds = _deed_grievance(p, q, shift, sworn, get("scar_hold"), get("scar_primary_mass"), get("confidence_default"), kin,
                            *grievance_fade(fx, fade_of(p)[0] if tick is None else tick)) + kept_grudge(p, q)
    stance = min(0.0 - MEMBER_BAND, max(0.0, 0.0 - stance_toward(p, q)))
    creed = 0.0
    shared = officers_named(p, office_factions(p)).get(q)
    if shared and any(t.kind == "commit" and t.live and t.object in FACTION_BY_PROP and FACTION_BY_PROP[t.object] not in shared
                      for t in p.tenures):
        creed = CREED_STEP
    return GrievanceParts(deeds, stance, creed, (deeds + stance) + creed)


def names_holder(p: Person, holder: str) -> bool:
    """B51.04: DOES `p`'S OWN LEDGER NAME `holder` AS HOLDING A SEAT OR RUNG: `holders_named` (the claims of a `hold` opening) or `believed_holder` (the
    `held_by` claim B38.04/B38.05 deposit, which is all a commoner holds of the seat over him), over each object his ledger says something of. His ledger only
    (AX-2); over-inclusive as `holders_named` is, so the caller that knows the seats (`world_q.aggrieved_at`) gives the holders it asks about."""
    for x in {c.subject for c in p.ledger if c.predicate == HELD_BY_PREDICATE or c.predicate in HOLD_OPEN_KINDS}:
        if holder in holders_named(p.ledger, x) or believed_holder(p, x) == holder:
            return True
    return False


def aggrieved_toward(p: Person, holder: str, bar: Optional[float], fx=None, tick: Optional[int] = None, named: bool = False) -> bool:
    """B51.04 (J-4; R-1, R-15): IS `p` AGGRIEVED TOWARD `holder`, the ONE predicate (`world_q.aggrieved_at` calls it): his own ledger names
    `holder` as holding a seat (`names_holder`) and `grievance_against(p, holder, fx).deeds >= bar`, the wrongs his own ledger attributes to him, read at
    `tick` (a caller holding a stored `Person` passes `w.tick`, as `grievance_against` asks). For a holder whose faction `p` shares by seat
    (`officers_named`) the bar is `Fixtures betrayal_band` where it is set (the side gate, its one owner: he who must be loyal is aggrieved only past `betrayal_band`, read here as `deeds >= band` on the raw fixture; the
    duty decline `decision/options.py` reads `total > band` after `betrayal_band(fx)`'s own floor check, so the two bars are the same fixture, not the same comparison). `bar` `None` is the control and the revert: nobody is aggrieved. Computed when read, stored nowhere; person-side, no World (AX-2).
    A bar that is not a positive number is refused, since `deeds >= 0` would aggrieve everyone toward everyone he names. `named=True` is the caller's word that it read `holder` off
    the claims `names_holder` reads (`world_q.aggrieved_at` does, from `holders_named` and `believed_holder`), so the ledger is not walked a second time for it."""
    if bar is None:
        return False
    if not bar > 0:
        raise ValueError(f"aggrieved_threshold {bar} is not a positive number: a person with no wrong done him would read aggrieved (B51.04)")
    if holder == p.id or not (named or names_holder(p, holder)):
        return False
    band = None if fx is None else fx.get("betrayal_band")
    if band is not None and holder in officers_named(p, office_factions(p)):
        bar = band
    return grievance_against(p, holder, fx, tick).deeds >= bar


#: B21d.05: what a commitment to a rival creed adds to `grievance_against`: one valence step, the unit every addend is read on.
CREED_STEP = 0.0 - MEMBER_BAND   # [JUSTIFIED: one valence step -- the stance row's unit, which `deed_steps` (B10.09) and the grudge's cap (`MEMBER_BAND`) read too]
#: B21d.05: THE MOST A PERSON'S BUILD-TIME STATE CAN READ in `grievance_against` -- the grudge's cap plus the creed's step (a stance row carries no
#: provenance, K-49, so nothing else bounds it). `decision/options.py::betrayal_band` refuses a band below it, so a betrayal needs deeds.
BUILD_TIME_GRIEVANCE = (0.0 - MEMBER_BAND) + CREED_STEP


#: B21d.05: EACH FACTION'S ROSTERED SEATS -- the `offices.yaml` rows whose faction (`data/goals.py::org_faction`, the rule `Office.__post_init__` runs)
#: is it, with its `head_seat` (`rosters.yaml: factions.head_seat`) united in, so a head seat authored under another body still binds. A seat founded
#: in play has no row and is in none (a limit, stated: reading its faction person-side needs a carrier the hold Tenure does not hold).
SEATS_OF_FACTION: dict = {}
for _s in SEAT_ROW_BY_ID:
    if (_f := org_faction("seat", _s)) is not None:
        SEATS_OF_FACTION.setdefault(_f, set()).add(_s)
for _f, _s in HEAD_SEAT.items():
    SEATS_OF_FACTION.setdefault(_f, set()).add(_s)
SEATS_OF_FACTION = {f: tuple(sorted(s)) for f, s in SEATS_OF_FACTION.items()}


# `seat_rank` and `SOVEREIGN_FACTION` (v12 B21d.06) live in `data/rosters.py`, beside `HEAD_SEATS`, which needs the sovereign; imported above for the readers that name them through this module.


def office_factions(p: Person) -> frozenset:
    """THE FACTIONS WHOSE SEAT `p` HOLDS (B21d.05, CR-88: an office holder of F): `org_faction` of each object of his own live `hold` Tenures, the
    ones with no faction dropped. His own Tenures only (AX-2)."""
    return frozenset(f for t in p.tenures if t.kind == "hold" and t.live and (f := org_faction("seat", t.object)) is not None)


def own_station(p: Person) -> int:
    """HOW HIGH `p`'s OWN OFFICE STANDS: the greatest `seat_rank` of the objects of his live `hold` Tenures, 0 for none (B21d.05, ED-IN-0347's
    station: an office's rank, never `standing_of`)."""
    return max((seat_rank(t.object) for t in p.tenures if t.kind == "hold" and t.live), default=0)


def named_station(ledger, x: str) -> int:
    """HOW HIGH `x`'s OFFICE STANDS, AS THE HOLDER'S OWN LEDGER NAMES IT: the greatest `seat_rank` of the rostered seats `holders_named` says `x`
    holds, 0 for none (B21d.05). World-free. Filed with the ledger (`_Filed`): a maker of offers weighs many names, and his claims do not change while he does."""
    filed = _filed(ledger)
    if x not in filed.stations:
        filed.stations[x] = max((seat_rank(s) for s in SEAT_ROW_BY_ID if x in holders_named(ledger, s)), default=0)
    return filed.stations[x]


def house_named(ledger, who: str) -> Optional[str]:
    """`faction_named`, filed with the ledger (`_Filed`): a conferrer weighs many names and his claims do not change while he does."""
    filed = _filed(ledger)
    if who not in filed.houses:
        if filed.seat_holders is None:
            filed.seat_holders = SeatHolders(filed)
        filed.houses[who] = faction_named(filed, who, filed.seat_holders)
    return filed.houses[who]


#: COMMON KNOWLEDGE (ED-IN-0655): the stem of a book's claim of kin, `(x, "kin:<role>", y)`: `y` is `x`'s <role>. Never `bond:kin`, which is the holder's OWN tie.
KIN_STEM = "kin:"


def house_of(p: Person, who: str) -> Optional[str]:
    """THE HOUSE `p` TAKES `who` TO BE OF: what their own memory says (`house_named`), and, only where it holds NOTHING on the point, what everybody where they live is taken to know (`p.common`).
    Memory that names two houses, or that they left one, is not nothing, and overrules the town (AX-2, ED-IN-0655: what a place holds in common each of its people holds, true or not)."""
    own = house_named(p.ledger, who)
    if own is not None or not p.common or not isinstance(who, str):
        return own
    filed = _filed(p.ledger)
    if filed.moves.get(who) or _factions_named(filed, who, filed.seat_holders):
        return None
    return house_named(p.common, who)


def kin_known(p: Person, who: str) -> dict:
    """`{person: what they are to `who`}` (a `kin_roles` member), as `p` has it: their own family where `who` is `p`, else what they remember and what is commonly known where they live. NOT whose kin is `p`'s own
    (`own_by`), and it makes nobody `p`'s."""
    if who == p.id:
        return {t.object: t.payload for t in p.tenures if t.kind == "kin" and t.live}
    return {c.value: c.predicate[len(KIN_STEM):] for held in (p.common, p.ledger) if held for c in _filed(held).about_subject(who) if c.predicate.startswith(KIN_STEM)}


def foes_declared(p: Person, houses: Optional[frozenset] = None, window: Optional[int] = None) -> frozenset:
    """THE HOUSES (AND THE DECLARERS) IN ARMS AGAINST ONE OF `houses` (by default those `p` HOLDS A SEAT OF), AS `p` HAS HEARD IT: off his `war.declared` claims that name whom the war was declared on
    (`Claim.touched`) and who declared it. A war he has not heard of is none, nor one he committed to and has released. One he had no part in still reads once it is over
    (a limit: no claim of his says which war a release ended), unless `window` asks only of wars declared, as far as he has heard, within that many seasons. His tenures and ledger only (AX-2)."""
    mine = {faction_prop_id(f) for f in (office_factions(p) if houses is None else houses)}
    out: set = set()
    filed = _filed(p.ledger)
    ended = {t.object for t in p.tenures if t.kind == "commit" and t.until is not None} - {t.object for t in p.tenures if t.kind == "commit" and t.live}
    lately = None if window is None else {id(c) for c in recent_claims(p.ledger, window)}
    for c in filed.war_claims:
        if lately is not None and id(c) not in lately or ended & filed.war_props.get((c.when, c.lap, c.chain), set()):
            continue                            # a war he was in himself and has given up
        house = house_of(p, c.subject)
        if c.touched in mine:
            out.update((c.subject, house))
        elif house in mine:
            out.add(c.touched)
    out.discard(None)
    return frozenset(out - mine - {p.id})


def officers_named(p: Person, factions) -> dict:
    """`{person: frozenset(the factions of `factions` whose seat `p`'s OWN LEDGER names him holding)}` (B21d.05, CR-88 (1)'s *F's head or an F
    office-holder*), `p` himself never named: `holders_named` over `SEATS_OF_FACTION[F]` for each F. An officer who has not heard who holds a seat
    is not bound toward its holder by it. Inherits `holders_named`'s over-inclusion (the conferrer of a seat changed in play), which errs toward
    loyalty and is not filtered (a filter needs the World). World-free."""
    out: dict = {}
    for f in sorted(factions):
        for s in SEATS_OF_FACTION.get(f, ()):
            for h in holders_named(p.ledger, s):
                if h != p.id:
                    out.setdefault(h, set()).add(f)
    return {h: frozenset(fs) for h, fs in out.items()}


#: `attributed_deeds`' `mark` where the caller weighs no forgiveness: it yields bare claims (every reader that is not a sum of a judge's own wrongs).
_UNMARKED = object()


def first_deed_on(ledger, subject: str) -> Optional[str]:
    """THE FIRST DEED KIND THE HOLDER KNOWS OF `subject` -- of a paper, how it was made -- that is not a covert one (one only an inquiry uncovers); `None` where none."""
    return next((k for k in _filed(ledger).deeds_of.get(subject, ()) if k not in COVERT_KINDS), None)


def attributed_deeds(ledger, referent: str, mark=_UNMARKED):
    """THE DEED CLAIMS IN `ledger` THAT RECORD AN ACT OF `referent`'s, in ledger order -- the one owner
    of *which of a holder's claims are about what this person did* (v9 SC-02 `22a`). An unpaired kind's claim is `referent`'s when its subject is
    ([ASSUMPTION, H-192]), told or not, except the holder's own act on a person he knows (v19: that is his deed, not the other's); a `PAIRED_KINDS` claim is `referent`'s when its
    `seen.who` pairing names him (`deed_doer`, IN-58) -- the paired kinds are the ones whose subject
    may be the PATIENT, so the doer is read off the sighting's `who`, never the subject, unless the claim itself names whom its
    subject touched (a judgment, an arrest: ED-SC-0109): then it is its subject's, and the deed's other claims are nobody's (`paired_hand`). A told paired claim
    is paired with the sighting told on its own chain at its own deposit (B11.22), so a deed heard second-hand
    names a doer only where the telling carried the hand (`Fixtures.told_pairing` `on`). Person-side (AX-2).
    B28.05 (S1-D §2): `mark`, where the caller passes it, is the holder's FORGIVENESS MARKS toward `referent` (`forgiven_since(p, referent)`), and each claim is yielded as `(claim, factor)`: the product of the factors of every mark whose `(when, lap)` is at or after the claim's
    (a deed HELD before he forgave it; a claim that lands later, in a later lap of the same season too, is 1.0). Its readers are the sums of a judge's own valuation
    of the deeds -- `deeds_judged` and `deeds_judged_steps` (regard's stance arm), `holds_dispute` and `grievance_against` (the duty
    decline) through `_deed_grievance`, `world_q.reception`'s own term and `explain` -- each multiplying a claim's term by its factor. `legitimacy` (`regard`'s two halves over a window) and
    `world_q.proofs` read the bare claims: forgiving a seat-holder moves `regard`, not his `legitimacy` [ASSUMPTION; plan step 4 names two summing readers; revert: pass the mark there too]. Every other reader passes nothing and gets bare claims. [ASSUMPTION; medium: a signature change to a shared
    owner, its summing callers edited in the same commit; revert: a `Person.forgiven` dict.]"""
    filed = _filed(ledger)
    cleared = filed.cleared.get(referent)
    for c in filed.deeds.get(referent, ()):
        if cleared and _taken_back(c, cleared):
            continue
        yield c if mark is _UNMARKED else (c, _mark_factor(c, mark))


def _taken_back(c, cleared: dict) -> bool:
    """ED-FA-0144: is `c` a story told its holder of one of the deeds `cleared` (`_Filed.cleared`, of whoever it is laid to), heard before they heard it was not so? What they saw themself, or hear afterwards, is none."""
    return bool(c.chain) and any((c.when, c.lap) <= at and (c.predicate, _done_to(c)) == (kind, to) and (not when or c.when >= int(when)) for key, at in cleared.items() for _x, kind, to, when in (key.split(ERRAND_SEP),))


def _mark_factor(c, marks) -> float:
    """What `marks` (`forgiven_since`) leave of a claim: the product of the factors of every mark at or after its `(when, lap)`."""
    factor = 1.0
    for key, f in marks:
        if (c.when, c.lap) <= key:
            factor *= f
    return factor


def deed_term(p: Person, axis_w: dict, c, sworn_bond: float = 0.0, *, kin_bond: float = 0.0, impeach_gain: float = 0.0) -> float:
    """WHAT ONE OF `attributed_deeds`' CLAIMS IS WORTH TO `p`, whose projected pursuits are `axis_w`:
    a paired deed `lean · bond` (`_lean`, `_bond` on the claim's patient, IN-58), any other
    `deed_valence`. The same numbers `paired_deed_term` and `deed_valence` give; `deeds_judged` and
    `world_q.reception` both read it here. `sworn_bond` (B09.20, the control 0.0) and `kin_bond` (B42.12, the control 0.0) are `deeds_judged`'s and reach
    only a paired deed; `reception` and `legitimacy` read the control. Person-side (AX-2).
    A deed done to its holder (`done_to_holder`, v12 B25.23) is `lean · _bond(p, p.id, lean)`: the holder is its counterparty. A claim that records whom the
    deed touched (`Claim.touched`) is weighed by `_touched_worth` (`rosters.yaml: deed_touches`)."""
    if c.touched is not None and c.touched != c.subject:
        lean = _lean(axis_w, c.predicate)
        return _touched_worth(p, c, lean, sworn_bond, kin_bond)
    if c.predicate in PAIRED_KINDS:
        lean = _lean(axis_w, c.predicate)
        return _paired_weight(p, c, lean, sworn_bond, kin_bond) if lean else 0.0
    lean = deed_valence(axis_w, c)
    if lean and c.predicate == IMPEACHMENT_FAILED:       # B27.29: the cost of a failed impeachment, `Fixtures impeachment_gain` (control 0.0: no cost), at the one scoring
        lean *= impeach_gain
    if lean and done_to_holder(c):
        return lean * _bond(p, p.id, lean)
    return lean


def _touched_worth(p: Person, c, lean: float, sworn_bond: float = 0.0, kin_bond: float = 0.0) -> float:
    """v19 OWN DEED: A DEED WEIGHED BY WHOM IT TOUCHED, by the `weigh` of its kind's `rosters.yaml: deed_touches` row. `harm` is the injury rule, `lean · _bond`
    toward the one touched (he himself is his own full ally). `kindness` adds, to the pursuits' reading, what `p` feels for the one it was done for (`_toward`):
    one term added, not a factor, so a post given to a friend reads well and to an enemy badly. `none` (a kind the roster records and does not weigh) is `lean`."""
    weigh = DEED_TOUCHES.get(c.predicate, {}).get("weigh")
    if weigh == "kindness":
        return lean + _toward(p, c.touched)
    if weigh == "harm" and lean:
        return lean * _bond(p, c.touched, lean, sworn_bond, kin_bond)
    return lean


def _toward(p: Person, other: str) -> float:
    """What `p` feels for `other` on `[-1, +1]`, stored half only (as `_bond` reads it); his own self is `+1`."""
    return 1.0 if other == p.id else max(-1.0, min(1.0, stance_toward(p, other) / STANCE_MAX))


#: The kinds that say an order was given: what the verbs that proclaim one emit (`rosters.yaml: proclaimed`), never spelt.
ORDER_GIVEN_KINDS = tuple(sorted({k for verbs in PROCLAIMED.values() for v in verbs for k in VERB_TABLE[v].emits} & set(_verbs.DEED_KINDS)))


def giver_seen(ledger, order: str) -> Optional[str]:
    """WHO THE HOLDER SAW GIVE `order`, by their own ledger alone (AX-2), or `None`: the hand their sighting of the giving names (`_named_hand`). Whoever only handed the paper on is never
    named, nor is the judge of an order a sentence carries, whose sighting is filed under the sentenced."""
    filed = _filed(ledger)
    given = next((c for k in ORDER_GIVEN_KINDS for c in filed.cell(order, k) if c.firsthand), None)
    return None if given is None else _named_hand(filed.seen[0].get((order, given.when, given.lap), ()), order, _KIND_STRATA[given.predicate])


def order_read(ledger, order: str) -> dict:
    """WHAT THE PAPER OF `order` SAYS, by the newest text of it the holder has; `{}` where they have read none."""
    read = _filed(ledger).papers.get(order, ())
    return (content_said(max(read, key=lambda c: (c.when, c.lap))) or {}) if read else {}


def giver_named(ledger, order: str) -> Optional[str]:
    """WHO THE PAPER OF `order` SAYS GAVE IT (`by`), or `None`: they have read none, or it names nobody. A forger's paper names whom the forger chose."""
    return order_read(ledger, order).get("by")


def is_order(ledger, paper: str) -> bool:
    """IS `paper` AN ORDER TO DO SOMETHING, by what the holder knows of it: its text says what is to be done, or whom to take, or they saw or heard it given as one. A grant, a charter or an offer is none, though it is answered with the same words."""
    said = order_read(ledger, paper)
    return bool(said.get("order") or said.get("warrant") or said.get("amends")) or bool(_filed(ledger).cell(paper, "order.given"))


def done_to_holder(c) -> bool:
    """IS THE CLAIM `c` A DEED DONE TO ITS HOLDER (v12 B25.23): an UNTOLD claim (no chain) of a `rosters.yaml: done_to_holder` kind -- an unpaired kind whose untold
    copy WITNESS deposits to the one it was done to alone (`petition.ignored`: the petition's holder), so the holder is the deed's counterparty and `_bond`'s self rule
    reads it (an approval cancelled, a condemnation doubled). A told copy is somebody else's wrong to its hearer: `False`. Read by `deed_term` and `deed_steps`, the two
    worths; whose deed it is stays `attributed_deeds`' (the claim's subject). World-free."""
    return not c.chain and c.predicate in DONE_TO_HOLDER


def deed_steps(p: Person, axis_w: dict, c, sworn_bond: float = 0.0, *,
               patient: Optional[str] = None, kin_bond: float = 0.0, impeach_gain: float = 0.0, cosines: Optional[dict] = None) -> float:
    """WHAT ONE OF `attributed_deeds`' CLAIMS IS WORTH TO `p` IN STANCE STEPS (B10.09, `Fixtures regard_unit` `stance`): `deed_term`'s
    sibling, the deed's alignment as a cosine -- `pursuit_cosine_axes` of the holder's projected pursuits `axis_w` against the deed
    kind's row on the axes (`align_kind`), in `[-1, +1]` -- so an unpaired deed is at most one valence step, the unit of a stance
    row. A paired deed (`PAIRED_KINDS`) is that cosine times `_bond` on the claim's patient (in `[0, 2]`, so at most two steps),
    read off the cosine's sign as `deed_term` reads `lean`'s. `0.0` where either vector is zero (`pursuit_cosine_axes` answers
    `None`: no direction to compare), and for a claim that is no deed. `sworn_bond` and a claim's `touched` are `deed_term`'s. Person-side (AX-2).
    `patient` (B21d.05, `grievance_against`'s holdings rule): the one a paired deed is read as done to, in place of `c.subject`; `None`, every
    other reader's, is `c.subject` exactly. A deed done to its holder (`done_to_holder`, v12 B25.23) is `cos · _bond(p, p.id, cos)`, as `deed_term` reads it.
    `cosines`: what the caller's one `axis_w` has already made of each kind, filled here, where he weighs several deeds by it."""
    if not is_deed(c):
        return 0.0
    cosines = {} if cosines is None else cosines
    if c.predicate not in cosines:
        cosines[c.predicate] = pursuit_cosine_axes(axis_w, {ax: _verbs.align_kind(c.predicate, ax) for ax in _AXES})
    cos = cosines[c.predicate]
    if c.touched is not None and c.touched != c.subject and patient is None:
        return _touched_worth(p, c, cos or 0.0, sworn_bond, kin_bond)
    if not cos:
        return 0.0
    if c.predicate in PAIRED_KINDS:
        return cos * _bond(p, c.subject if patient is None else patient, cos, sworn_bond, kin_bond)
    if c.predicate == IMPEACHMENT_FAILED:        # B27.29: as `deed_term`'s scaling
        cos *= impeach_gain
    if done_to_holder(c):
        return cos * _bond(p, p.id, cos)
    return cos


def paired_hand(c, filed, sightings: Optional[tuple] = None) -> tuple:
    """`(said, doer)` OF A PAIRED DEED'S CLAIM THAT IS NOT ITS DOER'S: about the one it was done to, or the seat or paper it changed. `said` is True where the doer's own claim of the same deed
    stands beside it (`Claim.touched`; `rosters.yaml: deed_touches`), which is the one that counts; otherwise `doer` is whoever the sighting or the word sent names (`deed_doer`), `None` where the hand is unknown."""
    day = (c.predicate, c.when, c.lap, c.chain)
    if (*day, c.subject) in filed.hands:
        return True, None
    doer = deed_doer(c, filed.seen if sightings is None else sightings)
    return (doer is not None or c.touched is None) and (*day, doer) in filed.hands, doer      # a seat or a paper with no hand of its own belongs to the day's deed of its kind


def suffered_deeds(ledger, patient: str):
    """THE DEEDS `ledger` RECORDS AS DONE TO `patient` BY SOMEBODY ELSE, in ledger order (v9 SC-02 `22a`,
    step 20's called bluff): the `PAIRED_KINDS` claims whose subject is `patient` and whose
    `seen.who` pairing names a doer (`deed_doer`, which never names the subject himself). Only a paired
    kind has a patient on its claim; an unpaired kind's subject is its doer (H-192), so it is never a
    deed suffered. A told copy names a doer only where its telling carried the hand (B11.22, `Fixtures.told_pairing` `on`):
    what a holder was only told of, with no hand, does not count. Person-side (AX-2)."""
    seen = functools.cache(lambda: _seen_index(ledger))
    for c in ledger:
        if (c.subject == patient and is_deed(c) and c.predicate in PAIRED_KINDS
                and deed_doer(c, seen()) is not None):
            yield c


def attackers_of(ledger, patient: str, kinds: frozenset, window: int = 1, strata=None) -> frozenset:
    """WHO THE HOLDER SAW DO A DEED OF ONE OF `kinds` TO `patient` IN THE NEWEST `window` SEASONS HIS LEDGER
    HOLDS (v11 CR-87, the DEFENCE context of `rosters.yaml: violence_contexts`): the doers `deed_doer` pairs to
    `suffered_deeds`' claims, kept when the claim is among `recent_claims(ledger, window)` (anchored on his newest
    claim, so `window == 1` is "this season" as he knows it) and its kind is in `kinds` (the caller's: the kinds an
    opponent-rule row emits). Person-side (AX-2); what he was only told of is not what he SAW: a told deed (`chain`) is skipped here, whatever hand its telling carried (B11.22).

    `strata`, where given, keeps a doer only if the holder saw him act at one of them ON THIS DEED'S SUBJECT in that deed's lap. A kind several rows emit
    (`capability.raised`: `fight` and `train`) pairs on any of its emitters' strata, so a benefit and a blow carry the same kind;
    the caller that asks for ATTACKERS passes the strata of its violent rows. B05.09 made `train` reach people who held no rank,
    and `p_npc_004`'s training of `p_npc_038` read as an attack."""
    if not kinds:
        return frozenset()
    recent = {id(c) for c in recent_claims(ledger, window)}
    seen, out = None, set()
    for c in suffered_deeds(ledger, patient):
        if id(c) in recent and c.predicate in kinds and not c.chain:
            seen = _seen_index(ledger) if seen is None else seen      # built only when a claim qualifies
            d = deed_doer(c, seen)
            if d is not None and (strata is None or any(getattr(x.value, "who", None) == d and getattr(x.value, "stratum", None) in strata
                                                         for x in seen[0].get((c.subject, c.when, c.lap), ()))):
                out.add(d)
    return frozenset(out)


# v9 IN-58: THE DEED KINDS JUDGED ONLY THROUGH THE `seen.who` PAIRING -- every DEED kind no single
# row emits (`KIND_VERB` names no verb for it), read off the table, no kind listed. Such a kind's
# claim subject may be the doer OR the patient (`both`), and no verb says which, so its valence
# (an authored `deed:<kind>` cell, `align_kind`) enters for the doer a `seen` claim names.
# B42.11: LESS THE KINDS WHOSE CLAIM IS ITS DOER'S (`rosters.yaml: kinds_whose_subject_is_the_doer`): a yield is emitted by two rows and earned by the
# yielder alone, so its claim's subject IS its doer and is judged for its own subject, as an unpaired deed is.
# B27.03 (`rosters.yaml: counterparty_kinds`): PLUS THE KINDS A SENTENCE'S EVENT EMITS, whose claim subject is the one the deed was done to (`epistemic._public_edge_ends` names the convicted); one row emits each, so the
# test above does not count them.
IMPEACHMENT_FAILED = "impeachment.failed"      # B27.29: the answering speech's Failure kind (`loop/resolve.py::IMPEACHMENT_FAILED`, `verb_table.yaml: speak`); scored by `deed_term` and `deed_steps` at `Fixtures impeachment_gain`
PAIRED_KINDS = frozenset(k for k in _verbs.DEED_KINDS if k not in _verbs.KIND_VERB and k not in DOER_SUBJECT_KINDS) | COUNTERPARTY_KINDS
# The strata of the rows that emit each paired kind: a `seen` claim pairs with a deed of that kind
# only if what the witness saw was an act of one of them (`Seen.stratum`). Every channel showing
# `who` shows `stratum` (`rosters.yaml: observation_terms.supplied_by`), so the test never drops a
# pairing that `who` alone would have made; it refuses a third party's DIFFERENT act on the patient in
# the same lap being read as the deed's doer.
_HOLY = frozenset(roster_list("goal_deeds", "holy"))
DEED_TOUCHES = roster_map("deed_touches", "rows")          # v19 OWN DEED: `{kind: {doer, touched, weigh, patient}}`; WITNESS stamps `Claim.touched` off it (`epistemic.deed_touch`)
DETERMINED_KIND = "matter.determined"      # the Event a bench's determination emits (`verb_table.yaml: determine`)
DONE_FOR_SELF = frozenset(k for k, row in DEED_TOUCHES.items() if row["touched"] == "actor")          # ED-FA-0144: a claim made on a seat; `epistemic.deed_touch` stamps none of them
USE_HELPS = frozenset((*GOAL_DEEDS["rule"]["serves"], *roster_list("goal_deeds", "helps"))) - DONE_FOR_SELF          # ED-FA-0144 (`last_use`)
USE_HARMS = frozenset((*GOAL_DEEDS["rule"]["hurts"], *HARM_GRADES, *COUNTERPARTY_KINDS, "war.declared"))
if unsaid := set(HARM_GRADES) - PAIRED_KINDS - set(DEED_TOUCHES):
    raise ValueError(f"rosters.yaml: harm_grades names kinds whose claims say nobody was harmed: {sorted(unsaid)}; each needs a `deed_touches` row (ED-IN-0606)")
WAR_ON_PLACES = TAKEN_KINDS | frozenset(BESIEGED_KINDS) | {TOWN_TAKEN}
CONTEST_MARK = float(roster_map("contest_marks", "mark")["steps"])   # what one lost contest costs the winner in the loser's eyes, on a deed's unit
BESTED = "bested"                       # the predicate of the loser's claim that names who beat him (`rosters.yaml: contest_marks`)
WAR_DECLARED_KIND = "war.declared"      # `declare`'s kind, read off `war_claims`
# B10.20: THE UNPAIRED DEED KINDS WHOSE VERB ROW TAKES A PERSON AS ITS SUBJECT -- the kinds the single row emitting them
# (`KIND_VERB`) declares `referent_class: Person`, read off the table, no verb listed. The one acted on is the row's subject, and the claim
# (subject = its doer, H-192) names no one else, so `deed_counterparty` (the conclusion readers') reads him off the holder's `seen` claims.
_PERSON_CLASS = "Person"      # [canonical: engine/season/rosters.yaml §referent_classes]
PERSON_SUBJECT_KINDS = frozenset(k for k in _verbs.DEED_KINDS
                                 if k in _verbs.KIND_VERB and _verbs.VERB_TABLE[_verbs.KIND_VERB[k]].referent_class == _PERSON_CLASS)
# v16 S-R04.c7.05 (H-497): EVERY DEED KIND, not only the paired and Person-subject ones, so `deed_counterparty` can read the thing an unpaired deed of
# another class (a forging, a cover assumed, a site damaged) was done to off the same sightings. A wider key set only: no existing lookup changes.
_KIND_STRATA = {k: frozenset(r.stratum for r in _verbs.VERB_TABLE.values() if k in r.emits)
                for k in _verbs.DEED_KINDS | PAIRED_KINDS | PERSON_SUBJECT_KINDS}


def _seen_index(ledger) -> tuple:
    """A holder's own, untold claims, indexed four times: `(subject, when, lap) -> [seen]` and
    `(when, lap) -> {(who, stratum)}` -- who the holder saw acting, and at what, in each lap -- and
    `(subject, when, lap) -> {value}` for a `struck_by` claim (B14.16, B42.13: who struck `subject`, the actor, when he fell or was wounded), and
    `(who, when, lap) -> {(subject, stratum)}` -- what the holder saw each actor act on, the inverse of the first (B10.20: `deed_counterparty`);
    and a FIFTH, the TOLD sightings, `(subject, when, lap, chain) -> [seen]` (B11.22): the sighting a telling carried beside a deed, deposited with the
    deed's own `when`, `lap` and chain, so a told deed is paired with the sighting of its own telling and never with the holder's own."""
    return _filed(ledger).seen


class _kept_up(functools.cached_property):
    """A part of a filing, worked out the first time it is asked for, and brought up to the claims that have landed since (`_Filed.catch_up`) when it is asked for again."""

    def __get__(self, filed, owner=None):
        if filed is not None and filed.late:
            filed.catch_up()
            if self.attrname in filed.__dict__:
                return filed.__dict__[self.attrname]
        return super().__get__(filed, owner)


class _part(_kept_up):
    """ONE PART OF A FILING, worked out the first time it is asked for. `of(c)` says which claims it is made of, and it is handed those alone, in ledger order, so a claim `of` passes over cannot move it;
    which lets a filing grow (`_Filed.catch_up`): where nothing new is `of` it, it is the part it was. A part that says whose deed a claim is turns on others too (`_Filed._repaired_by`), and
    gives `add(filed, claims, part)`, by which it is made and by which what lands is added where no old answer changes."""

    def __init__(self, of: Callable, add: Optional[Callable] = None):
        self.of, self.add = of, add

    def __call__(self, work_out: Callable) -> "_part":
        super().__init__(lambda filed: work_out(filed, filed.picked(self)))
        self.__doc__ = work_out.__doc__
        return self


_HOLDING = lambda c: c.predicate in HOLD_OPEN_KINDS or c.predicate in HOLD_CLOSE_KINDS or c.predicate == PERSON_DIED      # that somebody came to hold a thing or ceased to, or died

_DEED, _CONTENT = lambda c: is_deed(c), lambda c: content_kind(c) is not None      # both tests are written further down


def _is_truth(c) -> bool:
    """A claim that a thing is so or is not, and no bond and no wish (`believes`)."""
    return isinstance(c.value, bool) and not c.predicate.startswith((BOND_STEM, f"{_verbs.WISH_STEM}:"))


def _add_deeds(filed: "_Filed", claims, deeds: dict) -> None:
    """Files each of `claims`, deeds of `filed`, under whoever did it, by `attributed_deeds`' rule."""
    sightings = filed.sightings_by(claims)
    for c in claims:
        # A REFUSED ORDER IS THE REFUSER'S DEED (the claim's subject is the paper): filed for the one addressee of a paper whose content the holder has; a paper to several names nobody.
        if (who := order_refuser(c, filed)) is not None:
            deeds.setdefault(who, []).append(c)
            continue
        # v19 OWN DEED: A CLAIM THAT RECORDS WHOM THE DEED TOUCHED (`Claim.touched`) SAYS WHOSE IT IS ITSELF: done TO its subject, it is nobody's deed of his; done by
        # its subject, it is filed for him -- his own to the one it was done to too (a friendship refused him), which the rule below would drop.
        if _is_paired(c):
            said, doer = paired_hand(c, filed, sightings)
            if not said:
                deeds.setdefault(doer, []).append(c)
            continue
        if c.touched is not None:
            mine = c.doer is None or c.doer == c.subject or c.touched == c.holder
            if c.touched != c.subject and mine:
                deeds.setdefault(c.subject, []).append(c)
            continue
        # v19 (H-192 narrowed): the holder's OWN act on a person he knows is not that person's deed -- his failed survey of a man is no wrong the man did him. Nobody is filed for it (nobody judges himself
        # by this); a thing's own row stays, since what a man thinks of a paper or a creed is read off his own acts on it. A claim with no doer (what a third party saw) is as H-192 has it.
        if c.doer is not None and c.doer != c.subject and c.subject in filed.persons:
            continue
        deeds.setdefault(c.subject, []).append(c)


def _add_hands(filed: "_Filed", claims, hands: list) -> None:
    sightings = filed.sightings_by(claims)
    for c in claims:
        said, doer = paired_hand(c, filed, sightings) if _is_paired(c) else (False, c.subject if c.touched is not None else order_refuser(c, filed) or c.subject)
        if not said:
            hands.append((c, doer))


def _add_alive(claims, alive: dict) -> None:
    for c in claims:
        who = getattr(c.value, KNOWN_PERSON_CLAIM.get("seen_term"), None) if c.predicate == SEEN_PREDICATE else c.subject if c.value else None
        if who and c.seen_at > alive.get(who, (-1 << 60, 0)):
            alive[who] = c.seen_at


def _is_paired(c) -> bool:
    """A paired deed's claim that is not its doer's own (`paired_hand`)."""
    return c.predicate in PAIRED_KINDS and c.touched in (None, c.subject) and is_deed(c)


def _names_hand(c) -> bool:
    """A paired deed's claim that is its doer's own: it names whom they touched."""
    return c.predicate in PAIRED_KINDS and c.touched not in (None, c.subject)


def _hands_named(claims) -> set:
    return {(c.predicate, c.when, c.lap, c.chain, x) for c in claims for x in (c.subject, c.touched, None)}


_KEPT = {kind.partition(".")[2]: kind for kind in KEPT_KINDS}      # a town's keeping as its claim says it: the town, `kept_well`, its lord
ORDER_ANSWERS = frozenset({"compliance.given", "compliance.withheld"})      # ED-IN-0647: what became of an order, by a claim about its paper


class _Filed:
    """ONE LEDGER'S CLAIMS, each part filed the first time something asks for it. Every list is in ledger order, and nobody but the filing writes into one, to add what has landed."""

    def __init__(self, claims, only_news: bool = False):
        self.claims = list(claims)
        self.only_news = only_news         # every one of them is news (`is_news`): a pile sorted for one hearer, which nothing is added to
        self.late: list = []               # the claims landed since the parts below were last asked for, and the parts as they stood before those (`grow`, `catch_up`)
        self._waiting: dict = {}
        self._picked: dict = {}            # the claims the parts asked for are made of, by the test that picks them, so parts of the same claims share one list
        self.asks = self.subjects_asked = 0
        self.copied = None                 # the id of the copy of the ledger this also answers for (`filed_alike`)
        self.doubted = None                # `_doubts_act`'s last answer
        self.projected = None              # `projected_axes`' last
        self._answers()

    def _answers(self, landed: Optional[list] = None) -> None:
        """The answers kept beside the parts, each with what it rests on: all begun afresh, or, where `landed` has come, those it may move."""
        seats = landed is None or any(map(_HOLDING, landed))
        if seats:
            self.holders: dict = {}            # `holders_named`'s, by the thing held
            self.seat_holders = None           # the `SeatHolders` `house_named` shares
            self.stations: dict = {}           # `named_station`'s, by the person asked
            self.about: dict = {}              # `_about`'s, by the goal and the moment asked of, where the goal is about a seat, a person or a place
            self.officers: dict = {}           # `_houses_of`'s officers, by the moment asked of: `{person: the factions whose seat they sat in}`
        if seats or any(c.predicate in _COMMIT_OPEN_KINDS or _names_a_house(c) for c in landed):
            self.houses: dict = {}             # `house_named`'s, by the person asked
        self.about_doers: dict = {}        # `_about`'s, where the goal is about whoever did a kind of deed
        self.recent: dict = {}             # `recent_claims`', by the window
        self.names = None                  # `ledger_names`'
        self.stood, self.judged = None, {}      # `_judgements`', and the state beside this ledger they were given in

    def picked(self, part: _part) -> list:
        if part.of not in self._picked:
            self._picked[part.of] = [c for c in self.claims if part.of(c)]
        return self._picked[part.of]

    def grow(self, landed: list) -> None:
        """`landed` has come after the claims filed here. The answers it may move are let go at once (`_answers`); the parts are put by until one is asked for (`catch_up`), since most of what lands on a person is
        filed for nobody before the next has landed."""
        if not landed:
            return
        self.claims += landed
        self.late += landed
        for name in self._PARTS & self.__dict__.keys():
            self._waiting[name] = self.__dict__.pop(name)
        self._answers(landed)

    def catch_up(self) -> None:
        """Every part put by is brought up to the claims landed since. Each they move (`_part`) is let go, to be worked out again when asked for; those most of what lands belongs to have it added; the rest stand."""
        landed, self.late = self.late, []
        self.__dict__.update(self._waiting)
        self._waiting = {}
        del self.claims[-len(landed):]             # as they stood when the parts were filed, which `_repaired_by` and `_doers_of` ask about
        whose = not self._WHOSE.isdisjoint(self.__dict__)
        repaired = whose and self._repaired_by(landed)
        turning = self._paired_on(landed) if whose and not repaired else []
        doers = self._doers_of(turning)
        self.claims += landed
        come = {of: [c for c in landed if of(c)] for of in self._picked}
        for of, more in come.items():
            self._picked[of] += more
        held = [part for part in _GROWN if part.attrname in self.__dict__]
        for part in held:
            if repaired and part.attrname in self._WHOSE or part.add is None and come[part.of]:
                del self.__dict__[part.attrname]
        for name, add in self._ADDED.items():
            if name in self.__dict__:
                self.__dict__[name] = add(self.__dict__[name], landed) or self.__dict__[name]
        for part in sorted(held, key=lambda part: part.attrname in self._WHOSE):
            if part.add is not None and come[part.of] and not (repaired and part.attrname in self._WHOSE):
                part.add(self, come[part.of], self.__dict__[part.attrname])      # once what it reads has grown
        if turned := [(c, was, now) for c, was, now in zip(turning, doers, self._doers_of(turning)) if was != now]:
            self._turn(turned)

    def _repaired_by(self, landed: list) -> bool:
        """Whether `landed` may change whose deed a claim ALREADY filed is, beyond the paired deeds of its own moment (`_paired_on`): what the paper of a refused order says, or a claim that makes
        somebody known whom a deed was filed by not knowing."""
        return (any(content_kind(c) is not None and any(r.subject == c.subject for r in self.refusals) for c in landed)
                or "persons" in self.__dict__ and not self.persons.issuperset(known_persons(landed, None)))

    def _paired_on(self, landed: list) -> list:
        """The paired deeds filed here of each moment `landed` brings a sighting, a hand or a doer's own claim of: those whose doer it may change (`paired_hand` looks at no other moment)."""
        moments = {(c.when, c.lap) for c in landed if c.predicate in (SEEN_PREDICATE, HAND_PREDICATE) or _names_hand(c)} & self.paired_days
        return [c for c in self._picked[_is_paired] if (c.when, c.lap) in moments] if moments else []

    def _doers_of(self, paired: list) -> list:
        sightings = self.sightings_by(paired) if paired else ()
        return [paired_hand(c, self, sightings) for c in paired]

    def _turn(self, turned: list) -> None:
        """Each `(deed, what `paired_hand` said of it, what it says now)` filed as it now is, in its place in the ledger."""
        place = {id(c): i for i, c in enumerate(self.claims)}
        if "deeds" in self.__dict__:
            for c, (said, was), (says, now) in turned:
                if not said:
                    left = [x for x in self.deeds.pop(was) if x is not c]
                    if left:
                        self.deeds[was] = left
                if not says:
                    self.deeds[now] = sorted([*self.deeds.get(now, ()), c], key=lambda x: place[id(x)])
        if "deed_hands" in self.__dict__:
            moved = {id(c) for c, _, _ in turned}
            self.deed_hands = sorted([*(row for row in self.deed_hands if id(row[0]) not in moved), *((c, now) for c, _, (says, now) in turned if not says)], key=lambda row: place[id(row[0])])

    _WHOSE = frozenset({"deeds", "deed_hands"})      # the parts that say whose deed a claim is
    _ADDED = {"news": lambda news, landed: news.grow(list(filter(is_news, landed))), "truths": lambda truths, landed: truths.grow(list(filter(_is_truth, landed))),
              "seen": lambda seen, landed: _index_sightings(landed, seen), "cells": lambda cells, landed: _by(_CELL, landed, cells),
              "subjects": lambda subjects, landed: _by(_SUBJECT, landed, subjects), "persons": lambda persons, landed: persons.update(known_persons(landed, None)),
              "by_id": lambda by_id, landed: by_id.update((c.id, c) for c in landed), "newest": lambda newest, landed: max(newest, *(c.when for c in landed)),
              "sighted": lambda sighted, landed: _newest_sighting(landed, sighted)}

    def about_subject(self, subject) -> list:
        """The claims about `subject`. Scanned for the first few asks, which costs less than filing them all."""
        self.subjects_asked += 1
        if self.subjects_asked <= 4 and "subjects" not in self.__dict__:     # [JUSTIFIED: about how many scans one filing by subject costs; both routes answer alike]
            return [c for c in self.claims if c.subject == subject]
        return self.subjects.get(subject, [])

    @_kept_up
    def news(self) -> "_Filed":
        """Those of the claims that may be passed on as news (`is_news`), filed."""
        return _Filed(filter(is_news, self.claims))

    @_kept_up
    def truths(self) -> "_Filed":
        """Those of the claims that say a thing is so or is not, and are no bond and no wish, filed: what `believes` reads."""
        return _Filed(filter(_is_truth, self.claims))

    @_kept_up
    def newest(self) -> int:
        """The season of the newest claim, 0 for none."""
        return max((c.when for c in self.claims), default=0)

    @_kept_up
    def sighted(self) -> dict:
        """`{who: the newest sighting of them}`, a later deposit winning a tie."""
        return _newest_sighting(self.claims, {})

    @_part(lambda c: bool(c.chain) and is_cell(c))
    def told_cells(self, claims) -> dict:
        """`{teller: the cells they told}`."""
        return _by(operator.attrgetter("teller"), claims)

    @_part(_CONTENT)
    def contents(self, claims) -> list:
        """The claims that say what a paper says."""
        return claims

    @_part(lambda c: c.predicate in _COMMIT_OPEN_KINDS)
    def joined(self, claims) -> dict:
        """`{who: the rostered factions named beside them by a claim, of the same kind and moment, that somebody came to commit}`."""
        at = _by(operator.attrgetter("when", "lap", "predicate"), claims)
        out: dict = {}
        for c in claims:
            out.setdefault(c.subject, set()).update(d.subject for d in at[c.when, c.lap, c.predicate] if d.subject != c.subject and is_faction_proposition(d.subject))
        return out

    @_part(lambda c: _names_a_house(c))
    def moves(self, claims) -> dict:
        """`{who: the claims that they joined a house, or left one, that name it}`."""
        return _by(operator.attrgetter("subject"), claims)

    @_part(_names_hand, add=lambda filed, claims, hands: hands.update(_hands_named(claims)))
    def hands(self, claims) -> set:
        """`{(kind, when, lap, chain, x)}` for each deed of a `PAIRED_KINDS` kind whose own claim names its doer and whom it touched, `x` either of them, or `None` (`paired_hand`)."""
        return _hands_named(claims)

    @_part(lambda c: is_deed(c) and (c.touched != c.subject or c.predicate in PAIRED_KINDS), add=_add_hands)
    def deed_hands(self, claims) -> list:
        """`[(deed claim, whose deed it is, or None where nothing names them)]` (`_deed_hands`, whose rule this is)."""
        out: list = []
        _add_hands(self, claims, out)
        return out

    @_kept_up
    def persons(self) -> set:
        """Everyone these claims make known (`known_persons`)."""
        return set(known_persons(self.claims, None))

    @_part(lambda c: c.firsthand and c.predicate in (SEEN_PREDICATE, KNOWN_PERSON_CLAIM.get("predicate")), add=lambda filed, claims, alive: _add_alive(claims, alive))
    def alive(self, claims) -> dict:
        """`{person: the (season, day) the holder last saw them alive}` (LIES): doing something in front of them, or there when they looked."""
        out: dict = {}
        _add_alive(claims, out)
        return out

    @_part(lambda c: c.predicate in WORD_FAULTS)
    def faults(self, claims) -> dict:
        """`{person: the claims of each thing that makes their word worth less}` (`faults_known`)."""
        return _by(operator.attrgetter("subject"), claims)

    @_part(lambda c: c.predicate in COUNTERPARTY_KINDS and is_deed(c))
    def sentences(self, claims) -> dict:
        """`{subject: the deed claims of a `COUNTERPARTY_KINDS` kind about them}`: what `sentenced_deeds` weighs."""
        out: dict = {}
        for c in claims:
            out.setdefault(c.subject, []).append(c)
        return out

    @_part(lambda c: c.predicate.startswith(f"{PROMISED_POST}:"))
    def promised(self, claims) -> list:
        """The posts promised, by the holder or to them (`posts_promised`)."""
        return claims

    @_part(lambda c: c.predicate == CLEARS_KEY)
    def cleared(self, claims) -> dict:
        """`{person: {the judged deed: (when, lap)}}`: each deed laid to them that the one who judged it has said was not so, when last heard (ED-FA-0144)."""
        out: dict = {}
        for c in claims:
            out.setdefault(c.subject, {})[c.value] = (c.when, c.lap)
        return out

    @_part(lambda c: c.predicate == CONDEMNS_KEY)
    def judged_deeds(self, claims) -> dict:
        """`{person: the claims of which deed of theirs was declared wrong}` (`judged_wrongs`)."""
        out: dict = {}
        for c in claims:
            out.setdefault(c.subject, []).append(c)
        return out

    @_part(lambda c: c.predicate == HELD_BY_PREDICATE and isinstance(c.value, str))
    def given_seats(self, claims) -> dict:
        """`{person: the (when, lap, chain) of each claim that they were given a seat}`."""
        out: dict = {}
        for c in claims:
            out.setdefault(c.value, set()).add((c.when, c.lap, c.chain))
        return out

    @_part(lambda c: c.predicate == RELEASE_KIND)
    def releases(self, claims) -> dict:
        """`{(when, lap, chain): the subjects of the release claims of that day and telling}`: who let go, and what was let go."""
        out: dict = {}
        for c in claims:
            out.setdefault((c.when, c.lap, c.chain), set()).add(c.subject)
        return out

    @_part(_DEED)
    def days(self, claims) -> dict:
        """`{(kind, when, lap, chain): the subjects of the deed claims of that kind, day and telling}`: with the doer among them, whom the deed touched."""
        out: dict = {}
        for c in claims:
            out.setdefault((c.predicate, c.when, c.lap, c.chain), set()).add(c.subject)
        return out

    @_part(lambda c: c.predicate == MARCH_ARRIVED and c.value is True)
    def arrivals(self, claims) -> set:
        """`(marcher, season)` of each claim that they came to a place under arms."""
        return {(c.subject, c.when) for c in claims}

    @_part(_DEED)
    def deeds_of(self, claims) -> dict:
        """`{subject: the deed kinds claimed about it, in ledger order}`."""
        out: dict = {}
        for c in claims:
            out.setdefault(c.subject, []).append(c.predicate)
        return out

    @_part(lambda c: c.predicate == DUEL_FOUGHT and c.value is True)
    def duels(self, claims) -> set:
        """`(person, season, lap, telling)` of each claim that they fought a duel they accepted: the wound or death of that moment, and no other of that season."""
        return {(c.subject, c.when, c.lap, c.chain) for c in claims}

    @_part(lambda c: c.predicate in MARCH_FIELDS and c.value is True)
    def fields(self, claims) -> set:
        """`(marcher, season)` of each claim of the field a march came to."""
        return {(c.subject, c.when) for c in claims}

    @_part(lambda c: str(c.predicate).startswith(f"{_requires.STOCK_PREDICATE}:"))
    def stores(self, claims) -> dict:
        """`{rung: {stock kind: [((season, day, own look, position), value, teller), ...]}}`: these claims on each `(rung, "stores:<kind>")`, the one of the latest time first, whatever its value, and
        of one time his own look before a word (LIES)."""
        said: dict = {}
        for i, c in enumerate(claims):
            stem, sep, kind = str(c.predicate).partition(":")
            if sep and kind and stem == _requires.STOCK_PREDICATE:
                said.setdefault(c.subject, {}).setdefault(kind, []).append(((*c.seen_at, not c.chain, i), c.value, c.teller))
        for kinds in said.values():
            for kept in kinds.values():
                kept.sort(key=lambda row: row[0], reverse=True)
        return said

    @_part(lambda c: c.doer == c.holder and content_kind(c) is not None)
    def offers_made(self, claims) -> frozenset:
        """`(form, terms, addressee)` of every paper these claims say their holder drew up themselves (a content claim of their own doing)."""
        return frozenset((said.get(FORM_KEY), said.get("terms"), a) for c in claims
                         for said in (content_said(c),) if said is not None for a in addressees_of(said))

    @_part(lambda c: not c.chain and c.predicate in (BOND_STEM + "kin", DUTY_TAKEN))
    def kin_and_sworn(self, claims) -> tuple:
        """`(kin named, those known to have sworn)`, the holder's own untold claims."""
        return ({c.subject for c in claims if c.predicate == BOND_STEM + "kin" and c.value is True}, {c.subject for c in claims if c.predicate == DUTY_TAKEN})

    @_part(_CONTENT)
    def papers(self, claims) -> dict:
        """`{record: [its content claims]}`."""
        out: dict = {}
        for c in claims:
            out.setdefault(c.subject, []).append(c)
        return out

    @_kept_up
    def seen(self) -> tuple:
        return _index_sightings(self.claims)

    @_kept_up
    def by_id(self) -> dict:
        return {c.id: c for c in self.claims}

    def sightings_by(self, deeds) -> tuple:
        """The sightings that may pair one of `deeds` (`deed_doer`): all of them where they are filed, else those of the days a paired one was done on, which is all it looks among."""
        if "seen" in self.__dict__:
            return self.seen
        days = {(c.when, c.lap) for c in deeds if _is_paired(c)}
        return _index_sightings([s for s in self.sightings if (s.when, s.lap) in days] if days else ())

    @_part(lambda c: c.predicate in (SEEN_PREDICATE, HAND_PREDICATE))
    def sightings(self, claims) -> list:
        """The claims that say who was seen where, or by whose hand."""
        return claims

    @_part(lambda c: proof_kind(c) is not None and (c.touched is None or c.touched != c.subject))
    def proofs(self, claims) -> list:
        """The claims a speech may cite as proof: what was done TO its subject is no testimony against them."""
        return claims

    @_part(_is_paired, add=lambda filed, claims, days: days.update(map(_MOMENT, claims)))
    def paired_days(self, claims) -> set:
        """`(when, lap)` of each deed that says who did it only by a sighting."""
        return {(c.when, c.lap) for c in claims}

    @_part(lambda c: c.predicate in _KEPT or c.predicate in ORDER_ANSWERS)
    def duty_news(self, claims) -> list:
        """ED-IN-0647: the claims that say how somebody did their duty: how their town was kept, and what became of an order."""
        return claims

    @_part(lambda c: c.predicate == COMPLIANCE_WITHHELD)
    def refusals(self, claims) -> list:
        """The claims that an order was refused."""
        return claims

    @_part(_DEED, add=_add_deeds)
    def deeds(self, claims) -> dict:
        """`{doer: the deed claims that record an act of his}`, by `attributed_deeds`' rule; a paired deed whose hand nothing names is under `None`."""
        out: dict = {}
        _add_deeds(self, claims, out)
        return out

    @_part(lambda c: c.predicate == BESTED and c.touched == c.holder)
    def bested(self, claims) -> dict:
        """`{winner: the holder's own claims that that winner got the better of him}` (`rosters.yaml: contest_marks`)."""
        out: dict = {}
        for c in claims:
            out.setdefault(c.subject, []).append(c)
        return out

    @_part(lambda c: c.predicate == TOWN_TAKEN)
    def taken(self, claims) -> dict:
        """`{who took it: the holder's own claims that a town of theirs was taken}` (`TOWN_TAKEN`)."""
        out: dict = {}
        for c in claims:
            out.setdefault(c.value, []).append(c)
        return out

    @_part(lambda c: c.predicate == WAR_DECLARED_KIND and c.touched is None)
    def war_props(self, claims) -> dict:
        """`{(when, lap, chain): the Propositions of the wars declared then}`: a declaration's claim about the war itself, beside the one about its declarer."""
        out: dict = {}
        for c in claims:
            out.setdefault((c.when, c.lap, c.chain), set()).add(c.subject)
        return out

    @_part(lambda c: c.predicate == WAR_DECLARED_KIND and c.touched is not None and c.touched != c.subject)
    def war_claims(self, claims) -> list:
        """The claims that say who declared war on whom (`war.declared`, `touched` the house declared on)."""
        return claims

    @_part(lambda c: c.predicate == SEEN_PREDICATE and not c.chain and any(m in HERITAGES for m in (getattr(c.value, "marks", None) or ())))
    def heritages(self, claims) -> dict:
        """`{who: ((when, lap), the heritage his newest own untold sighting of them shows)}` (`heritage_regard`'s rule: a later deposit wins a tie)."""
        out: dict = {}
        for c in claims:
            who, key = getattr(c.value, "who", None), (c.when, c.lap)
            named = next(m for m in c.value.marks if m in HERITAGES)
            if who not in out or key >= out[who][0]:
                out[who] = key, named
        return out

    @_part(lambda c: c.predicate == SEEN_PREDICATE and not c.chain and getattr(c.value, "who", None) is not None and c.value.marks)
    def met(self, claims) -> dict:
        """`{who: the newest of the holder's own sightings of them that shows what they look like}`, a later deposit winning a tie."""
        return _newest_sighting(claims, {})

    @_part(_HOLDING)
    def seated(self, claims) -> dict:
        """`{what is held: [((when, lap), those who came to hold it then)]}`, oldest first: the persons named beside it by an opening of that moment, but not whoever gave it them."""
        with_it: dict = {}
        for c in claims:
            if c.predicate in HOLD_OPEN_KINDS and c.touched in (None, c.subject):
                with_it.setdefault((c.predicate, c.when, c.lap), []).append(c.subject)
        out: dict = {}
        for (kind, when, lap), subjects in with_it.items():
            for x in (x for x in subjects if kind in opening_kinds(x)):
                out.setdefault(x, []).append(((when, lap), tuple(y for y in subjects if y != x)))
        return {x: sorted(rows) for x, rows in out.items()}

    @_part(_HOLDING)
    def emptied(self, claims) -> dict:
        """`{what is held: when it was left}`."""
        return self._ends(claims, HOLD_CLOSE_KINDS | {PERSON_DIED})

    @_part(_HOLDING)
    def died(self, claims) -> dict:
        """`{who: when they died}`."""
        return self._ends(claims, {PERSON_DIED})

    @staticmethod
    def _ends(claims, kinds) -> dict:
        out: dict = {}
        for c in claims:
            if c.predicate in kinds:
                out.setdefault(c.subject, []).append((c.when, c.lap))
        return out

    @_part(_HOLDING)
    def holding(self, claims) -> list:
        """The claims that say somebody came to hold a thing or ceased to, or died."""
        return claims

    @_kept_up
    def cells(self) -> dict:
        """`{(subject, predicate): its claims}`."""
        return _by(_CELL, self.claims)

    @_kept_up
    def subjects(self) -> dict:
        """`{subject: the claims about it}`."""
        return _by(_SUBJECT, self.claims)

    def cell(self, subject, predicate) -> list:
        """The claims on `(subject, predicate)`. A ledger asked only a few times between two deposits (WITNESS) is scanned, which costs less than filing it."""
        self.asks += 1
        if (cells := self._waiting.get("cells")) is not None and isinstance(subject, str):        # one cell is brought up by itself
            return [*cells.get((subject, predicate), ()), *(c for c in self.late if c.subject == subject and c.predicate == predicate)]
        if (self.asks <= 4 and "cells" not in self.__dict__) or not isinstance(subject, str):     # [JUSTIFIED: about how many scans one filing by cell costs; both routes answer alike]
            return [c for c in self.claims if c.subject == subject and c.predicate == predicate]
        return self.cells.get((subject, predicate), [])


def _filed(ledger) -> _Filed:
    """`ledger`, FILED: THE ONE POINT WHERE A FILING IS REFRESHED. A kept filing answers only while this same list holds the same claims in the same order, compared
    here at every ask (a claim against itself costs nothing), so one sorted or cut is filed again, and one that only had claims added has them filed after the others. The bound: a held claim is never edited, nor swapped for
    one equal to it."""
    if isinstance(ledger, _Filed):
        return ledger               # one already filed (`_Filed.news`, `_Filed.truths`, a pool)
    _, kept = _SEEN_KEPT.pop(id(ledger), (None, None))
    if kept is None:
        kept = _Filed(ledger[:])
    elif type(ledger) is list and kept.claims != ledger:       # a tuple cannot have changed
        n = len(kept.claims)
        if kept.claims == ledger[:n]:
            _SEEN_KEPT.pop(kept.copied, None)              # a copy taken before these landed is answered by a filing of its own from here
            kept.copied = None
            kept.grow(ledger[n:])
        else:
            kept = _Filed(ledger[:])
    return _keep_filed(ledger, kept)


def _keep_filed(ledger, filing: _Filed) -> _Filed:
    if len(_SEEN_KEPT) >= SEEN_KEPT_MOST:
        _SEEN_KEPT.popitem(last=False)              # the one longest unasked
    _SEEN_KEPT[id(ledger)] = ledger, filing                 # asked last; it holds the ledger, so no other can come to its id
    return filing


def filed_alike(copied: tuple, ledger: list) -> None:
    """`copied` is `ledger` as it stands, handed to somebody who may only read (`interior_of`): the two are answered from one filing."""
    filing = _filed(ledger)
    if len(copied) == len(filing.claims) and all(map(operator.is_, copied, filing.claims)):
        _SEEN_KEPT.pop(filing.copied, None)
        filing.copied = id(copied)
        _keep_filed(copied, filing)


def _judgements(p) -> dict:
    """THE ANSWERS `p`'S OWN JUDGEMENT HAS ALREADY GIVEN, kept while nothing it rests on has moved, for a reading of `p` alone (`regard_parts`). It rests on the ledger (this filing, `_filed`'s comparison)
    and on the rest of the person such a reading may read (`once_as_they_stand`): who they are, of what descent and on what sides, their stance rows, pursuits, convictions, scars, manner, what they remember of the forgotten, and their ties, each tie
    as it stands (`Tenure._v` counts its edits, all but a payload re-stamped in place, `World._grant_remit`: a reading of `granted_acts`, `post` or `seat_rung` may not be kept so); and on what a caller may sweep: how each deed and pursuit leans (`data/verbs.py: ALIGNMENT`, `PURSUIT_PROJECTION`) and the goals of the file. Every one is compared here at every ask, so no writer has to say that it wrote. A reading that comes to read another field of the person adds it here."""
    filed = _filed(p.ledger)
    stands = (_verbs.ALIGNMENT, _verbs.PURSUIT_PROJECTION, _goals.goals(), p.id, p.heritage, tuple(p.sides.items()), tuple(p.stance), tuple(p.pursuits.items()), tuple(p.conviction.items()), tuple(p.scar.items()), tuple(p.manner_offset.items()), tuple(p.remembered.items()),
              tuple(p.tenures), tuple(t._v for t in p.tenures))
    if filed.stood != stands:
        filed.stood, filed.judged = stands, {}
    return filed.judged


def once_as_they_stand(p, asked, work_out: Callable):
    """`work_out()`, once for each `asked` while `p` stands as they did: for a reading of what `_judgements` compares and of nothing else -- not the season it is read in, which a stored person does not carry."""
    kept = _judgements(p)
    if asked not in kept:
        kept[asked] = work_out()
    return kept[asked]


def stores_said(p: "Person", rung, fx, since: Optional[tuple] = None) -> dict:
    """WHAT `p`'S OWN LEDGER LAST SAID `rung` HOLDS, `{stock kind: value}`, of what is no older than `since` `(season, day)`, and from nobody he gives no credit (`distrusts`, LIES). World-free."""
    out: dict = {}
    for kind, rows in _filed(p.ledger).stores.get(rung, {}).items():
        row = next((r for r in rows if r[2] is None or not distrusts(p, r[2], fx)), None)
        if row is not None and (since is None or row[0][:2] >= since):
            out[kind] = row[1]
    return out


def offers_made(p: "Person") -> frozenset:
    """THE OFFERS `p` KNOWS THEY HAVE MADE, as `(form, terms, addressee)`. Their own ledger, filed once: no scan per candidate. World-free."""
    return _filed(p.ledger).offers_made


def turned_down(p: "Person", kinds) -> frozenset:
    """WHO `p` REMEMBERS SAYING NO TO THEIR PRESENT PLOT: those their own claims of their own doing name as touched by a deed of `kinds` (a verb's `Failure` kinds), since the plot they have open began, or since
    their last one ended where none is open. A no to one plot is no answer to another; `Tenure` keeps seasons and no day, so a no of the very season one ended still counts."""
    mine = [t for t in p.tenures if t.kind == "commit" and t.object.startswith(f"{PLOT_PREDICATE}:{p.id}:")]
    since = max([t.since for t in mine if t.live] or [t.until for t in mine] or [0])
    return frozenset(c.touched for c in p.ledger if c.doer == p.id and c.predicate in kinds and c.touched is not None and c.when >= since)


def claims_by_id(ledger) -> dict:
    """`{claim id: the claim}` over `ledger`; read and never written."""
    return _filed(ledger).by_id


_GROWN = [part for part in vars(_Filed).values() if isinstance(part, _part)]
_Filed._PARTS = frozenset(k for k, part in vars(_Filed).items() if isinstance(part, _kept_up))
if unfiled := [k for k, part in vars(_Filed).items() if isinstance(part, functools.cached_property) and not isinstance(part, _part) and k not in _Filed._ADDED]:
    raise ValueError(f"`_Filed` holds {unfiled}, which is neither a `_part` nor in `_ADDED`: a claim that lands would leave it as it was")


#: THE FILINGS LAST MADE, `{id of the ledger: its filing}`: a person weighing hundreds of acts asks for his own each time, and his ledger does not change while he
#: weighs. Each is kept with its ledger, so no other list can come to its id. A cache: nothing in it is state.
_SEEN_KEPT: OrderedDict = OrderedDict()
SEEN_KEPT_MOST = 2048     # [JUSTIFIED: a bound on memory, above the realm's hundred persons, each with the copy they choose by and the lists they pick what to tell from; no result reads it]


def _newest_sighting(claims, newest: dict) -> dict:
    """`newest`, `{who: their newest sighting}`, with `claims`, which come after, added."""
    for c in claims:
        if c.predicate == SEEN_PREDICATE and (who := getattr(c.value, "who", None)) is not None:
            if who not in newest or (c.when, c.lap) >= (newest[who].when, newest[who].lap):
                newest[who] = c
    return newest


_TOLD, _CELL, _SUBJECT, _MOMENT = operator.attrgetter("chain"), operator.attrgetter("subject", "predicate"), operator.attrgetter("subject"), operator.attrgetter("when", "lap")


def _by(key: Callable, claims, out: Optional[dict] = None) -> dict:
    """`{key of a claim: the claims that have it}`, added to `out` where one is given."""
    out = {} if out is None else out
    for c in claims:
        out.setdefault(key(c), []).append(c)
    return out


def _index_sightings(ledger, index: Optional[tuple] = None) -> tuple:
    """`_seen_index`'s build, in one pass, added to `index` where one is given."""
    index = ({}, {}, {}, {}, {}) if index is None else index
    by_subject, acting, hand, acted_on, told = index
    for s in ledger:
        if s.predicate == SEEN_PREDICATE and s.chain:
            told.setdefault((s.subject, s.when, s.lap, s.chain), []).append(s)
        elif s.predicate == HAND_PREDICATE and not s.chain:
            hand.setdefault((s.subject, s.when, s.lap), set()).add(s.value)
        elif s.predicate == SEEN_PREDICATE and not s.chain:
            by_subject.setdefault((s.subject, s.when, s.lap), []).append(s)
            who = getattr(s.value, "who", None)
            if who is not None:
                acting.setdefault((s.when, s.lap), set()).add((who, getattr(s.value, "stratum", None)))
                acted_on.setdefault((who, s.when, s.lap), set()).add((s.subject, getattr(s.value, "stratum", None)))
    return index


def deed_doer(c, seen: tuple):
    """v9 IN-58's PAIRING RULE: WHO DID THE DEED `c` TO ITS SUBJECT, as the holder saw it, or `None`.

    `c` is a deed claim `(s, kind, True)` of a `PAIRED_KINDS` kind; `seen` is
    `_seen_index` of the same ledger. A TOLD `c` (`chain`, B11.22) is paired with the sightings TOLD on its own chain at its own `when` and `lap`
    (`seen[4]`) and with nothing else -- never the holder's own sightings -- by the refusals below that apply to a sighting alone (a `who` withheld,
    two different `who`, a stratum the kind's rows do not carry); a telling that carried no pairing leaves nothing to pair, so it names nobody. For an
    untold `c`, a `seen` claim PAIRS with it when it has the same subject
    `s`, `when` and `lap` (WITNESS deposits both from one Event in one pass), names a `who`, that
    `who` is not `s` (a deed done TO `s` -- `s`'s own act in the same lap is not it), and its
    `stratum` is the stratum of a row emitting `kind`. The doer is the ONE `who` the pairing
    names; none, or two different, is `None` -- the pairing never guesses, so a channel that
    withheld `who` leaves the actor hidden.
    ⚠ AND `s` MUST NOT HAVE BEEN SEEN DOING SUCH AN ACT IN THAT LAP: then `c` may be the claim
    `both` anchors on the ACTOR (`(x, person.died)` for x's kill), and a third party's sighting on
    `s` would name the wrong doer of the wrong death. The price, stated: a person who both struck and was struck in one
    lap is judged a patient by nobody that lap.
    ⚠ AND THE HOLDER MUST NOT HAVE BEEN SEEN DOING SUCH AN ACT EITHER, when the one `who` named is another man: a striker's own sighting of his blow is
    anchored on HIMSELF (`seen_subject`, B42.10), so on `s`'s key he holds only a SECOND striker's sighting, and pairing that man as the doer would name
    him for a wound the holder may have dealt. The holder is a second hand then; the pairing is ambiguous, `None`. It only refuses: a holder whose own sighting
    names HIMSELF on `s`'s key still names himself, and a holder who named no one stays unnamed (never a guess). The price is the same, stated: a holder who
    struck anyone in the lap names no other man the doer of a wound he holds.
    THE ACTOR WHO DIED ATTACKING (B14.16; was this note's LIMIT, stated): the sighting names him as `who` of his
    own death, so the pairing below names no killer. A `person.died` claim is therefore read FIRST against the
    holder's own `struck_by` claim on the same subject, `when` and `lap` (`HAND_PREDICATE`, deposited from the
    felled actor's death Event by `loop/effects_combat.py::hand_observed`), and that value is the answer; the
    pairing stands for every other case. CLOSED: for a holder who holds that claim, the standing party is named.
    NOT CLOSED: a holder who does not hold it -- WITNESS deposits an Event's `observed` under
    `observation_deposit_mode`, and the shipped `actor` deposits to the act's actor alone, a felled actor being
    no longer a person to receive it, so under the shipped mode no ledger holds it and the limit stands in
    every ledger; a fight with no standing party (both felled, a yield) carries none; a told copy has none.
    Two different names held for one death are ambiguous, so `None`.
    THE ACTOR WHO WAS WOUNDED ATTACKING (B42.13): the same limit, the same read. A `body.changed` claim is read first against the
    holder's own `struck_by` claim as a `person.died` claim is, and the value is the OPPONENT, the man who struck him; the wounded
    actor holds it (his own Event's `observed` reaches him under the shipped mode), so for HIM the struck-and-struck guard no
    longer silences his wound. NOT CLOSED: a wounded NON-actor's wound still reads by the pairing (no hand is minted on him: under
    `actor` mode it would reach the actor's ledger, not his), guard included.
    A `seen` on the same subject, `when` and `lap` that names NO `who` (a
    channel that withheld the actor) makes the pairing ambiguous, so `None`: an unnamed hand may be
    the one that did it. Holder-side and World-free: `Seen` is read by its fields, never imported
    (AX-2)."""
    if not is_deed(c) or c.predicate not in PAIRED_KINDS:
        return None
    by_subject, acting, hand, _, told = seen
    strata = _KIND_STRATA[c.predicate]
    if c.chain:
        return _named_hand(told.get((c.subject, c.when, c.lap, c.chain), ()), c.subject, strata)
    if c.predicate in HAND_KINDS and (c.subject, c.when, c.lap) in hand:
        named = hand[(c.subject, c.when, c.lap)]
        # The hand is keyed `(subject, when, lap)`, no Event, and shared by both kinds: a wound's hand would key a later death of the same man in the lap.
        # A claim of the same subject, `when` and `lap` whose own sighting names no one (a hunger wound: MATTER's) or a hand the claim's hand set does not
        # hold (a second blow, another fight, a killer) is not that fight's: the pairing is ambiguous, so `None`, as before B42.13 widened this read.
        ours = named | {c.subject}
        if any(getattr(sg.value, "who", None) not in ours for sg in by_subject.get((c.subject, c.when, c.lap), ())):
            return None
        return next(iter(named)) if len(named) == 1 else None
    if any(who == c.subject and st in strata for who, st in acting.get((c.when, c.lap), ())):
        return None
    doer = _named_hand(by_subject.get((c.subject, c.when, c.lap), ()), c.subject, strata)
    if doer is not None and doer != c.holder and any(who == c.holder and st in strata for who, st in acting.get((c.when, c.lap), ())):
        return None             # the holder was seen acting at the kind's strata in this lap: his own sighting of his blow is anchored on HIMSELF, not on `s`, so he may be the second hand
    return doer


def _named_hand(sightings, subject: str, strata: frozenset):
    """THE ONE `who` THE `sightings` OF A DEED ON `subject` NAME, or `None`: `deed_doer`'s two pairings (the holder's own, and a told deed's own telling) read it
    alike. A sighting that names no `who` makes the pairing ambiguous, so `None`: an unnamed hand may be the one that did it. A `who` that is the subject, or a
    stratum the kind's rows do not carry, names nobody; two different `who` are `None`."""
    whos = set()
    for s in sightings:
        who = getattr(s.value, "who", None)
        if who is None:
            return None             # an actorless sighting on the same key: ambiguous, never guess
        if who == subject or getattr(s.value, "stratum", None) not in strata:
            continue
        whos.add(who)
    return next(iter(whos)) if len(whos) == 1 else None


def paired_sighting(c, seen: tuple):
    """THE `Seen` VALUE THAT NAMES THE DOER `deed_doer` GIVES THE DEED `c`, as the holder holds it, or `None` (B11.22): the sighting a teller passes on beside the
    deed -- the holder's own for an untold `c`, the one told on `c`'s own chain for a told one (so a hand survives a retelling). `None` where the deed names no
    doer, or where the doer is named by a `struck_by` claim, which is no sighting."""
    doer = deed_doer(c, seen)
    if doer is None:
        return None
    sightings = seen[4].get((c.subject, c.when, c.lap, c.chain), ()) if c.chain else seen[0].get((c.subject, c.when, c.lap), ())
    strata = _KIND_STRATA[c.predicate]
    return next((s.value for s in sightings
                 if getattr(s.value, "who", None) == doer and getattr(s.value, "stratum", None) in strata), None)


def deed_counterparty(c, seen: tuple, deeds: Optional[dict] = None):
    """WHO THE DOER OF THE DEED `c` ACTED ON, as the holder saw it, or `None` (B10.20; `deed_doer`'s inverse).

    `c` is an untold deed claim `(doer, kind, True)` of a `PERSON_SUBJECT_KINDS` kind (an unpaired kind: its claim's subject is its doer, H-192,
    so the claim names no one else); `seen` is `_seen_index` of the same ledger. A `seen` claim names the counterparty when it was deposited in the
    claim's own `when` and `lap`, its `who` is the doer and its `stratum` is the kind's row's (`_KIND_STRATA`): its subject is what the doer was seen
    to act on. The ONE such subject is the answer; none, or two, is `None` -- the pairing never guesses, as `deed_doer` does not, so a channel
    that withheld `who`, a told copy (it carries no sighting) and an act seen on two things name nobody. The subject is not checked to be a person
    (a person-side reader holds no World): a rung or a Record names nobody the judge holds a stance toward, so `_bond` reads it as no stance.
    Holder-side and World-free (AX-2).

    v16 S-R04.c7.05 (H-497, the second arm of its sweep): AN UNPAIRED DEED OF ANY OTHER CLASS -- a `forge` (a Record), a `conceal` (its cover Record), a
    `sabotage` (a place) -- names what it was done to by the same sighting, NARROWED to what the deed's own claims name: `deeds` is the holder's
    untold deed subjects by `(kind, when, lap)` (`deed_subjects`), and only a subject he holds THIS kind of deed on in THIS lap is the thing done to (the
    forgery he holds `(rec, record.forged, True)` of, not the rung the forger also stood on). The anchor claim `(doer, kind, True)` is the one read; the
    thing's own claim `(rec, kind, True)` names no doer seen acting, so it names nothing. Without `deeds` such a kind names nobody, as before."""
    if c.chain or not is_deed(c) or c.predicate in PAIRED_KINDS:
        return None
    if c.predicate not in PERSON_SUBJECT_KINDS and deeds is None:
        return None
    strata = _KIND_STRATA[c.predicate]
    named = {s for s, st in seen[3].get((c.subject, c.when, c.lap), ()) if s != c.subject and st in strata}
    if c.predicate not in PERSON_SUBJECT_KINDS:
        named &= deeds.get((c.predicate, c.when, c.lap), frozenset())
    return next(iter(named)) if len(named) == 1 else None


def deed_subjects(ledger) -> dict:
    """`{(deed kind, when, lap): {subject}}` over the holder's own UNTOLD deed claims: what `deed_counterparty` narrows an unpaired deed of a
    non-Person class to (v16 S-R04.c7.05). Own ledger only, World-free (AX-2)."""
    out: dict = {}
    for c in ledger:
        if not c.chain and is_deed(c):
            out.setdefault((c.predicate, c.when, c.lap), set()).add(c.subject)
    return out


#: `BND-018`: THE KINDS OF AN ACT THAT CAME TO NOTHING -- emitted on a refusal, or only on a Failure (an oath declined, a friendship refused). Turning a thing down is no joining.
_FAILED_KINDS = frozenset(k for r in _verbs.VERB_TABLE.values() for k in r.emits_on_refusal) | (
    frozenset(k for r in _verbs.VERB_TABLE.values() for k in r.failed_kinds())
    - frozenset(k for r in _verbs.VERB_TABLE.values() for band, ks in r.emits_by_degree.items() if band != "Failure" for k in ks))


def _kind_engages(kind: str, affiliation: str) -> bool:
    """A DEED KIND ENGAGES AN AFFILIATION when every verb row emitting it has a nonzero
    `data/affiliations.py::engagement` cell for it -- for the one verb a kind names (`KIND_VERB`) that
    is the verb's cell; for a `PAIRED_KINDS` kind (several rows emit it) ALL the emitters must engage,
    because the claim does not say which row made it and the reading never guesses. The cell's SIGN is
    not asked: an act the affiliation condemns and one it holds sacred both engage it (v9 IN-67
    [ASSUMPTION; medium; Jordan to correct -- revert: the form takes a sign and matches that sign's cells
    only]). ⚠ `engagement(verb, name)` falls back to the shared `sacred` column for an affiliation with no
    column of its own (`einhir_restoration` has none), so `engaging: einhir_restoration` (FA-05, FA-06)
    names the doers of any vow-shaped deed, KEEPING a vow included."""
    cells = _kind_cells(kind, affiliation)
    return kind not in _FAILED_KINDS and bool(cells) and all(cells)


def _kind_cells(kind: str, affiliation: str) -> list:
    """`affiliation`'s `engagement` cell for each verb row that emits `kind`, in table order (`[]` where no row emits it)."""
    return [engagement(v, affiliation) for v, r in _verbs.VERB_TABLE.items() if kind in r.emits and kind not in (TERMS_DECLINED, PLEA_GRANTED)]      # v19 DECLINE: an offer turned down engages no creed


def kind_engagement_sign(kind: str, affiliation: str) -> int:
    """THE SIGN OF A DEED KIND'S CELL ON AN AFFILIATION (B38.75): `+1` or `-1` where the kind engages `affiliation` (`_kind_engages`) and every verb row emitting it agrees
    in sign, `0` where it does not engage or the emitters disagree (a claim does not say which row made it, and the reading never guesses). Person-free."""
    if kind in _FAILED_KINDS:
        return 0
    signs = {(c > 0) - (c < 0) for c in _kind_cells(kind, affiliation)}
    return signs.pop() if len(signs) == 1 else 0


def deed_doers(ledger, spec: dict, holder: str, against=()) -> tuple:
    """WHO THE HOLDER'S OWN LEDGER NAMES AS THE DOER OF A DECLARED CLASS OF DEED (v9 IN-67, A-31's
    `deed_doers` goal object: "threats", "heretical activity", "corruption"), in ledger order, each
    once. `spec` is the goal's `object:` mapping and names EXACTLY ONE form of
    `rosters.yaml: goal_object_kinds.forms.deed_doers` (a mapping that names none, or `against` with
    nobody in `against`, names nobody):

      * `kinds: [<deed kind>, ...]` -- a deed claim of one of those kinds;
      * `engaging: <affiliation>` -- a deed claim of a kind that engages that affiliation
        (`_kind_engages`);
      * `against: <goal id>` -- a deed claim whose PATIENT is among `against`, the named goal's
        referents, which the caller (`world_q.goal_referents`, a World read) resolves and passes in.
        Only a `PAIRED_KINDS` claim has a patient (its subject); an unpaired kind's subject is its
        doer (below), so no patient is named and it never matches this form;
      * `belonging: <faction>` -- no deed but word of one: whoever he has heard belongs to that body (`heard_to_belong`, ED-IN-0660).

    `is_deed` is the one owner of what a deed claim is. ⚠ THE DOER IS NEVER READ OFF A PAIRED CLAIM'S
    SUBJECT: a `PAIRED_KINDS` claim's subject may be the PATIENT (`person.died` of a victim), so in
    EVERY form such a claim, unless it names whom its subject touched, is routed through `deed_doer` (the `seen.who` pairing, IN-58) and a claim
    the pairing cannot resolve names no doer -- `kinds: [person.died]` names the killer, never the
    victim. Any other deed kind reads its subject as its doer ([ASSUMPTION; H-192], `deeds_judged`'s).
    NEVER THE HOLDER HIMSELF: a claim recording his own act (`Claim.doer == holder`, ED-IN-0294, the
    second reader of that field beside `world_q.attention_key`) is skipped whatever its subject -- else
    the patient of his own deed would be named as the doer of it -- and `holder` is dropped from the
    answer, so a told copy of his own deed does not make him a referent either.

    Reads the holder's OWN ledger only: a deed he was not told of and did not see names nobody, however
    plain it is in the world (AX-2; a `World` is never asked). Person-side."""
    out: list = []
    for _c, doer in _named_deeds(ledger, spec, holder, against):
        if doer not in out:
            out.append(doer)
    return tuple(out)


def _named_deeds(ledger, spec: dict, holder: str, against=()):
    """`(claim, doer)` FOR EACH DEED CLAIM `spec` SELECTS THAT NAMES A DOER OTHER THAN THE HOLDER, in ledger order -- `deed_doers`' one reading (its docstring is the
    rule), kept as a generator so a second reader asks the same question of the same claims and never re-derives it (B11.73's `_concluded`)."""
    form = next((f for f in roster_map("goal_object_kinds", "forms")["deed_doers"] if f in spec), None)
    if form is None or (form == "against" and not against):
        return
    if form == "belonging":
        prop = faction_prop_id(spec["belonging"])
        yield from ((max((c for c in _filed(ledger).moves[x] if c.touched == prop), key=lambda c: (c.when, c.lap)), x) for x in heard_to_belong(ledger, prop) if x != holder)
        return
    kinds = frozenset(spec["kinds"]) if form == "kinds" else frozenset()
    engages: dict = {}                     # kind -> bool, per call: the tables are rebound by tests

    def hit(c) -> bool:
        if form == "kinds":
            return c.predicate in kinds
        if form == "engaging":
            if c.predicate not in engages:
                engages[c.predicate] = _kind_engages(c.predicate, spec["engaging"])
            return engages[c.predicate]
        return c.predicate in PAIRED_KINDS and _done_to(c) in against
    for c, doer in _deed_hands(ledger, holder, hit):
        if doer is not None and doer != holder:
            yield c, doer


def _deed_hands(ledger, holder: str, hit=None):
    """`(claim, doer or None)` FOR EACH DEED CLAIM OF THE HOLDER'S THAT RECORDS NO ACT OF HIS OWN (`Claim.doer`) and that `hit` selects (every one where `hit` is `None`), in ledger
    order: the one reading of WHO DID A HELD DEED that `_named_deeds` (a doer named) and `leads_held` (none named) split between them (v12 B26.18). A `PAIRED_KINDS` claim's doer is
    `deed_doer`'s pairing, `None` where it names nobody; any other deed kind's is its subject (H-192), or for a refused order its paper's one addressee. Own ledger only, World-free (AX-2)."""
    for c, whose in _filed(ledger).deed_hands:
        if c.doer != holder and (hit is None or hit(c)):
            yield c, whose


def leads_held(ledger, holder: str) -> tuple:
    """THE HOLDER'S LEADS (v12 B26.18; SOCIAL-026, EPISTEMIC-020): the deed claims of his own ledger whose doer it does not name, in ledger order -- `deed_doers`' complement
    over the same reading (`_deed_hands`), so a deed he holds the hand of is no lead, and one whose hand his pairing cannot read is. Only a `PAIRED_KINDS` claim can be one (any
    other deed kind's subject is its doer, H-192). Never his own act; a deed only another person or the world holds is in no ledger read here (AX-2). A lead lasts while its
    claim is held: a sighting naming the hand pairs it and it is a lead no more, and an evicted claim leaves with it. [ASSUMPTION; medium; Jordan to correct: the name.]"""
    return tuple(c for c, doer in _deed_hands(ledger, holder) if doer is None)


def _concluded(ledger, holder: str, kinds):
    """`(deed claim, the one it was done to, doer)` FOR EACH DEED OF `kinds` THE LEDGER LETS THE HOLDER CONCLUDE OF, in ledger order (B11.73, FRES §7 (1); `08_FI_03` §3 act 1):
    the value space of `reconstruct`'s conclusion (U-7). `deed_doers`' reading of `kinds` (`_named_deeds`: the doer his ledger names, never himself, never a guess), each
    filed under the one the deed was done to. A `PAIRED_KINDS` claim is about that one (its subject, the patient) and its doer is the sighting's; an unpaired deed of a
    Person-subject kind is filed under the counterparty `deed_counterparty` reads off his sightings. v16 S-R04.c7.05 (H-497): AND ANY OTHER UNPAIRED KIND (a forging, a cover
    assumed, a site damaged) is filed under the thing it was done to, `deed_counterparty`'s reading narrowed to what the deed's own claims name (`deed_subjects`) -- so a
    forgery's doer is concluded of the forged Record, where before B11.73's "names no one it was done to" left `record.forged`, the planted deed, unconcludable. Its claim's
    subject is still its doer (H-192); the thing's own claim names no doer seen acting, so it concludes nothing. The pairing never guesses. Nothing wrong is deposited by a roll
    (K-37): a wrong name is a wrong ledger. Holder-side and World-free (AX-2). A generator, so the readers of a conclusion (`conclusion_cites`) ask the same
    question of the same claims (B11.75)."""
    seen = deeds = None
    for c, doer in _named_deeds(ledger, {"kinds": kinds}, holder):
        if c.predicate in PAIRED_KINDS:
            to = _done_to(c)
        else:
            seen = _seen_index(ledger) if seen is None else seen
            if c.predicate not in PERSON_SUBJECT_KINDS and deeds is None:
                deeds = deed_subjects(ledger)
            to = deed_counterparty(c, seen, deeds)
        if to is not None:
            yield c, to, doer


def conclusion_cites(ledger, holder: str, kinds) -> dict:
    """`{(the one the deed was done to, deed kind, doer): (the ids of the deed claims that name him, in ledger order)}` -- what each conclusion `_concluded` reads rests on
    (B11.75, R-19-04's `cites`: the claims that name him). The claim cited is the DEED claim `_named_deeds` read the doer off (for a paired kind it is paired with the sighting
    that carries the hand, for an unpaired kind its subject is the doer): the holder holds it, so a later `utter` may cite it (`_held_cites`)."""
    out: dict = {}
    for c, to, doer in _concluded(ledger, holder, kinds):
        ids = out.setdefault((to, c.predicate, doer), [])
        if c.id not in ids:
            ids.append(c.id)
    return {k: tuple(ids) for k, ids in out.items()}


def cited_support(ledger, cites, weigh=None, *, tick: int = 0, decay: int = 0) -> float:
    """HOW WELL SUPPORTED A CONCLUSION IS BY THE CLAIMS IT CITES, in `[0, 1]`: `LedgerReader._support` over those claims -- `1 - PROD over distinct origins (1 - weigh(c))`, one
    origin counting once at its highest weight, so a doer named by two independent tellers stands higher than one named by a single one repeating himself (B11.75, R-19-04). `0.0`
    for a cite the ledger does not hold. `weigh` is `ledger_weigh`'s: `None` weighs every claim 1.0, so any held cite is support 1.0 (`_support` at `weigh == 1`). The cites
    of one conclusion share a predicate and a value (a deed kind, `True`), so they form one group and the first entry is the answer."""
    ids = set(cites)
    matches = [c for c in ledger if c.id in ids]
    if not matches:
        return 0.0
    if weigh is None:
        return 1.0
    return LedgerReader(ledger, weigh, tick=tick, decay=decay)._support(matches)[0]


def cited_roots(ledger, holder: str, cites) -> int:
    """HOW MANY INDEPENDENT ROOTS THE CLAIMS A CONCLUSION CITES HAVE (v12 B26.13, `14_VERBS_MATERIAL_E` §3 step 3): the distinct `claim_origin`s among the cited claims the holder
    holds -- a firsthand claim is his own root, a told one its chain's first teller -- so one teller repeating himself is one root and two who each told him are two. 0 for cites he
    does not hold. Read by `reconstruct`'s roll (`seam/wrappers/sigma.py::_read_social_roll`: one `proofs` level per root beyond the first). Holder-side, World-free."""
    ids = set(cites or ())
    return len({claim_origin(c.chain, holder) for c in ledger if c.id in ids})


def paired_deed_term(p: Person, axis_w: dict, c, seen_of) -> tuple:
    """`(doer, term)`: THE ONE SCORER OF A PAIRED DEED CLAIM (v9 IN-58, IN-72; `CLAUDE.md` §8, the rule
    lives once). `c` is a deed claim `p` holds; `axis_w` is `p`'s projected pursuits; `seen_of` is a
    zero-argument callable returning `_seen_index(p.ledger)` (called only when a pairing is read).
    `doer` is the one `deed_doer` names and `term = lean · bond` (`_lean`, `_bond`) is what the deed
    adds to `p`'s judgement of that doer; `world_q.attention_key`'s tier 2 ranks a claim by `|term|`
    (`deed_term` is the same number for `deeds_judged` and `world_q.reception`). `(None, 0.0)` for every claim that is not a paired deed, that `p`'s
    pursuits do not lean on, or whose pairing names no doer (no `seen`, `who`
    withheld, ambiguous; a told claim is paired with the sighting its telling carried, B11.22): an unpaired claim scores 0, so a hidden actor stays hidden. Person-side (AX-2)."""
    if c.predicate not in PAIRED_KINDS:
        return None, 0.0
    lean = _lean(axis_w, c.predicate)
    if not lean:
        return None, 0.0            # no authored lean on `p`'s axes: nothing to weigh, no pairing read
    doer = deed_doer(c, seen_of())
    if doer is None:
        return None, 0.0
    return doer, _paired_weight(p, c, lean)


def _paired_weight(p: Person, c, lean: float, sworn_bond: float = 0.0, kin_bond: float = 0.0) -> float:
    """A paired deed's term, `lean · bond` on the claim's patient: the one formula `deed_term` and
    `paired_deed_term` share (`CLAUDE.md` §8, the rule lives once)."""
    return lean * _bond(p, c.subject, lean, sworn_bond, kin_bond)


def sworn_to_holder(p: Person, patient: str) -> bool:
    """IS `p` SWORN TO THE SEAT `patient` HELD (B09.20, IN-58's sworn-to half): does `p` hold a live, un-`imposed`
    `oblige` Tenure whose object is a seat `S`, AND hold the claim `(S, hold, patient)` that B09.22's seat writes when
    a death closes the hold (`state/gate.py::Subject.seat`)? The CLAIM is the pairing: a `tenure.closed` claim on `S`
    and a `person.died` claim on `patient` that merely share a `when` and `lap` pair nothing (`deed_doer` does not
    guess), and an oath `p` does not hold a claim for names no victim. An `imposed` oblige is a sentence, not an
    oath (`Tenure.imposed`). Person-side, `p.tenures` and `p.ledger` only (AX-2)."""
    seats = {t.object for t in p.tenures if t.sworn and t.live}     # `Tenure.sworn`: nor (B28.03) an obedience to the seat's writ -- allegiance is an oath
    return bool(seats) and any(c.predicate == "hold" and c.value == patient and c.subject in seats
                               for c in p.ledger)


def _bond(p: Person, counterparty: str, lean: float, sworn_bond: float = 0.0, kin_bond: float = 0.0) -> float:
    """v9 IN-58's FACTOR: how `p`'s allegiance to the deed's COUNTERPARTY (the one it was done to: a paired deed's patient, or the one a claim's `touched` names under a `harm` row of `rosters.yaml: deed_touches`) weighs the deed,
    `1 - a · sign(lean)`, `a = clamp(stance_toward(p, counterparty) / STANCE_MAX, -1, 1)` -- the stored
    half only, normalised as `teller_weight` normalises regard. In `[0, 2]`, and the deed term
    `lean · _bond` FALLS as `a` rises whatever the pursuits' sign: full allegiance doubles a
    condemnation and cancels an approval; full enmity doubles an approval and cancels a
    condemnation; no stance (`a = 0`) judges the deed by pursuits alone. The judge who IS the
    counterparty is his own full ally (`a = 1`): no stance row names oneself, and reading it would judge
    his own attacker as a stranger's. [ASSUMPTION; medium;
    Jordan to correct -- the form of the factor; revert: no factor and the two cells unauthored.]
    THE SWORN-TO ARM (B09.20, `sworn_bond`, H-459): for a judge `sworn_to_holder` of the counterparty, `sworn_bond` is
    ADDED to `a` before the clamp, so an oath binds on the stance's own scale and a full stance plus an oath is
    still `a = 1`. `0.0` (the control, and every caller holding no `fx`) reads no ledger and no tenure: the stored
    half exactly.
    THE KIN ARM (B42.12, `kin_bond`, H-942): for a judge whose own ledger holds a `bond:kin` claim of the counterparty (`BOND_STEM`, B10.62's ground),
    `kin_bond` is ADDED to `a` before the clamp, exactly as the oath's is. `0.0` (the control) reads no ledger. A TOLD `bond:kin` claim (a `chain`)
    is the teller's bond, not the judge's (as the rivalry ground's reader separates them), and is not read.
    THE KIN EDGE (B37p.02, CP-T10-09, AM-F-03): the same arm reads a live `kin` Tenure of the judge's whose object is the counterparty
    (`p.tenures`: a Person carries every Tenure whose subject he is; B37p.01's edges), beside the `bond:kin` claim -- one term, added once
    whichever of the two holds, so kinship has one ladder. At `kin_bond` 1.0 a kinsman of the patient weighs the deed as one done to himself
    (`a = 1`, AM-F-03's reading); a released edge is not live and reads nothing."""
    if counterparty == p.id:
        a = 1.0
    else:
        a = stance_toward(p, counterparty) / STANCE_MAX
        if sworn_bond and sworn_to_holder(p, counterparty):
            a += sworn_bond
        if kin_bond and (any(t.kind == "kin" and t.live and t.object == counterparty for t in p.tenures)
                         or counterparty in _filed(p.ledger).kin_and_sworn[0]):
            a += kin_bond
        a = max(-1.0, min(1.0, a))
    return 1.0 - a if lean > 0 else 1.0 + a


def is_deed(c) -> bool:
    """A DEED CLAIM: an event-kind claim `(x, <kind>, True)`, `<kind>` in `EMITTED_KINDS` -- what
    WITNESS's first deposit writes, or a told copy of it (a `Claim` or a `Said`). A kind some row
    emits on refusal (`REFUSAL_KINDS`) is no deed: it reports an act that did not happen."""
    return c.value is True and c.predicate in _verbs.DEED_KINDS


# THE CONFESSION FAMILY, THE BAND EACH OF ITS KINDS IS EMITTED AT, and the `matters` member a confession and a plain deed are: loaded and refused-when-absent in `data/verbs.py::_load_confession_band`.
CONFESSION_FAMILY, CONFESSION_BAND, CONFESSION_MATTER, TESTIMONY_MATTER = _verbs.CONFESSION_FAMILY, _verbs.CONFESSION_BAND, _verbs.CONFESSION_MATTER, _verbs.TESTIMONY_MATTER


def proof_weight(c) -> Fraction:
    """HOW MUCH OF A PROOF A HELD CLAIM IS (B24.23, CF-E8-4): `0` for a claim that is no proof (`proof_kind` is `None`), the share of its band
    (`rosters.yaml: task_fraction` through `task_share`) for a `confession.*` deed -- full and made 1, partial 0.5, withheld 0 -- and `1` for any other proof.
    [ASSUMPTION: the confession's weight by band is the case-file share table's (`task_fraction`: Overwhelming and Success 1, Partial 0.5), as
    `14_VERBS_SOCIAL2_C_case_question_confession.md` §5 weights the case-file entry; a `confession.*` kind the table emits at no band reads the full 1]. World-free."""
    if proof_kind(c) is None:
        return Fraction(0)
    return task_share(CONFESSION_BAND.get(c.predicate)) if c.predicate.startswith(CONFESSION_FAMILY) else Fraction(1)


def proof_kind(c) -> Optional[str]:
    """WHAT KIND OF PROOF A HELD CLAIM IS -- A `matters` MEMBER, DERIVED FROM THE CLAIM AND NEVER DECLARED (FI_05_B E-1; the one reader, World-free). A DEED CLAIM (`is_deed`, a `Claim`
    or a told `Said`) of the `confession.` family is `confession`; any other deed claim is `testimony`, told or not: how far it has travelled is `decision/options.py::teller_weight`'s
    WEIGHT (`told_weight ** hops`), never a kind. A claim that is no deed (a cell, a refusal kind, a value that is not `True`) is no proof: `None`.
    A CONFESSION THAT WAS WITHHELD IS NO PROOF EITHER (B24.23, H-311): a `confession.*` kind whose band's share is zero (`proof_weight`; `confession.withheld`, emitted at
    `Failure`) reads `None`, so a prisoner who gave nothing is not worse off than one never questioned. The kind is derived from the band's share, not from a spelt kind.
    A Record's kind (`record`) and an edge's (`oath`, cited by its Tenure id) are the host's hold check, not a claim's, so this reader never answers them.
    [ASSUMPTION: E-1's "about its own subject" is not tested -- the claim carries no second subject to compare, so a `confession.*` deed is `confession` wherever held; `world_q.proofs`
    already reads only the opponent's own deeds (`attributed_deeds`)]
    THE ONE READER (B24.44): a citing speech's admission (`world_q.filings`, and so the case file's exhibits), the ledger arm's (`world_q.proofs`' admission filter, `sigma._items_of`) and
    `dossier`'s `proof_kind` column all read this, never the claim's SOURCE: how a claim came to be held is its weight (`remove_weight`, `teller_weight`), not its kind."""
    if not is_deed(c):
        return None
    if not c.predicate.startswith(CONFESSION_FAMILY):
        return TESTIMONY_MATTER
    return CONFESSION_MATTER if task_share(CONFESSION_BAND.get(c.predicate)) else None


def impeaches(c, record_id: str) -> bool:
    """DOES A HELD CLAIM IMPEACH THE DOCUMENT `record_id`? A deed claim (`is_deed`) whose subject is the Record and whose kind is a `rosters.yaml: falsifying_kinds` member
    (`record.forged`, which a finder who graded `Partial` or better deposits, `loop/witness.py::_found_claims`, and `cover.assumed`): a covert deed that makes the paper
    false, never a burning (`record.destroyed`), which ends a paper and says nothing of its truth. World-free: it reads the claim and the id. The told
    copy keeps its subject (the kind is unpaired), so a hearer of the finder's telling impeaches too."""
    return is_deed(c) and c.subject == record_id and c.predicate in FALSIFYING_KINDS


def charge_offence(ledger, matter: str, said) -> tuple:
    """v17 CRT-1: `(may a case open, offence id)` FOR A CHARGE `said` laid against `matter` by the holder of `ledger`; `offences.yaml` is the one list. World-free, so formation could ask what the fold asks.

    A charge that is a DEED names the offence whose row lists its kind; a deed no row lists is no wrong to try and opens no case. A PAIRED deed (`person.died`, `body.changed`: the claim's subject may be the
    doer or the one it was done to) is charged only on a claim the ledger names `matter` as doing (`attributed_deeds`: the same deed about the same subject), so a death with no hand seen behind it charges nobody. A charge that is no deed
    (`exists:`, a cell, a `concluded:`), a confession (it names no offence of itself) and no charge at all name none and open as before. [ASSUMPTION; medium; Jordan to correct]
    A `PERSON_SUBJECT_KINDS` deed an offence lists (`person.captured`) is claimed about both its ends too, the captive as well as the captor, and is charged on the same terms: only where the holder saw
    `matter` do it (`_seen_doing`).
    NOT ASKED HERE: wounding not in an accepted challenge, which the fold asks of the World (`world_q.excused_harms`). NOT ASKED YET: laying waste only outside a declared war, unlawful holding only without a warrant. ONE ROW COMPUTED PLAY CAN HARDLY
    CHARGE: a wounding in which both men bled, to a bystander (one sighting lands on one of them, `deed_doer`'s limit)."""
    if not isinstance(said, Said) or not is_deed(said) or said.predicate.startswith(CONFESSION_FAMILY):
        return True, None
    if said.predicate in BY_HAND_KINDS and not any(c.predicate == said.predicate and c.subject == said.subject for c in attributed_deeds(ledger, matter)):
        return False, None
    row = next((o for o in offences() if said.predicate in o.events), None)
    if row is None or (said.predicate in PERSON_SUBJECT_KINDS and not _seen_doing(ledger, matter, said.predicate)):
        return False, None
    return True, row.id


def _seen_doing(ledger, who: str, kind: str) -> bool:
    """DID THE HOLDER SEE `who` DO A DEED OF `kind`, which is claimed about everyone and everything at its ends: in the pass that left him a claim of it about `who`, he saw `who` act, at a stratum of the
    kind, on another end of it that did no such thing itself (`_seen_index`' acted-on map; a sighting of a capture lies on the captive or on the custody seat). Two who struck each other in the lap look
    alike, so neither is named by the blows (`deed_doer`'s rule). A told claim carries no hand for such a kind, so it names nobody.
    A FINDER WHO LEARNS THE HAND LATER is left only what he lacked (`loop/witness.py::_found_claims`): the claim about the doer lands alone in its pass, and the other ends are the ones he already held."""
    acted_on = _seen_index(ledger)[3]
    ends = {(c.subject, c.when, c.lap) for c in ledger if c.predicate == kind and not c.chain}
    held = {subject for subject, _, _ in ends}

    def struck(actor, when, lap) -> set:
        here = {subject for subject, *at in ends if at == [when, lap]}
        return {end for end, stratum in acted_on.get((actor, when, lap), ()) if end != actor and stratum in _KIND_STRATA[kind] and end in (held if here == {actor} else here)}
    return any(not struck(end, when, lap) for subject, when, lap in ends if subject == who for end in struck(who, when, lap))


def listed_wrong(ledger, matter: str, excused: frozenset = frozenset(), untried: frozenset = frozenset()) -> Optional[tuple]:
    """v17 CRT-1: `(Said, offence id)` OF THE GRAVEST LISTED WRONG the holder of `ledger` can lay at `matter` (`held_cites`, each asked `charge_offence`), the newest of that gravity, or `None`. So neither an
    unlisted deed nor a petty one hides a killing they also hold (v19 SENTENCE, CRT-039: `content.gravity`, `offences.yaml`'s order). `excused`: the `(kind, subject)` of the harms that are no wrong
    (`world_q.excused_harms`), which no claim of theirs charges; `untried`: the offences the asking court has no sentence for."""
    found = [(-gravity(offence), c.when, c.lap, i, said, offence) for i, c in enumerate(held_cites(ledger, matter)) if (c.predicate, c.subject) not in excused
             for said in (cited_said(c),) for _, offence in (charge_offence(ledger, matter, said),) if offence is not None and offence not in untried]
    if not found:
        return None
    *_, said, offence = max(found, key=lambda x: x[:4])
    return said, offence


def cited_said(c) -> Said:
    """THE `Said` A CITED CLAIM CARRIES (`payload["cited"][id]`, B24.24; B24.27): the claim as he holds it, its confidence and chain as stored. The one construction of it: the chooser
    copies it onto the act at CHOOSE (`held_cites`' claims), and `world_q.filings` builds the same for a cite whose act carries none."""
    return Said(c.subject, c.predicate, c.value, c.confidence, c.chain, touched=c.touched, as_of=c.seen_at)


def deed_told(p: "Person", c, fx, tick: int) -> Said:
    """THE `Said` THAT PASSES ON THE DEED OF THE ONE CLAIM `c` OF `p`'S, with whose hand they saw or were told of where its claim is about the one it was done to, at the confidence they hold it at now."""
    pairing = paired_sighting(c, _seen_index(p.ledger)) if c.predicate in PAIRED_KINDS and is_deed(c) else None
    return cited_said(c)._replace(pairing=pairing, confidence=LedgerReader(p.ledger, tick=tick, decay=fx.claim_decay()).present(c))


def claim_origin(chain, holder: str) -> str:
    """THE ORIGIN OF A HELD CLAIM: the root of its `chain` where it was told, else `holder`, whose own it is (a firsthand claim). The one reading of it, for the support a claim has
    (`Reader._support`), the weight a filed claim carries (`world_q.filings`) and the item a held claim makes (`sigma._items_of`)."""
    return chain[0] if chain else holder


def held_cites(ledger, subject) -> tuple:
    """THE CLAIMS HE HOLDS ABOUT `subject` THAT A SPEECH MAY CITE (B24.27, EVID_B edit 6; FI_05_B E-1): his own ledger's claims about what `subject` DID or SAID and which `proof_kind` has a kind
    for, in ledger order -- the ones a citing `speak` could be admitted on. "Whose deed" is `attributed_deeds`' rule, the one the ledger arm (`world_q.proofs`) reads: a `PAIRED_KINDS`
    deed is `subject`'s when its sighting names him doer (its own subject may be the patient), any other claim when its subject is `subject`. A claim that is no proof (a cell, a refusal kind,
    a withheld confession) is never formed on. World-free; whether the matter's row admits the KIND is the fold's pre-draw refusal (`world_q.filings`), as it is for any act.
    ⚠ CARRIED (B25, H-666's neighbour): `cited_said` still builds the `Said` from the STORED confidence with no pairing, where `said_of` tells `reader.present(c)` and the pairing."""
    proven = _filed(ledger).proofs
    theirs = {id(c) for c in attributed_deeds(ledger, subject)} if any(c.predicate in BY_HAND_KINDS for c in proven) else ()      # the doer test only where one stands to be asked
    return tuple(c for c in proven if (id(c) in theirs if c.predicate in BY_HAND_KINDS else c.subject == subject))


def deed_valence(axis_w: dict, c) -> float:
    """How a holder whose projected pursuits are `axis_w` judges one deed claim `c`:
    `Σ_axis axis_w[axis] · align_kind(c.predicate, axis)`; 0 for a claim that is no deed, and 0 for
    a `PAIRED_KINDS` claim, whose valence enters only for its doer through `deeds_judged`'s pairing
    (v9 IN-58) -- never for the claim's subject, who may be the patient. The one scoring of a deed,
    read by `deeds_judged` (G1), `said_of`'s slant (G3) and `world_q.attention_key` (IN-57)."""
    if not valenced_deed(c):
        return 0.0
    return _lean(axis_w, c.predicate)


def valenced_deed(c) -> bool:
    """A DEED CLAIM WHOSE VALENCE IS ITS OWN: a deed (`is_deed`) of a kind that is not `PAIRED_KINDS`. The one test `deed_valence` and `deed_align` ask."""
    return is_deed(c) and c.predicate not in PAIRED_KINDS


def deed_align(c, axis: str) -> float:
    """ONE AXIS OF `deed_valence`: `align_kind(c.predicate, axis)` for a valenced deed claim, else 0. `deed_valence(axis_w, c)` is `Σ_axis axis_w[axis] · deed_align(c, axis)`;
    the chooser scores the claim a telling passes on by it (v12 B11.10, `decision/choose.py::choice_lean`), through the same weights as any choice value."""
    return _verbs.align_kind(c.predicate, axis) if valenced_deed(c) else 0.0


def _lean(axis_w: dict, kind: str) -> float:
    """`Σ_axis axis_w[axis] · align_kind(kind, axis)`: how pursuits projected to `axis_w` lean on a
    deed of `kind`. One owner for the unpaired (`deed_valence`) and the paired (IN-58) scoring."""
    return ltr_sum(axis_w[ax] * _verbs.align_kind(kind, ax) for ax in _AXES)


def house_lands(p: Person) -> frozenset:
    """ED-FA-0144: THE TERRITORIES OF `p`'S OWN HOUSE AS THEY KNOW THEM: those they hold, and those they take one of their house to hold. Own state and ledger only."""
    mine = {x for t in p.tenures if t.kind == "hold" and t.live for x in (t.object, *t.places) if x.startswith(territory_rung_id(""))}
    ours = {t.object for t in p.tenures if t.kind == "commit" and t.live and t.object in FACTION_BY_PROP}
    heard = {c.subject for c in p.ledger if isinstance(c.subject, str) and c.subject.startswith(territory_rung_id(""))} - mine
    return frozenset(mine | {x for x in heard if (h := thought_to_hold(p, x)) not in (None, p.id) and house_of(p, h) in ours})


def terms_worth(p: Person, content, predicate, maker, fx) -> float:
    """WHAT THE TERMS OF AN OFFER ARE WORTH TO `p` (v19 ASKED): what is given him less what is asked of him, each deed weighed by how they lean on it (`_lean`, the reading the draw made of a
    sworn Proposition's `predicate`, kept here as it was). `content` is what they read of the paper; its form's clauses say the rest (`instruments.yaml`): ASKED, each `due` of the grantee's,
    counted once however often it falls (by the year, rent made refusal the commoner answer to a lease); GIVEN, each deed the grantor forbears. A deed they lean toward weighs less to give; one they lean against is worth more to be spared.
    ED-FA-0144: A PROMISE COSTS WHAT IT COMMITS THE GIVER TO. An `accord` binds all the giver's land to its `maker`'s house, which no clause says, so it is weighed as land made over, and by each territory it binds (`house_lands`), as dear as a place in their charge, or as their liking of it; and whatever is asked is weighed
    too by what it would do for or against the aims of `p`'s house, done for the maker (`ambition_pull`). `0.0` for a paper of no form. [ASSUMPTION; medium; Jordan to correct -- no amount is written into an instrument, so a clause counts and is priced neither by size nor by how often it falls; revert: return `0.0`.]"""
    form = INSTRUMENTS.get((content or {}).get(FORM_KEY))
    if form is None:
        return 0.0
    axes = projected_axes(p)

    def weighs(kind: str) -> float:
        return max(0.0, 1.0 - _lean(axes, kind))
    asks = [c.kind for c in form.due if c.by == "grantee"] + [LAND_BOUND] * (form.id == ACCORD_FORM)
    land = house_lands(p) if form.id == ACCORD_FORM else ()
    asked = ltr_sum([*map(weighs, asks), *(max(stance_toward(p, x), OWN_WORTH["charge"]) for x in sorted(land))]) - ambition_pull(p, frozenset(asks), (maker,), fx)
    given = ltr_sum(weighs(c.kind) for c in (*forborne(form, content), *(c for c in owed(form, content) if c not in form.due)) if c.by == "grantor")
    against = max(0.0, -_lean(axes, predicate)) if isinstance(predicate, str) else 0.0
    return given - asked - against


def offer_weighed(p: Person, who: str, terms: str, offer: tuple, fx) -> float:
    """THE ONE PLACE AN OFFER IS WEIGHED: what `p` thinks of `who` makes it, of the `terms` it rests on, and what it gives and asks (`terms_worth`), in steps of feeling. `offer` is the candidate's `ISSUER_SEAT_KEY`.
    Read for the yes and the no (`decision/choose.py::_toward_arm`) and for what would turn the one to the other (`asks_back`)."""
    said = next((content_said(x) for x in reversed(p.ledger) if x.subject == offer[1] and content_said(x) is not None), None)
    return regard(p, who, fx) + regard(p, terms, fx) + terms_worth(p, said, offer[2], offer[0], fx) - doubt_steps(p, who)


def reasons_to_ask(p: Person, maker: str, fx) -> dict:
    """ED-FA-0144: `{deed kind: how pressing}`: WHAT `p` HAS REASON, FROM FRESH NEWS, TO WANT PROMISED BY `maker` (`rosters.yaml: promise_signs`): two for each thing that befell them or theirs, one for each the maker did
    to somebody else. Nothing heard, nothing wanted. Their own ledger and ties."""
    home = {t.object for t in p.tenures if t.live and t.kind in ("reside", "contain")}
    own = _theirs(p) | home
    found: dict = {}
    for c in recent_claims(p.ledger, fx.get("estimate_window_seasons")):
        stem = str(c.predicate).partition(":")[0]
        for kind, signs in PROMISE_SIGNS.items():
            if c.predicate not in signs and stem not in signs:
                continue
            mine = c.doer == p.id or (c.subject == p.id and c.touched is not None)      # a deed of their own: a claim of theirs to a seat is why they fear another in it, and nothing else they did is
            befell = mine if c.predicate == "succession.claimed" else not mine and any(x in own or any(on_ground(h, x) for h in home) for x in (c.subject, c.touched) if isinstance(x, str) and x != maker)
            if befell or maker in (c.doer, c.subject):
                found.setdefault(kind, {})[c.subject, c.predicate, c.when] = 2 if befell else 1
    return {kind: sum(seen.values()) for kind, seen in found.items()}


def promise_cost(p: Person, kind: str, to: str, fx) -> float:
    """ED-FA-0144: WHAT ONE MORE PROMISE COSTS WHOEVER MAKES IT, in steps of feeling: to forbear a deed, as much as they lean to it, and what doing it to `to` would have been worth to the aims of their house; to send
    stores, as much as they lean against giving."""
    lean = _lean(projected_axes(p), kind)
    return max(0.0, 1.0 - lean) if kind == PROMISED_DEED else max(0.0, 1.0 + lean) + max(0.0, ambition_pull(p, frozenset({kind}), (to,), fx))


def asks_back(p: Person, offer: tuple, could, fx) -> Optional[str]:
    """ED-FA-0144, A YES ON A CONDITION: THE ONE PROMISE THAT WOULD TURN `p`'S NO TO AN OFFER INTO A YES, or `None`: of those its maker could break (`could`, `world_q.might_promise`), the one `p` has most reason to want now (`reasons_to_ask`), where the paper as
    it stands is worth less than nothing to them and would be worth something with it. A paper that already carries a promise so asked for is answered yes or no, so nobody haggles for ever.
    [ASSUMPTION; Jordan to correct: only whoever is near to saying yes asks]"""
    said = next((content_said(x) for x in reversed(p.ledger) if x.subject == offer[1] and content_said(x) is not None), None)
    form = INSTRUMENTS.get((said or {}).get(FORM_KEY))
    if form is None or said.get(ALSO_KEY) is not None:
        return None
    why = reasons_to_ask(p, offer[0], fx)
    wanted = sorted((set(could) & set(why)) - {c.kind for c in (*form.forbears, *form.due) if c.by == "grantor"}, key=lambda kind: (-why[kind], _lean(projected_axes(p), kind), kind))
    now = offer_weighed(p, offer[0], said.get("terms") or "", offer, fx)
    return wanted[0] if wanted and now < 0 <= now + max(0.0, 1.0 - _lean(projected_axes(p), wanted[0])) else None


def word_against(p: Person, predicate, offer) -> float:
    """HOW FAR `p` LEANS AGAINST THE PROPOSITION HE WOULD GIVE HIS WORD TO (B28.08, S1-D §4; v19 ROLLS: read by the choice of an act whose row `weighs_lean`): the hostile half
    of `_lean` on its `predicate` read as a deed kind, by his own projected pursuits; `0.0` for a predicate that is no deed kind or one he leans toward. `offer` is the
    candidate's `ISSUER_SEAT_KEY` operand: where he holds the paper's content and its form is known, `terms_worth` has already counted this lean in the stance term, so it
    is `0.0` here."""
    if isinstance(offer, tuple) and len(offer) == 3:
        said = next((content_said(x) for x in reversed(p.ledger) if x.subject == offer[1] and content_said(x) is not None), None)
        if INSTRUMENTS.get((said or {}).get(FORM_KEY)) is not None:
            return 0.0
    return max(0.0, -_lean(projected_axes(p), predicate)) if isinstance(predicate, str) else 0.0


#: The kinds by which a paper of somebody's own goes out on a cause: an order or an offer (a paper seized is theirs to read and not their word).
PUT_OUT_KINDS = frozenset(k for v, r in VERB_TABLE.items() if r.weighs_lean and v != "commit" for k in r.emits)


def _own_sides(p: Person, fx) -> dict:
    """THE SIDES `p` HAS THEMSELF TAKEN IN THE REALM'S QUARRELS, `{axis: {side}}`: of each ambition they are pledged to, an offer having pledged its maker to what it was for, until they let the pledge go; and of the
    newest paper they remember putting out (`PUT_OUT_KINDS`), where it is newer than every pledge of theirs in that quarrel, kept or let go. Somebody who leaves a house is still pledged to the aims they had there. Own state and own ledger only."""
    axis_of = {g.id: g.axis for g in _goals.world_rows(fx) if g.axis is not None}
    sides: dict = {}
    newest: dict = {}
    for t in p.tenures:
        if t.kind == "commit" and t.object in axis_of:
            axis, side = axis_of[t.object]
            newest[axis] = max(newest.get(axis, -1), t.since if t.live else t.until)
            if t.live:
                sides.setdefault(axis, set()).add(side)
    sent = {c.subject for c in p.ledger if c.doer == p.id and c.predicate in PUT_OUT_KINDS}
    papers: dict = {}
    for c in p.ledger:
        said = content_said(c) if c.subject in sent else None
        if said is not None and (x := said.get("terms")) in axis_of and c.when > newest.get(axis_of[x][0], -1):
            papers.setdefault(axis_of[x][0], []).append((c.seen_at, axis_of[x][1]))
    for axis, put_out in papers.items():
        sides.setdefault(axis, set()).add(max(put_out)[1])
    return sides


def side_on(p: Person, axis: str, fx) -> Optional[str]:
    """THE SIDE `p` TAKES IN THE QUARREL `axis` (`rosters.yaml: political_axes`): the one they were written with (`Person.sides`); else the one they have given their own word to, where it is but one (`_own_sides`); else
    their house's, where it has one and they have not stayed out of it; else `None`. [ASSUMPTION; Jordan to correct: that a side somebody is written with outlasts their word]"""
    if (own := p.sides.get(axis)) is not None:
        return own
    word = once_as_they_stand(p, ("own_sides", fx), lambda: _own_sides(p, fx)).get(axis, ())
    if len(word) == 1:
        return next(iter(word))
    theirs = {side for house in _member_of(p) for side in AXIS_SIDES.get(house, {}).get(axis, {})} if axis not in p.sides else ()
    return next(iter(theirs)) if len(theirs) == 1 else None


def cause_against(p: Person, terms: Optional[str], fx) -> float:
    """HOW FAR THE CAUSE `terms` GOES AGAINST `p`'S OWN HOUSE AND FAITH, in stance steps: read by every act that puts their name to one, a pledge, an order or an offer (rows that `weighs_lean`), beside `word_against`. An ambition of another
    house weighs by the side `p`'s own takes in its quarrel (`_stake`) and by how far `p` shares that house's faith (`faith_in`); where `p`'s takes no side in that quarrel, mildly by the worst that house's ambitions are to it, and the house's own creed by that worst itself. A quarrel `p` has taken no side in (`Person.sides`) gives no side at all, and leaves their faith. WHERE THEIR HOUSE GIVES THEM NO SIDE IN ITS QUARREL, THEIR OWN WORD DOES: one they have given for another side
    (`_own_sides`) weighs as a strong side; and with no word of their own either, a foreign power's aim to take the realm or part of it weighs mildly against it for everyone of a house of the realm,
    since to care nothing for a quarrel is no reason to help. Half as much for one who holds no post. `0.0` for
    what they lean to, for their own house's, and for terms that are no cause. A weight: somebody with reason enough still signs. [ASSUMPTION; Jordan to correct: faith counts as much as a strong side]"""
    goal = _goals.goal(terms, fx) if isinstance(terms, str) else None
    house = org_faction(goal.org_kind, goal.org) if goal is not None else FACTION_BY_PROP.get(terms)
    mine = _member_of(p)
    if house is None or house in mine and (goal is None or goal.axis is None or _stake(p, mine, goal)[0][0] >= 0):      # ED-FA-0175: nor is their own house's aim nothing to one who takes the other side in it
        return 0.0
    sides = {s: fx.get(f"side_{s}") for s in ("strong", "mild")}

    def open_(g) -> bool:
        return g.axis is not None and p.sides.get(g.axis[0], "") is None
    theirs = min((sign * sides[strength] for g in _goals.world_rows(fx) if org_faction(g.org_kind, g.org) == house and not open_(g) for sign, strength in (_stake(p, mine, g)[0],)), default=0.0)
    sign, strength = (0, "mild") if goal is None else _stake(p, mine, goal)[0]
    side = 0.0 if goal is not None and open_(goal) else sign * sides[strength] if sign else theirs if goal is None else min(0.0, theirs) * sides["mild"]
    if goal is not None and goal.axis is not None and (not sign or open_(goal)):
        own = once_as_they_stand(p, ("own_sides", fx), lambda: _own_sides(p, fx)).get(goal.axis[0])
        if own:
            side = -sides["strong"] if own - {goal.axis[1]} else 0.0
        elif goal.deeds == "take" and house in FOREIGN_CAST and mine:
            side = -sides["mild"]
    return max(0.0, -(side + faith_in(p, house, fx))) * fx.get("ambition_steps" if office_factions(p) else "ambition_steps_member")


class RegardParts(NamedTuple):
    """THE ADDENDS OF `regard`, in its addition order (nine): `stored` (his own stance rows), `judged` and `told` (`deeds_judged`'s first two halves, each
    at its own gain), `sentenced` (its third, B27.04, at `sentence_gain`: the sentences he holds of the referent) and `heritage` (the caste estimate).
    `regard` is their sum, `(((((((stored + judged) + told) + sentenced) + dues) + harmed) + own) + cause) + heritage` (`dues`, B38.07: `-dues_valence x dues_unmet`), and nothing else; `sentenced` and `dues` follow in the tuple so a four-addend reader is unmoved."""
    stored: float
    judged: float
    told: float
    heritage: float
    sentenced: float = 0.0     # B27.04: `sentence_gain x sentenced_deeds`, added after `told` where non-zero (the control reads 0.0 and adds nothing)
    dues: float = 0.0          # B38.07: `-dues_valence x dues_unmet`, added after `sentenced` where non-zero (the control reads 0.0 and adds nothing)
    harmed: float = 0.0        # ED-IN-0606: what the referent's harms to `p` and theirs cost them (`_harms`)
    own: float = 0.0           # ED-IN-0606: how much the referent is `p`'s own (`own_worth`)
    cause: float = 0.0         # ED-IN-0606: what the referent did for or against what `p`'s house wants (`_cause`)


def dues_unmet(p: Person, x: str, window: int) -> int:
    """HOW MANY OF `p`'S OWN DUES LAPSED UNMET AT `x`'S DOOR, INSIDE THE ESTIMATE WINDOW (B38.07): his own `oblige` edges (`p.tenures`, an oath he swore, not
    an `imposed` sentence) that carry a `term` and ended at or after it (`until >= term.matures_at`: MATTER's closure; a `release` ends an edge before its term
    and is his own act, not a due unmet) with `until` inside the last `window` seasons (anchored on the newest claim his ledger holds, as `recent_claims`
    is), whose seat he BELIEVED `x` held when it lapsed (`believed_holder` at `until`), LESS one lapse for each newer `oblige` edge of his to the same seat that
    is live or was ended by his own `release` before its term (the tie renewed; an ended edge with no term is no release: each renewal nets the latest lapse before it, whoever the seat's holder was believed to be: the source's own test, two lapses and one renewal count one, fixes the pairing, and `until >= matures_at` reads a release made on the due tick as a lapse, as the source's does). Never below 0. 0 for a seat he holds no such
    belief of: a man who does not know who failed him blames no one. Person-side, own state and own ledger only (AX-2); nothing is stored.
    [ASSUMPTION; medium; Jordan to correct; revert: count every lapse.]"""
    by_seat: dict = {}
    for t in p.tenures:
        if t.sworn:                                        # `Tenure.sworn`: an oath; a sentence is none, nor (B28.03) an obedience -- a writ's term running out is the order honoured, not a due unmet
            by_seat.setdefault(t.object, []).append(t)
    if not by_seat:
        return 0                                           # no oath of his own: nothing to lapse, and no ledger scan
    newest = _window_anchor(p.ledger, window)
    count = 0
    for seat, edges in by_seat.items():
        events = []                                        # (tick, order, kind, edge): at a shared tick a lapse is read before the edge that renews it
        for t in edges:
            events.append((t.since, 1, "open", t))
            if t.until is not None and t.term is not None and t.until >= t.term.matures_at and newest - t.until < window:
                events.append((t.until, 0, "lapse", t))
        lapses: list = []
        for _, _, what, t in sorted(events, key=lambda e: (e[0], e[1])):
            if what == "lapse":
                lapses.append(t)
            elif lapses and (t.until is None or (t.term is not None and t.until < t.term.matures_at)):
                lapses.pop()                               # a live or released edge renews the tie: it nets the latest lapse before it
        count += sum(1 for t in lapses if believed_holder(p, seat, t.until) == x)
    return count


def regard_parts(p: Person, referent: str, fx=None) -> RegardParts:
    """THE ADDENDS OF `regard`, which is their sum (`regard`'s docstring has the formula and the controls; this is its one owner, `CLAUDE.md` §8).
    With no `fx` every addend but `stored` is `0.0`; with the gains at 0, `judged`, `told` and `harmed` are; a `heritage_gain` of 0 makes `heritage`
    `0.0` and reads none. Worked out once for a referent and kept while `p` stands as they did (`_judgements`)."""
    if fx is None:
        return RegardParts(stance_toward(p, referent) + kept_opinion(p, referent), 0.0, 0.0, 0.0)
    return once_as_they_stand(p, (referent, fx), lambda: _regard_parts(p, referent, fx))


def _regard_parts(p: Person, referent: str, fx) -> RegardParts:
    """`regard_parts`, worked out."""
    stored = stance_toward(p, referent) + kept_opinion(p, referent)
    jg = float(fx.get("judged_gain"))
    tg = float(fx.get("told_valence_gain"))
    if not (jg >= 0 and tg >= 0):
        raise ValueError(f"judged_gain {jg} / told_valence_gain {tg} must be >= 0 (H-192/H-193)")
    sg = float(fx.get("sentence_gain"))
    if sg < 0:
        raise ValueError(f"sentence_gain {sg} must be >= 0 (H-694)")
    judged = told = sentenced = harmed = cause = 0.0
    if jg or tg or sg:
        unit = fx.get("regard_unit")
        if unit not in REGARD_UNITS:
            raise ValueError(f"regard_unit {unit!r} is not in rosters.yaml: regard_units {sorted(REGARD_UNITS)} (H-470)")
        args = (p, referent, fx.get("scar_weight_shift"), fx.get("sworn_bond"), fx.get("scar_hold"), fx.get("scar_primary_mass"), fx.get("kin_bond"), fx.get("impeachment_gain"))
        if jg or tg:
            raw_judged, raw_told = (deeds_judged_steps if unit == "stance" else deeds_judged)(*args)
            judged, told = jg * raw_judged, tg * raw_told
            seen, heard = _harms(p, referent)
            harmed = (seen if jg else 0.0) + (heard if tg else 0.0)
            cause = _cause(p, referent, fx)
        if sg:
            sentenced = sg * sentenced_deeds(p, referent, fx.get("regard_gain"))
    dv = float(fx.get("dues_valence"))
    if dv < 0:
        raise ValueError(f"dues_valence {dv} must be >= 0 (B38.07)")
    dues = 0.0 - dv * dues_unmet(p, referent, fx.get("estimate_window_seasons")) if dv else 0.0     # `0.0 -`, not `-`: no lapse reads 0.0, never -0.0
    # v11 CR-31: what a believed descent costs, `heritage_regard`, at its own gain (0 reads nothing: the control)
    return RegardParts(stored, judged, told, heritage_regard(p, referent, fx), sentenced, dues, harmed, own_worth(p, referent), cause)


def regard(p: Person, referent: str, fx=None) -> float:
    """HOW `p` REGARDS `referent`, computed when read and never written (telling workplan §1's
    spine):

        regard = stance_toward(p, x) + judged_gain · judged + told_valence_gain · told
                 + sentence_gain · sentenced - dues_valence · dues_unmet(p, x) + heritage_regard(p, x)
                 + harms (`_harms`: what x's deeds did to p and theirs) + own_worth(p, x)
                 + cause (`_cause`: what x's deeds did for or against the ambitions p's house has a side in)

    the stored half (`stance_toward`, the person's own stance rows, plus `kept_opinion`, what forgotten deeds still give) plus `deeds_judged`'s two
    halves (v9 IN-18 `G1`) plus the sentences he holds of `x` (B27.04, `sentenced_deeds`, at `sentence_gain`, shipped 1.0) plus the dues unmet at his door (B38.07, `dues_unmet`, at `dues_valence`, shipped 2.0) plus the caste estimate (v11 CR-31,
    `heritage_regard`, at `heritage_gain`). With no `fx`, or with every gain 0 -- the CONTROL (the first two ship live at 0.5,
    `H-192`/`H-193`) -- it is the stored half and, with `fx`, `own_worth`, and weighs no deed. ⚠ `judged_gain` IS NOT
    `regard_gain`: the shape row spells `regard_gain · judged`, but `regard_gain` is `teller_weight`'s
    relation gain (`H-179`, shipped 0.5), and zeroing it for G1's control would move every told
    claim's weight -- two decisions on one fixture, `H-121`'s defect. A second name for one sum is
    deliberate: `queries/person_q.py::teller_weight` asks for REGARD, so when the gains move, the
    reader does not.
    THE SUM OF `regard_parts`, left to right (B10.55): the addends live there once, so the split a player's surface or the chronicle reads
    cannot disagree with the number a choice scores."""
    stored, judged, told, h, sentenced, dues, harmed, own, cause = regard_parts(p, referent, fx)
    total = stored + judged + told
    total += sentenced
    total += dues
    total += harmed
    total += own
    total += cause
    return total + h if h else total


# ---------------------------------------------------------------------------
# ED-FA-0144 to 0149, 0172: FEAR AND RESPECT, beside liking (`regard`). Worked out when asked, from `p`'s own memory and beliefs (AX-2); nothing of them is stored.
# ---------------------------------------------------------------------------
if unheard := {k for row in (*FEAR_PROOFS.values(), DEED_SHOWS) for kinds in row.values() for k in kinds} - _verbs.EVENT_KINDS:
    raise Unspecified(f"`rosters.yaml: fear_and_respect` names {sorted(unheard)!r}, which no act brings about", "rosters.yaml -- fear_and_respect", needs="event kinds", law="ED-FA-0172 -- a feeling read off a deed nobody can do is never felt")


class Fear(NamedTuple):
    """`worth`, in steps of feeling, never below 0; and `of`, what would be lost: `post`, `freedom`, `town`, `hand`, or `""`."""
    worth: float
    of: str


class Respect(NamedTuple):
    """What is due to their `place`, what their deeds have `shown`, and their `manner`, in steps of feeling. Their sum may be below 0: contempt."""
    place: float
    shown: float
    manner: float


def _looks(p: Person, x: str, what: str) -> Optional[float]:
    """HOW FAR `x`'S PRESENCE OR MANNERS (`what`) STRUCK `p` ABOVE OR BELOW THE MIDDLING, -1 to 1, by the newest `p` saw of them, or `None`: never met."""
    seen = _filed(p.ledger).met.get(x)
    at = None if seen is None else next((SEEN_WORDS[what].index(m) for m in seen.value.marks if m in SEEN_WORDS[what]), None)
    return None if at is None else 2.0 * at / (len(SEEN_WORDS[what]) - 1) - 1.0


def _each_deed(p: Person, x: str) -> dict:
    """`{(kind, whom it was done to): the claims of it}`: what `p` knows `x` did, each once; a wound taken in a duel accepted shows nothing."""
    filed, out = _filed(p.ledger), {}
    for c in attributed_deeds(p.ledger, x):
        if not _duel_hurt(c, filed):
            out.setdefault((c.predicate, _done_to(c)), []).append(c)
    return out


def duties_known(p: Person) -> dict:
    """ED-IN-0647: `{who: {(kind, what): the claims of it}}`, HOW EACH DID THEIR DUTY, as `p` knows it: a town kept very well or badly, a season at a time, by the lord the news names; and an order carried out or refused, by the one the paper `p` has read was sent to.
    The claim's subject is the town or the paper, so `attributed_deeds` lays none of these to anybody but a refusal."""
    def read() -> dict:
        filed, out = _filed(p.ledger), {}
        for c in filed.duty_news:
            kept = _KEPT.get(c.predicate)
            who, what = (c.value, (c.subject, c.seen_at[0])) if kept else (_sent_to(c.subject, filed) if is_order(p.ledger, c.subject) else None, c.subject)
            if who is not None:
                out.setdefault(who, {}).setdefault((kept or c.predicate, what), []).append(c)
        for duties in out.values():
            for paper in [what for kind, what in duties if kind == COMPLIANCE_WITHHELD]:
                duties.pop((COMPLIANCE_GIVEN, paper), None)      # promised, and then not done
        return out
    return once_as_they_stand(p, "duties known", read)


def place_due(seat: str) -> float:
    """WHAT IS DUE TO WHOEVER SITS IN `seat`, in steps: so much for each rung it stands above a town. A seat that gives no orders counts half its rungs, and the head of a power whose reach is the realm stands with the realm."""
    row = SEAT_ROW_BY_ID.get(seat)
    if row is None:
        return 0.0
    above = (len(RUNG_KINDS) - 1 if seat in HEAD_SEATS and "realm" in (row.get("scope") or {}) else seat_rank(seat)) - RUNG_KINDS.index("settlement")
    if not ORDERING_ACTS & set(row["remit_acts"]):
        above = above // 2 or above / 2
    return FEELING_WORTH["rung_step"] * max(0, above)


def posts_of(p: Person) -> tuple:
    """The seats `p` sits in."""
    return tuple(t.object for t in p.tenures if t.live and t.kind == "hold" and t.object in SEAT_ROW_BY_ID)


def own_place(p: Person) -> float:
    """What is due to the highest seat `p` sits in."""
    return max(map(place_due, posts_of(p)), default=0.0)


def seats_thought_of(p: Person, x: str) -> tuple:
    """THE SEATS `p` TAKES `x` TO SIT IN (`thought_to_hold`); `x` may be a seat itself, whose holder `p` does not know: then that seat alone."""
    if x in SEAT_ROW_BY_ID:
        return (x,)
    held = once_as_they_stand(p, "seats thought of", lambda: {s: thought_to_hold(p, s) for s in SEAT_ROW_BY_ID})
    return tuple(s for s, h in held.items() if h == x)


def _let_go(p: Person, x: str) -> int:
    """HOW MANY REFUSALS OF AN ORDER OF `x`'S `p` KNOWS WERE LET GO: nothing `x` did to the one who refused has come to `p`'s ears since, and a season has gone by. An offer turned down is none."""
    filed = _filed(p.ledger)
    now = max((c.when for c in p.ledger), default=0)
    struck = [(_done_to(c), (c.when, c.lap)) for c in attributed_deeds(p.ledger, x) if any(c.predicate in row["done"] for row in FEAR_PROOFS.values())]
    gone = {(c.subject, man) for c in filed.refusals if c.when < now and (man := order_refuser(c, filed)) not in (None, x) and is_order(p.ledger, c.subject) and x in (giver_seen(p.ledger, c.subject), giver_named(p.ledger, c.subject))
            and not any(who == man and at >= (c.when, c.lap) for who, at in struck)}
    return len(gone)


def fear(p: Person, x: str, fx, over: tuple = ()) -> Fear:
    """WHAT IT WOULD COST `p` TO CROSS `x`: the worst `x` could do to them x how likely `x` seems to do it x `p`'s own will x `x`'s presence, once `p` has met them.
    The worst is the dearest of: `p`'s post or freedom, where `x` sits, as `p` believes, in a seat that may take it (`over`: `((seat, "post" | "freedom"), ...)`, `world_q.seats_over_person`); a town `p` rules, where `x` leads another power; and `p`'s body, where `x`
    is known to have hurt somebody by their own hand. Priced as harms are (`harm_grades` x `own_worth`), a town by `theirs_worth`.
    How likely is how often `x` is known to have done such a thing, to anybody, of the times they did it or it came to nothing (a refusal let go among these), beside a first guess. Somebody `p` truly believes dead is not feared."""
    if x == p.id or believed_dead(p, x, fx):
        return Fear(0.0, "")
    deeds, seats, own = _each_deed(p, x), set(seats_thought_of(p, x)), OWN_WORTH["self"]
    worst = [(HARM_GRADES[FEAR_TAKES[what]] * own, what) for seat, what in over if seat in seats]
    if not worst and any(s in HEAD_SEATS or SEAT_ROW_BY_ID[s]["post"] == "Lord" for s in posts_of(p)) and any(s in HEAD_SEATS and org_faction("seat", s) not in office_factions(p) for s in seats):
        worst.append((THEIRS_WORTH["town"], "town"))
    worst += [(HARM_GRADES[kind] * own, "hand") for kind, _ in deeds if kind in FEAR_PROOFS["hand"]["done"]]
    if not worst:
        return Fear(0.0, "")
    cost, of = max(worst, key=lambda w: (w[0], w[1] == "post", w[1]))
    did, naught = (sum(kind in FEAR_PROOFS[of][side] for kind, _ in deeds) for side in ("done", "naught"))
    likely = (FEELING_WORTH["guess_done"] + did) / (FEELING_WORTH["guess_of"] + did + naught + _let_go(p, x))
    will = _judgement_factor(p, _judgement_rows("fear"), fx)
    bearing = _looks(p, x, "bearing")
    return Fear(cost * likely * (1.0 if will is None else max(0.0, will)) * (1.0 if bearing is None else 1.0 + FEELING_WORTH["bearing_gain"] * bearing), of)


_REACH = roster_map("witness_channels", "event_reach")
#: What is told to the whole realm, by `rosters.yaml: witness_channels`' `event_reach` (`epistemic.EVENT_REACH` reads the same rows).
ANNOUNCED = frozenset({k for stratum, reach in _REACH.get("from_stratum", {}).items() if reach == "realm" for row in _verbs.VERB_TABLE.values() if row.stratum == stratum for k in row.emits}
                      | {k for k, reach in _REACH.items() if reach == "realm"})


def _public_news(p: Person, x: str, whom: Optional[str], claims) -> bool:
    """Does `p` have these `claims` of a deed of `x`'s to `whom` only from news told to the whole realm, `x` being no officer of a house of `p`'s, nor `whom` `p` or anybody of theirs? Then it shows `p` nothing of `x`."""
    return whom != p.id and all(c.predicate in ANNOUNCED and c.source == "told_by" and not c.chain for c in claims) and x not in once_as_they_stand(p, "own officers", lambda: officers_named(p, _houses(p))) and not (whom and own_by(p, whom)[0])


def marks_shown(p: Person, x: str, dismissals: bool = True) -> dict:
    """`{(kind, what or whom): (what it shows of `x`, the claims of it)}`, above 0 to their credit: every deed and duty of `x`'s that `p` knows of and that shows something (`rosters.yaml: fear_and_respect`, `shows`, `small`).
    A dismissal shows what `p` knows of the one dismissed: to their credit where that one neglected their duty or broke their word, against them where `p` knows nothing of the kind."""
    results = max(-1.0, min(1.0, FEELING_WORTH["results_gain"] * projected_axes(p).get("deontological_instrumental", 0.0)))
    out = {}
    known = {k: claims for k, claims in _each_deed(p, x).items() if k[0] not in ORDER_ANSWERS and not (k[0] in DEED_SHOWS["owed"] and k[1] is None or k[1] == p.id and k[0] in HARM_GRADES) and not _public_news(p, x, k[1], claims)}
    done: dict = {}
    for (kind, whom), claims in known.items():
        for c in claims:      # a small thing done to nobody in particular is a new one each season
            done.setdefault((kind, c.seen_at[0] if whom is None and kind in DEED_SMALL else whom), []).append(c)
    for (kind, what), claims in {**done, **duties_known(p).get(x, {})}.items():
        mark = 1.0 if kind in DEED_SHOWS["good"] else -1.0 if kind in DEED_SHOWS["bad"] else results if kind in DEED_SHOWS["bold"] else 0.0
        if kind == FEAR_TAKES["post"] and dismissals:
            mark = FEELING_WORTH["deserved"] if what is not None and any(k in DEED_SHOWS["neglect"] for k, _what in marks_shown(p, what, False)) else 0.0 - FEELING_WORTH["undeserved"]
        if mark:
            out[kind, what] = mark * DEED_SMALL.get(kind, 1.0), claims
    return out


def rests_on(p: Person, x: str, fx, over: tuple = ()) -> dict:
    """`{"fear": claims, "respect": claims}`: the deeds and duties of `x`'s in `p`'s memory that `fear` and `respect` count, beside what `x` sits in, how `x` struck them, and any refusal `x` let go."""
    proofs = {k for kinds in FEAR_PROOFS.get(fear(p, x, fx, over).of, {}).values() for k in kinds}
    return {"fear": tuple(c for (kind, _whom), claims in _each_deed(p, x).items() if kind in proofs for c in claims), "respect": tuple(c for _mark, claims in marks_shown(p, x).values() for c in claims)}


def respect(p: Person, x: str) -> Respect:
    """WHAT `p` HOLDS `x` IN: what is due to the highest seat `p` believes them to sit in, what the deeds `p` knows of have shown of them, and their manners, once `p` has met them.
    A deed is one mark for its kind and each one it touched, whoever it was done for; a harm to `p` themself is weighed in liking and not again here. Whoever believes people equal gives less to place and more to deeds."""
    axes = projected_axes(p)
    equal = max(-1.0, min(1.0, FEELING_WORTH["equal_gain"] * axes.get("hierarchical_equal", 0.0)))
    marks = [m for _k, (m, _claims) in sorted(marks_shown(p, x).items(), key=lambda kv: str(kv[0]))]
    good, bad = ltr_sum(m for m in marks if m > 0), 0.0 - ltr_sum(m for m in marks if m < 0)
    shown = FEELING_WORTH["shown_most"] * (good - bad) / (good + bad + FEELING_WORTH["marks_of"])
    return Respect(max(map(place_due, seats_thought_of(p, x)), default=0.0) * (1.0 - equal), shown * (1.0 + equal), FEELING_WORTH["manner_step"] * (_looks(p, x, "manners") or 0.0))


# B10.55: THE CLAIMS A PERSON HOLDS OF A PERSON'S BOND TO HIM, `Claim(subject=<that person>, predicate=BOND_STEM + <ground>, value=True)`: his own
# knowledge of what the other is to him. B10.62's `boot/realm.py::seed_relations` deposits one for each authored relation (the rows `cast.relations_of` reads author one).
BOND_STEM = "bond:"


# The claim a person holds about another's skill: `Claim(subject=<that person>, predicate=CAPABILITY_CLAIM + <the skill>,
# value=<the rank he believes>)`, unknown where he holds none. ED-FA-0158: laid down as the world is made (`boot/realm.py::seed_skill_knowledge`), by seeing work done very well or badly
# (`loop/witness.py::_skill_shown`), and by telling, as any claim; nobody lies about one yet (`lie_said_of` takes the cells a verb asks). This is the reading, not the writer. Its readers -- `seam/wrappers/sigma.py` (the opposition of a
# contest, and whom a speaker pictures), `seam/wrappers/mass_battle.py` and `decision/choose.py::score_terms`' `fit` term (B04.22) -- all call the one function below.
CAPABILITY_CLAIM = "capability:"


def believed_capability(p: Person, other: str, capability: str, tick: int = 0, decay: int = 0):
    """WHAT `p` BELIEVES `other`'s SCORE IN `capability` IS, from his OWN ledger alone: the value of his latest claim
    about `other` at `CAPABILITY_CLAIM + capability` (latest by `(when, lap, confidence)`), else `None` -- unknown, never a
    figure. Person-side (AX-2): it reads `p`'s ledger and nothing else. `tick` and `decay` are the reader's (`LedgerReader`'s):
    two claims of one `(when, lap)` are ranked by the confidence each is held at now."""
    return _latest_claim(p, other, CAPABILITY_CLAIM + capability, tick, decay)


def skill_as_known(roll: float, rank: int, chance: float) -> int:
    """WHAT SOMEBODY CLOSE TAKES A SKILL OF `rank` TO BE (ED-FA-0158): that, or one off either way by `chance`; `roll` is their own draw, 0 to 1. Somebody known to have a skill at all is never taken to have none."""
    return rank if roll >= chance else max(1, rank - 1) if roll < chance / 2 else rank + 1


# B14.24: THE CLAIMS A PERSON HOLDS ABOUT ANOTHER'S ARMS AND WOUNDS, the capability claim's own shape (`Claim(subject=<that person>,
# predicate=<stem> + <key>, value=<what he believes>)`), a READING: NOTHING DEPOSITS ONE TODAY (the told, seen and inferred
# channels carry neither), so `believed_kit` and `believed_body` answer `None` for every person in a built realm until a depositor exists.
# `KIT_CLAIM + <a Combatant field>` (`weapon`, `armor`; `engine/substrate/combat_kit.py::FIELDS`) holds the key he believes the person carries
# in that field; `BODY_CLAIM` holds the condition (the `Person.body` scale) he believes the person is at. Both readers are `believed_capability`'s.
KIT_CLAIM = "kit:"
BODY_CLAIM = "condition:body"


def latest_claim(p: Person, other: str, predicate: str, tick: int = 0, decay: int = 0) -> Optional[Claim]:
    """`p`'s latest claim about `other` at `predicate` (latest by `(when, lap, present confidence)`), else `None`; `p`'s ledger alone."""
    held = _filed(p.ledger).cell(other, predicate)
    return max(held, key=lambda c: (c.when, c.lap, present_confidence(c.confidence, c.when, tick, decay))) if held else None


def _latest_claim(p: Person, other: str, predicate: str, tick: int = 0, decay: int = 0):
    """The value of `p`'s latest claim about `other` at `predicate` (`latest_claim`), else `None`; `p`'s ledger alone."""
    held = latest_claim(p, other, predicate, tick, decay)
    return held.value if held is not None else None


def believed_kit(p: Person, other: str, field: str, tick: int = 0, decay: int = 0):
    """The key `p` believes `other` carries in the Combatant `field` (`weapon` or `armor`), from his OWN ledger alone: the value of his latest claim
    at `KIT_CLAIM + field`, else `None` -- unknown, never a figure. Person-side (AX-2)."""
    return _latest_claim(p, other, KIT_CLAIM + field, tick, decay)


def believed_body(p: Person, other: str, tick: int = 0, decay: int = 0):
    """The condition `p` believes `other`'s body is at, from his OWN ledger alone: the value of his latest `BODY_CLAIM` about `other`, else `None`.
    Person-side (AX-2)."""
    return _latest_claim(p, other, BODY_CLAIM, tick, decay)


# B20.13 (RES §5 with SCN §F): THE CLAIMS A PERSON HOLDS ABOUT A PLACE'S DEFENCE, the kit claim's own shape (`Claim(subject=<the place's rung id>,
# predicate=<stem>, value=<what he believes>)`) and, like it, a READING: whoever sees a town learns about how many men would defend it (`world_q.numbers_shown`, ED-SE-0124) and holds it as `STRENGTH_CLAIM`, a whole number of MEN;
# nothing deposits the other, so `believed_walls` answers `None` for every person in a built realm until a depositor exists: `WALLS_CLAIM` holds the fortification he believes it has, in [0, 1] (`world_q.fortification_of`'s scale).
STRENGTH_CLAIM = "strength:defenders"
WALLS_CLAIM = "walls:fortification"


def believed_strength(p: Person, place: str, tick: int = 0, decay: int = 0) -> Optional[int]:
    """The men `p` believes the defenders of `place` field, from his OWN ledger alone: his latest `STRENGTH_CLAIM` about it as a whole number, else
    `None` -- unknown, never the world's figure and never a guess. A value that is not a number (a bool is none) or is below 0 is no figure.
    Person-side (AX-2)."""
    said = _latest_claim(p, place, STRENGTH_CLAIM, tick, decay)
    return int(said) if isinstance(said, (int, float)) and not isinstance(said, bool) and said >= 0 else None


def believed_walls(p: Person, place: str, tick: int = 0, decay: int = 0) -> Optional[float]:
    """The fortification `p` believes `place` has (in [0, 1]), from his OWN ledger alone: his latest `WALLS_CLAIM` about it, else `None`. A value
    outside [0, 1] or not a number is no figure. Person-side (AX-2)."""
    said = _latest_claim(p, place, WALLS_CLAIM, tick, decay)
    return float(said) if isinstance(said, (int, float)) and not isinstance(said, bool) and 0.0 <= said <= 1.0 else None


def has_seen(p: Person, other: str) -> bool:
    """Has `p` SEEN `other`: does his ledger hold an untold `seen` claim whose `who` is `other` (`heritage_regard` reads the same deposit)? The
    reading of a person he has laid eyes on; a person known only by report or not at all is not seen. Person-side (AX-2)."""
    return any(c.predicate == SEEN_PREDICATE and not c.chain and getattr(c.value, "who", None) == other for c in p.ledger)


def refused_before(p: Person, kinds: tuple, subject: str, tick: int = 0, decay: int = 0) -> int:
    """THE PRESENT CONFIDENCE (`0..confidence_default`) OF THE NEWEST CLAIM IN WHICH `p` WAS HIMSELF REFUSED THIS OPPORTUNITY, else `0`.

    The claim is one `p` holds firsthand in his OWN ledger -- untold, `doer == p.id` -- whose predicate is in `kinds` (the verb row's
    `emits_on_refusal`) and whose subject is `subject`. The newest is the greatest `(when, lap, present confidence)`, the order
    `_latest_claim` ranks by. It is `0` when there is none, or when `p` holds ANY claim about `subject` NEWER than it by `(when, lap)`: news of the
    subject supersedes the memory, the thing may have changed. A claim at the refusal's own `(when, lap)` is not newer (the refusal's own
    deposits share it).

    ⚠ IT TAKES THE PERSON, NOT A LEDGER AND A HOLDER: the holder cannot differ from the asker (AX-2; `04` §B.2's own-ledger carve-out), and no
    World is read. Confidence is read through `state/ledgers.py::present_confidence` at the `tick` and `decay` given -- the one owner of fading
    -- never the stored deposit value; with neither given (a hand-built ledger) the stored value is read, as `LedgerReader` does."""
    newest = refusal_memory_claim(p, kinds, subject, tick, decay)
    return 0 if newest is None else present_confidence(newest.confidence, newest.when, tick, decay)


def refusal_memory_claim(p: Person, kinds: tuple, subject: str, tick: int = 0, decay: int = 0) -> Optional[Claim]:
    """THE CLAIM `refused_before` READS: the newest firsthand, untold claim of `p`'s own ledger (`doer == p.id`) whose predicate is in `kinds` and whose subject is
    `subject`, by `(when, lap, present confidence)`; `None` when there is none or when `p` holds any claim about `subject` newer than it by `(when, lap)`. The one
    owner of the selection, so `explain` names the claim a score's refusal factor was read from and cannot name another."""
    refused = [c for c in _filed(p.ledger).subjects.get(subject, ()) if c.predicate in kinds and c.doer == p.id and c.firsthand]
    if not refused:
        return None
    newest = max(refused, key=lambda c: (c.when, c.lap, present_confidence(c.confidence, c.when, tick, decay)))
    if news_since(p, subject, newest.when, newest.lap):
        return None
    return newest


def news_since(p: Person, subject: str, when: int, lap: int, *, at_or_after: bool = False, ignore: tuple = (), others_only: bool = False) -> bool:
    """WHETHER `p`'S LEDGER HOLDS A CLAIM ABOUT `subject` NEWER THAN `(when, lap)`. THE ONE OWNER of "news of the subject": it supersedes a refusal memory
    (`refusal_memory_claim`, the ranking factor: strictly newer, a refusal's own deposits share its `(when, lap)`) and lifts a refusal's bar on a retry
    (`loop/deliberate.py::_closed_by_refusal`: `at_or_after`, with the refusal's own kinds in `ignore`, because a refusal can TEACH its actor about an
    operand in the lap it is made, and that is what makes a retry worth trying).
    `others_only` (v17 M.D3, a no from the person he went to): what he did himself (`Claim.doer`) or worked out for himself is no news."""
    return any(((c.when, c.lap) >= (when, lap) if at_or_after else (c.when, c.lap) > (when, lap))
               and c.predicate not in ignore and not (others_only and (c.doer == p.id or str(c.predicate).startswith(_verbs.CONCLUDED_STEM + ":"))) for c in _filed(p.ledger).subjects.get(subject, ()))


def conviction_stand(p: Person, affiliation: str) -> float:
    """HOW FAR `p` STANDS FOR (+1) OR AGAINST (-1) ONE AFFILIATION, on `[-1, +1]`: `p.conviction[affiliation]`
    centred on the affiliation scale's midpoint and scaled by its half-range, `(v - mid) / half`. An ABSENT key
    is 0 -- never considered, which is not held, and stands neither way -- while a STORED 0 is a considered
    rejection and reads `-1`, the farthest the scale goes (v9 IN-63; `conviction_map`). Person-side (AX-2)."""
    v = (p.conviction or {}).get(affiliation)
    if v is None:
        return 0.0
    half = (AFFILIATION_CEILING - AFFILIATION_FLOOR) / 2
    return (v - (AFFILIATION_FLOOR + half)) / half


def stands_for(p: Person, reading: str) -> tuple:
    """THE AFFILIATIONS `p` HOLDS, sorted by name, for every yes/no question (is he commensurate with another, does his own set
    strain, can this act scar him). `reading` is a member of `rosters.yaml: held_readings`, refused
    if it is not (never read as another): `stands` -- those he stands for, `conviction_stand(p, a) > 0`, so above the scale's midpoint
    (intensity 3 or more of 5; an absent key stands neither way, a stored 0 stands against); `any` -- the CONTROL, every key stored
    above zero, the reading before this function (`Fixtures.held_reading`'s shipped value). The one owner of what "holds" means,
    composed on `conviction_stand`, so no second threshold is written beside it; `world_q._held`, `broken_by`,
    `conviction_after_crisis` and `loop/resolve.py::_crisis_obstacle` ask it. The YES/NO readers only: `care` (here) and
    `seam/wrappers/sigma.py::_holds` read an intensity's MAGNITUDE and keep their own `> 0`. Person-side, no World (AX-2)."""
    require_member(reading, HELD_READINGS, f"held reading {reading!r} is not in the roster", "B38.01",
                   law="an unknown reading silently read as `any` would make the control and the live arm one")
    conviction = p.conviction or {}
    if reading == "any":
        return tuple(a for a in sorted(conviction) if conviction[a] > 0)
    return tuple(a for a in sorted(conviction) if conviction_stand(p, a) > 0)


def _descent_held_against(p: Person, q: str, descent: str, most: float, fx) -> float:
    """WHAT `p` HOLDS AGAINST SOMEBODY OF `descent` AS ONE OF THEIR PEOPLE, in stance steps, `most` at the most. Nothing against their own people, and nothing for a creed or for what they think of a
    government: one is a faith, the other indifference. Of a descent the caste holds down: `most`, where `p` is for keeping the caste (`side_on`). Of another power's people:
    `most`, where `p` has heard of a war between that power and their house in the last `estimate_window_seasons`; else the worst that another of that people, seen for such, has done `p` or theirs
    (`_harms`; what `q` did is weighed already)."""
    houses, power = _member_of(p), PEOPLE_OF.get(descent)
    if descent == p.heritage or power in houses:
        return 0.0
    if descent in HELD_LOW:
        return most if side_on(p, "caste", fx) == "keep" else 0.0
    if power is None:
        return 0.0
    if faction_prop_id(power) in foes_declared(p, houses, fx.get("estimate_window_seasons")):
        return most
    return min(most, max((0.0 - sum(_harms(p, x)) for x, (_when, theirs) in _filed(p.ledger).heritages.items() if theirs == descent and x not in (p.id, q)), default=0.0))


def heritage_regard(p: Person, q: str, fx) -> float:
    """WHAT `q`'S DESCENT COSTS THEM IN `p`'S EYES (v11 CR-31; ED-FA-0156), in stance steps at or below 0: `_descent_held_against`, at most `heritage_gain`. Descent is never a kindness. It is the
    descent `p` BELIEVES `q` to be of, never what `q` is (another's `Person.heritage` is world truth, read nowhere here): the one named in `p`'s NEWEST own untold `seen` claim of `q` that marks one (by
    `(when, lap)`, a later deposit winning a tie); `0.0` where there is none. At `heritage_gain` 0, the CONTROL, no ledger is read. `p`'s own ledger, tenures and descent only (AX-2).
    [ASSUMPTION; medium; Jordan to correct: that a member takes their house's side on the caste; that a war or a harm is cause enough]"""
    gain = float(fx.get("heritage_gain"))
    if not gain >= 0:                # `not >=`, so a NaN is refused too
        raise ValueError(f"heritage_gain {gain} must be >= 0 (H-358)")
    descent = _filed(p.ledger).heritages.get(q, (None,))[-1] if gain else None
    return 0.0 if descent is None else 0.0 - _descent_held_against(p, q, descent, gain, fx)


# ---------------------------------------------------------------------------
# v9 IN-23 (CARRY-STABILITY): LEGITIMACY AND STABILITY AS ONE PERSON'S OWN WINDOWED ESTIMATE.
# Ruling R7 (`references/design_rulings_2026-09-06.md`, reference): *"no magnitude carrier is admitted at
# any scale"*, and *"there is no single faction-legitimacy number ... a ruler can be wrong about their
# own standing"*. So neither is a field, a cache or a world-level sum: each is asked of ONE person's
# own stance rows and claims, and two persons holding different ledgers read different values.
# ---------------------------------------------------------------------------

#: THE DEED KINDS `stability` COUNTS AS UNREST AT ITS SUBJECT: the coercive kinds of
#: `rosters.yaml: standing_routes.kinds.dominance` (a death, a wound, a field won, a seizure of a rung
#: or a record, a requisition), read off that roster and listing no kind here. With the shortfall
#: claim's stem (`SHORTFALL_PREDICATE`) they are the whole of what `stability` reads.
UNREST_KINDS = DOMINANCE_KINDS


def recent_claims(ledger, window) -> list:
    """THE CLAIMS IN `ledger` FROM ITS HOLDER'S LAST `window` SEASONS, in ledger order: those whose
    `when` is less than `window` seasons before the NEWEST claim the ledger holds (so `window == 1` is
    the newest season alone). An empty ledger has no recent claims.

    ⚠ ANCHORED ON THE HOLDER'S NEWEST CLAIM, NOT ON THE CLOCK. `choose` receives no tick (S18.2: two
    scalars), and an estimate is recent only against what else its holder knows: a person who has
    heard nothing for seasons reads his last news as current, which is R7's *a ruler can be wrong
    about their own standing* in time as well as in content [ASSUMPTION; medium; Jordan to correct;
    revert: the caller passes `World.tick` as the anchor]. `window` is a whole number of seasons
    >= 1 (`Fixtures.estimate_window_seasons`, H-224); anything else raises."""
    recent, key = _filed(ledger).recent, (type(window), window)        # the type too: `True` is no window, and a dict reads it as 1
    if key not in recent:
        newest = _window_anchor(ledger, window)
        recent[key] = [c for c in ledger if newest - c.when < window]
    return recent[key]


def _window_anchor(ledger, window) -> int:
    """THE TICK AN ESTIMATE WINDOW IS COUNTED BACK FROM: the newest claim `ledger` holds (0 for none). The one owner of the window rule `recent_claims` and
    `dues_unmet` share; `window` is a whole number of seasons >= 1 (H-224), anything else raises."""
    if isinstance(window, bool) or not isinstance(window, int) or window < 1:
        raise ValueError(f"estimate window {window!r} is not a whole number of seasons >= 1 (H-224)")
    return _filed(ledger).newest


def prior_holders(ledger, seat: str, holder: str) -> tuple:
    """THE PERSONS WHOSE `hold` ON `seat` CLOSED BEFORE `holder`'S OPENED, IN `ledger`'S OWN `tenure.opened` / `tenure.closed` CLAIMS NAMING THE SEAT, newest
    first (B32.07). `holder`'s opening is the newest `(when, lap)` at which an `opening_kinds` claim of the seat and a claim of the same kind naming `holder` sit
    together (the pairing key `holders_named` reads); each person a `HOLD_CLOSE_KINDS` claim of the seat names at the same key or an older one (`confer` closes the incumbent at
    the key it opens the heir) is a prior holder, at the newest such key, once. A predecessor the holder of `ledger` never heard close is not named: the ledger is
    the whole of the read, never the world's Tenures. `()` for a holder whose opening `ledger` does not hold. Over-inclusive as `holders_named` is
    (a closing claim names every other subject of its Event). World-free."""
    opens = {(c.when, c.lap) for c in ledger if c.subject == seat and c.predicate in opening_kinds(seat)}
    opened = [(c.when, c.lap) for c in ledger
              if c.subject == holder and c.predicate in opening_kinds(seat) and (c.when, c.lap) in opens]
    if not opened:
        return ()
    at = max(opened)
    closes = sorted({(c.when, c.lap) for c in ledger if c.subject == seat and c.predicate in HOLD_CLOSE_KINDS and (c.when, c.lap) <= at}, reverse=True)
    out: list = []
    for key in closes:
        for who in sorted({c.subject for c in ledger if (c.when, c.lap) == key and c.predicate in HOLD_CLOSE_KINDS}):
            if who not in (seat, holder) and who not in out:
                out.append(who)
    return tuple(out)


def took_by_force(ledger, person: str, seat: str) -> bool:
    """DOES `ledger` HOLD A COERCIVE DEED OF `person`'S (`DOMINANCE_KINDS`, `rosters.yaml: standing_routes.kinds.dominance`) WHOSE SUBJECT IS `seat` (B32.07): the holder of
    `ledger` believes `person` seized it. Only the seat itself is read: the person side holds no map from a seat to its rung's id. World-free."""
    return any(c.predicate in DOMINANCE_KINDS and c.subject == seat for c in attributed_deeds(ledger, person))


def legitimacy(p: Person, holder: str, window, scar_shift: float = 0.0, hold: str = _CONTROL_SCAR_HOLD, mass: float = _CONTROL_SCAR_MASS,
               seat: Optional[str] = None, fx=None) -> float:
    """HOW `p` READS `holder`'s STANDING -- the legitimacy of a seat-holder as one person estimates it
    (R7: a Query over stance; v9 IN-23). Computed when read and never written:

        legitimacy = stance_toward(p, holder) + Σ deed_term(p, axis_w, c)
                     over c in attributed_deeds(recent_claims(p.ledger, window), holder)

    `p`'s own stance rows toward the holder (a stance row has no `when`, so the window does not cut
    it) plus what `p`'s own pursuits make of the holder's deeds `p` holds claims of from the window
    -- firsthand and told alike, because R7's channel is the news: legitimacy falls where the news of a deed has
    reached. A paired kind (`person.died`, `body.changed`) told with its hand counts as the claim that names its doer does
    (`deed_doer`; B11.22). Each deed is scored by its one owner (`deed_term`; `attributed_deeds` decides
    which claims are the holder's, the paired kinds through `seen.who`), so this is `regard`'s two
    halves read over the window at unit weight, not a second scoring of a deed. Which seat the holder
    holds is the CALLER's: `p` holds no claim of who sits where (`H-195`: no `held_by` claim), so
    `holder` is passed. Person-side, no World (AX-2)."""
    TRACE.query("legitimacy", "person")
    total = stance_toward(p, holder)
    deeds = attributed_deeds(recent_claims(p.ledger, window), holder)
    if not deeds:
        return total
    axis_w = projected_axes(p, scar_shift, hold=hold, mass=mass)
    for c in deeds:
        total += deed_term(p, axis_w, c)
    # B32.07: with a `seat` and `fx`, standing passes down the seat at `presumption_gain` per holder (`Fixtures.presumption_gain`, H-1221; 0, the control, adds nothing).
    # The earlier holders are `p`'s own reading (`prior_holders`); a holder `p` believes took the seat by force passes nothing from before him; their deeds are not windowed
    # (a claim's age is its own fade).
    g = float(fx.get("presumption_gain")) if (seat is not None and fx is not None) else 0.0
    if g:
        weight, successor = g, holder
        for prior in prior_holders(p.ledger, seat, holder):
            if took_by_force(p.ledger, successor, seat):
                break
            for c in attributed_deeds(p.ledger, prior):
                total += weight * deed_term(p, axis_w, c)
            weight, successor = weight * g, prior
    return total


def stability(p: Person, rung: str, window) -> int:
    """HOW STABLE `p` READS `rung` -- minus the number of signs of unrest `p` holds about it from the
    window (R7; v9 IN-23). `0` is *no unrest I know of*: a person who holds nothing about a place is
    owed nothing (`04_CODE_ARCHITECTURE.md` §C.11), and reads it as stable.

    A sign is a claim in `recent_claims(p.ledger, window)` whose SUBJECT is `rung` and that is either
      * a deed claim (`is_deed`) of an `UNREST_KINDS` kind: `person.died`, `body.changed`,
        `field.won`, `rung.seized`, `record.seized`, `requisition.taken` (the dominance roster's
        members at IN-23), or
      * word that it is short of bread (`is_dearth_claim`), `(rung, "shortfall:<kind>", units)` (`SHORTFALL_PREDICATE`, deposited by
        WITNESS from MATTER's larder write).
    Firsthand and told count alike, one each [ASSUMPTION; medium; Jordan to correct -- unweighted by
    confidence or by teller; one deed can count twice, but only where `loop/witness.py`'s `T5` guard
    lets a second copy in -- told first and seen after, or told from two different origins (a told
    copy of a deed already held firsthand, or of the same origin, is skipped at deposit); revert:
    grade each sign by `Claim.confidence`]. NOT read, though they exist: `tenure.closed` (it also closes a
    `contain`, so a person moving house would read as a fallen seat), `march.declared` (an intent, not
    yet coercion), and the `seen` claims (they carry a stratum, not a kind). Only claims whose subject
    IS the rung count: a person does not know what a rung contains (containment is the world's).
    Person-side, no World (AX-2)."""
    TRACE.query("stability", "person")
    return -len(unrest_signs(p, rung, window))


def is_dearth_claim(c) -> bool:
    """IS `c` WORD THAT A PLACE IS SHORT OF BREAD: a shortfall claim, or an Observation, of a grown kind (ED-SE-0122: a want of salt is news, and no hunger)?"""
    stem, _sep, kind = str(c.predicate).partition(":")
    return stem == SHORTFALL_PREDICATE and kind in GROWN_KINDS


def unrest_signs(p: Person, rung: str, window) -> tuple:
    """THE CLAIMS `stability` COUNTS, in ledger order (B38.75: a portent of unrest cites them): the claims in `recent_claims(p.ledger, window)` whose subject is `rung` and that
    are an `UNREST_KINDS` deed or a shortfall claim. `stability` is minus their number; the definition of a sign is `stability`'s docstring."""
    return tuple(c for c in recent_claims(p.ledger, window)
                 if c.subject == rung and (
                     (is_deed(c) and c.predicate in UNREST_KINDS)
                     or is_dearth_claim(c)))


def opinion_terms(p: Person, expected: dict, engaged: tuple, regarded: tuple, fx=None) -> tuple:
    """`(pursuit, affiliation, regard)`: THE THREE TERMS OF `p`'s OPINION OF A FACTION, each on `[-1, +1]`
    (v9 IN-70; RS-23, RS-24; ED-IN-0293 (6): *"a sympathy for a faction is an OPINION, computed at read
    from convictions and allegiances"*). One ladder per quantity (`CLAUDE.md` §0.06 S): every term is
    normalised by the owner that already normalises it, before the sum.

      * `pursuit` -- `data/pursuits.py::pursuit_cosine_axes` of `p`'s projected pursuits
        (`projected_axes`, the vector `world_q.attention_key`'s salience reads, at the same
        `scar_weight_shift`) against `to_axes(expected)`, the faction's expected pursuit map
        (`data/goals.py::expected`, IN-69's owner). Already a cosine. `None` -- a side with no
        direction -- reads `0.0`, the salience precedent.
      * `affiliation` -- the SUM, held within `[-1, +1]`, over the `(affiliation, sign)` pairs in `engaged` (the poles the
        faction's own goals engage, and the side each takes; the caller reads them), of
        `sign * intensity / AFFILIATION_CEILING`: `p`'s held intensity on that pole (a held 0 and an
        absent pole read alike, 0) over the spine's ceiling. `0.0` for no pole. A
        SUM, not a mean (v19 TWO STANDS): a power that stands for one faith and against its rival gives an opponent two reasons, not half of each; the clamp keeps the term on its range.
      * `regard` -- the mean, over the referents in `regarded` (the faction's head and the doers `p`'s
        own ledger names who are live members of it; the caller reads them, and membership is world truth), of `clamp(regard(p, x, fx) / STANCE_MAX,
        -1, 1)` -- `regard`, the one owner, normalised exactly as `queries/person_q.py::teller_weight`
        normalises it. Since B43.09 `world_q.opinion_of` may append the faction's own id (a stance row on it). `0.0` for nobody.

    PERSON-SIDE, NO WORLD (`04` §A.2: `person_q` reads a `PersonInterior` only): WHO the faction's head
    and members are, what it expects and which poles its goals engage are the caller's to read
    (`world_q.opinion_of`), and arrive here as plain values. Nothing is stored (A-29, T-a)."""
    shift = fx.get("scar_weight_shift") if fx is not None else 0.0
    hold, mass = (fx.get("scar_hold"), fx.get("scar_primary_mass")) if fx is not None else (_CONTROL_SCAR_HOLD, _CONTROL_SCAR_MASS)
    cosine = pursuit_cosine_axes(projected_axes(p, shift, hold=hold, mass=mass), to_axes(expected or {}))
    held = p.conviction or {}
    aff = max(-1.0, min(1.0, ltr_sum(sign * held.get(name, 0) / AFFILIATION_CEILING for name, sign in engaged)))
    reg = (ltr_sum(max(-1.0, min(1.0, regard(p, x, fx) / STANCE_MAX)) for x in regarded) / len(regarded)
           if regarded else 0.0)
    return (0.0 if cosine is None else cosine), aff, reg


OPINION_MAX = 3  # [JUSTIFIED: `opinion`'s own range, the SUM of `opinion_terms`' three terms each on [-1, +1] (pursuit, affiliation, regard) -- the bound its docstring states, named once for the reader that scales it to a unit (`sigma.py::_opinion_hostility_of`)]


def faith_in(p: Person, faction: Optional[str], fx=None) -> float:
    """HOW FAR `p`'S OWN FAITH STANDS WITH WHAT A HOUSE STANDS FOR, on `[-1, +1]`: `opinion_terms`' affiliation term alone; `0.0` for a house of no creed, and for none."""
    return opinion_terms(p, {}, _goals.engaged_poles(faction, fx), (), fx)[1] if faction is not None else 0.0


def stake_in(p: Person, body: str, sworn, fx=None) -> bool:
    """HAS `p`, `sworn` TO THOSE HOUSES OR TO NONE, A STAKE GRAVE ENOUGH TO BELONG TO `body` IN SECRET (ED-IN-0660): they stand for its faith (`conviction_stand`, so a faint sympathy is none), kin of theirs are known to
    belong, or they think ill of whoever heads their own house, which is how a wrong done them by it is read today. Liking whoever belongs is none. Own faith, ties and ledger. [ASSUMPTION; Jordan to correct]"""
    stand = ltr_sum(sign * conviction_stand(p, a) for a, sign in _goals.engaged_poles(FACTION_BY_PROP.get(body), fx))
    return stand > 0 or stand > -1 and (      # whoever rejects its faith outright is brought by neither
            any(t.kind == "kin" and t.live and heard_in(p.ledger, t.object, body) for t in p.tenures) or any(ill_of_head(p, f, fx) for f in sworn))


def opinion(p: Person, expected: dict, engaged: tuple, regarded: tuple, fx=None) -> float:
    """`p`'s OPINION OF A FACTION, on `[-3, +3]`: the sum of `opinion_terms` (v9 IN-70). `0` is
    indifference -- each term's own midpoint -- so the sign is the side. Computed when asked, never
    written (A-29, T-a). Person-side; the World half is `world_q.opinion_of`. Consumed through ONE point,
    `world_q.INDIFFERENCE`, as `<` (IN-70's gate in `opinion_referents`, and B21b.08's leave body: a member's opinion of his
    own faction below it offers him the release) and as `>` (B21b.08's join filter, `world_q.joinable`: a rival creed passes only
    above both it and his opinion of his own). Added left to right, not
    by `sum()`, whose float summation is compensated since Python 3.12: one order, one number (`fmath.ltr_sum`'s
    rule; the means inside `opinion_terms` go through it too)."""
    pursuit, affiliation, reg = opinion_terms(p, expected, engaged, regarded, fx)
    return pursuit + affiliation + reg


def _pursuits_violated_by(verb: str, floor: float = 0.0) -> frozenset:
    """The pursuits an act of `verb` violates, whoever holds them: `elements_violated_by`' pursuit
    half, which reads only `(verb, element)`. The candidates are `data/verbs.py::PURSUIT_PROJECTION`'s
    keys, read through the module at call time so a rebound projection is what is asked; a pursuit
    the projection does not list projects to the zero vector and violates nothing. A pursuit is violated when
    `pursuit_lean(verb, e) < -floor` (`Fixtures.scar_lean_floor`, `H-467`; `0.0` is the sign test)."""
    row = {ax: _verbs.align(verb, ax) for ax in PURSUIT_AXES}
    if not any(row.values()):
        return frozenset()
    return frozenset(e for e in _verbs.PURSUIT_PROJECTION if pursuit_lean(verb, e, row) < -floor)


def _pursuits_upheld_by(verb: str, floor: float = 0.0) -> frozenset:
    """`_pursuits_violated_by`' twin: the pursuits an act of `verb` honours, whoever holds them, those whose `pursuit_lean(verb, e)` is
    above `+floor` (`Fixtures.scar_lean_floor`). An act can uphold and violate no pursuit at once (`floor >= 0`)."""
    row = {ax: _verbs.align(verb, ax) for ax in PURSUIT_AXES}
    if not any(row.values()):
        return frozenset()
    return frozenset(e for e in _verbs.PURSUIT_PROJECTION if pursuit_lean(verb, e, row) > floor)


def pursuit_lean(verb: str, e: str, row: Optional[dict] = None) -> float:
    """HOW FAR AN ACT OF `verb` POINTS THE WAY PURSUIT `e` DOES: `Σ_axis to_axes({e: 1})[axis] *
    align(verb, axis)` -- the pursuit's unit projection dotted with the verb's alignment row (`row`,
    when the caller holds it already: `{axis: align(verb, axis)}`). THE OWNER of that dot for the sign
    test (`_pursuits_violated_by`) and the consequence (`consequence_pursuits`). It is also the
    derivative of `decision/choose.py::score_terms`' pursuit term with respect to the weight on `e`,
    so moving `e` by `+lean` makes the verb score higher for its holder; that term computes the same
    dot at the holder's weights itself (its hot loop's `align` volume is profiled there), so the dot
    has a second copy by design. Reads `ALIGNMENT` and `PURSUIT_PROJECTION` at call time, through the
    modules a sweep rebinds."""
    proj = to_axes({e: 1.0})
    if row is None:
        return ltr_sum(proj[ax] * _verbs.align(verb, ax) for ax in _AXES)
    return ltr_sum(proj[ax] * row[ax] for ax in _AXES)


def consequence_pursuits(p: Person, verb: str, degree, gain: float):
    """v9 SC-02 `22b` step 24 -- `p`'s pursuits after HIS OWN act of `verb` resolved at `degree`, or
    `None` when nothing moves. A READER: it computes the new map and writes nothing; the act's effect
    writes it at RESOLVE (`loop/effects_information.py::_eff_determine`), so the write is the actor's own
    act and never a witness's (#353 §9.3: *moved by argument and consequence, never by evidence*).

    Each pursuit `p` already holds moves by `gain * DEGREE_STEP[degree] * pursuit_lean(verb, e)`:
    the ladder's own ordinal measured from the held band (`data/rosters.py::DEGREE_STEP`), so the top
    band moves twice as far as a success, a held matter (`Partial`) not at all, and a failure moves him
    AGAINST the way the act points. `gain` is the swept `Fixtures.pursuit_shift` (`H-221`; `0` the
    control). ONLY HELD KEYS MOVE: "held" is `_held`'s sense, a weight above zero (the scar's precedent),
    so a pursuit he does not hold -- absent, or at zero or below -- is neither minted nor moved by a
    consequence, and a man with no pursuits is unmoved. No clamp: a weight may cross zero, as an
    authored one may (`harness/probes.py` P31) [ASSUMPTION; medium; Jordan to correct; revert: floor at
    0]. Keys keep `p.pursuits`' order, which `to_axes` sums in. Person-side, no World (AX-2)."""
    step = DEGREE_STEP.get(degree, 0)
    held = {e: float(w) for e, w in (p.pursuits or {}).items()}
    if not gain or not step or not held:
        return None
    moved = {e: w + float(gain) * step * pursuit_lean(verb, e) if w > 0 else w for e, w in held.items()}
    return None if moved == held else moved


def cares_at_issue(topic, fx) -> frozenset:
    """ED-FA-0181: THE PURSUITS AN ARGUMENT ABOUT `topic` BEARS ON: an aim's own (`goals.yaml: pursuits`), or, for a house's creed, those of every aim that house has. None for anything else: what somebody said or did, an oath, a bargain or a
    plot is argued on its facts, and nobody cares less for the peace for having lost it. [ASSUMPTION; Jordan to correct]"""
    aim = _goals.goal(topic, fx) if isinstance(topic, str) else None
    aims = (aim,) if aim is not None else tuple(g for g in _goals.world_rows(fx) if _goals.org_faction(g.org_kind, g.org) == FACTION_BY_PROP[topic]) if topic in FACTION_BY_PROP else ()
    return frozenset(e for g in aims for e in g.pursuits or ())


def argued_pursuits(mover: Person, toward: Person, steps: float, gain: float, over: frozenset):
    """v9 IN-12 step 9 (#453 §9.4, `argue`) -- `mover`'s pursuits after he is moved `steps` ladder steps toward
    `toward`'s (B27.05: the caller turns a band into steps, `DEGREE_STEP`; this holds no band logic), or `None` when
    nothing moves. `mover` is the hearer of a won argument, and (B27.07) the arguer of a lost one. A READER, `consequence_pursuits`' sibling: it computes the
    new map and writes nothing; `loop/effects_information.py::_eff_argue` writes it at RESOLVE, the arguer's
    act (#353 §9.3: *moved by argument and consequence, never by evidence*; AX-3).

    #453 leaves the direction a [GAP] (*'which weight moves, and toward what'*). The narrowest reading on the
    tree's own primitives [ASSUMPTION; medium; Jordan to correct; revert: Jordan names the direction]: each
    pursuit the hearer HOLDS moves TOWARD THE ARGUER'S OWN WEIGHT on it by `gain * DEGREE_STEP[degree]` of
    the gap -- the swept `Fixtures.pursuit_shift` (`H-221`) and the one degree ladder `consequence_pursuits`
    reads, so the field's two movers share one methodology. ONLY HELD KEYS MOVE (`consequence_pursuits`'
    rule: a weight above zero), so an argument mints no pursuit the mover did not hold; and only those it is `over` (`cares_at_issue`) that `toward` holds too: nobody is argued out of a care by somebody who
    has nothing to say for it (ED-FA-0181). No steps (0 or fewer) moves nothing (the row writes `[]` at `Partial`).
    Person-side, no World (AX-2)."""
    held = {e: float(w) for e, w in (mover.pursuits or {}).items()}
    if not gain or steps <= 0 or not held:
        return None
    pull = {e: float(w) for e, w in (toward.pursuits or {}).items()}
    moved = {e: w + float(gain) * steps * (pull[e] - w) if w > 0 and e in over and pull.get(e, 0.0) > 0 else w for e, w in held.items()}
    return None if moved == held else moved


def _affiliations_violated_by(verb: str) -> frozenset:
    """The rostered affiliations an act of `verb` violates, whoever holds them:
    `elements_violated_by`' affiliation half, `engagement(verb, a) < 0`. The candidates are
    `rosters.AFFILIATIONS`, the roster `data/affiliations.py::conviction_map` holds every
    `Person.conviction` key to."""
    return frozenset(a for a in AFFILIATIONS if engagement(verb, a) < 0)


def elements_violated_by(verb: str, floor: float = 0.0) -> tuple:
    """WHICH ELEMENTS AN ACT OF `verb` VIOLATES -- `(pursuits, affiliations)`, as two frozensets, the
    person-free reading under the scar (IN-08 H3, `ED-IN-0261`'s scar model: a COUNT per element,
    accrued by WITNESSING; H11 over the affiliation table, J-5's C4).

    A pursuit `e` is violated when `Σ_axis projection[e][axis] · alignment(verb, axis) < 0` -- the
    verb leans against where the pursuit points. ⚠ THAT SIGN TEST IS A CANDIDATE READING RECORDED FOR
    REVIEW, NOT A RULING (IN-08 H3): no source states
    the violation predicate; this is the plainest one the two owned tables admit. It composes on the
    two owners and copies neither: `data/pursuits.py::to_axes` (pursuit -> axes, one owner) and
    `data/verbs.py::align` (the one binding the alignment sweep rebinds). A verb with no celled axis
    violates nothing, by construction.

    An affiliation `a` is violated when `data/affiliations.py::engagement(verb, a) < 0`: the verb's
    cell for that affiliation, which is the shared column's cell when the affiliation has none of
    its own (R-C4.1: the vow-shaped verbs engage every creed alike). Both halves are a sign test:
    the intensity or weight a person holds does not enter it, because the scar is a COUNT per element
    and an act is witnessed or not.

    Whether an element is violated is a property of `(verb, element)` alone, so
    `loop/resolve.py::_scar_witnesses` asks this once per act and intersects each person's holdings
    with it (`broken_by`) instead of re-deriving the sign test per person; a change to either sign
    test is made in `_pursuits_violated_by` or `_affiliations_violated_by`. Person-side, no World
    (AX-2). Reads `ALIGNMENT` and `PURSUIT_PROJECTION` at call time: never cache it across a sweep's
    rebind."""
    return _pursuits_violated_by(verb, floor), _affiliations_violated_by(verb)


def _held(weights, violated: frozenset, only: Optional[frozenset] = None) -> tuple:
    """The elements of `weights` held above zero and in `violated`, sorted by name; with `only` (a person's primary set), those in it too."""
    weights = weights or {}
    return tuple(sorted(e for e in violated if float(weights.get(e, 0)) > 0 and (only is None or e in only)))


def primary_pursuits(pursuits, mass: float) -> frozenset:
    """A PERSON'S PRIMARY PURSUITS: the fewest top-weighted held pursuits whose weights sum to at least `mass`
    (`Fixtures.scar_primary_mass`), taken by weight descending, ties by name ascending, the sum added left to right. A person
    whose held weights never reach `mass` has every held pursuit primary."""
    ranked = sorted(((e, float(w)) for e, w in (pursuits or {}).items() if float(w) > 0), key=lambda ew: (-ew[1], ew[0]))
    out, total = [], 0.0
    for e, w in ranked:
        if total >= mass:
            break
        out.append(e)
        total += w
    return frozenset(out)


def _primary_of(p: Person, hold: str, mass: float) -> Optional[frozenset]:
    """THE ELEMENTS `p` MAY BE SCARRED ON under `hold` (`Fixtures.scar_hold`): `None` (no restriction) at `any`; at `primary`
    his primary pursuits and the affiliations he stands for (`stands_for`), computed once per call. An unknown `hold` is refused."""
    if hold not in SCAR_HOLDS:
        raise ValueError(f"scar_hold {hold!r} is not in rosters.yaml: scar_holds {sorted(SCAR_HOLDS)} (H-466)")
    if hold == "any":
        return None
    return primary_pursuits(p.pursuits, mass) | frozenset(stands_for(p, "stands"))


def broken_by(p: Person, violated: tuple, hold: str, mass: float, reading: str = "any") -> tuple:
    """The elements `p` holds that `violated` (an `elements_violated_by` answer) names: the held
    pursuits, then the held affiliations, each sorted. "Held" is `_held`'s sense (a weight above
    zero); the sign test is not re-asked, `violated` already carries it. `hold` and `mass` are
    `Fixtures.scar_hold` and `scar_primary_mass`, REQUIRED (no default is held here, so no second copy of `scar_primary_mass` exists):
    at `primary` only his primary elements count (`_primary_of`). `reading` (B38.01, `Fixtures.held_reading`) is which affiliations are
    held (`stands_for`): at `any`, the default and the shipped value, every affiliation above zero, the test `_held` always made; at
    `stands`, only those he stands for, so a creed he holds below the midpoint is neither scarred nor in crisis (`conviction_after_crisis`)."""
    pursuits, affiliations = violated
    if hold in SCAR_HOLDS and not _held(p.pursuits, pursuits) and not _held(p.conviction, affiliations):
        return ()                           # he holds none of them, primary or not
    only = _primary_of(p, hold, mass)
    held_affiliations = _held(p.conviction, affiliations, only)
    if reading != "any":                     # at `any` the filter would be `_held`'s own `> 0`: no second pass on the shipped path
        stood = frozenset(stands_for(p, reading))
        held_affiliations = tuple(a for a in held_affiliations if a in stood)
    return _held(p.pursuits, pursuits, only) + held_affiliations


def upheld_by(p: Person, upheld: frozenset, hold: str, mass: float) -> tuple:
    """The pursuits `p` holds that `upheld` (a `_pursuits_upheld_by` answer) names, sorted: the elements an act honours that he lives
    for, the vindication's candidates. `hold` and `mass` as `broken_by`: at `primary` only his primary pursuits. Pursuits only (an
    affiliation has a sign and no lean, so no floor to honour past)."""
    return _held(p.pursuits, upheld, _primary_of(p, hold, mass))


# `ED-IN-0261`'s scar thresholds are 1 (destabilise), 2 (weight shifts, the others gain
# proportionally) and 3+ (crisis, terminal). IN-08 H9 reads THRESHOLD 2 ONLY: threshold 1 has no
# mechanism anywhere, and 3 is H13's (G-Q6, `conviction_after_crisis` below). Each count is the
# ruled threshold, not a swept value.
SCAR_WEIGHT_SHIFT_AT = state_line("scars", "weakens")  # [JUSTIFIED: the ruled threshold, not a swept value -- `ED-IN-0261` rules 2 as the weight shift; the fraction shifted is the swept `scar_weight_shift`]
SCAR_CRISIS_AT = state_line("scars", "crisis")  # [JUSTIFIED: the ruled threshold, not a swept value -- `ED-IN-0261` rules 3+ as the terminal crisis; the draft's G-Q6 gives the mechanism]


#: v9 IN-71 (H-188, deleted at R02.ch; read at `71db060bc`; Jordan 2026-09-27: *"faith as a pursuit is strongly modulated by religious
#: conviction"*): THE PURSUIT THE CONVICTION SCALES (`faith` is `doctrine`, RS-2) and THE CONCERNS
#: WHOSE MEMBERS ARE RELIGIOUS (`AFFILIATION_CONCERNS`, IN-64's key; `altonia` is civic, not a
#: theology, ED-IN-0293). Names of a pursuit and of two concerns -- each checked against its roster
#: below -- not figures: the intensity bound is the spine's own ceiling.
#: [ASSUMPTION; medium; Jordan to correct -- v9 IN-71, builder and dismantler alike; revert: the Church's
#: members only, or a swept gain rather than a straight scaling]. A person with NO `Person.conviction`
#: (the corpus builder `build_at`'s worlds) is read unscaled by `crisis_weights`, not as intensity 0.
DOCTRINE_PURSUIT = "doctrine"
RELIGIOUS_CONCERNS = ("church", "einhir")
if DOCTRINE_PURSUIT not in PURSUITS or not set(RELIGIOUS_CONCERNS) <= set(AFFILIATION_CONCERNS):
    raise ValueError(f"IN-71 names pursuit {DOCTRINE_PURSUIT!r} and concerns {RELIGIOUS_CONCERNS}; "
                     f"the rosters hold {sorted(PURSUITS)} and {sorted(AFFILIATION_CONCERNS)}")


def religious_intensity(p: Person) -> float:
    """`p`'s highest intensity on any member of a religious concern (`RELIGIOUS_CONCERNS`), as a
    fraction of the spine's ceiling: 0.0 for a person at 0 on every such member (IN-63: a stored 0
    is a rejection, not a gap) and 1.0 at full intensity. The builder and the dismantler alike --
    the MAX over both sides, never a sum or a signed difference. Person-side (AX-2)."""
    held = p.conviction or {}
    top = max((held.get(m, 0) for c in RELIGIOUS_CONCERNS for m in AFFILIATION_CONCERNS[c]), default=0)
    return top / AFFILIATION_CEILING


def crisis_weights(p: Person, shift: float = 0.0, hold: str = _CONTROL_SCAR_HOLD, mass: float = _CONTROL_SCAR_MASS) -> dict:
    """`p`'s pursuit weights as the chooser should read them: the threshold-2 scar shift below, THEN
    `doctrine` scaled by religious conviction (v9 IN-71, H-188 at `71db060bc`; the site every reader projects).
    `choose`'s pursuit dot, `deeds_judged` and the telling weights all read this vector.

    `doctrine` is multiplied by `religious_intensity(p)` -- `w_doctrine * intensity * row_doctrine`
    once `to_axes` applies the row, MULTIPLICATIVELY and not as a second additive term. A weight of
    0, a person at full intensity, no `doctrine` key, or NO `conviction` AT ALL returns the shift's
    result itself; any other person reads a copy with that one weight scaled, `Person.pursuits`
    untouched. A person whose `conviction` is `{}` has no religious content recorded -- ABSENT IS NOT
    HELD, never 0 (IN-63) -- so his `doctrine` is read unscaled, as before IN-71 [ASSUMPTION; medium;
    Jordan to correct -- found at the v9 B-X close: as first built, `{}` read intensity 0 and ZEROED
    `doctrine` for every corpus (`build_at`) world, the very hazard H-188's `cite:` (at `71db060bc`) named; revert: scale
    a conviction-less person by 0]. A STORED 0 on every religious member is a held rejection and does
    zero it.
    """
    out = _scar_shifted(p, shift, hold, mass)
    w = out.get(DOCTRINE_PURSUIT)
    if not w or not p.conviction:
        return out
    k = religious_intensity(p)
    if k == 1.0:
        return out
    return {**out, DOCTRINE_PURSUIT: w * k}


def _most_to_least_scarred(p: Person, base: dict, held: dict, among: list, shift: float) -> dict:
    """`base` with the fraction `shift` of the MOST-scarred of `among` (highest count, ties by name) given to the LEAST-scarred of it
    (lowest count, shared in proportion to their weights, the source never its own heir): a person's total is kept. One member: `base`."""
    ranked = sorted(among, key=lambda e: (-p.scar.get(e, 0), e))
    source = ranked[0]
    low = min(p.scar.get(e, 0) for e in ranked)
    heirs = {e: held[e] for e in ranked[1:] if p.scar.get(e, 0) == low}
    if not heirs:
        return base
    given, pool = held[source] * shift, ltr_sum(heirs.values())
    out = dict(base)
    out[source] = held[source] * (1.0 - shift)
    for e, w in heirs.items():
        out[e] = w + given * w / pool
    return out


def _scar_shifted(p: Person, shift: float, hold: str = _CONTROL_SCAR_HOLD, mass: float = _CONTROL_SCAR_MASS) -> dict:
    """`p`'s pursuit weights as the chooser should read them once scars have reached threshold 2
    (IN-08 H9, `ED-IN-0261`: *"WEIGHT SHIFTS, others gain proportionally"*) -- A READER, it writes
    nothing and `Person.pursuits` is untouched.

    A held pursuit `e` with `p.scar[e] >= SCAR_WEIGHT_SHIFT_AT` gives up the fraction `shift` of
    its weight (downward: `conviction_track_v1.md` §2, reference for intent), and the mass given up
    is shared among the held pursuits that have NOT reached the threshold in proportion to their
    own weights, so a person's total weight is conserved. Where every held pursuit (at `hold` `primary`, every primary) is at the
    threshold, the most-scarred gives its share to the least-scarred (`_most_to_least_scarred`), not skipped.
    `shift` is `Fixtures.scar_weight_shift`; `0` -- the control (the fixture ships 0.5 since R02.ch) -- returns `p.pursuits`
    itself, so the arm at its control is the unmodified read by construction.

    Person-side, no World (AX-2). Keys keep `p.pursuits`' own order, which `to_axes` sums in."""
    # `shift` is a FRACTION of a weight: past 1 a crisis pursuit's weight goes negative and the
    # heirs gain more than was given up. `not 0 <= shift <= 1` also refuses a NaN.
    if not 0 <= shift <= 1:
        raise ValueError(f"scar_weight_shift {shift} is not in [0, 1]: it is the fraction of a "
                         f"weight given up, and outside that range a weight goes negative (H-187)")
    base = p.pursuits or {}
    if not shift or not p.scar:
        return base
    held = {e: float(w) for e, w in base.items() if float(w) > 0}
    # A LIST IN `held`'s ORDER, not a set: `given` sums over it, and a set's order is
    # PYTHONHASHSEED's, so the float sum would not be reproducible across processes.
    crisis = [e for e in held if p.scar.get(e, 0) >= SCAR_WEIGHT_SHIFT_AT]
    if not crisis:
        return base
    # EVERY HELD (`_held`'s sense, at `hold` his primary) PURSUIT AT THE THRESHOLD: nobody is below it to gain, so the shift runs from the
    # most-scarred (count descending, ties by name) to the least-scarred, by count, not skipped (B10.08, F-PES-CHAR-11).
    among = _held(held, frozenset(held), _primary_of(p, hold, mass))
    if among and all(p.scar.get(e, 0) >= SCAR_WEIGHT_SHIFT_AT for e in among):
        return _most_to_least_scarred(p, base, held, among, shift)
    heirs = {e: w for e, w in held.items() if e not in crisis}
    if not heirs:
        return base
    given = ltr_sum(held[e] * shift for e in crisis)
    pool = ltr_sum(heirs.values())
    out = dict(base)
    for e in crisis:
        out[e] = held[e] * (1.0 - shift)
    for e, w in heirs.items():
        out[e] = w + given * w / pool
    return out


def projected_axes(p: Person, shift: float = 0.0, hold: str = _CONTROL_SCAR_HOLD, mass: float = _CONTROL_SCAR_MASS) -> dict:
    """`p`'s pursuits projected to the axes, `to_axes(crisis_weights(p, shift))`, plus his own stored manner offset on each axis he holds one
    (B10.58, A-108; `Person.manner_offset`): person-side (AX-2). THE ONE READER OF THE OFFSET. An axis he holds none on is exactly his pursuits'
    projection (nothing is added, so a person with no offset projects as he did before the offset existed).

    `hold` and `mass` are `Fixtures.scar_hold` and `scar_primary_mass` (B10.07): a reader that holds the fixtures passes both, so the weights it reads are shifted among the
    elements the writer (`loop/resolve.py::_scar_witnesses`) scars; a hand-built read with none gets the fixtures' control.
    The last projection is kept on the filing of `p`'s ledger with everything it was made of, compared at each ask."""
    filed, made_of = _filed(p.ledger), (_verbs.PURSUIT_PROJECTION, shift, hold, mass, *(tuple(held.items()) for held in (p.pursuits, p.conviction, p.scar, p.manner_offset)))
    if filed.projected is None or filed.projected[0] != made_of:
        axes = to_axes(crisis_weights(p, shift, hold, mass))
        for axis, offset in p.manner_offset.items():
            axes[axis] += offset
        filed.projected = made_of, axes
    return dict(filed.projected[1])


def decisiveness(p: PersonInterior, shift: float = 0.0, hold: str = _CONTROL_SCAR_HOLD, mass: float = _CONTROL_SCAR_MASS) -> float:
    """HOW FIRMLY `p`'s PURSUITS POINT ONE WAY: the length of `projected_axes(p, shift)`. The draw in
    `decision/choose.py::_sample_order` is read against score margins, which scale with this, so it is
    the person's decisiveness at a given `choice_temperature`. Person-side (AX-2); stores nothing.
    Summed in `_AXES` order by `ltr_sum`, the order of `pursuit_cosine_axes`'s norm."""
    v = projected_axes(p, shift, hold, mass)
    return math.sqrt(ltr_sum(v[a] ** 2 for a in _AXES))


# B10.14: the names a `tables.crisis_bands` row may use that are the READER's (`data/rosters.py::_load_crisis_bands` keeps the table's shape only).
_FAILURE_BRANCH = "fold_else_destroy_else_minus_two"  # [canonical: engine/season/rosters.yaml §tables.crisis_bands (Failure `branch`)]
_FAILURE_STEP = 2   # [canonical: engine/season/rosters.yaml §tables.crisis_bands (the branch's name: `minus_two`)]
# `scar` setting name -> the count it sets on the creed in crisis.
_CRISIS_SCAR_SETTINGS = {"zero": 0, "threshold_less_one": SCAR_CRISIS_AT - 1}  # [canonical: engine/season/rosters.yaml §tables.crisis_bands (`scar` names); the threshold is SCAR_CRISIS_AT]


def _step(held: dict, x: str, steps: int) -> None:
    """Move `held[x]` by `steps` whole steps, clamped to the intensity spine (`AFFILIATION_FLOOR`..`AFFILIATION_CEILING`). A creed already gone is left."""
    if x in held:
        held[x] = max(AFFILIATION_FLOOR, min(AFFILIATION_CEILING, held[x] + steps))


def _fold_or_destroy(held: dict, x: str, stood: frozenset, heirs: tuple) -> bool:
    """TODAY'S TWO BUILT BRANCHES for the creed `x` in crisis, applied to `held` in place: FOLD into the highest-held incompatible co-held creed
    (ties to the first by name), else DESTROYED where nothing else is held. `heirs` are the creeds the person STANDS FOR (`stands_for(p, "stands")`), whatever `stood` reads: nobody's
    broken faith makes them a believer in what they stand against. `stood` is the set `stands_for` names (B38.01), and "something else is held" is a member of it. False, `held`
    untouched, where neither applies (RESTABILISE, not built)."""
    heirs = [y for y in sorted(held)
             if y != x and y in heirs and frozenset((x, y)) in _aff.INCOMPATIBLE]
    if heirs:
        y = max(heirs, key=held.__getitem__)
        held[y] = min(AFFILIATION_CEILING, held[y] + held[x])
        del held[x]
        return True
    if not any(k in stood for k in held if k != x):
        del held[x]
        return True
    return False


def conviction_after_crisis(p: Person, among: frozenset | None = None, band: str | None = None, shared: bool = False,
                            reading: str = "any") -> tuple:
    """`(conviction, scar_delta)`: `p.conviction` as the crisis at scar threshold 3 leaves it -- IN-08 `12e` H13, G-Q6 as the
    affiliation draft recommends (folded into the build by Jordan's 2026-10-06 ruling, `ED-IN-0261`'s
    superseding row): THE ENGINE CHOOSES PER CASE, BY A RULE OVER STATE THE CRISIS ALREADY READS, AND
    ROLLS NOTHING (the crisis rewrites the vector, never an outcome). A READER: it returns a new
    vector and writes nothing; the write is `loop/resolve.py::_conviction_crisis`'s, by an act.

    A held affiliation is IN CRISIS when `p.scar` for it is `>= SCAR_CRISIS_AT`. ONE CRISIS AT A
    TIME: where several are, the one taken is the highest-held (the lowest-held where `shared`, below), ties to the first by name -- the
    design's own multi-crisis rule (`conviction_track_v1.md` §2 `:62`, quarantined, reference for
    intent: *"the most recent Scar event ... ties resolve to highest-weighted primary"*) with its
    first key dropped, because a count carries no time and one act scars every holding it violates
    at once [ASSUMPTION; Jordan to correct]. For that one, `x`, the first branch that applies:
      * FOLD -- `x` is co-held with an affiliation `y` it is `incompatible` with
        (`data/affiliations.py::INCOMPATIBLE`, the one loaded relation): `x`'s intensity transfers
        to `y` and `x` drops. With several such `y`, the highest-held takes it, ties to the first
        by name (the draft's *"highest-weighted other element"*; the name order is only the tie
        rule). `y` is a creed he STANDS FOR, above the scale's midpoint, at every `reading`: with a trace of a
        creed he stands against and no other, there is no heir and the branches below apply. The sum is clamped to the intensity's ceiling [ASSUMPTION: the spine is closed,
        `conviction_map` refuses past it].
      * RESTABILISE -- `x` has no heir, and something else is held, compatible or a trace of a creed he
        stands against: the draft's branch is "the threshold-2 mechanism continuing". NOT BUILT -- the vector
        is left as it is. The threshold-2 mechanism is a reader over PURSUIT weights (H9's
        `crisis_weights`, a float fraction); `conviction` is an int on the 0-5 spine, so moving it
        by that fraction needs a rounding rule nobody has chosen.
      * DESTROYED -- nothing else is held: `x` drops, leaving the zero vector (no affiliation
        held, a real state).
    "Held" is an intensity ABOVE 0 (IN-63): `conviction_map` keeps an explicit 0, a considered
    rejection, so a present key is not a held one. A rejected pole is never in crisis, never an heir
    a fold lands on, and never counts as "something else is held" for the destroyed branch; a fold
    or a destruction leaves the other rejected poles as they were. [ASSUMPTION: the draft's "held
    above threshold" is read as held at all, i.e. above 0.]

    ⚠ UNDER THE SHARED COLUMN THE FOLD'S DIRECTION IS INTENSITY'S, NOT CONTENT'S. The draft gives
    the direction as *"which affiliation was scarred"*, but `affiliation_engagement`'s shared column
    (R-C4.1) violates every held creed alike, so co-held creeds accrue equal counts and reach the
    threshold in the same act; the selector above then folds the HIGHER-held creed into the lower.
    Only a per-affiliation cell (R-C4.2) scars one creed alone, and of those only `thread_read`'s
    exists, which writes nothing at RESOLVE. The heir keeps its own count, already at the
    threshold, so the heir's next scar ON THAT AFFILIATION breaks it.

    `among` is the set of elements the calling act has just scarred `p` on: only an affiliation in
    it can be in crisis, because a crisis follows THAT affiliation's count moving -- a person held
    at the threshold on one creed and scarred on a pursuit alone is not in crisis.
    `loop/resolve.py::_conviction_crisis` passes it; `None` (a direct caller) considers every held
    affiliation at the threshold.

    Re-evaluated at every count at or over the threshold, not only the one that reaches it: a
    folded or destroyed affiliation is no longer held, so it is never violated (hence never
    counted) again, and a restabilised one is left unwritten. CONVICTION TRACK ONLY: the pursuit
    track has no `incompatible` relation to fold along and `Person.pursuits` has no writer (H-62;
    its first is SC-02 `22b`). Person-side, no World (AX-2). With no held affiliation in crisis it
    returns `p.conviction` unchanged and no scar delta.

    B10.14 -- ONE COMPOSED SIGNATURE (C3-K2), `(p, among=None, band=None, shared=False, reading="any")`, returning `(conviction, scar_delta)`:
      * `band=None` is TODAY'S FUNCTION EXACTLY (the control, `Fixtures.crisis_arm: rule`): the branches above, no table read, `scar_delta` `{}`.
      * `band` (a degree band the one ladder names) applies that band's writes from `rosters.yaml: tables.crisis_bands` (`CRISIS_BANDS`), in order, to the
        creed `x` in crisis: `intensity` moves it a whole number of steps, clamped to the spine (a creed at 1 stepping down is a held 0, not a drop);
        `scar` names the count `x` is set to; `branch` names the Failure band's composite (fold, else destroyed, else `intensity` less
        `_FAILURE_STEP`, floored). A band or a write name this reader does not know is refused, never read as nothing.
      * `scar_delta` is `{creed: signed change to that creed's count}`, `{}` where the band moves no count: THE READER WRITES NOTHING, so the
        count is the caller's to set (B10.15). [ASSUMPTION; Jordan to correct: a dict and not the bare int the plan names, because the caller does
        not know which creed was taken; revert: an int, the caller re-deriving `x`.]
      * `shared` takes the LOWEST-held creed as the one in crisis (ties to the first by name) where the violation came from the shared column of
        `affiliation_engagement` and so scarred every co-held creed alike; a per-affiliation cell is `shared=False`, the highest-held, unchanged. This
        reverses `max` to `min` for the shared column and for nothing else. [ASSUMPTION; medium; Jordan to correct: the lowest-intensity creed is the
        one a blanket wound breaks first, folding into the creed he holds hardest; revert: `shared=False`.]
      * `reading` (B38.01, `20_NARRATIVE_A` edit 4b; `Fixtures.held_reading`) is which creeds are held: the creed in crisis and
        the "something else is held" test of RESTABILISE and DESTROYED each read `stands_for(p, reading)`. `"any"` is every creed held above 0,
        today's reading, and the default. (The draft's "held above threshold" was read as above 0 and is reversed only under `"stands"`.)"""
    stood, heirs = frozenset(stands_for(p, reading)), stands_for(p, "stands")
    if band is not None and band not in CRISIS_BANDS:
        raise ValueError(f"conviction_after_crisis band {band!r} is not a row of `tables.crisis_bands` {sorted(CRISIS_BANDS)}")
    if not p.conviction:
        return p.conviction, {}
    held = dict(p.conviction)
    scar = p.scar or {}
    # "Held" is above 0 (IN-63): a stored 0 is a rejection, which no count can crisis.
    crisis = [x for x in sorted(held) if x in stood and scar.get(x, 0) >= SCAR_CRISIS_AT
              and (among is None or x in among)]
    if not crisis:
        return p.conviction, {}
    # `crisis` is in name order and `max` / `min` keep the FIRST of equal keys, so a tie on
    # intensity goes to the lowest name.
    x = (min if shared else max)(crisis, key=held.__getitem__)
    where = f"{p.id}: conviction after crisis"
    if band is None:
        if not _fold_or_destroy(held, x, stood, heirs):          # RESTABILISE -- not built (above)
            return p.conviction, {}
        return conviction_map(held, where=where), {}
    delta: dict = {}
    for kind, value in CRISIS_BANDS[band]:
        if kind == "intensity":
            _step(held, x, value)
        elif kind == "scar":
            if value not in _CRISIS_SCAR_SETTINGS:
                raise ValueError(f"crisis band {band!r}: scar setting {value!r} is not one of {sorted(_CRISIS_SCAR_SETTINGS)}")
            if _CRISIS_SCAR_SETTINGS[value] != scar.get(x, 0):
                delta[x] = _CRISIS_SCAR_SETTINGS[value] - scar.get(x, 0)
        elif kind == "branch" and value == _FAILURE_BRANCH:
            if not _fold_or_destroy(held, x, stood, heirs):      # the third arm, where today's RESTABILISE was not built: no person in crisis is a no-op
                _step(held, x, -_FAILURE_STEP)
        else:
            raise ValueError(f"crisis band {band!r}: write {kind}: {value!r} is not one this reader knows")
    return (p.conviction if held == p.conviction else conviction_map(held, where=where)), delta


# ---------------------------------------------------------------------------
# `LedgerReader` (ED-IN-0206). It asks ONE PERSON'S OWN CLAIMS and nothing else: it takes neither a
# `World` nor even a `Person`, only the claims themselves, which is the asker-first family exactly and
# the `§A.2` table's *"may read a `PersonInterior` snapshot only"* row it sits under.
#
# ⚠ THE TWO READERS ARE THE SAME QUESTION ASKED OF TWO SOURCES, and splitting them by source is what
# makes that symmetry checkable instead of merely stated -- `test_person_q_cannot_reach_the
# _world_side` asserts that this side cannot reach the other. `REQUIRES_STEMS` and
# `LEDGER_DERIVED_STEMS` -- the stems `WorldReader.read`/`LedgerReader.read` dispatch on -- live in
# `season.data.requires`, imported at the top of this file.
# ---------------------------------------------------------------------------


class LedgerReader:
    """THE SAME QUESTIONS ASKED OF ONE PERSON'S OWN CLAIMS, AND OF NOTHING ELSE.

    ⚠ IT TAKES CLAIMS, NOT A WORLD, AND NOT A PERSON. `#353 :634` permits `sense()` exactly one
    World among the non-decision functions, and §F1 clause 4 runs person-side; handing this a
    World would make `belief_contradicts` read the world, which is the filter §F1 spends two
    paragraphs forbidding (*"a filter on world truth would be `choose` reading the world"*).

    THE MOST RECENT, THEN THE MOST CONFIDENT. A ledger may hold two claims about one
    `(subject, predicate)` -- that is what a ledger IS -- and answering with the first found would
    make the verdict depend on append order. No matching claim is UNKNOWN, never False: §F1's
    asymmetry is that absence of a belief is not a belief in the negative.

    ⚠ `weigh` (telling workplan `T3a`, `ED-IN-0282`, `H-157`): HEARSAY IS GRADED WHEN READ, NEVER
    AT DEPOSIT. `weigh(c) -> [0, 1]` is how far this holder credits one claim; the caller builds it
    (`queries/person_q.py::teller_weight`) and passes it in as a closure. With
    a `weigh`, the comparator ranks a claim by `(support, when, confidence)`, where `support` is
    the noisy-OR over the DISTINCT ORIGINS asserting the same value (below). `None` is today's
    comparator, unchanged; B09.07's callers (`belief_contradicts`, `said_of`, `lie_said_of`, `decision/sheet.py::chronicle`) pass
    `ledger_weigh`'s closure. `world_q.current_stage` takes the parameter and NO CALLER SUPPLIES IT YET (`open_stages`' callers
    pass none; `world_q.py`'s `current_stage` docstring says the reader is dormant), so a stage is still read by the plain comparator.
    `confidence` is read at the reader's `tick` and `decay` (`present`) either way: a claim stores what it was
    deposited at and fading is computed here, where it is read (`state/ledgers.py::present_confidence`);
    weighing never rewrites a claim."""

    def __init__(self, claims, weigh=None, *, tick: int = 0, decay: int = 0, fades: bool = False):
        self._filed = _filed(claims or [])
        self._weigh = weigh
        self._tick = tick
        self._decay = decay
        self._fades = fades                 # `Fixtures grievance_fades`: a claim read at present confidence 0 is not admitted (`_rank`)

    def present(self, c) -> int:
        """`c`'s confidence AS THIS READER HOLDS IT, at the `tick` it was constructed with: the deposit less
        `decay` per season elapsed (`state/ledgers.py::present_confidence`, the one owner of the fade). A
        claim's stored `confidence` is what it was deposited at and is never rewritten, so every
        comparison below reads here. A reader built with no `tick` and no `decay` (a hand-built ledger in
        a test) reads the stored value, which is the present one at the deposit's own tick."""
        return present_confidence(c.confidence, c.when, self._tick, self._decay)

    def _support(self, matches) -> list:
        """`support(v) = 1 - PROD over distinct origins (1 - weigh(c))`, one entry per match, in
        match order. Grouped by `(predicate, value)` -- `read`'s matches share one predicate, so
        for `read` that is grouping by value. Under a `weigh`, `latest_about` therefore ranks
        ACROSS predicates by support, so a firsthand claim on any predicate outranks hearsay on
        another; `said_of` and `chronicle` weigh `latest_about` since B09.07, which decided it
        (a person passes on what he is surest of). An origin is `c.chain[0]` for a told claim and the holder for
        anything else; one origin counts once per value, at its highest
        weight, so a teller repeating himself adds nothing. Grouped by `==`, not by hash: a
        claim's `value` need not be hashable.

        ⚠ AT `weigh == 1` FOR EVERY CLAIM, EVERY GROUP'S SUPPORT IS EXACTLY `1.0` (`1 - 0.0`), so
        the key collapses to `(when, confidence)` -- today's order, by arithmetic rather than by a
        branch. `test_t3_weigh_none_and_weigh_one_order_a_ledger_as_today` checks it over
        randomised ledgers."""
        groups: list = []       # [key, {origin: weight}]
        idx: list = []
        for c in matches:
            key = (c.predicate, c.value)
            for i, g in enumerate(groups):
                if g[0] == key:
                    break
            else:
                groups.append([key, {}])
                i = len(groups) - 1
            origin = claim_origin(c.chain, c.holder)
            wt = self._weigh(c)
            g = groups[i][1]
            g[origin] = max(g.get(origin, 0.0), wt)
            idx.append(i)
        support = []
        for _key, origins in groups:
            miss = 1.0
            for wt in origins.values():
                miss *= 1.0 - wt
            support.append(1.0 - miss)
        return [support[i] for i in idx]

    def _best(self, match):
        """THE COMPARATOR, ONCE. *Most recent (the season, then the day, v17 M.C), then most confident*, over whatever `match` admits
        -- and, under a `weigh`, *best supported* first (`_support`). Strict `>`, so the first
        found wins a tie, in both forms.

        ⚠ ONE OWNER: the comparison is `_rank`'s, which this, `read` and `latest_about` call, so none carries its own copy of the
        loop (`ci_common.load_yaml`'s docstring records the anti-pattern: *"a single-owner comment
        asserting a property the tree lacks is worse than no comment"*)."""
        return self._rank([c for c in self._filed.claims if match(c)])

    def _less_outseen(self, matches) -> list:
        """`matches` LESS WHAT HIS OWN EYES OUTWEIGH (LIES): a told cell his own look at it, no older than the time the telling is of, shows otherwise, and a told death of somebody he has
        seen alive since. What he is told of a later time stands, and is weighed as any word is."""
        looks: dict = {}
        for c in matches:
            if c.firsthand and is_cell(c) and ((c.subject, c.predicate) not in looks or c.seen_at > looks[(c.subject, c.predicate)].seen_at):
                looks[(c.subject, c.predicate)] = c
        death = KNOWN_PERSON_CLAIM.get("predicate")

        def outseen(c) -> bool:
            look = looks.get((c.subject, c.predicate))
            return (look is not None and look.value != c.value and look.seen_at >= c.seen_at
                    or c.predicate == death and not c.value and self._filed.alive.get(c.subject, (-1 << 60, 0)) >= c.seen_at)
        return [c for c in matches if not (c.chain and outseen(c))]

    def _rank(self, matches):
        """`_best`'s comparator over claims already matched. The fade is read here, on the matches alone, so a question about
        one cell does not price every claim in the ledger."""
        if self._fades:
            matches = [c for c in matches if self.present(c) > 0]
        if any(c.chain for c in matches):
            matches = self._less_outseen(matches)
        if self._weigh is None:
            best = None
            for c in matches:
                if best is None or (c.seen_at, self.present(c)) > (best.seen_at, self.present(best)):
                    best = c
            return best
        best, best_key = None, None
        for c, s in zip(matches, self._support(matches)):
            if c.chain and s <= 0.0:
                continue                    # LIES: nobody he trusts says so
            key = (s, c.seen_at, self.present(c))
            if best is None or key > best_key:
                best, best_key = c, key
        return best

    def read(self, subject, predicate: str):
        # `T4`: where another person is NOW is the world's to answer, never a ledger's
        # (`data/requires.py: WORLD_ONLY_STEMS`) -- UNKNOWN, so clause 4 never declines on it.
        stem, _, kind = str(predicate).partition(":")
        if stem in WORLD_ONLY_STEMS:
            return UNKNOWN
        if stem == "exists" and kind in DEED_TOUCHES:      # a deed of that kind done to `subject` by anybody but the holder, while the word of it has not faded: the claim is about the doer
            return 1 if any(c.predicate == kind and _done_to(c) == subject and c.holder not in (c.subject, c.doer) and self.present(c) > 0 for c in self._filed.claims) else UNKNOWN
        matches = self._filed.cell(subject, predicate)
        noticed = getattr(self._weigh, "noticed", None)
        if matches and noticed is not None:
            # Claims that all say the same answer alike whichever is believed most: they are noticed (`teller_weight`) and not weighed.
            if self._fades:
                matches = [c for c in matches if self.present(c) > 0]
            if any(not c.chain for c in matches) and all(type(c.value) is type(matches[0].value) and c.value == matches[0].value for c in matches[1:]):
                noticed(self._less_outseen(matches) if any(c.chain for c in matches) else matches)      # of one value, and his own is among them, which no doubt of a teller takes away (`_rank`)
                return matches[0].value
        best = self._rank(matches)
        return UNKNOWN if best is None else best.value

    def latest_about(self, subject):
        """THE ONE CLAIM THIS PERSON WOULD OFFER ABOUT `subject`, or `None` for no claim.

        ⚠ IT RETURNS THE CLAIM, NOT THE VALUE, AND THAT IS THE ONLY DIFFERENCE FROM `read`.
        A teller transmits a `(subject, predicate, value)` triple; `read` answers a value for a
        predicate the caller already knows, and a telling does not know one -- `tell`'s `requires`
        cell is *the teller holds a claim on the subject*, with no predicate in it.

        ⚠ AND IT REUSES `read`'s COMPARATOR RATHER THAN RESTATING IT -- through `_rank`, which
        both methods call. `CLAUDE.md` §8: the rule lives once. MOST RECENT, THEN MOST
        CONFIDENT is this class's answer to *a ledger may hold two claims about one thing*, and a
        second copy of that key anywhere would be a second owner of which belief a person holds --
        free to drift, and drifting silently, because both orderings agree until the day two
        claims tie on `when`."""
        return self._rank(self._filed.subjects.get(subject, ()))

    def belief_among(self):
        """THE ONE CLAIM THIS READER WOULD ANSWER FROM, over every claim it holds -- `_best`'s
        comparator with no subject or predicate filter. For a caller that has already narrowed the
        ledger to one cell (`person_q._pair`) and wants `read`'s ordering without reaching
        into a private name."""
        return self._rank(self._filed.claims)


#: The site whose `gate` row names the held value and the threshold fixture the Thread gate reads (B04.06; U1 §8). It is the one
#: site `capability_use_sites` registers to `OwnStateReader`; `told_retain`, the other gate site, has no reader on this tree.
OWN_STATE_GATE = require_use_site("own_state_gate")


def _gate_row(use: str):
    """The one `gate` row of site `use`, or `None`: a site with no row reads NO CAPABILITY, never a default."""
    rows = [r for r in capability_rows(use) if r.role == "gate"]
    return rows[0] if rows else None


def _held_at(p: Person, key: str):
    """The value `p` holds at a practitioner stat's registry key (`prac.thread_sensitivity`): the `Person` field of that name."""
    return getattr(p, key.rpartition(".")[2], None)


# B10.64 (`U5a_CHAR_self_knowledge_is_a_belief` edits 2, 4, 5): WHAT A PERSON BELIEVES OF HIMSELF. The claim a person holds of himself under a key of
# `data/rosters.py::SELF_BELIEVED` is `Claim(subject=<himself>, predicate=SELF_STEM + <key>, value=True)`, his own; the spelling beside `BOND_STEM`'s.
SELF_STEM = "self:"


def holds_self_key(p, key: str) -> bool:
    """WHETHER `p` HOLDS `key`, a member of `data/rosters.py::SELF_BELIEVED`: a pursuit he has a weight on, or the gated gift's field authored (not `None`).
    The one test `boot/realm.py::seed_self_knowledge` asks of a person, so the keys it seeds are the keys `knows_self` is asked of."""
    if key in PURSUITS:
        return key in (p.pursuits or {})
    return _held_at(p, key) is not None


# B10.66 (`U5a` edit 6 (b)): A SKILL SHOWN AT OVERWHELMING TELLS ITS HOLDER HE HAS IT. The Observation `(himself, "skill_shown:<key>", True)` rides the act's Event (`Event.observed`,
# D-U1-06), a named predicate beside `BODY_STEM` and `BROKE_STEM` and no member of `rosters.yaml: observation_terms`, which is `epistemic.Seen`'s field list. WITNESS deposits it
# as written, to the actor alone at the shipped `observation_deposit_mode: actor` (no channel rule is written here), and `knows_self` reads it as his own `self:<key>`.
SKILL_SHOWN_STEM = "skill_shown:"
_SELF_STEMS = (SELF_STEM, SKILL_SHOWN_STEM)


def _firsthand_self(p, key: str) -> bool:
    """WHETHER `p` already holds, of himself, a claim he made of it himself (no chain) for `key`: the seeded `self:<key>` or an earlier shown deposit."""
    return any(c.subject == p.id and c.value is True and not c.chain and c.predicate in (s + key for s in _SELF_STEMS) for c in p.ledger)


def skill_shown_observed(p, fed_by: tuple, degree) -> tuple:
    """THE OBSERVATIONS A GRADED ACT OF `p`'S CARRIES FOR WHAT IT SHOWED OF HIM: one `(p.id, "skill_shown:<key>", True)` per distinct `key` that a row of the act's
    `fed_by` (`seam/wrappers/sigma.py::_fed_by`: `(use, role, key, side, value, contributed)`) names on his own side with a contribution, where the act's own band is Overwhelming
    (`DEGREE_LABEL`; no second draw), the key is one he can be unaware of (`SELF_BELIEVED`) and holds (`holds_self_key`), and he does not already hold a claim of it he made himself
    (`_firsthand_self`: a man seeded with `self:<key>`, or shown it before, is told nothing, so no claim is stored twice and none contradicts the seeded one). `()` otherwise.
    [ASSUMPTION; medium; Jordan to correct -- basis: `U5a` edit 6 (b); revert: the Observation is emitted on every Overwhelming act that names the key, a repeat included.]"""
    if degree != DEGREE_LABEL[Degree.OVERWHELMING]:
        return ()
    keys = dict.fromkeys(key for _use, _role, key, side, _value, contributed in fed_by
                         if side != "subject" and contributed and key in SELF_BELIEVED and holds_self_key(p, key) and not _firsthand_self(p, key))
    return tuple(Observation(p.id, SKILL_SHOWN_STEM + key, True) for key in keys)


def knows_self(p, key: str, weigh=None, fx=None) -> bool:
    """THE ONE READER OF WHETHER A PERSON RECOGNISES `key` IN HIMSELF: True for a key outside `data/rosters.py::SELF_BELIEVED` (known by construction), and for a member
    where his own ledger holds `self:<key>` as True (the best-supported, then latest claim, `LedgerReader`'s comparator), and False where it holds none -- a person marked `unaware:` at build is seeded none (`boot/realm.py::seed_self_knowledge`).
    Person-side (AX-2): his ledger and his id, nothing else.

    A claim he made of himself (firsthand, no chain) is believed as it stands, so it never fades out of him. A claim he was TOLD is believed only where `weigh` (his
    reading of the teller, `queries/person_q.py::ledger_weigh`, built by the caller and passed in) puts it at or above
    `Fixtures.self_told_floor` (H-483; read only here, only for a told claim, and `0.0` at the control believes every one). Without a `weigh` a told claim is read as it stands."""
    if key not in SELF_BELIEVED:        # a key outside the roster is known by construction, as it always was
        return True
    if _firsthand_self(p, key):         # B10.66: what he made of himself stands against a teller he disregards
        return True
    mine = [c for c in p.ledger if c.subject == p.id and c.predicate in (s + key for s in _SELF_STEMS)]    # B10.66: a skill shown is his `self:<key>`
    best = LedgerReader(mine, weigh).belief_among()
    if best is None or best.value is not True:
        return False
    if best.chain and weigh is not None and fx is not None:
        return weigh(best) >= fx.get("self_told_floor")
    return True


def recognised(p, mapping) -> dict:
    """`mapping` (a pursuit-keyed map: his weights, his scar counts) with the keys he does not recognise in himself taken out -- the one filter his sheet
    reads (`decision/sheet.py`). A key outside `SELF_BELIEVED` is always recognised (`knows_self`)."""
    return {k: v for k, v in dict(mapping or {}).items() if knows_self(p, k)}


class OwnStateReader:
    """THE QUESTIONS A PERSON ANSWERS OF HIMSELF (v9 PC-06 K-3, `H-85`) -- `OWN_STATE_STEMS`, and
    nothing else: every other predicate is UNKNOWN here.

    ⚠ THE ONE ANSWERER OF BOTH STEMS, FOR BOTH SIDES. The fold's `queries/world_q.py::WorldReader`
    delegates to it for the person the act names, and `decision/options.py::opening_set` asks it of
    the person forming, so the gate and the person's own reading of it are one read, not two copies.
    It takes the PERSON and the fixtures and no World (and reads his own ledger only under `believes`, below): a person's sensitivity is his
    own state (`Person.thread_sensitivity`), not a belief about the world (§F1's asymmetry is about
    the world, as `opening_set`'s self-contest decline is about being alone in a room).

      * `thread_sensitivity` -- the subject's own value, and ONLY when the subject is this person: a
        person reads nobody else's. `None` (nothing authored) is UNKNOWN, never 0, so it refuses at
        the fold and does not pass a gate swept to 0.
      * `thread_sensitivity.gate` -- the Fixture the gate row names (`thread_sensitivity_gate`), the SECOND READ
        the value is held against (as `determine`'s `quorum`), the same for every subject.

      * `held_by`, `dispute`, `individual` (B10.59) -- what he holds, whom his own judgement scores against him, and whether he
        is an individual, each of HIMSELF: `held_by` and `dispute` asked of the actor, `individual` of the actor's own id.
        UNKNOWN for anybody else, so a conjunct this reader cannot answer never declines (`opening_set` declines on False).

      * `believes=True` (B10.64, B10.65; the PERSON'S side only: `decision/options.py::opening_set` passes it with his `weigh`, the fold's `WorldReader` does
        not) -- the gated gift is answered from his own claim `self:<key>` (`knows_self`) for EVERY person: held, the field's value; not held (a mark at build,
        or a told claim from a teller he disregards, `Fixtures.self_told_floor`), UNKNOWN. The fold's read of the field is unchanged, so a hand-built act still folds.

    ⚠ THE KEY AND THE FIXTURE ARE THE `own_state_gate` ROW'S (`rosters.yaml: tables.capability_uses`, B04.06); the two stems
    are the verb table's grammar and stay. A site with no row answers UNKNOWN to both."""

    def __init__(self, p: Person, fx, *, believes: bool = False, weigh=None):
        self._p, self._fx, self._believes, self._weigh = p, fx, believes, weigh

    def read(self, subject, predicate: str):
        stem, _, arg = str(predicate).partition(":")
        me = self._p.id
        # B10.59 (`02_CHAR_offer_what_can_be_done` edits 1-2): THE THREE STEMS THE WORLD'S READER ANSWERS TOO, which a person
        # answers of himself from `self._p` alone -- never a ledger, never a World, and only where he is the actor (`arg`, the
        # relation's second side) or the subject is himself, so the person-side and fold answers cannot differ. Anything
        # else is UNKNOWN: a belief about the world forms the Candidate and the fold refuses it (clause 4, R-07).
        if stem == "held_by":       # his own live `hold` Tenures (an edge is owned by its subject, `_held_objects`'s reading)
            return (any(t.kind == "hold" and t.object == subject and t.live for t in self._p.tenures)
                    if arg == me else UNKNOWN)
        if stem == "dispute":       # `WorldReader.read`'s own call, from the same `Fixtures`
            return (holds_dispute(self._p, subject, self._fx.get("scar_weight_shift"), self._fx.get("sworn_bond"),
                                  self._fx.get("scar_hold"), self._fx.get("scar_primary_mass"), self._fx.get("kin_bond"),
                                  grievance_fade(self._fx, fade_of(self._p)[0]), own=True)     # B51.08: faded as `WorldReader.read`'s own call reads it
                    if arg == me else UNKNOWN)
        if stem == "individual":    # `Person.is_cohort`, the carrier's own predicate, asked of the actor
            return (not self._p.is_cohort) if subject == me else UNKNOWN
        row = _gate_row(OWN_STATE_GATE)
        if row is None:
            return UNKNOWN
        if stem == "thread_sensitivity":
            v = _held_at(self._p, row.key) if subject == me else None
            if self._believes and not knows_self(self._p, row.key, self._weigh, self._fx):     # B10.64: HIS OWN CLAIM, NOT THE FIELD (the fold's reader is built without `believes`)
                return UNKNOWN
            return UNKNOWN if v is None else v
        if stem == "thread_sensitivity.gate":
            return self._fx.get(row.gain)
        return UNKNOWN


if OWN_STATE_STEMS != {"thread_sensitivity", "thread_sensitivity.gate", "held_by", "dispute", "individual"}:
    raise SystemExit(f"`data/requires.py: OWN_STATE_STEMS` is {sorted(OWN_STATE_STEMS)}, and "
                     "`OwnStateReader.read` answers only `held_by`, `dispute`, `individual`, `thread_sensitivity` and its "
                     "gate: a stem added there with no branch here would read UNKNOWN for everybody")


SAID_SLANTS = roster("said_slants")
TOLD_PAIRING_ARMS = roster("told_pairing_arms")


def told_pairing_on(fx) -> bool:
    """IS `Fixtures.told_pairing` `on` (B11.22, `H-495`), held to `rosters.yaml: told_pairing_arms`: an unknown arm raises, `_slant`'s rule."""
    arm = fx.get("told_pairing")
    if arm not in TOLD_PAIRING_ARMS:
        raise ValueError(f"told_pairing {arm!r} is not in rosters.yaml: told_pairing_arms {sorted(TOLD_PAIRING_ARMS)} (H-495)")
    return arm == "on"


def _slant(fx) -> str:
    """`Fixtures.said_slant`, held to `rosters.yaml: said_slants` (`H-196`): an unknown arm raises
    rather than silently reading the control. `ValueError` for this module's reason
    (the AX-2 allow-list)."""
    arm = fx.get("said_slant")
    if arm not in SAID_SLANTS:
        raise ValueError(f"said_slant {arm!r} is not in rosters.yaml: said_slants "
                         f"{sorted(SAID_SLANTS)} (H-196)")
    return arm


#: THE TIERS an `unshared_first` pick reads, in the vocabulary `rosters.yaml: said_slants` `arms.<arm>.prefers` names them (v12 B11.09, `08_FI_02`
#: edit 2). Each is a test of one claim; the roster says their ORDER and a name not here refuses at import (`_load_slant_arms`). `deed` is `is_deed`
#: (what a witness of the act deposits: a kind some row emits and none emits on refusal, `DEED_KINDS`, derived); `quantity` is a claim on a stem of
#: `data/verbs.py: QUANTITY_STEMS` (v12 B11.52, `16_PESSIMIST_FI_A` edit 5: what a rumour may garble and a liar may move), so an existence reading
#: (`exists:*`, stored 0/1) is in no tier but `other`.
_SLANT_TIERS = {
    "told": lambda c: bool(c.chain),
    "inferred": lambda c: c.source == "inferred",
    "deed": is_deed,
    "quantity": lambda c: str(c.predicate).partition(":")[0] in _verbs.QUANTITY_STEMS,
    "other": lambda c: True,
}


def _load_slant_arms(arms: dict, values, verb_table, tiers) -> dict:
    """`rosters.yaml: said_slants` `arms:`, checked and resolved: `{arm: (excluded predicates, tier order)}`. REFUSED AT IMPORT (`ValueError`, this module's
    reason: the AX-2 allow-list) when an arm is not one of `values`, an `excludes_kinds_of` member is no verb of the table (`lie_verbs`' rule,
    `data/verbs.py::_load_lie_verbs`), or a `prefers` member is no tier. The excluded predicates are DERIVED: every kind those rows emit, on success or on
    refusal, so a row that gains a kind is excluded with it."""
    out = {}
    for arm, spec in arms.items():
        if arm not in values:
            raise ValueError(f"rosters.yaml: said_slants.arms names {arm!r}, which is not one of its values {sorted(values)}")
        excluded = set()
        for v in (spec or {}).get("excludes_kinds_of") or ():
            row = verb_table.get(v)
            if row is None:
                raise ValueError(f"rosters.yaml: said_slants.arms.{arm}.excludes_kinds_of names {v!r}, and the verb table carries no such verb")
            excluded |= {*row.emits, *row.emits_on_refusal}
        prefers = tuple((spec or {}).get("prefers") or ())
        bad = [t for t in prefers if t not in tiers]
        if bad:
            raise ValueError(f"rosters.yaml: said_slants.arms.{arm}.prefers names {bad}, which are no tier of `_SLANT_TIERS` {sorted(tiers)}")
        out[arm] = (frozenset(excluded), prefers)
    return out


SLANT_ARMS = _load_slant_arms(roster_map("said_slants", "arms"), SAID_SLANTS, _verbs.VERB_TABLE, _SLANT_TIERS)


def _load_never_news(spec: dict, verb_table) -> tuple:
    """`rosters.yaml: said_slants` `never_news:` resolved: `(predicates never said, predicate stems never said, kinds never said of one's own deed)`."""
    missing = sorted(k for k in spec["kinds"] if k not in _verbs.EMITTED_KINDS)
    if missing:
        raise ValueError(f"rosters.yaml: said_slants.never_news.kinds names {missing}, which no verb row emits")
    predicates = set(spec["kinds"])
    if spec["refused"]:
        predicates.update(k for r in verb_table.values() for k in r.emits_on_refusal)
    failed = {k for r in verb_table.values() for k in r.failed_kinds()} if spec["own_failed"] else set()
    failed -= {k for r in verb_table.values() for band, ks in r.emits_by_degree.items() if band != "Failure" for k in ks}
    return frozenset(predicates), frozenset(spec["stems"]), frozenset(failed)


_NEVER_PREDICATES, _NEVER_STEMS, _NEVER_OWN = _load_never_news(NEVER_NEWS, _verbs.VERB_TABLE)


def is_news(c) -> bool:
    """v17 NEWS/2: MAY THE CLAIM BE PASSED ON AS NEWS. `doer` is stamped only where the holder did the deed, so `_NEVER_OWN` reads his own failures. That a thing exists is no news;
    that it is no more (`exists:<kind>` 0) is, unless his own act read it: a refused act leaves its doer the same cell (`exists:DocketItem` 0, `exists:petition` 0), and nothing ended."""
    own = c.doer is not None and c.doer == c.holder
    return not (c.predicate in _NEVER_PREDICATES or ((c.value or own) and str(c.predicate).partition(":")[0] in _NEVER_STEMS)
                or (c.predicate in _NEVER_OWN and own))


def _names_a_person(c) -> bool:
    """A conclusion (`concluded:<deed kind>`), his own or one he was told, that states who did it -- unless it names himself: an accused man does not lead with the charge."""
    return str(c.predicate).partition(":")[0] == _verbs.CONCLUDED_STEM and isinstance(c.value, str) and c.value != c.holder


def said_of(claims, subject, fx, teller: "Person | None" = None, *, tick: int = 0, weigh=None, news: bool = True) -> "Said | None":
    """WHAT THIS PERSON WOULD SAY ABOUT `subject`, as the `Said` a telling carries -- or `None` for
    nothing to say. Asked of the TELLER'S OWN claims at CHOOSE (`decision/options.py::opening_set`),
    never at WITNESS: what a telling passes on is decided when it is chosen, and rides the Act.

    ⚠ A `seen` CLAIM IS PASSED ON ONLY WHEN IT IS ALL THE TELLER HOLDS ABOUT THE SUBJECT (`R8.1`).
    The `seen` deposit lands in every co-located witness -- the teller included -- with an
    identical value, so without this the teller's NEWEST claim about a rung is almost always a
    `seen` the hearer already holds, the exact-triple guard at the told deposit suppresses it, and
    the told channel carries nothing. A rumour of
    a sighting still travels when a sighting is all the teller has.

    ⚠ THE COMPARATOR IS `LedgerReader`'s, BOTH TIMES. *Most recent, then most confident* lives once
    (`_best`); only the pool differs.

    ⚠ SLANT (v9 IN-18 `G3`, `H-196`): at `Fixtures.said_slant == "valence"`, with the `teller`
    given, the pool is first narrowed to the claims the teller judges MOST STRONGLY -- the largest
    `|deed_valence|` by the teller's own projected pursuits -- and the comparator picks among those;
    where no claim carries valence (every one 0) the pick is the unslanted one exactly. A teller
    passes on the deed that matters most to THEM, not the newest thing they hold. At `newest` (the
    CONTROL, shipped), with no `teller`, or with no `fx`, it is the unslanted pick and reads no
    pursuits.

    ⚠ SLANT `unshared` / `unshared_first` (v12 B11.09, `08_FI_02` edit 2-3, `rosters.yaml: said_slants` `arms:`): the pool first drops every claim whose
    predicate is a kind the `tell` or `lie` row emits (a telling is not passed on as news of itself), and `unshared_first` then narrows it to the first
    non-empty tier of its `prefers:` (`_SLANT_TIERS`) before the same comparator picks. Neither reads a ledger but the teller's or spends a draw.

    ⚠ B09.07 `weigh`: the closure the one comparator ranks by (`queries/person_q.py::ledger_weigh`, passed in by the caller), handed to `LedgerReader` as `epistemic.belief_contradicts` hands it, so a person
    passes on the belief he acts on. `None` (a hand-built read) is the plain comparator. ⚠ `LedgerReader._support`
    under a `weigh` ranks `latest_about` ACROSS predicates: a person passes on what he is SUREST of about a subject, not
    the newest thing he holds (decided at B09.07, `16_PESSIMIST_SC_B`).

    ⚠ v17 NEWS/2: WHAT IS NEVER NEWS (`rosters.yaml: said_slants` `never_news:`, `is_news`) leaves the pool AFTER the subject's deeds join it whenever anything else is there, and a
    conclusion that names another person is then picked before anything else, at every arm. `news=False` (a lie's pick, and a reading of what he knows) keeps the whole pool.

    ⚠ B11.22 (`08_FI_06` edit 2, `Fixtures.told_pairing` `on`): the pool is also the deeds `subject` DID (`attributed_deeds`: a witness asked about K can say
    `(V, person.died, True)`), and a pick of a `PAIRED_KINDS` deed carries the sighting `deed_doer` pairs it with as `Said.pairing` (`paired_sighting`) -- his own, or
    the told one on the deed's own chain, so the hand survives a retelling. At `off` (the control) the pool and the `Said` are as they were."""
    # B10.65: A MAN'S OWN `self:<key>` CLAIM IS WHAT HE BELIEVES OF HIMSELF, NOT HEARSAY, so it is never offered as news about himself (the seeding would otherwise make every holder a teller of his
    # own motives). Only the claim he made himself is skipped (no chain, held by its subject): a `self:` claim he was TOLD (a chain) is deposited as any told claim and is still said.
    # B11.83 (`U5c_VERBS_residue` §3 step 3): AND A MAN'S `absent` CLAIM (what a refused `with` taught HIM, `rosters.yaml: absence_claim`) IS NEVER OFFERED: nobody
    # else learns it, so it is not news he passes on (a hearer holding it would be the second holder the deposit exists to forbid).
    filed = _filed(claims or ())
    return _said(filed, _sayable(filed, subject, fx), fx, teller, tick, weigh, news)


def _sayable(filed: _Filed, subject, fx) -> list:
    """The claims of `filed` a telling about `subject` may pick among, in ledger order (`said_of`, whose notes say why each is in or out)."""
    pool = [c for c in filed.about_subject(subject) if c.predicate not in (ABSENT_PREDICATE, BESTED, *HINTS)
            and not (c.predicate.startswith(_SELF_STEMS) and not c.chain and c.holder == subject)]
    if cleared := filed.cleared.get(subject):          # ED-FA-0144: nor is a story they have heard taken back passed on
        pool = [c for c in pool if not _taken_back(c, cleared)]
    if fx is not None and told_pairing_on(fx):
        # B11.22 (`08_FI_06` edit 2): AT `told_pairing` `on` THE POOL ALSO HOLDS THE DEEDS `subject` DID (`attributed_deeds`, the one owner), so a
        # witness asked about K can say the death of V that K's hand did. Ledger order is kept: the comparator's tie goes to the first found.
        kept = {id(c) for c in pool}
        others = [c for c in attributed_deeds(filed, subject) if id(c) not in kept]
        if others:
            kept.update(map(id, others))
            pool = [c for c in filed.claims if id(c) in kept]
    return pool


def _said(filed: _Filed, pool: list, fx, teller, tick: int, weigh, news: bool = True) -> "Said | None":
    """`said_of`'s pick among `pool` (`_sayable`'s), a paired deed's sighting read off `filed`."""
    if news:
        pool = [c for c in pool if is_news(c)] or pool      # with nothing else to say he still says it: a row's `holds` conjunct needs a `said` (`issue`, `create_record`)
        pool = [c for c in pool if _names_a_person(c)] or pool
    if teller is not None and fx is not None and pool and _slant(fx) == "valence":
        axis_w = projected_axes(teller, fx.get("scar_weight_shift"), hold=fx.get("scar_hold"), mass=fx.get("scar_primary_mass"))
        strength = {id(c): abs(deed_valence(axis_w, c)) for c in pool}
        top = max(strength.values())
        if top > 0:
            pool = [c for c in pool if strength[id(c)] == top]
    if fx is not None and pool and _slant(fx) in SLANT_ARMS:
        # `unshared` / `unshared_first` (v12 B11.09): the transport's own kinds leave the pool; then, at an arm with `prefers`, the pool is narrowed to the
        # first non-empty tier of the claims that are not a `seen` one (a `seen` claim stays the last resort below). No ledger but the teller's, no draw.
        excluded, prefers = SLANT_ARMS[_slant(fx)]
        pool = [c for c in pool if c.predicate not in excluded]
        live = [c for c in pool if c.predicate != SEEN_PREDICATE]
        for tier in prefers:
            hit = [c for c in live if _SLANT_TIERS[tier](c)]
            if hit:
                pool = hit
                break
    if any(c.chain for c in pool):
        pool = LedgerReader(filed)._less_outseen(pool)      # LIES: nor does he pass on what his own eyes have since shown him is not so
    reader = LedgerReader(_Filed(pool), weigh, tick=tick, decay=0 if fx is None else fx.claim_decay())
    # The pool holds the subject's claims, and at `told_pairing` `on` the deeds he did: its members are what is asked, so no second subject test is made.
    c = reader._best(lambda c: c.predicate != SEEN_PREDICATE) or reader.belief_among()
    if c is None:
        return None
    # B11.22 (`08_FI_06` edit 2): A PAIRED DEED CARRIES THE SIGHTING THE TELLER PAIRS WITH IT -- his own, or the one his telling carried to him.
    pairing = paired_sighting(c, filed.seen) if fx is not None and told_pairing_on(fx) and c.predicate in PAIRED_KINDS and is_deed(c) else None
    return Said(c.subject, c.predicate, c.value, reader.present(c), c.chain, pairing, c.touched, c.seen_at)


def said_set(claims, subject, fx, teller: "Person | None" = None, *, pick=None, tick: int = 0, weigh=None, choose: bool = True) -> tuple:
    """THE CLAIMS A TELLER MAY CHOOSE AMONG TO SAY ABOUT `subject`: the top `Fixtures.said_choices` of `pick`'s ranking (v12 B11.10, `08_FI_02` edit 7), best first.
    `pick` is `said_of` (the default) or `lie_said_of`, the one pick this repeats: it asks for the best, drops every claim of that predicate about the subject
    from what it reads, and asks again, until it has the number or the teller has nothing more to say (so each member is a different predicate). `said_choices` 1
    is `pick` asked once of the ledger itself, today's single pick exactly, with no copy of it. `lie_said_of` gives every false value of the claim it picks
    (v12 B11.54): the count is of claims, and each claim is said every way it has, best claim first. `()` is nothing to say. A value that is not a whole number of 1
    or more raises (`telling_privacy`'s rule). `choose` False (a row `rosters.yaml: choice_sourced` does not give `said`) is the single pick whatever the fixture."""
    n = fx.get("said_choices") if choose else 1
    if isinstance(n, bool) or not isinstance(n, int) or n < 1:
        raise ValueError(f"said_choices {n!r} is not a whole number of 1 or more (B11.10)")
    if pick in (None, said_of):
        return _said_news(_filed(claims or ()), subject, fx, teller, n, tick, weigh)
    def picked(rest) -> tuple:
        # `lie_said_of` gives the tuple of every false value of the one claim it picked (v12 B11.54)
        return tuple(pick(rest, subject, fx, teller, tick=tick, weigh=weigh) or ())
    first = picked(claims)
    if not first:
        return ()
    rest = claims                          # a lie's pool is not narrowed to news
    out, claims_said = list(first), 1      # `n` counts CLAIMS; a claim may be said more than one way
    while claims_said < n:
        rest = [c for c in rest if not (c.subject == out[-1].subject and c.predicate == out[-1].predicate)]
        nxt = picked(rest)
        if not nxt:
            break
        out.extend(nxt)
        claims_said += 1
    return tuple(out)


def _bears_on_whose(c, subject: str) -> bool:
    """Whether losing the claim `c` may change which of the other claims are `subject`'s deeds (`_Filed.deeds`): a sighting, a hand or a doer's own claim says whose a paired deed is, a paper's content pairs a refusal, and a claim
    that they exist or a word from them makes `subject` a person known (`known_persons`)."""
    return (c.predicate in (SEEN_PREDICATE, HAND_PREDICATE) or _names_hand(c) or content_kind(c) is not None or (c.subject == subject and c.predicate == KNOWN_PERSON_CLAIM.get("predicate"))
            or bool(c.chain and c.chain[-1] == subject))


def _said_news(filed: _Filed, subject, fx, teller, n: int, tick: int, weigh) -> tuple:
    """`said_set` by `said_of`. v17 NEWS/2: only the first pick may be what is never news (with nothing else to say); a further choice beside it must be news.
    A pick's claims leave what is read for the next. That leaves the same pool less them, unless one of them bears on whose a deed is (`_bears_on_whose`): then the pool is looked for again."""
    said = _said(filed, _sayable(filed, subject, fx), fx, teller, tick, weigh)
    out = [said] if said is not None else []
    rest, pool, gone = filed if filed.only_news else filed.news, None, set()
    while said is not None and len(out) < n:
        cell = said.subject, said.predicate
        gone.add(cell)
        pool = _sayable(rest, subject, fx) if pool is None else pool
        if any(_bears_on_whose(c, subject) for c in rest.cells.get(cell, ())):
            rest = _Filed([c for c in rest.claims if (c.subject, c.predicate) not in gone])
            pool = _sayable(rest, subject, fx)
        else:
            pool = [c for c in pool if (c.subject, c.predicate) != cell]
        said = _said(rest, pool, fx, teller, tick, weigh)
        if said is not None:
            out.append(said)
    return tuple(out)


def drifted(before, band: float, sel: int, whole_band: bool = False):
    """A HELD NUMBER MOVED WITHIN `band`, SIGN-PRESERVING AND NEVER CROSSING ZERO -- `loop/witness.py::
    _told_value`'s numeric branch (v10 `15b`, r2 `02` §A.10.2's three clauses), shared so the
    liar's false number (`lie_said_of`) and the channel's lossy copy are ONE rule and not two. The three
    clauses: (1) `before` of 0, or a band that moves nothing (`ceil(band * |before|) < 1`, the control),
    comes back as it was; (2) otherwise a magnitude of `1 + sel % max_delta` and a direction from the next
    bit of `sel`; (3) a result that would reach or cross zero is clamped back to `before`'s own side.

    `whole_band` is the liar's reading of (2): the magnitude is the band's whole unit, `max_delta`, one step
    of `told_drift_band`'s size, not a draw within it. `sel` then only picks the direction (0: upward,
    clamped to the far side where upward would cross zero). No draw is spent by the caller either way."""
    max_delta = math.ceil(band * abs(before))
    if before == 0 or max_delta < 1:
        return before   # no sign to preserve at 0, or the band drifts nothing (control)
    magnitude = max_delta if whole_band else 1 + sel % max_delta
    after = before + magnitude if (sel // max_delta) % 2 == 0 else before - magnitude
    # §A.10.2: bounded AND signed -- `after` never crosses zero and never flips sign. A draw
    # that would do either is clamped back to the same side rather than discarded, so the
    # selection still spends exactly one hash and never re-draws.
    if before > 0 and after <= 0:
        after = before + magnitude
    elif before < 0 and after >= 0:
        after = before - magnitude
    return after


def lossy_copy(value, stem: str, sel: int, band: float, spare: Optional[str] = None, ceiling: Optional[int] = None):
    """v12 B26.07: A COPY MADE AT `Partial`, BY EXACTLY ONE OF TWO MECHANISMS AND NEVER BOTH -- the shape dispatch of `loop/witness.py::
    _told_value` (v10 `15b`, r2 `02` §A.10), moved here so a told copy and a written one (`create_record`'s `account`,
    `loop/effects_information.py`) are ONE rule. (1) A `content:<kind>` value whose addressee list holds more than one id loses exactly
    one, picked by `sel`, never `spare` (the hearer: a rumour never relieves him of a duty) and never the last (§A.10.1). (2) An AMOUNT
    (`value` a number on a `data/verbs.py: QUANTITY_STEMS` stem) moves within `band` (`drifted`, §A.10.2). Anything else is copied
    verbatim. A drifted CONDITION never passes `ceiling` (the callers pass `Fixtures.condition_scale`: a condition has a top and no other amount here does).
    Spends no draw: `sel` is the caller's hash."""
    if stem == RECORD_CONTENT.get("predicate") and isinstance(value, tuple):
        addressee = RECORD_CONTENT.get("addressee")
        to_ids = dict(value).get(addressee)
        if isinstance(to_ids, tuple) and len(to_ids) > 1:
            candidates = [i for i, tid in enumerate(to_ids) if tid != spare]
            if candidates:
                drop = candidates[sel % len(candidates)]
                new_to = tuple(tid for i, tid in enumerate(to_ids) if i != drop)
                return tuple((k, new_to if k == addressee else v) for k, v in value)
        return value
    if isinstance(value, (int, float)) and not isinstance(value, bool) and stem in _verbs.QUANTITY_STEMS:
        return _on_scale(drifted(value, band, sel), stem, ceiling)
    return value


def _on_scale(value, stem: str, ceiling: Optional[int]):
    """v17 NEWS/1: A SAID AMOUNT NEVER PASSES THE TOP OF ITS SCALE, whether misremembered (`lossy_copy`) or made up (`lie_said_of`). Only a condition has one (`Fixtures.condition_scale`)."""
    return min(value, ceiling) if ceiling is not None and stem == "condition" else value


def is_cell(c) -> bool:
    """Is `c` a claim on a CELL -- a slot that holds one value (`data/requires.py: CELL_STEMS`)? The one owner,
    read by `lie_said_of` and `queries/person_q.py::record`'s pairing."""
    return str(c.predicate).partition(":")[0] in CELL_STEMS


def lie_said_of(claims, subject, fx, teller: "Person | None" = None, *, tick: int = 0, weigh=None) -> tuple:
    """WHAT THIS PERSON WOULD SAY FALSELY ABOUT `subject`: `said_of`'s pick, over the teller's CELL claims
    only, with its value made false -- a TUPLE of `Said`, every false value he may choose among, `()` where
    there is no false value to say (v11 CR-27, M9 taken (a), the cell lie; H-198 rule (i); v12 B11.54,
    `16_PESSIMIST_SC_E` edits 2-3: a lie about an amount is formed in both directions and the liar's own
    choice picks one). Asked of the LIAR'S OWN claims at CHOOSE
    (`decision/options.py::opening_set`, for a row named in `rosters.yaml: lie_verbs`) and carried on the
    Act's `payload["said"]`, so WITNESS deposits it through the one told channel and reads no ledger.

    THE FALSE-VALUE RULE [ASSUMPTION; medium; Jordan to correct; revert: a different false-value rule]:
      * an AMOUNT (a number on a stem of `data/verbs.py: QUANTITY_STEMS`) is moved one whole step of
        `told_drift_band`'s unit by `drifted`, in BOTH directions -- upward (`sel` 0) then downward (`sel` the
        step, `ceil(band * |held|)`, whose direction bit is the downward one): sign-preserving and never crossing
        zero, `_told_value`'s own clauses and not a copy of them. `drifted`'s clamp returns the upward value for
        a downward step that would reach zero, so the two collapse to one there (duplicates are dropped). A
        held 0, or a band of 0, has no false number to say: `()`.
      * any OTHER number (an existence reading stored as 0/1) is negated by truthiness, `0 if held else 1`:
        the one false thing to say of it (B11.51).
      * a TRUTH VALUE becomes the other member of its closed roster, `(False, True)`. No draw is spent: the
        roster of every non-numeric cell value a ledger holds today has two members, so the other member is
        the only one (a roster with several would be drawn on `draw(actor, 'lie:<act id>')`, and the act has
        no id at CHOOSE, so none is built; it would be a WITNESS-side change).
      * anything else -- a value that is neither -- has no roster: `()`.
    A claim that is no CELL (`data/requires.py: CELL_STEMS`: a deed kind, a `seen` sighting, a `content:` or
    `shortfall:` claim) is never lied about: the pool is cells only, a lie about who did a deed is
    `lies_worth_telling`'s. The chain is EMPTY: the liar is the origin of what he says, so the hearer's claim reads
    `(liar,)` and a falsehood is never fathered on whoever told the liar the truth.

    ⚠ A FALSE VALUE IS NEVER THE HELD ONE, so the hearer's exact-triple guard (`loop/witness.py`) does not
    drop the deposit for a hearer who holds the cell firsthand: his claim and the lie then DISAGREE, which
    is the pair `queries/person_q.py::record` counts against the liar (`H-183`).

    `weigh` (B09.07) is `said_of`'s: the one comparator the liar reads the cell he lies about by."""
    cells = [c for c in _filed(claims or ()).about_subject(subject) if is_cell(c)]
    said = said_of(_Filed(cells), subject, fx, teller, tick=tick, weigh=weigh, news=False)
    if said is None:
        return ()
    held = said.value
    if isinstance(held, bool):
        falses = [not held]
    elif isinstance(held, (int, float)):
        stem = said.predicate.partition(":")[0]
        if stem in _verbs.QUANTITY_STEMS:
            # an AMOUNT moves one whole step each way (v12 B11.54): `sel` 0 is upward, `sel` the step (`max_delta`) the downward selector; of a thing at the top of its scale only the lower is left
            band = fx.get("told_drift_band")
            step = math.ceil(band * abs(held))
            falses = [_on_scale(drifted(held, band, sel, whole_band=True), stem, fx.get("condition_scale")) for sel in (0, step)]
        else:
            # an existence reading stored as 0/1 is negated by truthiness (v12 B11.51, `16_PESSIMIST_FI_A` edit 3)
            falses = [0 if held else 1]
    else:
        return ()
    out: list = []
    for false in falses:
        if false != held and false not in out:
            out.append(false)
    return tuple(Said(said.subject, said.predicate, false, said.confidence, (), as_of=said.as_of) for false in out)


#: THE KIND EMITTED WHEN SOMEBODY IS CALLED A LIAR TO THEIR FACE, before everybody there (`verb_table.yaml`: `tell`, `lie`): the deed of whoever calls it. It says what they believe.
LIE_CALLED = "lie.called"
#: The kind of the forging of a paper.
FORGED_KIND = "record.forged"
#: And what everybody there learns of the one called a liar: who called it, over what kind of thing, said of whom, to whom (`lied_of`, the four joined by `ERRAND_SEP`).
LIED_OF = "lied_of"
#: What a lie gains its teller, carried on the act (`LIE_GAIN_KEY`), with whom it is told against (`LIE_AGAINST_KEY`).
LIE_GAIN_KEY, LIE_AGAINST_KEY = "gain", "against"
HIDES, HARMS, DELAYS = "hides", "harms", "delays"


def distrusts(p: Person, teller: Optional[str], fx) -> bool:
    """WHETHER `p` GIVES `teller`'S WORD NO CREDIT (LIES), where it can only be taken or left: they think ill of them by a whole step of regard (`MEMBER_BAND`), or rely on them too little
    (`relied_on`; `rosters.yaml: word_faults`, `no_credit`). [ASSUMPTION; Jordan to correct: one step.]"""
    return relied_on(p, teller) < FAULT_SCALE["no_credit"] or regard(p, teller, fx) <= MEMBER_BAND


def stands_above(p: Person, high: str, low: str) -> tuple:
    """`(how many ranks `high` stands above `low`, whether `low` owes them faith)`, as `p` knows it: 0 ranks for an equal or anyone beneath. Faith is owed to the King by everybody, to the head of one's own house or
    Church, and to whoever one has sworn an oath to. Their own ledger and ties (AX-2)."""
    if high == low:
        return 0, False
    stations = [own_station(p) if x == p.id else named_station(p.ledger, x) for x in (high, low)]
    mine = {t.object for t in p.tenures if t.kind == "hold" and t.live}
    heads = {HEAD_SEAT.get(f) for f in (SOVEREIGN_FACTION, *_houses_of(p, low))}
    heads |= {c.touched for kind in DUTY_OATHS for c in _filed(p.ledger).cell(low, kind)}
    return max(0, stations[0] - stations[1]), high in heads or any(seat in mine if high == p.id else high in _sat(p, seat) for seat in heads if seat in SEAT_ROW_BY_ID)


def fault_weight(p: Person, act: str, about: Optional[str], by: str, kind: Optional[str] = None) -> float:
    """HOW GRAVE, AS `p` SEES IT, IT IS OF `by` TO DO `act` (`rosters.yaml: word_faults`: a lie, a forged paper, a secret watch, a plot) ABOUT OR AGAINST `about`, from 0 to `most`: little among equals, more for each rank
    `about` stands above them, and more again against somebody they owe faith (`stands_above`), or where what was said, `kind`, is a thing that costs a life, a liberty or a post."""
    ranks, faith = (0, False) if about is None else stands_above(p, about, by)
    weight = WORD_FAULTS[act] * (1.0 + FAULT_SCALE["a_rank"] * ranks) * (FAULT_SCALE["faith"] if faith else 1.0) * (FAULT_SCALE["deadly"] if HARM_GRADES.get(kind, 0) >= FAULT_SCALE["deadly_from"] else 1.0)
    return min(weight, FAULT_SCALE["most"])


def faults_known(p: Person, x: str, heard: bool = True) -> dict:
    """`{fault: (the claim `p` first knew it by, how much it weighs with them)}`: each thing `p` knows of `x` that makes their word worth less, once however often it is told, twice as grave where it was done to `p`.
    Not a plot, where `x` has let them in on one, which is not being found out. Where `x` was called a liar, `p` takes the side of whichever of the two is the dearer to them, and the accuser's where neither is. What they were only told (`heard`) counts unless they saw a
    fault of its teller's for themself. Their own ledger and ties, and never `regard`, which reads this."""
    out: dict = {}
    filed = _filed(p.ledger)
    for c in filed.faults.get(x, ()) if x != p.id else ():
        if c.chain and (not heard or c.teller == x or faults_known(p, c.teller, False)):
            continue
        about, to, kind = c.touched, None, None
        if c.predicate == LIED_OF:
            accuser, kind, about, to = str(c.value).split(ERRAND_SEP)
            if accuser != p.id and stance_toward(p, accuser) + own_worth(p, accuser) < stance_toward(p, x) + own_worth(p, x):
                continue
        elif about in (None, x):
            continue                    # a claim about the one it was done to, or the thing it was done with
        elif c.predicate == _PLOTTED and about != p.id and any(str(d.predicate).startswith("plot.") and not d.chain for d in filed.deeds.get(x, ())):
            continue
        key = c.predicate, c.value, about, c.seen_at[0]
        if key not in out:
            out[key] = c, fault_weight(p, c.predicate, about, x, kind) * (FAULT_SCALE["to_oneself"] if p.id in (about, to) else 1.0)
    return out


def relied_on(p: Person, x: Optional[str]) -> float:
    """HOW FAR `p` RELIES ON `x`, 1 for anybody they know no fault of, towards 0 (ED-FI-0062): `1 / (1 + F)`, `F` the weight of the faults they know of (`faults_known`). It wears off by `wear` for each later season in which
    `x` told them something and nothing `p` has seen shows it false; never by time alone, and honest dealing before a fault buys nothing off it. One lie about an equal halves it; one about the King leaves a tenth."""
    if x is None or x not in _filed(p.ledger).faults:
        return 1.0

    def work_out() -> float:
        known = sorted((c.when, weight) for c, weight in faults_known(p, x).values())
        if not known:
            return 1.0
        told = [c for c in p.ledger if c.chain and c.teller == x and c.chain[0] != p.id]
        honest = sorted({c.when for c in told} - {c.when for c in told if shown_false(p, c)} - {when for when, _ in known})
        total, last = 0.0, None
        for when, weight in (*known, (math.inf, 0.0)):
            total = max(0.0, total - FAULT_SCALE["wear"] * sum(last is not None and last < s <= when for s in honest)) + weight
            last = when
        return 1.0 / (1.0 + total)
    return once_as_they_stand(p, ("relied", x), work_out)


def doubt_steps(p: Person, x: Optional[str]) -> float:
    """What `p`'s want of reliance on `x` takes off trusting them with anything, in steps of feeling: a promise of theirs, a post, a secret, a part in a plot."""
    return FAULT_SCALE["trust_steps"] * (1.0 - relied_on(p, x))


def saw_it_so(p: Person, said) -> bool:
    """Whether `p` saw for themself what `said` says."""
    return said is not None and any(c.firsthand and (c.subject, c.predicate, c.value, c.touched) == (said.subject, said.predicate, said.value, said.touched) for c in p.ledger)


def believes_otherwise(p: Person, said, hand: Optional[str], fx, tick: int) -> bool:
    """DOES `p` FIRMLY BELIEVE `said` IS NOT SO (FORGERIES): their own eyes show it (`shown_false`), or they have been told otherwise of that same day, or of a death before it, and believe it."""
    if said.as_of is None:
        return False
    at, stem = tuple(said.as_of), str(said.predicate).partition(":")[0]
    if stem in _verbs.QUANTITY_STEMS:      # an amount comes and goes: nobody is firm about one but of a day they looked themselves
        looks = [c.value for c in _filed(p.ledger).cell(said.subject, said.predicate) if c.firsthand and c.seen_at == at]
        return bool(looks) and said.value not in looks
    if is_deed(said) and not any(said.predicate in o.events for o in offences()):      # two may lose an argument in one day: nobody quarrels over who did a thing that wronged nobody
        return False
    if shown_false(p, said, hand):
        return True
    if not is_cell(said):
        return False
    if said.predicate == KNOWN_PERSON_CLAIM.get("predicate"):
        return bool(said.value) and believed_dead(p, said.subject, fx) and any(not c.value and c.seen_at <= at for c in _filed(p.ledger).cell(said.subject, said.predicate))
    b = LedgerReader(p.ledger, ledger_weigh(p, fx, tick), tick=tick, decay=fx.claim_decay())._rank(_filed(p.ledger).cell(said.subject, said.predicate))
    return b is not None and b.value != said.value and b.seen_at == at


def words_worth_forging(p: Person, against: str, reader: str, fx, knows: Callable, feels: Callable, *, tick: int = 0) -> tuple:
    """WHAT A FORGED PAPER WOULD SAY OF `against` TO TURN `reader` FROM THEM, each a `Said`, the first the best (ED-FA-0160): a wrong of the forger's own put on them, where the reader has raised it
    (`lies_worth_telling`), then, where the two are of one house, a promise to that house broken, then a secret bargain against the reader himself. Of `p`'s own ledger; it need
    never have happened. Nothing he has forged before of the same person: no second letter of the same bargain, nor of a promise broken to the same house. `knows` is `lies_worth_telling`'s. [ASSUMPTION; Jordan to correct: these, and their order; NOT BUILT: a debt, a claim to land or birth, a troop's place]"""
    at = max((c.seen_at for c in p.ledger), default=(tick, 0))
    full = fx.get("confidence_default")
    out = [s for s, gain, whom in lies_worth_telling(p, against, reader, fx, knows, feels, tick=tick) if gain == HIDES and whom == against]
    house = house_of(p, against)
    if house is not None and house == house_of(p, reader):
        out.append(Said(against, _WORD_BROKEN, True, full, (), None, house, at))
    out.append(Said(against, _PLOTTED, True, full, (), None, reader, at))
    mine = doubted([c for c in p.ledger if c.doer == p.id])
    told = [word for c in p.ledger if c.subject in mine for word in claim_words(c)]
    return tuple(s for s in out if not any((t.subject, t.predicate, t.touched) == (s.subject, s.predicate, s.touched) for t in told))


#: The deed of a secret bargain against somebody, and of a word given to a house and broken: what a forged letter may say was done.
_PLOTTED, _WORD_BROKEN = "plot.laid", "commitment.ended"


def paper_words(content) -> tuple:
    """LITERATURE (ED-IN-0653): WHAT A PAPER SAYS, each a `Said`, in its order: an account's or petition's `said`, then whatever a longer writing says `further`. `content` is the Record's `subject_matter`, or a
    content claim's, frozen. A thing nobody signed is the word of an unknown hand, and one unsigned paper bears out no other: they are one witness [ASSUMPTION; Jordan to correct]. Each thing may have a writer of its own."""
    content = dict(content or ())
    out = []
    for word in (content.get(ACCOUNT_SAID_KEY), *(content.get(ACCOUNT_FURTHER_KEY) or ())):
        if word and isinstance(word, (dict, tuple)):
            said = Said(**dict(word))
            out.append(said._replace(chain=tuple(said.chain) or (UNKNOWN_HAND,)))
    return tuple(out)


def as_read(p: Person, content):
    """LITERATURE (ED-IN-0657): A PAPER'S CONTENT AS `p` CAN READ IT: whole, but for one in a tongue they do not read, which tells them what it is about and in what tongue, and nothing it says."""
    if not isinstance(content, dict) or content.get(ACCOUNT_TONGUE_KEY) in (None, *p.tongues):
        return content
    return {k: v for k, v in content.items() if k not in (ACCOUNT_SAID_KEY, ACCOUNT_FURTHER_KEY)}


def claim_words(c) -> tuple:
    """The things said by the paper whose content the claim `c` is (`paper_words`), or `()`."""
    return paper_words(content_said(c))


def rests_on_paper(c, word) -> bool:
    """DOES THE CLAIM OR `Said` `c` REST ON WHAT A PAPER SAID (`word`, its `Said`): the same thing, had first from whoever the paper is the word of (`loop/witness.py` deposits a read paper's word
    with the paper's own chain). Word of it from the same writer by another road is taken for the same, since nothing tells them apart."""
    return word is not None and (c.subject, c.predicate, c.value, c.touched) == (word.subject, word.predicate, word.value, word.touched) and tuple(c.chain)[:len(word.chain)] == tuple(word.chain)


def shown_false(p: Person, said, hand: Optional[str] = None) -> bool:
    """DO `p`'S OWN EYES SHOW `said` (a `Claim`, or a `Said` carrying `as_of`) WAS FALSE WHEN IT WAS SAID TO BE SO (LIES)? The one test of knowing better; his ledger and nothing else.
      * somebody is dead: he saw them alive then or later, or is the one named; somebody lives: he had already seen them gone;
      * any other cell: he looked that season and never found it so (what he saw another season may have changed since);
      * who did a deed (`hand`, where a sighting rides beside it, else its subject): he saw that very deed done by somebody else, or is the one named and did no such thing."""
    at = said.seen_at if isinstance(said, Claim) else said.as_of
    if at is None:
        return False
    at, filed, exists = tuple(at), _filed(p.ledger), KNOWN_PERSON_CLAIM.get("predicate")
    if said.predicate == exists:
        if said.value:
            return any(c.firsthand and not c.value and c.seen_at <= at for c in filed.cell(said.subject, exists))
        return said.subject == p.id or filed.alive.get(said.subject, (-1 << 60, 0)) >= at
    if is_cell(said):
        looks = [c.value for c in filed.cell(said.subject, said.predicate) if c.firsthand and c.seen_at[0] == at[0]]
        return bool(looks) and said.value not in looks
    if not is_deed(said):
        return False
    paired = said.predicate in PAIRED_KINDS
    doer = hand if paired else said.subject
    if doer is None or not paired and said.touched == said.subject:
        return False
    mine = [c for c in p.ledger if c.predicate == said.predicate and c.firsthand and c.seen_at == at]
    if doer == p.id:
        # his own deed, of that day or an earlier one: news of it may have been long on the road
        return not any(c.predicate == said.predicate and c.firsthand and c.touched == said.touched and c.seen_at <= at and (c.doer == p.id or not paired and c.subject == p.id != c.touched) for c in p.ledger)
    seen = _seen_index(p.ledger)
    known = {p.id, *known_persons(p.ledger, p.id)}
    did = {deed_doer(c, seen) for c in mine if c.subject == said.subject} if paired else {c.subject for c in mine if c.touched == said.touched != c.subject and c.subject in known}
    return bool(did - {None}) and doer not in did


def is_offence(c) -> bool:
    """Does the claim or `Said` `c` say that a wrong the law knows (`offences.yaml`) was done?"""
    return is_deed(c) and any(c.predicate in o.events for o in offences())


def asked_to_account(p: Person, c: Claim, hearer: str) -> bool:
    """DOES `p` BELIEVE `hearer` KNOWS THAT HIS OWN WRONG `c` WAS DONE, AND NOT BY WHOM: they have told him of it, by the paper, the plot, or whatever or whoever it was done to, and named nobody (`loop/witness.py` keeps what one is told of a wrong
    of one's own, though one knew it); and he has told them no lie since, so each hearer is answered once. His own ledger (AX-2). [ASSUMPTION; Jordan to correct: that what they have told him is what he goes by; what they know and have not said, he
    does not guess]"""
    told = [k for k in p.ledger if k.chain and k.teller == hearer and k.predicate == c.predicate and is_deed(k)]
    if not told:
        return False
    things = {k.subject for k in p.ledger if k.firsthand and k.doer == p.id and k.predicate == c.predicate and k.seen_at == c.seen_at} | ({c.subject} if c.predicate in PAIRED_KINDS else set())
    raised = [k for k in told if k.subject in things]
    seen = _filed(p.ledger).seen
    if not raised or any(k.subject == p.id or k.predicate in PAIRED_KINDS and deed_doer(k, seen) is not None for k in raised):
        return False
    last = max((k.when, k.lap) for k in raised)
    return not any(k.doer == p.id and k.touched == hearer and str(k.predicate).startswith("news.") and (k.when, k.lap) >= last for k in p.ledger)


def lies_worth_telling(p: Person, subject: str, hearer: Optional[str], fx, knows: Callable, feels: Callable, *, tick: int = 0, weigh=None) -> tuple:
    """WHAT `p` GAINS BY SAYING FALSELY OF `subject` TO `hearer`: `((Said, gain, against), ...)`, `()` where a lie would serve nothing, and then none is offered (LIES). His own ledger and Tenures.

      * A DEED PUT ON ANOTHER: a wrong (`offences.yaml`) he did, or saw a third person do, told as done by somebody he thinks ill of: `hides` his own, else `harms`. The gravest, his own first. His own only to somebody he believes knows
        that it was done and not by whom (`asked_to_account`), and once: told to anybody else it would only make the thing known.
      * A DEATH: somebody he thinks ill of who holds an office is said to be dead to one of their own people who stands below them (`harms`: who obeys a dead lord?). It is soon found out, so
        he says it of nobody who is about where he is, and not once he has spoken of them this season.
      * A STORE: what he keeps in a place of his own, said to be less than it is to somebody of a higher office than his (`delays` what they would ask of it).

    `knows` is his belief of what the hearer, or anybody else about him, already has (`decision/options.py::_known_about`): nobody lies before somebody he takes to have seen the truth, nor
    puts a deed on somebody who is there to deny it, nor speaks of what was done where they both are to one who was about then, nor lies again in the season he was caught at it; `feels` is his regard for a person. Each `Said` carries the time
    of what the liar truly knows, so whoever looked later knows better. [ASSUMPTION; Jordan to correct: these gains and their conditions; NOT BUILT: a lie to win a post or a favour.]"""
    if hearer is None or subject is None or any(c.predicate == LIE_CALLED and c.doer == p.id and c.when == tick for c in p.ledger):
        return ()
    filed, exists, here = _filed(p.ledger), KNOWN_PERSON_CLAIM.get("predicate"), present_persons(p.ledger, p.id)
    out: list = []
    people = known_persons(p.ledger, p.id)
    others = [x for x in people if x not in (hearer, subject)]
    foe = (min((x for x in others if x not in here), key=lambda x: (feels(x), x), default=None) if any(c.subject == subject and c.predicate in PAIRED_KINDS for c in p.ledger) else None)
    wrongs = []
    moved, met = _last_moved(p.ledger, p.id) or (-1 << 60, 0), min((c.seen_at for c in p.ledger if c.firsthand and getattr(c.value, KNOWN_PERSON_CLAIM.get("seen_term"), None) == hearer), default=None)
    for c in p.ledger:
        if met is not None and met <= c.seen_at >= moved:
            continue                        # done here, and the hearer was about the place by then
        if not is_deed(c) or c.chain or not c.firsthand:
            continue
        rank = next((n for n, o in enumerate(offences()) if c.predicate in o.events), None)
        if rank is None or c.predicate in PERSON_SUBJECT_KINDS or knows(c):
            continue
        if (deed_doer(c, filed.seen) if c.predicate in PAIRED_KINDS else c.subject) == p.id and not asked_to_account(p, c, hearer):
            continue
        if c.predicate in PAIRED_KINDS:
            sight = paired_sighting(c, filed.seen) if c.subject == subject else None
            if sight is not None and foe not in (None, sight.who) and feels(foe) < 0:
                wrongs.append(((sight.who != p.id, rank, c.id), c, replace(sight, who=foe, marks=None), foe, sight.who))
        elif c.subject != subject and c.touched != c.subject and (c.subject == p.id or c.subject in others) and subject in people and subject not in (c.touched, hearer, *here) and feels(subject) < 0:
            wrongs.append(((c.subject != p.id, rank, c.id), c, None, subject, c.subject))
    if wrongs:
        _, c, pairing, blamed, doer = min(wrongs, key=lambda x: x[0])
        out.append((Said(c.subject if pairing else subject, c.predicate, True, present_confidence(c.confidence, c.when, tick, fx.claim_decay()), (), pairing, c.touched, c.seen_at),
                    HIDES if doer == p.id else HARMS, blamed))
    alive = filed.alive.get(subject)
    if (alive is not None and subject not in (p.id, hearer, *here) and feels(subject) < 0 and named_station(p.ledger, subject) > named_station(p.ledger, hearer)
            and (house := house_of(p, subject)) is not None and house_of(p, hearer) == house and not believed_dead(p, subject, fx)
            and not any(c.doer == p.id and c.subject == subject and c.when == tick and c.predicate.startswith("news.") for c in p.ledger)
            and not any(knows(c) for c in p.ledger if c.predicate == SEEN_PREDICATE and getattr(c.value, KNOWN_PERSON_CLAIM.get("seen_term"), None) == subject)):
        out.append((Said(subject, exists, 0, fx.get("confidence_default"), (), as_of=alive), HARMS, subject))
    if any(t.live and t.object == subject and t.kind in ("hold", "reside") for t in p.tenures) and named_station(p.ledger, hearer) > own_station(p):
        stores = [c for c in p.ledger if c.subject == subject and str(c.predicate).partition(":")[0] == "stores"]      # who stands by while he counts does not learn the count
        held = said_of(stores, subject, fx, p, tick=tick, weigh=weigh, news=False)
        if held is not None:
            out.extend((s, DELAYS, None) for s in lie_said_of(stores, subject, fx, p, tick=tick, weigh=weigh) if 0 <= s.value < held.value)
    return tuple(out)


def confided_outside(claims, said: "Said", hearer: str) -> Optional[tuple]:
    """v9 IN-18 `G6`: DOES A COPY OF `said` IN `claims` HOLD A CONFIDENCE CIRCLE `hearer` IS OUTSIDE? That circle, or `None`.
    The copy is the claim with the said `(subject, predicate, value, chain)` -- the four fields
    `said_of` copies out of it above, so the match lives beside the copy it inverts. A circle is a
    tuple `Claim.visibility` (a confided telling's deposit, `loop/witness.py::_circle_of`); `"own"`
    is none. `claims` is the TELLER'S OWN ledger, passed by the fold (`loop/resolve.py::
    _confidence_broken`). Asker-less like its sibling `said_of`; a `PersonInterior` exists
    (`state/carriers.py`) but no act carries one to the fold, so `claims` is the live ledger;
    graded CONVENTION either way."""
    return next((c.visibility for c in claims if isinstance(c.visibility, tuple) and hearer not in c.visibility and _passed_on_as(c, said)), None)


def believed_known(p: Person, hearer: str) -> Callable:
    """A test `c -> bool`: does `p` BELIEVE `hearer` already has the claim `c`? The hearer told it him or did the deed (`attributed_deeds`), or `p` saw it himself at a moment
    he also saw the hearer (`seen.who`). His ledger is read once here, not once per claim."""
    with_him = {(s.when, s.lap) for s in p.ledger if s.predicate == SEEN_PREDICATE and s.source == "firsthand" and getattr(s.value, "who", None) == hearer}
    theirs = {c.id for c in attributed_deeds(p.ledger, hearer)}
    return lambda c: hearer in c.chain or c.id in theirs or (c.source == "firsthand" and not c.chain and (c.when, c.lap) in with_him)


def wrong_known(p: Person, on: str, hearer: str) -> Optional["Said"]:
    """FIELDWORK: THE GRAVEST WRONG `p` KNOWS `on` DID (`listed_wrong`), as they would tell `hearer` of it, whose hand it was with it. `None` where they know of none that `hearer` is not taken to know (`believed_known`)."""
    known = believed_known(p, hearer)
    fresh = [c for c in p.ledger if not known(c)]
    said = (listed_wrong(fresh, on) or (None,))[0]
    if said is None or said.predicate not in PAIRED_KINDS:
        return said
    return next((said._replace(pairing=paired_sighting(c, _seen_index(fresh))) for c in fresh if _passed_on_as(c, said)), said)


def _passed_on_as(c, said: "Said") -> bool:
    """Is `c` the claim `said` passes on: the four fields `said_of` copies out of it."""
    return (c.subject, c.predicate, c.value, c.chain) == (said.subject, said.predicate, said.value, tuple(said.chain))


def whose_hand(p: Person, said: "Said") -> Optional[tuple]:
    """FIELDWORK: `(who did the deed `said` tells of, that deed told with their name)`, as `p` holds it, where `said` is about the one or the thing it was done to; `None` where it is no such deed, or `p` does not know who
    did it. One reading of whose a deed was (`_concluded`); `p`'s own among them."""
    if not is_deed(said):
        return None
    its = [c for c in _filed(p.ledger).cell(said.subject, said.predicate) if _passed_on_as(c, said)]
    at = {(x.when, x.lap, x.chain) for x in its}
    if said.predicate in PAIRED_KINDS and said.subject != p.id and any(x.doer == p.id for x in its):       # `p`'s own blow, whoever else was hurt in the fight
        sight = next((c.value for c in p.ledger if c.predicate == SEEN_PREDICATE and c.value.who == p.id and (c.when, c.lap, c.chain) in at), None)
        return None if sight is None else (p.id, said._replace(pairing=sight))
    for c, to, doer in _concluded(p.ledger, "", (said.predicate,)) if its else ():
        if to == said.subject != doer and (c.when, c.lap, c.chain) in at:
            return doer, (said._replace(pairing=paired_sighting(c, _seen_index(p.ledger))) if c.predicate in PAIRED_KINDS else cited_said(c)._replace(confidence=said.confidence))
    return None


def gives_away(p: Person, hearer: str, said: "Said") -> dict:
    """FIELDWORK: WHOM `p` GIVES AWAY BY TELLING `hearer` `said`, as `p` has it: `{"wrong": whoever did it, "confidence": whoever told them in confidence}`, either left out where there is nobody; only the second where
    they are one person, whose own confession it was. A wrong is a deed `offences.yaml` lists, laid at the door of a person `p` knows, or is tied to, and holds did it (`charge_offence`): never of the place, the paper or the
    person it was done to. Nobody gives `hearer` away to themself, nor tells them what they are taken to know already (`believed_known`)."""
    known = believed_known(p, hearer)
    if hearer in said.chain or any(known(c) for c in p.ledger if _passed_on_as(c, said)):
        return {}
    people = {p.id, *known_persons(p.ledger, p.id), *(t.object for t in p.tenures if t.kind in ("kin", TIE_KIND))} - {hearer}
    hands = (x for x in (said.subject if said.touched != said.subject else None, getattr(said.pairing, "who", None)) if x in people)
    own = getattr(said.pairing, "who", None) == p.id and any(said.predicate in o.events for o in offences())       # their own blow, which their eyes lay at nobody's door (`deed_doer`)
    wrong = p.id if own else next((x for x in hands if charge_offence(p.ledger, x, said)[1] is not None), None)
    if wrong is None and said.predicate == SEEN_PREDICATE and (who := getattr(said.value, "who", None)) in people:       # to say they were seen at it says who did what was done there then
        about = _filed(p.ledger).about_subject(said.subject)
        then = {(x.when, x.lap, x.chain) for x in about if _passed_on_as(x, said)}
        wrong = who if any((c.when, c.lap, c.chain) in then and (its := whose_hand(p, cited_said(c))) is not None and its[0] == who and charge_offence(p.ledger, who, its[1])[1] is not None for c in about) else None
    told = next((x for x in confided_outside(p.ledger, said, hearer) or () if x != p.id), None)
    return {k: x for k, x in (("wrong", None if wrong == told else wrong), ("confidence", told)) if x is not None}


def how_dear(p: Person, x: str, own: Optional[float] = None) -> float:
    """HOW DEAR `x` IS TO `p`, in stance steps, at least 0: `p` to themself by `rosters.yaml: own_worth`, another by how far liked, and never less than being `p`'s own is worth (`own_by`, or `own` where the caller has read it)."""
    if x == p.id:
        return float(OWN_WORTH["self"])
    liking = stance_toward(p, x)
    return max(0.0, liking + _over(liking, own_by(p, x)[1] if own is None else own))


def telling_costs(p: Person, hearer: str, said: "Said") -> float:
    """FIELDWORK: WHAT `p` STANDS TO LOSE BY TELLING `hearer` `said`, in stance steps: how dear whoever it gives away is to them (`gives_away`, `how_dear`), the dearest alone; and a confidence is a promise, never worth
    less to them than a friend is. 0 for a trifle. [ASSUMPTION; medium; Jordan to correct]"""
    return max((max(how_dear(p, x), OWN_WORTH["friend"] if why == "confidence" else 0.0) for why, x in gives_away(p, hearer, said).items()), default=0.0)


def unease(p: Person, hearer: str, on: str, said: "Optional[Said]", false: bool, fx, tick: int = 0, there: tuple = ()) -> float:
    """FIELDWORK (ED-FI-0061): HOW UNEASY `p` IS, 0 TO 1, AS THEY ANSWER `hearer` ABOUT `on`: the largest of
      * what they keep back, or have just given up: what telling the worst of it costs them (`telling_costs`);
      * a lie, the less the better they are at deceit;
      * the matter itself: what they tell is a harm done to them or to somebody dear, the graver and the dearer the more; or it is somebody whose office stands above theirs, the further the more, and half as much at most;
      * who is listening, `hearer` or one of `there`: how ill they think of them.
    So the honest may be uneasy, and a practised liar with nothing at stake is not. Their own memory and ties. `said`: what they told, or `None`. [ASSUMPTION; medium; Jordan to correct]"""
    worst = [x for x in (None if false else said, said_of(p.ledger, on, fx, p, tick=tick), wrong_known(p, on, hearer)) if x is not None]
    worst += [full[1] for x in worst if (full := whose_hand(p, x)) is not None]
    kept = max((telling_costs(p, hearer, x) for x in worst), default=0.0) / OWN_WORTH["self"]
    lie = 1.0 - (p.capability or {}).get("deceit", 0) / CAPABILITIES["deceit"].ceiling if false else 0.0
    hurt = None if said is None or false or said.predicate not in HARM_GRADES else _done_to(said)
    dread = 0.0 if hurt is None else HARM_GRADES[said.predicate] / max(HARM_GRADES.values()) * how_dear(p, hurt) / OWN_WORTH["self"]
    theirs = max((seat_rank(seat) for seat in {c.subject for c in p.ledger if c.predicate == HELD_BY_PREDICATE and c.value == on} if believed_holder(p, seat) == on), default=0)      # by who is believed to sit, as whom one may call on is (`world_q.officers_heard_of`)
    mighty = (theirs - own_station(p)) / (2 * (len(RUNG_KINDS) - 1)) if on != p.id else 0.0
    fear = max(-stance_toward(p, x) for x in (hearer, *there)) / OWN_WORTH["self"]
    return max(0.0, min(1.0, max(kept, lie, dread, mighty, fear)))


def misfits(p: Person, on: str, teller: str, said: "Optional[Said]") -> bool:
    """FIELDWORK (ED-FI-0061): DOES WHAT `teller` ANSWERED ABOUT `on` NOT FIT WHAT `p` REMEMBERS: it says otherwise than their own eyes (`shown_false`), or than a later look they have heard of the same season (`contradicts`: what was so before may have changed since), or it
    passes over a wrong they know `on` did, or leaves out who did a thing where they know who. Which of the two is right it does not say. `said` is `None` where the teller said they knew nothing. Their own memory alone."""
    known = (listed_wrong(p.ledger, on) or (None,))[0]
    if known is not None and teller not in known.chain and (said is None or said[:3] != known[:3] and (said.predicate, said.as_of) != (known.predicate, known.as_of)):
        return True
    if said is None:
        return False
    if is_deed(said) and getattr(said.pairing, "who", None) is None and any(c.seen_at == said.as_of and teller not in c.chain and whose_hand(p, cited_said(c)) is not None for c in _filed(p.ledger).cell(said.subject, said.predicate)):
        return True
    return shown_false(p, said, getattr(said.pairing, "who", None)) or (
        is_cell(said) and said.predicate != KNOWN_PERSON_CLAIM.get("predicate") and said.as_of is not None
        and any(contradicts(c, said) and c.seen_at >= tuple(said.as_of) and c.seen_at[0] == said.as_of[0] and c.chain[-1:] != (teller,) for c in _filed(p.ledger).cell(said.subject, said.predicate)))


def content_said(c) -> "dict | None":
    """WHAT A HELD DOCUMENT'S CONTENT CLAIM SAYS: the value of a `content:<kind>` claim (or `Said`)
    as a key -> value dict (`rosters.yaml: record_kinds.content`), `None` for any other predicate or
    a claim with no value. It is the one reader
    of that claim's shape that `ledger_names`, `world_q.named` and `decision/options.py::
    _from_content_claim` share (`loop/witness.py`'s Partial-telling rewrite guards it its own way, on a tuple value)."""
    stem, sep, _ = str(c.predicate).partition(":")
    if not sep or stem != RECORD_CONTENT.get("predicate") or c.value is None:
        return None
    return dict(c.value)


#: The kinds of word that somebody was taken, and that they were pardoned.
QUARRY_TAKEN = frozenset({_verbs.VERB_TABLE["arrest"].emits[0], "person.captured", "person.taken"})
QUARRY_FREED = frozenset(_verbs.VERB_TABLE["pardon"].emits)


def warned_of(c) -> Optional[str]:
    """WHOM THE CLAIM (OR `Said`) `c` IS A WARNING TO, or `None`: the one a deed of `rosters.yaml: warning_kinds` touches, and the one a warrant names."""
    if c.predicate in WARNING_KINDS:
        return c.touched if c.touched != c.subject else None
    content = content_said(c)
    return content.get(ABOUT_KEYS[content_kind(c)]) if content is not None and is_warrant(content_kind(c), content) else None


def gives_warning(c) -> bool:
    """Whether to say the claim (or `Said`) `c` is to let a danger out: it warns somebody (`warned_of`), or is any other word of a plot, as that one was asked to join it and would not."""
    return warned_of(c) is not None or c.predicate in _verbs.VERB_TABLE["conspire"].deeds


def live_warnings(p: Person, tick: int, fx) -> list:
    """`[(claim, whom it is a warning to)]`: the warnings `p` holds that are still worth giving, in ledger order: word of this season or last, of no paper they know is forged, about nobody they have heard is dead; of a plot, none
    of their own nor one they have joined; of a warrant, none whose quarry they have heard was taken. Off `p`'s own ledger and ties alone."""
    false, joined, out = None, None, []
    for c in p.ledger:
        if c.when < tick - 1 or (whom := warned_of(c)) is None:
            continue
        since = (c.when, c.lap)
        if c.predicate in WARNING_KINDS:
            joined = {str(t.object).split(":")[1] for t in p.tenures if t.live and t.kind == "commit" and str(t.object).startswith("plot:")} if joined is None else joined
            if c.subject == p.id or c.subject in joined or heard_dead(p, c.subject, since, fx):
                continue
        else:
            false = doubted(p.ledger) if false is None else false
            if c.subject in false or heard_held(p, whom, tick - 1):          # whichever warrant they then hear of, that one is past warning
                continue
        if whom == p.id or not heard_dead(p, whom, since, fx):
            out.append((c, whom))
    return out


def warnings_for(p: Person, about: Optional[str], hearer: str, tick: int, fx) -> list:
    """The live warnings `p` may give `hearer` when speaking of `about`: that `about` laid a plot, to anyone but the plotter; that `about` warned somebody against `hearer`, to that one alone; that there is a warrant out for `about`, to that one alone."""
    return [c for c, whom in live_warnings(p, tick, fx) if (c.subject == about != hearer and (c.predicate != WARNING_GIVEN or whom == hearer) if c.predicate in WARNING_KINDS else whom == hearer and about in (whom, c.subject))]


def to_warn(p: Person, plotter: str) -> tuple:
    """WHO IS TO BE WARNED OF `plotter`'s plot, off `p`'s own ledger: each person they hold it is against, and whoever they think heads that one's house and could stop it; never the plotter, nor `p`."""
    against = tuple(dict.fromkeys(c.touched for c in p.ledger if c.subject == plotter and c.predicate in WARNING_KINDS and c.predicate != WARNING_GIVEN and c.touched is not None))
    heads = (thought_to_hold(p, seat) for x in against if (seat := HEAD_SEAT.get(house_of(p, x))) is not None)
    return tuple(x for x in dict.fromkeys((*against, *heads)) if x not in (None, plotter, p.id))


#: The deed of having warned somebody (`tell`, kept by the fold where `warns` says so), a wrong to whoever they were warned against.
WARNING_GIVEN = "warning.given"
#: And whom they were warned against, kept on the Event.
WARNED_AGAINST = "warned_against"


def warns(p, said, to: Optional[str]) -> Optional[tuple]:
    """`(whom it warns, whoever they are warned against)` WHERE `p`'S SAYING `said` TO `to` IS A WARNING, else `None`: said to the one threatened, or of a plot to somebody `p` thinks could stop it, and never to whoever
    threatens, nor by them. That is the plotter, or whoever a warrant says gave it (`None` where it does not say). To anybody else it is ordinary talk."""
    if said is None or to is None or (whom := warned_of(said)) is None:
        return None
    plot = said.predicate in WARNING_KINDS
    by = said.subject if plot else (content_said(said) or {}).get("by") or giver_named(p.ledger, said.subject)
    return (whom, by) if by not in (to, p.id) and (to == whom or plot and said.predicate != WARNING_GIVEN and to in to_warn(p, by)) else None


def content_kind(c) -> "str | None":
    """THE `<kind>` OF A `content:<kind>` CLAIM (`rosters.yaml: record_kinds.content.predicate`),
    `None` for any other predicate. `content_said`'s sibling: the one reader of the stem's argument."""
    stem, sep, kind = str(c.predicate).partition(":")
    if not sep or stem != RECORD_CONTENT.get("predicate"):
        return None
    return kind or None


def content_value(subject_matter):
    """A `content:<kind>` CLAIM'S VALUE: the document's `subject_matter`, FROZEN -- a tuple of
    `(key, value)` pairs in the kind's own key order, every list a tuple, recursively. `dict(v)`
    gives the mapping back.

    ⚠ FROZEN AND HASHABLE ON `epistemic.Seen`'s PRECEDENT, AND FOR ITS REASON: claim values sit in
    the sets the corpus harness builds over `(subject, predicate, value)`
    (`harness/corpus_run.py`), and a `dict` there is a `TypeError`. Freezing is
    also what the deep copy was for: a belief that cannot be mutated cannot alias the Record it
    was read from, so nothing done to the document later reaches back into a ledger.

    B11.71: MOVED HERE FROM `loop/witness.py` (which imports it back, so `from ..loop.witness import content_value` still resolves) -- the
    fold's look at a Record (`world_q.WorldReader.look`, `content`) reads the same value a holder's deposit mints, and `queries/` may not import
    `loop/`. One owner, `content_said`'s neighbour."""
    if isinstance(subject_matter, dict):
        return tuple((k, content_value(v)) for k, v in subject_matter.items())
    if isinstance(subject_matter, (list, tuple)):
        return tuple(content_value(v) for v in subject_matter)
    return subject_matter


def addressees_of(said) -> tuple:
    """THE ADDRESSEE IDS OF A DOCUMENT SAYING `said` -- the list under the addressee key (`rosters.yaml: record_kinds.content.addressee`, `to`) as a
    tuple; `()` for anything that is not a dict or carries no list there. The one reader of that value's shape: `addressed_to` and `suspicions` ask it."""
    v = said.get(RECORD_CONTENT.get("addressee")) if isinstance(said, dict) else None
    return tuple(v) if isinstance(v, (list, tuple)) else ()


def peace_answered(p: "Person") -> frozenset:
    """THE WARS WHOSE PEACE `p` HAS HEARD ACCEPTED, by the paper it was made on (v19 WAR AND PEACE): the `terms` of each paper his ledger both reads and says was accepted. His own ledger, no World."""
    done = {c.subject for c in p.ledger if c.predicate == "peace.accepted"}
    return frozenset(s.get("terms") for c in p.ledger if c.subject in done and isinstance(s := content_said(c), dict))


def peace_letters(p: "Person") -> dict:
    """THE WARS `p` HOLDS A PEACE ON BY LETTER (BONDS/4, v17), each to the letter: the `terms` of each `peace_letter` addressed to him that his own ledger says -- a letter gives its reader the text and
    never the paper. His own ledger, no World: the fold (`loop/effects_information.py::_peace_held`) and the chooser (`decision/options.py::opening_set`) both ask here."""
    said = ((c.subject, content_said(c)) for c in _filed(p.ledger).contents)
    return {s.get("terms"): rid for rid, s in said if isinstance(s, dict) and s.get(FORM_KEY) == PEACE_LETTER and addressed_to(s, p.id)}


def paper_read(p: "Person", rid: str) -> bool:
    """DOES `p`'S OWN LEDGER SAY WHAT THE DOCUMENT `rid` SAYS -- he has held it, or its text reached him by the post (v19 DELIVERED)? His own ledger, no World."""
    return any(content_said(c) is not None for c in _filed(p.ledger).papers.get(rid, ()))


def posted_claims(p: "Person") -> list:
    """WHAT `p` HAS READ OF DOCUMENTS NEVER IN HIS HAND, as his ledger's content claims in ledger order: the post's (v19 DELIVERED), a proclamation's or a telling's. A caller asks of each what
    it says and whom it is to. His own Tenures and ledger, no World."""
    had = {t.object for t in p.tenures if t.kind == "hold"}
    return [c for c in _filed(p.ledger).contents if c.subject not in had and content_said(c) is not None]


def addressed_to(said, pid) -> bool:
    """IS `pid` AMONG THE ADDRESSEES OF A DOCUMENT SAYING `said` -- the id list under the addressee key
    (`rosters.yaml: record_kinds.content.addressee`, `to`), which the mint stores as a list
    (`loop/effects_information.py::_addressed`). v10 IN-12 step 5a: the ONE owner of the addressee test,
    lifted out of `world_q.writs_held` (which asks it of a Record's `subject_matter`) so
    `decision/options.py::opening_set`'s terms-sourced reader asks the same rule of the holder's own
    content claim (`content_said`), World-free. `False` for anything that is not a dict."""
    return pid in addressees_of(said)


#: THE ANSWERS TO A WRIT, as the kinds `comply`, `evade / defy` and a won `construe` emit (the claims a witness of the answer holds). The one home:
#: `WRIT_ANSWERED_KINDS`, just below, is them as a set.
COMPLIANCE_GIVEN, COMPLIANCE_WITHHELD = "compliance.given", "compliance.withheld"

BY_HAND_KINDS = PAIRED_KINDS | {COMPLIANCE_WITHHELD}      # a paired deed and a refused order name their doer elsewhere than in their subject
#: v19 DECLINE: a no to an offer of terms. Not a refusal of an order: it reaches those there and the maker by post, opens no strife story, is charged as nothing and judged by nobody
#: (`rosters.yaml: tables.alignment`'s `deed:terms.declined` cells).
TERMS_DECLINED = "terms.declined"
#: v19 PLEA: a lord's grant of an ask, beside the granting act's own kinds. It engages no creed, as a no to an offer does not.
PLEA_GRANTED = "plea.granted"
#: v17 M.D5: WORD THAT AN ORDER WAITS. No answer to it, so it is not among them: the order stays open, and left until it runs out it reads as silence (`world_q.order_ignored_by`).
COMPLIANCE_DEFERRED = "compliance.deferred"
WRIT_ANSWERED_KINDS = frozenset({COMPLIANCE_GIVEN, COMPLIANCE_WITHHELD, TERMS_DECLINED, "terms.construed"})      # ORDERS/3: a won reading answers. The one spelling of them: `world_q` (the net) and `decision/choose.py::ANSWER_VERBS` import it
#: v19 DECLINE: the writ answer that says no (`evade / defy`): it is also how a paper of terms read by post is refused.
REFUSING_ANSWERS = frozenset(v for v in _verbs.WRIT_ANSWERS if COMPLIANCE_WITHHELD in _verbs.VERB_TABLE[v].emits)


def answered_writs(p: "Person") -> set:
    """THE PAPERS `p` HAS ANSWERED BY THIS ROUTE (complied with, defied or refused, or read otherwise and won), by his own ledger (`WRIT_ANSWERED_KINDS`, his own doing): `writs_addressed` nets
    them, the `awaiting` stem refuses a second answer, and a paper of terms he refused asks him nothing."""
    return {c.subject for c in p.ledger if c.predicate in WRIT_ANSWERED_KINDS and c.doer == p.id}


def sole_addressee(c) -> Optional[str]:
    """THE ONE PERSON A HELD CONTENT CLAIM NAMES AS ITS PAPER'S ADDRESSEE, or `None` (no content claim, nobody, or several: a pairing never guesses). What pairs an answer about a paper to a person."""
    to = addressees_of(content_said(c))
    return to[0] if len(to) == 1 else None


def _sent_to(paper: str, filed: "_Filed") -> Optional[str]:
    """The one person `paper` is addressed to, as the content claims the holder has of it (`filed.papers`) name them; `None` where they hold none, or those disagree."""
    named = {to for held in filed.papers.get(paper, ()) if (to := sole_addressee(held)) is not None}
    return named.pop() if len(named) == 1 else None


def order_refuser(c, filed: "_Filed") -> Optional[str]:
    """WHO REFUSED, where `c` is a claim that an order was refused: the one addressee of the paper it is about, as the content claims the holder has of it (`filed.papers`) name them. `None` for any other
    claim, for a paper they hold no content of, and where their readings of it disagree."""
    return _sent_to(c.subject, filed) if c.predicate == COMPLIANCE_WITHHELD else None


def suspicions(p: Person, admit=None) -> dict:
    """SUSPICION AS A FOLD (B21.23, `06_FA_decree_binds` edit 4; D5 ED-IN-0046, D6 ED-IN-0047, E11; ED-IN-0343 to ED-IN-0345 --
    a quantity that accumulates from events is a fold of them, not a stored value): `{other: suspicion}` for every person whose
    answer to a writ `p` MADE `p`'s own ledger holds a claim of. Nothing is written, nothing is carried between reads.

    A writ `p` made is one on which his ledger holds a content claim of his own doing (`Claim.doer`, stamped by WITNESS on the
    maker's own deposits) naming exactly ONE addressee: the answer claim (`compliance.given` / `.withheld`) names the writ and not
    its answerer, so a writ to several is attributed to no one (the pairing never guesses, `deed_doer`'s rule). Per person, over
    SEASONS (`Claim.when`): plus one for each season in which he holds a claim that the person withheld compliance (at most one a
    season, the ruled cap of D5), minus one for each season in which he holds a claim that the person complied and none that he
    withheld (E11: *"a way to reduce suspicion by over-compliance"*), the sum floored at zero.
    ONE ANSWER IS ONE EVENT, WHOEVER REPEATS IT (ED-IN-0322, *"one origin repeating itself doesn't carry more weight"*, read at the
    count): claims of one writ's one answer from several origins (his own sighting, a told copy) are one answer, at the earliest
    season he holds it [ASSUMPTION; medium; Jordan to correct; revert: count each origin's claim, `chain[0]` or the holder].
    `admit(other, writ_id, kind) -> bool`, when given, drops an answer it refuses: `world_q.recalls` passes the command basis (and, for amends, whether the deed bears the answer out), so a writ to
    someone the issuing seat does not command enters no count (A-22; the Reconciled line of `06_FA_decree_binds`). Person-side
    and World-free (AX-2), so the caller that holds a World supplies it; omitted, every answer counts."""
    made = {}
    for c in p.ledger:
        if c.doer == p.id and (to := sole_addressee(c)) is not None:
            made[c.subject] = to
    if not made:
        return {}
    answered: dict = {}          # (writ, kind) -> the earliest season he holds the answer from
    for c in p.ledger:
        if c.subject in made and c.predicate in (COMPLIANCE_GIVEN, COMPLIANCE_WITHHELD) and c.doer != p.id:
            key = (c.subject, c.predicate)
            answered[key] = min(answered.get(key, c.when), c.when)
    given: dict = {}
    withheld: dict = {}
    for (writ, kind), when in answered.items():
        other = made[writ]
        if admit is None or admit(other, writ, kind):
            (withheld if kind == COMPLIANCE_WITHHELD else given).setdefault(other, set()).add(when)
    return {o: max(0, len(withheld.get(o, ())) - len(given.get(o, set()) - withheld.get(o, set())))
            for o in sorted(set(given) | set(withheld))}


def instrument_parties(content, maker) -> dict:
    """WHO STANDS ON EACH SIDE OF AN INSTRUMENT SAYING `content` (v12 B32.04; COL_A edit 5): `grantor` its maker, `grantee` each person its addressee key names
    (`addressees_of`). The one reading of a clause's `by:`, which `kept` and `queries/world_q.py::clauses_binding` both ask."""
    return {"grantor": (maker,) if maker else (), "grantee": addressees_of(content)}


def instrument_ground(over: str, content, maker=None, lands=None) -> frozenset:
    """THE IDS A CLAUSE'S PLACE NAMES (v12 B32.04; `instruments.yaml`'s header): `grant_ground` the place the content's `at` names, `grantee` each grantee and `grantor` the maker, each with
    the land that is theirs (`lands`, `{party: rungs}` as the caller reads it; a promise not to march on somebody is broken on their ground, v19 WAR AND PEACE), and `grantor_rung` nothing here (it is the Record's rung, read world-side by `world_q.dues`). Empty where the content names none: such a clause is owed nowhere."""
    if over == "grant_ground":
        at = content.get("at") if isinstance(content, dict) else None
        return frozenset({at}) if isinstance(at, str) else frozenset()
    if over in ("grantee", "grantor"):
        whose = addressees_of(content) if over == "grantee" else (maker,)
        return frozenset(whose).union(*(lands(x) for x in whose if lands is not None and x is not None)) - {None}
    return frozenset()


def kept(p: Person, content, maker, made, now: int, lands=None) -> int:
    """HOW WELL AN INSTRUMENT HAS BEEN KEPT, AS `p` READS IT (v12 B32.04; COL_A edit 6, `suspicions`' shape: a fold of his own claims, computed when read,
    nothing written). `content` is the instrument's content as he holds it (his content claim's value, `content_said`, carrying the `form` it names); `maker`
    and `made` (the tick of its making) are the World-side facts of its making, and `lands` whose land is whose, passed by the caller as `suspicions`' `admit` is.

      * a `due` clause, for each party it binds and each period of `every` seasons that has ELAPSED since `made`: +1 where `p` holds a claim of that deed by
        that party inside the period, -1 where he holds none. A `once` clause has one period that never elapses: +1 once he holds the deed, else 0;
      * a `forbears` clause: -1 for each deed of its kind by the party it binds, from `made` on, that `p` SAW done over the clause's ground (his own firsthand
        sighting of the doer acting on it, `_seen_index`' acted-on map) -- a claim alone does not say what the deed was done to, so a told breach is not
        counted [ASSUMPTION; medium; Jordan to correct; revert: count every claim of the kind by the party].

    A deed held from several origins is one deed (ED-IN-0322): the periods are counted, and a forborne deed is its `(when, lap)`. `0` for content naming no
    form, an instrument with no making, or a form the registry does not hold. Two parties' readings of one instrument differ whenever news of a payment or a
    breach reached one of them and not the other."""
    form = INSTRUMENTS.get(content.get(FORM_KEY)) if isinstance(content, dict) else None
    if form is None or made is None:
        return 0
    sides = instrument_parties(content, maker)
    score = 0
    for clause in owed(form, content):
        for party in sides[clause.by]:
            held = {c.when for c in attributed_deeds(p.ledger, party) if c.predicate == clause.kind and c.when >= made}
            if clause.every is None:
                score += 1 if held else 0
                continue
            for k in range(max(0, now - made) // clause.every):
                lo = made + k * clause.every
                score += 1 if any(lo <= t < lo + clause.every for t in held) else -1
    if promises := forborne(form, content):
        acted_on = _seen_index(p.ledger)[3]
        for clause in promises:
            ground = instrument_ground(clause.over, content, maker, lands)
            for party in sides[clause.by]:
                score -= len({(c.when, c.lap) for c in attributed_deeds(p.ledger, party) if c.predicate == clause.kind and c.when >= made
                              and ground & {s for s, _ in acted_on.get((party, c.when, c.lap), ())}})
    return score


#: THE CONTENT KEY THAT SAYS WHAT A DOCUMENT IS ABOUT, PER RECORD KIND -- the key `rosters.yaml:
#: record_sourced_operands` maps `subject` to for that kind (`terms` for a dispensation or petition,
#: `proposition` for a faction sheet). The ONE owner of "what a document is
#: about", which `decision/options.py::_content_answer` reads for `subject` too (not
#: `record_kinds.content.read_from`, which has no `faction_sheet` row).
ABOUT_KEYS = {kind: m["subject"] for kind, m in _requires.RECORD_SOURCED_OPERANDS.items()
              if "subject" in m}


def doubted(claims) -> frozenset:
    """THE PAPERS THIS HOLDER KNOWS ARE FALSE (B26.02, `16_PESSIMIST_FI_B` edit 1): the subject of every held claim whose predicate is a `FALSIFYING_KINDS` member
    (`rosters.yaml: falsifying_kinds`, a subset of `covert_kinds`) with a true value -- `(paper, record.forged, True)` is a holder who saw the forging. A paper he saw
    burned (`record.destroyed`, covert but not falsifying) is not doubted: he still believes what it said. His own ledger only (AX-2), no World. Read by
    `ledger_names` (B26.04)."""
    return frozenset(c.subject for c in claims if c.predicate in FALSIFYING_KINDS and c.value is True)


def ledger_names(claims) -> frozenset:
    """EVERY ID THIS HOLDER HAS BEEN TOLD OF, from their OWN claims only (IN-10 (a), AX-2): the
    subject of every claim they hold -- a deposit, chiefly a witness's `tenure.opened` claim about a
    seat (#453 K-25) -- and what every document they hold is ABOUT (`ABOUT_KEYS[<kind>]` in a
    `content:<kind>` claim's value: a held writ's `terms`, a sheet's `proposition`). An addressee is not what a document is
    about, so a writ's `to` is not read. The ONE owner of "named by a held Record or a deposit":
    `world_q.seats_named` keeps the seats among it, and `decision/options.py::opening_set` asks it of
    a row declaring `referent_named` -- one rule for the source and the formation.

    B26.04: a paper this holder `doubted` names nothing -- the content branch skips a claim whose subject is in `doubted(claims)`, so a name he knows only
    from a paper he knows is false is not a name he has heard (the subject itself is still a claim he holds)."""
    filed = _filed(claims)
    if filed.names is None:
        filed.names = _names(filed.claims)
    return filed.names


def _names(claims: list) -> frozenset:
    out = set()
    bad = doubted(claims)
    for c in claims:
        out.add(c.subject)
        said = content_said(c) if c.subject not in bad else None
        if said is not None:
            v = said.get(ABOUT_KEYS.get(content_kind(c)))
            if isinstance(v, str):
                out.add(v)
    return frozenset(out)


def ledger_range(claims, key: str) -> tuple:
    """THE IDS THIS HOLDER'S OWN CLAIMS PRESENT UNDER A CHOICE KEY, sorted (v12 B11.72, `rosters.yaml: choice_sourced`'s `ledger_ranges`: `site` for
    `examine`) -- the subjects of the claims whose predicate the key lists. A holder's own ledger and nothing else: no World, so an id is a Site
    here only as his claims say, and the fold's `existence` conjunct disposes of one that is not. The ONE reader of a ledger-sourced range, asked by
    `decision/options.py::opening_set`; never `known_persons`' sources (a claim about a person does not present a Site)."""
    preds = frozenset(_verbs.LEDGER_RANGES[key])
    return tuple(sorted({c.subject for c in claims if c.predicate in preds}))


#: THE OATH'S KIND, as `oblige`'s row emits it (`(sworn man, duty.taken, True)` is the claim a witness of an oath holds). The one
#: spelling `commanded_read` reads and `boot/realm.py::seed_command_knowledge` writes, read off the row so a renamed emit moves both.
TIE_KIND = "tie"      # the Tenure kind `tie` opens (`_eff_tie`, whose literal stays: the opener walker reads it); read by `tied` here and by `world_q.tie_live`
DUTY_TAKEN, = _verbs.VERB_TABLE["oblige"].emits_at("Success")      # B25.04: `oblige`'s `emits:` is keyed by band now (the oath that stands at full term; `duty.probation` is the Partial's)
DUTY_PROBATION, = _verbs.VERB_TABLE["oblige"].emits_at("Partial")   # B25.04: the Partial's oath, a live edge at half term -- `oblige`'s writing bands emit one kind each
DUTY_OATHS = (DUTY_TAKEN, DUTY_PROBATION)   # every kind of oath whose edge is live: `commands` (`world_q.establishment_of`) counts both, so the readers of an oath read both (§0.1 pt 1)


def containing_rung_of(p: Person) -> Optional[str]:
    """WHERE THE ACTOR IS, READ OFF THE ACTOR: the object of their own live `contain` Tenure.

    A person's live `contain` Tenure. The tenure store is on the Person so a person-side function
    can ask this without a World: #353 `:730` gives a Person "every Tenure whose subject they are",
    and where you are is one of them.

    ⚠ IT IS NOT A CHOICE, AND THAT IS WHY IT IS DERIVED RATHER THAN OFFERED. `H-94` asked where
    `transfer`'s operands come from and the answer differs per operand: where the actor is, is
    STATE (the actor is somewhere, and it is wherever they are), the receiver is the question's
    referent, and `kind`/`amount` are values the design does not supply at all. Only the third
    kind needs a fixture. Reading the first as a choice would invent an option the person does not
    have; reading it as a fixture would invent a place.

    ⚠ THE NAME IS NOT `hearth_of`. §54 item 7 writes `stores(hearth(giver), kind) >= amount` and
    supplies THE TOKEN AND NO DEFINITION (`ARCHITECTURE.md:1898`, `ARCHITECTURE_V2.md:418`) --
    while `hearth` is SEPARATELY a member of `rosters.yaml: rung_kinds` (`person, hearth,
    community, settlement, territory, province, duchy, realm`; `ARCHITECTURE.md:376`). So the term
    has a second, narrower reading the document neither states nor excludes, and a function named
    for it would claim the document had chosen.

      READING A (this one, SHIPPED): the actor's containing rung, WHATEVER ITS KIND.
      READING B (the alternative, NAMED so the choice is visible): walk up the containment ladder
        to the nearest rung whose `kind` is `hearth`.

    A person may legitimately sit ABOVE a hearth in a hand-built world -- `tiny_world` seats the
    Duke in the settlement and the King in the realm, deliberately -- and there the two readings
    differ.

    ⚠ READING B IS REFUSED ON ARCHITECTURE (§0 test 5). It is not
    person-side: `Rung.kind` and `Query.parent_of` are WORLD reads, and this function is exactly
    the site §F1's L2 keeps World-free -- a person knows WHICH rung contains them, because that
    Tenure is their own, and does not know WHAT KIND of rung it is, because kinds are the world's.
    Giving it a `World` turns
    `test_w5_sense_is_still_the_only_world_taking_non_decision_function` red, which is the
    falsifier for this paragraph rather than a claim about it. The remaining alternative -- let
    the FOLD compute `hearth(giver)`, which does have a World -- gives one operand two owners
    again.

    `None` for a person with no live containment -- a person nowhere cannot give from a store, and
    the Candidate is not formed. That is a REFUSAL and not a hole in the design: #353 seats every
    person on the ladder, so a person off it is a WORLD the case failed to build."""
    return next((t.object for t in p.tenures if t.kind == "contain" and t.live), None)


def _dismissers(post: dict) -> frozenset:
    """Which rostered seats may dismiss the holder of `post`, read off the static rows: the person-side copy of `state/gate.py::may_dismiss` (a test holds the two equal on the built realm).
    Empty for a post nobody empties on their own word, and for one that turns on the lands its superior holds (`rung_above_in_holdings`: the dukes, who inherit or are elected)."""
    basis, house = post.get("revocation"), org_faction("seat", post["id"])
    peers = [r for r in SEAT_ROW_BY_ID.values() if r["id"] != post["id"] and org_faction("seat", r["id"]) == house]
    if basis == "head_of_the_house":
        return frozenset({HEAD_SEAT[house]})
    if basis == "same_rung_same_faction":
        return frozenset(r["id"] for r in peers if r.get("rung") == post.get("rung") and "revoke" in (r.get("remit_acts") or ()))
    if basis == "rung_above_same_faction":
        above = [r["id"] for r in peers if seat_rank(r["id"]) > seat_rank(post["id"])]
        return frozenset(s for s in above if seat_rank(s) == min(map(seat_rank, above)))
    return frozenset()


#: `{seat: the posts whose holders it may dismiss}`. Founded posts have no row and are not here.
POSTS_UNDER = {}
for _post in SEAT_ROW_BY_ID.values():
    for _seat in _dismissers(_post):
        POSTS_UNDER.setdefault(_seat, set()).add(_post["id"])


def commanded_read(p: Person, via: Optional[str] = None) -> frozenset:
    """WHOM `p` CAN READ AS COMMANDED -- the persons a seat of his may order, as his OWN state names them (B21.55, A-22; the
    formation half of `queries/world_q.py::commands`, which decides at the fold). Person-side, `p.tenures` and `p.ledger` only (AX-2).
    `via` (B43.04, H-615 part (1)): the seat the order is formed through (`operand_bags`' `seat`); `None` reads every seat of his.

    Empty for a person who holds no live `hold` (no seat, no one to order). Otherwise, for each post his seat may empty (`POSTS_UNDER`), whoever
    he last heard was named to it, and nobody he heard has left it; and two readings, each over a claim he holds that was not told him (`chain`
    empty: a retelling is a rumour, not what he saw):

      * THE MEN SWORN -- a `(x, duty.taken, True)` claim: the oath's Event is anchored on the man who swore, so the claim names him;
      * THE HOLDERS HE NAMES OF OTHER SEATS -- a `(S, hold, x)` claim (the shape `sworn_to_holder` and the gate's `Subject.seat` write),
        for a seat `S` that is not one he sits in.

    ⚠ THREE LIMITS, STATED; (1) AND (2) ARE OVER-INCLUSIONS THE FOLD CORRECTS, (3) IS AN UNDER-INCLUSION THE FOLD CANNOT. (3) Only the first two classes of `commands` are read (sworn men, holders of seats he may revoke), so `issue` is never FORMED on an unseated, unsworn resident, A-22's third class, though the fold would admit one (`test_vb_d_orders.py` pins this); `dispatch` reads `world_q.men_to_order`. (1) An oath's claim names the man and never the seat he swore to
    (the Event's one change is the Tenure edge, whose id a person cannot read), so a man seen swearing to ANOTHER seat is read as
    sworn here. (2) *Beneath his* is the rung's containment, the World's (`may_revoke`'s rule), so every other seat's named holder is
    read, and an order up the chain is refused at the fold (`commands` is False for it) and not declined here. Neither widens the
    fold: it narrows who is OFFERED an order. [ASSUMPTION; medium; Jordan to correct; revert: drop this reader and
    `rosters.yaml: command_declines`, and `operand_bags` fans over every known person again.] A person is never his own man.

    ONE NARROWING OF (2), BY `via` (B43.04): the holder of a rostered seat `S` is not read through `via` where ANOTHER seat of his stands
    strictly between the two by `seat_rank` (the static rows' rung kinds, no World): the seat on the rung above `S` is the one that may
    dismiss its holder (`state/gate.py::seated_on_the_rung_above`), and his nearer seat stands between. So a King who is also the Duke writes
    to a territory's officer through the duchy, where the fold admits it, and not through the realm, where `clause:authority` refuses it. A
    holder of one seat reads as before. Limits: a rank is not containment (a nearer seat of his on ANOTHER chain hides the one above `S`, an
    under-inclusion the fold cannot correct); an unrostered `S` is never narrowed. [ASSUMPTION; medium; Jordan to correct; revert: drop `via`]"""
    seats = {t.object for t in p.tenures if t.kind == "hold" and t.live}
    if not seats:
        return frozenset()

    hi = seat_rank(via) if via is not None else 0
    between = [r for r in (seat_rank(o) for o in seats if o != via) if r] if via is not None else []     # his other seats' ranks, once

    def through_via(s: str) -> bool:
        if not between or s not in SEAT_ROW_BY_ID:
            return True
        lo = seat_rank(s)
        return not any(lo < r < hi for r in between)

    # the posts a seat of his may empty, by who he last heard was named to each, told or seen: nobody swears on being named to one
    named = {s: c.value for st in (seats if via is None else seats & {via}) for s in POSTS_UNDER.get(st, ()) if s not in seats and (c := believed_holder_claim(p, s)) is not None}
    out = {x for x in named.values() if x}
    for c in p.ledger:
        if c.chain:
            continue
        if c.predicate in DUTY_OATHS and c.value is True:
            out.add(c.subject)
        elif c.predicate == "hold" and c.subject not in seats and c.subject not in named and isinstance(c.value, str) and through_via(c.subject):
            out.add(c.value)
    out.discard(p.id)
    return frozenset(out)


def known_persons(claims, actor) -> tuple:
    """THE PERSONS THIS HOLDER KNOWS OF, from their OWN claims only -- sorted ids, never `actor`
    (telling workplan `T4`, `ED-IN-0282`). Three sources, and no other:

      * a truthy existence reading of a person -- `rosters.yaml: known_person_operands.claim.
        predicate`, deposited where a fold asked whether somebody exists;
      * who was SEEN doing something -- the `seen` claim's `seen_term` (`Seen.who`);
      * who TOLD them something -- a told claim's last teller, `chain[-1]`.

    A person is never known from the world: no presence read, no roster of acquaintances (`AX-2`).
    WHETHER the person is present to hear is the fold's question (`tell`'s `hearer` conjunct, the
    `with` stem), so a known person who has walked away is still named and the telling is refused
    -- and the person does NOT learn it from the refusal (`tell.refused` is one kind for both
    conjuncts and the `with` read is never deposited, `witness.py`). The actor is excluded because a
    person does not tell themselves (`opening_set`'s counterparty rule declines it too).
    ⚠ THE TOPIC IS NOT EXCLUDED (v9 IN-18 step 2a, #453): a telling names its topic on `subject`
    and its hearer on `to`, and they MAY be one person -- B, knowing C and holding `(C, x)`, may tell
    C what B holds about C.

    ⚠ `exists:Person` DEPOSITS ARE RARE AND `Seen.who` CARRIES THE LOAD. The told source is empty
    until a told claim lands, which T4 itself is what makes possible."""
    predicate = KNOWN_PERSON_CLAIM.get("predicate")
    term = KNOWN_PERSON_CLAIM.get("seen_term")
    out = set()
    for c in claims or ():
        if c.predicate == predicate and c.value:
            out.add(c.subject)
        elif c.predicate == SEEN_PREDICATE:
            who = getattr(c.value, term, None)
            if who:
                out.add(who)
        if c.chain:
            out.add(c.chain[-1])
    out -= {actor, None, UNKNOWN_HAND}
    return tuple(sorted(out))


HELD_BY_PREDICATE = "held_by"      # the stem a `requires` cell reads (`data/requires.py`), and the one an Observation of a rung's holder is deposited under


def believed_holder_claim(p: Person, x: str, at: Optional[int] = None) -> Optional[Claim]:
    """THE CLAIM `believed_holder` READS: `p`'s newest `held_by` claim on `x` (by the time it speaks of, `Claim.seen_at`, his own look before a word and then the later append breaking a tie, with `when <= at` when `at` is given),
    or `None` where he holds none. The one scan; a surface that cites what a belief rests on (B38.75's portents and marker) asks it."""
    best = None
    for c in _filed(p.ledger).cell(x, HELD_BY_PREDICATE):
        if at is None or c.when <= at:
            if best is None or (c.seen_at, not c.chain) >= (best.seen_at, not best.chain):
                best = c
    return best


def believed_holder(p: Person, x: str, at: Optional[int] = None) -> Optional[str]:
    """WHO `p` BELIEVES HOLDS the seat or rung `x` (B38.04, `20_NARRATIVE_C`): the value of his newest `held_by` claim on `x` (`believed_holder_claim`), or `None` -- he has no belief, or
    believes it vacant. His ledger only (AX-2, AX-7): it may be wrong, and stays wrong until a claim lands. A claim of a holder's
    DEATH is no `held_by` claim (A-33: a death is learned apart, by presence, trail and telling), so a man who has not heard of it
    still names the dead holder."""
    best = believed_holder_claim(p, x, at)
    return None if best is None else best.value


def thought_to_hold(p: Person, seat: str) -> Optional[str]:
    """Whom `p` takes to sit in `seat`: who they believe holds it (`believed_holder`), else the newest their ledger names (`holders_named`), else `None`."""
    return believed_holder(p, seat) or next(iter(holders_named(p.ledger, seat)), None)


#: The kinds that say somebody was taken.
TAKING_NEWS = frozenset(("arrest.made", "person.captured", "person.taken"))


def heard_captive(ledger, who: str) -> bool:
    """DOES `ledger` HOLD NEWS OF A TAKING THAT NAMES `who`? Each of these is claimed about the taker as well as the taken, so this says only that `who` may be held; whether they
    are is the caller's to ask (`world_q.governors_named`, of the World). World-free."""
    return any(c.subject == who and c.predicate in TAKING_NEWS for c in ledger)


def heard_dead(p: Person, who: Optional[str], since: tuple, fx) -> bool:
    """DOES `p`'S LEDGER SAY `who` DIED, at `since` (a `(when, lap)`) or after: an `exists:Person` claim on him that reads false, or a `person.died` claim about him. A killing is claimed about the
    KILLER too (`deed_doer`), so the `person.died` claim alone does not say he is the one who died where the holder saw `who` strike in that pass, or where the same pass says somebody else is no more
    (news from afar shows no hand). LIES: word of a death is nothing once he has seen them alive at a later time (a bare word that they are gone, at the same time), nor from a teller he does not
    trust (`distrusts`). World-free."""
    filed = _filed(p.ledger)
    exists = KNOWN_PERSON_CLAIM.get("predicate")
    word = [c for c in (*filed.cell(who, exists), *filed.cell(who, PERSON_DIED)) if (c.when, c.lap) >= since and (c.predicate == PERSON_DIED or not c.value)]
    if not word:
        return False
    acting = _seen_index(p.ledger)[1]
    gone = {(c.when, c.lap, c.subject) for c in filed.claims if c.predicate == exists and not c.value}
    alive = filed.alive.get(who, (-1 << 60, 0))

    def killer(c) -> bool:
        at = (c.when, c.lap)
        return any(a == who and st in _KIND_STRATA[PERSON_DIED] for a, st in acting.get(at, ())) or any(g[:2] == at and g[2] != who for g in gone)
    return any(c.seen_at >= alive and not (c.chain and (c.predicate == exists and c.seen_at == alive or distrusts(p, c.teller, fx)))
               and not (c.predicate == PERSON_DIED and killer(c)) for c in word)


def believed_dead(p: Person, who: str, fx) -> bool:
    """WHETHER `p` BELIEVES `who` IS DEAD: has heard so (`heard_dead`), and not since, and only since, that they live. World-free."""
    filed = _filed(p.ledger)
    said = filed.cell(who, KNOWN_PERSON_CLAIM.get("predicate"))
    if all(c.value for c in said) and not filed.cell(who, PERSON_DIED) or not heard_dead(p, who, (float("-inf"), 0), fx):
        return False
    alive = max((c.seen_at for c in said if c.value and not (c.chain and distrusts(p, c.teller, fx))), default=None)
    return alive is None or any(c.seen_at >= alive for c in (*(c for c in said if not c.value), *filed.cell(who, PERSON_DIED)))


def believed_gone(p: Person, fx) -> frozenset:
    """THE PERSONS `p` HAS BEEN SAID TO HAVE LOST AND BELIEVES DEAD (`believed_dead`, of everyone an `exists:Person` claim of theirs reads false of)."""
    exists = KNOWN_PERSON_CLAIM.get("predicate")
    return frozenset(x for x in {c.subject for c in p.ledger if c.predicate == exists and not c.value} if believed_dead(p, x, fx))


def gave_up(p: Person, seat: str, since: int) -> bool:
    """WHETHER `p` BELIEVES THEY CLOSED THEIR OWN HOLD ON `seat` THEMSELVES: a claim of theirs, from `since` (the tick that hold ended) or later, that a hold on it
    closed, with them as its doer. An earlier one is another hold's close, such as the one by which they took the seat from whoever held it before."""
    return any(c.doer == p.id and c.when >= since for k in HOLD_CLOSE_KINDS for c in _filed(p.ledger).cell(seat, k))


def era_known(p: Person, head_seats: tuple, open_kinds: tuple = ()) -> tuple:
    """WHAT `p` BELIEVES THE ERA TO BE (B38.58, `30_WR_A`): `(believed holder or None, standing, conditions)`, from his own ledger alone, no World (AX-2).
    The holder and standing are those of the first of `head_seats` (the caller's: the realm's head seat, as `legitimacy` takes `holder`) he has
    a `held_by` claim on: `held` when his newest names a holder (`believed_holder`), `vacant` when it names none, and `unknown` with `None`
    when he has heard of none (a dead king is still served by a man no claim has reached, A-33). `open_kinds` are the kinds of his own open
    realm-placed strand claims, passed by the caller who read them (`world_q.flows_known`); he reads the realm `troubled` when one is a kind
    that alone opens a strand (`rosters.yaml: strife_kinds` `opens`). `[ASSUMPTION; medium; Jordan to correct; revert: conditions always `()`]`:
    the source names no rule for the third member; a march or a death that opens by side or verb is not read here."""
    seat = era_seat(p, head_seats)
    if seat is not None:
        holder = believed_holder(p, seat)
        return holder, (ERA_HELD if holder is not None else ERA_VACANT), _era_conditions_known(open_kinds)
    return None, ERA_UNKNOWN, _era_conditions_known(open_kinds)


def era_seat(p: Person, head_seats: tuple) -> Optional[str]:
    """THE HEAD SEAT `era_known` READS: the first of `head_seats` `p` holds a `held_by` claim on, or `None` (he has heard of none). The one choice, so the marker that cites
    the claim its reading rests on (`decision/sheet.py::marker`) and the reading itself name the same seat."""
    return next((seat for seat in head_seats if any(c.subject == seat and c.predicate == HELD_BY_PREDICATE for c in p.ledger)), None)


def _era_conditions_known(open_kinds: tuple) -> tuple:
    return (ERA_TROUBLED,) if any(k in STRIFE_KINDS["opens"] for k in open_kinds) else ()


def _emitted_by(verbs) -> frozenset:
    """THE EVENT KINDS THE VERB ROWS `verbs` EMIT -- `data/verbs.py`'s own column, read, never spelt. A kind a row `borrows:` from another says of a tie
    only what its owner's row says, so a second emitter adds nothing."""
    return frozenset(k for v in verbs for k in _verbs.VERB_TABLE[v].deeds if k not in _verbs.VERB_TABLE[v].borrows)


def _kinds_of_tenure(kind: str) -> tuple:
    """`(opened, exclusive)` FOR THE TENURE KIND `kind`: the kinds its DERIVED OPENERS emit (`data/verbs.py::
    _OPENERS_FROM_EFFECTS`, the one owner of *which verb opens which kind*), and those of them no verb outside
    the openers emits -- `confer` and `succeed` also emit the closing kind of the incumbent they displace, which
    `release` and `revoke` emit alone, so the closing kind is in the first set and not the second."""
    openers = frozenset(_verbs._OPENERS_FROM_EFFECTS.get(kind, ()))
    opened = _emitted_by(openers)
    return opened, opened - _emitted_by(frozenset(_verbs.VERB_TABLE) - openers)


#: THE KINDS A CLAIM ABOUT A SEAT OR RUNG CARRIES WHEN SOMEBODY CAME TO HOLD IT, and the one when he ceased to: the
#: `hold` openers' exclusive kinds, and the kinds a `hold` opener emits that a CLOSER also does -- a verb row that writes `Tenure.until` and opens no
#: tenure kind (`_OPENERS_FROM_EFFECTS`): `confer` and `succeed` emit the closing of the incumbent they displace (`tenure.closed`, which `release`,
#: `fight` and `accept` emit too). A death is `PERSON_DIED` (`data/rosters.py`). Derived, so a verb that opens a `hold` or closes one joins with no edit here.
_HOLD_EMITS, _HOLD_EXCLUSIVE = _kinds_of_tenure("hold")
#: Less the kinds a row emits at a band that writes nothing (`appointment.resisted`, `succession.contested`): the try was lost, and nobody came to hold anything.
HOLD_OPEN_KINDS = _HOLD_EXCLUSIVE - frozenset(k for r in _verbs.VERB_TABLE.values() for d, ks in r.emits_by_degree.items() if not r.writes_by_degree.get(d) for k in ks)
_OPENS_SOME = frozenset(v for vs in _verbs._OPENERS_FROM_EFFECTS.values() for v in vs)
HOLD_CLOSE_KINDS = _HOLD_EMITS & _emitted_by(v for v, r in _verbs.VERB_TABLE.items() if "Tenure.until" in r.writes and v not in _OPENS_SOME)
TENURE_OPENED = "tenure.opened"
#: A SEAT IS TAKEN BY AN OPENING (`confer`'s `tenure.opened`) OR BY AN HEIR'S CLAIM (`_eff_succeed` opens its `hold` under `succession.claimed`, never `tenure.opened`).
SEAT_OPENING_KINDS = (TENURE_OPENED, "succession.claimed")
SEAT_PREFIX = "off_"           # how every Office's id begins
#: THE KINDS OF A PERSON'S OWN MOVEMENT, derived the same way from the `contain` openers (`move`, `march`, `migrate`, ...).
MOVE_KINDS = _kinds_of_tenure("contain")[1]


#: THE KINDS A SEAT'S FOUNDING EMITS (`rosters.yaml: seat_founding_kinds`): a claim of one about a seat says it exists with no holder, so `vacant_named` reads it as a
#: ceasing. Each must be a kind a verb that writes `Office.exists` emits, or the load refuses (a kind nothing emits would never be held).
SEAT_FOUNDING_KINDS = frozenset(roster("seat_founding_kinds"))
_FOUNDING_EMITS = _emitted_by(v for v, r in _verbs.VERB_TABLE.items() if "Office.exists" in r.writes)
if not SEAT_FOUNDING_KINDS or not SEAT_FOUNDING_KINDS <= _FOUNDING_EMITS:
    raise SystemExit(f"rosters.yaml: seat_founding_kinds {sorted(SEAT_FOUNDING_KINDS)} is empty or names kinds no verb writing `Office.exists` emits ({sorted(_FOUNDING_EMITS)})")


#: The two ways an offer of a post comes to a no: they would not see whoever offered it, or answered the letter so.
POST_DECLINED_KINDS = frozenset((APPROACH_REFUSED, *_verbs.VERB_TABLE["confer"].refusals_by_clause["declined"]))
#: And the ways an appointment comes to nothing: a no, or the room that would not have it.
APPOINTMENT_LOST = POST_DECLINED_KINDS | frozenset(_verbs.VERB_TABLE["confer"].emits_by_degree["Failure"])


def _seat_news(ledger, obj) -> list:
    """`[(when, lap, predicate)]` OF EVERY CLAIM IN `ledger` ABOUT `obj` THAT SAYS SOMEBODY CAME TO HOLD IT OR CEASED
    TO, or THAT IT WAS FOUNDED EMPTY (`SEAT_FOUNDING_KINDS`), in ledger order. `vacant_named`'s read; `holders_named` reads its own."""
    return [(c.when, c.lap, c.predicate) for c in ledger
            if c.subject == obj and (c.predicate in opening_kinds(obj) or c.predicate in HOLD_CLOSE_KINDS or c.predicate in SEAT_FOUNDING_KINDS)]


def opening_kinds(obj) -> "tuple | frozenset":
    """The kinds of claim that say somebody came to hold `obj`. A SEAT is held by what fills one (`SEAT_OPENING_KINDS`): a ruling also opens a hold, on its paper, and names the judge's
    seat beside whoever it was given on, who holds no seat by it."""
    return SEAT_OPENING_KINDS if str(obj).startswith(SEAT_PREFIX) else HOLD_OPEN_KINDS


def named_lately(p: Person, seat: str) -> bool:
    """DID `p` NAME SOMEBODY TO `seat` THEMSELF WITHIN THE YEAR, as their own ledger has it?"""
    since = fade_of(p)[0] - len(SEASONS_OF_YEAR)
    return any(c.doer == p.id and c.when >= since for c in _filed(p.ledger).cell(seat, _verbs.VERB_TABLE["confer"].emits_at("Success")[0]))


def declined_post(p: Person, seat: str) -> frozenset:
    """ED-FA-0141: WHOM `p`'S OWN LEDGER SAYS TURNED `seat` DOWN WITHIN THE YEAR WHEN THEY OFFERED IT, face to face or by letter."""
    since = fade_of(p)[0] - len(SEASONS_OF_YEAR)
    return frozenset(c.touched for c in p.ledger if c.subject == seat and c.predicate in POST_DECLINED_KINDS and c.doer == p.id and c.touched is not None and c.when >= since)


def holders_named(ledger, obj) -> tuple:
    """THE PERSONS THE HOLDER'S OWN CLAIMS NAME AS HOLDING `obj` (a seat or a rung), newest first (v12 B11.08, `08_FI_01`
    edit 1; ED-IN-0292's last row: a fact about who holds a seat reaches a person as a claim through the channels, never as a
    world stamp). World-free: it reads `ledger` and the verb table's derived kinds, and nothing else.

    For each claim about `obj` whose predicate says somebody came to hold it (`opening_kinds`), the SUBJECTS of the claims of
    the same predicate deposited at the same `(when, lap)` -- the pairing key `deed_doer` and `_seen_index` use for a deed
    and its sighting, since WITNESS deposits every claim of one Event in one pass. A holder is dropped when a NEWER claim about
    `obj` carries a closing kind (`HOLD_CLOSE_KINDS`), a NEWER claim about him carries a death (`PERSON_DIED`), or a newer claim about him closes in
    the same `(when, lap)` as a closing claim about `obj` (one Event: his own release of it); a claim of the same key is not newer,
    so the seat's new holder survives the `tenure.closed` of the man he displaced.
    ⚠ OVER-INCLUSIVE, AND IT SAYS SO [ASSUMPTION; medium; Jordan to correct]: it cannot tell a person from another id by the
    ledger alone, so the seat itself is excluded and every other subject of the Event is named -- the conferrer beside the man
    conferred on (`claim_subjects`' `both`), and, when one person witnesses two seat changes in one lap, both holders. The reader
    that needs persons only (`world_q`'s call sites) drops the ids the world knows to be something else; it asks nothing of any
    person's state. Each holder once."""
    filed = _filed(ledger)
    if obj in filed.holders:
        return filed.holders[obj]
    opening = opening_kinds(obj)
    news = filed.holding
    # A closing claim ends the SEAT's holders at its `(when, lap)` (`seat_end`: the newest closing or death claim about `obj` itself -- the Event's one pass, the pairing key the
    # opener side uses; a witness of K's release of ANOTHER commitment holds `(K, tenure.closed, True)` at a newer key and says nothing of the seat). A holder's own closing claim
    # adds nothing the seat's does not (it ends his hold only at a key in `obj_close`, so never later than `seat_end`); only his DEATH ends it alone.
    seat_end = max({(c.when, c.lap) for c in news if c.subject == obj and (c.predicate in HOLD_CLOSE_KINDS or c.predicate == PERSON_DIED)}, default=None)
    ends: dict = {}
    for c in news:
        if c.predicate == PERSON_DIED and (c.when, c.lap) > ends.get(c.subject, (-1 << 60, 0)):
            ends[c.subject] = (c.when, c.lap)
    named: dict = {}
    for c in news:
        if c.subject != obj or c.predicate not in opening:
            continue
        key = (c.when, c.lap)
        if seat_end is not None and seat_end > key:
            continue
        for h in news:
            if h.predicate != c.predicate or (h.when, h.lap) != key or h.subject == obj:
                continue
            if ends.get(h.subject, (-1 << 60, 0)) > key:
                continue
            if h.subject not in named or key > named[h.subject]:
                named[h.subject] = key
    filed.holders[obj] = tuple(sorted(named, key=lambda x: (-named[x][0], -named[x][1], x)))
    return filed.holders[obj]


#: THE KINDS A CLAIM CARRIES WHEN SOMEBODY CAME TO COMMIT: what the `commit` openers emit (`_kinds_of_tenure`, derived, never spelt).
_COMMIT_OPEN_KINDS = _kinds_of_tenure("commit")[0] - HOLD_CLOSE_KINDS     # v19 JOINING: a tie closing, which a joining emits for a post laid down, gives nobody a house


def _names_a_house(c) -> bool:
    """Whether the claim `c` says its subject joined a house, or left one, and names it (`Claim.touched`)."""
    return c.predicate in (JOINED_KIND, RELEASE_KIND) and c.touched is not None and is_faction_proposition(c.touched)


def house_joined(ledger, who: str) -> frozenset:
    """The house `who` was last heard to join and not to leave, by the holder's own claims: empty where there is none."""
    moves = _filed(ledger).moves.get(who, ())
    last = max(((c.when, c.lap) for c in moves), default=None)
    joined, left = ({c.touched for c in moves if (c.when, c.lap) == last and c.predicate == kind} for kind in (JOINED_KIND, RELEASE_KIND))
    return frozenset(joined - left)


def heard_to_belong(ledger, prop: str) -> tuple:
    """WHOM THE HOLDER HAS HEARD BELONGS TO THE BODY `prop`, and not that they left it, sorted: word of a joining, whatever post they are known to hold (ED-IN-0659)."""
    return tuple(sorted(x for x in _filed(ledger).moves if heard_in(ledger, x, prop)))


def heard_in(ledger, who: str, prop: str) -> bool:
    """IS `who`, BY THE HOLDER'S OWN CLAIMS, OF THE BODY `prop`: the last word of them and it is that they joined it, and no later word is that they joined a house it may not stand beside (`factions_compatible`). Word of some
    other house, which `house_joined` takes as where they are now, does not end it (ED-IN-0660)."""
    moves = _filed(ledger).moves.get(who, ())
    last = max(((c.when, c.lap) for c in moves if c.touched == prop), default=None)
    return last is not None and not any(
        c.touched == prop and (c.when, c.lap) == last and c.predicate == RELEASE_KIND
        or c.touched != prop and (c.when, c.lap) > last and c.predicate == JOINED_KIND and not factions_compatible(FACTION_BY_PROP.get(c.touched), FACTION_BY_PROP.get(prop)) for c in moves)


def hidden_houses_of(ledger, who: str) -> frozenset:
    """THE HIDDEN HOUSES (`known_by_its_people`) THE HOLDER HAS HEARD `who` BELONGS TO, beside whatever house they are known for (ED-IN-0660)."""
    return frozenset(c.touched for c in _filed(ledger).moves.get(who, ()) if known_by_its_people(FACTION_BY_PROP.get(c.touched)) and heard_in(ledger, who, c.touched))


def ill_of_head(p: Person, house: str, fx=None) -> bool:
    """DOES `p` THINK ILL OF WHOEVER THEY BELIEVE HEADS `house`, themself never: the one they believe sits, not whoever seated them (`holders_named` names both)."""
    seat = HEAD_SEAT.get(FACTION_BY_PROP.get(house))
    sits = thought_to_hold(p, seat) if seat is not None else None
    return sits not in (None, p.id) and regard(p, sits, fx) < 0


def brought_by(ledger, prop: str) -> tuple:
    """WHO HAS TOLD THE HOLDER, THEMSELF, THAT THEY BELONG TO `prop`, and not that they left it, sorted: the only ones who can bring them in, since nobody walks up to a hidden body (ED-IN-0660). Somebody who overheard what
    was confided to another was not told; where it was said openly, everybody there was."""
    return tuple(x for x in heard_to_belong(ledger, prop) if any(c.touched == prop and c.predicate == JOINED_KIND and c.chain == (x,) and (c.visibility == "own" or c.holder in c.visibility) for c in _filed(ledger).moves[x]))


def bodies_heard_of(p: Person) -> frozenset:
    """THE BODIES `known_by_its_people` THAT `p` HAS HEARD OF, by word of somebody else's joining, which is the only way one hears of them (ED-IN-0659)."""
    return frozenset(c.touched for moves in _filed(p.ledger).moves.values() for c in moves
                     if c.predicate == JOINED_KIND and c.doer != p.id and known_by_its_people(FACTION_BY_PROP.get(c.touched)))


def _factions_named(ledger, who, held) -> frozenset:
    """THE FACTION PROPOSITIONS THE HOLDER'S OWN CLAIMS GIVE `who`: those paired with him by a claim of a kind a `commit` opener emits (the subjects of
    the claims of that kind deposited at his claim's `(when, lap)` that are rostered factions, `is_faction_proposition`: an emerged creed is not
    recognised by its id alone), and the faction of each rostered seat the claims name him holding (`holders_named`, `org_faction`'s rule through
    `SEATS_OF_FACTION`: a seat founded in play has no row, a stated limit). Where those give none, the house he was last heard to join and not to leave (`Claim.touched`, all
    that word of a joining carries); a post outranks it, since whoever takes up a cause may keep their seat, and old news told late is the last heard. `held` is `{seat: holders_named(ledger, seat)}`, read once by the caller."""
    out = set(_filed(ledger).joined.get(who, ()))
    out |= {faction_prop_id(f) for f, seats in SEATS_OF_FACTION.items() if any(who in held[s] for s in seats)}
    return frozenset(out or house_joined(ledger, who))


class SeatHolders(dict):
    """`{seat: holders_named(ledger, seat)}` over `SEATS_OF_FACTION`'s seats, FILLED ON FIRST READ: the `held` `_factions_named` takes. One per ledger, shared by every
    `faction_named` call over it (`decision/options.py::opening_set`, per referent), so the map is not rebuilt per referent and `any()`'s short circuit still skips the
    seats nobody touches. World-free, as `holders_named` is."""

    def __init__(self, ledger):
        super().__init__()
        self.ledger = ledger

    def __missing__(self, seat):
        out = self[seat] = holders_named(self.ledger, seat)
        return out


def faction_named(ledger, subject, held: Optional[dict] = None) -> Optional[str]:
    """THE ONE FACTION THE HOLDER'S OWN CLAIMS GIVE `subject` (v12 B26.08; `survey`'s person-side decline, `rosters.yaml: own_faction_declines`): the
    Proposition itself where it is a rostered faction; a person's, the one faction `_factions_named` gives him; a rung's, the one faction its named
    holders (`holders_named`) are given. `None` for none or for two -- canon states no precedence, as `faction_holding`'s. World-free: whether the
    world agrees stays the fold's (`world_q.faction_of`). `held` is a `SeatHolders(ledger)` the caller shares across referents; `None` builds one."""
    if is_faction_proposition(subject):
        return subject
    held = SeatHolders(ledger) if held is None else held
    facs = set(_factions_named(ledger, subject, held))
    if not facs:
        for h in holders_named(ledger, subject):
            facs |= _factions_named(ledger, h, held)
    return next(iter(facs)) if len(facs) == 1 else None


def petition_addressee(lords, matter) -> Optional[str]:
    """THE ONE LORD A MATTER IS PETITIONED TO (v12 B25.24): the first of `lords` (`world_q.governors_named`, nearest the petitioner's home first) that is not the
    matter itself -- a man is not asked about himself, so the lord next up takes an accusation of the nearest. `None` for none. The one owner: `world_q.complaints_held`
    (a matter already filed to its lord is not raised again) and `decision/options.py::_person_bags` (the fan) both ask it. World-free."""
    return next((g for g in lords if g != matter), None)


def vacant_named(ledger, obj) -> bool:
    """WHETHER THE HOLDER'S OWN NEWEST CLAIM ABOUT `obj` THAT SAYS SOMEBODY CAME TO HOLD IT OR CEASED TO IS A CEASING (v12
    B11.08, `08_FI_01` edit 1's sibling): he has heard it empty. A seat he has heard nothing of is not named vacant, and at one
    `(when, lap)` an opening beside a closing reads occupied -- `confer` emits both when it displaces an incumbent."""
    news = _seat_news(ledger, obj)
    if not news:
        return False
    newest = max((w, l) for w, l, _ in news)
    return not any(p in opening_kinds(obj) for w, l, p in news if (w, l) == newest)




def _last_moved(claims, actor):
    """`(when, lap)` of the holder's newest untold claim of a movement kind about himself (`MOVE_KINDS`), or `None`."""
    return max(((c.when, c.lap) for c in claims if c.subject == actor and c.predicate in MOVE_KINDS and not c.chain), default=None)


def _sightings(claims, moved) -> dict:
    """`{person: (when, lap)}` of his newest firsthand, untold `seen` claim naming each (`Seen.who`), no older than `moved`."""
    term = KNOWN_PERSON_CLAIM.get("seen_term")
    seen: dict = {}
    for c in claims:
        key = (c.when, c.lap)
        if c.predicate == SEEN_PREDICATE and c.source == "firsthand" and not c.chain and (moved is None or key >= moved):
            who = getattr(c.value, term, None)
            if key > seen.get(who, (-1 << 60, 0)):
                seen[who] = key
    return seen


def absent_persons(claims, actor) -> frozenset:
    """THE PERSONS THIS HOLDER'S OWN NEWEST CLAIM SAYS ARE NOT THERE (v17 OFFER/1): those whose newest firsthand, untold `absent` claim (what a refused
    `with` teaches its actor, `rosters.yaml: absence_claim`) is no older than his own newest movement -- once he has travelled since, it is stale (the claim's place is
    not compared) -- and no older than his newest firsthand sighting of them. `present_persons` and `opening_set` read it here. A
    person with no such claim is not in it (`04` §C.3 forbids an act only on a claim that contradicts it); whether someone never sighted is offered at
    all is `opening_set`'s older presence test, not this reader's."""
    moved = _last_moved(claims, actor)
    return _absent_since(claims, moved, _sightings(claims, moved))


def _absent_since(claims, moved, seen: dict) -> frozenset:
    """`absent_persons`' reading over a movement and sightings the caller already holds."""
    absent: dict = {}
    for c in claims:
        key = (c.when, c.lap)
        if (c.predicate == ABSENT_PREDICATE and c.source == "firsthand" and not c.chain and (moved is None or key >= moved)
                and key > absent.get(c.subject, (-1 << 60, 0))):
            absent[c.subject] = key
    return frozenset(who for who, key in absent.items() if who not in seen or seen[who] <= key)


def present_persons(claims, actor) -> tuple:
    """THE PERSONS THIS HOLDER HAS SEEN SINCE HE LAST MOVED -- the subset of `known_persons` of whom he holds a FIRSTHAND `seen` claim
    naming (`Seen.who`) deposited at a `(when, lap)` no older than his own newest claim of a movement kind about himself
    (`MOVE_KINDS`), sorted ids, never `actor` (v12 B11.08, `08_FI_02` edit 5). The one reader of BELIEVED co-location: from his own
    ledger and nothing else, so a man who walked away this lap is still named, and is told by letter or, of any other word, refused (`tell`'s
    `hearer` conjunct). With no movement claim, every firsthand sighting counts. A told sighting never does: the person who
    was told where somebody is has not seen him.

    v12 B11.84 (`U5c_VERBS_residue` §3 step 2): A PERSON HIS NEWEST `absent` CLAIM SAYS IS NOT THERE IS LEFT OUT, until a NEWER firsthand
    sighting of him (`absent_persons`' reading). The `absent` claim is the one a refusal on the `with` conjunct leaves its actor (`rosters.yaml: absence_claim`, deposited
    by `loop/witness.py`); the sighting must be strictly newer by `(when, lap)`, so a refusal read at the same moment as a sighting stands. A
    told claim never restores him (the line above: nothing told places a man here), and only the holder's own firsthand `absent` claim counts.
    The claim's value (the place) is not read: a sighting that counts here is already one since the holder last moved, so an `absent` claim
    older than the move is older than any sighting this reads."""
    moved = _last_moved(claims, actor)
    seen = _sightings(claims, moved)
    gone = _absent_since(claims, moved, seen)
    return tuple(x for x in known_persons(claims, actor) if x in seen and x not in gone)




# --- B11.21: moved byte for byte from `decision/options.py` (`agreement` .. `teller_weight`) and `epistemic.py` (`belief_contradicts`) ---
# `loop/witness.py` reads `ledger_weigh` and `refracted_confidence`, and `04` §C.3 has `decision/` import `person_q`, not the reverse: so the two
# functions and everything they call over a holder's own ledger live here, World-free (D-74, `08_FI_04` §6).

def belief_contradicts(p: Person, row: "VerbRow", subject: str, operands: dict,
                       via: "str | None" = None, weigh=None,
                       actor: "str | None" = None, tick: int = 0, decay: int = 0, fades: bool = False, why: "list | None" = None) -> bool:
    """§F1 clause 4 -- is `requires(verb)` KNOWN-FALSE from `p`'s OWN claims?

    ⚠ THE ASYMMETRY IS THE WHOLE POINT AND MUST NOT BE SOFTENED TO "requires holds". This returns
    True only when the person HOLDS A CLAIM THAT CONTRADICTS the requirement. Having no belief
    either way is NOT a contradiction, so the Candidate forms, the person acts on a false premise,
    and the fold refuses them -- which is §F1's "a person who *wrongly* believes the granary full
    still forms the Candidate ... That is T3 and L2 working."

    Jordan, 2026-09-02: *"we can't control how others perceive and interpret our words or
    actions"* and *"our understanding of all other words and actions is subjective and singular."*
    A filter on world truth would be `choose` reading the world; this reads one person's ledger.

    ⚠ `W-A`: IT ASKS THE VERB'S OWN TYPED CELL, NOT A ROSTER. A filter on
    `predicate in PERSON_PREDICATES and value is False` is a MEMBERSHIP TEST standing in for a
    requirement (`H-72`: the map from a requirement to a predicate), and the two vocabularies are
    DISJOINT, so clause 4 could not fire and the candidate set would be invariant with respect to
    everything that happened in the simulation (`H-116`). The predicate is DERIVED from the form
    (`stores:grain`, `condition`, `contain.path:D`), so there is one namespace and the write side
    has a name to aim at. `H-116`'s other half -- WITNESS depositing claims in that namespace -- is not this item.

    ⚠ AN UNTYPED VERB IS NOT CONTRADICTED. `evaluate(None, ...)` is UNKNOWN, and UNKNOWN is not
    False: a person cannot know a requirement fails when nothing states what the requirement is.
    That polarity is the OPPOSITE of the fold's, deliberately -- §F1 filters on belief and §42.2
    governs the resolver -- and the same `Verdict` carries both readings.

    ⚠ `W-C`: IT READS THE CANDIDATE'S OWN OPERANDS, WHICH IS WHAT MAKES THIS THE SAME QUESTION
    THE FOLD ASKS. `binding_from` would rebind `subject` onto whichever operand
    the cell called its entity -- so for `transfer` the person would ask *does the RECEIVER hold the
    grain*, and §54 item 7 asks about the GIVER's hearth: a different cell from the fold's and a
    defensible-looking answer to the wrong question. `operands` is the
    same bag the Act will carry, passed through the same `binding_of`, so the two sides differ
    only in WHAT THEY READ (one ledger, one world) and in POLARITY -- which is the difference
    that is supposed to be there.

    ⚠ PLAN POSITION `19`: AND THE SEAT, FOR THE SAME REASON. `via` is the seat the Candidate's act
    will be exercised through -- `decision/options.py::seat_of`, the value `pack_scenes` puts
    on `Act.via` -- and `binding_of` carries it exactly as `binding_from_act` does for the fold, so a
    `basis` conjunct (§F.24a form 7, `data/requires.py::Basis`) asks the person's ledger about THE
    SAME seat the fold will ask the world about. Omitted (`None`), the conjunct is UNKNOWN, which
    contradicts nothing.

    ⚠ TELLING WORKPLAN `T3a` (`ED-IN-0282`): `weigh` GRADES HEARSAY AS IT IS READ. `opening_set`
    passes `queries/person_q.py::teller_weight(p, fx)`, so a newer claim a teller passed on does
    not beat the person's own firsthand claim merely by being newer. The CLOSURE is passed in
    by the caller rather than built inside the reader, which keeps the reader one comparator. Omitted (`None`), the reader is unweighted.

    ⚠ v9 IN-15 / `H-201`: `actor` IS WHO THE CELL'S `actor` OPERAND BINDS TO, AND IT DEFAULTS TO `p`.
    The person choosing an act is its actor, so `opening_set` passes nothing. A WITNESS asking whether an act they saw could have happened is a
    different question -- *could THE ACTOR have done this, on what I hold* -- and answering it with
    `p.id` bound reads the witness's own granary instead of the actor's. The ledger stays `p`'s
    (the belief is the witness's); only the operand moves. `actor=None` is `p.id`, never "no
    actor": an empty binding would make every actor-bound form UNKNOWN, i.e. contradict nothing.

    ⚠ B09.01: `tick` AND `decay` ARE WHAT HE READS HIS CLAIMS AT (`LedgerReader`'s; `state/ledgers.py::present_confidence`):
    a stored `confidence` is what a claim was deposited at, and its fade is computed here, where it is read. Omitted, a
    hand-built ledger reads as deposited.

    ⚠ B51.08 (ED-IN-0408): `fades` (`Fixtures grievance_fades`, the caller's) DROPS A CLAIM READ AT PRESENT CONFIDENCE 0: a memory that has faded
    to nothing contradicts nothing, and no longer shadows an older claim the comparator would have read (`LedgerReader._best` ranks `when` first).
    `False` is the reading above, exactly."""
    if (row.requires or "").strip() in NO_PRECONDITION:
        return False
    said = _verdict_of(p, row, operands, via, weigh, actor, tick, decay, fades)
    if said.value is False and why is not None:      # v19 OFFERS: what stops it: the cell's named conjunct, else the read that decided
        why.append(said.failed or (said.observed[-1].predicate if said.observed else None))
    return said.value is False


def agreement(told: list[Claim], own: list[Claim], tick: int = 0, decay: int = 0) -> tuple:
    """§F4's `agreement`, DEFINED -- and defined over TWO CLAIM SETS, not over claims and
    convictions. Returns `(agreements, disagreements, paired_predicates)`.

    ⚠ V2 §F4 IS WRONG IN A WAY #353 NAMES AS ITS WORST FAILURE MODE. It writes
    `agreement(claims in p's own ledger where subject == p and source == told_by, p's own
    convictions)` -- the claim ledger against the convictions. #353 §9.3 is a table whose whole
    purpose is to keep those apart: the ledger holds what is **TRUE**, convictions hold what is
    **RIGHT**, evidence moves the first and argument moves the second, and *"WITNESS NEVER TOUCHES
    A BELIEF... This is the single most dangerous collision in the design."* A formula that scores
    agreement between them makes evidence bear on the moral layer, which is the collision itself.
    PLAN `W5` says as much: *"H-29's default is not injectable as written."*

    THE CORRECTION IS SMALL AND STAYS INSIDE §F4'S OWN ARGUMENT. §18.2 says standing is "the gap
    between what everyone reads off you and what you hold", and §F4 reads "what you hold" as
    convictions. Read it instead as WHAT YOU HOLD TRUE -- your own firsthand claims about yourself
    -- and both sides are the epistemic layer, the collision is gone, and all three properties §F4
    wanted survive: computable person-side, WRONG-ABLE (a liar moves your standing, which is T3),
    and no cross-holder read, so §20 is untouched.

    Claims are paired BY PREDICATE, on the `person_predicates` roster -- PLAN `W5`'s "defined
    predicate vocabulary". Without one, "pairing by predicate" is pairing on a free string."""
    agree, dis = _pair(told, own, lambda c: c.predicate, PERSON_PREDICATES, tick, decay)
    return agree, dis, agree + dis


def _pair(told: list[Claim], own: list[Claim], key: Callable[[Claim], Any],
          admit=None, tick: int = 0, decay: int = 0) -> tuple:
    """THE ONE PAIRING STEP: each `told` claim against `own`'s belief at the same `key`, `(agree, dis)`.

    `agreement` pairs by predicate on the `person_predicates` roster (`admit`); `record` pairs by
    `(subject, predicate)` over the cell predicates (`admit=None`, filtered by `record`). Both call
    this, so how a told claim is matched to what the hearer holds, and what counts as agreeing
    (`==`, whole-value), lives once.

    ⚠ THE MATE IS THE CLAIM `LedgerReader` CALLS THE BELIEF, NOT THE LAST ONE LISTED. Where `own`
    holds several claims at one `key`, the one paired against is `LedgerReader._best`'s -- most
    recent, then most confident -- because list order is the EVICTION sort (`state/ledgers.py`:
    `confidence x (when + 1)`), not an order of belief, and a second ladder here would score a
    truthful told claim against a belief the person no longer holds. A tie goes to the first
    listed, as `_best` has it."""
    by_key: dict = {}
    for c in own:
        if admit is None or key(c) in admit:
            by_key.setdefault(key(c), []).append(c)
    belief: dict = {}                   # key -> the claim `LedgerReader` would answer from
    agree = dis = 0
    for c in told:
        k = key(c)
        if k not in by_key:
            continue                    # nothing of your own to compare it against
        if k not in belief:
            belief[k] = LedgerReader(by_key[k], tick=tick, decay=decay).belief_among()
        mate = belief[k]
        (agree, dis) = (agree + 1, dis) if c.value == mate.value else (agree, dis + 1)
    return agree, dis


def contradicts(a: Claim, b: Claim) -> bool:
    """DO TWO CLAIMS CONTRADICT? THE PAIRING RULE'S ANSWER, EXPOSED ONCE: the same cell `(subject, predicate)` and a different value (`_pair`'s whole-value `==`, on the cell key
    `record` and `dissents` pair a cell claim on). The host (`dossier.against`, `world_q.contradicted_tellers`) and the modules ask it here, so none
    restates `==`. `decision/options.py` re-binds it by name (`options.contradicts`). Written out, not run through `_pair`: of two single claims there is no belief to
    pick, and building one per comparison was most of a late season's questions (`world_q.citable_to` compares every cite with every other)."""
    return a.subject == b.subject and a.predicate == b.predicate and not a.value == b.value


@dataclass(frozen=True)
class DossierRow:
    """ONE CLAIM ON THE CASE BOARD (`11_GO_player_surface_contract_B.md` §5's fields). The rows that share `(subject, predicate, value)` are one GROUP and carry one `support`.
    `record` is the id of the document on his live `hold` this claim is the content of (a `content:<kind>` claim of a record he holds), else `None`; `proof_kind` is
    the kind a Record's content claim has as a document (`matter_of_record` of its `content:<kind>`, as `world_q.filings` reads a held Record's) where `record` is set, else `proof_kind`'s
    kind of the claim (`""` where it is no proof: a cell, a refusal kind, a withheld confession); `against` the ids of his other claims on
    the same cell that disagree with this one."""
    claim: Optional[Claim]
    record: Optional[str]
    proof_kind: str
    support: float
    against: tuple


def dossier(p: Person, subject: Optional[str] = None, fx: "Fixtures | None" = None) -> tuple:
    """WHAT HE HOLDS, GROUPED BY WHAT IT SAYS -- `DossierRow`s, the groups in the order each was first held, a group's claims in ledger order; `subject` keeps one subject's groups,
    `None` every group (`IS-B2-FI-04`, `08_FI_07` §3). EVERY CLAIM OF THE LEDGER IS IN EXACTLY ONE ROW. Reads his own ledger, `hold` Tenures and fade, never a World; writes nothing.

    `support` is `LedgerReader._support` over the group's claims, read under `ledger_weigh(p, fx, tick)` -- the closure clause 4 reads his ledger by -- so the board shows what his
    decisions weigh: `1 - PROD over distinct origins (1 - weigh(c))`, a doer named by two tellers standing above one named by a single teller repeating himself. With no `fx` (a
    hand-built read), or a ledger `ledger_weigh` takes the plain reader for, every claim weighs 1.0. `against` is `contradicts` over the claim's CELL (`is_cell`): a claim of any other
    shape (an event kind, a `seen` struct, a `content:` claim) names no cell and nothing it could disagree with."""
    tick, decay = fade_of(p)
    weigh = ledger_weigh(p, fx, tick) if fx is not None else None
    held = {t.object for t in p.tenures if t.kind == "hold" and t.live}
    groups: list = []                                   # [(subject, predicate, value), [claims]]; `==`, not hash: a value need not be hashable
    for c in p.ledger:
        if subject is not None and c.subject != subject:
            continue
        key = (c.subject, c.predicate, c.value)
        for g in groups:
            if g[0] == key:
                g[1].append(c)
                break
        else:
            groups.append((key, [c]))
    rows: list = []
    for _key, members in groups:
        support = 1.0 if weigh is None else LedgerReader(members, weigh, tick=tick, decay=decay)._support(members)[0]
        for c in members:
            rec = c.subject if content_kind(c) is not None and c.subject in held else None
            rows.append(DossierRow(c, rec, (matter_of_record(content_kind(c)) if rec is not None else proof_kind(c)) or "", support,
                                   tuple(o.id for o in p.ledger if o is not c and is_cell(c) and contradicts(c, o))))
    return tuple(rows)


def deed_doer_claims(ledger, spec: dict, holder: str, against=()) -> dict:
    """`{doer: (the ids of the deed claims that name him, in ledger order)}`: `deed_doers`' answer, in its order, with what each rests on (`_named_deeds`, the one reading;
    B11.77's suspects line)."""
    out: dict = {}
    for c, doer in _named_deeds(ledger, spec, holder, against):
        ids = out.setdefault(doer, [])
        if c.id not in ids:
            ids.append(c.id)
    return {d: tuple(ids) for d, ids in out.items()}


# The ordinal is `data/rosters.py::REMOVE_ORDINAL`'s, built once there so the resolver-side `reception`
# reads the same ranks without importing decision code.


def channel_remove(channel: str) -> float:
    """HOW FAR FROM THE THING ITSELF A CHANNEL PUTS ITS WITNESS, in `[0, 1)`: `0` for presence, `(K-1)/K`
    for the most removed channel. REFRACTION's channel term (`refracted_confidence`, v9 IN-15).

        remove(ch) = k / K,         k = the place of `claim_source[ch]` in the ordinal of remove,
                                    K = how many distinct sources that ordinal holds

    ⚠ THE ORDINAL IS READ OFF THE ROSTER, NOT WRITTEN HERE. `rosters.yaml: witness_channels` is
    ordered strongest first and its note says the order follows `19_PLAN.md`'s ordinal of remove
    (*firsthand > knot-sourced > told > inferred*); the distinct `claim_source:` values in that order
    ARE the ordinal, so a channel's remove is its SOURCE's place. Two channels with one source
    (`document_key`, `chronicle`: both `told_by`) are equally removed, which keeps that note's
    *"the order decides only which channel is reported, never the source"* true of this term too.
    One spacing, `remove_distance`, read here and by `world_q.remove_weight` (`H-199`)."""
    return remove_distance(CHANNEL_CLAIM_SOURCE[channel])


def _verdict_of(p: Person, row: "VerbRow", operands: dict, via, weigh, actor, tick: int, decay: int, fades: bool):
    """What `p`'s own claims make of the cell `row` asks (`belief_contradicts`), with every reading it took."""
    return evaluate(row.requires_typed, LedgerReader(p.ledger, weigh, tick=tick, decay=decay, fades=fades), binding_of(p.id if actor is None else actor, operands, via))


def _read_from(filed: _Filed, subject, predicate) -> tuple:
    """All of a ledger that `LedgerReader.read` turns on for one cell: its claims, and, of whether somebody lives, when they were last seen alive (`_less_outseen`); of a deed heard of, the claims of it."""
    stem, _, kind = str(predicate).partition(":")
    if stem == "exists" and kind in DEED_TOUCHES:
        return tuple(c for c in filed.claims if c.predicate == kind and _done_to(c) == subject)
    return tuple(filed.cell(subject, predicate)), filed.alive.get(subject) if predicate == KNOWN_PERSON_CLAIM.get("predicate") else None


def _doubts_act(p: Person, act, weigh, tick: int, decay: int, fades: bool) -> bool:
    """`belief_contradicts` of `act` for its own actor (`dissents`' second prior). One Event lands several claims in one ledger and each asks this of the same act, so the last answer is kept on the filing,
    with all it read (`_read_from`): it stands while the same `weigh` is asked and none of that has moved."""
    row = VERB_TABLE.get(act.verb)
    if row is None or (row.requires or "").strip() in NO_PRECONDITION:
        return False
    filed, asked = _filed(p.ledger), (act, weigh, p.id, tick, decay, fades)
    if filed.doubted is not None:
        before, cells, answer = filed.doubted
        if all(a is b or (n > 1 and a == b) for n, (a, b) in enumerate(zip(before, asked))) and all(_read_from(filed, *at) == found for at, found in cells):
            return answer
    pay = act.payload if isinstance(act.payload, dict) else {}
    said = _verdict_of(p, row, pay, act.via, weigh, act.actor, tick, decay, fades)
    filed.doubted = asked, [((o.subject, o.predicate), _read_from(filed, o.subject, o.predicate)) for o in said.observed], said.value is False
    return said.value is False


def ledger_weigh(p: Person, fx: "Fixtures", tick: int = 0):
    """THE `weigh` `p` READS THEIR OWN LEDGER BY when asking `belief_contradicts` -- `teller_weight`,
    or `None` for a ledger holding no told claim AND no claim faded below `confidence_default` (`T3a`: such
    a ledger weighs 1.0 everywhere, which is the unweighted order exactly, tested, so it takes the plain
    reader; since B09.06 a ledger holding any faded claim gets the closure, told or not). One owner for both askers:
    `opening_set` (*may I do this*) and `dissents`' act-level term (*could the actor have done this*,
    `H-201`), so a person reads one ledger one way whichever question they put to it.

    ⚠ B09.06: AT `Fixtures.weigh_confidence` (`H-183`) THE CLOSURE ALSO WEIGHS HOW SURE HE STILL IS, so a ledger of his own
    claims takes it as soon as ANY claim has faded below `confidence_default` -- a ledger of fresh, full-confidence claims
    still weighs 1.0 everywhere and takes the plain reader, which reads as before. At `False` (the control, shipped until
    B09.08) the condition is today's: any told claim."""
    if any(map(_TOLD, p.ledger)):
        return teller_weight(p, fx, tick)
    if fx.get("weigh_confidence"):
        full, decay = fx.get("confidence_default"), fx.claim_decay()
        if any(present_confidence(c.confidence, c.when, tick, decay) < full for c in p.ledger):
            return teller_weight(p, fx, tick)
    return None


def dissents(p: Person, c: Claim, act=None, weigh=None, decay: int = 0, fades: bool = False) -> bool:
    """DOES WHAT `p` ALREADY HOLDS DISAGREE WITH `c`? REFRACTION's prior-belief term.

    `c` is a claim about to land in `p`'s ledger and not yet in it. Two priors, either of which
    dissents:

    1. ON THE CLAIM'S OWN KEY. The pairing is the tree's one pairing step, `_pair`, on the key the
       tree already pairs that kind of claim on -- no third key:
         * a claim ABOUT `p` on a `person_predicates` member: `agreement` -- §18.2's comparison of
           what others read off you against what you hold true of yourself, which is `AX-7`'s
           *"(2) IS REVISABLE BY (3)"* seen from the receiving end;
         * a claim on a CELL (`is_cell`): `record`'s pairing, `(subject, predicate)`;
         * anything else -- an event-kind claim (always `True`), a `seen` struct (each sighting a
           new value, so it would "disagree" with the sighting it reports), a `content:` claim --
           nothing, for the reason `record`'s docstring gives for not scoring those.
       FIRSTHAND only (empty chain, source `firsthand`), as in `agreement` and `record`: what you
       saw resists what you hear, and hearsay does not resist hearsay here.
    2. ON THE ACT IT REPORTS (`H-201`), when the caller passes `act` -- the act `c` says HAPPENED
       (`loop/witness.py` passes it for the event-kind and `seen` deposits of an act's own emission,
       never a refusal's). `p` dissents when their own ledger makes that act's `requires`
       KNOWN-FALSE FOR ITS ACTOR: `belief_contradicts` with `actor=act.actor`, on the act's own
       verb row, operands (its payload, as `binding_from_act` reads it) and seat (`act.via`) --
       the question `opening_set` asks of a Candidate, asked of somebody else's act, and never a
       second evaluation of `requires` against a ledger. The actor is BOUND, not defaulted: the
       default binds `p`, which asks *could I have done this* (a witness whose own granary is
       empty would doubt every transfer they saw). `weigh` is the reader's, `ledger_weigh`'s, as
       `opening_set` passes it -- so this prior reads the whole ledger, hearsay graded, unlike
       (1): it is the person's belief about the world, the one they choose by. [ASSUMPTION, `H-201`]"""
    tick = c.when                     # `c` lands now: the tick its holder reads his own claims at
    if c.subject == p.id and c.predicate in PERSON_PREDICATES:
        if agreement([c], [x for x in p.ledger if x.subject == p.id and x.firsthand], tick, decay)[1] > 0:
            return True
    elif is_cell(c):
        if _pair([c], [x for x in _filed(p.ledger).cell(c.subject, c.predicate) if x.firsthand], lambda x: (x.subject, x.predicate), None, tick, decay)[1] > 0:
            return True
    return act is not None and _doubts_act(p, act, weigh, tick, decay, fades)     # B51.08: as `opening_set` reads a claim faded to 0


def _judgement_rows(use: str) -> list:
    """The `judgement` rows of site `use`, in table order."""
    return [r for r in capability_rows(use) if r.role == "judgement"]


def _judgement_factor(p: Person, rows: list, fx) -> Optional[float]:
    """THE `judgement` ROWS OF ONE SITE, as one factor about the scale's mid-point (B04.06; U1 §8), or `None` for NO CAPABILITY: `None` where
    there are no rows, or `p` holds no value at any row's key (a READ, never a default; the caller reads it as the factor 1). The value is
    `p.attributes` at the row's `key`, on `substrate.descriptors.scale_of(key)`; the form is `about_mid`, its `gain` the Fixture the row
    names (`fx.get(row.gain)`), so a sweep of that Fixture overrides the shipped value through `fx`. `side: actor` is the only side read:
    `p` is the actor (the loader refuses any other). A site with several rows multiplies them. Its one caller is `temper` (`decision/choose.py`)."""
    factor = None
    for row in rows:
        held = (getattr(p, "attributes", None) or {}).get(row.key)
        if held is None:
            continue
        floor, ceiling = scale_of(row.key)
        one = about_mid(held, floor, ceiling, fx.get(row.gain))
        factor = one if factor is None else factor * one
    return factor


def refracted_confidence(p: Person, c: Claim, channel: str, gain: float,
                         act=None, weigh=None, fx=None) -> int:
    """REFRACTION -- `AX-7`'s divergence formula (v9 IN-15; `H-36`'s shape, `H-199`'s magnitude).
    How much `p` credits a claim landing in their ledger, from the channel it reached them by and
    what they already held:

        confidence' = floor( c.confidence * (1 - g * remove(channel))
                                          * (1 - g * dissent(p, c)) + 1/2 )

    `g` is `refraction_gain`, in `[0, 1]`; `remove` is `channel_remove`; `dissent` is `dissents`, 0
    or 1 -- with `act` (the act `c` reports happening) and `weigh` passed through to its act-level
    term (`H-201`); `fx` is read only for the claim decay (`None` reads 0). Each factor is in `[0, 1]`, so refraction only
    ever LOWERS a confidence, and at `g = 0` every factor is exactly 1: THE CONTROL, and the deposit
    is today's.

    ⚠ `H-36`'s SHAPE, KEPT: RECEIVER-SIDE, PER RECEIVER, AND NEVER THE EMISSION. Nothing here writes
    an Event or an Act; `act` is read only for `dissents`' act-level prior (H-201). It grades one
    person's copy as it lands, so two witnesses of one act hold it with different confidence and
    the act is untouched (`AX-7` layer (1)).
    ⚠ CONFIDENCE, NOT VALUE. `AX-7` allows either; what a copy may LOSE in its value is already
    owned (`loop/witness.py::_told_value`, r2 `02` §A.10), and a second value rule here would be a
    second owner of it. This is the axis no rule moved: every deposit took `confidence_default`, or
    the teller's own.
    ⚠ FROZEN AT DEPOSIT, UNLIKE `teller_weight`. CAT-3 grades a told claim WHEN READ because the
    hearer's relation to the teller can change later; the channel and the prior are facts of the
    moment the claim lands, and the carrier stores neither, so they are applied here, once. The two
    multiply into nothing shared: `teller_weight` never reads `confidence`.
    ⚠ THE PRODUCT IS THE SIBLINGS' METHOD (`teller_weight`'s `told_weight ** hops * relation *
    record`): the three inputs `AX-7` rules *"together"* each scale the credit independently."""
    if not 0.0 <= gain <= 1.0:
        raise ValueError(f"refraction_gain {gain!r} is outside [0, 1] (H-199): a factor below 0 "
                         "would turn a deposit's confidence negative")
    decay = 0 if fx is None else fx.claim_decay()
    factor = ((1.0 - gain * channel_remove(channel)) * (1.0 - gain * dissents(p, c, act, weigh, decay, bool(fx is not None and fx.get("grievance_fades")))))
    return int(c.confidence * factor + 0.5)


def _clamp(x: float, lo: float, hi: float) -> float:
    return lo if x < lo else hi if x > hi else x


def rank(p: Person, teller: str) -> int:
    """`+1` if the teller outranks `p`, `-1` if `p` outranks him, `0` if neither is known (CR-32, B21c.01, `H-181`).

    ONE SCALE, NEVER TWO. The teller's posts are the `marks` of `p`'s newest `seen` claim naming him (`epistemic._term_marks`: a title, or a post of a
    ladder that shows livery); `p`'s own are the `post` his live `hold`s carry (`Tenure.post`, stamped by `World._grant_remit`), so `p` reads no `World`
    (`AX-2`). The sign is the teller's ordinal minus `p`'s on the FIRST ladder of `offices.yaml: ladders:` both stand on; else, where both hold a title,
    the ordinal of the rung kind each governs in `rung_kinds`; a post is never compared with a title; else `0`. At no ladder declared nothing is stamped
    or shown, so every pair reads `0` as before."""
    newest = _filed(p.ledger).sighted.get(teller)         # by (when, lap), the later-appended of a tie
    if newest is None:
        return 0
    theirs = newest.value.marks or ()
    mine = [t.post for t in p.tenures if t.live and t.kind == "hold" and t.post is not None]
    mine_on, theirs_on = ladder_ordinals(mine), ladder_ordinals(theirs)
    shared = next((lid for lid in mine_on if lid in theirs_on), None)
    if shared is not None:
        a, b = theirs_on[shared], mine_on[shared]
    else:
        a, b = title_ordinal(theirs), title_ordinal(mine)
        if a is None or b is None:
            return 0
    return (a > b) - (a < b)


def record(p: Person, teller: str, fx: "Fixtures", tick: int = 0) -> float:
    """A TELLER'S RECORD WITH `p`: how often what `teller` told `p` matched what `p` holds firsthand
    (telling workplan `T6`, `ED-IN-0282`; E5).

        record = 1 + record_gain * (agree - dis) / (agree + dis)        agree + dis > 0
               = 1.0                                                    agree + dis == 0

    A PAIR is one claim of `p`'s own ledger whose `Claim.teller` is `teller`, against `p`'s own
    firsthand claim (empty chain, source `firsthand`) on the SAME `(subject, predicate)` cell: it
    agrees if one of his own looks found that value, and disagrees as below. It reads
    `p.ledger` and nothing else, so another person's claims cannot move it (`p` never reads a
    ledger it does not hold).

    ⚠ ONLY CELL PREDICATES PAIR (`is_cell`, `data/requires.py: CELL_STEMS`), BOTH SIDES. A `seen`
    claim is not a cell -- each sighting is a distinct `Seen` value, so a told sighting would
    "disagree" with the very sighting it reports -- and an event-kind claim (`news.told` ...) is
    always `True`, so any pair of them agrees for free.

    LIES: it disagrees only where `p`'s own look shows it was false WHEN IT WAS SAID TO BE SO (`shown_false`), so an honest repeat of old news is no pair at all.

    ⚠ ZERO PAIRS IS NEUTRAL, 1.0 -- DELIBERATELY NOT `standing_of`'s POLARITY. `standing_of` maps
    zero pairs to the MAXIMUM gap because there the thing measured is a flattering reading, and
    no evidence must not flatter. Here the thing measured is a stranger's reliability, and copying
    that polarity would read every teller `p` has never been able to check as maximally unreliable,
    halving their word (at the shipped gain) before they have said anything wrong. A teller with no
    record is exactly as credible as `told_weight` and `relation` make them.

    ⚠ A TELLER'S OWN CONTRADICTION IS A PAIR, SO IT LOWERS THEIR RECORD: the claim being weighed is
    one of the pairs. That is intended -- a teller who contradicts what `p` saw is, by that, less
    credited on the next cell -- and it is also why `record_gain` 0 (the control) is the only arm on
    which a told claim's weight is independent of the firsthand claims it contradicts."""
    gain = fx.get("record_gain")
    filed = _filed(p.ledger)
    agree = dis = 0
    for c in filed.told_cells.get(teller, ()):
        if c.chain[0] == p.id:      # his own word come back to him says nothing of the teller
            continue
        if shown_false(p, c):
            dis += 1
        elif any(o.firsthand and o.value == c.value for o in filed.cell(c.subject, c.predicate)):
            agree += 1
    if agree + dis == 0:
        return 1.0
    return 1.0 + gain * (agree - dis) / (agree + dis)


def tied(p: Person, teller: str) -> float:
    """B25.20 (S2D edit 4): HOW FAR `p`'S OWN LIVE `tie` TO `teller` COUNTS, as a share in `[0, 1]`: `task_share(degree)` of the band the bond took at
    (`Tenure.degree`; Partial half, `rosters.yaml: task_fraction`), or `0.0` where he owns no live `tie` to him. Reads `p.tenures` only (every Tenure whose
    subject he is), so it is the HEARER'S edge and nothing the teller owns: a tie is directed (`04` §A.3 row 9), and a tie by A to B is no weight B gives A.
    A tie with no `degree` (a hand-planted edge) reads the whole share, `task_share(None)`, as a flat act does. The strongest of several live ties to one
    partner (`_eff_tie` opens one) is read."""
    return float(max((task_share(t.degree) for t in p.tenures if t.live and t.kind == TIE_KIND and t.object == teller), default=0.0))


def teller_weight(p: Person, fx: "Fixtures", tick: int = 0) -> Callable[[Claim], float]:
    """THE `weigh` CLOSURE `LedgerReader` RANKS `p`'S CLAIMS BY (telling workplan `T3a`,
    `ED-IN-0282`; the reader `H-157` recorded as missing for `Claim.teller`).

        weigh(c) = 1.0                                       if c.chain is empty
                 = clamp01(told_weight ** hops * relation * record)   otherwise
        hops     = len(c.chain)         teller = c.chain[-1]           (origin = c.chain[0])
        relation = 1 + rank_gain * rank(p, teller)
                     + regard_gain * clamp(regard(p, teller, fx) / STANCE_MAX, -1, 1)
                     + tie_gain * tied(p, teller)           (B25.20: his own live `tie` to the teller, by its band's share; read only at `tie_gain` > 0)
                   (`regard` is G1's: stored stance plus the judged and told halves at their gains)
        record   = `record(p, teller, fx)`: 1.0 with no pair; else 1 + record_gain * balance (`T6`)
        stake    = `1 - rival_gain` when `p` holds a told `bond:rivalry` claim on `c.subject` whose origin (`chain[0]`) is the teller -- the teller's own
                   bond to the subject, which `boot/realm.py::seed_relations` deposits for its holder -- else 1.0 (`H-180`, B10.63). It depends on the
                   claim's SUBJECT, so it is not memoised per teller; the set of `(teller, subject)` pairs is read from `p`'s ledger once, on the
                   first told claim, and only at `rival_gain` > 0 (the shipped control reads no ledger for it).

    `RULINGS.yaml` CAT-3, closed: store the teller and grade the claim WHEN READ, by the hearer's
    belief about their relation to the teller -- so a revised regard re-grades every claim that
    teller ever passed on, and nothing is frozen at deposit. `hops` is read off `Claim.chain` (`T3b`):
    a retelling is a longer chain, so it weighs `told_weight` less again, and the `relation` is the
    hearer's to the one who told THEM, the last hop. A claim with an empty chain -- firsthand,
    seen, inferred, or a `told_by` deposit through a channel with no speaking actor -- weighs 1.0.

    ⚠ B09.06 `weigh_confidence` (`H-183`): AT `True` EVERY WEIGHT ABOVE IS MULTIPLIED BY HOW SURE HE STILL IS,
    `present_confidence(c) / confidence_default`, for a claim nobody told as for one somebody did (the empty-chain branch
    returns that share instead of 1.0), so a sighting he has half forgotten weighs half and a teller can outweigh it.
    Refraction sets the deposit-time `confidence`; this reads it once, here, at `tick`. At `False` (the control, shipped
    until B09.08) the closure is the one above, exactly, and reads neither `confidence` nor the decay rate.
    ⚠ THE TELLER FIXTURES (`told_weight`, `rank_gain`, `regard_gain`, `rival_gain`) ARE READ ON THE FIRST TOLD CLAIM, NOT AT BUILD. A
    ledger with no teller in it reads none of them. `weigh_confidence` and, when it is on, `confidence_default` and the
    decay rate are read once, at the closure's build.
    ⚠ AT THE CONTROL VALUES (`told_weight` 1.0, `rank_gain`, `regard_gain`, `rival_gain` and `record_gain` all
    0) EVERY CLAIM WEIGHS EXACTLY 1.0, save one from a teller he gives no credit (`distrusts`, LIES), which weighs 0 at any setting and is not believed, or has known to lie, which weighs the less (`relied_on`).
    ⚠ THE ONE-HOP BOUND. `told_weight` x `relation` x `record` is clamped at 1.0, and a one-hop claim
    at the shipped 0.5 stays strictly below a firsthand claim's 1.0 only while `relation` x `record`
    stays below 2. At NEUTRAL regard a good record ALONE gives 0.5 x 1 x 1.5 = 0.75 (< 1); 1.0 needs
    `relation` x `record` >= 2, i.e. at the best record (1.5) `relation` >= 4/3 -- regard >= 2/3 of
    `STANCE_MAX` at the shipped `regard_gain`. A regarded teller whose earlier hearsay was confirmed
    can therefore tie a firsthand claim on support and win on `when`; `rank` reads 0 (`H-181`) so it
    adds nothing yet. `record` is not independent of what it weighs: see `record`'s last warning.
    ⚠ `relation` AND `record` EACH DEPEND ON THE TELLER ALONE AND ON `p`'s LEDGER, WHICH DOES NOT
    CHANGE INSIDE ONE `opening_set`, so each is computed ONCE PER TELLER (except under `loop/witness.py`'s
    `ledger_weigh`, whose closure outlives deposits within one (witness, Event): its memo is the
    first-use ledger's). `weigh.noticed(claims)` is a first use that wants no weight (`LedgerReader.read`): a teller weighed
    after it is weighed by the ledger as it stood then."""
    gains: list = []
    first_used: dict = {}       # teller (`None`: any) -> how many claims the ledger held when a claim of theirs was first asked of
    relation_of: dict = {}      # `relation` depends on the teller alone: one stance scan per teller
    record_of: dict = {}        # `record` too: one ledger scan per teller
    rivals: list = []           # H-180: ONE set of `(teller, subject)` the hearer holds a told `bond:rivalry` claim for, scanned on the first told claim at `rival_gain` > 0
    # B09.06: read ONCE per closure. At `False` (the control) `sure` is never called and every weight is the one above.
    on = fx.get("weigh_confidence")
    full = fx.get("confidence_default") if on else 0
    decay = fx.claim_decay() if on else 0

    def sure(c: Claim) -> float:
        """How sure he still is of `c`: its present confidence (`state/ledgers.py::present_confidence`, read at `tick`) as a
        share of `confidence_default`. The one factor `weigh_confidence` adds; refraction set the deposit-time value."""
        return present_confidence(c.confidence, c.when, tick, decay) / full

    def noticed(claims) -> None:
        for c in claims:
            if c.chain:
                first_used.setdefault(c.teller, len(p.ledger))
                first_used.setdefault(None, len(p.ledger))

    def as_first_used(teller: Optional[str]) -> Person:
        """`p` with the ledger a first use of `teller` found."""
        held = first_used.get(teller, len(p.ledger))
        if held >= len(p.ledger):
            return p
        then = copy.copy(p)
        then.ledger = p.ledger[:held]
        return then

    def weigh(c: Claim) -> float:
        if not c.chain:
            return sure(c) if on else 1.0
        teller = c.teller
        if not gains:
            gains.extend((fx.get("told_weight"), fx.get("rank_gain"), fx.get("regard_gain"), fx.get("rival_gain"), fx.get("tie_gain")))
        told_weight, rank_gain, regard_gain, rival_gain, tie_gain = gains
        relation = relation_of.get(teller)
        if relation is None:
            then = as_first_used(teller)
            relation = (
                1.0
                + rank_gain * rank(then, teller)
                + regard_gain * _clamp(regard(then, teller, fx) / STANCE_MAX, -1.0, 1.0))
            if tie_gain:     # B25.20: at 0 (the control) `tied` is not read and `relation` is the sum above exactly
                relation += tie_gain * tied(then, teller)
            # LIES: his word weighs nothing with somebody who gives it no credit, and the less with anybody the less they rely on him
            relation = 0.0 if distrusts(then, teller, fx) else relation * relied_on(then, teller)
            relation_of[teller] = relation
        # H-180 (B10.63): a rival's report is discounted as interested. Read from `p`'s own ledger only; at gain 0 the factor is exactly 1.0.
        stake = 1.0
        if rival_gain:
            if not rivals:
                rivals.append(set((b.chain[0], b.subject) for b in as_first_used(None).ledger
                                  if b.chain and b.predicate == BOND_STEM + "rivalry" and b.value is True))
            if (teller, c.subject) in rivals[0]:
                stake = _clamp(1.0 - rival_gain, 0.0, 1.0)
        rec = record_of.get(teller)
        if rec is None:
            rec = record_of[teller] = record(as_first_used(teller), teller, fx, tick)
        w = _clamp(told_weight ** c.hops * relation * rec * stake, 0.0, 1.0)
        return w * sure(c) if on else w

    weigh.noticed = noticed
    return weigh


# ---------------------------------------------------------------------------------------------------------------------
# B24p.06 -- THE BEARING READING AND WHAT A PERSON CARRIES IN (V2 p2 §A.2 to §A.4, §G; p4 §K B2, B6, D4, D6; §L R1, 2, 13, 19).
#
# What a matter, a person or a thing shown MEANS TO A PERSON: what he wants, what he holds, whom he stands with. ONE derivation, the
# same whatever his role (party, adjudicator, audience). Every function here reads the person's OWN interior (a `Person` or a
# `PersonInterior`) and the operands the host passes (his `oblige` edges, the factions of his seats and of the parties he shares,
# his office's duty, the matter's `bears`); none reads a `World`, another person's ledger or a true attribute of anyone else.
#
# `bears` is `{tag: signed weight}`: how the matter bears on a pursuit or an affiliation, toward `for` (+) or `against` (-). The
# two rosters share no name (`Person.scar`), so one map serves `want` (pursuits) and `hold` (convictions). It has no tree carrier
# (C(B24p) UNDECIDED (5): B27.05 owns "which pursuits a topic bears on"), so the HOST passes it and `{}` is a matter that bears on
# nothing -- stake and fit then fall to `bond` alone `[HOOK]`.
#
# `[HOOK]` (V2 p2 §A.3's rule: a layer with no carrier is one more term in a sum the day it has one, read as 0 until then): kin and
# patronage (`tie`), needs, ambitions and a person's own goals (`want`: `data/goals.py` authors goals for an ORGANISATION, and nothing
# reads one off a person), a forged `Record` (`false_items`). The office's duty enters as the operand `duty`, empty until a host
# builds it.
# ---------------------------------------------------------------------------------------------------------------------

SHARED_FACTION_TIE = 0.3   # [JUSTIFIED: V2 p4 §K C-faction -- a shared faction is a tie, 0.3; no document derives the size]  # [ASSUMPTION; Jordan to correct]
OBLIGE_TIE = 0.5           # [JUSTIFIED: V2 p2 §A.2 -- a debt he owes is a tie as kin and patronage are, 0.5; no document derives the size]  # [ASSUMPTION; Jordan to correct]
# THE ONE HOME OF THE FLOOR (V2 p4 §L 2; A-139: being a party is a stake): the literal the season driver's `_stake` used to patch
# (no such patch stands in this tree: nothing here reads a floor but `bearing`).
PARTY_STAKE = 0.2          # [JUSTIFIED: V2 p2 §A.2 -- a party's least stake in his own case, toward his side, 0.2]  # [ASSUMPTION; Jordan to correct]
BEARING_PARTS = 3          # [JUSTIFIED: V2 p2 §A.2 -- `(want, hold, bond)`: the three sums a stake, a conflict and a lean are the mean of]

if "testimony" not in MATTERS:
    raise ValueError("`false_items` brings a `testimony`, and `rosters.yaml: matters` has none (V2 p2 §G: a false item is his own "
                     "false word, brought as testimony)")


def _clip(x: float, lo: float = -1.0, hi: float = 1.0) -> float:
    return max(lo, min(hi, x))


def _mean(xs) -> float:
    xs = tuple(xs)
    return ltr_sum(xs) / len(xs)


def _debt(p, q: str, edges) -> float:
    """What he OWES `q`, from the `oblige` edges the host passes: each live, un-`imposed` oath he swore to `q` (his `subject`, `q` the
    `object`) is one `OBLIGE_TIE`. An oath sworn TO him is `q`'s debt (a patron's side of it is `[HOOK]`), and a sentence a determination
    imposed (`Tenure.imposed`) is no oath he swore."""
    # B28.03: NOT `Tenure.sworn` -- an OBEDIENCE (`Tenure.obeyed`) is counted: `_eff_comply` opens it as "an obedience owed" the issuing seat for the writ's term, a live
    # debt while it stands. [ASSUMPTION; medium; Jordan to correct; revert: `t.sworn` for `t.kind == "oblige" and not t.imposed`.]
    return float(ltr_sum(OBLIGE_TIE for t in edges
                         if t.kind == "oblige" and t.live and not t.imposed and t.subject == p.id and t.object == q))


def tie(p, q: Optional[str], *, edges=(), shared_faction: bool = False, fx=None) -> float:
    """HOW ANOTHER PERSON BEARS ON HIM, `-1..1`: `clip(regard of q + debt[q] + 0.3 [a shared faction])` (V2 p2 §A.2). The regard
    is `regard(p, q, fx)` over the row type's own bound (`STANCE_MAX`, as `regard_step` and `teller_weight` read it), so a relationship is
    on `-1..1` as the sum is. Kin reaches it through `regard` (`own_worth`); patron or client is `[HOOK]` (no carrier), read as 0. `shared_faction` is the host's: whether `q`
    serves a faction he serves (a man cannot read another's faction, V2 p4 §K C-faction). Himself, and nobody, are 0.
    B28.35 (B28.34's row for Jordan's *opinion of the teller*; ED-SC-0067; H-267): the regard is `regard`, the one owner of how he regards
    `q` -- its stored half is `stance_toward`, which this read alone until here, and its computed addends (the deeds he judged and was told,
    the sentences he holds of `q`, the dues unmet at `q`'s door, the caste estimate) are sized by their own fixtures (`judged_gain`,
    `told_valence_gain`, `sentence_gain`, `dues_valence`, `heritage_gain`), never by a second gain here (two dials for one quantity, H-121).
    `fx=None` reads the stored half only (`regard`'s own rule), which is B24p.06's tie exactly. [ASSUMPTION; medium; Jordan to correct;
    revert: `stance_toward(p, q)` in place of `regard(p, q, fx)`, and the `fx` keyword dropped here, at `bearing` and at `sigma._present`]"""
    if q is None or q == p.id:
        return 0.0
    x = regard(p, q, fx) / STANCE_MAX + _debt(p, q, edges) + (SHARED_FACTION_TIE if shared_faction else 0.0)
    return _clip(x)


def _duty_of(duty, bears) -> float:
    """His office's duty where it names what the matter bears on: `sum(duty[t] x bears[t])`, `duty` `((tag, weight), ...)`."""
    return float(ltr_sum(d * bears.get(t, 0.0) for t, d in duty))


def bearing(p, bears, *, for_party: Optional[str], against_party: Optional[str], edges=(), duty=(), shares=(),
            party: bool = True, fx=None) -> tuple:
    """`(want, hold, bond)`, each `-1..1` toward `for`: how the matter bears on `p` (V2 p2 §A.2's three sums).

      * `want` -- his pursuits the matter bears on: `sum(pursuits[t] x bears[t])`. Needs, ambitions, goals `[HOOK]`;
      * `hold` -- his convictions over the roster's own ceiling (`AFFILIATION_CEILING`), and his office's `duty` (operand);
      * `bond` -- `tie(for) - tie(against)`; `shares`: the parties' ids who serve a faction he does.

    `party=True`: where `p` IS a party, his bond is raised as far as it goes until `mean(stake)` is at least `PARTY_STAKE` toward his own
    side -- being a party is a stake (A-139, V2 p4 §K B6, §L 2). This is the floor's one owner. `party=False` reads what the matter
    touches of his own beyond that. `fx` is `tie`'s (his regard's fixtures)."""
    want = _clip(float(ltr_sum(p.pursuits.get(t, 0.0) * w for t, w in bears.items())))
    hold = _clip(float(ltr_sum(p.conviction.get(t, 0) / AFFILIATION_CEILING * w for t, w in bears.items())) + _duty_of(duty, bears))
    bond = _clip(tie(p, for_party, edges=edges, shared_faction=for_party in shares, fx=fx)
                 - tie(p, against_party, edges=edges, shared_faction=against_party in shares, fx=fx))
    sign = 1.0 if p.id == for_party else -1.0 if p.id == against_party else 0.0
    if party and sign and sign * ltr_sum((want, hold, bond)) < BEARING_PARTS * PARTY_STAKE:
        bond = _clip(sign * BEARING_PARTS * PARTY_STAKE - want - hold)
    return (want, hold, bond)


def care(p) -> tuple:
    """`(want, hold, bond)` in `0..1`: how much each kind of thing moves him -- his strongest pursuit, his strongest held conviction over
    the ceiling, his strongest tie in either direction over the stance bound; each 0.5 where he holds none (V2 p2 §A.2)."""
    pursuits = [float(w) for w in p.pursuits.values() if w > 0]
    held = [c for c in p.conviction.values() if c > 0]
    ties = [abs(stance_toward(p, ref)) / STANCE_MAX for ref in {row[0] for row in p.stance if len(row) >= 3 and not _is_mark(row)}]
    return (_clip(max(pursuits), 0.0, 1.0) if pursuits else 0.5,
            _clip(max(held) / AFFILIATION_CEILING, 0.0, 1.0) if held else 0.5,
            _clip(max(ties), 0.0, 1.0) if ties else 0.5)


def takes_side(stake: tuple) -> Optional[str]:
    """Which side a man not named by the matter takes: the sign of `mean(stake)`, `None` where nothing bears (V2 p4 §K D4)."""
    m = _mean(stake)
    return None if m == 0 else "for" if m > 0 else "against"


def conflict(p, bears, *, for_party: Optional[str], against_party: Optional[str], edges=(), duty=()) -> tuple:
    """`(conflict, lean)`: his PARTIALITY, how far the matter is his own business and which way that leans (V2 p2 §A.2; p4 §K B6).

        conflict = (|want| + |duty| + max(|bond|, min(1, |tie to for| + |tie to against|))) / 3        lean = (want + duty + bond) / 3

    It reads his PERSONS (stance, debts, and being a party: the party's own `bearing` bond, his floor) and his WANT, and his office's duty
    where it names what the matter bears on. Never a conviction (p4 §L 19: it moves how he hears) and never a shared faction (§L R1: it
    moves how he hears, `tie`'s 0.3, not whether he is partial), so `bearing` is read here with no faction and no `shares`. Interests and
    ties on both sides are a conflict, never a cancellation: `bond` nets opposed ties, so the sum of their magnitudes is the other reading
    (p4 §K B6, §L 13)."""
    want, _, bond = bearing(p, bears, for_party=for_party, against_party=against_party, edges=edges, duty=duty)
    tf, ta = tie(p, for_party, edges=edges), tie(p, against_party, edges=edges)
    if p.id not in (for_party, against_party):
        bond = _clip(tf - ta)
    d = _clip(_duty_of(duty, bears))
    return ((abs(want) + abs(d) + max(abs(bond), min(1.0, abs(tf) + abs(ta)))) / BEARING_PARTS,
            ltr_sum((want, d, bond)) / BEARING_PARTS)


def believes(p, matter: str, fx, tick: int) -> float:
    """What he KNOWS of the matter, `-1..1` toward `for`, read from his OWN ledger through `said_of` at `tick` (V2 p2 §A.3; p4 §F 37): the
    claim he would say of `matter` (the subject), a held truth value read as `+` (`for` asserts it true) or `-`, by how sure he is NOW
    (`present_confidence / Fixtures.confidence_default`: a claim nobody refreshed fades). Only a TRUTH-VALUED claim says which side he holds (the
    pool is the ledger's `bool` claims, as `lie_said_of`'s is its cells): a witnessed sitting about the man (`sitting:*`, a number or a name) is
    not what he believes of him, nor is a bond he holds of him (`bond:<ground>`, `True`: a relationship, `BOND_STEM`), nor a wish he heard about him (`WISH_STEM`: what ought to be is not what is). Nothing held is 0 [ASSUMPTION: the matter's `for` side asserts its claim as held; Jordan to correct]."""
    said = said_of(_filed(p.ledger).truths, matter, fx, p, tick=tick, news=False)
    if said is None:
        return 0.0
    sure =_clip(said.confidence / fx.get("confidence_default"), 0.0, 1.0)
    return sure if said.value else -sure


def false_items(p, matter: str, side: str, fx, tick: int, *, said=None) -> tuple:
    """Where a false item comes from (V2 p2 §G; p4 §F 37, §K B2, D6): only HIS OWN FALSE WORD, one `testimony` he knows false
    (`sincere: False`), weighing as much as he is sure of what it contradicts; else `()`. Two routes to it, both reading his claims at `tick`:
      * `said` -- the false word his act carries (`Act.payload["said"]`, fixed at CHOOSE from `lie_said_of`) where the act's verb row
        proceeds with item `false` (S-R04.c3.07, PR #687 SCPC-2): it is his item, weighing his sureness of what it denies (`believes`' ratio);
      * otherwise, where `believes` runs against the `side` he speaks for and `lie_said_of` has a false value to say of what he holds, his
        own assertion of the contrary, weighing `|believes|`.
    A forged `Record` is `[HOOK]`: no act writes one."""
    if said is not None:
        return (Item(f"word:{p.id}:{matter}", "testimony", _clip(said.confidence / fx.get("confidence_default"), 0.0, 1.0),
                     source=p.id, about=matter, sincere=False),)
    b = believes(p, matter, fx, tick)
    if SIDE_SIGN[side] * b >= 0 or not lie_said_of(p.ledger, matter, fx, p, tick=tick):
        return ()
    return (Item(f"word:{p.id}:{matter}", "testimony", abs(b), source=p.id, about=matter, sincere=False),)


def strain_carried(rattles, fx) -> float:
    """What he carries in from earlier rattles (V2 p2 §A.4): `0.5 x` the sum, freshest first, of `max(0, 1 - strain_fade x scenes since)
    / 2^k` for the k-th freshest -- each rattle fades on its own clock and counts half the one before, so any number stays under 1.0 and
    nothing ratchets. `rattles` is the `(scenes since, ...)` the host counts from his acts' endings (B24p.20's reader)."""
    fades = sorted((max(0.0, 1.0 - fx.get("strain_fade") * s) for s in rattles), reverse=True)
    # The sum is under 1.0 for any count, but a float sum of more than 53 halvings rounds up to 2 x 0.5: clamp to the largest float below it.
    return min(0.5 * float(ltr_sum(f / 2 ** k for k, f in enumerate(fades))), math.nextafter(1.0, 0.0))


# ---------------------------------------------------------------------------------------------------
# EXPLAIN (B34.05) -- why a value is what it is, from what the person holds. `04` §C.11: no World, no walk of `causes[]` to `Act.actor`.
# ---------------------------------------------------------------------------------------------------

BODY_KIND = "body.changed"          # the claims a person holds of a body moving: `loop/matter.py`'s emission, deposited as any event is
STORES_KIND = "stores.changed"      # the claims he holds of a rung's stores moving
VALUE_KINDS = ("pursuit", "stance", "belief", "body", "stores")     # the first values a player meets, in the order he meets them


@dataclass(frozen=True)
class Value:
    """WHICH VALUE A PLAYER ASKS ABOUT. `kind` is one of `VALUE_KINDS`; `subject` the referent it is about (the candidate's subject for a `pursuit` or `stance`, the
    person or rung a `belief`, `body` or `stores` reading is of; `body` with none reads his own); `predicate` narrows a `belief` to one cell and names the verb of a
    `pursuit`; `amount` is the figure the player met, carried so a surface can print it beside its derivation (`explain` never recomputes it)."""
    kind: str
    subject: Optional[str] = None
    predicate: Optional[str] = None
    amount: Optional[float] = None


@dataclass(frozen=True)
class Derivation:
    """HOW A VALUE CAME TO BE, TERM BY TERM, FROM WHAT HE HOLDS. `terms` is one `(claim_id, source, confidence, when, contribution)` per claim of his OWN ledger that fed
    the value, in the order he holds them; `confidence` is read at his tick (`present_confidence`). `unattributed` is True where the value moved and no claim of his
    names an author."""
    value: Value
    terms: tuple
    unattributed: bool


def sightings_of(c: Claim, seen: tuple):
    """THE SIGHTINGS A CLAIM LANDED WITH, in the order he holds them: for a TOLD `c` (`chain`) the sightings its telling carried on its own chain (`seen[4]`), else his own on the claim's
    `(subject, when, lap)` (`seen[0]`); `()` where none. `seen` is `_seen_index` over the same ledger."""
    return seen[4].get((c.subject, c.when, c.lap, c.chain), ()) if c.chain else seen[0].get((c.subject, c.when, c.lap), ())


def names_a_doer(c: Claim, seen: tuple) -> bool:
    """DOES ANY CLAIM OF HIS NAME WHO DID `c`: its own `doer`, a `who` its value carries, a `who` on the sighting it landed with (his own, or the one its telling carried),
    or `deed_doer`'s pairing. `seen` is `_seen_index` over the same ledger."""
    sighted = sightings_of(c, seen)
    return (c.doer is not None or getattr(c.value, "who", None) is not None
            or any(getattr(s.value, "who", None) is not None for s in sighted) or deed_doer(c, seen) is not None)


# ---------------------------------------------------------------------------------------------------
# ACCOUNT (B34.03) -- what he has learned since a point, from his own ledger and nothing else. No act, no write. (Moved here from `decision/sheet.py` at
# B36.08: the journal below composes on it, and this module may not import `decision/`. `decision/sheet.py::account` wraps it, adding each row's `story` and `firmness`.)
# ---------------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class AccountRow:
    """One claim he holds that landed at or after `since`, as he holds it. `own` is `claim.doer == holder`, the echo of his own deed (WITNESS stamps `doer` only
    where the witness is the actor, so it leaks nothing a channel withholds). `prior` is the claim he holds on the same `(subject, predicate)` cell that landed
    latest before this one (a later `(when, lap)` than any other, a later place in his ledger on a tie), `None` where he holds none -- a quantity is trackable only for
    a person who holds claims about it. `unattributed` is a change he can see (`prior` differs in value, or the claim is an event-kind deposit, `person_q.is_deed`)
    for which no claim of his names a doer: no `doer` on it, no `Seen.who` on the sighting it landed with (his own, or the one its telling carried), no `deed_doer`
    answer. `claim.teller`, `claim.hops` and `claim.chain` say who told him, at how many removes. B38.75: `story` and `firmness` are the two readings of the claim that need the
    View's strands and the settings; `person_q` may not import `decision/`, so `account` here leaves them at their defaults and `decision/sheet.py::account` fills them."""
    claim: Claim
    own: bool
    prior: Optional[Claim]
    unattributed: bool
    story: Optional[str] = None     # B38.75: the id of the story of his (`StoryRow.id`) this claim belongs to; `None` from `account` here, filled by `decision/sheet.py::account` where it is handed his View
    firmness: str = ""              # B38.75: how firmly he holds it, a grade (`decision/sheet.py::firmness`); `""` from `account` here, filled by `sheet.account` where it is handed the settings


def account(p: PersonInterior, since: tuple) -> tuple:
    """THE PERSON'S OWN RECORD OF WHAT HE LEARNED SINCE `since` -- `(tick, lap)`, `world_q.landing_floor`'s own key: one `AccountRow` per claim of his ledger with
    `(when, lap) >= since`, in the order he holds them. Reads `p.ledger` and nothing else; writes nothing. ANOTHER PERSON'S REASONS ARE SHOWN EXACTLY HERE: as the claims
    he holds about that person's deeds, tellings and commitments, with their sources. A value no claim of his holds is in no row."""
    ledger = tuple(p.ledger)
    cells: dict = {}
    for i, c in enumerate(ledger):
        cells.setdefault((c.subject, c.predicate), []).append((c.when, c.lap, i, c))
    seen = _seen_index(ledger)

    def prior_of(c: Claim) -> Optional[Claim]:
        earlier = [(w, l, j, o) for w, l, j, o in cells[(c.subject, c.predicate)] if (w, l) < (c.when, c.lap)]
        return max(earlier, key=lambda t: t[:3])[3] if earlier else None

    rows = []
    for c in ledger:
        if (c.when, c.lap) < tuple(since):
            continue
        prior = prior_of(c)
        changed = (prior is not None and prior.value != c.value) or is_deed(c)
        rows.append(AccountRow(c, c.doer == p.id, prior, changed and not names_a_doer(c, seen)))
    return tuple(rows)


# ---------------------------------------------------------------------------------------------------
# THE JOURNAL (B36.08, NM-W5) -- a person's own account of the season, told only from what he holds. No act, no write.
# ---------------------------------------------------------------------------------------------------

#: How a claim came to be held (`rosters.yaml: claim_sources`), as a journal line says it: `saw`, `inferred` or `told`. The one owner of the reading;
#: `harness/chronicle.py::focus_tags` tags by it too. A told claim is neither seen nor inferred and is named so.
SOURCE_TAG = {"firsthand": "saw", "firsthand_via_knot": "saw", "inferred": "inferred", "told_by": "told"}
assert set(SOURCE_TAG) == set(CLAIM_SOURCES), f"claim_sources is {sorted(CLAIM_SOURCES)}; a journal line has no tag for the difference"

#: THE JOURNAL'S BOUND: the most recent `view_k` rows -- the same K claims a person's `View` holds to choose by (`Fixtures.view_k`, S18), read as the control
#: here exactly as `_CONTROL_SCAR_HOLD` is; a reader that holds the fixtures passes its own as `k`. `account` itself is unbounded (a person's whole ledger).
_CONTROL_VIEW_K = DEFAULT_FIXTURES.get("view_k")


def _says(term, value) -> str:
    """One `Seen` term as a journal segment, `" | <term>=<value>"`; `""` where the struct holds nothing for it (`None`; `marks=()` is shown and says so)."""
    return "" if value is None else f" | {term}={value}"


def journal(p: PersonInterior, since: tuple, k: int = _CONTROL_VIEW_K) -> tuple:
    """`tuple[str, ...]`: A PERSON'S OWN ACCOUNT OF WHAT HE LEARNED SINCE `since` (`(tick, lap)`), the last `k` rows of `account(p, since)` in the order he holds them, one line
    each, then one line of how he judged each other man he names. Reads `p.ledger` and `deeds_judged`'s own reading of `p` and nothing else: no `World`, no log, no act store,
    no walk from `causes[]` to an `Act.actor` (`04` §C.11, the `explain` shape). Writes nothing.

    A row line reads `<saw|inferred|told> | <claim id> | season <when>.<lap> | <subject> <predicate>` and then, only where the claim's own `seen` struct holds it:
      * `who=` -- `Claim.doer` (his own act), else the one `who` of a sighting it landed with or `deed_doer`'s pairing; a deed no claim of his names a doer of reads
        ` | unattributed` (`AccountRow.unattributed`), and a quantity that merely changed names nobody;
      * `why=` -- the sighting's `why`, ONLY for his own act (`Claim.doer == p.id`): another man's reason is never told, so a man he cannot read appears by his acts
        and no reason line (A-43);
      * `stratum=`, `marks=` -- the sighting's, as the channel supplied them.
    A line is told only for a claim he holds, so a death reaches the journal of a holder who learned of it (presence, trail or telling) and of no other (A-33).
    The tag is read off `Claim.source` through `SOURCE_TAG` (the rule `harness/chronicle.py::focus_tags` tags by); this module does not import the harness.
    The trailing lines are `judged by <p.id> (his own appraisal) | <who> | firsthand <x> told <y>`, `deeds_judged`'s two sums over the deeds he holds of that man, his OWN appraisal by his own
    pursuits, printed where either is non-zero. A person is named by his id: a name is a `World` read."""
    rows = account(p, since)[-k:] if k else ()
    ledger = tuple(p.ledger)
    seen = _seen_index(ledger)
    out, doers = [], []
    for r in rows:
        c = r.claim
        sighted = sightings_of(c, seen)
        struct = c.value if c.predicate == SEEN_PREDICATE else next((s.value for s in sighted if getattr(s.value, "who", None) is not None), None) \
            or next((s.value for s in sighted), None)
        who = c.doer or getattr(c.value, "who", None) or getattr(struct, "who", None) or (deed_doer(c, seen) if is_deed(c) else None)
        line = f"{SOURCE_TAG[c.source]} | {c.id} | season {c.when}.{c.lap} | {c.subject} {c.predicate}"
        line += f" | who={who}" if who is not None else (" | unattributed" if r.unattributed else "")
        line += _says("why", getattr(struct, "why", None)) if r.own else ""
        line += _says("stratum", getattr(struct, "stratum", None)) + _says("marks", getattr(struct, "marks", None))
        out.append(line)
        if who is not None and who != p.id and who not in doers:
            doers.append(who)
    for who in doers:
        judged, told = deeds_judged(p, who)
        if judged or told:
            out.append(f"judged by {p.id} (his own appraisal) | {who} | firsthand {judged:+.3g} told {told:+.3g}")
    return tuple(out)


def explain(p: PersonInterior, v: Value) -> Derivation:
    """THE DERIVATION OF A VALUE THE PERSON ALREADY HAS, from his own ledger and nothing else (no World parameter: a resolver-side fact cannot reach it, and no
    `causes[]` is walked to an `Act.actor`). Writes nothing.

      * `stance` -- the deed claims he holds of `v.subject` (`attributed_deeds`: firsthand and told), each worth what `deed_term` says at his own projected
        pursuits, the control scar shift and sworn bond. The score's gains (`judged_gain`, `told_valence_gain`) are fixtures this signature cannot see, so
        `contribution` is the claim's raw worth and the caller scales it; his own stance rows are not claims and are no term. A deed is attributed by
        `attributed_deeds`, so a stance is never `unattributed`.
      * `pursuit` -- the one claim a remembered refusal of verb `v.predicate` on `v.subject` was read from (`refusal_memory_claim`), `contribution` its present
        confidence; none where he holds none. The believed-odds factor is read from the View's query, a closure over the world: not his ledger, so no term.
      * `belief`, `body`, `stores` -- every claim he holds of `v.subject` (and `v.predicate`, for a `belief`; `BODY_KIND` of himself where `body` names no subject;
        `STORES_KIND` of the rung), `contribution` its present confidence. `unattributed` is True where one of them moved the value (an earlier claim on its cell
        differs, or it is a deed, or its kind is a change deposit) and no claim of his names a doer (`names_a_doer`): *"the larder fell from a cause you cannot name"*."""
    if v.kind not in VALUE_KINDS:
        raise ValueError(f"{v.kind!r} is not a value `explain` derives: {VALUE_KINDS}")
    if v.subject is None and v.kind not in ("body", "pursuit"):
        raise ValueError(f"a {v.kind} value names the subject it is about")
    tick, decay = fade_of(p)
    ledger = tuple(p.ledger)

    def held(c: Claim) -> int:
        return present_confidence(c.confidence, c.when, tick, decay)
    moved = []                         # the claims whose arrival changed what he holds, for the three kinds that read a cell
    if v.kind == "stance":
        axis_w = projected_axes(p)
        fed = [(c, deed_term(p, axis_w, c) * f) for c, f in attributed_deeds(ledger, v.subject, forgiven_since(p, v.subject))]
    elif v.kind == "pursuit":
        row = VERB_TABLE.get(v.predicate)
        c = refusal_memory_claim(p, row.emits_on_refusal, v.subject, tick, decay) if row is not None and row.emits_on_refusal and v.subject else None
        fed = [] if c is None else [(c, held(c))]
    else:
        subject = p.id if v.kind == "body" and v.subject is None else v.subject
        predicate = {"body": BODY_KIND, "stores": STORES_KIND}.get(v.kind, v.predicate)
        fed = [(c, held(c)) for c in ledger if c.subject == subject and (predicate is None or c.predicate == predicate)]
        moved = [c for c, _ in fed
                 if v.kind != "belief" or is_deed(c)
                 or any((o.when, o.lap) < (c.when, c.lap) and o.predicate == c.predicate and o.value != c.value for o, _ in fed)]
    seen = _seen_index(ledger) if moved else None
    unattributed = any(not names_a_doer(c, seen) for c in moved)
    return Derivation(v, tuple((c.id, c.source, held(c), c.when, w) for c, w in fed), unattributed)

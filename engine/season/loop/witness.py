"""`loop/witness.py` -- WITNESS -- barrier 4, the join. `04 §A.2`: owns claim deposits into each holder's OWN ledger; emits `claim.deposited`; token INTERIOR.

⚠ **THE BODY IS THE DRIVER'S OWN, BOUND BACK ONTO THE CLASS -- NOT A DELEGATING STUB.**
`loop/driver.py` ends with `SeasonDriver.witness = witness`, so `SeasonDriver.witness` IS this
function and `inspect.getsource(SeasonDriver.witness)` returns THIS SOURCE, which the tests that
read a step's body rely on (ED-IN-0203 step 9).

⚠ **THE TOKEN IS HANDED IN BY THE DRIVER (G2).** `SeasonDriver.season` mints an INTERIOR `Token`
through `loop/driver.py::mint_token` and passes it as `token`, once per lap; every gate write
below presents it. This module constructs none and calls no minter -- `tests/test_g2_token.py`
fails if it does.
"""

from __future__ import annotations

from dataclasses import replace
from typing import Optional

from engine.dice_engine.dice_engine import DEGREE_LABEL, DEGREE_ORDINAL, Degree

from ..data.days import LETTERS, stretch_days
from ..data.matrix import MATRIX, Step
from ..state.gate import BENCH_BASIS, TENURE_CLOSED, Token
from ..data.requires import LEDGER_DERIVED_STEMS, REQUIRES_STEMS, UNKNOWN, WITH_STEM, WORLD_ONLY_STEMS, binding_from_act
from ..data.arrangements import ARRANGEMENTS, DISPOSAL, kind_at
from ..data.instruments import INSTRUMENTS
from ..data.rosters import CASE_KIND, CHALLENGE_KIND, DEGREE_STEP, ENDING_VERDICT, FABRIC_NEWS, FACTION_BY_PROP, OPEN_LEADERS, known_by_its_people, FORM_KEY, GROUNDS_KEY, is_warrant
from ..data.rosters import (ARMY_PASSED, HARM_GRADES, 
    ABSENT_PREDICATE, WRITTEN_TELLINGS, CHANNEL_CLAIM_SOURCE, DISPOSAL_WRITES, EFFECT_NONE, EFFECT_STRIKE, EFFECT_YIELD, FINDING_TERMS, OBSERVATION_DEPOSIT_MODES, OBSERVATION_TERMS,
    KEPT_KINDS, DUTY_KINDS, capability_rows, BESIEGED_KINDS, PERSON_DIED, CAPTIVE_KINDS, PLACE_NEWS_KINDS, TAKEN_KINDS, TOWN_TAKEN, PROCEEDING_MOVES, PROCLAIMED, SEALED_PAPERS, WRITTEN_AS, READ_TO_ADDRESSEE, RECORD_CONTENT, SITTING_CLAIMS, SITTING_PREDICATES, SITTING_SOURCE, TERMS_SUPPLIED_BY, UNDEPOSITED_KINDS,
    WITNESS_CHANNELS, require_member, roster,
)
from ..data.rosters import ACCOUNT_FURTHER_KEY, ACCOUNT_KIND, ACCOUNT_SAID_KEY     # B26.07: an account's kind, and the keys what it says rides under
from ..data.rosters import CONVICTION_MOVED, COVERT_KINDS
from ..data.rosters import TOLD_ON_KINDS, check_told_on_kinds     # B25.06: the kinds an act's `said` is told on, beside the telling's own
from ..data.verbs import (CITED_KEY, CITES_KEY, CONCLUDED_KEY, CONCLUDED_STEM, CONCLUSION_KIND, EMITTED_KINDS, IN_CONFIDENCE_KEY, KIND_VERB, QUANTITY_STEMS,
                          VERB_TABLE, WISH_STEM)
from engine.substrate.descriptors import capability
from ..data.verbs import LIE_VERBS, counterparty_of, VERB_CAPABILITY, VERDICT_VERBS, VOCATION_SOURCED, ASKED_KIND, KIND_VERB, CHALLENGE_OVER, EVENT_KINDS, CHOICE_SOURCED, PLEDGE_SOURCED, SCHEDULED_KIND, TERMS_DRAFTED, TOPIC_OPERAND, WRIT_ANSWERS     # B26.01: which rows carry a questioning, and the topic an interview carries
from ..data.rosters import APPROACH_KINDS, APPROACH_LAPSED, MOTION_LAPSED, SITTING_PUT_OFF, SITTING_UNKEPT, VOTE_UNCAST, HINT_KEY, QUESTIONED_ABOUT, QUESTIONING_KEY
# ⚠ `04:178` lists WITNESS's reads as the log, the presence cache, the channel predicates and the act
# store. Refraction (v9 IN-15, H-201) is asker-first -- it grades what THIS holder believes -- so its rule lives
# in `queries/person_q.py` (B11.21, D-74: `ledger_weigh` and `refracted_confidence` moved there; this step imports nothing from `decision/`);
# it reads the verb table (`_happened`, `dissents`) and the holder's own stance (`regard`). `04:178` is exceeded on those two reads.
# IN-55's `held_claim_ids(w)` exceeds `04:178` a second time, beside the refraction reads: it reads every
# holder's ledger id set (to decide whether an Event changes only held claims, and so skip its fan),
# writes no ledger, and is a CONVENTION exceedance justified by IN-55's measured saving.
# v9 FI-03 exceeds `04:178` twice more, in `_found_claims`: it reads a driver-held store of finds
# (`self.findings`), and it reads OLDER ticks' Events by id (`event_by_id`), beyond "this tick's log".
# v11 CR-79 (`H-275`) exceeds `04:178` once more, in `_credit`: `world_q.commensurate` reads the HEARER'S
# and the TELLER'S held affiliations (`Person.conviction`), which the `may read` cell does not list. Read
# only when `regime_gain` is not 0, so the control reads nothing new. Kept on the WITNESS side, not in
# `decision/` (`refracted_confidence` takes no world-derived number: `decision/` stays an island, AX-2).
# v12 B26.07 (the account's told deposit) reads `rec.subject_matter` off the RECORD store, through `newly_held`, beyond "this tick's log, presence cache, channel
# predicates, the act store" -- the same Record-content read the content deposit already makes (position 15). A CONVENTION exceedance; the deposit still ends in `_deposit`.
# CONVENTION, no scan reads this step's person reads; AX-7's governors are widened by hunk H-L0-11.
from ..epistemic import (CHANNEL_PREDICATES, STRIFE_REACH, _reach_of, kept_close, _ended_entities, told_of, doer_known, taken_place, quarrel_heir, announced, town_news, released_as_heard, RUNG_EXISTS, SEEN_PREDICATE, found_places, _public_edge_ends, act_refs, changes_only_held_claims,
                         claim_subjects, contest_mark, deed_touch, deposit_anchor, deposit_holder_on, held_claim_ids, hold_holder_news, holds_trail, live_channels,
                         connects, non_anchor_subjects, observers_for, seen_showing, seen_subject, shown_terms)
from ..notice import notice, notice_on
from ..queries import cache, trouble_q, world_q
from ..data.instruments import UNLESS_KEY
from ..queries.person_q import JOINED_KIND, _names_a_house, present_persons
from ..data.verbs import CONDEMNED_KIND, CLEARED_KIND, CLEARS_KEY, CONDEMNS_KEY
from ..queries.person_q import TENURE_OPENED, is_offence, _filed, known_persons, FORGED_KIND, LIE_CALLED, LIED_OF, saw_it_so, distrusts, doubted, as_read, claim_words, paper_words, rests_on_paper, CAPABILITY_CLAIM, believed_capability, shown_false, COMPLIANCE_DEFERRED, DUTY_OATHS, COMPLIANCE_WITHHELD, TERMS_DECLINED, WRIT_ANSWERED_KINDS, BESTED, HAND_KINDS, HAND_PREDICATE, HELD_BY_PREDICATE, LedgerReader, NOTHING_LEFT, addressed_to, addressees_of, conflict, content_kind, content_value, fade_kept, grievance_fade, held_longer, keep_opinions, ledger_weigh, lossy_copy, opinions_resting_on, refracted_confidence, regard_parts, _deed_grievance, oaths_kept, quarrels_kept, RELEASE_KIND, judgments_kept     # `content_value`: moved to person_q at B11.71, still importable from here
from ..queries.world_q import hold_force
from ..state.attribution import event_by_id, actor_of, anchor_of, causing_act
from ..state.containment import ancestry, edge_named
from ..state.carriers import Claim, Event, Said, subject_of
from ..state.containment import file_edges
from ..state import ledgers
from ..state.ids import H, draw_factory
from ..trace_log import TRACE
from .post import BY_NEWS, Post, deliver, road_of, send
from .census import acquaintance
from .resolve import _milli
from ..seam.wrappers.sigma import bench_reading, sees_the_forgery, topic_of
from .effects_migration import LATE_STEM
from .effects_information import FORCE_KEY        # B28.06: a challenge's `force`, the writ's key (`_eff_issue`, `_eff_challenge`)
_ORDINAL_OF = {label: DEGREE_ORDINAL[d] for d, label in DEGREE_LABEL.items()}   # B28.06: a band's label -> its ladder ordinal (the ladder owner's two maps, joined)

# B11.66: THE KIND OF EVENT WHOSE HEARER'S DEPOSIT IS THE TOLD CHANNEL'S, `claim.held` of what was said -- not a deed SEEN, so no notice draw reaches it (the source's "a telling ... is unchanged").
TELLING_KIND = "news.told"
# v12 B25.06 (S2B §1; W3-4a, R4 §1.6): AND THE KINDS OF `rosters.yaml: told_on_kinds` (`proposition.believed`): an Event of one passes on the `said` its act carries, as a
# telling's does, so the trigger keys on the roster and never on the verb. Each member is refused at import unless it is an Event kind (S2B: *checked against `EVENT_KINDS`
# at load*); the kinds are derived in `data/verbs.py`, which imports `data/rosters.py`, so the check is called here, where both are bound.
TOLD_KINDS = frozenset({TELLING_KIND}) | check_told_on_kinds(TOLD_ON_KINDS, EVENT_KINDS)
# B11.66: the bands the notice draw's reading of one pair acts on, as labels of the one ladder, and the term a Partial withholds (`HAND_TERM`, defined below beside the found deposit).
NOTICE_FAILURE, NOTICE_PARTIAL, NOTICE_OVERWHELMING = (DEGREE_LABEL[d] for d in (Degree.FAILURE, Degree.PARTIAL, Degree.OVERWHELMING))

#: v17 M.D2: the predicate of the claim a writer holds when what he wrote found its reader dead.
LETTER_LAPSED = "letter.lapsed"

# B09.04 (`H-111`): the arms of the `finding_none_deposit` fixture (`none` | `actor`), bound at import like the roster beside it.
FINDING_NONE_DEPOSIT_ARMS = roster("finding_none_deposit_arms")

# B11.83: THE `absent` PREDICATE (`rosters.yaml: absence_claim`) is one predicate with one meaning: it is no `requires` grammar stem (a world fact `record`
# would pair), no `seen` or `content:` predicate and no emitted event kind.
if ABSENT_PREDICATE in REQUIRES_STEMS or ABSENT_PREDICATE in EMITTED_KINDS or ABSENT_PREDICATE in (SEEN_PREDICATE, RECORD_CONTENT.get("predicate")):
    raise SystemExit(f"rosters.yaml: absence_claim.claim.predicate {ABSENT_PREDICATE!r} is already a predicate another reader answers")

# v9 IN-22: THE SEAT CHANNEL -- the obligee channel (`epistemic._ch_post_remit`), borrowed for its
# `inferred` source and its live/off switch; this route's recipients are seat holders
# (`world_q.governors_of`), not obligees. The purview deposit in `witness` below
# rides it: its claim source is this channel's roster `claim_source:`, and it is live exactly when
# this channel is. Named once here and refused at import if the roster stops carrying it, so a
# renamed channel cannot leave the route silently dead (`RESIDE_KIND`'s shape, `world_q`).
SEAT_CHANNEL = "post_remit"
require_member(SEAT_CHANNEL, WITNESS_CHANNELS,
               f"seat channel {SEAT_CHANNEL!r} is not a `witness_channels` member",
               "rosters.yaml -- witness_channels",
               law="v9 IN-22 -- the purview deposit takes the seat channel's source and switch; a "
                   "name the roster does not carry would leave it dead or unsourced")
# v12 B25.05: THE CHANNEL A SENT DOCUMENT REACHES ITS ADDRESSEE BY -- the bureaucratic one (`epistemic._ch_document_key`), for its `told_by` source: he knows it by
# a document's business, not by being there. Refused at import as `SEAT_CHANNEL` is.
DELIVERY_CHANNEL = "document_key"
require_member(DELIVERY_CHANNEL, WITNESS_CHANNELS, f"delivery channel {DELIVERY_CHANNEL!r} is not a `witness_channels` member",
               "rosters.yaml -- witness_channels", law="v12 B25.05 -- a sent document's delivery takes a channel's source; a name the roster does not carry is unsourced")

ORDER_HELD = "order.held"       # ORDERS: the claim of a `hold` obeyed, read a season on (no Event: nothing happened)
ORDER_ARRIVED = "travel.moved"     # ORDERS: the arrival a `comply` that sends is judged by, the Event `move` writes on the day he comes


def _orders_done_by(w, act, kind: str) -> list:
    """ORDERS `mend`, `muster`, `drill`: `(id, Record)` for each order of `kind` to `act`'s actor that his deed answers to (a mend: at the site's rung), less those he refused."""
    site = w.sites.get(subject_of(act)) if kind == "mend" else None
    if kind == "mend" and site is None:
        return []
    refused = {x.subject for x in w.persons[act.actor].ledger if x.doer == act.actor and x.predicate == COMPLIANCE_WITHHELD} if act.actor in w.persons else set()
    return [(rid, rec) for rid, rec in sorted(w.records.items()) if rec.kind == "dispensation" and rec.subject_matter.get("order") == kind and rid not in refused
            and (kind != "mend" or rec.subject_matter.get("at") == site.rung) and addressed_to(rec.subject_matter, act.actor)]


def _bench_warrant(rec, verb) -> bool:
    """v19 ARREST: a warrant a bench's ruling drew up (`determine`'s custody). It is sent to its officer, who reads it (`addressee_reads`, the delivery block), and not to the room (`proclaimed`)."""
    return verb == BENCH_BASIS and is_warrant(rec.kind, rec.subject_matter)


def addressee_reads(rec, pid: str, verb) -> bool:
    """B11 lane A: DOES WITNESS `pid` READ DOCUMENT `rec` WITHOUT HOLDING IT -- two branches over `verb`, the verb of the
    act that made it (`world_q.minting_verb`): its kind and verb are proclaimed (`rosters.yaml: proclaimed`, B21.18, A-21:
    a decree's terms reach EVERY witness of its making), or they are put to the addressee's face (`rosters.yaml:
    read_to_addressee`) and he is among its addressees (`person_q.addressed_to`, the one owner). The content deposit's
    second reader beside the holder (below, in `witness`). The verb is what keeps a `covenant`'s dispensation in person:
    it is made by `issue`'s body, and only `issue`'s is listed. A covenant's paper is sent all the same (`_sent_terms`; BONDS/4's peace, and every other since DELIVERED). [ASSUMPTION; medium; Jordan to correct; revert: both
    rosters `{}`.]"""
    if proclaimed(rec, verb):
        return True
    if _sent_terms(rec, verb):
        return addressed_to(rec.subject_matter, pid)
    return (verb in READ_TO_ADDRESSEE.get(rec.kind, ()) or _bench_warrant(rec, verb)) and addressed_to(rec.subject_matter, pid)


def _sealed(w, e: Event, act) -> tuple:
    """ED-IN-0639: `(the papers, who may know what they say)` where `e` is the writing of a paper that is nobody else's business (`rosters.yaml: sealed_papers`), else `()`: its writer, whoever it is addressed to
    and whoever holds it."""
    if act is None:
        return ()
    papers = {r.id: r for c in e.changes if (r := w.records.get(c.subject)) is not None and act.verb in SEALED_PAPERS.get(r.kind, ()) and w.first_event_naming(r.id).id == e.id}
    if not papers:
        return ()
    held = {h.subject for rid in papers if (h := hold_force(w, rid)) is not None}
    return frozenset(papers), {act.actor, *held, *(a for r in papers.values() for a in addressees_of(r.subject_matter))}


def letter_taker(w, sender: str, addressee: str, rid: str, ends: Optional[tuple] = None) -> Optional[str]:
    """NOTICE/4 (v17 change 18): WHO READS LETTER `rid` IN THE ADDRESSEE'S PLACE, or `None` where it arrives. The road is the writer's to the addressee's
    (`world_q.route`); the first settlement on it held by a third person whose faction is at war with the writer's is where it can be taken, once, at
    `Fixtures.intercept_chance`, on the writer's stream keyed `intercept:<record id>`. No road, or no such holder, takes no draw. The paper does not move.
    `ends`: the two ends of the road it was sent by (`loop/post.py::road_of`); where the two stand now, with none given."""
    chance = float(w.fixtures.get("intercept_chance"))
    if not 0.0 <= chance <= 1.0:
        raise ValueError(f"intercept_chance {chance} is not a chance in [0, 1] (H-1841)")
    a, b = (ends or (world_q.place_of(w, sender), world_q.place_of(w, addressee)))
    found = world_q.route(w, a, b) if a and b else None
    if not found or not found[0]:
        return None
    holder = world_q.enemy_on_road(w, sender, found[0], (sender, addressee))
    if holder is None:
        return None
    return holder if draw_factory(w.world_seed, lambda: w.tick)(sender, f"intercept:{rid}").random() < chance else None


def _sent_terms(rec, verb) -> bool:
    """IS `rec` A PAPER OF TERMS THE POST CARRIES: a covenant's `dispensation` of a form not made `in_person` (`instruments.yaml`, the column)? A peace by letter went already (BONDS/4,
    v17); v19 DELIVERED sends the others the same way, with no act of the maker's own. The addressee reads the text and the paper stays with its maker (`ED-IN-0292` (1)); he answers it by
    `commit`, written, which travels back (`world_q.offers_answered`). It narrows decision D5 (`ED-SC-0102`), on the coordinator's ruling of 2026-12-27: agreements may travel by letter as
    peace does, homage not. [ASSUMPTION; medium; Jordan to correct; revert: `said.get(FORM_KEY) == "peace_letter"` alone.]"""
    said = rec.subject_matter
    if verb != "covenant" or rec.kind != "dispensation" or not isinstance(said, dict):
        return False
    form = INSTRUMENTS.get(said.get(FORM_KEY))
    return form is not None and not form.in_person


def proclaimed(rec, verb) -> bool:
    """B21.18 (A-21): IS DOCUMENT `rec`, MADE BY `verb`, PROCLAIMED -- its kind and minting verb in `rosters.yaml:
    proclaimed`. `addressee_reads`' first branch, and the told branch's test (a telling of it carries its terms)."""
    return verb in PROCLAIMED.get(rec.kind, ()) and not _bench_warrant(rec, verb)      # v19 SENTENCE: a bench's warrant goes to the officer, not to the room


def _told_content(act):
    """WHAT A TELLING PASSES ON: the `Said` the act carries, or `None`.

    ⚠ IT READS THE ACT AND NOTHING ELSE. What a person will say is decided at CHOOSE --
    `decision/options.py::opening_set` copies `queries/person_q.py::said_of(own ledger, subject)`
    onto `Act.payload["said"]` -- so WITNESS never opens the teller's ledger, which would be a
    ledger read by someone who is not its holder (`04_CODE_ARCHITECTURE.md` §B.2:245's STRUCTURAL
    row, `F8` carve-out: *"the ACTOR'S OWN ledger ... and no other"*). What a hearer receives is what
    the teller held when they chose to tell, not whatever landed in the teller's ledger between
    CHOOSE and WITNESS (`test_t1_what_hearers_receive_is_decided_at_choose_not_at_witness`).

    ⚠ `None` FOR A HAND-BUILT `tell` THAT CARRIES NO `said` -- a telling with nothing on it passes
    nothing on, which is the polarity this channel already has for an empty-handed teller.

    ⚠ `act.payload` IS NOT ALWAYS A DICT (`probes.py` builds bare-string payloads), hence the shape
    test. `act_refs` still owns *what is this act about* (§8); this reads the one other key."""
    pay = getattr(act, "payload", None)
    return pay.get("said") if isinstance(pay, dict) else None


_BAND_LABELS = frozenset(DEGREE_LABEL.values())
ARGUED_KIND = "argument.won"      # v17 NEWS/4: a `told_on_kinds` member whose point is the act's subject, not a `said` it carries
REVOKED_KIND = "tenure.revoked"    # v19 OWN DEED: a dismissal's own kind, beside `tenure.closed` on the same receipts
LOST_KIND = "argument.lost"       # v17 NEWS/4: a rally lost on the whole can still carry a hearer, who is left the point too


def _wish(predicate: str) -> str:
    """v17 NEWS/2: `predicate` AS A WISH, `ought:<predicate>`. A wish passed on again is the same wish, so the stem is never put on twice."""
    return predicate if predicate.partition(":")[0] == WISH_STEM else f"{WISH_STEM}:{predicate}"


def _takes_the_point(e: Event, pid: str) -> bool:
    """v17 NEWS/4: IS `pid` LEFT THE POINT ARGUED AT `e`? A rally is graded per hearer (`_eff_argue`), so whoever gave a verdict of their own takes it where that verdict was for the speaker, whichever way
    the whole went and whether or not it bore on anything they care for (ED-FA-0181); a bystander, who gave none, takes it where the argument was won. Read off the Event alone: the sitting's verdicts."""
    read = {line[1]: line[2] for line in e.ending if line[0] == ENDING_VERDICT}
    return DEGREE_STEP.get(read[pid], 0) > 0 if len(read) > 1 and pid in read else e.kind == ARGUED_KIND          # of one hearer, the act's own band is the answer: an argument yielded to is won before its verdict


def _argued_point(w, act, conf) -> tuple:
    """v17 NEWS/4: A WON ARGUMENT LEAVES ITS POINT -- the argued Proposition as something the arguer told, by the one told route; `()` where the act names none. A war and a claim to
    land are uttered with no predicate, their mood being all they say (`fac_a` war `fac_b`), so there the mood is the point."""
    pay = getattr(act, "payload", None)
    prop = w.propositions.get(pay.get("subject")) if isinstance(pay, dict) else None
    if prop is None:
        return ()
    said = prop.predicate or (prop.mood.lower() if prop.mood in (world_q.WAR_MOOD, world_q.CLAIM_MOOD) else "")
    return (Said(prop.subject, _wish(said) if prop.mood == "OUGHT" else said, prop.value, conf, as_of=(prop.when, 0)),) if said else ()


def _told_items(w, e: Event, act, conf) -> tuple:
    """B24.24 (FI_05_B E-3: A CITATION IS A TELLING): THE `Said`s THIS EVENT'S TOLD DEPOSIT PASSES ON, in the order the act gave them -- `said` (for the telling's own
    Event, `_told_content`), then one per id in `cites`: the `Said` the act carries for a cited claim (`CITED_KEY`, fixed at CHOOSE from the citer's own ledger, never
    opened here), or, for a cited Record, its content as a `content:<kind>` claim at `conf` with no chain (a Record carries no hold of its own; the deposit extends
    the chain by the citer). An id that is neither is passed on as nothing.

    ⚠ A CITATION IS TOLD AT EVERY BAND THE ACT GRADES, `Failure` included (ADM: the room heard it said even though the bench did not take it), so it is gated on the
    band alone and never on a filing or an admission. It fires on the Events the citing verb's OWN row emits (`KIND_VERB`) at a graded band: a refusal kind has no band
    (nothing was said), and an Event a later effect of the act emits (a conviction moved, a scar) is no telling and would deposit the same copy a second time.
    ⚠ Shape: `payload` is not always a dict (`_told_content`), and a `cites` that is not a tuple or list of ids is read as none."""
    items = []
    # B25.06: `TELLING_KIND` or a `told_on_kinds` member (`TOLD_KINDS`) -- B24.24's "`said` or `cites`" arm keys the `said` on the Event's kind, and the roster arm is beside it.
    said = _told_content(act) if e.kind in TOLD_KINDS else None
    pay = getattr(act, "payload", None)
    if e.kind == ARGUED_KIND:
        items.extend(_argued_point(w, act, conf))
    if said is not None:
        # v17 NEWS/2: A WISH IS PASSED ON AS A WISH -- an utterance in the `OUGHT` mood says what should be, and its hearer holds `ought:<predicate>`, never the fact. A predicate and value
        # the act states outright are what he said, of the act's own subject, as `_eff_utter` mints them: a founder's creed, not the claim (of himself, or of a deed of his) it was formed beside.
        # Words that are not the claim's are his own: they carry neither its chain nor the sighting paired with it.
        if e.kind != TELLING_KIND and isinstance(pay, dict):
            stated = {k: pay[k] for k in ("predicate", "value") if k in pay}
            words = said._replace(subject=pay.get("subject") or said.subject, **stated) if stated else said
            if pay.get("mood") == "OUGHT":
                words = words._replace(predicate=_wish(words.predicate))
            said = said if words == said else words._replace(chain=(), pairing=None, touched=None)
        items.append(said)
    cites = pay.get(CITES_KEY) if isinstance(pay, dict) else None
    if isinstance(cites, (list, tuple)) and e.degree in _BAND_LABELS and KIND_VERB.get(e.kind) == act.verb:
        cited = pay.get(CITED_KEY) or {}
        stem = RECORD_CONTENT.get("predicate")
        for cid in cites:
            if cid in cited:
                items.append(cited[cid])
            else:
                rec = w.records.get(cid)
                if rec is not None and rec.subject_matter is not None:
                    said_of_it = as_read(w.persons[act.actor], rec.subject_matter) if act.actor in w.persons else rec.subject_matter      # LITERATURE: nobody reads out what they cannot read
                    items.append(Said(rec.id, f"{stem}:{rec.kind}", content_value(said_of_it), conf))
    return tuple(items)


def _circle_of(w, act, rate: float):
    """v9 IN-18 `G6` (`H-197`, confidences): THE CIRCLE A TELLING IS MADE IN, or `None` when it is
    not made in confidence. With chance `telling_privacy` (one draw keyed by the telling's own id, so
    every hearer of one telling agrees and no other stream moves) the circle is `(teller, addressee)`
    -- the act's actor and the operand its row's `counterparty:` column names (`binding_from_act`) --
    and the told deposit stores it as `Claim.visibility` in place of `own`.

    ⚠ IT BINDS WHAT A HEARER MAY RETELL, NEVER WHO HEARS (§10 decision 1: private whispers are not
    built). WITNESS still decides recipiency by presence, so a bystander who overhears a confided
    telling holds the claim under the same circle, and is outside it. Who BREAKS a confidence is
    read at the fold (`loop/resolve.py::_confidence_broken`), off the retelling actor's own ledger.

    ⚠ `0` (the control, shipped) RETURNS `None` AND TAKES NO DRAW, so every deposit is `own` exactly
    as before `G6`. A telling that names no addressee (a hand-built act; a row with no counterparty)
    has no circle of two and is never private. `rate` is `telling_privacy`, read and range-checked
    ONCE PER BARRIER by `witness`, beside `gain` (a value outside [0, 1] raises there, `H-190`'s
    rule, whether or not any telling is deposited).

    ⚠ v12 B11.10 (`08_FI_02` edit 8): CONFIDING IS AN OPERAND, NOT A DRAW. A telling that carries `in_confidence` on its payload (`rosters.yaml: choice_sourced`,
    chosen at CHOOSE among `{false, true}`) is private exactly where it says so, and takes no draw; `telling_privacy` is the share for a telling that
    carries none (a hand-built act), at control 0."""
    row = VERB_TABLE.get(getattr(act, "verb", None))
    pay = getattr(act, "payload", None)
    own = pay.get(IN_CONFIDENCE_KEY) if isinstance(pay, dict) else None
    if own is None and rate == 0:
        return None
    hearer = binding_from_act(act).get(row.counterparty) if row is not None else None
    if not isinstance(hearer, str) or hearer == act.actor:
        return None
    if own is not None:
        return (act.actor, hearer) if own else None
    if draw_factory(w.world_seed, lambda: w.tick)(act.actor, f"confide:{act.id}").random() < rate:
        return (act.actor, hearer)
    return None


def _told_value(w, pid: str, e: Event, held, told_hash: str = None, stem: str = None, look: bool = False) -> object:
    """PLAN POSITION `15b` (r2 `02_THE_WRIT_AND_THE_WORD.md` §A.10, `ED-IN-0222`). WHAT A HEARER
    ACTUALLY RECEIVES, as opposed to what the teller holds: `held.value` unchanged at every band
    but `Partial`, where the copy may be lossy by exactly one of two mechanisms and never both.

    ⚠ THIS READS `held`; IT NEVER WRITES IT AND NEVER TOUCHES THE TELLER'S LEDGER. The caller
    deposits the RETURN VALUE into the HEARER's own ledger; `held` (the `Said` the act carries,
    read by `_told_content`) is not mutated anywhere in this module, which is `RR-P`'s test satisfied
    as an assertion (r2 `02` §A.10.3's table row, verbatim: *"the teller's own ledger --
    `_told_content` READS it and the branch writes the HEARER's ... the draw decided what the
    listener took away, never what the teller meant"*).

    ⚠ TWO BRANCHES, KEYED ON SHAPE, BECAUSE `held.value` IS NOT ALWAYS ABOUT A DOCUMENT. r2 `02`
    §A.10.1/§A.10.2 write the loss function against a `content:<kind>` claim specifically -- one
    dropped `to` id (§A.10.1), or one drifted number "inside the terms" (§A.10.2). In the
    live `record_kinds` roster (`rosters.yaml`): `dispensation`/`petition` carry
    `[terms, to, at]` / `[terms, to, from]`, and `terms` is a `PropositionId` -- a bare id string,
    and per §A.10.3 NEVER touched ("the rumour may misremember a number; it may not misremember
    WHICH OUGHT"); `at`/`from` are a rung/person id, also never touched, same row. So a content
    claim's ONLY droppable field is `to`, and there is no numeric field anywhere in this shape for
    the drift branch to act on -- a mismatch between r2's prose (written against a `terms`
    structure that carries a number) and the shipped carrier, said here rather than papered over.
    A content claim whose `to` cannot lose an id (absent, or down to its last remaining member --
    §A.10.1's own floor) is therefore deposited VERBATIM, not drifted: THE HONEST READING WHEN THE
    DESIGN NAMES A MECHANISM THE CARRIER HAS NO OPERAND FOR, rather than inventing one.

    ⚠ THE SECOND BRANCH IS WHERE A BARE NUMBER ACTUALLY LIVES: a claim whose `value` IS itself a
    plain number -- an observation claim's `stores:<kind>` or `condition`, never a `content:`
    claim -- has no `to` key and no document shape, but IS the numeric operand §A.10.2 names.
    Drifted within `told_drift_band` (`H-155`), sign-preserving, never crossing zero -- §A.10.2's
    three clauses, applied to the value directly since there is no `content:` wrapper to reach
    through.

    ⚠ B11.55 (`16_PESSIMIST_SC_E` edit 1): THIS BRANCH READS THE HEARER'S OWN LEDGER, which `04` §A.2's list of WITNESS's reads ("this tick's log, presence
    cache, channel predicates, the act store") omits -- the departure is named here, not hidden. WITNESS already reads that ledger at this deposit (the
    exact-triple guard that follows the call), so no new read class is opened. A hearer holding the cell FIRSTHAND (`Claim.firsthand`) hears
    the figure as it was said, not a drifted one, while `Fixtures knower_hears_true` is `True`: the teller's `record` with him is not moved by a copy that was
    only garbled in transit, and a lie told him is a lie he can catch (LIES: a half-good one was heard as his own figure, and never caught).

    ⚠ ANYTHING ELSE -- a bare `True`/`False` from an event-kind claim, an `epistemic.Seen` struct,
    any value with neither an addressee key nor a plain number -- carries nothing either branch
    can act on and is deposited VERBATIM.

    ⚠ THE SELECTION IS DETERMINISTIC AND SPENDS NO DRAW (§A.10.4). `sel` reuses the SAME hash the
    deposit's own claim id mints from (`H(w.world_seed, w.tick, pid, f"told:{e.id}")`, below and
    at the `tc = Claim(...)` construction) rather than calling `w.draw()` or `draw_factory` --
    both would spend a per-tick ordinal or a fresh RNG stream, shifting every unrelated draw in
    the season, which §A.10.4 forbids in terms: *"the lossy copy must not perturb the stream."*
    Per HEARER, not per telling, because `pid` is in the mix -- two hearers of one telling lose
    different things (§A.10.4's own point: a rumour fans into disagreement, not into one shared
    distortion).

    `told_hash`/`stem` are the caller's own precomputed values, when it has them (`witness()`'s call
    site already derives both); each defaults to `None` and is then derived here, so a caller with
    no precomputed value is unaffected. `look`: `held` is what `pid` is looking at himself, so what he held before
    is no guide to it where it has changed (B11.55's rule is for a word garbled on its way to a man who can check it); a figure he knew and finds unchanged he reads right."""
    if e.degree != "Partial":
        return held.value
    if told_hash is None:
        told_hash = H(w.world_seed, w.tick, pid, f"told:{e.id}")
    sel = int(told_hash, 16)
    if stem is None:
        stem = str(held.predicate).partition(":")[0]
    # v12 B26.07: THE SHAPE DISPATCH -- one dropped `to` id (§A.10.1) or one drifted amount (§A.10.2), else verbatim -- is `person_q.lossy_copy`,
    # shared with the written copy (`create_record`'s `account`). What is the HEARER'S alone stays here: his own id is never dropped (`spare`),
    # and B11.55 (`16_PESSIMIST_SC_E` edit 1): A HEARER WHO HOLDS THE FIGURE FIRSTHAND HEARS WHAT WAS SAID, NOT A GARBLED COPY (`knower_hears_true`; `False` is
    # the control, the drifted copy). Where it is his own figure the exact-triple guard at the deposit drops it; where it is not (LIES) he has caught a lie or old news.
    if isinstance(held.value, (int, float)) and not isinstance(held.value, bool) and stem in QUANTITY_STEMS:
        own = [c for c in w.persons[pid].ledger
               if c.firsthand and c.subject == held.subject and c.predicate == held.predicate]
        if own and w.fixtures.get("knower_hears_true") and (not look or LedgerReader(own).belief_among().value == held.value):
            return held.value
    return lossy_copy(held.value, stem, sel, w.fixtures.get("told_drift_band"), pid, ceiling=w.fixtures.get("condition_scale"))


def _told_pairing(e: Event, pairing):
    """THE PAIRING A HEARER RECEIVES (B11.22, `08_FI_06` edit 3; B11.53, `16_PESSIMIST_FI_A` edit 4): the teller's `Said.pairing` at a band whose `rosters.yaml: finding_terms`
    row shows `HAND_TERM`, and the same sighting WITHOUT `who` at a band whose row does not (shipped: `Partial`) -- the copy says that it happened and not who. One table,
    read by the finder's deposit (`_found_claims`) and this one: a hearer of a deed at a band holds what a finder at that band holds. A band no row names (the failing
    one, which no telling emits `news.told` at) shows nothing, so no hand. A judgment on a deed (ED-FA-0144) is given out to name whose it was, believed or not. Reads `pairing`, never writes it."""
    return pairing if e.kind == CONDEMNED_KIND or HAND_TERM in FINDING_TERMS.get(e.degree, ()) else replace(pairing, who=None)


def _refract(c: Claim, p, channel: str, gain: float, act=None, weigh=None,
             fx=None) -> Claim:
    """`c` AS THIS WITNESS RECEIVES IT: `c` with `queries/person_q.py::refracted_confidence`'s
    confidence (v9 IN-15, `AX-7`'s divergence formula; `H-199`). The one place every deposit below
    passes through, so the six `Claim` constructions share one rule rather than six. The caller
    decides WHETHER to refract (the gain is live and the witness is not the act's own actor); this
    decides HOW MUCH, and only the confidence moves -- id, value, source and chain are `c`'s.
    `act`/`weigh` reach `dissents`' act-level term (`H-201`): passed by the two deposits that report
    an act happening (event-kind and `seen`), `None` from the other three. `fx` is the world's Fixtures (the claim decay
    `refracted_confidence` reads), passed by the caller to every site alike."""
    return replace(c, confidence=refracted_confidence(p, c, channel, gain, act, weigh, fx))


def _credit(w, c: Claim, hearer: str, teller: str, regime_gain: float, ceiling: int) -> Claim:
    """`c` AS `hearer` CREDITS IT FROM `teller` (v11 CR-79, `H-275`; `strife-00` §5, R14/A12): the told
    claim's confidence, AFTER `_refract` (or as told, where nothing refracts), times
    `1 + regime_gain * commensurate(hearer, teller)`, clamped to `[0, max(ceiling, the uncredited value)]`
    and rounded as `refracted_confidence` rounds. `ceiling` is `confidence_default`, so a commensurate
    teller's credit may raise a claim up to it and never lowers one already above it [ASSUMPTION; medium;
    Jordan to correct; revert: the told claim's own pre-refraction confidence as the ceiling].

    ⚠ THE ONE FACTOR THAT MAY RAISE A CONFIDENCE, AND IT IS NOT IN `refracted_confidence`: the sign comes
    from two persons' own held affiliations (`world_q.commensurate`: the hearer's own conviction, never
    his settlement's), a world read `decision/` may not make, so it is applied here, beside `_refract`.
    ⚠ WHEN `regime_gain * c` IS 0 THE CLAIM IS RETURNED UNTOUCHED, rounding included: at the control, and
    for an unrelated pair. The caller calls this only when `regime_gain` is not 0, so the control does
    not read `commensurate` at all; the caller also range-checks the gain, once per barrier.
    ⚠ TOLD CLAIMS ONLY, FROZEN AT DEPOSIT: it departs from CAT-3's "graded when read" for this one factor
    (R14); `teller_weight` still grades the hop when read."""
    k = regime_gain * world_q.commensurate(w, hearer, teller)
    if k == 0:
        return c
    # `k` is in [-1, 1] (the range check and `commensurate`), so `x` is never below 0 and only the ceiling clamps
    x = min(c.confidence * (1.0 + k), max(ceiling, c.confidence))
    return replace(c, confidence=int(x + 0.5))


def _happened(act, e: Event):
    """THE ACT `e` REPORTS HAPPENING, or `None` -- what `dissents`' act-level prior (`H-201`) is asked
    of. `e` must be one of the act's verb row's `emits:` and none of its `emits_on_refusal:` (this ROW's
    column, the test `loop/driver.py` applies to *this Event is a refusal*; `verbs.REFUSAL_KINDS` is the
    cross-row union `is_deed` uses, and the two agree today): a witness
    who believed the act could not happen and saw it refused has nothing to doubt. A kind on both
    columns cannot say which, and takes no prior. An Event no act caused
    (MATTER, CALENDAR) and an act whose verb has no row report no act."""
    row = VERB_TABLE.get(getattr(act, "verb", None)) if act is not None else None
    if row is None or e.kind not in (row.emits or ()) or e.kind in (row.emits_on_refusal or ()):
        return None
    return act


# v9 FI-03 (`ED-FI-0002`): THE FOUND DEPOSIT'S CHANNEL AND ITS HAND TERM, named once and refused at import
# if the rosters stop carrying them (`SEAT_CHANNEL`'s shape). A finding is not a witness channel; it
# borrows the SEAT channel's slot for its claim source -- `inferred`, *known from the business, not seen*
# (`CHANNEL_CLAIM_SOURCE`; no source is coined) -- and for refraction's `remove` weight. It does NOT borrow
# the channel's live/off switch: a finding is the finder's own act, whatever the fan-out mode.
# [ASSUMPTION; medium; Jordan to correct; revert: the `co_located` slot (`firsthand`)]
FOUND_CHANNEL = SEAT_CHANNEL
# The observation term that names the actor -- the HAND a partial finding withholds (`rosters.yaml:
# finding_terms`): masked off the `seen` claim, and off the event-kind claim anchored on the actor.
HAND_TERM = "who"
require_member(HAND_TERM, OBSERVATION_TERMS,
               f"hand term {HAND_TERM!r} is not an `observation_terms` member",
               "rosters.yaml -- observation_terms",
               law="v9 FI-03 -- the found deposit masks the term that names the actor; a name the roster "
                   "does not carry would mask nothing and show every finder the hand")


def _skill_shown(w, a, degree, kind=None):
    """WHAT AN ACT SHOWS OF ITS DOER'S SKILL (ED-FA-0158): `(skill, 1)` where it was done very well, `(skill, -1)` where it was done badly, else `None`. A lesson shows its teacher's. A verdict shows none: its
    band says whether the matter carried, not how well it was judged; nor does a hearer's own crisis (`conviction.moved`), which names the act that moved him."""
    step = {"Overwhelming": 1, "Failure": -1}.get(degree)
    if step is None or w.fixtures.get("skill_seen") is None:
        return None
    if kind in KEPT_KINDS:
        return next(r.key for r in capability_rows("keeping") if r.role == "dice"), step      # a season's keeping shows the lord's, who did no single act (`loop/keeping.py`)
    if a is None or kind == CONVICTION_MOVED or a.verb in VERDICT_VERBS:
        return None
    key = VERB_CAPABILITY.get(a.verb) or (a.payload or {}).get(VOCATION_SOURCED.get(a.verb))
    return (key, step) if key else None


def _ungraded(row) -> bool:
    """B11.14: A VERB ROW THAT DECLARES NO WRITE AT ANY BAND AND NO BANDS -- the shape of an ungraded inquiry (`interview`), read off the
    row's columns (`writes`, `writes_by_degree`, `emits_by_degree`), never off its name. `None` (an Event no act caused, a verb with no
    row) is not one."""
    return row is not None and not row.writes and not row.writes_by_degree and not row.emits_by_degree


def _live(w, h) -> bool:
    """A HELD CLAIM THAT IS STILL LIVE: read at a confidence above 0 at `w.tick` (`present_confidence`, the one owner of the fade -- the
    reading `epistemic.holds_trail` takes). The exact-triple dedup guard (`_holds_live`) asks it of the held copy it would skip on: a claim he
    has FORGOTTEN does not block a re-deposit (a trail re-offered by `trail_of` must land, and a witness who saw a deed again holds it again)."""
    return ledgers.present_confidence(h.confidence, h.when, w.tick, w.fixtures.claim_decay()) > 0


def _holds_live(w, p, subject, predicate, value) -> bool:
    """THE EXACT-TRIPLE DEDUP GUARD, once: `p` holds a LIVE copy, firsthand-or-told with no chain, of `(subject, predicate, value)` (`_live`). The three
    deposits that skip on it (a finding's claim, an ungraded deed's repeat, a `concluded:` claim) ask it here."""
    return any(h.subject == subject and h.predicate == predicate and h.value == value and not h.chain and _live(w, h) for h in p.ledger)


def _found_claims(self, w, e: Event, claim_rule: str, conf, mode: str, gain, cfx):
    """v9 FI-03 (`ED-FI-0002`): THE CLAIMS A FINDING DEPOSITS -- `(finder, trail Event, Claim)` per claim,
    yielded per uncovered trail Event so each re-check sees the deposits already written.

    `self.findings` is POPPED here (`((trail id, terms shown), ...)`, put there at RESOLVE). The
    `holds_trail` re-check exists because two finds of one Event can reach one WITNESS -- a second
    `research` of the same Record deposits nothing once the finder holds the hand, and only the triples he lacks before. The claims are the fan's own shapes
    (`claim_subjects`, `seen_subject`), masked to the terms the band shows (`seen_showing`)."""
    found = self.findings.pop(e.id, ())
    pid = actor_of(w, e) if found else None
    p = w.persons.get(pid)
    if p is None:
        return
    src = CHANNEL_CLAIM_SOURCE[FOUND_CHANNEL]
    for fid, terms in found:
        f = event_by_id(w, fid)
        if f is None or holds_trail(w, p, f, claim_rule):
            continue
        # `act_of` holds only the acts THIS driver folded; a trail Event older than the driver (or
        # folded by another) is read back through the log's own attribution rule, so `who`, `stratum`
        # and `marks` still have an act to read.
        act_f = self.act_of.get(fid) or causing_act(w, f)
        refracting = bool(gain) and actor_of(w, f) != pid
        prior_act = _happened(act_f, f) if refracting else None
        prior_weigh = ledger_weigh(p, w.fixtures, w.tick) if prior_act is not None else None
        # B11.58: a band showing the hand files the deed under the actor, not under a cover's alias (`deposit_anchor`).
        subjects = claim_subjects(w, f, claim_rule, act_refs(act_f), deposit_anchor(w, f, HAND_TERM in terms))
        if HAND_TERM not in terms:
            subjects = non_anchor_subjects(subjects, anchor_of(w, f))
        out = [Claim(H(w.world_seed, w.tick, pid, f"found:{e.id}:{fid}:{n}"), pid, subj, f.kind,
                     True, w.tick, src, conf, "own", e.day, doer=None)
               for n, subj in enumerate(subjects)]
        # FORGERIES: and, the hand known, whom the deed was done to, as an onlooker learns it
        touch = deed_touch(w, f, act_f, actor_of(w, f)) if HAND_TERM in terms else None
        if touch is not None:
            out = [replace(c, touched=touch[1]) if c.subject == touch[0] else c for c in out]
        subj = seen_subject(w, f, pid, mode)
        if subj is not None:
            masked = seen_showing(w, f, act_f, pid, terms)
            out.append(Claim(H(w.world_seed, w.tick, pid, f"found_seen:{e.id}:{fid}"), pid, subj,
                             SEEN_PREDICATE, masked, w.tick, src, conf, "own", e.day, doer=None))
        for c in out:
            # B11.61 (CP-T06-03): `holds_trail` is true only of a finder who holds the HAND, so a partial finder's later, better find reaches here
            # holding some of what it deposits. Only the triples he lacks are deposited -- the told channel's exact-triple guard (a held copy of
            # the same subject, predicate and value, with no chain, skips), one deposit over; a deposit made earlier in this barrier is
            # already in `p.ledger` (`World.write` applies synchronously), so no second dedup set is kept.
            if _holds_live(w, p, c.subject, c.predicate, c.value):
                continue
            yield p, f, (_refract(c, p, FOUND_CHANNEL, gain, prior_act, prior_weigh, cfx)
                         if refracting else c)


def _found_place_claims(self, w, e: Event, conf):
    """B12c.10 (`IS-B3-SE-06` (2); design (9)): THE CLAIMS A SEARCH OF A RUNG DEPOSITS -- `(finder, Claim)` per hidden rung it names (`epistemic.found_places`), `(rung, exists:Rung, 1)` into
    the finder's OWN ledger, at the ordinary confidence and the found channel's source (`FOUND_CHANNEL`, as `_found_claims`): his known-places entry IS that claim (no second store), so
    `places_named` names the rung from his next deliberation. Beside `_found_claims` and keyed on no band: a hidden place is a rung, not an Event, so no `finding_terms` row masks it."""
    got = found_places(w, e)
    if got is None:
        return
    finder, rungs = got
    src = CHANNEL_CLAIM_SOURCE[FOUND_CHANNEL]
    for r in rungs:
        yield finder, Claim(H(w.world_seed, w.tick, finder.id, f"found_place:{e.id}:{r}"), finder.id, r, RUNG_EXISTS, 1, w.tick, src, conf, "own", e.day, doer=None)


def _sitting_claims(self, w, e: Event, conf: int) -> list:
    """B24p.22 (V2 p2 §J; p4 §K B2, B4, B21, C1, C4): WHAT A SITTING SHOWED, DEPOSITED WITH THOSE WHO SAW IT -- `[(person, Claim), ...]`, each into the holder's
    OWN ledger (the caller's `_deposit`), read from the Event's `ending` alone (`world_q.ending_beats`, `ending_sitting`, `ending_card`, `ending_arrangement`):
    no true attribute, no `terms`, no second roll. `[]` for an Event no proceeding wrote. The kinds, their subjects and values are `rosters.yaml:
    sitting_claims`'; each is held by every person in the sitting's room (`Sitting.cond`) but where it says otherwise:

      * `rattled`, `shown`, `conceded`, `contumacy` -- of the speaker, from each beat that rattled a man, showed an item, conceded (a move whose effect
        is `yield`) or rested or pressed in place of an answer it owed (`evaded`: C1);
      * `hypocrite` -- of the speaker, held ONLY by those in that beat's `caught` (B2: those whose own reading turned the speech he did not hold);
      * `temper` -- of a man, the FIRST beat he speaks with his temper broken, once a sitting (C4);
      * `partial` -- of a decider whose conflict reaches `recuse_at`, `(conflict, lean)` in milli-units, read by `person_q.conflict` (the host's own owner)
        for the two parties; `rigged` of the arranger where the card shows a tilt; `overruled` of a played adjudicator whose ruling departed from his track;
      * `heard` -- held by each person present who neither speaks nor decides, of the man who bore the matter (B21: he learns, he does not rule);
      * `yielded` / `hinted` -- the questioned man, held by the questioner under the `yield` disposal at the Event's band, at `confidence_default` times
        that write's `weight` (`arrangements.yaml: disposal`, `rosters.yaml: disposal_writes`; the `record:confession` stage is B24.14's);
      * `leans` (B24.29) -- of a seat who decides, `±1`, held by each person present who does not decide, as HE reads the sign the sitting wrote of the seat's public
        commits (`world_q.ending_bench`): his own keyed draw (`sigma.bench_reading`), so it is sometimes wrong, and never the seat's true lean to a man who cannot read it.
      * `accepted` (B28.13) -- of the terms of a `consent` sitting the other side accepted, the accepter as value, held by the whole room: the operand each party's own `commit`
        forms on (`world_q.propositions_heard`). The terms are the matter of the act that opened the sitting (`causing_act`, `sigma.topic_of`), which the ending does not carry.

    A man holds no claim of himself. A claim two beats would both make (one rattle of one man by one speaker) is held once. Deposited in the room's own order."""
    sitting, card = world_q.ending_sitting(e), world_q.ending_card(e)
    if sitting is None or card is None:
        return []
    beats = world_q.ending_beats(e)
    present = [who for who, _ in sitting.cond if who in w.persons]
    for_side, against_side = (side for side, _ in sitting.live)
    first: dict = {}
    for b in beats:
        first.setdefault(b.side, b.mover)
    bearer, questioned = first.get(for_side), first.get(against_side)
    facts, broke = [], set()          # (kind, subject, value, holders or None for the whole room, confidence or None for the default)
    for b in beats:
        effect = PROCEEDING_MOVES[b.move]["effect"]
        if b.rattled is not None:
            facts.append(("rattled", b.mover, b.rattled, None, None))
        if b.item is not None:
            facts.append(("shown", b.mover, b.item, None, None))
        if effect == EFFECT_YIELD:
            facts.append(("conceded", b.mover, b.issue, None, None))
        if b.evaded and effect in (EFFECT_NONE, EFFECT_STRIKE):
            facts.append(("contumacy", b.mover, b.issue, None, None))
        if b.caught:
            facts.append(("hypocrite", b.mover, b.issue, tuple(b.caught), None))
        if b.broke and b.mover not in broke:
            broke.add(b.mover)
            facts.append(("temper", b.mover, b.issue, None, None))
    for d in card.decided_by:
        if d in w.persons:
            partial, lean = conflict(w.persons[d], {}, for_party=bearer, against_party=questioned, edges=w.persons[d].tenures)
            if partial >= w.fixtures.get("recuse_at"):
                facts.append(("partial", d, (_milli(partial), _milli(lean)), None, None))
    if card.arranged_by is not None and card.tilt > 0:
        facts.append(("rigged", card.arranged_by, (card.tilted_against, _milli(card.tilt)), None, None))
    for d, departure in card.ruled:
        if departure > 0:
            facts.append(("overruled", d, _milli(departure), None, None))
    spoke = {x for b in beats for x in (b.mover, b.voice)}
    if bearer is not None and beats:
        for who in present:
            if who not in spoke and who not in card.decided_by:
                facts.append(("heard", bearer, beats[-1].issue, (who,), None))
        row = ARRANGEMENTS[world_q.ending_arrangement(e)]
        for write in DISPOSAL[kind_at(row, e.degree) or row["disposes"]].get(e.degree, ()):     # B27.02: the band's kind; a band-mapped row silent at this band (`Failure`) reads its one kind, as a scalar row does
            kind, weight = write.partition(":")[2], DISPOSAL_WRITES[write].get("weight")
            if kind in SITTING_CLAIMS and weight is not None and questioned is not None:
                facts.append((kind, questioned, beats[-1].issue, (bearer,), int(round(conf * weight))))
        # B28.13 (`IS-B2-SC-05` step 6): AN AGREEMENT STRUCK -- a `consent` row's sitting whose other side accepted (its last beat that side's `concede`, the rite's `concede:
        # accepts`, B24.30): the terms (the matter of the act that opened it, `topic_of`) as subject, the accepter as value, held by the whole room. Nothing for a withdrawal.
        last = beats[-1]
        if row["close"] == "consent" and sitting.ended == "yielded" and last.side == against_side and PROCEEDING_MOVES[last.move]["effect"] == EFFECT_YIELD:
            act = causing_act(w, e)
            paper = next((w.records[c.subject].subject_matter for c in e.changes if c.subject in w.records), None)
            terms = (paper.get("terms") if isinstance(paper, dict) else None) or (topic_of(act, None) if act is not None else None)          # ED-FA-0144: what the paper rests on, which for homage is no house
            if terms is not None:
                facts.append(("accepted", terms, last.mover, None, None))
    bench = world_q.ending_bench(e)
    out, held = [], set()
    for who in present:
        p = w.persons[who]
        for kind, subject, value, holders, confidence in facts:
            if subject == who or (holders is not None and who not in holders) or (kind, subject, value, who) in held:
                continue
            held.add((kind, subject, value, who))
            out.append((p, Claim(H(w.world_seed, w.tick, who, f"sitting:{e.id}:{len(held)}"), who, subject, SITTING_PREDICATES[kind], value, w.tick,
                                 SITTING_SOURCE, conf if confidence is None else confidence, "own", e.day, doer=None)))
        # B24.29: what each seat's public lean looks like to a man who does not decide: HIS OWN keyed reading of the sign the sitting wrote (`sigma.bench_reading`), into his own ledger
        for seat, sign in (bench if who not in card.decided_by else ()):
            read = bench_reading(w, who, e.id, seat, sign)
            held.add(("leans", seat, read, who))
            out.append((p, Claim(H(w.world_seed, w.tick, who, f"sitting:{e.id}:{len(held)}"), who, seat, SITTING_PREDICATES["leans"], read, w.tick,
                                 SITTING_SOURCE, conf, "own", e.day, doer=None)))
    return out


def _newly_held_by(w, events, since) -> dict:
    """`{Event id: {Record id: (its holder, the Record)}}` for each Record with content an Event of `events` put into a hold opened in season `since`, `{}` for an Event that did not: the deposit
    rule's trigger, read in `witness`. `since` `None` (a letter's, M.D2): whenever the hold was opened, and with no holder where nobody has it any more."""
    out: dict = {e.id: {} for e in events}
    for e in events:
        for c in e.changes:
            for named in (_public_edge_ends(w, c.subject) if c.subject else ()):
                rec = w.records.get(named)
                if rec is None or rec.subject_matter is None:
                    continue
                h = hold_force(w, rec.id)
                if since is None or (h is not None and h.since == since):
                    out[e.id][rec.id] = (None if h is None else h.subject, rec)
    return out


def _holders_by(w, events, since) -> dict:
    """`{Event id: (_newly_held_by's answer, hold_holder_news')}`: who holds what each Event moved, asked while the answer is still that Event's."""
    held, news = _newly_held_by(w, events, since), deposit_holder_on(w)
    return {e.id: (held[e.id], hold_holder_news(w, e, late=since is None) if news else ()) for e in events}


def keep_holders(self, events: list) -> None:
    """v17 M.C: who came to hold what, a Record or a seat, on the day just folded, kept for the stretch's one WITNESS: by then it may have passed on again."""
    self._holders.update(_holders_by(self.w, events, self.w.tick))


def _of_house(w, house: str) -> frozenset:
    """Whoever is of `house`, and its dead: who was of it when they died (`World.estates`)."""
    return frozenset(world_q.members(w, house)) | {d for d, e in w.estates.items() if any(t[0] == "commit" and t[1] == house and t[3] in (None, e["tick"]) for t in e.get("ties", ()))}


def what_papers_rest_on(w) -> set:
    """WHAT NOBODY FORGETS WHILE A PAPER RESTS ON IT (`held_longer`'s `cited`): claim ids, `(subject, predicate)` and `(subject, predicate, str(value))`. A case or a petition keeps the wrong it speaks of while it waits on an answer, and
    once decided its judgment is what is left of it; an account says what it says and keeps nobody's memory of it (ED-FA-0144: kept for good, they filled a memory by the seventh season and pushed out who heads each house)."""
    cited = set()
    terms_stem = RECORD_CONTENT.get("predicate")
    open_files = {world_q.case_file_of(w, item) for item in w.docket if item.get("matter") is not None}      # a decided matter leaves its slot behind, emptied
    answered = world_q.pleas_answered(w)
    for r in w.records.values():
        content = r.subject_matter if isinstance(r.subject_matter, dict) else {}
        waiting = (r.kind == world_q.PETITION_RECORD_KIND and r.id not in answered and not world_q.plea_closed(w, r.id) and w.class_of(world_q._petition_terms(content)) is not None
                and any(a in w.persons for a in addressees_of(content)) and not world_q._ruled(w, r.id))
        if r.kind == CHALLENGE_KIND:
            grounds = content.get(GROUNDS_KEY, ())
            if isinstance(grounds, (list, tuple)):
                cited.update(x for x in grounds if isinstance(x, str))
        elif waiting or r.id in open_files:
            said = [content.get("charge"), *(st[4] for st in r.stages if world_q.is_filed(st)), content.get(ACCOUNT_SAID_KEY), *(content.get(ACCOUNT_FURTHER_KEY) or ())]
            for c in said:       # a paper's key may hold anything a forger wrote into it; only a claim's three cells protect one
                c = c._asdict() if isinstance(c, Said) else c
                if isinstance(c, dict) and {"subject", "predicate", "value"} <= set(c):
                    cited.add((c["subject"], c["predicate"], str(c["value"])))
        if r.kind == "dispensation" and content.get(FORM_KEY) in INSTRUMENTS:     # v19 DELIVERED: a paper read by post binds only while its reader has its text (`person_q.paper_read`)
            cited.add((r.id, f"{terms_stem}:{r.kind}", str(content_value(content))))
            cited.add((r.id, TERMS_DECLINED, "True"))     # v19 DECLINE: and the no to it stays with whoever holds that, or the paper would reopen
        if waiting:     # v19 PLEA: a waiting petition is not forgotten, of hunger or of a person; answered, or its town fed, it may be
            cited.add((r.id, f"{terms_stem}:{r.kind}", str(content_value(content))))
    cited.update((did, SCHEDULED_KIND) for did, d in w.dates.items()      # v19 PARLIAMENT: word of a sitting still to come is kept, months as it may wait
                 if world_q.for_parliament(w, d) and "votes" not in d and d["due_at"] >= w.tick)
    return cited


def forget(w, token, p, cap: int, cited) -> None:
    """`p`'s ledger cut to `cap`, and the opinion that rested on what left it KEPT (`ED-IN-0320`: a person's opinion of nobody moves on the day
    a deed is forgotten). Which leaves first is `held_longer`'s rank, then S20/S34's key; `regard` of each person and faction the leaving claims
    bear on, and the wrong held against them, are read before and after, and the difference is folded into `Person.remembered`."""
    fx, decay = w.fixtures, w.fixtures.claim_decay()
    house = world_q.faction_holding(w, p.id)
    rank = held_longer(p, frozenset(cited) | world_q.harms_kept(w, p) | trouble_q.cards_kept(w, p) | oaths_kept(p) | judgments_kept(p) | quarrels_kept(p) | world_q.quarrel_words(w, p).keys(), w.tick, world_q.wars_heard_over(w, p), _of_house(w, house) if house is not None else frozenset())
    going = ledgers.evict_over_cap(list(p.ledger), cap, w.tick, decay, rank)
    referents = [r for r in opinions_resting_on(p, going) if r in w.persons or r in FACTION_BY_PROP]
    rest = tuple(fx.get(k) for k in ("scar_weight_shift", "sworn_bond", "scar_hold", "scar_primary_mass",
                                     "confidence_default", "kin_bond"))

    def read(r):
        parts = regard_parts(p, r, fx)      # what a descent costs is left out: a sighting `held_longer` keeps, a house, a war, and what others of that people did, which is forgotten with the deed
        return (parts.stored + parts.judged + parts.told + parts.sentenced + parts.dues + parts.harmed + parts.cause,
                _deed_grievance(p, r, *rest, *grievance_fade(fx, w.tick)))
    before = {r: read(r) for r in referents}
    # ⚠ `while`, NOT `if`: one deposit can mint SEVERAL claims -- `claim_subjects` returns one
    # per `StateChange` under the `per_change` rule -- and a single `if` pops exactly one, so the
    # ledger would settle above `cap`, which is not the bound `H-09` declares.
    # The first write sorts and drops the lowest; the list is then in eviction order, so each later one takes the front.
    def _evict():
        ledgers.evict_over_cap(p.ledger, len(p.ledger) - 1, w.tick, decay, rank)
    w.write("claim_ledger", token, _evict,
            record_kind="Person", fieldname="claim_ledger", driver="Event")
    while len(p.ledger) > cap:
        # S20/S34 rank `confidence_live x recency`. MEMORY (v19; D11 step 3) ranks `held_longer` ahead of it, which `04` F-table
        # row 39 (no salience in the comparator) does not yet say: named in the pull request for Jordan.
        # ⚠ THROUGH THE GATE: #353 `:1061-1064` -- *"either the gate applies the write, or direct
        # assignment is made impossible"*. The gate requires an emission only at MATTER, so an
        # INTERIOR eviction passes without one -- which is also a finding worth naming: **a claim
        # leaving a ledger is a real state change that Part D gives no kind, so nobody can
        # witness a forgetting.** That is `(Person, claim_ledger)`'s version of `H-86`.
        # The comparator's owner is `state/ledgers.py` (04 §A.2:149); this closure is the
        # gated write that applies it. ⚠ ONE CLAIM PER WRITE: `World.write` mints one gate
        # receipt, one `TRACE.write` row and one `self.writes` entry per call, and
        # `harness/report.py`'s "N writes through the gate" plus `_trace_counts` (compared by
        # `harness/delta.py` between two runs) count those, so draining every excess claim in
        # one write would change those counts whenever one deposit evicts more than one.
        # State-wise the two are identical. The second positional argument to `w.write` is the
        # driver's own `Token` for this step (`token`, this function's own parameter).
        w.write("claim_ledger", token, lambda: p.ledger.pop(0),
                record_kind="Person", fieldname="claim_ledger", driver="Event")
    lost = {}
    for r in referents:
        after = read(r)
        value, grudge = before[r][0] - after[0], before[r][1] - after[1]     # both signed: a sighting that leaves can name a hand
        if abs(value) > NOTHING_LEFT or abs(grudge) > NOTHING_LEFT:
            lost[r] = (value, grudge)
    if lost:
        w.write("remembered", token, lambda: keep_opinions(p, lost, w.tick),
                record_kind="Person", fieldname="remembered", driver="Event")


# -- WITNESS -- barrier 4 -- THE JOIN (S28) -----------------------------
def _doubted(w: "World", act, pid: str) -> bool:
    """FIELDWORK (ED-FI-0061): did `pid`, whose question `act` answers, notice something amiss in it? They believe that one account the less."""
    asked = w.acts.get(act.prompt) if act.prompt is not None else None
    return asked is not None and asked.actor == pid and isinstance(asked.payload, dict) and bool(asked.payload.get(HINT_KEY))


def settled_in(w: "World", token: Token, season_over: bool = True) -> None:
    """FIELDWORK: WHO LIVES SOMEWHERE COMES TO BE KNOWN THERE, as a stretch ends: of two people of name who live in one town, whichever does not know the other does now, at once where either keeps a post over the
    place, else as the season ends (`season_over`) and both have been there since an earlier one. By name and face, which is no liking (`census.acquaintance`). [ASSUMPTION; Jordan to correct: a season]"""
    towns: dict = {}
    for pid in sorted(w.persons):
        p, town = w.persons[pid], None if w.persons[pid].is_cohort else world_q.home_town(w, pid)
        if town is None or world_q.settlement_at(w, world_q.place_of(w, pid)) != town:
            continue                # the crowd, one of no town, or one away from home
        over = {town, *ancestry(w, town)}         # a lord's or a clerk's post is of the land the town is on
        posted = any(t.kind == "hold" and t.live and (off := w.offices.get(t.object)) is not None and off.rung is not None and off.rung in over for t in p.tenures)
        stayed = any(t.kind in (world_q.RESIDE_KIND, "contain") and t.since < w.tick and t.until in (None, w.tick) and world_q.settlement_at(w, t.object) == town for t in p.tenures)     # a walk across the town is no leaving it
        towns.setdefault(town, []).append((pid, posted, stayed))
    for here in towns.values():
        for pid, posted, stayed in here:
            known = set(known_persons(w.persons[pid].ledger, pid))
            for x, x_posted, x_stayed in here:
                if x != pid and x not in known and (posted or stayed) and (x_posted or x_stayed) and (season_over or posted or x_posted):
                    w.write("claim_ledger", token, lambda c=acquaintance(w, pid, x), p=w.persons[pid]: p.ledger.append(c),
                            record_kind="Person", fieldname="claim_ledger", driver="Event")          # no Event: nothing happened but time


def witness(self, token: Token, events: list[Event]) -> int:
    w = self.w
    w.step = Step.WITNESS
    TRACE.step("WITNESS", "enter"); TRACE.barrier(4, "WITNESS")
    w.discard_caches()

    # S28 stage 1: FAN-OUT IS GLOBAL AND ONE PASS, computed from THE PRESENCE INDEX and the
    # five channels. No signals, no subscription table. DO NOT SHARD IT -- the design's
    # predecessor loop was retired precisely because its WITNESS was not global, which made
    # its parallelism claim UNSOUND rather than merely unproven.
    # S61's total fan -- *"WITNESS AS SPECIFIED FANS EVERY EVENT TO EVERY PERSON. Nothing said in
    # private is private. A wrapper does not fix this and must not be presented as fixing it."* --
    # is the CONTROL ARM (`fan_out_mode: total`), not the behaviour: `rosters.yaml:
    # witness_channel_predicates` gives the five channels their predicates and `fan_out_mode` ships
    # at `all_five`, the ruled default since 2026-09-07 (R7). Do not shard the fan.
    # Seeds the cache `_ch_co_located` reads; the predicate would otherwise rebuild it per
    # (event, person).
    cache.presence_index(w)
    # B98.06: a finder's `why` looks the antecedent claim up in the deposit index INSIDE the parallel map (`_found_claims`, the one in-map reader), so it is built here,
    # before it (`cache.deposit_index` returns a prebuilt index in the map) -- only where a finder will run (`self.findings`, the found deposit's own gate below); the fan's
    # pre-map reads build it lazily. At `connection_chance` 0.0 (`epistemic.connects`) nothing asks it and nothing is built.
    if self.findings and connects(w):
        cache.deposit_index(w)
    # B11.66 (`18_DETERMINISM_notice_is_a_draw`, D-74 B): THE NOTICE DRAW'S BARRIER MAPS, built here beside the presence index and ONLY AT `notice_arm: on` (at `off` nothing below
    # reads them and the barrier is the one before the item). `notice` (epistemic.py) reads the two maps and computes no pool of its own; WITNESS does not compute them either.
    notice_arm = notice_on(w)
    if notice_arm:
        cache.notice_pools(w)
        cache.notice_edges(w)
    everyone = list(w.persons)
    # `W6` / `H-33`: the mode says which channels are live. `total` is the specified behaviour
    # and the sweep's control.
    mode = w.fixtures.get("fan_out_mode")
    # Plan position `15d`: the third term is THE CHANNEL that admitted `pid` -- the strongest, by
    # `WITNESS_CHANNELS`' declared precedence -- and no longer the mode, which is `mode` above.
    # IN-55: an Event that changes only held claims, with no act, fans to nobody
    # (epistemic.changes_only_held_claims); the ledgers are read here once, before any deposit.
    held = held_claim_ids(w) if mode != "total" else frozenset()
    # v9 FI-01, THE SKIP ARM (RS-21 item 1, H-111 [medium; Jordan to correct]), NARROWED BY B11.61 (CP-T06-04): an Event whose KIND is in
    # `rosters.yaml: undeposited_kinds` (`finding.none`, `inquiry.refused`) makes NO EVENT-KIND CLAIM -- and every other deposit goes as for any
    # Event: its actor's own observation reads (at `observation_deposit_mode: actor`, the refusing `present_at` read among them) and the `seen` claim
    # of each witness present. So a refused or failed inquiry teaches its actor what it read, and a bystander holds that he tried. Keyed on the
    # KIND, not on a band or an empty `changes[]`: those would also swallow `matter.undetermined`, `news.untold` and `tell.refused`, which keep
    # depositing their event-kind claim.
    # B09.04 (`H-111`): THE ARM. `finding_none_deposit` is `none` (the CONTROL: the whole Event fans to nobody, as before B11.61) or `actor` (shipped
    # by B11.12; the arm's name is the one B09.04 gave it, and under B11.61 it reads: deposit as any Event, less the event-kind claim). `total`
    # (S61, the sweep's control) keeps the whole skip: its ledgers are identical by construction, and one doer's reads would differ them.
    # Read once per barrier, and refused outside `rosters.yaml: finding_none_deposit_arms`, as `obs_mode` below is.
    none_arm = w.fixtures.get("finding_none_deposit")
    require_member(
        none_arm,
        FINDING_NONE_DEPOSIT_ARMS,
        f"finding.none deposit arm {none_arm!r} is not in the roster",
        "H-111",
        law="`observers_for`'s precedent: an unrecognised arm silently falling back to the skip would make every measurement "
            "of the actor arm read the control")
    n_handed = len(events)
    # The whole-Event skip stays the control: it drops the Event from the fan and from every pass below that reads `events`; the trace still
    # counts every Event handed in.
    if none_arm == "none" or mode == "total":
        events = [e for e in events if e.kind not in UNDEPOSITED_KINDS]
    fan: list[tuple[str, Event, str]] = [
        (pid, e, ch) for e in events
        if not changes_only_held_claims(w, e, held, mode) and (mode == "total" or e.kind not in APPROACH_KINDS)
        for pid, ch in observers_for(w, e, mode, everyone)]
    # ED-IN-0635: A COMMITMENT LET GO is two Events over one write (`tenure.closed`, `commitment.ended`); whoever both reach hears of it once, as the second, and draws once to notice it. Where the first
    # also ends something else (a post left with a house) it is its own news. Not under `total`, which fans every Event to everyone.
    if mode != "total":
        let_go = {e.causes[0]: (e.id, {c.subject for c in e.changes}) for e in events if e.kind == RELEASE_KIND and e.causes}
        once = {e.id: let_go[e.causes[0]][0] for e in events if e.kind == TENURE_CLOSED and e.causes and e.causes[0] in let_go and {c.subject for c in e.changes} <= let_go[e.causes[0]][1]}
        reached = {(pid, e.id) for pid, e, _ch in fan}
        fan = [(pid, e, ch) for pid, e, ch in fan if e.id not in once or (pid, once[e.id]) not in reached]
    # B11.66: AT `notice_arm: on` EACH ADMITTED BYSTANDER OF A DEED DRAWS ONCE (`notice.notice`, one call per pair, before the parallel map: the maps it reads are barrier caches).
    # `noticed` is `{(pid, event id): band}` for the pairs that drew; a Failure leaves the fan -- he was there and did not see; a later telling can still reach him -- and a Partial
    # deposits the deed with the hand withheld (below); `notice_trail` is the reason trail, written on each of his deposits' `observed`. A telling is no deed SEEN: its hearer
    # holds what he was told, and that deposit stays the told channel's (the source's "a telling ... is unchanged"). At `off`, `noticed` is empty and the fan is untouched.
    noticed: dict = {}
    notice_trail: dict = {}
    missed_deed: set = set()      # (person, Event id) told of a realm deed they did not notice
    wind: set = set()             # `(lord, Event id)`: what they may get wind of from afar
    if notice_arm and mode != "total" and SEAT_CHANNEL in live_channels(mode):
        # ED-FA-0158: WHOEVER KEEPS A TOWN MAY GET WIND OF WHAT IS DONE IN SECRET THERE, though they were not in the room: the one draw everyone makes, as hard as for anyone who was not there. What they notice they hold as an inference.
        there = {(pid, e.id): ch for pid, e, ch in fan}
        for e in events:
            act = self.act_of.get(e.id) if e.kind in COVERT_KINDS else None
            lord = world_q.lord_over(w, world_q.event_place(w, e)) if act is not None else None
            if lord is not None and lord != act.actor and there.get((lord, e.id), "reach") == "reach":      # the talk of the town, which names no hand, is no better than their own people's word
                wind.add((lord, e.id))
                fan.append((lord, e, SEAT_CHANNEL))
        fan = [x for x in fan if x[2] != "reach" or (x[0], x[1].id) not in wind]
    if notice_arm:
        drawn = []
        for pid, e, ch in fan:
            band = None if e.kind in TOLD_KINDS and e.kind != ARGUED_KIND else notice(w, pid, e, ch, notice_trail, absent=(pid, e.id) in wind)     # B25.06: a believed word is a telling, no deed SEEN; a won argument is a deed, drawn as a lost one is
            if band is not None:
                noticed[(pid, e.id)] = band
            if band != NOTICE_FAILURE:
                drawn.append((pid, e, ch))
            elif announced(w, e) or town_news(w, e, pid):            # NEWS (v19), SITES: who missed the deed still hears it in their town, as news and not as something seen
                del noticed[(pid, e.id)]
                notice_trail.pop((pid, e.id), None)
                missed_deed.add((pid, e.id))
                drawn.append((pid, e, BY_NEWS))
        fan = drawn
    # (this count is the FAN alone: IN-22's purview extension below appends after it)
    TRACE.decision(f"fan-out over {n_handed} events -> {len(fan)} deposits", "S28/S61",
                   chose=f"mode={mode} over {len(everyone)} persons "
                         f"({'#353 S61 as specified, and H-33 control' if mode == 'total' else 'H-33 arm; `all_five` is the ruled default since 2026-09-07, R7'})",
                   alternatives=[
                       "shard per rung (retired: made the parallelism claim unsound)",
                       "total (S61's specified behaviour, and H-33's control arm)",
                       f"the five channels {list(WITNESS_CHANNELS)}, each with the predicate "
                       "`rosters.yaml: witness_channel_predicates` injects"])

    # S28 stage 2: DEPOSIT IS PER-PERSON, into that person's OWN ledger and no other.
    cap = w.fixtures.get("ledger_cap")
    conf = w.fixtures.get("confidence_default")
    claim_rule = w.fixtures.get("claim_subject_rule")
    # v9 IN-15 / `H-199`: REFRACTION'S GAIN, read once per barrier for the reason `obs_mode` below
    # is. `0` is the control (0.5 ships, H-199): no deposit is refracted and the barrier is the
    # pre-IN-15 one exactly (no `actor_of` call, no ledger scan).
    gain = w.fixtures.get("refraction_gain")
    cfx = w.fixtures
    # v11 CR-79 / `H-275`: THE CREDIT GAIN, read and range-checked once per barrier beside `gain`, for
    # the same reason; `_credit` (its docstring) owns what it does. `0` is the control: no told deposit
    # is credited and `commensurate` is never read. Independent of `gain`: it applies where nothing
    # refracts, so reverting either gain leaves the other's term in place.
    regime = float(w.fixtures.get("regime_gain"))
    if not 0 <= regime <= 1:         # `not ... <=`, so a NaN is refused too
        raise ValueError(f"regime_gain {regime} is outside [0, 1] (H-275): above 1 a factor at c = -1 "
                         "would turn a told deposit's confidence negative")
    # v9 IN-18 `G6` / `H-197`: THE CONFIDENCE CHANCE, read and range-checked once per barrier,
    # beside `gain`, for the same reason; `_circle_of` (its docstring) owns what it does.
    privacy = float(w.fixtures.get("telling_privacy"))
    if not 0 <= privacy <= 1:        # `not ... <=`, so a NaN is refused too
        raise ValueError(f"telling_privacy {privacy} is not a chance in [0, 1] (H-197)")
    # `W-B` / `H-122`. WHO RECEIVES A CLAIM MINTED FROM WHAT THE FOLD READ. `none` is the
    # CONTROL -- the behaviour before `W-B`, so every measurement of this item has a baseline
    # (§0.1 point 4). Read here rather than inside the loop so the fixture is consulted once
    # per barrier and `Fixtures.reads` counts a barrier, not a deposit.
    obs_mode = w.fixtures.get("observation_deposit_mode")
    require_member(
        obs_mode,
        OBSERVATION_DEPOSIT_MODES,
        f"observation-deposit mode {obs_mode!r} is not in the roster",
        "H-122",
        law="`observers_for`'s precedent, and for its reason: *'an unrecognised mode "
            "silently falling back would make every measurement of this sweep read the "
            "control'*. Here the control is `none`, i.e. depositing nothing, so a silent "
            "fallback would report `W-B` as having changed nothing")
    deposits = 0
    # ⚠ PASS-SCOPED, KEYED BY PERSON -- NOT PER (PERSON, EVENT). `LedgerReader`
    # matches on `(subject, predicate)` and resolves on `(when, confidence)` with a STRICT `>`,
    # so two claims deposited in the SAME barrier with the same `confidence_default` tie on
    # both keys and the FIRST APPENDED wins -- the append-order dependence
    # `LedgerReader`'s own docstring says it exists to prevent (*"answering with the first
    # found would make the verdict depend on append order"*). A `seen_obs` created inside the
    # fan loop cannot see a collision across two Events, and `_eff_transfer` mutates
    # `Rung.stores` during RESOLVE, so two transfers on one rung in one season read 8 then 7
    # (`test_wb_two_reads_of_one_cell_in_one_barrier_deposit_exactly_one_claim` builds it).
    # ⚠ WHICH READ SURVIVES IS STATED HERE, NOT LEFT TO A COMPARATOR IN ANOTHER CLASS.
    # Within one DAY every read is equally recent (v17 M.C: a read of a later day is a later claim, and is
    # kept beside the earlier where the value changed), so `LedgerReader` cannot rank them and something must: the first read the fan reaches -- i.e. the earliest Event in
    # RESOLVE order -- is kept, which is the answer `LedgerReader`'s strict `>` gives.
    seen_obs_by_pid: dict = {}
    last_read: dict = {}             # v17 M.C: `(witness, subject, predicate)` -> the value this call last deposited for him
    # `(pid, entity, predicate)` this call has deposited at ZERO -- an ENDING (`_ended_entities`) or a read of 0. The ending deposit is skipped only when the
    # held value is already 0, so a read of the same cell at 1 earlier in the call never suppresses the ending that follows it.
    zero_held: set = set()
    # WHAT A TELLING CONTAINED is `Act.payload["said"]`, fixed at CHOOSE (`_told_content`): the
    # teller's ledger is not read at this barrier, so no order-dependence on whether the teller
    # sorted before the first hearer arises (plan position `15d`).
    # `R8.1` -- WHAT EACH WITNESS SAW, RESOLVED HERE AND NOT IN THE LOOP BELOW, BECAUSE THE LOOP IS
    # A PARALLEL MAP. `seen_of` asks every live channel which of them admits the witness, and
    # `co_located` reads the barrier's presence index -- which `cache_at_barrier` refuses inside
    # `_in_parallel_map` even when it is already built. `None` means deposit nothing, and it has
    # ONE cause: the Event has no subject to be about. A struct whose every term is `None` IS
    # deposited -- *something happened here and I know nothing about it* is `R8.5`'s document
    # holder exactly.
    seen_by: dict = {}
    # v12 B26.15: WHERE THE CREDITED CHANNEL WOULD SUPPLY THE HAND AND NO ADMITTING CHANNEL SHOWS IT (`epistemic.shown_terms`, the union `seen_of` reads: a Partial watch,
    # `_terms_surveil`, with no other channel naming who), the pair is deposited as a Partial notice is -- the deed and not the hand. R04.c7: decided on the UNION, not
    # the credited channel alone, so a second channel that shows the hand (a knot partner's) is never lost to the credited one's mask. Read here, before the parallel
    # map, for `seen_by`'s reason (the masks read barrier caches). The union is computed ONCE per fan entry and serves both reads (`seen_of` is `seen_showing` over it);
    # no `total` guard is needed: there `shown_terms` returns every `observation_terms` member, and `HAND_TERM` is one (refused at import otherwise).
    hand_masked: set = set()
    for pid, e, _ch in fan:
        shown = shown_terms(w, e, pid, mode)
        if HAND_TERM in TERMS_SUPPLIED_BY[_ch] and HAND_TERM not in shown:
            hand_masked.add((pid, e.id))
        subj = None if (pid, e.id) in missed_deed else seen_subject(w, e, pid, mode)
        seen_by[(pid, e.id)] = (None if subj is None
                                else (subj, seen_showing(w, e, self.act_of.get(e.id), pid,
                                                         shown - (frozenset((HAND_TERM,)) if noticed.get((pid, e.id)) == NOTICE_PARTIAL else frozenset()))))
    # THE DEPOSIT RULE'S TRIGGER (plan position `15`, r2 `02` §A.9): *a held document is a held
    # belief.* A person who COMES TO HOLD a Record this season -- the Record is named in an Event's
    # `changes[]` and its live `hold` opened at this tick -- learns what it says. Resolved per EVENT
    # and before the parallel map, for `seen_by`'s reason: the holder depends on the Event and the
    # world, never on which witness is being served, and `hold_force` reads `w.tenures`.
    # ⚠ `hold_force` IS THE ONE OWNER OF *who holds this*, AND IT RAISES ON TWO. `holonic §15`'s
    # `hold` is 1 PER OBJECT and nothing yet enforces it for Records (r2 `05`'s ⊕R14, position
    # `16`'s release-before-mint); a document with two holders would make *whose belief is this*
    # undecidable, and refusing loudly here is better than depositing into both.
    # ⚠ A `None` CONTENT IS NOT DEPOSITED -- the observation block's precedent below (*a deposit the
    # instrument cannot stand behind is not deposited*) and its cost argument: a claim that says
    # nothing still takes a `ledger_cap` slot the eviction takes from somebody else. Every `text`
    # Record carries `None`, so this rule deposits nothing for them.
    # ⚠ AND THE RECORD MAY BE NAMED THROUGH ITS `hold` (plan position `16`). `give`'s receipts name
    # the two custody EDGES, not the Record -- `_eff_confer`'s rule on what a receipt may assert --
    # so each change passes through `_public_edge_ends` first, the one owner of *a `hold` receipt
    # is about its holder and what it holds* that `claim_subjects` and `seen_subject` already read.
    # That is r2 `02` §A.9's own trigger, *a `hold`-on-Record appearing in `changes[]`*. A Record
    # named directly (`record.created`) passes through unchanged, and a `release` of a Record's
    # `hold` finds no live holder and deposits nothing -- so only a handover newly reaches here.
    content_stem = RECORD_CONTENT.get("predicate")
    # ⚠⚠ `hold_force(w, rec.id)` ANSWERS WHO HOLDS IT NOW, not whom THIS Event's own change installed, so it is asked at the end of the Event's own day
    # (`keep_holders`, v17 M.C): a Record given on day 2 and given on again on day 9 taught both men what it says. Two gives of one Record on ONE day still both name the last holder.
    kept, self._holders = self._holders, {}
    holders = {**kept, **_holders_by(w, [e for e in events if e.id not in kept], w.tick)}
    newly_held = {eid: held for eid, (held, _news) in holders.items()}
    # B21.18: THE VERB THAT MADE each newly held document of a kind `read_to_addressee` or `proclaimed` names (`world_q.
    # minting_verb`, a log scan), read once per Record here, before the parallel map, and handed to `addressee_reads`.
    made_by = {rid: world_q.minting_verb(w, rid) for held_by in newly_held.values() for rid, (_h, rec) in held_by.items()
               if rec.kind in READ_TO_ADDRESSEE or rec.kind in PROCLAIMED}
    # v19 AGREEMENTS: THE MAKING OF A PAPER OF TERMS, `(Event id, Record id)` -- where it passed into another's hand that same day (a covenant drawn up with the other side in the
    # room), its maker, the Event's actor, reads it below first hand as if he held it, so he knows what he wrote and can notice it broken. No later hand-over, no bystander.
    # THE SAME FOR A FORGER (a row whose `how` is `drafting`): the copy is slipped on the day it is made, and without this he never learns which lie he has told.
    drafting = {eid for eid in newly_held if getattr(VERB_TABLE.get(getattr(self.act_of.get(eid), "verb", None)), "how", None) == "drafting"}
    drafted = {(eid, rid) for eid, held_by in newly_held.items() for rid, (_h, rec) in held_by.items()
               if (made_by.get(rid) in TERMS_DRAFTED or eid in drafting) and w.first_event_naming(rid).id == eid}
    # v9 IN-22 (#457 `CARRY-SHORTFALL`, `H-160` limit 2): AN ACTORLESS EVENT'S READS REACH THE SEATS
    # WHOSE PURVIEW CONTAINS WHAT WAS READ. MATTER's larder pass is the one actorless writer of
    # `observed` (`loop/matter.py`, `19d`): a drained larder's `(rung, "shortfall:<kind>", units)`.
    # `reach`'s purview limb admits a claim about the town, so a lord whose seat covers the town
    # but who neither holds it nor stands in it learns it through this route.
    # ⚠ THE READS, NOT THE EVENT. A governor here gets the OBSERVATION deposit only: no event-kind
    # claim, no `seen` claim, no document content -- he did not witness the write, he learns what
    # MATTER recorded about a place under his seat. So no `stores.changed` of any larder anywhere
    # becomes a seat-holder's news; only a read that MATTER actually recorded does.
    # ⚠ PLACE-BOUND, NOT THE BROADCAST r2 `01`/`02` §A.7 RETIRED. The recipients are
    # `world_q.governors_of` -- `state/gate.py::purview_reaches`, the one owner of *is this rung
    # within this seat*, the relation `reach`'s limb 4 is -- per observation subject, so a seat whose
    # rung does not contain the read rung (a sibling territory, a rungless cluster seat) receives
    # nothing. `reach` itself is still not called from here (`01` §A.4.4).
    # ⚠ IT RIDES THE SEAT CHANNEL, AND THAT IS ITS SOURCE AND ITS SWITCH. `SEAT_CHANNEL`'s claim
    # source is the roster's (`inferred`, `ARCH §C.6`: known from the business of the office, not
    # seen), and the route is live exactly when that channel is (`live_channels`): `all_five` (the
    # shipped mode) yes, `presence_only` no; under `total` everyone is already in the fan. Under
    # `observation_deposit_mode: none` nothing is deposited, as for every other witness.
    # ⚠ APPENDED AFTER THE FAN, so every deposit the fan makes lands in the same order as before and
    # a world with no actorless read deposits exactly what it did (a person the fan already admitted
    # to the Event is skipped: the fan's deposit is the stronger source).
    reported: dict = {}
    if obs_mode != "none" and SEAT_CHANNEL in live_channels(mode):
        admitted = {(pid, e.id) for pid, e, _ch in fan}
        worn: list = []      # a worn site's read goes to its holders alone, one a town a holder over the whole barrier
        for e in events:
            if not e.observed or actor_of(w, e) is not None or e.kind in (trouble_q.STRIFE_CONFIDED, *DUTY_KINDS):      # what is told in private is no report to the seats over where it befell
                continue
            for o in e.observed:
                if o.subject in w.sites:
                    worn.append((o.subject, o.value, e.id))
                    continue
                for pid in world_q.governors_of(w, o.subject) + world_q.cohorts_told_of(w, o):    # B11F1.10: a stocked settlement's report also reaches the sibling settlements' cohorts
                    if (pid, e.id) not in admitted:
                        reported.setdefault((pid, e.id), set()).add(o.subject)
        for pid, sid, _condition, eid in world_q.worn_news(w, worn):
            if (pid, eid) not in admitted:
                reported.setdefault((pid, eid), set()).add(sid)
        by_id = {e.id: e for e in events}
        fan = fan + [(pid, by_id[eid], SEAT_CHANNEL) for pid, eid in sorted(reported)]
        # B11F1.11 (v14 D-20 (4), c_famine BS-7): AN ACTORLESS COHORT DEATH IS KNOWN TO THE SEATS OVER WHERE IT HAPPENED (an individual's is not: it reaches those there, H-206). Not a read, so no `reported` entry (`only` None): the governor holds the Event's own claims, `person.died` and `exists:Person 0`.
        fan = fan + [(pid, e, SEAT_CHANNEL) for e in events if e.kind == PERSON_DIED and actor_of(w, e) is None and w.departed_cohort(anchor_of(w, e), e.emitted_at)
                     for pid in world_q.governors_of(w, world_q.event_place(w, e)) if (pid, e.id) not in admitted and (pid, e.id) not in reported]
        # A MENDING REACHES THE HOLDERS WHO LAST HEARD THE SITE HAD FALLEN, once it stands WHOLE AGAIN (at its ceiling: a partial restore leaves it worn, and they keep knowing it). `worn_news` says who, one site at a time; `only` None, the Event's own claims.
        fan = fan + [(pid, e, SEAT_CHANNEL) for e in events if e.kind == "site.restored"
                     for c in e.changes if c.subject in w.sites and w.sites[c.subject].condition >= world_q.ceiling(w, w.sites[c.subject])
                     for pid, sid, _condition, _eid in world_q.worn_news(w, ((c.subject, w.sites[c.subject].condition, e.id),))
                     if (pid, e.id) not in admitted and getattr(world_q._fabric_claims_of(w, w.persons[pid]).get(sid), "predicate", None) in FABRIC_NEWS["lowers"]]
    # v12 B25.05 (S2B §3, v14 D-21 (c), H-299 [ASSUMPTION; medium; Jordan to correct; revert: drop this block and `read_to_addressee`'s `petition` line]): A DOCUMENT
    # SENT TO ITS ADDRESSEE REACHES HIM. For a document newly minted of a kind `rosters.yaml: read_to_addressee` lists, by a verb it lists whose row asks no operand
    # present (`VerbRow.with_operands` empty: a petition is sent, a challenge is put to a man standing there), each addressee no channel admitted joins the
    # Event's fan through `DELIVERY_CHANNEL` (`document_key`: he knows it by a document's business, `told_by`), so the content deposit below gives him what it
    # says (`addressee_reads`). Appended after the fan and the purview append, so every earlier deposit lands as before; the Record stays in its maker's hand
    # (ED-IN-0292 (1)). Not under `total`, where everyone is in the fan already.
    # NOTICE/4: an addressee this block would add can be forestalled -- `letter_taker` gives the text to the holder of an enemy's land on the road instead. One a channel had already admitted reads it as before.
    forestalled: set = set()          # (whom it was for, Event id)
    taken: dict = {}      # NOTICE/4: (the person who took a letter on the road, Event id) -> its Record id, read by the content deposit
    if mode != "total":
        admitted = {(pid, e.id) for pid, e, _ch in fan}
        for e in events:
            for _h, rec in (newly_held.get(e.id) or {}).values():
                verb = made_by.get(rec.id)
                if not _sent_terms(rec, verb) and not _bench_warrant(rec, verb) and (rec.kind not in READ_TO_ADDRESSEE or verb not in READ_TO_ADDRESSEE[rec.kind] or VERB_TABLE[verb].with_operands()):
                    continue
                if w.first_event_naming(rec.id).id != e.id:      # ED-FA-0059: the MAKING is delivered; a later hand-over reaches him only if he is there
                    continue
                for aid in addressees_of(rec.subject_matter):
                    if aid not in w.persons or (aid, e.id) in admitted:
                        continue
                    reader = letter_taker(w, _h, aid, rec.id, road_of(w, e, _h, aid)[:2])      # NOTICE/4: taken on the road, it is read by that land's holder and not by him
                    if reader is not None:
                        taken[(reader, e.id)] = rec.id
                        forestalled.add((aid, e.id))
                    reader = reader or aid
                    if (reader, e.id) not in admitted:
                        admitted.add((reader, e.id))
                        fan.append((reader, e, DELIVERY_CHANNEL))
    # B28.03 (S1-B §2; v16 R04.c3: "the distant issuer's ledger holds the answer"; `rosters.yaml: writ_answers`): AN ANSWER TO A WRIT REACHES THE MAN WHO ISSUED IT, WHEREVER HE
    # STANDS. Every Event an act of a verb listed there emits at a band -- the answer (`compliance.given`, `compliance.withheld`) and the lost draw (`compliance.failed`, `defiance.failed`),
    # never a precondition refusal, which answers nothing -- joins the fan for the writ's maker (`world_q.issuer_of`) through `DELIVERY_CHANNEL` (`document_key`: he knows it by the
    # business of his own paper). A person the fan already admitted is skipped. Appended last, so every earlier deposit lands as before; not under `total`, where
    # everyone is in the fan already. [ASSUMPTION; medium; Jordan to correct; revert: drop this block.]
    if mode != "total":
        admitted = {(pid, e.id) for pid, e, _ch in fan}
        for e in events:
            act = self.act_of.get(e.id)
            if act is None or act.verb not in WRIT_ANSWERS or not (world_q.answers_a_writ(act.verb, e) or e.kind == ORDER_ARRIVED):     # ORDERS: and the deed itself, seen: where he was sent, he came
                continue
            answered = (act.payload or {}).get("subject") if isinstance(act.payload, dict) else None
            if world_q.is_offer(w, answered):     # v19 DECLINE: a no to an offer goes as a yes does, below, with the road's risk
                continue
            issuer = world_q.issuer_of(w, answered)
            if issuer is not None and issuer != act.actor and (issuer, e.id) not in admitted:
                admitted.add((issuer, e.id))
                fan.append((issuer, e, DELIVERY_CHANNEL))
        # v19 ARREST: WHO ISSUED A WARRANT HEARS HOW SERVING IT WENT: taken, resisted, or not there.
        for e in events:
            act = self.act_of.get(e.id)
            if act is None or act.verb != "arrest":
                continue
            for issuer in world_q.warrant_issuers(w, act.actor, subject_of(act)):
                if (issuer, e.id) not in admitted:
                    admitted.add((issuer, e.id))
                    fan.append((issuer, e, DELIVERY_CHANNEL))
        # ORDERS `mend`, `muster`: WHO SENT HIM SEES THE DEED, as with an arrival: the work mended at the place, the men raised.
        for e in events:
            act = self.act_of.get(e.id)
            kind = None if act is None else world_q.ORDER_DEEDS.get(e.kind)
            if kind is None:
                continue
            for rid, rec in _orders_done_by(w, act, kind):
                if not world_q._lapsed(w, rec):
                    issuer = world_q.issuer_of(w, rid)
                    if issuer is not None and issuer != act.actor and (issuer, e.id) not in admitted:
                        admitted.add((issuer, e.id))
                        fan.append((issuer, e, DELIVERY_CHANNEL))
        # v17 M.D3: WHAT BECAME OF GOING TO SEE SOMEONE IS HELD BY THE TWO OF THEM, whichever still lives, and by nobody else: a no, another day, or a day that came and could not be kept.
        # Neither is drawn for: it was said to one by the other.
        for e in events:
            if e.kind in APPROACH_KINDS:
                other = self._asked.pop(e.id)      # v19 MOTION: a lapsed motion is one Event a person told, the mover's own among them, so each hears it once
                both = (other,) if e.kind in (MOTION_LAPSED, VOTE_UNCAST, SITTING_PUT_OFF, SITTING_UNKEPT) else (self.act_of[e.id].actor, other)
                fan += [(pid, e, WITNESS_CHANNELS[0]) for pid in dict.fromkeys(both) if pid in w.persons]
    # v19 DELIVERED: AN ANSWER TO A PAPER OF TERMS REACHES THE MAN WHO DREW IT, as an answer to a writ does (B28.03, above): his word given or his no, or the draw of either lost (`world_q.offers_answered`).
    # Appended before the post, which holds back what is written. [ASSUMPTION; medium; Jordan to correct; revert: drop this block.]
    if mode != "total":
        admitted = {(pid, e.id) for pid, e, _ch in fan}
        for e in events:
            for maker in sorted(world_q.offers_answered(w, self.act_of.get(e.id), e)):
                writer = self.act_of[e.id].actor
                reader = letter_taker(w, writer, maker, e.id, road_of(w, e, writer, maker)[:2])     # NOTICE/4: the answer runs the same risk on the road as the paper did
                if reader is not None:
                    taken[(reader, e.id)] = e.id
                    forestalled.add((maker, e.id))
                    maker = reader
                if (maker, e.id) not in admitted:
                    admitted.add((maker, e.id))
                    fan.append((maker, e, DELIVERY_CHANNEL))
    # v17 M.D2: WHAT IS WRITTEN IS READ WHEN IT ARRIVES (`loop/post.py`). Everything above says who may learn of an Event; what is still on its way leaves the fan here, and what this stretch
    # brings joins it, dated the day it came. A letter shows nobody the deed, so its reader holds no `seen` claim. Not under `total`, where everyone learns everything at once.
    post = Post([], [], [], {})
    owed: dict = {}
    if mode != "total":
        owed.update((e.id, told) for e in events if (told := {pid for pid in told_of(w, e) if (pid, e.id) not in forestalled}))      # a paper taken on the road is not served twice
           # AFTERMATH (v19): sent to them by name, by rider where they are not there
        admitted = {(pid, e.id) for pid, e, _ch in fan}
        fan += [(pid, e, DELIVERY_CHANNEL) for e in events for pid in sorted(owed.get(e.id, ())) if (pid, e.id) not in admitted]
        fan = send(self, token, fan, {eid: [(rec, proclaimed(rec, made_by.get(rec.id)) or _bench_warrant(rec, made_by.get(rec.id))) for _h, rec in held_by.values()] for eid, held_by in newly_held.items()}, DELIVERY_CHANNEL,
                   taken, forestalled, owed)
        post = deliver(self, token, stretch_days(w.fixtures, self.lap)[1])
        taken.update(post.taken)
        late = list({e.id: e for _pid, e, _ch in post.read + post.news if e.id not in newly_held}.values())
        # AFTERMATH (v19): word come by rider brings what word at once does, to whom it was written when it set out (the world may have moved since): a death or a lost town is written only to those owed it
        by_name: dict = {}
        for pid, e, _ch in post.read:
            if (e.kind == PERSON_DIED or e.kind in PLACE_NEWS_KINDS | CAPTIVE_KINDS or e.kind in HARM_GRADES) and (pid, e.id) not in post.taken:
                by_name.setdefault(e.id, set()).add(pid)
        owed.update((eid, frozenset(names)) for eid, names in by_name.items() if eid not in owed)
        self.act_of.update((e.id, act) for e in late if e.id not in self.act_of and (act := causing_act(w, e)) is not None)          # a game resumed since it was written
        for eid, (held_by, news) in _holders_by(w, late, None).items():
            newly_held[eid], holders[eid] = held_by, (held_by, news)
            made_by.update((rid, world_q.minting_verb(w, rid)) for rid, (_h, rec) in held_by.items() if rec.kind in READ_TO_ADDRESSEE or rec.kind in PROCLAIMED)
        for pid, e, ch in post.read + post.news:      # what is sent to them is read, and the town's news is told: neither is drawn for
            noticed.pop((pid, e.id), None)          # what they drew on the day it was written, if they did, was for the room
            notice_trail.pop((pid, e.id), None)
            seen_by.pop((pid, e.id), None)
            fan.append((pid, e, ch))
    cited = what_papers_rest_on(w)
    fade = w.fixtures.claim_decay() / w.fixtures.get("confidence_default") if w.fixtures.get("grievance_fades") else 0.0
    for _pid, p in sorted(w.persons.items()):     # kept opinions wear with the season, once, for everyone, whether or not he forgets today
        if any(row[1] < w.tick for row in p.remembered.values()):
            w.write("remembered", token, lambda p=p: fade_kept(p, w.tick, fade),
                    record_kind="Person", fieldname="remembered", driver="Event")

    learned: dict = {}             # FORGERIES: {person: the papers this step taught them are forged, each with the Event}

    close: dict = {}            # `{Event id: who may have it as news}`, for one about a secret post (`kept_close`); `None` for any other

    def _deposit(p, c, e, also=(), found=False) -> None:
        """THE ONE GATED DEPOSIT: `c` into `p`'s own ledger, emitting `claim.deposited` caused by the
        witnessed Event `e` (and by `also`, a found deposit's trail Event), traced and counted. Every
        deposit below -- event-kind, observation, `seen`, content, told, found -- ends here.
        B12c.10 (`IS-B3-SE-06` (4)): a claim naming a HIDDEN rung is withheld from a person with no right to it (`world_q.withheld_from`: every channel that deposits ends here, so
        this is the one place the withholding is read); a `found` deposit is the finder's own and is never withheld, and a told claim (it carries a `chain`) is the keeper's intended leak."""
        nonlocal deposits
        if not found and w.hidden_places and world_q.withheld_from(w, p, c):
            return
        if (c.predicate == JOINED_KIND and c.visibility == "own" and p.id != c.subject in w.persons and known_by_its_people(FACTION_BY_PROP.get(c.touched))
                and c.chain in ((), (c.subject,)) and c.subject not in OPEN_LEADERS):
            c = replace(c, visibility=(p.id, c.subject))      # ED-IN-0660: whoever saw somebody join such a body, or had it from them, holds it in confidence; hearsay binds nobody, nor word of its open leader
        as_news = c.source == CHANNEL_CLAIM_SOURCE["reach"] and not c.chain and p.id not in owed.get(e.id, ())       # the talk of the town, and nothing they saw, were told or had by name
        if as_news:
            if e.id not in close:
                close[e.id] = kept_close(w, e, self.act_of.get(e.id))
            if close[e.id] is not None and p.id not in close[e.id]:
                return          # ED-IN-0655: no news goes out of a secret post, by whatever road it came
        w.write("claim_ledger", token, lambda: p.ledger.append(c),
                record_kind="Person", fieldname="claim_ledger", driver="Event",
                emits="claim.deposited", subject=c.id, causes=[e.id, *also],
                observed=notice_trail.get((p.id, e.id), ()))
        TRACE.claim(p.id, e.id, c.source)
        deposits += 1
        # ED-IN-0655: PUBLIC WORD THAT SOMEBODY JOINED A HOUSE OR LEFT ONE CORRECTS WHAT THE TOWN IT IS HEARD IN HOLDS OF THEM, as it comes there and not as it happens; what one
        # of them was told, read or saw does not, nor what they heard away from home.
        if as_news and _names_a_house(c) and _reach_of(w, c.predicate) is not None:
            town = w.rungs.get(world_q.settlement_at(w, (w.places_on(e) or {}).get(p.id) or world_q.place_of(w, p.id)))
            if town is not None and any(x.subject == c.subject for x in town.known) and not any((x.subject, x.predicate, x.touched, x.when) == (c.subject, c.predicate, c.touched, c.when) for x in town.known):
                w.write("known", token, lambda: town.known.append(replace(c, id=f"c_common_{town.id}_{e.id}_{c.subject}", holder="", doer=None)), record_kind="Rung", fieldname="known", driver="Event")
        if c.predicate == FORGED_KIND and c.subject in w.records:
            learned.setdefault(p.id, []).append((c.subject, e))
        # ORDERS `mend`: WHO SENT HIM LEARNS THE DEED AND, THE SITE NOT WHOLE, THAT IT IS STILL WORN: news of the mending alone would supersede what he knew (`world_q._fabric_claims_of`).
        site = w.sites.get(c.subject) if c.predicate == "site.restored" else None
        if site is not None and site.condition < world_q.ceiling(w, site) and (act := self.act_of.get(e.id)) is not None and any(
                world_q.issuer_of(w, rid) == p.id for rid, _rec in _orders_done_by(w, act, "mend")):
            _deposit(p, replace(c, id=H(w.world_seed, w.tick, p.id, f"still:{e.id}:{c.subject}"), predicate=world_q.SITE_WORN_PREDICATE, value=site.condition, doer=None), e, also, found)
    # B11 close (Phase 3, F-A4): THE CELLS THIS CALL'S ENDINGS WRITE, per person -- a same-call READ of one (an earlier Event's gating `exists:Person` at 1) is not deposited, so
    # the ending is the ONE same-call claim on the cell. Both at one `when`, `LedgerReader._best` keeps the first appended on a tie and `believed_gone` the last, so a read
    # deposited beside the ending made the two readers of one cell disagree (the witness read the victim alive and believed him gone).
    touches: dict = {}          # v19 OWN DEED: `(event id, anchor) -> (deed_touch, contest_mark)`
    _ended_by_event = {e.id: tuple(_ended_entities(w, e)) for e in {id(e): e for _p, e, _c in fan}.values()}
    ended_cells = {(pid, entity, f"exists:{kind}")
                   for pid, e, _c in fan if _ended_by_event[e.id] and reported.get((pid, e.id)) is None
                   for entity, kind in _ended_by_event[e.id]}
    # v12 B25.05 (v14 D-21 (e), H-57 [ASSUMPTION; medium; Jordan to correct; revert: drop this and the deposit below]): NEGLECT IS READ WHEN A PETITION'S FIRST STAGE
    # MATURES -- `{Event id: (the petition's holder, the addressee who holds it and answered nothing)}` for each `term.matured` on a petition that is its first
    # (`world_q.petition_ignored_by`), read here, before the parallel map, since it reads the addressee's ledger, which this pass may deposit into.
    neglected = {}
    for e in events:
        rec = (next((w.records[c.subject] for c in e.changes if c.subject in w.records), None)
               if e.kind == world_q.STAGE_MATURED_KIND else None)
        if rec is None:
            continue
        lord = world_q.petition_ignored_by(w, rec.id)         # the cheap test first: a Record that is no petition, or one answered, never reaches the log scan below
        if lord is None or any(x.kind == e.kind and x.id != e.id and any(c.subject == rec.id for c in x.changes) for x in w.log):
            continue
        h = hold_force(w, rec.id)
        if h is not None:
            neglected[e.id] = (h.subject, lord)
    # B38.05 (`20_NARRATIVE_C` edit 2): WHO HOLDS THE SEAT OR RUNG AN EVENT'S `hold` CHANGE OPENED OR CLOSED, per Event, read once before the parallel map (it reads `w.tenures`). `{}` at
    # `deposit_holder off` (the control): nothing below deposits a holder.
    held_news = {eid: news for eid, (_held, news) in holders.items()}
    # v19 OWN DEED: a dismissal is TWO Events over one write (`tenure.closed` and `tenure.revoked`); who holds the seat and what was seen ride the first alone, for a person both
    # reach. The notice draw is per Event, so one who noticed only the second takes them off it.
    seen_events = [*events, *{e.id: e for _p, e, _c in fan}.values()]      # news by rider is in `fan` too
    twin = {r.id: c.id for r in seen_events if r.kind == REVOKED_KIND for c in seen_events if c.kind == TENURE_CLOSED and c.causes == r.causes}
    reached = {(pid, e.id) for pid, e, _c in fan}
    doubled = {(pid, eid) for pid, eid in reached if eid in twin and (pid, twin[eid]) in reached}
    taken_up = {e.id: got for e in {e.id: e for _p, e, _c in fan}.values() if (got := quarrel_heir(w, e))}      # AFTERMATH (v19): read before the parallel map
    # ORDERS `mend`: WHAT THE GIVER KNOWS IS WORN AT THE PLACE, per order newly read -- `{Record id: (giver, his claims)}`, read here, before the parallel map, since it reads his ledger.
    mend_news = {rid: (giver, world_q.worn_claims_at(w, w.persons[giver], rec.subject_matter.get("at")))
                 for held_by in newly_held.values() for rid, (_h, rec) in held_by.items()
                 if rec.kind == "dispensation" and rec.subject_matter.get("order") == "mend" and (giver := world_q.issuer_of(w, rid)) in w.persons}
    sealed = {e.id: got for e in seen_events if (got := _sealed(w, e, causing_act(w, e)))} if mode != "total" else {}      # ED-IN-0639, read before the parallel map
    file_edges(w)
    w._in_parallel_map = True
    judged: set = set()                # ED-FA-0158: `(witness, doer, act id)` whose skill this witness has weighed: an act may leave several Events
    told: dict = {}                    # Event id -> `_told_items` of it, read at the first hearer who needs it
    for pid, e, channel in fan:
        p = w.persons.get(pid)
        if p is None:
            continue
        # PLAN POSITION `15d` (proceedings `19_PLAN.md` step 4 (b)). THE SOURCE IS THE ADMITTING
        # CHANNEL'S, read off `rosters.yaml: witness_channels.claim_source` -- presence gives
        # `firsthand`, a knot `firsthand_via_knot`, a document, a remit or the public record
        # `told_by`. `channel` is the ONE `observers_for` credited this person to, the strongest by
        # the roster's precedence, so a person in the room who also holds the changed thing is
        # never downgraded to hearsay (step 4's *breaks if wrong*).
        # It is the channel's own answer (`_ch_witness_key` asks *are they knotted to THIS Event's
        # anchor*), never a scan of whether the person is in ANY knot (§8: one derivation).
        # ⚠ AND THE TELLING'S SPECIAL CASE IS NOT HERE, DELIBERATELY. `19_PLAN.md` step 4: *"for a
        # telling event specifically, even co-located hearers get told_by -- they heard it told,
        # they did not see the thing."* The THING told is the told channel's claim below, which is
        # `told_by` for every hearer whatever channel admitted them. The event-kind claim this
        # source is for is `(subject, "news.told", True)` -- THAT a telling happened -- and a
        # co-located witness did see that; the same step's artifact is *"a witness who saw the
        # speech directly holds it firsthand"*. Downgrading it would be the downgrade the
        # precedence exists to prevent.
        src = CHANNEL_CLAIM_SOURCE[channel]
        # v9 IN-15: `AX-7` -- WHAT EVERYONE ELSE HOLDS OF AN ACT IS A READING, BY CHANNEL, COMPETENCE
        # AND PRIOR BELIEF. Every deposit below passes through `_refract` when this is true. ⚠ NOT
        # FOR THE ACT'S OWN ACTOR: `AX-7`'s layer (2), the performer's understanding of their own
        # act, *"may be wrong ... by its OWN mechanism -- a person does not witness themselves"*,
        # and this formula is layer (3)'s. An Event no person acted (`actor_of` is `None`) has no
        # performer, so every witness of it refracts.
        actor = actor_of(w, e)
        # B11.66: AN OVERWHELMING NOTICE IS SEEN IN FULL -- his deposits of this Event are not refracted, so they land at the confidence the deposit starts at (`confidence_default`,
        # the ceiling `_credit` clamps to), "as today, at confidence 1.0". A Partial or a Success is refracted as today.
        seen_whole = noticed.get((pid, e.id)) == NOTICE_OVERWHELMING
        # What the act SAID he heard, and weighs as any hearer does however well he noticed (`hearing`: a told copy is no deed SEEN).
        hearing = bool(gain) and actor != pid
        refracting = hearing and not seen_whole
        # v9 IN-57: Claim.doer -- stamped only where the witness is the actor (see carriers.Claim.doer).
        doer = pid if actor == pid else None
        # `H-201`: THE ACT THE EVENT-KIND AND `seen` DEPOSITS REPORT, AND HOW THIS WITNESS WEIGHS
        # THEIR OWN LEDGER -- `dissents`' act-level prior, *could the actor have done this, on what
        # I hold*. Read once per (witness, Event), only when refracting, so the control reads
        # neither. `weigh` is taken before this Event's own deposits land: the ones between it and
        # the `seen` deposit (the observation reads) carry no chain and weigh 1.0 under any closure.
        prior_act = prior_weigh = None
        if refracting:
            prior_act = _happened(self.act_of.get(e.id), e)
            if prior_act is not None:
                prior_weigh = ledger_weigh(p, w.fixtures, w.tick)
        # v9 IN-22: a governor reached by purview (above) receives only the reads about the rungs
        # his seat contains, and none of the other deposits, but for what a season's keeping says of its lord's skill (`KEPT_KINDS`, ED-FA-0158). `None` for every fan witness.
        only = reported.get((pid, e.id)) if channel == SEAT_CHANNEL else None
        # S28: A KNOT DEPOSIT REUSES THE EVENT ID, keyed on the knot SOURCE, i.e. on `witness_key`
        # being the strongest channel, as `rosters.yaml: witness_channel_predicates` defines it.
        via_knot = src == "firsthand_via_knot"
        # `H-79`: WHAT A DEPOSIT IS ABOUT. #353 §20 types `Claim.subject` and never says what
        # it is for a WITNESS deposit; `e.subject` is the ACTOR, which would make §F1's Q2 clause
        # "a claim whose subject is SOMETHING THEY HOLD" unreachable. `changes[]` already names
        # what an act touched, so this reads the Event the design has rather than adding a field
        # to it (§8.1).
        # B11.14 (`08_FI_04` §2, H-320): A REPEATED UNGRADED FINDING LEAVES ONE CLAIM. An Event whose verb row declares no `writes:` at any
        # band and no bands (`_ungraded`) reports a thing no cell changed, so its claim is `(subject, kind, True)` and a second one is the
        # same belief stored again; it is skipped below when the holder already holds that exact triple FIRSTHAND -- not told, an EMPTY
        # chain, the told channel's own reading of the word (reading `source` instead would make the count depend on the channel map, which
        # `test_15d_falsifier` neutralises) -- the told channel's exact-triple guard, one deposit over. Keyed on the row's shape, never on a verb name; moot per row once the row has a product.
        ungraded = _ungraded(VERB_TABLE.get(getattr(self.act_of.get(e.id), "verb", None)))
        # B11.58 (CP-T06-09): a channel that shows `who` files a covered deed under the actor, not the alias (`deposit_anchor`).
        # B11.66: A PARTIAL NOTICE KEEPS THE DEED AND NOT THE HAND (`_found_claims`' Partial shape): the anchor is not filed under the actor and the claim about the anchor is dropped.
        # v12 B26.15: AND A CHANNEL WHOSE OWN MASK WITHHELD THE HAND (`hand_masked`, above) keeps the deed and not the hand, the same shape.
        masked = (noticed.get((pid, e.id)) == NOTICE_PARTIAL and not announced(w, e)) or (pid, e.id) in hand_masked      # what the realm is told names its doer, to a half-notice too
        masked = masked or (channel == "reach" and e.kind in STRIFE_REACH and e.kind in COVERT_KINDS)      # v19 STRAWS (BND-039): a town hears of covert damage (`sabotage`'s), not whose hand
        hand_seen = HAND_TERM in TERMS_SUPPLIED_BY[channel] and not masked
        subjects = (() if only is not None or e.kind in UNDEPOSITED_KINDS or e.kind in KEPT_KINDS or e.kind in DUTY_KINDS else      # ED-FA-0158: how a town was kept is its read alone, which names its lord
                    claim_subjects(w, e, claim_rule, act_refs(self.act_of.get(e.id)), deposit_anchor(w, e, hand_seen)))
        if masked:
            subjects = non_anchor_subjects(subjects, anchor_of(w, e))
        if mode != "total":      # the control tells every person the same thing
            subjects = released_as_heard(w, p, e, subjects)
            if subjects and pid in owed.get(e.id, ()) and (town := taken_place(w, e)) is not None:      # AFTERMATH (v19): whoever it is owed to is told WHICH town
                subjects = list(dict.fromkeys((*subjects, town)))
                if e.kind in TAKEN_KINDS:      # a siege is told, and nothing has been taken
                    _deposit(p, Claim(H(w.world_seed, w.tick, pid, f"taken:{e.id}"), pid, town, TOWN_TAKEN, getattr(causing_act(w, e), "actor", True), w.tick, CHANNEL_CLAIM_SOURCE[DELIVERY_CHANNEL], conf, "own", e.day), e)
        # ED-IN-0639: WHO WAS MERELY IN THE ROOM SAW A PAPER WRITTEN, AND BY WHOM: the paper and its writer, under the one kind (`WRITTEN_AS`), and nobody and nothing it names.
        papers, parties = sealed.get(e.id, (None, ()))
        outside = papers is not None and only is None and pid not in parties and (pid, e.id) not in taken
        what = WRITTEN_AS if outside else e.kind
        if outside:
            subjects = [x for x in subjects if x in papers or x == deposit_anchor(w, e, hand_seen)]
        # v19 OWN DEED: WHOSE DEED IT IS AND WHOM IT TOUCHED ride the event-kind claim (`Claim.touched`); the doer is claimed beside what the Event changed. A half-notice that
        # withholds the actor withholds both where either is him.
        did = lost = None
        if subjects and not outside:
            _act, _anchor = self.act_of.get(e.id), deposit_anchor(w, e, hand_seen)
            if (e.id, _anchor) not in touches:          # a property of the Event, asked once however many witness it
                touches[(e.id, _anchor)] = deed_touch(w, e, _act, _anchor), contest_mark(w, e, _act, _anchor)
            did, lost = touches[(e.id, _anchor)]
            if masked:          # the withheld actor is named by neither half; the claim about the one it was done to still says it was done to him
                did = None if did is None else (None if did[0] == _anchor else did[0], None if did[1] == _anchor else did[1], did[2], did[1])
                lost = None if lost and _anchor in lost else lost
            elif did:
                did = (*did, did[1])
            if did and did[0] is not None and did[1] is not None and did[0] not in subjects:
                subjects = list(subjects) + [did[0]]
        back = world_q.rule_given_back(w, e) if subjects else None      # a rule kept for somebody held, given back: told as their post taken up again
        if back is not None:
            subjects, did, lost = list(back), None, None
        about = [(s, None if did is None else did[1] if s == did[0] else s if s == did[3] and did[2] else None) for s in subjects]
        if did and isinstance(did[1], tuple):      # a deed done to several: one claim of each, and one of its doer for each
            about = [(s, s if s in did[1] and did[2] else None) for s in subjects if s != did[0]] + [(did[0], x) for x in did[1] if did[0] is not None]
        if did and e.kind == world_q.ARREST_KIND and (lord := world_q.taken_for(w, e)) not in (None, pid, did[0], did[1]) and not masked:      # an arrest is the officer's deed and the deed of whoever they took them for
            about.append((lord, did[1]))
        for n, (subj, touched) in enumerate(about):
            if ungraded and not (doer == pid and e.kind in WRIT_ANSWERED_KINDS) and _holds_live(w, p, subj, e.kind, True):      # ED-FA-0059: his own answer is kept though he saw another's
                continue
            cid = (e.id if via_knot and n == 0
                   else H(w.world_seed, w.tick, pid, f"claim:{e.id}:{n}"))
            # ⚠ `e.day` (THE EVENT'S DAY) IS THE LAST ARGUMENT AND `U2` IS WHY. §F1 Q2 is *a claim LANDING in
            # the holder's ledger*, and a season is now several laps: a claim deposited in lap
            # 3 is NEW to a person who last deliberated in lap 3, and `when` alone cannot say so
            # because it is the same tick. `questions_for(w, p, since=(tick, lap))` compares the
            # pair. Unstamped, every claim would read `lap = 0` and a later lap's deposit would
            # sort BEFORE the deliberation that should see it -- Q2 dead inside the season.
            if e.kind == LIE_CALLED and did is not None and subj == did[0] and did[1] not in (None, pid) and saw_it_so(p, (_act.payload or {}).get("said")):
                continue            # FORGERIES: who saw for themself that it was so makes nothing of its teller being called a liar
            if doer == pid and _act is not None and _act.verb in LIE_VERBS and e.kind.startswith("news."):      # LIES: a liar remembers whom they lied to
                touched = counterparty_of(_act.verb, _act.payload)
            c = Claim(cid, pid, subj, what if back is None else TENURE_OPENED, True, w.tick, src, conf, "own", e.day,
                      doer=doer, touched=touched)
            if refracting:
                c = _refract(c, p, channel, gain, prior_act, prior_weigh, cfx)
            # `W4`. THE DEPOSIT EMITS, AND THAT IS WHAT GIVES A DECAY AN ANTECEDENT. Chained to
            # the witnessed Event, the walk is `decayed -> ... -> deposited -> the act that was
            # witnessed`, which is what #353 §19.4 means by the substrate of the emergent-narrative
            # claim.
            _deposit(p, c, e)
        # v19 WAR AND PEACE (ED-FA-0127): WORD TO THE HEAD OF A POWER OF A DEATH, A WOUND OR AN ARREST NAMES THE HAND: those claims are about the one it was done to, a letter, or the talk of the town, shows nobody the deed, and a wrong by nobody is no quarrel
        if subjects and e.kind in HAND_KINDS and pid in owed.get(e.id, ()) and world_q.heads_any(w, pid) and (by := doer_known(w, e)) not in (None, pid):
            for n, subj in enumerate(s for s in subjects if s != by):
                _deposit(p, Claim(H(w.world_seed, w.tick, pid, f"hand:{e.id}:{n}"), pid, subj, HAND_PREDICATE, by, w.tick, src, conf, "own", e.day), e)
        # v19 OWN DEED: THE LOSER OF A CONTEST KEEPS WHO BEAT HIM (`rosters.yaml: contest_marks`), his alone; `person_q.deeds_judged_steps` reads it into his regard.
        if lost and pid == (actor if lost[1] == _anchor else lost[1]):      # a covered loser knows he lost
            c = Claim(H(w.world_seed, w.tick, pid, f"bested:{e.id}"), pid, lost[0], BESTED, True, w.tick, src, conf, "own", e.day, doer=doer, touched=pid)
            _deposit(p, _refract(c, p, channel, gain, prior_act, prior_weigh, cfx) if refracting else c, e)
        # B38.05: A CHANGE OF HOLDER REACHES EVERYONE THE EVENT'S DEPOSIT REACHES, AS A CLAIM. Each recipient of the deposit above also holds `(object, "held_by", the live holder after
        # the Event, or None)` for each seat or rung a `hold` change of it opened or closed (`epistemic.hold_holder_news`), at the Event's own source, refraction and confidence -- so a told
        # succession is hearsay and can be disbelieved, and a person the Event's deposit does not reach (`fan`, the notice draw's Failure among them) keeps the holder he had until a claim lands
        # (`person_q.believed_holder`, AX-7). A governor reached by purview for a read (`only`) gets the reads alone.
        # AFTERMATH (v19): word of the death brings the dead's quarrel to whoever takes it up
        for k, (about, what, value, touched) in enumerate(c for heir, claims in taken_up.get(e.id, ()) if heir == pid for c in claims):
            _deposit(p, Claim(H(w.world_seed, w.tick, pid, f"quarrel:{e.id}:{k}"), pid, about, what, value, w.tick, CHANNEL_CLAIM_SOURCE[DELIVERY_CHANNEL], conf, "own", e.day, touched=touched), e)      # untraced: a chained blow names nobody
        if only is None:
            for n, (obj, holder) in enumerate(() if (pid, e.id) in doubled else held_news.get(e.id, ())):
                hc = Claim(H(w.world_seed, w.tick, pid, f"held_by:{e.id}:{n}"), pid, obj, HELD_BY_PREDICATE, holder, w.tick, src, conf, "own", e.day, doer=doer)
                if refracting:
                    hc = _refract(hc, p, channel, gain, prior_act, prior_weigh, cfx)
                _deposit(p, hc, e)
        # ED-FA-0158: WHOEVER SEES WORK DONE VERY WELL OR BADLY THINKS THE MORE OR THE LESS OF ITS DOER'S SKILL: one claim an act, `capability:<skill>`, one from what they thought before.
        kept = e.kind in KEPT_KINDS
        who, work = (e.observed[0].value, e.id) if kept else (actor, getattr(self.act_of.get(e.id), "id", None))
        shown = _skill_shown(w, self.act_of.get(e.id), e.degree, e.kind) if (kept or only is None and hand_seen) and who is not None and who != pid and not p.is_cohort else None
        if shown is not None and (pid, who, work) not in judged:
            judged.add((pid, who, work))
            skill, step = shown
            before = believed_capability(p, who, skill, w.tick, w.fixtures.claim_decay())
            badly, well = w.fixtures.get("skill_seen")
            after = (well if step > 0 else badly) if before is None else min(max(before + step, 0), capability(skill).ceiling)
            if after != before:
                _deposit(p, Claim(H(w.world_seed, w.tick, pid, f"skill:{work}"), pid, who, CAPABILITY_CLAIM + skill, after, w.tick, src, conf, "own", e.day), e)
        # B11.60 (`16_PESSIMIST_FI_C` edit 3, R-02): A WITNESS OF AN ENDING HOLDS IT IN THE WORDS A REQUIREMENT READS. For each entity
        # this Event ended (`_ended_entities`, keyed on the receipt the gate minted, never on an event kind or a verb) the witness
        # holds `(entity, exists:<Kind>, 0)` beside the event-kind claim -- one fact, so a belief that a man is dead declines the
        # candidates the fold would refuse (`questions_for` clause 4, `belief_contradicts`) as the cell itself does. Same
        # witness, source, confidence and refraction as the event-kind claim above; the person-side `(subject, predicate)` key
        # `seen_obs_by_pid` keeps is the observation block's too, so a read of that cell in this barrier is not stored twice.
        # An Event that ended nothing adds nothing; a governor reached by purview (`only`) gets the reads alone.
        if only is None:
            seen_obs = seen_obs_by_pid.setdefault(pid, set())
            for entity, kind in _ended_by_event[e.id]:
                pred = f"exists:{kind}"
                if (pid, entity, pred) in zero_held:
                    continue      # an ending OVERRIDES an earlier read at 1; only a held 0 makes it a second copy
                zero_held.add((pid, entity, pred))
                seen_obs.add((entity, pred))
                xc = Claim(H(w.world_seed, w.tick, pid, f"ended:{e.id}:{entity}"), pid, entity, pred, 0, w.tick, src, conf, "own",
                           e.day, doer=doer)   # `U2`: see the event-kind deposit
                if refracting:
                    xc = _refract(xc, p, channel, gain, prior_act, prior_weigh, cfx)
                _deposit(p, xc, e)
        # B26.01 (`19_LACUNA_questioning_has_an_approach_and_a_cost` R-19-10; R-08, suspects react with no player present): THE QUESTIONED LEARN THEY WERE ASKED. An admitted act of a row that
        # carries a `questioning` (`choice_sourced`; read off the row's choices, never a verb name) leaves the man it questioned (the row's `counterparty:` operand) one firsthand claim,
        # `(questioner, questioned_about, <the question's subject>)`, with the act's own `when`, through the observation deposit (`observation_deposit_mode`: `none` deposits nothing, the control).
        # The topic is the one the act carried (`on`), else himself. The general presence deposit already gives him `(his rung, seen, Seen(who=questioner))`
        # and `(himself, interview.asked, True)`; neither names the question's subject, and the first is about a rung, not the questioner. A refusal deposits nothing (nobody was asked).
        # De-duplicated on `(questioner, questioned_about, day, topic)` through `seen_obs`, as every observation is.
        asking = self.act_of.get(e.id)
        if (obs_mode != "none" and only is None and asking is not None and (asking.verb == KIND_VERB[ASKED_KIND] or QUESTIONING_KEY in CHOICE_SOURCED.get(asking.verb, ()))
                and asking.actor != pid and binding_from_act(asking).get(VERB_TABLE[asking.verb].counterparty) == pid):
            qrow = VERB_TABLE[asking.verb]
            asked_kinds = {k for ks in qrow.emits_by_degree.values() for k in ks}      # the kinds of an act that was folded and asked him: a refusal, a lost draw or a fold's own `act.ineligible` is none of them
            seen_obs = seen_obs_by_pid.setdefault(pid, set())
            topic = (asking.payload.get(TOPIC_OPERAND) if isinstance(asking.payload, dict) else None) or pid
            if e.kind in asked_kinds and (asking.actor, QUESTIONED_ABOUT, e.day, topic) not in seen_obs:
                seen_obs.add((asking.actor, QUESTIONED_ABOUT, e.day, topic))
                _deposit(p, Claim(H(w.world_seed, w.tick, pid, f"questioned:{asking.id}"), pid, asking.actor, QUESTIONED_ABOUT, topic, w.tick, src, conf, "own", e.day), e)
        # FIELDWORK (ED-FI-0061): AND WHOEVER ASKED KEEPS WHAT THEY NOTICED OF THE ANSWER (`loop/resolve.py::_replies`), which puts the matter on their mind again.
        if obs_mode != "none" and only is None and asking is not None and asking.actor == pid and asking.verb == KIND_VERB[ASKED_KIND] and e.degree is not None:      # asked, or pressed
            about = asking.payload.get(TOPIC_OPERAND) or asking.payload["subject"]
            for hint in asking.payload.get(HINT_KEY, ()):
                _deposit(p, Claim(H(w.world_seed, w.tick, pid, f"{hint}:{asking.id}"), pid, about, hint, asking.payload["subject"], w.tick, src, conf, "own", e.day, doer=pid), e)
        # `W-B`. THE SECOND DEPOSIT: ONE CLAIM PER READ THE FOLD MADE, IN THE `requires`
        # VOCABULARY. `Observation` is `(subject, predicate, value)` and so is `Claim`; its
        # own docstring says an Observation *"is what a Claim would be if the reader wrote
        # one"*, and this is the writer.
        #
        # ⚠ A SECOND LOOP AND NOT A RULE INSIDE `claim_subjects`. That function answers *what is
        # this deposit ABOUT* for the EVENT-KIND claim, and its `actor`/`per_change`/`both`
        # roster is `H-79`'s. An observation-claim's subject is not a choice -- it is the entity
        # the reader read, and the Observation carries it. Overloading `H-79`'s rule would put two
        # decisions on one fixture, which is the defect `H-121` was minted to repair.
        #
        # ⚠ AND THE PREDICATE IS NOT `e.kind`. The event-kind claim above carries
        # `predicate = e.kind, value = True` -- `travel.blocked`, `act.refused` -- and
        # `belief_contradicts` evaluates `requires_typed` against `LedgerReader`, whose
        # vocabulary is `stores:<kind>` / `condition` / `contain.path:<to>` / `claim.held` /
        # `exists:<kind>` / a relation stem. The two vocabularies are DISJOINT, and `True` can
        # never make a comparator return False, so the belief channel would be closed by a theorem
        # rather than by a bug (`H-116`). These claims are in that namespace by construction,
        # because the Observation's predicate is derived from the cell.
        #
        # ⚠ UNKNOWN IS NOT DEPOSITED, AND THE REASON IS `H-94`'s. A read the world could not
        # answer is the INSTRUMENT'S GAP, and `operands_for` already refuses to mint an act
        # with a hole precisely so that *"the instrument's own gap would become a FALSE BELIEF
        # held by every witness, about a granary nobody named."* Depositing UNKNOWN would
        # reintroduce that from the other end. It is also inert-but-costly: `LedgerReader`
        # returns the stored value, `_as_number(UNKNOWN)` is UNKNOWN, and the clause returns
        # UNKNOWN -- so the claim can never contradict anything while still consuming a slot
        # the cap evicts somebody else for.
        #
        # ⚠ DE-DUPLICATED ON `(subject, predicate)`, WHICH IS THE KEY `LedgerReader.read`
        # MATCHES ON -- AND ACROSS THE WHOLE BARRIER, WHICH IS THE SCOPE THAT READER OPERATES
        # AT. Two claims a reader cannot tell apart are one belief stored twice, and
        # `claim_subjects` gives the same reason for its own de-duplication: a person holding
        # two identical claims would double-count in every eviction comparison. The set is
        # `seen_obs_by_pid` above.
        # G1b. `actor_of` REPLACES `e.subject` here -- the SHIPPED default is
        # `observation_deposit_mode: actor`, so this is the branch whose silent vacating would
        # starve every headless run's `W-B` deposits (`test_g1b_attribution.py`). For an actorless
        # Event (MATTER's wear, a calendar crossing) `e.subject` held the record it concerned,
        # never a person id; `actor_of` returning `None` preserves that by construction rather
        # than by an id-namespace coincidence.
        # ⚠ PLAN POSITION `19d`: AN EVENT NO PERSON ACTED HAS NO ACTOR TO KEEP ITS READS PRIVATE TO,
        # SO ITS WITNESSES RECEIVE THEM. `H-122`'s `actor` arm deposits *an act's* reads to the
        # actor alone because the fold reads FROM THE ACTOR'S POSITION: `from` is their own rung,
        # so the value is theirs. MATTER's larder pass is now the one actorless writer of
        # `observed` (`loop/matter.py`, `19d`). What it records is a named rung's shortfall,
        # relative to no holder, and it is what anyone standing at the drained larder or holding it
        # saw. `none` is still the control and deposits nothing.
        consulted = []      # LITERATURE: the writings they read where these are kept, without taking them
        reads_all = obs_mode == "total" or actor is None or pid == actor or e.kind in (APPROACH_LAPSED, CONDEMNED_KIND, CLEARED_KIND, world_q.PLEA_GRANTED, TERMS_DECLINED, world_q.PETITION_FILED, world_q.MEN_LEVIED, ARMY_PASSED)      # ORDERS: and a town how many were taken; v17 M.D3: either of the two learns who was missing, and why; v19 PLEA: the town learns its lord's answer
        reads = [o for o in e.observed if (o.subject == pid if o.predicate == LATE_STEM else reads_all or o.predicate == LIED_OF)] if obs_mode != "none" else []      # v19 ROADS: why a road was long is told to whoever was late, an army's men as well as its commander
        if reads:
            seen_obs = seen_obs_by_pid.setdefault(pid, set())
            # B11.71: the reads this Event's row LOOKS AT (`observes:`), by stem -- `()` for every row that declares none.
            looks = frozenset(lk.read for lk in getattr(VERB_TABLE.get(getattr(self.act_of.get(e.id), "verb", None)), "observes", ()))
            # `e.observed`, NOT `getattr(e, "observed", ())`: a default here would swallow the one
            # case worth failing on, an object that is not an Event reaching this barrier.
            for o in reads:
                if o.value is UNKNOWN or o.value is None:
                    continue
                if pid != actor and e.kind in (CONDEMNED_KIND, CLEARED_KIND, world_q.PLEA_GRANTED, TERMS_DECLINED, world_q.PETITION_FILED) and o.predicate not in (CONDEMNS_KEY, CLEARS_KEY, LIE_CALLED, LIED_OF, world_q.PLEA_PREDICATE, world_q.PLEA_WHY, UNLESS_KEY) and obs_mode != "total":
                    continue      # v19 PLEA: of the answer's reads only the answer itself is his
                if pid != actor and e.kind == world_q.MEN_LEVIED and o.predicate != world_q.LEVIED_STEM and obs_mode != "total":
                    continue
                if o.predicate == LIED_OF and (pid == o.subject or saw_it_so(p, (getattr(self.act_of.get(e.id), "payload", None) or {}).get("said"))):
                    continue      # ED-FI-0062: nor does the one called a liar, or who saw for themself that it was so, hold it against them
                if o.predicate == LIED_OF and o.subject == actor and not hand_seen:
                    o = replace(o, subject=deposit_anchor(w, e, hand_seen))      # who went under another name is called a liar under it
                if only is not None and o.subject not in only:
                    continue      # v9 IN-22: a read about a rung outside this governor's seat
                # ⚠ AND A READ COMPUTED FROM THE LEDGER IS NEVER DEPOSITED INTO IT (see
                # `LEDGER_DERIVED_STEMS`). In one line: `WorldReader.read(X, "claim.held")` answers from
                # LEDGER MEMBERSHIP, so storing `(X, "claim.held", False)` puts a claim about
                # `X` in the ledger and makes that read True -- the deposit falsifies its own
                # content, and the person then declines an act the fold would admit. This is
                # the same prohibition as the UNKNOWN guard above, one predicate over: a
                # deposit the instrument cannot stand behind is not deposited.
                if str(o.predicate).partition(":")[0] in LEDGER_DERIVED_STEMS:
                    continue
                # ⚠ AND A READ ONLY THE WORLD ANSWERS IS OBSERVED, NEVER DEPOSITED (`ED-IN-0282`,
                # telling workplan `T4`, batch-2 close `F1`). `WORLD_ONLY_STEMS` is `with` -- where
                # another person is NOW -- `audience` (v9 IN-59 (b): may he enter this rung) and, since
                # v9 PC-06 K-3, `OWN_STATE_STEMS` (a person's Thread Sensitivity and its gate, which he
                # answers of himself). The person side
                # never reads it back (`LedgerReader`'s early UNKNOWN), but a claim in a ledger is read by everyone who does not ask by stem:
                # `claim.held` accepts any claim on the subject (`world_q`), Q2 raises a question on
                # the hearer for a claim landing about them and `opening_set` forms a `tell` from it,
                # and `said_of` picks the newest non-`seen` claim on a subject whatever its
                # predicate, so a stale `with:` claim could be the content a teller passes on. The
                # same "it fed itself" shape as the `LEDGER_DERIVED_STEMS` guard above, one stem over.
                # Only the LEDGER APPEND is skipped: `Event.observed` still carries the read (the
                # hash-bearing Event is unchanged) and the T4 refusal is the WorldReader's.
                if str(o.predicate).partition(":")[0] in WORLD_ONLY_STEMS:
                    # B11.83 (`U5c_VERBS_residue` §3 steps 1 and 3): THE ONE CLAIM A REFUSED `with` LEAVES. The read that DECIDED a refusal is the
                    # last one the fold made (`AllOf` stops at the first False), so a last read of the `with` stem that the world answered False
                    # is a refusal on the `with` conjunct: the actor sought a person who was not where he stood. He alone is taught it, at `actor`
                    # and `total` (the block's own gate: `none` deposits nothing, as the control; it is his reading, never an Event's public payload), as `(person, absent, <the rung he stood at>)`.
                    # A read the world could not answer (UNKNOWN) never reaches here, and a read of himself teaches nothing.
                    if (o is e.observed[-1] and actor is not None and pid == actor and o.value is False and o.subject != pid
                            and str(o.predicate).partition(":")[0] == WITH_STEM
                            and (here := world_q.event_place(w, e)) is not None
                            and (o.subject, ABSENT_PREDICATE, e.day) not in seen_obs):
                        seen_obs.add((o.subject, ABSENT_PREDICATE, e.day))
                        _deposit(p, Claim(H(w.world_seed, w.tick, pid, f"absent:{e.id}:{o.subject}"), pid, o.subject, ABSENT_PREDICATE, here,
                                          w.tick, src, conf, "own", e.day, doer=doer), e)
                    continue
                # B11.71 (`08_FI_03` §2, FRES §8): A READ THE ROW'S `observes:` TOOK is deposited only where the Event's band lists its stem in
                # `rosters.yaml: finding_terms` -- the one band-keyed table (no row, `Failure`, lists none) -- and at `Partial` a number goes through the
                # lossy-copy rule (`_told_value`, the same hash-keyed selection a told copy takes, spending no draw). A GATING read (the row's own cell's) is
                # no look: its stem is none of `observes:`'s (`data/verbs.py::_build_looks` refuses the overlap), so it is deposited at every band as before.
                if o.predicate == f"{content_stem}:{ACCOUNT_KIND}":      # LITERATURE: what they could read of it
                    o = replace(o, value=content_value(as_read(p, dict(o.value))))
                value = o.value
                if str(o.predicate).partition(":")[0] in looks:
                    if str(o.predicate).partition(":")[0] not in FINDING_TERMS.get(e.degree, ()):
                        continue
                    if o.subject == pid:
                        continue      # B24.34: a look teaches a man no claim about himself (only `holds` names a person: a holder who looks at what he holds)
                    value = _told_value(w, pid, e, o, H(w.world_seed, w.tick, pid, f"look:{e.id}:{o.subject}:{o.predicate}"),
                                        str(o.predicate).partition(":")[0], look=True)
                if (pid, o.subject, o.predicate) in ended_cells:
                    continue      # the ending (above) is this call's one claim on the cell
                # v17 M.C: who struck him is paired with its own Event's wound by the day (`person_q._seen_index`), and one WITNESS now covers a stretch of days: two fights are two reads.
                # And a thing read again on a later day is a second claim where it has changed, so what he holds is the last he saw and not the first.
                apiece = e.kind in DUTY_KINDS      # two pleas left unanswered are two duties left undone, and each is its own claim
                key = (o.subject, o.predicate, e.id if apiece else e.day, value if o.predicate == LIED_OF else None)      # and each lie called out in one day is its own
                if key in seen_obs or (not apiece and o.predicate != HAND_PREDICATE and last_read.get((pid, o.subject, o.predicate), UNKNOWN) == value):
                    continue
                seen_obs.add(key)
                last_read[pid, o.subject, o.predicate] = value
                if value == 0 and not isinstance(value, bool):
                    zero_held.add((pid, o.subject, o.predicate))
                # `e.id` is in the digest, so the per-person counter need only separate
                # two reads OF ONE EVENT; it spans the pass now and is still strictly
                # increasing, so no two ids collide.
                oc = Claim(H(w.world_seed, w.tick, pid, f"obs:{e.id}:{len(seen_obs)}"),
                           pid, o.subject, o.predicate, True if o.predicate == LIE_CALLED else value, w.tick, src, conf, "own",
                           e.day, doer=doer, touched=value if o.predicate == LIE_CALLED else None)      # ED-FA-0144: who takes a judgment back calls its first teller a liar, as `lie.called` has it
                # `U2`: see the deposit above
                if refracting:
                    oc = _refract(oc, p, channel, gain, fx=cfx)
                _deposit(p, oc, e)
                if o.predicate == f"{content_stem}:{ACCOUNT_KIND}" and o.subject in w.records:      # not one burned since, the same days
                    consulted.append((pid, w.records[o.subject]))
        # B11.73 (`08_FI_03` §3 act 1; FRES §7 (2); `19_LACUNA_conclusion_is_a_committed_assertion` R-19-04): THE CONCLUSION A WINNING `reconstruct` REACHED IS DEPOSITED
        # TO ITS MAKER ALONE -- one claim, `(the one the deed was done to, concluded:<deed kind>, doer)`, source `inferred` (`FOUND_CHANNEL`'s: known from the business, not
        # seen), at the confidence the deposit starts at (the maker is no witness of himself, so nothing refracts it). The act carries it (`payload[CONCLUDED_KEY]`, fixed
        # at CHOOSE from his OWN ledger: `person_q.conclusion_cites`), so this reads the act and never his live ledger, and the roll states nothing wrong (K-37): the doer is
        # whoever his ledger named at the act. WHAT IT SHOWS IS `rosters.yaml: finding_terms`' BY BAND, the one table: a band that lists the hand (`HAND_TERM`) names the doer,
        # `Partial` lists none and the claim is the deed alone (value `True`, the trail's own `Partial` shape), and a band with no row -- `Failure` emits `finding.none`, an
        # arm-`off` fold carries no degree -- deposits nothing. The exact-triple guard is the found deposit's: a conclusion he already holds is not stored twice.
        if e.kind == CONCLUSION_KIND and only is None and pid == actor and e.degree in FINDING_TERMS:
            _pay = getattr(self.act_of.get(e.id), "payload", None)
            _concl = _pay.get(CONCLUDED_KEY) if isinstance(_pay, dict) else None
            if _concl is not None:
                _to, _kind, _hand = _concl
                _said = _hand if HAND_TERM in FINDING_TERMS[e.degree] else True
                _pred = f"{CONCLUDED_STEM}:{_kind}"
                if not _holds_live(w, p, _to, _pred, _said):
                    _deposit(p, Claim(H(w.world_seed, w.tick, pid, f"concluded:{e.id}"), pid, _to, _pred, _said, w.tick,
                                      CHANNEL_CLAIM_SOURCE[FOUND_CHANNEL], conf, "own", e.day, doer=None), e)
        # `R8.1`. THE THIRD DEPOSIT: ONE `seen` CLAIM PER (WITNESS, EVENT), BESIDE THE TWO ABOVE.
        # Its value is `epistemic.Seen` -- `{stratum, marks, who, why}`, each `None` where the
        # admitting channels withhold it -- and its subject is the changed thing, else the RUNG,
        # which is what lets it raise Q2 for everyone standing there (`questions_for`'s
        # `c.subject in mine`). No verb token rides in it: that is the whole difference from the
        # event-kind claim, which still carries `e.kind` verbatim.
        # ⚠ NOT GATED BY `REQUIRES_STEMS`, AND IT SHOULD NOT BE ADDED THERE. That set closes what a
        # verb's `requires_typed:` cell may ASK, and `_require_known_stem` checks verb cells at
        # load, never a deposit; `seen` is declared in `rosters.yaml: observation_terms`, the row
        # `R8.3` names.
        _seen = None if (pid, e.id) in doubled else seen_by.get((pid, e.id))
        if _seen is not None:
            sc = Claim(H(w.world_seed, w.tick, pid, f"seen:{e.id}"),
                       pid, _seen[0], SEEN_PREDICATE, replace(_seen[1], stratum=None) if outside else _seen[1], w.tick, src, conf, "own",
                       e.day, doer=doer)   # `U2`: see the first deposit
            if refracting:
                sc = _refract(sc, p, channel, gain, prior_act, prior_weigh, cfx)
            _deposit(p, sc, e)
        # THE FOURTH DEPOSIT: THE CONTENT OF A DOCUMENT THIS WITNESS HAS COME TO HOLD (plan position
        # `15`). `(record, "content:<kind>", <subject_matter, frozen>)` -- `content_value` above:
        # the belief is what the document said when it reached this hand, and nothing done to the
        # Record later reaches back into a ledger. `src` like the deposits above -- the admitting
        # channel's source, `firsthand` for every new holder the tree reaches, and it
        # carries NO attribution: it says *this document says X*, never *the Duke wrote X* (r2 `02`
        # §A.9 -- the separation is what makes a forgery playable). The exact-triple guard is the
        # told channel's, for its reason: one belief is stored once.
        # B11 lane A (the duel chain's third link, [ASSUMPTION; medium; Jordan to correct; revert: `holder != pid`
        # alone]): AND TO A WITNESS THE DOCUMENT IS ADDRESSED TO (`person_q.addressed_to`, the one owner of the test) --
        # a challenge is put to the challenged's face (its cell asks him present, `with`), so he learns what it says
        # as its maker does, while the Record stays in the maker's hand (no mint into the addressee's, ED-IN-0292 (1)
        # stands). An addressee who did not witness the making learns nothing here.
        # B21.18 (A-21): AND TO EVERY WITNESS OF A PROCLAIMED MINT (`addressee_reads`' first branch) -- a decree's terms reach
        # whoever learns it was made, by whatever channel admitted him (the chronicle's `told_by` witness learns them with
        # the news, at that source); a covenant's do not (its verb is not listed).
        for holder, rec in ((newly_held.get(e.id) or {}) if only is None else {}).values():
            if holder != pid and not addressee_reads(rec, pid, made_by.get(rec.id)) and taken.get((pid, e.id)) != rec.id and not (actor == pid and (e.id, rec.id) in drafted):
                continue
            pred = f"{content_stem}:{rec.kind}"
            said = content_value(as_read(p, rec.subject_matter))
            if any(c.value == said for c in _filed(p.ledger).cell(rec.id, pred)):
                continue
            dc = Claim(H(w.world_seed, w.tick, pid, f"content:{e.id}:{rec.id}"),
                       pid, rec.id, pred, said, w.tick, src, conf,
                       "own", e.day, doer=doer)   # `U2`: see the first deposit
            if refracting:
                dc = _refract(dc, p, channel, gain, fx=cfx)
            _deposit(p, dc, e)
            # ORDERS `mend`: the man ordered there is told which work is worn, as the giver holds it, with the giver as teller (`mend_news`, above) -- else `restore` is never offered him.
            giver, worn = mend_news.get(rec.id, (None, ()))
            if pid != giver and addressed_to(rec.subject_matter, pid):
                for i, c in enumerate(worn):
                    chain = tuple(c.chain) + (giver,)
                    if any(h.subject == c.subject and h.predicate == c.predicate and h.value == c.value and (not h.chain or h.chain[0] == chain[0]) for h in p.ledger):
                        continue
                    mc = Claim(H(w.world_seed, w.tick, pid, f"mend:{e.id}:{rec.id}:{i}"), pid, c.subject, c.predicate, c.value, w.tick,
                               "told_by", c.confidence, "own", e.day, chain=chain, touched=c.touched, as_of=c.seen_at)
                    if refracting:
                        mc = _refract(mc, p, channel, gain, fx=cfx)
                    if regime:
                        mc = _credit(w, mc, pid, giver, regime, conf)
                    _deposit(p, mc, e)
        # v12 B25.05: THE HOLDER OF A NEGLECTED PETITION, WITNESSING ITS FIRST STAGE RIPEN, TAKES `(addressee, petition.ignored, True)` -- a deed of the
        # addressee (`neglected`, above), at this channel's source, so neglect is remembered as a deed is and fades as no stored value does.
        if neglected.get(e.id, (None,))[0] == pid and only is None:
            ic = Claim(H(w.world_seed, w.tick, pid, f"ignored:{e.id}"), pid, neglected[e.id][1], world_q.PETITION_IGNORED_KIND, True,
                       w.tick, src, conf, "own", e.day)
            if refracting:
                ic = _refract(ic, p, channel, gain, fx=cfx)
            _deposit(p, ic, e)
        # THE TOLD CHANNEL -- `claim_sources`' `told_by`, WHICH NOTHING WROTE.
        #
        # ⚠ WHAT WAS TOLD, NOT MERELY THAT A TELLING HAPPENED. The event-kind deposit above
        # gives a witness `(subject, "news.told", True)` -- they learn a telling OCCURRED. The
        # content of the telling is this channel's `told_by` claim; `tell` is the one verb whose
        # entire purpose is transmission.
        #
        # ⚠ THIS IS A WITNESS RULE AND NOT AN EFFECT, AND THE REASON IS `CLAUDE.md` §8. An
        # effect body would have to recompute WHO HEARD IT, and the fan is this barrier's --
        # `observers_for` with the mode. A second owner of the observer set is exactly the
        # divergence `04 §A.2` gives this step the ledger for. `tell` keeps `writes: []`,
        # correctly: a telling changes no cell in the world, it changes what people hold.
        #
        # ⚠ THE TELLER'S EXCLUSION (`pid != _act.actor`) IS LOAD-BEARING. `_held` is the `Said`
        # fixed at CHOOSE, and at `Partial` the dedup compares the lossy copy, so the teller can pass
        # the guard and must be excluded here; it also skips the ledger scan for the common case.
        #
        # ⚠ CONFIDENCE IS THE TELLER'S OWN, THEN REFRACTED (v9 IN-15): the hearer's copy starts at
        # what the teller held and `_refract` lowers it by the channel the hearer heard the speech
        # through and by what they already held firsthand -- at `refraction_gain` 0, and
        # `regime_gain` 0 or `c` 0, it is the teller's own exactly. The hop itself is still graded at READ
        # (`teller_weight`), never here. The text below is why the start point is the teller's own:
        # Nothing in the chain states how much a hearing costs a belief, and
        # `probes.py` builds every hand-written `told_by` claim at full confidence (`:380`,
        # `:568`, `:650`, `:861`) -- so precedent carries it and inventing a ladder here would
        # author a number the design has not. The DEGREE already decides the thing the design
        # DOES state: `Failure` emits `news.untold`, which is not this kind, so a failed
        # telling transmits nothing.
        #
        # ⚠ AND A LEDGER-DERIVED PREDICATE IS STILL NEVER DEPOSITED, for the reason the
        # observation block gives one screen up: `claim.held` answers from ledger MEMBERSHIP,
        # so storing it makes its own content true.
        _act = self.act_of.get(e.id)
        # B24.24 (FI_05_B E-3): ONE LOOP OVER WHAT THE ACT PASSES ON -- the `Said` a telling carries (fixed at CHOOSE) and each claim a citation carries; `_told_items` owns
        # which Events and which items, and nothing below it changes: each lands through the same guard, refraction and credit.
        if _act is not None and pid != _act.actor and only is None:
            if e.id not in told:                  # what an Event's telling passes on is the Event's, not the hearer's: read once for the fan
                told[e.id] = _told_items(w, e, _act, conf)
            _passed = told[e.id]
            if e.kind == ARGUED_KIND and (masked or not _takes_the_point(e, pid)):     # `masked`: he half noticed it and saw no hand, so he has nobody to have it from
                _passed = _passed[len(_argued_point(w, _act, conf)):]             # the argued point is `_told_items`' first; what was cited is still heard
            elif e.kind == LOST_KIND and _takes_the_point(e, pid):
                _passed += _argued_point(w, _act, conf)     # a rally lost on the whole still carried this man
            if _doubted(w, _act, pid):
                _passed = tuple(x._replace(confidence=round(x.confidence * w.fixtures.get("hint_doubts"))) for x in _passed)
        else:
            _passed = ()
        for _i, _held in enumerate(_passed):
            # The claim ids mint from the telling's id; the first item keeps it exactly, and a later one (a second citation) takes its place as a suffix, so no two
            # claims an act passes on share an id (`cites` names them by id).
            _tid = f"told:{e.id}" + (f":{_i}" if _i else "")
            _held_stem = str(_held.predicate).partition(":")[0]
            # FORGERIES: nor does he take back by word of mouth what he knows a forged paper said
            if _held.chain and (_false := doubted(p.ledger)) and any(rests_on_paper(_held, word) for c in p.ledger if c.subject in _false for word in claim_words(c)):
                continue
            if _held_stem not in LEDGER_DERIVED_STEMS:
                # PLAN POSITION `15b` (r2 `02` §A.10, `ED-IN-0222`). WHAT LANDS IN THE HEARER'S
                # LEDGER IS `_told_value`'s RETURN, NOT `_held.value` DIRECTLY -- verbatim at
                # every band but `Partial`, lossy by exactly one mechanism there. Computed here,
                # per (event, hearer), because the selection is keyed on `pid` (§A.10.4); `_held`
                # itself stays the teller's own, untouched, for the dedup guard below to compare
                # PREDICATE and SUBJECT against (those two never drift, §A.10.3) while comparing
                # VALUE against what is actually about to be deposited.
                # `_told_hash`/`_held_stem` are handed down rather than recomputed inside
                # `_told_value` -- the same hash mints the Claim id below and the same stem was
                # already derived for the `LEDGER_DERIVED_STEMS` guard above.
                # ⚠ COMPUTED ONLY AT `Partial`: `_told_value` never touches the hash outside
                # `Partial` (its first line: `if e.degree != "Partial": return held.value`), and the
                # dedup guard below drops most tellings regardless of degree, so computing it for
                # every degree would pay a blake2b digest per telling for nothing. Deferred to the
                # Claim-id site below for any degree that is not `Partial`.
                _told_hash = (H(w.world_seed, w.tick, pid, _tid)
                              if e.degree == "Partial" else None)
                _told_val = _told_value(w, pid, e, _held, _told_hash, _held_stem)
                # ⚠⚠ **A TELLING THAT TELLS SOMEBODY WHAT THEY ALREADY SAW DEPOSITS
                # NOTHING, AND WITHOUT THIS LINE THE CHANNEL IS ALMOST ENTIRELY THAT.**
                # A claim the hearer ALREADY HELD FIRSTHAND is one belief stored twice, which is the
                # defect the observation block forbids in those words one screen up, and it
                # consumes a `ledger_cap` slot the eviction then takes from somebody else. Where
                # all persons share ONE rung (`corpus_run.build_at`), under `all_five` every
                # observer already witnessed everything the teller witnessed and there is no
                # asymmetry left to transmit.
                # ⚠ EXACT TRIPLE, NOT `(subject, predicate)`. A hearer who holds a
                # DIFFERENT value for the same cell is being contradicted, and that is
                # the epistemic layer working -- `agreement` pairs precisely those. Only
                # a claim a reader could not tell apart is suppressed -- and at `Partial`
                # "a claim a reader could not tell apart" means the LOSSY value, since that
                # is what this deposit is about to assert.
                # ⚠⚠ `T5` (`ED-IN-0282`): THE GUARD SKIPS ONLY A CLAIM THE HEARER HOLDS ON THE SAME
                # ORIGIN. A held copy with an EMPTY chain (firsthand, seen, inferred -- anything not
                # told) always skips. A held
                # TOLD copy skips only when its `chain[0]` is the incoming claim's, because one
                # origin heard by two routes is one witness (`LedgerReader._support` counts an
                # origin once per value anyway, so a second copy of an EQUAL or LONGER chain would
                # only cost a `ledger_cap` slot). ⚠ NOT TRUE OF A SHORTER ONE: a direct copy `(O,)`
                # arriving after a held two-hop copy `(O, X)` of the same origin is skipped here,
                # though `_support` takes the per-origin MAX weight and the direct copy weighs more.
                # Dormant at the shipped defaults, where no two-hop copy forms. A told copy from a
                # DIFFERENT origin does not skip: the second claim is how
                # two independent tellers come to outweigh one. The incoming chain is
                # `_held.chain + (_act.actor,)`, so its origin is `_held.chain[0]`, else the teller.
                _origin = _held.chain[0] if _held.chain else _act.actor
                # LIES: BUT WHAT ONE IS TOLD OF A WRONG OF ONE'S OWN IS KEPT, THOUGH ONE KNEW IT: that they know of it, and who told (`person_q.asked_to_account`).
                _mine = is_offence(_held)
                if not any(c.value == _told_val and c.touched == _held.touched
                           and (not c.chain and not (_mine and c.doer == pid) or c.chain and c.chain[0] == _origin)
                           and not (c.predicate in BESIEGED_KINDS and c.when < w.tick) for c in _filed(p.ledger).cell(_held.subject, _held.predicate)):      # an old siege's word does not stand for a new one
                    # ⚠ NO SECOND DEDUP SET HERE: `World.write` applies synchronously
                    # (`world.py:408`), so a deposit made earlier in this barrier is ALREADY in
                    # `p.ledger` and the exact-triple guard above catches it. A set mirroring
                    # `seen_obs_by_pid` would only add cover for a DIFFERENT-VALUED retelling of one
                    # `(subject, predicate)` inside one barrier, and two guards where one observes the
                    # failure is the defect §0.1 pt 2 names.
                    # `RULINGS.yaml` CAT-3 -- store the teller, "one argument, not a lookup":
                    # `_act.actor` is already in scope. `T3b` (`ED-IN-0282`): the argument is the
                    # CHAIN, `Claim.chain`, `state/carriers.py` -- the teller's own chain, which
                    # `said_of` copied onto the Act at CHOOSE, then the teller; `Claim.teller` is
                    # its last element, derived. A KEYWORD, never a positional: `chain` sits where
                    # the removed `teller` field did, so a stray string in that slot would be
                    # read as a chain of one-character hops.
                    # `G6` (`H-197`): the circle line -- `_circle_of` owns it.
                    _circle = _circle_of(w, _act, privacy)
                    tc = Claim(_told_hash or H(w.world_seed, w.tick, pid, _tid),
                               pid, _held.subject, _held.predicate, _told_val, w.tick,
                               "told_by", _held.confidence, _circle or "own", e.day,
                               chain=_held.chain + (_act.actor,), touched=_held.touched, as_of=_held.as_of)
                    if hearing:
                        tc = _refract(tc, p, channel, gain, fx=cfx)
                    # v11 CR-79 (`H-275`): the credit term, after refraction and whether or not it
                    # refracted (the two gains revert independently). `_act.actor` is the teller,
                    # `tc.chain[-1]`; never `pid`, which the guard above excludes. ⚠ `04:178`'s
                    # `may read` cell does not list a person's `conviction`: CONVENTION (top of file).
                    if regime:
                        tc = _credit(w, tc, pid, _act.actor, regime, conf)
                    _deposit(p, tc, e)
                    # B11.22 (`08_FI_06` edit 3): A DEED TOLD WITH ITS HAND DEPOSITS THE HAND -- one told `seen` claim on the same subject, `when`, `lap`,
                    # source and CHAIN as the deed claim just deposited, which is the key `person_q.deed_doer` pairs a told deed on (`_seen_index`'s fifth
                    # index); through the same guard, refraction and credit. At `Partial` the copy withholds `who` (`_told_pairing`), so a garbled report
                    # says that it happened and not who. `_held.pairing` is carried only by a `Said` `said_of` made at `told_pairing` `on`.
                    _pairing = getattr(_held, "pairing", None)
                    if _pairing is not None:
                        _pv = _told_pairing(e, _pairing)
                        # v17 M.C: skipped only for the copy it would be, one of this very telling's day and chain. A deed told on another day needs its own sighting to be paired
                        # with; an equal one of an earlier telling left it with no doer.
                        if not any(c.subject == _held.subject and c.predicate == SEEN_PREDICATE and c.value == _pv
                                   and (c.when, c.lap, c.chain) == (w.tick, e.day, _held.chain + (_act.actor,)) for c in p.ledger):
                            pc = Claim(H(w.world_seed, w.tick, pid, f"{_tid}:seen"),
                                       pid, _held.subject, SEEN_PREDICATE, _pv, w.tick,
                                       "told_by", _held.confidence, _circle or "own", e.day,
                                       chain=_held.chain + (_act.actor,))
                            if hearing:
                                pc = _refract(pc, p, channel, gain, fx=cfx)
                            if regime:
                                pc = _credit(w, pc, pid, _act.actor, regime, conf)
                            _deposit(p, pc, e)
                # B21.18 (A-21; the entry's ASSUMPTION, read here: this branch passes the one `Said` and no content beside
                # it): A TELLING ABOUT A PROCLAIMED DOCUMENT CARRIES ITS TERMS -- a second told claim on the same telling,
                # `(record, "content:<kind>", <subject_matter, frozen>)` read off the Record as the fourth deposit reads it,
                # with the first claim's chain, confidence, circle, refraction and credit, under the fourth deposit's
                # exact-triple guard. Not for a telling OF the terms (the first claim is that), nor for `read_to_addressee`'s
                # kinds (a challenge is put to a man's face, not told).
                _rec = w.records.get(_held.subject) if isinstance(_held.subject, str) else None
                if (_rec is not None and _rec.subject_matter is not None and _held_stem != content_stem
                        and _rec.kind in PROCLAIMED and proclaimed(_rec, world_q.minting_verb(w, _rec.id))):
                    _pred, _terms = f"{content_stem}:{_rec.kind}", content_value(_rec.subject_matter)
                    if not any(c.subject == _rec.id and c.predicate == _pred and c.value == _terms for c in p.ledger):
                        dc = Claim(H(w.world_seed, w.tick, pid, f"told_content:{e.id}:{_rec.id}"),
                                   pid, _rec.id, _pred, _terms, w.tick, "told_by", _held.confidence,
                                   _circle_of(w, _act, privacy) or "own", e.day, chain=_held.chain + (_act.actor,))
                        if hearing:
                            dc = _refract(dc, p, channel, gain, fx=cfx)
                        if regime:
                            dc = _credit(w, dc, pid, _act.actor, regime, conf)
                        _deposit(p, dc, e)
        # v12 B26.07 (`14_VERBS_MATERIAL_D` §2): A PERSON WHO CAME TO HOLD AN ACCOUNT LEARNS WHAT IT SAYS WITH ITS WRITER ON THE CHAIN -- the told
        # channel's case for a paper. The fourth deposit above gave him `content:account` with no attribution, by design; this is the `Said` the
        # paper carries, as a `told_by` claim whose chain is the paper's own (`_account_of` closed it with the writer), read off the Record and never
        # off the act store, through the told channel's guard (one origin is one witness), refraction and credit (the teller is the writer, the
        # chain's last hop). The writer himself, holding his own paper, learns nothing from it. Read as written: no second lossy copy.
        # LITERATURE (ED-IN-0653): each thing a longer writing says is read so (`person_q.paper_words`), and whoever consults one where it is kept reads it as whoever comes to hold it does.
        for holder, rec in (*(newly_held.get(e.id) or {}).values(), *consulted) if only is None else ():
            # v19 PLEA: and a petition's addressee, reading it, is told the wrong it carries
            _reads = holder == pid and rec.kind == ACCOUNT_KIND or rec.kind == world_q.PETITION_RECORD_KIND and addressee_reads(rec, pid, made_by.get(rec.id))
            if not _reads or rec.id in doubted(p.ledger):      # FORGERIES: nobody is taken in by a paper they know to be forged
                continue
            fresh = []
            for i, _said in enumerate(paper_words(as_read(p, rec.subject_matter))):
                _chain = _said.chain
                if _chain[-1] == pid or str(_said.predicate).partition(":")[0] in LEDGER_DERIVED_STEMS:
                    continue
                if any(c.subject == _said.subject and c.predicate == _said.predicate and c.value == _said.value and c.touched == _said.touched
                       and (not c.chain or c.chain[0] == _chain[0]) for c in p.ledger):
                    continue
                fresh.append((i, _said))
            if not fresh:
                continue
            if world_q.forged(w, rec.id):      # FORGERIES: its maker learns nothing by it, and a reader may see through it
                if world_q.issuer_of(w, rec.id) == pid:
                    continue
                if sees_the_forgery(w, pid, rec.id, fresh[0][1]):
                    _deposit(p, Claim(H(w.world_seed, w.tick, pid, f"forged:{rec.id}"), pid, rec.id, FORGED_KIND, True, w.tick, src, conf, "own", e.day), e)
                    giver = getattr(self.act_of.get(e.id), "actor", None)
                    if giver not in (None, pid):      # and holds it against whoever put it in his hand: he supposes it was made for him
                        _deposit(p, Claim(H(w.world_seed, w.tick, pid, f"forger:{rec.id}"), pid, giver, FORGED_KIND, True, w.tick, src, conf, "own", e.day, touched=pid), e)
                    continue
            if rec.kind == ACCOUNT_KIND and (giver := getattr(self.act_of.get(e.id), "actor", None)) not in (None, pid) and distrusts(p, giver, w.fixtures):
                continue                    # FORGERIES: nor is a paper believed from a hand he gives no credit
            for i, _said in fresh:
                ac = Claim(H(w.world_seed, w.tick, pid, f"account:{e.id}:{rec.id}" + (f":{i}" if i else "")), pid, _said.subject, _said.predicate, _said.value, w.tick,
                           "told_by", _said.confidence, "own", e.day, chain=_said.chain, touched=_said.touched, as_of=_said.as_of)
                if shown_false(p, ac):
                    continue                # LIES (KNOW-035): a figure he knows better than the paper is a slip of the pen, as one garbled in speech is
                if refracting:
                    ac = _refract(ac, p, channel, gain, fx=cfx)
                if regime:
                    ac = _credit(w, ac, pid, _said.chain[-1], regime, conf)
                _deposit(p, ac, e)
    # B24p.22: A DEPOSIT BESIDE THE FAN'S AND THE FINDER'S -- WHAT A SITTING SHOWED, INTO THE OWN LEDGER OF EACH PERSON IN ITS ROOM (V2 p2 §J). One sitting is read once, off the first of
    # the Events its act emitted (each carries the same `ending`); `_sitting_claims` owns what is deposited and to whom, and nothing here reads a true attribute.
    # After the fan, as the purview append and the found deposit are, so every deposit the fan makes lands in the order it did; the cap applies as to any deposit.
    sat: set = set()
    for e in events:
        if e.ending and e.causes[0] not in sat:
            sat.add(e.causes[0])
            for p, c in _sitting_claims(self, w, e, conf):
                _deposit(p, c, e)
    # v9 FI-03 (`ED-FI-0002`): THE SIXTH DEPOSIT -- WHAT A FINDING UNCOVERED, INTO THE FINDER'S OWN LEDGER.
    # RESOLVE's per-act bookkeeping asked the `inquiry` role what each Event uncovered and kept the answer
    # on the driver (`self.findings`, `seam.find_trail`); here the finder comes to hold what a WITNESS of
    # each uncovered act would have held, through the same deposit shapes, masked to the terms the band
    # shows (`_found_claims`). After the fan, IN-22's purview append's precedent for a deposit outside the
    # channel fan, so every fan deposit lands in the order it did. `causes=[finding, trail]`: the causal
    # walk runs response -> claim -> finding -> the covert act, the arc ED-FI-0002 asks for.
    # ⚠ LAYER 1 (`04` §A.2): see `seam/wrappers/fieldwork.py`. An empty `self.findings` -- every lap
    # with no graded finding of a covert trail -- deposits nothing, so this block is inert.
    if self.findings:
        for e in events:
            for p, f, c in _found_claims(self, w, e, claim_rule, conf, mode, gain, cfx):
                _deposit(p, c, e, also=(f.id,))
    # B12c.10 (`IS-B3-SE-06`): THE SEVENTH DEPOSIT -- THE HIDDEN PLACES A SEARCH NAMED, INTO THE FINDER'S OWN LEDGER, after the found deposit and for the same reason. With no hidden place
    # authored (`World.hidden_places` empty, the control) `found_places` answers `None` at its first test and nothing is deposited.
    if w.hidden_places:
        for e in events:
            for p, c in _found_place_claims(self, w, e, conf):
                _deposit(p, c, e, found=True)
    # B28.06 (S1-D §3; C3-C7, D-48's precedent): A CHALLENGE NOBODY ACCEPTED READS AS DECLINED WHEN A STAGE OF ITS RECORD RIPENS. For each `term.matured` on a
    # `challenge` Record that `world_q.challenge_declined_by` reads declined (served at least `challenge_answer_ticks` ago, no answer of his), every person whose OWN
    # ledger holds a claim of the challenge takes `(the challenged, challenge.declined, True)` -- a deed of the challenged, judged at its `deed:` cells -- at
    # `confidence_default` scaled by the challenge's `force` (its band's ladder ordinal over the top band's; full for an undrawn one). After the fan, the
    # finding's and the sitting's precedent for a deposit outside the channel fan; the source is the document channel's (`witness_channels.claim_source`), the
    # news of a paper, and the challenged's own copy is of his own doing (`doer`). Once per Record per call (two stages ripening at one tick read it once).
    read_declined: set = set()
    for e in events:
        rec = (next((w.records[c.subject] for c in e.changes if c.subject in w.records), None)
               if e.kind == world_q.STAGE_MATURED_KIND else None)
        if rec is None or rec.id in read_declined:
            continue
        read_declined.add(rec.id)
        # v16 R04.c3 B28.33 (CR-61's citation clause): A CITATION SERVED ON ITS PARTY AND UNANSWERED LAPSES IN SIGHT -- the same deposit, of `citation.lapsed`
        # (`world_q.citation_lapsed_by`, the challenge's reading on a citation), to every holder of a claim of it.
        challenged, kind, tag = world_q.challenge_declined_by(w, rec.id), world_q.CHALLENGE_DECLINED_KIND, "declined"
        if challenged is None:
            challenged, kind, tag = world_q.citation_lapsed_by(w, rec.id), world_q.CITATION_LAPSED_KIND, "lapsed"
        if challenged is None:
            continue
        force = rec.subject_matter.get(FORCE_KEY)
        held = conf if force is None else round(conf * _ORDINAL_OF[force] / DEGREE_ORDINAL[Degree.OVERWHELMING])
        for pid in sorted(w.persons):
            p = w.persons[pid]
            if not any(c.subject == rec.id for c in p.ledger):
                continue
            dc = Claim(H(w.world_seed, w.tick, pid, f"{tag}:{e.id}"), pid, challenged, kind, True, w.tick,
                       CHANNEL_CLAIM_SOURCE[DELIVERY_CHANNEL], held, "own", e.day, doer=pid if pid == challenged else None)
            _deposit(p, dc, e)
            if kind == world_q.CHALLENGE_DECLINED_KIND:     # v19 DUELS (DUEL-009): and WHICH call-out is over, so another to the same man still stands
                _deposit(p, replace(dc, id=H(w.world_seed, w.tick, pid, f"over:{e.id}:{rec.id}"), subject=rec.id, predicate=CHALLENGE_OVER), e)
    # LETTERS: WHOEVER WRITES TO SOMEBODY THEY TOOK TO BE WITH THEM HAS FOUND THAT THEY ARE NOT, as one refused a word with them does (above).
    for e in events:
        act = causing_act(w, e)
        if act is not None and act.verb in WRITTEN_TELLINGS and act.form in LETTERS and act.actor in w.persons and act.sent_to in present_persons(w.persons[act.actor].ledger, act.actor) and (here := world_q.event_place(w, e)) is not None:
            _deposit(w.persons[act.actor], Claim(H(w.world_seed, w.tick, act.actor, f"absent:{e.id}:{act.sent_to}"), act.actor, act.sent_to, ABSENT_PREDICATE, here, w.tick, CHANNEL_CLAIM_SOURCE[WITNESS_CHANNELS[0]], conf, "own", e.day, doer=act.actor), e)
    # AN OATH IS KNOWN TO WHOEVER IT IS SWORN TO, wherever they stand, and by who swore it: it is how a lord knows whom he may order (`person_q.commanded_read`). He takes the two claims an oath is, who swore and
    # the oath itself, where the fan left him without: one sworn in writing when the letter reaches him, any other in the stretch it was sworn in. [ASSUMPTION; Jordan to correct: that he is there, or hears of it at once]
    sworn = [(h.subject, e, t) for e in events if e.kind in DUTY_OATHS for c in e.changes if (t := edge_named(w, c.subject)) is not None and t.kind == "oblige" and (h := hold_force(w, t.object)) is not None]
    sworn = [(pid, e, t) for pid, e, t in sworn if getattr(causing_act(w, e), "sent_to", None) != pid]
    sworn += [(pid, e, t) for pid, e, _ch in fan if e.kind in DUTY_OATHS and getattr(causing_act(w, e), "sent_to", None) == pid
              for c in e.changes if (t := edge_named(w, c.subject)) is not None and t.kind == "oblige" and (h := hold_force(w, t.object)) is not None and h.subject == pid]
    for pid, e, t in sworn:
        p = w.persons.get(pid)
        for about in (anchor_of(w, e), t.id) if p is not None and pid != t.subject else ():      # a covered swearer by his cover
            if about is not None and not any(c.subject == about and c.predicate == e.kind and not c.chain and (c.when, c.lap) == (w.tick, e.day) for c in p.ledger):
                _deposit(p, Claim(H(w.world_seed, w.tick, pid, f"sworn:{e.id}:{about}"), pid, about, e.kind, True, w.tick, CHANNEL_CLAIM_SOURCE[SEAT_CHANNEL], conf, "own", e.day), e)
    # ED-FA-0059: AN ORDER RUN OUT UNANSWERED IS WITHHELD IN THE EYES OF WHO GAVE IT (`world_q.order_ignored_by`) -- a claim in his ledger alone, so `person_q.suspicions` counts silence as it
    # counts an open refusal, and nobody else learns of it. Once per writ: he holds no such claim already. [ASSUMPTION; medium; Jordan to correct; revert: drop this block.]
    for e in (x for x in events if x.kind == world_q.STAGE_MATURED_KIND):
        for c in e.changes:
            found = world_q.order_ignored_by(w, c.subject)
            p = w.persons.get(found[0]) if found else None
            if p is None or any(x.subject == c.subject and x.predicate == COMPLIANCE_WITHHELD for x in p.ledger):
                continue
            _deposit(p, Claim(H(w.world_seed, w.tick, p.id, f"silent:{e.id}:{c.subject}"), p.id, c.subject, COMPLIANCE_WITHHELD, True, w.tick,
                              CHANNEL_CLAIM_SOURCE[DELIVERY_CHANNEL], conf, "own", e.day), e)
    # ORDERS `hold`: A SEASON ON, THE MAN TOLD TO HOLD A PLACE IS STILL SEEN THERE, and who sent him learns it. Once per writ. A man gone by then is told of by nothing here (lapse is the second landing).
    for rid, rec in sorted((rid, rec) for rid, rec in w.records.items() if rec.kind == "dispensation" and rec.subject_matter.get("order") == "hold"):
        if self.lap or world_q.made_at(w, rid) != w.tick - 1:      # judged once, at the first stretch of the next season
            continue
        issuer, to = world_q.issuer_of(w, rid), addressees_of(rec.subject_matter)
        man = to[0] if to else None
        p = w.persons.get(issuer)
        if p is None or man not in w.persons or world_q.place_of(w, man) != rec.subject_matter.get("at") or any(x.subject == rid and x.predicate == ORDER_HELD for x in p.ledger):
            continue
        if not any(x.subject == rid and content_kind(x) == rec.kind for x in w.persons[man].ledger):     # the order never reached him: standing there is not holding it
            continue
        if any(x.subject == rid and x.doer == man and x.predicate == COMPLIANCE_WITHHELD for x in w.persons[man].ledger):     # he refused it: standing there is not holding it
            continue
        if world_q.yielded_against(w, man, rec):      # nor is standing in a town they yielded (ED-SE-0123)
            continue
        _deposit(p, Claim(H(w.world_seed, w.tick, p.id, f"held:{rid}"), p.id, rid, ORDER_HELD, True, w.tick, CHANNEL_CLAIM_SOURCE[DELIVERY_CHANNEL], conf, "own"), w.first_event_naming(rid))
    w._in_parallel_map = False
    # v17 M.D2: A LETTER THAT FOUND NOBODY CAME BACK. Its writer learns of the one it was for that it lapsed, as one knows by a paper's business; of what became of him they are told only that he has died.
    for writer, e, sought, day in post.lapsed:
        p = w.persons[writer]
        _deposit(p, Claim(H(w.world_seed, w.tick, writer, f"lapsed:{e.id}:{sought}"), writer, sought, LETTER_LAPSED, True if sought in w.persons else "dead",      # CHO-054: and why
                          w.tick, CHANNEL_CLAIM_SOURCE[DELIVERY_CHANNEL], conf, "own", day), e)
    # FORGERIES: WHO LEARNS THAT A PAPER IS FORGED GIVES UP WHAT THEY BELIEVED ON ITS WORD, and blames whoever they saw put it in their hands. What they did on the strength of it stays done.
    for pid, papers in learned.items():
        p = w.persons[pid]
        for rid, e in papers:
            words = paper_words(as_read(p, w.records[rid].subject_matter)) if rid in w.records else ()
            fooled = [c for c in p.ledger if c.chain and any(rests_on_paper(c, word) for word in words)]
            for c in fooled:
                w.write("claim_ledger", token, lambda c=c: p.ledger.remove(c), record_kind="Person", fieldname="claim_ledger", driver="Event")
            giver = next((c.value.who for c in reversed(p.ledger) if c.subject == rid and c.predicate == SEEN_PREDICATE and c.value.who not in (None, pid)), None) if fooled else None
            if giver in w.persons and not any((c.subject, c.predicate, c.touched) == (giver, FORGED_KIND, pid) for c in p.ledger):
                _deposit(p, Claim(H(w.world_seed, w.tick, pid, f"forger:{rid}"), pid, giver, FORGED_KIND, True, w.tick, CHANNEL_CLAIM_SOURCE[FOUND_CHANNEL], conf, "own", e.day, touched=pid), e)
    # THE CAP, ONCE PER PERSON, AFTER EVERY DEPOSIT OF THE STEP (`forget`): this season's claims rank with the tied, so a day's news is
    # never dropped for arriving late in the step, and the cost of reading what is kept is paid once.
    for _pid, p in sorted(w.persons.items()):
        if len(p.ledger) > cap:
            forget(w, token, p, cap, cited)
    # S9.3/S28: WITNESS NEVER TOUCHES A BELIEF. Nothing above writes `pursuits` -- its row
    # admits RES only, so a WITNESS attempt would raise rather than be caught by inspection.
    TRACE.step("WITNESS", "leave")
    return deposits

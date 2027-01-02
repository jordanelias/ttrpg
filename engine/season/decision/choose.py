"""`decision/` -- the `choose` member of `04_CODE_ARCHITECTURE.md` §A.2 (the `decision/` row).

`make_chooser` and everything it resolves by BARE NAME: `pack_scenes` (with
`_payload_of`). `align` (from `data/verbs.py`), `stance_toward` (from `queries/person_q.py`) and
`project` (from `options.py`) are imported here, so `from .choose import align, project` still
resolves.

⚠ **THE BARE-NAME CLUSTER IS WHY THESE ARE ONE FILE, AND IT IS NOT A STYLE CHOICE.** Two names
are read bare inside a body and rebound from OUTSIDE as module
attributes -- `pack_scenes` (by `make_chooser`) and `belief_contradicts` (by `opening_set`). A
bare name resolves in ITS OWN module's globals, so a rebind reaches it only if it targets the
module the reader lives in: `PS.pack_scenes = spy` in the degree-sweep arms reaches
`make_chooser` only because both live here, and a rebind aimed at the wrong namespace reports
every branch identical -- a fabricated null, which `CLAUDE.md` §0.1 pt 4 calls the worse of the
two directions. The rebind sites name `decision.choose` and `decision.options` directly for this
reason; see `__init__.py`.

⚠ **`ALIGNMENT` IS NOT BOUND HERE OR IN `options.py`: ITS ONE BINDING IS `data.verbs.ALIGNMENT`**,
where `align` is defined (telling workplan T2). The `H-66` sweep rebinds it there and `choose`'s
score reaches it through `align`. A stale `decision.choose.ALIGNMENT` or
`decision.options.ALIGNMENT` read fails loudly rather than rebinding a copy nothing reads.

⚠ **`belief_contradicts` IS NOT RE-EXPORTED FROM `__init__.py`**: a rebound value re-exported is
a stale snapshot, and a reader who rebinds the package attribute would silently miss the reader.

AX-2 binds every file under `decision/`: no `World`, as an import, a name, an attribute or a
string. Enforced BY PATH over this directory (`04 §E.1`).
"""

from __future__ import annotations

import functools
import math

from bisect import bisect_right
from dataclasses import replace
from itertools import chain
from typing import Any, Callable, NamedTuple, Optional

from engine.dice_engine import fmath
from engine.dice_engine.dice_engine import DEGREE_LABEL, Degree
from engine.dice_engine.fmath import ltr_sum
from ..data import goals as goals_data
from ..data.days import DRAFT, LATER, MET, NO, ORDER, OWN, REPLY, SITTING, SMALL, TALK, WORK, WROTE, YES, after_work_on, day_after, first_free, span, take_days
from ..data.instruments import ALSO_KEY, INSTRUMENTS
from ..data.verbs import CLEARED_KIND, CLEARS_KEY, CONDEMNED_KIND, CONDEMNS_KEY
from ..data.requires import ISSUER_SEAT_KEY
from ..data.verbs import NO_DEFIANCE
from ..data.rosters import INVESTED, AMOUNT_SHARE_KEY, CHALLENGE_KIND, FACTION_BY_PROP, FORM_KEY, HEAD_SEAT, RUNG_KINDS, STANCE_MAX, collection_class, faction_prop_id
from ..data.pursuits import _AXES, to_axes   # the sorted axis order: a sum over the frozenset would add in PYTHONHASHSEED's order
from ..data.rosters import SCENE_PACKING_RULES, SEAT_ROW_BY_ID, require_member, require_use_site, roster, post_skills
from ..data.verbs import (
    CHOSEN_ANSWERS,
    CHOICE_RANGES, CITES_KEY, CONCLUDED_KEY, CONCLUDED_RANK_KEY, SEAT_CONTESTS, IN_CONFIDENCE_KEY, RECORD_SUBKINDS_BY_VERB, SAID_KEY, SAID_RANK_KEY, VERB_TABLE, VOCATION_SOURCED, act_key, align, align_choice, choice_values, opportunity_key,
    LIE_VERBS, counterparty_of, leans_as, PLEADER_KEY, prize_step, spends_form, DELIVERY_SOURCED, TERMS_DRAFTED,
)
from ..data.content import offences
from ..data.instruments import PEACE_LETTER
from ..data.rosters import ERRAND_SEP, FEELING_WORTH, HARM_GRADES, ORDER_HARMS, OWED_FOR, RELIEF_ACTS, SHOWN_KEY, UNKNOWN_HAND, held_by_right, one_bench
from ..data.rosters import GRAVE_ACTS, GRAVE_DUTIES, GRAVE_WEIGHS
from ..gaps import Forbidden, Unspecified
from ..data.matrix import Step
# `stance_toward` is the asker-first reader `queries/person_q.py` owns (`04 §C.3`: `decision/`
# imports `person_q` and `data/`); and `_stance_arm` calls it.
from ..queries import stake_q, want_q
from ..queries.want_q import PAPER_ASK
from ..queries.person_q import _houses, fear, how_dear, is_order, own_place, place_due, respect, seats_thought_of      # ED-FA-0172: an order weighed
from ..queries.person_q import (HIDES, believed_dead, posts_promised, promise_state, named_lately, listed_wrong, thought_to_hold, telling_costs, doubt_steps, whose_hand, wrong_known, faith_in, cause_against, crisis_weights, wrong_size, word_against, _lean, first_deed_on,
    believed_capability, cited_support, deed_align, ledger_weigh, recent_claims, refused_before, regard, stance_toward,
    named_station, office_factions, own_station,     # B21d.05: `duty_term`'s office and station readers
    foes_declared, heard_in, heard_to_belong, hidden_houses_of, house_joined, house_of, JOINED_KIND, ill_of_head,                      # v19 OWN DEED: `house_standing`
    SEATS_OF_FACTION, HOLD_CLOSE_KINDS, opening_kinds, LIE_AGAINST_KEY, LIE_GAIN_KEY, believed_holder_claim, heard_dead, holders_named, answers_had, sent_after, giver_named, giver_seen, gives_warning, warns,                  # v14 B49.03: who his own ledger names as holding a seat (`_stance_arm`'s Office subject)
    declined_post, grievance_against, known_persons, officers_named, order_read, present_persons, tied_to,                                             # ED-FA-0141: whom there is to put in a post
    DEED_TOUCHES, DONE_FOR_SELF, ambition_pull,                                              # ED-IN-0606: what a house's ambition adds
    heritage_regard, offer_weighed, promise_cost, beset, own_by, own_worth, last_use, orders_refused, COMPLIANCE_WITHHELD, regard_parts,                                       # v19 ASKED: what an offer's terms are worth to him
    COMPLIANCE_DEFERRED, REFUSING_ANSWERS, WRIT_ANSWERED_KINDS,       # B43.11: the kinds that ANSWER a writ (`ANSWER_VERBS`)
)
from ..data.states import state_line
from ..data.rosters import OCCASION_ANSWERS, is_nonneg_number, CAUSE_FACTIONS, COHORT_PREFIX, NEWCOMER_PREFIX, STAND_IN_PREFIX, SEAT_ROW_BY_ID, SERVES, THEIRS_WORTH, factions_compatible, stands_beside, is_faction_proposition, AMBITION_KINDS, DONE_TO_HOLDER, SUCCESSIONS, OWN_WORTH
from ..data.cast import MEMBER_BAND                                           # B21d.06: one valence step (`VALENCE_STEP`)
from ..data.requires import SHORTFALL_PREDICATE                                # B48.03: the shortfall claim `occasion_of`'s `needs: shortfall` row reads
from ..state.carriers import EFFORT, GRUDGED, PUT_OFF, Act, Candidate, Person, Question, Scene, Sensation, View, effort_of, fade_of, put_off
from ..trace_log import TRACE
# `project` is DEFINED in `options.py` (see this module's docstring) and imported here because
# `make_chooser`'s score calls it; `options` never imports this module.
# `seat_of` is `options.py`'s own G3 helper (`via=seat_of(...)`, below).
from .budget import Allowance, days_taken, first_reply
from .questions import assemble
from ..data.verbs import CHOICE_SOURCED
from ..data.verbs import ASKED_KIND, ASKED_SOURCE, ASKER_CLASS, KIND_VERB, TOPIC_OPERAND
from .options import _ATTEND_ORDER, _DRILL_ORDER, _HOLD_ORDER, _MUSTER_ORDER, VIOLENT_OPPONENT_VERBS, _opening_set, opening_set, project, seat_of, treasury_of
# `options.py`'s one reader of a `judgement` row, under public names here: a call, not a copy (B10.28; CR-93 premise correction 2).
from .options import _judgement_factor as judgement_factor, _judgement_rows as judgement_rows
# B21d.05: the war context's one reader (`duty_term`'s waiver of the price of `accept`), under a public name here, as the two above.
from .options import _war_context as war_context

STANCE_POLARITIES = roster("stance_polarities")
ODDS_WEIGHTINGS = roster("odds_weightings")
NPC_EFFORTS = roster("npc_efforts")
# B10.28: the use row that carries a person's own factor on the choice temperature (`rosters.yaml: tables.capability_uses`); a site
# renamed there refuses here at import, so `temper` cannot read no row and pass silently as 1.0.
CHOICE_TEMPER = require_use_site("choice_temper")


_STANCE_SCALE_LOW = 0.2   # [canonical: engine/season/data/fixtures.py §stance_scale (H-464): the gentlest swept value; 0 and STANCE_MAX are the arm's off and its control]


def stance_scalers(fx: "Fixtures") -> tuple:
    """`(g, share)`: THE TWO SCALERS A PERSON'S REGARD IS READ THROUGH, the one owner of both refusals (v14 B48.03, D-7: `stance_term` and `occasion_term` call it, so a
    later `stance_scale` retune rescales regard and occasion together, one quantity on one ladder).

      * `g`, `Fixtures.stance_gain` (v9 IN-25, H-202): the term is read at `1 + g`; a negative or NaN `g` raises (below 0 the term is damped towards nothing and below -1 its
        sign flips, which is G2's polarity and not this gain);
      * `share`, `stance_scale / STANCE_MAX` (B10.04, `U5a_CHAR_owed_amendments` §2, H-464): regard read as a share of `STANCE_MAX`, applied BEFORE either gain. At the control
        (`stance_scale == STANCE_MAX`) the quotient is `25 / 25 == 1.0` and `t * 1.0 == t` for every float, so the term is today's exactly. A `stance_scale` outside 0 and
        `[_STANCE_SCALE_LOW, STANCE_MAX]` (or NaN) raises."""
    g = fx.get("stance_gain")
    if not g >= 0:                   # `not >=`, so a NaN is refused too
        raise ValueError(f"stance_gain {g} is not >= 0: it would damp or invert §F2's stance "
                         f"term, and inverting it is G2's polarity, not this gain (H-202)")
    scale = fx.get("stance_scale")
    if not (scale == 0 or _STANCE_SCALE_LOW <= scale <= STANCE_MAX):    # `not (...)`, so a NaN is refused too
        raise ValueError(f"stance_scale {scale} is outside 0 and [{_STANCE_SCALE_LOW}, {STANCE_MAX}] (H-464): above the stance bound regard would outweigh itself, "
                         "and between 0 and the gentlest swept value no sweep reads it")
    return g, scale / STANCE_MAX


def stance_term(p: Person, c: Candidate, fx: "Fixtures", memo: Optional[dict] = None) -> float:
    """§F2's SECOND TERM, by `Fixtures.stance_polarity` (v9 IN-18 `G2`, `H-194`).

      * `legacy` (CONTROL; shipped until CR-16, which ships `declared`): `stance_toward(p, c.subject)` -- the pre-G2 term, verbatim.
      * `regard`: `regard(p, c.subject, fx)` with `+` on every row -- G1's regard and no polarity,
        the midpoint that separates what regard adds from what the sign adds.
      * `declared`: `regard(p, c.subject, fx)` times the row's `regard_sign` (B10.11; `+1`, `-1` or `0`), whose default
        is `-1` where the subject is the act's opponent (`options.subject_is_opponent`) and `+1` elsewhere (on oneself: `_stance_arm`): a grudge makes
        `fight` on its object score higher, where `legacy` scored it lower. With no cell authored the arms differ on
        contested rows and on acts on oneself only. `regard` is G1's, so its judged and told halves enter at their own gains
        (0.5 each, shipped).

    A Rung subject reads what the place is to them (`own_worth`) and, at live gains, the deed claims held about it
    (`transfer.made` on a changed rung, under `claim_subject_rule: both`) -- nobody holds stance
    about a rung. An OFFICE subject (a row declaring `referent_class: Office`) is regarded through the first
    holder his own ledger names (`holders_named`; v14 B49.03, `H-195`), and reads as the seat id where it names none. A Record row declaring `counterparty: to` (`accept`) regards its `to` operand (v14 B49.06); `stance_referent` owns both.

    `memo` caches `regard` per subject for one deliberation: it depends on the subject and `p`'s
    ledger alone, which do not change inside one `choose` call.

    THE GAIN (v9 IN-25, BOUND-STAKES, `H-202`): whatever the arm returns is read at `1 + g`, `g` the
    swept `Fixtures.stance_gain`. §F2 gives the term weight 1 and no gain, so `g` is the weight the
    term carries ABOVE §F2's, and `0` -- the CONTROL (`1` ships, H-202) -- returns the arm's value
    untouched. It scales the SIGNED term, so under `declared` a grudge pulls `fight` on its object
    up and `retain` of it down, both harder. A negative or NaN `g` raises: below 0 the term is damped
    towards nothing and below -1 its sign flips, which is G2's polarity and not this gain."""
    g, share = stance_scalers(fx)    # both refusals live there (v14 B48.03); the clamp to the bound is B10.10's (`stance_clamp`), inside `_stance_arm`, so `_stance_arm(...) * share` carries it
    t = _stance_arm(p, c, fx, memo) * share
    # v11 CR-87 (THE GRUDGE'S BOUND): on a VIOLENT row (`data/verbs.py::VIOLENT_VERBS`, off `rosters.yaml:
    # violent_prizes`) whose subject is its opponent, the term is read at `Fixtures hostile_stance_gain` in place of
    # `1 + g`, so a grudge's pull on violence is bounded apart from its pull on every other act; `declared`'s sign
    # (CR-16) is the arm's and is kept. `None` is the REVERT: `1 + g`, the same expression, exactly.
    h = fx.get("hostile_stance_gain")
    if h is not None and c.verb in VIOLENT_OPPONENT_VERBS:
        if not h >= 0:
            raise ValueError(f"hostile_stance_gain {h} is not >= 0: a negative weight would invert the "
                             "grudge's sign on a violent row, which is G2's polarity, not this bound (CR-87)")
        out = h * t
    else:
        out = (1.0 + g) * t          # at g == 0 this is 1.0 * t: exact for every float
    return out


#: v14 B48.02: THE VERBS `rosters.yaml: rosters.occasion_answers` NAMES, refused at import against the verb table (B48.03's `occasion_of` reads the roster).
_OCCASION_VERBS = {v for row in OCCASION_ANSWERS.values() for v in row["answered_by"]}
if _OCCASION_VERBS - set(VERB_TABLE):
    raise Unspecified(f"`rosters.occasion_answers` names {sorted(_OCCASION_VERBS - set(VERB_TABLE))!r}, which the verb table does not hold",
                      "rosters.yaml -- rosters.occasion_answers", needs="verb rows of `verb_table.yaml`", law="v14 B48.02 (D-5) -- an occasion is answered by verbs that exist")
#: v12 B21d.06: ONE VALENCE STEP, the unit an occasion's worth is read in -- the stance row's step (`data/cast.py::MEMBER_BAND`, its one owner, as
#: `person_q.grievance_against` reads it).
VALENCE_STEP = 0.0 - MEMBER_BAND


def _bounded(v: float, clamp: bool) -> float:
    """`v` held to `+-STANCE_MAX` at `Fixtures.stance_clamp`, else `v` itself (the control)."""
    return max(-STANCE_MAX, min(STANCE_MAX, v)) if clamp else v




def _holders_of(p: Person, seat: str, memo: Optional[dict]) -> tuple:
    """`holders_named` of `seat` off `p`'s own ledger, cached in `memo` under `("holders", seat)`."""
    if memo is None:
        return holders_named(p.ledger, seat)
    named = memo.get(("holders", seat))
    if named is None:
        named = memo[("holders", seat)] = holders_named(p.ledger, seat)
    return named


def _sender_of(p: Person, seat: str, fx: "Fixtures", memo: Optional[dict]) -> str:
    """WHO `p` BELIEVES HOLDS `seat`, THE SEAT THAT SENT HIM A WRIT (ED-FA-0059), or the seat id where he believes nobody else does. His newest `held_by` claim on it says so (it lands with the news of an
    appointment, and `holders_named` alone names the one who appointed beside the one appointed, in id order), unless he has heard since that the seat changed hands (then
    `holders_named` over that later news alone answers: the older news still names whoever made the last appointment) or that the holder died (then nobody does)."""
    sender = None if memo is None else memo.get(("sender", seat))
    if sender is None:
        said = believed_holder_claim(p, seat)
        if said is None:
            held = _holders_of(p, seat, memo)
        else:
            key = (said.when, said.lap)
            since = [c for c in p.ledger if (c.when, c.lap) > key]
            if any(c.subject == seat and (c.predicate in opening_kinds(seat) or c.predicate in HOLD_CLOSE_KINDS) for c in since):
                held = holders_named(since, seat)
            else:
                held = () if heard_dead(p, said.value, key, fx) else (said.value,)
        sender = next((h for h in held if h not in (None, p.id)), seat)
        if memo is not None:
            memo[("sender", seat)] = sender
    return sender


def stance_referent(p: Person, c: Candidate, fx: "Fixtures", memo: Optional[dict] = None) -> str:
    """The id `_stance_arm` regards for `c`, the one owner of that substitution: the subject, or at
    `stance_polarity` `beneficiary` the person the act is done FOR, or the first holder of an Office subject (or, for an act against a power, of its head seat), or the second side of a Record subject; on an answer to a writ, whoever
    the person saw give it (`giver_seen`), else whom its paper names (`giver_named`), else whoever their ledger names as holding the seat that sent it (`ISSUER_SEAT_KEY`, ED-FA-0059), else the seat.
    A `memo` caches the seat's named holders under `("holders", seat)`: they depend on `p`'s ledger and the seat alone, so a fan of candidates on one seat reads them once."""
    own = subject = c.subject or ""
    row = VERB_TABLE.get(c.verb)
    if fx.get("stance_polarity") == "legacy" or row is None:
        return own
    if c.verb in LIE_VERBS:        # LIES: toward whom it is told against; a lie told against nobody is weighed toward nobody
        return (getattr(c, "operands", None) or {}).get(LIE_AGAINST_KEY) or ""
    # FORGERY: a drafted paper is made against the person it names (`to`), so he is who it is weighed toward, not the paper copied.
    if row.how == "drafting":
        return (getattr(c, "operands", None) or {}).get(row.counterparty) or own
    if c.verb in GIVING and not gives_land(p, c):        # a gift is made to somebody; what land is to whoever gives it away `_toward_arm` weighs
        return (getattr(c, "operands", None) or {}).get(row.counterparty) or own
    # ED-FA-0059: an answer to a writ is regarded toward whoever HIS OWN ledger names as holding the seat that sent it (else the seat id), not toward the paper.
    sent_by = (getattr(c, "operands", None) or {}).get(ISSUER_SEAT_KEY)        # a bare stand-in candidate carries no operands
    if sent_by is not None:
        # v19 REGARD: an offer of terms names its maker, not a seat (`(maker, paper, predicate)`, `world_q.questions_for`): regarded as they are
        if isinstance(sent_by, tuple):      # `(maker, paper, predicate)`
            return sent_by[0]
        # whoever they saw give the order gave it, whatever a rumour says since of who holds the post
        giver = giver_seen(p.ledger, own)
        if giver in (None, p.id):      # nor whom the paper itself names
            giver = giver_named(p.ledger, own)
        return giver if giver not in (None, p.id) else _sender_of(p, sent_by, fx, memo)
    # B10.69 (`17_CENSUS_C1A_02` W4, carrying B10.11's omission): at `beneficiary` the regard is read toward the person the act is done FOR
    # (`beneficiary_of`: the row's `beneficiary:` carrier, `to` reading the candidate's `to` operand), not its subject. A row declaring `none`,
    # one whose carrier did not bind, and one whose beneficiary is the actor himself (`actor`) read the subject, so those rows are `declared`'s.
    if fx.get("stance_polarity") == "beneficiary":
        subject = beneficiary_of(p, c) or subject
        if subject == p.id:
            subject = own
    # v14 B49.03 (H-195): a subject that is an Office (the row's own `referent_class`) is regarded through the first holder HIS OWN ledger names, other than himself
    # (`holders_named`, newest first; over-inclusive by its docstring [ASSUMPTION; medium; Jordan to correct; revert: the seat id's own regard]); a seat his ledger
    # names no other holder of reads the seat id, as before.
    if row.referent_class == "Office" and subject == own:
        # a dismissal is of whoever they think sits there: news of an appointment names who made it beside who was named
        held = (thought_to_hold(p, subject),) if row.weighs_gap else _holders_of(p, subject, memo)
        subject = next((h for h in held if h not in (None, p.id)), subject)
    # ED-IN-0606: a crowd rises against whoever it believes holds the town, not the town, which is its home; where it has not heard who does, against nobody it can name.
    if row.referent_class == "Restive" and subject == own:
        lord = _sender_of(p, own, fx, memo)            # and where it has heard he is dead, or that the town changed hands, not against him
        subject = "" if lord == own else lord
    # v19 WAR AND PEACE, first part (ED-FA-0121): an act done against a POWER (a war on it) is regarded toward whoever HIS ledger names as holding its head seat, other than himself; a power with no head seat,
    # or one whose holder he has not heard of, reads the power's own id, as before.
    head = HEAD_SEAT.get(FACTION_BY_PROP.get(own))
    if head is not None and row.regard_sign == -1 and subject == own:
        led_by = _sender_of(p, head, fx, memo)            # his newest word on who holds the head seat, or the seat itself
        subject = led_by if led_by != head else subject
    # v14 B49.06 (e): a Record subject on a row that declares `counterparty: to` (`accept`: the subject is the challenge, the second side is `to`, its challenger) is
    # regarded through that second side, as the Office subject above is through its holder; the sign below is the row's own. A candidate with no `to` reads the subject.
    if collection_class(row.referent_class) == "Record" and row.counterparty == "to" and subject == own:       # B25.15: `accept`'s class is `Record.challenge`, still a Record
        subject = (c.operands or {}).get("to") or subject
    return subject


HOME_CHANGED = "residence.changed"      # the kind of a row that moves where one lives


#: The referent classes on which an act on oneself still reads regard (`rosters.yaml: self_regard_classes`).
SELF_REGARD_CLASSES = roster("self_regard_classes")


#: v19 PLEA: the grants that are also done AT something (a march on ground, an offer on a war): whatever their row already weighs there stays beside the asker's regard.
_PLEA_GRANTS_DONE_AT = ("march", "covenant")


def _stance_arm(p: Person, c: Candidate, fx: "Fixtures", memo: Optional[dict]) -> float:
    """AN ANSWER TO A PLEA IS WEIGHED BY THE ASKER (v19 PLEA): their regard, for a grant and against a no, less what the paper granted has the lord promise; a march or an offer of peace keeps its own feeling too. Any other
    Candidate is `_toward_arm`'s."""
    pleader = (getattr(c, "operands", None) or {}).get(PLEADER_KEY)
    if not pleader or fx.get("stance_polarity") not in ("declared", "beneficiary"):
        return _toward_arm(p, c, fx, memo)
    if memo is None:
        memo = {}
    if pleader not in memo:
        memo[pleader] = stake_q.turned_regard(p, pleader, fx, _nature(p, fx, memo))
    r = _bounded(memo[pleader], fx.get("stance_clamp"))
    own = _toward_arm(p, c, fx, memo) if c.verb in _PLEA_GRANTS_DONE_AT else 0.0
    if c.verb in REFUSING_ANSWERS:
        return own - r
    form = INSTRUMENTS.get(c.operands.get(FORM_KEY)) if "at" in c.operands else None      # ED-FA-0144: what the lord swears not to do to the town costs them, clause by clause, as any promise does (`promise_cost`)
    return own + r - ltr_sum(promise_cost(p, x.kind, c.operands["at"], fx) for x in (form.forbears if form else ()) if x.by == "grantor")


def _nature(p: Person, fx: "Fixtures", memo: dict) -> dict:
    """`stake_q.nature` of `p`, read once a deliberation."""
    if _NATURE not in memo:
        memo[_NATURE] = stake_q.nature(p, fx)
    return memo[_NATURE]


def _toward_arm(p: Person, c: Candidate, fx: "Fixtures", memo: Optional[dict]) -> float:
    """`stance_term`'s value at §F2's weight (gain 0): the arm `Fixtures.stance_polarity` names (H-194)."""
    arm = fx.get("stance_polarity")
    # B10.10 (`U5a_CHAR_owed_amendments` §2, H-471): at `stance_clamp` the value read is bound to the row type's own bound before the polarity sign, so a sum past
    # it (`stance_toward` has no ceiling) is read at `STANCE_MAX`. `False` is the control: the value is returned untouched.
    clamp = fx.get("stance_clamp")
    if arm == "legacy":
        return _bounded(stance_toward(p, c.subject or ""), clamp)
    require_member(arm, STANCE_POLARITIES, f"stance polarity {arm!r} is not in the roster", "H-194",
                   law="§G -- declare it, default it, sweep it; an unknown arm silently reading "
                       "`legacy` would make the sweep report the control twice")
    row = VERB_TABLE.get(c.verb)
    if memo is None:
        memo = {}
    subject = stance_referent(p, c, fx, memo)
    if subject not in memo:
        memo[subject] = stake_q.turned_regard(p, subject, fx, _nature(p, fx, memo))
    r = _bounded(memo[subject], clamp)
    offer = (getattr(c, "operands", None) or {}).get(ISSUER_SEAT_KEY)
    if isinstance(offer, tuple):      # v19 REGARD, ASKED: to what is thought of the maker ADD what is thought of the thing offered, and what its terms are worth to them
        r = _bounded(offer_weighed(p, subject, c.subject or "", offer, fx), clamp)
    if (also := (getattr(c, "operands", None) or {}).get(ALSO_KEY)) is not None:      # ED-FA-0144: an offer sent again with one more promise in it costs its maker that promise
        r -= promise_cost(p, also, c.operands["to"], fx)
    if arm == "regard":
        return r
    # AN ACT ON ONESELF SCORES NO REGARD (workplan v17 CHOOSE/1; verb design change 10): liking oneself is no reason to train or speak out, and it outweighed every other act.
    # The exception is a row whose referent class names one's own state -- a wound to tend, a case one answers (`rosters.yaml: self_regard_classes`) -- which reads the regard
    # unsigned: it is done FOR oneself. Toward anyone else the sign is the row's own column (`VerbRow.regard_sign`: +1, -1 or 0; B10.11), whose default is `-1` where
    # the act is contested against its subject (`subject_is_opponent`), else `+1`.
    if row is None:
        return r
    if subject == p.id:
        return r if row.referent_class in SELF_REGARD_CLASSES else 0.0
    said = (getattr(c, "operands", None) or {}).get(SAID_KEY)
    warning = warns(p, said, (getattr(c, "operands", None) or {}).get("to")) if c.verb not in LIE_VERBS and row.counterparty == "to" else None
    if warning is not None:
        # A WARNING: for the one threatened (themselves above all), against whoever threatens, and less gladly where that one stands above them [ASSUMPTION; medium; Jordan to correct: one step for the fear]
        whom, by = warning
        for_whom = STANCE_MAX if whom == p.id else regard(p, whom, fx)
        return _bounded(for_whom - (0.0 if by is None else regard(p, by, fx) + (VALENCE_STEP if named_station(p.ledger, by) > own_station(p) else 0.0)), clamp)
    if c.verb in LIE_VERBS:
        # LIES: told against somebody, it is wanted by how ill he thinks of them; what it gains him is weighed as his stake in it (`stake_pull`), and to lie for its own sake is worth nothing
        return 0.0 - (r if subject else 0.0)
    # ED-IN-0606: war done to a place one knows another power took or besieges is done to save it; and a place one governs is governed from where one lives: that it is one's own is no reason to settle there.
    if c.verb in RELIEF_ACTS and r > 0 and beset(p, subject, fx.get("estimate_window_seasons")):
        return r
    # ED-FA-0144: LAND GIVEN AWAY IS A TOWN LOST (`theirs_worth`), and the more they feel for it the more so; whoever they give it to only makes up for that. Never above nothing, as `peace_term`: to like somebody is no reason to give them a town; only what somebody lives for, or an aim of their house, can outweigh it.
    if gives_land(p, c):
        return min(0.0, _bounded(regard(p, (c.operands or {}).get("to") or "", fx), clamp) - THEIRS_WORTH["town"] - max(0.0, r - own_worth(p, subject)))
    if HOME_CHANGED in row.emits:
        r -= own_worth(p, subject)
    if c.verb == "petition" and subject == c.subject and r < 0:      # ED-IN-0656: to write to a lord about somebody one thinks ill of is to complain of them; about a friend, to plead for them
        return 0.0 - r
    return row.regard_sign * r


# IN-62: the keys under which `make_chooser` hoists a deliberation's candidate-independent factors
# into the `memo` `score_terms` reads. TUPLES, because `_stance_arm` keys the same dict by subject id
# (a string), so no subject can collide with one of these.
_AXIS_W, _AIM = ("axis_w",), ("aim",)
_WANTS = ("wants",)      # the wants for a thing they are pursuing (`want_q.live`)
_NATURE = ("nature",)    # how hard each kind of reason pulls on somebody like `p` (`stake_q.nature`)
_FOES = ("foes",)        # v19 OWN DEED: with the houses asked of, whom they are at war with and the seats their aims are against (`known_enemy`)
_ANSWERING = ("answering",)     # set by `answer_request`: the candidate is another's act, not one he proposes
_POSTED = ("posted",)           # `_holds_a_post`'s reading, kept for the deliberation
_DUTY = ("duty",)       # B21d.05: `person_q.office_factions(p)`, filled by `duty_term` the first time it reads it in a deliberation


def deliberation_memo(p: Person, fx: "Fixtures", cands: list = ()) -> dict:
    """The `memo` `score_terms` reads, built the way `make_chooser` builds it for one deliberation:
    the projected axis weights (with the swept `scar_weight_shift`), hoisted once because they do not depend on the candidate.
    Exists so a reading that scores a person outside `choose` (`harness/decision_spread.py`) takes
    the SAME weights from the same arms rather than copying them. A second key, `_AIM`, holds the goal's projected lean for the
    question being answered (B10.30): empty here, filled by `aim_term` the first time a candidate is scored on a question, so a
    deliberation projects each goal's pursuits once however many candidates it scores. A third, `_CHARGED`, weighs the officers among `cands`, all
    that are ranked together, beside each other (`whom_to_charge`)."""
    return {_AXIS_W: project(p, fx.get("scar_weight_shift"), hold=fx.get("scar_hold"), mass=fx.get("scar_primary_mass")),
            _AIM: {}, _CHARGED: whom_to_charge(p, cands, fx)}


def _odds_arm(fx: "Fixtures") -> str:
    """`Fixtures.odds_weighting`, refused if it is not in the roster (an unknown arm silently reading `none` would make
    the sweep report the control twice). Its own function so `score_terms` can validate the arm on a term it does not weigh."""
    arm = fx.get("odds_weighting")
    require_member(arm, ODDS_WEIGHTINGS, f"odds weighting {arm!r} is not in the roster", "H-248",
                   law="CR-17 -- declare it, default it, sweep it; an unknown arm silently reading "
                       "`none` would make the sweep report the control twice")
    return arm


def _writing_bands(c: Candidate) -> Optional[tuple]:
    """THE BANDS A CONTESTED CANDIDATE'S VERB WRITES IN (`row.writes_by_degree`'s non-empty lists), or `None` for a
    verb that contests nothing or writes in no band. The ONE test of whether a believed chance can price a
    candidate: `odds_weight` weights by it and `settle_efforts` offers an `effort` variant only where it holds."""
    row = VERB_TABLE.get(c.verb)
    if row is None or not row.contests:
        return None
    bands = tuple(b for b, written in row.writes_by_degree.items() if written)
    return bands or None


def _prize_step(c: Candidate) -> Optional[str]:
    """The step at which a CONTESTED candidate's prize is fought when that is not RESOLVE (the prize row's `step:`, `data/verbs.py::prize_step`:
    `the body` and `a field` declare ENCOUNTER), else `None` -- the prize fights where its verb is admitted. The reading the fold's
    own deferral test makes (`loop/resolve.py::_deferred_prize`, off `manifest.resolve`, the same roster row), taken at the chooser from the row."""
    row = VERB_TABLE.get(c.verb)
    step = prize_step(row.contests) if row is not None and row.contests else None
    return None if step in (None, Step.RESOLVE.value) else step


def hangs_on(prev: Candidate, c: Candidate) -> Optional[tuple]:
    """B08.04 (`16_PESSIMIST_CORE_a_scene_runs_in_its_own_order.md` edit 4; ruling A-9: *a step may hang on the band of the one
    before*): `Act.after` OF `c`, the interaction packed straight after `prev` in one scene -- the bands in which `prev`'s row wrote
    anything (`_writing_bands`, off `writes_by_degree`), or `None` (`c` is attempted whatever `prev` does, as before). No verb is
    named; the rule reads the row. Set only for a CONTESTED `prev` (a roll that can land outside the bands it writes in; an
    uncontested one, and a contested one that writes in no band, name no band) that `c` follows on the SAME subject (a second
    interaction about the same thing is the one a first's outcome conditions; one about another thing is not) AND, where both rows name
    a `counterparty:`, the SAME counterparty (`opportunity_key`'s identity of "the same opportunity": `argue` P->B and `argue` P->C are
    two independent interactions on one Proposition, and B's refusal at admission conditions nothing about C). A prior that names none
    still conditions `c`.

    ⚠ NEVER A HANG THE FOLD CANNOT DEFER (`loop/resolve.py::_sequence_refusal`): where `prev`'s prize is fought at a later step
    (`_prize_step`), the fold declares `prev` and defers what hangs on it, which `c` can take only if its OWN prize is fought at
    that same step; a `c` that is not raises `Unspecified` at RESOLVE. So the hang is set there only when both are fought at one
    later step, and never otherwise."""
    bands = _writing_bands(prev)
    if bands is None or not prev.subject or prev.subject != c.subject:
        return None
    other, mine = counterparty_of(prev.verb, prev.operands), counterparty_of(c.verb, c.operands)
    if other is not None and mine is not None and other != mine:
        return None
    held = _prize_step(prev)
    if held is not None and _prize_step(c) != held:
        return None
    return bands


def odds_weight(p: Person, c: Candidate, fx: "Fixtures", odds: Optional[Callable]) -> float:
    """THE FACTOR `Fixtures.odds_weighting` PUTS ON A CONTESTED CANDIDATE'S PURSUIT TERM (CR-17, `H-248`;
    M1, AQ-X1 (b)): the person's believed chance of the bands that write what the term prices.

      * `none` (CONTROL) -- 1.0 for every candidate: the term as it stood before CR-17;
      * `believed` -- for a candidate whose verb CONTESTS something (`row.contests`) and writes in at least
        one band (`row.writes_by_degree`, a map from band to its write list), `odds(act, bands)` over
        the bands whose list is non-empty: the sum of the person's believed chances of those bands, which is
        what his pursuit-priced cells are worth if the roll lands there and nothing if it does not. An
        uncontested verb, a contested one that writes in no band, and an answer of `None` (a factor he
        cannot know, no dice dealt, S27.4's refusal, another module's prize) are 1.0: the term as it was.

    THE BANDS ARE READ OFF THE ROW'S OWN `writes:` MAP, never a verb name: `argue` writes in two bands, so its
    cells are weighted by P(those two); `determine` in three; a verb that writes in every band is weighted by
    1 (its cells are certain whichever way the dice fall). `odds` is the QUERY on the View (`View.odds`,
    `seam/wrappers/sigma.py::believed_chance`): `decision/` holds a callable and the act's shape, never the
    store behind it. A candidate is probed as the act it would become (`pack_scenes`' payload and seat), so
    the figure is the one for the roll the fold would deal that act."""
    return weigh_by_chance(fx, None if odds is None else (lambda: _believed_chance(p, c, odds)))


def weigh_by_chance(fx: "Fixtures", ask: Optional[Callable[[], Optional[float]]]) -> float:
    """THE ONE RULE OF `odds_weighting` (B10.57: `odds_weight` and `decider.make_decider`'s choice score both call it, so a choice inside a contest is
    priced by the factor a candidate is): `ask`, a no-argument call for the believed chance, is read only at the arm `believed`; the arm `none`, no `ask`
    and an answer of `None` are 1.0, and the arm is checked first whatever the rest holds."""
    if _odds_arm(fx) == "none" or ask is None:
        return 1.0
    chance = ask()
    return 1.0 if chance is None else float(chance)


def _believed_chance(p: Person, c: Candidate, odds: Callable) -> Optional[float]:
    """THE ONE ASK OF THE ODDS QUERY (B10.31: `odds_weight` reads it here, so no second site builds the probe): `odds(act, bands)`
    for the candidate probed as the act it would become, over the bands its row writes in (`_writing_bands`); `None` for a candidate with no such
    bands (nothing a chance can price) and for the query's own `None` (a factor he cannot know)."""
    bands = _writing_bands(c)
    if bands is None:
        return None
    return odds(Act(f"odds:{c.verb}", p.id, c.verb, payload=_payload_of(c), via=seat_of(p, c)), bands)


def chance_well(p: Person, c: Candidate, odds: Callable) -> Optional[float]:
    """v19 REFUSALS: THE CHANCE A PLAYER IS SHOWN, of doing it WELL: `_believed_chance` over the writing bands less `Failure`, which writes what a lost attempt costs and is not doing it.
    The chooser still weighs by every writing band (`odds_weight`), which the coordinator holds (it would move twelve verbs' choices)."""
    bands = tuple(b for b in (_writing_bands(c) or ()) if b != DEGREE_LABEL[Degree.FAILURE])
    if not bands:
        return None
    return odds(Act(f"odds:{c.verb}", p.id, c.verb, payload=_payload_of(c), via=seat_of(p, c)), bands)


def admission_weight(p: Person, c: Candidate, fx: "Fixtures", memo: Optional[dict] = None) -> float:
    """THE FACTOR A REMEMBERED REFUSAL PUTS ON A CANDIDATE'S VALUE-BEARING TERMS (B09.03 for `pursuit`; `H-456`; B49.05 for the rest, see `score_terms`):
    `1 - refusal_memory * refused_before(...) / confidence_default`, so a person refused this opportunity retries it at lower odds,
    never at none below `refusal_memory` 1.0.

      * `refusal_memory` `0.0` (CONTROL) -- exactly 1.0 for every candidate, and no ledger is read;
      * a verb whose row declares no refusal kind (`VERB_TABLE[verb].emits_on_refusal`, empty), an opportunity with no subject, and
        one where nothing is remembered (`person_q.refused_before` is 0: no such claim, or news of the subject newer than it) -- 1.0.

    The remembered confidence is read at the person's own tick and the fixture's decay (`carriers.fade_of`, what `decision/`'s other
    readers take), so a refusal fades as any claim does; the own-ledger reader takes the person and no World (AX-2).
    A `refusal_memory` outside `[0, 1]` (or NaN) raises: above 1 the factor goes negative and would invert the terms it weighs.
    A negative term (a stance against, a duty's price) is pulled toward 0 as a positive one is, so a remembered refusal makes a cost smaller (H-456's own record for `pursuit`).
    A `memo` (`deliberation_memo`'s) caches the factor per `(verb, subject)` under a tuple key, so `score_terms` and `occasion_term` share one ledger scan per subject."""
    memory = fx.get("refusal_memory")
    if not 0.0 <= memory <= 1.0:     # `not <= ... <=`, so a NaN is refused too
        raise ValueError(f"refusal_memory {memory} is not in [0, 1]: above 1 the factor goes negative and would invert the "
                         "terms it weighs (H-456)")
    if memory == 0.0:
        return 1.0
    row = VERB_TABLE.get(c.verb)
    if row is None or not row.emits_on_refusal or not c.subject:
        return 1.0
    key = ("admission", c.verb, c.subject)      # the factor reads the person's ledger and the (verb, subject) alone: a fan on one subject, and `occasion_term`, read it once
    if memo is not None and key in memo:
        return memo[key]
    tick, decay = fade_of(p)
    remembered = refused_before(p, row.emits_on_refusal, c.subject, tick, decay)
    factor = 1.0 if not remembered else 1.0 - memory * remembered / fx.get("confidence_default")
    if memo is not None:
        memo[key] = factor
    return factor


#: v19 OWN DEED: WHAT A CONFEREE OUTSIDE THE CONFERRER'S HOUSE, AND A KNOWN ENEMY OF IT (`known_enemy`), ARE HELD BACK BY beside his own people (0), on `fit`'s unit. It ranks and never
#: bars: a player may still name either. [ASSUMPTION; Jordan to correct; revert: 0.0 and 0.0.]
STRANGER_STANDING, IN_ARMS_STANDING = -2.0, -6.0   # [canonical: workplans/valoria_workplan_v19_part3.md §OWN DEED; both ASSUMPTION; Jordan to correct]


def known_enemy(p: Person, other: str, houses, fx: "Fixtures", memo: Optional[dict] = None) -> bool:
    """IS `other` KNOWN TO `p` FOR AN ENEMY OF ONE OF `houses` (faction names)? One answer wherever it is asked (the coordinator, 2027-01-01): they declared war, or are of a house at war, with it
    (`foes_declared`, within `estimate_window_seasons`); or its own aims are against them, the holder of a seat those name, or against the head of their house. `p`'s own claims only (AX-2).
    [ASSUMPTION; medium; Jordan to correct: that an enemy by aim counts as one in arms]"""
    memo, houses = {} if memo is None else memo, frozenset(houses)
    if (key := (*_FOES, houses)) not in memo:
        hunted = {s for g in goals_data.world_rows(fx) if g.org_kind == "faction" and g.org in houses and g.stance == -1 and g.object["kind"] == "seat_holders" for s in g.object["seats"]}
        hunted |= {faction_prop_id(g.object["belonging"]) for g in goals_data.world_rows(fx) if g.org_kind == "faction" and g.org in houses and g.stance == -1 and "belonging" in g.object}      # a body with no seat, by itself (ED-IN-0660)
        memo[key] = foes_declared(p, houses, fx.get("estimate_window_seasons")), hunted
    foes, hunted = memo[key]
    joined = house_joined(p.ledger, other) | hidden_houses_of(p.ledger, other)
    theirs = {FACTION_BY_PROP[h]: h for h in joined | {house_of(p, other)} - {None}}      # whoever takes up a cause may keep a post of another house's: known for both
    if other in foes:
        return True
    if houses & ({FACTION_BY_PROP[h] for h in joined} or set(theirs)):
        return False            # one of their own, whose word is theirs, or whose post where no word is known
    return any(h in foes or h in hunted or HEAD_SEAT.get(name) in hunted for name, h in theirs.items()) or any(other in holders_named(p.ledger, s) for s in hunted)


def house_standing(p: Person, to: str, fx: "Fixtures", memo: Optional[dict] = None) -> float:
    """WHERE `to` STANDS AGAINST `p`'s OWN HOUSE, AS `p`'s LEDGER HAS IT: `0` for himself and for one his claims give a faction he holds a seat of; `IN_ARMS_STANDING` for an enemy of it
    (`known_enemy`); `STRANGER_STANDING` for anyone else, a person he can give no faction among them. `0` for a conferrer who holds no faction's seat. His own tenures and ledger only (AX-2)."""
    memo = {} if memo is None else memo
    if _DUTY not in memo:
        memo[_DUTY] = office_factions(p)
    if to == p.id or not memo[_DUTY]:
        return 0.0
    if known_enemy(p, to, memo[_DUTY], fx, memo):
        return IN_ARMS_STANDING
    return 0.0 if FACTION_BY_PROP.get(house_of(p, to)) in memo[_DUTY] else STRANGER_STANDING


def asker_standing(p: Person, asker: str, prop, fx: "Fixtures") -> float:
    """WHOSE `asker` IS, TO SOMEBODY ASKED TO TAKE THEM INTO THE HOUSE `prop`, in `house_standing`'s steps: `IN_ARMS_STANDING` for an enemy of it (`known_enemy`); `0` for one of that house, of one
    that serves it or it serves, or of none that `p` knows; `STRANGER_STANDING` for any other house's. It is weighed beside what they think of the asker and never bars."""
    name = FACTION_BY_PROP.get(prop)
    if name is None:
        return 0.0
    if known_enemy(p, asker, (name,), fx):
        return IN_ARMS_STANDING
    other = FACTION_BY_PROP.get(house_of(p, asker))
    return 0.0 if other in (None, name) or SERVES.get(other) == name or SERVES.get(name) == other else STRANGER_STANDING


def fit_term(p: Person, c: Candidate, fx: "Fixtures", memo: Optional[dict] = None) -> float:
    """THE CONFERRER'S VIEW OF A CANDIDATE, at `Fixtures.confer_fit_weight` (B04.22; `H-414`): `weight * regard(p, to) +
    how good they take `to` to be at the post` (`able_at`), over a row that SEATS a person -- the row's shape, never a verb name: a
    `referent_class` of `Office` with a `counterparty` of `to`, the candidate's `subject` being the seat. Ability is beside liking and loyalty and not in place of them (ED-FA-0158): a friend with no gift
    for the post comes before most able strangers, and ability before indifference [ASSUMPTION; Jordan to correct: how much each counts]. Exactly `0.0` at the weight's `0.0` -- the CONTROL, today's positional order -- and reads no ledger there."""
    weight = float(fx.get("confer_fit_weight"))
    if not weight >= 0:                  # `not >=`, so a NaN is refused too
        raise ValueError(f"confer_fit_weight {weight} is not >= 0: a negative weight would seat the conferrer's least "
                         "regarded candidate (H-414)")
    if weight == 0.0:
        return 0.0
    row = VERB_TABLE.get(c.verb)
    to = (c.operands or {}).get("to")
    if row is None or row.referent_class != "Office" or row.counterparty != "to" or not to:
        return 0.0
    # v17 CHOOSE/1 (verb design change 10): AN ACT ON ONESELF SCORES NO REGARD -- a man seating himself counts no liking of himself here either; the skill he holds of himself still counts.
    fit = 0.0 if to == p.id else regard(p, to, fx)
    # Standing ranks the names he would himself put forward; on another's request `to` is the one asking him (`answer_request`), and no house is weighed.
    # v19 JOINING: whoever is raised for the seat will be the raiser's own, so is weighed as no stranger to their house.
    standing = 0.0 if (memo is not None and memo.get(_ANSWERING)) or _raised_for(to, c.subject) else house_standing(p, to, fx, memo)
    if standing == STRANGER_STANDING and to.startswith(NEWCOMER_PREFIX) and not _holds_a_post(p, to, c.subject, memo):
        standing = 0.0      # ED-FA-0141: nor is somebody sent for before, for whatever post, who still has none
    answering = memo is not None and memo.get(_ANSWERING)     # asked to accept a post, the one asking is nobody's candidate
    value = weight * (fit - (0.0 if answering else doubt_steps(p, to))) + able_at(p, to, c.subject) + standing      # ED-FI-0062: a post is not trusted to whoever is not relied on
    # ED-FA-0188: A POST THEY GAVE THEIR WORD ON: naming the one they promised it to keeps it and naming another breaks it, either way for what that one is worth to them, and never less than a friend is (`telling_costs`' measure of a confidence).
    word = ltr_sum((1.0 if to == owed else -1.0) * max(how_dear(p, owed), OWN_WORTH["friend"]) for maker, post, owed, made in posts_promised(p)
                   if maker == p.id and post == c.subject and not believed_dead(p, owed, fx) and promise_state(p, maker, post, owed, made)[0] == "waits")
    # v19 JOINING: WHO ALREADY HOLDS A POST DOES NOT BEAT A STRANGER FOR A SECOND (the coordinator, 2026-12-30): ranked below one; somebody known and without a post may still beat one.
    if answering or _raised_for(to, c.subject) or not _holds_a_post(p, to, c.subject, memo):
        return value + word
    # below a stranger, and lower for each post they have: one step for the first, two for the second and so on, what one holds by right aside; and among themselves by liking and ability, as anybody is (ED-FA-0158)
    had = sum(not held_by_right(s) for s in _posts_of(p, to, c.subject, memo))
    return word + min(value, 0.0) - _BEHIND_A_STRANGER / (1.0 + max(value, 0.0)) - _steps(fx) * fx.get("posts_held_steps") * had * (had + 1) / 2


def able_at(p: Person, to: str, seat: str) -> float:
    """HOW GOOD `p` TAKES `to` TO BE AT THE POST `seat` (ED-FA-0158), on the scale of ranks: half from the skill its work mostly turns on, half from the mean of the others it asks for (`data/rosters.py::post_skills`);
    all from the first where it asks for no other, `0.0` where it asks for nothing. Of another it is what `p`'s own ledger holds, right or wrong, and what they have heard nothing of counts for nothing; of themselves, what they have."""
    asked = post_skills(seat)
    if not asked:
        return 0.0
    rank = (lambda skill: (p.capability or {}).get(skill, 0)) if to == p.id else (lambda skill: believed_capability(p, to, skill, *fade_of(p)) or 0)
    main, also = asked
    return float(rank(main)) if not also else (rank(main) + sum(map(rank, also)) / len(also)) / 2


#: v19 JOINING: how far behind a stranger somebody with a post stands for a second: enough to order them, too little to stop the offer.
_BEHIND_A_STRANGER = 0.001     # [JUSTIFIED: an ordering step, smaller than any difference that decides an offer, and not a game number]


def _raised_for(to: str, seat: str) -> bool:
    """IS `to` SOMEBODY OF THE PLACE BEING RAISED FOR `seat` (the id `decision/options.py` forms)."""
    return to.split("#")[0] == f"{NEWCOMER_PREFIX}{seat}"


def _somebody_for(p: Person, seat: str, fx: "Fixtures", memo: dict) -> bool:
    """DOES `p` KNOW OF ANYBODY TO PUT IN `seat`: one of their own house, or somebody they have raised, who holds no post, has not turned this one down and is not its holder? Their own ledger and tenures only (AX-2).
    Somebody could always be sent for, so that is not counted: it is the not knowing whom that makes one think twice."""
    said = believed_holder_claim(p, seat)
    sitting = {*_holders_of(p, seat, memo), *(() if said is None else (said.value,))}
    noes = declined_post(p, seat)
    return any(who not in sitting and who not in noes and not who.startswith((COHORT_PREFIX, STAND_IN_PREFIX)) and not _holds_a_post(p, who, seat, memo)
               and (who.startswith(NEWCOMER_PREFIX) or house_standing(p, who, fx, memo) == 0.0) for who in known_persons(p.ledger, p.id))


def _steps(fx: "Fixtures") -> float:
    """One step of feeling, as an act's score reads it."""
    g, share = stance_scalers(fx)
    return (1.0 + g) * share * VALENCE_STEP


def _holds_a_post(p: Person, who: str, besides: str, memo: Optional[dict]) -> bool:
    """DOES `p` TAKE `who` TO HOLD A SEAT OTHER THAN `besides`?"""
    return bool(_posts_of(p, who, besides, memo))


def _posts_of(p: Person, who: str, besides: str, memo: Optional[dict]) -> frozenset:
    """THE SEATS `p` TAKES `who` TO HOLD, OTHER THAN `besides`: their own tenures of themselves, else whom their ledger names in each seat (the newest `held_by`, else `holders_named`, AX-2). Read once a deliberation."""
    if who == p.id:
        return frozenset(t.object for t in p.tenures if t.kind == "hold" and t.live and t.object != besides and t.object in SEAT_ROW_BY_ID)
    memo = {} if memo is None else memo
    if _POSTED not in memo:
        seats: dict = {}
        for seat in sorted({c.subject for c in p.ledger if c.subject in SEAT_ROW_BY_ID}):
            said = believed_holder_claim(p, seat)
            for holder in ((said.value,) if said is not None and said.value else holders_named(p.ledger, seat)):
                seats.setdefault(holder, set()).add(seat)
        memo[_POSTED] = seats
    return frozenset(memo[_POSTED].get(who, ())) - {besides}


def house_props(p: Person) -> list:
    """THE HOUSES AND BODIES SOMEBODY HOLDS WITH: those they are sworn to, and their own house where they head one, sworn to it now or not."""
    seats = {t.object for t in p.tenures if t.kind == "hold" and t.live}
    return list(dict.fromkeys([*(t.object for t in p.tenures if t.kind == "commit" and t.live and is_faction_proposition(t.object)),
                               *(faction_prop_id(f) for f, seat in HEAD_SEAT.items() if f not in CAUSE_FACTIONS and seat in seats)]))


def leaving_steps(p: Person, c: Candidate, fx: "Fixtures", memo: dict) -> dict:
    """v19 JOINING: WHAT `p` HOLDS AGAINST AN OFFER, AND FOR IT, in steps of feeling by its name in `rosters.yaml: theirs_worth`: on a `commit` to another house than the one they are sworn to, and on a
    `release` of it, minus the oath (nothing where they think ill of the head) and each post of that house they would lay down, plus kin they know to be in the other. Empty for everybody sworn to
    no house and for a house the two may both hold (`factions_compatible`), but for `faith`, which whoever joins a house weighs: how far it stands from their own faith, further than the one they
    leave, against; and for, how far they share its faith, where the one they leave stands for a creed they no longer hold. A head's own house counts whether or not they are sworn to it; a head taking up a cause gives up the oath alone. Own tenures, faith and ledger only (AX-2)."""
    to = c.subject
    if c.verb not in ("commit", "release") or not to or not is_faction_proposition(to) or memo.get(_ANSWERING):
        return {}
    sworn = [t.object for t in p.tenures if t.kind == "commit" and t.live and is_faction_proposition(t.object)]
    seats = {t.object for t in p.tenures if t.kind == "hold" and t.live and t.object in SEAT_ROW_BY_ID}
    if c.verb == "release":
        left = [to] if to in sworn else []
    else:
        left = [] if to in sworn else [h for h in house_props(p) if h != to and not factions_compatible(FACTION_BY_PROP[h], FACTION_BY_PROP[to])]
    steps = dict.fromkeys(THEIRS_WORTH, 0.0)
    # ED-IN-0660: TO BELONG TO A BODY BESIDE ONE'S HOUSE IS LEAVING NOTHING AND BREAKS THE OATH ALL THE SAME; for it, kin who belong, and its faith (below). A house joined by one of such a body breaks nothing (`kept`).
    beside = [] if c.verb == "release" or to in sworn else [h for h in house_props(p) if h != to and stands_beside(FACTION_BY_PROP[to], FACTION_BY_PROP[h])]
    kept = [] if c.verb == "release" or to in sworn else [h for h in sworn if h != to and stands_beside(FACTION_BY_PROP[h], FACTION_BY_PROP[to])]
    for house in beside:
        if not ill_of_head(p, house, fx):
            steps["sworn_lord"] -= THEIRS_WORTH["sworn_lord"]
    if beside:
        if any(heard_in(p.ledger, t.object, to) for t in p.tenures if t.kind == "kin" and t.live):
            steps["kin"] += THEIRS_WORTH["kin"]
    for house in left:
        name = FACTION_BY_PROP[house]
        head = HEAD_SEAT.get(name)
        if not any(h != p.id and regard(p, h, fx) < 0 for h in holders_named(p.ledger, head) if head):
            steps["sworn_lord"] -= THEIRS_WORTH["sworn_lord"]
        if name not in CAUSE_FACTIONS and head in seats and c.verb == "commit" and FACTION_BY_PROP[to] in CAUSE_FACTIONS:
            continue                                  # a head taking up a cause gives up the oath and keeps the posts
        steps["post"] -= THEIRS_WORTH["post"] * len(seats & set(SEATS_OF_FACTION.get(name, ())))
    if left and c.verb == "commit" and any(house_of(p, t.object) == to for t in p.tenures if t.kind == "kin" and t.live):
        steps["kin"] += THEIRS_WORTH["kin"]
    if c.verb == "commit" and to not in sworn:
        theirs, old = faith_in(p, FACTION_BY_PROP.get(to), fx), max((faith_in(p, FACTION_BY_PROP[h], fx) for h in (*left, *beside, *kept)), default=0.0)
        steps["faith"] += THEIRS_WORTH["faith"] * min(0.0, theirs - max(0.0, old))
        if theirs > 0 >= old and (beside or any(goals_data.engaged_poles(FACTION_BY_PROP[h], fx) for h in (*left, *kept))):      # to share a house's faith is no reason to leave one's own, but where one's own stood for another
            steps["faith"] += THEIRS_WORTH["faith"] * theirs
    return steps


#: What is said of an act done against one of two oaths (`between_oaths`): the last label of `Act.decided`, and no term of the score.
OATH = "oath"


def between_oaths(p: Person, c: Candidate, fx: "Fixtures", memo: Optional[dict] = None) -> bool:
    """ED-IN-0660: DOES `c` SET SOMEBODY AGAINST ONE OF TWO OATHS: they take up a body beside their house (`leaving_steps`); or, sworn already to both, they do a thing against whoever heads the house or
    against one they have heard belongs to the body with them, answer either way an order against such a one, or tell an outsider who belongs. Nothing where they think ill of whom it is done to. Own tenures and ledger only (AX-2)."""
    memo, ops = {} if memo is None else memo, c.operands or {}
    sworn = [t.object for t in p.tenures if t.kind == "commit" and t.live and is_faction_proposition(t.object)]
    beside = lambda body, houses: [h for h in houses if h != body and stands_beside(FACTION_BY_PROP[body], FACTION_BY_PROP[h])]
    if c.verb == "commit":
        return bool(c.subject) and is_faction_proposition(c.subject) and bool(beside(c.subject, house_props(p))) and leaving_steps(p, c, fx, memo).get("sworn_lord", 0.0) < 0
    fellows = {b: heard_to_belong(p.ledger, b) for b in sworn if beside(b, house_props(p))}
    if not fellows:
        return False
    said = ops.get(SAID_KEY)
    if said is not None and said.predicate == JOINED_KIND and said.touched in fellows:
        return said.subject != p.id and ops.get("to") is not None and ops["to"] not in fellows[said.touched] and regard(p, said.subject, fx) >= 0
    if c.verb in ANSWER_VERBS:
        against = set(order_read(p.ledger, c.subject).get("touches") or ())
    elif VERB_TABLE[c.verb].regard_sign < 0:
        against = {stance_referent(p, c, fx, memo)}
        heads = {thought_to_hold(p, HEAD_SEAT.get(FACTION_BY_PROP[h])) for b in fellows for h in beside(b, house_props(p)) if FACTION_BY_PROP[h] in HEAD_SEAT}
        if any(x != p.id and regard(p, x, fx) >= 0 for x in against & heads):
            return True
    else:
        return False
    return any(x != p.id and regard(p, x, fx) >= 0 for x in against & set().union(*fellows.values()))


def leaving_term(p: Person, c: Candidate, fx: "Fixtures", memo: dict) -> float:
    """`leaving_steps`' sum, on stance's ladder (`stance_scalers`)."""
    steps = ltr_sum(leaving_steps(p, c, fx, memo).values())
    if not steps:
        return 0.0
    g, share = stance_scalers(fx)
    return (1.0 + g) * share * VALENCE_STEP * steps


def peace_term(c: Candidate, fx: "Fixtures", q: Optional[Question]) -> float:
    """v19 WAR AND PEACE: WHAT A PEACE WOULD COST WHOEVER LEADS A SIDE, on stance's ladder, on a yes to it (`commit`, `release` on the war): minus a town's worth (`theirs_worth`) for each place it leaves with the other side, set against
    what going on costs: a town's worth for each place of theirs besieged, and what ending a war is worth to who would offer peace (`occasion_answers: war_spent`) for every `WAR_WEARY` seasons it has stood and for a ruler held.
    Those only make up for the towns: never above `0.0`, for what peace is worth in itself is its occasion's. A weight and no bar: the yes is always there to take. [ASSUMPTION; Jordan to correct]"""
    if q is None or (c.subject, "peace_offered") not in q.occasions or c.verb not in OCCASION_ANSWERS["peace_offered"]["answered_by"]:
        return 0.0
    row = next((r for r in q.peaces if r[0] == c.subject), None)
    if row is None:      # one who leads neither side
        return 0.0
    _war, left, risked, stood, held = row
    steps = THEIRS_WORTH["town"] * (risked - left) + OCCASION_ANSWERS["war_spent"]["steps"] * (stood / state_line("war_standing", "weary") + held)
    g, share = stance_scalers(fx)
    return (1.0 + g) * share * VALENCE_STEP * min(0.0, steps)


def settling_term(c: Candidate, fx: "Fixtures", q: Optional[Question]) -> float:
    """ED-FA-0127: WHAT IT COSTS WHOEVER MADE A DEMAND TO SETTLE IT (`covenant`, `commit`) OR LET IT DROP (`release`), on stance's ladder: what they asked for (`world_q.ASKED_WORTH`), less a step for each
    season it has stood unmet. Never above `0.0`, and no bar. Who was asked gives up nothing by it but what they promise. [ASSUMPTION; Jordan to correct]"""
    worth = dict(q.settles).get(c.subject) if q is not None and c.verb in ("covenant", "commit", "release") else None
    if worth is None:
        return 0.0
    g, share = stance_scalers(fx)
    return (1.0 + g) * share * VALENCE_STEP * min(0.0, -worth)


def haste_term(p: Person, c: Candidate, fx: "Fixtures", q: Optional[Question]) -> float:
    """ED-FA-0174 (Jordan, 2027-01-01): WHAT WEIGHS AGAINST A WAR ON A HOUSE ON WHICH TWO SOFT MEANS HAVE NOT BEEN TRIED (`world_q.means_untried`): as much as the quarrel itself is a reason for it (`occasion_answers: war_aim`), so that what
    else drives them must carry it: their feeling, their ambitions, and a demand long refused (`world_q.presses`). `0.0` once two have been, and no bar. Somebody who heads two powers weighs it on the war of the one through whose seat they would declare. [ASSUMPTION; Jordan to correct: how much]"""
    if q is None or c.verb not in OCCASION_ANSWERS["war_aim"]["answered_by"]:
        return 0.0
    hasty = [own for i, name in q.occasions if name == "untried" for own, _, target in (i.partition(ERRAND_SEP),) if target == c.subject]
    if not hasty or not any(seat_of(p, c) in SEATS_OF_FACTION.get(FACTION_BY_PROP[own], ()) for own in hasty):
        return 0.0
    steps = OCCASION_ANSWERS["war_aim"]["steps"]
    return -occasion_worth(fx, fx.get("occasion_steps") if steps is None else steps)


def aim_term(p: Person, c: Candidate, fx: "Fixtures", memo: dict, odds: Optional[Callable], q: Optional[Question]) -> float:
    """THE GOAL'S OWN LEAN ON THE QUESTION IT RAISED (B10.30; `H-477`): `aim_gain * Σ_axis to_axes(goal.pursuits)[axis] *
    align(c.verb, axis) * odds_weight`, the pursuit term's own dot over the GOAL's pursuits instead of the person's, in the same
    axis order (`_AXES`), with the same believed-odds factor. The goal is the one `q` is about: it applies where `q.source` is `need`,
    `q.about` is a row of `goals.yaml` and `p` holds a LIVE `commit` to it; otherwise 0.0. A person's own want (`prop_<cid>`) and a
    creed are not rows of `goals.yaml` and carry no `pursuits:`, so their LEAN is 0.0; a want of their own weighs by `want_term` instead. A goal with `deeds:` has no lean either (ED-IN-0606): it weighs by
    `house_term`, on whatever is done to what it is about.

    The lean is exactly `0.0` at `aim_gain` 0, the CONTROL, and nothing is read for it there (the odds query is not asked). The gain is refused below 0:
    a negative gain would score a goal's own business against the goal. `odds_weight` is asked only for a candidate the lean scores
    (`score_terms`' pursuit term does the same: the query scans the log)."""
    gain = fx.get("aim_gain")
    if not gain >= 0:                # `not >=`, so a NaN is refused too
        raise ValueError(f"aim_gain {gain} is not >= 0: a negative gain would score a goal's business against the goal (H-477)")
    return goal_lean(p, c, fx, memo, odds, q, gain) + want_term(p, c, fx, memo, odds) + house_term(p, c, fx, memo, odds)


LAND_GIVEN = "rung.ceded"
GIVING = frozenset(v for v, row in VERB_TABLE.items() if LAND_GIVEN in row.emits and LAND_GIVEN not in row.borrows)      # the verbs whose own deed it is to hand something over


def gives_land(p: Person, c: Candidate) -> bool:
    """Whether `c` hands over a place in `p`'s charge: `give` gives papers as well, and a paper is no land."""
    return LAND_GIVEN in _ambition_kinds(c.verb) and any(t.kind == "hold" and t.live and c.subject in t.places for t in p.tenures)


@functools.cache
def _ambition_kinds(verb: str) -> frozenset:
    """The deeds of `verb` that can serve or hurt an ambition and are its doer's own (`rosters.yaml: goal_deeds`, `deed_touches`)."""
    row = VERB_TABLE.get(verb)
    return frozenset(k for k in (() if row is None else row.deeds) if k in AMBITION_KINDS and k not in DONE_TO_HOLDER
                     and DEED_TOUCHES.get(k, {}).get("by") in (None, verb) and DEED_TOUCHES.get(k, {}).get("doer", "actor") == "actor")


def house_term(p: Person, c: Candidate, fx: "Fixtures", memo: dict, odds: Optional[Callable]) -> float:
    """ED-IN-0606: WHAT THE AMBITIONS OF `p`'S HOUSES ADD TO A CANDIDATE, on any question: `person_q.ambition_pull` over the deeds the act does and whom or what it names, on the ladder `want_term` reads."""
    kinds = _ambition_kinds(c.verb)
    if kinds & DONE_FOR_SELF and c.subject not in SUCCESSIONS:          # a claim on a dead kinsman's book, or on a post of one's own house, is no bid for the throne
        return 0.0
    if LAND_GIVEN in kinds and not gives_land(p, c):
        kinds -= {LAND_GIVEN}
    if (c.operands or {}).get(CONDEMNS_KEY) is None:          # to speak of somebody is no judgment on them (`loop/resolve.py` emits it for a judgment alone)
        kinds -= {CONDEMNED_KIND}
    if (c.operands or {}).get(CLEARS_KEY) is None:
        kinds -= {CLEARED_KIND}
    if not kinds:
        return 0.0
    about = [p.id] if kinds & DONE_FOR_SELF else sorted({x for x in (c.subject, stance_referent(p, c, fx, memo), (c.operands or {}).get("to")) if isinstance(x, str)})
    if ("house", kinds, *about) not in memo:
        memo["house", kinds, *about] = ambition_pull(p, kinds, about, fx)
    steps = memo["house", kinds, *about]
    if not steps:
        return 0.0
    g, share = stance_scalers(fx)
    return (1.0 + g) * share * VALENCE_STEP * steps * odds_weight(p, c, fx, odds)


def _by_want(p: Person, c: Candidate, fx: "Fixtures", memo: dict) -> list:
    """`[(steps, the want's Proposition), ...]`: how much `c` bears on each want `p` is after (`want_q.worth`), by their share in it and how far the act brings it nearer (`want_q.nearer`)."""
    if _WANTS not in memo:
        memo[_WANTS] = want_q.live(p, fx)
    if not memo[_WANTS] or c.verb not in VERB_TABLE:
        return []
    to, toward = (c.operands or {}).get("to"), stance_referent(p, c, fx, memo)
    return [(want_q.worth(way.want) * way.share * want_q.nearer(p, way, c.verb, c.subject, to, toward), way.want.prop) for way in memo[_WANTS]]


def want_term(p: Person, c: Candidate, fx: "Fixtures", memo: dict, odds: Optional[Callable]) -> float:
    """WHAT THE THINGS A PERSON WANTS ADD TO A CANDIDATE, on any question (ED-IN-0656): `_by_want`, on the ladder `occasion_term` reads, with the believed chance."""
    steps = ltr_sum(n for n, _prop in _by_want(p, c, fx, memo))
    return _in_steps(steps, fx) * odds_weight(p, c, fx, odds) if steps else 0.0


def goal_lean(p: Person, c: Candidate, fx: "Fixtures", memo: dict, odds: Optional[Callable], q: Optional[Question], gain: float) -> float:
    """THE GOAL'S LEAN ON THE QUESTION IT RAISED, AT `gain` (B21d.05: split out of `aim_term`, its one formula, so `aim` reads it at `aim_gain` and
    `duty` at `duty_weight`): `gain * Σ_axis to_axes(goal.pursuits)[axis] * align(c.verb, axis) * odds_weight`, where `q.source` is `need`,
    `q.about` is a row of `goals.yaml` and `p` holds a LIVE `commit` to it; 0.0 otherwise, and 0.0 at `gain` 0 with nothing read. The goal's
    projected lean is filled into `memo[_AIM]` once per goal per deliberation, whichever term asks first."""
    if gain == 0.0 or q is None or q.source != "need":
        return 0.0
    lean = memo[_AIM]
    if q.about not in lean:
        goal = goals_data.goal(q.about, fx)          # B47.08: the world's own rows ride the `fx` it handed down (a drawn Tension's), no World
        live = goal is not None and goal.deeds is None and any(t.kind == "commit" and t.live and t.object == q.about for t in p.tenures)
        lean[q.about] = to_axes(goal.pursuits) if live else None
    axes = lean[q.about]
    if axes is None:
        return 0.0
    aim = gain * ltr_sum(axes[ax] * align(leans_as(c.verb, c.operands), ax) for ax in _AXES)
    return aim * odds_weight(p, c, fx, odds) if aim != 0.0 else aim


def answers_challenge(c: Candidate) -> bool:
    """WHETHER `c`'s ROW ANSWERS A CHALLENGE: its cell asks a Record of the challenge kind (`RECORD_SUBKINDS_BY_VERB[c.verb] ∋ CHALLENGE_KIND`;
    today `accept`). Read off the row's own cell, never a verb name (B21d.05, the price of `accept`)."""
    return CHALLENGE_KIND in RECORD_SUBKINDS_BY_VERB.get(c.verb, ())


def duty_term(p: Person, c: Candidate, fx: "Fixtures", memo: dict, odds: Optional[Callable], q: Optional[Question]) -> float:
    """WHAT HOLDING AN OFFICE ADDS TO A CANDIDATE (B21d.05, CR-88 (3) restated as B10.30's `aim`, and ED-IN-0347's price of `accept`), at
    `Fixtures duty_weight` (H-635):

      * THE OFFICE'S LEAN -- `goal_lean` at `duty_weight` where `q`'s goal belongs to a faction whose seat `p` holds (`org_faction` of the goal's
        organization in `person_q.office_factions(p)`): his faction's goal leans him on the question it raised, and on no other question, so off
        his office's business he is himself (the v11 `goals.expected` form moved his whole vector toward the template; this reads one goal's
        `pursuits:` on its own question). A plain member gets the goal's lean through `aim` alone, at `aim_gain`;
      * THE PRICE OF ANSWERING A CHALLENGE -- `- duty_weight * station / (len(rung_kinds) - 1)` on a candidate that `answers_challenge`, `station`
        his own office's rank (`person_q.own_station`, never `standing_of`; a seatless man 0), WAIVED where the challenger (`to`) is stamped `Enemy`
        on `q` (`options._war_context`) and `p`'s ledger names him at a station at or above `p`'s own: the realm's dispute, a peer whose fall
        could settle it (AR-52: *"a king would see no reason to duel unless the country was at the brink of war and the duel could solve it"*).

    A score term, an input to the drawn choice (A-47), never a decline. Exactly `0.0` at `duty_weight` 0 -- the CONTROL -- and nothing is read
    there; refused below 0 (a negative weight would score the faction's business against it). [ASSUMPTION; medium; Jordan to correct; revert: no
    slot -- the office's addend folded into `aim`'s gain, and the price unbuilt.]"""
    weight = fx.get("duty_weight")
    if not weight >= 0:              # `not >=`, so a NaN is refused too
        raise ValueError(f"duty_weight {weight} is not >= 0: a negative weight would score the faction's business against it (H-635)")
    if weight == 0.0:
        return 0.0
    if _DUTY not in memo:
        memo[_DUTY] = office_factions(p)
    out = 0.0
    # His office first: a man who holds no seat of a faction reads no question here (the question is asked only of an officer).
    if memo[_DUTY] and q is not None and q.source == "need":
        goal = goals_data.goal(q.about, fx)          # B47.08, as `goal_lean`
        if goal is not None and goals_data.org_faction(goal.org_kind, goal.org) in memo[_DUTY]:
            out = goal_lean(p, c, fx, memo, odds, q, weight)
    if answers_challenge(c):
        mine = own_station(p)
        if mine:
            challenger = (c.operands or {}).get("to")
            waived = (q is not None and challenger is not None and war_context(p, q, challenger, [], {})
                      and named_station(p.ledger, challenger) >= mine)
            if not waived:
                out = out - weight * mine / (len(RUNG_KINDS) - 1)
    return out


def occasion_of(p: Person, c: Candidate, q: Optional[Question], fx: "Fixtures", memo: Optional[dict] = None) -> Optional[tuple]:
    """THE ONE MATCHER OF A CANDIDATE TO THE OCCASION IT ANSWERS (v14 B48.03; `occasion_term` calls it): the first `(id, name)` on `q.occasions` whose
    `rosters.yaml: rosters.occasion_answers` row lists `c.verb` and whose id sits in the candidate's `slot` (`c.subject` for `subject`, else the operand of that name)
    and, for a row with `needs: shortfall`, about whose id his OWN ledger holds a live shortfall claim (`data/requires.py::SHORTFALL_PREDICATE`, over the window
    `Fixtures.estimate_window_seasons` that `stability`'s callers read: the claim about the candidate's own referent, never the question's). Returns `(id, name, steps)`,
    `steps` the row's own `steps:` or else `Fixtures.occasion_steps`, as many times over as there are reasons (`Question.pressed`), and what a refused demand adds to it (`_demand_adds`), which is an occasion by itself where no other is met; `None` where nothing matches or `q` is `None`. `fx` is a fourth parameter because the window and the
    common worth are fixtures. Reads the person's own ledger only (AX-2)."""
    if q is None or not (q.occasions or q.demand_adds):
        return None
    memo = {} if memo is None else memo
    asked = memo.get(("occasions", c.verb))         # the question's occasions this verb answers, read once a deliberation: `(q, them)`
    if asked is None or asked[0] is not q:
        asked = memo["occasions", c.verb] = q, [(oid, name, row) for oid, name in q.occasions if (row := OCCASION_ANSWERS.get(name)) is not None and c.verb in row["answered_by"]]
    for oid, name, row in asked[1]:
        slot = c.subject if row["slot"] == "subject" else (c.operands or {}).get(row["slot"])
        if slot != oid:
            continue
        if c.verb in row["to_named"] and (c.operands or {}).get("to") not in dict(q.told_to).get((name, oid), ()):      # v19: "tell the accused": said to anyone else it is ordinary talk
            continue
        if row["warns"] and (said := (c.operands or {}).get(SAID_KEY)) is not None and not gives_warning(said):
            continue
        if row["once"] and (c.verb, oid) in q.card_done:      # v19: said or done once this season: the card stands, and doing it again is ordinary business
            continue
        if row["needs"] == "shortfall" and not any(
                cl.subject == oid and str(cl.predicate).partition(":")[0] == SHORTFALL_PREDICATE
                for cl in recent_claims(p.ledger, fx.get("estimate_window_seasons"))):
            continue
        return oid, name, (fx.get("occasion_steps") if row["steps"] is None else row["steps"]) * dict(q.pressed).get((name, oid), 1) + _demand_adds(c, q)
    return (c.subject, "demand_refused", steps) if (steps := _demand_adds(c, q)) else None


def _demand_adds(c: Candidate, q: Question) -> float:
    """What a demand refused adds to `c` (`world_q.demand_adds`), in occasion steps."""
    return next((steps for verb, x, steps in q.demand_adds if verb == c.verb and x == c.subject), 0.0)


def occasion_worth(fx: "Fixtures", steps: float) -> float:
    """WHAT `steps` ON THE OCCASION LADDER ARE WORTH, in a score's unit, before any chance or doubt is set against it (`occasion_term`)."""
    g, share = stance_scalers(fx)
    return (1.0 + g) * share * VALENCE_STEP * steps


def occasion_term(p: Person, c: Candidate, fx: "Fixtures", memo: dict, odds: Optional[Callable], q: Optional[Question]) -> float:
    """WHAT ANSWERING A NAMED OCCASION IS WORTH TO A CANDIDATE (v14 B48.03, D-3, D-7), at `Fixtures.occasion_steps` valence steps: `(1 + stance_gain) * (stance_scale /
    STANCE_MAX) * VALENCE_STEP * steps * odds_weight * admission_weight`, where `occasion_of` finds the occasion the candidate answers, and `0.0` where it finds none. Stance
    and occasion are ONE QUANTITY ON ONE LADDER: both read the same two scalers through `stance_scalers`, and the believed chance and remembered refusal that price pursuit
    price it, so a person weighs answering the vacant seat as he weighs a person, and a later `stance_scale` retune rescales both. Pursuit stays temperament.

    The occasion is a name a producer stamped on the question (`Question.occasions`, `queries/world_q.py::_stamped`): in its ordinary reading, a reason given by circumstance to
    act. D-8: an occasion whose worth regard already carries (`disputes_held`, `plot_targets`, `wounded_with`, and any later accusable stamp) is answered through `regard_sign`
    and is never rostered, so its worth is not counted twice.

    A score term, an input to the drawn choice (A-47), never a decline. Exactly `0.0` at `occasion_steps` 0 -- the CONTROL -- returned before anything is read, so a row's own
    `steps:` cannot bypass it; refused if not a finite number >= 0. [ASSUMPTION; medium; Jordan to correct; revert: `occasion_steps` 0.0.]"""
    steps = fx.get("occasion_steps")
    if (steps != 0.0 or isinstance(steps, bool)) and not is_nonneg_number(steps):
        raise ValueError(f"occasion_steps {steps} is not a finite number >= 0: a negative worth would score the occasion's answer against it (H-941)")
    if steps == 0.0:
        return 0.0
    hit = occasion_of(p, c, q, fx, memo)
    if hit is None:
        return 0.0
    # v19 PLEA: THAT A PERSON ASKED IS CERTAIN, so no remembered refusal discounts the worth of answering a petition (doubt that a grant will succeed still weighs its other terms)
    doubt = 1.0 if hit[1] == "petition_held" else admission_weight(p, c, fx, memo)
    return occasion_worth(fx, hit[2]) * odds_weight(p, c, fx, odds) * doubt


def score_total(terms: tuple) -> float:
    """A candidate's score from its `score_terms`, the one sum (`make_chooser`, `harness/interactions.py` and
    `harness/decision_spread.py` read it here), left to right. A `fit`, an `aim`, a `duty` or an `occasion` of `0.0` -- `aim` where the person has no live commit to the goal of the question, `fit` off a seating row, `duty` off a seated
    officer's (B21d.05), `occasion` off an occasion-bearing row or at `occasion_steps` 0, `fear` and `respect` off an answer to an order -- adds nothing, not even a sign of zero, so the score is then the two-term sum exactly."""
    s = terms[0] + terms[1]
    if terms[2]:
        s = s + terms[2]
    if terms[3]:
        s = s + terms[3]
    if terms[4]:
        s = s + terms[4]
    if terms[5]:
        s = s + terms[5]
    *_, fear_of_them, respect_for_them = terms
    return s + (fear_of_them + respect_for_them) if fear_of_them or respect_for_them else s


def chosen_values(c) -> tuple:
    """`(key, value)` for each CHOICE VALUE the candidate's operands carry (`choice_sourced` keys, B10.56): the one reader, for `score_terms`.
    Read through `data/verbs.py::choice_values`, so a telling's `said` is a choice only where it was fanned over several claims, and its value is then the claim."""
    ops = c.operands or {}
    return tuple((k, ops[SAID_KEY] if k == SAID_KEY else v) for k, v in choice_values(c.verb, ops))


def choice_lean(key: str, value, axis: str) -> float:
    """THE LEAN OF ONE CHOICE VALUE ON AN AXIS: a claim a telling passes on (`said`) leans as the deed it is (`person_q.deed_align`, so the teller's weights over it are
    `deed_valence`); every other value is its `choice:<key>=<value>` cell (`data/verbs.py::align_choice`). The one reader, for `score_terms`."""
    return deed_align(value, axis) if key == SAID_KEY else align_choice(key, value, axis)


def order_weighed(p: Person, paper: str, sent_by: str, fx: "Fixtures", memo: dict, over: tuple = ()) -> dict:
    """WHAT SPEAKS FOR AND AGAINST DOING WHAT THE ORDER `paper` ASKS, `{reason: steps of feeling}` (ED-IN-0620, ED-FA-0172): the `deed`, by what those it is done to are to `p` (`done_against`); the `trouble` it is; `liking` for whoever gave it, held to what one is worth to oneself; what is `owed`,
    the largest of an oath to them, one's own house where it thinks well of it and they speak for it, a post held under them, living on their land, and what is due to their place where it is above one's own;
    what their deeds and manners have won of `respect` (place among it, where place was the largest owed); and `fear` of them, what refusing would cost. `over` is `Question.over`. Worked out once a deliberation."""
    if ("order", paper) not in memo:
        who = stance_referent(p, Candidate(OBEYING, paper, {ISSUER_SEAT_KEY: sent_by}), fx, memo)
        most, seats = FEELING_WORTH["liking_most"], set(seats_thought_of(p, who))
        theirs = {what for seat, what in over if seat in seats}
        held = respect(p, who)
        house = max((regard(p, faction_prop_id(f), fx) for f in officers_named(p, _houses(p)).get(who, ())), default=0.0)
        owings = {"oath": THEIRS_WORTH["sworn_lord"] if any(t.live and t.sworn and t.object in seats for t in p.tenures) else 0.0, "post": OWED_FOR["post"] if "post" in theirs else 0.0,
                  "house": max(0.0, min(OWED_FOR["house"], house)), "land": OWED_FOR["land"] if "freedom" in theirs else 0.0}
        owed = max(owings.values())
        place = held.place if max(map(place_due, seats), default=0.0) > own_place(p) else 0.0
        dread = fear(p, who, fx, over)
        memo["order", paper] = {"deed": 0.0 - done_against(p, paper, who, fx, memo), "trouble": 0.0 - FEELING_WORTH["trouble"], "liking": max(-most, min(most, regard(p, who, fx))), "owed": owed if owed >= place else 0.0,
                                "respect": held.shown + held.manner + (place if place > owed else 0.0), "fear": dread.worth,
                                "why": {"fear": dread.of, "duty": max(owings, key=owings.get), "respect": "place" if place > owed and place >= abs(held.shown + held.manner) else "deeds" if abs(held.shown) >= abs(held.manner) else "manners"}}
    return memo["order", paper]


def _against(weighed: dict) -> float:
    """What an order weighs with somebody before fear is counted: below 0, they are against it."""
    return ltr_sum(v for reason, v in weighed.items() if reason not in ("fear", "why"))


def _side(c: Candidate, v: float) -> float:
    """How much of a reason worth `v` speaks for this answer to an order: what is for it for doing it, what is against it for refusing, half of either for putting it off."""
    return abs(v) / 2.0 if put_off(c.operands) else max(0.0, 0.0 - v if c.verb in REFUSING_ANSWERS else v)


def order_terms(c: Candidate, weighed: dict, fx: "Fixtures", admitted: float, occasion: float) -> tuple:
    """`score_terms`' tuple FOR AN ANSWER TO AN ORDER (ED-FA-0172): does it = everything + fear; puts it off = half of everything but fear, + fear; refuses = 0, the best of the three. A reason against is moved to the other side with its sign
    turned, which changes no choice and lets the log say why somebody refused (`spoke`). Fear is never lessened by a remembered refusal."""
    refuses = c.verb in REFUSING_ANSWERS
    side = functools.partial(_side, c)
    worth = lambda steps: _in_steps(steps, fx)
    return (0.0, worth(side(weighed["deed"]) + side(weighed["trouble"]) + side(weighed["liking"])) * admitted, 0.0, 0.0, worth(side(weighed["owed"])) * admitted, occasion,
            0.0 if refuses else worth(weighed["fear"]), worth(side(weighed["respect"])) * admitted)


def may_put_off(p: Person, cands: list, fx: "Fixtures", memo: dict, q: Question) -> list:
    """THE THIRD ANSWER TO AN ORDER (ED-FA-0172): word that it must wait, for each order in `cands` that somebody is against and is afraid to refuse, and has not put off before; never in the last season they could answer it (`Question.closing`)."""
    out = []
    for c in cands:
        if c.verb in REFUSING_ANSWERS or not _orders(p, c) or c.subject in q.closing or COMPLIANCE_DEFERRED not in VERB_TABLE[c.verb].emits:
            continue
        weighed = order_weighed(p, c.subject, c.operands[ISSUER_SEAT_KEY], fx, memo, q.over)
        if weighed["fear"] > 0 and _against(weighed) <= 0.0 - FEELING_WORTH["half_step"] and not any(x.subject == c.subject and x.predicate == COMPLIANCE_DEFERRED and x.doer == p.id for x in p.ledger):
            out.append(Candidate(c.verb, c.subject, {**c.operands, PUT_OFF: GRUDGED}))
    return out


def _orders(p: Person, c: Candidate) -> bool:
    """Does `c` answer an order, sent through a seat, and not an offer or a grant?"""
    return c.verb in ANSWER_VERBS and bool(c.subject) and isinstance((c.operands or {}).get(ISSUER_SEAT_KEY), str) and is_order(p.ledger, c.subject)


_CHARGED = ("charged",)     # `memo`'s: what each officer is worth beside the best who could be charged with the same (`whom_to_charge`)


_THEIRS_ALONE = frozenset({_MUSTER_ORDER, _DRILL_ORDER, _HOLD_ORDER, _ATTEND_ORDER})      # orders only the one sent could carry out: their own army, their own post, their own summons


def _charge_of(c: Candidate) -> tuple:
    """`(whom `c` charges, with what)`: a warrant its officer, with the taking of somebody; an order the one sent, with the deed, the place and whom it is about, and themselves where nobody else could
    (`_THEIRS_ALONE`). `(None, None)` for any other act."""
    ops = c.operands or {}
    if c.verb == "warrant":
        return ops.get("to"), ("warrant", c.subject)
    if c.verb != "dispatch":
        return None, None
    return c.subject, (ops.get("deed"), ops.get("dest"), ops.get("about"), ops.get("plea"), c.subject if ops.get("deed") in _THEIRS_ALONE else None)


def whom_to_charge(p: Person, cands: list, fx: "Fixtures") -> dict:
    """WHOM A LORD CHARGES: `{(officer, task): worth, 0 or less}`: how far `p` trusts them to do it, less how far `p` trusts the best of those who could be charged with the same.
    So another is preferred to one who has refused, and where there is no other nothing is taken off: nobody is barred. Trust is what `p` remembers of their answers, a step for each time they obeyed or
    refused (`person_q.answers_had`), less a step for each person they are already out after for `p` (`person_q.sent_after`), and, for a warrant alone, what `p` feels about them. Of those who might go and see, only the nearest is ever offered (`world_q.sees_due`), so there this has nobody to prefer. His own ledger only. [ASSUMPTION; Jordan to correct: a step an answer; liking counts for a warrant and not for an order]"""
    charges = {(man, task) for man, task in map(_charge_of, cands) if man is not None}
    if len({man for man, _task in charges}) < 2:
        return {}
    gain, share = stance_scalers(fx)
    had = answers_had(p)
    busy = [man for _x, sent in sent_after(p, max((c.when for c in p.ledger), default=0)) for man in sent]
    felt = {man: feeling_toward(p, man, fx) for man, task in charges if task[0] == "warrant"}
    worth = {(man, task): (1.0 + gain) * share * VALENCE_STEP * (had.get(man, 0) - busy.count(man)) + (felt[man] if task[0] == "warrant" else 0.0) for man, task in charges}
    best: dict = {}
    for (_man, task), value in worth.items():
        best[task] = max(value, best.get(task, value))
    return {(man, task): value - best[task] for (man, task), value in worth.items()}


def charge_term(c: Candidate, memo: dict) -> float:
    """What `whom_to_charge` takes off `c`, looked up by whom it charges with what, so a copy of `c` at some effort reads the same."""
    return memo[_CHARGED].get(_charge_of(c), 0.0) if memo.get(_CHARGED) else 0.0


def _in_steps(steps: float, fx: "Fixtures") -> float:
    """`steps` of feeling as they weigh in a score, on stance's ladder (`stance_scalers`)."""
    g, share = stance_scalers(fx)
    return (1.0 + g) * share * VALENCE_STEP * steps


def secret_term(p: Person, c: Candidate, fx: "Fixtures") -> float:
    """ED-FI-0062: what it costs to tell in confidence, or to bring into a plot, somebody `p` does not wholly rely on (`person_q.doubt_steps`). 0 for any other act, or anybody they know no fault of."""
    ops = c.operands or {}
    return _in_steps(doubt_steps(p, ops.get("to")), fx) if c.verb == "conspire" or ops.get(IN_CONFIDENCE_KEY) else 0.0


def duty_against(p: Person, x: str, giver: Optional[str], sides, fx: "Fixtures", memo: dict) -> float:
    """WHAT `p` OWES `x`, who holds a post of each of `p`'s own `sides`, against an order of `giver`'s aimed at them, in steps of feeling: an occasion's worth for each step of wrong `p` would still need to have had of `x`
    before turning on them, more for their own head (`betrayal_band`, `betrayal_band_head`). `0.0` where `giver` leads a side they share: that is its own business."""
    heads = [_sender_of(p, HEAD_SEAT[f], fx, memo) for f in sides if f in HEAD_SEAT]      # whom `p` last knew to lead each side the two share
    if giver in heads:
        return 0.0
    short = (fx.get("betrayal_band_head" if x in heads else "betrayal_band") or 0.0) - grievance_against(p, x, fx).total
    return max(0.0, short) * fx.get("occasion_steps")


def rule_at_stake(p: Person, company: tuple) -> float:
    """WHAT THE HEAD OF A HOUSE STANDS TO LOSE BY GOING WITH WHOEVER COMES TO TAKE THEM, in steps of feeling: what a post of one's own is worth (`theirs_worth: post`), and up to twice that as more of those present
    (`company`: how many stand with the other, how many with `p`) are theirs, so most on their own ground. `0.0` for whoever heads none. [ASSUMPTION; Jordan to correct]"""
    if not any(t.kind == "hold" and t.live and t.object in HEAD_SEAT.values() for t in p.tenures):
        return 0.0
    return THEIRS_WORTH["post"] * (1.0 + company[1] / max(1, sum(company)))


def done_against(p: Person, paper: str, giver: str, fx: "Fixtures", memo: dict) -> float:
    """WHOM AN ORDER IS AGAINST, in steps of feeling: what `p` feels for each person its paper says the deed is done to (`touches`, as `p`'s own ledger has it), a stranger being nothing, and how dear each place it names is that is `p`'s own;
    each as many times over as the deed is grave (`rosters.yaml: fear_and_respect`, `harm_of`), and men raised while an enemy is upon the place do it no harm. And where that person
    holds a post of `p`'s own side, and whoever gave the order (`giver`) does not lead it, `p`'s duty to them too (`duty_against`). [ASSUMPTION; Jordan to correct: the duty's weight]"""
    if (key := ("against", paper)) not in memo:
        said = order_read(p.ledger, paper)
        weight, done_to = 0.0, [x for x in said.get("touches") or () if x != p.id]
        grave = HARM_GRADES[ORDER_HARMS[deed]] if (deed := "warrant" if said.get("warrant") else said.get("order")) in ORDER_HARMS else 1.0
        ours = officers_named(p, office_factions(p)) if done_to else {}
        known = {*known_persons(p.ledger, p.id), *ours, *tied_to(p)} if done_to else ()      # an order's paper may name a town beside people
        for x in done_to:
            if own_by(p, x)[0] in ("home", "charge"):
                weight += 0.0 if beset(p, x, fx.get("estimate_window_seasons")) else grave * how_dear(p, x)
                continue
            if x not in known or x == giver:
                continue
            weight += grave * _bounded(regard(p, x, fx), fx.get("stance_clamp"))
            if x in ours:
                weight += duty_against(p, x, giver, ours[x], fx, memo)
        memo[key] = weight
    return memo[key]


def against_term(p: Person, c: Candidate, fx: "Fixtures", memo: dict) -> float:
    """`done_against` of a paper that is no order, against saying yes to it and for refusing: a weight beside the regard for whoever gave it, and never a bar. An order weighs it with everything else (`order_weighed`)."""
    if c.verb not in ANSWER_VERBS:
        return 0.0
    weight = _in_steps(done_against(p, c.subject, stance_referent(p, c, fx, memo), fx, memo), fx)
    return weight if c.verb in REFUSING_ANSWERS else -weight


def stance_addends(p: Person, c: Candidate, fx: "Fixtures", memo: dict, q: Optional[Question]) -> list:
    """`[(kind of reason, whom or what it is about, how much), ...]`: EVERYTHING `score_terms`' `stance` IS THE SUM OF, in the order it is added (ED-IN-0656): what is felt for whom the act is toward, and then what going, peace, a demand
    dropped, trust, those an order is against, a wrong let go, a word given and a post emptied each weigh. The kinds are `Reason.source`'s."""
    about = stance_referent(p, c, fx, memo)
    out = [("liking", about, stance_term(p, c, fx, memo)), ("owe", c.subject, leaving_term(p, c, fx, memo)),      # v19 JOINING: what they would give up is how they feel about going
           ("aim", c.subject, peace_term(c, fx, q)), ("aim", c.subject, settling_term(c, fx, q)), ("wrong", c.subject, haste_term(p, c, fx, q)), ("respect", (c.operands or {}).get("to"), charge_term(c, memo)), ("tie", c.subject, against_term(p, c, fx, memo))]
    if doubt := secret_term(p, c, fx):      # ED-FI-0062: nothing is told in confidence, nor a plot opened, as readily to somebody not wholly relied on
        out.append(("liking", c.operands["to"], 0.0 - doubt))
    row = VERB_TABLE.get(c.verb)
    if row is None:
        return out
    if (c.operands or {}).get("ask") == PAPER_ASK and house_standing(p, c.operands["to"], fx, memo) != 0.0:      # what a lord signs away to an outsider is lost to them, a quarter of what it is worth to have; what goes to one of their own is not [ASSUMPTION; Jordan to correct]
        out.append(("aim", c.subject, 0.0 - _in_steps(want_q.STEP * want_q.STEP * THEIRS_WORTH["sworn_lord"], fx)))
    if c.verb == "conspire" and (beside := (c.operands or {}).get("to")):      # a plot is trusted to somebody: it is as ready as they are liked
        out.append(("liking", beside, _in_steps(_bounded(regard(p, beside, fx), True), fx)))
    if row.weighs_wrong and c.subject:      # v19 ROLLS: a bigger wrong is chosen to be let go the less often
        out.append(("wrong", c.subject, 0.0 - fx.get("wrong_cost_step") * wrong_size(p, c.subject, fx, fade_of(p)[0])))
    if row.weighs_lean and q is not None:      # v19 ROLLS: nor is a word given as readily to what he leans against
        out.append(("value", c.subject, 0.0 - fx.get("lean_cost_step") * word_against(p, dict(q.sworn).get(c.subject), (c.operands or {}).get(ISSUER_SEAT_KEY))))
        joins = c.verb == "commit" and is_faction_proposition(c.subject)      # `leaving_term` has weighed a house joined, its faith with it
        if not joins and ("cause", c.subject) not in memo:
            memo["cause", c.subject] = cause_against(p, c.subject, fx)
        if against := 0.0 if joins else memo["cause", c.subject]:      # and nobody puts their name to the other side's cause as readily as to their own
            out.append(("right", c.subject, 0.0 - _in_steps(against, fx)))
    if row.weighs_gap:
        # ED-FA-0141: to take a post from anybody makes an enemy of them, as grave as the harm done them, and loses whatever they are worth at it; it weighs more where they named the holder themselves this year, and where they
        # have nobody for it. Asked to by a petition, a wrong they believe of the holder answers the harm and the naming.
        who = thought_to_hold(p, c.subject)
        asked = "plea" in (c.operands or {}) and who is not None and listed_wrong(p.ledger, who) is not None
        harm = max(HARM_GRADES.get(k, 0) for k in row.emits_at("Success"))
        against = (0 if asked else harm + named_lately(p, c.subject)) + (not _somebody_for(p, c.subject, fx, memo))
        out.append(("duty", c.subject, 0.0 - fx.get("gap_cost_steps") * (_steps(fx) * against + (able_at(p, who, c.subject) if who is not None else 0.0))))
    return out


def stake_pull(p: Person, c: Candidate, fx: "Fixtures", memo: dict, odds: Optional[Callable], q: Optional[Question]) -> tuple:
    """`(kind, how hard it pulls)`: WHAT `p`'S STAKE IN A GRAVE ACT ADDS TO ITS SCORE WHERE NO OTHER TERM COUNTS IT (ED-IN-0656): a want of their own its victim stands in the way of, what an officer left undone, and what they
    would hide, this last at the one in four that `person_q.fear` begins from. A wrong is in the regard, a house's want in `house_term`, and a duty the question raises in its occasion."""
    held = held_stake(p, c, fx, q, memo)
    if held.kind not in ("aim", "duty", "threat") or held.kind == "duty" and _charged_with(p, c, fx, q, memo, whom_it_hurts(p, c, fx, memo)):
        return held.kind, 0.0
    return held.kind, _in_steps(held.worth * (GRAVE_WEIGHS["found_out"] if held.kind == "threat" else 1.0), fx) * odds_weight(p, c, fx, odds)


def score_terms(p: Person, c: Candidate, fx: "Fixtures", memo: dict, odds: Optional[Callable] = None,
                q: Optional[Question] = None) -> tuple:
    """§F2's score, term by term: `(pursuit, stance, fit, aim, duty, occasion)`, and `score(c)` is `score_total` of them (IN-62; the sum; `aim` is `0.0` off a need question the person holds a live commit on and at `aim_gain` 0, `fit` is non-zero on a seating row at `confer_fit_weight`, `occasion` on an occasion-bearing row at `occasion_steps`). `aim` is appended after `fit`, not set before it:
    `fit` was the tuple's third element before `aim` landed (B04.22), and every reader of it by index keeps it; `TERM_NAMES` is this tuple's names in order.
    The ONE owner of the formula (`CLAUDE.md` §8): `make_chooser`'s `score` calls this and adds, and
    a reading that wants to know WHICH TERM decided a ranking calls this and never re-derives one.
    `admission_weight` is read here once per candidate (and again inside `occasion_term`, from the memo's per-subject cache) and prices every value-bearing term exactly once: `pursuit` and `occasion` inside their own formulas, `stance`, `fit`,
    `aim` and `duty` here (B49.05).

      * `pursuit` -- `Σ_axis axis_w[axis] * (align(c.verb, axis) + Σ_(key, value) choice_lean(key, value, axis)) * odds_weight(...)` (the
        parenthesised sum over the candidate's `choice_sourced` operands, B10.56; empty where no cell is authored), `axis_w` the
        person's projected pursuits, `odds_weight` CR-17's believed-chance factor on a contested candidate (exactly 1.0 at
        `odds_weighting` `none`, for an uncontested candidate, and when `odds` is `None`), and
        `admission_weight` the factor a remembered refusal puts on it (exactly 1.0 at `refusal_memory` `0.0`, B09.03);
      * `stance` -- `stance_term(p, c, fx, memo)`, by `Fixtures.stance_polarity`, at gain `1 + g`, less `wrong_cost_step x wrong_size` on a row that `weighs_wrong` and `lean_cost_step x word_against` and what the cause is to them (`cause_against`, on stance's ladder) on one that `weighs_lean` (v19 ROLLS);
      * `fit` -- `fit_term(p, c, fx)`: the conferrer's view of the candidate a seating row names in `to`;
      * `aim` -- `aim_term(p, c, fx, memo, odds, q)`: the lean of the goal `q` was raised by, on that goal's own question only (B10.30);
      * `duty` -- `duty_term(p, c, fx, memo, odds, q)`: what holding an office adds, his faction's goal's lean on its own question and the price of
        answering a challenge (B21d.05, CR-88; appended after `aim`, for the reason `aim` follows `fit`);
      * `occasion` -- `occasion_term(p, c, fx, memo, odds, q)`: what answering a named occasion on `q` is worth, on stance's ladder (v14 B48.03; appended after `duty`, for
        the same reason; exactly `0.0` at `occasion_steps` 0).

    `q` is the question being answered (`View.question`); `None` -- a reading that scores a person outside `choose` -- reads `aim` 0.0.
    `odds` is the believed-odds query a View carries (`View.odds`); a reading that scores a person outside
    `choose` passes the same query or leaves it `None` and reads the score without CR-17's factor.
    `memo` is a `deliberation_memo(...)` (it also caches `regard` per subject for the call). A memo
    without the hoisted factors is refused, not defaulted: a missing factor read as 0 or 1
    would score a different person than the one asked about."""
    try:
        axis_w, _ = memo[_AXIS_W], memo[_AIM]
    except KeyError:
        raise ValueError("score_terms needs a memo from `deliberation_memo(p, fx)` "
                         "(or `make_chooser`'s): the pursuit weights are "
                         "hoisted per deliberation") from None
    chance: list = []

    def once(act: Act, bands) -> Optional[float]:
        """The believed chance of this one act: the terms below each ask it, and it is reckoned the first time."""
        if not chance:
            chance.append(odds(act, bands))
        return chance[0]
    ask = None if odds is None else once
    if q is not None and _orders(p, c):
        return order_terms(c, order_weighed(p, c.subject, c.operands[ISSUER_SEAT_KEY], fx, memo, q.over), fx, admission_weight(p, c, fx, memo), occasion_term(p, c, fx, memo, ask, q))
    # ED-SE-0128: A MARCH IS WEIGHED BY WHAT ITS COMMANDER BELIEVES OF THE ENEMY'S NUMBERS, in every reason FOR it, hatred included, and in none against it: a hopeless march is no more to be wanted by who is loth to march
    field = None
    if ask is not None and INVESTED in (_writing_bands(c) or ()):
        field, ask = ask, None
    leaning = leans_as(c.verb, c.operands)
    pursuit = ltr_sum(axis_w[ax] * align(leaning, ax) for ax in _AXES)
    # B10.56: the candidate's CHOICE VALUES (`choice_sourced` keys its operands carry), scored by their own alignment cells through the same
    # weights, so `odds_weight` below prices them with the verb's. Added only where a cell moves it: no cell authored (the shipped
    # roster) leaves `pursuit` the very float above, not that float plus a signed zero.
    chosen = chosen_values(c)
    if chosen:
        by_choice = ltr_sum(axis_w[ax] * ltr_sum(choice_lean(k, v, ax) for k, v in chosen) for ax in _AXES)
        if by_choice != 0.0:
            pursuit += by_choice
    # ED-IN-0614: nobody rolls to obey, so how ill one takes what the paper asks weighs here, once: obeying a paper whose making leans against their own pursuits is the less wanted,
    # by that lean (what the obstacle of the old draw read). Positive leans add nothing.
    if c.verb == "comply" and (made := first_deed_on(p.ledger, c.subject)) is not None:
        pursuit += min(0.0, _lean(axis_w, made))
    stance = ltr_sum(v for _source, _of, v in stance_addends(p, c, fx, memo, q))
    row = VERB_TABLE.get(c.verb)
    if row is not None and row.weighs_gap:      # nobody empties a post for the pleasure of it: one's nature may hold one back, and only a reason against the holder, or a prompt, moves one to it
        pursuit = min(0.0, pursuit)
    fit = fit_term(p, c, fx, memo)
    aim = aim_term(p, c, fx, memo, ask, q)
    duty = duty_term(p, c, fx, memo, ask, q)
    turn = _nature(p, fx, memo)
    aim, duty = aim * turn["aim"], duty * turn["duty"]
    if c.verb in GRAVE_ACTS:
        kind, pull = stake_pull(p, c, fx, memo, ask, q)
        aim, duty, stance = max(aim, pull) if kind == "aim" else aim, duty + (pull if kind == "duty" else 0.0), stance + (pull if kind == "threat" else 0.0)
    # B49.05: the factor a remembered refusal puts on every value-bearing term, read once per candidate and only where some term is non-zero (a ledger scan
    # otherwise buys nothing: a product with zero is zero). Value-equal; the one difference is an invalid `refusal_memory` raising only on such a candidate.
    admitted = admission_weight(p, c, fx, memo) if (pursuit != 0.0 or stance != 0.0 or fit != 0.0 or aim != 0.0 or duty != 0.0) else 1.0
    if pursuit != 0.0:
        pursuit *= odds_weight(p, c, fx, ask)
        pursuit *= admitted
    else:
        _odds_arm(fx)           # a zero term is zero whatever the factor: the query is not asked (it scans the log), the arm is still checked.
                                # Value-equal; the one difference is an error the query would raise on this candidate, which is no longer raised
    stance *= admitted
    fit *= admitted
    aim *= admitted
    duty *= admitted
    terms = (pursuit, stance, fit, aim, duty, occasion_term(p, c, fx, memo, ask, q), 0.0, 0.0)
    if field is None or not any(t > 0 for t in terms):
        return terms
    hope = odds_weight(p, c, fx, field)
    return tuple(t * hope if t > 0 else t for t in terms)


def _npc_effort_arm(fx: "Fixtures") -> str:
    """`Fixtures.npc_effort`, refused if it is not in the roster (`_odds_arm`'s reason: an unknown arm silently
    reading `off` would make the sweep report the control twice)."""
    arm = fx.get("npc_effort")
    require_member(arm, NPC_EFFORTS, f"npc effort arm {arm!r} is not in the roster", "H-249",
                   law="CP-T01-05 NPC half -- declare it, default it, sweep it; an unknown arm silently "
                       "reading `off` would make the sweep report the control twice")
    return arm


def _content(c: "Candidate") -> str:
    """THE WHOLE CONTENT OF A CHOICE, as one key: what its noise is drawn on and what orders an exact tie, so no list's order ever does (FORMS, v19). It is `act_key`, the one
    owner of what an act IS (subject, hearer, seat, every closed choice): never the operands' text, which carries how sure a person still is of a claim, so the noise would
    move as their memory faded."""
    return f"{c.verb}:{act_key(c.verb, c.subject, c.operands)}"


def _way_of(c: "Candidate") -> tuple:
    """WHAT THE WAYS OF ONE THING SHARE: the verb, and `act_key` with every key that says only HOW left out -- the same person, about the same matter, through the same seat."""
    how = (*WAY_KEYS, VOCATION_SOURCED.get(c.verb))
    return (c.verb, act_key(c.verb, c.subject, {k: v for k, v in (c.operands or {}).items() if k not in how}))


def _drawn(ways: list, appeal: Callable, p: Person, fx: "Fixtures", draw) -> "Candidate":
    """ONE WAY OF DOING A THING, DRAWN BY HOW MUCH EACH APPEALS (FORMS, v19; decision D15 as the critic corrected it): never simply the best. Gumbel-max on
    `appeal / temperature`, each way's noise keyed on its whole content, so the order the ways were listed in changes nothing. At temperature 0, or with no draw, there is
    none: the most appealing, a tie by content."""
    if len(ways) == 1:
        return ways[0]
    tau = own_temperature(p, fx)
    if tau == 0:                              # no draw: the most appealing, a tie going to the smallest content (open before confided, calm before pressed)
        return min(ways, key=lambda c: (-appeal(c), _content(c)))
    if draw is None:
        raise Unspecified("the draw of a way", "H-96", needs=f"a draw at choice_temperature={tau}",
                          law="FORMS -- a way of doing a thing is drawn by appeal; a chooser built without a draw would silently take the best")
    return max(ways, key=lambda c: (appeal(c) / tau + _gumbel(draw, p.id, f"way:{_content(c)}"), _content(c)))


def lead_with_drawn_ways(ranked: list, appeal: Callable, p: Person, fx: "Fixtures", draw) -> list:
    """IN A SAMPLED ORDER, THE DRAWN WAY OF EACH THING TAKES THE FIRST PLACE ANY OF ITS WAYS HELD; the others follow in the places left, so the sheet still offers them
    all and `pack_scenes`, which takes one of an opportunity, packs the one at the head."""
    families: dict = {}
    for i, c in enumerate(ranked):
        families.setdefault(_way_of(c), []).append(i)
    out = list(ranked)
    for places in families.values():
        if len(places) > 1:
            ways = [ranked[i] for i in places]
            lead = _drawn(ways, appeal, p, fx, draw)
            for i, c in zip(places, [lead, *(c for c in ways if c is not lead)]):
                out[i] = c
    return out


#: FORMS (v19): THE PAYLOAD KEYS THAT SAY HOW A THING IS DONE AND NOT WHAT; a row's `capability:` vocation key joins them (`_way_of`)
WAY_KEYS = (FORM_KEY, *CHOICE_RANGES)      # every closed choice a row is fanned over, so a new one is drawn without being listed here


#: B43.11 (ED-FA-0059): THE VERBS THAT ANSWER A WRIT, derived off the rows (the verbs whose `emits` holds a kind of `WRIT_ANSWERED_KINDS`: `comply` and `evade / defy`), never spelt.
ANSWER_VERBS = CHOSEN_ANSWERS        # ORDERS/3: obeying and refusing; a reading (`construe`, contested) is no answer the packer counts
OBEYING = next(v for v in sorted(ANSWER_VERBS) if COMPLIANCE_DEFERRED in VERB_TABLE[v].emits)      # the one that may also be put off: to obey


def settle_answers(ranked: list) -> list:
    """ONE ANSWER PER WRIT (B43.11, ED-FA-0059): in a person's SAMPLED order, the first Candidate of `ANSWER_VERBS` on a writ stands and a later one on the same writ is dropped, so the
    drawn order decides which answer he gives, as it decides every other choice. A man answers an order once: `writs_addressed` nets a writ his ledger already holds an answer to, but both
    answers form in one deliberation, before either is witnessed, so without this he complied and defied the one writ in one scene (8 of 8 spine worlds at two seasons). It is applied
    by `release`, the one step both choosers share (`make_chooser`'s and the player's `development_space`), NOT inside `make_ranker`: the sheet still OFFERS both answers, and a player who takes both
    gets the one he named first, so `take_ranked` stays the automated chooser's control.
    A Candidate that is no answer, or names no writ, passes; a `Ranked` keeps its `decide` and `forgone_of`.
"""
    seen: set = set()
    sides: dict = {}         # v19 PLEA: a petition is granted or refused, never both: the first drawn side stands (further grants of other asks are the same side)
    offers: dict = {}        # (war, addressee) -> the pleas that one offer of peace answers
    for c in ranked:
        if c.verb == "covenant" and (c.operands or {}).get("plea") is not None:
            offers.setdefault((c.subject, c.operands.get("to")), []).append(c.operands["plea"])
    kept = []
    for c in ranked:
        plea = (c.operands or {}).get("plea")
        if plea is not None and sides.setdefault(plea, c.verb in ANSWER_VERBS) != (c.verb in ANSWER_VERBS):
            continue
        # one answer per writ, and one offer of peace per plea (it answers every plea for that road)
        once = c.subject if c.verb in ANSWER_VERBS else ("peace", plea) if plea is not None and c.verb == "covenant" else None
        if once:
            if once in seen:
                continue
            seen.add(once)
        if plea is not None and c.verb == "covenant":      # it grants every plea for that road, so none of them is also refused or offered again
            for other in offers[(c.subject, c.operands.get("to"))]:
                sides.setdefault(other, False)
                seen.add(("peace", other))
        kept.append(c)
    if len(kept) == len(ranked):
        return ranked
    out = Ranked(kept)
    out.decide = getattr(ranked, "decide", None)
    out.forgone_of = getattr(ranked, "forgone_of", None)
    out.leans = getattr(ranked, "leans", None)
    out.visit = getattr(ranked, "visit", False)
    return out


#: The key the terms of a paper somebody is bringing ride on, beside the act as the one asked hears of it (`loop/deliberate.py::_settle_approaches`): the act itself names the paper alone.
BRINGS_KEY = "brings_terms_on"


def at_stake(p: Person, v: Optional[View], act: Act, fx: "Fixtures") -> tuple:
    """WHAT THE MATTER SOMEBODY COMES TO `p` ABOUT IS WORTH TO `p`, `(what it is, how much)`, the most of what follows, or `(None, 0.0)` where it is nothing to them:
      * something already on their own mind that such an act answers (`Question.occasions`, `occasion_of`): a demand between their house and another that terms would settle, a peace, a plot they have heard of, at the worth of the occasion when they choose
        for themselves. What settling would COST whoever made a demand (`settling_term`) is left out: to hear terms gives up nothing, and it is weighed when they answer them;
      * of a question or a word, somebody or something of their own that it is about, by how dear it is to them (`how_dear`: kin, home, a charge, a friend).
    Of their own mind and ties. Only what the visit is about is heard at the door, and never the word itself (`said`): what they think of that is another matter. [ASSUMPTION; Jordan to correct]"""
    d = {k: x for k, x in act.payload.items() if k != SAID_KEY} if isinstance(act.payload, dict) else {}
    question = act.verb == KIND_VERB[ASKED_KIND]
    verb, about = (min(TERMS_DRAFTED), d[BRINGS_KEY]) if BRINGS_KEY in d else (act.verb, d.get(TOPIC_OPERAND) if question else d.get("subject"))
    named, theirs = Candidate(verb, about, {k: x for k, x in d.items() if k != "subject"}), (p.id, act.actor)
    found = [(hit[0], occasion_worth(fx, hit[2])) for q in (v.questions if v is not None else ()) if (hit := occasion_of(p, named, q, fx)) is not None and hit[0] not in theirs]
    if (question or "said" in CHOICE_SOURCED.get(act.verb, ())) and isinstance(about, str) and about not in theirs and own_by(p, about)[1]:
        g, share = stance_scalers(fx)
        found.append((about, (1.0 + g) * share * how_dear(p, about)))
    return max((f for f in found if f[1] > 0.0), key=lambda f: f[1], default=(None, 0.0))


def answer_request(p: Person, v: View, act: Act, fx: "Fixtures", draw=None) -> str:
    """v17 M.D3: WHAT `p` SAYS TO SOMEONE WHO COMES TO THEM TO DO `act`: `NO` where doing it with that person scores below zero for `p`, else `YES`.

    It is the ranking they already have and no second one: `score_terms` of the same act as if `p` had proposed it to the one asking, with the regard term read toward the one asking.
    So a no comes from disliking who asks, or from the thing going against what `p` lives for, and a stranger with an ordinary matter is received. What is brought counts too, where it concerns them (`at_stake`): a mild dislike hears it
    out, and a deep one does not. Of the odds nothing is read: they are not about whether to give someone a day [ASSUMPTION; Jordan to correct: zero is the line, since a day refused would otherwise go unused, and it adds no number].
    A question is not read as if they had proposed it: to be asked is not to ask, so neither their own bent nor a line of theirs against asking counts, and what it touches is weighed when they answer it (`what_they_answer`), not at the door.
    An act that is a line of their own is refused as they would refuse to do it (`strike_scruples`, on `draw`): one who will not plot is not drawn into another's plot (ED-IN-0606 D)."""
    if act.verb == "arrest" and isinstance(act.payload, dict) and act.payload.get("serving"):
        return _answer_arrest(p, act, fx)
    asked = {k: act.actor if v == p.id else v for k, v in act.payload.items()} if isinstance(act.payload, dict) else {}
    slot = VERB_TABLE[act.verb].counterparty or "subject"
    asked[slot if slot in asked else "subject"] = act.actor
    c, memo = Candidate(act.verb, asked.pop("subject", None), asked), deliberation_memo(p, fx)
    question = act.verb == KIND_VERB[ASKED_KIND]
    memo[_ANSWERING] = True
    if not question and (not strike_scruples(p, [c], fx, draw, lambda _c: 0.0)[0] or c.verb != "revoke" and not thought_of(p, c, fx, None, memo)):
        return NO
    terms = score_terms(p, c, fx, memo)
    whose = asker_standing(p, act.actor, c.subject, fx) if act.verb == "commit" else 0.0        # v19 JOINING: asked to take somebody in, they weigh whose they are
    toward = feeling_toward(p, act.actor, fx, whose) * admission_weight(p, c, fx, memo)       # as `score_terms` prices its own
    stake = at_stake(p, v, act, fx)[1]
    return NO if score_total((0.0 if question else terms[0], toward, *terms[2:])) + stake < 0 else YES


@functools.cache
def _birth_aside(fx: "Fixtures") -> "Fixtures":
    return fx.sweep("heritage_gain", 0.0)


def refused_for_birth(p: Person, act: Act, fx: "Fixtures", draw=None) -> bool:
    """ED-FA-0176: WAS `p`'S NO TO `act` FOR THE ASKER'S BIRTH: what they believe of it counts against them (`person_q.heritage_regard`), and with that left out, all else as it was, they would have said yes?
    No threshold and no number: it is `answer_request` asked twice. Asked only where the no was the computed one; why a player says no is not read."""
    return heritage_regard(p, act.actor, fx) < 0 and answer_request(p, None, act, _birth_aside(fx), draw) == YES


def lets_in(p: Person, rider: str, fx: "Fixtures") -> str:
    """FIELDWORK, TRAVELLING TO SOMEBODY: WHAT `p` SAYS TO ONE WHO HAS RIDDEN FROM ANOTHER TOWN TO SPEAK TO THEM: `NO` where they think ill of `rider` by a whole step of regard, as they would give their word no credit (`distrusts`), else `YES`, if only
    to hear what it is. A passing coolness does not shut the door on somebody who has come days for it. What they then say is another matter
    (`what_they_answer`). [ASSUMPTION; Jordan to correct: one step]"""
    return NO if regard(p, rider, fx) <= MEMBER_BAND else YES


def _answer_arrest(p: Person, act: Act, fx: "Fixtures") -> str:
    """v19 ARREST: WHAT `p` SAYS TO AN OFFICER COME TO TAKE THEM: `YES` goes with them, `NO` resists. It is the ranking of obeying: resisting only where they would rather defy the warrant
    than obey it, with their regard for the officer and for whoever issued it on the side of going; and where more stand with the officer than with them, only against an issuer they
    think ill of [ASSUMPTION; medium; Jordan to correct: whether they believe themselves guilty is not weighed].
    The head of a house stands to lose their rule, which weighs against going (`rule_at_stake`): a weight and no bar, so a ruler who would sooner obey still goes."""
    memo = deliberation_memo(p, fx)
    memo[_ANSWERING] = True
    writ, issuer = act.payload["serving"], act.payload.get("issuer")
    go, stay = (score_total(score_terms(p, Candidate(verb, writ, {}), fx, memo)) for verb in ("comply", "evade / defy"))
    go += sum(feeling_toward(p, who, fx) for who in (act.actor, issuer) if who is not None)
    with_officer, with_them = company = act.payload.get("company", (0, 0))
    stay += _in_steps(rule_at_stake(p, company), fx)
    if stay <= go:
        return YES
    return YES if with_officer > with_them and not (issuer is not None and regard(p, issuer, fx) < 0) else NO


REFUSED, UNKNOWN = "refused", "unknown"      # what a person asked may do beside saying something: say they will not, or that they do not know


def feeling_toward(p: Person, other: str, fx: "Fixtures", beside: float = 0.0) -> float:
    """WHAT `p` FEELS ABOUT SOMEBODY THEY ARE FACE TO FACE WITH, in the units of a score: today their regard, as `answer_request` weighs it. The one place a conversation reads a feeling
    (ED-FA-0147: fear and respect join here). `beside`: what else tells for or against them in this matter, in steps of regard (`asker_standing`)."""
    gain, share = stance_scalers(fx)
    return (1.0 + gain) * share * _bounded(regard(p, other, fx) + beside, fx.get("stance_clamp"))


class FollowUp(NamedTuple):
    """FIELDWORK: a question somebody may put next, on what they have just heard: `who` they ask, and what it is `on`. `press`: they were asked it and would not say, or said so that something seemed amiss, and are pressed (once in a visit, ED-FI-0060)."""
    who: str
    on: str
    press: bool = False
    above: bool = False     # they stand above whoever asks, who may ask to see them and be refused
    hints: tuple = ()       # what whoever asks noticed of the answer they would press on (ED-FI-0061)


def presses(p: Person, other: str, on: str, q: Any, fx: "Fixtures", offer: Optional[str] = None) -> bool:
    """WHETHER `p`, WHOM `other` WOULD NOT ANSWER ABOUT `on`, OR ANSWERED SO THAT SOMETHING SEEMED AMISS, HAS IT OUT WITH THEM: where what they want to know is worth more to them than their liking for `other` holds them back.
    [ASSUMPTION; medium; Jordan to correct]"""
    c = Candidate(KIND_VERB[ASKED_KIND], other, {TOPIC_OPERAND: on}) if offer is None else Candidate(min(TERMS_DRAFTED), offer, {"to": other})      # `offer`: the terms they had offered `other`, who turned them down
    return score_total(score_terms(p, c, fx, deliberation_memo(p, fx), None, q)) > max(0.0, feeling_toward(p, other, fx))


def patience_for(p: Person, asker: str, fx: "Fixtures") -> int:
    """HOW MANY QUESTIONS `p` TAKES FROM SOMEBODY IN A DAY: `talk_patience`, and more or fewer by what they feel about them; one they would not answer wears them twice (`loop/resolve.py::_follow_ups`)."""
    return max(1, fx.get("talk_patience") + round(feeling_toward(p, asker, fx)))


def named_in(said: Any) -> tuple:
    """WHAT AN ANSWER NAMES BESIDE WHAT WAS ASKED ABOUT, in the order heard: whose hand it was, who or what it touched, what it was said to be, and whom the speaker had it from."""
    hand = getattr(said.pairing, "who", None)
    return tuple(dict.fromkeys(x for x in (hand, said.touched, said.value, *reversed(said.chain)) if isinstance(x, str) and x not in (said.subject, UNKNOWN_HAND)))


def what_they_answer(p: Person, asker: str, on: str, fx: "Fixtures", draw, pick: Optional[Callable] = None, landed: Optional[float] = None) -> Any:
    """FIELDWORK (`proposals/2027-01-01-fieldwork-visit/` section 5): WHAT `p` SAYS, THERE AND THEN, TO `asker` WHO ASKS ABOUT `on`: a Candidate that tells them something or lies to them,
    `REFUSED`, or `UNKNOWN` where they remember nothing of it. Nobody rolls to answer (ED-IN-0615). The Candidates are the ones the question `asked` forms, scored and struck as any choice of
    theirs is; what they feel about the asker counts toward telling them the truth, and liking them against a lie (dislike is no reason for one), and saying nothing is worth nothing. It leans and is not certain, at the temperature of every other choice.
    `pick(options)`, a played person's own hand, is given the same options and takes one. `landed`, on [-1, 1]: how far being pressed on it has brought them round (`loop/resolve.py::_press`):
    one reason to tell the truth among the rest, worth at its full what `press_weighs` steps of regard are. They choose afresh, so they may refuse again, or lie.
    What they stand to lose by the truth counts against telling it (`person_q.telling_costs`: a wrong of their own or of somebody dear to them, a thing told them in confidence), and not against a lie: they may then also say they know nothing of it (`UNKNOWN`, though they do).
    [ASSUMPTION; medium; Jordan to correct: a refusal stands at 0, as `answer_request`'s no does; "not here" is not formed yet]"""
    if not any(x.subject == on for x in p.ledger):
        return UNKNOWN
    q = Question(f"q:asked:{asker}:{on}", ASKED_SOURCE, (on,), None, classes=((asker, ASKER_CLASS),))
    v = assemble(p, q, fx.get("view_k"), questions=(q,))
    cands = [x for x in opening_set(p, v, q, fx) if "said" in CHOICE_SOURCED.get(x.verb, ()) and (x.operands or {}).get("to") == asker]
    if not cands:
        return UNKNOWN                  # what they remember of it is nothing anybody could pass on
    # WHAT THEY WOULD RATHER NOT SAY COMES TO MIND TOO: beside what they would pass on of their own accord, the gravest wrong they know of whoever they are asked about
    wrong, tells = wrong_known(p, on, asker), {x.operands.get(IN_CONFIDENCE_KEY): x for x in cands if not VERB_TABLE[x.verb].false_word}       # one way of telling it of each that could be told aloud or in confidence
    if wrong is not None and all(x.operands["said"][:3] != wrong[:3] for x in cands):
        cands += [Candidate(x.verb, x.subject, {**{k: v for k, v in x.operands.items() if k != SAID_RANK_KEY}, "said": wrong}) for x in tells.values()]
    # WHOSE DOING IT WAS, WHERE THEY KNOW AND ARE ASKED OF WHAT IT WAS DONE TO: of a thing, told beside what was done to it; of a person, told with it, or kept back where the name would cost them: a part of the truth
    for x in [x for x in cands if not VERB_TABLE[x.verb].false_word and x.operands["said"].subject == on]:
        if (hand := whose_hand(p, x.operands["said"])) is not None and (x.operands["said"].pairing is None or telling_costs(p, asker, hand[1])):
            other = hand[1] if x.operands["said"].pairing is None else x.operands["said"]._replace(pairing=None)
            cands.append(Candidate(x.verb, x.subject, {**x.operands, "said": other}))
    memo = deliberation_memo(p, fx)
    feels = feeling_toward(p, asker, fx)
    gain, share = stance_scalers(fx)
    brought = (1.0 + gain) * share * fx.get("press_weighs") * (landed or 0.0)
    costs = {id(x): 0.0 if VERB_TABLE[x.verb].false_word else (1.0 + gain) * share * fx.get("secret_weighs") * telling_costs(p, asker, x.operands["said"]) for x in cands}
    guarded = any(costs.values())           # then it is that they are pressed for: argument is no reason to offer something else

    def reasons(x: Candidate) -> list:
        """ALL THAT SPEAKS FOR `x` AND AGAINST IT, each `(what it is, whom or what it is about, how much)`: what it is worth is their sum and nothing besides. Named, and not yet told to anybody: the telling of a motive, when it comes, reads them from here."""
        own = [(name, on, much) for name, much in zip(TERM_NAMES, score_terms(p, x, fx, memo, None, q))]
        if VERB_TABLE[x.verb].false_word:
            return [*own, ("asker", asker, -max(0.0, feels))]
        cost = costs[id(x)]
        return [*own, ("asker", asker, feels), ("argued", asker, brought if cost or not guarded else 0.0), ("given_away", on, -cost)]

    def sum_of(why: list) -> float:
        return score_total(tuple(much for _w, _a, much in why[:len(TERM_NAMES)])) + ltr_sum(much for _w, _a, much in why[len(TERM_NAMES):])
    worth = {id(x): sum_of(reasons(x)) for x in cands}
    # TO SAY ONE KNOWS NOTHING OF IT, WHERE THERE IS SOMETHING TO LOSE, and they have not already said they would not: a lie like another, weighed and struck as one, and nobody who hears it is the wiser
    feigned = Candidate("lie", on, {"to": asker}) if guarded and landed is None else None
    if feigned is not None:
        worth[id(feigned)] = sum_of(reasons(feigned))
        cands.append(feigned)
    cands = strike_scruples(p, cands, fx, draw, lambda x: worth[id(x)])[0]
    options = [*(UNKNOWN if x is feigned else x for x in cands), REFUSED]
    if pick is not None and (taken := pick(tuple(options))) is not None:
        if taken not in options:
            raise Forbidden(f"{p.id} was asked about {on} and the answer was {taken!r}, which is none offered", "decision/choose.py::what_they_answer", needs="one of `options`, or `None`", law="FIELDWORK")
        return taken
    tau = fx.get("choice_temperature")
    lean = lambda n: (worth[id(cands[n])] if n < len(cands) else 0.0) + (tau * _gumbel(draw, p.id, f"answers:{asker}:{on}:{n}{'' if landed is None else ':pressed'}") if tau else 0.0)
    return options[max(range(len(options)), key=lambda n: (lean(n), -n))]


def on_second_thoughts(p: Person, offer: tuple, terms: str, fx: "Fixtures", draw, pick: Optional[Callable] = None, landed: float = 0.0) -> Candidate:
    """FIELDWORK (HAVE IT OUT): WHAT `p`, WHO TURNED DOWN AN OFFER (`offer`, `world_q.offer_named`'s), SAYS ONCE ITS MAKER HAS HAD IT OUT WITH THEM: a Candidate that gives their word on its `terms`, or one that turns it down
    again. The two are scored as they were when it came to them, on all it gives and asks, on what they feel for its maker and, where it is a house to swear to, on what they would leave (`leaving_term`); with one reason more for the yes, how far it
    brought them round (`landed`, on [-1, 1], worth what it is worth to somebody pressed for an answer, `press_weighs`). `pick` is a played person's own hand.
    A letter moves nobody to a house they think no better of than their own (`joinable`); somebody face to face may, and that they think less of it weighs in what is thought of the terms. [ASSUMPTION; medium; Jordan to correct]"""
    maker, paper = offer[:2]
    q, memo = Question(f"q:had_out:{paper}", ASKED_SOURCE, (terms, paper), None, issuers=((terms, offer), (paper, offer))), deliberation_memo(p, fx)
    no = Candidate(min(REFUSING_ANSWERS), paper, {ISSUER_SEAT_KEY: offer, **({NO_DEFIANCE: True} if len(offer) == 3 else {})})
    yes = Candidate("commit", terms, {ISSUER_SEAT_KEY: offer, **({"to": maker} if terms in FACTION_BY_PROP else {})})      # a house is sworn to before somebody who may take them in
    if not strike_scruples(p, [yes], fx, draw, lambda _c: 0.0)[0]:
        return no
    if pick is not None and (taken := pick((yes, no))) is not None:
        if taken not in (yes, no):
            raise Forbidden(f"{p.id} was asked again about {paper} and the answer was {taken!r}, which is none offered", "decision/choose.py::on_second_thoughts", needs="one of `options`, or `None`", law="FIELDWORK")
        return taken
    gain, share = stance_scalers(fx)
    lean = score_total(score_terms(p, yes, fx, memo, None, q)) - score_total(score_terms(p, no, fx, memo, None, q)) + (1.0 + gain) * share * fx.get("press_weighs") * landed
    tau = fx.get("choice_temperature")
    return yes if lean + (tau * (_gumbel(draw, p.id, f"takes_up:{paper}:yes") - _gumbel(draw, p.id, f"takes_up:{paper}:no")) if tau else 0.0) > 0 else no


class Request(NamedTuple):
    """One approach, as `settle_requests` reads it: the Scene that makes it, who asks whom, the days of the season it would take, and what was said. `many`: a cohort was asked, which is
    many people, so it gives no day of its own and puts nobody off. `hears`: how many callers the one asked hears in a day (v17 M.D4)."""
    scene: Any              # the Scene's id, or of a visit `(its id, whom it asks)`
    asker: str
    asked: str
    days: tuple
    said: str
    many: bool = False
    hears: int = 1


def settle_requests(requests: list, taken: dict, fx: "Fixtures", season: int, last: int, callers: Optional[dict] = None) -> dict:
    """v17 M.D3: `{scene id: (what was said, the (season, day) they meet or None)}`, over `requests` IN THE ORDER GIVEN, which the caller makes the same for every order people are stored in.
    `taken` is `{person: {(season, day), ...}}`, the days each has something on, the approaches' own included; it is written as each is settled, and is what the caller keeps.

      * no: the one asking has spent the day of asking, and nobody else anything;
      * yes: both give that day, or the first later one of this stretch (which ends on `last`) both have free. They had not set out, so waiting costs nothing;
      * yes and no such day, or another day: the day of asking is spent, and they meet on the first day after the stretch both have free, in this season or the next.

    v17 M.D4: a day the one asked has given to a caller is still free for another until they have heard as many as they hear in one (`Request.hears`); a day of their own never is. `callers`
    is `{(person, (season, day)): how many they hear on it already}`, those of meetings promised earlier. Callers beyond that wait, in the order given: no rank is weighed."""
    out: dict = {}
    heard = dict(callers or {})
    for r in requests:
        one, other = taken.setdefault(r.asker, set()), taken.setdefault(r.asked, set())
        own = {(season, day) for day in r.days}
        asking, when = min(own), None
        one -= own
        full = one | {day for day in other if not 0 < heard.get((r.asked, day), 0) < r.hears}      # the days that will not do
        if r.said == YES and (r.many or not own & full):
            one |= own
            if not r.many:
                _receive(r.asked, own, other, heard)
            out[r.scene] = YES, asking
            continue
        if r.said == YES:
            when = first_free(fx, full, asking, len(own), (season, last))
        said = r.said if when is not None or r.said == NO else LATER
        if said != YES:
            one.add(asking)
        if said == LATER:
            when = first_free(fx, full, day_after(fx, (season, last), 1), len(own))
        if when is not None:
            meeting = span(when, len(own))
            one |= meeting
            _receive(r.asked, meeting, other, heard)
        out[r.scene] = said, when
    return out


def _receive(who: str, days: set, taken: set, heard: dict) -> None:
    """One more caller of `who`'s on each of `days`."""
    taken |= days
    for day in days:
        heard[who, day] = heard.get((who, day), 0) + 1


def _gumbel(draw, pid, purpose: str) -> float:
    """ONE KEYED GUMBEL DRAW, `-log(-log(u))`, the noise `_sample_order` and `settle_conclusions` rank by. `u` is re-read from the SAME stream while it is
    0.0 (`random()` is [0,1) and log(0) is the one unusable draw): the stream advances, so the loop terminates; re-seeding would return the same value
    forever (`_sample_order`'s note on the zero guard)."""
    rng = draw(pid, purpose)
    u = rng.random()
    while u <= 0.0:
        u = rng.random()
    return -fmath.log(-fmath.log(u))


def settle_conclusions(cands: list, scores: dict, p: Person, fx: "Fixtures", draw) -> tuple:
    """ONE SUSPECT PER CONCLUSION, DRAWN BY HIS SUPPORT (v12 B11.75, `19_LACUNA` R-19-04): of the `reconstruct` Candidates that differ only in WHICH DOER his ledger names (same verb,
    subject and seat -- the same `act_key` once `CONCLUDED_RANK_KEY` is left out), exactly one survives. The Candidates are the variants `opening_set`
    formed, one per `(deed kind, doer)`, each carrying the deed claims that name him (`CITES_KEY`); a variant's SUPPORT is `person_q.cited_support` over them (`LedgerReader._support`: over
    distinct origins, under his own `ledger_weigh`), so a doer named by two independent tellers stands above one named by a single one, and a claim he has half forgotten weighs half.

    THE WEIGHTS (the design read the commit body states): a variant's weight is its SUPPORT, and the survivor is drawn in proportion, `P(v) = support(v) / sum(support)`, by the sampler's own
    arithmetic (`_sample_order`'s Gumbel-max) on `ln(support)` at unit temperature, one stream per variant keyed `conclude:<subject>:<kind>:<doer>` (so a variant's draw is its own, and the
    same on every lap). So a doer at 0.3 against one at 0.9 is named a quarter of the time: sometimes, never as often as the better supported (NOT `exp(ln s / choice_temperature)`: at the
    shipped 0.05 that is `s ** 20`, which names the weaker about once in ten billion, and R-19-04 asks that a less-supported suspect be named SOMETIMES). The person's temperature enters
    as the gate `_sample_order` has: AT `choice_temperature` 0 THERE IS NO DRAW, and the best-supported variant (the first formed on a tie) is his conclusion. A variant with no support (its
    cites are not in his ledger) is never drawn; a family where none has any keeps the first formed. A missing `draw` at a nonzero temperature RAISES, as `_sample_order`'s does.
    A Candidate with no `CONCLUDED_RANK_KEY` is its own group, so every other row passes through. Returns `(cands, scores)` for the kept set, `scores` keyed on `id(c)`."""
    families: dict = {}
    for c in cands:
        ops = c.operands or {}
        if ops.get(CONCLUDED_RANK_KEY) is not None:
            families.setdefault((c.verb, act_key(c.verb, c.subject, {**ops, CONCLUDED_RANK_KEY: None})), []).append(c)
    if not families:
        return cands, scores
    tau = own_temperature(p, fx)
    if tau != 0 and draw is None:
        raise Unspecified(
            "the conclusion draw", "B11.75",
            needs=f"`make_chooser(fx, mint, verbs, draw)` with a draw at choice_temperature={tau}",
            law="R-19-04 -- at a nonzero temperature the suspect is DRAWN by his support, and a chooser built without a draw would silently name the best-supported every time")
    tick, decay = fade_of(p)
    weigh = ledger_weigh(p, fx, tick)
    keep = set()
    for fam in families.values():
        support = [cited_support(p.ledger, c.operands.get(CITES_KEY, ()), weigh, tick=tick, decay=decay) for c in fam]
        best = max(range(len(fam)), key=lambda i: (support[i], -i))     # the best-supported, the first formed on a tie
        if tau != 0 and sum(1 for sp in support if sp > 0) > 1:
            keyed = []
            for i, (c, sp) in enumerate(zip(fam, support)):
                if sp <= 0:
                    continue
                _to, _kind, _doer = c.operands[CONCLUDED_KEY]      # keyed on WHO and WHAT is concluded, never on the variant's place in a list
                keyed.append((fmath.log(sp) + _gumbel(draw, p.id, f"conclude:{c.subject}:{_kind}:{_doer}"), -i))
            best = -max(keyed)[1]
        keep.add(id(fam[best]))
    kept = [c for c in cands if (c.operands or {}).get(CONCLUDED_RANK_KEY) is None or id(c) in keep]
    return kept, {id(c): scores[id(c)] for c in kept}


def settle_efforts(cands: list, scores: dict, score: Callable, fx: "Fixtures", most: Optional[Callable] = None, p: Optional[Person] = None, draw=None) -> tuple:
    """THE CHOOSER FORMS `effort` (CP-T01-05, NPC half; `H-249`): for each CONTESTED candidate whose believed
    chance can price it (`_writing_bands`), the variants at effort `1 .. interactions_per_scene - 1` are
    ordinary Candidates (`effort` an operand, `carriers.EFFORT`, which `_payload_of` carries to the act and
    to the odds query), scored by the SAME `score` as their base -- so a variant scores higher exactly where
    the believed chance of the bands the term prices rises with the effort (CR-17's factor; this function
    never asks a chance itself). One act per opportunity: of a base and its variants one survives, since they
    would share one act id, drawn by how much each appeals (`_drawn`, FORMS; with no person or draw given, the best).

    THE PRICE. Effort `e` fills `1 + e` slots (`Scene.slots`), so it costs the `e` acts the person does not take
    beside it: a variant scoring `r` is NET of the `e` best-scoring OTHER candidates ranked beneath `r` (the ones
    its extra slots push out of the scene; a negative score is no loss, so each counts at least 0). It is in the draw only
    if that net strictly beats the base's own score. With nothing ranked beneath it, effort
    displaces nothing and a believed gain is free in slots. No flat bonus: the only thing that lifts a variant is
    the believed chance in the pursuit term. What an effort scene takes (a slot of its meeting, or a day more) is
    `pack_scenes`'s `take()`, through `days_taken`.

    `off` returns its arguments untouched (the CONTROL); a verb that has no believed chance to ask, a
    chance of `None`, and `odds_weighting` `none` all leave a variant scoring as its base, so the base stays.
    `most(v)`, where given, is a score no variant like `v` can pass, whatever its effort. The others under its base are the least any effort costs it, so one that could not win
    even at that score and that price is not weighed: no chance is asked, and the choice is the same.
    Returns `(cands, scores)` for the kept set, `scores` keyed on `id(c)` as `score_order` wants."""
    if _npc_effort_arm(fx) == "off":
        return cands, scores
    per = fx.get("interactions_per_scene")
    if per is None or per < 2:
        return cands, scores                # no scene bound, or no room for a second slot: no effort can be formed
    ranked = sorted(scores[id(c)] for c in cands)

    def price(raw: float, base: float, e: int) -> float:
        """The `e` best scores of the others that are no more than `raw`; `base`, the candidate's own, is in `ranked` beneath it."""
        cut = bisect_right(ranked, raw)
        near = ranked[max(0, cut - e - 1):cut]
        del near[near.index(base) if base in near else 0]
        return ltr_sum(max(0.0, x) for x in near)
    kept, kept_scores = [], {}
    for c in cands:
        base = scores[id(c)]
        worth = {id(c): (base, base)}            # way -> (its appeal, net of what its slots displace; its score)
        ways = [c]
        if _writing_bands(c) is not None:
            for e in range(1, per):
                v = Candidate(c.verb, c.subject, {**(c.operands or {}), EFFORT: e})
                if e == 1 and most is not None and most(v) - price(base, base, 1) <= base - ATTRIBUTION_EPS:
                    break
                raw = score(v)
                if raw <= base:
                    continue                # the price is never negative, so a variant that does not out-score its base cannot win
                priced = raw - price(raw, base, e)
                if priced > base:
                    ways.append(v)
                    worth[id(v)] = (priced, raw)
        best = (_drawn(ways, lambda v: worth[id(v)][0], p, fx, draw) if p is not None else max(ways, key=lambda v: worth[id(v)][0]))     # no person given: a reader's call, not a choice
        kept.append(best)
        kept_scores[id(best)] = worth[id(best)][1]
    return kept, kept_scores


def beneficiary_of(p: Person, c: Candidate) -> Optional[str]:
    """WHO THIS CANDIDATE IS TAKEN FOR THE GOOD OF -- the verb's declared `beneficiary:` column,
    resolved against the carriers THIS Candidate holds. `CAT-2`, phase-6 item `6d`.

    ⚠ THE RESOLUTION IS THE WHOLE OF THE MECHANISM AND IT TOUCHES `_derive_operand` NOWHERE.
    The column is static per verb; this reads it and looks up a carrier the Candidate already has.
    That is the property `CAT-2` bought by declaring rather than deriving -- *"a verb-table column
    never touches `_derive_operand`, so r2 item 7 and this are independent"* -- and it is why this
    function needs no World, no Query and no fifth `Candidate` field.

    ⚠⚠ `None` HAS TWO MEANINGS AND A CALLER THAT CONFLATES THEM IS WRONG. They are told apart by
    the ROW, not by this return:
      * `beneficiary: none` -- the verb DECLARES that no person the Candidate holds is the one it
        is done for the good of. A `create_record` benefits a Record. This is an answer.
      * a declared carrier that DID NOT BIND on this candidate -- `to` where the cell admits the
        operand but this particular form carries none. This is a HOLE, and
        `test_lb6d_the_column_resolves_on_candidates_the_engine_actually_forms` counts it
        separately, because a term that silently reads as
        *"benefits nobody"* whenever its operand is missing is `§0.1 pt 2` exactly: an assertion
        that cannot observe the failure it excludes.
    `VERB_TABLE[c.verb].beneficiary` discriminates the two, which is why this returns the id
    rather than a tri-state -- the discriminator is already in the data and a second encoding of
    it here would be §8's two owners."""
    row = VERB_TABLE.get(c.verb)
    if row is None:
        raise Unspecified(
            f"no verb_table row for {c.verb!r}, so its beneficiary cannot be read",
            "CAT-2",
            needs="a row in verb_table.yaml, or a candidate whose verb is in the table",
            law="the beneficiary is a PROPERTY OF THE VERB -- a candidate for a verb the table "
                "does not carry has no declaration to resolve, and defaulting would invent one")
    kind = row.beneficiary
    if kind == "none":
        return None
    if kind == "actor":
        return p.id
    if kind == "subject":
        return c.subject or None
    return c.operands.get(kind)


def temper(p: Person, fx: "Fixtures") -> float:
    """THE PERSON'S OWN FACTOR ON THE CHOICE TEMPERATURE (B10.28; CR-93 item 2, AR-23: a high-Focus person is less distracted, so
    his draw strays less from what he most values). The `judgement` rows of site `choice_temper`, read by `person_q._judgement_factor`:
    `about_mid(held, floor, ceiling, gain)`, exactly 1 at the scale's mid-point and at gain 0, and
    1.0 where no row is authored or `p` holds no value at the row's key (a READ, never a default). `decision/` names no attribute
    (U1 §8): the key is the row's.

    ⚠ THE SIGN. `about_mid` RISES with the attribute, so a temperature that FALLS with Focus needs a NEGATIVE `temper_gain`; the
    shipped value is the control, 0 (H-476). A gain above 0 would make a focused person the more distracted, and a gain at or
    below -1 would take the factor to 0 at the top of the scale, where `_sample_order`'s `tau == 0` short-circuit would hand him
    the score order and its `(verb, subject)` tie-break, the alphabet H-96's sampler removes. Both are refused where read."""
    rows = judgement_rows(CHOICE_TEMPER)
    for row in rows:
        gain = fx.get(row.gain)
        if not -1.0 < gain <= 0.0:
            raise ValueError(f"{row.gain} {gain!r} is outside (-1, 0] (H-476): above 0 a focused person draws more widely, and at -1 "
                             "the factor reaches 0 at the scale's ceiling and the draw is lost")
    factor = judgement_factor(p, rows, fx)
    return 1.0 if factor is None else factor


def own_temperature(p: Person, fx: "Fixtures") -> float:
    """A PERSON'S OWN CHOICE TEMPERATURE (B10.28): the realm's `choice_temperature` times his `temper` factor, exactly `choice_temperature` at the shipped gain 0 (x 1.0).
    THE ONE OWNER: `_sample_order` draws at it, `make_ranker`'s `decide` attributes at it, and `harness/decision_spread.py` and
    `harness/interactions.py`'s softmax read it, so the person's temperature is one quantity however many readers ask."""
    return float(fx.get("choice_temperature")) * temper(p, fx)


def _sample_order(ranked: list, score, p: Person, fx: "Fixtures", draw) -> list:
    """`U4` / `H-96`: the triage stops being decided by the SPELLING of a verb.

    THE DEFECT. `H-96` records that only a handful of
    candidates carry a nonzero conviction score and that the triage is *"decided, for most
    candidates, BY ALPHABETICAL ORDER OF THE VERB'S NAME"* (`hole_register.yaml`, H-96's `hole:`).
    A design in which adding a correct verb makes the world
    do LESS, because of where its name falls in the alphabet, has its triage in the wrong place.

    THE FIX IS PLACKETT-LUCE VIA GUMBEL, and it is one line of arithmetic for a reason. Adding
    `-log(-log(u))` to `score/tau` and sorting descending samples an ORDER without replacement
    whose probabilities are `softmax(score/tau)` — so this generalises the score ranking rather than
    replacing it: as `tau -> 0` the score term dominates and the order converges on the score
    order, with the residual ties broken by the DRAW instead of by the alphabet. An ORDER is what
    is needed, not a pick: `pack_scenes` takes the ranked list and slices it by budget, so a
    chooser that sampled a single winner would leave the rest of the triage alphabetical.

    ⚠ `tau == 0` SHORT-CIRCUITS TO THE SCORE-ORDER PATH, AND THE ARM VALIDATES THE PLUMBING RATHER THAN
    THE SAMPLER. The zero-temperature limit of a softmax over TIED scores is uniform over the tied
    set, not the alphabetical order — so byte-identity at `tau = 0` needs this discontinuous case,
    and that case then exercises the score-order code. The `tau = 0` arm controls that the draw is
    threaded, the signature is unchanged and nothing else moved. The sampler's own falsifier is
    renaming a verb to a name that sorts elsewhere: the executed set must not move.

    ⚠ NO SILENT FALLBACK. A missing `draw` at `tau > 0` RAISES rather than quietly returning the
    alphabetical order: that would be S42.2.1's *"a silent default does not fail; it answers,
    plausibly and wrongly, forever"* — and it would answer with the exact defect this exists to
    remove, while every instrument reported the sampler as live.

    ⚠⚠ **A SECOND CLAUSE IS NOT MET: THE DRAW IS NOT CONSTRUCTED BY THE DRIVER.** `U4` lists
    `loop/driver.py` as the file that *"constructs and passes `draw`"*, and `04:861-862` says of an
    RNG *"its generator must be constructed by the driver from the run seed and passed down exactly
    as `World` is"*. It is instead built at every CALL SITE (`harness/headless.py`,
    `harness/corpus_run.py` x2, `harness/probes.py` x2, the degree-sweep arms, and the tests).
    **The structural reason: the driver never constructs the chooser.** `SeasonDriver.season(choose,
    ...)` RECEIVES an already-built one, so the only way the driver could own the draw is to hand it
    to `choose` — and `choose`'s four-parameter signature, which `U4` itself insists must not change, keeps the world
    out of it (`test_decision_package_never_names_world_anywhere_under_it` reads that nothing under `decision/` names
    `World`; no test reads the arity itself). The two clauses of
    the spec are in tension and this took the one that a test enforces.
    ⚠ SCOPE, STATED SO IT IS NOT OVERREAD: `04:858-860` scopes that sentence to **R-09's** producer
    (*"chains of events within a scene are probabilistic"*), which is unbuilt; this is R-08's
    chooser. But `04:862-863` gives its reason as *"so the roll is not built the idiomatic way first
    and retrofitted after"*, which is exactly the hazard here, and `U4`'s file list asked for the
    driver independently of `04`. **Whether a driver-owned generator is required before R-09's roll
    lands is the one question in this unit a ruling could change.**

    ⚠ **ONE CLAUSE OF THE UNIT'S SPEC IS NOT MET, AND IT IS DECLARED RATHER THAN QUIETLY DROPPED.**
    `U4` says *"the draw `purpose` includes the lap (U2)"*. The purpose is instead
    `choice:<verb>:<subject>`, seeded per `(world_seed, tick, person)` by the factory.
    `season()` runs DELIBERATE `season_laps` times, `SeasonDriver.lap` is the index, and
    `_qualify_by_day` re-derives act and scene ids through it. The clause is unmet for two
    reasons, and NEITHER is "there is no lap".

    **(1) STRUCTURAL — THE LAP CANNOT REACH THIS FUNCTION, AND IT IS THE SAME TENSION AS CLAUSE
    2 ABOVE.** The lap is state on the DRIVER; the chooser is built by the CALLER (clause 2's
    finding), so the driver cannot key a draw it never constructs. The only other route is to hand
    `choose` the lap, and `choose`'s four-parameter signature, which `U4` insists must not change, keeps the world out
    of it (`test_decision_package_never_names_world_anywhere_under_it`; no test reads the arity itself). A caller holding both CAN
    close over `d.lap` when it builds the draw, but that is a harness reaching past the engine, not the engine meeting the clause.

    **(2) DESIGN — IT CONTRADICTS THE KEYED-NOISE PROPERTY THIS FUNCTION IS BUILT ON**
    (the `⚠⚠` block below). The lap makes a
    candidate's noise a property of WHEN IT WAS REACHED; the whole argument for keying on
    `(verb, subject)` is that it must be a property OF THAT CANDIDATE, so that two arms of an
    experiment differ by what differed and not by a reshuffle. Under a scene tick a candidate that
    lost lap 0 keeps its margin in laps 1..4, which is a person whose TASTE is stable across a
    season while their OPTIONS move — and the options do move: what they have already realised is
    removed by `_drop_what_was_already_done`, so the later laps are them continuing down the list,
    never repeating it. A second lap is not a replay of the first; it is continuation, which is
    what R-03 asked for.

    ⚠ **AND THE CLAUSE IS NOT INERT, WHICH IS WHY THIS IS A DECISION AND NOT A SHRUG.** Wrapping
    the caller's draw as `orig(pid, f"{purpose}:r{d.lap}")` moves the run's events and content
    hash, so a reader may not conclude from "unmet" that it would change nothing.
    TAKEN UNDER `CLAUDE.md` §0's fifth step — 1..4 are silent, one option is clearly right for the
    code — rather than escalated: reasons (1) and (2) point the same way and no ruling overwrites a
    design call whose two defensible options are "unreachable" and "self-contradicting".
    ⚠ AND THE ADJACENT PRIMITIVE IS NAMED RATHER THAN IGNORED: the tree already owns a per-tick
    draw ordinal, `state/world.py::World.new_draw` (*"`S33`'s draw ordinal. Reset at the start of
    every tick by `season()`"*), and `harness/probes.py`'s own header argues the general case — *"A
    CONTENT-DERIVED draw was the second attempt and it collides whenever two draws in one tick are
    alike."* It is NOT used here for two reasons, both structural: it is a method on `World`, which
    `AX-2` bars from `decision/` by path (`04 §E.1`), and an ORDINAL would destroy the
    candidate-keyed replay this function depends on — the noise must be a property of the candidate,
    not of the order it was reached in. Recorded here because a declaration that a mechanism is
    missing, made without naming the adjacent one, is the defect this lane keeps finding."""
    tau = own_temperature(p, fx)
    if tau == 0 or len(ranked) < 2:
        return ranked
    if draw is None:
        raise Unspecified(
            "the choice draw", "H-96",
            needs=f"`make_chooser(fx, mint, verbs, draw)` with a draw at choice_temperature={tau}",
            law="U4/H-96 -- at a nonzero temperature the order is SAMPLED, and a chooser built "
                "without a draw would silently fall back to the alphabetical tie-break this "
                "replaces, reporting a sampler that is not running")
    keyed = []
    for c in ranked:
        # ⚠⚠ THE NOISE IS KEYED BY THE CANDIDATE, NOT DRAWN IN LIST ORDER, AND THE DIFFERENCE IS
        # WHAT MAKES A FORK ATTRIBUTABLE. ONE stream per person consumed down `ranked` would shift
        # the noise-to-candidate assignment WHOLESALE when a single candidate is added, removed or
        # reordered, and every downstream difference between two arms of an experiment would be
        # the reshuffle rather than the thing under test. `W-D` measures exactly that: whether a
        # forked decision changes a LATER one. Keying on `(verb, subject)` makes a
        # candidate's noise a property OF THAT CANDIDATE: identical candidates get identical draws
        # in both arms, so what differs between them is what actually differed.
        # ⚠ It is also the only form in which the `tau = 0` control means anything, because it is
        # the only form where a candidate's treatment does not depend on its neighbours.
        # ⚠ ONE STREAM PER CANDIDATE, AND THE RETRY ADVANCES IT. Re-calling `draw(...)` inside the
        # loop with a CONSTANT purpose would re-seed an identical `Random` and return the identical
        # value — an infinite loop wearing a retry's clothes, on the one input (`u == 0.0`) the
        # loop exists to handle. `random()` returns exactly 0.0 about once in 2^53 draws: a guard
        # that cannot do its job is not a weak guard but an absent one (`CLAUDE.md` §0.1 pt 2),
        # and a hang is the worst shape for one.
        g = _gumbel(draw, p.id, f"choice:{c.verb}:{c.subject or '-'}")
        # the trailing three terms are a STABLE TOTAL ORDER for exact float ties, which continuous
        # noise makes measure-zero; they are not the tie-break -- `g` is.
        # FORMS (v19; before it B49.04's key on the counterparty alone): candidates of one `(verb, subject)` share `g`, so a second keyed draw on the WHOLE CONTENT orders
        # them -- a hearer, a form, a term -- and never the order they were formed in. `g` stays the primary key, so a fan's size biases nothing.
        g2 = _gumbel(draw, p.id, f"choice:{_content(c)}")
        keyed.append((-(score(c) / tau + g), c.verb, c.subject or "", -g2, c))
    keyed.sort(key=lambda t: t[:4])
    return [t[4] for t in keyed]


def sample_order(ranked: list, score, p: Person, fx: "Fixtures", draw) -> list:
    """`_sample_order` under a public name for `harness/decision_spread.attribute_top` (a call, not an
    alias: tests rebind `_sample_order` to observe the chooser, and the rebind must reach both)."""
    return _sample_order(ranked, score, p, fx, draw)


def score_order(cands: list, scores: dict) -> list:
    """`cands` ranked by score descending, ties by `(verb, subject)` -- THE ONE OWNER of the chooser's
    deterministic ordering (`make_chooser` and `harness/decision_spread.attribute_top` both call it).
    `scores` maps `id(c)` -> score; keyed on `id(c)` because a Candidate is not guaranteed hashable and
    `(verb, subject)` is not guaranteed unique, safe because `cands` holds every Candidate alive."""
    return sorted(cands, key=lambda c: (-scores[id(c)], c.verb, c.subject or ""))


# [JUSTIFIED: a float-tie tolerance for the attribution (two scores within it are a tie), an instrument constant and not a game number]
ATTRIBUTION_EPS = 1e-9
TERM_NAMES = ("pursuit", "stance", "fit", "aim", "duty", "occasion", "fear", "respect")      # `score_terms`' tuple, in order: what `deciding_term` names


#: v19 WORDS: a second term is named beside the largest where it spoke nearly as loudly. [ASSUMPTION; Jordan to correct]
SPOKE_CLOSE = 0.75     # [JUSTIFIED: a telling threshold, read by the chronicle's record alone; nothing is chosen by it]


def spoke(terms: tuple) -> list:
    """v19 WORDS: WHAT SPOKE FOR AN ACT, off its OWN score's terms (`score_terms`' tuple): the name of the largest term above 0, and of the second where it is nearly as large
    (`SPOKE_CLOSE`); `[]` where no term is above 0. It answers why a person did a thing; `deciding_term` answers what parted it from the next-best, and keeps its readers."""
    said = sorted(((v, name) for name, v in zip(TERM_NAMES, terms) if v > ATTRIBUTION_EPS), key=lambda x: -x[0])
    return [name for v, name in said[:2] if v >= SPOKE_CLOSE * said[0][0]] if said else []


def felt_for(p: Person, c: "Candidate", fx: "Fixtures", memo: Optional[dict] = None) -> str:
    """ED-IN-0606: WHAT WAS AT THE BOTTOM OF A FEELING THAT SPOKE FOR `c`: `harmed` where it was what the one concerned had done to `p` or theirs, `own_by`'s name where it was that they are
    `p`'s own, and `""` where it was a plain liking or dislike. The largest addend of `regard_parts` on the side the feeling fell."""
    drawn = {k: v for k, v in leaving_steps(p, c, fx, {} if memo is None else memo).items() if v > 0}      # a house joined for family's sake, or for what they believe
    if drawn:
        return max(sorted(drawn), key=drawn.get)
    if isinstance((c.operands or {}).get(ISSUER_SEAT_KEY), tuple):          # an offer: its terms and the thing offered spoke beside its maker (`_stance_arm`)
        return ""
    if c.verb in ANSWER_VERBS and (memo or {}).get(("against", c.subject)):          # an order against somebody: what that person is to them spoke beside its giver (`against_term`)
        return ""
    parts = regard_parts(p, who := stance_referent(p, c, fx, memo), fx)
    rest = (parts.stored, parts.judged + parts.told, parts.sentenced, parts.dues, parts.heritage)
    if ltr_sum(parts) < 0:
        return "harmed" if parts.harmed < min(rest) else ""
    return own_by(p, who)[0] if parts.own > max(rest) else ""


def pursuit_leans(p: Person, c: "Candidate", fx: "Fixtures") -> dict:
    """`{pursuit: how far it leans toward `c`}`: each of his pursuits' weight AS THE SCORE READS IT (`person_q.crisis_weights`, the swept scar arms), projected to the
    axes (`score_terms`' `pursuit` term, a pursuit at a time, without the odds that scale every pursuit alike)."""
    weights = crisis_weights(p, fx.get("scar_weight_shift"), fx.get("scar_hold"), fx.get("scar_primary_mass"))
    leans = {}
    for name, w in weights.items():
        if w > 0:
            axes = to_axes({name: w})
            leans[name] = ltr_sum(axes[ax] * (align(leans_as(c.verb, c.operands), ax) + ltr_sum(choice_lean(k, x, ax) for k, x in chosen_values(c))) for ax in _AXES)
    return leans


def cared_for(p: Person, c: "Candidate", fx: "Fixtures") -> str:
    """v19 WORDS: WHICH OF HIS PURSUITS SPOKE LOUDEST FOR `c` (`pursuit_leans`); `""` where none leans toward it."""
    leans = pursuit_leans(p, c, fx)
    best = max(sorted(leans), key=leans.get, default="")
    return best if best and leans[best] > 0 else ""


class Reason(NamedTuple):
    """ONE REASON IN A CHOICE (ED-IN-0656): its kind (`source`), whom or what it is about (`of`), how that is theirs or what was done (`path`), and how hard it pulls, for the act above 0 and against it below."""
    source: str
    of: Optional[str]
    path: str
    pull: float


#: What the older labels (`Act.decided`) call a reason of each kind; any kind not here is a part of how somebody feels about the act.
_LABEL = {"value": "pursuit:{0.path}", "wrong": "stance:harmed", "tie": "stance:{0.path}", "merit": "fit", "want": "aim", "house": "house", "duty": "duty:{0.path}", "asked": "occasion:{0.path}", "fear": "fear:{0.path}", "respect": "respect:{0.path}",
          "value:trouble": "stance:trouble", "duty:gap": "duty"}


def why(p: Person, c: "Candidate", terms: tuple, q: Optional[Question], fx: "Fixtures", memo: Optional[dict] = None, odds: Optional[Callable] = None) -> list:
    """THE WHOLE ACCOUNT OF A CHOICE, hardest pull first (ED-IN-0656): `Reason`s whose pulls ARE `c`'s score (`terms`, its own `score_terms` tuple on `q`), none left out and nothing added. `odds` is the believed chance the score was made with. `Act.decided` still carries
    `spoken_for`'s short labels. A feeling is opened into what the person did to them and theirs, what that person is to them, and the plain liking left."""
    memo = {} if memo is None else memo
    pursuit, stance, fit, aim, duty, asked, _fear, _respect = terms
    out: list = []
    if q is not None and _orders(p, c):      # ED-FA-0172: an answer to an order is the sum of its own reasons (`order_weighed`), each on the side `order_terms` puts it
        weighed = order_weighed(p, c.subject, c.operands[ISSUER_SEAT_KEY], fx, memo, q.over)
        who, left, kinds = stance_referent(p, c, fx, memo), admission_weight(p, c, fx, memo), {"deed": ("tie", "whom"), "trouble": ("value", "trouble"), "liking": ("liking", ""), "owed": ("duty", weighed["why"]["duty"]), "respect": ("respect", weighed["why"]["respect"])}
        out = [Reason(kind, c.subject if reason in ("deed", "trouble") else who, path, _in_steps(_side(c, weighed[reason]), fx) * left) for reason, (kind, path) in kinds.items()]
        if _fear:
            out.append(Reason("fear", who, weighed["why"]["fear"], _fear))
        stance = duty = 0.0
    leans = pursuit_leans(p, c, fx) if pursuit else {}
    whole = ltr_sum(leans.values())
    if abs(whole) > ATTRIBUTION_EPS:
        out += [Reason("value", None, x, pursuit * n / whole) for x, n in leans.items() if n]
    elif pursuit:
        out.append(Reason("value", None, "", pursuit))
    if stance:
        out += _felt(p, c, stance, q, fx, memo, odds)
    if fit:
        out.append(Reason("merit", (c.operands or {}).get("to"), "", fit))
    if aim:
        ours = house_term(p, c, fx, memo, odds) > 0
        out.append(Reason("house" if ours else "want", None if ours else max((x for x in _by_want(p, c, fx, memo) if x[0]), key=lambda x: abs(x[0]), default=(0.0, None))[1], "", aim))
    if duty:
        out.append(Reason("duty", c.subject, "", duty))
    if asked:
        about, name, _steps_worth = occasion_of(p, c, q, fx, memo)
        out.append(Reason("asked", about, name, asked))
    return sorted((r for r in out if abs(r.pull) > ATTRIBUTION_EPS), key=lambda r: (-abs(r.pull), r.source, str(r.of), r.path))


def _felt(p: Person, c: "Candidate", stance: float, q: Optional[Question], fx: "Fixtures", memo: dict, odds: Optional[Callable]) -> list:
    """`why`'s opening of the `stance` term: its addends (`stance_addends`), the feeling among them split by `stake_q.turned_parts`, and whatever a bound or a remembered refusal left of them on the liking."""
    addends = [(source, of, v) for source, of, v in stance_addends(p, c, fx, memo, q) if v]
    whole = ltr_sum(v for _s, _o, v in addends)
    left = stance / whole if abs(whole) > ATTRIBUTION_EPS and c.verb not in GRAVE_ACTS else admission_weight(p, c, fx, memo)
    out = [Reason(source, of, max(steps, key=lambda k: abs(steps[k])) if source == "owe" and (steps := leaving_steps(p, c, fx, memo)) else "gap" if source == "duty" else "", v * left) for source, of, v in addends]
    if c.verb in GRAVE_ACTS and (stake := stake_pull(p, c, fx, memo, odds, q))[0] == "threat":
        out.append(Reason("threat", p.id, "", stake[1] * left))
    who, felt = stance_referent(p, c, fx, memo), memo.get(stance_referent(p, c, fx, memo))
    base = next((r for r in out if r.source == "liking"), None)
    if base is not None and felt and isinstance(who, str) and not isinstance((c.operands or {}).get(ISSUER_SEAT_KEY), tuple):
        (harmed, own), each = stake_q.turned_parts(p, who, fx, _nature(p, fx, memo)), base.pull / felt
        if harmed:
            out.append(Reason("wrong", who, stake_q.worst_wrong(p, who)[0], harmed * each))
        if own:
            out.append(Reason("tie", who, own_by(p, who)[0], own * each))
    rest = stance - ltr_sum(r.pull for r in out if r is not base)
    return [r for r in out if r is not base] + [Reason("liking", who, "", rest)]


def reasons_for(p: Person, c: "Candidate", terms: tuple, q: Optional[Question], fx: "Fixtures", memo: Optional[dict] = None, odds: Optional[Callable] = None) -> dict:
    """EVERYTHING THAT SPOKE FOR `c`, `{label: how much}`, by `spoken_for`'s own labels: each of `why`'s reasons that pulls for it. `spoken_for` names the largest; a reader of a whole offer (`harness/play_surface.py::Pages`)
    asks which of these set one choice apart from the rest."""
    out: dict = {}
    for r in why(p, c, terms, q, fx, memo, odds):
        if r.pull > 0:
            label = (_LABEL.get(f"{r.source}:{r.path}") or _LABEL.get(r.source, "stance")).format(r).rstrip(":")
            out[label] = out.get(label, 0.0) + r.pull
    return out


def _behind(p: Person, c: "Candidate", weighed: dict, fx: "Fixtures", memo: dict) -> str:
    """WHAT LAY BEHIND THE FEELING THAT SPOKE IN AN ANSWER TO AN ORDER: `whom`, those it was to be done to; `trouble`, that it was a trouble and nothing more; else of the giver, what they had done to `p` and theirs (`harmed`), that they
    are `p`'s own (`own_by`), what `p` knows they did (`deeds`) or did for or against `p`'s house (`house`); and `""` for a liking or a dislike with nothing known behind it."""
    side = -1.0 if c.verb in REFUSING_ANSWERS else 1.0
    spoke_up = {name: abs(weighed[name]) if put_off(c.operands) else side * weighed[name] for name in ("deed", "trouble", "liking")}
    first = max(spoke_up, key=spoke_up.get)
    if first != "liking":
        return {"deed": "whom", "trouble": "trouble"}[first]
    who = stance_referent(p, c, fx, memo)
    parts = regard_parts(p, who, fx)
    way = math.copysign(1.0, weighed["liking"])
    reasons = {"": way * parts.stored, "deeds": way * (parts.judged + parts.told + parts.sentenced + parts.dues + parts.heritage), "harmed": way * parts.harmed, "house": way * parts.cause}
    if own := own_by(p, who)[0]:
        reasons[own] = way * parts.own
    return max(sorted(reasons, reverse=True), key=reasons.get)


def spoken_for(p: Person, c: "Candidate", terms: tuple, q: Optional[Question], fx: "Fixtures", memo: Optional[dict] = None) -> list:
    """WHAT SPOKE FOR `c`, each term of `spoke` by its own name where it has one (`pursuit:justice`, `stance:harmed`, `occasion:vacancy`, `house`): the labels `Act.decided` is
    stamped with, and the hint a player is shown beside a choice (`harness/play_surface.py::Pages`). `terms` is `c`'s own `score_terms` tuple on the question `q`."""
    memo = {} if memo is None else memo
    if q is not None and _orders(p, c):      # ED-FA-0172: that it was an order goes without saying for either answer; what moved them is said first
        weighed = order_weighed(p, c.subject, c.operands[ISSUER_SEAT_KEY], fx, memo, q.over)
        said = {name: v for name, v in zip(TERM_NAMES, terms) if name != "occasion"}
        behind = _behind(p, c, weighed, fx, memo)
        if not behind and any(v > ATTRIBUTION_EPS for name, v in said.items() if name != "stance"):      # a liking with nothing behind it is the last thing named
            said["stance"] = 0.0
        why = {**weighed["why"], "stance": behind}
        return [f"{name}:{why[name]}" if why.get(name) else name for name in spoke(tuple(said.get(name, 0.0) for name in TERM_NAMES))] + ["occasion:" + hit[1] for hit in (occasion_of(p, c, q, fx, memo),) if hit and terms[5] > ATTRIBUTION_EPS]
    said = spoke(terms)
    if "pursuit" in said and (name := cared_for(p, c, fx)):
        said[said.index("pursuit")] = f"pursuit:{name}"
    if "stance" in said and (name := felt_for(p, c, fx, memo)):
        said[said.index("stance")] = f"stance:{name}"
    if "aim" in said and house_term(p, c, fx, memo, None) > 0:
        said[said.index("aim")] = "house"
    if "occasion" in said:
        said[said.index("occasion")] = "occasion:" + occasion_of(p, c, q, fx, memo)[1]
    return said


def deciding_term(cands: list, terms: list, actual: Optional[Candidate], tau: float) -> dict:
    """WHICH TERM DECIDED A TOP: THE ONE OWNER OF THE ATTRIBUTION RULE (B09.13; it was `harness/decision_spread.py::attribute_top`'s,
    moved here beside `score_order` so a reader of what the chooser saw -- the `watch` hook -- and the one that re-scores a
    candidate set (`attribute_top`) call one rule). Pure: it reads `terms` and `actual` and scores, orders and samples nothing.

    `cands` and `terms` are parallel (`score_terms`' tuples, in `cands`' order); `actual` is the top the SAMPLER chose among them
    (`sampled[0]`; `None` with no candidate); `tau` is `choice_temperature`. The tests, in order:
      1. `draw`      the sampler's top is NOT the score's top (the draw outvoted the score), or the top two scores are within
                     `ATTRIBUTION_EPS` and `tau` > 0 (the draw ordered them);
      2. `tiebreak`  the top two scores are within `ATTRIBUTION_EPS` at temperature 0 (`(verb, subject)` ordered them);
      3. otherwise the TERMS (`TERM_NAMES`) whose removal leaves the top no longer strictly ahead of the field, joined by `+`;
         `overdetermined` if no single term's removal does.
    Returns `{top, decider, margin, scores, terms, draw_kind, field_zero}`; `scores` and `terms` are parallel to `cands`. `cands`
    empty -> `top` None, `decider` `none`; one candidate -> `sole`. `draw_kind` splits the `draw` label: `tie` (the draw ordered
    a tie) against `outvoted` (it overrode a leader); `field_zero` is true when every score is within `ATTRIBUTION_EPS` of 0."""
    if not cands:
        return {"top": None, "decider": "none", "margin": None, "scores": [], "terms": [],
                "draw_kind": None, "field_zero": False}
    scores = [score_total(t) for t in terms]
    field_zero = all(abs(s) <= ATTRIBUTION_EPS for s in scores)
    if len(cands) == 1:
        return {"top": cands[0], "decider": "sole", "margin": None, "scores": scores, "terms": terms,
                "draw_kind": None, "field_zero": field_zero}
    by_id = {id(c): s for c, s in zip(cands, scores)}
    ranked = score_order(cands, by_id)                  # the chooser's own ordering, not a second copy
    index_of = {id(c): i for i, c in enumerate(cands)}
    order = [index_of[id(c)] for c in ranked]
    ai = next(i for i, c in enumerate(cands) if c is actual)
    best, second = scores[order[0]], scores[order[1]]
    margin = best - second
    if ai != order[0]:
        decider = "draw"
    elif margin <= ATTRIBUTION_EPS:
        decider = "draw" if tau > 0 else "tiebreak"
    else:
        deciding = []
        for k, name in enumerate(TERM_NAMES):
            rest = [scores[j] - terms[j][k] for j in range(len(cands))]
            if rest[ai] - max(r for j, r in enumerate(rest) if j != ai) <= ATTRIBUTION_EPS:
                deciding.append(name)
        decider = "+".join(deciding) if deciding else "overdetermined"
    draw_kind = None if decider != "draw" else (
        "tie" if margin <= ATTRIBUTION_EPS and tau > 0 and scores[ai] >= best - ATTRIBUTION_EPS else "outvoted")
    return {"top": actual, "decider": decider, "margin": margin, "scores": scores, "terms": terms,
            "draw_kind": draw_kind, "field_zero": field_zero}


class Ranked(list):
    """A deliberation's SAMPLED ORDER (`make_ranker`'s return), a plain list that also carries `decide(c)`: the deciding term
    (`deciding_term`'s label) of candidate `c` among the candidates still unspent when `c` was taken (`c` and those after
    it in the order), `""` for a candidate not in the order. `pack_scenes` reads it by `getattr` to stamp `Act.decided`, so
    a list that is not a `Ranked` (a hand-built list) packs Scenes stamped `""`; the player's pick is a `Ranked` that carries `forgone_of` only, and his taking the offer whole keeps `decide` and `leans` (`decision/sheet.py`). It scores nothing: `decide`
    is a closure over the terms the ranker itself summed (the ones `watch` is handed).

    It carries `forgone_of(lead, chunk)` beside it (B10.24; `Scene.forgone`'s docstring): the `((verb, subject, margin), ...)` a Scene
    led by `lead` and carrying `chunk` keeps of what their own lines struck, `pack_scenes` reading it by `getattr` as it reads `decide`.
    The ranker's strike is the carrier's one writer; a list that is not a `Ranked` packs Scenes whose `forgone` is `()`; a `Ranked` without `forgone_of` does the same."""
    decide: Optional[Callable[[Candidate], str]] = None
    leans: Optional[Callable[[Candidate], bool]] = None         # v17 M.C: does the computed chooser lean to it (a score above 0)? `None` off a player's pick
    score: Optional[Callable[[Candidate], float]] = None        # the computed chooser's score of it; `None` off a player's pick
    forgone_of: Optional[Callable[[Candidate, list], tuple]] = None
    visit: bool = False     # FIELDWORK: a player means to go round the town, whomever they have named for it (`decision/sheet.py`)
    held: tuple = ()        # `((candidate, its terms), ...)`: what the person's own lines struck, best first, for the player's sheet, which still offers it (`decision/sheet.py`)


def make_chooser(fx: "Fixtures", mint: Callable[[str, str, str], str],
                 verbs: Optional[frozenset] = None,
                 draw: Optional[Callable[[str, str], Any]] = None,
                 watch: Optional[Callable[..., None]] = None) -> Callable[..., list[Act]]:
    """§F2's decision policy as a FACTORY, so `choose(p, view, sensation, ask_budget)` keeps the
    FOUR-parameter signature §26 states while still reaching its params.

    `H-03` is the row: "grade: assumption. THE SHAPE IS RULED (§3 L1, §9, §26); only the weighting
    is open", so §G's discipline applies to the weights and not to this structure.

    Four properties, and each is checked by a test rather than asserted here:
      1. EVERY INPUT IS PERSON-SIDE -- `pursuits` (read through `person_q.crisis_weights`,
         which also reads `scar`), `stance`, `conviction`,
         the View, and the Sensation, which no term reads since REM-44. No World, no resolver-side Query. L2 by
         parameter list.
      2. It CONSUMES `pursuits` and `stance`, which #353 declares as fields and no formula in
         the chain reads -- a carrier nothing consumes is dead state (§22.1's own complaint).
      3. THE PERSON TRIAGES. `ask_budget()` is asked, not imposed; the engine never truncates.
      4. A lookup on one's own interior is indistinguishable from a deliberation at this
         boundary, and the design does not claim otherwise (§F2 property 4).

    ⚠ `mint` IS HERE BECAUSE §F2 TYPES `choose -> Act[]` AND GIVES THE PERSON NO WAY TO MINT ONE.
    An `Act` needs an id, and §33 derives every id from the world seed and the tick -- "unique per
    DRAW, not per operation" -- so a person-side function cannot produce one. That is a real gap
    between §F1's `-> Candidate[]` and §F2's `-> Act[]` and it is registered (`H-74`), not filled:
    the barrier passes a minter closed over the seed and tick, which are the CLOCK, not anybody's
    interior. Same shape as `fx`, and the AST proof still sees no `World`.

    v10 REM-30 (IN-47): the body is two halves with one owner each -- `make_ranker` (what the person
    would do, in order) and `release` (that order packed into scenes and intents) -- so the player's
    development space (`decision/sheet.py`) shares both and differs only in who picks the order.

    B09.13, THE OBSERVER HOOK: `watch(p, q, ranked, terms, sampled) -> None` is called once per deliberation that has a
    question, after the order is sampled and before it is packed. `ranked` is `score_order`'s list, `terms` the parallel
    `score_terms` tuples the chooser itself scored with, `sampled` `_sample_order`'s list -- COPIES of the lists, so a
    watcher that reorders or empties them changes nothing that is packed -- and the return value is ignored (the observer
    rule of ED-IN-0225). `None` (the default) is the chooser as it was. It exists so a reader of "what the chooser saw"
    (`harness/decision_spread.py`, `harness/interactions.py`) is handed it, not a second scoring of the same set."""
    rank = make_ranker(fx, verbs, draw, watch)

    def choose(p: Person, v: View, s: Sensation, ask_budget) -> list[Act]:
        q = getattr(v, "question", None)
        if q is None:
            return []
        allow = ask_budget()
        return release(p, road_to_court(rank(p, v), getattr(allow, "court", None), p, allow, fx), allow, fx, mint, q)
    return choose


def road_to_court(ranked: list, court: Optional[str], p: Optional[Person] = None, allow: Any = None, fx: "Fixtures" = None) -> list:
    """`ranked` with the road to `court` before anything he would rather do (v17 M.D6; `Allowance.court`, the place of a sitting he is called to and must set out for in this stretch, `None`
    where there is none). It is weighed by nothing. A player is shown it first in his offer and may leave it out (`decision/sheet.py`).

    AND A DAY THEY CALLED OTHERS TO IS WEIGHED AGAINST WHAT WOULD KEEP THEM FROM IT (`Reach.misses`: long work, or a journey of their own, that ends too late; an order that sends them off is a graver summons and is not): such a thing is wanted only where it is worth more to
    them than calling the sitting was (`rosters.yaml: occasion_answers`, `matter`). One that is worth less goes last and is not leaned to, so nobody is barred from it and a player may still pick it.
    [ASSUMPTION; Jordan to correct: a day named is worth what naming a court is worth, whatever was called]"""
    if getattr(allow, "named", False):
        leaned, worth = ranked.leans, occasion_worth(fx, OCCASION_ANSWERS["matter"]["steps"])
        late = [c for c in ranked if VERB_TABLE[c.verb].how in ("place", "journey") and ranked.score(c) <= worth and allow.reach(c.verb, _payload_of(c), seat_of(p, c)).misses]
        put_last = {id(c) for c in late}
        ranked[:] = [*(c for c in ranked if id(c) not in put_last), *late]
        ranked.leans = lambda c: id(c) not in put_last and leaned(c)
    if getattr(allow, "away", False) and (waits := [c for c in ranked if (c.operands or {}).get(PUT_OFF) == GRUDGED]):      # ED-FA-0172: no word goes back from the road, so what they would put off is left until they are there
        leaned, later = ranked.leans, {id(x) for c in waits for x in ranked[ranked.index(c):] if x.verb in ANSWER_VERBS and x.subject == c.subject}
        gone = {id(c) for c in waits}
        ranked[:] = [*(c for c in ranked if id(c) not in later), *(c for c in ranked if id(c) in later and id(c) not in gone)]
        ranked.leans = lambda c: id(c) not in later and leaned(c)
    if court is not None:
        ranked.insert(0, Candidate("move", court, {"to": court}))
    return ranked


def whom_it_hurts(p: Person, c: Candidate, fx: "Fixtures", memo: Optional[dict] = None) -> Optional[str]:
    """WHOM A GRAVE ACT (`rosters.yaml: grave_acts`) IS DONE TO, as `p` knows: whom a lie is told against, whom a forged paper names, whoever sits in the post taken, else its subject."""
    ops = c.operands or {}
    return ops.get(LIE_AGAINST_KEY) if c.verb in LIE_VERBS else thought_to_hold(p, c.subject) if c.verb == "revoke" else ops.get("to") if c.verb == "forge" else c.subject


def thought_of(p: Person, c: Candidate, fx: "Fixtures", q: Optional[Question] = None, memo: Optional[dict] = None) -> bool:
    """DOES `c` COME TO `p`'S MIND AT ALL (ED-IN-0656)? Every act does but a grave one (`GRAVE_ACTS`), which needs as much at stake as it is grave (`stake_q.comes_to_mind`), and, to begin a plot against the head of a
    house, somebody of standing (`stake_q.may_head`). Read once for an act and whom it hurts."""
    if c.verb not in GRAVE_ACTS:
        return True
    memo = {} if memo is None else memo
    victim, held = whom_it_hurts(p, c, fx, memo), held_stake(p, c, fx, q, memo)
    begins = c.verb == "conspire" and not any(t.kind == "commit" and t.live and str(t.object).startswith("plot:") for t in p.tenures) and not memo.get(_ANSWERING)
    if c.verb == "conspire" and not memo.get(_ANSWERING) and victim is not None and (beside := (c.operands or {}).get("to")) and not stake_q.trusts_with(p, beside, victim, fx):
        return False
    if begins and held.kind == "aim" and not want_q.has(p, victim, goals_data.want(held.of, fx)):      # to take a post from somebody is to have what they hold; nobody plots against a rival who has done nothing but want the same
        return False
    if c.verb == "warrant" and (victim is None or not _done_something(p, victim, held)):
        return False
    if c.verb == "forge" and (victim is None or not stake_q.refused_throughout(p, victim, fx, held)):
        return False
    if stake_q.gravity(p, c.verb, victim) > stake_q.EVERYDAY and not GRAVE_ACTS[c.verb].get("openly") and not stake_q.no_honest_road(p, victim, fx, held):      # the honest way first
        return False
    return stake_q.comes_to_mind(p, c.verb, victim, fx, held, joining=c.verb == "conspire" and bool(memo.get(_ANSWERING))) and (not begins or stake_q.may_head(p, victim, held))


def _done_something(p: Person, victim: str, held: stake_q.Stake) -> bool:
    """HAS `victim` DONE ANYTHING A LORD COULD HAVE THEM TAKEN FOR, as `p` knows? The powerful call a thing a crime more easily than others (ED-IN-0649), but a wish is no act: a listed wrong; as many of `p`'s own orders refused as an arrest
    waits for (an order refused once, or somebody else's, is no such wrong); or, where `p`'s house is what is at stake, a harm to it as the last thing known of them."""
    wrong = listed_wrong(p.ledger, victim)
    return (wrong is not None and wrong[0].predicate != COMPLIANCE_WITHHELD or orders_refused(p, victim) >= GRAVE_ACTS["warrant"]["refusals"]
            or held.kind == "house" and last_use(p, victim) < 0)


def _charged_with(p: Person, c: Candidate, fx: "Fixtures", q: Optional[Question], memo: dict, victim: Optional[str]) -> bool:
    """IS ANSWERING `c`'S VICTIM `p`'S BUSINESS NOW: a duty of their post the question raises (`GRAVE_DUTIES`), or a wrong they believe of that person which a court would hold somebody for, where they are asked to dismiss them
    (`plea`) or are to have them taken. An order left undone is no such wrong: that is neglect (`stake_q.stake`)."""
    if c.verb not in ("revoke", "arrest", "warrant"):
        return False
    hit = occasion_of(p, c, q, fx, memo)
    if c.verb != "warrant" and hit is not None and hit[1] in GRAVE_DUTIES:
        return True
    if victim is None or c.verb == "arrest" or c.verb == "revoke" and "plea" not in (c.operands or {}):
        return False
    wrong = listed_wrong(p.ledger, victim)
    return wrong is not None and wrong[1] in _HELD_FOR


#: The offences a lord's court holds somebody for (`offences.yaml: civil`).
_HELD_FOR = frozenset(o.id for o in offences() if o.civil == "custody")


def held_stake(p: Person, c: Candidate, fx: "Fixtures", q: Optional[Question], memo: dict) -> stake_q.Stake:
    """WHAT `p` HAS AT STAKE IN THE GRAVE ACT `c` (`stake_q.stake`), worked out once in a deliberation for an act, whom it hurts and what it is for."""
    victim, asker = whom_it_hurts(p, c, fx, memo), (c.operands or {}).get("to") if memo.get(_ANSWERING) else None
    charged, hides = _charged_with(p, c, fx, q, memo, victim), (c.operands or {}).get(LIE_GAIN_KEY) == HIDES
    lords = asker is not None and any(thought_to_hold(p, HEAD_SEAT[f]) == asker for f in office_factions(p) if f in HEAD_SEAT)      # what the head of their house asks their help in is the house's cause
    if (key := ("held", c.verb, victim, charged, hides, lords)) not in memo:
        memo[key] = stake_q.NOTHING if victim is None else stake_q.stake(
            p, victim, fx, serves=1.0 if lords else ambition_pull(p, _ambition_kinds(c.verb), [victim], fx), charged=charged, verb=c.verb, hides=hides)
    return memo[key]


def strike_scruples(p: Person, cands: list, fx: "Fixtures", draw, score_of: Callable[[Any], float]) -> tuple:
    """WHAT I WILL NOT DO (`ED-IN-0606` D): THE ONE STRIKE. `(kept, marked)` for `cands` under the person's own `lines`: a candidate whose verb is one of them is
    struck where their draw `scruple:<verb>:<subject>` falls under `Fixtures line_holds`, and left out of `kept`; else it stands, and doing it crosses the line. `marked` is
    every such candidate as `(candidate, 1.0, score_of(candidate), struck)`, the struck and the standing alike (`make_ranker` keeps them for `Ranked.forgone_of`, `Ranked.held` and
    the fold's `scruple.overridden`). The draw is a function of the person, the key and the tick, so every way of doing one act to one subject gets one answer. No draw REFUSES:
    without one a line would hold always or never. `harness/decision_spread.py::formed_set` calls it on the formed set, so the instrument reads the chooser's candidate set."""
    marked: list = []
    kept = []
    for c in cands:
        if leans_as(c.verb, c.operands) not in p.lines:
            kept.append(c)
            continue
        if c.verb in GRAVE_ACTS and whom_it_hurts(p, c, fx) is not None:      # done to somebody, it was weighed against the principle before this (`thought_of`): it came to mind, so it is not drawn away again, and doing it breaks the principle
            marked.append((c, 1.0, score_of(c), False))
            kept.append(c)
            continue
        if draw is None:
            raise Unspecified("the line's draw", "H-475", needs="`make_chooser(fx, mint, verbs, draw)` with a draw",
                              law="ED-IN-0606 D -- a line holds nine times in ten, which only a draw can say")
        struck = draw(p.id, f"scruple:{c.verb}:{c.subject or '-'}").random() < fx.get("line_holds")
        marked.append((c, 1.0, score_of(c), struck))
        if struck:
            TRACE.note(f"{p.id} will not {c.verb!r}: it is a line of theirs", "H-475")
        else:
            kept.append(c)
    return kept, marked


def settle_and_order(p: Person, cands: list, scores: dict, score: Callable, fx: "Fixtures", draw, most: Optional[Callable] = None) -> tuple:
    """FROM SCORED CANDIDATES TO THE ORDER A PERSON PACKS, in one place (FORMS, v19): one suspect per conclusion, one effort per contested act, the score order, the sampled
    order, and the drawn way of each thing at the head of its places. `make_ranker` and `harness/decision_spread.attribute_top` both call it. Returns
    `(cands, scores, ranked, sampled)`: the kept candidates and their scores, the score order, the drawn order.
    At certain odds (`most` scores with `odds` None) no believed chance holds a term down, and one that is a loss is left out: every effort's score is at or under it."""
    cands, scores = settle_conclusions(cands, scores, p, fx, draw)          # B11.75: where their ledger names several doers, one suspect, drawn by support
    cands, scores = settle_efforts(cands, scores, score, fx, most, p, draw)     # CP-T01-05: the person may put effort behind a contested act (`npc_effort`)
    ranked = score_order(cands, scores)
    appeal = lambda c: scores[id(c)]
    return cands, scores, ranked, lead_with_drawn_ways(_sample_order(ranked, appeal, p, fx, draw), appeal, p, fx, draw)


def make_ranker(fx: "Fixtures", verbs: Optional[frozenset] = None,
                draw: Optional[Callable[[str, str], Any]] = None,
                watch: Optional[Callable[..., None]] = None, declined: Optional[list] = None, ruled: Optional[list] = None) -> Callable[..., list]:
    """`rank(p, v) -> list[Candidate]`: THE SHIPPED POLICY'S ORDER over the person's own candidate set
    -- `opening_set`, narrowed to `verbs`, scored, struck by their own lines, effort-settled and sampled -- and
    nothing packed.

    v10 REM-30 (IN-47): split out of `make_chooser` unchanged, so the automated chooser and the player's
    development space (`decision/sheet.py::development_space`) read ONE candidate set in ONE order: the
    player's sheet offers this list, then what their own lines struck, and a player who takes the list whole is the automated chooser
    (the space's control). `[]` when the View carries no question. Person-side only, as `make_chooser`.
    `watch` is `make_chooser`'s observer hook (B09.13); the sheet watches its own ranking (`decision/sheet.py::development_space`)."""
    def rank(p: Person, v: View) -> list:
        q = getattr(v, "question", None)
        if q is None:
            return []
        cands = opening_set(p, v, q, fx) if declined is None else _opening_set(p, v, q, fx, declined, ruled)      # v19 PAGE, OFFERS: what was declined, from this walk
        if verbs is not None:
            cands = [c for c in cands if c.verb in verbs]
        # `U3`: the person's pursuits are weights over the FIFTEEN (`ED-IN-0261`), so they are projected into
        # the seven-axis basis once per deliberation (IN-08 H9's `scar_weight_shift` is read there). It does not depend on `c`; `deliberation_memo` is its owner.
        # v9 IN-18 `G2`: term 2 by the role the subject plays (`stance_term`; `legacy` is the
        # pre-G2 `stance_toward(p, c.subject)`). `memo` holds one regard per subject per call, and
        # the hoisted axis weights and the `_AIM` cache under tuple keys (`score_terms`).
        memo: dict = deliberation_memo(p, fx, cands)
        unthought = [c for c in cands if not thought_of(p, c, fx, q, memo)]      # ED-IN-0656: what does not come to mind; a player who goes looking for it still finds it
        if unthought:
            out_of_mind = {id(c) for c in unthought}
            cands = [c for c in cands if id(c) not in out_of_mind]
        # CR-17: the person's believed-odds query rides his View (`View.odds`); a View built without one
        # (a test's, a callback's) answers None and the pursuit term stays as it was.
        odds = getattr(v, "odds", None)
        _terms: dict = {}                # id(c) -> the `score_terms` tuple `score(c)` summed: what `watch` is handed
        def score(c: Candidate) -> float:
            # IN-62: the terms have ONE owner, `score_terms`; the score is `score_total` of them.
            _terms[id(c)] = t = score_terms(p, c, fx, memo, odds, q)
            return score_total(t)
        cands = [*cands, *may_put_off(p, cands, fx, memo, q)]
        # ⚠ SCORED ONCE, NOT TWICE. `score` is pure in `c` given the closure, so each candidate is
        # scored once here and `_sample_order` reads it back from `_scores`.
        _scores = {id(c): score(c) for c in cands}
        # AFTER scoring, BEFORE the sample, so a struck candidate's score is known: what the person's own lines strike is out of the order
        # and kept in `marked`, with what they left standing (`Ranked.forgone_of`, for the fold's `loop/resolve.py::_scruple_overridden`).
        cands, marked = strike_scruples(p, cands, fx, draw, lambda c: _scores[id(c)])
        # CP-T01-05 NPC half: the person may put effort behind a contested act (`npc_effort`); `off` is a no-op.
        most = lambda v: ltr_sum(max(0.0, t) for t in score_terms(p, v, fx, memo, None, q))
        struck = [c for c, _, _, out_of_it in marked if out_of_it]
        if unthought and declined is not None:      # a player's own page: what did not come to mind is held with what their lines struck, and marked as breaking one where it does
            _scores.update({id(c): score(c) for c in unthought})
            struck += unthought
            marked += [(c, 1.0, _scores[id(c)], False) for c in unthought if leans_as(c.verb, c.operands) in p.lines]      # crossed if they do it; nothing was given up by what never came to mind
        _, _held_scores, held, _ = settle_and_order(p, struck, {id(c): _scores[id(c)] for c in struck}, score, fx, draw, most) if struck else ((), {}, (), ())
        cands, _scores, ranked, sampled = settle_and_order(p, cands, _scores, score, fx, draw, most)
        _scores.update(_held_scores)         # a seated person may still choose what is held (`Ranked.held`)
        if watch is not None:
            # B09.13: an OBSERVER. Copies, so a watcher that mutates what it is handed changes nothing packed; the return is ignored.
            # `_terms[id(c)]` is the entry `score(c)` last wrote for a LIVE `c` (a kept effort variant stays alive, so its id is not reused).
            watch(p, q, list(ranked), [_terms[id(c)] for c in ranked], list(sampled))
        # `Act.decided`: what spoke for the candidate (`spoke`, on the terms summed above), the occasion by its name (`occasion_of`, the one matcher). Asked lazily by
        # `pack_scenes`, once per act it builds.
        order = tuple(sampled)

        def decide(c: Candidate) -> str:
            # the candidate as the order holds it: the one itself, else (a copy stripped of its effort) the one of its verb and subject. Never looked up by `id` alone, which a new copy can share with a dead object
            held = next((x for x in order if x is c), None) or next((x for x in order if (x.verb, x.subject) == (c.verb, c.subject)), None)
            if held is None:
                return ""
            return "+".join([*spoken_for(p, held, _terms[id(held)], q, fx, memo), *([OATH] if between_oaths(p, held, fx, memo) else [])])

        def forgone_of(lead: Candidate, chunk: list) -> tuple:
            # B10.24: a STRUCK candidate that out-scored the Scene's lead (what he gave up for what he did), and any marked one that
            # this Scene carries (the act the fold looks for). `(verb, subject, margin)`, in the order struck.
            if not marked or id(lead) not in _scores:
                return ()
            lead_score = _scores[id(lead)]           # the effort-settled score: what the Scene's lead scored
            carried = {(c.verb, c.subject) for c in chunk} | {(lead.verb, lead.subject)}
            return tuple((c.verb, c.subject or "", margin) for c, margin, score, struck in marked
                         if (c.verb, c.subject) in carried or (struck and score > lead_score))
        out = Ranked(sampled)
        out.decide = decide
        out.forgone_of = forgone_of
        out.held = tuple((c, _terms[id(c)]) for c in held)
        out.score = lambda c: _scores[id(c)]
        out.leans = lambda c: out.score(c) > 0
        return out
    return rank


def release(p: Person, ranked: list, n_scenes: int, fx: "Fixtures", mint, q: "Question") -> list:
    """A person's ORDERED candidates, as the scenes they spend a budget of `n_scenes` on. The one owner of that step for both choosers: the automated
    (`make_chooser`, over `make_ranker`'s order) and the player's (`decision/sheet.py`, over the player's).
    `pack_scenes` is read BY BARE NAME here, so a rebind of `decision.choose.pack_scenes` reaches both."""
    # §26.3: the PERSON triages: what is packed is his own choice of what to leave undone, taken against an allowance he ASKED for (`n_scenes`, `ask_budget()`'s
    # `Allowance`) -- not an engine truncating a tail. v17 M.C: he chooses what he will do in this stretch, and all of it is released.
    return pack_scenes(p, put_off_first(p, owed_first(p, settle_answers(ranked), n_scenes, fx, q), n_scenes, fx), n_scenes, fx, mint, occasion=q)      # B43.11: a writ is answered once, for either chooser


def put_off_first(p: Person, ranked: list, allow, fx: "Fixtures") -> list:
    """WHAT HE PUT OFF COMES FIRST WHEN HE NEXT CHOOSES: an order he sent word of that it waits, and has not answered since, is answered before any new business, the longest put off first, whichever of obeying and refusing
    he ranks the higher: or "not now" would be a no that nobody hears. The road to a court still comes before it, and where the answer takes them away, so does whatever they would do first that takes no day. A player's own order (no `leans`) is left as they named it."""
    leans = getattr(ranked, "leans", None)
    last = {c.subject: c for c in p.ledger if c.doer == p.id and c.predicate in (*WRIT_ANSWERED_KINDS, COMPLIANCE_DEFERRED)} if leans is not None else {}
    allow = Allowance.of(allow, fx)
    waits = sorted((c for c in last.values() if c.predicate == COMPLIANCE_DEFERRED), key=lambda c: (c.when, c.lap))
    answers = [a for c in waits if (a := next((x for x in ranked if x.verb in ANSWER_VERBS and x.subject == c.subject), None)) is not None]
    if not answers:
        return ranked
    first = 1 if getattr(allow, "court", None) is not None else 0
    rest = [c for c in ranked[first:] if not any(c is a for a in answers)]
    reach = lambda c: allow.reach(c.verb, _payload_of(c), seat_of(p, c))
    roads = [a for a in answers if reach(a).leaves]
    ahead = next((n for n, c in enumerate(rest) if (r := reach(c)).leaves or r.days), len(rest)) if roads else 0      # an answer that takes them away goes after what takes no day: what they send before they ride
    out = Ranked([*ranked[:first], *(a for a in answers if a not in roads), *rest[:ahead], *roads, *rest[ahead:]])
    out.decide, out.forgone_of, out.leans = ranked.decide, ranked.forgone_of, lambda c: any(c is a for a in answers) or leans(c)
    return out


def owed_first(p: Person, ranked: list, allow, fx: "Fixtures", q: "Question") -> list:
    """A WRITTEN ANSWER OWED TO SOMEONE WHO ASKED IS PACKED BEFORE A PAPER NOBODY ASKED FOR, whatever the scores say between them (29 December; the written cap stands). Only the written
    candidates trade places among themselves: each keeps the position the order gave the writing, the owed ones first. A player's own order (no `leans`) is left as they named it."""
    if q is None or getattr(ranked, "leans", None) is None:
        return ranked
    put_to = tuple((i, n) for i, n in q.occasions if OCCASION_ANSWERS.get(n, {}).get("asking"))      # only what a person has put to them
    if not put_to:
        return ranked
    asked = replace(q, occasions=put_to)
    owes = [i for i, c in enumerate(ranked) if occasion_of(p, c, asked, fx) and ranked.leans(c)]
    if not owes:
        return ranked
    allow = Allowance.of(allow, fx)
    def writes(c) -> bool:
        return spends_form(allow.reach(c.verb, _payload_of(c), seat_of(p, c)).form, c.verb) == WROTE

    owed = {i for i in owes if writes(ranked[i])}
    if not owed:
        return ranked
    written = [i for i, c in enumerate(ranked) if i in owed or writes(c)]
    out = Ranked(ranked)
    for slot, i in zip(written, [*(i for i in written if i in owed), *(i for i in written if i not in owed)]):
        out[slot] = ranked[i]
    out.decide, out.forgone_of, out.leans = ranked.decide, ranked.forgone_of, ranked.leans
    return out


def _payload_of(c: "Candidate") -> Optional[dict]:
    """WHAT A COMPUTED ACT CARRIES: its subject, and the operands its verb's cell names.

    ⚠ `subject` STAYS EVEN WHEN NO CELL BINDS IT, because it is not only an operand. `act_refs`
    reads it to say what an act NAMES, `claim_subjects` reads it to say what a deposit is ABOUT,
    and `tell` -- whose `writes:` is empty by design -- has nothing else that knows what was told.
    Dropping it for a verb whose requirement happens not to mention `subject` would break the
    causal graph for the one verb the corpus most relies on.

    ⚠ `H-134`: A Candidate formed among several seats carries `VIA` in its operands, and it STAYS on
    the payload -- not as a binding (`binding_of` drops it; `Act.via` is what the fold reads) but
    because `loop/deliberate.py::_qualify_by_day` re-mints the id with `act_key` from the payload,
    seeing no Candidate, and two acts of one person through two seats must not share an id.
    `opportunity_key` reads the same payload and deliberately ignores the seat (`data/verbs.py`)."""
    d = dict(c.operands or {})
    d.pop(ISSUER_SEAT_KEY, None)      # ED-FA-0059: a scoring input, no part of what the act says
    d.pop(PLEADER_KEY, None)          # v19 PLEA: likewise
    if c.subject:
        d.setdefault("subject", c.subject)
    return d or None


VISIT = "visit"       # `pack_scenes`' name for the one scene a day about a whole town is


def pack_scenes(p: Person, ranked: list, allow: int, fx: "Fixtures", mint,
                occasion: Optional["Question"] = None, visit: bool = False) -> list:
    """v17 M.C: WHAT HE WILL DO IN THIS STRETCH, IN THE ORDER HE CHOSE IT: down his ranked candidates, each a scene of its own or one more thing done in a meeting or a day about the place already packed.

    `allow` (`decision/budget.py::Allowance`) says what he may still do and how each act would reach. What a candidate costs is read off `data/days.py::Reach` and nowhere else:

      * a MEETING with something marked `scene` in it (a fight among them) is one of the five he may start, any other one of his five small ones (v19 FREE WORDS); what else he would do with the same person joins it, up to `interactions_per_scene` slots (R11, X1);
      * a WRITTEN PIECE is one of his five and takes no days; an order and a first reply spend neither (R13, X5, X21);
      * a JOURNEY takes the days of its road, runs on into the next season where it must, and is the last thing he does in the stretch, but for what he does at a court he rode to and will be at in time: what else is at its far end he does not know yet;
      * a SMALL THING said or asked joins a meeting with that person, or else A DAY ABOUT THE PLACE he is in, which holds as many as a meeting does, to whoever is there (M.D9);
        a word to someone he has heard holds an office is a meeting (`queries/world_q.py::reach_query`);
      * everything else takes its days. What is done at a court somebody called shares one sitting, the row's days once, or none where he had promised them (M.D6).

      * A VISIT (ED-FI-0059, Jordan: every conversation of a town in one day, for one of his five): where he would speak to as many people of the town he is in as a meeting holds things
        (`Reach.visits`: nobody above him, nothing marked `scene`), he goes round it in a day instead. It holds any number of them, and with each as much as a meeting would, but he presses one person once in it (ED-FI-0060, `VerbRow.presses`). The stretch is
        then packed again so (`visit`). [ASSUMPTION; Jordan to correct: three people make it worth a scene];
      * LONG WORK holds him in its place until its days are done, over the season's end if need be; beside it he writes, meets who is there and sits in a court there, a day longer
        for each such day, and what else he would do waits until it ends, and is packed last (M.D8, X4; `data/days.py::take_days`). He gives it his days and no effort beside them.

    One seat is offered, taken or claimed once a stretch: what came of it he hears before the next, and a second name for a seat already filled would be refused (v19 small offices; `confer.held`).
    [ASSUMPTION; medium; Jordan to correct; revert: drop the `SEAT_CONTESTS` test.]

    A thing that would begin after the stretch's last day waits for the next stretch, where he is asked again; anything but long work that would run past the season's end is not begun.
    An order he would obey and cannot begin in the stretch he PUTS OFF (M.D5): it stays in his hands, and its giver hears once that it waits.
    What he has done this season, or been refused with nothing new heard since, he does not pack (`Allowance.done`).

    THE FIVES ARE A LIMIT, NOT A QUOTA, so the computed chooser asks two more things [ASSUMPTION; Jordan to correct; revert: drop `leans`]: of everything after what he would
    do first, that he leans to it at all (a score above 0; `Ranked.leans`), and of an order, which has no price, that one about one matter goes to one person a stretch (the ranking
    forms one `issue` per matter and executor: 210 for one ruler on three matters, seed 0). So a man who cares for nothing does one thing in each stretch and no more, and gives no
    aim up to fill his five. A player's own pick is asked neither.

    `H-78`: `scene_packing_rule` is `greedy` (his order; shipped), `one_per_scene` (nothing joins a meeting) or `by_subject` (his order, what shares a subject taken together)."""
    visit = visit or getattr(ranked, "visit", False)
    order = ranked              # as it was handed in: a second packing needs what it carries (`Ranked.leans`), which the filters below drop
    rule = fx.get("scene_packing_rule")
    require_member(
        rule,
        SCENE_PACKING_RULES,
        f"scene-packing rule {rule!r} is not in the roster",
        "H-78",
        law="H-78 -- nothing in the chain says WHICH interactions share a scene, so a rule "
            "outside the roster is a fourth answer nobody declared")
    per = fx.get("interactions_per_scene")
    width = 1 if rule == "one_per_scene" else (len(ranked) if per is None else per)
    allow = Allowance.of(allow, fx)

    decide = getattr(ranked, "decide", None)        # a `Ranked`'s: what decided a candidate (`Act.decided`); `None` of any other list
    forgone_of = getattr(ranked, "forgone_of", None)    # a `Ranked`'s: what their own lines struck (`Scene.forgone`, B10.24); `None` of any other list
    leans = getattr(ranked, "leans", None)          # the computed order's: whether he leans to it; `None` of a player's pick

    def act(c: "Candidate", form: str, prev: Optional["Candidate"]) -> "Act":
        # THE CANDIDATE'S SUBJECT AND OPERANDS REACH THE ACT (`_payload_of`), which is what makes the fold bind what the person bound (`H-94`, `W-C`).
        # G3: AND THE SEAT IT IS EXERCISED THROUGH: `seat_of`, the seat `opening_set` formed it for (`H-134`), else the one `person_side_eligible` admitted it on.
        # `T4`: the id is of `act_key` -- the subject, plus `tell`'s hearer; `H-134`: plus the seat, for a Candidate formed among several.
        # B08.04: `after` -- the bands of the interaction packed just before it, where it hangs on them (`hangs_on`).
        return Act(mint(p.id, c.verb, act_key(c.verb, c.subject, c.operands)), p.id, c.verb, payload=_payload_of(c), via=seat_of(p, c), form=form,
                   after=None if prev is None else hangs_on(prev, c))

    def handed(a: "Act", form: str) -> "Optional[Act]":
        """v19 AGREEMENTS (D5, `ED-SC-0102`: the paper passes into the other's hands in that meeting): WHERE HE DRAWS UP TERMS WITH THE OTHER SIDE IN THE ROOM (a meeting with that
        person), THE HAND-OVER IS HIS NEXT ACT IN IT -- his own `give` of that paper (`rosters.yaml: delivery_sourced`), packed in the same scene, so it costs no second meeting (`ED-IN-0600`).
        The paper is the one the drawing mints (`rec:<act id>`, `_mint_document`); a lost drawing leaves the `give` nothing and it is refused. `None` for every other act, and for a peace
        by letter, which travels. It is added after everything he chose and fills no slot of the meeting (`Scene.slots`), so it never pushes a chosen act out of it.
        [ASSUMPTION; medium; Jordan to correct; revert: return `None`.]
        FORGERY: and a paper forged to be handed to someone standing here (`SHOWN_KEY`) is slipped to them the same way, as a small thing (`loop/deliberate.py` stamps it so)."""
        d = a.payload or {}
        drafting = form == DRAFT
        to = d.get(SHOWN_KEY) if drafting else d.get("to")
        if not drafting and (a.verb not in TERMS_DRAFTED or form != MET or d.get(FORM_KEY) == PEACE_LETTER):
            return None
        if not to or to == p.id:
            return None
        verb, = DELIVERY_SOURCED
        paper = f"rec:{a.id}"
        return act(Candidate(verb, paper, {"subject": paper, "to": to}), SMALL if drafting else form, None)

    # v19 JOINING: SOMEBODY IS RAISED FOR A SEAT OR IT IS OFFERED TO THOSE KNOWN, not both in one stretch, or whoever is here takes it before the one raised for it has arrived.
    # Which it is, the first offer they have not already made or been refused says, of those they can make at all (ED-FA-0141: one who may not take it, or is beyond the letters they have left,
    # had kept anybody from being sent for); a player's own picks are all theirs.
    standing: dict = {}     # `house_standing`'s memo
    if leans is not None:
        raising = lambda c: _raised_for(str((c.operands or {}).get("to")), c.subject)

        def open_to(c: "Candidate") -> bool:
            how = (c.verb, _payload_of(c), seat_of(p, c))
            r = allow.reach(*how)
            return not r.shut and allow.left().get(spends_form(r.form, c.verb), 1) > 0 and not allow.done(*how)
        # ED-FA-0141: nobody who has turned a post down this year is offered it again; a player may still ask
        no_to = functools.cache(lambda seat: declined_post(p, seat))
        ranked = [c for c in ranked if c.verb != "confer" or (c.operands or {}).get("to") not in no_to(c.subject)]
        benches: dict = {}      # nor is anybody offered a second seat on a bench they are known to sit on
        ranked = [c for c in ranked if c.verb != "confer" or not any(one_bench(s, c.subject) for s in _posts_of(p, str((c.operands or {}).get("to")), c.subject, benches))]
        # ED-FA-0141: WHO IS AT HAND IS ASKED BEFORE ANYBODY IS SENT FOR: somebody sent for before, or here with them now, whom they rate no lower than
        # somebody nobody knows (`fit_term`, whose 0 that is): so nobody who has a post, and nobody of another house unless liked or able enough to make up for it (the coordinator, 2027-01-01). At `confer_fit_weight` 0, the control, nobody is rated and anybody at hand will do
        here = set(present_persons(p.ledger, p.id))
        at_hand = lambda c: ((who := c.operands["to"]).startswith(NEWCOMER_PREFIX) or who in here) and who != p.id and fit_term(p, c, fx, standing) >= 0
        served = {c.subject for c in ranked if c.verb == "confer" and not raising(c) and at_hand(c) and leans(c) and open_to(c)}
        ranked = [c for c in ranked if c.verb != "confer" or not raising(c) or c.subject not in served]
        first: dict = {}
        for c in ranked:
            if c.verb == "confer" and c.subject not in first and open_to(c):
                first.setdefault(c.subject, raising(c))
        ranked = [c for c in ranked if c.verb != "confer" or raising(c) == first.get(c.subject, raising(c))]

    if rule == "by_subject":
        groups: dict = {}                # first appearance in the ranked list, never the subject's ID: a name is not a rank
        for c in ranked:
            groups.setdefault(c.subject or "", []).append(c)
        ranked = [c for g in groups.values() for c in g]

    left = allow.left()
    day, held, scenes, ordered, away = allow.day, allow.held, [], set(), allow.away
    joins: dict = {}                     # whom he meets, or the one sitting -> the scene that has it
    replied: set = set()      # v19 PLEA: the petitions answered in writing in this stretch
    packed, answered = set(), set()      # the opportunities he has taken in this stretch, one each a season (`opportunity_key`), and whom he has answered on what (`first_reply`)
    begun: set = set()                   # what the long work he chose is on, begun or waiting its turn (`after_work_on`)
    waiting: list = []                   # what waits for the end of the work that holds him: placed last, so the days he has beside it are not lost to it
    gone = None                          # the journey he sets out on, if he does
    spoken: dict = {}                    # whom of the town he would speak to -> how much of a meeting it fills

    named: set = set()      # the seats he has a name for that he has not yet put forward
    answers: dict = {}      # `occasion_of`'s memo: the question's occasions a verb answers, read once a packing

    def wait(c: "Candidate") -> None:
        """v17 M.D5: `c` cannot be begun in this stretch. Where it is an order he would obey, he sends word back that it waits, the first time: the same act marked `PUT_OFF`, which takes no
        day, and which goes before he does. Of anything else nothing is said."""
        row = VERB_TABLE.get(c.verb)
        if (row is None or COMPLIANCE_DEFERRED not in row.emits or allow.away
                or any(x.subject == c.subject and x.predicate == COMPLIANCE_DEFERRED and x.doer == p.id for x in p.ledger)):
            return
        later = c if put_off(c.operands) else Candidate(c.verb, c.subject, {**(c.operands or {}), PUT_OFF: True})
        at = scenes.index(gone) if gone is not None else len(scenes)
        scenes.insert(at, _Packed([act(later, OWN, None)], [later], 0, c, day if gone is None else gone.at, False))
        packed.add(opportunity_key(c.verb, c.subject, _payload_of(c)))

    # LOOK FIRST, ANSWER AFTER: where he would both answer a complaint and send somebody to ask about it, the sending comes before the answer, which then waits for their word (`world_q.answers_waiting`); where
    # nobody is sent after all it is given in its own place. Not in the season's last stretch, which is the answer's own.
    asks_after = {c.operands["about"] for c in ranked if c.verb == "dispatch" and (c.operands or {}).get("about") and (leans is None or leans(c))} if allow.last < allow.end else ()
    matter_of = {row[0]: row[2] for row in (i.split(ERRAND_SEP) for i, name in occasion.occasions if name == "plea_ask") if row[2] in asks_after} if asks_after and occasion is not None else {}
    answers_to = lambda c: matter_of.get((c.operands or {}).get("plea"))
    for about in dict.fromkeys(filter(None, map(answers_to, ranked))) if matter_of else ():
        at = next(n for n, c in enumerate(ranked) if answers_to(c) == about)
        late = [c for c in ranked[at:] if c.verb == "dispatch" and (c.operands or {}).get("about") == about]      # one he wanted more than the answer keeps its place
        ranked = ranked[:at] + late + [c for c in ranked[at:] if c not in late]

    for n, c in enumerate(chain(ranked, waiting)):
        # Past what he would do first he does only what he leans to: none of his five is used up for its own sake, and no unwanted thing joins a meeting. Word that an order waits is
        # nothing done (v17 M.D5). `leans` is asked LAST: the ride to a court (`road_to_court`) heads the order and has no score.
        if leans is not None and any(not put_off(sc.acts[0].payload) for sc in scenes) and not leans(c):
            continue
        payload, seat = _payload_of(c), seat_of(p, c)
        if matter_of and (about := answers_to(c)) is not None and any(x.verb == "dispatch" and (x.payload or {}).get("about") == about for sc in scenes for x in sc.acts):
            continue
        offer = (c.operands or {}).get(ISSUER_SEAT_KEY)
        chance = ("offer", offer[1]) if isinstance(offer, tuple) else opportunity_key(c.verb, c.subject, payload)      # v19 REGARD: a yes and a no to one offer are one answer, the first he packs
        if leans is not None and c.verb in SEAT_CONTESTS:
            chance = (c.verb, c.subject)      # one name a seat, whoever it is (`opportunity_key` counts each conferee apart)
            if c.verb == "succeed" and c.subject in SEAT_ROW_BY_ID:
                chance = (c.verb,)            # one claim opens every seat they may claim (`_eff_succeed`), so naming them one by one would be extra draws at the same seats
            to = (c.operands or {}).get("to")
            if to and not allow.done(c.verb, payload, seat) and not allow.reach(c.verb, payload, seat).shut:      # one sitting with him joins a meeting where those he would sooner name have none: that is no reason to name an enemy of his house
                if c.subject in named and house_standing(p, to, fx, standing) == IN_ARMS_STANDING:
                    continue
                named.add(c.subject)
            if to == p.id and any(t.kind == "hold" and t.live and t.object == c.subject for t in p.tenures):
                continue                      # v19 DEPUTIES: handing a seat they hold to themselves is nothing
        town = (c.operands or {}).get("to") if leans is not None and c.verb in SEAT_CONTESTS and SEAT_ROW_BY_ID.get(c.subject, {}).get("post") == "Lord" else None      # v19 DEPUTIES: one town to one person
        errand = None       # a levy for one store's want is one errand, whichever town it falls on: a second is weighed once he has heard what the first brought in
        if payload and AMOUNT_SHARE_KEY in payload:
            errand = ("levy", treasury_of(p, seat), payload.get("kind"))
        # v19 OFFICE CARDS: AND A CARD'S ANSWER (`occasion_answers`' `once`) IS ONE ANSWER ABOUT ONE ID, HOWEVER MANY IT MAY BE SAID OR DONE TO: the first he packs, so a telling offered once a hearer is one telling.
        if leans is not None and occasion is not None and (hit := occasion_of(p, c, occasion, fx, answers)) and OCCASION_ANSWERS[hit[1]]["once"]:
            chance = ("card", hit[1], c.verb, hit[0])
        # `ED-IN-0627`: HIS ARMY DRILLS OR MARCHES, never both in a season (`world_q.at_drill` refuses the march), so the first of the two he packs is the one.
        drills = c.verb == "order_unit" and occasion is not None and (c.subject, "drill") in occasion.occasions
        season = "army's season" if leans is not None and (c.verb == "march" or drills) else None
        keys = {chance, errand, ("town", town) if town else None, season} - {None}
        if keys & packed or allow.done(c.verb, payload, seat):
            continue
        if put_off(c.operands):      # ED-FA-0172: what he chose is to send word
            wait(c)
            continue
        r = after_work_on(first_reply(allow.reach(c.verb, payload, seat), c.subject, answered), c.subject, begun)
        if r.shut:          # v19 COURT: not to be done this stretch (`world_q.reach_query`)
            continue
        if r.leaves and any(x.verb == "motion" for sc in scenes for x in sc.acts):
            continue        # v19 MOTION: having just named a day they set out on no road before they know it; from the next stretch `reach_query` holds the roads to it
        if away and not (r.form == SITTING and not r.days):
            wait(c)
            continue
        if r.form == WORK:
            begun.add(c.subject)         # before it may wait itself: what rests on it waits behind it
        if (r.days or r.walks) and not r.beside and held >= day and n < len(ranked):
            waiting.append(c)
            continue
        need = 1 + (c.operands or {}).get(EFFORT, 0)
        rounds = visit and r.visits and (VISIT in joins or left[MET] > 0)
        if rounds and (spoken.get(r.other, 0) + need > width or VERB_TABLE[c.verb].presses and VISIT in joins and any(VERB_TABLE[x.verb].presses for x in joins[VISIT].lead)):
            rounds = False               # ED-FI-0060: one press in a visit, and with each person a meeting's worth; what is past that is a meeting of its own
        if r.visits:
            spoken[r.other] = spoken.get(r.other, 0) + need
        together = VISIT if rounds else (SITTING, r.court) if r.form == SITTING else r.other if r.form in (MET, SMALL) else None
        sc = joins.get(together)
        if r.form == SMALL and not rounds and (sc is None or sc.slots + need > width):
            sc = joins.get(SMALL)        # no meeting of theirs has room for it: the day he goes about the place he is in
        if sc is not None and sc.beside and not r.beside:
            sc = None                    # what his work does not let him do is no part of a meeting beside it
        if sc is not None and (rounds or sc.slots + need <= width):
            # v19 FREE WORDS: a marked act joining a small meeting makes it a scene, if he has one left
            turns = r.form == MET and VERB_TABLE[c.verb].scene and not any(VERB_TABLE[x.verb].scene for x in sc.lead)
            if turns and left[MET] <= 0:
                continue
            longer = max(0, r.days - sc.days)
            after = [x for x in scenes[scenes.index(sc) + 1:] if x.days]
            if longer and (sc.at + r.days - 1 > allow.end or any(
                    x.at + longer > allow.last or (x.acts[0].form != WORK and x.at + longer + x.days - 1 > allow.end) for x in after)):
                continue                 # to stay on for it would push out what he ranked above it
            for x in after:
                x.at += longer
            if turns:
                left[MET] -= 1
                left[TALK] += 1
            sc.acts.append(act(c, r.form, None if rounds or sc.acts[0].form == SMALL else sc.lead[-1]))      # among people met in passing one thing hangs on no other
            sc.lead.append(c)
            sc.days += longer
            day += longer
            held += longer if held >= sc.at else 0
            packed |= keys
            continue
        spend = MET if rounds else spends_form(r.form, c.verb)
        plea = (c.operands or {}).get("plea")
        if plea is not None and spend == WROTE:      # v19 PLEA (Jordan: letters are capped, they do not eat what a person may do): an owed answer takes none of the five, and a petition gets one
            if plea in replied:
                continue
            replied.add(plea)
            spend = None
        if spend in left and left[spend] <= 0 or r.calls and left[MET] <= 0:
            continue
        if r.form == ORDER and leans is not None and (c.verb, c.subject) in ordered:
            continue
        carried = c
        if r.form == WORK and need > 1:      # H-2355 [ASSUMPTION; Jordan to correct; revert: drop this branch]
            carried = Candidate(c.verb, c.subject, {k: v for k, v in (c.operands or {}).items() if k != EFFORT})
        a = act(carried, r.form, None)
        days = days_taken([a], [r])
        at, free, holds = take_days(day, held, days, r.form, r.beside, r.walks)
        if days and r.form != WORK and not r.leaves and at + days - 1 > allow.end:
            # An act at effort that no longer fits is done without it, as one the budget could not carry was; anything else waits.
            if need == 1:
                wait(c)
                continue
            carried = Candidate(c.verb, c.subject, {k: v for k, v in (c.operands or {}).items() if k != EFFORT})
            a = act(carried, r.form, None)
            days = days_taken([a], [r])
            at, free, holds = take_days(day, held, days, r.form, r.beside)
            if at + days - 1 > allow.end:
                wait(c)
                continue
        if (days or r.walks) and at > allow.last:      # a walk takes no day and is still made in one: after his last, it would be folded before that day's business
            wait(c)                      # his days in this stretch are gone, or his work has them: it waits
            continue
        sc = _Packed([a], [carried], days, c, at, bool(days) and held >= at)
        day, held = free, holds
        scenes.append(sc)
        packed |= keys
        if r.form == REPLY:
            answered.add((r.other, c.subject))
        if spend in left:
            left[spend] -= 1
        if r.calls:
            left[MET] -= 1
        if r.form == ORDER:
            ordered.add((c.verb, c.subject))
        if (together is not None or r.form == SMALL) and width > 1:
            joins[SMALL if r.form == SMALL and not rounds else together] = sc
        if r.leaves and not away:
            away, gone = True, sc
    if not visit and 1 < width <= len(spoken) and int(allow) > 0:
        return pack_scenes(p, order, allow, fx, mint, occasion, visit=True)
    for sc in scenes:
        for a, c in zip(sc.acts, (sc.first, *sc.lead[1:])):
            a.decided = "" if decide is None else decide(c)
        for a in tuple(sc.acts):
            if (give := handed(a, a.form)) is not None:
                sc.acts.append(give)
    # `occasion=` IS NOT DECORATION: `choose` already holds the question, and dropping it here is what left the act with no route back to what raised it (`N3`).
    return [Scene(mint(p.id, "scene", str(n)), p.id, sc.acts, occasion=occasion, days=sc.days,
                  forgone=() if forgone_of is None else forgone_of(sc.first, sc.lead), visit=sc is joins.get(VISIT)) for n, sc in enumerate(scenes)]


class _Packed:
    """One scene while `pack_scenes` fills it: its acts, the candidates they were taken from (`lead`, a stripped copy where one was made), its days, the candidate
    that opened it as the ranker holds it (`first`), the day it begins (`at`) and whether long work holds him that day (`beside`)."""
    __slots__ = ("acts", "lead", "days", "first", "at", "beside")

    def __init__(self, acts: list, lead: list, days: int, first: "Candidate", at: int, beside: bool):
        self.acts, self.lead, self.days, self.first, self.at, self.beside = acts, lead, days, first, at, beside

    @property
    def slots(self) -> int:
        return sum(1 + effort_of(a) for a in self.acts)

"""Plan position IN-12 step 7 (`workplans/valoria_master_workplan_v9_part5.md`), #453 §10.4 step 7 --
`covenant`: a seat mints a `dispensation` whose `terms` is an uttered Proposition (K-54), hands it on by
`give`, and the addressee accepts by his own `commit`, FORMED FROM THE HELD DISPENSATION.

⚠ A PROPERTY, NOT A REALM COUNT. Every test drives the chain on a HAND-BUILT world through the real
formation (`questions_for` -> `opening_set`), the real packer (`pack_scenes`) and the real fold
(`SeasonDriver.resolve`), and WITNESS's real content deposit; NO TEST HERE ASSERTS THAT `covenant`
EXECUTED IN THE SEED-0 REALM (v9 §0.5, RULED 2026-10-13 *"Relax exit rules"*).

What each block proves, and the control that stops it passing vacuously:

  1. THE ROW: resolvable, `remit:issue` only, counterparty `to`, mints through the shared mint (so it
     opens the maker's `hold`), declared `uncelled:` with its reason (not celled by the producer).
  2. THE MINT, THROUGH THE REAL FOLD: a `covenant` exercised through a seat granting `issue` writes
     `covenant.offered` and a `dispensation` whose `terms` is the Proposition and whose `to` is the
     counterparty, held by the maker alone. CONTROLS, each ONE change: the subject is no Proposition
     (a person); the counterparty is the maker; no seat exercised.
  3. THE FALSIFIER (#453 §10.4 step 7, verbatim: *"the addressee's `commit` to the covenant's
     Proposition, formed from the held dispensation after a `give`"*): utter -> covenant -> give ->
     WITNESS -> the addressee's own `questions_for` -> `opening_set` -> `pack_scenes` -> the fold, and
     `commitment.made` on the Proposition is in `w.log` with his live `commit` edge. CONTROL: the same
     addressee BEFORE the give forms no `commit` on it (the route is the held Record, not the
     utterance).
  4. THE ROUTE IS A ROSTER LINE, AND THE LOADER POLICES IT: `rosters.yaml: terms_sourced` names `commit`;
     with it emptied the falsifier's formation is gone (the MUTATION, run in-test); a line naming a kind
     no held writ is stamped as, no kind, or no verb is refused by its loader.

MUTATIONS, run at the build 2026-10-20 (each RED, then restored and GREEN):
  * `decision/options.py::opening_set`'s `terms_sourced` widening deleted (equivalently `TERMS_SOURCED`
    emptied, which block 4 does in-test) -> block 3's falsifier RED (no `commit` Candidate on the
    Proposition).
  * `loop/effects_information.py::_eff_covenant` minting with the content's `terms` replaced by the
    counterparty -> block 2's mint assertion and block 3's falsifier RED.
"""

from __future__ import annotations

import dataclasses

import pytest

from ..data.instruments import tie_of

from ..data import verbs as VERBS
from ..data.matrix import Step, WriteClass
from ..data.rosters import FACTION_BY_PROP, FACTION_CREED, HEAD_SEATS, PURSUIT_AXES, SEEN_PREDICATE, table, table_meta
from ..data.verbs import _OPENERS_FROM_EFFECTS, VERB_TABLE
from ..decision import assemble
from ..decision.budget import Allowance
from ..decision.choose import pack_scenes
from ..decision.options import _form_fan, opening_set
from ..gaps import Forbidden
from ..harness import probes as P
from ..loop.driver import SeasonDriver, mint_token, resolvable_verbs
from ..epistemic import Seen
from ..data.days import MET, WROTE
from ..queries.person_q import _COMMIT_OPEN_KINDS
from ..queries.world_q import stand_together, breaches, covenant_in_force, hold_force, questions_for, reach_of, terms_in_hand, terms_to_hand
from ..seam.contest import Resolution
from ..data.fixtures import DEFAULT_FIXTURES
from ..state.carriers import Act, Candidate, Claim, Person, Tenure
from .test_in10_record_operands import _acts, _resolve
from ._seat_at_success import give_at_success  # noqa: F401  (the fixtures; their reasons are in their module)

pytestmark = pytest.mark.usefixtures("give_at_success")   # B28.02: the covenant's hand-over is folded at Success; B28.09: so is its drafting (`_seat_at_success.py`); the addressee's commit is the question

SEAT, DUKE = "off_duke", "p_high"          # grants `issue`; seated at S
OTHER = "p_king"                           # the counterparty, moved to S so a `give` can reach him


def _kinds(events):
    return [e.kind for e in events]


def _world():
    """`tiny_world` at a MATTER barrier, the counterparty standing where the Duke stands (S) so the
    `give`'s `with` conjunct admits him -- the one edit to the fixture, made on his own edges."""
    w = P.tiny_world()
    for t in w.persons[OTHER].tenures:
        if t.live and t.kind in ("contain", "reside"):
            t.object = "S"
    d = SeasonDriver(w)
    d.matter(mint_token(w, WriteClass.MATTER), [])
    return w, d


def _utter(w, d, key="cv_u"):
    from ._utter_helpers import utter_logged          # B25.06: `utter` is typed (`holds`) and drawn -- the act names its subject (the speaker, the effect's default), holds a claim on it, and folds at the undrawn band
    assert _kinds(utter_logged(w, d, Act(id=key, actor=DUKE, verb="utter", payload={"subject": DUKE}))) == ["proposition.uttered"]
    return f"prop:{key}"


def _covenant(subject, to=OTHER, via=SEAT, key="cv_c", actor=DUKE):
    return Act(id=key, actor=actor, verb="covenant", via=via, payload={"subject": subject, "to": to})


def _live(w, pid, obj):
    return sorted(t.kind for t in w.persons[pid].tenures if t.object == obj and t.live)


# ======================================================================================
# 1 -- THE ROW
# ======================================================================================

def test_covenant_is_a_resolvable_remit_issue_verb_that_opens_hold_and_has_alignment_cells():
    row = VERB_TABLE["covenant"]
    assert row.eligibility == ("remit:issue",), "an `own` alternative would let anyone mint a treaty (K-14)"
    assert row.beneficiary == "to" and row.counterparty == "to"
    assert row.stratum == "social", "a `binding_decision` row's kinds are chronicled by kind"
    assert row.writes == ("Record.exists", "Record.stages", "Proposition.exists", "Tenure.since")
    assert row.emits == ("covenant.offered",)
    assert "covenant" in resolvable_verbs()
    assert "covenant" in _OPENERS_FROM_EFFECTS["hold"], _OPENERS_FROM_EFFECTS["hold"]
    assert row.requires_typed.known_person_operands() == ("to",), "the counterparty fans over known persons"
    # v19 WANTS: it has alignment cells, so a person's nature bears on it
    cells = table("alignment")
    assert [ax for ax in PURSUIT_AXES if cells[ax].get("covenant")]


# ======================================================================================
# 2 -- THE MINT, THROUGH THE REAL FOLD
# ======================================================================================

def _move(w, pid, rung):
    """Move `pid` on his own `contain`/`reside` edges (the fixture edit `_world` makes)."""
    for t in w.persons[pid].tenures:
        if t.live and t.kind in ("contain", "reside"):
            t.object = rung


def test_a_covenant_mints_a_dispensation_naming_the_proposition_held_by_its_maker_alone():
    """The counterparty is away: the paper stays with its maker (the hand-over at drawing is section 5's)."""
    w, d = _world()
    _move(w, OTHER, "R")
    pid = _utter(w, d)
    assert _kinds(_resolve(w, d, _covenant(pid))) == ["covenant.offered"]
    rec = w.records["rec:cv_c"]
    assert rec.kind == "dispensation"
    assert rec.subject_matter["terms"] == pid
    assert list(rec.subject_matter["to"]) == [OTHER]
    offered = next(e for e in w.log if e.kind == "covenant.offered")
    assert offered.degree is None and rec.subject_matter["force"] is None, "v19 ROLLS: the drafting is not drawn, so the instrument carries no `force`"
    assert rec.rung == w.offices[SEAT].rung, "drawn up at the exercised seat's rung"
    assert rec.stages, "the term is wound (H-80's default for an act declaring none)"
    assert hold_force(w, "rec:cv_c").subject == DUKE, "the mint holds only the maker (K-54)"
    assert _live(w, OTHER, "rec:cv_c") == []
    assert [e for e in w.log if e.kind == "covenant.offered"]



def test_control_an_unlawful_covenant_is_refused_and_mints_nothing():
    """A covenant on a non-Proposition, with oneself, or with no seat exercised is `covenant.refused` and mints nothing."""
    def control_a_subject_that_is_no_proposition_is_refused_and_mints_nothing():
        w, d = _world()
        n = len(w.records)
        assert _kinds(_resolve(w, d, _covenant("p_mid"))) == ["covenant.refused"]
        assert len(w.records) == n

    def control_a_covenant_with_oneself_is_refused():
        w, d = _world()
        pid = _utter(w, d)
        n = len(w.records)
        assert _kinds(_resolve(w, d, _covenant(pid, to=DUKE))) == ["covenant.refused"]
        assert len(w.records) == n

    def control_no_seat_exercised_is_not_a_covenant():
        w, d = _world()
        pid = _utter(w, d)
        n = len(w.records)
        assert _kinds(_resolve(w, d, _covenant(pid, via=None))) == ["covenant.refused"]
        assert len(w.records) == n

    failures = []
    cases = (control_a_subject_that_is_no_proposition_is_refused_and_mints_nothing, control_a_covenant_with_oneself_is_refused, control_no_seat_exercised_is_not_a_covenant,)
    for case in cases:
        try:
            case()
        except (AssertionError, pytest.fail.Exception) as exc:
            failures.append(f"{case.__name__}: {exc}")
    assert not failures, failures


# ======================================================================================
# 3 -- THE FALSIFIER: THE ADDRESSEE'S `commit`, FORMED FROM THE HELD DISPENSATION AFTER A `give`
# ======================================================================================

def _commits_formed(w, pid):
    """The addressee's own deliberation, as the loop runs it: his questions (`questions_for`, which
    stamps the writs he holds), each one's option set, the `commit` Candidates naming `pid`."""
    p = w.persons[OTHER]
    out = []
    for q in questions_for(w, p):
        out += [c for c in opening_set(p, assemble(p, q, 12), q, w.fixtures)
                if c.verb == "commit" and c.subject == pid]
    return out


def _covenant_then_give(w, d):
    pid = _utter(w, d)
    _move(w, OTHER, "R")                                       # away while it is drawn up, so the paper stays with its maker (v19 AGREEMENTS)
    assert _kinds(_resolve(w, d, _covenant(pid))) == ["covenant.offered"]
    _move(w, OTHER, "S")
    # CONTROL, BEFORE THE GIVE: the addressee holds nothing, so nothing names the Proposition to him.
    assert _commits_formed(w, pid) == [], "a commit formed before the instrument reached him"
    gave = _resolve(w, d, Act(id="cv_g", actor=DUKE, verb="give",
                              payload={"subject": "rec:cv_c", "to": OTHER}))
    assert _kinds(gave) == ["record.given"]
    d.witness(mint_token(w, WriteClass.INTERIOR), gave)       # the receiver reads what he was handed
    assert hold_force(w, "rec:cv_c").subject == OTHER
    return pid


def test_the_addressees_commit_to_the_covenants_proposition_forms_from_the_held_dispensation():
    w, d = _world()
    pid = _covenant_then_give(w, d)
    cands = _commits_formed(w, pid)
    assert cands, "the addressee formed no commit on the covenant's Proposition after the give"
    (act,) = _acts(w, OTHER, cands[:1])
    assert act.verb == "commit" and act.payload["subject"] == pid
    assert _kinds(_resolve(w, d, act)) == ["commitment.made"]
    made = [e for e in w.log if e.kind == "commitment.made"]
    assert made, "no `commitment.made` in w.log"
    assert "commit" in _live(w, OTHER, pid), _live(w, OTHER, pid)


# ======================================================================================
# 4 -- THE ROUTE IS A ROSTER LINE, AND THE LOADER POLICES IT
# ======================================================================================


def test_a_terms_sourced_line_naming_no_held_writ_kind_is_refused_at_load():
    """The loader `TERMS_SOURCED` is built by (`data/verbs.py::_load_terms_sourced`), on planted maps.
    `petition` is a kind `record_sourced_operands` maps `subject` for but `writs_held` never stamps (no
    row declaring `referent_class: Record` asks for it), so a commit routed through it would form for
    nobody. CONTROL: the shipped line loads to what the module holds.
    ⚠ RE-RECORDED AT v10 IN-12 step 5a (H-227): `petition` IS LIVE NOW -- the loader admits a kind either
    Record term stamps held (`RECORD_REFERENT_KINDS | HOLDING_RECORD_KINDS`; `carry` asks `held_by` of a
    petition, so `records_held_for_holding_rows` stamps one), and the shipped line names it. OLD: the
    shipped line `[dispensation]`, `petition` planted as the dead kind; NEW: `[dispensation, petition]`, and
    the dead kind planted is `faction_sheet` (`record_sourced_operands` maps its `subject`, and no Record
    row asks for it, so neither term stamps it)."""
    assert VERBS._load_terms_sourced({"commit": ["dispensation", "petition"]}) == VERBS.TERMS_SOURCED
    assert VERBS.TERMS_SOURCED == {"commit": ("dispensation", "petition")}
    for planted in ({"commit": ["faction_sheet"]}, {"commit": []}, {"no_such_verb": ["dispensation"]}):
        with pytest.raises(Forbidden, match="terms_sourced"):
            VERBS._load_terms_sourced(planted)


# ======================================================================================
# 5 -- v19 AGREEMENTS (`ED-SC-0102`, D5): DRAWN UP WITH THE OTHER SIDE IN THE ROOM, IT IS IN HIS HAND; HOLDING IT BINDS NOBODY
# ======================================================================================

def _accepts(w, d, pid):
    """The addressee's `commit`, folded at Success: the question here is the paper, not the draw of his word."""
    w.step, w.frozen = Step.RESOLVE, False
    out = d._fold(w, mint_token(w, WriteClass.ACTS), Act(id="c2", actor=OTHER, verb="commit", payload={"subject": pid}), Resolution("Success", {}))
    w.log.extend(out)
    return _kinds(out)


def _slow(w, days=200):
    """A road so long that nothing written arrives this season: what the post has not yet brought."""
    w.fixtures = w.fixtures.sweep("days_per_leg_rider", days)


def _said(w, pid, rec="rec:cv_c"):
    return [c.value for c in w.persons[pid].ledger if c.subject == rec and c.predicate == "content:dispensation"]


def _draw(w, d, pid, form="tribute", key="cv_c"):
    events = _resolve(w, d, Act(id=key, actor=DUKE, verb="covenant", via=SEAT, payload={"subject": pid, "to": OTHER, "form": form},
                                form=MET if stand_together(w, DUKE, OTHER) else WROTE))     # drawn apart it is written, and what is written takes its road
    if stand_together(w, DUKE, OTHER):      # the maker's own `give`, as `pack_scenes` packs it behind the drawing (section 5's last test)
        events = events + _resolve(w, d, Act(id=f"{key}_g", actor=DUKE, verb="give", payload={"subject": f"rec:{key}", "to": OTHER}))
    d.witness(mint_token(w, WriteClass.INTERIOR), events)
    kinds = _kinds(events)
    assert kinds[1:] in ([], ["record.given"]), kinds
    return kinds[:1]


def test_drawn_up_with_the_other_side_there_it_is_in_his_hand_and_both_know_the_terms():
    """game-state. The maker's `give` follows the drawing. CONTROL: with the other side away the maker keeps it and, the letter still on its road, the other knows nothing of it. Holding it binds nobody."""
    w, d = _world()
    pid = _utter(w, d)
    assert _draw(w, d, pid) == ["covenant.offered"]
    assert hold_force(w, "rec:cv_c").subject == OTHER and _live(w, DUKE, "rec:cv_c") == []
    assert _said(w, DUKE) and _said(w, DUKE) == _said(w, OTHER), "the maker and the holder must hold the same terms"
    assert _said(w, "p_low") == [], "a bystander reads no covenant"
    assert covenant_in_force(w, "rec:cv_c") == 0.0, "held, not accepted"
    assert _accepts(w, d, pid) == ["commitment.made"]
    assert covenant_in_force(w, "rec:cv_c") > 0

    w, d = _world()
    _move(w, OTHER, "R")
    _slow(w)
    pid = _utter(w, d)
    assert _draw(w, d, pid) == ["covenant.offered"]
    assert hold_force(w, "rec:cv_c").subject == DUKE and _said(w, OTHER) == []

    # NEVER HELD: away, he gives his word without the paper and nothing binds; carried to him, it does
    w, d = _world()
    _move(w, OTHER, "R")
    _slow(w)
    pid = _utter(w, d)
    assert _draw(w, d, pid) == ["covenant.offered"]
    assert _accepts(w, d, pid) == ["commitment.made"]
    assert covenant_in_force(w, "rec:cv_c") == 0.0
    assert terms_to_hand(w, w.persons[DUKE]) == (), "nobody to hand it to"
    _move(w, OTHER, "S")
    assert terms_to_hand(w, w.persons[DUKE]) == ("rec:cv_c",)
    assert _kinds(_resolve(w, d, Act(id="g", actor=DUKE, verb="give", payload={"subject": "rec:cv_c", "to": OTHER}))) == ["record.given"]
    assert terms_to_hand(w, w.persons[DUKE]) == (), "silent once it has left his hand"
    assert covenant_in_force(w, "rec:cv_c") > 0

    # DRAWN UP ALONE it is a written piece, and with the other side there a meeting
    assert reach_of("covenant", here=False).form == WROTE and reach_of("covenant", here=True).form == MET


def test_drawn_up_apart_it_goes_by_post_and_his_word_on_what_he_read_binds():
    """game-state (v19 DELIVERED). The post brings the other side the text, with no act of the maker's; the paper stays with the maker; a word given on it binds. CONTROL: before the road is run he reads nothing and is asked nothing."""
    w, d = _world()
    _move(w, OTHER, "R")
    _slow(w)
    pid = _utter(w, d)
    assert _draw(w, d, pid) == ["covenant.offered"]
    assert _said(w, OTHER) == [] and terms_in_hand(w, w.persons[OTHER]) == () and w.under_way, "it is on its road"
    w.tick += 3                              # past the road's 200 days
    d.witness(mint_token(w, WriteClass.INTERIOR), [])
    assert _said(w, OTHER) == _said(w, DUKE) and hold_force(w, "rec:cv_c").subject == DUKE
    assert terms_in_hand(w, w.persons[OTHER]) == tuple(sorted((pid, "rec:cv_c"))), "his word on the terms, a no on the paper"
    p = w.persons[OTHER]
    assert not [c for q in questions_for(w, p) for c in opening_set(p, assemble(p, q, 12), q, w.fixtures) if c.verb == "destroy_record"], "an offer is not torn up"
    assert covenant_in_force(w, "rec:cv_c") == 0.0, "read, not accepted"
    assert _commits_formed(w, pid)
    assert _accepts(w, d, pid) == ["commitment.made"]
    assert covenant_in_force(w, "rec:cv_c") > 0 and terms_in_hand(w, w.persons[OTHER]) == ()
    w.fixtures = w.fixtures.sweep("ledger_cap", 1)      # a full ledger forgets; the text of a paper that stands is not what goes
    d.witness(mint_token(w, WriteClass.INTERIOR), [])
    assert covenant_in_force(w, "rec:cv_c") > 0, "it lapsed when he forgot the letter"


def test_homage_travels_and_a_word_on_a_posted_paper_travels_back():
    """game-state (v19 DELIVERED). Homage goes by post like the rest. A tribute's answer reaches the maker. CONTROL: before the answer's road is run the maker has not heard it."""
    w, d = _world()
    _move(w, OTHER, "R")
    pid = _utter(w, d)
    assert _draw(w, d, pid, form="homage") == ["covenant.offered"]
    assert _said(w, OTHER), "the offer of homage travels"

    w, d = _world()
    _move(w, OTHER, "R")
    pid = _utter(w, d)
    assert _draw(w, d, pid) == ["covenant.offered"]
    _slow(w)
    act = Act(id="c2", actor=OTHER, verb="commit", payload={"subject": pid}, form=WROTE)
    w.step, w.frozen = Step.RESOLVE, False
    out = d._fold(w, mint_token(w, WriteClass.ACTS), act, Resolution("Success", {}))
    w.log.extend(out)
    d.act_of.update((e.id, act) for e in out)     # the season's loop records which act made an Event; a hand fold does not
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    heard = lambda: any(c.predicate == "commitment.made" and c.subject == OTHER for c in w.persons[DUKE].ledger)
    assert not heard() and [x.to for x in w.under_way] == [DUKE], "his yes is on its road"
    w.tick += 3
    d.witness(mint_token(w, WriteClass.INTERIOR), [])
    assert heard()


def test_a_missed_due_and_a_forbidden_deed_are_each_seen_by_the_other_side():
    """game-state. After the hand-over each side reads the other's breach: the grantee a grantor who seized what a homage forbears, the maker a grantee's unpaid tribute."""
    w, d = _world()
    pid = _utter(w, d)
    events = _resolve(w, d, Act(id="cv_c", actor=DUKE, verb="covenant", via=SEAT, payload={"subject": pid, "to": OTHER, "form": "homage"}))
    events += _resolve(w, d, Act(id="cv_g", actor=DUKE, verb="give", payload={"subject": "rec:cv_c", "to": OTHER}))
    d.witness(mint_token(w, WriteClass.INTERIOR), events)
    assert _accepts(w, d, pid) == ["commitment.made"]
    w.tick += 1
    duke, other = w.persons[DUKE], w.persons[OTHER]
    assert breaches(w, duke) == () and breaches(w, other) == ()
    other.ledger += [Claim("d1", OTHER, OTHER, "rung.seized", True, w.tick, "firsthand", 100, "own"),
                     Claim("d2", OTHER, OTHER, SEEN_PREDICATE, Seen(stratum="contested_physical", who=DUKE), w.tick, "firsthand", 100, "own")]
    assert breaches(w, other) == (DUKE,)
    w2, d2 = _world()
    pid = _utter(w2, d2)
    assert _draw(w2, d2, pid) == ["covenant.offered"]
    assert _accepts(w2, d2, pid) == ["commitment.made"]
    w2.tick += 5          # a year and a season
    assert breaches(w2, w2.persons[DUKE]) == (OTHER,), "the maker reads the rent unpaid, which he can only do knowing the terms"


@pytest.mark.parametrize("post", [False, True])
def test_homage_ties_one_to_another_and_moves_nobody_from_their_house(post):
    """ED-FA-0144. The head of a house swears homage to a lord of another, by a paper in hand or by post: both keep their word to it, it binds, and they are of their own house as before. CONTROLS: a second word with no second
    paper is refused."""
    w, d = _world()
    if post:
        _move(w, OTHER, "R")
    house = _utter(w, d)
    w.propositions[house] = dataclasses.replace(w.propositions[house], mood=FACTION_CREED["mood"], predicate=FACTION_CREED["predicate"])
    own = dataclasses.replace(w.propositions[house], id="prop:own", subject=OTHER)
    w.propositions["prop:own"] = own
    w.add_tenure(Tenure("sworn", OTHER, "prop:own", "commit", since=0))
    w.add_tenure(Tenure("sworn_maker", DUKE, house, "commit", since=0))
    w.tick += 1
    assert _draw(w, d, house, form="homage") == ["covenant.offered"]
    tie = tie_of("homage", DUKE, OTHER)
    assert w.records["rec:cv_c"].subject_matter["terms"] == tie and w.propositions[tie].subject == DUKE
    assert not covenant_in_force(w, "rec:cv_c") and _commits_formed(w, tie) and _commits_formed(w, house) == []
    stranger = w.persons[next(x for x in sorted(w.persons) if x not in (DUKE, OTHER))]          # who has heard of it is not offered to swear somebody else's oath
    stranger.ledger.append(Claim("c_tie", stranger.id, tie, "commitment.made", True, w.tick, "told_by", 100, "own"))
    offered = lambda p: {c.verb for q in questions_for(w, w.persons[OTHER]) for c in opening_set(p, assemble(p, q, 12), q, w.fixtures) if c.subject == tie}
    assert "commit" in offered(w.persons[OTHER]) and "commit" not in offered(stranger)
    assert _accepts(w, d, tie) == ["commitment.made"]
    assert covenant_in_force(w, "rec:cv_c")
    assert _live(w, OTHER, "prop:own").count("commit") == 1 and "commit" not in _live(w, OTHER, house)
    assert _accepts(w, d, tie) == ["commitment.refused"]
    third = next(x for x in sorted(w.persons) if x not in (DUKE, OTHER))          # the lord lets him go, and takes another: nobody else's oath is touched, and his does not come back
    next(t for t in w.persons[DUKE].tenures if t.kind == "commit" and t.object == tie and t.live).until = w.tick
    w.discard_caches()
    assert not covenant_in_force(w, "rec:cv_c")
    _resolve(w, d, Act(id="cv_t", actor=DUKE, verb="covenant", via=SEAT, payload={"subject": house, "to": third, "form": "homage"}))
    assert w.records["rec:cv_t"].subject_matter["terms"] == tie_of("homage", DUKE, third) and not covenant_in_force(w, "rec:cv_c")


def test_homage_is_offered_to_people_of_any_house_by_one_of_the_house_they_speak_for():
    """ED-FA-0144. CONTROL: a maker who is not of the house offers none on it."""
    mine, other = sorted(FACTION_BY_PROP)[:2]
    joined = sorted(_COMMIT_OPEN_KINDS)[0]
    for their in (other, mine, None):
        w, _d = _world()
        duke = w.persons[DUKE]
        duke.tenures.append(Tenure("high", DUKE, HEAD_SEATS[0], "hold", since=0))
        if their is not None:
            duke.ledger += [Claim("k", DUKE, OTHER, joined, True, 0, "firsthand", 100, "own"), Claim("k2", DUKE, their, joined, True, 0, "firsthand", 100, "own")]
        forms = lambda: [b.get("form") for b in _form_fan(duke, VERB_TABLE["covenant"], [{"subject": mine, "to": OTHER}], SEAT)]
        assert "homage" not in forms()
        duke.tenures.append(Tenure("own", DUKE, mine, "commit", since=0))
        assert "homage" in forms(), their


def test_an_offer_already_made_is_not_made_again_to_the_same_person():
    """game-state (v19 WANTS). The maker's own claim of the paper keeps the same form on the same terms from being offered that person again. CONTROLS: it is offered them before; and it is offered another after."""
    w, d = _world()
    pid = sorted(FACTION_BY_PROP)[0]                                # homage is made on the maker's house and no other matter
    w.propositions[pid] = dataclasses.replace(w.propositions[_utter(w, d)], id=pid)
    duke = w.persons[DUKE]
    duke.tenures += [Tenure("high", DUKE, HEAD_SEATS[0], "hold", since=0), Tenure("own_word", DUKE, pid, "commit", since=0)]      # homage goes to one who stands lower
    third = next(x for x in sorted(w.persons) if x not in (DUKE, OTHER))
    again = lambda to: [b.get("form") for b in _form_fan(duke, VERB_TABLE["covenant"], [{"subject": pid, "to": to}], SEAT)]
    assert "homage" in again(OTHER)                                  # CONTROL: offered before it is made
    assert _draw(w, d, pid, form="homage")[0] == "covenant.offered"
    assert "homage" not in again(OTHER) and "homage" in again(third), (again(OTHER), again(third))


def test_a_paper_in_his_hand_asks_him_once_and_stops_when_answered():
    """game-state. `terms_in_hand` names the terms and the paper while unanswered; a word given ends it. CONTROL: a paper with the maker asks the other nothing."""
    w, d = _world()
    pid = _utter(w, d)
    assert _draw(w, d, pid) == ["covenant.offered"]
    assert terms_in_hand(w, w.persons[OTHER]) == tuple(sorted((pid, "rec:cv_c")))
    assert terms_in_hand(w, w.persons[DUKE]) == ()
    p = w.persons[OTHER]
    offered = {(c.verb, c.subject) for q in questions_for(w, p) for c in opening_set(p, assemble(p, q, 12), q, w.fixtures)}
    assert {("commit", pid), ("evade / defy", "rec:cv_c")} <= offered and ("destroy_record", "rec:cv_c") not in offered, "giving his word or refusing: a choice, and the paper is not torn up"
    events = _accepts(w, d, pid)
    assert events == ["commitment.made"] and terms_in_hand(w, w.persons[OTHER]) == ()


def test_drawing_up_in_a_meeting_the_maker_packs_his_own_hand_over_behind_it():
    """game-state. In a meeting with the other side the drawing brings the maker's `give` of that paper, one scene. CONTROLS: apart it is a written piece and brings none; a peace by letter none."""
    for form, met in (("homage", True), ("homage", False), ("peace_letter", True)):
        c = Candidate("covenant", "prop:x", {"subject": "prop:x", "to": OTHER, "form": form})
        allow = Allowance(5, wrote=5, day=1, last=90, end=90, held=0, reach=lambda *a, _m=met: reach_of("covenant", other=OTHER, here=_m))
        scenes = pack_scenes(Person(DUKE), [c], allow, DEFAULT_FIXTURES, lambda *a: ":".join(a))
        acts = [a for sc in scenes for a in sc.acts]
        hands = met and form != "peace_letter"
        assert len(scenes) == 1 and [a.verb for a in acts] == (["covenant", "give"] if hands else ["covenant"]), (form, met)
        if hands:
            assert acts[1].payload == {"subject": f"rec:{acts[0].id}", "to": OTHER}


def test_a_full_meeting_still_hands_the_paper_over_and_no_other_give_is_free():
    """game-state. Three things chosen with one person, one of them a drawing: all three stay and the hand-over follows, in one meeting. CONTROL: an unrelated `give` in its place fills a slot, a fourth."""
    chosen = [Candidate("tie", OTHER, {"to": OTHER}), Candidate("covenant", "prop:x", {"subject": "prop:x", "to": OTHER, "form": "homage"}), Candidate("argue", "prop:y", {"subject": "prop:y", "to": OTHER})]
    allow = Allowance(5, wrote=5, day=1, last=90, end=90, held=0, reach=lambda *a: reach_of("covenant", other=OTHER, here=True))
    sc, = pack_scenes(Person(DUKE), chosen, allow, DEFAULT_FIXTURES, lambda *a: ":".join(a))
    assert [a.verb for a in sc.acts] == ["tie", "covenant", "argue", "give"] and sc.slots == DEFAULT_FIXTURES.get("interactions_per_scene")
    sc.acts[-1] = dataclasses.replace(sc.acts[-1], payload={"subject": "rec:another", "to": OTHER})
    assert sc.slots == DEFAULT_FIXTURES.get("interactions_per_scene") + 1


def test_homage_is_a_promise_and_a_broken_one_a_grave_wrong_either_way():
    """ED-FA-0144. Nothing stops the sworn man marching on his lord, or the lord stripping him; each is held against whoever did it as gravely as a post taken. CONTROLS: the same march by one who has sworn nothing, and one before the yes."""
    from ..queries.person_q import _harms, oaths_broken
    w, d = _world()
    house = _utter(w, d)
    w.propositions[house] = dataclasses.replace(w.propositions[house], mood=FACTION_CREED["mood"], predicate=FACTION_CREED["predicate"])
    w.add_tenure(Tenure("sworn_maker", DUKE, house, "commit", since=0))
    w.tick += 1
    _draw(w, d, house, form="homage")
    tie, lord, man = tie_of("homage", DUKE, OTHER), w.persons[DUKE], w.persons[OTHER]
    march = lambda who, by, n: w.persons[who].ledger.append(Claim(f"m{n}", who, by, "march.declared", True, w.tick, "told_by", 100, "own", 50 + n, touched=who))
    third = next(x for x in sorted(w.persons) if x not in (DUKE, OTHER))
    march(DUKE, OTHER, 0)
    assert oaths_broken(lord, OTHER) == [], "before the yes"
    w.tick += 1
    act = Act(id="c2", actor=OTHER, verb="commit", payload={"subject": tie}, form=WROTE)
    w.step, w.frozen = Step.RESOLVE, False
    out = d._fold(w, mint_token(w, WriteClass.ACTS), act, Resolution("Success", {}))
    w.log.extend(out)
    d.act_of.update((e.id, act) for e in out)
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    w.tick += 3
    d.witness(mint_token(w, WriteClass.INTERIOR), [])          # his letter arrives
    stranger = w.persons[third]          # each of the two hears that it was sworn, by its own terms, or nobody could break it; a bystander is not told what was sworn
    knows = lambda p: any(c.subject == tie and c.predicate == "commitment.made" for c in p.ledger)
    assert knows(lord) and knows(man) and not knows(stranger)
    march(DUKE, third, 20)
    assert sum(_harms(lord, OTHER)) == sum(_harms(lord, third)) == 0.0
    march(DUKE, OTHER, 21)
    march(OTHER, DUKE, 22)
    assert sum(_harms(lord, OTHER)) == -10.0 and oaths_broken(man, DUKE) == [], "a lord swore not to strip him or levy on him, and not that he would not march"
    man.ledger += [Claim("l", OTHER, DUKE, "requisition.taken", True, w.tick, "told_by", 100, "own", 70, touched=OTHER)]
    assert sum(_harms(man, DUKE)) == -10.0

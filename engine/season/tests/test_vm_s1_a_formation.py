"""v12 B11.69 (`14_VERBS_SOCIAL1_A_formation` edits 3-5): A PERSON FORMS ONLY WHAT CAN BE DONE -- on a person he believes is with him, and `covenant` only on a Proposition.

Lane: the engine's formation (`decision/options.py::opening_set`), hand-built worlds (game-state: it observes which Candidates a person forms).

  * the `with` conjunct is read by conjunct, never by verb (`VerbRow.with_operands`): a row asking its `to` to be with the actor (`argue`) forms no
    act to a person his OWN ledger does not place with him, and a row asking its `subject` to be (`train`) forms none on him, under the arm
    `telling_hearers: seen_since_move`; the control arm `known` forms both (no bag dropped); a firsthand sighting places him there again;
  * `covenant` is classed `Proposition` (`argue`'s and `commit`'s class): it forms on the Proposition he has heard and on no person.
The realm readings (`aperture 2 s`, the hash) are commit-body readings, never assertions here.
"""
from __future__ import annotations

from engine.season.data.verbs import VERB_TABLE
from engine.season.epistemic import SEEN_PREDICATE, Seen
from engine.season.queries.person_q import content_value
from engine.season.queries.world_q import questions_for
from engine.season.state.carriers import Claim, Proposition, Question, Record, Tenure

from ._every_reason import every_reason
from .test_cr28_propositions_heard import HEARD, _question, _utter_witnessed
from .test_in53_vacancy_need import _formed, _know
from .test_larder_reach import S, _assemble, _options, _reeve_world, _requisitions, _tell
from .test_works_founding import ABSENT, PRESENT, _world


def _argues_to(w, pid, to):
    return [c for c in _formed(w, pid, _question(w, pid)) if c.verb == "argue" and (c.operands or {}).get("to") == to]


def _on_subject(w, pid, subject):
    """The Candidates on `subject` of a row whose cell asks its `subject` to be with the actor (read off the cell, never a verb name)."""
    return [c for c in _formed(w, pid, _question(w, pid))
            if c.subject == subject and "subject" in VERB_TABLE[c.verb].with_operands()]


def _sighting(w, pid, who, cid="c_saw"):
    w.persons[pid].ledger.append(Claim(cid, pid, who, SEEN_PREDICATE, Seen(stratum="speech", who=who), 0, "firsthand", 100, "own", 0))


def test_a_person_placed_elsewhere_forms_no_argue_to_him():
    w, _ = _world(telling_hearers="seen_since_move")
    _utter_witnessed(w, PRESENT)
    _know(w, PRESENT, ABSENT)                       # he knows ABSENT exists; no firsthand sighting places him here
    assert _argues_to(w, PRESENT, ABSENT) == []
    control, _ = _world(telling_hearers="known")    # the control arm: every known person is offered, no bag dropped
    _utter_witnessed(control, PRESENT)
    _know(control, PRESENT, ABSENT)
    assert _argues_to(control, PRESENT, ABSENT), "the control forms no argue: the planted failure above cannot see a removal"


def test_a_person_placed_with_him_forms_it():
    w, _ = _world(telling_hearers="seen_since_move")
    _utter_witnessed(w, PRESENT)
    _know(w, PRESENT, ABSENT)
    assert _argues_to(w, PRESENT, ABSENT) == []
    _sighting(w, PRESENT, ABSENT)                   # his newest firsthand claim places ABSENT with him
    assert _argues_to(w, PRESENT, ABSENT)


def test_a_row_asking_its_subject_to_be_with_him_forms_on_nobody_he_believes_elsewhere():
    w, _ = _world(telling_hearers="seen_since_move")
    _know(w, PRESENT, ABSENT)
    # `train`'s, `tend`'s, `fight`'s ... cell is `with` of `subject`: the question carries ABSENT as a referent through `exists:Person`
    control, _ = _world(telling_hearers="known")
    _know(control, PRESENT, ABSENT)
    seen_by_control = _on_subject(control, PRESENT, ABSENT)
    assert seen_by_control, "the control arm forms nothing on him: the arm under test cannot show a removal"
    assert _on_subject(w, PRESENT, ABSENT) == []
    _sighting(w, PRESENT, ABSENT)
    assert {c.verb for c in _on_subject(w, PRESENT, ABSENT)} == {c.verb for c in seen_by_control}


def test_covenant_forms_only_on_a_proposition(monkeypatch):
    every_reason(monkeypatch)          # v19 FORMS: this hand-built world gives nobody a reason to draw a paper; the reasons are `test_accord.py`'s
    w, _ = _world()
    _utter_witnessed(w, PRESENT)
    _know(w, PRESENT, ABSENT)
    covenants = [c for c in _formed(w, PRESENT, _question(w, PRESENT)) if c.verb == "covenant"]
    assert covenants and {c.subject for c in covenants} == {HEARD}, covenants
    assert VERB_TABLE["covenant"].referent_class == "Proposition"


# --- v17 OFFER/1: NOT SOMEONE ALREADY FOUND ABSENT ----------------------------------------------

def _found_absent(w, pid, who, when=2, cid="c_absent"):
    """The claim a refused `with` leaves its actor (`rosters.yaml: absence_claim`): `who` was not where `pid` sought him."""
    w.persons[pid].ledger.append(Claim(cid, pid, who, "absent", "S", when, "firsthand", 100, "own", 0))


def _heard_of(w, pid, who):
    """A claim about `who` that names him and makes him no known person (nobody told it, nobody saw him): a `claim_landed` question then carries him as its referent."""
    w.persons[pid].ledger.append(Claim("c_heard_of", pid, who, "person.wounded", True, w.tick, "firsthand", 100, "own"))


def _moved(w, pid):
    w.persons[pid].ledger.append(Claim("c_moved", pid, pid, "travel.moved", "Hh", w.tick, "firsthand", 100, "own", 1))


def test_offer1_a_person_only_heard_of_and_found_absent_is_not_approached():
    """W3, change 1: a person only heard of is tried once; after a `with` refusal left an `absent` claim, no act asking him to be there forms, until the actor travels."""
    w, _ = _world(telling_hearers="seen_since_move")
    _heard_of(w, PRESENT, ABSENT)
    assert _on_subject(w, PRESENT, ABSENT), "never sighted and never found absent: he may still be tried once (`04` C.3)"
    _found_absent(w, PRESENT, ABSENT, when=w.tick)
    assert _on_subject(w, PRESENT, ABSENT) == []
    _moved(w, PRESENT)                                   # travelled since: the absence is stale
    assert _on_subject(w, PRESENT, ABSENT)


def test_offer1_a_man_sought_and_not_found_may_be_looked_for_again_after_a_journey():
    """What a refused `with` really leaves its actor is two claims, the absence and that the person exists: the second makes him a known person nobody has seen, who was then never sought again. CONTROL: a man
    known and never looked for is still not approached until he is seen (B11.69)."""
    w, _ = _world(telling_hearers="seen_since_move")
    _know(w, PRESENT, ABSENT)
    assert _on_subject(w, PRESENT, ABSENT) == [], "control failed -- a man known and unseen was approached"
    _found_absent(w, PRESENT, ABSENT, when=w.tick)
    assert _on_subject(w, PRESENT, ABSENT) == []
    _moved(w, PRESENT)
    assert _on_subject(w, PRESENT, ABSENT)
    # told that another saw him somewhere is not having seen him: he is still sought
    w.persons[PRESENT].ledger.append(Claim("c_told_seen", PRESENT, "S", SEEN_PREDICATE, Seen(stratum="speech", who=ABSENT), w.tick, "told_by", 60, "own", 1, chain=("p_x",)))
    assert _on_subject(w, PRESENT, ABSENT)
    # told that he is dead, he is sought no more, though what he wants still names him
    w.propositions["pr_want"] = Proposition("pr_want", "OUGHT", ABSENT, "thrives", ABSENT, 0)
    w.add_tenure(Tenure("t_want", PRESENT, "pr_want", "commit", since=0))
    w.tick += 3
    wanted = lambda: [c for q in questions_for(w, w.persons[PRESENT]) for c in _formed(w, PRESENT, q) if c.subject == ABSENT and "subject" in VERB_TABLE[c.verb].with_operands()]
    assert wanted(), "control failed -- his want of a living man offers him nothing"
    for told in (("exists:Person", 0), ("person.died", True)):      # the two ways the news of a death is held
        w.persons[PRESENT].ledger.append(Claim("c_gone", PRESENT, ABSENT, *told, w.tick - 3, "told_by", 90, "own", 2, chain=("p_x",)))
        assert wanted() == [], (told, "a man he knows is dead was sought")
        w.persons[PRESENT].ledger.pop()


def test_offer1_no_act_asks_to_be_with_a_man_found_absent_whoever_named_him():
    """`retain` binds `to` off its question and a telling's `to` can come off the man who asked: neither goes through the list of those believed present. CONTROL: before the absence both form."""
    from engine.season.data.verbs import ASKER_CLASS
    w, _ = _world(telling_hearers="seen_since_move")
    _utter_witnessed(w, PRESENT)
    _know(w, PRESENT, ABSENT)
    q = Question("q_asked", "asked", (HEARD,), None, classes=((ABSENT, ASKER_CLASS),))
    to_him = lambda: {c.verb for c in _formed(w, PRESENT, q) if (c.operands or {}).get("to") == ABSENT and "to" in VERB_TABLE[c.verb].with_operands()}
    assert "tell" in to_him(), to_him()
    _found_absent(w, PRESENT, ABSENT, when=w.tick)
    assert to_him() == set()


def test_a_question_put_to_him_does_not_stop_his_other_dealings():
    """Only the verbs that answer a question go to the man who asked it. An envoy who has been asked something still hands his paper to its addressee, and argues with whom he likes."""
    from engine.season.data.verbs import ASKER_CLASS
    w, _ = _world(telling_hearers="seen_since_move")
    _utter_witnessed(w, PRESENT)
    _sighting(w, PRESENT, ABSENT)
    q = Question("q_asked", "asked", (HEARD,), None, classes=(("p_asker", ASKER_CLASS), (HEARD, "Proposition")))
    to = lambda verb: {(c.operands or {}).get("to") for c in _formed(w, PRESENT, q) if c.verb == verb}
    assert to("tell") == {"p_asker"}, to("tell")
    assert ABSENT in to("argue"), to("argue")


def test_offer1_a_requisition_asks_what_the_taking_store_is_short_of(monkeypatch):
    """W3: with no share to choose (a one-member `amount_shares`, the roster before v19 LEVY) the levy's `amount` is the seat rung's known shortfall of the matter taken (`transfer`'s reader); with no
    such news it is the fixture's one unit. SHIPPED (v19 LEVY) the levy is a quarter, a half or all of the known stock instead, whatever the shortfall."""
    every_reason(monkeypatch)          # v19 SUPPLY: these worlds give nobody a reason to levy
    from engine.season.data.verbs import CHOICE_RANGES
    w = _reeve_world()
    _tell(w, S.GRANARY, 60)
    seat = w.offices[S.REEVE_SEAT].rung
    assert [a.payload["amount"] for a in _requisitions(w)] == [15]      # shipped (v19 LEVY): this helper packs unsampled, so the roster's first share, a quarter of the 60
    monkeypatch.setitem(CHOICE_RANGES, "amount_share", ("1000",))      # the control, on which the shortfall sizes the levy
    assert [a.payload["amount"] for a in _requisitions(w)] == [w.fixtures.get("default_transfer_amount")]
    ledger = w.persons[S.REEVE].ledger
    ledger.append(Claim("c_short", S.REEVE, seat, "shortfall:salt", 7, w.tick, "firsthand", 100, "own"))
    assert [a.payload["amount"] for a in _requisitions(w)] == [w.fixtures.get("default_transfer_amount")], "a salt shortfall is no measure of grain"
    ledger.append(Claim("c_short_g", S.REEVE, seat, "shortfall:grain", 9, w.tick, "firsthand", 100, "own"))
    assert [a.payload["amount"] for a in _requisitions(w)] == [9]
    _tell(w, S.GRANARY, 5, when=w.tick)                  # newer news: the store holds less than the seat is short of
    assert [a.payload["amount"] for a in _requisitions(w)] == [5], "a levy larger than the known stock forms none at all"

    # v19 SUPPLY: A LEVY IS FOR SOMETHING, sized by the want and weighed against the giver's need. The want is a store of his known to hold less than it is said to need.
    monkeypatch.undo()
    w = _reeve_world()
    _tell(w, S.GRANARY, 60)
    ledger = w.persons[S.REEVE].ledger

    def amounts():
        p = w.persons[S.REEVE]
        q = questions_for(w, p, since=(w.tick, 0))[0]
        return {c.operands["amount"] for c in _options.opening_set(p, _assemble(p, q, 12), q, w.fixtures) if c.verb == "requisition"}

    def news(rung, predicate, value, when=None):
        ledger.append(Claim(f"c_{len(ledger)}", S.REEVE, rung, predicate, value, w.tick if when is None else when, "firsthand", 100, "own"))

    assert amounts() == set(), "no store of his is known to lack anything: no levy"
    news(S.GRANARY, "need:grain", 900)
    assert amounts() == set(), "the giver's own want is no reason to take from it"
    news(seat, "need:grain", 40, when=w.tick - 3)
    news(seat, "stores:grain", 10, when=w.tick - 3)
    assert amounts() == set(), "three seasons old: a report of want is no reason once nothing has been heard since"
    news(seat, "need:grain", 40)
    news(seat, "stores:grain", 10)
    news(S.GRANARY, "need:grain", 0)
    assert amounts() == {15, 30}, "30 short: a quarter and a half, the first share that covers it, and no more"
    ledger.append(Claim("c_retold", S.REEVE, seat, "need:grain", 40, w.tick, "told_by", 100, "own", 5, chain=("another",)))
    assert amounts() == {15, 30}, "the need retold later unsays no figure that came with the report"
    ledger.pop()
    ledger.append(Claim("c_taken", S.REEVE, seat, "requisition.taken", True, w.tick, "firsthand", 100, "own", doer="another"))
    assert amounts() == set(), "another's levy into that store, heard since: the want waits for the next report"
    ledger.pop()
    news(S.GRANARY, "need:grain", 40)
    assert amounts() == {15, 20}, "a half would leave the giver under what it needs, so it is asked for the 20 it can spare"
    news(S.GRANARY, "need:grain", 60)
    assert amounts() == set(), "no share spares it: a town is not levied into want"
    news(S.GRANARY, "need:grain", 0)
    assert amounts() == {15, 30}


def test_offer1_a_requisition_never_asks_more_than_he_believes_the_store_holds(monkeypatch):
    """A later-lap, weaker claim is the newest but not the believed one: capping at it alone formed no levy."""
    every_reason(monkeypatch)          # v19 SUPPLY: these worlds give nobody a reason to levy
    w = _reeve_world()
    ledger = w.persons[S.REEVE].ledger
    ledger.append(Claim("c_short", S.REEVE, w.offices[S.REEVE_SEAT].rung, "shortfall:grain", 9, w.tick, "firsthand", 100, "own"))
    ledger.append(Claim("c_strong", S.REEVE, S.GRANARY, "stores:grain", 3, w.tick, "firsthand", 100, "own"))
    ledger.append(Claim("c_weak", S.REEVE, S.GRANARY, "stores:grain", 50, w.tick, "inferred", 40, "own", 1))
    assert [a.payload["amount"] for a in _requisitions(w)] == [1]      # shipped: a quarter of the 3 believed (the 50 would ask 12, and form no levy)
    from engine.season.data.verbs import CHOICE_RANGES
    monkeypatch.setitem(CHOICE_RANGES, "amount_share", ("1000",))
    assert [a.payload["amount"] for a in _requisitions(w)] == [3]


def test_offer1_a_paper_is_not_tendered_to_an_addressee_found_absent():
    """A refused `give` never reads the addressee's existence, so he stays unknown and the absence is the only thing stopping a retry."""
    w, _ = _world(telling_hearers="seen_since_move")
    w.records["rec_p"] = Record("rec_p", "S", "petition", subject_matter={"terms": "S", "to": [ABSENT], "from": PRESENT})
    w.add_tenure(Tenure("t_rec_p", PRESENT, "rec_p", "hold", since=0))
    p = w.persons[PRESENT]
    p.ledger.append(Claim("c_rec_p", PRESENT, "rec_p", "content:petition", content_value(w.records["rec_p"].subject_matter), 0, "firsthand", 100, "own"))
    tenders = lambda: [c for c in _formed(w, PRESENT, Question("q_give", "claim_landed", ("rec_p",), None)) if c.verb == "give" and (c.operands or {}).get("to") == ABSENT]
    assert tenders(), "the control forms no tender: the planted absence below cannot show a removal"
    _found_absent(w, PRESENT, ABSENT, when=w.tick)
    assert tenders() == []
    _moved(w, PRESENT)
    assert tenders()


def test_offer6_no_tend_where_his_own_news_says_the_store_is_empty():
    """v17 OFFER/6: a tender whose newest claim about where he stands shows no store is offered no `tend`; CONTROL, with no news or a stocked store he is."""
    from .test_hunger import PLANTED_BODY, _shared_world, place_person
    w = _shared_world({"grain": 8, "salt": 4})
    place_person(w, "tender", "tender", "S", body=PLANTED_BODY)
    w.persons["tender"].ledger.append(Claim("c_hurt", "tender", "c0", "body", 10, w.tick, "firsthand", 100, "own"))
    q = Question("q_tend", "claim_landed", ("c0",), "c_hurt", classes=(("c0", "Wounded"),))
    tends = lambda: [c for c in _formed(w, "tender", q) if c.verb == "tend" and c.subject == "c0"]
    assert tends(), "no control tend: the planted empty store below cannot show a removal"
    w.persons["tender"].ledger.append(Claim("c_empty", "tender", "S", "stores:grain", 0, w.tick, "firsthand", 100, "own"))
    assert tends() == []
    w.persons["tender"].ledger.append(Claim("c_ore", "tender", "S", "stores:ore", 50, w.tick, "firsthand", 100, "own"))
    assert tends() == [], "ore fed a wounded man"
    w.persons["tender"].ledger.append(Claim("c_full", "tender", "S", "stores:grain", 5, w.tick, "firsthand", 100, "own", 1))
    assert tends()


def test_offer6_a_telling_prefers_what_the_hearer_was_not_seen_to_witness():
    """v17 OFFER/6: with two claims about one subject, a hearer seen beside the teller when one landed is told the other."""
    w, _ = _world(telling_hearers="seen_since_move")
    _sighting(w, PRESENT, ABSENT)
    ledger = w.persons[PRESENT].ledger
    ledger.append(Claim("c_both", PRESENT, HEARD, "record.forged", True, 0, "firsthand", 100, "own"))
    ledger.append(Claim("c_alone", PRESENT, HEARD, "person.died", True, -1, "firsthand", 100, "own"))
    q = Question("q_tell", "claim_landed", (HEARD,), "c_both")
    said = [c.operands["said"].predicate for c in _formed(w, PRESENT, q) if c.verb == "tell" and c.subject == HEARD and c.operands.get("to") == ABSENT]
    assert said and said[0] == "person.died", said                 # what the hearer did not see leads; the rest still fills the same number of choices


def test_offer6_that_somebody_exists_never_leads_a_telling():
    """Both saw the one deed; what is left is that the subject exists, which is no news: the deed is still what is told."""
    w, _ = _world(telling_hearers="seen_since_move")
    _sighting(w, PRESENT, ABSENT)
    ledger = w.persons[PRESENT].ledger
    ledger.append(Claim("c_both", PRESENT, HEARD, "record.forged", True, 0, "firsthand", 100, "own"))
    ledger.append(Claim("c_exists", PRESENT, HEARD, "exists:Proposition", True, -1, "firsthand", 100, "own"))
    q = Question("q_tell", "claim_landed", (HEARD,), "c_both")
    said = [c.operands["said"].predicate for c in _formed(w, PRESENT, q) if c.verb == "tell" and c.subject == HEARD and c.operands.get("to") == ABSENT]
    assert said and said[0] == "record.forged", said

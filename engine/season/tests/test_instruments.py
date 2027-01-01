"""v12 B32.01-B32.05 (COL_A edits 1-7; SYN_A §1, §2, §4): AN INSTRUMENT IS JUST DEFINED PARAMETERS -- the forms of `instruments.yaml`, the `form` a writ or a
covenant names, and the readers that make a party owe, keep and break one. Each test observes the game on a hand-built world through the real formation
(`opening_set`), the real fold and the real readers (`world_q.dues`, `breaches`, `person_q.kept`); none asserts a realm count.

  1. THE FAN AND THE MINT: `issue` is offered the bare decree and each issue-made form whose `grantor_act` the seat grants (`commission` only through a seat
     granting `confer`), never a covenant's form; the mint writes the chosen form into the content, the bare act mints exactly the keys it always did, and a
     hand-built `issue` naming a covenant's form is refused at the write.
  2. THE DUE: a party bound by a formed instrument in force owes the place each period, a deed of his to it discharges the period, the next period owes it
     again, a bystander who heard of it owes nothing, and once its term has run a `reverts` form binds no more.
  3. THE KEEPING: the payee reads the instrument kept (+1) after a period whose payment he holds and broken (-1) after one whose payment he never heard of,
     and only the broken reading puts the payer on his question as a breach.
"""

from __future__ import annotations

from dataclasses import replace

import pytest

from ..data.fixtures import DEFAULT_FIXTURES
from ..data.instruments import INSTRUMENTS, load_form
from ..data.matrix import Step, WriteClass
from ..data.verbs import DEED_KINDS, NEEDY_CLASS
from ..harness import probes as P
from ..loop.driver import SeasonDriver, mint_token
from ..loop import witness
from ..loop.witness import letter_taker
from ..queries import person_q, world_q
from ..seam.contest import Resolution
from ..state.carriers import Act, Claim, Event, Question, Tenure
from ._every_reason import every_reason
from ._seat_at_success import war_at_will  # noqa: F401
from ._seat_at_success import writ_at_success  # noqa: F401  (the fixture; its reason is in its module)
from .test_in10_record_operands import _acts, _content_claim, _formed, _hold_document, _knows, _reads_sworn, _resolve
from .test_peace import ENEMY, _declared_and_heard

SEAT, DUKE, KING, LOW = "off_duke", "p_high", "p_king", "p_low"
PROP = "prop_s"


def test_a_commit_older_than_the_paper_gives_a_covenant_no_force():
    """BONDS/3 (change 6): a party other than the maker is bound to a covenant only by a `commit` no older than the paper. A word held since the world was built is older than any paper, the
    first season's among them, which are drawn at the build's own tick. CONTROL: the same man's commit given by an act in the season the paper was drafted, and a later one, give it force."""
    from .test_bond_effects import _commit, _fold
    from .test_in12_covenant import DUKE as MAKER, OTHER, _covenant, _utter, _world
    for given, later, expect in ((-1, False, False), ("built", False, False), ("act", False, True), (1, True, True)):
        w, d = _world()
        pid = _utter(w, d)
        w.tick = 3
        if given == "act":
            assert _fold(w, d, _commit(OTHER, pid, "c_other")) == ["commitment.made"]
        elif not later:
            w.add_tenure(Tenure("t_c_other", OTHER, pid, "commit", since=w.tick + (0 if given == "built" else given)))
        out = d.resolve(mint_token(w, WriteClass.ACTS), [_covenant(pid)], contest_max_depth=w.fixtures.get("contest_max_depth"))
        w.log.extend(out)
        assert [e.kind for e in out] == ["covenant.offered"], [e.kind for e in out]
        world_q.hold_force(w, "rec:cv_c").until = w.tick      # the paper handed to him (v19 AGREEMENTS: nobody is bound by one never in his hands)
        w.add_tenure(Tenure("t_paper", OTHER, "rec:cv_c", "hold", since=w.tick))
        if later:
            w.tick += 1
            w.add_tenure(Tenure("t_c_other", OTHER, pid, "commit", since=w.tick))
        assert world_q.covenant_in_force(w, "rec:cv_c") is expect, (given, later)
        if given in ("built", "act"):      # and what he gave up by releasing it is read the same way: a covenant never in force is not broken
            left = _fold(w, d, Act(id="a_rel", actor=OTHER, verb="release", payload={"subject": pid}))
            assert left == ["tenure.closed", "commitment.ended"], left
    assert MAKER != OTHER




def _issue_world():
    w = P.tiny_world(DEFAULT_FIXTURES)
    d = SeasonDriver(w)
    d.matter(mint_token(w, WriteClass.MATTER), [])
    duke = w.persons[DUKE]
    _knows(duke, "p_mid")
    _reads_sworn(duke, "p_mid")
    duke.ledger.append(Claim("c_s", DUKE, PROP, "exists:Proposition", 1, 0, "firsthand", 100, "own"))
    return w, d, Question("q:s", "claim_landed", (PROP,), None, classes=((PROP, "Proposition"), (PROP, "Proposition.Deed")))


def _issue_forms(w, q):
    return sorted((c.operands.get("form") or "") for c in _formed(w, DUKE, q) if c.verb == "issue" and c.operands.get("to") == "p_mid")


@pytest.mark.usefixtures("writ_at_success")   # the fan, the mint and the write refusal, not the draw
def test_issue_offers_each_granted_form_and_no_blank_decree(monkeypatch):
    every_reason(monkeypatch)
    w, d, q = _issue_world()
    issue_made = {f.id for f in INSTRUMENTS.values() if f.made_by == "issue"}
    assert "commission" in issue_made and {f.id for f in INSTRUMENTS.values() if f.made_by == "covenant"}, INSTRUMENTS
    assert _issue_forms(w, q) == sorted(issue_made), _issue_forms(w, q)          # no blank decree (v19 FORMS)
    # FALSIFIER: a seat whose grant lacks `confer` is not offered `commission` (its `grantor_act`), and is still offered the rest.
    w2, _, q2 = _issue_world()
    hold = next(t for t in w2.persons[DUKE].tenures if t.kind == "hold" and t.object == SEAT)
    hold.payload["remit_acts"] = tuple(a for a in hold.granted_acts if a != "confer")      # the grant's snapshot on his own hold (`Tenure.granted_acts`)
    assert _issue_forms(w2, q2) == sorted(issue_made - {"commission"}), _issue_forms(w2, q2)
    # THE MINT: the chosen form rides into the content; the bare decree's content is the four keys it always was (the control).
    acts = {(a.payload or {}).get("form"): a for a in _acts(w, DUKE, [c for c in _formed(w, DUKE, q) if c.verb == "issue"])}
    assert set(acts) == issue_made, sorted(map(str, acts))
    first = acts["immunity"]
    acts[None] = Act(id="is_bare", actor=DUKE, verb="issue", via=SEAT, payload={k: v for k, v in first.payload.items() if k != "form"})     # hand-built: the fold still mints a formless writ
    for form in (None, "immunity"):
        assert [e.kind for e in _resolve(w, d, acts[form])] == ["dispensation.issued"]
    by_form = {r.subject_matter.get("form"): r.subject_matter for r in w.records.values() if r.kind == "dispensation"}
    assert set(by_form["immunity"]) == {"terms", "to", "at", "force", "form"} and set(by_form[None]) == {"terms", "to", "at", "force"}, by_form
    assert world_q.instrument_of(w, next(r.id for r in w.records.values() if r.subject_matter.get("form") == "immunity")) is INSTRUMENTS["immunity"]
    # A hand-built writ naming a covenant's form is refused at the write: `issue` does not make a tribute.
    wrong = Act(id="is_wrong", actor=DUKE, verb="issue", via=SEAT, payload={**acts[None].payload, "form": "tribute"})
    assert [e.kind for e in _resolve(w, d, wrong)] == ["issue.refused"] and "rec:is_wrong" not in w.records


# A form planted for the reading of a period: issue-made, so it binds while its term runs (the shipped `tribute` is covenant-made and yearly, so its in-force
# reading is the parties' word, B28.09's `covenant_in_force`, and its period four seasons).
RENT = load_form({"id": "rent", "made_by": "issue", "in_person": False, "grantor_act": "issue", "offered_when": "never", "term": 4, "lapse": "reverts",
                  "due": [{"by": "grantee", "kind": "transfer.made", "every": 1, "to": "grantor_rung"}],
                  "forbears": [{"by": "grantor", "kind": "requisition.taken", "over": "grantee"}],
                  "grade": "assumption", "source": "test"}, DEED_KINDS)
RID = "rec_rent"


def _rented(monkeypatch):
    """The Duke has made a `rent` instrument at tick 0 through his seat (its creating Event caused by his act), addressed to the King, who holds it; the Duke
    and the bystander hold its content claim. Its rung -- the grantor's, where the rent is owed -- is `S`."""
    monkeypatch.setitem(INSTRUMENTS, RENT.id, RENT)
    w = P.tiny_world(DEFAULT_FIXTURES)
    content = {"terms": PROP, "to": [KING], "at": None, "force": None, "form": RENT.id}
    _hold_document(w, w.persons[KING], "dispensation", content, rec_id=RID)
    for pid in (DUKE, LOW):
        w.persons[pid].ledger.append(replace(_content_claim(f"c_{pid}", pid, RID, "dispensation", content), doer=DUKE if pid == DUKE else None))
    w.acts.append(Act(id="a_made", actor=DUKE, verb="issue", via=SEAT, payload={"subject": PROP, "to": KING, "form": RENT.id}))
    w.log.append(Event("ev_made", "dispensation.issued", [P.apparatus_receipt(w, RID, "set", "Record")], ["a_made"], 0))
    assert world_q.issuer_of(w, RID) == DUKE and world_q.made_at(w, RID) == 0
    return w, content


def _pay(w, key, tick, to="S"):
    w.acts.append(Act(id=key, actor=KING, verb="transfer", payload={"subject": "R", "from": "R", "to": to, "kind": "grain", "amount": 1}))
    w.log.append(Event(f"ev_{key}", "transfer.made", [P.apparatus_receipt(w, to, "set", "Rung")], [key], tick))


def test_a_due_returns_each_period_and_a_bystander_is_offered_nothing(monkeypatch):
    w, _ = _rented(monkeypatch)
    king = w.persons[KING]
    assert world_q.dues(w, king) == (("S", NEEDY_CLASS),), "the payer owes the grantor's rung in the first period, as the place `transfer` forms on"
    _pay(w, "a_paid_elsewhere", 0, to="R")
    assert world_q.dues(w, king) == (("S", NEEDY_CLASS),), "a payment to another place does not discharge the clause"
    _pay(w, "a_paid", 0)
    assert world_q.dues(w, king) == (), "a payment to the place in the period discharges it"
    w.tick = 1
    assert world_q.dues(w, king) == (("S", NEEDY_CLASS),), "the next period owes it again (the period test)"
    for who in (LOW, DUKE):          # a bystander who heard of it, and the grantor, whom no `due` binds
        assert world_q.dues(w, w.persons[who]) == (), who
    assert world_q.breaches(w, w.persons[LOW]) == (), "a bystander is party to nothing, whatever he has heard"
    w.tick = 4
    assert not world_q.in_force(w, w.records[RID]) and world_q.dues(w, king) == (), "a `reverts` form binds no more once its term has run"


def test_kept_differs_by_what_the_payee_witnessed(monkeypatch):
    w, content = _rented(monkeypatch)
    _pay(w, "a_paid", 0)
    w.tick = 1
    duke = w.persons[DUKE]
    assert person_q.kept(duke, content, DUKE, 0, w.tick) == -1, "a payment he never heard of is a period unkept, by his own ledger"
    assert world_q.breaches(w, duke) == (KING,), "the payer the grantor reads as in breach is on his question"
    q = next(iter(world_q.questions_for(w, duke)), None)
    assert q is not None and ("breach" in {n for _, n in q.occasions}) and KING in {i for i, _ in q.classes}, q
    duke.ledger.append(Claim("c_seen_paid", DUKE, KING, "transfer.made", True, 0, "firsthand", 100, "own"))
    assert person_q.kept(duke, content, DUKE, 0, w.tick) == 1, "the same payment, held, is a period kept"
    assert world_q.breaches(w, duke) == ()


def test_a_letter_crossing_an_enemys_land_can_be_read_on_the_way(monkeypatch, war_at_will):
    """NOTICE/4: the head writes to a far enemy whose road passes another enemy's town. Over many worlds' draws some letters are taken and most arrive;
    taken, the holder reads it, the addressee does not, and the paper stays the writer's. CONTROLS: no enemy land on the road, and chance 0."""
    w, d, head, seat, war = _declared_and_heard(monkeypatch)
    here = world_q.place_of(w, head)

    def land(a):
        path = (world_q.route(w, here, world_q.place_of(w, a)) or ((), 0))[0]
        return [t.subject for s in path if (t := world_q.governing_hold(w, s)) and world_q.faction_holding(w, t.subject) == ENEMY and t.subject != a]

    far = next(a for a in sorted(world_q.members(w, ENEMY)) if world_q.place_of(w, a) and land(a))
    holder = land(far)[0]
    safe = [a for a in sorted(w.persons) if a != head and world_q.place_of(w, a) and (world_q.route(w, here, world_q.place_of(w, a)) or ((), 0))[0] and not land(a)]
    assert len(safe) >= 5, "no clean road to read the control on"
    seed = w.world_seed
    taken = 0
    for n in range(200):
        w.world_seed = n
        taken += letter_taker(w, head, far, "rec:x") == holder
        assert all(letter_taker(w, head, a, "rec:x") is None for a in safe[:5]), "a letter crossing no enemy land was taken"
    assert 20 < taken < 90, taken
    w.world_seed = seed
    w.fixtures = w.fixtures.sweep("intercept_chance", 0.0)
    assert all(letter_taker(w, head, far, f"rec:{n}") is None for n in range(50))
    w.fixtures = w.fixtures.sweep("intercept_chance", 1.0)
    w.step, w.frozen = Step.RESOLVE, False
    out = d._fold(w, mint_token(w, WriteClass.ACTS), Act("a_cov", head, "covenant", via=seat, payload={"subject": war, "to": far, "form": "homage"}),
                  Resolution("Success", {}))
    w.log.extend(out)
    monkeypatch.setattr(witness, "told_of", lambda w, e: frozenset({far}))      # ED-IN-0637: even one a paper is served on by name, as a warrant is on its officer, does not get what was taken on the road
    d.witness(mint_token(w, WriteClass.INTERIOR), out)

    def read(p):
        return any(c.subject == "rec:a_cov" and c.predicate == "content:dispensation" for c in w.persons[p].ledger)

    assert read(holder) and not read(far)
    assert world_q.hold_force(w, "rec:a_cov").subject == head, "the paper moved"

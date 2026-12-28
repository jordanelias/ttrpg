"""B11 lane A -- COMPUTED PLAY REACHES THE DUEL: the chain `challenge` -> `accept` -> a fought scene, every link
formed by the person and resolved by the fold, nothing hand-built but the world.

The links, each at its owner (the commit body carries the measurements):
  (1) formation: `challenge` forms only on a `Disputant` (`world_q.disputes_held`: a man beside him whom he holds a
      dispute with, `person_q.holds_dispute`), and carries `individual` on both parties; `capture` declares `Person`;
      a `Record` row whose cell asks a sub-kind forms only on a document his own reading says is of it
      (`options.documents_known_as`).
  (2) the challenged hears it: a witnessing addressee reads the document put to him (`witness.addressee_reads`), and
      `world_q.challenges_heard` stamps the challenge on his question (`14_VERBS_PHYSICAL_A` A4).
  (3) `accept`'s `to` is the challenge's own `challenger` (`operand_bags`' document branch).
  (4) the chooser reads `challenge` as done against its subject (`rosters.yaml: opposed_without_prize`).
  (5) `fight` no longer forms on the duel context: a duel is `accept`'s.
FALSIFIER (below): a planted grievance on a hand-built world forms the challenge, the fold issues it, the challenged
forms `accept` against the challenger and the fold fights it -- a drawn scene whose band is one of the duel's typed
outcomes; with `revert_b11a` no `challenge` forms. The realm reading (challenges issued, accepts declared, duels
yielded, seeds 0-2) is the commit body's, not an assertion here.
"""
from __future__ import annotations

from dataclasses import replace

import pytest

from ._every_reason import every_reason
from ..data import verbs as V
from ..data.requires import AllOf, TypedRequires
from ..data.verbs import VERB_TABLE
from ..decision import assemble
from ..decision import options as O
from ..data.matrix import WriteClass
from ..harness import probes as P
from ..loop import witness as WIT
from ..loop.driver import mint_token
from ..queries import world_q
from ..state.carriers import Act, Claim
from engine.substrate.descriptors import attribute_key
from .test_in10_record_operands import _acts, _resolve
from .test_in12_step9 import _world
from .test_pc10b_challenge_record import _run
from ..data.rosters import CHALLENGE_TERMS
from ._seat_at_success import challenge_at_success  # noqa: F401  (the fixture; its reason is in its module)

pytestmark = [pytest.mark.usefixtures("challenge_at_success"),   # B28.06: the duel chain after the issue is the question here, not the issue's draw
              pytest.mark.notice_off]      # R07.fi B98.18: `notice_arm` ships `on`; this file reads what a bystander deposits

A, B = "p_mid", "p_low"            # `tiny_world`: both stand at the hearth (`with` each other)
FAR = "p_high"                     # elsewhere


def revert_b11a(monkeypatch) -> None:
    """EVERY LINK OF B11 LANE A'S REACH AT ITS REVERT, for the life of one test. A test pinning a pre-lane hash calls
    it (with the earlier items' own reverts)."""
    row = VERB_TABLE["challenge"]
    req = row.requires_typed
    kept = tuple(c for c in req.requirement.clauses if getattr(c, "relation", None) != "individual")
    assert len(kept) == len(req.requirement.clauses) - 2
    monkeypatch.setitem(VERB_TABLE, "challenge", replace(row, referent_class="",
                                                         requires_typed=TypedRequires(AllOf(kept), req.names)))
    monkeypatch.setitem(VERB_TABLE, "capture", replace(VERB_TABLE["capture"], referent_class=""))
    monkeypatch.setattr(world_q, "disputes_held", lambda w, p, held=None: ())
    monkeypatch.setattr(world_q, "challenges_heard", lambda w, p, named=None: ())
    monkeypatch.setattr(O, "RECORD_SUBKINDS_BY_VERB", {})
    monkeypatch.setattr(O, "document_read", lambda p, rid, *fade: None)      # B09.01: `tick`, `decay`
    monkeypatch.setattr(O, "OPPOSED_WITHOUT_PRIZE", frozenset())
    if "fight" in O.VIOLENCE_CONTEXTS:       # an earlier item's revert (CR-87's) may have emptied the block: keep it so
        monkeypatch.setattr(O, "VIOLENCE_CONTEXTS", {**O.VIOLENCE_CONTEXTS,
                                                     "fight": ("war", "crime", "duel", "defence")})
    monkeypatch.setattr(WIT, "addressee_reads", lambda rec, pid, *_: False)   # B21.18 added the minting verb
    monkeypatch.setattr(O, "RECORD_SUBKINDS_HELD", frozenset())


def _grievance(w, holder=A, about=B):
    """`holder` saw `about` declare a fight, and his own pursuits judge it against him (`test_cr87`'s dispute)."""
    p = w.persons[holder]
    p.ledger.append(Claim("c_b11a_deed", holder, about, "fight.declared", True, w.tick, "firsthand", 100, "own"))
    p.ledger.append(Claim("c_b11a_at", holder, holder, "fight.declared", True, w.tick, "firsthand", 100, "own"))     # it was done to him (part 11 §2 step 6: a challenge needs a wrong done to him or his)
    p.pursuits = {"liberty": 1.0}


def _formed(w, pid, verb):
    p = w.persons[pid]
    qs = world_q.questions_for(w, p)
    if not qs:
        return []
    q = qs[0]
    return [c for c in O.opening_set(p, assemble(p, q, 12), q, w.fixtures) if c.verb == verb]


# ---- (1) formation ---------------------------------------------------------------------------------------------

def test_the_rows_declare_their_classes_and_challenge_asks_individuals():
    assert VERB_TABLE["challenge"].referent_class == "Disputant"
    assert VERB_TABLE["capture"].referent_class == "Person"
    rels = [getattr(c, "relation", None) for c in VERB_TABLE["challenge"].requires_typed.requirement.clauses]
    assert rels.count("individual") == 2


def test_a_grievance_beside_him_is_stamped_and_forms_the_challenge_and_none_without_it(monkeypatch):
    every_reason(monkeypatch)          # v19 FORMS: every term has its reason here; which a challenger would name is `test_accord.py`'s
    w, _ = _world()
    assert world_q.disputes_held(w, w.persons[A]) == ()
    assert not _formed(w, A, "challenge"), "CONTROL: no grievance, no challenge"
    _grievance(w)
    assert world_q.disputes_held(w, w.persons[A]) == (B,)
    assert sorted((c.subject, c.operands.get("stakes")) for c in _formed(w, A, "challenge")) == sorted((B, t) for t in CHALLENGE_TERMS)   # B28.06: one per stakes term


def test_a_grievance_against_a_man_elsewhere_is_not_stamped():
    w, _ = _world()
    _grievance(w, about=FAR)
    assert world_q.disputes_held(w, w.persons[A]) == ()


def test_the_subject_of_a_challenge_is_its_opponent_and_obliges_is_its_seats_holders_draw():
    assert O.subject_is_opponent(VERB_TABLE["challenge"])
    # B25.04 (D-31, A-24): swearing to a seat is a draw against the seat (`contests: a standing`, `counterparty: subject`), so `oblige` IS contested against its subject; it authors
    # `regard_sign: 1` (liking the holder pulls toward the oath), which the loader's opposed default (-1) would reverse
    assert O.subject_is_opponent(VERB_TABLE["oblige"]) and VERB_TABLE["oblige"].regard_sign == 1


def test_the_import_refuses_an_opposed_row_whose_second_side_is_not_its_subject():
    with pytest.raises(Exception):
        V._load_opposed_without_prize(["tell"])


def test_the_violence_context_roster_lists_no_duel_for_fight():
    assert "duel" not in V.VIOLENCE_CONTEXTS["fight"]


# ---- (2)-(4) the chain, through formation and the fold ---------------------------------------------------------

def test_falsifier_the_chain_fires_from_a_planted_grievance_and_the_revert_forms_nothing(monkeypatch):
    w, d = _world()
    _grievance(w)
    ch, *_ = _formed(w, A, "challenge")                  # B28.06: one Candidate per stakes term; the chain is the same under each
    out = _resolve(w, d, *_acts(w, A, [ch]))
    assert [e.kind for e in out] == ["challenge.issued"], [e.kind for e in out]
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    (rid,) = [r for r, rec in w.records.items() if rec.kind == "challenge"]
    pb = w.persons[B]
    assert O.documents_known_as(pb).get(rid) == frozenset({"challenge"}), "the addressee read what was put to him"
    assert world_q.challenges_heard(w, pb) == (rid,)
    acc = _formed(w, B, "accept")
    assert [(c.subject, c.operands.get("to")) for c in acc] == [(rid, A)], "one Candidate, against the challenger"
    kinds = [e.kind for e in _run(w, d, *_acts(w, B, acc))]      # RESOLVE declares; ENCOUNTER fights (a draw)
    assert kinds and kinds[0] == "accept.declared", kinds
    assert set(kinds[1:]) & {"duel.yielded", "body.changed", "person.died", "contest.undecided"}, kinds
    # THE REVERT: the same world and grievance. On this two-man world the grievance's own question names B, so the
    # unclassed row still forms the challenge (the realm's measured gap is the question that does not); the chain
    # breaks at the challenged, who holds no reading of the challenge and is offered no `accept`.
    revert_b11a(monkeypatch)
    w2, d2 = _world()
    _grievance(w2)
    ch2, *_ = [c for c in _formed(w2, A, "challenge") if c.subject == B]     # B28.06: one per stakes term
    out2 = _resolve(w2, d2, *_acts(w2, A, [ch2]))
    d2.witness(mint_token(w2, WriteClass.INTERIOR), out2)
    assert O.documents_known_as(w2.persons[B]) == {}
    assert not _formed(w2, B, "accept")


def test_accept_does_not_form_on_a_document_read_as_another_kind():
    w, _ = _world()
    p = w.persons[B]
    assert O.documents_known_as(p) == {}
    p.ledger.append(Claim("c_doc", B, "rec:x", "content:dispensation", (("terms", A), ("to", (B,)), ("at", None)),
                          0, "firsthand", 100, "own"))
    assert O.documents_known_as(p) == {"rec:x": frozenset({"dispensation"})}
    assert not V.RECORD_SUBKINDS_BY_VERB["accept"] & O.documents_known_as(p)["rec:x"]


def _reread_as(p, rid, kind):
    """`p`'s every reading of `rid` re-stemmed to `content:<kind>` (the value kept): the same document, read as `kind`."""
    n = 0
    for c in p.ledger:
        if c.subject == rid and c.predicate.startswith("content:"):
            c.predicate = f"content:{kind}"
            n += 1
    assert n, "the addressee held a reading to re-stem"


def test_falsifier_accept_forms_through_opening_set_only_on_a_document_read_as_a_challenge():
    """THE SUB-KIND FILTER, THROUGH `opening_set` (`decision/options.py`, the non-holding branch of
    `RECORD_SUBKINDS_BY_VERB`): the challenged holds a reading of a real challenge Record, so `challenges_heard` still
    puts it on his question, and `accept` forms on it only while his reading says it is a challenge. The same document
    read as `works` forms no `accept`. Seen RED with the filter deleted (`accept` formed on the misread document, against
    `p_mid`). `works` and not `dispensation`: a `dispensation` reading answers `accept`'s fan operand from the document
    (`rosters.yaml: record_sourced_operands`), so the operand bag declines it with or without the filter; a kind that
    sources no operand falls through to the bag per person known, where the filter is the only gate."""
    w, d = _world()
    _grievance(w)
    ch, *_ = _formed(w, A, "challenge")                  # B28.06: one Candidate per stakes term; the chain is the same under each
    d.witness(mint_token(w, WriteClass.INTERIOR), _resolve(w, d, *_acts(w, A, [ch])))
    (rid,) = [r for r, rec in w.records.items() if rec.kind == "challenge"]
    pb = w.persons[B]
    assert [c.subject for c in _formed(w, B, "accept")] == [rid], "CONTROL: read as a challenge, it forms"
    _reread_as(pb, rid, "works")
    assert O.documents_known_as(pb) == {rid: frozenset({"works"})}
    assert world_q.challenges_heard(w, pb) == (rid,), "the referent still reaches his question"
    assert not _formed(w, B, "accept"), "a document he reads as works is no challenge to him"


def test_falsifier_a_held_document_read_as_another_kind_declines_carry():
    """THE HOLDING BRANCH (`RECORD_SUBKINDS_HELD`, `carry` on a petition): the petitioner holds his filed petition and
    `carry` forms on it while he holds no reading of it (unknown forms) and while his reading says petition; the same
    held document read as a dispensation declines. Seen RED with the filter deleted (`carry` formed on the misread one)."""
    from .test_in45_carry import PETITION, PETITIONER, _carries, _filed
    w, _d = _filed()
    p = w.persons[PETITIONER]
    assert O.documents_known_as(p) == {}
    (q,) = world_q.questions_for(w, p)
    assert [c.subject for c in _carries(w, p, q)] == [PETITION], "CONTROL: unread, it forms"
    p.ledger.append(Claim("c_pet_read", PETITIONER, PETITION, "content:petition", (("terms", A), ("to", "p_high")),
                          0, "firsthand", 100, "own"))
    (q,) = world_q.questions_for(w, p)
    assert [c.subject for c in _carries(w, p, q)] == [PETITION], "CONTROL: read as a petition, it forms"
    _reread_as(p, PETITION, "dispensation")
    (q,) = world_q.questions_for(w, p)
    assert (PETITION, "Record") in q.classes, "the held document still reaches his question"
    assert _carries(w, p, q) == [], "a held document he reads as a dispensation is no petition to carry"


# ---- (5) the outcome travels (B42.11, c_feud R3's shape) -------------------------------------------------------

YIELD = "duel.yielded"
ROOM, ELSEWHERE = "p_other", FAR   # the hearth holds A, B and ROOM; the settlement holds D alone


def _a_duel(i):
    """One duel on `tiny_world`, R3's `setup`: B (the wronged man, justice 3, a planted deed of A's and a stored grudge) challenges A
    with a subject-only payload, as a computed challenge carries; A accepts; the fold fights it and WITNESS deposits. Returns the
    world and the scene's `(pid, label)` ending."""
    w, d = _world()
    for pid in (A, B, ROOM, ELSEWHERE):
        w.persons[pid].pursuits = {"justice": 3.0}
    for pid in (A, B):
        w.persons[pid].attributes = {attribute_key("Endurance"): 4, attribute_key("Strength"): 4}
    _grievance(w, holder=B, about=A)
    w.persons[B].pursuits = {"justice": 3.0}
    w.persons[B].stance = list(w.persons[B].stance) + [(A, -4.0, 1.0)]

    def run(act):
        out = _run(w, d, act)
        d.witness(mint_token(w, WriteClass.INTERIOR), out)
        return out
    run(Act(id=f"ch{i}", actor=B, verb="challenge", payload={"subject": A}))
    out = run(Act(id=f"acc{i}", actor=A, verb="accept", payload={"subject": f"rec:ch{i}", "to": B}))
    return w, next((e.ending for e in out if getattr(e, "ending", None)), ())


def test_a_yield_reaches_the_settlement():
    """c_feud R3's shape: D, in the settlement and NOT the room, holds `duel.yielded` about the yielder in every yield trial (today 0
    of 6). CONTROL: the wound (`body.changed`) travelled before, so D holds it in every trial. The regard half of the entry's test
    (the room's and the settlement's regard of the yielder moves) is not asserted: the cells and the doer rule it needs are held back
    (B42.11's receipt). [ASSUMPTION: the test name and n = 10 act ids, B42.11's entry]"""
    checked = wound_held = 0
    for i in range(10):
        w, ending = _a_duel(i)
        wound_held += any(c.predicate == "body.changed" for c in w.persons[ELSEWHERE].ledger)
        yielded = [p for p, label in ending if label == "yielded"]
        if not yielded:
            continue
        (y,) = yielded
        checked += 1
        assert any(c.predicate == YIELD and c.subject == y for c in w.persons[ELSEWHERE].ledger), \
            f"trial {i}: D, in the settlement and not the room, was never told {y} yielded"
    assert checked >= 6, f"only {checked} yield trials of 10"
    assert wound_held == 10, "CONTROL: the wound's reach (`body.changed`) reached D in every trial"


def test_a_yield_is_its_yielders_deed_and_its_cells_move_the_regard_of_him_alone(monkeypatch):
    """A YIELD'S CLAIM IS ABOUT ITS DOER (`rosters.yaml: kinds_whose_subject_is_the_doer`). `duel.yielded` is earned by the yielder alone
    (`effects_combat.py`), so its claim's subject is the yielder, and `claim_subjects` no longer adds the act's actor as a second
    subject when the CHALLENGER yields (before, every hearer also held "the accepting actor yielded"). Over every yield trial the two
    authored cells (`rigid_flexible` +0.4, `grandiose_humble` +0.3) move the regard of the YIELDER of the room's man C and of the
    settlement's D, who was never in the room and holds it `told`; the VICTOR's regard is equal with the cells and without in every
    trial, a yield or none (CONTROL); and the wound's reach (`body.changed`) is unchanged. [ASSUMPTION: n = 44 act ids]"""
    from ..queries import person_q as PQ
    axes = tuple(ax for ax in PQ._AXES if V.align_kind(YIELD, ax))        # the axes the yield is celled on, read off the table
    assert len(axes) == 2, f"the two yield cells are authored: {axes}"
    shipped = V.ALIGNMENT
    zeroed = {ax: {**row, **({"deed:" + YIELD: 0.0} if ax in axes else {})} for ax, row in shipped.items()}

    def regard(w, pid, tgt, table):
        monkeypatch.setattr(V, "ALIGNMENT", table)
        return PQ.regard(w.persons[pid], tgt, w.fixtures)

    n_yield = n_challenger = n_actor = n_victor_reads = n_none = 0
    for i in range(44):
        w, ending = _a_duel(i)
        assert all(any(c.predicate == "body.changed" for c in w.persons[h].ledger) for h in (ROOM, ELSEWHERE) if h in w.persons), \
            f"trial {i}: CONTROL: the wound did not reach the room and the settlement"
        yielded = [p for p, label in ending if label == "yielded"]
        for who in (A, B):                                       # the victor, or both parties when nobody yielded
            if who in yielded or who not in w.persons:
                continue
            for h in (A, B, ROOM, ELSEWHERE):
                if h == who or h not in w.persons:
                    continue
                assert regard(w, h, who, shipped) == regard(w, h, who, zeroed), f"trial {i}: {h}'s regard of {who} (no yield by him) moved with the cells"
                n_victor_reads += 1
        if not yielded:
            n_none += 1
            continue
        (y,) = yielded
        n_yield += 1
        if y == B:
            n_challenger += 1
            held = [h for h in (A, B, ROOM, ELSEWHERE) if any(c.predicate == YIELD and c.subject == A for c in w.persons[h].ledger)]
            assert not held, f"trial {i}: {held} hold 'the accepting actor yielded' though the challenger did"
        else:
            n_actor += 1
        for h in (ROOM, ELSEWHERE):
            assert regard(w, h, y, shipped) != regard(w, h, y, zeroed), f"trial {i}: {h}'s regard of the yielder {y} did not move with the cells"
    assert n_yield >= 22 and n_challenger and n_actor and n_none and n_victor_reads >= 100, (n_yield, n_challenger, n_actor, n_none, n_victor_reads)

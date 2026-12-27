"""v12 B25.09 (`14_VERBS_SOCIAL2_C_case_question_confession` §1): THE CASE FILE CARRIES THE CHARGE.

Lane: the season loop's governance acts (game-state: each test observes the case file `open_case` mints and the act that minted it).

  * `test_every_case_file_carries_its_openers_charge` -- the gate's §1 line: a case file an act with a `said` opened has `charge` equal to a claim its OPENER held at
    the act (his own ledger, by `person_q.said_of`), `terms` the matter and `arrangement` the one the act named (`None` for a computed case); on the hearing world
    (`governance_spine.build_hearing`, played a season, a handful of seeds) and on a hand-built seat where the claim is held and where it is another's;
  * `test_an_opener_with_no_claim_on_the_party_opens_no_case` -- the falsifier: the opener's own ledger is the only one read, so a claim held by someone else gives
    him nothing to charge and `open_case` refuses (`case.refused`, the `charge` key) and mints nothing;

  * `test_a_confession_is_filed_by_degree` (B25.10, S2C §5's gate line) -- with one planted `detain` and a case file `open_case` minted (no petition docketed), `interrogate` is admitted
    (`_req_interrogate` clause 3's case-file arm) and at a PLANTED band the fold files one `confession` stage on that case file: Overwhelming and Success one `filed` stage at weight 1.0,
    Partial one at 0.5, Failure none (`confession.withheld` is emitted and nothing is filed); the stage is B24.25's shape, so `person_q.proof_kind` reads its claim as `confession` and the
    host's `_exhibits_of` takes it as an exhibit. CONTROL: the petition-only charge (clause 3's petition arm, as before) is still admitted and folds, its stage on the petition, its own
    file (`world_q.case_file_of`); custody with neither is refused before any draw.

The realm readings (the hash, `aperture`'s counts) are commit-body readings, never assertions here.
"""
from __future__ import annotations

from ..data.matrix import Step
from ..harness import scenarios
from ..loop.predicates import _req_interrogate
from ..queries import person_q, world_q
from ..queries.world_q import docketed
from ..queries.inputs import is_filed
from ..seam.wrappers.sigma import _exhibits_of
from ..state.attribution import causing_act
from ..state.carriers import Claim, Said
from ..state.gate import purview_reaches
from . import test_in12_arrest as ARREST
from . import test_in12_interrogate as INTERROGATE
from .test_u7_remit import DUKE, PARTY, _fold, _kinds, _open, _world

import pytest

pytestmark = pytest.mark.notice_off      # R07.fi B98.18: `notice_arm` ships `on`; this file reads what a bystander deposits

HEARING_SEEDS = range(3)


def _case_events(w):
    """`(case file Record, the Event that minted it, the act that caused it)` for every `case.opened` Event in the log."""
    out = []
    for e in w.log:
        if e.kind != "case.opened":
            continue
        (rid,) = [c.subject for c in e.changes if getattr(w.records.get(c.subject), "kind", None) == "case"]     # B28.33: the opening also mints the party's citation
        out.append((w.records[rid], e, causing_act(w, e)))
    return out


def _held(w, who, said):
    """Does `who` hold a claim equal to `said` (subject, predicate, value)?"""
    return any((c.subject, c.predicate, c.value) == (said["subject"], said["predicate"], said["value"]) for c in w.persons[who].ledger)


def test_every_case_file_carries_its_openers_charge():
    # (1) hand-built: the Duke holds a claim on the party (`_world` seeds it), says it, and the file carries it.
    w, d = _world()
    said = person_q.said_of(w.persons[DUKE].ledger, PARTY, w.fixtures, w.persons[DUKE])
    assert isinstance(said, Said), "control: the Duke holds a claim on the party"
    assert _kinds(_fold(w, d, _open("oc", said=said, subject=PARTY))) == ["case.opened"]
    file = w.records["rec:oc"]
    assert file.kind == "case"
    assert file.subject_matter == {"terms": PARTY, "charge": said._asdict(), "arrangement": "arbitration", "accuser": DUKE, "offence": None}, file.subject_matter
    assert _held(w, DUKE, file.subject_matter["charge"]), "the charge is a claim the opener holds"
    # `ABOUT_KEYS` reads what a case file is about from its `terms` (the one owner of "what a document is about")
    assert person_q.ABOUT_KEYS["case"] == "terms"
    # (2) the hearing world, computed play: every case file an act with a `said` opened carries a charge its opener held.
    checked = computed = 0
    for seed in HEARING_SEEDS:
        w = scenarios.run("hearing", seed, 1)["world"]
        for rec, e, act in _case_events(w):
            sm = rec.subject_matter
            assert rec.kind == "case" and set(sm) == {"terms", "charge", "arrangement", "accuser", "offence"}, (seed, rec.id, sm)
            said = act.payload.get("said")
            assert sm["terms"] == act.payload["subject"]
            if said is None:                   # a hand-built opening (the hearing's premise) says nothing
                assert sm["charge"] is None, (seed, rec.id, sm)
                continue
            computed += 1
            assert sm["charge"] == said._asdict(), (seed, rec.id)
            assert sm["charge"]["subject"] == sm["terms"], "the charge is a claim about the party"
            assert _held(w, act.actor, sm["charge"]), (seed, rec.id, "the opener held no such claim")
            checked += 1
    assert checked >= 1 and checked == computed, (checked, computed)


def test_an_opener_with_no_claim_on_the_party_opens_no_case():
    w, d = _world()
    w.persons[DUKE].ledger[:] = [c for c in w.persons[DUKE].ledger if c.subject != PARTY]
    other = next(p for p in w.persons if p != DUKE)
    w.persons[other].ledger.append(Claim("c_other_knows", other, PARTY, "exists:Person", 1, 0, "firsthand", 100, "own"))
    assert person_q.said_of(w.persons[DUKE].ledger, PARTY, w.fixtures, w.persons[DUKE]) is None, "control: the Duke holds nothing on the party"
    out = _fold(w, d, _open("oc", subject=PARTY))
    assert _kinds(out) == ["case.refused"], _kinds(out)
    assert "rec:oc" not in w.records and not [i for i in w.docket if i["matter"] == PARTY]


def _jailed_world(charge):
    """The arrest world with the prisoner in a live `detain` at the Duke's seat, and the charge laid as `charge` says: `"case"` the Duke's real `open_case` (a case file, no petition
    on its docket item), `"petition"` a carried petition (no case file), `"none"` nothing."""
    w, d = ARREST._world(pool_default=30)
    INTERROGATE._custody(w)
    ARREST._stand(w, ARREST.DUKE, "Hh")    # v17 COURTS/2: the Duke questions the man he is with
    if charge == "case":
        said = person_q.said_of(w.persons[ARREST.DUKE].ledger, ARREST.PRISONER, w.fixtures, w.persons[ARREST.DUKE])
        opened = ARREST._act("oc", "open_case", ARREST.DUKE, ARREST.SEAT, subject=ARREST.PRISONER, said=said)
        assert _kinds(ARREST._fold(w, d, opened)) == ["case.opened"]
    elif charge == "petition":
        INTERROGATE._charge(w)
    w.step = Step.RESOLVE                  # `_fold_at` is the fold's body alone: the barrier a write is classed at is the one the worlds above that folded an act had set
    return w, d, ARREST._act("i1", "interrogate", ARREST.DUKE, ARREST.SEAT, subject=ARREST.PRISONER)


def _confessions(w, rid):
    return [st for st in w.records[rid].stages if is_filed(st) and person_q.proof_kind(st[4]) == person_q.CONFESSION_MATTER]


def test_a_confession_is_filed_by_degree():
    expect = {"Overwhelming": 1.0, "Success": 1.0, "Partial": 0.5, "Failure": None}
    checked = 0
    for band, weight in expect.items():
        w, d, act = _jailed_world("case")
        (item,) = [i for i in w.docket if i["matter"] == ARREST.PRISONER]
        assert item.get("petition") is None, "control: the charge is a case file alone"
        assert _req_interrogate(w, act).ok is True, "the case file is a charge (clause 3)"
        file = item["case"]
        assert not _confessions(w, file), "control: nothing filed before the questioning"
        out = ARREST._fold_at(w, d, band, act)
        assert _kinds(out) == list(ARREST.VERB_TABLE["interrogate"].emits_by_degree[band]), (band, _kinds(out))
        got = _confessions(w, file)
        if weight is None:
            assert got == [] and not [st for st in w.records[file].stages if is_filed(st)], (band, w.records[file].stages)
            checked += 1
            continue
        (st,) = got
        tick, kind, side, rung, ref, wt, origin, act_id = st
        assert (kind, side, wt, origin, act_id) == ("filed", "for", weight, ARREST.PRISONER, "i1"), (band, st)
        assert isinstance(ref, Said) and ref.subject == ARREST.PRISONER and ref.value is True and ref.predicate == _kinds(out)[0], (band, ref)
        (ex,) = [e for e in _exhibits_of(w, file) if e.kind == person_q.CONFESSION_MATTER]      # the host takes it as an exhibit of that kind, on the case file
        assert ex.weight == weight and ex.side == "for", (band, ex)
        checked += 1
    assert checked == 4
    # CONTROL: the petition-only charge still admits and folds (clause 3's petition arm); its stage lands on the petition, its own case file
    w, d, act = _jailed_world("petition")
    assert _req_interrogate(w, act).ok is True
    assert _kinds(ARREST._fold_at(w, d, "Success", act)) == ["confession.made"]
    (st,) = _confessions(w, INTERROGATE.PETITION)
    assert st[5] == 1.0
    # CONTROL: custody with neither a petition nor a case file is refused before any draw
    w, d, act = _jailed_world("none")
    out, draws = INTERROGATE._fold_counting(w, d, act)
    assert _kinds(out) == ["interrogation.refused"] and draws == 0, (_kinds(out), draws)



# ---- B25.11 (H-313; v14 D-22): `interrogate` asks WHOSE CUSTODY and WHOSE DUCHY; a case-borne charge is interrogable ----

def _held_and_charged(who=ARREST.PRISONER, seat=ARREST.SEAT, holder=ARREST.WATCHMAN):
    """The arrest world with `who` in a live `detain` at `seat`, charged by a carried petition naming him (what clause 3 admits), the barrier at RESOLVE as `_jailed_world`'s."""
    w, d = ARREST._world(pool_default=30)
    INTERROGATE._custody(w, who=who, seat=seat)
    INTERROGATE._charge(w, accused=who, holder=holder)
    ARREST._stand(w, ARREST.DUKE, "R" if who == ARREST.FAR else "Hh")
    w.step = Step.RESOLVE
    return w, d, ARREST._act("i1", "interrogate", ARREST.DUKE, ARREST.SEAT, subject=who)


def _refused_before_any_draw(w, d, act):
    out, draws = INTERROGATE._fold_counting(w, d, act)
    return _kinds(out) == ["interrogation.refused"] and draws == 0


def test_interrogate_with_another_seats_custody_is_refused():
    # the watch seat's custody (the same prisoner, charged) is not the Duke's seat's to question through
    w, d, act = _held_and_charged(seat=ARREST.WATCH)
    assert _req_interrogate(w, act).ok is False
    assert _refused_before_any_draw(w, d, act), "refused in the fold's `requires` step, before the seam draws"
    # CONTROL: the same act with the custody the Duke's own seat's executes
    w, d, act = _held_and_charged(seat=ARREST.SEAT)
    assert _req_interrogate(w, act).ok is True
    assert _kinds(ARREST._fold_at(w, d, "Success", act)) == ["confession.made"]
    # CONTROL: an act naming no seat (the actor as himself) is no seat's questioning
    w, d, act = _held_and_charged(seat=ARREST.SEAT)
    assert _req_interrogate(w, ARREST._act("i2", "interrogate", ARREST.DUKE, None, subject=ARREST.PRISONER)).ok is False


def test_interrogate_of_a_subject_outside_the_duchy_is_refused():
    # FAR lives at `R`, above the Duke's rung: the custody is the Duke's seat's and the charge is laid, and the seat's purview does not reach him
    w, d, act = _held_and_charged(who=ARREST.FAR)
    assert not purview_reaches(w, w.offices[ARREST.SEAT], world_q.place_of(w, ARREST.FAR)), "control: FAR is outside the Duke's purview"
    assert _req_interrogate(w, act).ok is False
    assert _refused_before_any_draw(w, d, act)
    # CONTROL: the man inside the duchy, held and charged the same way, is admitted and executes
    w, d, act = _held_and_charged(who=ARREST.PRISONER)
    assert purview_reaches(w, w.offices[ARREST.SEAT], world_q.place_of(w, ARREST.PRISONER))
    assert _req_interrogate(w, act).ok is True
    assert _kinds(ARREST._fold_at(w, d, "Success", act)) == ["confession.made"]


def test_a_case_borne_prisoner_is_interrogable():
    # v14 D-22: the prisoner a case `open_case` opened names (docket item with a case file, no petition) is questioned through the real fold, one contest, to a `confession.*` kind
    w, d, act = _jailed_world("case")
    (item,) = [i for i in w.docket if i["matter"] == ARREST.PRISONER]
    assert item.get("petition") is None and item.get("case"), "control: the charge is a case file alone"
    assert _req_interrogate(w, act).ok is True
    out, draws = INTERROGATE._fold_counting(w, d, act)
    assert _kinds(out)[0].startswith("confession.") and draws >= 1, (_kinds(out), draws)
    # CONTROL: a prisoner no docket item names is still refused before any draw
    w, d, act = _jailed_world("none")
    assert not docketed(w, ARREST.PRISONER) and _req_interrogate(w, act).ok is False
    assert _refused_before_any_draw(w, d, act)


# ---- B25.14 (S2C §3; CP-T06-05): `interview` -- A DRAW TO ENGAGE, THEN THE QUESTIONED ANSWERS ----
#
# A hand-built world (`probes.tiny_world`, both men at the hearth `Hh`): the copyist ASKER holds a claim on the seam TOPIC and is put to ask the clerk ASKED about it
# (his question is about that claim and carries ASKED as a `Person`, so `_derive_operand`'s `on` is the seam); ASKED holds his own reading of the seam from tick 0, so
# it raises no question of its own at tick 2. The interview is folded on the real draw (`scenarios.step`), and ASKED deliberates once more in the same tick on the
# shipped chooser (`boot.chooser`, his own draw seed per act id): the question he answers first (`aggregate_questions`) and the acts he releases.
# The realm readings (the hash, `aperture`'s counts) are commit-body readings, never assertions here.

ASKER, ASKED, TOPIC = "p_low", "p_mid", "site_seam"


def _asking_world():
    from ..harness import probes as P
    from ..loop.driver import SeasonDriver
    w = P.tiny_world()
    w.tick = 2
    w.persons[ASKED].ledger.append(Claim("c_held", ASKED, TOPIC, "condition", 12, 0, "seen", 80, "own"))
    w.persons[ASKER].ledger.append(Claim("c_about", ASKER, TOPIC, "condition", 3, 1, "seen", 80, "own"))
    return w, SeasonDriver(w)


def _interview_act(w, act_id, questioning="calm"):
    """The `interview` ASKER forms on ASKED from his question about his claim on the seam (`opening_set`, the real formation), minted as `act_id`, at the `questioning` approach
    (B26.01: the formation fans one Candidate per approach; `calm`, the default, is the interview these tests were written on)."""
    from ..decision import assemble
    from ..decision.choose import _payload_of
    from ..decision.options import opening_set
    from ..state.carriers import Act, Question
    p = w.persons[ASKER]
    q = Question("q:claim:c_about", "claim_landed", (TOPIC,), "c_about", classes=((ASKED, "Person"),))
    (c,) = [c for c in opening_set(p, assemble(p, q, 12), q, w.fixtures) if c.verb == "interview" and c.operands.get("questioning") == questioning]
    return Act(act_id, ASKER, "interview", payload=_payload_of(c))


def _answers(w, seed):
    """ASKED's next deliberation in the same tick, on the shipped chooser at draw seed `seed`: `(the question he answers, his `tell`/`lie` of the seam to ASKER)`."""
    from .. import decision
    from ..boot.chooser import chooser
    from ..loop.driver import resolvable_verbs
    from ..seam.wrappers.sigma import believed_odds_query
    from ..state.carriers import interior_of
    p = w.persons[ASKED]
    qs = world_q.questions_for(w, p)
    q = decision.aggregate_questions(qs, w.fixtures.get("question_aggregation_rule"))
    me = interior_of(p, w.tick, w.fixtures.claim_decay())
    v = decision.assemble(me, q, w.fixtures.get("view_k"), questions=qs, odds=believed_odds_query(w, p))
    out = chooser(w, only=ASKED, verbs=resolvable_verbs(), draw_seed=seed)(
        me, v, None, lambda: decision.budget(me, v, w.fixtures.get("scene_budget"), w.fixtures))
    acts = [a for sc in out for a in getattr(sc, "acts", (sc,))]
    return q, [a for a in acts if a.verb in ("tell", "lie") and (a.payload or {}).get("subject") == TOPIC and (a.payload or {}).get("to") == ASKER]


def test_the_questioned_answer_or_decline():
    """S2C Gate §3 on the hand-built world, act ids `iv0`-`iv39` (the seeds, as many as the test below reads; ten asked him once, v17 M.C: what spends neither five is done at a score above 0): the interview is formed on the topic of the asker's question (`on`, and no `said`:
    he asks and tells him nothing, v17 NEWS/1); across the draws `interview.declined` occurs, and at some draw the man questioned is asked (his question is the `asked` one, on
    the topic, carrying the asker) and in the same tick forms a `tell` or `lie` of the topic to the asker; folded, the asker holds the answer with him on its chain."""
    a = _interview_act(_asking_world()[0], "iv")
    assert a.payload["on"] == TOPIC and "said" not in a.payload, a.payload
    declined = answered = held = 0
    for i in range(40):
        w, d = _asking_world()
        kinds = [e.kind for e in scenarios.step(w, d, _interview_act(w, f"iv{i}"))]
        declined += kinds == ["interview.declined"]
        if "interview.asked" not in kinds:
            continue
        q, answer = _answers(w, i)
        assert q.source == "asked" and q.referents == (TOPIC,) and q.referents_for("Asker") == (ASKER,), q
        answered += bool(answer)
        for act in answer[:1]:
            told = [e.kind for e in scenarios.step(w, d, act)]
            held += any(c.subject == TOPIC and c.chain and c.chain[-1] == ASKED for c in w.persons[ASKER].ledger) and "news.told" in told
    assert declined >= 1 and answered >= 4 and held >= 1, (declined, answered, held)        # one in ten answers, as when ten were asked (7 of 40 read, 33 declined)


def test_the_questioned_answers_the_asker_at_some_draw():
    """CP-T06-05's falsifier (B25.08): across 40 act-id draws, the man questioned forms `tell(topic, to=asker)` (or `lie`) at his later deliberation that tick at a
    share above zero. CONTROL, read at the parent tree (9470bf1, `interview` emitting `finding.made`): 0 of 40 -- he never answers the asker on the topic; equal
    shares would mean the item does nothing. Read at the build without the asking act's deposits superseded (`world_q.asked_questions`): 0 of 40 too, the `seen` of
    his home rung outranking the asked question every time."""
    share = 0
    for i in range(40):
        w, d = _asking_world()
        scenarios.step(w, d, _interview_act(w, f"iv{i}"))
        share += bool(_answers(w, i)[1])
    assert share > 0, share


# ---- B25.27: a refusal NAMES ITS CLAUSE in `Event.observed`, the way a typed conjunct's own read does ----
#
# `interrogate` is a predicate row (`loop/predicates.py::_req_interrogate`), `tie`'s counterparty refusal is the fold's own and a seam refusal (`refused[one_character]`, `refused[abridged_self]`) is the
# provider's: none left a read on the refusal Event (the clause text went to the harness trace alone), so four refusals of `interrogate`, a `tie` to himself and a plea the seam
# refused each read alike. A refusal that no read of its own decided carries `Observation(subject, "clause:<name>", False)` LAST (`loop/resolve.py::_names_clause`; the stem is
# world-only, so WITNESS deposits no claim of it). A typed conjunct that reads (`exists:DocketItem`, `bench:<seat>`, `untied:<actor>`) keeps the read that decided it and gains nothing.

def _decided_by(event):
    """The last read an Event carries, as `(subject, predicate, value)`: the one that decided a refusal."""
    o = event.observed[-1] if event.observed else None
    return (o.subject, o.predicate, o.value) if o is not None else None


def test_each_refusal_of_interrogate_names_the_clause_that_refused():
    cases = {}
    w, d = ARREST._world(pool_default=30)
    w.step = Step.RESOLVE
    INTERROGATE._charge(w)                                                   # charged and free: custody is the clause
    cases["custody"] = (w, d, ARREST._act("i1", "interrogate", ARREST.DUKE, ARREST.SEAT, subject=ARREST.PRISONER))
    cases["own_seat"] = _held_and_charged(seat=ARREST.WATCH)                 # his custody is the watch seat's
    cases["purview"] = _held_and_charged(who=ARREST.FAR)                     # the custody is the seat's and he lives above the duchy
    cases["charge"] = _jailed_world("none")                                  # held for the seat, no docket item names him
    wp, dp, ap = _held_and_charged()                                         # v17 COURTS/2: everything in order, and the Duke elsewhere
    ARREST._stand(wp, ARREST.DUKE, "S")
    cases["presence"] = (wp, dp, ap)
    w0, d0 = ARREST._world(pool_default=30)
    w0.step = Step.RESOLVE
    cases["person"] = (w0, d0, ARREST._act("i0", "interrogate", ARREST.DUKE, ARREST.SEAT, subject="p_nobody"))     # the subject is no person the world holds
    # `seat` is the seventh clause and no act reaches it: an act exercised through no seat the world holds is refused at ELIGIBILITY first (`clause:eligibility`, the row's gate), so the
    # clause is a guard behind the eligibility one, not a refusal a hand-built act can show.
    for clause, (w, d, act) in cases.items():
        out, draws = INTERROGATE._fold_counting(w, d, act)
        assert _kinds(out) == ["interrogation.refused"] and draws == 0, (clause, _kinds(out), draws)
        assert _decided_by(out[0]) == (act.payload["subject"], f"clause:{clause}", False), (clause, out[0].observed)
    # CONTROL: the admitted act (the same custody, seat and charge) is no refusal and carries no clause read
    w, d, act = _held_and_charged()
    out, _ = INTERROGATE._fold_counting(w, d, act)
    assert _kinds(out)[0].startswith("confession.") and not [o for e in out for o in e.observed if o.predicate.startswith("clause:")], out


def test_a_speech_and_a_determination_refused_read_what_refused_them():
    from .test_sc01_speak import _speak
    from .test_u7_remit import OUTSIDER, _determine
    # an undocketed matter: the typed `docket` conjunct's own read decides it (unchanged: a typed refusal is read as before)
    w, d = _world()
    (undocketed,) = _fold(w, d, _speak("sp0"))
    assert undocketed.kind == "speech.unheard" and _decided_by(undocketed) == ("p_mid", "exists:DocketItem", 0), undocketed.observed
    # a person the bench does not reach: the `bench` conjunct's read (unchanged)
    w, d = _world()
    w.docket.append({"date": None, "matter": OUTSIDER})
    (e,) = _fold(w, d, _determine("dt1", subject=OUTSIDER))
    assert e.kind == "determine.refused" and _decided_by(e) == ("p_king", "bench:off_duke", False), e.observed
    # a speech the seam refuses (the Duke's own matter, nobody else in the room: `refused[one_character]`): the typed cell held, the seam's own key is named
    w, d = _world()
    w.docket.append({"date": None, "matter": DUKE})
    (e,) = _fold(w, d, _speak("sp1", actor=DUKE, subject=DUKE))
    assert e.kind == "speech.unheard" and _decided_by(e) == (DUKE, "clause:one_character", False), e.observed
    assert _decided_by(e) != _decided_by(undocketed)                         # it no longer reads like the undocketed one
    # the seam's other keys read the same way (`abridged_self` is not reached by a hand-built room here): the name is the key a refused proceeding carries, else its status
    from ..loop.resolve import _seam_clause
    from ..seam import ContestRefused
    assert _seam_clause(ContestRefused("REFUSED", "refused[abridged_self]: an abridged act needs someone addressed")) == "abridged_self"
    assert _seam_clause(ContestRefused("PARTY-GAP", "no claimant")) == "party_gap" and _seam_clause(None) is None


def test_a_tie_refused_for_himself_names_the_clause_and_a_live_bond_its_own_read():
    from . import test_vm_s2_d_tie as TIE
    from ..state.carriers import Act, Tenure
    w, d = TIE._world()
    w.persons[TIE.ACTOR].ledger.append(Claim("c_self", TIE.ACTOR, TIE.ACTOR, "seen", True, 1, "firsthand", 100, "own"))
    formed = TIE._tie_act(w, "t0")
    (e,) = scenarios.step(w, d, Act("t1", TIE.ACTOR, "tie", payload={**formed.payload, "to": TIE.ACTOR, "subject": TIE.ACTOR}))
    assert e.kind == "tie.refused" and all(o.value is True for o in e.observed[:4]), e.observed       # every conjunct of the cell read True
    assert _decided_by(e) == (TIE.ACTOR, "clause:counterparty", False), e.observed
    assert not [c for p in w.persons.values() for c in p.ledger if str(c.predicate).startswith("clause")], "WITNESS deposits no claim of a clause read"
    # CONTROL: a bond already live is refused on its own conjunct, `untied`, whose read is kept and gains no clause read
    w, d = TIE._world()
    formed = TIE._tie_act(w, "t2")
    w.add_tenure(Tenure("t_live", TIE.ACTOR, TIE.PARTNER, "tie", since=0, degree="Success"))
    (e,) = scenarios.step(w, d, Act("t3", TIE.ACTOR, "tie", payload=formed.payload))
    assert e.kind == "tie.refused" and _decided_by(e) == (TIE.PARTNER, f"untied:{TIE.ACTOR}", False), e.observed
    assert not [o for o in e.observed if o.predicate.startswith("clause:")]


def test_a_confession_reads_the_confessors_own_claim_of_his_deed():
    """S-R04.c3.05 (H-310): the Duke charges the prisoner with a deed (`record.forged`, the charge on the case file); at every band that files (Overwhelming, Success, Partial) the interrogation files a confession
    ONLY where the prisoner's own ledger holds a claim of that deed as his (`(prisoner, record.forged, True)`), and files none, the act refused as written nothing, where it holds none. CONTROL: the same world
    and bands with his claim planted file the stage as `test_a_confession_is_filed_by_degree` reads it. At Failure the innocent and the guilty read alike (`confession.withheld`): a questioning that failed
    says nothing of what there was to confess."""
    checked = 0
    for planted in (False, True):
        for band in ("Overwhelming", "Success", "Partial", "Failure"):
            w, d, act = _jailed_world("none")
            charge = Said(ARREST.PRISONER, "record.forged", True, 100)
            assert _kinds(ARREST._fold(w, d, ARREST._act("oc", "open_case", ARREST.DUKE, ARREST.SEAT, subject=ARREST.PRISONER, said=charge))) == ["case.opened"]
            if planted:
                w.persons[ARREST.PRISONER].ledger.append(Claim("c_own", ARREST.PRISONER, ARREST.PRISONER, "record.forged", True, 0, "firsthand", 100, "own"))
            (item,) = [i for i in w.docket if i["matter"] == ARREST.PRISONER]
            w.step = Step.RESOLVE
            out = ARREST._fold_at(w, d, band, act)
            got = _confessions(w, item["case"])
            if band == "Failure":
                assert got == [] and _kinds(out) == ["confession.withheld"], (planted, _kinds(out))
            elif planted:
                assert len(got) == 1 and _kinds(out) == list(ARREST.VERB_TABLE["interrogate"].emits_by_degree[band]), (band, _kinds(out))
            else:
                assert got == [] and _kinds(out) == ["interrogation.refused"], (band, _kinds(out))
            checked += 1
    assert checked == 8


def test_a_lone_half_confession_is_no_proof_level():
    """S-R04.c3.03 (H-954 (2)): the case file's one confession stands as a proof level for the questioner by its weight -- Success 1.0 one level, Partial 0.5 NONE (half a proof is not one: the exact half is not
    rounded up), Failure nothing filed. Read through the roll's own counter (`roll.standing_levels` over the file's exhibits), the one the sitting's board reads too. CONTROL: two Partial halves on one file make one."""
    import importlib
    roll = importlib.import_module("modules.social_contest.roll")
    got = {}
    for band in ("Overwhelming", "Success", "Partial", "Failure"):
        w, d, act = _jailed_world("case")
        (item,) = [i for i in w.docket if i["matter"] == ARREST.PRISONER]
        ARREST._fold_at(w, d, band, act)
        held = [e for e in _exhibits_of(w, item["case"]) if e.kind == person_q.CONFESSION_MATTER]
        got[band] = roll.standing_levels(held, "for")[0]
    assert got == {"Overwhelming": 1, "Success": 1, "Partial": 0, "Failure": 0}, got
    assert roll.standing_levels([type("E", (), {"weight": 0.5, "side": "for"})(), type("E", (), {"weight": 0.5, "side": "for"})()], "for") == (1, 0)

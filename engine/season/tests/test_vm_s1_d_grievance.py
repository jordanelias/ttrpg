"""B28.05 (S1-D §2) -- FORGIVENESS IS A DRAWN MARK THE GRIEVANCE READER HONOURS. B28.04 (S1-D §1) -- A PETITION IS CARRIED TO A NAMED ROOM BY A DRAW (the last three
tests: `test_in45_carry._filed`'s world, the petitioner `p_low` carrying his petition up to the Duke's bench at `D`; the band is pinned where the test is about what a band
writes, drawn where it is about what any draw does).

Every test drives a hand-built world (`test_in12_covenant._world`: the Duke and the King stand together at `S`) in which the Duke
holds ONE firsthand deed of the King's that his own pursuits condemn (`record.forged`, judged by a man of `doctrine`), so he holds a
dispute with the King (`person_q.holds_dispute`) and no stance row against him. `forgive` goes through the real formation
(`opening_set`, `rosters.yaml: own_stance_declines`), the real fold (`SeasonDriver.resolve`, the task draw where it is not pinned)
and the real effect (`loop/effects_combat.py::_eff_forgive`).

  1. THE DRAW: over 20 seeds the forgiveness resolves at three or more bands; after an ending band (Overwhelming, Success) the
     dispute is gone and no `forgive` forms, after Partial the judged sum is exactly halved, after Failure nothing moved; a deed
     done AFTER the mark is judged in full, so the dispute comes back (S1-D "Gate" bullet 1; its falsifier: an ending band after
     which `holds_dispute` still reads True).
  2. THE MARK IS NO STANCE: the row it leaves contributes nothing to `stance_toward` or `held_against` (rows of length >= 3).

B28.06 (S1-D §3) -- A CHALLENGE IS DRAWN, NAMES ITS STAKES, AND IS ANSWERED OR READS AS DECLINED. The same world: the Duke's dispute with the
King is the `challenge` row's `dispute` conjunct.

  3. THE DRAW AND THE STAKES: the Duke forms one `challenge` per `challenge_terms` member and none without stakes; over 20 seeds the drawn
     issue mints a Record carrying the act's stakes and the band as its `force` (two or more bands), and a Failure (laughed off) mints it too, its `force` Failure.
  4. THE DECLINE: a challenge served on the King (a `give` at its drawn band; a refused tender is service) and not accepted reads as declined
     at the first ripening of its Record at or after the due tick: every holder of a claim of it takes `(King, challenge.declined)` at the
     force's share of full confidence, MATTER writes no stage, a later ripening deposits no second one, and the Duke -- whose planted wrong
     is gone -- now holds a dispute and forms `forgive` on the King. CONTROL: where the King's own ledger holds his `accept` of it, nothing
     is deposited and no dispute comes back (S1-D's falsifier: a challenge that is served and never declines). Whoever holds the served paper
     holds it LIVE (`options.holds_own_document`, step 4) until his own ledger holds its decline or his `accept` of it.
  4a. A challenge served only after every stage its mint wound has ripened still reads declined: the serving `give` winds its answer stage
     (`world_q.ANSWER_STAGE`, step 3), which ripens at the due tick. CONTROL: the King's own `accept` of it in his ledger, nothing deposited.

B28.37 (v14 D-23, D-37; ED-IN-0336) -- A DECIDED DUEL SETTLES THE DISPUTE IT ANSWERED. The same world, the King holding a wrong of the Duke's too.

  5. The Duke challenges the King (the issue pinned at Success, under `death` so every ending is reachable) and the King accepts through the real
     fold and ENCOUNTER. Where the scene's `ending` is decided (any party not `undecided`) each party left standing holds B28.05's forgiveness mark
     toward the other at factor 0 and no dispute with him, and nobody else holds a mark; a deed done after the duel is a wrong again. CONTROL, in
     the same sweep: an undecided duel leaves both disputes and writes no mark (D-37).

B28.07 (S1-D edit 6a) -- AN ACCEPTED CHALLENGE IS SPENT BY THE FIGHT IT LICENSED.

  6. The duel writes the Record's `spent` stage (the accept's id and band); the King no longer hears the challenge and forms no second `accept`
     over every question he is asked -- also where a real `give` put the paper in his hand first (`writs_addressed`' paper clause nets the spent
     one too), and the challenge he holds declines no `challenge` of his. CONTROL: the same world with the stage struck hears it and forms one.

B28.38 (v14 D-23; c_feud BS-8) -- THE CHALLENGE RECORD NAMES ITS GROUNDS.

  7. The Duke's challenge names under `grounds` the deed claim his dispute with the King rests on, once however often the deed was told him, and
     not a deed of another man's. CONTROL: a challenge whose dispute conjunct is answered by hand, no wrong behind it, names none.
"""

from __future__ import annotations

import dataclasses

import pytest

from engine.dice_engine.dice_engine import DEGREE_LABEL, Degree

from ._every_reason import every_reason
from ..boot.realm import build_realm
from ..data.matrix import Step, WriteClass
from ..data.rosters import CHALLENGE_KIND, CHALLENGE_TERMS, ENDING_UNDECIDED
from ..data.verbs import VERB_TABLE
from ..decision import assemble
from ..decision import choose as CH
from ..decision.options import holds_own_document, opening_set
from ..loop.driver import SeasonDriver, mint_token
from ..queries import person_q, world_q
from ..loop import effects_information
from ..seam import Resolution
from ..state.carriers import Act, Candidate, Claim, Question, is_clock_stage
from ._gov_fixtures import see
from .test_in10_record_operands import _resolve
from .test_in12_covenant import DUKE, OTHER, _world
from ..state.carriers import Proposition, Tenure

WRONG = "record.forged"                       # a deed a man of `doctrine` condemns (`test_cr88_duty_of_office._WRONGS`)
BANDS = {d: DEGREE_LABEL[d] for d in (Degree.OVERWHELMING, Degree.SUCCESS, Degree.PARTIAL, Degree.FAILURE)}


def _deed(p, n: int, when: int, wrong: str = WRONG) -> None:
    p.ledger.append(Claim(f"c_b28_at_{n}", p.id, p.id, wrong, True, when, "firsthand", 100, "own"))     # it was done to him (part 11 §2 step 6: a challenge needs a wrong done to him or his)
    p.ledger.append(Claim(f"c_b28_{n}", p.id, OTHER, wrong, True, when, "firsthand", 100, "own"))


def _scene(seed: int = 1):
    """The Duke, a man of doctrine, who knows the King, saw him forge a record; the two stand together."""
    w, d = _world()
    w.world_seed = seed
    p = w.persons[DUKE]
    p.pursuits = {"doctrine": 5}
    p.ledger.append(Claim("c_knows_b28", DUKE, OTHER, person_q.KNOWN_PERSON_CLAIM["predicate"], True, 0, "firsthand", 80, "own"))   # he knows the King (`known_persons`)
    _deed(p, 0, w.tick)
    return w, d


def _forms(w) -> bool:
    p = w.persons[DUKE]
    q = Question("q:b28.05", "claim_landed", (OTHER,), None)
    return any(c.verb == "forgive" and c.subject == OTHER for c in opening_set(p, assemble(p, q, 12), q, w.fixtures))


def _forgive(w, d, key="b28_f"):
    out = _resolve(w, d, Act(id=key, actor=DUKE, verb="forgive", payload={"subject": OTHER}))
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    return out


def test_a_chosen_forgiveness_is_done_and_clears_the_dispute():
    """v19 ROLLS (ED-IN-0615): no die. The mark is left, no `forgive` forms again, and a later deed is a wrong again."""
    w, d = _scene()
    p = w.persons[DUKE]
    assert person_q.holds_dispute(p, OTHER) and not person_q.held_against(p, OTHER), "fixture: a dispute and no stance row"
    assert _forms(w), "no `forgive` formed on a dispute held"
    out = _forgive(w, d)
    assert [(e.kind, e.degree) for e in out] == [("stance.moved", None)]
    assert not person_q.holds_dispute(p, OTHER), "the mark is not read"
    assert not _forms(w), "a forgiven wrong still forms a forgiveness"
    assert person_q.forgiven_since(p, OTHER) == (((w.tick, 0), 0.0),)
    # A LATER DEED is no deed forgiven: done after the mark, it is judged in full -- in a later lap of the SAME season too (the mark's reach is the landing
    # order `(when, lap)` of what he held, not the season tick alone).
    _deed(p, 2, w.tick)
    p.ledger[-1] = dataclasses.replace(p.ledger[-1], lap=1)
    assert person_q.holds_dispute(p, OTHER), "a wrong done later in the same season was forgiven"
    p.ledger.pop()
    _deed(p, 1, w.tick + 1)
    assert person_q.holds_dispute(p, OTHER), "a deed after the mark was forgiven too"
    # NEVER HIMSELF: a wrong of his own in his own ledger is no grudge to let go (`opening_set` offers every person as a referent, himself too).
    w, d = _scene()
    p = w.persons[DUKE]
    p.ledger.append(Claim("c_self", DUKE, DUKE, WRONG, True, w.tick, "firsthand", 100, "own"))
    assert person_q.holds_dispute(p, DUKE), "fixture: a dispute held against himself"
    q = Question("q:b28.self", "claim_landed", (DUKE,), None)
    assert not [c for c in opening_set(p, assemble(p, q, 12), q, w.fixtures) if c.verb == "forgive" and c.subject == DUKE]


def test_the_mark_leaves_stance_toward_unchanged(monkeypatch):
    # The band is pinned (the fold's question, not the draw's): every `forgive` is folded at Success through the real `_fold`.
    monkeypatch.setattr(SeasonDriver, "_grade", lambda self, w, token, a, route: self._fold(w, token, a, Resolution(BANDS[Degree.SUCCESS], {})))
    w, d = _scene()
    p, other = w.persons[DUKE], w.persons[OTHER]
    p.stance = [(OTHER, 1.0, 2.0), ("p_low", -1.0, 1.0)]
    other.stance = [(DUKE, -1.0, 1.0)]
    rows_before = list(p.stance)
    toward, against, low = person_q.stance_toward(p, OTHER), person_q.held_against(p, OTHER), person_q.held_against(p, "p_low")
    # CONTROL: a person who forgave nothing has no mark and reads alike (rows of length >= 3, unchanged).
    other_before = (person_q.stance_toward(other, DUKE), person_q.held_against(other, DUKE))
    out = _forgive(w, d, "b28_m")
    assert [e.kind for e in out] == ["stance.moved"], [e.kind for e in out]
    marks = [row for row in p.stance if person_q._is_mark(row)]
    assert marks == [(OTHER, 0.0, 0.0, w.tick, 0.0, 0)], p.stance      # (when, lap) of the newest deed he held: the planted one
    assert [row for row in p.stance if not person_q._is_mark(row)] == rows_before, "the mark moved a row it does not own"
    assert person_q.stance_toward(p, OTHER) == toward and person_q.held_against(p, OTHER) == against == ()
    assert person_q.held_against(p, "p_low") == low, "a row against another referent moved"
    assert (person_q.stance_toward(other, DUKE), person_q.held_against(other, DUKE)) == other_before
    assert person_q.forgiven_since(other, DUKE) == ()


def test_a_small_wrong_is_forgiven_and_a_grave_one_is_not_through_the_packer():
    """ED-SC-0097 under ED-IN-0615: the size of the wrong weighs in the CHOICE. The packer takes, past the first thing he does, only what scores above 0, so here the
    Duke's `forgive` (packed behind the word he would rather say) is done for a grudge of 0.5 and left undone for one of 4.0; at `wrong_cost_step` 0 both are done."""
    def done(size, step=None):
        w, d = _scene()
        w.fixtures = w.fixtures.sweep("choice_temperature", 0)
        if step is not None:
            w.fixtures = w.fixtures.sweep("wrong_cost_step", step)
        p = w.persons[DUKE]
        p.pursuits = {"doctrine": 3}
        p.stance = [(OTHER, -1.0, size)]
        p.ledger[:] = [c for c in p.ledger if c.predicate != WRONG]
        q = Question("q:b28.05", "claim_landed", (OTHER,), None)
        ranked = CH.make_ranker(w.fixtures)(p, assemble(p, q, 12))
        assert ranked[0].verb != "forgive", "fixture: something else is what he would do first"
        scenes = CH.pack_scenes(p, ranked, 5, w.fixtures, lambda *a: ":".join(a), occasion=q)
        return any(a.verb == "forgive" for sc in scenes for a in sc.acts)
    assert done(0.5) and not done(4.0)
    assert done(0.5, 0.0) and done(4.0, 0.0), "the control: the size moves no choice"


def test_a_word_against_his_own_lean_is_chosen_the_less():
    """v19 ROLLS: `commit`'s row `weighs_lean`. The question the world puts carries what each Proposition says (`Question.sworn`), and a word to one he leans against
    scores lower than a word to one that is no deed; at `lean_cost_step` 0 the two score the same."""
    def stance(predicate, step=None):
        w, d = _world()
        if step is not None:
            w.fixtures = w.fixtures.sweep("lean_cost_step", step)
        p = w.persons[DUKE]
        p.pursuits = {"doctrine": 5}
        w.propositions["prop:b28"] = Proposition("prop:b28", "OUGHT", OTHER, predicate, None, w.tick)
        p.ledger.append(Claim("c_heard", DUKE, "prop:b28", "seen", True, w.tick, "firsthand", 100, "own"))
        (c, q), *_ = [(c, q) for q in world_q.questions_for(w, p) for c in opening_set(p, assemble(p, q, 12), q, w.fixtures)
                      if c.verb == "commit" and c.subject == "prop:b28"]
        return CH.score_terms(p, c, w.fixtures, CH.deliberation_memo(p, w.fixtures), None, q)[1]
    assert stance("plot.laid") < stance("keeps the peace")
    assert stance("plot.laid", 0.0) == stance("keeps the peace", 0.0)


def test_nobody_signs_as_readily_for_the_other_side_s_cause(monkeypatch):
    """A pledge, an order and an offer are each weighed by what they are for, by one reading (`person_q.cause_against`): the Confessor's for the Restoration's revival score below the same for the Church's own aim. The order
    stays there to give. CONTROLS: with the causes weighing nothing, the other side's scores higher and their own the same; joining the other side's house is `leaving_term`'s, and is not weighed here too."""
    w = build_realm(0)
    confessor = w.persons["p_npc_021"]
    theirs, own = "goal_restoration_einhir_revival", "goal_church_suppress_restoration"
    against = person_q.cause_against
    assert against(confessor, theirs, w.fixtures) > against(confessor, "goal_restoration_caste_ended", w.fixtures) > against(confessor, own, w.fixtures) == 0.0
    assert against(w.persons["p_npc_003"], own, w.fixtures) > 1.0 and against(confessor, "set_s_001", w.fixtures) == 0.0
    king = w.persons["p_npc_020"]
    assert king.undecided == ("caste",) and against(king, "goal_restoration_caste_ended", w.fixtures) == 0.0 < against(king, theirs, w.fixtures), "he has never decided on the caste, and his house's side is not his"
    assert against(king, "goal_varfell_caste_overturned", w.fixtures) == 0.0, "nor does whose aim it is, a rival's for the throne, bring his house's side back"
    king.undecided = ()
    assert against(king, "goal_restoration_caste_ended", w.fixtures) > 0.0 and against(king, "goal_varfell_caste_overturned", w.fixtures) > 0.0
    q = Question("q:x", "need", (theirs, own), theirs)

    def stances(verb):
        return [CH.score_terms(confessor, Candidate(verb, x, {"subject": x}), w.fixtures, CH.deliberation_memo(confessor, w.fixtures), None, q)[1] for x in (theirs, own)]
    weighed = {verb: stances(verb) for verb in ("commit", "issue", "covenant")}
    monkeypatch.setattr(CH, "cause_against", lambda *_: 0.0)
    for verb, (other, mine) in weighed.items():
        plain = stances(verb)
        assert other < plain[0] and mine == plain[1], verb
    joining = lambda: CH.score_terms(confessor, Candidate("commit", "fac_restoration_movement", {"subject": "fac_restoration_movement"}), w.fixtures, CH.deliberation_memo(confessor, w.fixtures), None, q)[1]
    weightless = joining()
    monkeypatch.setattr(CH, "cause_against", against)
    assert joining() == weightless


def test_whoever_s_house_takes_no_side_is_held_by_their_own_word():
    """The Church has no side between Valoria and Altonia. Its Confessor puts their name to the King's stand against the Empire for nothing, and less readily to the Empire's conquest, though no more than mildly so. Once they
    have given their own word for one side, by a pledge or a remembered order, the other's goes against them as their house's would; a word let go is gone. CONTROLS: a duke's house has a side, and their word moves nothing; the Empire's own are not against it."""
    w = build_realm(0)
    confessor, duke, empress = w.persons["p_npc_021"], w.persons["p_npc_052"], w.persons["p_npc_089"]
    conquest, stand = "goal_altonia_conquer_valoria", "goal_crown_resist_altonia"

    def against(who):
        return tuple(round(person_q.cause_against(who, x, w.fixtures), 6) for x in (conquest, stand))
    conquered, stood = against(confessor)
    strong = against(duke)
    assert conquered > stood == 0.0 and strong[0] > conquered and against(empress)[0] == 0.0

    def word(who, terms, until=None):
        who.tenures.append(Tenure(f"t_word_{terms}_{who.id}", who.id, terms, "commit", 0, until))
    word(confessor, conquest)
    pledged = against(confessor)
    assert pledged[1] > conquered and pledged[0] == 0.0, "sworn to the conquest, they are against the stand"
    word(duke, conquest)
    assert against(duke) == strong
    confessor.tenures[-1] = dataclasses.replace(confessor.tenures[-1], until=1)
    assert against(confessor) == (conquered, stood), "let go, it holds them to nothing"

    def paper(rid, terms, when, kind):
        for predicate, value in (("content:dispensation", (("terms", terms),)), (kind, True)):
            confessor.ledger.append(Claim(f"c_{predicate}_{rid}", confessor.id, rid, predicate, value, when, "firsthand", 100, "own", doer=confessor.id))
    paper("rec:seized", conquest, 2, "record.seized")
    assert against(confessor) == (conquered, stood), "a paper they seized is not their word"
    paper("rec:order", conquest, 2, "dispensation.issued")
    assert against(confessor) == pledged, "an order they remember giving since is"
    paper("rec:later", stand, 3, "dispensation.issued")
    assert against(confessor)[0] == pledged[1] and against(confessor)[1] == 0.0, "and the newest says where they stand now"
    word(confessor, conquest)
    assert against(confessor) == (pledged[1], pledged[1]), "pledged to one and since ordering for the other, each goes against them until one is let go"


def test_a_call_out_laughed_off_is_no_news_of_his_own():
    """v19 ROLLS: `challenge`'s row `emits_failed`. The man laughed at never tells it; another who saw it may."""
    def claim(holder, doer):
        return Claim("c_lf", holder, OTHER, "challenge.failed", True, 0, "firsthand", 100, "own", doer=doer)
    assert not person_q.is_news(claim(DUKE, DUKE)) and person_q.is_news(claim("p_low", None))


# ======================================================================================
# B28.04 (S1-D §1) -- `carry` is a draw: the room is named, the band writes the docket or the paper
# ======================================================================================
from ..data.arrangements import ARRANGEMENTS                      # noqa: E402
from ..queries import world_q                                       # noqa: E402
from .test_in45_carry import PETITION, PETITIONER, _carry, _filed   # noqa: E402


def test_liking_counts_only_where_it_is_a_reason():
    """Change 10. A man who thinks well of himself: it is no reason to train, speak out or hide; it is one to tend his own wound and to plead
    his own case (`rosters.yaml: self_regard_classes`). Liking a friend is no reason to hide "about" them or to survey them. CONTROL: the
    same regard toward another still pulls him to train them, so the term is read at all."""
    w, _ = _scene()
    p = w.persons[DUKE]
    p.stance += [(DUKE, 5, 5), (OTHER, 5, 5)]
    def term(verb, subject):
        return CH.stance_term(p, Candidate(verb, subject), w.fixtures)
    assert term("train", OTHER) > 0, "control: regard toward another is scored"
    for verb in ("train", "utter", "move"):
        assert term(verb, DUKE) == 0, (verb, "regard for oneself added to an act")
    for verb in ("tend", "speak"):
        assert term(verb, DUKE) != 0, (verb, "the wounded and the accused lost their reason")
    for verb in ("conceal", "survey"):
        assert term(verb, OTHER) == 0, (verb, "liking scored where it is no reason")


def _carried_at(monkeypatch, band, key="b28_c"):
    """The petition is carried with the draw pinned at `band` (the fold's question, not the draw's): the world, its driver and what the act did."""
    monkeypatch.setattr(SeasonDriver, "_grade", lambda self, w, token, a, route: self._fold(w, token, a, Resolution(BANDS[band], {})))
    w, d = _filed()
    return w, d, _resolve(w, d, _carry(key))


def _slot(w, did: str, venue: str = "D") -> None:
    """A sitting CALENDAR formed at `venue` and nobody filled: a Date and its empty docket slot (`world_q.open_slots`)."""
    w.dates[did] = {"id": did, "venue": venue, "holder": "off_duke"}
    w.docket.append({"date": did, "matter": None})


def test_every_carried_petition_names_an_arrangement(monkeypatch):
    """S1-D's falsifier: a docket item with `None` arrangement. At each winning band the item names the row `petition_venue` returned, that row admits
    petitions, and the petition is held on its docket; the winning bands take the next sitting's slot and a Partial the one after; over 20 drawn seeds every
    `petition.carried` item the world holds names a row."""
    bands, checked = set(), 0
    for band in (Degree.OVERWHELMING, Degree.SUCCESS, Degree.PARTIAL):
        monkeypatch.setattr(SeasonDriver, "_grade", lambda self, w, token, a, route, band=band: self._fold(w, token, a, Resolution(BANDS[band], {})))
        w, d = _filed()
        _slot(w, "d_one"), _slot(w, "d_two")
        venue, row = world_q.petition_venue(w, PETITIONER, PETITION)
        out = _resolve(w, d, _carry("b28_c"))
        assert [e.kind for e in out] == ["petition.carried"], (band, [e.kind for e in out])
        item, = [i for i in w.docket if i.get("petition") == PETITION]
        assert item["arrangement"] == row and ARRANGEMENTS[row]["admits_petition"], (band, item)
        assert item["date"] == ("d_two" if band == Degree.PARTIAL else "d_one") and world_q.slot_venue(w, item) == venue, (band, item)
        bands.add(band)
        checked += 1
    assert checked == 3 and len(bands) == 3
    monkeypatch.undo()
    carried = 0
    for seed in range(20):
        w, d = _filed()
        w.world_seed = seed
        out = _resolve(w, d, _carry("b28_c"))
        for e in out:
            if e.kind == "petition.carried":
                carried += 1
                item, = [i for i in w.docket if i.get("petition") == PETITION]
                assert item["arrangement"] in ARRANGEMENTS, (seed, item)
    assert carried >= 3, carried


def test_a_declined_carry_appends_a_stage_and_keeps_the_petition_held(monkeypatch):
    """A-81: the Failure band writes the paper's own history. The room did not take the petition: `carry.failed` (the lost draw's kind), no docket item, a
    `declined` stage naming the act and the room on the petition, the petition still the petitioner's -- who carries it again, and the stage is kept."""
    w, d, out = _carried_at(monkeypatch, Degree.FAILURE)
    assert [e.kind for e in out] == ["carry.failed"], [e.kind for e in out]
    assert not w.docket, w.docket
    rec = w.records[PETITION]
    declined = [st for st in rec.stages if len(st) == 4 and st[1] == "declined"]
    assert len(declined) == 1 and declined[0][2] == "b28_c" and declined[0][3] == world_q.petition_venue(w, PETITIONER, PETITION)[0], rec.stages
    assert world_q.hold_force(w, PETITION).subject == PETITIONER, "a declined petition left its holder"
    monkeypatch.setattr(SeasonDriver, "_grade", lambda self, w, token, a, route: self._fold(w, token, a, Resolution(BANDS[Degree.SUCCESS], {})))
    assert [e.kind for e in _resolve(w, d, _carry("b28_again"))] == ["petition.carried"]
    assert declined[0] in w.records[PETITION].stages and len(w.docket) == 1, "the history did not survive the second carriage"


def test_no_room_declines_with_carry_refused(monkeypatch):
    """No venue up the addressee's chain whose row admits petitions: the effect declines, `carry.refused`, and nothing is written (no item, no stage) --
    at a winning band and at a lost draw alike."""
    for band in (Degree.SUCCESS, Degree.FAILURE):
        monkeypatch.setitem(ARRANGEMENTS[world_q.FALLBACK_ROW], "admits_petition", False)
        w, d, out = _carried_at(monkeypatch, band)
        assert world_q.petition_venue(w, PETITIONER, PETITION) is None
        assert [e.kind for e in out] == ["carry.refused"], (band, [e.kind for e in out])
        assert not w.docket and not [st for st in w.records[PETITION].stages if st[1] == "declined"], (band, w.docket, w.records[PETITION].stages)
        monkeypatch.undo()


# ======================================================================================
# B28.06 -- THE CHALLENGE
# ======================================================================================

DISPUTANT = VERB_TABLE["challenge"].referent_class


def _challenges(w):
    """The Duke's `challenge` Candidates on a question carrying the King as a `Disputant` (the stamp `world_q.disputes_held` gives)."""
    p = w.persons[DUKE]
    q = Question("q:b28.06", "claim_landed", (OTHER,), None, ((OTHER, DISPUTANT),))
    return [c for c in opening_set(p, assemble(p, q, 12), q, w.fixtures) if c.verb == "challenge"]


def _act(w, d, verb, payload, key):
    out = _resolve(w, d, Act(id=key, actor=DUKE, verb=verb, payload=payload))
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    return out


def _ripen(w, d):
    """The next season's MATTER barrier and its WITNESS: a stage of the challenge's Record ripens (`term.matured`)."""
    w.tick += 1
    out = d.matter(mint_token(w, WriteClass.MATTER), [])
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    return out


def test_a_call_out_lands_unless_it_is_laughed_off_and_carries_its_stakes(monkeypatch):
    every_reason(monkeypatch)          # v19 FORMS: every term has its reason here; which a challenger would name is `test_accord.py`'s
    w = _scene()[0]
    see(w, DUKE, OTHER, w.tick)      # `challenge`'s `with` cell: the King, whom the Duke knows, is offered only once the Duke has seen him
    stakes = sorted(c.operands.get("stakes") for c in _challenges(w))
    assert stakes == sorted(CHALLENGE_TERMS), stakes          # one Candidate per term, none with `stakes: None`
    # v19 ROLLS: no die; WAR/1: a call-out made face to face stands whether or not the room laughs, only the kind it hears differs
    checked = 0
    for why, kind, force in (("room", "challenge.failed", BANDS[Degree.FAILURE]), (None, "challenge.issued", None)):
        monkeypatch.setattr(effects_information, "_laughed_off", lambda *a: why)     # v19 DUELS: when the room has a reason is `test_v19_duels.py`'s
        for term in CHALLENGE_TERMS:
            w, d = _scene()
            out = _act(w, d, "challenge", {"subject": OTHER, "stakes": term}, "b28_c")
            rec = w.records["rec:b28_c"]
            assert [e.kind for e in out] == [kind], (why, [e.kind for e in out])
            assert rec.subject_matter["stakes"] == term and rec.subject_matter["force"] == force, rec.subject_matter
            checked += 1
    assert checked == 2 * len(CHALLENGE_TERMS)


@pytest.fixture
def challenge_at(monkeypatch):
    """Pins the band of a contested verb the test keys by name (`pinned["give"]`: a hand-over that takes); every other contest is drawn as shipped."""
    drawn, pinned = SeasonDriver._contest, {}

    def at_band(self, w, token, a, contests, contest_max_depth, host=None):
        band = pinned.get(a.verb)
        if band is not None:
            return self._fold(w, token, a, Resolution(band, {}))
        return drawn(self, w, token, a, contests, contest_max_depth, host)

    monkeypatch.setattr(SeasonDriver, "_contest", at_band)
    return pinned


def test_an_unaccepted_served_challenge_reads_declined_after_its_due_tick_with_no_matter_write(challenge_at):
    full = _scene()[0].fixtures.get("confidence_default")
    declined_seeds = accepted_seeds = checked = 0
    for seed in range(20):
        w, d = _scene(seed)
        rid = "rec:b28_c"
        _act(w, d, "challenge", {"subject": OTHER, "stakes": "blood"}, "b28_c")
        _act(w, d, "give", {"subject": rid, "to": OTHER}, "b28_g")            # drawn: a refused tender is service all the same
        assert world_q.served(w, rid, OTHER), seed
        duke, king = w.persons[DUKE], w.persons[OTHER]
        duke.ledger[:] = [c for c in duke.ledger if c.id != "c_b28_0"]       # the planted wrong is gone: only the decline can leave one
        assert not person_q.holds_dispute(duke, OTHER) and not _forms(w), seed
        accepted = seed % 2 == 1
        # B28.06 step 4: whoever holds the served challenge (the King where the hand-over took, the Duke where it was refused) holds it LIVE, and forms no
        # second `challenge`, until his own ledger says it was answered (`options.holds_own_document`).
        (holder,) = [p for p in (duke, king) if rid in {t.object for t in p.tenures if t.kind == "hold" and t.live}]
        assert holds_own_document(holder, CHALLENGE_KIND), (seed, holder.id)
        if accepted:                                                          # CONTROL: his own answer of it is in his ledger
            king.ledger.append(Claim("c_b28_acc", OTHER, rid, "accept.declared", True, w.tick, "firsthand", full, "own", doer=OTHER))
            assert holds_own_document(holder, CHALLENGE_KIND) == (holder is duke), (seed, holder.id, "an accepted challenge he holds is still live")
        stages = list(w.records[rid].stages)
        out = _ripen(w, d)
        assert any(e.kind == "term.matured" and any(c.subject == rid for c in e.changes) for e in out), seed
        assert w.records[rid].stages == stages, (seed, "MATTER wrote a stage")
        held = {pid: [c for c in w.persons[pid].ledger if c.predicate == "challenge.declined"] for pid in (DUKE, OTHER)}
        if accepted:
            assert held == {DUKE: [], OTHER: []}, (seed, held)
            assert not person_q.holds_dispute(duke, OTHER), seed
            accepted_seeds += 1
        else:
            assert [(c.subject, c.confidence) for c in held[DUKE]] == [(OTHER, full)], (seed, held)
            assert [(c.subject, c.confidence, c.doer) for c in held[OTHER]] == [(OTHER, full, OTHER)], (seed, held)
            assert person_q.holds_dispute(duke, OTHER) and _forms(w), (seed, "the decline left the challenger no grievance")
            assert not holds_own_document(holder, CHALLENGE_KIND), (seed, holder.id, "a declined challenge he holds is still live")
            later = _ripen(w, d)                                              # the second stage ripens: one decline per challenge
            assert any(e.kind == "term.matured" and any(c.subject == rid for c in e.changes) for e in later), (seed, "no second ripening was read")
            assert len([c for c in duke.ledger if c.predicate == "challenge.declined"]) == 1, seed
            declined_seeds += 1
        checked += 1
    assert checked >= 20 and declined_seeds >= 10 and accepted_seeds >= 10, (checked, declined_seeds, accepted_seeds)


def test_a_challenge_served_after_its_mint_stages_ripened_still_reads_declined_at_its_answer_stage(challenge_at):
    # B28.06 step 3: the hand-over that serves a challenge winds its answer stage, `(served tick + challenge_answer_ticks, answer, the give)`, so a
    # challenge served after every stage its mint wound has ripened is still read at its due tick. CONTROL: the same late service with the King's own
    # `accept` of it in his ledger deposits nothing.
    challenge_at["give"] = BANDS[Degree.SUCCESS]
    full = _scene()[0].fixtures.get("confidence_default")
    checked = 0
    for accepted in (False, True):
        w, d = _scene()
        rid = "rec:b28_late"
        _act(w, d, "challenge", {"subject": OTHER, "stakes": "blood"}, "b28_late")
        # WAR/1: a challenge spoken to him is served by the hearing; this test is of one he did NOT hear, served later by the paper
        w.persons[OTHER].ledger[:] = [c for c in w.persons[OTHER].ledger if c.subject != rid]
        minted = [st for st in w.records[rid].stages if is_clock_stage(st)]
        while w.tick < max(st[0] for st in minted):                          # every stage the mint wound ripens, unserved: no decline
            _ripen(w, d)
        assert not any(c.predicate == "challenge.declined" for p in w.persons.values() for c in p.ledger), accepted
        _act(w, d, "give", {"subject": rid, "to": OTHER}, "b28_late_g")
        assert world_q.served_at(w, rid, OTHER) == w.tick
        due = w.tick + w.fixtures.get("challenge_answer_ticks")
        assert [st for st in w.records[rid].stages if is_clock_stage(st) and st[1] == world_q.ANSWER_STAGE] == [(due, world_q.ANSWER_STAGE, "b28_late_g")]
        if accepted:
            w.persons[OTHER].ledger.append(Claim("c_b28_late_acc", OTHER, rid, "accept.declared", True, w.tick, "firsthand", full, "own", doer=OTHER))
        while w.tick < due:
            out = _ripen(w, d)
        assert any(e.kind == "term.matured" and any(c.subject == rid for c in e.changes) for e in out), (accepted, "the answer stage never ripened")
        declined = {pid: [c.subject for c in w.persons[pid].ledger if c.predicate == "challenge.declined"] for pid in (DUKE, OTHER)}
        assert declined == ({DUKE: [], OTHER: []} if accepted else {DUKE: [OTHER], OTHER: [OTHER]}), (accepted, declined)
        checked += 1
    assert checked == 2


# ======================================================================================
# B28.37 -- A DECIDED DUEL SETTLES THE DISPUTE
# ======================================================================================

DUELS = 30          # seeds 0-29 under `death`: scanned at the item's open, 24 decided endings (felled, yielded, left_for_dead, spared) and 6 undecided


def _feud(seed: int):
    """`_scene`, and the King holds a wrong of the Duke's (the same deed, judged by the same creed), so a dispute stands both ways."""
    w, d = _scene(seed)
    king = w.persons[OTHER]
    king.pursuits = {"doctrine": 5}
    king.ledger.append(Claim("c_b28_k", OTHER, DUKE, WRONG, True, w.tick, "firsthand", 100, "own"))
    return w, d


def _duel(w, d, stakes="death", key="b28_d", serve=False):
    """The Duke challenges the King, and the King accepts: RESOLVE then ENCOUNTER (`the body` is fought there), witnessed. `serve`: the Duke first hands
    the King the paper by a real `give` (its band the caller's pin), so the King accepts a challenge he HOLDS."""
    _act(w, d, "challenge", {"subject": OTHER, "stakes": stakes}, f"{key}_ch")
    if serve:
        _act(w, d, "give", {"subject": f"rec:{key}_ch", "to": OTHER}, f"{key}_g")
    depth = w.fixtures.get("contest_max_depth")
    w.step, w.frozen = Step.RESOLVE, False
    out = d.resolve(mint_token(w, WriteClass.ACTS),
                    [Act(id=f"{key}_acc", actor=OTHER, verb="accept", payload={"subject": f"rec:{key}_ch", "to": DUKE})], depth)
    out = out + d.encounter(mint_token(w, WriteClass.ACTS), out, depth)
    w.log.extend(out)
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    return out


def _marks(w) -> dict:
    """Every forgiveness mark in the world, `{holder: [row, ...]}` (`person_q._is_mark`'s rows, `person_q.forgiven_since`'s)."""
    return {pid: [row for row in p.stance if person_q._is_mark(row)] for pid, p in w.persons.items() if any(person_q._is_mark(row) for row in p.stance)}


def test_a_decided_duel_closes_the_dispute_both_ways():
    decided = undecided = checked = 0
    for seed in range(DUELS):
        w, d = _feud(seed)
        pair = {DUKE: OTHER, OTHER: DUKE}
        assert all(person_q.holds_dispute(w.persons[p], q) for p, q in pair.items()), seed
        out = _duel(w, d)
        ending = dict(next(e.ending for e in out if e.ending))
        standing = [p for p in pair if p in w.persons]
        if set(ending.values()) == {ENDING_UNDECIDED}:
            # CONTROL (v14 D-37): an undecided duel settles nothing.
            assert all(person_q.holds_dispute(w.persons[p], pair[p]) for p in standing), (seed, ending)
            assert _marks(w) == {}, (seed, _marks(w))
            undecided += 1
        else:
            for p in standing:
                assert not person_q.holds_dispute(w.persons[p], pair[p]), (seed, ending, p, "the mark is not read")
                assert person_q.forgiven_since(w.persons[p], pair[p]) == (((w.tick, 0), 0.0),), (seed, p)   # (when, lap) of the planted deed
            assert _marks(w) == {p: [(pair[p], 0.0, 0.0, w.tick, 0.0, 0)] for p in standing}, (seed, _marks(w))   # nobody else, nothing else
            # A LATER DEED is a wrong again.
            for p in standing:
                w.persons[p].ledger.append(Claim(f"c_b28_later_{p}", p, pair[p], WRONG, True, w.tick + 1, "firsthand", 100, "own"))
                assert person_q.holds_dispute(w.persons[p], pair[p]), (seed, p, "a deed after the duel was settled too")
            decided += 1
        checked += 1
    assert checked == DUELS and decided >= 1 and undecided >= 1, (checked, decided, undecided)
    # R04.c5 (`rosters.yaml: standing_occasion_opened_by`, `Record`): THE ACCEPT CITES THE CHALLENGE. The King's `accept`, formed on the question the world
    # puts to him (the real stamp), packed by the real packer and released as DELIBERATE releases it (the act stamped with its Scene, the Scene handed to
    # RESOLVE), folds an `accept.declared` whose `causes[]` is its own id and then the `challenge.issued` Event (`loop/resolve.py::_occasion_ids`).
    # `notice_arm` off for this world (the `notice_off` mark's reading, `conftest.py::_notice_off_arm`): the King sees the challenge made, and no notice
    # draw decides whether he heard it. FALSIFIER: `challenge.issued` off the `Record` list, and the accept cites its own id alone.
    w, d = _feud(0)
    w.fixtures = w.fixtures.sweep("notice_arm", "off")
    _act(w, d, "challenge", {"subject": OTHER, "stakes": "blood"}, "b28_cite")
    assert world_q.challenges_heard(w, w.persons[OTHER]) == ("rec:b28_cite",)
    (issued,) = [e for e in w.log if e.kind == "challenge.issued"]
    acc = _accept_released(w, d, "rec:b28_cite")
    assert [(e.kind, e.causes[1:]) for e in acc if e.kind == "accept.declared"] == [("accept.declared", [issued.id])], [(e.kind, e.causes) for e in acc]


# ======================================================================================
# B28.07 -- AN ACCEPTED CHALLENGE IS SPENT BY THE FIGHT IT LICENSED
# ======================================================================================

def _accepts(w) -> list:
    """The King's `accept` Candidates over every question he is asked (`world_q.questions_for`, the real stamp), each `(subject, to)`."""
    king = w.persons[OTHER]
    return [(c.subject, c.operands.get("to")) for q in world_q.questions_for(w, king)
            for c in opening_set(king, assemble(king, q, 12), q, w.fixtures) if c.verb == "accept"]


def _accept_released(w, d, rid):
    """The King's one `accept` of `rid`, formed on the question the world puts to him that carries the Record, packed by the real packer
    (`decision/choose.py::pack_scenes`), stamped with its Scene and resolved with that Scene as DELIBERATE releases it (`loop/deliberate.py`):
    the Events of its fold, logged."""
    from ..decision.choose import pack_scenes
    from ..state.ids import H
    king = w.persons[OTHER]
    (q,) = [q for q in world_q.questions_for(w, king) if any(r == rid for r, _ in q.classes)][:1]
    cands = [c for c in opening_set(king, assemble(king, q, w.fixtures.get("view_k")), q, w.fixtures) if c.verb == "accept" and c.subject == rid]
    (sc,) = pack_scenes(king, cands, 99, w.fixtures, lambda p, verb, subj: H(w.world_seed, w.tick, p, f"act:{verb}:{subj}"), occasion=q)
    for a in sc.acts:
        a.scene, a.after = sc.id, None
    w.step, w.frozen = Step.RESOLVE, False
    out = d.resolve(mint_token(w, WriteClass.ACTS), list(sc.acts), w.fixtures.get("contest_max_depth"), scenes={sc.id: sc})
    w.log.extend(out)
    return out


def test_an_accepted_challenge_fought_once_forms_no_second_accept(challenge_at):
    # Two arms: the King hears of a challenge the Duke still holds, and (`serve`) the Duke hands him the paper by a real `give` first, so the King
    # HOLDS what he fights -- `writs_addressed`' paper clause, the second route `accept` forms by, must not offer it again either.
    challenge_at["give"] = BANDS[Degree.SUCCESS]
    checked = 0
    for serve in (False, True):
        w, d = _feud(0)
        rid = "rec:b28_s_ch"
        out = _duel(w, d, stakes="blood", key="b28_s", serve=serve)
        king = w.persons[OTHER]
        held = {t.object for t in king.tenures if t.kind == "hold" and t.live}
        assert (rid in held) == serve, (serve, held)
        band = next(e.degree for e in out if e.kind != "accept.declared")
        assert band in ("Wounded", "Felled"), (serve, [(e.kind, e.degree) for e in out])
        assert [st for st in w.records[rid].stages if st[1] == world_q.SPENT_STAGE] == [(w.tick, world_q.SPENT_STAGE, "b28_s_acc", band)]
        assert world_q.challenges_heard(w, king) == () and world_q.writs_addressed(w, king) == () and _accepts(w) == [], (serve, _accepts(w))
        # B28.06 step 4: the challenge he fought is answered, so the one he holds declines no `challenge` of his.
        assert not holds_own_document(king, CHALLENGE_KIND), serve
        # CONTROL (the edit reverted): the same world with the stage struck offers the challenge again by both routes and forms the second `accept`.
        w.records[rid].stages = [st for st in w.records[rid].stages if st[1] != world_q.SPENT_STAGE]
        assert world_q.challenges_heard(w, king) == (rid,) and (rid in world_q.writs_addressed(w, king)) == serve, serve
        assert (rid, DUKE) in _accepts(w), (serve, _accepts(w))
        checked += 1
    assert checked == 2


# ======================================================================================
# B28.38 -- THE CHALLENGE RECORD NAMES ITS GROUNDS
# ======================================================================================

def test_a_challenge_record_names_the_deeds_it_answers_as_its_grounds(monkeypatch):
    w, d = _scene()
    duke = w.persons[DUKE]
    # the same deed told to him again (one triple, one ground), and a deed of another man's (no ground against the King)
    duke.ledger.append(Claim("c_b28_told", DUKE, OTHER, WRONG, True, w.tick, "told", 60, "p_low"))
    duke.ledger.append(Claim("c_b28_else", DUKE, "p_low", WRONG, True, w.tick, "firsthand", 100, "own"))
    _act(w, d, "challenge", {"subject": OTHER, "stakes": "blood"}, "b28_g")
    grounds = w.records["rec:b28_g"].subject_matter["grounds"]
    assert grounds == ["c_b28_0"], grounds
    held = {c.id: c for c in duke.ledger}
    assert all(g in held and held[g].subject == OTHER and held[g].predicate == WRONG for g in grounds), grounds   # each a deed claim he holds against the King
    # CONTROL: a challenge with no wrong behind it (the dispute conjunct answered by hand, `test_pc10b_challenge_record`'s shape) names none.
    w, d = _scene()
    w.persons[DUKE].ledger[:] = [c for c in w.persons[DUKE].ledger if c.id != "c_b28_0"]
    monkeypatch.setattr(world_q, "holds_dispute", lambda p, referent, *read, **kw: True)
    _act(w, d, "challenge", {"subject": OTHER, "stakes": "blood"}, "b28_g")
    assert w.records["rec:b28_g"].subject_matter["grounds"] == []

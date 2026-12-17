"""B28.05 (S1-D §2) -- FORGIVENESS IS A DRAWN MARK THE GRIEVANCE READER HONOURS.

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
     issue mints a Record carrying the act's stakes and the band as its `force` (two or more bands), and a Failure (laughed off) mints nothing.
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

from engine.dice_engine.dice_engine import DEGREE_LABEL, DEGREE_ORDINAL, Degree

from ..data.matrix import Step, WriteClass
from ..data.rosters import CHALLENGE_KIND, CHALLENGE_TERMS, ENDING_UNDECIDED
from ..data.verbs import VERB_TABLE
from ..decision import assemble
from ..decision.options import holds_own_document, opening_set
from ..loop.driver import SeasonDriver, mint_token
from ..queries import person_q, world_q
from ..seam import Resolution
from ..state.carriers import Act, Claim, Question, is_clock_stage
from ._gov_fixtures import see
from .test_in10_record_operands import _resolve
from .test_in12_covenant import DUKE, OTHER, _world

WRONG = "record.forged"                       # a deed a man of `doctrine` condemns (`test_cr88_duty_of_office._WRONGS`)
BANDS = {d: DEGREE_LABEL[d] for d in (Degree.OVERWHELMING, Degree.SUCCESS, Degree.PARTIAL, Degree.FAILURE)}
ENDING = {BANDS[Degree.OVERWHELMING], BANDS[Degree.SUCCESS]}


def _deed(p, n: int, when: int) -> None:
    p.ledger.append(Claim(f"c_b28_{n}", p.id, OTHER, WRONG, True, when, "firsthand", 100, "own"))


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


def test_forgive_resolves_at_three_bands_and_ending_bands_clear_the_dispute():
    bands, checked = set(), 0
    for seed in range(20):
        w, d = _scene(seed)
        p = w.persons[DUKE]
        assert person_q.holds_dispute(p, OTHER) and not person_q.held_against(p, OTHER), "fixture: a dispute and no stance row"
        assert _forms(w), "no `forgive` formed on a dispute held"
        judged = person_q.deeds_judged(p, OTHER)[0]
        out = _forgive(w, d)
        band = out[0].degree
        assert band in BANDS.values(), (seed, [(e.kind, e.degree) for e in out])
        bands.add(band)
        if band in ENDING:
            assert not person_q.holds_dispute(p, OTHER), (seed, band, "the mark is not read")
            assert not _forms(w), (seed, band, "a forgiven wrong still forms a forgiveness")
            assert person_q.forgiven_since(p, OTHER) == (((w.tick, 0), 0.0),), (seed, band)
        elif band == BANDS[Degree.PARTIAL]:
            assert person_q.deeds_judged(p, OTHER)[0] == judged * 0.5, (seed, judged, person_q.deeds_judged(p, OTHER))
        else:
            assert [e.kind for e in out] == ["forgive.failed"], (seed, [e.kind for e in out])
            assert person_q.deeds_judged(p, OTHER)[0] == judged and person_q.holds_dispute(p, OTHER), seed
            assert person_q.forgiven_since(p, OTHER) == (), seed
        # A LATER DEED is no deed forgiven: done after the mark, it is judged in full -- in a later lap of the SAME season too (the mark's reach is the landing
        # order `(when, lap)` of what he held, not the season tick alone).
        if band in ENDING:
            _deed(p, 2, w.tick)
            p.ledger[-1] = dataclasses.replace(p.ledger[-1], lap=1)
            assert person_q.holds_dispute(p, OTHER), (seed, band, "a wrong done later in the same season was forgiven")
            p.ledger.pop()
        _deed(p, 1, w.tick + 1)
        assert person_q.holds_dispute(p, OTHER), (seed, band, "a deed after the mark was forgiven too")
        checked += 1
    assert checked >= 20
    assert len(bands) >= 3, bands
    assert BANDS[Degree.PARTIAL] in bands, (bands, "the halving assertion above never ran")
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


def test_a_larger_grudge_is_harder_to_let_go_and_only_while_the_step_is_on():
    """S1-D's falsifier on the SHIPPED step: the Failure count over 60 seeds rises from one wrong held to four (a band distribution that does not move when
    `grievance` moves is the failure); the control, `grievance_step` 0, reads the same count at both sizes."""
    def failures(deeds, step=None):
        n = 0
        for seed in range(60):
            w, d = _scene(seed)
            if step is not None:
                w.fixtures = w.fixtures.sweep("grievance_step", step)
            for i in range(1, deeds):
                _deed(w.persons[DUKE], i, w.tick)
            n += _forgive(w, d)[0].degree == BANDS[Degree.FAILURE]
        return n
    assert failures(4) > failures(1), "the grudge's size moved nothing"
    assert failures(4, 0.0) == failures(1, 0.0), "the control must not move with the size"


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


def test_challenges_carry_two_or_more_force_values_and_a_stakes():
    w = _scene()[0]
    see(w, DUKE, OTHER, w.tick)      # `challenge`'s `with` cell: the King, whom the Duke knows, is offered only once the Duke has seen him
    stakes = sorted(c.operands.get("stakes") for c in _challenges(w))
    assert stakes == sorted(CHALLENGE_TERMS), stakes          # one Candidate per term, none with `stakes: None`
    forces, checked = set(), 0
    for seed in range(20):
        w, d = _scene(seed)
        term = CHALLENGE_TERMS[seed % len(CHALLENGE_TERMS)]
        out = _act(w, d, "challenge", {"subject": OTHER, "stakes": term}, "b28_c")
        band, rec = out[0].degree, w.records.get("rec:b28_c")
        if band == BANDS[Degree.FAILURE]:
            assert [e.kind for e in out] == ["challenge.failed"] and rec is None, (seed, [e.kind for e in out])
        else:
            assert [e.kind for e in out] == ["challenge.issued"], (seed, [e.kind for e in out])
            assert rec.subject_matter["stakes"] == term and rec.subject_matter["force"] == band, (seed, rec.subject_matter)
            forces.add(band)
        checked += 1
    assert checked >= 20
    assert len(forces) >= 2, forces


@pytest.fixture
def challenge_at(monkeypatch):
    """Pins the band of a `challenge` (`pinned["band"]`; the question here is what follows the issue, not its draw), and of any other verb the test
    keys by name (`pinned["give"]`: a hand-over that takes); every other contest is drawn as shipped."""
    drawn, pinned = SeasonDriver._contest, {}

    def at_band(self, w, token, a, contests, contest_max_depth, host=None):
        band = pinned["band"] if a.verb == "challenge" else pinned.get(a.verb)
        if band is not None:
            return self._fold(w, token, a, Resolution(band, {}))
        return drawn(self, w, token, a, contests, contest_max_depth, host)

    monkeypatch.setattr(SeasonDriver, "_contest", at_band)
    return pinned


def test_an_unaccepted_served_challenge_reads_declined_after_its_due_tick_with_no_matter_write(challenge_at):
    issued = [BANDS[Degree.OVERWHELMING], BANDS[Degree.SUCCESS], BANDS[Degree.PARTIAL]]
    full = _scene()[0].fixtures.get("confidence_default")
    declined_seeds = accepted_seeds = checked = 0
    for seed in range(20):
        w, d = _scene(seed)
        challenge_at["band"] = band = issued[seed % 3]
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
            share = round(full * DEGREE_ORDINAL[next(d for d in Degree if DEGREE_LABEL[d] == band)] / DEGREE_ORDINAL[Degree.OVERWHELMING])
            assert [(c.subject, c.confidence) for c in held[DUKE]] == [(OTHER, share)], (seed, band, held)
            assert [(c.subject, c.confidence, c.doer) for c in held[OTHER]] == [(OTHER, share, OTHER)], (seed, band, held)
            assert person_q.holds_dispute(duke, OTHER) and _forms(w), (seed, band, "the decline left the challenger no grievance")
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
    challenge_at["band"] = challenge_at["give"] = BANDS[Degree.SUCCESS]
    full = _scene()[0].fixtures.get("confidence_default")
    checked = 0
    for accepted in (False, True):
        w, d = _scene()
        rid = "rec:b28_late"
        _act(w, d, "challenge", {"subject": OTHER, "stakes": "blood"}, "b28_late")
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


def test_a_decided_duel_closes_the_dispute_both_ways(challenge_at):
    challenge_at["band"] = BANDS[Degree.SUCCESS]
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
    challenge_at["band"] = challenge_at["give"] = BANDS[Degree.SUCCESS]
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

def test_a_challenge_record_names_the_deeds_it_answers_as_its_grounds(challenge_at, monkeypatch):
    challenge_at["band"] = BANDS[Degree.SUCCESS]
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
    monkeypatch.setattr(world_q, "holds_dispute", lambda p, referent, *read: True)
    _act(w, d, "challenge", {"subject": OTHER, "stakes": "blood"}, "b28_g")
    assert w.records["rec:b28_g"].subject_matter["grounds"] == []

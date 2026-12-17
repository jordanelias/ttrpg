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
"""

from __future__ import annotations

import dataclasses

from engine.dice_engine.dice_engine import DEGREE_LABEL, Degree

from ..data.matrix import WriteClass
from ..decision import assemble
from ..decision.options import opening_set
from ..loop.driver import SeasonDriver, mint_token
from ..queries import person_q
from ..seam import Resolution
from ..state.carriers import Act, Claim, Question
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
# B28.04 (S1-D §1) -- `carry` is a draw: the room is named, the band writes the docket or the paper
# ======================================================================================
from ..data.arrangements import ARRANGEMENTS                      # noqa: E402
from ..queries import world_q                                       # noqa: E402
from .test_in45_carry import PETITION, PETITIONER, _carry, _filed   # noqa: E402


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
        venue, row = world_q.petition_venue(w, PETITIONER, w.records[PETITION].subject_matter["terms"])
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
    assert len(declined) == 1 and declined[0][2] == "b28_c" and declined[0][3] == world_q.petition_venue(w, PETITIONER, "p_mid")[0], rec.stages
    assert world_q.hold_force(w, PETITION).subject == PETITIONER, "a declined petition left its holder"
    monkeypatch.setattr(SeasonDriver, "_grade", lambda self, w, token, a, route: self._fold(w, token, a, Resolution(BANDS[Degree.SUCCESS], {})))
    assert [e.kind for e in _resolve(w, d, _carry("b28_again"))] == ["petition.carried"]
    assert declined[0] in w.records[PETITION].stages and len(w.docket) == 1, "the history did not survive the second carriage"


def test_no_room_declines_with_carry_refused(monkeypatch):
    """No venue up the petitioner's chain whose row admits petitions: the effect declines, `carry.refused`, and nothing is written (no item, no stage) --
    at a winning band and at a lost draw alike."""
    for band in (Degree.SUCCESS, Degree.FAILURE):
        monkeypatch.setitem(ARRANGEMENTS[world_q.FALLBACK_ROW], "admits_petition", False)
        w, d, out = _carried_at(monkeypatch, band)
        assert world_q.petition_venue(w, PETITIONER, "p_mid") is None
        assert [e.kind for e in out] == ["carry.refused"], (band, [e.kind for e in out])
        assert not w.docket and not [st for st in w.records[PETITION].stages if st[1] == "declined"], (band, w.docket, w.records[PETITION].stages)
        monkeypatch.undo()


# ======================================================================================
# B28.08 (S1-D §4) -- `commit` is a draw: the band is the strength of the word given
# ======================================================================================
from ..queries import faction_q                                   # noqa: E402
from ..state.carriers import Proposition, Tenure                  # noqa: E402


def _pledge(w, pid: str, value=None, predicate: str = "keeps the peace") -> str:
    """A Proposition nobody has been drawn to give his word to yet: mood OUGHT, about the Duke, its `value` the person (or none) it names."""
    w.propositions[pid] = Proposition(pid, "OUGHT", DUKE, predicate, value, w.tick)
    return pid


def _commit_to(w, d, pid: str, key: str = "b28_k"):
    out = _resolve(w, d, Act(id=key, actor=DUKE, verb="commit", payload={"subject": pid}))
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    return out


def _commits(w, pid: str) -> list:
    return [t for t in w.persons[DUKE].tenures if t.kind == "commit" and t.object == pid]


def test_commit_tenures_carry_two_or_more_degrees_and_a_refusal_is_emitted():
    """S1-D "Gate" bullet 3: the Duke gives his word to a Proposition over 20 seeds. The word is drawn: the edge it opens carries the band as `Tenure.degree` at the three bands that
    take (two or more distinct), and a lost draw opens no edge and emits the draw's kind, `commitment.failed` (the row's `draw` clause; `commitment.refused` stays its precondition's)."""
    degrees, failed, checked = set(), 0, 0
    for seed in range(20):
        w, d = _world()
        w.world_seed = seed
        out = _commit_to(w, d, _pledge(w, "prop:b28"))
        edges = _commits(w, "prop:b28")
        kinds = [e.kind for e in out]
        if kinds == ["commitment.made"]:
            (edge,) = edges
            assert edge.degree == out[0].degree and edge.degree in BANDS.values() and edge.degree != BANDS[Degree.FAILURE], (seed, edge.degree, out[0].degree)
            degrees.add(edge.degree)
        else:
            assert kinds == ["commitment.failed"] and not edges, (seed, kinds, edges)
            failed += 1
        checked += 1
    assert checked == 20 and failed >= 1, failed
    assert len(degrees) >= 2, degrees


def test_a_refused_commit_naming_another_reaches_him_where_present():
    """A-81: a lost pledge whose Proposition's `value` names another person is deposited to him where he is present (the notice draw cannot drop him); named and elsewhere, he is
    not reached. Over 20 seeds, in every seed the Duke's word is refused the King (who stands with him at `S`) holds the claim of it, and `p_low` (elsewhere) holds none."""
    reached, checked = 0, 0
    for seed in range(20):
        w, d = _world()
        w.world_seed = seed
        near = _commit_to(w, d, _pledge(w, "prop:near", OTHER), "b28_k")
        w2, d2 = _world()
        w2.world_seed = seed
        far = _commit_to(w2, d2, _pledge(w2, "prop:far", "p_low"), "b28_k")
        assert [e.kind for e in near] == [e.kind for e in far], (seed, "the same draw on the same seed")
        if [e.kind for e in near] != ["commitment.failed"]:
            continue
        heard = [c for c in w.persons[OTHER].ledger if c.predicate == "commitment.failed" and c.subject == "prop:near"]
        assert heard, (seed, "the man the Proposition names, present, was not told")
        assert not [c for c in w2.persons["p_low"].ledger if c.predicate == "commitment.failed"], (seed, "a man elsewhere was told")
        reached += 1
        checked += 1
    assert checked >= 3 and reached == checked, (checked, reached)


def test_a_seeded_commit_with_no_degree_weighs_one():
    """`world_q.commit_weight` reads `Fixtures.degree_weight` at `Tenure.degree`: an edge with none (seeded, pre-change) weighs 1.0, Overwhelming 1.5, Success 1.0, Partial 0.5; and `faction_q.weight`
    multiplies each member by it, so a faction of two seeded members reads the plain sum and the Duke's Overwhelming word counts half again; at the control (every band 1.0) the sum is plain."""
    w, d = _world()
    w.propositions["f:b28"] = Proposition("f:b28", "OUGHT", "f:b28", "is a faction of this world", True, w.tick)
    for who in (DUKE, OTHER):
        w.add_tenure(Tenure(f"commit:{who}", who, "f:b28", "commit", 0))
    plain = faction_q.weight(w, "f:b28")
    assert plain > 0 and plain == w.persons[DUKE].weight + w.persons[OTHER].weight, "seeded edges (degree None) weigh one each"
    edge = next(t for t in w.persons[DUKE].tenures if t.object == "f:b28")
    weighed = {}
    for band, weight in (("Overwhelming", 1.5), ("Success", 1.0), ("Partial", 0.5)):
        edge.degree = band
        weighed[band] = faction_q.weight(w, "f:b28")
        assert world_q.commit_weight(w, edge) == weight, band
        assert weighed[band] == plain + (weight - 1.0) * w.persons[DUKE].weight, (band, weighed[band])
    assert len(set(weighed.values())) == 3, weighed
    edge.degree = "Overwhelming"
    w.fixtures = w.fixtures.sweep("degree_weight", {"Overwhelming": 1.0, "Success": 1.0, "Partial": 1.0})
    assert faction_q.weight(w, "f:b28") == plain, "the control: every band weighs one"

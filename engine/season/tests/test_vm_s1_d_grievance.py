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

"""B28.02 (S1-B §1) -- A DOCUMENT REACHES ITS ADDRESSEE: the `give` occasion, a drawn hand-over, service.

Every test drives a hand-built world (`test_in12_covenant._world`: the Duke seated at `S`, the King moved there so the two
stand together) holding ONE writ in the Duke's hand addressed to the King, through the real formation (`opening_set`), the real
fold (`SeasonDriver.resolve`, the seam's draw where it is not pinned) and the real WITNESS.

  1. THE DRAW: over 20 seeds the hand-over resolves at three or more bands (S1-B "Gate" bullet 1).
  2. SERVICE: a tender refused at Failure moves no hold, and the addressee's firsthand claim of it is service
     (`world_q.served`); before the tender, and for a man who is not the addressee, there is none.
  3. THE FALSIFIER (S1-B): every taking band moves the hold (Partial adds the protest, Overwhelming the receiver's +1 row
     toward the giver); Failure writes nothing and deposits the tender.
  4. THE OCCASION (`rosters.yaml: delivery_sourced`): the holder forms one `give` of the writ, to its addressee alone.
"""

from __future__ import annotations

import pytest

from engine.dice_engine.dice_engine import DEGREE_LABEL, Degree

from ..data.fixtures import DEFAULT_FIXTURES
from ..data.matrix import WriteClass
from ..decision import assemble
from ..decision.options import opening_set
from ..loop.driver import SeasonDriver, mint_token
from ..queries import world_q
from ..queries.person_q import stance_toward
from ..seam import Resolution
from ..state.carriers import Act, Question
from .test_in10_record_operands import _hold_document, _resolve
from .test_in12_covenant import DUKE, OTHER, _world

RID = "rec_b28"
WRIT = {"terms": "S", "to": [OTHER], "at": None, "force": None}
BANDS = {d: DEGREE_LABEL[d] for d in (Degree.OVERWHELMING, Degree.SUCCESS, Degree.PARTIAL, Degree.FAILURE)}


def _scene(seed: int = 1):
    """The Duke holds one writ addressed to the King, who stands with him at `S`."""
    w, d = _world()
    w.world_seed = seed
    _hold_document(w, w.persons[DUKE], "dispensation", dict(WRIT), rec_id=RID)
    return w, d


def _tender(w, d, key="b28_g"):
    out = _resolve(w, d, Act(id=key, actor=DUKE, verb="give", payload={"subject": RID, "to": OTHER}))
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    return out


@pytest.fixture
def give_at(monkeypatch):
    """Pins the band of a `give` (the fold's question, not the draw's); every other contest is drawn as shipped."""
    drawn = SeasonDriver._contest
    pinned = {}

    def at_band(self, w, token, a, contests, contest_max_depth, host=None):
        if a.verb == "give" and "band" in pinned:
            return self._fold(w, token, a, Resolution(pinned["band"], {}))
        return drawn(self, w, token, a, contests, contest_max_depth, host)

    monkeypatch.setattr(SeasonDriver, "_contest", at_band)
    return pinned


def test_give_resolves_at_three_or_more_bands_over_20_seeds():
    bands, checked = set(), 0
    for seed in range(20):
        w, d = _scene(seed)
        out = _tender(w, d)
        assert out and all(e.degree in BANDS.values() for e in out), (seed, [(e.kind, e.degree) for e in out])
        bands.add(out[0].degree)
        checked += 1
    assert checked >= 20
    assert len(bands) >= 3, bands


def test_a_refused_tender_is_service(give_at):
    w, d = _scene()
    assert not world_q.served(w, RID, OTHER), "served before any tender"
    give_at["band"] = BANDS[Degree.FAILURE]
    out = _tender(w, d)
    assert [e.kind for e in out] == ["give.refused"], [e.kind for e in out]
    assert world_q.hold_force(w, RID).subject == DUKE, "a refused tender moved the hold"
    assert world_q.served(w, RID, OTHER), "the addressee's firsthand claim of the refused tender is not service"
    # CONTROL: the issuer witnessed the same tender and is no addressee; a man who saw nothing is not served either.
    assert not world_q.served(w, RID, DUKE)
    assert not world_q.served(w, RID, "p_low")


def test_a_taking_band_moves_the_hold_and_a_failure_deposits_the_tender(give_at):
    seen = {}
    for deg, band in BANDS.items():
        w, d = _scene()
        give_at["band"] = band
        before = stance_toward(w.persons[OTHER], DUKE)
        out = _tender(w, d)
        kinds = [e.kind for e in out]
        holder = world_q.hold_force(w, RID).subject
        moved = stance_toward(w.persons[OTHER], DUKE) - before
        if deg == Degree.FAILURE:
            assert holder == DUKE and kinds == ["give.refused"], (band, holder, kinds)
            assert any(c.subject == RID and c.predicate == "give.refused" and c.firsthand
                       for c in w.persons[OTHER].ledger), "a Failure deposited no tender"
        else:
            assert holder == OTHER, (band, holder)
            assert "record.given" in kinds, (band, kinds)
            assert ("record.protested" in kinds) == (deg == Degree.PARTIAL), (band, kinds)
            assert world_q.served(w, RID, OTHER), band
        assert (moved > 0) == (deg == Degree.OVERWHELMING), (band, moved)
        seen[band] = kinds
    assert len(seen) == 4, seen


def test_a_taking_tender_serves_its_addressee_at_every_seed_under_the_shipped_notice_arm(give_at):
    """R07.fi: the person a `give` is aimed at is a party, not a bystander, so the notice draw (`notice_arm` ships `on`) never costs him the claim of the tender:
    at a pinned Success, over 40 seeds, the addressee is served at every one (it read 9 of 40 while he drew like a bystander)."""
    assert DEFAULT_FIXTURES.get("notice_arm") == "on", "the shipped arm is the one this reads"
    give_at["band"] = BANDS[Degree.SUCCESS]
    served = 0
    for seed in range(40):
        w, d = _scene(seed)
        _tender(w, d)
        served += bool(world_q.served(w, RID, OTHER))
    assert served == 40, served


def test_the_holder_forms_a_give_of_the_writ_to_its_addressee_alone():
    w, d = _scene()
    p = w.persons[DUKE]
    q = Question("q:b28", "claim_landed", ("S",), None)        # a question about something else: the writ is no referent of it
    gives = [c for c in opening_set(p, assemble(p, q, 12), q, w.fixtures) if c.verb == "give" and c.subject == RID]
    assert [c.operands.get("to") for c in gives] == [OTHER], [c.operands for c in gives]
    # CONTROL: the same writ addressed to the holder himself forms no tender.
    w2, _ = _world()
    _hold_document(w2, w2.persons[DUKE], "dispensation", {**WRIT, "to": [DUKE]}, rec_id=RID)
    p2 = w2.persons[DUKE]
    assert not [c for c in opening_set(p2, assemble(p2, q, 12), q, w2.fixtures) if c.verb == "give" and c.subject == RID]


def test_a_paper_whose_making_the_receiver_condemns_is_harder_to_hand_him_while_the_step_is_on():
    """S1-B's falsifier on the SHIPPED step: the Failure count over 60 seeds of a tender of a paper the King's own pursuits condemn rises with `unwelcome_step`, and does not
    move with it for a paper he does not condemn, nor for one whose making is COVERT (a forgery only an inquiry uncovers: the receiver cannot price what he cannot know).
    The dealt roll must be handed the act, or the term reads 0 whatever the step."""
    from ..harness import probes as P
    from ..state.carriers import Event
    from ..state.ids import ROOT

    def failures(kind, step):
        n = 0
        for seed in range(60):
            w, d = _scene(seed)
            w.fixtures = w.fixtures.sweep("unwelcome_step", step)
            w.persons[OTHER].pursuits = {"doctrine": 5}
            w.log.append(Event(f"ev_made_{seed}", kind, [P.apparatus_receipt(w, RID, "set", "Record")], [ROOT], w.tick))
            n += _tender(w, d)[0].degree == BANDS[Degree.FAILURE]
        return n
    assert failures("terms.distorted", 1.0) > failures("terms.distorted", 0.0), "a condemned paper was no harder to hand him"
    assert failures("dispensation.issued", 1.0) == failures("dispensation.issued", 0.0), "a paper he does not condemn moved with the step"
    assert failures("record.forged", 1.0) == failures("record.forged", 0.0), "a covert making was priced by the man it was covert from"

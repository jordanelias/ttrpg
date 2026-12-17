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


# ======================================================================================
# B28.09 (S1-B §3) -- a covenant is drawn up by a draw, is in force while both keep their word, and a breach is judged
# ======================================================================================
from ..queries import person_q                                        # noqa: E402
from ._commit_helpers import commits_at, covenants_at                 # noqa: E402
from .test_in12_covenant import SEAT, _covenant, _utter               # noqa: E402

KING_AT_S = OTHER
SUCCESS, PARTIAL = BANDS[Degree.SUCCESS], BANDS[Degree.PARTIAL]


def _drafted(seed: int = 1, band: str | None = None):
    """The Duke draws up a covenant on an uttered Proposition with the King, through the seat that grants `issue`: `(world, driver, proposition, record id or None, events)`.
    With `band` the drafting is folded at it; without, the task draw decides."""
    w, d = _world()
    w.world_seed = seed
    pid = _utter(w, d)
    if band is None:
        out = _resolve(w, d, _covenant(pid))
    else:
        with covenants_at(band):
            out = _resolve(w, d, _covenant(pid))
    rid = "rec:cv_c" if "rec:cv_c" in w.records else None
    return w, d, pid, rid, out


def _give_word(w, d, who: str, pid: str, band: str = SUCCESS, key: str = "b28_w"):
    with commits_at(band):
        return _resolve(w, d, Act(id=f"{key}_{who}", actor=who, verb="commit", payload={"subject": pid}))


def test_a_covenant_is_drawn_up_by_a_draw_and_its_band_is_its_force_over_20_seeds():
    """S1-B §3: the drafting is a drawn task, its band the instrument's `force`, and a lost draw is `covenant.failed` with no Record (the plan's `covenant.refused` is the precondition kind).
    Over 20 seeds the band reaches two or more of the three taking bands, each Record's `force` is the band its Event reports, and a lost draw mints nothing."""
    forces, lost, made = set(), 0, 0
    for seed in range(20):
        w, d, pid, rid, out = _drafted(seed)
        kinds = [e.kind for e in out]
        if rid is None:
            assert kinds == ["covenant.failed"], (seed, kinds)
            lost += 1
        else:
            assert kinds == ["covenant.offered"] and w.records[rid].subject_matter["force"] == out[0].degree != BANDS[Degree.FAILURE], (seed, kinds, w.records[rid].subject_matter)
            forces.add(out[0].degree)
            made += 1
    assert made + lost >= 20 and lost >= 1 and len(forces) >= 2, (made, lost, forces)


def test_a_covenant_is_in_force_only_while_both_keep_their_word_and_a_breach_is_judged_over_20_seeds():
    """S1-B "Gate" bullet 3: the maker and the counterparty hold a live `commit` on the terms -> `covenant_in_force` is the instrument's `force` (Success: 2) times the weaker commitment's weight (1.0);
    with one party uncommitted it is 0 (the falsifier). After the King releases his word, the covenant is no longer in force, and the Duke -- who stands in the room -- holds the deed claim of the breach
    on a share of the seeds (the notice draw is the room's) and, for a man of doctrine, a dispute with the King on some of them."""
    deeds = disputes = checked = 0
    for seed in range(20):
        w, d, pid, rid, _ = _drafted(seed, SUCCESS)
        assert world_q.covenant_in_force(w, rid) == 0.0, "in force before either gave his word"
        _give_word(w, d, DUKE, pid)
        assert world_q.covenant_in_force(w, rid) == 0.0, "in force with the counterparty uncommitted"
        _give_word(w, d, OTHER, pid)
        assert world_q.covenant_in_force(w, rid) == 2.0, world_q.covenant_in_force(w, rid)
        w.persons[DUKE].pursuits = {"doctrine": 5}
        out = _resolve(w, d, Act(id="b28_rel", actor=OTHER, verb="release", payload={"subject": pid}))
        d.witness(mint_token(w, WriteClass.INTERIOR), out)
        assert "commitment.ended" in [e.kind for e in out] and world_q.covenant_in_force(w, rid) == 0.0
        held = [c for c in w.persons[DUKE].ledger if c.subject == OTHER and c.predicate == "commitment.ended" and c.firsthand]
        deeds += bool(held)
        disputes += bool(held) and person_q.holds_dispute(w.persons[DUKE], OTHER)
        checked += 1
    assert checked >= 20 and deeds >= 1 and disputes >= 1, (checked, deeds, disputes)


def test_a_covenants_strength_is_its_force_times_the_weaker_word_and_a_weaker_breach_is_a_lighter_deed():
    """`covenant_in_force` = force x min(commit weight): drafted at each taking band, the King's word given at each, the reading is `{3, 2, 1} x {1.5, 1.0, 0.5}` as `Fixtures.degree_weight` weighs a band. And
    the breach of a covenant weaker than a plain one (Success force, Success words: 2.0) is deposited at a lower confidence than a plain one's, by their ratio, and a stronger one at the full default."""
    grid = {}
    for drafted, force in ((BANDS[Degree.OVERWHELMING], 3), (SUCCESS, 2), (PARTIAL, 1)):
        for given, weight in ((BANDS[Degree.OVERWHELMING], 1.5), (SUCCESS, 1.0), (PARTIAL, 0.5)):
            w, d, pid, rid, _ = _drafted(1, drafted)
            _give_word(w, d, DUKE, pid, BANDS[Degree.OVERWHELMING])
            _give_word(w, d, OTHER, pid, given)
            grid[drafted, given] = (world_q.covenant_in_force(w, rid), force * weight)       # the Duke gave his word at Overwhelming (1.5), so the King's is the weaker
    assert len(grid) == 9 and all(got == want for got, want in grid.values()), grid
    default, seen = DEFAULT_FIXTURES.get("confidence_default"), {}
    for drafted in (BANDS[Degree.OVERWHELMING], SUCCESS, PARTIAL):
        held, strength = [], set()
        for seed in range(20):                     # the notice draw is the room's: read every seed's deposit
            w, d, pid, rid, _ = _drafted(seed, drafted)
            _give_word(w, d, DUKE, pid)
            _give_word(w, d, OTHER, pid)
            out = _resolve(w, d, Act(id="b28_rel", actor=OTHER, verb="release", payload={"subject": pid}))
            (ended,) = [e for e in out if e.kind == "commitment.ended"]
            strength.add(world_q.breach_strength(w, ended))
            d.witness(mint_token(w, WriteClass.INTERIOR), out)
            held += [c.confidence for c in w.persons[DUKE].ledger if c.subject == OTHER and c.predicate == "commitment.ended" and c.firsthand]
        seen[drafted] = (strength, set(held))
    assert [seen[b][0] for b in (BANDS[Degree.OVERWHELMING], SUCCESS, PARTIAL)] == [{3.0}, {2.0}, {1.0}], seen
    assert all(seen[b][1] for b in seen), "a breach was deposited at no seed"
    assert seen[BANDS[Degree.OVERWHELMING]][1] == seen[SUCCESS][1] == {default}, "a plain or stronger covenant's breach is a full deed"
    assert seen[PARTIAL][1] == {default // 2}, seen[PARTIAL]


def test_terms_that_lean_against_the_man_they_bind_are_harder_to_draw_up_while_the_step_is_on():
    """S1-B's falsifier on the SHIPPED step: the lost-draw count over 60 seeds of a covenant whose Proposition's predicate the King's own pursuits condemn rises with `divergence_step`, and does not move
    with it for a predicate he does not condemn. The dealt roll must read the act's `to`, or the term reads 0 whatever the step."""
    from ..state.carriers import Proposition

    def lost(predicate, step):
        n = 0
        for seed in range(60):
            w, d = _world()
            w.world_seed = seed
            w.fixtures = w.fixtures.sweep("divergence_step", step)
            w.persons[OTHER].pursuits = {"doctrine": 5}
            w.propositions["prop:b28"] = Proposition("prop:b28", "OUGHT", DUKE, predicate, None, w.tick)
            n += _resolve(w, d, _covenant("prop:b28"))[0].kind == "covenant.failed"
        return n
    assert lost("record.forged", 1.0) > lost("record.forged", 0.0), "terms the counterparty condemns were no harder to draw up"
    assert lost("keeps the peace", 1.0) == lost("keeps the peace", 0.0), "terms he does not condemn moved with the step"

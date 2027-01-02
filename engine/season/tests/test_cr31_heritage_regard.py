"""WHAT SOMEBODY'S DESCENT COSTS THEM IN ANOTHER'S EYES (`queries/person_q.py::heritage_regard`, one addend of `regard`, at `Fixtures heritage_gain`, `H-358`; ED-FA-0156).

Birth is not faith and a person is not their government, so no creed moves it. It costs something only with one who has a cause: a house that keeps the caste, a war with that people's power,
or a harm some of that people did. FALSIFIERS: a believer and a rejecter of the old faith, or of Altonian government, differ on one of that descent; a descent is ever a kindness; somebody of a
house that would end the caste, or of none, or of the same descent, holds it against a southerner; a war or a harm moves nothing; a hearer who never saw the descent moves.
"""
from __future__ import annotations

from types import SimpleNamespace

import pytest

from engine.season.data.fixtures import DEFAULT_FIXTURES
from engine.season.data.rosters import SEEN_PREDICATE, faction_prop_id
from engine.season.decision.choose import _stance_arm
from engine.season.decision.options import teller_weight
from engine.season.epistemic import Seen
from engine.season.queries import person_q
from engine.season.queries.person_q import heritage_regard, regard
from engine.season.state.carriers import Claim, Person, Tenure

SOUTH, ALT, NORTH = "southern_einhir", "altonian", "northern_einhir"
TELLER = "x"


def _fx(gain, **more):
    """Every other regard-bearing gain held at its control, so the term is the only thing that moves a weight."""
    fx = (DEFAULT_FIXTURES.sweep("heritage_gain", gain).sweep("judged_gain", 0.0).sweep("told_valence_gain", 0.0)
          .sweep("record_gain", 0.0))
    for k, v in more.items():
        fx = fx.sweep(k, v)
    return fx


def _seen(pid, who, marks, when=1, rnd=0, chain=(), n=[0]):
    n[0] += 1
    return Claim(f"c_seen_{n[0]}", pid, "Hh", SEEN_PREDICATE, Seen(stratum="speech", marks=marks, who=who),
                 when, "firsthand", 100, "own", lap=rnd, chain=chain)


def _told():
    return Claim("c_told", "h", "Hh", "stores:grain", 0, 2, "told_by", 100, "own", chain=(TELLER,))


def _hearer(pid, conviction=None, marks=(SOUTH,), stance=None, house=None, heritage=None):
    p = Person(pid, conviction=conviction or {}, heritage=heritage)
    if house is not None:
        p.tenures.append(Tenure(f"t_{pid}", pid, faction_prop_id(house), "commit", 0))
    if stance is not None:
        p.stance = [(TELLER, stance, 1)]
    if marks is not None:
        p.ledger.append(_seen(pid, TELLER, marks))
    return p


def _weight(p, gain):
    return teller_weight(p, _fx(gain))(_told())


def test_no_creed_moves_what_a_descent_costs_and_only_a_house_that_keeps_the_caste_does():
    believer, rejecter = {"einhir_restoration": 5, "altonian_civics": 5}, {"einhir_restoration": 0, "altonian_civics": 0}
    for conviction in (believer, rejecter, {}):
        for marks in ((SOUTH,), (ALT,), ("schoenlander",), (NORTH,), ("pontiff",), (), None):
            assert heritage_regard(_hearer("h", conviction, marks), TELLER, _fx(3.0)) == 0.0, (conviction, marks)
        for house, cost in (("Valorsmark", 3.0), ("Hafenmark", 3.0), ("Varfell", 0.0), ("Restoration Movement", 0.0), ("Church of Solmund", 0.0), ("Guilds", 0.0)):
            assert heritage_regard(_hearer("h", conviction, house=house), TELLER, _fx(3.0)) == 0.0 - cost, house
    assert heritage_regard(_hearer("h", house="Valorsmark", heritage=SOUTH), TELLER, _fx(3.0)) == 0.0, "a southerner of a house that keeps the caste held it against one of their own"
    doubter = _hearer("h", house="Valorsmark")
    doubter.sides = {"caste": None}
    assert heritage_regard(doubter, TELLER, _fx(3.0)) == 0.0, "one who has never decided on the caste took his house's side of it"
    for marks in ((NORTH,), (), None):
        assert heritage_regard(_hearer("h", house="Valorsmark", marks=marks), TELLER, _fx(3.0)) == 0.0, marks


def test_a_people_abroad_is_held_against_somebody_for_a_war_or_a_harm_and_for_nothing_else():
    def harm(p, doer, kind="body.changed"):
        return Claim(f"c_harm_{doer}", p.id, doer, kind, True, 2, "firsthand", 100, "own", touched=p.id, doer=doer)
    plain = _hearer("h", {"altonian_civics": 0}, (ALT,), house="Valorsmark")
    assert heritage_regard(plain, TELLER, _fx(3.0)) == 0.0
    # another of that people did him harm; one of another descent did; the teller himself did, which is weighed in `harmed` and not twice
    for who, marks, cost in (("other", (ALT,), 3.0), ("other", (NORTH,), 0.0), (TELLER, (ALT,), 0.0)):
        p = _hearer("h", marks=(ALT,), house="Valorsmark")
        p.ledger += [_seen("h", who, marks), harm(p, who)]
        assert sum(person_q._harms(p, who)) < 0, "fixture: the harm is one he holds against its doer"
        assert heritage_regard(p, TELLER, _fx(3.0)) == 0.0 - cost, (who, marks)
    slighted = _hearer("h", marks=(ALT,), house="Valorsmark")
    slighted.ledger += [_seen("h", "other", (ALT,)), harm(slighted, "other", "bond.refused")]
    assert heritage_regard(slighted, TELLER, _fx(3.0)) == sum(person_q._harms(slighted, "other")) > -3.0, "a friendship refused told against a whole people as a wound does"
    # the head of their power declares war on his house, as he has heard; a house that is not in that war has no quarrel, nor has one of their own, and an old war fades
    seat = person_q.SEATS_OF_FACTION["Altonia"][0]
    for house, since, cost in (("Valorsmark", 2, 3.0), ("Varfell", 2, 0.0), ("Altonia", 2, 0.0), ("Valorsmark", 2 + _fx(3.0).get("estimate_window_seasons"), 0.0)):
        p = _hearer("h", marks=(ALT,), house=house)
        p.ledger += [Claim(f"c_sits_{x}", "h", x, "tenure.opened", 1, -2, "told_by", 100, "own", lap=-1) for x in (seat, "their_lord")]
        p.ledger += [Claim("c_war", "h", "their_lord", "war.declared", True, 2, "told_by", 100, "own", touched=faction_prop_id("Valorsmark")), _seen("h", "somebody", (), when=since)]
        assert heritage_regard(p, TELLER, _fx(3.0)) == 0.0 - cost, (house, since)


def test_the_cost_reaches_regard_and_what_a_teller_is_believed_and_nothing_at_the_control():
    keeps, ends = _hearer("k", stance=1, house="Valorsmark"), _hearer("e", stance=1, house="Varfell")
    assert person_q.stance_toward(keeps, TELLER) == person_q.stance_toward(ends, TELLER) == 1
    assert _weight(keeps, 3.0) < _weight(ends, 3.0) and _weight(keeps, 0.0) == _weight(ends, 0.0)
    for gain in (0.0, 1.5, 3.0):
        assert regard(keeps, TELLER, _fx(gain)) == 1 - gain
        assert heritage_regard(keeps, TELLER, _fx(gain)) == 0.0 - gain


def test_the_newest_own_untold_seen_claim_that_marks_a_heritage_is_the_belief():
    p = _hearer("h", marks=None, house="Valorsmark")
    p.ledger.append(_seen("h", TELLER, (ALT,), when=1))
    p.ledger.append(_seen("h", TELLER, (SOUTH,), when=3))
    p.ledger.append(_seen("h", TELLER, (), when=5))                  # newer, but marks no heritage: not the belief
    p.ledger.append(_seen("h", "somebody_else", (ALT,), when=6))     # another person's mark
    p.ledger.append(_seen("h", TELLER, (ALT,), when=9, chain=("y",)))   # told, not seen
    fx = _fx(3.0)
    assert heritage_regard(p, TELLER, fx) == -3.0                    # SOUTH (when 3) beats ALT (when 1)
    p.ledger.append(_seen("h", TELLER, (ALT,), when=3, rnd=1))       # same season, a later lap
    assert heritage_regard(p, TELLER, fx) == 0.0 == heritage_regard(p, "somebody_else", fx)      # no quarrel with Altonians



_CASES_A_NEGATIVE_OR_NAN_GAIN_RAISES = [-0.1, float("nan")]


def _check_a_negative_or_nan_gain_raises(bad):
    with pytest.raises(ValueError):
        heritage_regard(_hearer("h", {"einhir_restoration": 5}), TELLER, _fx(bad))


def test_a_negative_or_nan_gain_raises():
    """A negative or NaN heritage gain raises."""
    cases = []
    cases += [(f"a_negative_or_nan_gain_raises {c!r}", lambda m, sub, c=c: _check_a_negative_or_nan_gain_raises(bad=c)) for c in _CASES_A_NEGATIVE_OR_NAN_GAIN_RAISES]
    failures = []
    for n, (label, case) in enumerate(cases):
        try:
            sub = None
            case(None, sub)
        except (Exception, SystemExit, pytest.fail.Exception) as e:
            failures.append(f"{label}: {type(e).__name__}: {e}")
    assert not failures, failures


# ======================================================================================
# THE POLARITY ARMS
# ======================================================================================

def test_the_regard_and_declared_arms_read_the_term_and_legacy_does_not():
    p = _hearer("h", house="Valorsmark")
    cand = SimpleNamespace(verb="retain", subject=TELLER)
    for arm, reads in (("legacy", False), ("regard", True), ("declared", True)):
        fx = _fx(3.0, stance_polarity=arm)
        assert _stance_arm(p, cand, fx, None) == (-3.0 if reads else 0.0), arm
        assert _stance_arm(p, cand, _fx(0.0, stance_polarity=arm), None) == 0.0, arm
    assert DEFAULT_FIXTURES.get("stance_polarity") == "declared" and DEFAULT_FIXTURES.get("heritage_gain") == 3.0


def test_an_opponent_row_reads_the_term_negated_at_declared_and_not_at_regard():
    """`fight` is a row whose subject is the act's opponent (`options.subject_is_opponent`): `declared` NEGATES the
    term there and `regard` keeps `+`. PLANTED FAILURE: the negation removed from `_stance_arm` -- the `declared`
    arm reads -3, red."""
    p = _hearer("h", house="Valorsmark")
    cand = SimpleNamespace(verb="fight", subject=TELLER)
    assert _stance_arm(p, cand, _fx(3.0, stance_polarity="declared"), None) == 3.0
    assert _stance_arm(p, cand, _fx(3.0, stance_polarity="regard"), None) == -3.0
    assert _stance_arm(p, cand, _fx(0.0, stance_polarity="declared"), None) == 0.0

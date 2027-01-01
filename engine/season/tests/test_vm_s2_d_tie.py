"""v12 B25.19 (`14_VERBS_SOCIAL2_D_tie` edits 1-3, 6): `tie` -- A CHOSEN BOND, DRAWN FOR; `knot` HANDED ON.

Lane: the season loop's person-to-person acts (game-state: each test observes the acts a person forms, the Events and the edges the fold leaves).

  * `test_tie_is_attempted_and_both_bands_occur` -- the gate's line, on a hand-built world: a person who knows a person beside him FORMS `tie` on him (it is
    attempted), the draw is the one contested roll (`a standing`, the partner opposing), and over twenty act ids the bond both takes (`bond.formed`, the actor's own
    `tie` edge opens with the band as its `degree`) and is refused (`bond.refused`, no edge). The realm count (`build_realm(s)`, s = 0-2, two seasons) is a commit-body reading.
  * `test_a_tie_by_a_to_b_does_not_lower_bs_tellings_to_a` -- falsifier 2: the edge is the actor's alone (directed, `04` §A.3 row 9): after A's tie to B, B owns no
    `tie`, and the obstacle B's telling to A is rolled against is the one it was before.
  * `test_knot_never_forms_while_declined` -- falsifier 3: `knot` is no resolvable verb, forms for nobody, and a `knot` act folded by hand opens no edge.
"""
from __future__ import annotations

import pytest

from ..decision import assemble
from ..decision.choose import _payload_of
from ..decision.options import opening_set, teller_weight
from ..gaps import Unspecified
from ..harness import probes as P
from ..harness import scenarios
from ..loop.driver import SeasonDriver, resolvable_verbs
from ..state.carriers import Act, Claim, Question, Tenure

ACTOR, PARTNER = "p_low", "p_other"      # the tiny world's `p_low` already owns a `tie` to `p_mid`; `p_other` shares his hearth and is tied to by no one


def _world():
    """The copyist and a stranger at one hearth; the copyist holds a firsthand claim on the stranger (he knows him), at tick 2."""
    w = P.tiny_world()
    w.tick = 2
    w.persons[ACTOR].ledger.append(Claim("c_known", ACTOR, PARTNER, "seen", True, 1, "firsthand", 100, "own"))
    return w, SeasonDriver(w)


def _formed(w, verb="tie"):
    """The Candidates `verb` forms for ACTOR on the question about PARTNER (`opening_set`, the real formation): `{partner: Candidate}`."""
    p = w.persons[ACTOR]
    q = Question("q:claim:c_known", "claim_landed", (PARTNER,), "c_known", classes=((PARTNER, "Person"),))
    return {c.operands.get("to"): c for c in opening_set(p, assemble(p, q, 12), q, w.fixtures) if c.verb == verb}


def _tie_act(w, act_id):
    (c,) = _formed(w).values()
    return Act(act_id, ACTOR, "tie", payload=_payload_of(c))


def _ties(w):
    return sorted((t.subject, t.object, t.degree) for t in w.tenures if t.kind == "tie" and t.live)


def test_tie_is_attempted_and_both_bands_occur():
    w, _ = _world()
    assert list(_formed(w)) == [PARTNER], "a person who knows a person beside him forms `tie` on him, and on no one else"
    assert "tie" in resolvable_verbs()
    formed = refused = 0
    for i in range(20):
        w, d = _world()
        before = _ties(w)
        kinds = [e.kind for e in scenarios.step(w, d, _tie_act(w, f"ti{i}"))]
        took = "bond.formed" in kinds
        formed += took
        refused += "bond.refused" in kinds
        added = [t for t in _ties(w) if t not in before]
        assert (len(added) == 1) == took, (kinds, added)         # an edge opens exactly where the bond took
        for subject, obj, degree in added:
            assert (subject, obj) == (ACTOR, PARTNER) and degree in ("Overwhelming", "Success", "Partial"), added
    assert formed >= 1 and refused >= 1 and formed + refused == 20, (formed, refused)


def test_a_tie_by_a_to_b_does_not_lower_bs_tellings_to_a():
    """A holds a claim B told him; the weight A gives it (`teller_weight`, the hearer's reading of the teller) is read before and after A's tie to B, and B's edges and
    his weight of a claim A told him likewise: the bond is A's own edge, B owns none, and nothing B tells A is weighed less for it."""
    w, d = _world()
    told_by_b = Claim("c_from_b", ACTOR, "Hh", "stores:grain", 0, 1, "told_by", 100, "own", chain=(PARTNER,))
    told_by_a = Claim("c_from_a", PARTNER, "Hh", "stores:grain", 0, 1, "told_by", 100, "own", chain=(ACTOR,))
    weigh = lambda holder, claim: teller_weight(w.persons[holder], w.fixtures, w.tick)(claim)
    a_hears_b, b_hears_a, owned_by_b = weigh(ACTOR, told_by_b), weigh(PARTNER, told_by_a), [t for t in w.tenures if t.subject == PARTNER]
    for i in range(20):
        if "bond.formed" in [e.kind for e in scenarios.step(w, d, Act(f"tb{i}", ACTOR, "tie", payload=_payload_of(_formed(w)[PARTNER])))]:
            break
    assert [(s, o) for s, o, _ in _ties(w) if o == PARTNER] == [(ACTOR, PARTNER)], "control: the bond took, so the edge A owns is there"
    assert [t for t in w.tenures if t.subject == PARTNER] == owned_by_b, "B owns no edge for A's tie"
    assert weigh(ACTOR, told_by_b) >= a_hears_b, "B's telling to A is weighed no less for A's tie"
    assert weigh(PARTNER, told_by_a) == b_hears_a, "and A's telling to B is weighed as it was: B holds no tie"


def test_knot_never_forms_while_declined():
    """`knot` is declined (no effect, H-182's other half): not a resolvable verb, so the chooser's narrowing (`resolvable_verbs`) leaves it no Candidate; a hand-built
    `knot` act is refused by the fold for want of an effect (`Unspecified`) and opens no edge. CONTROL: `tie`, the verb it was split from, is resolvable and forms."""
    w, d = _world()
    resolvable = resolvable_verbs()
    assert "tie" in resolvable and "knot" not in resolvable
    p = w.persons[ACTOR]
    q = Question("q:claim:c_known", "claim_landed", (PARTNER,), "c_known", classes=((PARTNER, "Person"),))
    verbs = {c.verb for c in opening_set(p, assemble(p, q, 12), q, w.fixtures) if c.verb in resolvable}
    assert "tie" in verbs and "knot" not in verbs, verbs
    with pytest.raises(Unspecified):
        scenarios.step(w, d, Act("kn", ACTOR, "knot", payload={"to": PARTNER}))
    assert not any(t.kind == "knot" for t in w.tenures)


def test_tie_gain_zero_hashes_as_the_control(monkeypatch):
    """FALSIFIER 1 (B25.20): "`tie_gain` 0 must hash as the control; if not, a tie is read somewhere it should not be." The control is the tree before the term:
    a hearer who holds a live `tie` to a teller (every band, and a degree-less hand-planted one) weighs every claim as a hearer who holds none, and at `tie_gain` 0
    `tied` is never called -- nothing reads the edge. The realm's equal hash at the control (`build_realm(s)`, one season) is the commit-body reading. CONTROL: the
    same world at `tie_gain` 0.5 weighs the tied teller's claim more, so the equality is the gain's and not an empty world's."""
    from ..data.fixtures import DEFAULT_FIXTURES
    from ..queries import person_q as PQ
    from ..queries.person_q import teller_weight

    calls = []
    real = PQ.tied
    monkeypatch.setattr(PQ, "tied", lambda p, teller: (calls.append(teller), real(p, teller))[1])

    def weights(gain, tie_degree):
        w = P.tiny_world(DEFAULT_FIXTURES.sweep("tie_gain", gain).sweep("regard_gain", 0.0))      # a friend is also liked (`own_worth`, ED-IN-0606), which `regard` weighs by its own gain
        if tie_degree != "none":
            w.add_tenure(Tenure("t_tie", ACTOR, PARTNER, "tie", since=0, degree=tie_degree))
        told = Claim("c_told", ACTOR, "Hh", "stores:grain", 0, 2, "told_by", 100, "own", chain=(PARTNER,))
        second = Claim("c_hop2", ACTOR, "Hh", "stores:grain", 3, 1, "told_by", 100, "own", chain=("p_high", PARTNER))
        w.persons[ACTOR].ledger[:] = [told, second]
        weigh = teller_weight(w.persons[ACTOR], w.fixtures, w.tick)
        return weigh(told), weigh(second)

    control = weights(0.0, "none")
    checked = 0
    for degree in ("Overwhelming", "Success", "Partial", None):
        assert weights(0.0, degree) == control, (degree, weights(0.0, degree), control)
        checked += 1
    assert checked == 4 and calls == [], f"`tied` was read {len(calls)} times at tie_gain 0"
    assert weights(0.5, "Partial")[0] > control[0] and calls, "control: at tie_gain 0.5 the bond is read and the teller weighs more"


# ---- B25.28: `tie` is a person's, and a bond already live is not drawn for again ----

def _draws(w, d, act):
    """The Events of one fold of `act` and the count of RNGs it derived (`loop/resolve.py`'s `draw_factory`): a contest's roll is one."""
    from unittest import mock

    from ..loop import resolve as R
    n = [0]
    real = R.draw_factory

    def spy(seed, tick):
        f = real(seed, tick)

        def g(*a):
            n[0] += 1
            return f(*a)
        return g
    with mock.patch.object(R, "draw_factory", spy):
        out = scenarios.step(w, d, act)
    return out, n[0]


def _read(event, stem):
    """The truth of the `stem` read a refusal carries on `observed` (`Observation(subject, '<stem>:<arg>', value)`), or `None`."""
    return next((o.value for o in event.observed if o.predicate.split(":")[0] == stem), None)


def test_a_cohort_forms_no_tie_and_a_hand_built_cohort_tie_is_refused_with_its_key():
    """`tie` is an individual's act (A-56, `interview`'s and `fight`'s `individual` conjunct): a cohort that knows a person beside him FORMS no `tie` and a `tie` act
    built for him is refused before any draw with `tie.refused`, the `individual` read False on the Event. CONTROL: the same actor at weight 1 forms and draws."""
    w, d = _world()
    P.plant_cohort(w, "p_folk", "Hh")
    w.persons["p_folk"].ledger.append(Claim("c_known_f", "p_folk", PARTNER, "seen", True, 1, "firsthand", 100, "own"))
    p = w.persons["p_folk"]
    q = Question("q:claim:c_known", "claim_landed", (PARTNER,), "c_known", classes=((PARTNER, "Person"),))
    assert p.is_cohort and not w.persons[ACTOR].is_cohort
    assert not [c for c in opening_set(p, assemble(p, q, 12), q, w.fixtures) if c.verb == "tie"], "a cohort forms no `tie`"
    assert list(_formed(w)) == [PARTNER], "control: the individual forms it on the same question"
    out, draws = _draws(w, d, Act("tc", "p_folk", "tie", payload={"to": PARTNER}))
    assert [e.kind for e in out] == ["tie.refused"] and draws == 0, ([e.kind for e in out], draws)
    assert _read(out[0], "individual") is False, out[0].observed
    assert not [t for t in w.tenures if t.kind == "tie" and t.subject == "p_folk"]
    w, d = _world()
    out, draws = _draws(w, d, _tie_act(w, "tp"))
    assert [e.kind for e in out][0] in ("bond.formed", "bond.refused") and draws >= 1, ([e.kind for e in out], draws)


def test_a_tie_to_a_live_bond_is_refused_before_the_draw_and_leaves_one_edge():
    """A `tie` to a partner the actor already owns a live `tie` to is not drawn for: `tie.refused`, no draw, the edge count stays 1, the `untied` read (the `already` conjunct) False on the
    Event; over twenty act ids so a won draw (which read `NO_CHANGE` and still wrote `tie.refused`) and a lost one (`bond.refused`) would both show. CONTROL: with no live
    bond a person's `tie` to a present partner draws and opens the edge."""
    refused = 0
    for i in range(20):
        w, d = _world()
        w.add_tenure(Tenure("t_live", ACTOR, PARTNER, "tie", since=1, degree="Success"))
        out, draws = _draws(w, d, Act(f"tl{i}", ACTOR, "tie", payload={"to": PARTNER}))
        assert [e.kind for e in out] == ["tie.refused"] and draws == 0, (i, [e.kind for e in out], draws)
        assert _read(out[0], "untied") is False and _read(out[0], "with") is True, out[0].observed
        assert [(s, o) for s, o, _ in _ties(w) if o == PARTNER] == [(ACTOR, PARTNER)], _ties(w)
        refused += 1
    assert refused == 20
    took = 0
    for i in range(20):
        w, d = _world()
        out, draws = _draws(w, d, _tie_act(w, f"tn{i}"))
        assert draws >= 1, "control: a bond not yet live is drawn for"
        bonded = "bond.formed" in [e.kind for e in out]
        took += bonded
        assert len([1 for s, o, _ in _ties(w) if o == PARTNER]) == (1 if bonded else 0)
    assert took >= 1, "control: a person's tie to a present partner opens the edge"


def test_a_refusal_for_an_unbound_operand_names_its_clause_as_its_last_read():
    """B25.27's one spelling holds when an EARLIER conjunct read True and a later operand is unbound: a `tie` naming nobody reads `individual` True, then refuses (`to` unbound, UNKNOWN
    reads nothing), and the Event's LAST read is `clause:<failed>` -- not the True read, which the readers of `Event.observed` would take as the one that decided. CONTROL: a refusal
    decided by a typed read (a live bond) keeps that read last and carries no `clause:` read."""
    w, d = _world()
    (e,) = scenarios.step(w, d, Act("tu0", ACTOR, "tie", payload={}))
    assert e.kind == "tie.refused" and e.observed, e
    assert any(o.predicate.startswith("individual") and o.value is True for o in e.observed), e.observed
    assert e.observed[-1].predicate.startswith("clause:") and e.observed[-1].value is False, e.observed
    w, d = _world()
    w.add_tenure(Tenure("t_live", ACTOR, PARTNER, "tie", since=1, degree="Success"))
    (c,) = scenarios.step(w, d, Act("tu1", ACTOR, "tie", payload={"to": PARTNER}))
    assert not any(o.predicate.startswith("clause:") for o in c.observed) and c.observed[-1].value is False, c.observed

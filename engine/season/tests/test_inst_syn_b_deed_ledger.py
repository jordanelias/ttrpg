"""B32.07 (SYN_B edit 1) -- standing passes down the seat, at a discount: `queries/person_q.py::legitimacy(..., seat=, fx=)`,
`prior_holders`, `took_by_force`, `Fixtures.presumption_gain` (H-1221, ships 0.5 (the control is 0)).

THE FALSIFIER: (1) `legitimacy` returns today's value for every (person, holder) pair at gain 0, with a seat or without, and for a caller that passes no seat at any gain;
(2) at 0.5 the chain reads as the text says -- an heir reads own + 0.5 x the predecessor's, one whose predecessor `p` never heard of reads own, a third holder reads 0.25 of
the founder, and a holder `p` believes took the seat by force reads own only, and so does everyone after him. Each ledger is `p`'s own claims, never the world's Tenures.
"""
from __future__ import annotations

from ..data.fixtures import Fixtures
from ..data.verbs import DEED_KINDS
from ..epistemic import SEEN_PREDICATE, Seen
from ..queries import person_q as PQ
from ..state.carriers import Claim, Person

SEAT = "off_b3207"
A, B, C = "p_a", "p_b", "p_c"                 # founder, heir, third holder
OPEN, CLOSE = sorted(PQ.HOLD_OPEN_KINDS & {"tenure.opened"})[0], sorted(PQ.HOLD_CLOSE_KINDS)[0]


def _claim(cid, subject, predicate, when, value=True):
    return Claim(cid, "h", subject, predicate, value, when, "firsthand", 100, "own")


def _person(pid, ledger=()):
    p = Person(id=pid, name=pid)
    p.pursuits = dict(virtue=1.0)
    p.ledger = list(ledger)
    return p


def _kind() -> str:
    """An unpaired, non-coercive deed kind a `virtue` person judges non-zero, read off the tables."""
    axis_w = PQ.projected_axes(_person("probe"))
    return sorted(k for k in DEED_KINDS - PQ.PAIRED_KINDS - PQ.DOMINANCE_KINDS if PQ._lean(axis_w, k))[0]


def _succession(order, heard=None):
    """The claims of a seat passing down `order`, one holder a season, each opening beside the close of the one before (`confer`'s shape). `heard`: the persons `p` heard of."""
    out = []
    for i, who in enumerate(order):
        if heard is not None and who not in heard:
            continue
        out += [_claim(f"o{i}s", SEAT, OPEN, i + 1), _claim(f"o{i}w", who, OPEN, i + 1)]
        if i:
            out.append(_claim(f"x{i}s", SEAT, CLOSE, i + 1))
            if heard is None or order[i - 1] in heard:
                out.append(_claim(f"x{i}w", order[i - 1], CLOSE, i + 1))
    return out


def test_control_legitimacy_unchanged_at_zero():
    kind = _kind()
    deeds = [_claim(f"d_{w}", w, kind, 1) for w in (A, B, C)]
    cast = [_person("p1", _succession([A, B, C]) + deeds), _person("p2", deeds), _person("p3", _succession([A, B, C]))]
    checked = 0
    for p in cast:
        for holder in (A, B, C):
            today = PQ.legitimacy(p, holder, 20)
            assert PQ.legitimacy(p, holder, 20, seat=SEAT, fx=Fixtures(presumption_gain=0.0)) == today
            assert PQ.legitimacy(p, holder, 20, seat=SEAT) == today                       # no fixtures: nothing passes
            assert PQ.legitimacy(p, holder, 20, fx=Fixtures(presumption_gain=0.5)) == today   # no seat: nothing passes, at any gain
            checked += 1
    assert checked == 9
    # the comparison can fail: at 0.5 with the seat the heir reads differently
    assert PQ.legitimacy(cast[0], B, 20, seat=SEAT, fx=Fixtures(presumption_gain=0.5)) != PQ.legitimacy(cast[0], B, 20)


def _eq(a, b):
    return abs(a - b) < 1e-12              # the sums are formed in two orders; an exactness claim is made only where the arms are the same expression


def test_the_chain():
    kind = _kind()
    g = Fixtures(presumption_gain=0.5)
    deeds = [_claim(f"d_{w}", w, kind, 1) for w in (A, B, C)]
    p = _person("p", _succession([A, B, C]) + deeds)
    own = {w: PQ.legitimacy(p, w, 20) for w in (A, B, C)}          # no stance rows: the sum of the deeds `p` holds of each (the tenure claims are deeds too)
    assert all(own.values())
    assert PQ.prior_holders(p.ledger, SEAT, C) == (B, A) and PQ.prior_holders(p.ledger, SEAT, B) == (A,)
    assert PQ.prior_holders(p.ledger, SEAT, A) == ()
    assert _eq(PQ.legitimacy(p, A, 20, seat=SEAT, fx=g), own[A])                                  # the founder: nothing before him
    assert _eq(PQ.legitimacy(p, B, 20, seat=SEAT, fx=g), own[B] + 0.5 * own[A])                   # the heir: own + 0.5 x the predecessor's
    assert _eq(PQ.legitimacy(p, C, 20, seat=SEAT, fx=g), own[C] + 0.5 * own[B] + 0.25 * own[A])   # the third: 0.25 of the founder
    # the predecessor's deeds are not windowed: with a newer anchor, window 1 drops A's claims from his own reading, and they still pass down to B
    q = _person("q", p.ledger + [_claim("anchor", "elsewhere", "seen", 9)])
    a_all, a_windowed = PQ.legitimacy(q, A, 20), PQ.legitimacy(q, A, 1)
    assert a_all and a_windowed == 0.0
    assert _eq(PQ.legitimacy(q, B, 1, seat=SEAT, fx=g), PQ.legitimacy(q, B, 1) + 0.5 * a_all)
    # a predecessor `p` never heard of: the heir reads his own alone
    unheard = _person("u", _succession([A, B], heard={B}) + deeds)
    assert PQ.prior_holders(unheard.ledger, SEAT, B) == ()
    assert _eq(PQ.legitimacy(unheard, B, 20, seat=SEAT, fx=g), PQ.legitimacy(unheard, B, 20))
    # a holder `p` believes took the seat by force: own only, and what passes to the next holder stops at him (a coercive deed with the seat for its patient, B its doer)
    sight = Seen(stratum="contested_physical", marks=(), who=B, why=None)
    force = [_claim("force", SEAT, "person.died", 2), _claim("force_seen", SEAT, SEEN_PREDICATE, 2, sight)]
    coup = _person("c", _succession([A, B, C]) + deeds + force)
    assert PQ.took_by_force(coup.ledger, B, SEAT) and not PQ.took_by_force(p.ledger, B, SEAT)
    assert _eq(PQ.legitimacy(coup, B, 20, seat=SEAT, fx=g), PQ.legitimacy(coup, B, 20))           # the usurper: his own only
    assert _eq(PQ.legitimacy(coup, C, 20, seat=SEAT, fx=g), PQ.legitimacy(coup, C, 20) + 0.5 * PQ.legitimacy(coup, B, 20))   # after him: B's own deeds pass, nothing from before B (the text's code breaks at the seizer)

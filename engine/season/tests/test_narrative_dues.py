"""B38.07 -- a due that lapses unmet, inside the window and net of a renewed tie, lowers regard for the believed holder (`person_q.dues_unmet`;
`Fixtures dues_valence`, H-1444). Hand-built persons on `probes.tiny_world`: his own `oblige` edges with a `Term`, and the `held_by` claims he holds."""
from __future__ import annotations

from ..harness import probes as P
from ..queries import person_q as PQ
from ..state.carriers import Claim, Tenure, Term

SEAT, OTHER, HOLDER, ME = "off_due", "off_due_b", "p_low", "p_mid"
WINDOW = 4


def _person(w):
    p = w.persons[ME]
    p.tenures[:] = []
    p.ledger[:] = []
    return p


def _believes(p, seat, holder, when=0):
    p.ledger.append(Claim(f"c_held_{seat}_{holder}_{when}", p.id, seat, PQ.HELD_BY_PREDICATE, holder, when, "told_by", 100, "own", 0))


def _edge(p, n, seat=SEAT, since=0, until=None, matures=None):
    """An `oblige` edge of `p`'s: `until` at or after `matures` is a lapse; before it, a release; None, live."""
    term = None if matures is None else Term(matures, f"a{n}")
    p.tenures.append(Tenure(f"t{n}", p.id, seat, "oblige", since, until, term=term))


def _note(p, when):
    """The newest claim his ledger holds anchors the window (`recent_claims`)."""
    p.ledger.append(Claim(f"c_now_{when}", p.id, "x_news", "news", True, when, "own", 100, "own", 0))


def test_a_lapse_older_than_the_window_is_not_counted():
    w = P.tiny_world(); p = _person(w)
    _believes(p, SEAT, HOLDER)
    _edge(p, 1, since=0, until=2, matures=2)
    _note(p, 2 + WINDOW - 1)
    assert PQ.dues_unmet(p, HOLDER, WINDOW) == 1
    _note(p, 2 + WINDOW)
    assert PQ.dues_unmet(p, HOLDER, WINDOW) == 0


def test_a_renewed_tie_nets_the_lapse_before_it_and_two_lapses_with_one_renewal_count_one():
    w = P.tiny_world(); p = _person(w)
    _believes(p, SEAT, HOLDER)
    _edge(p, 1, since=0, until=2, matures=2)
    _note(p, 3)
    assert PQ.dues_unmet(p, HOLDER, WINDOW) == 1
    _edge(p, 2, since=2, until=None, matures=9)                    # sworn again, still live
    assert PQ.dues_unmet(p, HOLDER, WINDOW) == 0
    p.tenures[:] = []
    _edge(p, 3, since=0, until=1, matures=1)
    _edge(p, 4, since=1, until=2, matures=2)                       # two lapses
    _edge(p, 5, since=2, until=3, matures=9)                       # renewed, then released by his own act: nets one
    assert PQ.dues_unmet(p, HOLDER, WINDOW) == 1


def test_the_count_is_never_negative_and_never_above_his_termed_edges():
    w = P.tiny_world(); p = _person(w)
    _believes(p, SEAT, HOLDER)
    for n in range(3):
        _edge(p, 10 + n, since=n, until=None, matures=99)         # renewals with nothing to net
    _note(p, 3)
    assert PQ.dues_unmet(p, HOLDER, WINDOW) == 0
    p.tenures[:] = []
    for n in range(3):
        _edge(p, 20 + n, since=n, until=n + 1, matures=n + 1)
    assert PQ.dues_unmet(p, HOLDER, WINDOW) == 3                  # three lapses, no renewal among them: all three count, and never more than his edges


def test_no_belief_about_the_holder_reads_zero_and_a_release_is_no_lapse():
    w = P.tiny_world(); p = _person(w)
    _edge(p, 1, since=0, until=2, matures=2)
    _note(p, 3)
    assert PQ.dues_unmet(p, HOLDER, WINDOW) == 0                  # he knows no holder
    _believes(p, SEAT, HOLDER)
    assert PQ.dues_unmet(p, HOLDER, WINDOW) == 1
    p.tenures[:] = []
    _edge(p, 2, since=0, until=1, matures=5)                      # released before its term: his own act
    assert PQ.dues_unmet(p, HOLDER, WINDOW) == 0
    assert PQ.dues_unmet(p, "p_other", WINDOW) == 0                # blames only the man he believed held the seat


def test_the_regard_addend_is_the_valence_times_the_count_and_the_control_reads_nothing():
    w = P.tiny_world(); p = _person(w)
    _believes(p, SEAT, HOLDER)
    _edge(p, 1, since=0, until=2, matures=2)
    _note(p, 3)
    off = w.fixtures.sweep("dues_valence", 0.0)
    on = w.fixtures.sweep("dues_valence", 2.0)
    assert PQ.regard_parts(p, HOLDER, off).dues == 0.0
    assert PQ.regard_parts(p, HOLDER, on).dues == -2.0
    assert PQ.regard(p, HOLDER, off) - PQ.regard(p, HOLDER, on) == 2.0

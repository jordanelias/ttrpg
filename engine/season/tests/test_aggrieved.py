"""v14 B51.08 (R-4; ED-IN-0408): A GRIEVANCE FADES THROUGH THE ONE OWNER OF FADING. Lane: the season loop (the deed half of
`person_q.grievance_against`, `person_q.holds_dispute` and `person_q.belief_contradicts` on hand-built persons and ledgers).

With `Fixtures grievance_fades` on, a wrong nobody repeats is read at `state/ledgers.py::present_confidence` and so falls to 0, and a memory faded to
0 contradicts nothing; off, every claim reads as deposited (the control and the revert). B51.04 adds the aggrieved occasion to this file.
"""
from __future__ import annotations

from ..data.fixtures import DEFAULT_FIXTURES
from ..data.verbs import VERB_TABLE
from ..harness import probes as P
from ..queries import person_q
from ..queries.person_q import belief_contradicts, grievance_fade, holds_dispute
from ..state.carriers import Claim, Person, Site

_WRONGS = ("record.forged", "exchange.made", "transfer.made")     # the deed kinds `test_cr88_duty_of_office.py` plants (each scores against `doctrine`)
_ON, _OFF = DEFAULT_FIXTURES.sweep("grievance_fades", True), DEFAULT_FIXTURES.sweep("grievance_fades", False)


def _wronged() -> Person:
    """A person whose own ledger holds three distinct wrongs by `p_king`, each deposited at tick 0 at the full confidence and never repeated."""
    p = Person(id="p_judge", name="judge")
    p.pursuits = {"doctrine": 5}
    for n, kind in enumerate(_WRONGS):
        p.ledger.append(Claim(f"c_{n}", p.id, "p_king", kind, True, 0, "firsthand", DEFAULT_FIXTURES.get("confidence_default"), "own", 0))
    return p


def test_an_unrepeated_wrong_fades():
    """Read at each tick with no new deed: faded, the deeds half is non-increasing, falls at some tick, and is 0 once the deposit has decayed away
    (`confidence_default` over `claim_decay_per_season` seasons); stored, it never moves. The faded dispute (`holds_dispute`) ends with it."""
    p, full = _wronged(), DEFAULT_FIXTURES.get("confidence_default") // DEFAULT_FIXTURES.claim_decay()
    faded = [person_q.grievance_against(p, "p_king", _ON, tick).deeds for tick in range(full + 2)]
    stored = [person_q.grievance_against(p, "p_king", _OFF, tick).deeds for tick in range(full + 2)]
    checked = 0
    for a, b in zip(faded, faded[1:]):
        assert b <= a, faded
        checked += 1
    assert checked >= 3 and faded[0] > 0.0 and faded[-1] == 0.0 and min(faded[1:]) < faded[0], faded
    assert len(set(stored)) == 1 and stored[0] == faded[0], stored
    assert holds_dispute(p, "p_king", fade=grievance_fade(_ON, 0)) and not holds_dispute(p, "p_king", fade=grievance_fade(_ON, full))
    assert holds_dispute(p, "p_king", fade=grievance_fade(_OFF, full)), "the switch off reads the deposit"


def test_a_claim_at_present_confidence_zero_contradicts_nothing():
    """The second site, `belief_contradicts`: a refusing `present_at` read (the claim `test_fi01_graded_inquiries.py` plants) rules the `examine` out while
    he holds it; read at the tick its confidence has decayed to 0 it still rules it out with the switch off, and no longer with it on."""
    site, row, full = "site_b5108", VERB_TABLE["examine"], DEFAULT_FIXTURES.get("confidence_default") // DEFAULT_FIXTURES.claim_decay()
    w = P.tiny_world()
    w.sites[site] = Site(site, "S", "ruin", condition=500)
    p, ops, decay = w.persons["p_low"], {"site": site, "subject": site}, DEFAULT_FIXTURES.claim_decay()
    p.ledger.append(Claim("c_refused", p.id, site, f"present_at:{p.id}", False, 0, "firsthand", DEFAULT_FIXTURES.get("confidence_default"), "own", 0))
    assert belief_contradicts(p, row, site, ops, tick=1, decay=decay, fades=True), "a live memory still rules the act out"
    assert belief_contradicts(p, row, site, ops, tick=full, decay=decay, fades=False), "the control: read as deposited it rules it out"
    assert not belief_contradicts(p, row, site, ops, tick=full, decay=decay, fades=True)

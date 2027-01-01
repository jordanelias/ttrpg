"""v14 B51.08 (R-4; ED-IN-0408): A GRIEVANCE FADES THROUGH THE ONE OWNER OF FADING. Lane: the season loop (the deed half of
`person_q.grievance_against`, `person_q.holds_dispute` and `person_q.belief_contradicts` on hand-built persons and ledgers; B51.04's occasion on the scarce town `harness/scarce.py::governed` builds).

With `Fixtures grievance_fades` on, a wrong nobody repeats is read at `state/ledgers.py::present_confidence` and so falls to 0, and a memory faded to
0 contradicts nothing; off, every claim reads as deposited (the control and the revert).

B51.04 (J-4, J-5; R-1, R-3): the holder his own ledger says wronged him past `Fixtures aggrieved_threshold` is on a person's table as a matter to petition
(`world_q.aggrieved_at`, the `aggrieved` term of `questions_for`, the `occasion_answers` row `petition` answers); nobody is stamped by his subjects' grievance.
"""
from __future__ import annotations

from ..boot.realm import place_person, seed_seat_news
from ..data.fixtures import DEFAULT_FIXTURES
from ..data.verbs import VERB_TABLE
from ..decision import assemble
from ..decision.choose import occasion_of
from ..decision.options import opening_set
from ..harness import probes as P
from ..harness import scarce as S
import pytest

from ..queries import person_q, world_q
from ..queries.person_q import OwnStateReader, belief_contradicts, grievance_fade, holds_dispute
from ..queries.world_q import WorldReader
from ..state.carriers import Claim, Office, Person, Site, Tenure, interior_of
from .test_cr88_duty_of_office import _FACTIONS, _news, _seat, _seats
from ..data.rosters import HEAD_SEAT

_WRONGS = ("record.forged", "requisition.taken", "transfer.made")     # the deed kinds `test_cr88_duty_of_office.py` plants (each scores against `doctrine`)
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


def test_a_faded_wrong_ends_the_dispute_for_the_person_as_for_the_fold():
    """B51.08, the person-side `dispute` stem: `OwnStateReader` (what `opening_set` asks of the person forming, an interior at the barrier's tick) and the fold's
    `WorldReader` read one dispute from one ledger, faded or not. GAME-STATE, lane season loop. Falsifier: `OwnStateReader.read`'s `holds_dispute` call
    without `grievance_fade` reads True at the faded arm, where the fold reads False."""
    full, checked = DEFAULT_FIXTURES.get("confidence_default") // DEFAULT_FIXTURES.claim_decay(), 0
    for fx, held in ((_ON, False), (_OFF, True)):
        w = P.tiny_world(fx)
        p = w.persons["p_mid"]
        p.pursuits = {"doctrine": 5}
        for n, kind in enumerate(_WRONGS):
            p.ledger.append(Claim(f"c_at_{n}", p.id, p.id, kind, True, 0, "firsthand", fx.get("confidence_default"), "own", 0))     # it was done to him (part 11 §2 step 6: a challenge needs a wrong done to him or his)
            p.ledger.append(Claim(f"c_{n}", p.id, "p_king", kind, True, 0, "firsthand", fx.get("confidence_default"), "own", 0))
        stem = f"dispute:{p.id}"
        at0 = interior_of(p, 0, fx.claim_decay())
        assert OwnStateReader(at0, fx).read("p_king", stem) is True and WorldReader(w, p.id).read("p_king", stem) is True, "control failed -- the wrongs read live at tick 0"
        w.tick = full + 1
        person = OwnStateReader(interior_of(p, w.tick, fx.claim_decay()), fx).read("p_king", stem)
        assert person is WorldReader(w, p.id).read("p_king", stem) is held, (fx.get("grievance_fades"), person)
        checked += 1
    assert checked >= 2


def test_a_holder_of_a_shared_faction_is_aggrieved_only_past_the_betrayal_band():
    """B51.04's side gate, `person_q.aggrieved_toward`: a man who holds a seat of F and whose ledger names another holder of F needs `Fixtures betrayal_band`, not the caller's
    bar, to be aggrieved toward him; a holder of another faction is at the caller's bar. A bar of 0 is refused. GAME-STATE, lane season loop. Falsifier: the `betrayal_band`
    branch deleted, or `betrayal_band` None, reads the shared-faction holder at the bar and True."""
    f, g = _FACTIONS[:2]
    w = P.tiny_world()
    a = w.persons["p_mid"]
    a.pursuits = {"doctrine": 5}
    _seat(a, min(set(_seats(f)) - {HEAD_SEAT[f]}))
    _news(a, "p_low", HEAD_SEAT[f])         # a holder of F's head seat: the faction A shares by seat
    _news(a, "p_other", HEAD_SEAT[g])       # a holder of G's: a faction A holds no seat of
    for who in ("p_low", "p_other"):
        for n, kind in enumerate(_WRONGS[:2]):      # two wrongs read about 1.25, between the bar and the band (all three read 2.08, past it)
            a.ledger.append(Claim(f"c_{who}_{n}", a.id, who, kind, True, 0, "firsthand", DEFAULT_FIXTURES.get("confidence_default"), "own", 0))
    fx = DEFAULT_FIXTURES
    band = fx.get("betrayal_band")
    for who in ("p_low", "p_other"):
        deeds = person_q.grievance_against(a, who, fx, 0).deeds
        assert 1.0 <= deeds < band, (who, deeds, band)
    assert set(person_q.officers_named(a, person_q.office_factions(a))) == {"p_low"}, "control failed -- only the F holder is shared by seat"
    assert not person_q.aggrieved_toward(a, "p_low", 0.5, fx, 0), "a shared-faction holder is at the band, above his deeds"
    assert person_q.aggrieved_toward(a, "p_other", 0.5, fx, 0), "a holder of another faction is at the caller's bar"
    assert person_q.aggrieved_toward(a, "p_low", 0.5, fx.sweep("betrayal_band", None), 0), "the control: with no band the shared-faction holder is at the bar"
    with pytest.raises(ValueError):
        person_q.aggrieved_toward(a, "p_low", 0, fx, 0)


# ---- B51.04: a person's own grievance is an occasion ----------------------------------------------------------------------------------------------------------

LORD, LORD_SEAT = "p_lord", "off_realm_lord"


def _grieved_town(threshold, fades: bool = False):
    """`harness/scarce.py::governed`'s town (the populace under the reeve's seat, a far reeve whose seat does not reach it) with a lord whose seat is over the realm, so a
    petition against the reeve has a lord to be addressed to; each man told who holds the seats (`seed_seat_news`); the populace's own ledger holds three distinct wrongs by
    the reeve (the deed kinds `_WRONGS` names), deposited at the full confidence at tick 0."""
    fx = DEFAULT_FIXTURES.sweep("aggrieved_threshold", threshold).sweep("grievance_fades", fades)
    w = S.governed(0, fx)
    w.offices[LORD_SEAT] = Office(LORD_SEAT, "Lord of the Realm", "r_realm", ["issue"], faction=S.GOVERNING_FACTION)
    place_person(w, LORD, "the lord", S.FAR_HEARTH)
    w.add_tenure(Tenure(f"t_{LORD}_seat", LORD, LORD_SEAT, "hold", 0))
    seed_seat_news(w)
    p = w.persons[S.POPULACE]
    p.pursuits = {"doctrine": 5}
    for n, kind in enumerate(_WRONGS):
        p.ledger.append(Claim(f"c_wrong_{n}", p.id, S.REEVE, kind, True, 0, "firsthand", w.fixtures.get("confidence_default"), "own", 0))
    return w


def _aggrieved_ids(w, pid) -> set:
    """The ids `pid`'s question carries under the `aggrieved` name, as `Complaint`."""
    qs = world_q.questions_for(w, w.persons[pid])
    return {i for q in qs for i, name in q.occasions if name == "aggrieved"}


def test_only_the_aggrieved_carry_the_holder():
    """Sign, in both directions, over every person of the town: the persons carrying the `aggrieved` term are exactly those whose own ledger reads a holder over his home
    at `.deeds` of the bar or more (`grievance_against`, the reading the stamp is made of), and each carries that holder; with the bar `None` (the control) nobody does."""
    w, bar, checked, carrying = _grieved_town(1.0), 1.0, 0, 0
    assert person_q.grievance_against(w.persons[S.POPULACE], S.REEVE, w.fixtures, w.tick).deeds >= bar, "control failed -- the planted wrongs read below the bar"
    for pid, p in w.persons.items():
        here = person_q.containing_rung_of(p)
        over = {h for st in (world_q.seats_over(w, here) if here else ()) for h in person_q.holders_named(p.ledger, st)}
        owed = {h for h in over if h in w.persons and h != pid and person_q.grievance_against(p, h, w.fixtures, w.tick).deeds >= bar}
        got = _aggrieved_ids(w, pid)
        assert got == owed, (pid, got, owed)
        checked += 1
        carrying += bool(got)
    assert checked >= 4 and carrying >= 1 and S.REEVE in _aggrieved_ids(w, S.POPULACE) and S.FAR_REEVE not in _aggrieved_ids(w, S.POPULACE)
    off = _grieved_town(None)
    assert not any(_aggrieved_ids(off, pid) for pid in off.persons) and world_q.aggrieved_at(off, off.persons[S.POPULACE]) == ()


def test_the_holder_is_not_stamped_by_anothers_grievance():
    """The reeve's own questions are the same, object for object, whether or not the populace is aggrieved toward him: a holder reads nobody else's ledger (AX-2), so his
    subjects' grievance puts nothing on his table (`aggrieved_at` is asked of the aggrieved, never of the holder)."""
    off, on = _grieved_town(None), _grieved_town(1.0)
    assert _aggrieved_ids(on, S.POPULACE), "control failed -- the populace is not aggrieved at the bar"
    assert world_q.questions_for(on, on.persons[S.REEVE]) == world_q.questions_for(off, off.persons[S.REEVE])
    assert not _aggrieved_ids(on, S.REEVE) and world_q.aggrieved_at(on, on.persons[S.REEVE]) == ()


def test_the_aggrieved_occasion_forms_petition_on_the_holder():
    """The holder reaches the aggrieved person as `Complaint`, `petition`'s class, so `petition` forms on him, addressed to the lord (the one lord over the reeve, never the
    matter himself), and `occasion_of` names the occasion it answers at the row's own worth; no `conspire` or `evade / defy` candidate answers it; with the bar `None` no
    candidate answers an `aggrieved` occasion."""
    def petitions(w):
        p = w.persons[S.POPULACE]
        q = world_q.questions_for(w, p)[0]
        return q, [c for c in opening_set(p, assemble(p, q, 12), q, w.fixtures) if c.verb == "petition" and c.subject == S.REEVE]
    w = _grieved_town(1.0)
    q, formed = petitions(w)
    assert formed and {(c.operands or {}).get("to") for c in formed} == {LORD}, formed
    hit = occasion_of(w.persons[S.POPULACE], formed[0], q, w.fixtures)
    assert hit == (S.REEVE, "aggrieved", 2.0), hit
    others = [c for c in opening_set(w.persons[S.POPULACE], assemble(w.persons[S.POPULACE], q, 12), q, w.fixtures)
              if c.verb in ("conspire", "evade / defy") and occasion_of(w.persons[S.POPULACE], c, q, w.fixtures) is not None
              and occasion_of(w.persons[S.POPULACE], c, q, w.fixtures)[1] == "aggrieved"]
    assert not others, others
    off = _grieved_town(None)      # the control: a doer of a covert deed is a complaint already (`complaints_held`), so `petition` may form, but never as the answer to a grievance
    q0, formed0 = petitions(off)
    assert all((occasion_of(off.persons[S.POPULACE], c, q0, off.fixtures) or (None, None))[1] != "aggrieved" for c in formed0)


def test_a_faded_wrong_loses_the_occasion():
    """With `grievance_fades` on, the wrongs a person holds against the holder fade at `w.tick` (the stored `Person` is read at the world's tick, B51.08's rule), so the
    holder leaves the term once the deposit has decayed; with it off the same ledger at the same tick keeps him."""
    full = DEFAULT_FIXTURES.get("confidence_default") // DEFAULT_FIXTURES.claim_decay()
    for fades, kept in ((True, False), (False, True)):
        w = _grieved_town(1.0, fades)
        assert S.REEVE in _aggrieved_ids(w, S.POPULACE), "control failed -- the wrongs are read at the deposit"
        w.tick = full + 1
        assert (S.REEVE in _aggrieved_ids(w, S.POPULACE)) == kept

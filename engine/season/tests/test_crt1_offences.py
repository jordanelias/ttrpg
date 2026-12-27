"""v17 CRT-1: A CASE NAMES THE OFFENCE ITS CHARGE IS (`offences.yaml`, LAW-1's eleven rows), the part that stands alone. A deed no row lists opens no case unless the opener also holds a listed wrong
against the accused, which is then the charge; a death or a wound is charged only where the opener saw, or was told, that the accused did it. A charge that is no deed, or a confession, names no offence
and opens as before. Hand-built acts through the real fold. The sentence and the rows' other conditions are not asked (COURTS/4; the claim names too little).
"""
from __future__ import annotations

import pytest

from ..data import content
from ..data.matrix import WriteClass
from ..data.verbs import DEED_KINDS, VERB_TABLE
from ..decision.options import opening_set
from ..epistemic import Seen
from ..loop.driver import mint_token
from ..queries import person_q, world_q
from ..state.carriers import Claim, Question, Said, View
from ._seat_at_success import writ_at_success  # noqa: F401  (the fixture; its reason is in its module)
from .test_u7_remit import DUKE, PARTY, _fold, _kinds, _open, _world, _wronged

VICTIM = "p_other"
LISTED = {e for o in content.offences() for e in o.events}
UNLISTED = sorted(DEED_KINDS - LISTED - person_q.PAIRED_KINDS - {k for k in DEED_KINDS if k.startswith(person_q.CONFESSION_FAMILY)})[0]


def _case(kind, subject=PARTY, value=True, saw: str = ""):
    """One `open_case` on `PARTY`, charged `(subject, kind, value)`. `saw`: the opener holds the death or wound of `VICTIM` and a sighting of `saw` acting on them."""
    w, d = _world()
    if saw:
        duke = w.persons["p_high"]
        duke.ledger.append(Claim("c_deed", duke.id, VICTIM, kind, True, 0, "firsthand", 100, "own"))
        duke.ledger.append(Claim("c_seen", duke.id, VICTIM, "seen", Seen(stratum="contested_physical", who=saw), 0, "firsthand", 100, "own"))
    out = _fold(w, d, _open("oc", said=Said(subject, kind, value, 100, ())))
    files = [r for r in w.records.values() if r.kind == "case"]
    return _kinds(out), files, world_q.docketed(w, PARTY)


def _case_a_charge_names_the_offence_its_deed_is():
    for kind, offence in (("record.forged", "forgery"), ("cover.assumed", "false_identity"), ("site.ravaged", "laying_waste"), ("plot.laid", "conspiracy"), ("plot.joined", "conspiracy")):
        kinds, files, docket = _case(kind)
        assert kinds == ["case.opened"] and docket, (kind, kinds)
        assert [f.subject_matter["offence"] for f in files] == [offence], kind


def _case_a_deed_no_row_lists_opens_no_case():
    kinds, files, docket = _case(UNLISTED)
    assert kinds == ["case.refused"] and not files and not docket, (UNLISTED, kinds)


def test_a_death_or_a_wound_is_charged_only_on_a_hand_seen_behind_it():
    for kind, offence in (("person.died", "killing"), ("body.changed", "wounding")):
        for subject in (PARTY, VICTIM):             # the claim anchored on the doer, and the one anchored on the man it was done to
            kinds, files, _ = _case(kind, subject=subject, saw=PARTY)
            assert kinds == ["case.opened"] and [f.subject_matter["offence"] for f in files] == [offence], (kind, subject, kinds)
        for saw in ("", "p_king"):                  # CONTROLS: no hand seen (a death by illness), and another man's
            kinds, files, docket = _case(kind, subject=VICTIM, saw=saw)
            assert kinds == ["case.refused"] and not files and not docket, (kind, saw, kinds)


def test_an_unlisted_first_pick_does_not_hide_a_listed_wrong_he_holds():
    """A judge who watched a killing holds `fight.declared` beside it, and says that first. The case opens on the death he saw: the file's charge and offence are the listed wrong."""
    w, d = _world()
    duke = w.persons["p_high"]
    duke.ledger.append(Claim("c_fight", duke.id, PARTY, "fight.declared", True, 0, "firsthand", 100, "own"))
    duke.ledger.append(Claim("c_deed", duke.id, VICTIM, "person.died", True, 0, "firsthand", 100, "own"))
    duke.ledger.append(Claim("c_seen", duke.id, VICTIM, "seen", Seen(stratum="contested_physical", who=PARTY), 0, "firsthand", 100, "own"))
    assert _kinds(_fold(w, d, _open("oc", said=Said(PARTY, "fight.declared", True, 100, ())))) == ["case.opened"]
    file, = [r for r in w.records.values() if r.kind == "case"]
    assert (file.subject_matter["offence"], file.subject_matter["charge"]["predicate"]) == ("killing", "person.died")


def test_the_accuseds_own_death_is_not_filed_as_their_killing():
    """The accused has also killed: a charge that names the accused's own death is not admitted on the strength of that, and the file's charge is the death they caused."""
    kinds, files, _ = _case("person.died", subject=PARTY, saw=PARTY)
    assert kinds == ["case.opened"], kinds
    assert [(f.subject_matter["offence"], f.subject_matter["charge"]["subject"]) for f in files] == [("killing", VICTIM)]


def _case_a_charge_that_is_no_deed_names_no_offence():
    for kind, value in (("exists:Person", 1), ("confession.made", True)):
        kinds, files, _ = _case(kind, value=value)
        assert kinds == ["case.opened"] and [f.subject_matter["offence"] for f in files] == [None], (kind, kinds)


def test_the_offence_charged_is_the_one_the_deed_is():
    """A case names the offence of a listed deed, none for a non-deed, and does not open on an unlisted deed."""
    failures = []
    try:
        _case_a_charge_names_the_offence_its_deed_is()
    except (AssertionError, pytest.fail.Exception) as e:
        failures.append(("a_charge_names_the_offence_its_deed_is", str(e)))
    try:
        _case_a_deed_no_row_lists_opens_no_case()
    except (AssertionError, pytest.fail.Exception) as e:
        failures.append(("a_deed_no_row_lists_opens_no_case", str(e)))
    try:
        _case_a_charge_that_is_no_deed_names_no_offence()
    except (AssertionError, pytest.fail.Exception) as e:
        failures.append(("a_charge_that_is_no_deed_names_no_offence", str(e)))
    assert not failures, failures


@pytest.mark.usefixtures("writ_at_success")
def test_resisting_an_arrest_is_charged_on_the_one_who_resisted():
    """A failed arrest writes nothing, so its claim is about the act's subject, the one who resisted (`epistemic.claim_subjects`), and never the officer. Folded and witnessed for real: whoever saw it can
    charge the prisoner with `resisting_arrest`, and no ledger holds the claim about the officer. FALSIFIER: the tree before, which refused every charge on it."""
    from . import test_in12_arrest as ARR
    checked = 0
    for i in range(20):
        w, d = ARR._world()
        ARR._warrant_to_watchman(w, d)
        out = ARR._fold(w, d, ARR._act(f"ar{i}", "arrest", ARR.WATCHMAN, ARR.WATCH, subject=ARR.PRISONER))
        if ARR._kinds(out) != ["arrest.resisted"]:
            continue
        d.witness(mint_token(w, WriteClass.INTERIOR), out)
        saw = [p for p in w.persons.values() if any(c.predicate == "arrest.resisted" for c in p.ledger)]
        assert saw and {c.subject for p in saw for c in p.ledger if c.predicate == "arrest.resisted"} == {ARR.PRISONER}
        for p in saw:
            assert person_q.charge_offence(p.ledger, ARR.PRISONER, Said(ARR.PRISONER, "arrest.resisted", True, 100, ())) == (True, "resisting_arrest"), p.id
        checked += 1
    assert checked >= 3, checked


def test_a_captive_is_not_tried_for_their_own_capture():
    """`person.captured` is claimed about the captive as well as the captor. After a real capture, everyone who saw whose hand it was can charge the captor with unlawful holding and cannot charge the captive
    (before this, both were chargeable); where nobody bled, too, though the captor's own sighting then lies on the custody seat and not on the captive. CONTROL: with the sightings forgotten, nobody is charged."""
    from . import test_cp_t03_09_capture as CAP
    charge = lambda ledger, who: person_q.charge_offence(ledger, who, Said(who, "person.captured", True, 100, ()))
    fought = CAP._yielding_scene()
    w, d = CAP._world()
    act = CAP._capture("clean")
    w.acts.append(act)
    clean = CAP._fold_at(w, d, act, "Untouched", CAP._scene(surrender=dict(by=CAP.CAPTIVE, turn=1, accepted=True)))
    assert CAP._kinds(clean) == ["person.captured"], CAP._kinds(clean)
    d.act_of.update({e.id: act for e in clean})          # RESOLVE's own bookkeeping, which a fold by hand skips: whose act a witness sees
    for w, d, out in (fought, (w, d, clean)):
        d.witness(mint_token(w, WriteClass.INTERIOR), out)
        saw = [p for p in w.persons.values() if any(c.predicate == "person.captured" for c in p.ledger)]
        assert len(saw) >= 2, [p.id for p in saw]
        for p in saw:
            assert charge(p.ledger, CAP.ACTOR) == (True, "unlawful_holding") and charge(p.ledger, CAP.CAPTIVE) == (False, None), p.id
            assert charge([c for c in p.ledger if c.predicate != "seen"], CAP.ACTOR) == (False, None), p.id
            at = next(c for c in p.ledger if c.predicate == "person.captured")
            for hand in (CAP.CAPTIVE, "p_other"):      # somebody struck the captor in the same lap: the captive, who is still no captor, or a third man, whose blow changes nothing
                struck = [*p.ledger, Claim("c_blow", p.id, CAP.ACTOR, "seen", Seen(stratum="contested_physical", who=hand), at.when, "firsthand", 100, "own", at.lap)]
                assert charge(struck, CAP.CAPTIVE) == (False, None), (p.id, hand)
                assert hand == CAP.CAPTIVE or charge(struck, CAP.ACTOR) == (True, "unlawful_holding"), (p.id, hand)


def test_a_captor_found_out_in_two_searches_can_be_charged():
    """A first search shows a capture and not the hand; a better one names the captor and deposits only what the finder lacked, so the captor's claim lands in a later pass than the captive's.
    The captor can then be charged and the captive cannot. CONTROL: after the first search nobody can."""
    from . import test_cp_t03_09_capture as CAP
    from ..data.rosters import FINDING_TERMS
    charge = lambda ledger, who: person_q.charge_offence(ledger, who, Said(who, "person.captured", True, 100, ()))
    w, d, out = CAP._yielding_scene()
    taken, p = next(e for e in out if e.kind == "person.captured"), w.persons["p_other"]
    for lap, day, band, charged in ((0, 5, "Partial", (False, None)), (1, 25, "Success", (True, "unlawful_holding"))):       # a claim holds the day of the search that found it (v17 M.C)
        d.lap = lap
        search = CAP._run(w, d, CAP.Act(id=f"look{lap}", actor=p.id, verb="surveil", payload={"subject": "Hh"}))
        for e in search:
            e.day = day
        d.findings.clear()
        d.findings[search[0].id] = ((taken.id, FINDING_TERMS[band]),)
        d.witness(mint_token(w, WriteClass.INTERIOR), search)
        assert charge(p.ledger, CAP.ACTOR) == charged and charge(p.ledger, CAP.CAPTIVE) == (False, None), band
    assert {(c.subject, c.lap) for c in p.ledger if c.predicate == "person.captured"} >= {(CAP.CAPTIVE, 5), (CAP.ACTOR, 25)}


def test_a_judge_is_offered_a_case_only_on_a_wrong_the_fold_will_try():
    """Formation asks what the fold asks (`charge_offence`, on the judge's own ledger). He holds a grievance over a won field, which no row lists: no `open_case` is formed (before this, one was, and the
    fold refused it, `case.refused`). CONTROL: holding an older forgery too, the case forms and charges the forgery, not the newer unlisted deed."""
    w, _ = _world()
    duke = w.persons[DUKE]
    q = Question("q_self", "claim_landed", (PARTY,), PARTY, classes=((PARTY, VERB_TABLE["open_case"].referent_class),))
    formed = lambda: [c.operands["said"].predicate for c in opening_set(duke, View(DUKE, [], w.fixtures.get("view_k"), q), q, w.fixtures) if c.verb == "open_case"]
    _wronged(w, DUKE, PARTY)
    duke.ledger[:] = [c for c in duke.ledger if c.predicate != "record.forged"]
    duke.ledger.append(Claim("c_field", DUKE, PARTY, "field.won", True, 1, "firsthand", 100, "own"))
    assert person_q.holds_dispute(duke, PARTY) and "field.won" not in LISTED, "fixture: the grievance is over an unlisted deed"
    assert formed() == []
    _wronged(w, DUKE, PARTY)
    assert formed() == ["record.forged"]

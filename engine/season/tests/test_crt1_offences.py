"""v17 CRT-1: A CASE NAMES THE OFFENCE ITS CHARGE IS (`offences.yaml`, LAW-1's eleven rows), the part that stands alone. A deed no row lists opens no case unless the opener also holds a listed wrong
against the accused, which is then the charge; a death or a wound is charged only where the opener saw, or was told, that the accused did it. A charge that is no deed, or a confession, names no offence
and opens as before. Hand-built acts through the real fold. The sentence and the rows' other conditions are not asked (COURTS/4; the claim names too little).
"""
from __future__ import annotations

from ..data import content
from ..data.verbs import DEED_KINDS, VERB_TABLE
from ..decision.options import opening_set
from ..epistemic import Seen
from ..queries import person_q, world_q
from ..state.carriers import Claim, Question, Said, View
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


def test_a_charge_names_the_offence_its_deed_is():
    for kind, offence in (("record.forged", "forgery"), ("cover.assumed", "false_identity"), ("site.ravaged", "laying_waste")):
        kinds, files, docket = _case(kind)
        assert kinds == ["case.opened"] and docket, (kind, kinds)
        assert [f.subject_matter["offence"] for f in files] == [offence], kind


def test_a_deed_no_row_lists_opens_no_case():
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


def test_a_charge_that_is_no_deed_names_no_offence():
    for kind, value in (("exists:Person", 1), ("confession.made", True)):
        kinds, files, _ = _case(kind, value=value)
        assert kinds == ["case.opened"] and [f.subject_matter["offence"] for f in files] == [None], (kind, kinds)


def test_the_officer_is_not_tried_for_resisting_the_arrest_he_made():
    """`arrest.resisted` is claimed about the officer who tried the arrest; the offender is the man who resisted. A charge on it against the officer opens no case
    (before this, it opened one as `resisting_arrest`). CONTROL: a listed wrong the opener also holds against him is charged instead."""
    kinds, files, docket = _case("arrest.resisted")
    assert kinds == ["case.refused"] and not files and not docket, kinds
    w, d = _world()
    w.persons["p_high"].ledger.append(Claim("c_forged", "p_high", PARTY, "record.forged", True, 0, "firsthand", 100, "own"))
    assert _kinds(_fold(w, d, _open("oc", said=Said(PARTY, "arrest.resisted", True, 100, ())))) == ["case.opened"]
    file, = [r for r in w.records.values() if r.kind == "case"]
    assert file.subject_matter["offence"] == "forgery", file.subject_matter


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

"""v17 CRT-1: A CASE NAMES THE OFFENCE ITS CHARGE IS (`offences.yaml`, LAW-1's eleven rows), the part that stands alone. A charge that is a deed no row lists is refused, and so is a deed
a paired deed (a death, a wound) the opener did not see the accused do. A charge that is no deed, or a confession, names no offence and opens as before. Hand-built acts through the real fold.
The sentence and the rows' conditions are not asked yet (COURTS/4; the conditions need a reading nothing supplies).
"""
from __future__ import annotations

from ..data import content
from ..data.verbs import DEED_KINDS
from ..epistemic import Seen
from ..queries import person_q, world_q
from ..state.carriers import Claim, Said
from .test_u7_remit import PARTY, _fold, _kinds, _open, _world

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


def test_a_charge_that_is_no_deed_names_no_offence():
    for kind, value in (("exists:Person", 1), ("confession.made", True)):
        kinds, files, _ = _case(kind, value=value)
        assert kinds == ["case.opened"] and [f.subject_matter["offence"] for f in files] == [None], (kind, kinds)

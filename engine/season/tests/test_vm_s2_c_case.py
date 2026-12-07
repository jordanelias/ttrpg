"""v12 B25.09 (`14_VERBS_SOCIAL2_C_case_question_confession` §1): THE CASE FILE CARRIES THE CHARGE.

Lane: the season loop's governance acts (game-state: each test observes the case file `open_case` mints and the act that minted it).

  * `test_every_case_file_carries_its_openers_charge` -- the gate's §1 line: a case file an act with a `said` opened has `charge` equal to a claim its OPENER held at
    the act (his own ledger, by `person_q.said_of`), `terms` the matter and `arrangement` the one the act named (`None` for a computed case); on the hearing world
    (`governance_spine.build_hearing`, played a season, a handful of seeds) and on a hand-built seat where the claim is held and where it is another's;
  * `test_an_opener_with_no_claim_on_the_party_opens_no_case` -- the falsifier: the opener's own ledger is the only one read, so a claim held by someone else gives
    him nothing to charge and `open_case` refuses (`case.refused`, the `charge` key) and mints nothing;

The realm readings (the hash, `aperture`'s counts) are commit-body readings, never assertions here.
"""
from __future__ import annotations

from ..harness import scenarios
from ..queries import person_q
from ..state.attribution import causing_act
from ..state.carriers import Claim, Said
from .test_u7_remit import DUKE, PARTY, _fold, _kinds, _open, _world

HEARING_SEEDS = range(3)


def _case_events(w):
    """`(case file Record, the Event that minted it, the act that caused it)` for every `case.opened` Event in the log."""
    out = []
    for e in w.log:
        if e.kind != "case.opened":
            continue
        (rid,) = [c.subject for c in e.changes if str(c.subject).startswith("rec:") or c.subject in w.records]
        out.append((w.records[rid], e, causing_act(w, e)))
    return out


def _held(w, who, said):
    """Does `who` hold a claim equal to `said` (subject, predicate, value)?"""
    return any((c.subject, c.predicate, c.value) == (said["subject"], said["predicate"], said["value"]) for c in w.persons[who].ledger)


def test_every_case_file_carries_its_openers_charge():
    # (1) hand-built: the Duke holds a claim on the party (`_world` seeds it), says it, and the file carries it.
    w, d = _world()
    said = person_q.said_of(w.persons[DUKE].ledger, PARTY, w.fixtures, w.persons[DUKE])
    assert isinstance(said, Said), "control: the Duke holds a claim on the party"
    assert _kinds(_fold(w, d, _open("oc", said=said, subject=PARTY))) == ["case.opened"]
    file = w.records["rec:oc"]
    assert file.kind == "case"
    assert file.subject_matter == {"terms": PARTY, "charge": said._asdict(), "arrangement": None}, file.subject_matter
    assert _held(w, DUKE, file.subject_matter["charge"]), "the charge is a claim the opener holds"
    # `ABOUT_KEYS` reads what a case file is about from its `terms` (the one owner of "what a document is about")
    assert person_q.ABOUT_KEYS["case"] == "terms"
    # (2) the hearing world, computed play: every case file an act with a `said` opened carries a charge its opener held.
    checked = computed = 0
    for seed in HEARING_SEEDS:
        w = scenarios.run("hearing", seed, 1)["world"]
        for rec, e, act in _case_events(w):
            sm = rec.subject_matter
            assert rec.kind == "case" and set(sm) == {"terms", "charge", "arrangement"}, (seed, rec.id, sm)
            said = act.payload.get("said")
            assert sm["terms"] == act.payload["subject"]
            if said is None:                   # a hand-built opening (the hearing's premise) says nothing
                assert sm["charge"] is None, (seed, rec.id, sm)
                continue
            computed += 1
            assert sm["charge"] == said._asdict(), (seed, rec.id)
            assert sm["charge"]["subject"] == sm["terms"], "the charge is a claim about the party"
            assert _held(w, act.actor, sm["charge"]), (seed, rec.id, "the opener held no such claim")
            checked += 1
    assert checked >= 1 and checked == computed, (checked, computed)


def test_an_opener_with_no_claim_on_the_party_opens_no_case():
    w, d = _world()
    w.persons[DUKE].ledger[:] = [c for c in w.persons[DUKE].ledger if c.subject != PARTY]
    other = next(p for p in w.persons if p != DUKE)
    w.persons[other].ledger.append(Claim("c_other_knows", other, PARTY, "exists:Person", 1, 0, "firsthand", 100, "own"))
    assert person_q.said_of(w.persons[DUKE].ledger, PARTY, w.fixtures, w.persons[DUKE]) is None, "control: the Duke holds nothing on the party"
    out = _fold(w, d, _open("oc", subject=PARTY))
    assert _kinds(out) == ["case.refused"], _kinds(out)
    assert "rec:oc" not in w.records and not [i for i in w.docket if i["matter"] == PARTY]


"""v9 IN-09 (`19b`, U7-disp; H-203, DECISION 2026-10-13 [ASSUMPTION; medium; Jordan to correct]) --
`comply`, `evade / defy` and `construe`, the three acts that answer a dispensation, typed on THE HELD
WRIT (J-2 arm A, one `evade / defy` row) and formed only on a writ the person holds. `evade / defy` and
`construe` were typed beside `comply` at v9, REVERTED to their base rows (each executed 0 times through
the real chooser; H-203's IN-09 OUTCOME and AMENDED, checkpoints `a1c83e62`, `60073e75`), and RESTORED
at v10 REM-2B as a declared mover, with no realm execution required (P9).

The cell, all three: `existence` of `subject` kind `dispensation` + `own_ledger` of `subject` (ED-FA-0059 adds
`awaiting`: addressed to the actor and unanswered by him; all three also `stage_open`).
(`construe` does NOT carry the checkpoint's third conjunct, `relation` `held_by`: on the current loader a
`Record` row asking `held_by` is a HOLDING row, `data/verbs.py::HOLDING_RECORD_KINDS`, which would stamp
every holder's dispensation for every `Record` row -- (5)'s custodian test is its control.) Formation:
`queries/world_q.py::writs_addressed` stamps the dispensations on a person's live `hold` edges that NAME HIM
onto the question he answers as `Record` (IN-53 D1's partition), and the three rows declare
`referent_class: Record` + `referent_named: true` (IN-10 (a)'s column), so a Candidate forms only on a
held writ his own ledger names.

  (1) THE ROWS: typed, resolvable, emission-only (no effect the fold would never call);
  (2) THE CARRIED FALSIFIER, through the real fold: `comply` (and `evade / defy`) for a person whose
      ledger holds no claim of the terms -> `compliance.impossible`; `construe` likewise ->
      `construal.impossible`; the control, his content claim in hand -> executed;
  (3) a claim on a person, or on a text, answers no writ (the `existence` conjunct);
  (4) the cell does not ask for the writ in hand: the addressee who has its terms and does not hold it is admitted
      by the fold (formation (5) is what offers it to the holder alone in computed play);
  (5) FORMATION: `writs_addressed`/`questions_for` stamp a held writ and nothing else; the three form on it
      only once his ledger names it; a witness or a custodian who is not its addressee is offered none;
      with no writ held the questions are unchanged (the control);
  (6) THE CROWD-OUT CONTROL AT FORMATION (`test_in53v_a_the_partition_moves_no_other_rows_formations`'
      form): every row declaring no `referent_class:` forms exactly what the question forms stripped
      (a `terms_sourced` verb, IN-12 step 7, forms that and may add the held writ's terms);
  (7) RETIRED 2026-10-13 (the session user's "Relax exit rules"; plan §0.5), and not re-asked at v10
      REM-2B (P9): the realm falsifier and exit on `build_realm(0)` at 4 seasons, each non-vacuous only
      when seed 0's trajectory held an attempt; (2) and (5) prove the held-writ and own-ledger
      conditions on built worlds. The restore's realm reading is `aperture 1 s` / `aperture 4 0`.

MUTATIONS, run at the build on the unit tests (the realm half not re-run under them): `writs_addressed`
returning `()` reddens (5) twice and (6); the `own_ledger` conjunct deleted from `comply` reddens (2);
`referent_named` dropped reddens (1) and (5)'s 'not before his ledger names it'. Run again at v10 REM-2B
for the two restored rows (the commit body).
"""
import dataclasses

import pytest

from engine.season.data.matrix import Step, WriteClass
from engine.season.data.rosters import RECORD_CONTENT, collection_class
from engine.season.data.verbs import (
    HOLDING_RECORD_KINDS, RECORD_REFERENT_KINDS, TERMS_SOURCED, VERB_TABLE, _asks_subject_held,
    _record_subkinds_answered,
)
from engine.season.harness import probes as P
from engine.season.loop.driver import SeasonDriver, mint_token, resolvable_verbs
from engine.season.loop.effects import EFFECTS
from engine.season.loop.witness import content_value
from engine.season.queries import world_q
from engine.season.queries.world_q import hold_force
from engine.season.seam.contest import Resolution
from engine.season.state.carriers import Act, Claim, Proposition

from .test_in53_vacancy_need import _formed, _sig

THREE = ("comply", "evade / defy", "construe")
EMITS = {"comply": "compliance.given", "evade / defy": "compliance.withheld",
         "construe": "terms.construed"}         # B25.16: the Success band's kind (was `terms.distorted`, which moved to Partial)
REFUSAL = {"comply": "compliance.impossible", "evade / defy": "compliance.impossible",
           "construe": "construal.impossible"}
HOLDER, OTHER = "p_low", "p_mid"                  # `tiny_world`: both in Hh
WRIT = "rec_writ"
_CONTENT = RECORD_CONTENT["predicate"]
TERMS = {"terms": OTHER, "to": [HOLDER], "at": None, "force": None}
#: B25.16 (S2B §2): `construe` is drawn and forms only where its reader reads the writ's terms otherwise (`reads_otherwise`), so ITS writ's `terms` name a
#: Proposition (this one, on the seam's condition) and its reader holds another value of that cell (`_reads_otherwise`); `_fold` plants its band at Success.
#: The other two answer any terms, and keep `TERMS`.
READING = ("prop:in09_terms", "site_seam", "condition", 12)


def _with_writ(kind="dispensation", terms=OTHER):
    """`tiny_world` at a RESOLVE barrier, `HOLDER` holding a Record of `kind` minted through the real
    fold (`create_record` declaring the kind: the one mint `issue` shares). No claim on it is in
    anyone's ledger yet -- WITNESS has not run."""
    w = P.tiny_world()
    d = SeasonDriver(w)
    d.matter(mint_token(w, WriteClass.MATTER), [])
    w.step = Step.RESOLVE
    sm = {**TERMS, "terms": terms} if kind == "dispensation" else None
    out = d._fold(w, mint_token(w, WriteClass.ACTS),
                  Act(id="mk", actor=HOLDER, verb="create_record",
                      payload={"record": WRIT, "kind": kind, "subject_matter": sm}))
    assert [e.kind for e in out] == ["record.created"], [e.kind for e in out]
    assert w.records[WRIT].kind == kind
    assert hold_force(w, WRIT).subject == HOLDER, "fixture: the maker does not hold the writ"
    return w, d


def _claim(w, pid, subject, predicate, value, cid):
    w.persons[pid].ledger.append(
        Claim(cid, pid, subject, predicate, value, w.tick, "firsthand", 100, "own"))


def _read_terms(w, pid):
    """The `content:dispensation` claim -- the deposit WITNESS makes for a new holder."""
    _claim(w, pid, WRIT, f"{_CONTENT}:dispensation", content_value(w.records[WRIT].subject_matter),
           f"c_terms_{pid}")


def _writ_for(verb):
    """`_with_writ()`, and for `construe` (B25.16) the writ whose terms name `READING`'s Proposition."""
    if verb != "construe":
        return _with_writ()
    w, d = _with_writ(terms=READING[0])
    w.propositions[READING[0]] = Proposition(READING[0], "HOLDS", *READING[1:], 0)
    return w, d


def _reads_otherwise(w, verb, pid):
    """B25.16: for `construe`, `pid`'s own other value of the terms' cell (what he would construe them to); nothing for the other two."""
    if verb == "construe":
        _claim(w, pid, READING[1], READING[2], READING[3] - 9, f"c_read_{pid}")


def _fold(w, d, actor, verb, subject, key):
    # B25.16: a contested row (`construe`) is folded at a PLANTED Success, the fold's question here, not the draw's (`test_vm_s2_b_word.py` reads the draw)
    res = Resolution("Success", {}) if VERB_TABLE[verb].contests else None
    return [e.kind for e in d._fold(w, mint_token(w, WriteClass.ACTS),
                                    Act(id=key, actor=actor, verb=verb,
                                        payload={"subject": subject}), res)]


# (1) ----------------------------------------------------------------------------------------------

def test_in09_each_row_is_typed_resolvable_classed_and_emission_only():
    cases = THREE
    assert len(cases) >= 3, cases

    def check(verb):
        row = VERB_TABLE[verb]
        assert row.requires_typed is not None, f"{verb}: the cell is still untyped"
        assert not row.requires_decline_note, f"{verb}: a stale `requires_decline_note:`"
        assert verb in resolvable_verbs(), f"{verb}: the fold still cannot carry it"
        # B21.57 (A-24): `comply` writes -- the man's own legs, when the writ it answers names a place (`_eff_comply`) -- and emits
        # `travel.ordered` beside its answer; B25.16 (S2B §2): `construe` writes the reader's own reading (`_eff_construe`, a Proposition) at the bands
        # where it takes; `evade / defy` stays emission-only, with no effect the fold never calls.
        if verb == "comply":
            assert row.writes == ("Person.under_way", "Tenure.until", "Tenure.since") and verb in EFFECTS
        elif verb == "construe":
            assert row.writes == ("Proposition.exists",) and verb in EFFECTS
        else:
            assert row.writes == (), f"{verb}: declares writes {row.writes} -- not emission-only"
            assert verb not in EFFECTS, f"{verb}: an effect the fold never calls (`ID-13`)"
        assert (row.referent_class, row.referent_named) == ("Record.dispensation", True)      # B25.15: the qualified class, the kind its cell asks
        # B10.24: `evade / defy` and `construe` also declare `scruple.overridden` (the refusable rows, kept only where the fold finds the act's scruple overridden)
        # v17 M.D5: `comply` also declares `compliance.deferred`, word that the order waits, which is no answer
        assert ("compliance.deferred" in row.emits) == (verb == "comply")
        emitted = tuple(k for k in row.emits if k not in ("scruple.overridden", "travel.ordered", "compliance.deferred", "terms.declined"))      # v19 DECLINE: the same row's answer to an offer of terms
        # B25.16: `construe` emits by band (S2B §2), so its kinds are the band union, the Success band's (`EMITS`) first
        want = (EMITS[verb],) if verb != "construe" else (EMITS[verb], "construal.credited", "terms.distorted", "construal.failed")
        assert (emitted, row.emits_on_refusal) == (want, (REFUSAL[verb],))

    failures = []
    for case in cases:
        try:
            check(case)
        except (AssertionError, pytest.fail.Exception) as exc:
            failures.append(f"{case!r}: {exc}")
    assert not failures, failures


def test_in09_the_record_class_is_declared_by_the_three_alone_and_answers_dispensations():
    # RE-RECORDED AT v10 REM-25 (B10-05): `carry`, `found` and `build` declare `Record` too, so the rows
    # declaring it were `{comply}` and are `{comply, carry, found, build}`. WHAT THIS TEST MEANT -- the
    # writ occasion is `comply`'s alone, and `RECORD_REFERENT_KINDS` (the kinds `writs_addressed` stamps, with its
    # addressee test) is `dispensation` alone -- is asserted on the rows whose cell asks no `held_by` of
    # `subject` (the three others ask it: their kinds are `HOLDING_RECORD_KINDS`, a separate set stamped by
    # `records_held_for_holding_rows`; `test_referent_class_stamps.py::test_rem25_the_two_record_terms_...`).
    # RE-RECORDED AT v10 REM-2C (B10-05; control: the CP-T05-04 tree `ea6f1dba`): `research` declares `Record`
    # too, so the rows were `{comply, carry, found, build}` and are those plus `research`, and the rows asking
    # no `held_by` were `{comply}` and are `{comply, research}`. The meaning stands and is asserted directly:
    # `research` asks `existence` of the collection itself (any document) and names NO sub-kind
    # (`data/verbs.py::_record_subkinds_answered`), so the writ occasion is still `comply`'s alone --
    # `RECORD_REFERENT_KINDS` is `dispensation` alone on both trees.
    # RE-RECORDED AT v10 REM-2B (restoring v9 IN-09's two rows): `evade / defy` and `construe` declare `Record`
    # beside `comply`, on `comply`'s cell, so the rows declaring it were `{comply, carry, found, build,
    # research}` and are those plus the two; the rows asking no `held_by` were `{comply, research}` and are
    # `{comply, evade / defy, construe, research}`; the rows answering a writ kind were `{comply}` and are the
    # three. The meaning stands and is asserted directly: the writ occasion is the three's alone
    # (`RECORD_REFERENT_KINDS` is `dispensation` alone), `HOLDING_RECORD_KINDS` holds no writ kind (a
    # `held_by` conjunct on `construe` would put `dispensation` in it: the checkpoint's third conjunct, not
    # ported -- `test_in09_a_custodian_who_is_not_the_addressee_is_offered_none_of_the_three`).
    # RE-RECORDED AT v10 PC-10b (B10-11; control: the CP-T03-09 tree `95f58adb`): `accept` declares `Record` on a
    # `challenge` (no `held_by`), so the rows asking no `held_by` gain it, and `RECORD_REFERENT_KINDS` gains `challenge`,
    # answered by `accept` ALONE -- the writ occasion (`dispensation`) is still the three's.
    # RE-RECORDED AT v12 B25.15 (S2A edit 2): the rows declare `Record.<kind>` (and `research` the bare class), so the rows are read by the collection they qualify; the meaning stands
    # (`_record_subkinds_answered` reads the qualifier, and `RECORD_REFERENT_KINDS` is `dispensation` and `challenge` as before).
    record_rows = {v for v, r in VERB_TABLE.items() if collection_class(r.referent_class) == "Record"}
    ARMY = {"recruit", "discharge_troops", "form_unit", "assign_troops", "disband_unit", "order_unit"}      # B22.21, B22.26: `Record.army` rows (referent_class), the army's seven are task rows on `command`
    assert record_rows == {*THREE, "carry", "found", "build", "research", "accept", *ARMY}
    assert {v for v in record_rows if not _asks_subject_held(VERB_TABLE[v])} == {*THREE, "research", "accept"}   # the army rows ask `held_by` of the commander
    assert {v for v in record_rows if "dispensation" in _record_subkinds_answered(VERB_TABLE[v])} == set(THREE)
    assert {v for v in record_rows if "challenge" in _record_subkinds_answered(VERB_TABLE[v])} == {"accept"}
    assert not _record_subkinds_answered(VERB_TABLE["research"])
    assert RECORD_REFERENT_KINDS == frozenset({"dispensation", "challenge"})
    assert not HOLDING_RECORD_KINDS & RECORD_REFERENT_KINDS, "a writ kind is stamped by a holding row too"


def test_in09_the_loader_refuses_a_record_row_naming_no_record_kind(monkeypatch):
    """Batch B-I close, layer-conformance (A7): a `referent_class: Record` row whose cell names no
    `existence` kind of `subject` that `rosters.yaml: record_kinds` holds would leave
    `RECORD_REFERENT_KINDS` without its kind, so `writs_addressed` stamps nothing for it and the row never
    forms -- a declared row read by nothing (`04` §A.1, ID-13). Planted on each of the three; the
    shipped rows are the control (they load, above)."""
    rows = [
        ({"form": "own_ledger", "of": "subject"}, "names no `existence` kind"),    # no existence clause
        ("none", "names no `existence` kind"),                                    # untyped: no cell at all
        ({"all": [{"form": "existence", "of": "subject", "kind": "Office"},       # a kind no Record has
                  {"form": "own_ledger", "of": "subject"}]}, r"names \['Office'\] `existence`"),
    ]
    cases = [(verb, *row) for verb in THREE for row in rows]
    assert len(cases) >= 9, cases

    def check(verb, cell, match, monkeypatch):
        from engine.season.data import verbs as _verbs
        from .test_in53_vacancy_need import _planted
        _planted(monkeypatch, verb, "requires_typed", cell)
        with pytest.raises(SystemExit, match=match):
            _verbs._load_verb_table()

    failures = []
    for case in cases:
        try:
            with monkeypatch.context() as m:
                check(*case, m)
        except (AssertionError, pytest.fail.Exception) as exc:
            failures.append(f"{case!r}: {exc}")
    assert not failures, failures


# (2) THE CARRIED FALSIFIER -------------------------------------------------------------------------

def test_in09_falsifier_no_claim_of_the_terms_refuses_and_holding_one_admits():
    """*A row evaluable for a person whose ledger holds no claim of the terms -> fail*. The actor
    holds the writ and it IS a dispensation, so the one conjunct left to refuse is the ledger's."""
    cases = THREE
    assert len(cases) >= 3, cases

    def check(verb):
        w, d = _writ_for(verb)
        _reads_otherwise(w, verb, HOLDER)
        assert not [c for c in w.persons[HOLDER].ledger if c.subject == WRIT], "fixture: a claim held"
        assert _fold(w, d, HOLDER, verb, WRIT, "a1") == [REFUSAL[verb]], (
            f"`{verb}` admitted for a person whose ledger holds no claim of the terms")
        _read_terms(w, HOLDER)
        assert _fold(w, d, HOLDER, verb, WRIT, "a2") == [EMITS[verb]]

    failures = []
    for case in cases:
        try:
            check(case)
        except (AssertionError, pytest.fail.Exception) as exc:
            failures.append(f"{case!r}: {exc}")
    assert not failures, failures


# (3) THE WRIT CONJUNCT -----------------------------------------------------------------------------

def test_in09_a_claim_on_a_person_or_a_text_answers_no_writ():
    cases = THREE
    assert len(cases) >= 3, cases

    def check(verb):
        w, d = _with_writ()
        _claim(w, HOLDER, OTHER, "exists:Person", 1, "c_person")
        assert _fold(w, d, HOLDER, verb, OTHER, "p1") == [REFUSAL[verb]]
        w2, d2 = _with_writ(kind="text")
        _claim(w2, HOLDER, WRIT, "record.created", True, "c_text")
        assert _fold(w2, d2, HOLDER, verb, WRIT, "p2") == [REFUSAL[verb]]

    failures = []
    for case in cases:
        try:
            check(case)
        except (AssertionError, pytest.fail.Exception) as exc:
            failures.append(f"{case!r}: {exc}")
    assert not failures, failures


# (4) THE CELL DOES NOT ASK FOR THE WRIT IN HAND ----------------------------------------------------

def test_in09_a_reader_of_the_terms_who_does_not_hold_the_writ_is_admitted():
    """The cell asks no `held_by`: the addressee who has read the terms and holds no paper is admitted. ED-FA-0059 (change 14 (a)):
    a reader the writ is not addressed to is refused."""
    cases = THREE
    assert len(cases) >= 3, cases

    def check(verb):
        w, d = _writ_for(verb)                     # addressed to HOLDER
        _read_terms(w, OTHER)
        _reads_otherwise(w, verb, OTHER)
        assert _fold(w, d, OTHER, verb, WRIT, "c3") == [REFUSAL[verb]]
        w.records[WRIT].subject_matter = {**w.records[WRIT].subject_matter, "to": [OTHER]}
        assert _fold(w, d, OTHER, verb, WRIT, "c4") == [EMITS[verb]]

    failures = []
    for case in cases:
        try:
            check(case)
        except (AssertionError, pytest.fail.Exception) as exc:
            failures.append(f"{case!r}: {exc}")
    assert not failures, failures


# (5) FORMATION -------------------------------------------------------------------------------------

def test_in09_writs_addressed_stamps_a_held_dispensation_and_nothing_else():
    w, _ = _with_writ()
    assert world_q.writs_addressed(w, w.persons[HOLDER]) == (WRIT,)
    assert world_q.writs_addressed(w, w.persons[OTHER]) == ()
    wt, _ = _with_writ(kind="text")
    assert world_q.writs_addressed(wt, wt.persons[HOLDER]) == (), "a held text is no writ"
    hold_force(w, WRIT).until = w.tick            # given away / ended: no longer his
    assert world_q.writs_addressed(w, w.persons[HOLDER]) == ()


def test_in09_the_three_form_on_the_held_writ_once_his_ledger_names_it():
    w, _ = _with_writ()
    p = w.persons[HOLDER]
    qs = world_q.questions_for(w, p)
    assert qs and (WRIT, "Record") in qs[0].classes, qs[:1]
    assert all((WRIT, "Record") not in q.classes for q in qs[1:])
    assert not [c for c in _formed(w, HOLDER, qs[0]) if c.verb in THREE], (
        "formed on a writ his own ledger does not name")
    _read_terms(w, HOLDER)
    qs = world_q.questions_for(w, p)
    got = {(c.verb, c.subject) for c in _formed(w, HOLDER, qs[0]) if c.verb in THREE}
    assert got == {(v, WRIT) for v in THREE}, sorted(got)


def test_in09_a_witness_who_does_not_hold_the_writ_is_offered_none_of_the_three(monkeypatch):
    """B10-05 close (REM-2C released `Record` to the own-referent term): a person who merely SAW the writ
    issued holds a claim on it (`claim_subject_rule: both`), so his question names it and each row's cell
    -- a claim on the writ, nothing about being its addressee -- is no longer enough for the fold (`awaiting`, test (4) above).
    The own-referent term skips a Record of a writ kind, so `writs_addressed`'s addressee test stays the whole
    formation. The control is the same witness with the skip switched off: he then IS offered all three, so
    the assertion could have failed (and the non-holder control below holds an empty ledger, which has no
    question to answer at all)."""
    w, _ = _with_writ()
    _claim(w, OTHER, WRIT, "record.created", True, "c_witness")
    witness = w.persons[OTHER]
    assert world_q.writs_addressed(w, witness) == (), "fixture: he is the writ's addressee"
    (q, *_) = world_q.questions_for(w, witness)
    assert WRIT in q.referents, "fixture: the question is not about the writ"
    # B26.12: the bare `Record` pair on this question is `research`'s (`papers_consulted`: a paper he has heard of, at his rung); the three rows declare
    # `Record.dispensation`, which is what the own-referent skip keeps off
    assert (WRIT, "Record.dispensation") not in q.classes, q.classes
    assert not [c for c in _formed(w, OTHER, q) if c.verb in THREE]
    monkeypatch.setattr(world_q, "RECORD_REFERENT_KINDS", frozenset())
    # B11 lane A: a second decline now covers this witness too -- he holds no reading of the writ, so `opening_set`'s
    # sub-kind rule (`RECORD_SUBKINDS_BY_VERB`) keeps it from the three rows; the control switches both off.
    from ..decision import options as _O
    monkeypatch.setattr(_O, "RECORD_SUBKINDS_BY_VERB", {})
    (q, *_) = world_q.questions_for(w, witness)
    assert (WRIT, "Record") in q.classes, "control: the skip off still stamps nothing"
    assert sorted(c.verb for c in _formed(w, OTHER, q) if c.verb in THREE) == sorted(THREE)


def test_in09_a_custodian_who_is_not_the_addressee_is_offered_none_of_the_three(monkeypatch):
    """The reason `construe` carries no `held_by` conjunct (the module docstring). The MAKER holds a writ
    naming ANOTHER person, and his own ledger names it: he holds the writ and is not its addressee, so
    `writs_addressed` stamps nothing and he is offered none of the three. The control plants what a `held_by`
    conjunct on `construe` would do on the current loader -- `dispensation` joins `HOLDING_RECORD_KINDS`, the set
    `records_held_for_holding_rows` stamps for every holder with no addressee test -- and he is then offered
    all three, so the assertion could have failed."""
    w, _ = _with_writ()
    w.records[WRIT].subject_matter = {"terms": HOLDER, "to": [OTHER], "at": None, "force": None}
    _read_terms(w, HOLDER)
    maker = w.persons[HOLDER]
    assert hold_force(w, WRIT).subject == HOLDER, "fixture: he does not hold the writ"
    assert world_q.writs_addressed(w, maker) == (), "fixture: he is the writ's addressee"
    (q, *_) = world_q.questions_for(w, maker)
    assert (WRIT, "Record") not in q.classes, q.classes
    assert not [c for c in _formed(w, HOLDER, q) if c.verb in THREE]
    monkeypatch.setattr(world_q, "HOLDING_RECORD_KINDS", HOLDING_RECORD_KINDS | {"dispensation"})
    (q, *_) = world_q.questions_for(w, maker)
    assert (WRIT, "Record") in q.classes, "control: the planted holding set still stamps nothing"
    assert sorted(c.verb for c in _formed(w, HOLDER, q) if c.verb in THREE) == sorted(THREE)


def test_in09_with_no_writ_held_the_questions_are_unchanged():
    """The control: the non-holder's questions carry no `Record` class, and a held writ's ending
    returns the holder's to what they were before he held one."""
    w, _ = _with_writ()
    assert all(not [c for c in q.classes if c[1] == "Record"]
               for q in world_q.questions_for(w, w.persons[OTHER]))
    held = world_q.questions_for(w, w.persons[HOLDER])
    hold_force(w, WRIT).until = w.tick
    after = world_q.questions_for(w, w.persons[HOLDER])
    assert all(not [c for c in q.classes if c[1] == "Record"] for q in after)
    assert [(q.id, q.source, q.referents) for q in after] == \
        [(q.id, q.source, q.referents) for q in held if q.source != "need" or q.referents], (held, after)


# (6) THE CROWD-OUT CONTROL AT FORMATION ------------------------------------------------------------

def test_in09_the_partition_moves_no_other_rows_formations():
    """Every person holds a writ his ledger names, and is told of a person: every row declaring no
    `referent_class:` forms exactly what the same question forms with its classed referents
    stripped, and stripped, the three form nothing."""
    classed_rows = {v for v, r in VERB_TABLE.items() if r.referent_class}
    w, d = _with_writ()
    for i, pid in enumerate(sorted(w.persons)):
        rid = WRIT if pid == HOLDER else f"rec_w{i}"
        if pid != HOLDER:
            out = d._fold(w, mint_token(w, WriteClass.ACTS),
                          Act(id=f"mk{i}", actor=pid, verb="create_record",
                              payload={"record": rid, "kind": "dispensation",
                                       "subject_matter": {"terms": pid, "to": [pid], "at": None, "force": None}}))
            assert [e.kind for e in out] == ["record.created"]
        _claim(w, pid, rid, f"{_CONTENT}:dispensation", content_value(w.records[rid].subject_matter),
               f"c_t{i}")
    checked = 0
    for pid in w.persons:
        for q in world_q.questions_for(w, w.persons[pid]):
            got = _formed(w, pid, q)
            bare = _formed(w, pid, dataclasses.replace(q, classes=()))
            # v9 IN-12 step 7: a `terms_sourced` verb (`commit`) forms ALSO on a held writ's terms, by
            # design; nothing it formed stripped may be lost, and every other row is exactly as stripped.
            unclassed = [c for c in got if c.verb not in classed_rows]
            assert _sig(c for c in unclassed if c.verb not in TERMS_SOURCED) == \
                _sig(c for c in bare if c.verb not in TERMS_SOURCED), (pid, q.id)
            assert set(_sig(c for c in bare if c.verb in TERMS_SOURCED)) <= \
                set(_sig(c for c in unclassed if c.verb in TERMS_SOURCED)), (pid, q.id)
            assert not [c for c in bare if c.verb in THREE], (pid, q.id)
            checked += sum(c.verb in THREE for c in got)
    assert checked >= 3 * len(w.persons), checked

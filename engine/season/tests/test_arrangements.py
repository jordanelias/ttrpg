"""`data/arrangements.py` -- plan position `18` (PROC-A), part 3.

Falsifiers named by the source docs this position builds from (`21_RECONCILIATION.md` PHASE 2 step
6, `19_PLAN.md` step 11, `03_PARAMETERS.md` PART D): a fourteenth key fails naming the row; a
declared-disposal row with no quorum fails the load; a thirteenth (here: another, beyond the
seeded rows) arrangement loads with no code change; a speech-kind whose reachable bands name a band outside the ladder fails
to load. Scoped to the THIRTEEN rows (the NINE seeded games plus four new at B24p.03; three until v9 SC-03a, seven until v9 SC-04, eight until v10 SC-04; `arrangements.yaml`'s own header states why not all
twelve) and the SIX seeded speech kinds (same file, why not all ten).
"""

from __future__ import annotations

import textwrap

import pytest

from ..data import arrangements as A
from ..data import verbs as _verbs
from ..data.rosters import LADDER_RUNGS, load_yaml


def test_the_thirteen_arrangements_load():
    """THREE until v9 SC-03a, which seeded four `<tenure>` rows (`arrangements.yaml`'s header)
    once `detain` and `ban` became `tenure_kinds` members; EIGHT since v9 SC-04 seeded the fifth,
    `excommunication_deliberation`; NINE since v10 SC-04 seeded `negotiation` (a `consent` close); THIRTEEN since B24p.03 added `conversation`,
    `interrogation` (a questioning: the tree's old `interrogation` is now `examination`), `rally` and `audience`; FIFTEEN since v12 B21c.02
    (v11 CR-35) seeded `election` and `succession` (`disposes: hold`, `close: declared`). The four dispose those two
    kinds and nothing else, each a `bench` close -- the loader stays green on them (the position's own falsifier clause)."""
    assert set(A.ARRANGEMENTS) == {"arbitration", "parliamentary_debate", "council_of_state",
                                   "legal_trial", "tribunal", "examination",
                                   "inquisition_hearing", "excommunication_deliberation",
                                   "negotiation", "conversation", "interrogation", "rally", "audience",
                                   "election", "succession"}
    assert len(A.ARRANGEMENTS) == 15
    sc03a = ("legal_trial", "tribunal", "examination", "inquisition_hearing")
    assert {A.ARRANGEMENTS[r]["disposes"] for r in sc03a} == {"detain", "ban"}
    assert all(A.ARRANGEMENTS[r]["close"] == "bench" for r in sc03a)
    # §E.2's own differences, each locatable in the row: an examination's subject cannot appeal
    # (B24p.03: `order`, which said "when scripted", is gone; both rows are the one `inquisition` rite); the inquisition hearing is the same
    # with a bench, an appeal and documents interposed; the tribunal is the trial with an admitted floor and no appeal.
    # (B24a.04: the hearing names `inquisitorial`, the `inquisition` rite's cells with `disclosed: false` written out; the examination keeps `inquisition`.)
    assert A.ARRANGEMENTS["examination"]["rite"] == "inquisition" and A.ARRANGEMENTS["inquisition_hearing"]["rite"] == "inquisitorial"
    assert {k: v for k, v in A.RITES["inquisitorial"].items() if k != "id"} == {k: v for k, v in A.RITES["inquisition"].items() if k != "id"} | {"disclosed": False}
    assert A.ARRANGEMENTS["examination"]["appeal_basis"] == "none" != \
        A.ARRANGEMENTS["inquisition_hearing"]["appeal_basis"]
    assert (A.ARRANGEMENTS["tribunal"]["floor"], A.ARRANGEMENTS["legal_trial"]["floor"]) == \
        ("admitted", "open")
    # v9 SC-04: the fifth `<tenure>` row. #453 §8.1 reads excommunication as a `ban` (an opening), and it
    # shares the Church bench's kind with `inquisition_hearing`; its other keys are §E.2's own block
    # (03_PARAMETERS.md:648-654), each locatable: a closed, sealed (`records_dissent: false`) rank-ordered
    # deliberation with a ceremony interposed, appealable, reaching the realm.
    exc = A.ARRANGEMENTS["excommunication_deliberation"]
    assert exc["disposes"] == A.ARRANGEMENTS["inquisition_hearing"]["disposes"] == "ban"
    # v11 CR-34: the first `declared` row (C-7), `quorum: 2` -- `test_cr34_declared_disposal.py` reads the vote.
    assert (exc["close"], exc["quorum"], exc["floor"], exc["records_dissent"], exc["rite"],
            exc["appeal_basis"], exc["disposal_reach"]) == (
        "declared", 2, "closed", False, "default", "determine", "realm")        # B24.09: the one default rite, which the six judicial and deliberative rows name
    assert [r for r, row in A.ARRANGEMENTS.items() if row["close"] == "declared"] == [
        "excommunication_deliberation", "election", "succession"]      # B21c.02 (CR-35 step 4): the two seat-filling rows, seeded `declared`
    for r in ("election", "succession"):
        assert (A.ARRANGEMENTS[r]["disposes"], A.ARRANGEMENTS[r]["quorum"], A.ARRANGEMENTS[r]["venue_min_rank"]) == ("hold", 1, "hearth"), r
    assert exc["interposed"] == ("procedure", "ceremony") and exc["term_required"] is True
    # v10 SC-04: `negotiation`, the one `consent` close (was `mutual`) -- the deciders are the parties, so no bench
    # (`bench_basis: none`); §E.2's block (03_PARAMETERS.md:553-565) read key by key. `records_dissent: false`
    # is the reading `excommunication_deliberation` makes for an old false+given pair (kept: the key the
    # source writes), cited rather than re-decided; `succession` is CR-35's, seeded at B21c.02 (above).
    neg = A.ARRANGEMENTS["negotiation"]
    assert (neg["close"], neg["bench_basis"], neg["floor"], neg["records_dissent"], neg["venue_min_rank"],
            neg["term_required"], neg["appeal_basis"], neg["rite"], neg["disposes"],
            neg["disposal_reach"]) == ("consent", "none", "closed", False, "hearth", False, "none",
                                       "negotiation", "oblige", "room")
    assert neg["interposed"] == () and neg["admits"] == ("record", "testimony") and neg["quorum"] is None
    assert neg["records_dissent"] == A.ARRANGEMENTS["excommunication_deliberation"]["records_dissent"]
    arb = A.ARRANGEMENTS["arbitration"]
    assert arb["close"] == "bench" and arb["appeal_basis"] == "none"
    parl = A.ARRANGEMENTS["parliamentary_debate"]
    cos = A.ARRANGEMENTS["council_of_state"]
    # `03_PARAMETERS.md` §E.2: "the same shape, and the opposite trade" -- every difference between
    # the two is locatable in the row, which is PART D's own claim under test.
    assert parl["floor"] != cos["floor"]
    assert parl["records_dissent"] != cos["records_dissent"]
    assert parl["disposes"] == cos["disposes"] == "Record"
    assert parl["disposal_reach"] == cos["disposal_reach"] == "realm", (
        "council of state's `disposal_reach` is explicitly UNCHANGED from the parliament in the "
        "source (\"the deliberation is sealed, the decree is proclaimed\")")


def test_the_six_seeded_speech_kinds_load_and_only_impugn_motive_carries_a_cap():
    # `arrangements.yaml`'s `speech_kinds:` reuses `rosters.yaml: ladder_rungs` as its own six ids
    # (see that roster's own note); read it rather than re-typing the six names a third time.
    # The loader holds the two to each other (`_load` refuses a disagreement); the shipped rows loaded to import this module.
    assert len(A.SPEECH_KINDS) == len(LADDER_RUNGS) > 0
    for kind, row in A.SPEECH_KINDS.items():
        if kind == "impugn_motive":
            assert row["reachable_bands"] == ("Partial",), row
        else:
            assert row["reachable_bands"] == (), (
                f"{kind} carries an authored cap this position's sources do not state: {row}")


def test_a_speech_kind_outside_the_ladder_rungs_roster_fails_the_load(monkeypatch, tmp_path):
    """The loader refuses a `speech_kinds:` row whose id is not a `rosters.yaml: ladder_rungs` rung (and a rung with no row): `_load` run
    over a copy of the shipped document with a seventh id planted, then with one rung dropped; the shipped document still loads."""
    doc = load_yaml(A.ARRANGEMENTS_YAML.read_text(encoding="utf-8"))
    planted = dict(doc["speech_kinds"][0], id="seventh_kind")

    def load_copy(speech_kinds):
        import yaml
        path = tmp_path / "arrangements.yaml"
        path.write_text(yaml.safe_dump(dict(doc, speech_kinds=speech_kinds)), encoding="utf-8")
        monkeypatch.setattr(A, "ARRANGEMENTS_YAML", path)
        return A._load()

    assert set(load_copy(list(doc["speech_kinds"]))[4]) == set(LADDER_RUNGS)
    with pytest.raises(SystemExit, match=r"only in speech_kinds: \['seventh_kind'\]"):
        load_copy(list(doc["speech_kinds"]) + [planted])
    with pytest.raises(SystemExit, match=r"only in the roster: \['" + doc["speech_kinds"][0]["id"] + r"'\]"):
        load_copy(list(doc["speech_kinds"])[1:])


def _reload_with(extra_yaml_text: str):
    """Patch `A.ARRANGEMENTS_YAML.read_text` for one call by monkeypatching the module's own
    `_load`, the same patch point every sibling loader test in this package uses
    (`data.rosters.ROSTERS_YAML`, `data.verbs.VERB_TABLE_YAML`) -- see `data/__init__.py`'s own
    docstring on why a loader's path is the one legitimate external patch point."""
    doc = load_yaml(A.ARRANGEMENTS_YAML.read_text(encoding="utf-8"))
    extra = load_yaml(extra_yaml_text)
    merged = dict(doc)
    merged["arrangements"] = list(doc["arrangements"]) + list(extra.get("arrangements") or [])
    merged["speech_kinds"] = list(doc["speech_kinds"]) + list(extra.get("speech_kinds") or [])
    arrangements, kinds = {}, {}
    for r in merged.get("speech_kinds") or ():
        row = A._load_speech_kind(r)
        kinds[row["id"]] = row
    for r in merged.get("arrangements") or ():
        row = A._load_arrangement(r)
        arrangements[row["id"]] = row
    return arrangements, kinds


def test_another_arrangement_loads_with_no_code_change():
    """`19_PLAN.md` step 11's own artifact, run at this position's smaller seeded scale: "the
    thirteenth game loads with no code change." A well-formed new row, added as DATA ONLY, loads
    through the unmodified `_load_arrangement`. (Named "another", not "a fourth": three rows were
    seeded when this was written and seven are now -- the row added is one beyond whatever is seeded.)"""
    extra = textwrap.dedent("""
        arrangements:
          - id:               summons
            rite:               trial
            turns:              [2, 5]
            authority:          polity
            reason_lean:        0
            close:          bench
            bench_basis:        determine
            floor:              closed
            records_dissent:    false
            venue_min_rank:     hearth
            term_required:      false
            appeal_basis:       none
            interposed:         []
            admits:             [testimony]
            disposes:           oblige
            disposal_reach:     room
            standard:     plain
    """)
    arrangements, _ = _reload_with(extra)
    # v9 SC-03a: the seeded count is read, not pinned (it was `== 4` at three seeded rows).
    assert "summons" in arrangements and len(arrangements) == len(A.ARRANGEMENTS) + 1


def test_a_fifteenth_key_fails_naming_the_row():
    extra = textwrap.dedent("""
        arrangements:
          - id:               bad_row
            rite:               trial
            turns:              [2, 5]
            authority:          polity
            reason_lean:        0
            close:          bench
            bench_basis:        determine
            floor:              closed
            records_dissent:    false
            venue_min_rank:     hearth
            term_required:      false
            appeal_basis:       none
            interposed:         []
            admits:             []
            disposes:           none
            disposal_reach:     room
            standard:     plain
            scale:              settlement
    """)
    with pytest.raises(SystemExit, match=r"bad_row.*unknown key.*scale"):
        _reload_with(extra)


def test_a_declared_disposal_row_with_no_quorum_fails_the_load():
    extra = textwrap.dedent("""
        arrangements:
          - id:               vote
            rite:               trial
            turns:              [2, 5]
            authority:          polity
            reason_lean:        0
            close:          declared
            bench_basis:        determine
            floor:              closed
            records_dissent:    true
            venue_min_rank:     hearth
            term_required:      false
            appeal_basis:       none
            interposed:         []
            admits:             []
            disposes:           none
            disposal_reach:     room
            standard:     plain
    """)
    with pytest.raises(SystemExit, match=r"vote.*no `quorum:`"):
        _reload_with(extra)


def test_a_declared_disposal_row_with_a_quorum_loads():
    extra = textwrap.dedent("""
        arrangements:
          - id:               vote
            rite:               trial
            turns:              [2, 5]
            authority:          polity
            reason_lean:        0
            close:          declared
            bench_basis:        determine
            floor:              closed
            records_dissent:    true
            venue_min_rank:     hearth
            term_required:      false
            appeal_basis:       none
            interposed:         []
            admits:             []
            disposes:           none
            disposal_reach:     room
            standard:     plain
            quorum:             0.5
    """)
    arrangements, _ = _reload_with(extra)
    assert arrangements["vote"]["quorum"] == 0.5


def test_quorum_on_a_non_declared_row_fails_the_load():
    extra = textwrap.dedent("""
        arrangements:
          - id:               stray_quorum
            rite:               trial
            turns:              [2, 5]
            authority:          polity
            reason_lean:        0
            close:          bench
            bench_basis:        determine
            floor:              closed
            records_dissent:    false
            venue_min_rank:     hearth
            term_required:      false
            appeal_basis:       none
            interposed:         []
            admits:             []
            disposes:           none
            disposal_reach:     room
            standard:     plain
            quorum:             0.5
    """)
    with pytest.raises(SystemExit, match=r"stray_quorum.*quorum"):
        _reload_with(extra)


def test_a_speech_kind_whose_reachable_bands_name_a_band_outside_the_ladder_fails_to_load():
    extra = textwrap.dedent("""
        speech_kinds:
          - id:               fabricated
            genres:            [forensic]
            min_rank:           hearth
            reachable_bands:    [Legendary]
    """)
    with pytest.raises(SystemExit, match=r"fabricated.*reachable band.*Legendary"):
        _reload_with(extra)


def test_c1_is_a_report_not_a_refusal_and_is_honest_about_todays_state():
    """`21_RECONCILIATION.md` PHASE 2 step 6's C-1 check, as a REPORT (module docstring: refusing
    it today would make the loader vacuous, since `determine` opens nothing yet). MEASURED: every
    seeded row using a real tenure kind (`arbitration`, `disposes: oblige`) reports, because
    `oblige` has no opener either (`rosters.yaml: tenure_kinds`'s own note: "the other five
    empty") -- and a `Record`-disposing row is not in scope for a TENURE-kind opener check at all.

    FALSIFIER: this test goes red the day `determine` gains an effect that opens `oblige`, which
    is exactly the signal PHASE 2 step 11 landed and this position's own C-1 gap can be re-graded.

    ⚠ AND IT WENT RED, AS DESIGNED, AT PLAN POSITION `19` (U7-remit): `loop/effects.py::_eff_determine`
    opens the disposal `oblige`, the derived opener map reads `determine` beside `oblige`'s own opener,
    and `arbitration` leaves the report. Re-pinned to the empty report; the `Record`-disposing rows
    are still not asked. Whether C-1 should now become a LOAD REFUSAL -- the module docstring's reason
    for reporting (*"`determine` opens nothing today"*) no longer holds -- is left to this module's
    owner: `19` did not move the check, only made it pass."""
    reported = _verbs.arrangements_without_a_disposal_opener()
    assert reported == [], reported
    assert "parliamentary_debate" not in reported and "council_of_state" not in reported, (
        "a `Record`-disposing row is not asked of the tenure-kind opener map")


def test_a_negotiation_reaches_eff_oblige_the_opener_of_the_kind_it_disposes(monkeypatch):
    """v10 SC-04: the seeded `negotiation` row (`close: consent`, was `disposal: mutual`; `disposes: oblige`) is only as good as
    its opener. Hand-built, end to end: the kind it disposes is opened by the real `oblige` act through
    the fold (`loop/effects_governance.py::_eff_oblige` -> `duty.taken`, one live `oblige` edge), and
    C-1 reads that opener. CONTROL: with `oblige`'s opener map emptied C-1 names the row (a `consent` row
    asks for `oblige`'s opener alone; `arbitration`, which `determine` opens `oblige` for, is named too, and so is `audience`, which disposes `oblige` too),
    so its absence from the report is the opener's."""
    from ..data.verbs import _OPENERS_FROM_EFFECTS
    from ..harness import probes as P
    row = A.ARRANGEMENTS["negotiation"]
    assert row["close"] == "consent" and row["disposes"] == "oblige"
    assert "negotiation" not in _verbs.arrangements_without_a_disposal_opener()
    w = P.tiny_world()
    P._run_d(w, lambda p, v, s, b: ([P.Act_(w, p, "oblige", payload={"subject": "off_dicastery"})]
                                    if p.id == "p_low" else []))
    edges = [t for t in w.tenures if t.kind == row["disposes"] and t.subject == "p_low" and t.live]
    assert [t.object for t in edges] == ["off_dicastery"] and "duty.taken" in {e.kind for e in w.log}
    monkeypatch.setitem(_OPENERS_FROM_EFFECTS, "oblige", ())
    assert _verbs.arrangements_without_a_disposal_opener() == ["arbitration", "negotiation", "audience"]


def test_ballots_is_one_where_a_row_names_none_and_a_row_may_author_more_but_never_less(monkeypatch):
    """B27.01 (ACQ edit 0): `ballots` is how many times a row's bench may be asked and fail before the matter is dismissed -- read as 1 on every shipped row (each dismisses on its first failed determination,
    which `test_proceedings_residue.py` observes through the effect), authored as 3 for the Venetian shape, and refused below 1, as a non-integer, or as a boolean (`True` is `1` to Python and no count to the
    row). The loader's refusal names the row."""
    doc = load_yaml(A.ARRANGEMENTS_YAML.read_text(encoding="utf-8"))
    assert all(row["ballots"] == 1 for row in A.ARRANGEMENTS.values()) and not any("ballots" in r for r in doc["arrangements"])
    base = dict(doc["arrangements"][0])
    assert A._load_arrangement({**base, "ballots": 3})["ballots"] == 3
    for bad in (0, -1, 2.0, True, "3", None):
        with pytest.raises(SystemExit, match=r"has `ballots: .*`, not a whole number of 1 or more"):
            A._load_arrangement({**base, "ballots": bad})


# ======================================================================================
# B27.02 -- A VERDICT'S DEGREE CHOOSES ITS CONSEQUENCE: `disposes:` MAY BE A MAP FROM BAND TO KIND (ARR edits 1-3)
# ======================================================================================

def _row_text(row_id):
    """The shipped row `row_id` as the yaml states it (the loader's input), so a planted `disposes:` goes through the real loader."""
    doc = load_yaml(A.ARRANGEMENTS_YAML.read_text(encoding="utf-8"))
    return next(r for r in doc["arrangements"] if r["id"] == row_id)


def test_a_band_mapped_disposes_opens_the_kind_its_band_names(monkeypatch):
    """A hand-docketed matter under a band-mapped row (`{Overwhelming: ban, Success: detain, Partial: oblige}`, loaded by the real loader), determined at three planted margins on three fresh worlds, opens
    three different Tenure kinds -- one each, the party's only new edge -- and a scalar row opens one kind at all three. A fourth planted margin at `Failure` opens no Tenure on the mapped row (it writes the
    `failed` stage), and a margin at a writing band the map does not name (`Partial` left out) declines (`determine.refused` territory: `NO_CHANGE`) rather than open the Success kind."""
    from types import SimpleNamespace
    from ..loop import effects_information as EI
    from . import test_u7_remit as U
    from ..queries import world_q
    from ..queries.inputs import is_failed
    from ..state.gate import NO_CHANGE
    by_band = {"Overwhelming": "ban", "Success": "detain", "Partial": "oblige"}
    row_id = U._row_disposing("oblige")

    def determined(disposes, band):
        monkeypatch.setitem(A.ARRANGEMENTS, row_id, A._load_arrangement({**_row_text(row_id), "disposes": disposes}))
        w, d = U._world(**U.JUDGE)
        assert U._kinds(U._fold(w, d, U._open("oc", arrangement=row_id, petition=U._petition(w)))) == ["case.opened"]
        before, case = {t.id for t in w.tenures}, world_q.case_file_for(w, U.PARTY)        # the file is read before a dismissal takes the matter off the docket
        change = EI._eff_determine(w, U._determine("dt"), SimpleNamespace(degree=band, result={}))
        change.apply()
        return w, change, sorted(t.kind for t in w.tenures if t.id not in before and t.subject == U.PARTY), case

    opened = {band: determined(by_band, band)[2] for band in by_band}
    assert opened == {band: [kind] for band, kind in by_band.items()}, opened
    assert {band: determined("oblige", band)[2] for band in by_band} == {band: ["oblige"] for band in by_band}
    w, change, new, case = determined(by_band, "Failure")
    assert new == [] and any(is_failed(st) for st in w.records[case].stages)
    w, change, new, _ = determined({"Overwhelming": "ban", "Success": "detain"}, "Partial")
    assert new == [] and change is NO_CHANGE, (new, change.subjects)


def test_a_scalar_disposes_normalises_to_itself():
    """Every shipped row is scalar, and `kind_at` reads that kind at every band `determine` writes a Tenure at -- the ones off `VERB_TABLE`, not spelt -- so a scalar row is the map of one kind. The writing
    bands are the three that open an edge (`Failure` writes the `failed` stage, B27.01). A map row's `disposes` is the entry a hand-built call with no contest reads (`Success`), and its `kind_at` is the map."""
    assert _verbs.DISPOSING_BANDS == {"Overwhelming", "Success", "Partial"}, _verbs.DISPOSING_BANDS
    checked = 0
    for name, row in A.ARRANGEMENTS.items():
        assert isinstance(row["disposes"], str) and row["disposes_by_band"] == {}, name
        for band in _verbs.DISPOSING_BANDS:
            assert A.kind_at(row, band) == row["disposes"], (name, band)
            checked += 1
    assert checked >= 3 * len(A.ARRANGEMENTS)
    mapped = A._load_arrangement({**_row_text("arbitration"), "disposes": {"Overwhelming": "ban", "Partial": "oblige", "Success": "detain"}})
    assert mapped["disposes"] == "detain" and A.kind_at(mapped, "Overwhelming") == "ban" and A.kind_at(mapped, "Partial") == "oblige"
    assert A.kinds_of(mapped) == {"ban", "detain", "oblige"} and A.kind_at(mapped, "Failure") is None


def test_a_map_naming_a_band_determine_does_not_write_at_is_refused():
    """The map cannot reach the band the row does not write an edge at: `Failure` (its own write is the `failed` stage, B27.01) is refused by the load-time cross-check against `VERB_TABLE`
    (`verbs.check_disposes_bands`, run at import over the shipped rows, which pass); a key outside the ladder, an empty map, and a value that is no kind or has no `disposal:` row are refused by the loader,
    each naming the row."""
    base = _row_text("arbitration")
    _verbs.check_disposes_bands(A.ARRANGEMENTS)                                  # the shipped rows pass
    planted = A._load_arrangement({**base, "disposes": {"Success": "detain", "Failure": "ban"}})
    with pytest.raises(SystemExit, match=r"'arbitration'.*\['Failure'\]"):
        _verbs.check_disposes_bands({"arbitration": planted})
    refusals = 0
    for bad, why in (({"Success": "detain", "Legendary": "ban"}, r"Legendary"), ({}, r"no band"), ({"Success": "hold_court"}, r"hold_court"), ({"Success": "knot"}, r"disposal")):
        with pytest.raises(SystemExit, match=why):
            A._load_arrangement({**base, "disposes": bad})
        refusals += 1
    assert refusals == 4

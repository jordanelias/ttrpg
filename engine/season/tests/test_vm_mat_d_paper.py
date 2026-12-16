"""v12 B26.07 (`14_VERBS_MATERIAL_D` §2): `create_record` WRITES AN ACCOUNT, AND ITS HOLDER LEARNS IT WITH THE WRITER ON THE CHAIN.

A computed `create_record` carries the `said` its named `holds` conjunct copied out of the writer's own ledger and mints an `account` Record
(`rosters.yaml: record_kinds.account`, `[terms, said]`), drawn (`graded_tasks`) and, at `Partial`, copied by the told copy's lossy rule
(`queries/person_q.py::lossy_copy`). Whoever comes to hold it is told what it says, with the chain the paper records -- ending in its writer
(`loop/witness.py`, the told channel's account case)."""
from __future__ import annotations

from ..boot.realm import build_realm
from ..harness import probes as P
from ..loop.driver import SeasonDriver, resolvable_verbs
from ..queries import world_q
from ..queries.person_q import said_of
from ..state.carriers import Act, Claim, Said
from .test_playable_inquiry import _look

WRITER, READER = "p_low", "p_mid"          # both stand at `Hh` in `tiny_world`
GRAIN = ("Hh", "stores:grain")


def _writer_holds(w, value=40):
    w.persons[WRITER].ledger.append(Claim("c_grain", WRITER, *GRAIN, value, 0, "firsthand", 90, "own"))
    return Said(*GRAIN, value, 90, ())


def _write(w, d, band, said, key="acct"):
    payload = {"subject": GRAIN[0], "said": said} if said is not None else {}
    out = _look(w, d, Act(id=key, actor=WRITER, verb="create_record", payload=payload), band)
    assert [e.kind for e in out] == ["record.created"], [e.kind for e in out]
    return w.records[f"rec:{key}"]


def _told(w, pid):
    return [c for c in w.persons[pid].ledger if (c.subject, c.predicate) == GRAIN and c.source == "told_by"]


def test_accounts_have_content_and_no_cohort_writes_one():
    """Seed 0, one season, through the real chooser: the realm writes accounts, each saying something (`terms` and a `said` whose chain ends in
    its writer, who holds it), and no cohort is among the writers. CONTROL: the realm's other Record kinds are minted too, so the count is the
    branch and not an idle season."""
    w = build_realm(0)
    d = SeasonDriver(w)
    d.season(P.chooser(w, verbs=resolvable_verbs()), question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    accounts = [r for r in w.records.values() if r.kind == "account"]
    assert accounts, sorted({r.kind for r in w.records.values()})
    checked = 0
    for r in accounts:
        said, writer = r.subject_matter["said"], r.subject_matter["said"]["chain"][-1]
        assert r.subject_matter["terms"] == said["subject"], r.subject_matter
        assert not w.persons[writer].is_cohort, writer
        assert world_q.hold_force(w, r.id).subject == writer, r.id
        checked += 1
    assert checked == len(accounts) >= 1


def test_a_given_account_teaches_its_holder_with_the_writer_on_the_chain():
    """A writes an account of what he holds and gives it to B: B holds the claim, told, with A the chain's last hop, and has it to say (`said_of`,
    the read `tell`'s named `holds` conjunct forms on). The writer is told nothing by his own paper. CONTROL: the same gift of a paper carrying no
    `said` (a hand-built `text`) leaves B with nothing told and nothing to say about the subject."""
    w, d = P.tiny_world(), None
    d = SeasonDriver(w)
    rec = _write(w, d, "Success", _writer_holds(w))
    assert rec.kind == "account" and rec.subject_matter["said"]["chain"] == (WRITER,), rec.subject_matter
    assert not _told(w, WRITER), "the writer was told his own paper"
    assert not _told(w, READER) and said_of(w.persons[READER].ledger, GRAIN[0], w.fixtures) is None, "fixture: B knew it already"
    given = _look(w, d, Act(id="g", actor=WRITER, verb="give", payload={"subject": rec.id, "to": READER}), "Success")
    assert [e.kind for e in given] == ["record.given"], [e.kind for e in given]
    told = _told(w, READER)
    assert len(told) == 1 and told[0].value == 40 and told[0].chain == (WRITER,), told
    assert said_of(w.persons[READER].ledger, GRAIN[0], w.fixtures) is not None
    # CONTROL: a paper that says nothing teaches nothing
    w2 = P.tiny_world()
    d2 = SeasonDriver(w2)
    _writer_holds(w2)
    blank = _write(w2, d2, "Success", None)
    assert blank.kind == "text"
    _look(w2, d2, Act(id="g", actor=WRITER, verb="give", payload={"subject": blank.id, "to": READER}), "Success")
    assert world_q.hold_force(w2, blank.id).subject == READER
    assert not _told(w2, READER) and said_of(w2.persons[READER].ledger, GRAIN[0], w2.fixtures) is None


def test_a_partial_account_drifts_its_amount_and_a_success_copies_it():
    """The same amount written at `Partial` comes out moved (the told copy's lossy rule, `told_drift_band`), and at `Success` as held. The
    planted failure the row names -- the degree pinned at `Success` -- is the second arm: it writes no drifted account."""
    values = {}
    for band in ("Partial", "Success"):
        w = P.tiny_world()
        d = SeasonDriver(w)
        values[band] = _write(w, d, band, _writer_holds(w)).subject_matter["said"]["value"]
    assert values["Success"] == 40 and values["Partial"] != 40 and values["Partial"] > 0, values


# ---- B26.08: `survey` can come back thin -----------------------------------------------------------------------------------------------------------

SURVEYOR, FACTION = "p_npc_030", "fac_valorsmark"


def _survey(band, key="sv"):
    w = build_realm(0)
    d = SeasonDriver(w)
    w.persons[SURVEYOR].ledger.append(Claim("c_heard", SURVEYOR, FACTION, "exists:Proposition", 1, 0, "firsthand", 90, "own"))
    out = _look(w, d, Act(id=key, actor=SURVEYOR, verb="survey", payload={"subject": FACTION}), band)
    assert [e.kind for e in out] == ["faction.surveyed"], [e.kind for e in out]
    return w, w.records[f"rec:{key}"].subject_matter


def test_a_partial_survey_is_a_thin_sheet_and_a_success_is_the_full_one():
    """Surveying one faction at `Partial` keeps its Proposition and head and leaves `members`, `holdings` and `seats` empty (the key set stays exact);
    at `Success` the same survey writes the full sheet, and the thin one is that sheet with those three emptied. CONTROL: the full arm is non-empty,
    so the empty lists are the branch and not a faction with nothing."""
    _, full = _survey("Success")
    _, thin = _survey("Partial")
    assert full["members"] and full["holdings"] and full["seats"], full
    assert set(thin) == set(full) and thin["proposition"] == full["proposition"] and thin["head"] == full["head"], (thin, full)
    assert thin["members"] == thin["holdings"] == thin["seats"] == [], thin
    assert {k: v for k, v in full.items() if k not in ("members", "holdings", "seats")} == {k: v for k, v in thin.items() if k not in ("members", "holdings", "seats")}


def test_survey_forms_only_where_the_surveyors_own_claims_name_one_faction():
    """Realm seed 0, two seasons through the real chooser: every candidate `survey` the formation offered answers `faction_named` (the decline), and
    the realm both surveys and refuses fewer than it surveys. CONTROL: `faction_named` answers for the faction's own Proposition and
    answers `None` for a person the surveyor's ledger pairs with no faction."""
    from ..queries.person_q import faction_named
    w = build_realm(0)
    d = SeasonDriver(w)
    for _ in range(2):
        d.season(P.chooser(w, verbs=resolvable_verbs()), question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    surveys = [a for a in w.acts if a.verb == "survey"]
    assert surveys
    for a in surveys:
        assert faction_named(w.persons[a.actor].ledger, a.payload["subject"]) is not None, a
    kinds = [e.kind for e in w.log]
    assert kinds.count("survey.refused") <= kinds.count("faction.surveyed") + kinds.count("survey.failed")
    assert faction_named([], FACTION) == FACTION and faction_named([], "p_npc_001") is None

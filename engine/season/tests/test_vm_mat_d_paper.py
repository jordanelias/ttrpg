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
    forged = {f"rec:{a.id}" for a in w.acts if a.verb == "forge"}
    accounts = [r for r in w.records.values() if r.kind == "account" and r.id not in forged]       # B26.09: a forged copy's `terms` is the person it names, not its `said`'s subject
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


# ---- B26.09: `forge` is a false copy of a held paper -------------------------------------------------------------------------------------------------

def _plant_paper(w, kind, holder=WRITER):
    """A paper of `kind` the holder holds, its every key a plain id so the copy's falsified key is the only difference (the addressee key a one-id list)."""
    from ..data.rosters import RECORD_CONTENT, RECORD_KIND_KEYS
    addr = RECORD_CONTENT.get("addressee")
    content = {k: ([f"x_{kind}_{k}"] if k == addr else f"x_{kind}_{k}") for k in RECORD_KIND_KEYS[kind]}
    from ..state.carriers import Record, Tenure
    rid = f"rec:paper_{kind}"
    w.records[rid] = Record(rid, "Hh", kind, subject_matter=content, stages=[])
    w.add_tenure(Tenure(f"t_hold_{rid}", holder, rid, "hold", since=0))
    return rid, content


def test_a_forge_copies_a_held_paper_and_lies_about_the_one_key_it_names():
    """Every forgeable kind: the writer holds a paper of it and forges it naming `READER` -- a Record of the same kind, in his hand, the exemplar's content
    whole but for the kind's forged key (`rosters.yaml: forged_key`), carrying the Success band's quality, the exemplar untouched. CONTROLS (each refused,
    nothing minted): a paper he does not hold, a paper of a kind not forgeable (a `text`), a `to` that already is the key's true value; and the Failure
    band makes no paper."""
    from ..data.rosters import FORGEABLE_KINDS, FORGED_KEY, forge_quality_at
    checked = 0
    for kind in sorted(FORGEABLE_KINDS):
        w = P.tiny_world()
        d = SeasonDriver(w)
        rid, content = _plant_paper(w, kind)
        out = _look(w, d, Act(id="fg", actor=WRITER, verb="forge", payload={"subject": rid, "to": READER}), "Success")
        assert [e.kind for e in out] == ["record.forged"], (kind, [e.kind for e in out])
        copy = w.records["rec:fg"]
        assert copy.kind == kind and copy.subject_matter == {**content, FORGED_KEY[kind]: READER}, (kind, copy.subject_matter)
        assert copy.forgery_quality == forge_quality_at("Success") and w.records[rid].subject_matter == content and w.records[rid].forgery_quality == 0
        assert world_q.hold_force(w, copy.id).subject == WRITER
        # CONTROLS
        before = set(w.records)
        true_to = content[FORGED_KEY[kind]]
        for act in (Act(id="c_same", actor=WRITER, verb="forge", payload={"subject": rid, "to": true_to}),
                    Act(id="c_unheld", actor=READER, verb="forge", payload={"subject": rid, "to": WRITER})):
            assert [e.kind for e in _look(w, d, act, "Success")] == ["forge.refused"], (kind, act.id)
        assert set(w.records) == before, kind
        w2 = P.tiny_world()
        d2 = SeasonDriver(w2)
        rid2, _ = _plant_paper(w2, kind)
        assert [e.kind for e in _look(w2, d2, Act(id="fg", actor=WRITER, verb="forge", payload={"subject": rid2, "to": READER}), "Failure")] == ["forge.failed"]
        assert "rec:fg" not in w2.records
        checked += 1
    assert checked == len(FORGEABLE_KINDS) >= 4
    w = P.tiny_world()
    d = SeasonDriver(w)
    from ..state.carriers import Record, Tenure
    w.records["rec:txt"] = Record("rec:txt", "Hh", "text", subject_matter=None, stages=[])
    w.add_tenure(Tenure("t_hold_txt", WRITER, "rec:txt", "hold", since=0))
    assert [e.kind for e in _look(w, d, Act(id="fg", actor=WRITER, verb="forge", payload={"subject": "rec:txt", "to": READER}), "Success")] == ["forge.refused"]


def test_forge_forms_only_on_a_held_paper_naming_a_person_he_knows_or_himself():
    """A holder of a forgeable paper is offered `forge` on it, one Candidate per person his ledger names and one with himself as the name, and on no paper he
    does not hold; the paper is stamped `Paper` and not `Record`, so `comply` is not offered his held writ. CONTROL: the same world with the paper held by
    another forms no `forge` for him."""
    from ..decision.options import opening_set
    from ..state.carriers import Question, View
    w = P.tiny_world()
    rid, _ = _plant_paper(w, "dispensation")
    w.persons[WRITER].ledger.append(Claim("c_knows_reader", WRITER, READER, "exists:Person", 1, 0, "firsthand", 90, "own"))
    qs = world_q.questions_for(w, w.persons[WRITER])
    assert any((rid, "Paper") in q.classes for q in qs) and not any((rid, "Record") in q.classes for q in qs), [q.classes for q in qs]
    forged = [c.operands for q in qs for c in opening_set(w.persons[WRITER], View(WRITER, [], w.fixtures.get("view_k")), q, w.fixtures) if c.verb == "forge"]
    assert {o["to"] for o in forged} == {READER, WRITER} and all(o["subject"] == rid for o in forged), forged
    w2 = P.tiny_world()
    _plant_paper(w2, "dispensation", holder=READER)
    assert not any(("rec:paper_dispensation", "Paper") in q.classes for q in world_q.questions_for(w2, w2.persons[WRITER]))

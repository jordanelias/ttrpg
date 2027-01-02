"""v12 B26.07 (`14_VERBS_MATERIAL_D` §2): `create_record` WRITES AN ACCOUNT, AND ITS HOLDER LEARNS IT WITH THE WRITER ON THE CHAIN.

A computed `create_record` carries the `said` its named `holds` conjunct copied out of the writer's own ledger and mints an `account` Record
(`rosters.yaml: record_kinds.account`, `[terms, said]`), drawn (`graded_tasks`) and, at `Partial`, copied by the told copy's lossy rule
(`queries/person_q.py::lossy_copy`). Whoever comes to hold it is told what it says, with the chain the paper records -- ending in its writer
(`loop/witness.py`, the told channel's account case)."""
from __future__ import annotations

import pytest

from ..boot.realm import build_realm
from ..harness import probes as P
from ..loop.driver import SeasonDriver, resolvable_verbs
from ..queries import world_q
from ..queries.person_q import said_of
from ..state.carriers import Act, Claim, Said
from .test_playable_inquiry import _look
from ._forgery_use import give_a_use

pytestmark = pytest.mark.notice_off      # R07.fi B98.18: `notice_arm` ships `on`; this file reads what a bystander deposits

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


@pytest.mark.stretches(2)
def test_accounts_have_content_and_no_cohort_writes_one():
    """Seed 0, one season of two stretches, through the real chooser: the realm writes accounts, each saying something (`terms` and a `said` whose chain ends in
    its writer, into whose hand it was made), and no cohort is among the writers. CONTROL: the realm's other Record kinds are minted too, so the count is the
    branch and not an idle season."""
    w = build_realm(0)
    d = SeasonDriver(w)
    cohort = {pid: p.is_cohort for pid, p in w.persons.items()}         # of the build: a writer may have died by the season's end (v17 M.C)
    d.season(P.chooser(w, verbs=resolvable_verbs()), question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    forged = {f"rec:{a.id}" for a in w.acts if a.verb == "forge"}
    accounts = [r for r in w.records.values() if r.kind == "account" and r.id not in forged]       # B26.09: a forged copy's `terms` is the person it names, not its `said`'s subject
    assert accounts, sorted({r.kind for r in w.records.values()})
    checked = in_hand = 0
    for r in accounts:
        said, writer = r.subject_matter["said"], r.subject_matter["said"]["chain"][-1]
        assert r.subject_matter["terms"] == said["subject"], r.subject_matter
        assert not cohort[writer], writer
        if writer in w.persons:
            assert next(t.subject for t in w.tenures if t.kind == "hold" and t.object == r.id) == writer, r.id      # made into his hand; he may have let it go since (v17 M.D9)
            in_hand += 1
        checked += 1
    assert checked == len(accounts) and in_hand >= 1, (checked, in_hand)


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


@pytest.mark.stretches(2)
def test_survey_forms_only_where_the_surveyors_own_claims_name_one_faction():
    """Realm seeds 0 and 1, one season each through the real chooser: every `survey` chosen answers `faction_named` on the chooser's own claims, or is of somebody whose house their town knows (`house_of`, ED-IN-0655), AS THEY STOOD WHEN HE CHOSE (the decline), and
    each realm refuses no more than it surveys or fails. Two seeds because a survey is now rare (liking is no reason to draw one up): a floor over both keeps the check from passing with
    nothing read. CONTROL: `faction_named` answers for the faction's own Proposition and answers `None` for a person the surveyor's ledger pairs with no faction."""
    from ..queries.person_q import faction_named, house_of
    checked = 0
    for seed in (0, 1):
        w = build_realm(seed)
        d = SeasonDriver(w)
        deliberate, surveys = d.deliberate, []

        def chosen(*args, w=w, deliberate=deliberate, surveys=surveys):
            scenes = deliberate(*args)
            surveys.extend((a, faction_named(w.persons[a.actor].ledger, a.payload["subject"]) or house_of(w.persons[a.actor], a.payload["subject"])) for sc in scenes.values() for a in sc.acts if a.verb == "survey")
            return scenes
        d.deliberate = chosen
        d.season(P.chooser(w, verbs=resolvable_verbs()), question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
        assert not [a for a, faction in surveys if faction is None], (seed, surveys)
        checked += len(surveys)
        kinds = [e.kind for e in w.log]
        assert kinds.count("survey.refused") <= kinds.count("faction.surveyed") + kinds.count("survey.failed"), seed
    assert checked
    assert faction_named([], FACTION) == FACTION and faction_named([], "p_npc_001") is None


# ---- B26.09: `forge` is a false copy of a held paper -------------------------------------------------------------------------------------------------

def _plant_paper(w, kind, holder=WRITER, named=None):
    """A paper of `kind` the holder holds, its every key a plain id so the copy's falsified key is the only difference (the addressee key a one-id list);
    `named`, where given, is a real person the kind's forged key (`rosters.yaml: forged_key`) names."""
    from ..data.rosters import FORGED_KEY, RECORD_CONTENT, RECORD_KIND_KEYS
    addr = RECORD_CONTENT.get("addressee")
    content = {k: ([f"x_{kind}_{k}"] if k == addr else f"x_{kind}_{k}") for k in RECORD_KIND_KEYS[kind]}
    if named is not None:
        content[FORGED_KEY[kind]] = named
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
        rid, content = _plant_paper(w, kind, named="p_high")      # a real person, so the `to`-is-the-true-value control passes the cell and reaches `_eff_forge`'s decline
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


def test_forge_forms_only_on_a_held_paper_naming_a_person_he_thinks_ill_of():
    """A holder of a forgeable paper with a use for it (FORGERY) is offered `forge` on it, one Candidate per person he thinks ill of, to be shown to an office
    holder he sees here, and on no paper he does not hold; the paper is stamped `Paper` and not `Record`, so `comply` is not offered his held writ. CONTROL: the same world with the paper held by
    another forms no `forge` for him."""
    from ..decision.options import opening_set
    from ..state.carriers import Question, View
    w = P.tiny_world()
    rid, _ = _plant_paper(w, "dispensation")
    give_a_use(w, WRITER, READER, "p_high")
    qs = world_q.questions_for(w, w.persons[WRITER])
    assert any((rid, "Paper") in q.classes for q in qs) and not any((rid, "Record") in q.classes for q in qs), [q.classes for q in qs]
    forged = [c.operands for q in qs for c in opening_set(w.persons[WRITER], View(WRITER, [], w.fixtures.get("view_k")), q, w.fixtures) if c.verb == "forge"]
    assert {(o["to"], o["show"]) for o in forged} == {(READER, "p_high")} and all(o["subject"] == rid for o in forged), forged
    w2 = P.tiny_world()
    _plant_paper(w2, "dispensation", holder=READER)
    assert not any(("rec:paper_dispensation", "Paper") in q.classes for q in world_q.questions_for(w2, w2.persons[WRITER]))


# ---- B26.10: `destroy_record` is released, on a paper that names its holder ---------------------------------------------------------------------------

def _plant_account_on(w, holder, about, rid="rec:acct_on"):
    """An account about `about` in `holder`'s hand, with the content claim the holder's own deposit gives him (`content:account`, the paper's content frozen)."""
    from ..state.carriers import Record, Tenure
    from ..queries.person_q import content_value
    sm = {"terms": about, "said": {"subject": about, "predicate": "exists:Person", "value": 1, "confidence": 90, "chain": ("p_scribe",)}}
    w.records[rid] = Record(rid, world_q.place_of(w, holder), "account", subject_matter=sm, stages=[])
    w.add_tenure(Tenure(f"t_hold_{rid}", holder, rid, "hold", since=0))
    w.persons[holder].ledger.append(Claim(f"c_content_{rid}", holder, rid, "content:account", content_value(sm), 0, "firsthand", 100, "own"))
    return rid


def test_a_destroyed_account_cannot_be_cited():
    """The hearing world (`governance_spine.build_hearing`): the accused holds an account about himself. It is `Damning` to him, so he is offered
    `destroy_record` on it; he burns it (Success), and then NO person of the world may cite it before the bench (`world_q.filings`, the one reader of
    what a speech may cite, refuses it for every speaker). CONTROL: before the burning his own citing speech is admitted, and the accuser, who holds
    an account on the same man, is offered no burning of it (it does not name him)."""
    from ..decision.options import opening_set
    from ..harness import governance_spine as G
    from ..state.carriers import View
    from .test_sc_hearing_admission import hearing
    w, d, _case = hearing(0)
    rid = _plant_account_on(w, G.ACCUSED, G.ACCUSED)
    other = _plant_account_on(w, G.ACCUSER, G.ACCUSED, rid="rec:acct_accuser")
    cite = lambda who, key: Act(id=key, actor=who, verb="speak", payload={"subject": G.ACCUSED, "cites": (rid,)})
    assert world_q.papers_damning(w, w.persons[G.ACCUSED]) == (rid,) and world_q.papers_damning(w, w.persons[G.ACCUSER]) == ()
    burns = lambda who: [c.operands.get("subject") for q in world_q.questions_for(w, w.persons[who])
                         for c in opening_set(w.persons[who], View(who, [], w.fixtures.get("view_k")), q, w.fixtures) if c.verb == "destroy_record"]
    assert set(burns(G.ACCUSED)) == {rid} and other not in burns(G.ACCUSER), (burns(G.ACCUSED), burns(G.ACCUSER))
    assert world_q.filings(w, cite(G.ACCUSED, "sp_before")).refused is None, "control: the held account was not citable before the burning"
    out = _look(w, d, Act(id="burn", actor=G.ACCUSED, verb="destroy_record", payload={"subject": rid}), "Success")
    assert [e.kind for e in out] == ["record.destroyed"], [e.kind for e in out]
    assert rid not in w.records
    # THE ACCUSED DISCRIMINATES (admitted before, refused after); every other person, who never held it, was refused before the burning too: they are the control
    # that the burning admits nobody, not evidence of the refusal.
    assert world_q.filings(w, cite(G.ACCUSED, "sp_after")).refused is not None
    checked = 0
    for pid in w.persons:
        assert world_q.filings(w, cite(pid, f"sp_{pid}")).refused is not None, pid
        checked += 1
    assert checked == len(w.persons) >= 3


def test_a_paper_is_not_destroyed_at_failure():
    """The holder of an account about himself burns it at each band, `p_mid` standing in the same hearth: Overwhelming and Success burn it unseen
    (`record.destroyed` alone), Partial burns it and is seen (`destroy.seen` too), Failure leaves the paper and its hold standing and is seen. A seen
    burning teaches the one standing by the `destroy.seen` deed; at every band he holds who did it (his `seen` names the burner: there is no masking rule).
    CONTROL: at Success and Overwhelming the bystander holds no `destroy.seen`."""
    want = {"Overwhelming": ["record.destroyed"], "Success": ["record.destroyed"],
            "Partial": ["record.destroyed", "destroy.seen"], "Failure": ["destroy.seen"]}
    checked = 0
    for band, kinds in want.items():
        w = P.tiny_world()
        d = SeasonDriver(w)
        rid = _plant_account_on(w, WRITER, WRITER)
        out = _look(w, d, Act(id="burn", actor=WRITER, verb="destroy_record", payload={"subject": rid}), band)
        assert sorted(e.kind for e in out) == sorted(kinds), (band, [e.kind for e in out])
        burned = "record.destroyed" in kinds
        assert (rid not in w.records) == burned, band
        assert (world_q.hold_force(w, rid) is not None and world_q.hold_force(w, rid).subject == WRITER) == (not burned), band
        led = w.persons[READER].ledger
        seen = [c for c in led if c.predicate == "destroy.seen"]
        assert bool(seen) == ("destroy.seen" in kinds), (band, seen)
        assert any(c.predicate == "seen" and getattr(c.value, "who", None) == WRITER for c in led), band     # present at every band: he holds who did it (no masking rule)
        checked += 1
    assert checked == 4


# ---- B26.11: `seize` takes a warranted person's papers (the Record half) ----------------------------------------------------------------------------

def _warranted_hearing():
    """The hearing world: the accused holds an account about himself (`rec:acct_on`) and a second paper (`rec:acct_other`); the accuser, the Magistrate
    (`lo_accuser`, grant `issue` over the accused's settlement), holds a warrant (`dispensation`) naming the ACCUSED, not the paper, and his ledger holds the
    `record.given` that put the account in the accused's hand (`person_q.holders_named`'s reading)."""
    from ..harness import governance_spine as G
    from .test_in10_record_operands import _hold_document
    from .test_sc_hearing_admission import hearing
    w, d, _case = hearing(0)
    rid = _plant_account_on(w, G.ACCUSED, G.ACCUSED)
    other = _plant_account_on(w, G.ACCUSED, G.ACCUSED, rid="rec:acct_other")
    _hold_document(w, w.persons[G.ACCUSER], "dispensation", {"terms": G.ACCUSED, "to": [G.ACCUSER], "at": None, "force": None, "warrant": True}, rec_id="rec:warrant")
    for i, subj in enumerate((rid, G.ACCUSED)):
        w.persons[G.ACCUSER].ledger.append(Claim(f"c_given_{i}", G.ACCUSER, subj, "record.given", True, 0, "firsthand", 90, "own"))
    return w, d, rid, other


def _seize_act(key, rid):
    from ..harness import governance_spine as G
    return Act(id=key, actor=G.ACCUSER, verb="seize", via="lo_accuser", payload={"subject": rid})


def test_a_seized_account_is_cited_by_the_seizer():
    """FI-05-B's hearing: the Magistrate holds a warrant on the accused, not on his paper. Seizing the accused's account at `Success` moves it into the
    Magistrate's hand (`record.seized`), and then he may cite it before the bench (`world_q.filings` admits it); before the seizure he could not. At
    `Overwhelming` the taking also names where the accused's OTHER paper lies (a `held_by` Observation on the Event), and at `Success` it does not.
    CONTROLS: at `Partial` and `Failure` the paper stays with the accused, nothing is written, and the act is `seize.resisted`."""
    from ..data.requires import Observation
    from ..harness import governance_spine as G
    cite = lambda key, rid: Act(id=key, actor=G.ACCUSER, verb="speak", payload={"subject": G.ACCUSED, "cites": (rid,)})
    checked = 0
    for band in ("Overwhelming", "Success", "Partial", "Failure"):
        w, d, rid, other = _warranted_hearing()
        assert world_q.filings(w, cite("sp_before", rid)).refused is not None, "control: he could cite a paper he does not hold"
        out = _look(w, d, _seize_act("sz", rid), band)
        taken = band in ("Overwhelming", "Success")
        assert [e.kind for e in out] == (["record.seized"] if taken else ["seize.resisted"]), (band, [e.kind for e in out])
        assert world_q.hold_force(w, rid).subject == (G.ACCUSER if taken else G.ACCUSED), band
        assert (world_q.filings(w, cite("sp_after", rid)).refused is None) == taken, band
        named_other = Observation(other, "held_by", G.ACCUSED) in tuple(out[0].observed)
        assert named_other == (band == "Overwhelming"), (band, out[0].observed)
        checked += 1
    assert checked == 4


def test_no_seize_candidate_has_a_person_subject():
    """The Magistrate's warrant names a PERSON. Through the real formation (`questions_for`, `opening_set`), `seize` forms on the paper his ledger says that
    person holds (stamped `Warranted`) and on no person; `arrest`, which reads the same warrant and declares no class, forms on the man. CONTROL: with the
    ledger's `record.given` gone he knows of no paper the man holds, and `seize` forms on nothing."""
    from ..decision.options import opening_set
    from ..harness import governance_spine as G
    from ..state.carriers import View
    w, _d, rid, _other = _warranted_hearing()
    p = w.persons[G.ACCUSER]
    formed = lambda verb: [c.operands.get("subject") for q in world_q.questions_for(w, p)
                           for c in opening_set(p, View(p.id, [], w.fixtures.get("view_k")), q, w.fixtures) if c.verb == verb]
    seized = formed("seize")
    assert rid in seized and not any(w.class_of(s) == "Person" for s in seized), seized
    assert G.ACCUSED in formed("arrest"), formed("arrest")
    p.ledger[:] = [c for c in p.ledger if c.predicate != "record.given"]
    assert formed("seize") == [], formed("seize")

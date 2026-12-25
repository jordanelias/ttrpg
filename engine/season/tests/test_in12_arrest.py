"""Plan position IN-12 steps 5 and 5a (`workplans/valoria_master_workplan_v9_part5.md`), #453 §10.4 step 5 --
`arrest` and `pardon`, the loader's CLOSER CLAUSE, K-02's PARTY-GAP FOLD EDIT, and the charge (step 5a).

⚠ A PROPERTY, NOT A REALM COUNT. Every test drives the verbs on a HAND-BUILT world (`tiny_world`) through
the real fold (`SeasonDriver.resolve`); formation through the real `opening_set` / `pack_scenes`. The
realm and corpus executions are the batch's reading, not pinned here (v9 §0.5, *"Relax exit rules"*).

What each block proves, and the control that stops it passing vacuously:

  1. THE ROWS: resolvable, typed, `uncelled:`; `arrest` opens `detain`; `pardon` declares `[detain, ban]`.
  2. THE CLOSER CLAUSE (#453 §8.2): the load is red without `pardon`'s `[detain, ban]` (each kind named),
     and red on a domain naming a kind that needs no declared closer. CONTROL: the shipped table loads.
  3. K-02: a contested row may key two refusal kinds only where it keys `counterparty`; and the fold's
     party gap (S27.4, a pool under 1D, through the real fold) emits `arrest.refused` -- the counterparty
     kind -- never the union. CONTROL: the same act at pool 30 resolves to a band.
  4. THE OBSERVABLES, through the real fold: a warrant issued by `off_duke`, handed to a watchman, and his
     `arrest` through HIS seat opens `detain : prisoner -> off_duke` (THE ISSUING SEAT); the prisoner's
     `move` is `travel.blocked`; the Duke's `pardon` through `off_duke` ends it with `detention.ended` in
     `w.log`, and the same `move` then executes. A second arrest of the held man, folded at a PINNED
     winning band, is `arrest.refused` by the one-live-`detain` clause. CONTROLS: no warrant held ->
     `arrest.refused`; the watchman's `pardon` through his own seat is refused (no bench, and the edge is
     not his seat's). A warrant from an ISSUE-ONLY seat (no `determine`, so its bench could never
     `pardon`) opens no custody; the Duke's warrant beside it, in the same world, does, and is pardoned.
  5. FORMATION: `arrest` forms on a referent a held warrant names and on no other.
  6. STEP 5a, THE CHARGE: a hand-built `HOLDS` Proposition about the accused, a petition naming it (its
     `terms`), and a witness's `commit` to it executing; the witness the petition is addressed to FORMS that
     `commit` on the charge from the petition he holds (H-227's route, `terms_sourced.commit`, built at
     v10 IN-12 step 5a; B27.24 reads it through the real chooser, `test_a_witness_holding_a_petition_...`);
     a plain referent naming the petition forms none on the petition itself (`rec:pt1`, a Record).

MUTATIONS, run at the build 2026-10-22 (each RED, then restored and GREEN):
  * `loop/resolve.py::_refuse_party_gap` back to `row.emits_on_refusal` (the union) -> block 3's fold test
    RED (`['arrest.unauthorized', 'arrest.refused']`).
  * `data/verbs.py`'s K-02 narrowing dropped (`and COUNTERPARTY_CLAUSE not in by_clause`) -> the shipped
    table refuses to load (`arrest` keys two kinds): every test RED at import.
  * `pardon`'s `domain:` deleted -> block 2's first assertion IS that mutation, applied to the shipped
    table's own text (`_loads`), so it is run on every run rather than once by hand.
  * `loop/effects_migration.py::_eff_move`'s custody refusal (SC-03a's `restrained(..., DETAIN_KIND)`)
    switched off -> block 4's `travel.blocked` assertion RED (`['travel.moved']`).
  * `_eff_arrest`'s `issuing_seat` replaced by `a.via` -> block 4's issuing-seat assertion RED.
  * `_eff_arrest`'s `restrained(w, prisoner, DETAIN_KIND)` clause deleted -> block 4's pinned second
    arrest RED (`['arrest.made']`). Run 2026-10-22.
  * `_eff_arrest`'s `_may_close_custody` filter deleted -> the issue-only-seat test RED
    (`['arrest.made']`: a `detain` on `off_notary`, which no bench can close). Run 2026-10-22.
"""

from __future__ import annotations

import copy
from unittest import mock

import yaml

from ..data import verbs as VERBS
from ..data.fixtures import DEFAULT_FIXTURES
from ..data.matrix import Step, WriteClass
from ..data.rosters import PURSUIT_AXES, RESTRAINT_KINDS, table, table_meta
from ..data.verbs import _OPENERS_FROM_EFFECTS, COUNTERPARTY_CLAUSE, ELIGIBILITY_CLAUSE, VERB_TABLE, WRITE_CLAUSE
from ..decision import assemble, options as OPTIONS
from ..decision.options import seat_of
from ..harness import probes as P
from ..loop import resolve as R
from ..loop.driver import SeasonDriver, mint_token, resolvable_verbs
from ._commit_helpers import commits_at                   # B28.08: a planted `commit` folds at Success (it is drawn)
from ..seam.contest import Resolution
from ..queries import world_q
from ..state.attribution import event_by_id
from ..state.carriers import Act, Claim, Office, Question, Sensation, Tenure
from .test_in10_record_operands import _acts, _formed, _hold_document
from .test_u7_remit import JUDGE
from ._seat_at_success import writ_at_success  # noqa: F401  (the fixture; its reason is in its module)

import pytest  # noqa: E402

pytestmark = pytest.mark.usefixtures("writ_at_success")   # B21.56: a warrant is issued at Success here; `issue`'s draw is D3's test

SEAT, DUKE = "off_duke", "p_high"
WATCH, WATCHMAN = "off_watch", "p_other"       # a second seat granting `dispatch` only, at `S`
PRISONER, FAR = "p_mid", "p_king"              # inside the duchy (Hh) / outside it (R)
OPENS = ("Overwhelming", "Success", "Partial")


def _world(**fx):
    """The strong-arrester tests pass `test_u7_remit.JUDGE` (B05.99: the pool floor 30, the roller's dice only; was `pool_default`
    30 with the deleted `obstacle_model: stand_in`, which since B05.11 raised the prisoner's opposition to the same 30).
    `tiny_world` plus a watch seat (`off_watch`, rung `S`, grant `dispatch`) held by `p_other`, the
    Duke knowing the prisoner (so his `issue` passes its `terms` conjunct), one MATTER barrier run."""
    fixtures = DEFAULT_FIXTURES
    for name, value in fx.items():
        fixtures = fixtures.sweep(name, value)
    w = P.tiny_world(fixtures)
    w.offices[WATCH] = Office(WATCH, "Watch", "S", ["dispatch"], faction="Crown")
    w.add_tenure(Tenure("t_watch", WATCHMAN, WATCH, "hold", since=0))
    for who in (PRISONER, FAR):
        w.persons[DUKE].ledger.append(Claim(f"c_knows_{who}", DUKE, who, "exists:Person", 1, 0,
                                            "firsthand", 100, "own"))
    d = SeasonDriver(w)
    d.matter(mint_token(w, WriteClass.MATTER), [])
    return w, d


def _fold(w, d, *acts):
    with commits_at():                                   # B28.08: `commit` is drawn; a planted commit is plumbing here, so it folds at Success
        out = d.resolve(mint_token(w, WriteClass.ACTS), list(acts),
                        contest_max_depth=w.fixtures.get("contest_max_depth"))
    w.log.extend(out)
    return out


def _fold_at(w, d, band, act):
    """ONE contested act through the fold at a PINNED band -- the same `_fold` body the seam dispatches
    to with the band its contest decided -- so a write-clause decline is observed and never masked by a
    lost roll (`arrest.resisted`, where `_eff_arrest` never runs)."""
    w.step = Step.RESOLVE      # B32.26: `pardon` closes an edge at RESOLVE, and the gate checks the step; `arrest`'s opener is as admitted at either
    out = R._fold(d, w, mint_token(w, WriteClass.ACTS), act, Resolution(band, {}))
    w.log.extend(out)
    return out


def _kinds(events):
    return [e.kind for e in events]


def _act(key, verb, actor, via, **payload):
    return Act(id=key, actor=actor, verb=verb, via=via, payload=payload)


def _warrant_to_watchman(w, d, names=PRISONER, issuer=DUKE, seat=SEAT, key="w1"):
    """`issuer` ISSUES a warrant through `seat` (the Duke through `off_duke` by default) whose `terms`
    names `names` (the real `issue`, so the Record has a creating Event), and it is handed to the
    watchman -- planted, as `give`'s own tests own the handing: the maker's `hold` closes and the
    watchman's opens."""
    assert _kinds(_fold(w, d, _act(key, "issue", issuer, seat, subject=names, to=PRISONER))) \
        == ["dispensation.issued"]
    rid = f"rec:{key}"
    w.records[rid].subject_matter["warrant"] = True      # v17 NOTICE/2: the mark `_eff_warrant` writes; an unmarked writ is an errand and licenses no arrest
    for t in w.tenures:
        if t.kind == "hold" and t.object == rid and t.live:
            t.until = w.tick
    w.add_tenure(Tenure(f"t_{key}_watch", WATCHMAN, rid, "hold", since=w.tick))
    return rid


def _restraints(w, who=PRISONER, kind="detain"):
    return [t for t in w.tenures if t.kind == kind and t.subject == who]


# ======================================================================================
# 1 -- THE ROWS
# ======================================================================================

def test_in12_5_arrest_and_pardon_are_resolvable_typed_uncelled_rows():
    rv = resolvable_verbs()
    assert {"arrest", "pardon"} <= rv
    a, p = VERB_TABLE["arrest"], VERB_TABLE["pardon"]
    assert a.eligibility == ("remit:dispatch",) and a.counterparty == "subject" and a.contests == "a standing"
    assert a.writes_at("Success") == ("Tenure.since",) and a.writes_at("Failure") == ()
    assert a.refusal_for(COUNTERPARTY_CLAUSE) == ("arrest.refused",)
    assert set(a.emits_on_refusal) == {"arrest.unauthorized", "arrest.refused"}, "K-02: two kinds"
    assert "arrest" in _OPENERS_FROM_EFFECTS["detain"], _OPENERS_FROM_EFFECTS["detain"]
    assert p.eligibility == ("remit:determine",) and p.brute == "seat" and not p.contests and p.writes == ("Tenure.until",)
    assert p.emits == ("detention.ended", "ban.ended") and p.emits_on_refusal == ("pardon.refused",)
    assert p.requires_typed is not None, "typed on seize's precedent"
    cells, uncelled = table("alignment"), table_meta("alignment")["uncelled"]
    for verb in ("arrest", "pardon"):
        assert verb in uncelled and not [ax for ax in PURSUIT_AXES if verb in cells[ax]], verb


# ======================================================================================
# 2 -- THE CLOSER CLAUSE, AND 3a -- K-02 AT THE LOADER
# ======================================================================================

_SRC = yaml.safe_load(VERBS.VERB_TABLE_YAML.read_text())


def _loads(mutate):
    """`_load_verb_table` over the shipped table with `mutate` applied; the SystemExit text, or None."""
    doc = copy.deepcopy(_SRC)
    mutate(doc)
    with mock.patch.object(VERBS, "VERB_TABLE_YAML") as fake:
        fake.exists.return_value = True
        fake.read_text.return_value = yaml.safe_dump(doc, allow_unicode=True)
        try:
            VERBS._load_verb_table()
        except SystemExit as e:
            return str(e)
    return None


def _row(doc, verb):
    return next(r for r in doc["verbs"] if r["verb"] == verb)


def test_in12_5_the_closer_clause_is_green_only_while_pardon_declares_detain_and_ban():
    assert _loads(lambda doc: None) is None, "CONTROL: the shipped table loads"
    msg = _loads(lambda doc: _row(doc, "pardon").pop("domain"))
    assert msg and "['ban', 'detain']" in msg and "closer clause" in msg, msg
    msg = _loads(lambda doc: _row(doc, "pardon").update(domain=["detain"]))
    assert msg and "['ban']" in msg, msg
    msg = _loads(lambda doc: _row(doc, "pardon").update(domain=["detain", "ban", "hold"]))
    assert msg and "'hold'" in msg and "needs a declared closer" in msg, msg
    assert RESTRAINT_KINDS == frozenset({"detain", "ban"})


def test_in12_5_k02_a_contested_row_keys_two_kinds_only_where_it_keys_counterparty():
    def strip_counterparty(doc):
        r = _row(doc, "arrest")
        r.pop("counterparty")
        r["emits_on_refusal"].pop("counterparty")
        # B21.81: a row naming no counterparty that keys `write` takes the `write` kind at its party gap (one kind,
        # `VerbRow.party_gap_at_write`), so the row is only refused for keying two kinds when it keys no `write` either
        r["emits_on_refusal"].pop("write", None)
    msg = _loads(strip_counterparty)
    assert msg and "'arrest'" in msg and "keys no `counterparty`" in msg, msg
    # and a row that keys it may carry two kinds (`determine` given back its pre-SC-03b split)
    msg = _loads(lambda doc: _row(doc, "determine")["emits_on_refusal"].update(
        eligibility=["determine.unauthorized"]))
    assert msg is None, msg


# ======================================================================================
# 3b -- K-02 IN THE FOLD
# ======================================================================================

def test_in12_5_the_party_gap_emits_the_counterparty_kind_not_the_union():
    """S27.4 (a pool under 1D) reaches `_refuse_party_gap` through the real fold; the act was admitted
    (eligible, a person, a second party), so the kind is the counterparty clause's, `arrest.refused`, and
    not the union that would publish `arrest.unauthorized` for a seat that WAS authorized. CONTROL: the
    same act at pool 30 resolves to a band (the refusal is the pool's). B05.99 rewrite: no fixture gives a pool under one die
    since B05.25/B05.23, so the arrester's pool is PLANTED at the one pool reader (`sigma.faculty`), for him alone (was
    `pool_default` 0 and 30)."""
    import pytest
    from ..seam.wrappers import sigma
    real = sigma.faculty
    mp = pytest.MonkeyPatch()
    for pool, refused in ((0, True), (30, False)):
        w, d = _world()
        _warrant_to_watchman(w, d)
        mp.setattr(sigma, "faculty", lambda w_, p, verb, skill=None, _pool=pool: _pool if p.id == WATCHMAN else real(w_, p, verb, skill=skill))
        try:
            out = _fold(w, d, _act("a1", "arrest", WATCHMAN, WATCH, subject=PRISONER))
        finally:
            mp.undo()
        assert len(out) == 1, _kinds(out)
        if refused:
            assert _kinds(out) == ["arrest.refused"] and out[0].degree is None, _kinds(out)
            assert not _restraints(w)
        else:
            assert out[0].degree is not None, _kinds(out)
    # the one body, asked directly: a keyed row's counterparty kind; a flat row's union, unchanged
    w, d = _world()
    a = _act("pg", "arrest", WATCHMAN, WATCH, subject=PRISONER)
    assert _kinds(R._refuse_party_gap(d, w, a)) == ["arrest.refused"]
    t = _act("pg2", "speak", WATCHMAN, None, subject=PRISONER)
    assert _kinds(R._refuse_party_gap(d, w, t)) == list(VERB_TABLE["speak"].emits_on_refusal)


def test_a_contested_row_naming_no_counterparty_refuses_its_party_gap_at_write_not_the_union():
    """B21.81: `establish` and `revoke` contest a seat and name no `counterparty:`, so their party gap is an act that did not take:
    `_refuse_party_gap` emits the `write` key's one kind (`VerbRow.party_gap_at_write`, the loader's rule and the fold's one owner),
    never the row's union of several kinds -- which would publish `*.unauthorized`, `*.no_office` and the rest for clauses that held."""
    w, d = _world()
    for verb, payload in (("establish", {"subject": "S"}), ("revoke", {"office": WATCH})):
        row = VERB_TABLE[verb]
        assert not row.counterparty and row.contests and len(row.emits_on_refusal) > 1, verb
        got = _kinds(R._refuse_party_gap(d, w, _act(f"pg_{verb}", verb, DUKE, SEAT, **payload)))
        assert got == [f"{verb}.refused"] == list(row.refusal_for(WRITE_CLAUSE)), (verb, got)


# ======================================================================================
# 4 -- THE OBSERVABLES, THROUGH THE REAL FOLD
# ======================================================================================

def test_in12_5_arrest_opens_custody_on_the_issuing_seat_blocks_move_and_pardon_ends_it():
    w, d = _world(**JUDGE)
    _warrant_to_watchman(w, d)
    out = _fold(w, d, _act("a1", "arrest", WATCHMAN, WATCH, subject=PRISONER))
    assert _kinds(out) == ["arrest.made"] and out[0].degree in OPENS, (_kinds(out), out[0].degree)
    assert [e for e in w.log if e.kind == "arrest.made"]
    edge, = _restraints(w)
    assert edge.live and edge.object == SEAT, edge          # THE ISSUING SEAT, not the watch's
    # the prisoner's own journey is refused while the custody is live (SC-03a's reader)
    assert _kinds(_fold(w, d, _act("mv", "move", PRISONER, None, to="S"))) == ["travel.blocked"]
    # a second arrest of a man already held is declined at the write (one live `detain` per prisoner),
    # folded at a PINNED winning band so the effect runs and the `restrained(...)` clause is what refuses
    again = _fold_at(w, d, "Success", _act("a2", "arrest", WATCHMAN, WATCH, subject=PRISONER))
    assert _kinds(again) == ["arrest.refused"], _kinds(again)
    assert len(_restraints(w)) == 1
    # CONTROL: the arresting seat cannot pardon -- no bench (no `determine`), and not the edge's object
    assert _kinds(_fold_at(w, d, "Success", _act("p0", "pardon", WATCHMAN, WATCH, subject=PRISONER))) \
        == ["pardon.refused"]
    assert edge.live
    # the issuing seat's bench pardons: `detention.ended`, and the prisoner travels again
    assert _kinds(_fold_at(w, d, "Success", _act("p1", "pardon", DUKE, SEAT, subject=PRISONER))) == ["detention.ended"]
    assert not edge.live and [e for e in w.log if e.kind == "detention.ended"]
    assert _kinds(_fold(w, d, _act("mv2", "move", PRISONER, None, to="S"))) == ["travel.moved"]
    # a pardon with nothing left to end is refused at its write
    assert _kinds(_fold_at(w, d, "Success", _act("p2", "pardon", DUKE, SEAT, subject=PRISONER))) \
        == list(VERB_TABLE["pardon"].refusal_for(WRITE_CLAUSE))


def _stand(w, who, rung):
    """`who` stands at `rung` now: the live `contain` closes and one opens there."""
    for t in w.tenures:
        if t.kind == "contain" and t.subject == who and t.live:
            t.until = w.tick
    w.add_tenure(Tenure(f"t_stand_{who}_{rung}_{len(w.tenures)}", who, rung, "contain", since=w.tick))


def test_courts2_an_officer_arrests_only_a_man_he_is_with():
    """v17 COURTS/2: an officer who is not where the prisoner is (here, outside their hearth) is refused; one who went there is not."""
    w, d = _world()
    _warrant_to_watchman(w, d)
    _stand(w, WATCHMAN, "S")                                                  # the prisoner stays in the hearth
    out = _fold_at(w, d, "Success", _act("a_far", "arrest", WATCHMAN, WATCH, subject=PRISONER))
    assert _kinds(out) == ["arrest.refused"] and not _restraints(w), _kinds(out)
    _stand(w, WATCHMAN, "Hh")
    out = _fold_at(w, d, "Success", _act("a_near", "arrest", WATCHMAN, WATCH, subject=PRISONER))
    assert _kinds(out) == ["arrest.made"] and _restraints(w), _kinds(out)


def test_courts2_a_warrant_is_issued_only_by_a_seat_that_may_judge_the_man():
    """v17 COURTS/2: the Duke's bench (scope `D`) warrants a man of the duchy and none outside it."""
    w, d = _world()
    w.persons[WATCHMAN].tenures.append(Tenure("t_oath_w", WATCHMAN, SEAT, "oblige", since=0))
    out = _fold_at(w, d, "Success", _act("w_out", "warrant", DUKE, SEAT, subject=FAR, to=WATCHMAN))
    assert _kinds(out) == ["warrant.refused"], _kinds(out)
    out = _fold_at(w, d, "Success", _act("w_in", "warrant", DUKE, SEAT, subject=PRISONER, to=WATCHMAN))
    assert _kinds(out) == ["warrant.issued"], _kinds(out)


def test_in12_5_control_no_held_warrant_no_custody():
    """CONTROLS, each one change from the admitted arrest: the warrant names another man; the watchman
    holds no warrant at all (the Duke keeps his); a prisoner outside the watch's purview."""
    w, d = _world(**JUDGE)
    _warrant_to_watchman(w, d, names=FAR)
    assert _kinds(_fold(w, d, _act("a1", "arrest", WATCHMAN, WATCH, subject=PRISONER))) \
        == ["arrest.refused"]
    w, d = _world(**JUDGE)
    assert _kinds(_fold(w, d, _act("w1", "issue", DUKE, SEAT, subject=PRISONER, to=PRISONER))) \
        == ["dispensation.issued"]
    w.records["rec:w1"].subject_matter["warrant"] = True      # a warrant in the Duke's hand, so only WHO holds it differs
    assert _kinds(_fold(w, d, _act("a1", "arrest", WATCHMAN, WATCH, subject=PRISONER))) \
        == ["arrest.refused"]
    assert not _restraints(w)


NOTARY = "off_notary"                          # an ISSUE-ONLY seat at `D`: grants `issue`, no `determine`


def test_in12_5_a_warrant_from_an_issue_only_seat_opens_no_custody():
    """`arrest` opens a custody only on an issuing seat whose live holder passes `may_determine` over the
    prisoner -- the basis `pardon` closes under -- so it never opens a `detain` nothing can close. The
    seat: `off_notary`, granting `issue` and not `determine` (`offices.yaml`'s issue-only seats' shape).
    Folded at a PINNED winning band, so the refusal is the effect's and not a lost roll.
    POSITIVE CONTROL, same world, one change: the Duke's warrant (`off_duke` grants `determine` and its
    ground `D` holds the prisoner's `Hh`) is handed to the same watchman -- the arrest now takes the
    Duke's warrant (the first whose seat could close it), opens `detain -> off_duke`, and the Duke's
    `pardon` closes it. (`off_dicastery`, `scope_rung` None, is not a second arm: it cannot `issue` here
    -- `issue.unauthorized` -- so no warrant of its exists to test.)"""
    w, d = _world(**JUDGE)
    w.offices[NOTARY] = Office(NOTARY, "Notary", "D", ["issue"], faction="Crown")
    w.add_tenure(Tenure("t_issuer", FAR, NOTARY, "hold", since=0))
    w.persons[FAR].ledger.append(Claim("c_far_knows", FAR, PRISONER, "exists:Person", 1, 0,
                                       "firsthand", 100, "own"))
    _warrant_to_watchman(w, d, issuer=FAR, seat=NOTARY, key="wx")
    out = _fold_at(w, d, "Success", _act("a1", "arrest", WATCHMAN, WATCH, subject=PRISONER))
    assert _kinds(out) == ["arrest.refused"], _kinds(out)
    assert not _restraints(w), "a custody opened on a seat whose bench could never pardon it"
    # CONTROL: the Duke's warrant, held beside the first -- the arrest opens on the seat that can close it
    _warrant_to_watchman(w, d, key="w1")
    out = _fold_at(w, d, "Success", _act("a2", "arrest", WATCHMAN, WATCH, subject=PRISONER))
    assert _kinds(out) == ["arrest.made"], _kinds(out)
    edge, = _restraints(w)
    assert edge.live and edge.object == SEAT, edge
    assert _kinds(_fold_at(w, d, "Success", _act("p1", "pardon", DUKE, SEAT, subject=PRISONER))) == ["detention.ended"]
    assert not edge.live


def test_in12_5_pardon_ends_a_revocation_ban_through_the_revoking_seat():
    """`pardon`'s closure basis reaches every restraint whose object is the exercised seat, not only
    `arrest`'s: a `ban` on `off_duke` (planted, as IN-31's revocation would open it) ends with `ban.ended`
    -- its own kind, so no ended custody is published."""
    w, d = _world()
    w.add_tenure(Tenure("t_ban", PRISONER, SEAT, "ban", since=0))
    assert _kinds(_fold_at(w, d, "Success", _act("p1", "pardon", DUKE, SEAT, subject=PRISONER))) == ["ban.ended"]
    assert not _restraints(w, kind="ban")[0].live


# ======================================================================================
# 5 -- FORMATION
# ======================================================================================

def _arrests(w, referents, who=WATCHMAN):
    q = Question("q:arrest", "claim_landed", tuple(referents), None)
    return [c for c in _formed(w, who, q) if c.verb == "arrest"]


def test_in12_5_arrest_forms_only_on_a_person_a_held_warrant_names():
    w, d = _world(**JUDGE)
    _hold_document(w, w.persons[WATCHMAN], "dispensation",
                   {"terms": PRISONER, "to": [WATCHMAN], "at": None, "force": None, "warrant": True}, rec_id="rec_held")
    (cand,) = _arrests(w, (PRISONER, FAR))
    assert cand.subject == PRISONER
    (act,) = _acts(w, WATCHMAN, [cand])
    assert act.verb == "arrest" and act.via == WATCH, (act.verb, act.via)
    w2, _ = _world()
    assert _arrests(w2, (PRISONER, FAR)) == [], "CONTROL: formed with no warrant held"


def test_an_errand_paper_licenses_no_arrest():
    """v17 NOTICE/2 (change 7): an `issue` writ naming a man is an order, not a warrant: the fold refuses the arrest it would have licensed. CONTROL: the same
    paper carrying the mark `_eff_warrant` writes admits it, so the mark is what licenses and nothing else differs."""
    for marked, kinds in ((False, ["arrest.refused"]), (True, ["arrest.made"])):
        w, d = _world(**JUDGE)
        rid = _warrant_to_watchman(w, d)
        if not marked:
            del w.records[rid].subject_matter["warrant"]
        assert world_q.warrants_for(w, WATCHMAN, PRISONER) == ((rid,) if marked else ())
        got = _kinds(_fold_at(w, d, "Success", _act("a1", "arrest", WATCHMAN, WATCH, subject=PRISONER)))
        assert got == kinds, (marked, got)


def test_a_detained_holder_forms_and_is_admitted_no_act_through_his_seat():
    """B21.11 (A-23): a holder in custody acts through no seat. The act is the watchman's `arrest`, a
    seat-gated act (`may_warrant` -> `_seat_grants`): admitted for a FREE watchman (`arrest.made`); the
    SAME act by the same watchman under a live `detain` is refused and opens no custody; released, it is
    admitted again. The formation arm: his candidate's seat (`seat_of`) is `off_watch` free, `None`
    in custody, `off_watch` again released. The seat's own `hold` is live throughout (custody suspends,
    it does not vacate). Folded at a PINNED winning band, so a refusal is the gate's, never a lost roll.
    THE PLAN'S OWN ARM (B21 close): the Duke's `issue` through `off_duke`, an act no remit-act basis reads (eligibility `remit:issue`
    alone, `loop/resolve.py::_eligible`), admitted free, refused at eligibility under a live `detain` (red before `_eligible` asked
    `_seat_grants`: the detained arm executed), admitted again released."""
    issue = lambda w, d, key: _kinds(_fold(w, d, _act(key, "issue", DUKE, SEAT, subject=PRISONER, to=PRISONER)))
    w, d = _world(**JUDGE)
    assert issue(w, d, "i1") == ["dispensation.issued"]                          # free: admitted
    held = Tenure("t_duke_held", DUKE, WATCH, "detain", since=w.tick)
    w.add_tenure(held)
    assert issue(w, d, "i2") == list(VERB_TABLE["issue"].refusal_for(ELIGIBILITY_CLAUSE))   # in custody: refused
    assert "rec:i2" not in w.records, "the detained holder's writ was minted"
    held.until = w.tick
    assert issue(w, d, "i3") == ["dispensation.issued"] and "rec:i3" in w.records  # released: admitted again
    arrest = lambda w, d: _kinds(_fold_at(w, d, "Success", _act("a1", "arrest", WATCHMAN, WATCH, subject=PRISONER)))
    w, d = _world(**JUDGE)
    _warrant_to_watchman(w, d)
    assert arrest(w, d) == ["arrest.made"] and len(_restraints(w)) == 1          # free: admitted
    w, d = _world(**JUDGE)
    _warrant_to_watchman(w, d)
    custody = Tenure("t_custody", WATCHMAN, SEAT, "detain", since=w.tick)
    w.add_tenure(custody)
    # in custody: refused -- at eligibility since the B21 close (`_eligible` asks `_seat_grants`; was `arrest.refused` at the gate)
    assert arrest(w, d) == list(VERB_TABLE["arrest"].refusal_for(ELIGIBILITY_CLAUSE)) and not _restraints(w)
    seat, = [t for t in w.tenures if t.kind == "hold" and t.object == WATCH]
    assert seat.live, "custody suspends the seat; it does not vacate it"
    custody.until = w.tick
    assert arrest(w, d) == ["arrest.made"] and len(_restraints(w)) == 1          # released: admitted again
    w, d = _world(**JUDGE)
    _hold_document(w, w.persons[WATCHMAN], "dispensation",
                   {"terms": PRISONER, "to": [WATCHMAN], "at": None, "force": None, "warrant": True}, rec_id="rec_held")
    (cand,) = _arrests(w, (PRISONER, FAR))
    assert seat_of(w.persons[WATCHMAN], cand) == WATCH
    custody = Tenure("t_custody", WATCHMAN, SEAT, "detain", since=w.tick)
    w.add_tenure(custody)
    assert seat_of(w.persons[WATCHMAN], cand) is None
    custody.until = w.tick
    assert seat_of(w.persons[WATCHMAN], cand) == WATCH


# ======================================================================================
# 6 -- STEP 5a, THE CHARGE
# ======================================================================================

def test_in12_5a_a_hand_built_charge_a_petition_naming_it_and_a_witness_commit():
    """#453 §8.1 Charge: no new carrier -- an `utter` of a `HOLDS` Proposition whose `subject` is the
    accused, named by an accusation `petition`'s `terms` (`record_sourced_operands`' petition row), and a
    witness's testimony as his own `commit` to it. Hand-built: a computed `utter` mints `OUGHT` (the
    `mood` source #453 names as the residue). RE-RECORDED AT B27.24 to the formed chain: the witness the
    petition is addressed to FORMS `commit` on the charge from the held petition (`TERMS_SOURCED["commit"]`
    admits `petition`: `HOLDING_RECORD_KINDS`, `data/verbs.py::_load_terms_sourced`), the formation asserted
    at the end of this test; no assertion here changed."""
    w, d = _world()
    accuser, witness = DUKE, WATCHMAN
    assert _kinds(_fold(w, d, _act("u1", "utter", accuser, None, proposition="prop_charge",
                                   mood="HOLDS", subject=PRISONER, predicate="murdered the reeve",
                                   value=True))) == ["proposition.uttered"]
    charge = w.propositions["prop_charge"]
    assert charge.mood == "HOLDS" and charge.subject == PRISONER
    assert _kinds(_fold(w, d, _act("pt1", "petition", accuser, None, subject="prop_charge", to=witness,
                                   **{"from": "S"}))) == ["petition.filed"]
    assert w.records["rec:pt1"].subject_matter["terms"] == "prop_charge"
    _hold_document(w, w.persons[witness], "petition", w.records["rec:pt1"].subject_matter,
                   rec_id="rec:pt1")
    q = Question("q:charge", "claim_landed", ("rec:pt1",), None)
    # `commit` formed on the question's own referent (the petition, refused in the fold: no Proposition)
    # and never on what the petition SAYS -- the charge. v10 REM-23 (B10-05): THE FIRST HALF IS GONE BY DESIGN --
    # `commit` declares `referent_class: Proposition`, so it forms on a Proposition-classed referent alone and the
    # petition (a Record) is the wrong kind: it forms nothing on `rec:pt1` now (the wrong-kind formation the class
    # removes; measured on the REM-22 tree, `e66a22ec`, it formed on `rec:pt1` and on nothing else). The property
    # this line held -- the absence of a `commit` on the charge is not an empty formation -- needs its positive
    # control moved with it: the same witness forms `commit` on the charge when the question carries it as the
    # Proposition it is (POSITIVE CONTROL in the same call, §0.1 pt 3).
    commits = [c for c in _formed(w, witness, q) if c.verb == "commit"]
    assert not [c for c in commits if c.subject == "rec:pt1"], \
        f"REM-23: `commit` formed on the petition, a Record ({[c.subject for c in commits]})"
    q_charge = Question("q:charge_prop", "claim_landed", ("prop_charge",), None, (("prop_charge", "Proposition"),))
    assert [c.subject for c in _formed(w, witness, q_charge) if c.verb == "commit"] == ["prop_charge"], \
        "CONTROL: no `commit` formed on the charge even when the question carries it as a Proposition"
    # v10 IN-12 step 5a (H-227): THE TRIPWIRE, RE-POINTED SO IT OBSERVES. It read `commits` (formed on `q`,
    # whose `rec:pt1` is a PLAIN referent, which the terms-sourced reader never reads), so it could not redden
    # when the hole closed. The held petition reaches a question as a `Record`-classed referent
    # (`records_held_for_holding_rows`); carried so, the witness it is ADDRESSED to (`to=witness`) now
    # forms `commit` on the charge its `terms` names. OLD: `prop_charge` not among `commits` (H-227 open);
    # NEW: `prop_charge` formed from the held petition (H-227's route built, `terms_sourced.commit:
    # [dispensation, petition]`, the addressee test `person_q.addressed_to`).
    assert not [c for c in commits if c.subject == "prop_charge"], "a plain referent formed a terms commit"
    q_held = Question("q:charge_held", "claim_landed", (), None, (("rec:pt1", "Record"),))
    assert "prop_charge" in [c.subject for c in _formed(w, witness, q_held) if c.verb == "commit"], \
        "H-227: the witness addressed by the held petition forms no `commit` on the charge it names"
    out = _fold(w, d, _act("c1", "commit", witness, None, subject="prop_charge"))
    assert _kinds(out) == ["commitment.made"], _kinds(out)
    assert [t for t in w.tenures if t.kind == "commit" and t.subject == witness
            and t.object == "prop_charge" and t.live]


def _reaches_petition(w, ev) -> bool:
    """Does any Event or act on `ev`'s `causes[]` walk name a petition Record (a change receipted on one, or the act's own subject)?"""
    seen, todo = set(), list(ev.causes)
    while todo:
        cid = todo.pop()
        if cid in seen:
            continue
        seen.add(cid)
        prior = event_by_id(w, cid)
        if prior is not None:
            if any(getattr(w.records.get(c.subject), "kind", None) == "petition" for c in prior.changes):
                return True
            todo.extend(prior.causes)
        elif cid in w.acts._by_id and getattr(w.records.get(w.acts._by_id[cid].payload.get("subject")), "kind", None) == "petition":
            return True
    return False


def _charge_chain():
    """The chain, through the real fold and the real WITNESS step: the Duke's `utter` of a `HOLDS` charge; two petitions naming it, both addressed to the witness
    (his, and one the outside man `p_king` filed and holds himself); the witness holds his and carries it (docketed). Returns `(w, d, formed)`; `formed(who, rec)` is
    `(the acts probes.chooser forms, the question, the scenes)` for `who` on the question `questions_for` hands him that carries `rec` as a `Record`."""
    w, d = _world()
    events = _fold(w, d, _act("u1", "utter", DUKE, None, proposition="prop_charge", mood="HOLDS", subject=PRISONER, predicate="murdered the reeve", value=True))
    events += _fold(w, d, _act("pt1", "petition", DUKE, None, subject="prop_charge", to=WATCHMAN, **{"from": "S"}))
    events += _fold(w, d, _act("pt2", "petition", FAR, None, subject="prop_charge", to=WATCHMAN, **{"from": "S"}))
    assert _kinds(events) == ["proposition.uttered", "petition.filed", "petition.filed"], _kinds(events)
    for t in w.tenures:                                         # handed to the witness -- planted, as `_warrant_to_watchman` does; `give`'s own tests own the handing
        if t.kind == "hold" and t.object == "rec:pt1" and t.live:
            t.until = w.tick
    w.add_tenure(Tenure("t_pt1_witness", WATCHMAN, "rec:pt1", "hold", since=w.tick))
    events += _fold_at(w, d, "Success", _act("ca1", "carry", WATCHMAN, None, subject="rec:pt1"))        # docketed by the real `carry`
    assert _kinds(events)[-1] == "petition.carried" and world_q.docketed(w, "prop_charge")[0]["petition"] == "rec:pt1"
    assert d.witness(mint_token(w, WriteClass.INTERIOR), events), "WITNESS deposited nothing"          # the witness's content claim is the real deposit, not planted
    w.step = Step.DELIBERATE

    def formed(who, rec):
        p = w.persons[who]
        q = next(q for q in world_q.questions_for(w, p) if (rec, "Record") in q.classes)
        scenes = P.chooser(w, only=who, verbs=frozenset({"commit"}))(p, assemble(p, q, w.fixtures.get("view_k")), Sensation(), lambda: 5)
        return [a for s in scenes for a in s.acts], q, scenes
    return w, d, formed


def _fold_scenes(w, d, scenes):
    """RESOLVE over the chooser's scenes, each act stamped with its scene as DELIBERATE's release does (`loop/deliberate.py`, `a.scene = sc.id`), so `causes[]` cites the occasion."""
    for s in scenes:
        for a in s.acts:
            a.scene = s.id
    with commits_at():                                   # B28.08: `commit` is drawn; a planted commit is plumbing here, so it folds at Success
        out = d.resolve(mint_token(w, WriteClass.ACTS), [a for s in scenes for a in s.acts], w.fixtures.get("contest_max_depth"), scenes={s.id: s for s in scenes})
    w.log.extend(out)
    return out


def test_a_witness_holding_a_petition_commits_to_the_charge_it_names():
    """B27.24 (H-227), through the real chooser (`_charge_chain`): `probes.chooser` forms the witness's `commit` on the charge (`prop_charge`) and never on the
    petition (the register's measured failure), and the fold executes it. THE ROUTE IS ISOLATED IN A SECOND WORLD, because the question also stamps the charge
    as a heard `Proposition` (`propositions_heard`: a held document whose `terms` name one), so the first arm cannot tell which route formed it: with that
    term blanked the held petition alone forms it, `causes[]` then reach the petition (the claim_landed occasion, `world_q.occasioned_by`), and with
    `terms_sourced.commit` cut back to `dispensation` as well nothing forms. CONTROL: `p_king`, holding the petition he filed (addressed to the witness), forms
    nothing from it."""
    w, d, formed = _charge_chain()
    acts, q, scenes = formed(WATCHMAN, "rec:pt1")
    assert [a.payload["subject"] for a in acts] == ["prop_charge"], [(a.verb, a.payload) for a in acts]    # on the charge; never on the petition
    assert _kinds(_fold_scenes(w, d, scenes)) == ["commitment.made"]
    w, d, formed = _charge_chain()
    # B25.05: a held petition is itself an occasion (`petition_held`: `petitions_held` stamps its terms as the class `World.class_of` gives them, here `Proposition`), a second
    # route the question stamps the charge by; blanked beside `propositions_heard`, so what is left to form the `commit` is `terms_sourced.commit`'s petition route alone.
    with mock.patch.object(world_q, "propositions_heard", lambda w_, p_: ()), mock.patch.object(world_q, "petitions_held", lambda w_, p_: ()):
        acts, q, scenes = formed(WATCHMAN, "rec:pt1")
        assert "prop_charge" not in [r for r, _k in q.classes], q.classes                   # no other route stamps it: the held petition is the only one left
        assert [a.payload["subject"] for a in acts] == ["prop_charge"], "the held petition alone formed no commit on its charge"
        out = _fold_scenes(w, d, scenes)
        assert _kinds(out) == ["commitment.made"] and _reaches_petition(w, out[0]), (_kinds(out), out[0].causes)
        ctl, qc, _ = formed(FAR, "rec:pt2")
        assert "prop_charge" not in [r for r, _k in qc.classes] and ctl == [], [(a.verb, a.payload) for a in ctl]
        with mock.patch.object(OPTIONS, "TERMS_SOURCED", {**OPTIONS.TERMS_SOURCED, "commit": ("dispensation",)}):
            assert formed(WATCHMAN, "rec:pt1")[0] == [], "a commit formed with the terms route cut: the arm observes nothing"

"""v10 IN-61 -- RS-27 SUCCESSION: THE HEIR IS A TITLE, THE THRONE IS THE HEIR'S OWN CLAIM (B10-09).

Jordan 2026-10-14: *"designated heir is not a verb but a status or title. the heir still has to claim
their throne"*. Built: `off_king` basis `inheritance`, `off_heir` basis `appointed` (`offices.yaml`);
`rosters.yaml: successions {off_king: off_heir}` and `inheritance` in `conferral_bases`;
`state/gate.py::FILLED_BY` keyed by gate basis with its first narrowing only (`inheritance` -> the claim
basis; refused to `conferral`, so `may_fill` refuses an inheritance seat), `REVOCATION_DISPOSAL
["inheritance"]: None`, both refused at import unless total; the `succeed` row as the heir's claim --
admitted iff the seat has no live `hold` and the actor holds its `successions` title -- whose ONE write
opens every vacant seat naming that title and, taking outright, closes the title (a Partial keeps it). H-217's `succession` arrangement, the
`_disposal` hold site and the contested-succession arms are CR-35's (B10-17), not tested here.

EVERY ARM BELOW FAILS IF THE MECHANISM IS WRONG; each says which conjunct it observes. The hand-built
arms go through the REAL fold (`SeasonDriver.resolve`) and the real write gate; the planted-`release`
arm runs a real season after CR-26's `release` route (`test_in61_heir_hears_vacancy.py`).
"""
from __future__ import annotations

import copy

import pytest

from ._every_reason import every_reason
from ..data.matrix import Step, WriteClass
from ..data.instruments import forms_made_by
from ..data.rosters import CONFERRAL_BASES, SUCCESSIONS
from ..decision import choose as CH
from ..gaps import Unspecified
from ..boot.realm import build_realm
from ..loop.driver import SeasonDriver, mint_token
from ..loop.matter import _die
from ..state import gate as G
from ..decision import assemble
from ..decision.options import opening_set
from ..queries import world_q
from ..state.carriers import Act, Claim, Proposition, Tenure, Term, View
from ..state.ids import H
from ._seat_at_success import seat_at_success, writ_at_success  # noqa: F401  (the fixtures; their reason is in their module)
from .test_u7_remit import DUKE, PARTY, SEAT, _act as _u7_act, _fold, _world
from .test_in61_heir_hears_vacancy import _holder, _one_season
from .test_in12_arrest import _fold_at

THRONE, TITLE, DUCHY = "off_king", "off_heir", "off_duke_valorsmark"


def _realm(seed=0):
    w = build_realm(seed)
    king, heir = _holder(w, THRONE), _holder(w, TITLE)
    assert king and heir and king != heir, "fixture: no distinct throne-holder and heir"
    w.persons[heir].born = w.tick - G._majority(w)   # v19: these arms test the claim, so the heir is of age (a child waits on the widow regent: `test_v19_succession.py`)
    return w, SeasonDriver(w), king, heir


def _act(w, d, actor, verb, n, **payload):
    """One hand-built act through the REAL fold at RESOLVE; returns the Events' kinds."""
    w.step = Step.RESOLVE
    w.frozen = False
    out = d.resolve(mint_token(w, WriteClass.ACTS), [Act(id=f"in61_{n}", actor=actor, verb=verb,
                                                         payload=payload)],
                    contest_max_depth=w.fixtures.get("contest_max_depth"))
    return [e.kind for e in out]


def _vacate_by_release(w, d, king):
    kinds = _act(w, d, king, "release", "rel", subject=THRONE)
    assert _holder(w, THRONE) is None and king in w.persons, f"the release did not vacate: {kinds}"
    return kinds


def _live_hold(w, who, seat):
    return any(t.kind == "hold" and t.live and t.subject == who and t.object == seat for t in w.tenures)


# --- THE CLAIM EXECUTES (the exit), AND THE TITLE IS SPENT BY IT ---------------------------------

@pytest.mark.usefixtures("seat_at_success")       # B21.14: the claim's write, not its draw (C3's test)
def test_the_heir_claims_the_vacant_throne_and_his_title_closes_in_the_same_act():
    """EXIT: the throne vacated, the title-holder's `succeed` opens the throne's `hold` for him, through
    the real fold. FALSIFIER: *the claimant's `off_heir` hold still live after the claim* -- asserted
    closed. The new `hold` carries the throne's grant (`World.add_tenure` stamps it)."""
    w, d, king, heir = _realm()
    _vacate_by_release(w, d, king)
    kinds = _act(w, d, heir, "succeed", "claim", subject=THRONE)
    assert "succession.refused" not in kinds, kinds
    assert {"succession.claimed", "tenure.closed"} <= set(kinds) and "tenure.opened" not in kinds, kinds
    assert _holder(w, THRONE) == heir, "the claim did not seat the heir"
    assert not _live_hold(w, heir, TITLE), "the claimant's title is still live after the claim"
    assert _holder(w, TITLE) is None, "the title passed to somebody (one title deep)"
    new = next(t for t in w.tenures if t.kind == "hold" and t.live and t.object == THRONE)
    assert set(w.offices[THRONE].remit_acts) <= set(new.granted_acts), new.granted_acts


def test_a_claim_on_a_held_throne_is_refused():
    """FALSIFIER: *a claim on a held throne admitted*. The King lives and sits; the heir's claim is
    refused at the precondition (`may_claim`'s vacancy conjunct) and moves nothing."""
    w, d, king, heir = _realm()
    kinds = _act(w, d, heir, "succeed", "held", subject=THRONE)
    assert kinds == ["succession.refused"], kinds
    assert _holder(w, THRONE) == king and _live_hold(w, heir, TITLE)


def test_a_claim_by_anyone_but_the_title_holder_is_refused_at_the_fold_and_at_the_gate():
    """FALSIFIER: *a hold opened through `inheritance` for an actor who does not hold the registered heir
    seat*. (1) The fold: every other living seat-holder's `succeed` on the vacant throne is refused.
    (2) The gate itself, below the precondition: a non-heir's own `hold` on the throne, opened in the same
    write that ended his OWN seat-`hold` (a released licence for a different title), is refused by every
    basis; the SAME write by the heir, ending `off_heir`, is admitted (the control: the gate is not
    refusing every opening)."""
    w, d, king, heir = _realm()
    _vacate_by_release(w, d, king)
    # B21.16: THE LISTED TITLES' HOLDERS MAY NOW CLAIM TOO (HAPPENINGS-B), so "anyone but" is anyone who holds none of them
    titled = {t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object in SUCCESSIONS[THRONE]}
    assert heir in titled and len(titled) >= 2, titled
    others = sorted({t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object in w.offices
                     and t.subject not in titled})
    assert len(others) >= 5, others
    for i, p in enumerate(others):
        assert _act(w, d, p, "succeed", f"other{i}", subject=THRONE) == ["succession.refused"], p
    assert _holder(w, THRONE) is None

    def judged(who, title_seat):
        own = next(t for t in w.tenures
                   if t.kind == "hold" and t.live and t.subject == who and t.object == title_seat)
        was = copy.copy(own)                            # a detached copy from before (`was`)
        own.until = w.tick                              # the write's closure of his own seat-hold (T-m)
        nt = Tenure(H(w.world_seed, w.tick, who, f"hold:{THRONE}"), who, THRONE, "hold", w.tick)
        try:
            return G.refuse_unauthored(w, [(nt, None), (own, was)], who, None, frozenset())
        finally:
            own.until = None
    stranger = next(p for p in others
                    if any(t.kind == "hold" and t.live and t.subject == p and t.object in w.offices
                           for t in w.tenures))
    stranger_seat = next(t.object for t in w.tenures
                         if t.kind == "hold" and t.live and t.subject == stranger and t.object in w.offices)
    refused = judged(stranger, stranger_seat)
    assert [t.object for t, _ in refused] == [THRONE], refused     # his own closure passes (T-m)
    assert judged(heir, TITLE) == [], "the heir's claim write is refused by the gate: the control fails"


def test_no_seat_may_confer_the_vacant_throne():
    """FALSIFIER: *a `confer` of the vacant throne by the Widow Regent (or any seat) admitted*. `may_fill`
    refuses an `inheritance` seat through EVERY seat in the realm, and a hand-built `confer` through the
    Regent's seat is refused in the fold. CONTROL: the same seats with the throne's basis read as
    `appointed` -- at least one of them may fill it, so the refusal is the basis, not a purview miss."""
    w, d, king, heir = _realm()
    _vacate_by_release(w, d, king)
    off = w.offices[THRONE]
    seated = [(t.subject, t.object) for t in w.tenures
              if t.kind == "hold" and t.live and t.object in w.offices]
    assert len(seated) >= 20, len(seated)
    assert not any(G.may_fill(w, who, via, off) for who, via in seated)
    regent = _holder(w, "off_widow_regent")
    kinds = _act(w, d, regent, "confer", "conf", subject=THRONE, to=heir)
    assert kinds == ["confer.refused"], kinds
    assert _holder(w, THRONE) is None
    off.conferral = "appointed"                        # the control: the basis, not the purview
    try:
        assert any(G.may_fill(w, who, via, off) for who, via in seated), "no seat reaches the throne"
    finally:
        off.conferral = "inheritance"


def test_with_king_and_heir_removed_someone_may_claim_the_throne():
    """B21.16 (`U5d_FA_owed_edits` §1, restating `pf1_static.py`): THE BUILT REALM WITH THE KING AND THE HEIR REMOVED THROUGH `_die`:
    at least one person may claim `off_king` (`G.may_claim`, over the seats each holds), and none of them is the dead heir. Before
    `successions` listed more than the heir this read zero eligible claimants (F-PES-FA-11)."""
    w, d, king, heir = _realm()
    throne = w.offices[THRONE]

    def claimants():
        return sorted(p for p in w.persons if G.may_claim(w, p, throne, {t.object for t in w.seat_holds(p)}))
    # B21.67's CONTROL: with the King alive the throne is not claimable (no vacancy), so the read below is the vacancy's, not a
    # predicate that is true of everyone.
    assert _holder(w, THRONE) == king and claimants() == [], "the throne is claimable with its King alive"
    w.step = Step.MATTER
    w._emitted_by_write = []
    for who in (king, heir):
        _die(w, mint_token(w, WriteClass.MATTER), who)
    assert _holder(w, THRONE) is None and heir not in w.persons
    assert claimants(), "zero eligible claimants: the throne is stranded"


# --- THE ONE-ACT CLAIM: TWO SEATS, ONE TITLE ----------------------------------------------------

@pytest.mark.usefixtures("seat_at_success")       # B21.14: the claim's write, not its draw (C3's test)
def test_one_claim_opens_every_vacant_seat_that_names_the_title_and_closes_the_title():
    """THE ONE-ACT FALSIFIER (the second decision round's): the King dies holding BOTH `off_king` and
    `off_duke_valorsmark`, and both seats name the heir's title (`off_duke_valorsmark`'s row shipped at B21.51,
    so nothing is planted here; it was, until then). ONE `succeed`
    on the throne opens both seats and closes the title: one act, one write. A second claim, now that both
    are held, is refused (first valid claim wins)."""
    w, d, king, heir = _realm()
    assert _holder(w, DUCHY) == king, "fixture: the King no longer holds the Crown's duchy"
    assert TITLE in SUCCESSIONS[DUCHY] and w.offices[DUCHY].conferral == "inheritance", "fixture: the duchy passes with the throne"
    w.step = Step.MATTER
    w._emitted_by_write = []
    _die(w, mint_token(w, WriteClass.MATTER), king)
    assert king not in w.persons and _holder(w, THRONE) is None and _holder(w, DUCHY) is None
    assert G.claimable_seats(w, heir, {TITLE}) == tuple(sorted((THRONE, DUCHY)))
    kinds = _act(w, d, heir, "succeed", "both", subject=THRONE)
    assert "succession.refused" not in kinds, kinds
    assert _holder(w, THRONE) == heir and _holder(w, DUCHY) == heir, "one claim did not open both seats"
    assert _holder(w, "off_lord_terr_T1") == heir, "v19 DEPUTIES: the dead King's own town did not go with the claim"
    assert not _live_hold(w, heir, TITLE), "the title was not closed by the claim"
    opened = [t for t in w.tenures if t.kind == "hold" and t.subject == heir and t.since == w.tick
              and t.object in (THRONE, DUCHY)]
    assert len(opened) == 2, opened
    assert _act(w, d, heir, "succeed", "again", subject=DUCHY) == ["succession.refused"]


def test_a_half_won_claim_keeps_the_title_and_the_heir_claims_again_when_the_term_lapses():
    """v17 L6 (ED-FA-0080) (verb design, change 5): a Partial takes the throne for `provisional_term` only, so it may not destroy the heir's
    title. The claim folds at a pinned Partial: a termed `hold`, the title still live, nothing closed. At the term MATTER lapses
    the hold and the heir, still titled, claims again; that Success lays the title down. FALSIFIER: the tree before closed the
    title at Partial, so the lapsed throne had no claimant."""
    w, d, king, heir = _realm()
    _vacate_by_release(w, d, king)
    n = w.fixtures.get("provisional_term")
    assert n is not None, "fixture: the Partial is not provisional at the control"
    out = _fold_at(w, d, "Partial", _u7_act("fa80_half", "succeed", None, heir, subject=THRONE))
    assert [e.kind for e in out] == ["succession.claimed"], [e.kind for e in out]
    hold = next(t for t in w.tenures if t.kind == "hold" and t.live and t.object == THRONE)
    assert hold.subject == heir and hold.term is not None and hold.term.matures_at == w.tick + n, hold
    assert _live_hold(w, heir, TITLE), "the half-won claim destroyed the heir's title"
    w.step, w.tick = Step.MATTER, hold.term.matures_at
    n_log = len(w.log)
    d.matter(mint_token(w, WriteClass.MATTER), None)
    assert _holder(w, THRONE) is None and _live_hold(w, heir, TITLE), "the provisional reign did not lapse to a titled heir"
    d.witness(mint_token(w, WriteClass.INTERIOR), list(w.log[n_log:]))     # the lapse reaches his ledger by WITNESS
    p = w.persons[heir]
    offered = {c.subject for q in world_q.questions_for(w, p)
               for c in opening_set(p, View(heir, [], w.fixtures.get("view_k")), q, w.fixtures) if c.verb == "succeed"}
    assert THRONE in offered, f"the half-won heir is not offered the claim again: {sorted(offered)}"
    out = _fold_at(w, d, "Success", _u7_act("fa80_again", "succeed", None, heir, subject=THRONE))
    assert {e.kind for e in out} == {"succession.claimed", "tenure.closed"}, [e.kind for e in out]
    assert _holder(w, THRONE) == heir and not _live_hold(w, heir, TITLE)


def test_the_gate_admits_a_kept_title_only_for_a_termed_opening():
    """The licence itself, below the effect: with `off_heir` still held and nothing closed, the heir's own TERMED `hold` on the
    vacant throne is admitted and the UNTERMED one is refused (a title that passes a seat licenses a permanent taking only by
    its closure)."""
    w, d, king, heir = _realm()
    _vacate_by_release(w, d, king)

    def refused(term):
        nt = Tenure(H(w.world_seed, w.tick, heir, f"hold:{THRONE}"), heir, THRONE, "hold", w.tick, term=term)
        return G.refuse_unauthored(w, [(nt, None)], heir, None, frozenset())

    assert refused(None), "an untermed seat was taken with the passing title still held"
    assert not refused(Term(matures_at=w.tick + 2, declared_by="a_claim")), "the termed claim was refused"


# --- A THRONE VACATED BY ITS HOLDER'S `release` REACHES THE HEIR, WHO FORMS THE CLAIM -------------

def test_a_throne_released_by_its_holder_reaches_the_heir_and_he_forms_the_claim(monkeypatch):
    """The `release` route IN-61's GATE names, CR-26's `_plant` shape: the King's own `release` of the
    throne through the real fold, the real WITNESS, then a real season. The heir is handed a question
    naming the vacant throne (CR-26's chain) and FORMS `succeed` on it (`confer`'s `referent_class: Office`
    machinery, narrowed by `own_title_declines`). NO PERSON FORMS IT WITHOUT A LISTED TITLE at the moment he forms it (the narrowing: everybody heard
    of the throne by the chronicle); a title handed over mid-season counts, the released King's `off_heir` among them. Whether he then executes it is the scorer's draw; it is recorded,
    not asserted: the execution half was asserted only `if claimed:`, and this fixture's season does
    not claim, so it was deleted (the claim's execution is asserted in the tests around this one)."""
    w, d, king, heir = _realm()
    w.step = Step.RESOLVE
    w.frozen = False
    events = d.resolve(mint_token(w, WriteClass.ACTS),
                       [Act(id="in61_rel", actor=king, verb="release", payload={"subject": THRONE})],
                       contest_max_depth=w.fixtures.get("contest_max_depth"))
    assert _holder(w, THRONE) is None and king in w.persons
    w.log.extend(events)
    w.step = Step.WITNESS
    d.witness(mint_token(w, WriteClass.INTERIOR), events)
    formed, untitled = [], []
    orig = CH.opening_set

    def spy(p, v, q, fx):
        out = orig(p, v, q, fx)
        claims = [(p.id, c.subject) for c in out if c.verb == "succeed" and c.subject == THRONE]     # v19 JOINING: other posts empty in play, and are claimed
        formed.extend(claims)
        # the title as he holds it when he forms the claim: a season can hand one over before he does (here the heir confers `off_heir` on the King who released)
        if claims and not any(t.kind == "hold" and t.live and t.object in SUCCESSIONS[THRONE] for t in p.tenures):
            heired = world_q.estates_named(w, p)          # a dead person's lands and papers are claimed by inheritance, with no title (B37p.03)
            untitled.extend(c for c in claims if c[1] not in heired)
        return out
    monkeypatch.setattr(CH, "opening_set", spy)
    _one_season(w, d)
    assert (heir, THRONE) in formed, f"the heir never formed the claim; formed: {formed}"
    assert not untitled, f"somebody who holds no listed title formed a claim: {untitled}"   # B21.16: any listed title
    claimed = _holder(w, THRONE) == heir
    print(f"\nIN-61 RELEASE ARM: heir {heir} formed `succeed` on {THRONE} {formed.count((heir, THRONE))} "
          f"time(s); executed in the season: {'yes' if claimed else 'no'}")


# --- B10-09 CLOSE (antagonist, Phase 1): THE CLAIM'S REMAINING GUARDS ---------------------------------

def test_a_banned_heir_is_refused_the_claim_and_admitted_once_the_ban_ends():
    """C-F1: both existing seat-opening routes refuse a man under a live `ban` (`_eff_confer` declines him,
    `_req_oblige` clause 5); the claim route read no restraint. FALSIFIER: the banned heir's `succeed` on the
    vacant throne is refused and moves nothing. CONTROL: the same heir, the ban ended, is seated."""
    from ..queries.world_q import BAN_KIND
    w, d, king, heir = _realm()
    _vacate_by_release(w, d, king)
    ban = Tenure("t_ban_heir", heir, "off_king", BAN_KIND, 0)
    w.add_tenure(ban)
    assert _act(w, d, heir, "succeed", "banned", subject=THRONE) == ["succession.refused"]
    assert _holder(w, THRONE) is None and _live_hold(w, heir, TITLE)
    ban.until = w.tick                                    # the ban ends
    kinds = _act(w, d, heir, "succeed", "freed", subject=THRONE)
    assert "succession.refused" not in kinds and _holder(w, THRONE) == heir, kinds


def test_the_openers_derivation_credits_succeed_with_opening_a_hold():
    """FIDELITY-F4: `succeed` opens the throne with a LITERAL `Tenure(..., "hold")` so `data/verbs.py::
    _OPENERS_FROM_EFFECTS` derives it (else a claimed seat is never credited to its ending in
    `world_q.endings_reached`). Every sibling opener asserts its membership; a later edit that
    parameterised the kind would otherwise drop it silently."""
    from ..data.verbs import _OPENERS_FROM_EFFECTS
    assert "succeed" in _OPENERS_FROM_EFFECTS["hold"], sorted(_OPENERS_FROM_EFFECTS["hold"])


def test_establish_refuses_a_seat_only_the_claim_opens_that_no_title_passes():
    """C-F3: `_req_establish` exists to refuse "an office that exists and can never be filled". A new seat
    whose conferral is `inheritance`, filled by the claim alone, with no `successions` title, is exactly that;
    `check_successions` reads `offices.yaml` rows only, so it never sees a runtime-founded one. FALSIFIER:
    `has_filler` is False for it. CONTROL: the shipped throne (a title passes it) and an `appointed` seat
    both have a filler."""
    import dataclasses
    w, d, king, heir = _realm()
    throne = w.offices[THRONE]
    assert G.has_filler(throne) and G.has_filler(w.offices[TITLE])
    orphan = dataclasses.replace(throne, id="off_orphan_claim_seat")
    assert orphan.conferral == "inheritance" and orphan.id not in SUCCESSIONS
    assert not G.has_filler(orphan)


def test_a_computed_or_hand_built_establish_of_an_unfillable_inheritance_seat_is_refused():
    """C-F3, THROUGH THE PREDICATE: the same defect reached by `_req_establish`. A founding act whose
    `conferral` is `inheritance` names a seat only the claim opens, and no `successions` title passes a new
    id, so it is refused; the identical founding with `appointed` is admitted (the control). PLANTED FAILURE:
    with `has_filler` patched to True the refusal goes."""
    from ..loop import predicates as _preds
    from .test_governance_build import _establish_world, _founding
    w, d = _establish_world()
    control = Act(id="e_ok", actor="p_high", verb="establish", payload=_founding(), via="off_duke")
    orphan = Act(id="e_orphan", actor="p_high", verb="establish", payload=_founding(conferral="inheritance"),
                 via="off_duke")
    assert _preds._req_establish(w, control), "control: the appointed founding is not admitted"
    assert not _preds._req_establish(w, orphan), "an unfillable inheritance seat was admitted"
    _preds.has_filler, was = (lambda off: True), _preds.has_filler
    try:
        assert _preds._req_establish(w, orphan), "planted failure: the refusal does not come from has_filler"
    finally:
        _preds.has_filler = was


# --- THE IMPORT CHECKS: TOTAL OVER `conferral_bases`, REFUSED OTHERWISE ----------------------------

def test_the_shipped_mappings_pass_their_import_checks():
    """CONTROL for the refusals below: the shipped `FILLED_BY`, `REVOCATION_DISPOSAL` and `successions`
    pass, and `FILLED_BY` carries the first narrowing exactly (`inheritance` -> the claim basis, never `conferral`). RE-RECORDED AT v12
    B21c.02 (v11 CR-35): `elected` and `inheritance` gain the determination's election arm (`determination`, `may_elect`); `elected` keeps
    `conferral` until CR-35 (8) (B21c.03)."""
    G.check_filled_by()
    G.check_revocation_disposal()
    G.check_successions()
    assert set(G.FILLED_BY) == set(CONFERRAL_BASES) | {None} and "inheritance" in CONFERRAL_BASES
    assert G.FILLED_BY[None] == frozenset(), "a seat declaring no basis is filled by something"
    assert G.FILLED_BY["inheritance"] == {G.CLAIM, G.DETERMINATION}
    assert G.FILLED_BY["elected"] == {G.CONFERRAL, G.DETERMINATION}
    assert all(G.FILLED_BY[b] == {G.CONFERRAL} for b in ("appointed", "annex"))
    assert G.REVOCATION_DISPOSAL["inheritance"] is None


def test_the_conferral_basis_mappings_refuse_every_gap_at_import(monkeypatch):
    """The import checks of `FILLED_BY` and `REVOCATION_DISPOSAL` refuse every gap."""
    def a_filled_by_missing_a_conferral_basis_is_refused_at_import(monkeypatch):
        monkeypatch.delitem(G.FILLED_BY, "inheritance")
        with pytest.raises(Unspecified, match="seat openers"):
            G.check_filled_by()

    def a_basis_missing_from_revocation_disposal_is_refused_at_import(monkeypatch):
        monkeypatch.delitem(G.REVOCATION_DISPOSAL, "inheritance")
        with pytest.raises(Unspecified, match="revocation disposals"):
            G.check_revocation_disposal()

    def a_new_conferral_basis_with_neither_mapping_is_refused_by_both_checks(monkeypatch):
        """A COPIED roster with a fifth basis, the shipped file untouched: both mappings now miss it, and each
        check refuses on its own."""
        monkeypatch.setattr(G, "CONFERRAL_BASES", frozenset(CONFERRAL_BASES) | {"tanistry"})
        with pytest.raises(Unspecified, match="seat openers"):
            G.check_filled_by()
        with pytest.raises(Unspecified, match="revocation disposals"):
            G.check_revocation_disposal()

    def a_filled_by_naming_a_basis_that_opens_no_seat_is_refused(monkeypatch):
        monkeypatch.setitem(G.FILLED_BY, "inheritance", frozenset({G.HANDOVER}))
        with pytest.raises(Unspecified, match="name no basis that opens a seat"):
            G.check_filled_by()

    failures = []
    cases = (a_filled_by_missing_a_conferral_basis_is_refused_at_import, a_basis_missing_from_revocation_disposal_is_refused_at_import, a_new_conferral_basis_with_neither_mapping_is_refused_by_both_checks, a_filled_by_naming_a_basis_that_opens_no_seat_is_refused,)
    for case in cases:
        try:
            with monkeypatch.context() as m:
                case(m) if case.__code__.co_argcount else case()
        except (AssertionError, pytest.fail.Exception) as exc:
            failures.append(f"{case.__name__}: {exc}")
    assert not failures, failures


def test_a_succession_on_a_seat_the_claim_does_not_open_is_refused(monkeypatch):
    """`successions` against `offices.yaml`: a key whose row is `appointed` (the claim does not open it),
    and an `inheritance` row with no key (a seat nobody can ever fill), each refuse."""
    monkeypatch.setitem(SUCCESSIONS, "off_widow_regent", (TITLE,))
    with pytest.raises(Unspecified, match="the claim does not open it"):
        G.check_successions()
    monkeypatch.delitem(SUCCESSIONS, "off_widow_regent")
    monkeypatch.delitem(SUCCESSIONS, DUCHY)   # not a head seat: a head seat with no row is its house officers' to claim (v19)
    with pytest.raises(Unspecified, match="no title passes it"):
        G.check_successions()


# --- B21.66 (`IS-B3-FA-06`): A SUCCESSOR CONFIRMS HIS PREDECESSOR'S WRITS OR LETS THEM LAPSE ----------------

HEIR_OF_DUCHY, TERMS = "p_low", "prop_w"


def _writ_then_succession(heard=True):
    """`test_u7_remit._world` (the Duke on `off_duke`, whose remit grants `issue`): the Duke issues a writ ordering the Proposition
    `prop_w` of `p_mid`, then his hold closes and `p_low` takes the seat. `heard` plants the content claim a hearer of the decree holds
    (A-21), a claim on `prop_w` itself (`issue`'s `terms` conjunct asks one) and a duty-taken claim on `p_mid` (`commanded_read`).
    Returns `(w, d, rid)`."""
    w, d = _world()
    w.propositions[TERMS] = Proposition(TERMS, "OUGHT", "subj_w", "prop_w ought", True, 0)
    w.persons[DUKE].ledger.append(Claim("c_terms", DUKE, TERMS, "proposition.uttered", True, 0, "firsthand", 100, "own", doer="p_x"))
    out = _fold(w, d, _u7_act("w1", "issue", subject=TERMS, to=PARTY))
    rid = next(c.subject for c in out[0].changes if c.subject in w.records)
    _hand_over(w)
    if heard:
        heir = w.persons[HEIR_OF_DUCHY]
        heir.ledger += [Claim("c_writ", HEIR_OF_DUCHY, rid, "content:dispensation", dict(w.records[rid].subject_matter), 0, "told", 100,
                              "own", doer=DUKE, chain=(DUKE,)),
                        Claim("c_terms_h", HEIR_OF_DUCHY, TERMS, "proposition.uttered", True, 0, "firsthand", 100, "own", doer="p_x"),
                        Claim("c_knows", HEIR_OF_DUCHY, PARTY, "exists:Person", 1, 0, "firsthand", 100, "own"),
                        Claim("c_sworn", HEIR_OF_DUCHY, PARTY, "duty.taken", True, 0, "firsthand", 100, "own")]
    return w, d, rid


def _hand_over(w):
    """The Duke's hold on the seat closes and `p_low` opens one."""
    for t in w.persons[DUKE].tenures:
        if t.kind == "hold" and t.object == SEAT:
            t.until = w.tick
    w.add_tenure(Tenure("t_heir", HEIR_OF_DUCHY, SEAT, "hold", since=w.tick))


def _confirming_issues(w, pid):
    """`[(subject, to)]` of every `issue` `pid` forms over his whole `questions_for`, and the `(id, class)` pairs the questions stamp."""
    p = w.persons[pid]
    qs = world_q.questions_for(w, p)
    formed = [(c.subject, c.operands["to"]) for q in qs for c in opening_set(p, assemble(p, q, 12), q, w.fixtures) if c.verb == "issue"]
    return formed, {pair for q in qs for pair in q.classes}


@pytest.mark.usefixtures("writ_at_success")
def test_an_heir_is_asked_about_the_writs_of_the_seat_he_took(monkeypatch):
    """B21.66 G (1)-(3): the predecessor's writ is listed for the man who now holds its issuing seat and heard it; `questions_for` stamps the
    Proposition it orders and the existing `issue` row forms on it, to the man his ledger reads as sworn. CONTROLS: the predecessor, who holds
    the seat no longer, is listed nothing, nor is a man who holds no seat; and an heir who gives the seat up is asked no more."""
    every_reason(monkeypatch)
    w, d, rid = _writ_then_succession()
    heir = w.persons[HEIR_OF_DUCHY]
    assert world_q.issuing_seat(w, rid) == SEAT
    assert world_q.writs_inherited(w, heir) == (rid,)
    assert world_q.writs_inherited(w, w.persons[DUKE]) == (), "the man who issued it, and holds no seat, is offered his own writ"
    assert world_q.writs_inherited(w, w.persons[PARTY]) == ()
    formed, classes = _confirming_issues(w, HEIR_OF_DUCHY)
    assert (TERMS, "Proposition") in classes
    # v12 B32.05: `issue` fans one Candidate per form the seat's grant lets it name (`_form_fan`, read through `data/instruments.py::forms_made_by`, the
    # one reading), a blank one not among them (v19 FORMS); every one is the same confirmation, on the same terms, to the same man.
    offered = forms_made_by("issue", [a for t in heir.tenures if t.kind == "hold" and t.live and t.object == SEAT for a in t.granted_acts])
    assert None not in offered and len(offered) > 1, offered
    assert formed == [(TERMS, PARTY)] * len(offered), (formed, offered)
    for t in heir.tenures:
        if t.kind == "hold" and t.object == SEAT:
            t.until = w.tick
    assert world_q.writs_inherited(w, heir) == (), "a man who gave up the seat is still asked about its writs"


@pytest.mark.usefixtures("writ_at_success")
def test_an_heir_who_heard_of_no_writ_is_asked_about_none():
    """B21.66 G: the occasion is his LEDGER's, not the world's. The same seat, the same writ in the store, an heir whose ledger holds no
    claim of it: nothing listed, nothing stamped, no `issue` formed. CONTROL: a seat that changes hands with no writ issued through it
    stamps nothing either."""
    w, d, rid = _writ_then_succession(heard=False)
    assert rid in w.records and world_q.issuing_seat(w, rid) == SEAT
    assert world_q.writs_inherited(w, w.persons[HEIR_OF_DUCHY]) == ()
    formed, classes = _confirming_issues(w, HEIR_OF_DUCHY)
    assert formed == [] and (TERMS, "Proposition") not in classes
    w2, d2 = _world()
    _hand_over(w2)
    w2.persons[HEIR_OF_DUCHY].ledger.append(Claim("c_sworn", HEIR_OF_DUCHY, PARTY, "duty.taken", True, 0, "firsthand", 100, "own"))
    assert world_q.writs_inherited(w2, w2.persons[HEIR_OF_DUCHY]) == ()
    assert world_q.inherited_terms(w2, w2.persons[HEIR_OF_DUCHY]) == ()


@pytest.mark.usefixtures("writ_at_success")
def test_a_confirmed_writ_is_his_and_an_unconfirmed_one_has_no_holder():
    """B21.66 G (3): the writ is not passed on (`04` §C.2): before he acts he holds no `hold` on it. His `issue` of the same terms is the
    confirmation -- a NEW Record, issued through the seat by his own act, his to hold -- and the predecessor's writ stays the
    predecessor's (it is still the one listed, and the new one never is)."""
    w, d, rid = _writ_then_succession()
    held = lambda who: {t.object for t in w.tenures if t.kind == "hold" and t.live and t.subject == who and t.object in w.records}
    assert rid not in held(HEIR_OF_DUCHY)
    out = _fold(w, d, _u7_act("w2", "issue", actor=HEIR_OF_DUCHY, subject=TERMS, to=PARTY))
    assert [e.kind for e in out] == ["dispensation.issued"], [e.kind for e in out]
    new = next(c.subject for c in out[0].changes if c.subject in w.records)
    assert new != rid and w.records[new].subject_matter["terms"] == w.records[rid].subject_matter["terms"] == TERMS
    assert held(HEIR_OF_DUCHY) == {new}
    assert world_q.issuing_seat(w, new) == SEAT
    assert world_q.writs_inherited(w, w.persons[HEIR_OF_DUCHY]) == (rid,), "his own writ is listed as inherited, or the old one was passed on"


# --- B32.33: A LANDED CLAIM LEAVES ITS BEATEN RIVALS A GRUDGE ------------------------------------

def _grudges(w, winner, before=()):
    """`{pid: rows}` of every living person's stance rows on `winner` at the field's grudge weight, less the rows `before` (this reading, taken earlier) holds:
    at seed 0 two people of Hafenmark begin with such a dislike of the Prince, which the opening tension over the succession gave their faction (`tensions.yaml: tension_royal_crisis`)."""
    gw = w.fixtures.get("field_grudge_weight")
    return {p.id: rows for p in w.persons.values()
            for rows in ([r for r in p.stance if r[0] == winner and r[1] == -1.0 and r[2] == gw][len(dict(before).get(p.id, ())):],) if rows}


def _at_failure(monkeypatch):
    from engine.dice_engine.dice_engine import DEGREE_LABEL, Degree
    from ..seam import Resolution
    from ._seat_at_success import SEAT as PRIZE
    drawn = SeasonDriver._contest

    def at_failure(self, w, token, a, contests, contest_max_depth, host=None):
        if contests and contests[0] == PRIZE:
            return self._fold(w, token, a, Resolution(DEGREE_LABEL[Degree.FAILURE], {}))
        return drawn(self, w, token, a, contests, contest_max_depth, host)
    monkeypatch.setattr(SeasonDriver, "_contest", at_failure)


def test_a_landed_claim_leaves_the_other_title_holders_a_grudge(seat_at_success):
    """B32.33 (v14 D-26; c_succ BS-6 (a)): the throne vacated, the heir's claim lands; every OTHER living holder of a `successions` title of the
    throne holds one grudge row `(heir, -1.0, field_grudge_weight)` and his regard of the heir, less what kinship holds up, is below 0. CONTROL: before the claim nobody holds
    one; the King (alive, titleless once he released) and every untitled seat-holder get none; the winner none on himself."""
    w, d, king, heir = _realm()
    _vacate_by_release(w, d, king)
    rivals = sorted({t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object in SUCCESSIONS[THRONE]
                     and t.subject != heir and t.subject in w.persons})
    assert len(rivals) >= 2, rivals
    before = _grudges(w, heir)
    assert not set(before) & set(rivals)                                                 # CONTROL: no claim, no rival's row
    w.step = Step.RESOLVE
    w.frozen = False
    out = d.resolve(mint_token(w, WriteClass.ACTS), [Act(id="in61_grudge", actor=heir, verb="succeed", payload={"subject": THRONE})],
                    contest_max_depth=w.fixtures.get("contest_max_depth"))
    kinds = [e.kind for e in out]
    assert _holder(w, THRONE) == heir and "succession.claimed" in kinds, kinds
    # the grudge names no rival on the Event: a person on a Change is deposited as `(person, succession.claimed)` and read as a holder of the seat
    from .. import epistemic
    named = {s for e in out if e.kind == "succession.claimed" for s in epistemic.claim_subjects(w, e, w.fixtures.get("claim_subject_rule"))}
    assert named and not (named & set(rivals)), (named, rivals)           # `named` non-empty: the reader saw the Event's subjects
    got = _grudges(w, heir, before)
    assert sorted(got) == rivals and all(len(r) == 1 for r in got.values()), (got, rivals)
    fx = w.fixtures
    from ..queries import person_q as PQ
    for pid in rivals:
        assert PQ.regard(w.persons[pid], heir, fx) - PQ.own_worth(w.persons[pid], heir) < 0, pid      # kin or not: the grudge is under whatever kinship holds up
    assert king not in got and heir not in got


def test_a_duke_who_wins_is_grudged_by_the_duchess_though_she_began_by_disliking_him(seat_at_success):
    """ED-FA-0144: the mild dislike written for the first day looks exactly like the grudge, and does not stand for it. Whoever won the crown's duchy before earns no second grudge."""
    duchess, duke = "p_npc_050", "p_npc_052"
    for sat_before, more in ((False, 1), (True, 0)):
        w, d, king, _ = _realm()
        if sat_before:
            w.add_tenure(Tenure("t_sat_before", duke, "off_duke_valorsmark", "hold", -4, until=-2))
        _vacate_by_release(w, d, king)
        began = len(_grudges(w, duke)[duchess])
        assert began == 1 and "succession.claimed" in _act(w, d, duke, "succeed", "wins", subject=THRONE)
        assert _holder(w, THRONE) == duke and len(_grudges(w, duke)[duchess]) == began + more, sat_before


def test_a_failed_claim_leaves_no_grudge(monkeypatch):
    """B32.33's falsifier, the other half: a claim that does not land (the Failure band: `succession.contested`, the seat stays vacant) and a
    refused one (a non-title-holder's) write no grudge row."""
    _at_failure(monkeypatch)
    w, d, king, heir = _realm()
    _vacate_by_release(w, d, king)
    before = _grudges(w, heir), _grudges(w, king)          # the mild dislikes people begin with (ED-FA-0144) weigh as much as one
    assert _act(w, d, heir, "succeed", "fails", subject=THRONE) == ["succession.contested"]
    assert _holder(w, THRONE) is None and _grudges(w, heir) == before[0]
    assert _act(w, d, king, "succeed", "refused", subject=THRONE) == ["succession.refused"]
    assert _grudges(w, king) == before[1]

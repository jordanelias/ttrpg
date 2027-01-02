"""Plan position `19` -- U7-remit. `workplans/2026-09-18-governance-settlement-behaviour-plan_part2.md`,
*"19 — INSTRUCTION. The five remit verbs; each gains a predicate reading `via.scope` and an effect on the
G4 contract"* -- four built here (`requisition`, `open_case`, `determine`, `issue`; `establish` is `13f`'s).
COMPLIANCE: `04:120` AX-1 (*"a seat enters through `Act.via`"*) and `04:330` (purview asked of the seat,
never the actor). OBSERVABLE (`21_RECONCILIATION.md:575`, the antagonist-corrected one): *"a
determination opens the disposal Tenure on its subject via the seat; below quorum, `determine.refused`"*,
and *"a `requisition` executes with `Act.via` set"*.

What the position built, each asked of the real fold, the real loader and the real gate:
  * §F.24a form 7, `basis` -- *"a basis lookup on the exercised seat"* -- given its implementation
    (`data/requires.py::Basis`); the seat rides the binding structurally, as the actor does.
  * the keyed `emits_on_refusal:` schema -- `04 §B.13` invariant 4's per-conjunct half, F7 -- with its
    load-time check (`data/verbs.py`) and the fold reading `row.refusal_for(clause)` (`04 §C.4`).
  * the `docket` reader branch (`exists:DocketItem`), and `open_case` putting a matter on the docket.
  * the write gate's EIGHTH basis, `determination` (`state/gate.py::may_determine`).
  * `requisition`'s effect (a conserved move into the seat's treasury), `open_case`'s, `determine`'s; `issue`'s
    (`15`'s) precondition.

THE FALSIFIERS, each with the control one clause away:
  * the plan's own: ANY OF THE FOUR EXECUTING WITH `via=None` -- run twice, through the fold as shipped
    (eligibility refuses) and with eligibility forced open (the `basis` conjunct refuses on its own).
  * the plan's added one: TWO `requisition`s ON ONE LARDER IN ONE FOLD -- the second refuses (§27.1).
  * below quorum, `determine.refused` -- swept across the fixture's three points, the shipped one the
    control.
  * the gate: a bare opening of the disposal edge is refused (`NotYours`, store put back) whenever one
    clause of `may_determine` fails, and admitted as `determination` when none does.
  * the loader: a keyed row missing a clause's kind, keying a clause it does not have, or naming a
    conjunct it keys nothing to, fails the load naming what.

The fixture is `probes.tiny_world`: `R` > `D` > `S` > `Hh`. `p_high` holds `off_duke` (post `Duke`,
rung and so `scope_rung` `D`, grant `issue determine confer dispatch convene`) and lives in `S`.
`p_low`, `p_mid`, `p_other` live in `Hh`; `p_king` lives in `R`, outside the duchy, and holds nothing.
"""

from __future__ import annotations


import pytest

from ._gov_fixtures import consent_waived  # noqa: F401  (the fixture; its reason is in its module)

from ._every_reason import every_reason
from ..data import verbs as _verbs
from ..data.fixtures import DEFAULT_FIXTURES
from ..data.matrix import Step, WriteClass
from ..data.requires import UNKNOWN, binding_from_act, evaluate
from ..data.rosters import DECLARED
from ..data.verbs import (CITATION_LAPSED_KIND, ELIGIBILITY_CLAUSE, VERB_TABLE,
                          WRITE_CLAUSE)
from ..epistemic import belief_contradicts
from ..harness import probes as P
from ..loop import resolve as _resolve
from ..loop.driver import SeasonDriver, mint_token, resolvable_verbs
from ..seam.contest import Resolution
from ..loop.effects_information import PURSUIT_MOVED
from ..queries import world_q
from ..queries.world_q import WorldReader
from ..state import gate as G
from ..state.carriers import Act, Claim, Tenure, Term
from ..state.gate import DETERMINATION, NotYours

pytestmark = [pytest.mark.flat_fold, pytest.mark.usefixtures("before_the_walls")]

from ._seat_at_success import writ_at_success  # noqa: F401,E402  (the fixture; its reason is in its module)

SEAT, DUKE, TREASURY = "off_duke", "p_high", "D"
PARTY, OUTSIDER = "p_mid", "p_king"          # inside the duchy (Hh) / outside it (R)
REMIT = ("requisition", "open_case", "determine", "issue")
# v9 SC-03b: `determine` is a CONTESTED act (`contests: a proposition`), so a determination executes at the
# band the judge's roll decides. At the shipped `pool_default` (2) against the shipped obstacle (2) most
# rolls are `Failure` (`matter.undetermined`, nothing opens), and WHICH act id lands where is the seed's
# business. The tests below that need the disposal to OPEN take a STRONG JUDGE -- `pool_default` 30 against
# the same obstacle -- and each such test ASSERTS the band it landed on (`_sentenced`, the `OPENS` checks), so a
# fixture that stopped being strong fails here and does not quietly turn an executes-test into a refusal-test.
# B11 lane A: AND THE CONTROL OBSTACLE (`obstacle_model: stand_in`). One score has two roles since the lane (`seam/wrappers/
# pool.py::score`): on the shipped `task` arm the party opposes with the score he rolls, which in this hand-built world is
# `pool_default` too, so the strong judge's 30 would meet a party at 30 and the disposal tests would stop being about the
# disposal. These tests are about what a determination opens, not about the obstacle, so they read the control arm.
# B05.99 rewrite of the device (B05.11, B05.14, B05.16, B05.23): `pool_default` 30 now raises every person's skill score AND his
# untrained governing score, so the party opposite opposes at 30 + his attribute (A-137) and the strong judge meets an obstacle
# above his own pool's even line; `obstacle_model` is deleted (B05.14). The judge is made strong by the POOL FLOOR alone (60: Success-or-better 0.998 against the shipped determination, 30 reads 0.89)
# (`pool_of(.., pool_floor)`, the roller's dice only): every opposition, obstacle and score stays the shipped one.
JUDGE = {"pool_floor": 60}


def _judge_no_ruler(w, seat=SEAT):
    """ED-SC-0110: A RULER DOES NOT JUDGE A CASE THEY BROUGHT, and in these small worlds one person opens the case and rules on it. So their post is called a judge's and not a duke's; what it may do and where is as it was."""
    w.offices[seat].post = "Judge"
    w.discard_caches()
    return w


OPENS = ("Overwhelming", "Success")


def _world(**fx):
    """`tiny_world` at the given fixture arms, one MATTER barrier run (tick 0)."""
    fixtures = DEFAULT_FIXTURES
    for name, value in fx.items():
        fixtures = fixtures.sweep(name, value)
    w = P.tiny_world(fixtures)
    # ⚠ RE-RECORDED AT PLAN POSITION IN-10: `issue`'s cell gained a `terms` conjunct -- the issuer
    # holds a claim on what the writ is about (`own_ledger` of `subject`, `verb_table.yaml`) -- so the
    # Duke knows the two parties these writs name. Nothing else here reads an `exists:Person` claim.
    for who in (PARTY, OUTSIDER):
        w.persons[DUKE].ledger.append(Claim(f"c_knows_{who}", DUKE, who, "exists:Person", 1, 0,
                                            "firsthand", 100, "own"))
    if JUDGE.items() <= fx.items():
        _judge_no_ruler(w)
    d = SeasonDriver(w)
    d.matter(mint_token(w, WriteClass.MATTER), [])
    return w, d


def _knows(w, holder, subject, kind="Person"):
    """v12 B25.09: AN OPENER CHARGES WHAT HE HOLDS -- `open_case`'s typed cell asks the opener's own ledger for a claim on the party (`charge`), so a test that has a man open a case on a
    party he is not already told of first gives him the firsthand existence claim `_world` gives the Duke for `PARTY` and `OUTSIDER`."""
    w.persons[holder].ledger.append(Claim(f"c_knows_{holder}_{subject}", holder, subject, f"exists:{kind}", 1, 0, "firsthand", 100, "own"))


def _wronged(w, judge, target):
    """v17 OFFER/2: A CASE IS OPENED ON A WRONG -- `judge` holds that `target` forged a paper and, with pursuits that condemn it, holds a dispute with him (`person_q.holds_dispute`)."""
    from ..data.rosters import PURSUITS
    p = w.persons[judge]
    p.pursuits = {k: (1.0 if k == "justice" else 0.5) for k in PURSUITS}
    p.ledger.append(Claim(f"c_wrong_{judge}_{target}", judge, target, "record.forged", True, 0, "firsthand", 100, "own"))


def _fold(w, d, *acts):
    """One RESOLVE pass over `acts` and then ENCOUNTER over what it declared, every Event logged as `SeasonDriver.season` logs them. B24.10: `determine` is
    the bench's own close, DECLARED at RESOLVE and sat at ENCOUNTER (`rosters.yaml: contest_subsystems` `a verdict`, `step: ENCOUNTER`), so a determination is
    folded by both steps; what is RETURNED is what the acts did (the `Declared` events RESOLVE wrote of a deferred act are logged and not returned: the Event
    of a determination is the one ENCOUNTER fought), as a flat fold's was before the verb deferred. A verb that declares nothing is RESOLVE's alone."""
    depth = w.fixtures.get("contest_max_depth")
    out = d.resolve(mint_token(w, WriteClass.ACTS), list(acts), contest_max_depth=depth)
    fought = d.encounter(mint_token(w, WriteClass.ACTS), out, depth)
    w.log.extend(out + fought)
    return [e for e in out if e.degree != DECLARED] + fought


def _kinds(events):
    return [e.kind for e in events]


def _act(key, verb, via=SEAT, actor=DUKE, **payload):
    return Act(id=key, actor=actor, verb=verb, via=via, payload=payload)


def _requisition(key, subject="S", amount=5, **kw):
    return _act(key, "requisition", subject=subject, kind="grain", amount=amount, **kw)


def _waits(w):
    """v19 COURT: a court is called only where something waits: a matter on the docket that no court has listed."""
    listed = {m for d in w.dates.values() for m in d.get("list", ())}
    who = next(p for p in (PARTY, "p_low", "p_other") if p not in listed and not world_q.docketed(w, p))
    w.docket.append({"date": None, "matter": who, world_q.DOCKET_ARRANGEMENT: None, world_q.DOCKET_PETITION: None})


def _open(key, subject=PARTY, **kw):
    # v19 COURT NAMED: an act naming no row now takes its opener's court (custody, heard at his rung). The tests that use this helper are about the case that names none -- the fallback row's service, heard by
    # whichever sitting holds the party -- so it names that row. The computed court is observed in `test_sc_case_file.py`.
    kw.setdefault("arrangement", "arbitration")
    return _act(key, "open_case", subject=subject, **kw)


def _determine(key, subject=PARTY, **kw):
    return _act(key, "determine", subject=subject, **kw)


def _issue(key, to=PARTY, **kw):
    return _act(key, "issue", subject=to, to=to, **kw)


# A well-formed act of each verb, on a world where it would EXECUTE through the seat -- the base the
# via=None falsifier strips the seat from. `determine` needs its matter docketed first.
_WELL_FORMED = {"requisition": _requisition, "open_case": _open, "determine": _determine, "issue": _issue}


def _ready(verb, **fx):
    if verb == "determine":
        fx = {**JUDGE, **fx}
    w, d = _world(**fx)
    if verb == "determine":
        _judge_no_ruler(w)                    # at any pool floor, the shipped one among them
        assert _kinds(_fold(w, d, _open("setup"))) == ["case.opened"]
    return w, d


def _obliges(w, who=PARTY, seat=SEAT):
    return [t for t in w.tenures if t.kind == "oblige" and t.subject == who and t.object == seat]


# ======================================================================================
# 0 -- THE ROWS: RESOLVABLE, TYPED, KEYED
# ======================================================================================


# ======================================================================================
# 1 -- THE PLAN'S FALSIFIER: NONE OF THE FOUR EXECUTES WITH `via=None`
# ======================================================================================

@pytest.mark.usefixtures("writ_at_success")   # B21.56: the seat's admission is read here; `issue`'s draw is D3's test
@pytest.mark.usefixtures("consent_waived")
def test_19_none_of_the_four_executes_with_via_none():
    """The same well-formed act, seated and seatless. Through the seat it EXECUTES (the control);
    with `via=None` it is refused at eligibility -- `remit:` admits only through the seat the act
    names (`_eligible`, `seat_hold`) -- and the refusal is the row's `unauthorized` kind, keyed to the
    eligibility clause."""
    cases = REMIT
    assert len(cases) >= 4, cases

    def check(verb):
        w, d = _ready(verb)
        seated = _fold(w, d, _WELL_FORMED[verb]("seated"))
        row = VERB_TABLE[verb]
        # A contested row's success kinds are its BAND's (`emits_at`): the strong judge lands on a band that
        # opens, and the control asserts which, so it cannot pass on a `Failure`. v9 SC-02 `22b` step 24: the
        # band also declares `pursuit.moved`, EARNED only when the judge's own pursuits move -- `tiny_world`'s
        # Duke holds none, so it is not published (asserted, so the subtraction cannot hide a move).
        want = list(row.emits_at(seated[0].degree)) if row.contests else list(row.emits)
        want = [k for k in want if k != CITATION_LAPSED_KIND]          # v16 R04.c3 B28.33: `open_case`'s `citation.lapsed` is WITNESS's reading, never an Event of the fold
        if verb == "determine":
            assert not w.persons[DUKE].pursuits, w.persons[DUKE].pursuits
            want = [k for k in want if k not in (PURSUIT_MOVED, "matter.voided", "matter.undetermined")]      # B27.12: `matter.voided` is earned only by a sitting that could not decide; v19 COURT: `matter.undetermined` only by one that put the matter off
        assert _kinds(seated) == want, (verb, _kinds(seated))
        assert not row.contests or seated[0].degree in OPENS, (verb, seated[0].degree)
        w, d = _ready(verb)
        bare = _fold(w, d, _WELL_FORMED[verb]("bare", via=None))
        assert _kinds(bare) == list(VERB_TABLE[verb].refusal_for(ELIGIBILITY_CLAUSE)), _kinds(bare)
        assert not set(_kinds(bare)) & set(VERB_TABLE[verb].emits)

    failures = []
    for case in cases:
        try:
            check(case)
        except (AssertionError, pytest.fail.Exception) as exc:
            failures.append(f"{case!r}: {exc}")
    assert not failures, failures


@pytest.mark.usefixtures("consent_waived")
def test_19_the_basis_conjunct_refuses_via_none_even_past_eligibility(monkeypatch):
    """THE STRUCTURAL HALF, WHICH IS WHAT MAKES THE FALSIFIER THE FORM'S AND NOT ONLY ELIGIBILITY'S.
    Eligibility forced OPEN (`requisition`'s `presence:<rung>` alternative is the live case: the day it
    admits, eligibility no longer implies a seat). The `basis` conjunct binds no `via`, reads UNKNOWN,
    and the fold refuses on it -- so the act still does not execute, and the refusal names the SEAT
    (`unauthorized`) through that conjunct's key."""
    cases = REMIT
    assert len(cases) >= 4, cases

    def check(verb, monkeypatch):
        monkeypatch.setattr(_resolve, "_eligible", lambda self, w, a, row: True)
        w, d = _ready(verb)
        out = _fold(w, d, _WELL_FORMED[verb]("bare", via=None))
        row = VERB_TABLE[verb]
        assert not set(_kinds(out)) & set(row.emits), (verb, _kinds(out))
        basis = [n for n, c in zip(row.requires_typed.names,
                                   getattr(row.requires_typed.requirement, "clauses",
                                           (row.requires_typed.requirement,)))
                 if getattr(c, "_form", "") == "basis"][0]
        assert _kinds(out) == list(row.refusal_for(basis)), (verb, _kinds(out))
        # THE VERDICT ITSELF, asked directly: UNKNOWN (never False -- the seat is not known to lack
        # authority, it is absent), and the conjunct that decided it is the `basis` one.
        verdict = evaluate(row.requires_typed, WorldReader(w, DUKE),
                           binding_from_act(_WELL_FORMED[verb]("probe", via=None)))
        assert verdict.value is UNKNOWN and verdict.failed == basis, (verb, verdict)

    failures = []
    for case in cases:
        try:
            with monkeypatch.context() as m:
                check(case, m)
        except (AssertionError, pytest.fail.Exception) as exc:
            failures.append(f"{case!r}: {exc}")
    assert not failures, failures


# ======================================================================================
# 2 -- REQUISITION: THROUGH THE SEAT, CONSERVED, SCARCE
# ======================================================================================

@pytest.mark.usefixtures("consent_waived")
def test_19_a_requisition_executes_with_via_set_and_moves_matter_into_the_seats_treasury():
    """THE OBSERVABLE, *"a `requisition` executes with `Act.via` set"* -- and where the matter goes: out of
    the requisitioned rung and into the treasury of the seat exercised (`off_duke`'s rung, `D`), the same
    amount on both sides (the W3 audit's conservation), both rungs named on the success Event."""
    w, d = _world()
    before = {r: dict(w.rungs[r].stores or {}) for r in ("S", TREASURY)}
    act = _requisition("rq")
    out = _fold(w, d, act)
    assert _kinds(out) == ["requisition.taken"] and act.via == SEAT
    after = {r: dict(w.rungs[r].stores or {}) for r in ("S", TREASURY)}
    assert after["S"]["grain"] == before["S"]["grain"] - 5
    assert after[TREASURY].get("grain", 0) == before[TREASURY].get("grain", 0) + 5
    assert sorted(c.subject for c in out[0].changes) == sorted(["S", TREASURY])


@pytest.mark.usefixtures("consent_waived")
def test_19_a_half_success_on_one_measure_takes_the_one(monkeypatch):
    """GOODS/2: a requisition of one measure that comes in half takes one, not nothing (the council count waived, as in this file's other fold tests)."""
    monkeypatch.setattr(_resolve, "degree_of", lambda *a, **k: "Partial")
    w, d = _world(task_draw_arm="on")      # the file folds flat; this asks what a drawn half success writes
    before = {r: dict(w.rungs[r].stores or {}) for r in ("S", TREASURY)}
    out = _fold(w, d, _requisition("rq_one", amount=1))
    assert _kinds(out) == ["requisition.taken"], _kinds(out)
    assert w.rungs["S"].stores["grain"] == before["S"]["grain"] - 1
    assert w.rungs[TREASURY].stores.get("grain", 0) == before[TREASURY].get("grain", 0) + 1


def test_19_two_requisitions_on_one_larder_in_one_fold_the_second_refuses():
    """THE PLAN'S ADDED FALSIFIER (§27.1, `test_lb3a_two_eaters_cannot_spend_the_same_unit`'s shape):
    a larder holding exactly one requisition's worth, two requisitions in ONE fold -- the first takes it, the second
    reads the world the first left, finds it short, and gets a DIFFERENT Event, keyed to the `stores`
    conjunct, carrying the read that refused it."""
    w, d = _world()
    w.rungs["Hh"].stores = {"grain": 5}
    out = _fold(w, d, _requisition("rq1", subject="Hh"), _requisition("rq2", subject="Hh"))
    assert sorted(_kinds(out)) == ["requisition.refused", "requisition.taken"], _kinds(out)
    refused = [e for e in out if e.kind == "requisition.refused"][0]
    assert list(VERB_TABLE["requisition"].refusal_for("stores")) == ["requisition.refused"]
    assert ("stores:grain", 0) in [(o.predicate, o.value) for o in refused.observed], refused.observed
    assert w.rungs["Hh"].stores.get("grain", 0) == 0 and "grain" not in w.rungs["Hh"].stores and w.rungs[TREASURY].stores["grain"] == 5


def test_19_a_requisition_outside_the_seats_purview_is_unauthorized_and_says_whose():
    """`04:330`: purview is asked of the SEAT. `R` is above the duchy -- a Duke has no purview upward --
    so the requisition refuses on the `authority` conjunct, and the read it carries names the seat."""
    w, d = _world()
    w.rungs["R"].stores = {"grain": 50}
    out = _fold(w, d, _requisition("rq", subject="R"))
    assert _kinds(out) == ["requisition.unauthorized"]
    assert (f"purview:{SEAT}", False) in [(o.predicate, o.value) for o in out[0].observed]
    assert w.rungs["R"].stores["grain"] == 50, "an unauthorized requisition moved matter"


# ======================================================================================
# 3 -- OPEN_CASE: THE DOCKET, AND THE READER BRANCH
# ======================================================================================

def test_19_open_case_puts_the_matter_on_the_docket_and_the_reader_now_sees_it():
    """`21_RECONCILIATION.md` PHASE 2 step 10, whose falsifier is *"the cell still returns UNKNOWN"*.
    Before the act the docket reader answers 0 -- not UNKNOWN -- and after it 1; the case file is drawn
    up at the seat's rung; a second opening of the same matter is refused (it is already before the
    room); a matter outside the seat's purview is `case.unauthorized`."""
    w, d = _world()
    reader = WorldReader(w, DUKE)
    assert reader.read(PARTY, "exists:DocketItem") == 0
    out = _fold(w, d, _open("oc"))
    assert _kinds(out) == ["case.opened"]
    assert reader.read(PARTY, "exists:DocketItem") == 1
    # v9 SC-03a: the item names its arrangement and petition -- `None` for an act declaring neither.
    assert world_q.docketed(w, PARTY) == [{"date": None, "matter": PARTY,
                                           world_q.DOCKET_ARRANGEMENT: "arbitration",
                                           world_q.DOCKET_PETITION: None,
                                           world_q.DOCKET_ARRANGER: DUKE, world_q.DOCKET_RIG: 0.0,
                                           world_q.DOCKET_CASE: "rec:oc"}]    # B24p.24: who arranged the sitting, and how hard; B24.01: the case file
    case = w.records[out[0].changes[0].subject]
    assert case.rung == TREASURY and case.kind == "case" and case.stages, case
    assert _kinds(_fold(w, d, _open("oc2"))) == ["case.refused"]
    assert len(world_q.docketed(w, PARTY)) == 1
    assert _kinds(_fold(w, d, _open("oc3", subject=OUTSIDER))) == ["case.unauthorized"]
    assert world_q.docketed(w, OUTSIDER) == []


def test_19_the_docket_reader_counts_matters_and_never_an_empty_slot():
    """CALENDAR's slot is `{"date": <id>, "matter": None}`. A `None` subject is not docketed, so an empty
    slot is never read as a matter before the room."""
    w, _ = _world()
    w.docket.append({"date": "d_x", "matter": None})
    assert world_q.docketed(w, None) == [] and WorldReader(w, DUKE).read(None, "exists:DocketItem") == 0


# ======================================================================================
# 4 -- DETERMINE: THE DISPOSAL, THE DOCKET, THE QUORUM
# ======================================================================================

def test_19_a_determination_opens_the_disposal_tenure_on_its_subject_via_the_seat(monkeypatch):
    """THE OBSERVABLE, *"a determination opens the disposal Tenure on its subject via the seat"*. The
    edge is an `oblige` OWNED BY THE PARTY on the seat exercised, carrying the term the determination
    declared (T-n; `declared_by` the act), admitted at the gate as `determination` and as nothing else
    -- observed through the real `tenure_write_basis`. The party joins the seat's establishment, and
    the matter leaves the docket."""
    seen = []
    real = G.tenure_write_basis

    def spy(*a, **k):
        b = real(*a, **k)
        seen.append(b)
        return b
    monkeypatch.setattr(G, "tenure_write_basis", spy)
    w, d = _world(**JUDGE)
    _fold(w, d, _open("oc"))
    seen.clear()
    out = _fold(w, d, _determine("dt"))
    assert _kinds(out) == ["matter.determined"], _kinds(out)
    edge, = _obliges(w)
    assert (edge.subject, edge.object, edge.live) == (PARTY, SEAT, True)
    # v9 SC-03b: the edge carries the band the contest decided (H-162's producer), the Event's own.
    assert edge.degree == out[0].degree and edge.degree in OPENS, (edge.degree, out[0].degree)
    assert edge.term == Term(w.tick + w.fixtures.get("oblige_term"), "dt"), edge.term
    assert DETERMINATION in seen, seen
    assert PARTY in world_q.establishment_of(w, SEAT)
    assert world_q.docketed(w, PARTY) == [] and w.docket == [{"date": None, "matter": None,
                                                              world_q.DOCKET_ARRANGEMENT: "arbitration",
                                                              world_q.DOCKET_PETITION: None,
                                                              world_q.DOCKET_ARRANGER: DUKE, world_q.DOCKET_RIG: 0.0,
                                                              world_q.DOCKET_CASE: "rec:oc"}]   # B24p.24: the emptied slot keeps who arranged it (B24.01: and the file it was opened with)


def test_19_two_determinations_of_one_matter_in_one_fold_the_second_refuses(monkeypatch):
    """The docket's scarcity: the first determination takes the matter off it, so the second reads 0
    on the `docket` conjunct -- one edge, not two. The effect is called ONCE (counted below): the second never reaches it."""
    from ..loop.effects import EFFECTS
    calls, real = [], EFFECTS["determine"]
    monkeypatch.setitem(EFFECTS, "determine", lambda *a, **k: (calls.append(1), real(*a, **k))[1])
    w, d = _world(**JUDGE)
    _fold(w, d, _open("oc"))
    out = _fold(w, d, _determine("dt1"), _determine("dt2"))
    assert len(calls) == 1, calls          # the effect's own one-edge-per-pair decline would need a second call to decline
    assert sorted(_kinds(out)) == ["determine.refused", "matter.determined"], _kinds(out)
    assert len(_obliges(w)) == 1
    # AND IT IS THE DOCKET THAT REFUSED, NOT THE EFFECT'S ONE-EDGE-PER-PAIR DECLINE (which would also refuse a second binding). B24.10 REPOINT: both acts were
    # admitted at RESOLVE (the matter was on the docket for each) and DECLARED; the second is refused at ENCOUNTER, where the seam finds the first has emptied the
    # docket (`world_q.proceeding_row`: *"is on no docket"*) and the fold is the row's refusal, which carries no `requires` read (ENCOUNTER re-checks no
    # admission), so what is observed of the docket is the docket itself, empty. B25.27: the seam's refusal names itself, so the one read it carries is that name
    # (`clause:refused`, the seam's status: the refusal is a `REFUSED` with no `refused[<key>]`), never a `requires` read.
    refused, = [e for e in out if e.kind == "determine.refused"]
    assert [(o.subject, o.predicate, o.value) for o in refused.observed] == [(PARTY, "clause:refused", False)] and world_q.docketed(w, PARTY) == []


def test_19_below_quorum_the_determination_is_refused():
    """THE OBSERVABLE'S SECOND HALF, *"below quorum, `determine.refused`"*, across `H-161`'s sweep.
    `tiny_world`'s bench for `Hh` is ONE person (`p_high`); at the shipped `1` he meets it (the
    control), at `2` and `3` he does not, and the refusal is keyed to the `quorum` conjunct, carrying
    both sides of the comparison. Nothing is stored: the size is read off the live holds."""
    cases = [1, 2, 3]

    def check(quorum):
        w, d = _ready("determine", bench_quorum=quorum)
        out = _fold(w, d, _determine("dt"))
        if quorum <= 1:
            assert _kinds(out) == ["matter.determined"]
            return
        assert _kinds(out) == list(VERB_TABLE["determine"].refusal_for("quorum")) == ["determine.refused"]
        reads = {o.predicate: o.value for o in out[0].observed}
        assert reads["bench.size"] == 1 and reads["quorum"] == quorum, reads
        assert _obliges(w) == [] and len(world_q.docketed(w, PARTY)) == 1

    failures = []
    for case in cases:
        try:
            check(case)
        except (AssertionError, pytest.fail.Exception) as exc:
            failures.append(f"{case!r}: {exc}")
    assert not failures, failures


def test_19_a_determination_needs_a_docketed_person_inside_the_benchs_ground():
    """The other three conjuncts, each against its own refusal. Nothing docketed: `docket` refuses.
    A party outside the duchy (docketed by hand, since no Duke could open that case): the `bench`
    conjunct refuses as the SEAT (`determine.refused` since SC-03b flattened the kind). A matter that is no person: `party` refuses."""
    w, d = _world()
    assert _kinds(_fold(w, d, _determine("dt0"))) == ["determine.refused"]
    w.docket.append({"date": None, "matter": OUTSIDER})
    # v9 SC-03b: the seat's refusal answers in the row's one kind now; the READ that refused it is the
    # `bench` conjunct's, which is what tells it from the docket's (observed, not the kind).
    out = _fold(w, d, _determine("dt1", subject=OUTSIDER))
    assert _kinds(out) == ["determine.refused"]
    assert (out[0].observed[-1].predicate, out[0].observed[-1].value) == (f"bench:{SEAT}", False), out[0].observed
    w.docket.append({"date": None, "matter": "S"})
    assert _kinds(_fold(w, d, _determine("dt2", subject="S"))) == ["determine.refused"]
    assert not [t for t in w.tenures if t.kind == "oblige"]


def test_19_a_ruling_on_a_man_who_already_serves_the_seat_is_given_and_closes_the_case():
    """v19 COURT (CRT-025): a winning ruling is not refused because the party already serves the judge. The sentence's edge is opened beside his oath, the matter leaves the docket, and he is listed once."""
    w, d = _world(**JUDGE)
    assert _kinds(_fold(w, d, Act(id="ob", actor=PARTY, verb="oblige",
                                  payload={"subject": SEAT}))) == ["duty.taken"]
    _fold(w, d, _open("oc"))
    out = _fold(w, d, _determine("dt"))
    assert _kinds(out) == ["matter.determined"] and not world_q.docketed(w, PARTY), _kinds(out)
    assert sorted(t.imposed for t in _obliges(w)) == [False, True]
    assert world_q.establishment_of(w, SEAT).count(PARTY) == 1


def test_19_the_disposal_opener_closes_c1s_report():
    """`21_RECONCILIATION.md` C-1's load check, REPORTED by `data/arrangements.py`: *"every row's
    `disposes` kind must name `determine` in `ID-14`'s opener map"*. `arbitration` disposes `oblige` and
    was the report's one entry; `_eff_determine`'s `Tenure(..., "oblige", ...)` is read by the derived
    opener map, so the report is now empty."""
    from ..data.verbs import arrangements_without_a_disposal_opener
    assert "determine" in _verbs._OPENERS_FROM_EFFECTS["oblige"]
    assert arrangements_without_a_disposal_opener() == []


# ======================================================================================
# 5 -- THE GATE'S EIGHTH BASIS: `determination`
# ======================================================================================

def _bare_open(w, actor, via, party=PARTY, seat=SEAT, key="t_disposal"):
    """A BARE GATE WRITE opening an `oblige` owned by `party` on `seat` -- `_admits` never asked, so
    what refuses is the gate alone."""
    t = Tenure(key, party, seat, "oblige", since=w.tick)
    w.step = Step.RESOLVE                       # `(Tenure, since)` is written at RES only
    return w.write("Tenure", mint_token(w, WriteClass.ACTS), lambda: w.add_tenure(t),
                   record_kind="Tenure", fieldname="since", driver="Act", actor=actor, via=via)


def test_19_the_determination_basis_refuses_each_clause_it_needs():
    """EVERY CLAUSE OF `may_determine` HAS A REFUSED TWIN, and the store is put back each time. The
    control (the last line) is the same opening through a seated judge over a party in his ground."""
    cases = ["no seat", "outside the ground", "no bench grant",
                                      "another seat", "not seated"]

    def check(case):
        w, _ = _world()
        if case == "no seat":
            args = dict(actor=DUKE, via=None)
        elif case == "outside the ground":
            # B21b.16: the grant is narrowed to `determine` alone, so the `determination` basis is the one asked -- a seat granting `confer` opens an OATH for a person
            # anywhere (`retention`, `may_retain`, no ground conjunct: the offer reaches the rival seat-holder, whose ground the won offer then widens), the wider basis.
            G.seat_hold(w, DUKE, SEAT).payload = {"remit_acts": ("determine",)}
            args = dict(actor=DUKE, via=SEAT, party=OUTSIDER)
        elif case == "no bench grant":
            hold = G.seat_hold(w, DUKE, SEAT)
            hold.payload = {"remit_acts": ("issue",)}
            args = dict(actor=DUKE, via=SEAT)
        elif case == "another seat":
            args = dict(actor=DUKE, via=SEAT, seat="off_dicastery")
        else:
            args = dict(actor="p_other", via=SEAT)
        with pytest.raises(NotYours):
            _bare_open(w, **args)
        assert not [t for t in w.tenures if t.id == "t_disposal"], "the refused edge was not put back"
        w2, _ = _world()
        _bare_open(w2, actor=DUKE, via=SEAT)
        assert [t for t in w2.tenures if t.id == "t_disposal"], "control: the lawful disposal was refused"

    failures = []
    for case in cases:
        try:
            check(case)
        except (AssertionError, pytest.fail.Exception) as exc:
            failures.append(f"{case!r}: {exc}")
    assert not failures, failures


def test_19_determination_opens_only_a_disposed_kind_and_closes_only_a_restraint():
    """(Named for the basis as it stands since v9 SC-03a, which widened it from "an opening only": it
    OPENS a disposed kind and CLOSES a `detain`/`ban`, and re-grades nothing. The assertions below are
    the re-grade half, unchanged; `test_sc03a_the_determination_basis_*` are the widened halves.)
    AUTHORITY TO BIND IS NOT AUTHORITY TO RE-GRADE: an EXISTING `oblige` on the seat, owned by the
    party, RE-GRADED (its `degree` changed) through the judge's seat, meets no basis --
    `determination` asks `opened` first. ⚠ NARROWED FROM "changed in any field" (found by the
    second sub-batch's layer-conformance critic, 2026-09-30): a `term` pushed later on this same
    edge through this same seat IS admitted, under `renewal` (`gate.py::may_renew`) -- a different
    basis, not this one, and this test does not exercise it."""
    w, _ = _world()
    t = Tenure("t_old", PARTY, SEAT, "oblige", since=w.tick)
    w.add_tenure(t)
    was = Tenure("t_old", PARTY, SEAT, "oblige", since=w.tick)
    t.degree = "Success"
    assert G.tenure_write_basis(w, t, was, DUKE, SEAT, frozenset()) is None
    fresh = Tenure("t_new", PARTY, SEAT, "oblige", since=w.tick)
    assert G.tenure_write_basis(w, fresh, None, DUKE, SEAT, frozenset()) == DETERMINATION
    # A JUDGE DOES NOT BIND HIMSELF -- `may_determine` refuses it, and an `oblige` a man opens on his
    # own behalf is his own act (`T-m`), whatever seat he names: never `determination`. That the
    # occupant does not serve his own seat is `_req_oblige`'s refusal and, for `determine`, the
    # `bench` conjunct's (`may_determine`, `determine.refused`) -- the fold's `counterparty`
    # clause names the same case but is never reached on that row, and `_eff_determine`'s own
    # self-check was already dead -- not the gate's (the gate admits any owner's opening of his own
    # non-seat edge).
    own = Tenure("t_own", DUKE, SEAT, "oblige", since=w.tick)
    assert not G.may_determine(w, DUKE, SEAT, DUKE)
    assert G.tenure_write_basis(w, own, None, DUKE, SEAT, frozenset()) == G.T_M


def test_19_judging_set_and_the_gate_read_one_bench():
    """`sits_over` is the one containment test: the persons `judging_set` lists for the party's home
    are exactly the judges `may_determine` admits for that party, over every person in the world."""
    w, _ = _world()
    homes = world_q.home_of(w)
    checked = 0
    for party in sorted(w.persons):
        bench = set(world_q.judging_set(w, homes.get(party), party))
        admitted = {p for p in w.persons for t in w.tenures
                    if t.kind == "hold" and t.subject == p and t.live and t.object in w.offices
                    and G.may_determine(w, p, t.object, party)}
        assert admitted <= bench, (party, admitted, bench)
        assert bench - {party} <= admitted, (party, admitted, bench)
        checked += 1
    assert checked == len(w.persons) >= 5


# ======================================================================================
# 6 -- ISSUE: THE PRECONDITION `15`'s EFFECT WAITED FOR
# ======================================================================================

@pytest.mark.usefixtures("writ_at_success")   # B21.56: the mint and its clauses, not the draw
def test_19_issue_mints_the_dispensation_at_the_seats_rung_for_an_executor_in_its_purview():
    """`15`'s effect, reached: a `dispensation` Record at the issuing seat's rung, addressed to the
    executor. Outside the seat's purview: `issue.refused` (on `authority`; `issue.unauthorized` until B21.56). Addressed to a PLACE: `issue.refused`
    on `executors` -- *"scope enumerates executors, not places"*."""
    w, d = _world()
    out = _fold(w, d, _issue("is"))
    assert _kinds(out) == ["dispensation.issued"]
    rec = w.records[out[0].changes[0].subject]
    assert (rec.kind, rec.rung) == ("dispensation", TREASURY)
    assert rec.subject_matter["to"] == [PARTY]
    assert _kinds(_fold(w, d, _issue("is2", to=OUTSIDER))) == ["issue.refused"]   # B21.56: `issue.unauthorized` retired into it
    assert _kinds(_fold(w, d, _issue("is3", to="S"))) == ["issue.refused"]


@pytest.mark.usefixtures("writ_at_success")   # B21.56: the control's mint, not the draw
def test_19_a_writ_naming_several_executors_refuses_rather_than_ending_the_season():
    """r2 §A.3 types the addressee as a LIST; the cell asks about ONE executor. A hand-built writ
    naming two reached `WorldReader.read` with an unhashable subject and raised `TypeError` from
    inside `_admits` -- a crash where a refusal belongs. The reader now answers UNKNOWN, and the
    fold refuses on `executors`. Control: the same writ to one of them executes."""
    w, d = _world()
    two = Act(id="is_two", actor=DUKE, verb="issue", via=SEAT,
              payload={"subject": PARTY, "to": [PARTY, "p_low"]})
    assert _kinds(_fold(w, d, two)) == list(VERB_TABLE["issue"].refusal_for("executors"))
    assert _kinds(_fold(w, d, _issue("is_one"))) == ["dispensation.issued"]


# ======================================================================================
# 7 -- PERSON-SIDE: THE SAME SEAT, ASKED OF A BELIEF
# ======================================================================================

def test_19_a_person_who_learned_the_seat_cannot_reach_stops_forming_it():
    """§F1 clause 4 asks the cell the fold asks, seat included (`exercised_seat` -> `via`). A Duke
    holding `(R, purview:off_duke, False)` -- what a witnessed `requisition.unauthorized` deposits -- finds
    his requisition of `R` KNOWN-FALSE through that seat; with no seat the conjunct is UNKNOWN and
    contradicts nothing (the control)."""
    w, _ = _world()
    p = w.persons[DUKE]
    p.ledger.append(Claim("c1", DUKE, "R", f"purview:{SEAT}", False, w.tick, "firsthand", 90,
                          "own"))
    row = VERB_TABLE["requisition"]
    ops = {"subject": "R", "kind": "grain", "amount": 1}
    assert belief_contradicts(p, row, "R", ops, SEAT)
    assert not belief_contradicts(p, row, "R", ops, None)
    assert not belief_contradicts(p, row, "R", ops, "off_dicastery")


# ======================================================================================
# 8 -- THE LOADER: INVARIANT 4'S PER-CONJUNCT HALF
# ======================================================================================

def _plant(monkeypatch, verb, mutate):
    real = _verbs.load_yaml

    def planted(text):
        doc = real(text)
        if isinstance(doc, dict) and "verbs" in doc:
            for r in doc["verbs"]:
                if r.get("verb") == verb:
                    mutate(r)
        return doc
    monkeypatch.setattr(_verbs, "load_yaml", planted)


def test_19_the_loader_refuses_a_keyed_row_that_does_not_key_exactly_its_clauses(monkeypatch):
    """Each defect planted on `requisition`'s row, and the load fails naming it. The control is the table
    itself, which loaded to run this file.

    B07.01: `flat named` is planted on `open_case` (a keyed row that is no `task`). A flat
    `emits_on_refusal` on `requisition`, a `form: task` row, trips the task rule first (it must key the
    clause `draw`), so the plant would observe that refusal and not the one this case is named for."""
    cases = [
        ("missing", r"keys no refusal for the failable clause\(s\) \['stores'\]"),
        ("extra", r"keys refusals for \['bribe'\]"),
        ("unnamed", r"EVERY top-level conjunct named"),
        ("flat named", r"keys no refusal to them"),
        ("empty", r"keys an EMPTY refusal"),
        ("twice", r"no two alike"),
        ("nested", r"inside a nested `all:`"),
    ]

    def check(defect, match, monkeypatch):
        verb = "open_case" if defect == "flat named" else "requisition"

        def mutate(r):
            ref, cell = r["emits_on_refusal"], r["requires_typed"].get("all")
            if defect == "missing":
                ref.pop("stores")
            elif defect == "extra":
                ref["bribe"] = ["requisition.refused"]
            elif defect == "unnamed":
                cell[1].pop("conjunct")
                ref.pop("stores")
            elif defect == "flat named":
                r["emits_on_refusal"] = ["case.refused"]
            elif defect == "twice":
                cell[1]["conjunct"] = cell[0]["conjunct"]
            elif defect == "nested":
                inner = {k: v for k, v in cell[0].items() if k != "conjunct"}
                cell[0] = {"all": [dict(inner, conjunct="inner"),
                                   {"form": "existence", "of": "subject", "kind": "Rung"}],
                           "conjunct": "authority"}
            else:
                ref["stores"] = []
        _plant(monkeypatch, verb, mutate)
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


def test_19_the_fold_raises_rather_than_emit_an_undeclared_clauses_kind():
    """`refusal_for` on a keyed row and a clause it does not key RAISES -- the loader guaranteed every
    failable clause a kind, so an unkeyed one is a refusal point the fold invented. Emitting the union
    instead would publish kinds for conjuncts that did not fail."""
    from ..gaps import InstrumentDefect
    with pytest.raises(InstrumentDefect):
        VERB_TABLE["requisition"].refusal_for("bribe")


# ======================================================================================
# 9 -- v9 SC-03a (#453 §10.4 steps 2b/3, K-53/K-55): THE DOCKET NAMES ITS ARRANGEMENT;
#      `detain` AND `ban`, THEIR READERS, AND THE WIDENED `determination` BASIS
# ======================================================================================
# The rows are picked BY WHAT THEY DISPOSE, never by name: which of the four seeded rows disposes
# `detain` and which `ban` is SC-03a's [ASSUMPTION] (`arrangements.yaml`'s own comments), and these
# tests observe the mechanism, whichever row carries the kind.

from ..data.arrangements import ARRANGEMENTS                      # noqa: E402
from ..data.rosters import BAN_KIND, DETAIN_KIND, RESTRAINT_KINDS  # noqa: E402
from ..loop import sides as _sides                                # noqa: E402
from ..state.carriers import Office, Record                       # noqa: E402

PETITION = "rec_petition"


def _row_disposing(kind):
    # v11 CR-34: a `declared` row needs its bench's votes (`test_cr34_declared_disposal.py`); these tests are about
    # the kind a determination opens, so they take the first row disposing it that is NOT declared.
    # B24.10: and whose bench the Duke (a `polity` seat) can sit on: the sitting seats the row's own authority (`sigma._bench_of`), so a determination by his
    # seat under a `church` row (`inquisition_hearing`) is refused at ENCOUNTER (`refused[no_seat]`), where the old single roll read no authority.
    return next(name for name, row in sorted(ARRANGEMENTS.items())
                if row["disposes"] == kind and row["close"] != "declared" and row["authority"] in ("polity", "parties"))


def _petition(w, rid=PETITION, kind="petition"):
    """A petition Record the matter rose from -- planted, as the docket tests plant their items: what
    is under test is what `open_case` writes, not how a petition reaches the bench."""
    w.records[rid] = Record(rid, "Hh", kind,
                            subject_matter={"terms": PARTY, "to": DUKE, "from": "Hh"}
                            if kind == "petition" else None)
    return rid


def _edges(w, kind, who=PARTY, seat=SEAT):
    return [t for t in w.tenures if t.kind == kind and t.subject == who and t.object == seat]


def _judge_with(w, who=PARTY):
    """v19 SENTENCE: the judge goes to where `who` stands -- custody on a man the judge is not with is a warrant and no edge, so a test about a custody puts them in one place."""
    _move(w, DUKE, world_q.place_of(w, who))


def _move(w, who, where):
    edge, = [t for t in w.tenures if t.kind == "contain" and t.subject == who and t.live]
    edge.object = where
    w.discard_caches()


def _sentenced(kind):
    """A world where `PARTY` is docketed under the row that disposes `kind` and then determined."""
    w, d = _world(**JUDGE)
    row = _row_disposing(kind)
    assert _kinds(_fold(w, d, _open("oc", arrangement=row, petition=_petition(w)))) == ["case.opened"]
    if kind == DETAIN_KIND:
        _judge_with(w)
    out = _fold(w, d, _determine("dt"))
    assert _kinds(out) == ["matter.determined"] and out[0].degree in OPENS, out   # the judge is still strong
    return w, d


def test_sc03a_an_open_case_under_a_seeded_arrangement_names_that_row_and_the_petition():
    """#453 §10.4 step 2b's observable: the docket item names the arrangement row it is heard under
    and the petition it rose from. Controls, each one clause away: an act naming no arrangement (every
    computed `open_case`) dockets its opener's court (v19 COURT NAMED) and no petition; an arrangement no row carries, or a "petition" that
    is a Record of another kind, is refused before anything is docketed (`case.refused`)."""
    row = _row_disposing(BAN_KIND)
    w, d = _world()
    out = _fold(w, d, _open("oc", arrangement=row, petition=_petition(w)))
    assert _kinds(out) == ["case.opened"], _kinds(out)
    item, = world_q.docketed(w, PARTY)
    assert item[world_q.DOCKET_ARRANGEMENT] == row and item[world_q.DOCKET_PETITION] == PETITION, item
    assert world_q.docketed_under(w, PARTY) == {row}
    w, d = _world()
    assert _kinds(_fold(w, d, _open("oc", arrangement=None))) == ["case.opened"]
    item, = world_q.docketed(w, PARTY)
    assert item[world_q.DOCKET_ARRANGEMENT] == "legal_trial" and item[world_q.DOCKET_PETITION] is None, item
    w, d = _world()
    assert _kinds(_fold(w, d, _open("oc", arrangement="no_such_row"))) == ["case.refused"]
    assert _kinds(_fold(w, d, _open("oc2", arrangement=row,
                                    petition=_petition(w, "rec_text", "text")))) == ["case.refused"]
    assert world_q.docketed(w, PARTY) == []


def test_sc03a_open_case_declines_an_arrangement_it_cannot_dispose_and_a_malformed_operand():
    """COR2/COR6: a docket item naming a row whose `disposes:` no determination writes (`none`, `yield`;
    a `Record` row mints since B21c.04) would wedge the matter -- `determine` declines it forever and `docketed` blocks a second
    `open_case`. So `open_case` DECLINES it up front (`case.refused`), and the matter stays openable
    (CONTROL: the same matter opened with no arrangement executes). A list-valued arrangement or a
    dict-valued petition (unhashable) is declined, never raised.
    Mutation: drop the `disposes` test in `_eff_open_case` (red: the Record row dockets); drop the
    `isinstance` guards (red: `TypeError` out of the fold)."""
    w, d = _world()
    # B21c.02: a seat-filling row docks (`_determinable`); B21c.04: so does a `Record`-disposing row (its determination mints a `resolution`)
    record_rows = [n for n, r in sorted(ARRANGEMENTS.items()) if r["disposes"] not in G.DISPOSABLE_KINDS | {G.SEAT_DISPOSAL, G.RECORD_DISPOSAL}]
    assert record_rows, "fixture: no seeded row disposes a non-Tenure kind"
    for i, row in enumerate(record_rows):
        assert _kinds(_fold(w, d, _open(f"oc{i}", arrangement=row))) == ["case.refused"], row
        assert world_q.docketed(w, PARTY) == [], row
    assert _kinds(_fold(w, d, _open("oc_list", arrangement=["x"]))) == ["case.refused"]
    assert _kinds(_fold(w, d, _open("oc_dict", petition={"a": 1}))) == ["case.refused"]
    assert world_q.docketed(w, PARTY) == []
    assert _kinds(_fold(w, d, _open("oc_ok"))) == ["case.opened"], "the matter was wedged"


def test_sc03a_a_determination_under_disposes_ban_opens_a_ban_and_release_is_refused_on_it():
    """#453 §10.4 step 3's observable, and §8.3's reason for the kind: the bench opens the kind the
    docketed row `disposes:` -- a `ban`, owned by the party, on the seat exercised, and no `oblige` --
    and the party's own `release` of it is refused (`RELEASABLE_KINDS` excludes it). B21.07 (A-37, which
    overwrites the convict's price C-1 ruled): the same party's `release` of an `oblige` (the undeclared
    disposal) is refused too, by `_req_release`'s clause on an edge a bench imposed (`test_vb_a_formation.py`
    runs it with its controls), so the two refusals are one rule reached by two doors."""
    w, d = _sentenced(BAN_KIND)
    ban, = _edges(w, BAN_KIND)
    assert ban.live and not _edges(w, "oblige"), w.tenures
    assert ban.degree in OPENS, ban     # the grade rides the `ban` literal (`_disposal`)
    out = _fold(w, d, Act(id="rl", actor=PARTY, verb="release", payload={"subject": SEAT}))
    assert _kinds(out) == ["release.refused"], _kinds(out)
    assert ban.live
    w, d = _ready("determine")
    assert _kinds(_fold(w, d, _determine("dt"))) == ["matter.determined"]
    oblige, = _edges(w, "oblige")
    assert _kinds(_fold(w, d, Act(id="rl", actor=PARTY, verb="release",
                                  payload={"subject": SEAT}))) == ["release.refused"]
    assert oblige.live


def test_sc03a_move_is_refused_while_a_detain_is_live():
    """#453 §10.4 step 3's second observable: a person holding a live `detain` does not travel
    (`move` -> `travel.blocked`) and does not settle (`migrate` -> its `write` refusal). CONTROL: the
    same journey by the same person, in a world where he was not sentenced, executes."""
    w, d = _world()
    assert _kinds(_fold(w, d, Act(id="mv0", actor=PARTY, verb="move",
                                  payload={"to": "S"}))) == ["travel.moved"]
    w, d = _sentenced(DETAIN_KIND)
    detain, = _edges(w, DETAIN_KIND)
    assert detain.live and detain.degree in OPENS, detain   # the grade rides the `detain` literal
    legs = [t for t in w.tenures if t.subject == PARTY and t.kind == "contain" and t.live]
    assert _kinds(_fold(w, d, Act(id="mv", actor=PARTY, verb="move",
                                  payload={"to": "S"}))) == ["travel.blocked"]
    assert _kinds(_fold(w, d, Act(id="mg", actor=PARTY, verb="migrate", payload={"to": "S"}))) \
        == list(VERB_TABLE["migrate"].refusal_for(WRITE_CLAUSE))
    assert [t for t in w.tenures if t.subject == PARTY and t.kind == "contain" and t.live] == legs


def test_sc03a_a_ban_does_not_stop_travel_and_a_second_sentence_of_one_kind_is_given():
    """Two claims the `detain` test above cannot make. (a) A `ban` holder TRAVELS (`travel.moved`): `restrained` is asked of one kind, so the custody refusal is `detain`'s
    and not any restraint's. Mutation: `world_q.restrained` matches `t.kind in RESTRAINT_KINDS`, any restraint (red here). (b) v19 COURT: a second
    `open_case` + `determine` under the SAME `ban` row on the same seat and party is a ruling like the first -- it is not refused, and it closes its case."""
    w, d = _sentenced(BAN_KIND)
    assert _kinds(_fold(w, d, Act(id="mv", actor=PARTY, verb="move",
                                  payload={"to": "S"}))) == ["travel.moved"]
    row = _row_disposing(BAN_KIND)
    assert _kinds(_fold(w, d, _open("oc2", arrangement=row, petition=_petition(w)))) == ["case.opened"]
    assert _kinds(_fold(w, d, _determine("dt2"))) == ["matter.determined"]
    assert len(_edges(w, BAN_KIND)) == 2 and not _edges(w, "oblige") and not world_q.docketed(w, PARTY)


def test_sc03a_the_determination_basis_closes_a_restraint_and_nothing_else():
    """THE POSITION'S FALSIFIER, at the gate. A determination may CLOSE a `detain` or a `ban` on the
    judging seat (the control) -- and a planted closure of a `hold` through the same seat by the same
    judge is REFUSED (`NotYours`, store put back), as is a closure of an `oblige` (the obligee-side
    closer D-5 refused). And a NON-JUDGING actor through the same seat is refused both ways
    (`may_determine`)."""
    w, _ = _world()
    w.step = Step.RESOLVE
    checked = 0
    for kind in sorted(RESTRAINT_KINDS):
        t = Tenure(f"t_{kind}", PARTY, SEAT, kind, since=w.tick)
        w.add_tenure(t)
        was = Tenure(f"t_{kind}", PARTY, SEAT, kind, since=w.tick)
        t.until = w.tick
        assert G.tenure_write_basis(w, t, was, DUKE, SEAT, frozenset()) == DETERMINATION, kind
        assert G.tenure_write_basis(w, t, was, "p_other", SEAT, frozenset()) is None, kind
        t.until = None
        checked += 1
    assert checked == 2
    # The planted `hold` is ON THE JUDGING SEAT ITSELF -- the one object the clause's `t.object == via`
    # test lets through, so it is the closure only the KIND test can refuse (a hold elsewhere would be
    # refused by the object test and observe nothing about the kind).
    # RE-RECORDED (v9 IN-12 step 6, `seize`): a closure of another person's `hold` on a RECORD is no longer
    # refused by the gate -- it is admitted under the new `seizure` basis, by this same seat (granted
    # `issue`, purview over the holder's home), and the warrant that licenses it is the effect's to read.
    # So the planted Record hold leaves the `NotYours` loop and the test asserts the basis that admits it:
    # `seizure`, never `determination` (a bench closes a restraint and nothing else), and not for a
    # non-seated actor.
    _petition(w, "rec_held")
    held = Tenure("t_held", PARTY, "rec_held", "hold", since=w.tick)
    w.add_tenure(held)
    was_held = Tenure("t_held", PARTY, "rec_held", "hold", since=w.tick)
    held.until = w.tick
    assert G.tenure_write_basis(w, held, was_held, DUKE, SEAT, frozenset()) == G.SEIZURE
    assert G.tenure_write_basis(w, held, was_held, "p_other", SEAT, frozenset()) is None
    held.until = None
    seated = Tenure("t_seated", PARTY, SEAT, "hold", since=w.tick)
    owed = Tenure("t_owed", PARTY, SEAT, "oblige", since=w.tick)
    for t in (seated, owed):
        w.add_tenure(t)
        with pytest.raises(NotYours):
            w.write("Tenure", mint_token(w, WriteClass.ACTS),
                    lambda t=t: setattr(t, "until", w.tick), record_kind="Tenure",
                    fieldname="until", driver="Act", actor=DUKE, via=SEAT)
        assert t.live, f"the refused closure of the {t.kind} was not put back"
    assert not G.may_determine(w, "p_other", SEAT, PARTY)
    with pytest.raises(NotYours):
        _bare_open(w, actor="p_other", via=SEAT, key="t_x")


def test_sc03a_the_determination_basis_opens_each_disposed_kind_and_no_other():
    """The OPENING side: every Tenure kind an arrangement row disposes (`DISPOSABLE_KINDS`) is admitted
    as `determination` through the judging seat; a kind no row disposes (`commit`) is not. The C-1
    report stays empty: `_eff_determine` constructs each disposed kind literally."""
    from ..data.verbs import arrangements_without_a_disposal_opener
    w, _ = _world()
    assert RESTRAINT_KINDS | {G.UNDECLARED_DISPOSAL} <= G.DISPOSABLE_KINDS
    for kind in sorted(G.DISPOSABLE_KINDS):
        fresh = Tenure(f"t_{kind}", PARTY, SEAT, kind, since=w.tick)
        assert G.tenure_write_basis(w, fresh, None, DUKE, SEAT, frozenset()) == DETERMINATION, kind
        assert "determine" in _verbs._OPENERS_FROM_EFFECTS[kind], kind
    assert G.tenure_write_basis(w, Tenure("t_c", PARTY, SEAT, "commit", since=w.tick), None,
                                DUKE, SEAT, frozenset()) is None
    assert arrangements_without_a_disposal_opener() == []


def test_sc03a_the_warrant_basis_opens_a_detain_for_a_seat_granted_dispatch_over_the_prisoner():
    """K-52's `warrant` basis, at the gate (its producer, `arrest`, is #453 step 5's): a `detain` on a
    seat, opened by a seated holder whose grant carries `dispatch`, for a person the seat's purview
    reaches, is admitted as `warrant`. Each conjunct has its refused twin: no `dispatch` in the grant,
    a prisoner outside the purview, an unseated actor, an object that is not a seat."""
    w, _ = _world()

    def basis(actor=DUKE, via=SEAT, prisoner=PARTY, obj="off_dicastery", kind=DETAIN_KIND):
        return G.tenure_write_basis(w, Tenure("t_w", prisoner, obj, kind, since=w.tick),
                                    None, actor, via, frozenset())
    assert basis() == G.WARRANT
    assert basis(prisoner=OUTSIDER) is None
    assert basis(actor="p_other") is None
    assert basis(obj="Hh") is None
    # Each of these is a mutation's twin (run red once locally, SC-03a fix pass):
    #   a warrant opens a `detain` and no other kind -- drop `t.kind == "detain"` and an `oblige` on a
    #   prisoner in purview is admitted as `warrant`;
    assert basis(kind="oblige") is None
    #   a warrant is an OPENING -- drop `opened` and a closure of a live detain is admitted;
    live = Tenure("t_live", PARTY, "off_dicastery", DETAIN_KIND, since=w.tick)
    shut = Tenure("t_live", PARTY, "off_dicastery", DETAIN_KIND, since=w.tick, until=w.tick)
    assert G.tenure_write_basis(w, shut, live, DUKE, SEAT, frozenset()) is None
    #   and a man does not arrest himself -- the owner (T-m) is refused a restraint of his own
    #   (COR4), and `may_warrant` refuses the prisoner who is the actor.
    assert basis(prisoner=DUKE) is None
    #   B37.12 (A-97): an OATH is no warrant -- a man sworn to the seat, holding no seat and no `dispatch` grant,
    #   opens no `detain` under `warrant`; widen `may_warrant` with an oath arm and this goes red.
    w.add_tenure(Tenure("t_oath", SWORN, SEAT, "oblige", since=w.tick))
    assert G.is_sworn_to(w, SWORN, SEAT) and G.seat_hold(w, SWORN, SEAT) is None
    assert basis(actor=SWORN) is None
    assert not G.may_warrant(w, SWORN, SEAT, PARTY)
    G.seat_hold(w, DUKE, SEAT).payload = {"remit_acts": ("issue", "determine")}
    assert basis() is None


SWORN = "p_low"          # B37.12: holds no seat; sworn to SEAT where a test plants his oath
from ..state.carriers import DETERMINED_BY                        # noqa: E402


def test_detention_admits_the_one_detain_of_a_stopped_attacker_and_nothing_else():
    """B37.12 (`HAP_C` edit 8, A-96/A-97): `detention` -- an OPENED `detain` on a man in `stopped` (his access draw ended in a
    Failure this encounter), whose object is `via`, by a man sworn to `via` (a live, not imposed `oblige`). The guard holds
    no seat and no `dispatch` grant, so `may_warrant` stays `False` for him. Each conjunct has its refused twin; with
    `stopped` omitted the default judges as before (every other write in this file)."""
    w, _ = _world()
    w.add_tenure(Tenure("t_oath", SWORN, SEAT, "oblige", since=w.tick))

    def basis(actor=SWORN, via=SEAT, prisoner=PARTY, obj=SEAT, kind=DETAIN_KIND, stopped=frozenset({PARTY})):
        return G.tenure_write_basis(w, Tenure("t_d", prisoner, obj, kind, since=w.tick),
                                    None, actor, via, frozenset(), stopped=stopped)
    assert basis() == G.DETENTION
    assert not G.may_warrant(w, SWORN, SEAT, PARTY)
    checked = 0
    for twin in (dict(stopped=frozenset()),                 # nobody was stopped
                 dict(stopped=frozenset({OUTSIDER})),       # the subject is not the man stopped
                 dict(obj="off_dicastery"),                 # the custody is not the seat exercised
                 dict(via=None, obj=SEAT),                  # no seat exercised
                 dict(actor="p_other"),                     # the actor is not sworn to via
                 dict(kind="oblige")):                      # not a detain
        assert basis(**twin) is None, twin
        checked += 1
    live = Tenure("t_d", PARTY, SEAT, DETAIN_KIND, since=w.tick)
    shut = Tenure("t_d", PARTY, SEAT, DETAIN_KIND, since=w.tick, until=w.tick)
    assert G.tenure_write_basis(w, shut, live, SWORN, SEAT, frozenset(), stopped=frozenset({PARTY})) is None   # a closure
    checked += 1
    w.add_tenure(Tenure("t_sentence", "p_other", SEAT, "oblige", since=w.tick, payload={DETERMINED_BY: "a_judgment"}))
    assert basis(actor="p_other") is None                   # an imposed oblige (a sentence) is no oath
    checked += 1
    assert basis(stopped=frozenset()) is None and G.tenure_write_basis(
        w, Tenure("t_d", PARTY, SEAT, DETAIN_KIND, since=w.tick), None, SWORN, SEAT, frozenset()) is None   # the default
    checked += 1
    w.add_tenure(Tenure("t_duke_oath", DUKE, SEAT, "oblige", since=w.tick))
    G.seat_hold(w, DUKE, SEAT).payload = {"remit_acts": ("dispatch",)}      # not a bench, so `determination` is not asked first
    assert basis(actor=DUKE) == G.WARRANT                   # a write `warrant` admits keeps its name (asked first)
    checked += 1
    assert checked >= 6, checked
    # THROUGH THE STORE: `World.write` carries `stopped` to the gate; omitted, the same opening is refused and put back.
    w.step = Step.RESOLVE
    for stop, admitted in ((frozenset(), False), (frozenset({PARTY}), True)):
        d = Tenure(f"t_d_{admitted}", PARTY, SEAT, DETAIN_KIND, since=w.tick)
        if admitted:
            w.write("Tenure", mint_token(w, WriteClass.ACTS), lambda d=d: w.add_tenure(d), record_kind="Tenure",
                    fieldname="since", driver="Act", actor=SWORN, via=SEAT, stopped=stop)
        else:
            with pytest.raises(NotYours):
                w.write("Tenure", mint_token(w, WriteClass.ACTS), lambda d=d: w.add_tenure(d), record_kind="Tenure",
                        fieldname="since", driver="Act", actor=SWORN, via=SEAT, stopped=stop)
        assert (d in w.tenures) is admitted, stop


def test_sc03a_an_owner_can_neither_open_nor_close_his_own_restraint_at_the_gate():
    """COR4: `T-m` (the owner's discretion) does not reach a `detain` or a `ban`. A prisoner closing his
    own custody or opening one for himself through `World.write` is refused (`NotYours`, store put
    back), by any `via` -- and the judging seat's closure of the same edge still passes (the control).
    Mutation: drop `t.kind not in RESTRAINT_KINDS` from `T-m` (red: the owner's own closure admitted)."""
    w, _ = _world()
    w.step = Step.RESOLVE
    checked = 0
    for kind in sorted(RESTRAINT_KINDS):
        t = Tenure(f"t_{kind}", PARTY, SEAT, kind, since=w.tick)
        w.add_tenure(t)
        for via in (None, SEAT):
            with pytest.raises(NotYours):
                w.write("Tenure", mint_token(w, WriteClass.ACTS),
                        lambda t=t: setattr(t, "until", w.tick), record_kind="Tenure",
                        fieldname="until", driver="Act", actor=PARTY, via=via)
            assert t.live, f"the owner's own closure of his {kind} was not put back"
            mine = Tenure(f"t_mine_{kind}_{via}", PARTY, SEAT, kind, since=w.tick)
            with pytest.raises(NotYours):
                w.write("Tenure", mint_token(w, WriteClass.ACTS), lambda m=mine: w.add_tenure(m),
                        record_kind="Tenure", fieldname="since", driver="Act", actor=PARTY, via=via)
            assert mine not in w.tenures, f"the owner's own opening of a {kind} was not put back"
        w.write("Tenure", mint_token(w, WriteClass.ACTS), lambda t=t: setattr(t, "until", w.tick),
                record_kind="Tenure", fieldname="until", driver="Act", actor=DUKE, via=SEAT)
        assert not t.live, f"control: the judging seat's closure of the {kind} was refused"
        checked += 1
    assert checked == 2


def test_sc03a_a_ban_holder_is_refused_service_and_seating():
    """The `ban`'s two readers: `oblige` refuses its holder service (`duty.refused`), and `confer`
    declines to seat him (`confer`'s refusal). CONTROLS: the same two acts for an unbanned party
    execute."""
    def world(banned):
        w, d = _world()
        w.offices["off_reeve"] = Office("off_reeve", "Reeve", "S", ["issue"], faction="Crown",
                                        conferral="appointed", revocation="rung_above_same_faction")
        if banned:
            w.add_tenure(Tenure("t_ban", PARTY, SEAT, BAN_KIND, since=w.tick))
        return w, d
    confer = Act(id="cf", actor=DUKE, verb="confer", payload={"office": "off_reeve", "to": PARTY},
                 via=SEAT)
    oblige = Act(id="ob", actor=PARTY, verb="oblige", payload={"subject": SEAT})
    w, d = world(banned=False)
    assert "tenure.opened" in _kinds(_fold(w, d, confer))
    w, d = world(banned=False)
    w.step, w.frozen = Step.RESOLVE, False      # swearing to a seat is a draw (B25.04): the control plants a Success band, so it observes the admission and not the dice
    assert _kinds(d._fold(w, mint_token(w, WriteClass.ACTS), oblige, Resolution("Success", {}))) == ["duty.taken"]
    w, d = world(banned=True)
    out = _kinds(_fold(w, d, confer))
    assert "tenure.opened" not in out and set(out) <= set(VERB_TABLE["confer"].emits_on_refusal), out
    assert not [t for t in w.tenures if t.object == "off_reeve" and t.live]
    w, d = world(banned=True)
    assert _kinds(_fold(w, d, oblige)) == ["duty.banned"]      # B21.83: the `banned` clause's kind


def test_sc03a_a_mustered_army_excludes_a_person_held_in_custody(monkeypatch):
    """The `detain`'s third reader: `sides_of`'s army is the muster at the actor's settlement less
    every person in custody. `seat_people_at` (the seat's people, B21.79) is stubbed to a known list so the read under test is the
    exclusion alone; CONTROL: with nobody detained the list passes through unchanged."""
    w, _ = _world()
    w.persons["p_low"].weight = 2                   # WAR/4: one of the host is a cohort, so the host has men
    monkeypatch.setattr(world_q, "seat_people_at", lambda *a, **k: [DUKE, PARTY, "p_low"])      # v19: `sides_of` reads its host from `world_q.marching_host`
    march = Act(id="mr", actor=DUKE, verb="march", payload={"subject": "S"}, via=SEAT)
    claimants, _, _ = _sides.sides_of(w, march, "S", "a field")
    assert claimants == [DUKE, PARTY, "p_low"], claimants
    w.add_tenure(Tenure("t_det", PARTY, "off_dicastery", DETAIN_KIND, since=w.tick))
    claimants, _, _ = _sides.sides_of(w, march, "S", "a field")
    assert claimants == [DUKE, "p_low"], claimants


# ======================================================================================
# 9 -- v9 IN-49 `requisition`: THE REQUISITIONED RUNG (H-163 limit 3), THROUGH THE REAL FORMATION
# ======================================================================================
# `subject` bound the question's single referent, so a computed `requisition` aimed at whatever the seat
# holder was asked about -- a person, a Record, a rung his seat does not reach, an empty larder --
# and was refused there (H-163 limit 3). The channel is `queries/world_q.py::larders_in_purview`:
# the Rungs his OWN ledger names, holding the fixtures' requisition of their matter, inside the purview of a
# seat of his granting the remit act (`data/verbs.py::RUNG_REMIT_ACTS`), stamped on the question he
# answers as `Rung`; `requisition` declares `referent_class: Rung`. Every act below is COMPUTED --
# `questions_for`, the real `opening_set`, the real `pack_scenes` -- and folded by the real RESOLVE.
# Hand-built worlds only; nothing here asserts anything about the seed-0 realm (v9 §0.5).
# The common setup stocks `R` (the realm, outside the Duke's purview) as well as `S`, so the three
# controls differ from the executing world by the rung he was told of (`R` for `S`; `D` for `S`,
# which control 3 also stocks -- two changes), or by `S`'s grain (emptied).
# MUTATIONS, run at the build 2026-10-16. Each went RED, then was restored byte-exact and went GREEN:
#   * `larders_in_purview`'s `held > 0 and held >= amount and` deleted (the stores condition) -> the
#     empty-larder control RED (a computed requisition forms on the empty larder);
#   * `larders_in_purview`'s `any(purview_reaches(...))` replaced by `True` -> the outside-purview
#     control RED (the realm is stamped as a larder he may requisition);
#   * `larders_in_purview`'s `r != s.rung and` deleted (the treasury clause) -> the own-treasury
#     control RED (a computed requisition forms on `D`, the seat's own rung);
#   * `requisition`'s `referent_class: Rung` deleted from `verb_table.yaml` -> the plain-referent test RED
#     (a requisition forms on the clerk he was asked about) and the executing test RED (no `Rung` row is
#     exercised through a seat, so nothing is stamped);
#   * `_derive_operand`'s `and on_referent` dropped from the shortfall branch -> the operand test RED
#     (the requisition of `S` carries the realm's salt dearth).

from ..decision import assemble as _assemble
from ..decision import options as _options
from ..decision.choose import pack_scenes as _pack
from ..state.carriers import Question as _Question
from ..state.ids import H as _H

STOCK = 40


def _larder_world(told_of="S", grain_at_s=STOCK):
    """`tiny_world` with the realm `R` stocked too (outside `off_duke`'s purview, which is `D`'s
    subtree), `S`'s grain set to `grain_at_s`, and the Duke told of `told_of` by the deposit a
    witnessed `stores.changed` leaves (planted, so the cause is controlled). B12c.34: the Duke holds no `stores:` claim, so the offer is read at `larder_stock_read: world` (the control the
    flip to `believed` left; test_larder_reach.py owns the `believed` reading), the dial these tests do not test."""
    w, d = _world()
    w.fixtures = w.fixtures.sweep("larder_stock_read", "world")
    w.rungs["R"].stores = {"grain": STOCK}
    w.rungs["S"].stores["grain"] = grain_at_s
    w.persons[DUKE].ledger.append(Claim(f"c_told_{told_of}", DUKE, told_of, "stores.changed",
                                        True, w.tick, "firsthand", 100, "own"))
    return w, d


def _computed_requisitions(w, q=None):
    """The `requisition` acts the Duke forms -- on `q`, by default the question he answers first, which
    the classed referents ride -- through the real `opening_set`, packed by the real `pack_scenes`."""
    p = w.persons[DUKE]
    if q is None:
        qs = world_q.questions_for(w, p, since=(w.tick, 0))
        if not qs:
            return []
        q = qs[0]
    cands = [c for c in _options.opening_set(p, _assemble(p, q, 12), q, w.fixtures)
             if c.verb == "requisition"]
    mint = lambda who, verb, subj: _H(w.world_seed, w.tick, who, f"act:{verb}:{subj}")
    return [a for s in _pack(p, cands, 99, w.fixtures, mint) for a in s.acts]


@pytest.mark.usefixtures("consent_waived")
def test_in49_a_computed_requisition_of_a_larder_his_seat_reaches_executes_with_via_set(monkeypatch):
    """THE OBSERVABLE U9 NAMED, *"a `requisition` executes with `Act.via` set"*, FROM A COMPUTED ACT. The
    Duke is told of `S` (his own town, inside `D`): `larders_in_purview` offers exactly `S`, the
    computed `requisition` carries `subject = S` and `via = off_duke`, and the real fold executes it --
    `requisition.taken` in `w.log`, the fixtures' amount out of `S` and into the seat's treasury `D`."""
    every_reason(monkeypatch)          # v19 SUPPLY: these worlds give nobody a reason to levy
    w, d = _larder_world()
    assert world_q.larders_in_purview(w, w.persons[DUKE]) == ("S",)
    (lv,) = _computed_requisitions(w)
    assert lv.payload.get("subject") == "S" and lv.via == SEAT, (lv.payload, lv.via)
    amount = w.fixtures.get("default_transfer_amount")
    assert lv.payload.get("kind") == w.fixtures.get("default_store_kind") == "grain"
    assert lv.payload.get("amount") == amount and amount > 0
    before_s, before_d = w.rungs["S"].stores["grain"], (w.rungs["D"].stores or {}).get("grain", 0)
    assert _kinds(_fold(w, d, lv)) == ["requisition.taken"]
    assert [e for e in w.log if e.kind == "requisition.taken"], "requisition.taken never reached w.log"
    assert w.rungs["S"].stores["grain"] == before_s - amount
    assert w.rungs["D"].stores["grain"] == before_d + amount


def test_in49_a_rung_outside_the_seats_purview_raises_no_requisition():
    """CONTROL 1, ONE CHANGE: told of the stocked realm `R` instead of `S`. No seat of his reaches
    `R` (a Duke has no purview over the realm above him), so it is no larder he may requisition, nothing
    is stamped, and no `requisition` forms -- asserted on the formed acts AND by folding whatever forms."""
    w, d = _larder_world(told_of="R")
    assert w.rungs["R"].stores["grain"] == STOCK          # anti-vacuity: the larder is full
    assert world_q.larders_in_purview(w, w.persons[DUKE]) == ()
    acts = _computed_requisitions(w)
    assert [a.payload.get("subject") for a in acts] == [], acts


def test_in49_the_seats_own_treasury_raises_no_requisition():
    """CONTROL 3, ONE CHANGE: told of `D`, the seat's own rung, stocked. Purview is reflexive, but
    `D` is the treasury a requisition pays INTO, and a requisition of it into itself moves nothing (`_eff_requisition`'s
    G4 `NoOpReceipt`, `requisition.refused` on the `write` clause -- every computed corpus requisition before the
    clause). So it is no larder he may requisition and no `requisition` forms on it."""
    w, d = _larder_world(told_of=TREASURY)
    w.rungs[TREASURY].stores = {"grain": STOCK}
    assert G.purview_reaches(w, w.offices[SEAT], TREASURY)   # anti-vacuity: inside the purview
    acts = _computed_requisitions(w)
    assert [a.payload.get("subject") for a in acts] == [], acts
    assert world_q.larders_in_purview(w, w.persons[DUKE]) == ()


def test_in49_an_empty_larder_raises_no_requisition():
    """CONTROL 2, ONE CHANGE: `S` holds no grain. An empty larder is an occasion for nothing --
    the `requisition.refused` H-163 limit 3 measured -- so nothing is stamped and no `requisition` forms."""
    w, d = _larder_world(grain_at_s=0)
    acts = _computed_requisitions(w)
    assert [a.payload.get("subject") for a in acts] == [], acts
    assert world_q.larders_in_purview(w, w.persons[DUKE]) == ()


def test_in49_a_requisition_never_forms_on_a_plain_referent(monkeypatch):
    """THE PARTITION: a question whose plain referent is the clerk (`p_mid`), with nothing stamped,
    forms no `requisition` -- before the class it formed one on him and the fold refused it. CONTROL: the
    same question with `S` riding it as a `Larder` (B12c.13: the class `requisition` declares; was `Rung`) forms the requisition on `S` and nowhere else."""
    every_reason(monkeypatch)          # v19 SUPPLY: these worlds give nobody a reason to levy
    w, _ = _world()
    plain = _Question("q:claim:c_knows_p_mid", "claim_landed", (PARTY,), f"c_knows_{PARTY}")
    assert _computed_requisitions(w, q=plain) == []
    classed = _Question(plain.id, plain.source, plain.referents, plain.about,
                        classes=(("S", "Larder"),))
    assert [a.payload.get("subject") for a in _computed_requisitions(w, q=classed)] == ["S"]


def test_in49_a_claim_the_question_is_about_does_not_set_a_classed_levys_matter(monkeypatch):
    """THE OPERAND RULE, ONE PARTITION OVER (IN-45's document gate, extended to the shortfall and
    stores readers). The question he answers is about a `shortfall:salt` claim of 5 on `R`, and `S`
    rides it as a `Rung`: the requisition of `S` carries the fixtures' grain and amount -- what
    `larders_in_purview` stocked it by -- not the realm's salt dearth. AND ON THE OVERLAP (B-K close,
    COR 4 / LOG 1): a question about `S` itself, `S` riding it as a `Rung` too, still gives the requisition
    the fixtures' values -- the row is classed, so the claim does not re-aim it (this assertion read
    `("salt", 5)` before, pinning the mismatch)."""
    every_reason(monkeypatch)          # v19 SUPPLY: these worlds give nobody a reason to levy
    w, _ = _world()
    p = w.persons[DUKE]
    p.ledger.append(Claim("c_short_R", DUKE, "R", "shortfall:salt", 5, w.tick, "firsthand", 100,
                          "own"))
    p.ledger.append(Claim("c_short_S", DUKE, "S", "shortfall:salt", 5, w.tick, "firsthand", 100,
                          "own"))
    q = _Question("q:claim:c_short_R", "claim_landed", ("R",), "c_short_R",
                  classes=(("S", "Larder"),))
    (lv,) = _computed_requisitions(w, q=q)
    assert (lv.payload.get("kind"), lv.payload.get("amount")) == (
        w.fixtures.get("default_store_kind"), w.fixtures.get("default_transfer_amount")), lv.payload
    own = _Question("q:claim:c_short_S", "claim_landed", ("S",), "c_short_S",
                    classes=(("S", "Larder"),))
    assert [(a.payload.get("kind"), a.payload.get("amount"))
            for a in _computed_requisitions(w, q=own)] == [
        (w.fixtures.get("default_store_kind"), w.fixtures.get("default_transfer_amount"))]


def _formed(w, verb, q):
    """The operands of the `verb` Candidates the Duke forms on `q` (the real `opening_set`)."""
    p = w.persons[DUKE]
    return [c.operands for c in _options.opening_set(p, _assemble(p, q, 12), q, w.fixtures)
            if c.verb == verb]


def _plain_transfer(monkeypatch):
    """`transfer` as it was before B12c.12: no referent class, so it forms on the question's plain referents and reads the claim the question is about."""
    monkeypatch.setitem(VERB_TABLE, "transfer", dataclasses.replace(VERB_TABLE["transfer"], referent_class="", distinct=(), shortfall_sourced=False))


def test_in49_a_claim_about_the_stamped_rung_itself_does_not_set_the_levys_matter(monkeypatch):
    """THE OVERLAP (B-K close, COR 4 / LOG 1): the head question is about a `shortfall:salt` claim of
    5 on `S`, and `S` is ALSO stamped `Rung` -- the common case, since the claim about the larder
    ranks first. The classed `requisition` of `S` carries the fixtures' grain and amount, what the stamp
    checked. CONTROL, one change of ROW: `transfer` with its `Needy` class and `shortfall_sourced` taken off (B12c.12: it was the plain row until it was classed;
    `_plain_transfer`) on the same question and the same rung still reads the claim (19d's `salt`, 5) -- so the rule is the row's class, not the id's.
    MUTATION (seen red, 2026-10-16): `on_referent = q is None or subject in q.referents` restored in
    `_derive_operand` -> the requisition reads `("salt", 5)`."""
    every_reason(monkeypatch)          # v19 SUPPLY: these worlds give nobody a reason to levy
    w, _ = _world()
    w.persons[DUKE].ledger.append(Claim("c_short_S", DUKE, "S", "shortfall:salt", 5, w.tick,
                                        "firsthand", 100, "own"))
    q = _Question("q:claim:c_short_S", "claim_landed", ("S",), "c_short_S",
                  classes=(("S", "Larder"),))
    fx = (w.fixtures.get("default_store_kind"), w.fixtures.get("default_transfer_amount"))
    assert fx != ("salt", 5)                                     # anti-vacuity
    assert {(o.get("kind"), o.get("amount")) for o in _formed(w, "requisition", q)} == {fx}      # one candidate per share (v19 LEVY), each the fixtures' matter
    _plain_transfer(monkeypatch)
    assert ("salt", 5) in [(o.get("kind"), o.get("amount")) for o in _formed(w, "transfer", q)
                           if o.get("to") == "S"]


def test_in49_a_stores_claim_about_the_stamped_rung_does_not_set_the_levys_kind(monkeypatch):
    """`store_kind_of`'s guard made falsifiable: the head question is about a `stores:salt` level on
    `S`, `S` stamped `Rung`. The classed `requisition` carries the fixtures' kind; CONTROL, one change of
    row: `transfer` made plain (B12c.12: `_plain_transfer`; it is classed `Needy` since) on the same question reads `salt`. MUTATION (seen red, 2026-10-16):
    `if on_referent` dropped from `_derive_operand`'s `kind` branch -> the requisition carries `salt`."""
    every_reason(monkeypatch)          # v19 SUPPLY: these worlds give nobody a reason to levy
    w, _ = _world()
    w.persons[DUKE].ledger.append(Claim("c_st_S", DUKE, "S", "stores:salt", 30, w.tick,
                                        "firsthand", 100, "own"))
    q = _Question("q:claim:c_st_S", "claim_landed", ("S",), "c_st_S", classes=(("S", "Larder"),))
    assert w.fixtures.get("default_store_kind") != "salt"        # anti-vacuity
    assert {o.get("kind") for o in _formed(w, "requisition", q)} == {w.fixtures.get("default_store_kind")}
    _plain_transfer(monkeypatch)
    assert "salt" in [o.get("kind") for o in _formed(w, "transfer", q) if o.get("to") == "S"]


# ======================================================================================
# 10 -- v9 SC-03b (#453 §10.4 step 4): `determine` IS A CONTESTED ACT; `Tenure.degree` GAINS ITS WRITER
# ======================================================================================
# Two observations, kept apart (CLAUDE.md §0.1 pt 3). STATIC: what the loader reads of the DECLARED
# `writes:` (the row, the matrix cell, invariant 2 in both directions) -- it shows no producer. RUNTIME:
# a seeded contested determination actually leaves `Tenure.degree` on the opened edge, at the band the
# contest decided, and at `Failure` opens nothing.

import dataclasses                                                # noqa: E402
from ..data.arrangements import DEGREE_BANDS as BANDS             # noqa: E402
from ..queries.inputs import is_dismissed, is_failed              # noqa: E402
from ..state.carriers import is_clock_stage                       # noqa: E402
from ..data.matrix import matrix_row                              # noqa: E402
from ..manifest import resolve as _manifest_resolve               # noqa: E402
from ._before_walls import before_the_walls  # noqa: F401  (workplan v19 TOWN WALLS; its reason is in its module)


def test_sc03b_determine_is_a_contested_row_keyed_on_the_four_ladder_bands():
    row = VERB_TABLE["determine"]
    # B24.08: the prize is `a verdict`, the bench's own close (the proceeding's entry), deferred to ENCOUNTER, so the row also keys its `Declared` band, which
    # writes nothing (`march`'s `a field`'s precedent); the four ladder bands below are what they were
    assert row.contests == "a verdict", row.contests
    prize = _manifest_resolve("contest", "a verdict")
    assert prize is not None and prize["provider"] == "social_contest", prize
    assert prize["module_entry"] == "social_contest.proceeding" and (prize["step"], prize["declares"]) == ("ENCOUNTER", DECLARED), prize
    assert set(row.writes_by_degree) == set(row.emits_by_degree) == BANDS | {DECLARED}
    assert row.writes_at(DECLARED) == () and row.emits_at(DECLARED) == ("determine.declared",)
    # THE FALSIFIER'S DECLARED HALVES, literal: Failure writes nothing; Partial declares what the effect does,
    # the opening graded `Partial` -- the same three pairs as Success (`writes_note`; the gate admits a degree
    # only on an edge the write opens, so `Tenure.degree` alone at Partial was unbuildable).
    # v9 SC-02 `22b` step 24: the two MOVING bands add the determiner's own `Person.pursuits` (and its
    # `pursuit.moved`) after the three disposal pairs; `Partial`, the held matter, moves nothing.
    # v12 B21c.04 (CR-36): the two OPENING bands also declare `Record.exists`, LAST (a `disposes: Record` row's `resolution` mint); `Partial`
    # does not, so a Partial on such a row mints nothing.
    # B27.01 (ACQ edits 1-2): `Failure` writes the case file's stage and the docket (the failed determination is counted and may dismiss), and no Tenure and no pursuit.
    assert row.writes_at("Failure") == ("Record.stages", "DocketItem.matter") and row.writes_at("Partial") == tuple(
        p for p in row.writes_at("Success") if p != "Person.pursuits")      # v19 SENTENCE: a Partial convicts, so it may draw the warrant or the order a sentence carries
    assert row.writes_at("Success")[-2:] == row.writes_at("Overwhelming")[-2:] == ("Person.pursuits", "Record.exists")
    assert "Tenure.degree" in row.writes_at("Success") and "Tenure.degree" in row.writes_at("Overwhelming")
    assert row.writes_at("Success")[0] == "Tenure.since"        # the opening is the first pair, the effect's
    # B27.12: `matter.voided` is declared last at every band (a sitting that could not decide, at whatever band the draw fell: `_voided`); the band's own kinds are what they were.
    assert row.emits_at("Failure") == ("matter.undetermined", "matter.dismissed", "matter.voided")
    # v19 COURT: a winning band may also put the matter off (`matter.undetermined`, last): an adjournment, a motion held over.
    assert row.emits_at("Partial") == ("matter.determined", "matter.voided", "matter.undetermined")
    assert all(row.emits_at(b) == ("matter.determined", PURSUIT_MOVED, "matter.voided", "matter.undetermined") for b in ("Overwhelming", "Success"))
    # ONE refusal kind, because a contested row may key only one (the party-gap refusal emits the union).
    assert row.emits_on_refusal == ("determine.refused",), row.emits_on_refusal
    assert {k for v in row.refusals_by_clause.values() for k in v} == {"determine.refused"}
    assert "determine" in resolvable_verbs()


def test_sc03b_static_the_matrix_cell_has_no_unproduced_declaration_and_the_loader_enforces_both_ways(
        monkeypatch):
    """STATIC. The shipped cell carries no `unproduced:` (the verb declares the write). Each direction of
    invariant 2 is then PLANTED and the load refuses: the stale declaration kept after a verb writes the
    cell, and the orphan -- the verb stops declaring the write and the cell has no declaration. That the
    load is green shows the DECLARED writes agree; it does not show a producer (the runtime test does)."""
    cell = matrix_row("Tenure", "degree")
    assert not cell.unproduced, cell.unproduced
    monkeypatch.setitem(_verbs.MATRIX, ("Tenure", "degree"),
                        dataclasses.replace(cell, unproduced="H-162: kept after the verb declares it"))
    with pytest.raises(SystemExit, match=r"declares `unproduced:` and a verb writes it"):
        _verbs._load_verb_table()
    monkeypatch.undo()

    def drop(r):
        r["writes"] = {b: [p for p in ps if p != "Tenure.degree"] for b, ps in r["writes"].items()}
    _plant(monkeypatch, "determine", drop)
    with pytest.raises(SystemExit, match=r"\(Tenure, degree\) is written at RES and no verb writes it"):
        _verbs._load_verb_table()


def _determined(w, d, key):
    """One `determine` act folded; the Event it made and the party's disposal edges after it."""
    out = _fold(w, d, _determine(key, subject=PARTY))
    assert len(out) == 1, _kinds(out)
    return out[0], _obliges(w)


def test_sc03b_runtime_a_seeded_contested_determination_leaves_the_degree_on_the_opened_edge():
    """RUNTIME. Swept over two judges (the shipped `pool_default` and a strong one) and forty act ids each,
    every band of the ladder occurs, and each is observed against what the row declares for it:
      * Overwhelming / Success -- the edge is opened, owned by the party on the seat, and carries
        `degree == the band == the Event's degree`; the matter leaves the docket; `matter.determined`.
      * Partial -- `matter.determined` and the edge carries `degree == Partial` (the row declares the same
        three pairs as Success, `writes_note`: the gate admits a degree only on an edge the write opens).
      * Failure -- B27.01: at the shipped `ballots` 1 the first Failure DISMISSES: `matter.dismissed`, NO edge, the matter off the docket, and the Event's one change names the case file (its `failed` and
        `dismissed` stages), where it named nothing before.
    CONTROL (assert-that-asserted): all four bands were seen, and the counts add up to the folds made.
    B05.99 rewrite: the judge's strength is set by the pool floor (`JUDGE`'s device; `pool_default` now moves every score and
    governing score, B05.09/B05.25): the shipped floor (his pool 8) and a floor of 14 (was `pool_default` 2 and 12)."""
    seen: dict = {}
    for pool in (DEFAULT_FIXTURES.get("pool_floor"), 14):
        for i in range(40):
            w, d = _ready("determine", pool_floor=pool)
            ev, edges = _determined(w, d, f"sc03b_{pool}_{i}")
            band = ev.degree
            assert band in BANDS, band
            seen[band] = seen.get(band, 0) + 1
            if band == "Failure":
                case = world_q.case_file_of(w, next(i for i in w.docket if i.get(world_q.DOCKET_CASE)))
                assert ev.kind == "matter.dismissed" and not edges and [c.subject for c in ev.changes] == [case], (ev.kind, edges, ev.changes)
                assert world_q.docketed(w, PARTY) == []
                assert [st[1] for st in w.records[case].stages if is_failed(st) or is_dismissed(st)] == ["failed", "dismissed"]
                assert not [t for t in w.tenures if t.degree is not None]
            else:
                assert ev.kind == "matter.determined", (band, ev.kind)
                edge, = edges
                assert edge.degree == band and edge.live, (band, edge)
                assert world_q.docketed(w, PARTY) == []
    assert sum(seen.values()) == 80, seen
    assert set(seen) == BANDS, seen          # all four occurred, so no band's branch went unobserved


def test_sc03b_runtime_a_dismissed_matter_is_heard_again_only_on_something_new():
    """B27.01 (ACQ gate: *a second `open_case` on the same party carrying something new is admitted; without it, refused on `fresh`*). The Failure band dismisses the matter at `ballots` 1, so it is not
    heard again by the same bench on a later act: the party is off the docket, and an `open_case` on him is refused on `fresh` -- until the act carries one `new_items` item the actor holds, when it is
    admitted and the matter is heard on a NEW case file, whose own count starts at zero. Control: an act id that lands on `Failure` at the shipped judge is found first, so the dismissal is real, not assumed. (B05.99: the shipped judge is
    the shipped pool floor, overriding `JUDGE`'s.)"""
    for i in range(200):
        w, d = _ready("determine", pool_floor=DEFAULT_FIXTURES.get("pool_floor"))
        ev, edges = _determined(w, d, f"sc03b_again_{i}")
        if ev.degree == "Failure":
            break
    else:
        pytest.fail("fixture: no Failure draw in 200 act ids")
    assert not edges and world_q.docketed(w, PARTY) == [] and ev.kind == "matter.dismissed"
    assert _kinds(_fold(w, d, _open("again_bare"))) == ["case.refused"]                     # nothing new: refused (on `fresh`, below)
    verdict = evaluate(VERB_TABLE["open_case"].requires_typed, WorldReader(w, DUKE), binding_from_act(_open("again_bare")))
    assert verdict.value is False and verdict.failed == "fresh", verdict
    assert _kinds(_fold(w, d, _open("again_new", new_items=(f"c_knows_{PARTY}",)))) == ["case.opened"]     # something new the Duke holds: admitted
    assert len(world_q.docketed(w, PARTY)) == 1


def test_sc03b_a_failed_petition_borne_matter_dismisses_and_is_reopenable():
    """B27.01 (ACQ gate, verbatim shape): a planted `Failure` margin on a PETITION-BORNE matter (a petition carried onto the docket: the petition is its own case file) leaves no docket item naming the
    party, a `matter.dismissed` Event whose `changes` name the petition, no new Tenure, one `failed` and one `dismissed` stage at `ballots` 1, and a second `open_case` on the same party carrying
    something new is admitted (without it, refused on `fresh`). CONTROL: the stage cells are four, so MATTER ripens none of them (`is_clock_stage`); the carried petition's own clock stages are untouched.
    The Failure draw is found by sweeping act ids (as `test_sc03b_runtime_a_seeded...`), the world rebuilt for each."""
    for i in range(100):
        w, d = _world()
        out = _fold(w, d, Act(id="file", actor="p_low", verb="petition", payload={"record": "pet_acq", "subject": PARTY, "to": DUKE, "from": "Hh"}))
        assert _kinds(out) == ["petition.filed"], _kinds(out)
        assert _kinds(_fold(w, d, Act(id="carry", actor="p_low", verb="carry", payload={"subject": "pet_acq"}))) == ["petition.carried"]
        clock = list(w.records["pet_acq"].stages)
        tenures = len(w.tenures)
        out = _fold(w, d, _determine(f"acq_{i}"))
        if out[0].degree == "Failure":
            break
    else:
        pytest.fail("fixture: no Failure draw in 100 act ids")
    ev, = out
    assert ev.kind == "matter.dismissed" and [c.subject for c in ev.changes] == ["pet_acq"], (ev.kind, ev.changes)
    assert world_q.docketed(w, PARTY) == [] and len(w.tenures) == tenures
    stages = w.records["pet_acq"].stages
    assert stages[:len(clock)] == clock and [(st[1], st[3]) for st in stages[len(clock):]] == [("failed", PARTY), ("dismissed", PARTY)], stages
    assert not any(is_clock_stage(st) for st in stages[len(clock):])
    assert _kinds(_fold(w, d, _open("reopen"))) == ["case.refused"]
    assert _kinds(_fold(w, d, _open("reopen_new", new_items=(f"c_knows_{PARTY}",)))) == ["case.opened"]


def test_sc03b_a_bench_close_reads_no_judges_dice_so_a_judge_of_the_least_is_never_refused():
    """B24.10 REPOINT (the premise is gone). It was S27.4 (`Ob > 2 x Pool`) reached by the single-roll `determine`: a judge whose pool was under 1D came back as
    the row's one refusal kind, with no degree. A determination is the BENCH'S close now (`social_contest.proceeding`): drawn by an ordinary bench at the middle
    of the scale (`close_record`; no judge's own dice enter it) and, by the module's own rule, never refused (`_resolve_proceeding`: S27.4 is read on an
    `exchange` close alone). So a judge holding the least of every attribute, on the same act id, lands the same Event, band and disposal as the shipped judge,
    and takes the matter off the docket as it did, and the Event's whole ending (every beat's margin and each verdict's band) is the same. THE POOL FLOOR IS THE SHIPPED ONE, not `JUDGE`'s 60:
    at 60 every judge floors to the same pool and equality would hold whether the judge's dice entered or not. The judge's pool is PLANTED at the one pool reader (`sigma.faculty`), for
    the judge alone, as the single-roll test this replaced did, and the fold ASKS THE POOL READER NOTHING (recorded: an attribute is not the dice, and a least-attribute judge DOES move the
    sitting at the shipped floor, because a bench member also decides in the room: observed `matter.undetermined` where the shipped judge's reads `matter.determined`; what the close
    never reads is the judge's pool). CONTROL: the shipped judge's own fold resolves to a band; the planted pools (0, one die, a hundred) are not the judge's own."""
    from ..seam.wrappers import sigma

    real = sigma.faculty

    def run(pool):
        w, d = _ready("determine", pool_floor=DEFAULT_FIXTURES.get("pool_floor"))
        asked, mp = [], pytest.MonkeyPatch()
        mp.setattr(sigma, "faculty", lambda w_, p, verb, skill=None: (asked.append((p.id, verb)), real(w_, p, verb, skill=skill) if pool is None or p.id != DUKE else pool)[1])
        try:
            out = _fold(w, d, _determine("zpool"))
        finally:
            mp.undo()
        assert len(out) == 1 and out[0].kind != "determine.refused", (pool, _kinds(out))
        assert asked == [], (pool, asked)                      # the bench close asks nobody's pool: no judge's dice enter it
        return out[0].kind, out[0].degree, out[0].ending, len(_obliges(w)), len(world_q.docketed(w, PARTY))
    control = run(None)
    assert control[1] in BANDS and control[2], control
    assert run(0) == control == run(1) == run(100), control

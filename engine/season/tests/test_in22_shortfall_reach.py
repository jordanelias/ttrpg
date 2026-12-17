"""v9 IN-22 · CARRY-SHORTFALL, THE REACH HALF (#457 `:162`; `H-160` limit 2): a shortfall reaches the
governors whose seat's purview contains the drained larder.

EXIT (#457, verbatim): *a governor's `questions_for` holds the claim and a candidate forms in
`harness/scarce.py`'s world.* FALSIFIER: *the claim held by a governor outside the shortfall's reach and
purview, or by none -> fail.*

The world is `scarce.governed`: `scarce.build` plus two reeves, each seated on a territory and living
there, so neither stands at `set_hungry` nor holds it. One seat's rung contains the hungry town, the
other's is a sibling territory. Everything else is the shipped loop: MATTER's draw records the
shortfall on the drained larder's write, WITNESS deposits it, `questions_for` admits it through
`reach`, `opening_set` forms the `transfer`.

Each assertion below is paired with the arm that would show it wrong: the far reeve (outside purview),
`observation_deposit_mode: none`, `fan_out_mode: presence_only` (the seat channel off), and an ACT's
reads (which stay the actor's). Every loop that asserts per item asserts that it asserted.

THE PAYING HALF (`H-160` limit 1, through `H-158`'s seat alternative) is the last block: `transfer`'s
first eligibility alternative is `remit:issue`, so a holder of a seat granting `issue` exercises it
(`Act.via`) and gives from the SEAT'S rung, its treasury (`decision/options.py::treasury_of`, the
snapshot the hold carries) rather than from his own home. In `scarce.governed` the reeve lives in a
hearth with no larder and his seat's rung, `terr_march`, holds the treasury, so the two readings of
`from` lead to different outcomes. FALSIFIER: the reeve's computed `transfer` EXECUTES out of
`terr_march` to the hungry town, `via` his seat, carrying the claim's kind and amount, with matter
conserved against a twin whose reeve does not act. CONTROLS: the far reeve forms no transfer to the
town; an unseated giver (the steward) still mints `via=None` from his own containing rung.
[ASSUMPTION; medium; Jordan to correct; revert: a ruling that an `own` verb may be exercised through a
seat] -- `H-158`'s two remedies, and this is the eligibility one.
"""

from __future__ import annotations

from ..data.fixtures import DEFAULT_FIXTURES, X1_FIXTURES
from ..data.requires import SHORTFALL_PREDICATE
from ..data.rosters import CHANNEL_CLAIM_SOURCE
from ..data.verbs import VERB_TABLE
from ..decision import make_chooser
from ..decision.budget import budget
from ..decision.options import (containing_rung_of, exercised_seat, opening_set, operands_for,
                                treasury_of)
from ..harness import scarce as S
from ..loop import resolve as _resolve_mod
from ..loop.driver import resolvable_verbs
from ..loop.witness import SEAT_CHANNEL
from ..queries import world_q
from ..state.carriers import Claim, View
from ..state.ids import H, draw_factory
from .test_demand_delivery import _season
from .test_territorial_subsistence import CONTROL_ARM, LIVE_ARMS, SHIPPED_ARM

GOVERNORS = (S.REEVE, S.FAR_REEVE)


# B12b.44: `scarce.governed` is sized at the x1 arm (grain 2, salt 1), so every world in this file plants it.
# S-R04.c6.03: `scarce.governed` takes the fixtures it is handed, so the chain this file measures (the cohort's draw stops at the nearest rung holding any, leaving `set_hungry` short) is read at its own arm: `larder_walk` `first`
X1 = X1_FIXTURES.sweep("larder_walk", "first").sweep("hunger_loss", "per_cohort")   # B98.31: `hunger_loss` ships `per_head`; this file reads the chain at the body-loss arm it was measured at (the loss is `body_step` times the units short, a weight-10 cohort dying at 67)


def _recorded(w) -> dict:
    """What MATTER recorded at the hungry larder: `{predicate: units}`, off the log."""
    return {o.predicate: o.value for e in w.log for o in e.observed
            if o.subject == S.HUNGRY and str(o.predicate).partition(":")[0] == SHORTFALL_PREDICATE}


def _held(w, pid) -> dict:
    return {c.predicate: (c.value, c.source) for c in w.persons[pid].ledger
            if c.subject == S.HUNGRY and str(c.predicate).partition(":")[0] == SHORTFALL_PREDICATE}


def _one_season(fixtures=X1):
    # `steward_holds=False`: nobody HOLDS the hungry town, so the document channel admits nobody to
    # its larder write and the only route left to a person not standing there is the one under test.
    w = S.governed(fixtures=fixtures, steward_holds=False)
    _season(w)
    return w


def _knows_stock(w, pid, rung, n=500):
    """B11F1.09: a `transfer` forms only from a rung his own ledger holds a positive `stores:<kind>` claim of; the hearths here hold no stock the report reaches, so the giver is told of it."""
    w.persons[pid].ledger.append(Claim(f"c_b11f109_{pid}", pid, rung, f"stores:{w.fixtures.get('default_store_kind')}", n, w.tick, "firsthand", 100, "own"))


def test_in22_the_world_isolates_purview_as_the_only_difference():
    """THE PRECONDITION, ASSERTED SO THE FALSIFIER CANNOT PASS FOR ANOTHER REASON: neither reeve
    stands at the hungry town or holds it, both hold a live seat with a rung, and exactly one seat's
    purview contains the town."""
    w = S.governed(fixtures=X1, steward_holds=False)
    assert S.HUNGRY not in {world_q.place_of(w, g) for g in GOVERNORS}
    assert not [t for t in w.tenures if t.live and t.object == S.HUNGRY and t.kind == "hold"]
    for g, seat in ((S.REEVE, S.REEVE_SEAT), (S.FAR_REEVE, S.FAR_SEAT)):
        assert w.offices[seat].rung is not None
        assert any(t.kind == "hold" and t.live and t.object == seat for t in w.persons[g].tenures)
    assert world_q.governors_of(w, S.HUNGRY) == [S.REEVE]
    assert S.HUNGRY in world_q.reach(w, w.persons[S.REEVE])
    assert S.HUNGRY not in world_q.reach(w, w.persons[S.FAR_REEVE])


def test_in22_the_governor_inside_purview_holds_the_claim_and_the_one_outside_does_not():
    """THE FALSIFIER, BOTH WAYS. The reeve whose seat contains the town holds every shortfall MATTER
    recorded there, at the recorded units, with the seat channel's source; the far reeve holds none.
    Checked per recorded kind, and the count is asserted so an empty record cannot pass."""
    w = _one_season()
    recorded = _recorded(w)
    assert recorded, "MATTER recorded no shortfall at the hungry larder; nothing below is observed"
    inside, outside = _held(w, S.REEVE), _held(w, S.FAR_REEVE)
    checked = 0
    for pred, units in sorted(recorded.items()):
        assert inside.get(pred) == (units, CHANNEL_CLAIM_SOURCE[SEAT_CHANNEL]), (pred, inside)
        assert pred not in outside, (pred, outside)
        checked += 1
    assert checked >= 1
    assert outside == {}, "a governor outside the shortfall's purview holds it"
    assert inside, "no governor holds the shortfall"


def test_in22_the_governor_learns_the_reads_and_not_the_write():
    """A REPORT, NOT A WITNESSING: the reeve holds no event-kind or `seen` claim about the larder's
    write -- only what MATTER recorded. The hungry cohort, standing there, holds both (CONTROL that
    the write was witnessed at all)."""
    w = _one_season()
    # v10 CR-23 (`H-243`): the draw that empties the larder is also a stock CROSSING, so MATTER records
    # `stores:<kind>` (0) on the same write beside the shortfall. Both are reads MATTER recorded on the
    # larder's own `stores.changed`, so "only what MATTER recorded" is all of them, at their recorded units
    # (was: the shortfall predicates alone, `_held`).
    recorded = {o.predicate: o.value for e in w.log if e.kind == "stores.changed"
                for o in e.observed if o.subject == S.HUNGRY}
    assert any(p.startswith("stores:") for p in recorded), recorded      # the crossing was recorded
    reeve_other = [c for c in w.persons[S.REEVE].ledger
                   if c.subject == S.HUNGRY and recorded.get(c.predicate, object()) != c.value]
    assert reeve_other == [], [(c.predicate, c.source) for c in reeve_other]
    people = {c.predicate for c in w.persons[S.POPULACE].ledger if c.subject == S.HUNGRY}
    assert "stores.changed" in people and set(_recorded(w)) <= people, people


def test_in22_the_governors_questions_for_holds_the_claim_and_a_transfer_forms_from_it():
    """THE EXIT: the reeve's `questions_for` holds a `claim_landed` question about a shortfall claim,
    and `opening_set` on it forms a `transfer` to the hungry town carrying the claim's own kind and
    amount. The far reeve has no such question."""
    w = _one_season()
    reeve = w.persons[S.REEVE]
    q = S.shortfall_question(w, S.REEVE)
    assert q is not None and q.source == "claim_landed", [x.about for x in world_q.questions_for(w, reeve)]
    claim = next(c for c in reeve.ledger if c.id == q.about)
    (cand,) = [c for c in opening_set(reeve, View(reeve.id, [], 99, q), q, w.fixtures)
               if c.verb == "transfer"]
    ops = cand.operands
    assert ops["to"] == S.HUNGRY
    assert (f"{SHORTFALL_PREDICATE}:{ops['kind']}", ops["amount"]) == (claim.predicate, claim.value)
    assert S.shortfall_question(w, S.FAR_REEVE) is None


def test_in22_control_the_none_arm_deposits_nothing_to_a_governor():
    w = _one_season(X1.sweep("observation_deposit_mode", "none"))
    assert _recorded(w), "the record was still made; only its deposit is the arm's"
    assert _held(w, S.REEVE) == {} and _held(w, S.FAR_REEVE) == {}


def test_in22_control_the_route_rides_the_seat_channel_and_is_off_under_presence_only():
    w = _one_season(X1.sweep("fan_out_mode", "presence_only"))
    assert _recorded(w)
    assert _held(w, S.REEVE) == {}
    assert _held(w, S.POPULACE), "presence still admits the people standing at the larder"


def test_in22_an_acts_reads_do_not_reach_a_governor():
    """ACTORLESS ONLY. The steward's executed `transfer` out of the granary carries the fold's reads of
    the granary's stores, and the granary lies inside the reeve's purview -- yet those reads stay the
    steward's (`H-122`'s `actor` arm). Asserted that the transfer EXECUTED, or the absence is vacuous."""
    # B12c.34: the season report (`stock_report`, shipped `season`) deposits `stores:` into every seat over the granary, the reeve's among them; this test asks whether an ACT's reads reach him, so MATTER's
    # report is pinned to its control `crossing`, the dial not tested here
    w = S.governed(seed=7, fixtures=X1.sweep("stock_report", "crossing"))   # seed re-picked at B98.46 (was 10: distance_step 1.0 moved the transfer there; seeds 0..12 scanned, 7 is the one that passes), earlier at B06.99 (was 0, then 4) and again at the B12c close: the stream changed (seeds 0..11 scanned; 10 is the one where the steward transfers at every dial arm, spoilage on or off, labour on or off, the draw planted or not)
    d = _season(w)
    _knows_stock(w, S.STEWARD, S.GRANARY)
    mint = lambda pid, verb, subj: H(w.world_seed, w.tick, pid, f"act:{verb}:{subj}")
    real = make_chooser(w.fixtures, mint, verbs=resolvable_verbs(),
                        draw=draw_factory(w.world_seed, lambda: w.tick))
    only_steward = lambda p, v, s, b: real(p, v, s, b) if p.id == S.STEWARD else []
    n = len(d.resolved)
    _season(w, only_steward, S.shortfall_question(w, S.STEWARD), d)
    made = {e.causes[0] for e in w.log if e.kind == "transfer.made"}
    assert [a for a in d.resolved[n:] if a.verb == "transfer" and a.id in made], "no transfer executed"
    assert S.GRANARY in [r for r in world_q.reach(w, w.persons[S.REEVE])]
    steward = [c for c in w.persons[S.STEWARD].ledger
               if c.subject == S.GRANARY and str(c.predicate).startswith("stores:") and c.id != f"c_b11f109_{S.STEWARD}"]    # the planted claim is not the fold's read
    reeve = [c for c in w.persons[S.REEVE].ledger
             if c.subject == S.GRANARY and str(c.predicate).startswith("stores:")]
    assert steward and not reeve, (len(steward), [(c.predicate, c.source) for c in reeve])


# ======================================================================================
# THE PAYING HALF -- `H-160` limit 1, through `H-158`'s seat alternative
# ======================================================================================


def _paying_run(acting=(S.REEVE,), between=None):
    """Season 1 with nobody choosing: MATTER drains the hungry larder and the reeve's seat receives
    the record. Season 2 with the REAL chooser and fold serving only `acting`, with TWO instrument
    choices, each the driver's or the chooser's own probe seam and each stated: every deliberation
    is on the reeve's shortfall question (the driver's override -- `scarce.run`'s `H-54` reason:
    which landed question a person answers is not this position's), and the chooser's `verbs=` is
    narrowed to `transfer`. MEASURED without the second: under the full roster the reeve's formed
    `transfer` (from `terr_march`, the claim's kind and amount) is outscored in that season by
    `requisition`, `work`, `examine` and others -- which verb a person prefers is the chooser's score, not
    this position's, and the falsifier is that the candidate EXECUTES once chosen. `acting=()` is
    the CONTROL twin: the same world and the same two barriers, nobody acting. `between(w)`, if
    given, runs after the question is read and before season 2. Returns `(world, question,
    season-2 acts, season-2 Events)`."""
    w = S.governed(fixtures=X1, steward_holds=False)
    d = _season(w)
    q = S.shortfall_question(w, S.REEVE)
    assert q is not None, "the reeve holds no shortfall question; nothing below is observed"
    if between is not None:
        between(w)
    mint = lambda pid, verb, subj: H(w.world_seed, w.tick, pid, f"act:{verb}:{subj}")
    real = make_chooser(w.fixtures, mint, verbs=resolvable_verbs() & {"transfer"},
                        draw=draw_factory(w.world_seed, lambda: w.tick))
    only = lambda p, v, s, b: real(p, v, s, b) if p.id in acting else []
    n, n_log = len(d.resolved), len(w.log)
    _season(w, only, q, d)
    return w, q, d.resolved[n:], w.log[n_log:]


def test_in22_the_governor_pays_the_shortfall_out_of_his_seats_rung_through_his_seat(monkeypatch):
    """THE FALSIFIER OF THE PAYING HALF, in a seeded run of the shipped chooser and fold: the reeve's
    computed `transfer` EXECUTES (`transfer.made`), exercised through his seat (`Act.via`), out of the
    seat's rung -- NOT his home, which holds nothing -- to the hungry town, carrying the claim's own
    kind and amount; and the matter it moved is exactly the difference against the control twin.
    B12c.12: the transfer is drawn, so the band is planted at `Success` (a whole delivery) for it and its twin."""
    monkeypatch.setattr(_resolve_mod, "degree_of", lambda *a, **k: "Success")
    w, q, acts, events = _paying_run()
    claim = next(c for c in w.persons[S.REEVE].ledger if c.id == q.about)
    made = {e.causes[0] for e in events if e.kind == "transfer.made" and e.causes}
    paid = [a for a in acts if a.actor == S.REEVE and a.verb == "transfer" and a.id in made]
    assert len(paid) == 1, [(a.verb, a.via, a.payload, a.id in made) for a in acts]
    (a,) = paid
    op = dict(a.payload)
    seat_rung = w.offices[S.REEVE_SEAT].rung
    assert a.via == S.REEVE_SEAT, a.via
    assert op["from"] == seat_rung == S.MARCH, op
    assert op["from"] != world_q.place_of(w, S.REEVE) == S.REEVE_HEARTH
    assert op["to"] == S.HUNGRY
    assert (f"{SHORTFALL_PREDICATE}:{op['kind']}", op["amount"]) == (claim.predicate, claim.value)
    # CONSERVED, AGAINST THE TWIN: the same two barriers with nobody acting. Every other draw is
    # identical between the two, so the only difference is the payment.
    c, _, _, _ = _paying_run(acting=())
    kind, amount = op["kind"], op["amount"]
    moved = {r: w.rungs[r].stores.get(kind, 0) - c.rungs[r].stores.get(kind, 0)
             for r in (S.MARCH, S.HUNGRY)}
    assert moved == {S.MARCH: -amount, S.HUNGRY: amount}, moved


def test_in22_the_governor_outside_purview_forms_no_transfer_to_the_town():
    """CONTROL: the far reeve's seat is the same kind of seat with the same grant (so his `transfer`
    would go through it too), and its purview does not contain the town -- so no question he holds
    forms a `transfer` to it. The same sweep over the reeve's questions DOES form one, which is what
    keeps the far reeve's empty result from being vacuous."""
    w = _one_season()

    def to_town(pid):
        p = w.persons[pid]
        return [(q.about, c.operands) for q in world_q.questions_for(w, p)
                for c in opening_set(p, View(p.id, [], 99, q), q, w.fixtures)
                if c.verb == "transfer" and c.operands.get("to") == S.HUNGRY]

    assert exercised_seat(w.persons[S.FAR_REEVE], VERB_TABLE["transfer"]) == S.FAR_SEAT
    assert to_town(S.FAR_REEVE) == []
    assert to_town(S.REEVE), "the reeve forms no transfer to the town either; the control is vacuous"


def test_in22_control_an_unseated_giver_still_gives_from_where_he_stands_with_no_seat():
    """CONTROL: the alternative names a seat, so a person holding none falls through to `own` exactly as
    before -- `exercised_seat` is `None` and `from` is his own containing rung. The steward (no seat)
    in `scarce.build`, against the reeve (seated) in `scarce.governed`, on the same verb row."""
    row = VERB_TABLE["transfer"]
    w = S.build(fixtures=X1)
    steward = w.persons[S.STEWARD]
    assert exercised_seat(steward, row) is None
    _season(w)
    q = S.shortfall_question(w, S.STEWARD)
    assert q is not None
    (cand,) = [c for c in opening_set(steward, View(steward.id, [], 99, q), q, w.fixtures)
               if c.verb == "transfer"]
    assert cand.operands["from"] == S.GRANARY, cand.operands
    g = S.governed(fixtures=X1)
    reeve = g.persons[S.REEVE]
    assert exercised_seat(reeve, row) == S.REEVE_SEAT
    assert treasury_of(reeve, S.REEVE_SEAT) == g.offices[S.REEVE_SEAT].rung == S.MARCH


def test_in22_a_seat_granting_no_issue_exercises_nothing_and_its_holder_gives_as_himself(monkeypatch):
    """CONTROL ON THE GRANT: the alternative is `remit:issue`, read off the hold's own grant, so a seat
    whose remit lacks `issue` admits nothing through it, and its holder's transfer mints `via=None`
    from his own home. Built by removing the cause -- the builder's remit, before seating stamps the
    grant -- not by editing the result."""
    monkeypatch.setattr(S, "REEVE_REMIT", [])
    w = S.governed(fixtures=X1, steward_holds=False)
    reeve = w.persons[S.REEVE]
    assert exercised_seat(reeve, VERB_TABLE["transfer"]) is None
    _season(w)
    _knows_stock(w, S.REEVE, S.REEVE_HEARTH)
    q = S.shortfall_question(w, S.REEVE)
    assert q is not None, "the seat channel no longer reaches him; the control observes nothing"
    (cand,) = [c for c in opening_set(reeve, View(reeve.id, [], 99, q), q, w.fixtures)
               if c.verb == "transfer"]
    assert cand.operands["from"] == S.REEVE_HEARTH, cand.operands


def _seat_hold(w, pid, seat):
    (t,) = [t for t in w.persons[pid].tenures if t.kind == "hold" and t.live and t.object == seat]
    return t


def _rungless(w):
    """The reeve's seat loses its rung and the grant's one writer re-stamps the sitting holder
    (`World._grant_remit(force=True)`, `establish`'s path): the grant still carries `issue`, and no
    treasury."""
    w.offices[S.REEVE_SEAT].rung = None
    t = _seat_hold(w, S.REEVE, S.REEVE_SEAT)
    assert w._grant_remit(t, force=True)
    assert "issue" in t.granted_acts and t.seat_rung is None


def _partial_grant(w):
    """A HAND-BUILT partial grant: the hold carries `remit_acts` and no `seat_rung` key at all."""
    t = _seat_hold(w, S.REEVE, S.REEVE_SEAT)
    del t.payload["seat_rung"]
    assert "issue" in t.granted_acts and t.seat_rung is None


def _gives_as_himself(w, q):
    """The three readers of the seat agree for a holder whose `issue` seat has no treasury:
    `exercised_seat` names none, `operands_for`'s `from` is where he stands, and the formed
    Candidate's `from` is the same. A row that binds no `from` (`issue`, `requisition`) still goes
    through the seat -- the filter is the treasury's, not the grant's."""
    reeve = w.persons[S.REEVE]
    row = VERB_TABLE["transfer"]
    assert exercised_seat(reeve, row) is None
    ops = operands_for(reeve, row, q, S.HUNGRY, w.fixtures)
    assert ops is not None and ops["from"] == containing_rung_of(reeve) == S.REEVE_HEARTH, ops
    (cand,) = [c for c in opening_set(reeve, View(reeve.id, [], 99, q), q, w.fixtures)
               if c.verb == "transfer"]
    assert cand.operands["from"] == S.REEVE_HEARTH, cand.operands
    checked = 0
    for verb in ("issue", "requisition"):
        assert "from" not in VERB_TABLE[verb].requires_typed.operands()
        assert exercised_seat(reeve, VERB_TABLE[verb]) == S.REEVE_SEAT, verb
        checked += 1
    assert checked == 2


def test_in22_a_rungless_issue_seat_is_passed_over_and_via_and_from_agree():
    """A SEAT WITH NO TREASURY EXERCISES NO `transfer`: its holder falls through to `own`, so the
    act mints `via=None` from his own home -- the seat, `from` and `via` all agree. CONTROL: the
    same holder with the rung intact exercises the seat (the paying-half tests above)."""
    w = _one_season()
    q = S.shortfall_question(w, S.REEVE)
    assert q is not None
    assert exercised_seat(w.persons[S.REEVE], VERB_TABLE["transfer"]) == S.REEVE_SEAT
    _rungless(w)
    _knows_stock(w, S.REEVE, S.REEVE_HEARTH)
    _gives_as_himself(w, q)
    # THE ACT `pack_scenes` MINTS, in the seeded run of the shipped chooser and fold.
    w2, _, _acts, events = _paying_run(between=lambda w: (_rungless(w), _knows_stock(w, S.REEVE, S.REEVE_HEARTH)))
    # B12c.12: the act is refused at its `stores` clause and a drawn task refused there is not in the fold set (`SeasonDriver.resolved`), so it is read off the act store by the Events it caused
    mine = list({a.id: a for a in (w2.acts.get(c) for e in events for c in (e.causes or ())) if a is not None
                 and a.actor == S.REEVE and a.verb == "transfer"}.values())
    assert mine, "the reeve minted no transfer; nothing is observed"
    for a in mine:
        assert a.via is None and dict(a.payload)["from"] == S.REEVE_HEARTH, (a.via, a.payload)


def test_in22_a_partial_grant_without_a_seat_rung_is_passed_over_too():
    w = _one_season()
    q = S.shortfall_question(w, S.REEVE)
    assert q is not None
    _partial_grant(w)
    _knows_stock(w, S.REEVE, S.REEVE_HEARTH)
    _gives_as_himself(w, q)


def test_in22_the_governors_shortfall_claim_is_refracted_by_the_gain():
    """THE PURVIEW DEPOSIT PASSES THROUGH REFRACTION (`loop/witness.py::_refract`, `H-199`): the
    reeve's shortfall claim is sourced `inferred`, the most removed rank (3/4, one spacing, `H-199`), so its
    confidence is 100 at the control gain 0 and 63 at the shipped 0.5. Asserted per held claim, and that one was held."""
    got = {}
    for gain in (0.0, 0.5):
        w = _one_season(X1.sweep("refraction_gain", gain))
        held = [c for c in w.persons[S.REEVE].ledger if c.subject == S.HUNGRY
                and str(c.predicate).partition(":")[0] == SHORTFALL_PREDICATE]
        assert held, f"the reeve holds no shortfall claim at gain {gain}; nothing is observed"
        assert {c.source for c in held} == {CHANNEL_CLAIM_SOURCE[SEAT_CHANNEL]} == {"inferred"}
        got[gain] = {c.confidence for c in held}
    assert got == {0.0: {100}, 0.5: {63}}, got


# ======================================================================================
# THE LIVE ARM (v9 IN-22, B-F; `H-160` limit (3) RULED a balance number, not a blocker,
# 2026-10-12): SE-01's hunger arm on, in `scarce.governed`, where the shortfall is recorded.
# ======================================================================================
# `H-125`'s live arms, imported from the one derivation that reads them off the register's own
# `sweep:` row (`test_territorial_subsistence.py`): `body_step` 0 is the control (the sweep's first
# point); every other arm is one SE-01 built and exercised. v10 REM-52: the SHIPPED default is the live
# arm `SHIPPED_ARM` (10), so the control is swept in-process (`_armed(CONTROL_ARM)`), and the tests that
# read `_one_season()` unswept read the season with hunger ON.


def _armed(step):
    return _one_season(X1.sweep("body_step", step))


def test_in22_live_arm_the_hunger_bites_and_the_claim_still_reaches_the_governor_in_purview():
    """THE EXIT, with the arm ON: SE-01's `body_step` falls the hungry cohort's body by `step` times
    the shortfall MATTER recorded (so the test is not passable with the arm off: the body is
    asserted to have fallen, to the unit), and the reeve whose seat's purview holds the town holds
    the very claims MATTER recorded, at the recorded units. The far reeve holds none. At `67` the
    cohort dies in the barrier that records its shortfall, and the claim is still deposited: the
    bodies pass removes the cohort (`loop/matter.py`) BEFORE the drained larder's write carries the
    record, and the seat channel keys on `governors_of` the larder, not on the dead cohort."""
    control = _armed(CONTROL_ARM)             # v10 REM-52: swept in-process; the shipped default is a live arm
    assert CONTROL_ARM == 0, "the sweep's first point is no longer the control; `H-125` disagrees"
    assert control.persons[S.POPULACE].body == DEFAULT_FIXTURES.get("condition_scale")
    was = control.persons[S.POPULACE].body
    checked, fell, died = 0, 0, 0
    for step in LIVE_ARMS:
        w = _armed(step)
        recorded = _recorded(w)
        assert recorded == _recorded(control), "the arm moved what MATTER records; it should move bodies"
        assert recorded, "MATTER recorded no shortfall; nothing below is observed"
        lost = step * sum(recorded.values())
        cohort = w.persons.get(S.POPULACE)
        if was - lost > 0:
            assert cohort is not None and cohort.body == was - lost, (step, lost)
            fell += 1
        else:
            assert cohort is None, (step, "a body at 0 routes to remove_person")
            died += 1
        inside = _held(w, S.REEVE)
        for pred, units in sorted(recorded.items()):
            assert inside.get(pred) == (units, CHANNEL_CLAIM_SOURCE[SEAT_CHANNEL]), (step, pred, inside)
            checked += 1
        assert _held(w, S.FAR_REEVE) == {}, "a governor outside the shortfall's purview holds it"
    assert LIVE_ARMS and checked >= 2 * len(LIVE_ARMS)
    # BOTH BRANCHES OBSERVED: the docstring's `67` claim (dies, claim still deposited) and the
    # body-falls claim are each exercised by at least one arm, or a re-swept `H-125` drops one silently.
    assert fell >= 1 and died >= 1, (fell, died)


def test_in22_live_arm_the_governors_question_forms_a_transfer_from_the_claim_with_the_arm_on():
    """THE CHAIN PAST THE DEPOSIT, with the arm on: at each live arm the reeve's `questions_for`
    holds the `claim_landed` question and `opening_set` forms the `transfer` to the hungry town
    carrying the claim's own kind and amount; the far reeve forms none."""
    for step in LIVE_ARMS:
        w = _armed(step)
        reeve = w.persons[S.REEVE]
        q = S.shortfall_question(w, S.REEVE)
        assert q is not None and q.source == "claim_landed", (step, q)
        claim = next(c for c in reeve.ledger if c.id == q.about)
        (cand,) = [c for c in opening_set(reeve, View(reeve.id, [], 99, q), q, w.fixtures)
                   if c.verb == "transfer"]
        assert cand.operands["to"] == S.HUNGRY
        assert (f"{SHORTFALL_PREDICATE}:{cand.operands['kind']}", cand.operands["amount"]) == (
            claim.predicate, claim.value)
        assert S.shortfall_question(w, S.FAR_REEVE) is None, step
        # The arm is engaged: without this the test is the control's twin (`H-160` live arm falsifier).
        body = w.persons[S.POPULACE].body if S.POPULACE in w.persons else 0
        assert body < DEFAULT_FIXTURES.get("condition_scale"), step


def test_in22_live_arm_control_the_zero_arm_is_the_unarmed_season_and_the_arm_alone_moves_bodies():
    """THE CONTROL: `body_step` swept to its control 0 writes no body (no `body.changed`, no death, the
    cohort at full), and each live arm moves the hash off it -- the arm is read, not merely present.
    The arm's only effect on the shortfall chain is the bodies, so the claims the reeve holds are
    identical at every arm.

    v10 REM-52: THE SHIPPED DEFAULT IS THE LIVE ARM, so the old first equality (`_armed(0)` against
    the UNSWEPT `_one_season()`: "the zero arm reproduces the shipped season") would now compare the
    control with a hungry season and red; it proxied for two properties, each asserted directly
    below -- the control arm writes no body (as before), and the unswept shipped season IS the
    `SHIPPED_ARM` season (same content hash), so the default is the live arm and not another value."""
    assert CONTROL_ARM == 0, "the sweep's first point is no longer the control; `H-125` disagrees"
    zero = _armed(CONTROL_ARM)
    control = zero
    assert not [e for e in zero.log if e.kind in ("body.changed", "person.died")]
    assert zero.persons[S.POPULACE].body == DEFAULT_FIXTURES.get("condition_scale")
    armed = {a: _armed(a) for a in LIVE_ARMS}
    assert LIVE_ARMS and all([e for e in w.log if e.kind == "body.changed"] for w in armed.values())
    held = {a: _held(w, S.REEVE) for a, w in armed.items()}
    assert all(h == _held(control, S.REEVE) != {} for h in held.values()), held
    assert all(w.content_hash() != control.content_hash() for w in armed.values())
    shipped = _one_season()
    assert SHIPPED_ARM in armed and shipped.content_hash() == armed[SHIPPED_ARM].content_hash(), (
        "the unswept shipped season is not the season of the shipped arm")
    assert shipped.content_hash() != zero.content_hash(), "the shipped season is the control's: hunger is off"


def _budget_of(w, pid) -> int:
    """What `decision.budget` gives `pid` right now: the READ side of `Person.body` (`test_governance_build.py`'s
    `decision_budget`, on the same arguments)."""
    return budget(w.persons[pid], View(pid, [], w.fixtures.get("view_k")), w.fixtures.get("scene_budget"),
                  w.fixtures)


def test_rem52_the_shipped_arm_narrows_the_short_cohorts_budget_by_the_bands_its_body_crossed():
    """v10 REM-52 (B10-05), THE SHIPPED ARM ON `scarce.governed`, UNSWEPT. The hungry town's cohort is short
    by its whole recorded shortfall at the first draw, so its body falls by `SHIPPED_ARM` times those units
    (the write), the body stands below at least one `band_floors["body"]` floor (a count made here, off the
    floors, not off `body_band_penalty`), and `decision.budget` reads it: the cohort's budget is the
    control arm's budget less exactly the bands crossed (`budget.py`'s `condition_penalty`, the READ side
    of the write -- the asymmetry `CLAUDE.md` §0.1 pt 1 names; a write on a copy leaves both at the
    control's). CONTROL: the same world swept to `H-125`'s control arm loses no band and no budget.
    READ at REM-52: shortfall 23 units (15 grain, 8 salt) x 10 = 230, body 1000 -> 770, one floor (800)
    crossed, budget 5 -> 4 (the units, the body, the floors crossed and the budget are read from the
    world here, not typed). MUTATION, run at REM-52 on a scratch copy: `loop/matter.py`'s body write
    landing on a COPY of the person leaves the body at 1000 and this test reds."""
    zero = _armed(CONTROL_ARM)
    shipped = _one_season()
    scale = DEFAULT_FIXTURES.get("condition_scale")
    recorded = _recorded(shipped)
    assert recorded and recorded == _recorded(zero), "MATTER recorded no shortfall, or the arms differ in it"
    assert SHIPPED_ARM in LIVE_ARMS and shipped.fixtures.get("body_step") == SHIPPED_ARM
    body = shipped.persons[S.POPULACE].body
    assert body == scale - SHIPPED_ARM * sum(recorded.values()) and body > 0, (body, recorded)
    floors = list(shipped.fixtures.get("band_floors")["body"].values())
    crossed = sum(1 for f in floors if body < f)
    assert crossed >= 1, f"the cohort's body {body} crossed no band; the budget cannot narrow ({floors})"
    assert zero.persons[S.POPULACE].body == scale
    assert sum(1 for f in floors if zero.persons[S.POPULACE].body < f) == 0
    assert _budget_of(zero, S.POPULACE) > crossed, "the budget floor of 1 would hide the narrowing"
    assert _budget_of(shipped, S.POPULACE) == _budget_of(zero, S.POPULACE) - crossed, (
        f"budget {_budget_of(zero, S.POPULACE)} -> {_budget_of(shipped, S.POPULACE)} at body {body}; "
        f"the bands crossed are {crossed}")


def _town_fate(walk=None):
    """One season on `scarce.governed`: the march's treasury, the hungry cohort's body (`None` once it is gone) and what was recorded short. `walk` None is the fixtures as shipped."""
    w = S.governed(fixtures=DEFAULT_FIXTURES if walk is None else DEFAULT_FIXTURES.sweep("larder_walk", walk), steward_holds=False)
    _season(w)
    populace = w.persons.get(S.POPULACE)
    return w.rungs[S.MARCH].stores.get("grain", 0), populace.body if populace else None, _recorded(w)


def test_governed_at_the_shipped_fixtures_reads_the_shipped_larder_walk():
    """S-R04.c6.03: `governed` takes the fixtures it is handed, so the hungry town's fate at the shipped fixtures is its fate at the walk they name. The walk is a
    reach: `first` stops at the nearest rung holding any (the treasury stays, the cohort is left short), `through` goes on up the ladder (the treasury is drawn). The
    control is that the two arms differ here; a pinned `first` would read the shipped town as `first`'s whatever ships. Re-read when the shipped walk moves (S-R04.c6.05)."""
    arms = {walk: _town_fate(walk) for walk in ("first", "through", "home_seat")}
    assert arms["first"] != arms["through"], "the control: the walk moves this town"
    assert arms["first"][0] > arms["through"][0], "`first` leaves the march's treasury in place, `through` draws it"
    shipped = DEFAULT_FIXTURES.get("larder_walk")
    assert shipped in arms, f"the shipped walk {shipped!r} has no arm here: add it"
    assert _town_fate() == arms[shipped]


# ======================================================================================
# S-R04.c6.05 -- the `home_seat` walk (ED-SE-0066, J1 option B): the ladder stops at the nearest seated rung above the home
# ======================================================================================


def _drawn_parts(walk, seated=True):
    """`scarce.governed` with the march's treasury emptied and 50 grain laid on the realm above it: the hungry cohort's `parts` for grain, and the units it is short, at `walk`.
    `seated` False removes both seats, so no rung on the ladder is one."""
    w = S.governed(fixtures=DEFAULT_FIXTURES.sweep("larder_walk", walk), steward_holds=False)
    w.rungs[S.MARCH].stores = {}
    w.rungs["r_realm"].stores = {"grain": 50}
    if not seated:
        w.offices.clear()
    rows = {r.pid: r for r in world_q._entry(world_q.LARDER_DRAW)(world_q.larder_input(w)).rows}
    cell = next(c for c in rows[S.POPULACE].cells if c[0] == "grain")
    return dict(cell[4]), cell[1] - cell[2]


def test_home_seat_stops_at_the_nearest_seated_rung_above_the_home():
    """THE WALK, ONE WORLD, FOUR ARMS. The hungry town holds 5 grain, the seated march above it none, the unseated realm above that 50. `through` goes on to the realm;
    `home_seat` stops at the march, so the realm's stock is not drawn and the cohort is left short; a ladder with no seated rung is walked whole (the realm is drawn);
    `first` stops at the town's own. The control is that the arms differ at the realm and agree below it."""
    through, through_short = _drawn_parts("through")
    seat, seat_short = _drawn_parts("home_seat")
    seatless, seatless_short = _drawn_parts("home_seat", seated=False)
    first, _ = _drawn_parts("first")
    assert through.get("r_realm", 0) > 0 and through_short < seat_short, "the control: `through` reaches the realm's stock and so is less short"
    assert "r_realm" not in seat and seat_short > 0, "`home_seat` drew above the nearest seated rung"
    assert seat == {"set_hungry": through["set_hungry"]} and first == seat, "the rungs at or below the seat are drawn alike"
    assert seatless == through and seatless_short == through_short, "a seatless ladder is walked whole, as `through`"

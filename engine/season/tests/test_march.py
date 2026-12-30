"""`march` -- M4 build step 7 (`ED-IN-0279` clause (a)). The verb row, `_eff_march`, and the
full RESOLVE -> ENCOUNTER pipeline this session built to carry it. What each test proves, and
the control that stops it passing vacuously:

  1. END TO END, THROUGH THE REAL DRIVER, NOT A HAND-BUILT `Resolution`. A `march` act folds at
     RESOLVE (declares, writes nothing), then at ENCOUNTER (fights, writes on the LOSING side
     only) -- proven against `build_realm`'s own fixture, with both a cross-faction LOST
     scenario (the attacker's own army takes the casualties) and an UNOPPOSED one (nobody
     mustered to defend; no casualties on either side; since v9 IN-13 the army ARRIVES).
  2. THE WINNING SIDE IS NEVER WRITTEN, on either band -- Jordan's ruling on clause (b) is silent
     on the winner, and this is the falsifying check that it stays silent in the code too, not
     merely in the docstring.
  3. THE STANCE ROWS' SIGN AND TARGET: a grudge against the WINNING faction, a morale hit against
     the LOSER'S OWN faction, both at the fixed valence `-1.0` (`stance_from_loyalty`'s own
     shape) and the swept weight (`field_morale_weight`/`field_grudge_weight`, `H-148`).
  4. `Declared` WRITES NOTHING, and `Unopposed` WRITES NO CASUALTY OR STANCE -- `_eff_march` returns
     `NO_CHANGE` for `Declared` and for an `Unopposed` carrying no claimants, checked directly rather
     than inferred from the verb row's `writes:` cells. (Before v9 IN-13 `Unopposed` wrote nothing at
     all; it now writes the ARRIVAL, `test_declared_is_no_change_and_unopposed_changes_only_with_...`.)
  5. THE THREE `field_casualty_model` ARMS DIFFER, and `none`'s control isolates the write from
     the band exactly as `wound_harm_model`'s own `none` arm does.
  6. A CHOOSER-FORMED DECISION, NOT A HAND-BUILT `Act` -- plan position `28-ii` (M6, successor
     goldens). Every test above mints its `Act` by hand (`_march_act`);
     `test_a_real_chooser_forms_and_folds_a_march_that_reaches_a_real_field_battle` does not. It
     first confirms, off `decision.options.opening_set` directly, that a real (constructed)
     `Question` naming a settlement referent already forms a march `Candidate` under clause 3's
     pre-existing `q.referents` reading -- no arm, no widening, nothing march-specific, and no
     kind filter (clause 3 applies none; ANY Rung-kind referent would do the same, settlement is
     simply the referent this test uses) -- then builds the `Act` through the real
     `decision.choose.make_chooser`/`pack_scenes` machinery (the same functions
     `SeasonDriver.season()` calls), so `act.via` is READ OFF the chooser's own derivation rather
     than hand-set, and folds it through the same RESOLVE -> ENCOUNTER pipeline as every other
     test in this file -- proving a real settlement target reaches a real field battle end to end
     through the real chooser, not merely that a hand-authored payload can.

     ⚠ THIS TEST'S OWN CHOOSER IS RESTRICTED (`verbs=frozenset({"march"})`), SO IT DOES NOT
     RANK MARCH AGAINST ANY COMPETING CANDIDATE -- a Phase 3 terminal critique's finding,
     2026-09-30. `python -m engine.season.harness.aperture 1 0`, run against `build_realm(0)`
     through the real, UNRESTRICTED chooser (`verbs=resolvable_verbs()`, `populated.run`'s own
     call), is the STRONGER demonstration: march forms, is offered, is attempted and executes
     there too, competing against every other verb's real candidates, with zero constructed
     `Question` and zero hand-built `Act` anywhere in the run (`hole_register.yaml` H-175). Both
     stand together; this test still proves the chooser-vs-constructed-`Act` distinction
     end-to-end at the unit level, and aperture proves the same mechanism holds under the real,
     unrestricted chooser in natural play.
"""

import itertools
import importlib
import json
import pytest
import random
from dataclasses import replace
from types import SimpleNamespace

from engine.season.seam.wrappers import mass_battle as MB
from engine.season.data.matrix import Step, WriteClass
from engine.season.data.requires import Observation
from engine.season.data.rosters import faction_prop_id
from engine.season.decision.choose import make_chooser
from engine.season.decision.options import opening_set
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.loop.effects import EFFECTS
from engine.season.loop.effects_information import seats_on
from engine.season.queries.world_q import occupying_faction
from engine.season.loop.matter import _die
from engine.season.queries import person_q as PQ
from engine.season.queries import world_q
from engine.season.seam.contest import Resolution
from engine.season.state import gate as G
from engine.season.state.carriers import Act, Event, Person, Question, Rung, Sensation, Tenure, View
from engine.season.state.ids import H, draw_factory

from ._dispatch_realm import realm_seating_dispatch as build_realm   # B21.03 fixture edit, named there
from ._field_outcomes import SCALE, field_outcome
from ._march_road import comes_up
from .test_cp_t09_declare import _war
from ._before_walls import before_the_walls, give_army, give_men, rest_away  # noqa: F401  (workplan v19 TOWN WALLS; its reason is in its module)

pytestmark = pytest.mark.usefixtures("before_the_walls")


def _march_act(actor: str, target: str, via: str, act_id: str = "m1") -> Act:
    return Act(id=act_id, actor=actor, verb="march", payload={"subject": target}, via=via)


def _manned(w):
    """WAR/4: the two seats that march here (`_dispatch_realm.MARCH_SEATS`) have men with them."""
    give_men(w, "p_npc_033", "off_spymaster")
    give_men(w, "p_npc_013", "off_cardinal_prudence")
    return w


def _fold_one(w, act, contest_max_depth=2):
    """Fold ONE march act through the real driver, RESOLVE then ENCOUNTER, returning both
    steps' events. Mirrors what `SeasonDriver.season()` does between the two calls, without the
    rest of a season around it."""
    d = SeasonDriver(w)
    w.step = Step.RESOLVE
    w.frozen = False
    events = d.resolve(mint_token(w, WriteClass.ACTS), [act], contest_max_depth)
    events = events + d.encounter(mint_token(w, WriteClass.ACTS), events, contest_max_depth)
    return events + comes_up(w, d, contest_max_depth)


def _weigh(w, pids, weight):
    """B17.01: a person's weight IS his troops now (`under_arms_cap`: 1,000 a weight at ED-MB-0101, the one weight -> troops owner),
    and the shipped realm's weight-1 persons are a thousand troops each, cut into the units a side is (`massbattle._cut`). A world
    that wants a decided field says how heavy each side is."""
    for pid in pids:
        w.persons[pid].weight = weight
    return w


def _contested(w, attacker_weight=3, defender_weight=10):
    """The realm's Crown pair on `set_s_014` (two persons) marching on the Church's six at `set_s_036`, made a FIGHT the attacker
    loses: each marcher 3,000 troops against six of 10,000. (B17.16: at the shipped weights of 1 and 2 a field is a thousand or
    two thousand troops a side and is fought, not routed on contact.)"""
    _weigh(w, world_q.mustered(w, "set_s_014", "fac_valorsmark"), attacker_weight)
    return _weigh(w, world_q.mustered(w, "set_s_036", "fac_church_of_solmund"), defender_weight)


def _new_rows(w, pid, before: dict) -> set:
    """THE STANCE ROWS THE BATTLE WROTE on `pid`: his rows now, less the ones he held before it (a multiset difference).
    v11 CR-87 (`Fixtures loyalty_toward_creed`) writes the build-time loyalty row toward the CREED Proposition, which
    is the faction's own id -- the referent the morale row names too (K-49: a stance row carries no kind) -- so a
    battle's rows are told from the build's by when they appeared, never by their referent."""
    from collections import Counter
    after = Counter(tuple(r) for r in (w.persons[pid].stance or []))
    return set((after - Counter(tuple(r) for r in before[pid])).elements())


def test_a_lost_field_writes_casualties_and_stance_on_the_attacker_only(monkeypatch):
    """`p_npc_033`/`p_npc_035` (Crown, 2) march on `set_s_036` (Church of Solmund, 6 defenders)
    and lose. The attacker's own army takes the casualties; the six defenders are untouched --
    the falsifying check for claim 2 above, on a real fight rather than a hand-built degree.

    ⚠ `field_grudge_weight` AND `field_morale_weight` ARE SWEPT TO DIFFERENT VALUES HERE,
    DELIBERATELY -- both default to `1` (H-148), so an assertion using the DEFAULTS cannot tell
    which weight landed on which faction: `(fac_church_of_solmund, -1.0, 1)` and
    `(fac_valorsmark, -1.0, 1)` are both present whichever way `winner_faction`/`loser_faction` were
    assigned. This is the exact gap `/code-review` found: a first writing of `_eff_march` swapped
    the two ternaries (`winner_faction = attacker_faction if attacker_lost else ...`, backwards),
    landing the grudge on the LOSER's own faction and the morale hit on the WINNER -- and this
    test, at the shared default, could not see it. Distinct weights make the two rows
    distinguishable by VALUE, not merely by presence.

    The lost field is PLANTED (`_patch_lost`): this observes the fold of a lost field, not the draw of a 3-v-10 one."""
    _patch_lost(monkeypatch)
    w = _contested(build_realm(0))
    w.fixtures = w.fixtures.sweep("field_grudge_weight", 3)
    attackers = world_q.mustered(w, "set_s_014", "fac_valorsmark")
    defenders = world_q.mustered(w, "set_s_036", "fac_church_of_solmund")
    assert len(attackers) == 2 and len(defenders) == 6, (
        f"the fixture no longer gives a 2-v-6 mismatch here ({attackers}, {defenders}); "
        "pick an origin/target pair that still does")
    before_a = {pid: w.persons[pid].body for pid in attackers}
    before_d = {pid: w.persons[pid].body for pid in defenders}
    before_s = {pid: list(w.persons[pid].stance or []) for pid in attackers + defenders}

    act = _march_act("p_npc_033", "set_s_036", "off_spymaster")
    events = _fold_one(w, act, contest_max_depth=2)
    kinds = [(e.kind, e.degree) for e in events]
    assert ("march.declared", "Declared") in kinds
    assert ("field.lost", "Lost") in kinds

    for pid in attackers:
        assert w.persons[pid].body < before_a[pid], f"{pid} (the losing side) took no casualties"
    for pid in defenders:
        # CR-24 (`field_winner_casualties`, shipped `engine`): the winners take their own engine casualties on `body`
        # ONLY (never raised); the stance rows asserted absent below are still the loser's alone
        assert w.persons[pid].body <= before_d[pid], f"{pid} (the WINNING side) was raised"

    grudge_w = w.fixtures.get("field_grudge_weight")
    morale_w = w.fixtures.get("field_morale_weight")
    assert grudge_w != morale_w, "the two weights collided; this test can no longer discriminate"
    for pid in attackers:
        rows = _new_rows(w, pid, before_s)
        assert ("fac_church_of_solmund", -1.0, grudge_w) in rows, (
            "no grudge row, AT THE GRUDGE WEIGHT, against the winning faction")
        assert ("fac_valorsmark", -1.0, morale_w) in rows, (
            "no morale-hit row, AT THE MORALE WEIGHT, against the loser's own faction")
        assert ("fac_church_of_solmund", -1.0, morale_w) not in rows, (
            "the winning faction took the MORALE weight instead of the grudge weight -- "
            "winner_faction/loser_faction are swapped")
        assert ("fac_valorsmark", -1.0, grudge_w) not in rows, (
            "the loser's own faction took the GRUDGE weight instead of the morale weight -- "
            "winner_faction/loser_faction are swapped")
    for pid in defenders:
        assert not any(ref in ("fac_valorsmark", "fac_church_of_solmund")
                       for ref, _v, _w in _new_rows(w, pid, before_s)), (
            "the winning side gained a stance row from a battle it won")


def test_an_unopposed_march_arrives_and_writes_no_casualty_or_stance():
    """`set_s_003` (Crown-held, per `holder_faction_of`) musters nobody at all -- the same
    fixture fact `test_a_real_faction_that_musters_nobody_at_the_rung_is_unopposed` (the mass-
    battle provider tests) verifies independently. Unopposed takes no casualty and writes no stance.

    v9 IN-13 EXIT (i), the `Unopposed` arm: THE ARMY ARRIVES. Before the arrival this test asserted
    that nothing at all was written, and it would have kept passing while observing nothing about
    presence (§14.8); it now asserts the presence moved -- `mustered(w, set_s_003, fac_valorsmark)` equals
    the claimants after the fold, and the origin is emptied -- beside the unchanged no-casualty half."""
    w = _manned(build_realm(0))
    assert world_q.holder_faction_of(w, "set_s_003") == "fac_valorsmark"
    assert world_q.mustered(w, "set_s_003", "fac_valorsmark") == []
    attackers = world_q.mustered(w, "set_s_014", "fac_valorsmark")
    assert attackers, "fixture: nobody to march"
    before_a = {pid: w.persons[pid].body for pid in attackers}
    # `build_realm` seeds each person's loyalty as a pre-existing stance row (`data/cast.py`'s
    # `stance_from_loyalty`), so "no new row" is what this checks, not "an empty list".
    before_stance = {pid: list(w.persons[pid].stance or []) for pid in attackers}

    act = _march_act("p_npc_033", "set_s_003", "off_spymaster")
    events = _fold_one(w, act, contest_max_depth=2)
    kinds = [(e.kind, e.degree) for e in events]
    assert ("march.declared", "Declared") in kinds
    assert ("field.unopposed", "Unopposed") in kinds
    assert ("army.arrived", "Unopposed") in kinds

    assert world_q.mustered(w, "set_s_003", "fac_valorsmark") == attackers, "the army did not arrive"
    assert world_q.mustered(w, "set_s_014", "fac_valorsmark") == [], "the army is still at its origin"
    for pid in attackers:
        assert w.persons[pid].body == before_a[pid], f"{pid} took casualties in an unopposed march"
        assert list(w.persons[pid].stance or []) == before_stance[pid], (
            f"{pid} gained a stance row from an unopposed march")
    # ONE LEG PER MOVER: the leg id keys on the mover (`_relocate`), so two claimants moved by one act
    # get two distinct edges, not one id minted twice.
    legs = [t.id for t in w.tenures
            if t.kind == "contain" and t.object == "set_s_003" and t.live and t.subject in attackers]
    assert len(attackers) >= 2 and len(legs) == len(attackers) == len(set(legs)), legs


def test_a_march_on_a_non_settlement_rung_refuses_h149_is_enforced():
    """FALSIFIER for the second gap `valoria-critic` found: `H-149` (`march_target_kinds`) closes
    the roster at `[settlement]`, and `verb_table.yaml`'s own `requires_typed_note` claimed
    `_eff_march` enforces it -- it did not; nothing read `MARCH_TARGET_KINDS` at all. A march on a
    hearth (a real, existing Rung -- `requires_typed`'s `kind: Rung` check passes) now refuses at
    the fight rather than running a battle scoped to one building."""
    w = build_realm(0)
    hearth = next(rid for rid, r in w.rungs.items() if r.kind == "hearth")
    act = _march_act("p_npc_033", hearth, "off_spymaster")
    events = _fold_one(w, act, contest_max_depth=2)
    kinds = [(e.kind, e.degree) for e in events]
    assert ("march.declared", "Declared") in kinds
    assert ("march.refused", None) in kinds, (
        f"expected a graceful refusal for a non-settlement target, got {kinds}")


def test_a_march_act_reaches_self_resolved_exactly_once_across_both_folds():
    """FALSIFIER for a real double-count `/code-review` found: RESOLVE's Declared fold and
    ENCOUNTER's real fold both call `_fold` for the SAME `Act` object, and `_fold`'s own
    `self.resolved.append(a)` had no guard against that -- unlike `w.acts.append`, which is
    DELIBERATELY idempotent on a repeated id for exactly this reason (two entry points, one act).
    `self.resolved` is what `harness/populated.py`'s `out["acts"]` counts (`len(d.resolved)`), so
    every march inflated that report by one. `_fold` now dedupes by id, matching `w.acts`'s own
    precedent."""
    w = _manned(build_realm(0))
    act = _march_act("p_npc_033", "set_s_036", "off_spymaster")
    d = SeasonDriver(w)
    w.step = Step.RESOLVE
    w.frozen = False
    events = d.resolve(mint_token(w, WriteClass.ACTS), [act], 2)
    assert [a.id for a in d.resolved] == ["m1"], (
        "the Declared fold at RESOLVE should record the act exactly once")
    d.encounter(mint_token(w, WriteClass.ACTS), events, 2)
    assert comes_up(w, d), "no army came up: ENCOUNTER's fold is not observed"
    assert [a.id for a in d.resolved] == ["m1"], (
        f"the act was recorded {len([a for a in d.resolved if a.id == 'm1'])} times after "
        "ENCOUNTER's real fold, not once")


def test_a_march_on_an_unheld_settlement_arrives_rather_than_crashing_the_season():
    """v9 IN-13 EXIT (v), RE-PINNED: `field.unopposed` + `army.arrived`. An unheld settlement has no
    opposing holder, so `sides_of` names `subject = None` and the provider answers `Unopposed`; the
    army ARRIVES at unheld land and no title is written (who holds an unheld place is unruled, H-166).
    The season still does not crash -- the original falsifier, below, kept.

    ORIGINAL (M4): FALSIFIER for the crash `valoria-critic` found in the adversarial pass on this build, not
    anticipated while writing it: `march` on a settlement Rung with no HELD ancestor sent
    `sides_of`'s `subject=None` into `mass_battle.py::resolve()`, which reports that shape as
    `status="PARTY-GAP"` -- and `seam/contest.py` raised an uncaught `Unspecified` for ANY
    non-RESOLVED status, crashing `encounter()` and the whole season. `loop/resolve.py::_contest`
    then caught `Unspecified(needs="PARTY-GAP")` around the `contest()` call and folded it as a
    graceful refusal, the same shape the empty-`_parties` check produces. ⚠ SINCE v9 IN-13 an unheld
    target no longer reaches that catch at all (`mass_battle.py` answers `subject = None`
    `Unopposed`); the catch stays for the other wrappers' missing parties.

    ⚠ `set_s_037`, NOT `r_valoria` (M4 review pass, second correctional finding). The first
    writing of this test used `r_valoria`, the campaign root -- kind `realm`, not `settlement`.
    Once `sides_of`'s target-kind check (`H-149`) landed, `r_valoria` refuses through THAT branch
    before ever reaching `holder_faction_of`, so this test stopped exercising the path it was
    written for: a settlement that IS the right kind and genuinely has no held ancestor.
    `set_s_037` is `build_realm(0)`'s one such settlement, asserted below rather than assumed."""
    w = _manned(build_realm(0))
    assert w.rungs["set_s_037"].kind == "settlement", (
        "set_s_037 is no longer a settlement; this test needs one that is")
    assert world_q.holder_faction_of(w, "set_s_037") is None, (
        "set_s_037 is held after all; pick a genuinely unheld settlement")
    attackers = world_q.mustered(w, "set_s_014", "fac_valorsmark")
    act = _march_act("p_npc_033", "set_s_037", "off_spymaster")
    events = _fold_one(w, act, contest_max_depth=2)
    kinds = [(e.kind, e.degree) for e in events]
    assert ("march.declared", "Declared") in kinds
    assert ("field.unopposed", "Unopposed") in kinds and ("army.arrived", "Unopposed") in kinds, (
        f"expected an unopposed arrival, got {kinds}")
    assert world_q.mustered(w, "set_s_037", "fac_valorsmark") == attackers
    assert world_q.holder_faction_of(w, "set_s_037") is None, "an arrival wrote a title (H-166)"


def test_declared_is_no_change_and_unopposed_changes_only_with_claimants_in_the_resolution():
    """v9 IN-13 EXIT (v), RE-WRITTEN: `Declared` returns `NO_CHANGE`; `Unopposed` returns NO_CHANGE
    only when its `Resolution` carries no claimants -- the old test passed `Resolution("Unopposed",
    {})`, which still returns NO_CHANGE after the arrival and so would keep passing while observing
    nothing (§14.8). With the claimants in the `Resolution`, `Unopposed` names each of them, whole,
    and writes no casualty; a claimant already present under the destination makes no journey."""
    eff = EFFECTS["march"]
    w = build_realm(0)
    act = _march_act("p_npc_033", "set_s_003", "off_spymaster")
    attackers = world_q.mustered(w, "set_s_014", "fac_valorsmark")
    assert eff(w, act, Resolution("Declared", {})) is G.NO_CHANGE
    assert eff(w, act, Resolution("Unopposed", {})) is G.NO_CHANGE
    with_claimants = Resolution("Unopposed", {"parties": {"claimants": attackers, "subject_members": []}, "result": None})
    change = eff(w, act, with_claimants)
    assert change is not G.NO_CHANGE
    assert [s.id for s in change.subjects] == attackers
    # CP-T02-01 / HR-1: RE-PINNED from `s.earns is None` -- a mover now NAMES the band's own kinds
    # (every kind `Unopposed` declares; no death kind is among them), so a dead loser's `person.died`
    # beside him cannot silence them.
    assert all(s.ref[3] is None and s.kinds == ("field.unopposed", "army.arrived")
               for s in change.subjects), (
        "a mover is named whole and earns every kind the band declares")
    # CONTROL, one change (the destination is where the army already stands): no journey, no change.
    home = _march_act("p_npc_033", "set_s_014", "off_spymaster")
    assert eff(w, home, with_claimants) is G.NO_CHANGE


def test_the_total_casualty_model_zeroes_the_losing_side(monkeypatch):
    """`field_casualty_model = "total"` -- the control, re-running "losing costs everything"
    deliberately (`wound_harm_model`'s own precedent).

    ⚠ `remove_person` ON `body <= 0`, `_eff_kill`'s OWN PRECEDENT, ADDED IN THE M4 REVIEW PASS
    (`/code-review` finding): the first writing of `total` left a living person recorded at body
    0, a state `_eff_kill` never produces. The person is gone from `w.persons`, not merely
    zeroed."""
    _patch_lost(monkeypatch)
    w = _contested(build_realm(0))
    w.fixtures = w.fixtures.sweep("field_casualty_model", "total")
    attackers = world_q.mustered(w, "set_s_014", "fac_valorsmark")
    act = _march_act("p_npc_033", "set_s_036", "off_spymaster")
    assert len(attackers) == 2, f"the fixture no longer musters two attackers here: {attackers}"
    events = _fold_one(w, act, contest_max_depth=2)
    kinds = [(e.kind, e.degree) for e in events]
    assert ("field.lost", "Lost") in kinds, (
        f"this fixture no longer produces a LOST field battle for the arm to grade: {kinds}")
    for pid in attackers:
        assert pid not in w.persons, f"{pid} still recorded, at body 0, instead of removed"


def test_the_none_casualty_model_writes_stance_only(monkeypatch):
    """`field_casualty_model = "none"` -- the second control, isolating the write from the band:
    the stance rows still land (the band selected a write set that includes them), the body
    does not move at all.

    ⚠ `assert w.persons[pid].stance` ALONE WOULD PASS VACUOUSLY -- `build_realm` pre-seeds every
    person's loyalty as a stance row (`data/cast.py::stance_from_loyalty`), so a truthy `stance`
    is true BEFORE the march runs and proves nothing about what `_eff_march` wrote. Checking the
    two SPECIFIC new rows against a before/after snapshot, on `wound_harm_model`'s own precedent
    for isolating "the write happened" from "the value moved", is the falsifying version
    (`/code-review` finding on the M4 diff)."""
    _patch_lost(monkeypatch)
    w = _contested(build_realm(0))
    w.fixtures = w.fixtures.sweep("field_casualty_model", "none")
    attackers = world_q.mustered(w, "set_s_014", "fac_valorsmark")
    before_body = {pid: w.persons[pid].body for pid in attackers}
    before_stance = {pid: list(w.persons[pid].stance or []) for pid in attackers}
    assert len(attackers) == 2, f"the fixture no longer musters two attackers here: {attackers}"
    act = _march_act("p_npc_033", "set_s_036", "off_spymaster")
    events = _fold_one(w, act, contest_max_depth=2)
    kinds = [(e.kind, e.degree) for e in events]
    assert ("field.lost", "Lost") in kinds, (
        f"this fixture no longer produces a LOST field battle for the arm to grade: {kinds}")
    grudge_w = w.fixtures.get("field_grudge_weight")
    morale_w = w.fixtures.get("field_morale_weight")
    for pid in attackers:
        assert w.persons[pid].body == before_body[pid]
        after_new = _new_rows(w, pid, before_stance)
        assert after_new == {
            ("fac_church_of_solmund", -1.0, grudge_w),
            ("fac_valorsmark", -1.0, morale_w),
        }, f"{pid} gained {after_new}, not exactly the grudge/morale pair, under the `none` model"


def test_a_real_chooser_forms_and_folds_a_march_that_reaches_a_real_field_battle(monkeypatch):
    """PLAN POSITION `28-ii` (M6, SUCCESSOR GOLDENS) -- THE GATE THIS SESSION WAS BUILT TO CLOSE:
    *"a battle executing from a real, chooser-formed decision"* (the retirement plan's own §6,
    `CLAUDE.md` §0.1 pt 3 row 4 -- a claim that a mechanism works must show the run, not the code
    path). Every other test in this file hand-authors its `Act`, including its `payload` and its
    `via`. This one does neither -- CORRECTED per the BATCH-CLOSE Phase-1 antagonist: the first
    writing of this test built `payload` off a real `Candidate` but then hand-set
    `Act(..., via="off_spymaster")`, which is exactly the hand-built-`Act` shape the retirement
    plan's gate sought to rule OUT, not demonstrate. `via` is now read off the real chooser's own
    derivation and asserted as a computed fact.

    `p_npc_033` (Crown, `off_spymaster`, `remit:dispatch`) is asked a real `Question` whose referent
    is `set_s_036` (Church of Solmund) -- the SAME cross-faction pair `test_a_lost_field_...`
    above hand-builds, chosen here so the falsifier is comparable rather than novel. Clause 3's
    PRE-EXISTING `q.referents` reading -- no march-specific arm, nothing added -- is what carries
    that referent into a real `Candidate`; nothing here supplies `subject` by hand.
    ⚠ v10 REM-27 (B10-06): `march` now declares `referent_class: Rung`, so it forms ONLY on an id the
    question carries as `Rung` (`Question.classes`, the partition `questions_for` stamps from
    `places_named` / `larders_in_purview`), never on a plain referent. The constructed Question
    therefore carries the settlement as a `Rung` pair, `test_migrate_capacity.py`'s shape; the stamp
    itself is `test_referent_class_stamps.py::test_rem27_*`'s.

    The field the act reaches is PLANTED lost (`_patch_lost`): the claim is that a chooser-formed act reaches the seam and folds a
    field, which the planted outcome does not touch; the draw of a 3-v-10 field is not what this observes.
    """
    _patch_lost(monkeypatch)
    w = _contested(build_realm(0))
    w.fixtures = w.fixtures.sweep("cohort_moves_on", False)       # B38.88: a cohort forms only the heavy moves (A-56) and `march` is none; this arm reads a chooser unrestricted
    p = w.persons["p_npc_033"]
    q = Question("q:28ii_chooser_march", "need", ("set_s_036",), classes=(("set_s_036", "Field"),))
    v = View(p.id, [], w.fixtures.get("view_k"), q)

    cands = opening_set(p, v, q, w.fixtures)
    march_cands = {c.subject: c for c in cands if c.verb == "march"}
    # FALSIFIER: the referent-named settlement forms a march Candidate under clause 3's own
    # `q.referents` reading, unaided -- clause 3 applies no kind filter, so any Rung-kind referent
    # would do the same. What this assertion rules OUT is a missing `operands_for` arm for march,
    # which this Question (constructed, not corpus-drawn) was never short of.
    # ⚠ CORRECTED, Phase 3 terminal critique, 2026-09-30: this comment used to say WHY the
    # natural corpus's `questions_for` sources never hand a person a workable referent was
    # UNMEASURED, full stop -- measured FALSE for `build_realm(0)`/`populated.run`:
    # `python -m engine.season.harness.aperture 1 0` shows march naturally forming, being
    # offered, being attempted and executing there, unaided, via the real unrestricted chooser
    # (see the module docstring's new note above and `hole_register.yaml` H-175). What remains
    # unmeasured is narrower and different: WHY `corpus_run`'s separate 143-case NPC/ARC corpus
    # specifically never supplies march a workable referent, confirmed still absent there by a
    # fresh `corpus_run` run this same session.
    assert "set_s_036" in march_cands, (
        f"the referent-named settlement never became a march Candidate subject; got "
        f"{sorted(march_cands)}")
    postures = {c.operands["posture"] for c in cands if c.verb == "march"}
    assert postures == {"storm", "besiege"}, postures
    c = march_cands["set_s_036"]
    assert {k: v for k, v in c.operands.items() if k != "posture"} == {"subject": "set_s_036", "to": "set_s_036"}, c.operands

    # THE REAL CHOOSER, THROUGH `make_chooser`/`pack_scenes` -- NOT A HAND-BUILT `Act`. Restricting
    # the chooser's own `verbs=` to `{"march"}` leaves the two postures of this Question's one referent,
    # which the seeded draw chooses between: the first seed that draws a storm is taken, since a siege fights no field.
    mint = lambda pid, verb, subj: H(w.world_seed, w.tick, pid, f"act:{verb}:{subj}")
    for seed in range(20):
        chooser = make_chooser(w.fixtures, mint, verbs=frozenset({"march"}),
                               draw=draw_factory(seed, lambda: w.tick))
        scenes = chooser(p, v, Sensation(), lambda: 1)
        if scenes[0].acts[0].payload["posture"] == "storm":
            break
    assert len(scenes) == 1 and len(scenes[0].acts) == 1, (
        f"expected exactly one scene holding exactly one march act, got {scenes}")
    act = scenes[0].acts[0]
    assert act.verb == "march" and act.payload == {"subject": "set_s_036", "to": "set_s_036", "posture": "storm"}, (
        act.verb, act.payload)
    # `via` IS READ OFF THE CHOOSER'S OWN DERIVATION, NOT HAND-SET (the antagonist's finding).
    # `pack_scenes` names it through `exercised_seat`, the SAME walk `person_side_eligible`
    # admitted march through -- the first live `hold` Tenure of `p_npc_033`'s that grants
    # `dispatch` (march's own `remit:dispatch` eligibility cell, `verb_table.yaml`), which this
    # fixture seats at `off_spymaster`.
    assert act.via == "off_spymaster", (
        f"expected march to exercise the dispatch-granting seat, got {act.via!r}")

    # `/simplify`, BATCH-CLOSE Phase 2: NO before/after casualty loop here (dropped). This
    # chooser-formed act is NOT byte-identical to what `_march_act("p_npc_033", "set_s_036",
    # "off_spymaster")` would build -- the payload carries an extra `to` key (`{"subject", "to"}`
    # vs. `{"subject"}`) and the id is chooser-minted, not the literal `"m1"` -- but it reaches
    # the SAME two-settlement (`set_s_014`/`set_s_036`) mismatch and the same `field.lost`
    # outcome kind that `test_a_lost_field_writes_casualties_and_stance_on_the_attacker_only`
    # (above) exercises on its own, differently-swept fixture (that test sets
    # `field_grudge_weight` to `3`; this one uses the default), so re-deriving the full body-drop
    # assertions here would repeat, not add, falsifying power. The one thing THIS test proves that
    # the sibling test cannot is that a chooser-formed act reaches a real fight at all.
    attackers = world_q.mustered(w, "set_s_014", "fac_valorsmark")
    defenders = world_q.mustered(w, "set_s_036", "fac_church_of_solmund")
    assert len(attackers) == 2 and len(defenders) == 6, (
        f"the fixture no longer gives a 2-v-6 mismatch here ({attackers}, {defenders}); "
        "pick an origin/target pair that still does")

    events = _fold_one(w, act, contest_max_depth=2)
    kinds = [(e.kind, e.degree) for e in events]
    assert ("march.declared", "Declared") in kinds
    # THE FALSIFIER: a REAL field battle, not merely a formed-and-declared attempt. `Lost` is the
    # ATTACKER's own outcome (`seam/ladder.py::field_degree`) at this fixture's 2-v-6 mismatch.
    assert ("field.lost", "Lost") in kinds, (
        f"expected a real field battle (`field.lost`), got {kinds} -- the chooser-formed act "
        "never reached a fight")


def test_a_real_fold_reads_the_targets_fortification_on_the_battle_path(monkeypatch):
    """PLAN POSITION `20-iv` -- `H-150` closes only if `fortification_of` is READ ON THE BATTLE
    PATH, so this asserts the call, at runtime, through the real driver's RESOLVE -> ENCOUNTER
    fold rather than by grepping a declaration (CLAUDE.md §0.1 pt 3 row 2). The count wraps the
    real function, so the fight itself is unchanged; it is called with the march's own target, and
    the field is fought (`field.lost`), not short-circuited. Before `20-iv` the count was 0."""
    calls = []
    real = world_q.fortification_of

    def counting(w_, rung_id):
        calls.append(rung_id)
        return real(w_, rung_id)

    monkeypatch.setattr(world_q, "fortification_of", counting)
    _patch_lost(monkeypatch)
    w = _contested(build_realm(0))
    events = _fold_one(w, _march_act("p_npc_033", "set_s_036", "off_spymaster"), contest_max_depth=2)
    assert ("field.lost", "Lost") in [(e.kind, e.degree) for e in events], "no field was fought"
    assert calls == ["set_s_036"], f"fortification_of was called {calls!r} on the battle path"


# =====================================================================================================
# v9 IN-13 (#453 §10.4 step 8) -- THE ARRIVAL: `march` RESOLVES PRESENCE. Exits (i)-(vii), the gate's
# `muster` basis, and the re-homed regard falsifier (#457 CARRY-INTERIOR / #445 P-1, via IN-18 G1).
# Every world is `build_realm(0)` driven through the real fold; `Won` is unreachable at fixture scale
# (`test_a_won_field_...` above), so a `Won` is either a constructed `Resolution` written THROUGH THE
# GATE (exit (i)) or the real fold over a module entry patched to report the attacker winning (exit
# (vii), the regard falsifier's `field.won` arm) -- the seam, the ladder, the effect and the gate real.
# MUTATIONS, run at the build 2026-10-16 (each RED, then restored GREEN): recorded in the commit.
# =====================================================================================================

CROWN, CHURCH = "fac_valorsmark", "fac_church_of_solmund"


def _patch_won(monkeypatch, defender_pct=0.5):
    """The mass-battle module entry, patched to report the ATTACKER winning: an opposed field whose
    survivors the engine reports, so `field_degree` grades `Won` and `_eff_march` reads a real band."""
    from engine.season.seam.wrappers import mass_battle as MB
    # `**_`: since v9 IN-52 the adapter also hands the entry each side's fielded troops
    # (`troops_a`/`troops_b`, the levy-to-field feed); this patched field does not read them.
    entry = SimpleNamespace(fn=lambda inp, rng, **_: field_outcome(1.0, defender_pct, defender_out=True))
    monkeypatch.setattr(MB, "entry_for", lambda prize, module: (entry, None))
    monkeypatch.setattr(MB, "squad_field", lambda w, inp: False)      # B30.05: a person-vs-person field routes to the squad entry, which these patches do not stand in for


def _patch_lost(monkeypatch, attacker_pct=0.4):
    """`_patch_won`'s twin: the mass-battle module entry patched to report the ATTACKER routed with `attacker_pct` of its men left and the
    defender whole, so `field_degree` grades `Lost` and `_eff_march` reads a real band. A test that asks for a LOST field to fold observes
    the fold of one, not the draw: at the shipped fixtures a 3-v-10 weight field is provisioned and fought (troops 6 v 8, nearly even),
    and the stream decides between Drawn, Lost and a zero-casualty rout."""
    from engine.season.seam.wrappers import mass_battle as MB
    entry = SimpleNamespace(fn=lambda inp, rng, **_: field_outcome(attacker_pct, 1.0, attacker_out=True))
    monkeypatch.setattr(MB, "entry_for", lambda prize, module: (entry, None))
    monkeypatch.setattr(MB, "squad_field", lambda w, inp: False)      # B30.05: a person-vs-person field routes to the squad entry, which these patches do not stand in for


def _resolve_one(w, act):
    """Fold ONE act (here, `seize`) through the real driver's fold, into `w.log`. B26.11: `seize` is drawn (`contests: "a task"`), and its Rung half
    (`_seize_rung`, the tail `seize_place` (B23.04) also folds through) is drawn with it, so the act is folded at `Success` -- these tests pin the occupation licence, not the draw."""
    d = SeasonDriver(w)
    w.step = Step.RESOLVE
    w.frozen = False
    w.acts.append(act)
    out = d._fold(w, mint_token(w, WriteClass.ACTS), act, Resolution("Success", {}))
    w.log.extend(out)
    return out


def _seize_act(target, actor="p_npc_020", via="off_king", act_id="z1"):
    return Act(id=act_id, actor=actor, verb="seize", payload={"subject": target}, via=via)


def _seize_kinds(w, target, **kw):
    """The kinds one `seize` on `target` folds to (`_seize_act`'s keywords pass through)."""
    return [e.kind for e in _resolve_one(w, _seize_act(target, **kw))]


def _occupy(w, town, actor, via, **kw):
    """March `actor`'s army (exercising `via`) onto `town` through the real fold, and assert it ARRIVED."""
    give_men(w, actor, via)                  # WAR/4: a march sets out only with men
    act = _march_act(actor, town, via, **kw)
    events = _fold_one(w, act)
    arrival = next((e for e in events if e.kind == "army.arrived"), None)
    assert arrival is not None, [e.kind for e in events]
    # decision A1: who marched in is read off the log. FIXTURE EDIT, NAMED: the arrival alone is logged, not the fold, so neither the entry draw's reading nor the march cap
    # (the subjects of other tests) enters the setup.
    if act.id not in w.acts.ids():
        w.acts.append(act)
    w.log.append(Event(f"ev_in_{act.id}", "army.arrived", [], [act.id], w.tick, observed=arrival.observed))
    _thin_townsfolk(w, town)                 # FIXTURE EDIT, NAMED: the town's own people are too few to stand against the army, which is not what these tests observe


def _lap_end(w, events):
    """What the driver does at a lap's END (`loop/driver.py`): the lap's Events join `w.log`. `_fold_one` stops short of it, so a test whose
    seizure must read a WON FIELD of an earlier lap (B21b.04: a won field keeps the licence as it was, `occupying_faction`) logs the fold itself."""
    w.log.extend(events)


def _no_resident_crown(w):
    """FIXTURE EDIT, NAMED: `build_realm(0)` houses ONE Crown member, `p_npc_037`, in the Church's
    cathedral at `set_s_036`, so the Crown is ALREADY `mustered` there before any march -- and by the
    occupation Query (#453: a faction other than the holder's mustered at a settlement it does not
    hold) the Church's seat WAS seizable by a Crown seat at seed 0, with no field fought (before B21b.04's plurality, which now refuses the lone
    resident). Measured at IN-13's build. The exits that need the
    Crown's presence at `set_s_036` to be the ARRIVAL's doing re-house him at `set_s_002` (Crown) first,
    outside any write, so the cause is controlled."""
    assert world_q.mustered(w, "set_s_036", CROWN) == ["p_npc_037"], "fixture moved: re-read it"
    _station(w, ["p_npc_037"], "b_s_002_cottage", "t_in13_037_moved")
    assert world_q.mustered(w, "set_s_036", CROWN) == []
    return w


# ---- EXIT (i) -----------------------------------------------------------------------------------------

def test_in13_exit_i_won_through_the_gate_leaves_the_claimants_mustered_at_the_target():
    """EXIT (i), the `Won` arm: a CONSTRUCTED `Resolution` (Won is unreachable at fixture scale), its
    `Change` written through the real gate at ENCOUNTER -- so the `muster` basis, not a bare `apply()`,
    admits the claimants' legs. `mustered(w, set_s_036, fac_valorsmark)` equals the claimants after it.
    (The `Unopposed` arm at `set_s_003` is `test_an_unopposed_march_arrives_...`, above.)"""
    w = _no_resident_crown(build_realm(0))
    attackers = world_q.mustered(w, "set_s_014", CROWN)
    defenders = world_q.mustered(w, "set_s_036", CHURCH)
    assert world_q.mustered(w, "set_s_036", CROWN) == [], "fixture: the Crown already stands there"
    _weigh(w, defenders, 2)                  # WOUNDS: a crowd beaten here stays; a person of name may be taken (`test_wounds.py`)
    act = _march_act("p_npc_033", "set_s_036", "off_spymaster")
    res = Resolution("Won", {"parties": {"claimants": attackers, "subject_members": defenders},
                             "result": field_outcome(1.0, 0.5, defender_out=True)})
    w.step = Step.ENCOUNTER
    w.frozen = False
    got = w.write("body", mint_token(w, WriteClass.ACTS), None, record_kind="Person", fieldname="body",
                  driver="Act", actor=act.actor, via=act.via, change=EFFECTS["march"](w, act, res))
    assert got, "the gate minted no receipt"
    assert world_q.mustered(w, "set_s_036", CROWN) == attackers
    assert world_q.mustered(w, "set_s_014", CROWN) == []
    assert world_q.mustered(w, "set_s_036", CHURCH) == defenders, (
        "`scaled_by_degree` floors at 1: a won field removes no defender")


def test_in13_exit_i_a_won_whose_army_already_stands_there_fells_without_an_arrival():
    """EXIT (i), the `Won` arm with NOBODY TO MOVE: the claimants already stand under the target
    (`p_npc_037`, the Crown member housed in the cathedral at `set_s_036`), so the band moves no one and
    the losers (the defenders) are touched -- `field.won` is published and `army.arrived` is NOT (a band
    that moved nobody earns its own kind alone, `_eff_march`'s `loser_earns`). A CONSTRUCTED `Resolution`
    through the real fold (`Won` is unreachable at fixture scale), the gate real."""
    w = build_realm(0)
    claimants = ["p_npc_037"]
    assert world_q.mustered(w, "set_s_036", CROWN) == claimants, "fixture moved: re-read it"
    defenders = world_q.mustered(w, "set_s_036", CHURCH)
    before = {pid: w.persons[pid].body for pid in defenders}
    res = Resolution("Won", {"parties": {"claimants": claimants, "subject_members": defenders},
                             "result": field_outcome(1.0, 0.5, defender_out=True)})
    d = SeasonDriver(w)
    w.step = Step.ENCOUNTER
    w.frozen = False
    kinds = [(e.kind, e.degree) for e in d._fold(w, mint_token(w, WriteClass.ACTS),
                                                 _march_act("p_npc_033", "set_s_036", "off_spymaster"), res)]
    assert ("field.won", "Won") in kinds, kinds
    assert not any(k == "army.arrived" for k, _ in kinds), kinds
    assert any(w.persons[pid].body < before[pid] for pid in defenders), "no defender was touched"
    assert world_q.mustered(w, "set_s_036", CROWN) == claimants


def _won_fold(w, claimants):
    """A CONSTRUCTED `Won` over `claimants` folded through the real driver at ENCOUNTER -- the
    effect, the fold and the gate real (`Won` is unreachable at fixture scale)."""
    defenders = world_q.mustered(w, "set_s_036", CHURCH)
    res = Resolution("Won", {"parties": {"claimants": claimants, "subject_members": defenders},
                             "result": field_outcome(1.0, 0.5, defender_out=True)})
    d = SeasonDriver(w)
    w.step = Step.ENCOUNTER
    w.frozen = False
    return [(e.kind, e.degree) for e in d._fold(w, mint_token(w, WriteClass.ACTS),
                                                _march_act("p_npc_033", "set_s_036", "off_spymaster"), res)]


def test_in13_exit_i_a_won_never_moves_a_claimant_the_muster_basis_would_refuse():
    """EXIT (i), the gate's own question asked INSIDE the effect (`_eff_seize`'s precedent: an act the
    precondition admitted is never killed at the gate). Two arms, each through the real fold, each a
    `NotYours` that escaped `_fold` and ended the season before `_eff_march` asked `may_muster`:
      * a claimant the seat may NOT muster (committed to another faction): he stays where he is and
        the rest of the army arrives. (A closed marcher `hold` is NOT this arm: `_admits` refuses the
        ineligible marcher before the effect runs, `march.refused`, so no `NotYours` is reachable
        there.)
      * a claimant with NO HOME (no live `contain`): the gate admits only a re-home, a closure AND an
        opening, so he has nothing to close and stays where he is.
    CONTROL (no mutation of the world): the same two claimants, both housed and the hold live, BOTH
    arrive (exit (i) above)."""
    # a claimant the seat may not muster (someone uncommitted to the Crown, in its army)
    w = _no_resident_crown(build_realm(0))
    attackers = world_q.mustered(w, "set_s_014", CROWN)
    assert attackers == ["p_npc_033", "p_npc_035"], "fixture moved: re-read it"
    outsider = "p_npc_001"      # housed elsewhere (a claimant already under the target is no mover)
    assert not G.may_muster(w, "p_npc_033", "off_spymaster", outsider)
    assert "set_s_036" not in world_q.ancestry(w, world_q.home_of(w)[outsider]), "fixture moved"
    kinds = _won_fold(w, attackers + [outsider])
    assert ("field.won", "Won") in kinds and ("army.arrived", "Won") in kinds, kinds
    assert world_q.mustered(w, "set_s_036", CROWN) == attackers
    assert "set_s_036" not in world_q.ancestry(w, world_q.home_of(w)[outsider]), "he was moved"
    # a claimant with no home
    w = _no_resident_crown(build_realm(0))
    for t in w.persons["p_npc_035"].tenures:
        if t.kind == "contain" and t.live:
            t.until = w.tick
    assert world_q.mustered(w, "set_s_014", CROWN) == ["p_npc_033"]
    kinds = _won_fold(w, attackers)
    assert ("field.won", "Won") in kinds and ("army.arrived", "Won") in kinds, kinds
    assert world_q.mustered(w, "set_s_036", CROWN) == ["p_npc_033"]
    assert "set_s_036" not in world_q.ancestry(w, world_q.home_of(w).get("p_npc_035")), "he arrived"
    # CONTROL: nothing planted, both arrive
    w = _no_resident_crown(build_realm(0))
    _won_fold(w, attackers)
    assert world_q.mustered(w, "set_s_036", CROWN) == attackers


def test_in13_exit_i_lost_leaves_the_claimants_at_their_origin_r7(monkeypatch):
    """EXIT (i), the `Lost` arm, PINNING #453 R-7 [ASSUMPTION; medium; Jordan to correct; revert:
    Jordan states that a routed army arrives, and this arm is re-pinned]: a real `field.lost` at
    `set_s_036` leaves `mustered(w, set_s_014, fac_valorsmark)` equal to the claimants, and nobody arrives."""
    _patch_lost(monkeypatch)
    w = _no_resident_crown(_contested(build_realm(0)))
    attackers = world_q.mustered(w, "set_s_014", CROWN)
    events = _fold_one(w, _march_act("p_npc_033", "set_s_036", "off_spymaster"))
    kinds = [e.kind for e in events]
    assert "field.lost" in kinds and "army.arrived" not in kinds, kinds
    assert world_q.mustered(w, "set_s_014", CROWN) == attackers
    assert world_q.mustered(w, "set_s_036", CROWN) == []


# ---- B17.01, THE DRAWN BAND (A-67, A-68, A-70, A-80, A-81) ---------------------------------------------

def _drawn_fold(w, model=None):
    """A hand-built stalemate -- neither side routed or conceded, the shares 0.8 (the attacker) and 0.6 (the
    defender) -- folded through the real driver at ENCOUNTER, the effect, the fold and the gate real. Returns the
    sides, their bodies and stance rows and `contain` targets before, and the events."""
    attackers = world_q.mustered(w, "set_s_014", CROWN)
    defenders = world_q.mustered(w, "set_s_036", CHURCH)
    assert len(attackers) == 2 and len(defenders) == 6, f"fixture moved ({attackers}, {defenders}): re-read it"
    _weigh(w, attackers + defenders, 2)      # WOUNDS: a field cuts crowds by their share; a person of name it never does (`test_wounds.py`)
    snap = {pid: (w.persons[pid].body, list(w.persons[pid].stance or []), [t.id for t in w.tenures if t.subject == pid and t.kind == "contain"],
                  world_q.home_of(w).get(pid)) for pid in attackers + defenders}
    res = Resolution("Drawn", {"parties": {"claimants": attackers, "subject_members": defenders},
                               "result": field_outcome(0.8, 0.6)})
    d = SeasonDriver(w)
    w.step = Step.ENCOUNTER
    w.frozen = False
    events = d._fold(w, mint_token(w, WriteClass.ACTS), _march_act("p_npc_033", "set_s_036", "off_spymaster"), res)
    return attackers, defenders, snap, events


def test_a_drawn_field_writes_both_sides_losses():
    """B17.01 gate 4, the write half: a stalemate folds `field.drawn` and BOTH sides' bodies fall, each by its own
    side's share (`field_casualty_model: scaled_by_degree`, the winners' write as it is today); NO stance row is
    written on anyone (a drawn field has no loser to hold a grudge or lose morale). CONTROL, same world: the arm
    `none` writes no body, so the fall is the band's write and not an artefact of the fold."""
    w = build_realm(0)
    attackers, defenders, snap, events = _drawn_fold(w)
    kinds = [(e.kind, e.degree) for e in events]
    assert ("field.drawn", "Drawn") in kinds, kinds
    assert not any(k in ("field.won", "field.lost", "army.arrived") for k, _ in kinds), kinds
    for pid in attackers:
        assert w.persons[pid].body == max(1, snap[pid][0] * round(SCALE * 0.8) // SCALE) < snap[pid][0], f"{pid}: the attacker's share"
    for pid in defenders:
        assert w.persons[pid].body == max(1, snap[pid][0] * round(SCALE * 0.6) // SCALE) < snap[pid][0], f"{pid}: the defender's share"
    for pid in attackers + defenders:
        assert _new_rows(w, pid, {pid: snap[pid][1]}) == set(), f"{pid} gained a stance row on a drawn field"
    none = build_realm(0)
    none.fixtures = none.fixtures.sweep("field_casualty_model", "none")
    a2, d2, snap2, _ = _drawn_fold(none)
    assert all(none.persons[pid].body == snap2[pid][0] for pid in a2 + d2), "the `none` arm wrote a body"


def test_a_drawn_field_returns_each_army_to_its_station():
    """B17.01 gate 4, the station half (A-67, A-68, A-70): after a stalemate each army stands where it stood --
    the aggressor where the march began, the defender at its own base -- and nobody has made a journey: every
    person's home and `contain` edges are as they were, and no `army.arrived` is told. CONTROL, same world: a `Won`
    over the same sides DOES move the aggressor onto the target, so the equality is the band's and not a fold that
    never moves anybody."""
    w = _no_resident_crown(build_realm(0))
    attackers, defenders, snap, events = _drawn_fold(w)
    assert ("field.drawn", "Drawn") in [(e.kind, e.degree) for e in events]
    homes = world_q.home_of(w)
    for pid in attackers + defenders:
        assert homes.get(pid) == snap[pid][3], f"{pid} no longer stands where he stood"
        assert [t.id for t in w.tenures if t.subject == pid and t.kind == "contain"] == snap[pid][2], f"{pid} made a journey"
    assert world_q.mustered(w, "set_s_014", CROWN) == attackers
    assert world_q.mustered(w, "set_s_036", CHURCH) == defenders
    control = _no_resident_crown(build_realm(0))
    assert ("army.arrived", "Won") in _won_fold(control, attackers)
    assert world_q.mustered(control, "set_s_036", CROWN) == attackers


# ---- B17.03, THE TYPED OUTCOME: PER-PART SHARES, EXACT ARITHMETIC, BOTH SIDES' BREAKERS ------------------------------

def _fold_planted(w, degree, outcome, claimants, defenders, fielded=None):
    """A constructed `degree` carrying `outcome` (a planted `FieldOutcome`) folded through the real driver at ENCOUNTER, the
    effect, the fold and the gate real. `fielded` names the cohorts each side drew from, as the provider's `parties` does."""
    _weigh(w, claimants + defenders, 2)      # WOUNDS: crowds, not people of name
    parties = {"claimants": claimants, "subject_members": defenders}
    if fielded is not None:
        parties["fielded"] = fielded
    d = SeasonDriver(w)
    w.step = Step.ENCOUNTER
    w.frozen = False
    return d._fold(w, mint_token(w, WriteClass.ACTS), _march_act("p_npc_033", "set_s_036", "off_spymaster"),
                   Resolution(degree, {"parties": parties, "result": outcome}))


def test_an_untouched_side_loses_no_body_on_a_drawn_field():
    """B17.03 step 1 (B17.01's float-noise finding): a side that took no casualty reads exactly the scale, and `body x share // scale`
    is exact, so none of its bodies falls. CONTROL, same bodies: the float ratio `_person_report` used to hand on for an untouched
    unit, 0.9999999999999987, cost every one of them a body under `int(body * ratio)`, so the exactness is the share's and not a
    body too small to notice."""
    w = build_realm(0)
    attackers = world_q.mustered(w, "set_s_014", CROWN)
    defenders = world_q.mustered(w, "set_s_036", CHURCH)
    before = {pid: w.persons[pid].body for pid in attackers + defenders}
    noisy = 0.9999999999999987
    assert all(int(before[pid] * noisy) == before[pid] - 1 for pid in attackers), "vacuous: the noise costs no body here"
    events = _fold_planted(w, "Drawn", field_outcome(1.0, 0.6), attackers, defenders)
    assert ("field.drawn", "Drawn") in [(e.kind, e.degree) for e in events]
    assert all(w.persons[pid].body == before[pid] for pid in attackers), "an untouched side lost a body"
    assert all(w.persons[pid].body < before[pid] for pid in defenders), "the hurt side was not cut: the fold wrote nothing"


def test_a_drawn_field_that_hurts_nobody_writes_nothing_and_is_refused():
    """B17.01 step 8's amendment, observed: both sides at the full scale writes no body and no stance, so the gate's no-op refuses the
    march (`march.refused`, band `Drawn`); it is not `field.drawn`. CONTROL: the same fold with one side hurt (the test above) is
    `field.drawn` and cuts the hurt side."""
    w = build_realm(0)
    attackers = world_q.mustered(w, "set_s_014", CROWN)
    defenders = world_q.mustered(w, "set_s_036", CHURCH)
    before = {pid: w.persons[pid].body for pid in attackers + defenders}
    events = _fold_planted(w, "Drawn", field_outcome(1.0, 1.0), attackers, defenders)
    kinds = [(e.kind, e.degree) for e in events]
    assert kinds == [("march.refused", "Drawn")], kinds
    assert all(w.persons[pid].body == before[pid] for pid in before), "a refused field cut a body"


def test_a_fought_army_field_cuts_each_cohort_by_its_own_part_and_not_by_the_side():
    """B17.03 step 3: a person the side's `parts` name is cut by HIS part's share, anyone else by the side's. Two cohorts fed one
    army, one cut deep (400 of 1000) and one barely (900); the side's own share is 650. CONTROL, the same fold with the parts
    stripped (the side's share for everyone): both bodies read the side's, so the per-part write is what separates them."""
    def fold(parts):
        w = build_realm(0)
        attackers = world_q.mustered(w, "set_s_014", CROWN)
        defenders = world_q.mustered(w, "set_s_036", CHURCH)
        assert attackers == ["p_npc_033", "p_npc_035"], "fixture moved: re-read it"
        before = {pid: w.persons[pid].body for pid in attackers}
        out = field_outcome(0.65, 1.0, defender_out=True, attacker_parts=parts)
        events = _fold_planted(w, "Won", out, attackers, defenders, fielded=(tuple(attackers), None))
        assert ("field.won", "Won") in [(e.kind, e.degree) for e in events]
        return before, {pid: w.persons[pid].body for pid in attackers}

    before, after = fold((("p_npc_033", 0.4, False), ("p_npc_035", 0.9, False)))
    assert after["p_npc_033"] == before["p_npc_033"] * round(SCALE * 0.4) // SCALE
    assert after["p_npc_035"] == before["p_npc_035"] * round(SCALE * 0.9) // SCALE
    assert after["p_npc_033"] < after["p_npc_035"]
    before, after = fold(())
    assert after["p_npc_033"] == before["p_npc_033"] * round(SCALE * 0.65) // SCALE == after["p_npc_035"], (
        "the control (no parts) must cut both cohorts by the side's share")


def test_the_part_that_broke_first_is_observed_on_both_sides():
    """B17.03 step 3: `broke_observed` is written for BOTH sides (it was the losers' alone): on a `Won` field the winner whose part
    broke first and the loser whose part broke first each carry `(pid, "broke", True)` on the band Event, and nobody else does.
    CONTROL, no breaker named: no Observation on anyone."""
    def broke(events):
        return sorted({(o.subject, o.predicate) for e in events for o in e.observed if o.predicate == "broke"})

    w = build_realm(0)
    attackers = world_q.mustered(w, "set_s_014", CROWN)
    defenders = world_q.mustered(w, "set_s_036", CHURCH)
    named = field_outcome(0.9, 0.5, defender_out=True, attacker_parts=((attackers[0], 0.9, False), (attackers[1], 0.9, False)),
                          defender_parts=tuple((pid, 0.5, True) for pid in defenders),
                          attacker_broke=attackers[1], defender_broke=defenders[2])
    got = broke(_fold_planted(w, "Won", named, attackers, defenders))
    assert got == sorted([(attackers[1], "broke"), (defenders[2], "broke")]), got
    w = build_realm(0)
    assert broke(_fold_planted(w, "Won", field_outcome(0.9, 0.5, defender_out=True), attackers, defenders)) == []


def test_captured_men_leave_the_losers_body_and_the_count_rides_the_event():
    """B19.60 gate 5, second half, WHAT IS WIRED: the season fold of a routed, chased field cuts a loser's body by the share its part holds (its men after the
    fight and the WHOLE chase), so the men the chase took ALIVE leave the body like the men it felled: no custody is wired, they are the loser's loss and
    nobody's gain. A defender's part ended with 0.40 of its men, having lost 0.30 in the fight and 0.30 to the chase, half of the chase's men captured:
    its body is cut by 0.40, the same as a part with the same share and no captives; and the band Event carries each part's `field:rallied`,
    `field:pursuit_loss` and `field:captured` (the captured count, on the body scale) only where the value is not the default. CONTROL, the same fold
    with `captured` 0 everywhere: every body is cut by its share alone, so being taken alive does not leave the loser better off than being killed.
    Falsifier: a captive whose men were added back to the body. NOT WIRED (and not tested here): the custody write for NAMED persons (`capture` under its
    `war` context): `march`'s write row opens no `detain` edge, so no person arrives in custody. Game state: the `body` and `Event.observed` the real
    fold writes. Lane: season_loop. Runtime: seconds."""
    from dataclasses import replace

    from ..queries.inputs import PartOutcome

    def fold(captured):
        w = build_realm(0)
        attackers = world_q.mustered(w, "set_s_014", CROWN)
        defenders = world_q.mustered(w, "set_s_036", CHURCH)
        before = {pid: w.persons[pid].body for pid in defenders}
        out = field_outcome(0.9, 0.5, defender_out=True)
        parts = (PartOutcome(defenders[0], round(SCALE * 0.4), True, fight_loss=0.3, pursuit_loss=0.3, captured=captured),
                 PartOutcome(defenders[1], round(SCALE * 0.4), True, fight_loss=0.3, pursuit_loss=0.3, captured=0.0, rallied=True),
                 PartOutcome(defenders[2], round(SCALE * 0.7), True, fight_loss=0.3))
        out = replace(out, defender=replace(out.defender, parts=parts))
        events = _fold_planted(w, "Won", out, attackers, defenders, fielded=(tuple(attackers), tuple(defenders)))
        seen = {(o.subject, o.predicate): o.value for e in events for o in e.observed if o.predicate.startswith("field:")}
        return defenders, before, {pid: w.persons[pid].body for pid in defenders if pid in w.persons}, seen

    defenders, before, after, seen = fold(0.5)
    assert after[defenders[0]] == max(1, before[defenders[0]] * round(SCALE * 0.4) // SCALE), "the captured half of the chase is cut as the share says"
    assert after[defenders[1]] == max(1, before[defenders[1]] * round(SCALE * 0.4) // SCALE), "an uncaptured chase is cut as the share says"
    assert after[defenders[0]] == after[defenders[1]], "same share, same chase: being taken alive does not leave a body better off than being killed"
    assert seen == {(defenders[0], "field:pursuit_loss"): round(SCALE * 0.3), (defenders[0], "field:captured"): round(SCALE * 0.15),
                    (defenders[1], "field:pursuit_loss"): round(SCALE * 0.3), (defenders[1], "field:rallied"): True}, seen
    _d, before0, after0, seen0 = fold(0.0)
    assert after0[defenders[0]] == max(1, before0[defenders[0]] * round(SCALE * 0.4) // SCALE), "control: nobody captured, every body cut by its share"
    assert (defenders[0], "field:captured") not in seen0, "no Observation for a default value"


# ---- EXIT (ii) -- H-151's own falsifier ---------------------------------------------------------------

def test_in13_exit_ii_h151_a_march_on_ones_own_occupied_settlement_is_unopposed():
    """H-151's FALSIFIER (`hole_register.yaml`, its `cite:`), EXPECTED OUTCOME `field.unopposed`: a
    constructed `Question` naming `set_s_001`, held by the actor's OWN faction with that faction's people
    present (at least two Crown) as its only defenders; the march is formed and packed by the REAL chooser and
    folded -- and it fights nobody: `field.unopposed`, the army arrives, and the Crown already there is
    untouched. Before IN-13 it fought the faction against itself. Since v10 REM-27 the settlement rides
    as a `Rung` pair (`march`'s `referent_class`; the plain referent alone no longer forms it)."""
    w = _manned(build_realm(0))
    present = world_q.mustered(w, "set_s_001", CROWN)
    assert world_q.holder_faction_of(w, "set_s_001") == CROWN and len(present) >= 2, present
    p = w.persons["p_npc_033"]
    q = Question("q:in13_h151", "need", ("set_s_001",), classes=(("set_s_001", "Field"),))
    mint = lambda pid, verb, subj: H(w.world_seed, w.tick, pid, f"act:{verb}:{subj}")
    chooser = make_chooser(w.fixtures, mint, verbs=frozenset({"march"}),
                           draw=draw_factory(w.world_seed, lambda: w.tick))
    scenes = chooser(p, View(p.id, [], w.fixtures.get("view_k"), q), Sensation(), lambda: 1)
    (act,) = [a for s in scenes for a in s.acts]
    assert act.payload["subject"] == "set_s_001" and act.via == "off_spymaster"
    attackers = world_q.mustered(w, "set_s_014", CROWN)
    before = {pid: (w.persons[pid].body, list(w.persons[pid].stance or [])) for pid in present}
    kinds = [(e.kind, e.degree) for e in _fold_one(w, act)]
    assert ("field.unopposed", "Unopposed") in kinds, kinds
    assert not any(k in ("field.won", "field.lost") for k, _ in kinds), kinds
    assert set(attackers) <= set(world_q.mustered(w, "set_s_001", CROWN))
    for pid in present:
        assert (w.persons[pid].body, list(w.persons[pid].stance or [])) == before[pid], (
            f"{pid}, of the marcher's own faction, was written as a defender")


# ---- EXIT (iii) -- interception -------------------------------------------------------------------------

def test_in13_exit_iii_an_arrived_army_intercepts_a_later_march():
    """EXIT (iii): the Crown relocates to Crown-held `set_s_003` in one `_fold_one` (`Unopposed`,
    arrives); a Church march on it in a second meets that army -- `Won`, `Lost` or `Drawn`, not `Unopposed`.
    CONTROL, one change (no first fold): the same Church march on the empty `set_s_003` is
    `Unopposed`, so the interception is the arrival's doing."""
    church = _march_act("p_npc_013", "set_s_003", "off_cardinal_prudence", act_id="m_church")
    ctrl = _manned(build_realm(0))
    ctrl_kinds = [e.kind for e in _fold_one(ctrl, church)]
    assert "field.unopposed" in ctrl_kinds, ctrl_kinds
    w = _manned(build_realm(0))
    first = [e.kind for e in _fold_one(w, _march_act("p_npc_033", "set_s_003", "off_spymaster"))]
    assert "army.arrived" in first, first
    assert world_q.mustered(w, "set_s_003", CROWN), "nobody stands at set_s_003 after the arrival"
    second = [(e.kind, e.degree) for e in _fold_one(w, church)]
    assert any(d in ("Won", "Lost", "Drawn") for _k, d in second), second
    assert not any(d == "Unopposed" for _k, d in second), second


# ---- EXIT (iv) is `test_a_march_on_a_non_settlement_rung_refuses_h149_is_enforced`, above, unchanged ---

# ---- the gate's `muster` basis ---------------------------------------------------------------------------

def _rehome(w, actor, via, pid, dest):
    """A bare gate write that re-homes `pid` to `dest` (`_relocate`'s pair), nothing else asked."""
    from engine.season.loop.effects_migration import _relocate
    act = _march_act(actor, dest, via, act_id="g1")
    w.step = Step.ENCOUNTER
    w.frozen = False
    return w.write("under_way", mint_token(w, WriteClass.ACTS), None, record_kind="Person",
                   fieldname="under_way", driver="Act", actor=actor, via=via,
                   change=G.Change((G.Subject.entity("persons", pid),),
                                   lambda: _relocate(w, act.id, dest, pid)))


def test_in13_the_muster_basis_admits_a_member_and_refuses_everyone_else():
    """THE GATE, PLANTED AROUND THE EFFECT: a seat granted `dispatch` re-homes a member of its own
    faction (`muster`), and each one-change control is `NotYours` with the store put back -- a
    non-member, a seat with no `dispatch` grant, and no seat at all."""
    w = build_realm(0)
    assert G.may_muster(w, "p_npc_033", "off_spymaster", "p_npc_035")
    _rehome(w, "p_npc_033", "off_spymaster", "p_npc_035", "set_s_003")
    assert world_q.mustered(w, "set_s_003", CROWN) == ["p_npc_035"]
    # CONTROL for the "no `dispatch` grant" row below: `p_npc_036` is committed to the very faction
    # `off_parliamentary_clerk` belongs to, so the grant is the ONLY thing that row changes (actor, seat and subject
    # move together, and would otherwise confound it with a faction mismatch).
    assert (world_q.faction_holding(w, "p_npc_036")
            == faction_prop_id(w.offices["off_parliamentary_clerk"].faction) == CROWN)
    checked = 0
    for actor, via, pid, why in (("p_npc_033", "off_spymaster", "p_npc_013", "not a Crown member"),
                                 ("p_npc_008", "off_parliamentary_clerk", "p_npc_036", "no `dispatch` grant"),
                                 ("p_npc_033", None, "p_npc_036", "no seat exercised")):
        before = world_q.home_of(w).get(pid)
        try:
            _rehome(w, actor, via, pid, "set_s_003")
        except G.NotYours:
            checked += 1
        else:
            raise AssertionError(f"re-homed {pid} with {why}")
        assert world_q.home_of(w).get(pid) == before, f"the store was not put back ({why})"
    assert checked == 3

    # The basis admits a RE-HOME and no other shape of `contain` write by the same seat for the same
    # member (`rehomed`: at least one closure and exactly one opening). Each is the muster-licensed
    # actor, seat and subject of the admitting row above, one change: (a) a PURE CLOSURE (an eviction
    # with no destination), (b) an OPENING with no closure beside it (a presence with nothing re-homed).
    def _gate_contain(pid, perform):
        w.step = Step.ENCOUNTER
        w.frozen = False
        return w.write("under_way", mint_token(w, WriteClass.ACTS), None, record_kind="Person",
                       fieldname="under_way", driver="Act", actor="p_npc_033", via="off_spymaster",
                       change=G.Change((G.Subject.entity("persons", pid),), perform))

    def _close(pid):
        for t in w.tenures:
            if t.subject == pid and t.kind == "contain" and t.live:
                t.until = w.tick

    pid = "p_npc_035"
    assert G.may_muster(w, "p_npc_033", "off_spymaster", pid)
    before = [(t.id, t.until) for t in w.tenures if t.subject == pid and t.kind == "contain"]
    try:
        _gate_contain(pid, lambda: _close(pid))
    except G.NotYours:
        pass
    else:
        raise AssertionError("a pure closure of a member's `contain` was admitted as a muster")
    assert [(t.id, t.until) for t in w.tenures if t.subject == pid and t.kind == "contain"] == before, (
        "the refused closure was not put back")
    _close(pid)                              # outside any write: the member now has NO live presence
    live_before = [t.id for t in w.tenures if t.subject == pid and t.kind == "contain"]
    try:
        _gate_contain(pid, lambda: w.add_tenure(Tenure("t_in13_open_only", pid, "set_s_003", "contain",
                                                       w.tick)))
    except G.NotYours:
        pass
    else:
        raise AssertionError("an opening with no closure was admitted as a muster")
    assert [t.id for t in w.tenures if t.subject == pid and t.kind == "contain"] == live_before, (
        "the refused opening was not put back")


# ---- EXITS (vi), (vii) -- `seize` widened to a Rung, licensed by occupation ---------------------------

def test_in13_exit_vi_seize_on_an_occupied_settlement_flips_its_holder():
    """EXIT (vi): the Crown marches on Hafenmark-held `set_s_016`, which no Hafenmark member defends
    (`Unopposed`: a capture, occupation); a Crown seat granted `issue` whose purview reaches it
    (`off_king`, the realm) then seizes it -- `rung.seized`, and `holder_faction_of` reads the
    Crown there, the territory above untouched. CONTROL, one change (no march, so no occupation): the
    same seizure is refused and the holder stays."""
    ctrl = build_realm(0)
    assert world_q.holder_faction_of(ctrl, "set_s_016") == "fac_hafenmark"
    assert _seize_kinds(ctrl, "set_s_016") == ["seize.refused"]
    assert world_q.holder_faction_of(ctrl, "set_s_016") == "fac_hafenmark"

    w = build_realm(0)
    _occupy(w, "set_s_016", "p_npc_033", "off_spymaster")
    assert world_q.holder_faction_of(w, "set_s_016") == "fac_hafenmark", "an arrival wrote a title (R-6)"
    # CONTROLS, each one change from the admitted seizure below (the Crown stands at the same place,
    # the same seat and actor), each pinning an arm of `_seize_rung`'s decline: the territory above the
    # occupied town (the Crown is mustered under it too, and Hafenmark holds it -- since ED-IN-0306 phase 4 a
    # territory is a march target, so only OCCUPATION refuses: standing in a town is not standing at its territory), and a Crown-held town of the seizer's own faction (nothing to take). Each is refused at
    # the `write` clause and moves no title.
    assert world_q.mustered(w, "terr_T7", CROWN), "fixture: the Crown stands under the territory"
    assert w.rungs["terr_T7"].kind == "territory"
    assert world_q.holder_faction_of(w, "set_s_003") == CROWN
    for refused in ("terr_T7", "set_s_003"):
        assert _seize_kinds(w, refused, act_id=f"zc_{refused}") == ["seize.refused"], refused
    assert world_q.holder_faction_of(w, "terr_T7") == "fac_hafenmark", "the territory changed hands"
    assert world_q.holder_faction_of(w, "set_s_003") == CROWN
    out = _resolve_one(w, _seize_act("set_s_016"))
    assert [e.kind for e in out] == ["rung.seized"], [e.kind for e in out]
    assert world_q.holder_faction_of(w, "set_s_016") == CROWN
    assert world_q.hold_force(w, "set_s_016").subject == "p_npc_020"
    assert world_q.holder_faction_of(w, "terr_T7") == "fac_hafenmark", "the territory changed hands"


def test_an_unheld_settlement_occupied_by_the_seats_faction_is_seized():
    """`09_WR_world_motion` edit 2 (B12a.08): an unheld place is taken by occupation, the rule the effect states for
    held land. At seed 0 no seat's purview reaches `set_s_037`, so the fold refuses the act earlier
    (`seize.unauthorized`, the `authority` conjunct) and the arm is asked of the EFFECT. The Crown marches on and
    occupies it (`army.arrived`, `mustered` there); the effect returns a `Change` whose one subject is the actor's
    OPENED `hold` -- nothing to close, so no second edge -- and applying it leaves the actor holding the town.
    CONTROL, one change (the town is Hafenmark-held, `set_s_016`, occupied the same way): a `Change` too, the
    held-land rule this edit leaves as it was (`test_in13_exit_vi_seize_on_an_occupied_settlement_flips_its_holder`)."""
    unheld, held = build_realm(0), build_realm(0)
    assert world_q.holder_faction_of(unheld, "set_s_037") is None
    for w, town in ((unheld, "set_s_037"), (held, "set_s_016")):
        _occupy(w, town, "p_npc_033", "off_spymaster")
        assert world_q.mustered(w, town, CROWN), "the Crown does not stand there"
    ctrl = EFFECTS["seize"](held, _seize_act("set_s_016"))
    assert ctrl is not G.NO_CHANGE
    change = EFFECTS["seize"](unheld, _seize_act("set_s_037"))
    assert change is not G.NO_CHANGE
    assert len(change.subjects) == 1, "an unheld place has no holder's hold to close"
    change.apply()
    assert world_q.hold_force(unheld, "set_s_037").subject == "p_npc_020"
    assert world_q.holder_faction_of(unheld, "set_s_037") == CROWN


def test_an_unheld_settlement_the_seats_faction_does_not_occupy_is_refused():
    """The falsifier of edit 2 (*"a seat whose faction does not occupy an unheld place seizes it"*): `set_s_037`
    is unheld and the Crown stands nowhere under it (no march), so the effect declines (`NO_CHANGE`). The control
    arm, the same effect once the Crown has marched on it, is the test above."""
    w = build_realm(0)
    assert world_q.holder_faction_of(w, "set_s_037") is None
    assert not world_q.occupies(w, "set_s_037", CROWN) and not world_q.seat_people_at(w, "off_king", "set_s_037")
    assert EFFECTS["seize"](w, _seize_act("set_s_037")) is G.NO_CHANGE


def _unheld_town_with(crown, church=0, guilds=0):
    """`build_realm(0)` with the unheld `set_s_037` standing `crown`, `church` and `guilds` of those factions' members (FIXTURE EDIT, NAMED: `_station`, outside any
    write; nobody stands there at the build). Returns the world; the arms ask `EFFECTS["seize"]` of it, as the arms above do (no seat's purview reaches the town,
    so the fold would refuse earlier, at the `authority` conjunct)."""
    w = build_realm(0)
    assert world_q.holder_faction_of(w, "set_s_037") is None and not any(
        world_q.mustered(w, "set_s_037", f) for f in (CROWN, CHURCH, "fac_guilds"))
    for fac, n in ((CROWN, crown), (CHURCH, church), ("fac_guilds", guilds)):
        if n:
            _brought(w, world_q.members(w, fac)[:n], "set_s_037", f"t_b21b06_{fac}")
        assert len(world_q.mustered(w, "set_s_037", fac)) == n, (fac, n)
    assert len(world_q.seat_people_at(w, "off_king", "set_s_037")) == crown, "a sworn man of another faction stands there and joins the seat's count"
    return w


def test_an_unheld_town_goes_to_the_strict_plurality_of_the_factions_mustered_there():
    """B21b.06, CP-T09-04 (a), HR-4's first residue: an unheld town licenses the seat's faction only when its people there are strictly more than EVERY other
    faction's mustered there, and the town's two weights of townsfolk with them (A1). The Crown (the seat `off_king`'s faction) at `set_s_037`: one against the Church's two is refused,
    four against two and the town's two is a tie and refused, five takes it -- the actor then holds the town; five against the Church's two AND
    the Guilds' four is refused, the third faction counting. Each arm one change from the next."""
    for crown, church, guilds in ((1, 2, 0), (4, 2, 0), (5, 2, 4)):
        w = _unheld_town_with(crown, church, guilds)
        assert occupying_faction(w, "off_king", "set_s_037", unheld=True) is None, (crown, church, guilds)
        assert EFFECTS["seize"](w, _seize_act("set_s_037")) is G.NO_CHANGE, (crown, church, guilds)
    w = _unheld_town_with(5, 2)
    assert occupying_faction(w, "off_king", "set_s_037", unheld=True) == CROWN
    change = EFFECTS["seize"](w, _seize_act("set_s_037"))
    assert change is not G.NO_CHANGE
    change.apply()
    assert world_q.holder_faction_of(w, "set_s_037") == CROWN


def test_the_plurality_is_counted_in_heads_and_not_in_entries():
    """WAR/2 (W6): a `Person.weight` is the heads he stands for, so three men of weight 1 do not outnumber one cohort of 300, and one cohort of 300 does
    outnumber three men. CONTROL: at weight 1 throughout, three against two takes the town (the test above)."""
    for heavy, licensed in ((CHURCH, False), (CROWN, True)):
        w = _unheld_town_with(3 if heavy == CHURCH else 1, 1 if heavy == CHURCH else 3)
        _weigh(w, world_q.mustered(w, "set_s_037", heavy), 300)
        assert occupying_faction(w, "off_king", "set_s_037", unheld=True) == (CROWN if licensed else None), heavy


def test_a_later_unnamed_claim_does_not_hide_a_front_named_earlier():
    """WAR/2 (change 20): `world_q.fronts_known` keeps the newest claim about a place that names an attacker."""
    w = build_realm(0)
    king, town = "p_npc_020", "set_s_016"            # a Hafenmark town within the King's purview
    for i, doer in enumerate((king, None)):          # his own march names him (WITNESS stamps `doer` on the holder's own deeds only); a later claim names nobody
        w.persons[king].ledger.append(_front_claim(i, king, town, doer, w.tick))
    assert world_q.fronts_known(w, w.persons[king]) == (town,)


def _front_claim(n, pid, place, doer, tick):
    from engine.season.state.world import Claim
    return Claim(f"c_front_{n}", pid, place, "march.declared", True, tick, "firsthand", 100, "own", 0, doer=doer)


def test_a_seat_holder_is_offered_the_uncontrolled_territory_his_faction_stands_in(monkeypatch):
    """B21b.06, CP-T09-04 (d), IN-30's EXIT: the King dead, the territories nobody holds (`terr_T1` among them) are a standing occasion for a holder of a seat
    that may `seize` (`uncontrolled_in_purview`), stamped on the question he answers as a `Rung`; `march` -- which forms on a stamped `Rung` -- is formed on
    `terr_T1` for the spymaster `p_npc_033` (his faction stands there). CONTROL, one change (the term out): no pair is stamped and no `march` forms on it.
    THE PLAN'S `seize` DOES NOT FORM from this stamp: `seize` declares no `referent_class` and forms only on a subject a held warrant names
    (`rosters.yaml: warrant_sourced`); `issue` is `Proposition`-classed and forms on no `Rung`."""
    w = _manned(build_realm(0))
    w.step = Step.MATTER
    w._emitted_by_write = []
    _die(w, mint_token(w, WriteClass.MATTER), "p_npc_020")
    p = w.persons["p_npc_033"]
    assert "terr_T1" in world_q.uncontrolled(w, "r_valoria") and world_q.mustered(w, "terr_T1", CROWN)

    def formed():
        q = world_q.questions_for(w, p)[0]
        cands = opening_set(p, View(p.id, [], w.fixtures.get("view_k"), q), q, w.fixtures)
        return ("terr_T1", "Rung") in q.classes, {c.verb for c in cands if c.subject == "terr_T1"}
    stamped, verbs = formed()
    assert stamped and "march" in verbs, (stamped, verbs)
    monkeypatch.setattr(world_q, "uncontrolled_in_purview", lambda w_, p_: ())
    assert formed() == (False, set())


def test_in13_exit_vi_control_a_seat_holder_committed_to_another_faction_takes_nothing():
    """`_seize_rung`'s fourth decline [ASSUMPTION; medium]: the title it writes is the ACTOR'S OWN hold,
    read back as `faction_holding(actor)`. `p_npc_020` sits in the Crown seat `off_king` and the Crown
    occupies `set_s_016` (exit (vi)'s path), but his `commit` is moved to Hafenmark: the effect declines
    and the act is refused with the holder unmoved. CONTROL, one change (his commit left on the Crown):
    the same act is `rung.seized`."""
    def occupied(commit_to):
        w = build_realm(0)
        _occupy(w, "set_s_016", "p_npc_033", "off_spymaster")
        if commit_to != CROWN:
            for t in w.persons["p_npc_020"].tenures:
                if t.kind == "commit" and t.object == CROWN and t.live:
                    t.until = w.tick
            w.add_tenure(Tenure("t_in13_020_commit", "p_npc_020", commit_to, "commit", w.tick))
        assert world_q.faction_holding(w, "p_npc_020") == commit_to
        assert w.offices["off_king"].faction == "Valorsmark" and G.may_seize(
            w, "p_npc_020", "off_king", "p_npc_050", "set_s_016")
        return w
    w = occupied("fac_hafenmark")
    assert _seize_kinds(w, "set_s_016") == ["seize.refused"]
    assert world_q.holder_faction_of(w, "set_s_016") == "fac_hafenmark"
    w = occupied(CROWN)
    assert _seize_kinds(w, "set_s_016") == ["rung.seized"]


def test_in13_a_retaking_closes_the_seizers_hold_under_the_seizure_basis(monkeypatch):
    """THE CLOSURE HALF OF THE RUNG SEIZURE (the gate's `seizure` clause widened to a Rung): after the
    Crown occupies and seizes `set_s_016` (exit (vi)'s path), Hafenmark marches back (`p_npc_050`, the
    module entry patched to a `Won`: the Crown army there is opposed and stays, `scaled_by_degree`),
    and its seat `off_duchess_hafenmark` (granted `issue`, purview over its duchy) seizes the town again: the
    Crown seizer's `hold` CLOSES under `seizure` -- not `T-m`, he is not the actor -- and Hafenmark's
    opens. One live `hold` on the settlement after."""
    w = build_realm(0)
    _occupy(w, "set_s_016", "p_npc_033", "off_spymaster")
    assert _seize_kinds(w, "set_s_016") == ["rung.seized"]
    first = world_q.hold_force(w, "set_s_016")
    _war(w, SeasonDriver(w), "fac_hafenmark", CROWN)       # v19 TOWN WALLS: in peace the march back is judged first and may be let in unfought; this arm reads a fought field
    _patch_won(monkeypatch)
    back = _fold_one(w, _march_act("p_npc_050", "set_s_016", "off_duchess_hafenmark", act_id="m_back"))
    assert "army.arrived" in [e.kind for e in back] and "field.won" in [e.kind for e in back], [e.kind for e in back]
    _lap_end(w, back)                        # B21b.04: a won field keeps the licence; the field is a lap behind the seizure
    bases = []
    real = G.tenure_write_basis

    def spy(*args, **kw):
        out = real(*args, **kw)
        bases.append((args[1].subject, args[2] is None, out))
        return out
    monkeypatch.setattr(G, "tenure_write_basis", spy)
    out = _resolve_one(w, _seize_act("set_s_016", actor="p_npc_050", via="off_duchess_hafenmark", act_id="z2"))
    assert [e.kind for e in out] == ["rung.seized"], [e.kind for e in out]
    assert ("p_npc_020", False, G.SEIZURE) in bases, bases
    assert not first.live and world_q.hold_force(w, "set_s_016").subject == "p_npc_050"
    assert world_q.holder_faction_of(w, "set_s_016") == "fac_hafenmark"


def test_in13_exit_vii_an_opposed_won_removes_no_defender_and_the_seizure_is_admitted(monkeypatch):
    """EXIT (vii): an OPPOSED `Won` at `set_s_036` at the shipped `scaled_by_degree` model (the
    module entry patched to report the attacker winning), which removes no defender -- the Church is
    still mustered there -- then `seize` on it: ADMITTED, since the licence asks only that the seat's
    faction be mustered there. CONTROL, one change (a `Lost` instead, unpatched): the army stays home,
    and the same seizure is refused."""
    assert build_realm(0).fixtures.get("field_casualty_model") == "scaled_by_degree"
    _patch_lost(monkeypatch)
    ctrl = _no_resident_crown(_contested(build_realm(0)))
    lost = [e.kind for e in _fold_one(ctrl, _march_act("p_npc_033", "set_s_036", "off_spymaster"))]
    assert "field.lost" in lost, lost
    assert _seize_kinds(ctrl, "set_s_036") == ["seize.refused"]

    _patch_won(monkeypatch)
    w = _manned(_no_resident_crown(build_realm(0)))
    defenders = world_q.mustered(w, "set_s_036", CHURCH)
    _weigh(w, defenders, 2)                  # WOUNDS: a crowd beaten here stays; a person of name may be taken (`test_wounds.py`)
    events = _fold_one(w, _march_act("p_npc_033", "set_s_036", "off_spymaster"))
    kinds = [(e.kind, e.degree) for e in events]
    assert ("field.won", "Won") in kinds and ("army.arrived", "Won") in kinds, kinds
    _lap_end(w, events)                      # B21b.04: the field is a lap behind the seizure, as the driver's log has it
    assert world_q.mustered(w, "set_s_036", CHURCH) == defenders, "a won field removed a defender"
    assert _seize_kinds(w, "set_s_036") == ["rung.seized"]
    assert world_q.holder_faction_of(w, "set_s_036") == CROWN


def test_in13_h212_a_lone_resident_no_longer_takes_the_church_seat_at_seed_0_with_no_field_fought():
    """H-212's cite, EXECUTED rather than inspected, RE-RECORDED at B21b.04 (CP-T09-04 (b): 'one resident suffices' is replaced by the
    plurality, Pax Pamir's rule): on an UNMODIFIED `build_realm(0)` (no `_no_resident_crown` edit) the Crown is `mustered` at the Church's
    `set_s_036` through its resident `p_npc_037` alone, against the Church's six, so the Crown seat granted `issue` whose purview
    reaches the town (`off_king`, the realm) no longer seizes it with no march and no field: it was `rung.seized` before this
    arm was re-recorded (one Crown resident against the Church's six, `occupying_faction` licenses nobody)."""
    w = build_realm(0)
    assert world_q.mustered(w, "set_s_036", CROWN) == ["p_npc_037"]
    assert (len(world_q.mustered(w, "set_s_036", CROWN)), len(world_q.mustered(w, "set_s_036", CHURCH))) == (1, 6)
    assert world_q.holder_faction_of(w, "set_s_036") == CHURCH
    assert occupying_faction(w, "off_king", "set_s_036") is None
    assert _seize_kinds(w, "set_s_036") == ["seize.refused"]
    assert world_q.holder_faction_of(w, "set_s_036") == CHURCH


def _brought(w, pids, town, tid, via=None):
    """FIXTURE EDIT, NAMED: `pids` stand at `town` as SOLDIERS WHO MARCHED IN (decision A1): `_station`, and the arrival a march logs for them."""
    _station(w, pids, town, tid)
    w.acts.append(_march_act(pids[0], town, via, act_id=f"m_{tid}"))
    w.log.append(Event(f"ev_{tid}", "army.arrived", [], [f"m_{tid}"], w.tick, observed=tuple(Observation(p, "at", town) for p in pids)))


_TOWNSFOLK = 2       # the weights of townsfolk who live in `set_s_036` and in `set_s_037` (`cohorts.yaml`), on the town's side (decision A1)


def _thin_townsfolk(w, town):
    """FIXTURE EDIT, NAMED: every cohort living under `town` cut to one head, so none counts as the town's own people against an army (decision A1)."""
    here = world_q._subtree(w, town)
    for pid, home in world_q.residence_of(w).items():
        if home in here and pid in w.persons and w.persons[pid].is_cohort:
            w.persons[pid].weight = 1


def _station(w, pids, town, tid):
    """FIXTURE EDIT, NAMED: each of `pids` re-housed to stand AT `town` (a live `contain` there, the old one closed), outside any write
    (this file observes who may seize, never how a man comes to stand somewhere)."""
    for i, pid in enumerate(pids):
        for t in w.persons[pid].tenures:
            if t.kind == "contain" and t.live:
                t.until = w.tick
        w.add_tenure(Tenure(f"{tid}_{i}", pid, town, "contain", w.tick))


def test_a_taken_territory_still_licenses_the_settlement_held_through_it():
    """B21b.04 and `occupies`' held-through limb: `set_s_007` is held through `terr_T3` (no hold of its own) with nobody of the holder's mustered in
    it, so a faction that has taken the territory has taken the town, with no person of its own in the town to count: the plurality is read where the
    army stands (the territory). Nobody of the seat's faction standing at the territory is no occupation at all."""
    w = build_realm(0)
    holder = world_q.holder_faction_of(w, "set_s_007")
    assert world_q.governing_hold(w, "set_s_007").object == "terr_T3" and holder == CROWN
    assert not world_q.mustered(w, "terr_T3", holder) and not world_q.mustered(w, "set_s_007", CHURCH)
    assert occupying_faction(w, "off_cardinal_prudence", "set_s_007") is None            # nobody of the Church stands there
    _brought(w, [world_q.members(w, CHURCH)[0]], "terr_T3", "tt")
    _weigh(w, [world_q.members(w, CHURCH)[0]], 7)          # more than the six weights of townsfolk in the town (v19 PROVINCES: four of its own, two of its place Tiefental)
    assert world_q.occupies(w, "set_s_007", CHURCH) and not world_q.mustered(w, "set_s_007", CHURCH)   # held through the territory alone
    assert occupying_faction(w, "off_cardinal_prudence", "set_s_007") == CHURCH


def test_a_town_is_taken_when_the_seat_faction_outnumbers_the_holder():
    """CP-T09-04 (b)'s other half, no field fought, FALSIFIER (2): eight Crown soldiers against the Church's six and the town's two weights of
    townsfolk -- a tie, which is not 'strictly more' -- and the seizure is refused; one more (nine against eight) is `rung.seized`
    and the Crown holds the town. The Church's six are untouched throughout, so the one change is the Crown's count."""
    w = build_realm(0)
    church = world_q.mustered(w, "set_s_036", CHURCH)
    crown_elsewhere = [p for p in world_q.members(w, CROWN) if p not in world_q.mustered(w, "set_s_036", CROWN)]
    assert len(crown_elsewhere) >= 8, "fixture moved: the Crown has fewer than eight more members"
    _brought(w, world_q.mustered(w, "set_s_036", CROWN) + crown_elsewhere[:7], "set_s_036", "t_b21b04_tie")
    assert len(world_q.mustered(w, "set_s_036", CROWN)) == len(church) + _TOWNSFOLK == 8
    assert _seize_kinds(w, "set_s_036") == ["seize.refused"]
    _brought(w, crown_elsewhere[7:8], "set_s_036", "t_b21b04_more")
    assert len(world_q.mustered(w, "set_s_036", CROWN)) == 9 and world_q.mustered(w, "set_s_036", CHURCH) == church
    assert _seize_kinds(w, "set_s_036", act_id="z2") == ["rung.seized"]
    assert world_q.holder_faction_of(w, "set_s_036") == CROWN


def test_a_held_town_is_taken_by_the_heavier_side_and_not_the_longer_list():
    """WAR/2 (W6), the held town: the Crown's one soldier against the Church's six and the town's two takes it when he stands for nine heads and the six for one each."""
    w = build_realm(0)
    assert len(world_q.mustered(w, "set_s_036", CROWN)) == 1 and _seize_kinds(w, "set_s_036") == ["seize.refused"]
    _brought(w, world_q.mustered(w, "set_s_036", CROWN), "set_s_036", "t_war2_in")      # he is there as a soldier
    # a field won there exempts its winner from the count, not the side it beat: the Church's victory at its own town licensed the Crown's one man
    w.acts.append(_march_act("p_npc_021", "set_s_036", "off_confessor", act_id="m_relief"))
    w.log.append(Event("ev_relief", "field.won", [], ["m_relief"], w.tick))
    assert _seize_kinds(w, "set_s_036", act_id="z1b") == ["seize.refused"]
    for actor, via, licensed in (("p_npc_020", "off_king", CROWN), ("p_npc_052", "off_duke_varfell", CROWN), ("p_npc_021", "off_confessor", None)):
        w.acts.append(_march_act(actor, "set_s_036", via, act_id=f"m_{via}"))        # its own win licenses; an ally's after it leaves that be; the holder's ends it
        w.log.append(Event(f"ev_{via}", "field.won", [], [f"m_{via}"], w.tick))
        assert occupying_faction(w, "off_king", "set_s_036") == licensed, via
    _weigh(w, world_q.mustered(w, "set_s_036", CROWN), 8)
    assert _seize_kinds(w, "set_s_036", act_id="z1c") == ["seize.refused"]      # eight against eight
    _weigh(w, world_q.mustered(w, "set_s_036", CROWN), 9)
    assert _seize_kinds(w, "set_s_036", act_id="z2") == ["rung.seized"]


# ---- THE RE-HOMED REGARD FALSIFIER (#457 CARRY-INTERIOR `:161`, #445 P-1; IN-18 G1) ------------------

def _leaning_pursuit(kind):
    from engine.season.data.pursuits import to_axes
    from engine.season.data.rosters import PURSUITS
    for e in sorted(PURSUITS):
        if PQ._lean(to_axes({e: 1.0}), kind):
            return e
    raise AssertionError(f"no pursuit leans on {kind!r}: the falsifier would be vacuous")


def _plant_witness(w, kind, where):
    """A person who does NOT fight: committed to no faction (so never mustered on either side), no
    stance toward anyone, pursuits leaning on `kind`, standing in `where` -- the field's place."""
    pid = "p_in13_witness"
    w.persons[pid] = Person(pid, pid)
    w.rungs[pid] = Rung(pid, "person")
    w.add_tenure(Tenure("t_in13_w_in", pid, where, "contain", 0))
    w.add_tenure(Tenure("t_in13_w_home", pid, where, world_q.RESIDE_KIND, 0))
    w.persons[pid].pursuits = {_leaning_pursuit(kind): 1.0}
    return pid


def _witnessed_field(monkeypatch, won):
    """A march by `p_npc_033` on `set_s_036`, folded and WITNESSED by the real driver; the witness
    stands where the marcher is after the field (his origin building on a loss; on a win the
    settlement rung itself, where the arrival puts the army -- co-location is an exact-place test,
    `epistemic._ch_co_located`)."""
    if won:
        _patch_won(monkeypatch)
    else:
        _patch_lost(monkeypatch)
    kind, where = ("field.won", "set_s_036") if won else ("field.lost", "b_s_014_barracks")
    w = _contested(build_realm(0))
    wid = _plant_witness(w, kind, where)
    d = SeasonDriver(w)
    w.step = Step.RESOLVE
    w.frozen = False
    act = _march_act("p_npc_033", "set_s_036", "off_spymaster")
    evs = d.resolve(mint_token(w, WriteClass.ACTS), [act], 2)
    evs = evs + d.encounter(mint_token(w, WriteClass.ACTS), evs, 2)
    evs = evs + comes_up(w, d)
    assert kind in [e.kind for e in evs], [e.kind for e in evs]
    w.log.extend(evs)
    w.step = Step.WITNESS
    d.witness(mint_token(w, WriteClass.INTERIOR), evs)
    return w, w.persons[wid], kind


def _regard_falsifier(monkeypatch, won):
    w, wit, kind = _witnessed_field(monkeypatch, won)
    fx = w.fixtures.sweep("regard_unit", "raw")     # B49.01 shipped `stance`; this arm's identity regard == judged_gain x deeds_judged is the raw unit's
    jg = float(fx.get("judged_gain"))
    assert jg > 0, "the shipped judged gain is the treatment; 0 is the control"
    # Every firsthand DEED claim about the marcher -- the band's kind, and on `Won` the arrival beside
    # it (`army.arrived` is a deed of the same act) -- and the band's own among them.
    deeds = [c for c in wit.ledger if PQ.is_deed(c) and c.subject == "p_npc_033" and c.firsthand]
    assert any(c.predicate == kind for c in deeds), (
        f"the witness holds no firsthand {kind} deed about the marcher: "
        f"{[(c.subject, c.predicate) for c in wit.ledger]}")
    assert PQ.stance_toward(wit, "p_npc_033") == 0.0, "a stored stance would confound the reading"
    regard = PQ.regard(wit, "p_npc_033", fx)
    # THE DEED IS THE CAUSE: the regard moved by exactly judged_gain x the deeds' valence, and with
    # those claims taken out of the ledger it is the stored half again.
    judged, _told = PQ.deeds_judged(wit, "p_npc_033", fx.get("scar_weight_shift"))
    assert judged != 0.0 and regard == jg * judged, (regard, judged)
    kept = list(wit.ledger)
    wit.ledger = [c for c in kept if c not in deeds]
    assert PQ.regard(wit, "p_npc_033", fx) == 0.0, "something besides the deed moved the regard"
    wit.ledger = kept
    # CONTROL, weight 0 (#457 `:161`): the judged gain at 0 reads the stored half exactly.
    assert PQ.regard(wit, "p_npc_033", fx.sweep("judged_gain", 0)) == 0.0


def test_in13_regard_a_witness_who_did_not_fight_reads_a_lost_field_on_the_marcher(monkeypatch):
    """THE RE-HOMED FALSIFIER, `field.lost` arm: after a lost field, a witness who did not fight (in no
    side's army, no stance) reads a CHANGED regard at read toward the side the deed names -- G1 judges a
    deed for its DOER, the claim's subject, so a `field.lost` moves regard toward the MARCHER, who lost
    -- and the change is the deed's alone; weight 0 (`judged_gain`) is the control."""
    _regard_falsifier(monkeypatch, won=False)


def test_in13_regard_a_witness_reads_a_won_field_on_the_winning_side(monkeypatch):
    """The same falsifier on `field.won` (the DEFENDERS' lost field): the marcher is now the WINNING
    side, and the witness at the field reads a changed regard toward him."""
    _regard_falsifier(monkeypatch, won=True)


# ---- B21.79 -- THE SEAT'S OBLIGEES PRESENT ARE ITS PEOPLE (CP-T09-07 (b), AM-F-13) ---------------------

def _swear(w, pid, seat, tid):
    """`pid` holds a live `oblige` to `seat`: the edge `_eff_oblige` opens, planted outside any write (this file observes who
    marches, never how a man comes to serve)."""
    w.add_tenure(Tenure(tid, pid, seat, "oblige", w.tick))


def test_a_seats_obligee_at_home_marches_in_its_army():
    """FALSIFIER (2) of CP-T09-07: `p_npc_006` (the Löwenritter, no member of the Crown) lives at the Crown's `set_s_014`, where the
    Spymaster's `march` musters its army (`p_npc_033`, `p_npc_035`). Sworn to the Spymaster's seat, he is one larger than the base;
    the base is the same call with no oath. CONTROLS: an obligee who is not in the origin's subtree (`p_npc_041`, sworn to the
    seat) adds nobody, and an obligee who is already a member (`p_npc_035`) stands once, so the union is a union and not a sum."""
    from engine.season.loop.sides import sides_of
    w = build_realm(0)
    give_army(w, "p_npc_033", "off_spymaster")      # WAR/4: his host has men, and no man more in it
    act = _march_act("p_npc_033", "set_s_036", "off_spymaster")
    base = sides_of(w, act, "set_s_036", "a field")[0]
    assert base == ["p_npc_033", "p_npc_035"], "fixture moved: re-read it"
    assert world_q.faction_holding(w, "p_npc_006") != CROWN, "fixture: p_npc_006 must not be a Crown member"
    _swear(w, "p_npc_041", "off_spymaster", "t_b2179_away")
    _swear(w, "p_npc_035", "off_spymaster", "t_b2179_member")
    assert sides_of(w, act, "set_s_036", "a field")[0] == base
    assert world_q.seat_people_at(w, "off_spymaster", "set_s_014") == base
    _swear(w, "p_npc_006", "off_spymaster", "t_b2179_home")
    claimants = sides_of(w, act, "set_s_036", "a field")[0]
    assert len(claimants) == len(base) + 1 and set(claimants) == set(base) | {"p_npc_006"}, claimants
    assert claimants[:len(base)] == base, "the faction's own people keep their order"


def test_a_seats_obligee_standing_in_a_town_is_its_occupation():
    """`occupying_faction` reads the same people (RE-RECORDED at B21b.04, CP-T09-04 (b)'s plurality, AM-F-13's obligee-only arm): the
    Crown has nobody mustered at the Church's cathedral `set_s_036` (the resident Crown member is re-housed) and the Church's six
    are re-housed away but one, so the licence fails for want of presence; the Spymaster's obligee `p_npc_006`, standing at that
    settlement, is the presence that makes it the Crown's to take -- one man against none, the obligee counting toward the plurality.
    CONTROLS: the same man unsworn licenses nothing, and one Church member left against the one obligee is a tie, which is not 'strictly
    more'."""
    w = _no_resident_crown(build_realm(0))
    church = world_q.mustered(w, "set_s_036", CHURCH)
    assert len(church) == 6
    _station(w, church[1:], "b_s_014_barracks", "t_b21b04_church_away")
    _brought(w, ["p_npc_006"], "set_s_036", "t_b2179_006_at", "off_spymaster")
    assert world_q.mustered(w, "set_s_036", CHURCH) == church[:1]
    assert occupying_faction(w, "off_spymaster", "set_s_036") is None
    _swear(w, "p_npc_006", "off_spymaster", "t_b2179_oath")
    assert world_q.seat_people_at(w, "off_spymaster", "set_s_036") == ["p_npc_006"]
    _weigh(w, ["p_npc_006"], 1 + _TOWNSFOLK)
    assert occupying_faction(w, "off_spymaster", "set_s_036") is None            # three against one and the town's two: a tie
    _station(w, church[:1], "b_s_014_barracks", "t_b21b04_last_away")
    assert occupying_faction(w, "off_spymaster", "set_s_036") == CROWN


# ---------------------------------------------------------------------------------------------------------------------
# B20.13 (RES §5 with SCN §F; A-1, A-30): A COMMANDER MAY WEIGH A FIELD BY WHAT HE BELIEVES.
# ---------------------------------------------------------------------------------------------------------------------
_BELIEVER, _SEAT, _TARGET = "p_npc_033", "off_spymaster", "set_s_036"


def _small_field(seed, samples=None):
    """The shipped realm at `seed` with the Church's six at `set_s_036` cut to two of weight 2 (the other four stand at the Crown's barracks,
    outside the muster) against the Crown's two at `set_s_014`: a field the marchers lose, at a cost of a fraction of a second a sample (six of
    weight 1 costs half a second, and a field this small is the swingiest the model deals: two of weight 1 are won on some seeds).
    `samples` sweeps `believed_field_samples` for a test that asks many times."""
    w = build_realm(seed)
    give_men(w, _BELIEVER, _SEAT)                        # WAR/4: the Crown's two thousand, now a cohort sworn to his seat
    _station(w, world_q.mustered(w, _TARGET, CHURCH)[2:], "b_s_014_barracks", "t_b2013_away")
    _weigh(w, world_q.mustered(w, _TARGET, CHURCH), 2)
    assert len(world_q.mustered(w, _TARGET, CHURCH)) == 2 and len(world_q.mustered(w, "set_s_014", CROWN)) == 2
    SeasonDriver(w)                       # the module entries are registered by building a driver, as `fold` builds one
    return w if samples is None else _with_samples(w, samples)


def _with_samples(w, n):
    w.fixtures = w.fixtures.sweep("believed_field_samples", n)
    return w


def _truth(w):
    """The defenders' true strength: the weight of the Church's persons mustered at the target."""
    return sum(w.persons[pid].weight for pid in world_q.mustered(w, _TARGET, CHURCH))


def _told(w, strength=None, walls=0.0, subject=_TARGET):
    """The Spymaster holds a claim of the target's defenders' strength (`STRENGTH_CLAIM`, troops) and, if given, of its walls (`WALLS_CLAIM`),
    in his OWN ledger, as `B14.24`'s kit claims are held (no depositor exists today; the reading is what is built). Returns `w`."""
    from engine.season.state.carriers import Claim
    for n, (predicate, value) in enumerate(((PQ.STRENGTH_CLAIM, strength), (PQ.WALLS_CLAIM, walls))):
        if value is not None:
            w.persons[_BELIEVER].ledger.append(Claim(f"c_b2013_{n}", _BELIEVER, subject, predicate, value, w.tick, "told", 5, "own"))
    return w


def _chance(w, bands=("Won",)):
    from engine.season.seam.wrappers import sigma
    act = _march_act(_BELIEVER, _TARGET, _SEAT, "b2013")
    return sigma.believed_chance(w, w.persons[_BELIEVER], act, bands)


def test_no_claim_no_estimate():
    """A believer with no estimate never gets the world's figure. Storming another's whole walls he then sees no chance (0): with no claim at all, a claim
    of another place's strength, the walls alone, or a headcount and no word of the walls; a siege of the same place stays unpriced (`None`, "cannot say").
    CONTROLS: with the walls down, and with the town his own, a storm is unpriced too; a belief of the strength and walls reads a figure, a wrong one
    included; another's act and an empty band list are `None`."""
    from engine.season.seam.wrappers import sigma
    siege = Act(id="m_siege", actor=_BELIEVER, verb="march", payload={"subject": _TARGET, "posture": "besiege"}, via=_SEAT)
    w = _small_field(0, samples=2)
    assert _chance(w) == 0.0 and _chance(w, ("Won", "Lost", "Drawn", "Unopposed")) == 0.0
    assert sigma.believed_chance(w, w.persons[_BELIEVER], siege, ("Invested",)) is None
    assert _chance(_told(_small_field(0, 2), strength=_truth(w), subject="set_s_014")) == 0.0
    assert _chance(_told(_small_field(0, 2), walls=0.5)) == 0.0
    assert _chance(_told(_small_field(0, 2), strength=_truth(w), walls=None)) == 0.0          # a headcount and no word of the walls
    down = _small_field(0, 2)
    for site in world_q.garrison_sites(down, _TARGET):
        site.condition = 0
    assert world_q.fortification_of(down, _TARGET) == 0 and _chance(down) is None
    own = _march_act(_BELIEVER, "set_s_014", _SEAT, "b2013own")
    assert world_q.holder_faction_of(w, "set_s_014") == CROWN and world_q.fortification_of(w, "set_s_014") >= 1
    assert sigma.believed_chance(w, w.persons[_BELIEVER], own, ("Won",)) is None
    assert _chance(_told(_small_field(0, 2), strength=1, walls=0.0)) > 0, "a man who believes wrongly still storms"
    told = _told(_small_field(0, 2), strength=_truth(w))
    assert _chance(told) is not None
    other = _march_act("p_npc_013", _TARGET, "off_cardinal_prudence", "b2013o")
    assert sigma.believed_chance(told, told.persons[_BELIEVER], other, ("Won",)) is None          # another's act
    assert sigma.believed_chance(told, told.persons[_BELIEVER], _march_act(_BELIEVER, _TARGET, _SEAT), ()) is None
    assert _chance(told, ("Won", "Invested")) == _chance(told)                                     # a storm is never `Invested`
    assert [sigma.believed_chance(told, told.persons[_BELIEVER], siege, b) for b in (("Invested",), ("Won", "Lost"))] == [1.0, 0.0]


def test_a_defence_is_seen_by_who_stands_there_goes_stale_and_can_be_lied_about(monkeypatch):
    """game-state. WITNESS gives the defenders' strength to those standing in the town and nobody else; it is dated and stays when the town changes; a later season's sighting says the new
    figure; and a `lie` of it says more or less, never yes-or-no."""
    from engine.season.data.matrix import WriteClass
    from engine.season.loop.driver import mint_token
    from engine.season.data.fixtures import DEFAULT_FIXTURES
    w = _small_field(0, 2)
    d = SeasonDriver(w)

    def said(pid):
        return [c.value for c in w.persons[pid].ledger if c.subject == _TARGET and c.predicate == PQ.STRENGTH_CLAIM]
    defender = next(pid for pid, town, _, _ in world_q.defences_seen(w) if town == _TARGET)      # a person of name standing there
    d.witness(mint_token(w, WriteClass.INTERIOR), [])
    assert said(_BELIEVER) == [] and _chance(w) == 0.0, "a commander elsewhere sees nothing, and sees no chance in the walls"
    first, = said(defender)
    assert [c.value for c in w.persons[defender].ledger if c.subject == _TARGET and c.predicate == PQ.WALLS_CLAIM] == [1.0], "a walled town is seen whole"
    def fought(walls):
        w = _told(_small_field(0, 2), strength=2, walls=walls)
        _chance(w, ("Lost",))
        made_from, = (held[0] for held in w.field_estimates.items())
        return made_from[3]
    assert "fort_level=1.0" in fought(1.0) and "fort_level=0.0" in fought(0.0), "walls he has seen are on the field he reckons"
    asked = _told(_small_field(0, 2), strength=2)
    once = _chance(asked, ("Lost",))
    assert len(asked.field_estimates) == 1 and _chance(asked, ("Lost",)) == once and len(asked.field_estimates) == 1, "the same field is not fought twice over"
    asked.tick += 1
    assert _chance(asked, ("Lost",)) == once and len(asked.field_estimates) == 1, "nothing learned since, so last season's reckoning stands"
    asked.tick -= 1
    from engine.season.state.carriers import Claim
    asked.persons[_BELIEVER].ledger.append(Claim("c_surer", _BELIEVER, _TARGET, PQ.STRENGTH_CLAIM, 1, asked.tick, "told", 90, "own"))
    assert _chance(asked, ("Lost",)) != once, "surer word of a smaller garrison is fought afresh"
    assert 0 < first < 100, "in weights, the unit the estimate reads, not in heads"
    assert _chance(_told(_small_field(0, 2), strength=first)) is not None, "a sighted figure gives an estimate"
    d.witness(mint_token(w, WriteClass.INTERIOR), [])
    assert said(defender) == [first], "unchanged, it is not taken again"
    _weigh(w, world_q.mustered(w, _TARGET, CHURCH), 6)
    assert said(defender) == [first], "the old word stands until somebody looks again"
    w.tick += 1
    d.witness(mint_token(w, WriteClass.INTERIOR), [])
    assert said(defender)[-1] > first
    claim = [c for c in w.persons[defender].ledger if c.subject == _TARGET and c.predicate == PQ.STRENGTH_CLAIM][-1]
    lies = {x.value for x in PQ.lie_said_of([claim], _TARGET, DEFAULT_FIXTURES, w.persons[defender])}
    assert lies and all(v != claim.value for v in lies) and any(v not in (0, 1) for v in lies), lies
    # ten plays alike and no more are played; a field that goes both ways within the first of them is played out, and reads as it always did
    def shares(strength, first):
        w = _told(_small_field(0, 40), strength=strength, walls=0.5)
        w.fixtures = w.fixtures.sweep("believed_field_first", first)
        g = MB.field_estimate(w, _BELIEVER, _SEAT, _TARGET, believed=MB.believed_field(w, w.persons[_BELIEVER], _TARGET))
        return {k: g[k] for k in ("samples", "Won", "Lost", "Drawn")}
    plain = MB.field_estimate(w := _told(_small_field(0, 40), strength=30, walls=1.0), _BELIEVER, _SEAT, _TARGET, believed=MB.believed_field(w, w.persons[_BELIEVER], _TARGET))
    assert (plain["samples"], plain["Lost"]) == (0, 1.0), "five to one and more is read off the numbers"
    assert shares(1, 10)["samples"] == 10 and shares(1, 10)["Won"] == shares(1, 40)["Won"] == 1.0
    bands = itertools.cycle((MB.WON, MB.LOST))                    # a field that goes both ways within the first plays is played out
    monkeypatch.setattr(MB, "field_degree", lambda result: next(bands))
    both = shares(2, 10)
    assert both["samples"] == 40 and both["Won"] == both["Lost"] == 0.5, both


def test_an_unchosen_estimate_leaves_the_hash():
    """`content_hash` and the season draw are those of a world that never asked: the believed estimate reads and writes nothing, takes no
    season draw, shows one figure on every ask in a tick, and runs `believed_field_samples` fields (not the display's `estimate_samples`).
    CONTROL: a world told a different strength reads a different figure over the same stream (the figure is the claim's, not a constant)."""
    n = 4
    control, called = (_told(_small_field(0, n), strength=_truth(_small_field(0))) for _ in range(2))
    assert control.content_hash() == called.content_hash() and control.draw == called.draw
    first, again = _chance(called, ("Won", "Lost")), _chance(called, ("Won", "Lost"))
    assert first is not None and first == again, (first, again)
    assert called.content_hash() == control.content_hash(), "the believed estimate moved the world's content hash"
    assert called.draw == control.draw and called.new_draw() == control.new_draw(), "the believed estimate took a season draw"
    assert abs(first * n - round(first * n)) < 1e-9, (first, n)                      # a share of `n` fields, not of the display's 400
    shipped = build_realm(0).fixtures
    assert shipped.get("believed_field_samples") == 40 != shipped.get("estimate_samples")
    assert _chance(_told(_small_field(0, n), strength=1)) != _chance(called)


def test_a_commander_told_a_false_strength_marches_where_a_truthful_one_does_not():
    """RES §5's gate over seeds 0 to 29 (the world's seed keys the estimate's stream), on `_small_field` and four fields a belief: told the
    TRUE strength (4) the commander's believed chance of `Won`, pooled over the seeds, is below one half; told a FALSE one (a defence of 1) it
    is above, and the false-told commander is the surer one in at least five seeds for every one that shows him less sure: the false-told commander has the field he marches
    on, the truthful one does not. (Pooled and counted, because a field this small is swingy: one seed's four fields are not a verdict, and the float `sum`s of
    the sampled bouts differ by Python version (3.12 compensates), moving seed 7 under CI's 3.11 from 0.0/0.0 to 0.0/0.25.) WHAT IS OBSERVED IS
    THE BELIEVED CHANCE, not a march chosen: `march` writes in every band, so the chooser's own odds query asks the sum of all of them (`Invested`
    is not the field's, `test_no_claim_no_estimate`) and prices every march alike. FALSIFIER: an estimate built from a strength no claim of his names --
    with no claim there is no figure (`test_no_claim_no_estimate`), and one that read the world's would give both claims the same."""
    falses, trues = [], []
    for seed in range(30):
        w = _small_field(seed, 4)
        ledger = list(w.persons[_BELIEVER].ledger)
        falses.append(_chance(_told(w, strength=1)))
        w.persons[_BELIEVER].ledger[:] = ledger
        assert _truth(w) == 4
        trues.append(_chance(_told(w, strength=4)))
    assert len(falses) >= 30 and None not in falses + trues
    surer, unsure = sum(f > t for f, t in zip(falses, trues)), sum(f < t for f, t in zip(falses, trues))
    assert surer >= 5 * unsure and surer >= 10, (surer, unsure)
    assert sum(trues) / 30 < 0.5 < sum(falses) / 30, (sum(trues) / 30, sum(falses) / 30)


# ---------------------------------------------------------------------------------------------------------------------
# B20.14 (SCN §G; A-80): AFTER A WON FIELD, THE ROUTED RE-HOMED AND A GRUDGE EASED.
# ---------------------------------------------------------------------------------------------------------------------
def _won_planted(w, defender_parts=()):
    """A constructed `Won` (the defenders routed, the marchers whole) over the Crown's pair and the Church's six, folded through the real driver; the
    marchers' arrival, the casualties and the aftermath are the effect's own. `defender_parts` are `(id, fraction, routed)` triples. Returns the Events."""
    attackers = world_q.mustered(w, "set_s_014", CROWN)
    defenders = world_q.mustered(w, "set_s_036", CHURCH)
    out = field_outcome(1.0, 0.5, defender_out=True, defender_parts=defender_parts)
    return _fold_planted(w, "Won", out, attackers, defenders)


def test_won_rehomes_a_routed_defender():
    """SCN gate 6, first half (B20.14): after a folded `field.won` with a routed defender the gate's `muster` basis admits (`may_muster`: sworn to the
    Spymaster's seat, the seat the act exercises) whose faction holds another rung, `mustered(target, loser)` is empty -- he stands under the rung his faction
    holds above the field (`terr_T9`) and no longer under the town, alive, with the journey written. Falsifier: a routed defender left on the lost field.
    CONTROLS, one change each: `field_aftermath: off` leaves all six where the field beat them; a defender whose own part held stays (the write follows the
    part, not the side); a `Lost` band re-homes nobody; and the SHIPPED realm's defenders, sworn to nobody of the aggressor's, stay mustered and the march
    is not refused -- the gate's muster basis is the seat's own people's law (K-33, K-52), so a beaten rival's flight is not this act's to write (the
    remainder is `hole_register.yaml`'s B20 row). Game state: the `contain` edges the real fold writes. Lane: season_loop; suite: mb."""
    def sworn(w):
        for i, pid in enumerate(world_q.mustered(w, "set_s_036", CHURCH)):
            _swear(w, pid, "off_spymaster", f"t_b2014_{i}")
        return world_q.mustered(w, "set_s_036", CHURCH)
    w = build_realm(0)
    assert w.fixtures.get("field_aftermath") == "withdraw"
    defenders = sworn(w)
    assert len(defenders) == 6
    events = _won_planted(w)
    assert ("field.won", "Won") in [(e.kind, e.degree) for e in events], [(e.kind, e.degree) for e in events]
    assert world_q.mustered(w, "set_s_036", CHURCH) == [], "a routed defender was left on the field he lost"
    homes = world_q.home_of(w)
    for pid in defenders:
        assert pid in w.persons, f"{pid} was removed: a withdrawal is no death"
        assert homes[pid] == "terr_T9" and "set_s_036" not in world_q.ancestry(w, homes[pid]), (pid, homes[pid])
    off = build_realm(0)
    sworn(off)
    off.fixtures = off.fixtures.sweep("field_aftermath", "off")
    _won_planted(off)
    assert world_q.mustered(off, "set_s_036", CHURCH) == defenders, "control: `off` moved a defender"
    part = build_realm(0)
    sworn(part)
    _won_planted(part, defender_parts=tuple((pid, 0.5, pid != defenders[0]) for pid in defenders))
    assert world_q.mustered(part, "set_s_036", CHURCH) == [defenders[0]], "the defender whose part held did not stay, or a routed one did"
    lost = build_realm(0)
    sworn(lost)
    _fold_planted(lost, "Lost", field_outcome(0.5, 1.0, attacker_out=True), world_q.mustered(lost, "set_s_014", CROWN), defenders)
    assert world_q.mustered(lost, "set_s_036", CHURCH) == defenders, "a `Lost` band re-homed a defender"
    rival = build_realm(0)
    events = _won_planted(rival)
    assert ("field.won", "Won") in [(e.kind, e.degree) for e in events], "the aftermath made the gate refuse the march"
    assert world_q.mustered(rival, "set_s_036", CHURCH) == defenders, "the gate does not admit a rival's re-home: the filter must keep him"


def test_a_won_field_eases_one_grudge_off_each_winner():
    """SCN gate 6, second half (B20.14): a faction that loses, loses, then wins starts its next field one morale point above where two losses left it --
    each winner who holds a negative row toward his own faction loses ONE (the newest), so the side's mean stance toward its own faction, which
    `massbattle._morale_start` reads as morale, rises by exactly one (two weight-1 rows written, one eased). Read on the `stances` the next field's input
    carries. Falsifier: a win that leaves every row (stance stays two below the start) or one that eases both (back at the start). CONTROL, one change:
    `field_aftermath: off` leaves the two losses' rows. Game state: `Person.stance` the real folds write, read through `field_input`. Lane: season_loop; suite: mb."""
    import importlib
    from engine.season.seam.wrappers import mass_battle as MB
    _mb = importlib.import_module("modules.mass_battle.massbattle")     # by name: an engine/ file never imports a subsystem

    def run(aftermath):
        w = build_realm(0)
        w.fixtures = w.fixtures.sweep("field_aftermath", aftermath)
        attackers = world_q.mustered(w, "set_s_014", CROWN)
        defenders = world_q.mustered(w, "set_s_036", CHURCH)

        def stance():
            return MB.field_input(w, attackers, defenders, "set_s_036").stances[0]
        start = stance()
        for _ in range(2):
            _fold_planted(w, "Lost", field_outcome(0.5, 1.0, attacker_out=True), attackers, defenders)
        after_losses = stance()
        _fold_planted(w, "Won", field_outcome(1.0, 0.5, defender_out=True), attackers, defenders)
        return start, after_losses, stance(), _mb._morale_start

    start, lost, won, morale = run("withdraw")
    assert lost == start - 2, f"two lost fields write two weight-1 rows each: {start} -> {lost}"
    assert won == lost + 1 == start - 1, f"the win eases one row off each winner: {lost} -> {won}"
    assert morale(won) == morale(lost) + 1, "the eased row is a point of morale on the next field's start"
    _s, _l, kept, _m = run("off")
    assert kept == lost, "control: `off` eased a row"


def _anchor_seat_on_the_town(w, seat="off_legal_advisor_hm", town="set_s_016", revocation="holder_of_rung"):
    """B23.02's fixture: one Hafenmark seat re-anchored on the Hafenmark-held town the Crown then occupies, its basis as given."""
    w.offices[seat] = replace(w.offices[seat], rung=town, revocation=revocation)
    _occupy(w, town, "p_npc_033", "off_spymaster")
    holders = [t for t in w.tenures if t.kind == "hold" and t.object == seat and t.live]
    assert holders, "fixture: the seat is held"
    return holders[0]


def _seat_holder_live(w, seat):
    return any(t.kind == "hold" and t.object == seat and t.live for t in w.tenures)


def test_seize_closes_a_seat_anchored_on_the_rung_with_holder_of_rung():
    """B23.02 arm (a): the seizer opens his `hold` on the town and the seat anchored on it closes in the same write, under the gate's `T-o`
    and the `holder_of_rung` basis (which reads the post-write store: the seizer's own `hold` opened in the same Change); the seat stands vacant. Control, arm (a'): the same seat with `revocation: null` keeps its holder."""
    w, ctrl = build_realm(0), build_realm(0)
    _anchor_seat_on_the_town(w)
    _anchor_seat_on_the_town(ctrl, revocation=None)
    assert _seat_holder_live(w, "off_legal_advisor_hm")
    out = _resolve_one(w, _seize_act("set_s_016"))
    assert [e.kind for e in out] == ["rung.seized"], [e.kind for e in out]
    assert not _seat_holder_live(w, "off_legal_advisor_hm"), "the seat kept its holder"
    _resolve_one(ctrl, _seize_act("set_s_016"))
    assert world_q.holder_faction_of(ctrl, "set_s_016") == CROWN
    assert _seat_holder_live(ctrl, "off_legal_advisor_hm"), "a seat declaring no basis lost its holder"


def test_a_duchy_seat_never_passes_by_a_seizure():
    """B23.02 arm (e): `seats_on` reads only the seized rung itself (the gate's `holder_of_rung` reads the exact rung), so a seat on the duchy above is not
    carried even when it declares `holder_of_rung` and its faction is the dispossessed holder's. Control: a seat on the territory itself is."""
    w = build_realm(0)
    w.offices["off_duchess_hafenmark"] = replace(w.offices["off_duchess_hafenmark"], revocation="holder_of_rung")
    assert w.offices["off_duchess_hafenmark"].rung != "terr_T7" and w.offices["off_duchess_hafenmark"].faction == "Hafenmark"
    assert seats_on(w, "terr_T7", "fac_hafenmark") == ()
    w.offices["off_legal_advisor_hm"] = replace(w.offices["off_legal_advisor_hm"], rung="terr_T7", revocation="holder_of_rung")
    assert [o for o, _ in seats_on(w, "terr_T7", "fac_hafenmark")] == ["off_legal_advisor_hm"]


# ---- B22.03 to B22.05 (`27_MB_E`): what an army carries back -- stamina, the loss by kind on the unit row, the men who come back -----------------------
# One hand-built world (the Crown's cohort `c_att` and the Church's `c_def`, one army Record each, one unit `wall` holding the cohort's whole 120), a planted `FieldOutcome` folded through the
# real driver, the effect, the fold and the gate real. `fatigue.carry` is shipped off and `aftermath.recuperation` on (B98.53); each test sets the block it needs on `engine.substrate.troops`,
# the host's reader, as a test sets a fixture. Game state: the `Record.subject_matter`, `Person.body` and the field's input the real fold and builder write and read. Lane: season_loop.

_BANDS = ("Overwhelming", "Success", "Partial", "Failure")
_AA, _AD, _CA, _CD, _AORIGIN, _ATARGET = "fac_valorsmark", "fac_church_of_solmund", "c_att", "c_def", "set_s_001", "set_s_036"


def _aftermath_block(**over):
    """A set `aftermath` block, `recuperation: on`: every share 0.4 at every band (so the draw's band cannot move a count), the terms 0, a window of 3 seasons."""
    from engine.substrate import troops
    block = json.loads(json.dumps(troops.AFTERMATH))
    block.update(recuperation="on", **{"return": "unprompted"}, window=3, terms={k: dict.fromkeys(_BANDS, 0) if k == "fled_rally" else 0 for k in block["terms"]},
                 **{k: dict.fromkeys(_BANDS, 0.4) for k in ("injured_share", "fled_share", "recover_share", "regroup_share")})
    block.update(over)
    return block


def _arms(monkeypatch, *, carry="off", aftermath=None):
    """`carry` as given; `aftermath` the block planted, or by default the CONTROL (`recuperation: off`), since the shipped block is on (B98.53) and a test of the arm off asks for it."""
    from engine.substrate import troops
    monkeypatch.setattr(troops, "FATIGUE", {**troops.FATIGUE, "carry": carry})
    monkeypatch.setattr(troops, "AFTERMATH", _aftermath_block(recuperation="off") if aftermath is None else aftermath)


def _army_world():
    from engine.season.boot.realm import build_realm as plain
    from engine.season.harness import probes as P
    from engine.season.state.carriers import Record
    A = importlib.import_module("modules.mass_battle.armyrecord")      # by name, as `engine/` imports no module at call sites
    w = plain(0)
    SeasonDriver(w)                                   # registers the module entries the composition rows resolve to
    for cid, rung, fac in ((_CA, _AORIGIN, _AA), (_CD, _ATARGET, _AD)):
        P.plant_cohort(w, cid, rung, weight=12)
        w.add_tenure(Tenure(f"t_{cid}_commit", cid, fac, "commit", since=0))
        r = A.raised(A.new(fac), cid, "heavy_infantry", 120)
        rid = "army_a" if cid == _CA else "army_d"
        w.records[rid] = Record(rid, _ATARGET, "army", subject_matter=A.assign(A.form(r, "wall", "heavy_infantry"), "wall", cid, 120))
        w.add_tenure(Tenure(f"t_{rid}_hold", world_q.members(w, fac)[0], rid, "hold", since=0))
    return w


def _army_outcome(att, dfn, *, attacker_out=False, defender_out=False):
    """`att`, `dfn`: `(share left, stamina_left, ended)` of the one part each side names (its cohort); its `fight_loss` is what the share lost."""
    from dataclasses import replace as rep
    from ..queries.inputs import PartOutcome
    out = field_outcome(att[0], dfn[0], attacker_out=attacker_out, defender_out=defender_out)
    mk = lambda cid, t, out_: tuple([PartOutcome(cid, round(SCALE * t[0]), out_, fight_loss=1.0 - t[0], stamina_left=t[1], ended=t[2])])
    return rep(out, attacker=rep(out.attacker, parts=mk(_CA, att, attacker_out)), defender=rep(out.defender, parts=mk(_CD, dfn, defender_out)))


def _army_fold(w, degree, outcome):
    attackers, defenders = world_q.mustered(w, _AORIGIN, _AA), world_q.mustered(w, _ATARGET, _AD)
    assert _CA in attackers and _CD in defenders, "fixture: the planted cohorts are not mustered"
    d = SeasonDriver(w)
    w.step, w.frozen = Step.ENCOUNTER, False
    act = Act(id="m_army", actor="p_npc_036", verb="march", payload={"subject": _ATARGET}, via="off_royal_marshal")
    parties = {"claimants": attackers, "subject_members": defenders, "fielded": ((_CA,), (_CD,))}
    return d._fold(w, mint_token(w, WriteClass.ACTS), act, Resolution(degree, {"parties": parties, "result": outcome}))


def _unit(w, rid):
    return w.records[rid].subject_matter["units"][0]


def _next_field_troops(w):
    """The strength the Crown's army would field at once again: its order of battle's one unit, as `field_input` builds it."""
    from engine.season.seam.wrappers.mass_battle import field_input
    inp = field_input(w, world_q.mustered(w, _AORIGIN, _AA), world_q.mustered(w, _ATARGET, _AD), _ATARGET, factions=(_AA, _AD))
    return inp.orders_of_battle[0].units[0].troops, inp


def test_recuperation_off_is_the_body_loop_unchanged(monkeypatch):
    """B22.04's control: with the arm off a fought army field cuts the cohort's body by its part's share and writes NOTHING on the army row (no `absent`, no `last_field`) -- the loop as it was.
    Falsifier: a row written, or a body cut by anything but the share. Control, the same fold with the arm on, writes both."""
    _arms(monkeypatch)
    w = _army_world()
    before = w.persons[_CA].body
    _army_fold(w, "Lost", _army_outcome((0.5, 0.6, "stood"), (1.0, 1.0, "stood")))
    assert w.persons[_CA].body == max(1, before * round(SCALE * 0.5) // SCALE)
    assert set(_unit(w, "army_a")) == set(_unit(_army_world(), "army_a")) and _unit(w, "army_a")["assigned"] == ((_CA, 120),)
    _arms(monkeypatch, aftermath=_aftermath_block())
    on = _army_world()
    _army_fold(on, "Lost", _army_outcome((0.5, 0.6, "stood"), (1.0, 1.0, "stood")))
    assert _unit(on, "army_a")["absent"] and _unit(on, "army_a")["last_field"][1] == 0.6, "control: the arm on must write the row"


def test_a_loss_is_never_counted_in_both_the_body_and_the_row(monkeypatch):
    """B22.04 gate 2: a unit that lost half its men (fight_loss 0.5, 0.4 of it injured, so 36 dead and 24 injured of 120) holds 120 - 60 = 60 assigned and 24 absent; the cohort's body is cut, for those
    120, by the DEAD share alone (0.3) (and by the whole share for its men who stood beside the army with no row, v19), and the army fields exactly `assigned` again at once. Falsifier: a field that scaled the body by the whole share AND lowered `assigned` would field 60 x 0.5 = 30 (here, planted,
    the old fitness reading: 60 x the body's 0.7 = 42); neither is 60."""
    _arms(monkeypatch, aftermath=_aftermath_block())
    w = _army_world()
    before = w.persons[_CA].body
    free = world_q.free_men(w, _CA, world_q.enrolled_men(w))      # the rest of the cohort, who stood beside the army with no row
    _army_fold(w, "Lost", _army_outcome((0.5, 1.0, "stood"), (1.0, 1.0, "stood")))
    row = _unit(w, "army_a")
    assert dict(row["assigned"]) == {_CA: 60} and row["absent"] == ((_CA, "injured", 24, w.tick),), row
    share = round((120 * (SCALE - round(SCALE * 0.3)) + free * round(SCALE * 0.5)) / (120 + free))
    assert free > 0 and w.persons[_CA].body == max(1, before * share // SCALE), "the body is cut by the dead share of the army's men and the whole share of those beside it"
    troops, _inp = _next_field_troops(w)
    assert troops == 60, f"the army fielded {troops}: the loss was counted in the body as well"
    assert troops != 60 * w.persons[_CA].body / before, "vacuous: the body-scaled reading equals the row's"


def test_a_drawn_field_writes_both_sides_last_field(monkeypatch):
    """B22.04 step 5: on a stalemate `_casualties` is reached and BOTH sides' unit rows hold `last_field` `(this season, the stamina their part ended with)`, as on `Won` and `Lost`; at the shipped
    `fatigue.carry: off` and recuperation off neither row is written (control)."""
    _arms(monkeypatch, carry="on")
    w = _army_world()
    events = _army_fold(w, "Drawn", _army_outcome((0.8, 0.4, "stood"), (0.8, 0.7, "stood")))
    assert ("field.drawn", "Drawn") in [(e.kind, e.degree) for e in events], [e.kind for e in events]
    assert _unit(w, "army_a")["last_field"] == (w.tick, 0.4) and _unit(w, "army_d")["last_field"] == (w.tick, 0.7)
    assert "absent" not in _unit(w, "army_a"), "carry alone writes no loss on the row"
    _arms(monkeypatch)
    off = _army_world()
    _army_fold(off, "Drawn", _army_outcome((0.8, 0.4, "stood"), (0.8, 0.7, "stood")))
    assert "last_field" not in _unit(off, "army_a") and "last_field" not in _unit(off, "army_d")


def test_a_second_field_in_one_lap_is_entered_at_the_stamina_left(monkeypatch):
    """B22.03 gate 6: with `fatigue.carry: on`, the second field's `entry_stamina`, per unit, is the first's `stamina_left` plus one lull's recovery (`fatigue.lull_recover` 30 of `STAMINA_MAX` 100: 0.4 -> 0.7);
    a side whose unit never fought stays at 1.0; a field a season later (`carry_laps` 0) is entered at full. Falsifier: a second battle entered at full stamina. Controls: `carry: off` reads the input's
    default whatever the row holds. (The lap is a driver local the World does not hold; the unit's season is the measure.)"""
    _arms(monkeypatch, carry="on")
    w = _army_world()
    rest_away(w, _CA)                                    # v19: a cohort's men left at home stand beside its army as units of their own; this gate reads the army's one unit
    _army_fold(w, "Drawn", _army_outcome((0.8, 0.4, "stood"), (1.0, 1.0, "stood")))
    _t, inp = _next_field_troops(w)
    assert inp.entry_stamina == ((0.7,), 1.0), inp.entry_stamina
    w.tick += 1
    assert _next_field_troops(w)[1].entry_stamina == (1.0, 1.0), "a field a season on is entered at full"
    w.tick -= 1
    _arms(monkeypatch, carry="off")
    assert _next_field_troops(w)[1].entry_stamina == (1.0, 1.0), "the control: carry off enters every field at full"


# ---- B22.05: the strength a reader sees adds the men who come back, by a keyed draw ------------------------------------------------------------------

def _hurt_world(seed, w=None, *, dead=20, injured=40, fled=30, taken=10):
    """The army world (built once and handed back in: a realm build is the cost) with seed `seed` and the Crown's unit holding the loss `lose` writes, at this season."""
    A = importlib.import_module("modules.mass_battle.armyrecord")      # by name, as `engine/` imports no module at call sites
    w = w if w is not None else _army_world()
    w.world_seed = seed
    rec = w.records["army_a"]
    rec.subject_matter = A.lose(_fresh_army(), "wall", ((_CA, dead, injured, fled, taken),), tick=w.tick)
    return w, rec


def _fresh_army():
    A = importlib.import_module("modules.mass_battle.armyrecord")      # by name, as `engine/` imports no module at call sites
    r = A.raised(A.new(_AA), _CA, "heavy_infantry", 120)
    return A.assign(A.form(r, "wall", "heavy_infantry"), "wall", _CA, 120)


_RETURN = dict(recover_share={"Overwhelming": 1.0, "Success": 0.5, "Partial": 0.25, "Failure": 0.0}, regroup_share={"Overwhelming": 1.0, "Success": 0.5, "Partial": 0.25, "Failure": 0.0})


def test_the_strength_read_twice_at_one_tick_is_one_value(monkeypatch):
    """C3-L11: the strength is computed when read, keyed on (seed, army, loss, season), so two reads at one tick agree and a read changes nothing in the world (`content_hash` equal).
    Falsifier: a read that draws on the world's own stream or stores the draw. Control: a different season is a different draw (the reads differ somewhere in 40 seeds)."""
    _arms(monkeypatch, aftermath=_aftermath_block(**_RETURN))
    seen, w = set(), _army_world()
    for seed in range(40):
        w.tick = 0
        w, rec = _hurt_world(seed, w)
        w.tick += 1
        h = w.content_hash()
        one, two = world_q.army_strength(w, rec, "wall"), world_q.army_strength(w, rec, "wall")
        assert one == two and w.content_hash() == h
        seen.add(one)
    assert len(seen) > 1, "vacuous: the draw never moved"


def test_an_act_after_the_read_writes_the_share_and_the_next_read_adds_nothing_new(monkeypatch):
    """C3-L11's falsifier: an army verb that writes the Record first writes what the read said (the recovered men on `assigned`, the rest still absent), and the read AFTER that write is the Record as
    written -- no man returned twice. Falsifier: a read of the written Record that draws the same seasons on the smaller absent count again. Control: the verb's own command is applied on top (the new unit)."""
    from engine.season.loop.effects_army import _eff_form_unit
    _arms(monkeypatch, aftermath=_aftermath_block(**_RETURN))
    checked, w = 0, _army_world()
    for seed in range(40):
        w.tick = 0
        w, rec = _hurt_world(seed, w)
        w.tick += 2
        read, _gone = world_q.army_read(w, rec)
        holder = world_q.hold_force(w, rec.id).subject
        act = Act(id="a_form", actor=holder, verb="form_unit", payload={"subject": rec.id, "name": "extra", "troop_type": "levy"}, via=None)
        change = _eff_form_unit(w, act)
        change.apply()
        written = rec.subject_matter
        assert [u["name"] for u in written["units"]] == ["wall", "extra"], "the verb's own command was not applied"
        assert written["units"][0] == read["units"][0], "the write-through is the read"
        assert world_q.army_read(w, rec)[0] == written, "a read after the write added something new"
        checked += dict(read["units"][0]["assigned"])[_CA] != 20
    assert checked >= 20, "vacuous: the read returned nobody in most seeds"


def test_a_commander_who_does_nothing_recovers_some_and_not_all(monkeypatch):
    """B22.05 gates 4 and 5 (A-78): with no act on the army, over 200 seeds, the injured of a lost field come back in part (some returned and some not in most seeds, never all in every seed), the fled
    do the same, and the fled still absent when the window closes are struck as DESERTED in some seeds. `return: off` returns nobody. Falsifier: a unit whose every loss returns, or none, at every seed."""
    checked = back_some = not_all = struck = 0
    w = _army_world()
    for seed in range(200):
        _arms(monkeypatch, aftermath=_aftermath_block(window=2, **_RETURN))
        w.tick = 0
        w, rec = _hurt_world(seed, w)
        w.tick += 2
        read, deserted = world_q.army_read(w, rec)
        now = dict(read["units"][0]["assigned"])[_CA]
        checked += 1
        back_some += now > 20
        not_all += now < 90
        struck += bool(deserted)
        assert now <= 90, "more men than the dead and the taken left alive: the dead came back"
        _arms(monkeypatch, aftermath=_aftermath_block(window=2, **{**_RETURN, "return": "off"}))
        assert dict(world_q.army_read(w, rec)[0]["units"][0]["assigned"])[_CA] == 20, "return: off returned somebody"
    assert checked >= 200 and back_some >= 150 and not_all >= 100 and struck > 0, (back_some, not_all, struck)


def test_the_dead_the_captured_and_the_deserted_never_return(monkeypatch):
    """B22.05 gate 4 and the falsifier: men struck as deserted when the window closes are gone from `absent` and from the army, with the strike an Observation on the verb's Event naming the unit and the count; a
    read after the strike returns no one of them, and `restore` refuses a kind the row does not hold (the dead, the captured). Falsifier: a deserter back on the row after the strike."""
    from engine.season.loop.effects_army import _eff_form_unit
    A = importlib.import_module("modules.mass_battle.armyrecord")      # by name, as `engine/` imports no module at call sites
    _arms(monkeypatch, aftermath=_aftermath_block(window=1, **{**_RETURN, "regroup_share": dict.fromkeys(_BANDS, 0.0), "recover_share": dict.fromkeys(_BANDS, 0.0)}))
    w, rec = _hurt_world(3)
    w.tick += 1                                   # the window (1) is closed, nobody came back: injured struck, the fled deserted
    holder = world_q.hold_force(w, rec.id).subject
    change = _eff_form_unit(w, Act(id="a_form", actor=holder, verb="form_unit", payload={"subject": rec.id, "name": "extra", "troop_type": "levy"}, via=None))
    seen = [(o.predicate, o.value) for s in change.subjects for o in s.observed if o.predicate.startswith(world_q.DESERTED_STEM)]      # B22.25: and the army's state stems, each army Event's own
    assert seen == [(f"{world_q.DESERTED_STEM}wall", 30)], seen
    change.apply()
    row = rec.subject_matter["units"][0]
    assert dict(row["assigned"]) == {_CA: 20} and not row.get("absent"), row
    w.tick += 5
    assert world_q.army_strength(w, rec, "wall") == 20, "a struck man came back"
    for kind in ("dead", "taken", "fled"):
        with pytest.raises(ValueError):
            A.restore(rec.subject_matter, "wall", _CA, kind, 1)


def test_a_cohort_at_half_body_fields_half_its_weight_on_both_paths(monkeypatch):
    """B22.33 (BS-5): a cohort fields its weight as fit as its body is, by ONE expression (`mass_battle._fit`), read by the army path (`_order_of_battle`'s `fit`) and by a headcount side
    (`field_input`'s `weights`). Hand-built: the Church's six at `set_s_036` as cohorts of weight 10, one at half body -- its weight in the field is 5 and the other five stay 10 (the headcount
    path); the Crown's army with every cohort at half body fields half its troops (the army path: the realm's `army_fac_valorsmark_0`). CONTROL: at full body, the weights are the weights."""
    from engine.season.data.fixtures import DEFAULT_FIXTURES, REALM_SWEEP
    from engine.season.seam.wrappers import mass_battle as MB
    w = build_realm(0, fixtures=DEFAULT_FIXTURES.sweep(*REALM_SWEEP))               # the shipped arm, `armies_at_build: mustered` (this file's realm is built at `off`)
    side = world_q.mustered(w, "set_s_036", "fac_church_of_solmund")
    _weigh(w, side, 10)
    full = w.fixtures.get("condition_scale")
    inp = MB.field_input(w, world_q.mustered(w, "set_s_014", "fac_valorsmark"), side, "set_s_036", factions=("fac_valorsmark", "fac_church_of_solmund"))
    assert inp.weights[1] == (10,) * len(side), "control: a cohort at full body fields its whole weight"
    w.persons[side[0]].body = full // 2
    inp = MB.field_input(w, world_q.mustered(w, "set_s_014", "fac_valorsmark"), side, "set_s_036", factions=("fac_valorsmark", "fac_church_of_solmund"))
    assert inp.weights[1] == (5.0,) + (10,) * (len(side) - 1), inp.weights[1]
    _arms(monkeypatch)                                                              # the army path reads the body only with recuperation off (on, the loss is on the unit row); a headcount side, above, reads it at the shipped arm
    oob = MB._order_of_battle(w, "fac_valorsmark", sorted(w.persons))
    whole = sum(u.troops for u in oob.units)
    for p in w.persons.values():
        if p.is_cohort:
            p.body = full // 2
    half = sum(u.troops for u in MB._order_of_battle(w, "fac_valorsmark", sorted(w.persons)).units)
    assert whole > 0 and half == whole / 2, (whole, half)


@pytest.mark.parametrize("held", [False, True])
def test_a_sworn_man_in_custody_is_not_a_head_toward_taking_a_town(held):
    """PREMISE-CHECK 2026-12-24 (B22.35: a man in custody musters nowhere): a sworn prisoner of another faction still counted
    for the seat, so one man and a prisoner outnumbered the town's one. CONTROL: free, the same man licenses it."""
    w = _unheld_town_with(1, 1)
    sworn = next(p for p in world_q.members(w, "fac_guilds") if p not in world_q.mustered(w, "set_s_037", CHURCH))
    _brought(w, [sworn], "set_s_037", "t_pc_sworn", "off_king")
    _weigh(w, [sworn], 1 + _TOWNSFOLK)
    w.add_tenure(Tenure("t_pc_oath", sworn, "off_king", "oblige", 0))
    if held:
        w.add_tenure(Tenure("t_pc_cell", sworn, "off_spymaster", world_q.DETAIN_KIND, 0))
    assert (sworn in world_q.seat_people_at(w, "off_king", "set_s_037")) is (not held)
    assert not world_q.occupies(w, "set_s_037", "fac_guilds"), "a man sworn into the King's march makes no occupier of his own house"
    assert occupying_faction(w, "off_king", "set_s_037", unheld=True) == (None if held else CROWN)
    # a territory, which no count guards: the Crown's one man there, a prisoner, occupied it for the King to seize
    w = build_realm(0)
    (man,) = world_q.mustered(w, "set_s_036", CROWN)
    _brought(w, [man], "terr_T9", "t_pc_terr")
    if held:
        w.add_tenure(Tenure("t_pc_cell2", man, "off_confessor", world_q.DETAIN_KIND, 0))
    assert occupying_faction(w, "off_king", "terr_T9") == (None if held else CROWN)

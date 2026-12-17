"""CR-85 (ED-IN-0330/0331) -- COMBAT'S POOL AND OB READ `faculty`, NOT `history`.

The season computes each party's `faculty(w, person, verb)` (`seam/wrappers/sigma.py`, THE ONE POOL READER) in
`seam/wrappers/combat.py::combat_input`, it crosses the seam as `PersonalCombatInput.scores` and `.addends` (B05.57), and the module
(`modules/combat/fight.py`) constructs each `Combatant` with it. Inside the module it is read in exactly two places,
the pool (`core.resolution_pool`, `max(5, faculty + 6)`) and the Ob the opponent rolls against
(`core.ob_from_defender`, `MU_PER_DIE x faculty`, A-71: `sigma_leverage.opposed_ob` at `core.OPPOSITION_RATE`); the five sigma reads of `history` are deleted.
[ASSUMPTION; medium; Jordan to correct; revert: delete the design file; history stays] -- built on
`proposals/2026-11-05-cr85-histories-hooks-and-combat-input.md` as written, which is UNRATIFIED (ED-IN-0349 was
withdrawn by ED-IN-0351).

  FALSIFIER: every roll a seeded season's fights make reads (8, 0.8) -- no verb names a combat key, so `faculty` is
  `pool_default` 2 and the module reads pool `max(5, 2 + 6)` against Ob `MU_PER_DIE x 2` (0.8).
  PLANTED: a party holding the combat key at 5 (a test-local `VERB_CAPABILITY` row, no roster row) rolls pool 11 and
  his opponent rolls against Ob 2.0 (`MU_PER_DIE x 5`).
  MUTATION (executed, not by hand): the seam's read dropped (`scores` and `addends` left empty, the module default 3) reproduces
  (9, 1.2), and the falsifier's check goes red.
  CONTROL: the realm hashes are `_realm_goldens.py`'s.
  ⚠ `build_realm(0)` forms no fight in one season since CR-87, so the falsifier reads seeds 1 and 2.
"""
from __future__ import annotations

import importlib
from engine.dice_engine import draw
from engine.dice_engine.dice_engine import MU_PER_DIE
from collections import Counter

import pytest


from ..boot.realm import build_realm
from ..harness.populated import run
from ..seam.wrappers import combat as C
from ..seam.wrappers import pool, sigma
from ._fresh_process import entry_target

import pytest

pytestmark = pytest.mark.notice_off      # R07.fi B98.18: `notice_arm` ships `on`; this file reads what a bystander deposits


# ⚠ A FIXTURE, NOT A MODULE-LEVEL `skipif(C.engine() is None)` (`test_combat_band_edges.py`'s precedent):
# `test_importing_every_engine_module_pulls_in_no_subsystem` imports this module, and `C.engine()` at import loads
# the combat engine. The engine is loaded when a test RUNS.
@pytest.fixture(autouse=True)
def _engine_available():
    if C.engine() is None:
        pytest.fail("personal_combat engine unavailable")

@pytest.fixture(autouse=True)
def _no_season_stock_report(monkeypatch):
    """`stock_report` is `crossing` here (the control; B12c.34 shipped `season`, whose `stores:grain` claim deposits at MATTER and moves what this file counts)."""
    from engine.season.data.fixtures import DEFAULT_FIXTURES as _DF
    monkeypatch.setitem(_DF._v, "stock_report", "crossing")


_KEY = "cr85_test_arms"   # a test-local capability key: no roster row is added
_ARMS = "arms"             # the roster key BA1.01 authors scores on


def _spy(monkeypatch) -> Counter:
    """Count every `(pool, ob)` the engine's `core.resolve` is called with by the fight's own rolls (B15.07's mortal-wound draw, which rolls on
    the same owner after the scene, is not one of them)."""
    # by name, inside the function: `test_importing_every_engine_module_pulls_in_no_subsystem` fails on a module-scope import and the ratchet counts a written one
    core, fight, wrapper = (importlib.import_module(f"modules.combat.{n}") for n in ("core", "fight", "wrapper"))
    seen, real, real_mortal, real_yield, inside = Counter(), core.resolve, fight.mortal_wound, wrapper._yield_roll, [False]

    def spy(pool, net_sigma, rng, ob):
        if not inside[0]:
            seen[(pool, ob)] += 1
        return real(pool, net_sigma, rng, ob)

    def mortal(*a):
        inside[0] = True
        try:
            return real_mortal(*a)
        finally:
            inside[0] = False
    monkeypatch.setattr(core, "resolve", spy)
    def yielded(*a, **k):
        was, inside[0] = inside[0], True
        try:
            return real_yield(*a, **k)
        finally:
            inside[0] = was
    monkeypatch.setattr(fight, "mortal_wound", mortal)
    monkeypatch.setattr(wrapper, "_yield_roll", yielded)
    return seen


def _season_rolls(monkeypatch, seed) -> tuple:
    seen = _spy(monkeypatch)
    w = build_realm(seed)
    run(1, seed, w=w)
    return seen, w.content_hash()


# RE-PICKED AT THE B11 MERGE WITH MAIN, seed 1 -> 4: at seed 1 no untrained-against-untrained roll occurs in the merged tree's season (`{(8, 2.0): 1368, (11, 0.8): 1443}`), so the first half of
# the assertion below, the one that observes the untrained reading, fails; of seeds 1 to 4 (`PYTHONHASHSEED=0`, one season) 2 and 4 hold both halves (3 reads pools outside the allowed set).
# RE-PICKED AT B43.99, seeds [2, 4] -> [0, 2], and the authored half moved out of the season sample. B43.01 (a seat buys no scene: one-season realm acts 457 -> 348)
# stopped every authored `arms` holder from rolling in a one-season season: seed 2 held at c32f7d2 and reads only untrained `{(8, 0.8): 4311}` from b8bb8dd; seed 4 read
# `{(8, 0.8): 2562}` from c32f7d2 (B43.04 (c)) and reads no roll from b8bb8dd. Seeds 1..120 at one season, this test's own body (`PYTHONHASHSEED=0`, run once, not kept):
# none holds both halves (22, 32 and 73 roll for an authored holder with no untrained pair). Seeds 0..7 that hold the first half: 0, 2 and 7; 0 and 2 are taken. The
# authored holder's reading above 8 is observed by the planted test below (a held key reads pool 11) and, on the post-season world, by `test_cp_t03_04_arms`.
# [ASSUMPTION; medium; Jordan to correct; revert: restore `any(pool > 8 ...)` below and seeds [2, 4] once a season again samples an authored holder's roll.]
# RE-PICKED AT B25, seeds [0, 2] -> [9, 2]: B25.04 (`oblige` a draw against the seat) and B25.06 (`utter` against the room) moved the season, and at seed 0 no roll is read (`{}`). THE SWEEP, this test's own body,
# seeds 0 to 16, `PYTHONHASHSEED=0`, run once and not kept: it holds at 2, 9, 10 and 15 (no roll is read at the others); 2 is kept and the first new one, 9, replaces 0. A selected-seed existence claim, not a rate.
# [ASSUMPTION; medium; Jordan to correct; revert: seed 0, with B25.04 and B25.06 undone.]
# RE-PICKED AT R04.c5 (B28.06's drawn challenge moved the season), seeds [9, 2] -> [15, 2]: at seed 9 no roll is read (`{}`); seeds 10 and 15 (the earlier sweep's other holders) scanned once and not kept: 15 holds, 10 does not. A selected-seed existence claim, not a rate. [ASSUMPTION; medium; Jordan to correct]
# RE-PICKED AT R04.c6/2, seeds [9, 2] -> [0, 2]: the shipped cohort rows, the spell and arrival reports moved the season, and at seed 9 no roll is read (`{}`). THE SWEEP, this test's own
# body, seeds 0 to 17, `PYTHONHASHSEED=0`, run once and not kept: it holds at 0, 1, 2, 4, 5, 10 and 17 (no roll, or one outside the untrained reading, at the others); 2 is kept and the first
# new one, 0, replaces 9. A selected-seed existence claim, not a rate.
# [ASSUMPTION; medium; Jordan to correct; revert: seed 9, with R04.c6/2's content undone.]
# AT THE R04.c5 MERGE WITH MAIN (both re-picks above, one tree): THE SWEEP, this test's own body, seeds 0 to 17, `PYTHONHASHSEED=0`, run once and not kept, holds at 0, 1, 2, 3, 11, 15
# and 17; main's [0, 2] holds under the merged tree and is kept. A selected-seed existence claim, not a rate.
@pytest.mark.parametrize("seed", [0, 2])
def test_falsifier_every_season_roll_reads_pool_8_against_ob_1_unless_an_authored_holder_is_party(seed, monkeypatch):
    """BA1.99 re-point (was: every roll reads pool 8 against Ob 1.0). On the world with no attribute seated (B11 lane A's persons-hold-scores
    at its revert: a drawn sheet moves a pool and an Ob by itself, and the falsifier is about the seam's read, not the sheets), a roll reads
    pool 8 against Ob `MU_PER_DIE x 2` (0.8, B15.03) unless a party holds a key above the untrained score; BA1.01 authors `arms` on 11 persons (3 or 5), so such rolls
    exist and each reads `pool_of(attacker's score)` against `opposed_ob(defender's score)` for a score the build seats or one `_grown` raises
    by one -- no other pool or Ob is read. The season sample observes the untrained reading (8, `MU_PER_DIE x 2`) for the persons who author
    nothing; a pool above 8 for an authored holder is observed by the planted test below (B43.99: no one-season season samples one any more). The realm's hash is `_realm_goldens.py`'s."""
    from engine.dice_engine.sigma_leverage import opposed_ob, pool_of
    from ..seam.wrappers.pool import FIGHT_DICE_SITE, pool_pair, untrained
    from .test_b11a_scores_and_obstacle import revert_b11a_scores
    revert_b11a_scores(monkeypatch)
    w0 = build_realm(seed)
    authored = {p.capability[_ARMS] for p in w0.persons.values() if _ARMS in (p.capability or {})}
    assert authored == {3, 5}, authored                       # the BA1.01 `arms` scores, read off the build (setup: the world has holders)
    pool_add, pool_floor = pool_pair(w0.fixtures, FIGHT_DICE_SITE)
    scores = {untrained(w0.fixtures)} | authored | {v + 1 for v in authored}
    allowed = {(pool_of(a, 0, pool_add, pool_floor), opposed_ob(b, MU_PER_DIE)) for a in scores for b in scores}    # the module's own rate (A-71, B15.03)
    seen, _ = _season_rolls(monkeypatch, seed)
    assert set(seen) <= allowed, sorted(set(seen) - allowed)
    assert (8, MU_PER_DIE * 2) in seen, dict(seen)


def test_planted_a_party_holding_the_combat_key_at_5_rolls_11_and_is_attacked_at_ob_2_5(monkeypatch):
    """A test-local `VERB_CAPABILITY` row names `fight`'s key; one party holds it at 5, the other none (the fallback,
    `pool_default` 2). His rolls are pool 11 against his opponent's Ob 0.8; his opponent's are pool 8 against 2.0."""
    monkeypatch.setattr(pool, "VERB_CAPABILITY", {**pool.VERB_CAPABILITY, "fight": _KEY})
    w = build_realm(1)
    a, b = sorted(w.persons)[:2]
    w.persons[a].capability = {**(w.persons[a].capability or {}), _KEY: 5}
    assert _KEY not in (w.persons[b].capability or {})
    inp = C.combat_input(w, [a, b], "fight")
    assert inp.scores == (5, 2) and inp.addends == (0, 0), (inp.scores, inp.addends)
    mod, attr = entry_target("the body")[1].split(":", 1)
    entry = getattr(importlib.import_module(mod), attr)
    seen = _spy(monkeypatch)
    checked = 0
    for s in range(6):
        entry(inp, draw.seeded(draw.H2("test_cr85_faculty_replaces_history", s)))
        checked += 1
    assert set(seen) == {(11, MU_PER_DIE * 2), (8, MU_PER_DIE * 5)}, dict(seen)
    assert checked == 6


def test_the_record_carries_the_opposition_rate_to_the_module():
    """B05.58 (29-2): a hand-built `PersonalCombatInput` with `opposition_rate=0.5` and skill scores (2, 3) is fought at Ob
    `0.5 x` the struck party's score (the control's half-score, which is not the module's own rate), `{1.0, 1.5}`; with `None` (the module's own constant, `MU_PER_DIE`, 0.4) at `{0.8, 1.2}`."""
    from ..queries.inputs import PersonalCombatInput
    mod, attr = entry_target("the body")[1].split(":", 1)
    entry = getattr(importlib.import_module(mod), attr)

    def obs(rate) -> set:
        inp = PersonalCombatInput(claimants=("a", "b"), ends=(5, 5), wound_quantities=(), scores=(2, 3), opposition_rate=rate)
        seen, checked = set(), 0
        for s in range(8):
            for ev in entry(inp, draw.seeded(draw.H2("test_cr85_faculty_replaces_history", s))).trace:
                if "ob" in ev:
                    seen.add(round(ev["ob"], 9))
                    checked += 1
        assert checked >= 1, checked
        return seen

    assert obs(0.5) == {1.0, 1.5}
    assert obs(None) == {MU_PER_DIE * 2, round(MU_PER_DIE * 3, 9)} == {0.8, 1.2}

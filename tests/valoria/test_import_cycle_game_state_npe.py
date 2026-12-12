"""
NOTE (plan position `29b`, 2026-10-01): `engine/autoload/game_state.py` is deleted, and with it the
`game_state <-> npe` cycle this file was named for; that test (`test_game_state_npe_cycle_is_gone`) is
retired (its source is in git at `5c5d8ec6`). What remains is the cycle CENSUS below, which still reads the whole tree.
`engine/substrate/canon_buckets.py`, named below as where `canonical_accord` moved, is itself deleted
(plan position `29d-ii`, 2026-10-01; its source is in git at `fd321c81`): the paragraph below is history.

OI-52a cycle-gone regression (ED-IN-0097,
audit/2026-07-29-code-shape-open-items/01_orchestration_plan_v1.md §3 Wave 4 item 2).

Loads skills/valoria-vector-audit/scripts/structure_audit.py the SAME way
engine/tests/test_pipeline_reach.py and tests/valoria/test_retired_tree_apparatus.py do
(importlib.util, since scripts/ is not a package) — reused, not re-implemented — and runs the
REAL cycle detection (tarjan_scc + _cycles) over the REAL repo tree.

Deliberately a NEW file rather than an addition to tests/valoria/test_structure_audit.py: this
wave's join lane (a parallel, file-disjoint worktree) owns structure_audit.py itself and its
existing test file this same wave (the __main__-guard predicate consolidation), so this test only
READS structure_audit.py's already-existing graph functions and does not touch either file.

Before this fix: `engine.autoload.game_state ↔ systems.world.sim.npe` was a 2-node cycle
(game_state.py:370 lazily imports npe.NPC; npe.py:184 lazily imported
game_state.canonical_accord) — both edges lazy, so no runtime import-time deadlock, but
structure_audit's AST-only g_code graph does not distinguish lazy from eager imports, so it
counted as a real cycle. canonical_accord moved to engine/substrate/canon_buckets.py (a no-deps
leaf both modules import at top level now), which deletes the npe -> game_state edge outright.

Two other cycle families are OUT OF SCOPE and must NOT move:
  - the 9-module systems.social_contest.sim.contest.* cycle (documented intentional-during-rebuild; retired with the SC05 kernel, B24.33)
  - the 2 mass-battle cycles (systems.mass_battle.sim.massbattle <-> .units;
    the 5-module systems.mass_battle.sim.* cycle) — routed to the MB session's own plan
"""
import importlib.util
import os
from . import _structure_audit  # noqa: E402  the single owner of the loader

_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
_SCRIPT = os.path.join(_ROOT, 'skills', 'valoria-vector-audit', 'scripts', 'structure_audit.py')




def _real_cycles():
    sa = _structure_audit.load()
    root = sa.Path(_ROOT)
    modules = sa.collect_py_modules(root)
    g_code, parse_errors = sa.build_g_code(root, modules)
    assert not parse_errors, f"structure_audit failed to parse: {parse_errors}"
    scc = sa.tarjan_scc(g_code)
    return sa._cycles(scc, g_code)


def test_exactly_four_cycles_remain_and_they_are_the_expected_families():
    """FOUR since B34.04 declared the play-surface runner's cycle (the last entry below); it was THREE since the SC05 kernel retired (B24.33: the `systems.social_contest.sim.contest` cycle died with its files; the
    count had been FOUR), and THREE before that since step 8 of the decomposition (ED-IN-0203; renamed from `..._four_...`), and the
    drop is a DISSOLUTION, not a fix reached for here. `engine.season.combat_seam` <->
    `engine.season.shape` is GONE: step 8 moved `body_band_penalty` (already in `decision.py`
    since step 7) into `combat_seam.py`'s own module-level imports and re-pointed its
    `S.H(...)` call to `.state.ids.H` directly, in the same change that carved `contest_subsystem`
    .. `contest` out of `shape.py` into `engine/season/seam.py`. The two deferred
    `from . import shape as S` imports (`combat_seam.py:122,137` at the time) were the cycle's
    only two edges; `combat_seam.py` names neither `shape` nor `seam` any more.

    ⚠ THE CLAIM THAT THAT CYCLE PRE-EXISTED IS HISTORICAL AND STAYS, because the value of THIS
    count is that a RISE means a real regression, and the history explains why the count ever hit
    four. Run against the tree at `2f13271` — the commit immediately before the `engine/season/`
    decomposition — this file's own `_real_cycles()` returned **2 cycles and ZERO season cycles**,
    while `combat_seam.py` already carried `import shape as S` and `shape.py` already carried
    `import combat_seam` at what was then `:6741`. The relationships were identical; the SPELLING
    was a bare name, which `_resolve_internal` cannot bind to an internal module, so the edge was
    dropped. The decomposition converted every intra-package import to a relative one, and TWO
    edges appeared where the detector had previously seen none. **A deferred or bare-named import
    hides a cycle from an instrument; it does not remove it** (`CLAUDE.md` §3 says the same thing
    about the interpreter, one level down). Step 8 is the first of the two to close for real,
    by construction — not by the detector going blind again.

    The two season cycles (this one and the play-surface runner's, below) are SHRINK-ONLY, on the `PATH_SEAM_ALLOWED` discipline: each
    carries its reason and the point at which it goes, and removing it means deleting its entry in
    the same commit.

      * `engine.season.harness.exercises` <-> `engine.season.harness.run_cases` — **NOT A RUNTIME
        CYCLE AT ALL, and this entry exists to say so rather than to excuse it.** `run_cases`
        imports `exercises` at module level; the return edge is one import inside
        `exercises.py`'s `if __name__ == "__main__":` block, which cannot execute while anything
        is importing it. `build_g_code` walks the whole AST, and the `__main__`-guard predicate
        this repository already single-owns (`ci_common.has_main_guard`, OI-52a) is used only for
        orphan/CLI classification, never for edge construction. ⚠ **That is a real available
        consolidation and it is NOT taken here**: measured 2026-09-07, TEN modules repo-wide carry
        `__main__`-guarded imports (`engine.season.harness.{exercises,report}`, five under
        `combat_engine_v1`, two under `mass_battle.sim`, `tools.compliance_check`), so the rule
        change would move edges — and possibly orphan/CLI verdicts — well outside this lane. It
        belongs in its own change, with its own before/after.

    THE ORIGINAL NOTE, unchanged — the mass-battle port deleted one cycle before any of this, which
    is worth stating as a result.

    Through 2026-08-23 there were three: the social_contest family, the canon mass-battle family,
    and `systems.mass_battle.sim.massbattle <-> systems.mass_battle.sim.units`. That third one was
    the OLD engine's late-binding twin — `units.py` reached back into `massbattle.py`'s namespace
    for constants and helpers, and `massbattle.py` re-exported the dataclasses `units.py` defined.
    Jordan's port replaced both files: `units.py` is gone, and `massbattle.py` is now a thin
    strategic adapter that imports the canon engine one way and is imported by nothing. The cycle
    had nowhere left to close.

    Recorded here rather than silently re-pinned, because a cycle count going DOWN is the kind of
    result this repository usually only claims in prose.
    """
    cycles = _real_cycles()
    assert len(cycles) == 3, (
        f"expected exactly 3 remaining cycles (the declared battle_loop one + the two declared "
        f"engine.season ones), got {len(cycles)}: {cycles}"
    )

    def _matches(cyc, prefix):
        return all(m.startswith(prefix) for m in cyc)

    # The canon MB family moved whole with `massbattle.py`'s import closure to `modules/mass_battle/` at
    # plan position `31c`; its prefix is the package's.
    # B10-12 / CP-T04-03 (ED-1043's trigger) added a second, declared MB cycle, matched by its EXACT member set:
    # `run_battle` moved verbatim out of `orchestration.py` into `battle_loop.py`, and it reads orchestration's ~40
    # module globals by a function-local import at call time (so tests that `monkeypatch.setattr(orchestration, ...)`
    # still reach it); `orchestration` re-exports `run_battle` from `battle_loop`. SHRINK-ONLY, on the same discipline
    # as the harness entry below: it goes when those globals move to a leaf `run_battle` imports one way, and its
    # entry is deleted in that commit. ⚠ A function-local import hides nothing from `build_g_code`, which walks the
    # whole AST: the instrument sees it, as it should.
    battle_loop = [c for c in cycles
                   if set(c) == {'modules.mass_battle.battle_loop', 'modules.mass_battle.orchestration'}]
    mb_canon = [c for c in cycles if _matches(c, 'modules.mass_battle') and c not in battle_loop]
    # The first of two declared season cycles (the runner's is below), matched by its EXACT member set rather than by a
    # prefix. A prefix match would silently absorb a THIRD season cycle a later carving step
    # introduces, which is the one thing this count exists to catch.
    harness_main = [c for c in cycles
                    if set(c) == {'engine.season.harness.exercises',
                                  'engine.season.harness.run_cases'}]
    # B34.04's runner (`play_surface.transcript`, `faction_line` and `main`, the one command that plays every scenario) reaches `scenarios.run` and
    # `governance_spine._top_rung` by FUNCTION-LOCAL import, and `scenarios._play` reaches `aperture` by `from . import aperture`, while `scenarios` and
    # `governance_spine` import the printers `play_surface` owns (`deliberation_lines`, `dispatching_chooser`, `board`, ...): a cycle the
    # instrument sees (`build_g_code` walks the whole AST) and no `__main__` edge, matched by its EXACT member set (`aperture`, `governance_spine`,
    # `play_surface`, `scenarios`) and SHRINK-ONLY on the same discipline. It goes when the runner moves to a module no printer-importer imports (its
    # entry is deleted in that commit); the plan fixes the runner's home at `play_surface.py`, so it is declared, not hidden.
    # THE EXIT: move `board`, `carry_on`, `creation_lines`, `deliberation_lines`, `dispatching_chooser`, `has_continuation` out of play_surface.py into a leaf both
    # `scenarios` and `governance_spine` import, deleting this entry in that commit.
    # B12c.29 (`IS-B3-SE-01`) adds `engine.season.harness.valley` to the member set: `scenarios` registers the `valley` row from `valley`'s `build`/`ending`/`KINDS`, and `valley.run`
    # IS `scenarios.run` (one loop, its own deleted), reached by a function-local import: one edge each way, the registry and its entry. Same exit, same entry: it leaves the set
    # when the runner leaves, and the entry still names every member.
    # B20.11 adds `engine.season.harness.field_scene` the same way: `scenarios` registers the `field` row from `field_scene`'s `build`/`seat`/`field_ending`/`FIELD_KINDS`, and
    # `field_scene.play` is a client of `scenarios.run`, reached by a function-local import. Same exit, same entry.
    harness_runner = [c for c in cycles
                      if set(c) == {'engine.season.harness.aperture', 'engine.season.harness.field_scene', 'engine.season.harness.governance_spine',
                                    'engine.season.harness.play_surface', 'engine.season.harness.scenarios',
                                    'engine.season.harness.valley'}]
    # The massbattle<->units family is DELETED, not merely absent — asserted so a future edit that
    # reintroduces it fails here rather than quietly restoring a cycle the port removed.
    reintroduced = [c for c in cycles
                    if set(c) == {'systems.mass_battle.sim.massbattle', 'systems.mass_battle.sim.units'}]
    assert not reintroduced, (
        f"the massbattle<->units cycle is back: {reintroduced}. It died with the 2026-08-24 port "
        f"(units.py deleted, massbattle.py reduced to a strategic adapter). Reintroducing it means "
        f"the adapter has grown a late-binding twin again.")

    checked = 0
    for family_name, family in (
        ('modules.mass_battle battle_loop <-> orchestration', battle_loop),
        ('engine.season harness __main__ edge', harness_main),
        ('engine.season harness runner edge (B34.04)', harness_runner),
    ):
        checked += 1
        assert len(family) == 1, f"{family_name}: expected exactly one cycle, found {family}"
    # assert-that-asserted (CLAUDE.md §0.1 point 2): confirm every named family was actually
    # looked up, not skipped by an early return.
    assert checked == 3
    # The canon MB family (geometry <-> units, through `_oriented_abs_map`'s function-local import) DIED when contact stopped snapping
    # positions to cell ids (the grid is nominal: B19 close, PR #659): SHRINK-ONLY, so its entry is deleted here and its return is a failure.
    assert not mb_canon, f"the canon MB import cycle is back: {mb_canon}"

    # No family is a partial/renamed match of another — the union covers every cycle found, so a
    # fourth cycle cannot hide behind a family that matched two.
    accounted = battle_loop + harness_main + harness_runner
    assert len(accounted) == len(cycles) == 3

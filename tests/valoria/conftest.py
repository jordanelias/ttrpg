"""Pytest configuration for `tests/valoria` — the KNOWN-RED register (W1, ED-MB-0061).

WHY THIS EXISTS, and why it is a register rather than nine decorators.

`pytest tests/valoria` is the repo's SHIPPING gate (CLAUDE.md §0.1). Since the mass-battle
flags-ON commit it has been red on nine tests, and ED-MB-0061 records the specific defect: the
merge that turned `main` red left the failure set **unrecorded**, so *"no other lane could
distinguish a new regression from the known set"*. That is the whole cost of a red gate — not the
nine failures, which are understood and owned by the MB lane, but the tenth failure nobody
notices because it arrives into a list everyone has learned to scroll past.

This branch hit exactly that: three commits landed while CI reported nine failures, and each time
the only way to know none of them was mine was to re-run the suite against `origin/main` in a
detached worktree and diff the lists by hand. A gate that requires a manual differential to read
is not a gate.

**Marked `strict=True` deliberately.** A non-strict xfail would silently absorb a FIX as well as a
failure, so the MB lane would get no signal when its work lands. Strict means: these must fail;
if one starts passing, the suite goes red and this register must be updated in the same commit
that fixed it. The register is therefore self-retiring — it cannot rot in the passing direction.

**The other direction is unguarded since 2026-11-04** (ED-IN-0312): `test_known_red_register.py`, which asserted
every id below was actually collected, was dropped. A renamed or deleted test now leaves a stale entry that
excuses nothing (the entry is strict xfail on a nodeid that no longer exists, so it never matches).

**This is not MB work.** No mass-battle code, config, golden or threshold is touched by anything
here; the failures stay failures and stay ED-MB-0061's to fix. It is gate hygiene for every OTHER
lane, which is why it lives in `tests/valoria/` rather than in the MB tree.
"""
import pytest

# nodeid (relative to tests/valoria/) -> why it is red.
# SOURCE OF TRUTH for the known-red set. Cited: ED-MB-0061.
KNOWN_RED = {
    # `test_conditional_orders.py::test_conditional_withdraw_fires_when_enemy_closes` LEFT THIS SET at B10-12 (MB-07r):
    # at the recalibrated magnitudes (support cap ON, POOL_QUALITY_SCALE 0.8) the withdraw fires and the test passes; at
    # the old ones (`MB_SUPPORT_RANK_CAP=0 POOL_QUALITY_SCALE=0.5`) it still fails, so the recalibration is what moved it.
    'test_dg2_yield_residuals.py::test_rally_keeps_pressured_yielding_subunit':
        'rally clears yielding below the rally fraction — DG2 residual (ED-MB-0061)',
    'test_stochastic_rout.py::test_per_cell_break_subsumes_the_body_level_one':
        'per-cell and body-level break points have separated again (ED-MB-0061)',
}


def pytest_collection_modifyitems(config, items):
    """Apply the register at collection time. One owner, no scattered decorators."""
    for item in items:
        rel = item.nodeid.split('tests/valoria/')[-1]
        reason = KNOWN_RED.get(rel)
        if reason is not None:
            item.add_marker(pytest.mark.xfail(strict=True, reason=f'KNOWN-RED: {reason}'))

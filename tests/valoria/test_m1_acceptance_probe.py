import pytest
"""Behaviour pins for the S2 acceptance-oracle probe rows (return_to_game_queue.yaml S2,
ED-IN-0112, tools/m1_acceptance.py).

WHAT THESE TESTS ARE FOR. Before S2, `row_determinism` was
unconditionally `blocked` — the module docstring said the "headless season run" that would
unblock them "does not exist". S2 pointed both rows at the old campaign driver's `run_campaign`,
which already existed (the driver was since deleted at plan position `28-iii`).

⚠ **RE-POINTED 2026-09-13 AT `engine/season/`, THE HEAD.** the campaign driver was a superseded prototype
(Jordan, 2026-09-07: *"engine/season/ IS THE HEAD"*), so for six days this gate certified a model
the repository had already replaced. These tests move with it: what they pin is unchanged in
KIND — the rows are genuinely `measured`, and reproducible under a fixed seed — and changed in
SUBJECT, from `CampaignResult` fields to the head's `World.content_hash()`.

These tests pin that the two rows are genuinely `measured` (not merely
returning a plausible-looking dict), and that the measurement is REPRODUCIBLE under the tool's
own fixed probe seed — CLAUDE.md §0.1 point 4 ("a number without a control is not a
measurement"): the control here is running the SAME seed twice and requiring the SAME answer,
which is exactly what `row_determinism` itself measures.
"""
import os
import sys

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
TOOLS = os.path.join(REPO_ROOT, 'tools')
sys.path.insert(0, TOOLS)
sys.path.insert(0, REPO_ROOT)

import m1_acceptance as m1  # noqa: E402


def _case_engine_probe_import_succeeded():
    """Falsifier for every test below: if the head's harness failed to import, both rows would
    silently read as `blocked` again (a real green from a real run vs. a defensive fallback
    are otherwise indistinguishable from the outside) -- this asserts the live path was taken."""
    assert m1._headless is not None, (
        f'engine.season harness import failed: {m1._ENGINE_IMPORT_ERROR!r} -- rows 1-2 fell back '
        f'to blocked; the tests below would be validating the fallback, not the measurement'
    )


def _case_the_probe_runs_the_head_and_not_the_superseded_prototype():
    """THE POINT OF THE 2026-09-13 RE-POINT, ASSERTED RATHER THAN TRUSTED TO A COMMENT.

    The old campaign driver was a superseded prototype; `engine/season/` is the head. A gate
    aimed at the wrong tree does not report nothing — it answers the milestone question
    incorrectly, in the direction that looks like progress, which is how this survived six days.
    So the import is asserted by MODULE PATH, which cannot be satisfied by a comment."""
    assert m1._headless.__name__.startswith('engine.season.'), m1._headless.__name__


def test_the_probe_imports_the_head():
    """The acceptance probe imports the season head's harness."""
    failures = []
    try:
        _case_engine_probe_import_succeeded()
    except (AssertionError, pytest.fail.Exception) as e:
        failures.append(("engine_probe_import_succeeded", str(e)))
    try:
        _case_the_probe_runs_the_head_and_not_the_superseded_prototype()
    except (AssertionError, pytest.fail.Exception) as e:
        failures.append(("the_probe_runs_the_head_and_not_the_superseded_prototype", str(e)))
    assert not failures, failures


def test_determinism_row_is_measured_and_passes():
    row = m1.row_determinism()
    assert row['state'] == 'measured', row
    assert row['unblocked_by'] is None
    # The whole point of the row: identical seed -> identical KeyLog.content_hash().
    assert row['passes'] is True, row['detail']
    # Falsifier for a vacuous pass (both sides empty would satisfy h1 == h2 too):
    assert row['value'] != '(empty)', row['detail']
    assert '<empty>' not in row['detail'], row['detail']


def test_probe_season_hash_matches_across_independent_helper_calls():
    """Exercises _run_probe_season directly (row_determinism already does this internally;
    this pins the primitive it composes on, per CLAUDE.md §8 -- compose on one owner, and
    test that owner directly rather than only through one caller)."""
    r1 = m1._run_probe_season(m1.M1_PROBE_SEED)
    r2 = m1._run_probe_season(m1.M1_PROBE_SEED)
    assert r1.content_hash == r2.content_hash
    assert r1.content_hash != ''


def test_a_different_seed_can_diverge_from_the_probe_seed():
    """Falsifier for 'the hash is a constant string regardless of input' -- content_hash()
    must actually be sensitive to the campaign, not a fixed value the row would trivially
    match against itself no matter what ran."""
    fixed = m1._run_probe_season(m1.M1_PROBE_SEED)
    other = m1._run_probe_season(m1.M1_PROBE_SEED + 1)
    # An empty season has nothing to hash, so it could never show the hash is keyed on what
    # ran: require events first, then the inequality, with no escape hatch.
    assert fixed.events > 0, 'the probe season produced no Events: nothing for the hash to be keyed on'
    assert (fixed.content_hash, fixed.events) != (other.content_hash, other.events), (
        'two different seeds produced identical (hash, events) -- content_hash() is not '
        'actually sensitive to what the season did, which would make row_determinism vacuous'
    )


@pytest.mark.stretches(1)
def test_collect_reports_every_row_measured_or_partial():
    """The step's own gate (return_to_game_queue.yaml S2 `observable`): the report runs its every row, the invariant sweep over the headless seeds and the built realm included."""
    result = m1.collect()
    non_blocked = [r['row'] for r in result['rows'] if r['state'] in ('measured', 'partial')]
    assert len(non_blocked) >= 3, (non_blocked, [r['row'] for r in result['rows']])


def test_check_exit_code_tracks_a_real_measured_failure(monkeypatch):
    """--check's exit code must be DERIVED from collect()['failed'], never a constant -- the S2 gate's 'exit code is now meaningful' claim: over one measured row (the real
    determinism row) that passes it is 0, and over the same row failing it is 1."""
    row = m1.row_determinism()
    assert row['state'] == 'measured', row
    for passes in (True, False):
        monkeypatch.setattr(m1, 'ROWS', [lambda passes=passes: {**row, 'passes': passes}])
        assert m1.collect()['failed'] == (0 if passes else 1)
        assert m1.main(['--check']) == (0 if passes else 1), passes

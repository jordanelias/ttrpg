import pytest
"""The ethical-axis set has ONE owner, and this fails if a second one appears.

WHY THIS GUARD EARNS ITS EXISTENCE (CLAUDE.md §0.1 pt 5, the load-bearing predicate). The artifact
it protects is game code: `engine/season/decision/choose.py` sums a candidate's score over this set
once per deliberation. The SECOND reader was `engine/substrate/keys.py`, whose invariant 6 rejected
any Key naming an axis outside it — and both were reading their own literal.

THE DEFECT IT CLOSES, MEASURED RATHER THAN FEARED (2026-09-14, ED-IN-0230). `keys.py::AXES` was a
tuple literal and `engine/season/rosters.yaml: conviction_axes` was a `values:` list, and NOTHING
compared them — while that roster's own note asserted that *"the engine substrate already
single-owns this tuple, so a fifth axis or a rename is one edit there and a loader refusal here
rather than two rosters drifting apart."* AST sweep of the whole tree: **exactly one module imports
`AXES`, and it is `engine/substrate/__init__.py` re-exporting it.** Nothing under `engine/season/`
read it. Both arms were run:

  * a fifth axis in `keys.py` alone -> the season engine goes on scoring over four, in silence;
  * a fifth axis in the roster alone -> the season engine scores over five while `keys.py`
    invariant 6 rejects every Key that names it.

Two failures in opposite directions, neither side able to observe the other. That is §0.1 pt 5's
signature exactly — each literal was correct when written and stopped being correct because the
other changed — and it is the same defect, one level up, that put the 13 Convictions in the
registry in 2026-08-24 after nine-vs-eight-vs-thirteen silently disabled a ratified mechanic.

So: one owner (`references/descriptor_registry.yaml: axis_roster`), one exporter
(`tools/export_descriptors.py`), one leaf reader (`engine.substrate.descriptors`), every consumer
reads the leaf — and this fails on recurrence.

A NOTE ASSERTING A GUARD THAT IS NOT THERE IS WORSE THAN NO NOTE, because it is trusted. That is
what `test_the_roster_row_points_at_the_owner_and_carries_no_literal` is for: it fails if the
`values:` list comes back, which is how the false claim would return.
"""
import ast
import os
import sys

_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

sys.path.insert(0, os.path.join(_ROOT, 'tools'))
import ci_common  # noqa: E402

#: The one module allowed to name the axes, and even there they are read from the artifact.
_OWNER = os.path.join('engine', 'substrate', 'descriptors.py')

#: A file outside `engine/` that the scan must reach (see the floors in the test below).
_NON_ENGINE_WITNESS = os.path.join('systems', 'characters', 'sim', 'conviction.py')


def _canonical():
    from engine.substrate import descriptors
    return set(descriptors.AXES)


def _py_files():
    # Every code root from the one owner (`ci_common`, A-25), so a second axis roster typed
    # into a module under `modules/<name>/` is seen like one under `systems/`.
    for tree in ('engine', *ci_common.MODULE_CODE_DIRS):
        for dirpath, dirnames, filenames in os.walk(os.path.join(_ROOT, tree)):
            dirnames[:] = [d for d in dirnames if d != '__pycache__']
            for fn in filenames:
                if fn.endswith('.py'):
                    yield os.path.join(dirpath, fn)


def _case_both_readers_resolve_to_the_same_object():
    """`is`, not `==`. Equal-but-separate is exactly the state this guard exists to end.

    ⚠ ONE OF THE TWO READERS RETIRED (2026-09-16, ED-IN-0232). `keys.py::AXES` was the other arm,
    and with the Key substrate gone the original two-literal drift is impossible by subtraction
    rather than by this guard. What is still live, and still worth pinning, is the season engine's
    own reading: `rosters.PURSUIT_AXES` must be the registry's roster, not a second list. The
    `is`-identity claim moves onto that pair — `rosters` binds the descriptors object at import,
    so a re-typed literal there breaks identity before it breaks equality.

    ⚠ RENAMED 2026-09-24 (`ED-IN-0261` item 1, rename half only): the season-side symbol and
    roster row were `rosters.CONVICTION_AXES` / `conviction_axes`. The registry's own
    `axis_roster` block this guard ultimately checks against is UNCHANGED.
    """
    from engine.substrate import descriptors
    from engine.season.data import rosters
    assert set(rosters.PURSUIT_AXES) == set(descriptors.AXES), (
        f'the season engine scores over {sorted(rosters.PURSUIT_AXES)} while the registry '
        f'declares {sorted(descriptors.AXES)}. One of them is a second literal — read '
        'engine.substrate.descriptors.AXES, do not retype it')
    # RE-PINNED 4 -> 7 at IN-08's cells commit, WITH ITS CITATION as this line always asked:
    # ED-IN-0261 (Jordan, 2026-09-20) rules seven bipolar axes, both poles named.
    assert len(descriptors.AXES) == 7, (
        f'{len(descriptors.AXES)} axes. ED-IN-0261 rules SEVEN bipolar axes; if a later ruling '
        'changes the count, update this line WITH its citation rather than loosening it')


def _case_the_roster_row_points_at_the_owner_and_carries_no_literal():
    """The `values:` list must not come back — that IS the second roster, in YAML."""
    from engine.season.data.rosters import _ROSTERS
    row = _ROSTERS.get('pursuit_axes') or {}
    assert 'values' not in row, (
        'engine/season/rosters.yaml: pursuit_axes has a `values:` list again. That is the '
        'second axis roster restored, in the file the Python-scanning guard below does not read. '
        'Use `from_descriptor: axis_roster`')
    assert row.get('from_descriptor') == 'axis_roster', (
        'pursuit_axes must point at `axis_roster` in the descriptor registry')
    # And the pointer is load-bearing rather than decorative: the `forbidden:` bar still fires.
    assert 'exposure' in (row.get('forbidden') or []), (
        "pursuit_axes' `forbidden: [exposure]` bar is gone. #353 `:1897` names the Exposure "
        'collision — three senses of one word — and routing through `roster()` rather than '
        'importing AXES directly is what keeps that data-side bar alive')


def _case_no_second_axis_roster_in_code():
    """A literal holding 2+ canonical axis names is a re-hardcoded roster.

    Dict literals are inspected on BOTH halves, for the reason the Conviction guard records: a
    mapping keyed on axis names is a roster fragment that can mint a name the validator raises on.
    """
    canon = _canonical()
    offenders = []
    walked = set()
    for path in _py_files():
        rel = os.path.relpath(path, _ROOT)
        if rel == _OWNER:
            continue
        walked.add(rel)
        try:
            tree = ast.parse(open(path, encoding='utf-8').read())
        except SyntaxError:                                  # pragma: no cover - not our problem
            continue
        for node in ast.walk(tree):
            if isinstance(node, ast.Dict):
                elts = [e for e in list(node.keys) + list(node.values) if e is not None]
            elif isinstance(node, (ast.Tuple, ast.List, ast.Set)):
                elts = node.elts
            else:
                continue
            names = {e.value for e in elts
                     if isinstance(e, ast.Constant) and isinstance(e.value, str)}
            hits = names & canon
            if len(hits) >= 2:
                offenders.append(f'{rel}:{node.lineno} -> {sorted(hits)}')
    # The floors (CLAUDE.md §0.1 pt 2). The roots are derived (`ci_common`), so a count cannot tell a
    # dropped root from a smaller tree: `engine/` alone clears any count that today's total does. The
    # observer of a dropped non-engine root is a named file under it, one this tree already depends on.
    assert len(walked) >= 100, f'only {len(walked)} files scanned — the walk is broken, not clean'
    assert _NON_ENGINE_WITNESS in walked, (
        f'{_NON_ENGINE_WITNESS} was not walked — the derived roots dropped the tree it lives under')
    assert not offenders, (
        'a second ethical-axis roster has been hardcoded. The set is owned by '
        'references/descriptor_registry.yaml:axis_roster and read via '
        'engine.substrate.descriptors.AXES — read it, do not retype it:\n  '
        + '\n  '.join(offenders)
    )


def test_the_axis_roster_has_one_owner():
    """The axis roster is one object, pointed at by its row, with no second literal in code."""
    failures = []
    try:
        _case_both_readers_resolve_to_the_same_object()
    except (AssertionError, pytest.fail.Exception) as e:
        failures.append(("both_readers_resolve_to_the_same_object", str(e)))
    try:
        _case_the_roster_row_points_at_the_owner_and_carries_no_literal()
    except (AssertionError, pytest.fail.Exception) as e:
        failures.append(("the_roster_row_points_at_the_owner_and_carries_no_literal", str(e)))
    try:
        _case_no_second_axis_roster_in_code()
    except (AssertionError, pytest.fail.Exception) as e:
        failures.append(("no_second_axis_roster_in_code", str(e)))
    assert not failures, failures

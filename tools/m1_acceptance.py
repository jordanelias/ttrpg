#!/usr/bin/env python3
"""m1_acceptance.py — the acceptance oracle for "one playable season" (ED-IN-0112).

WHAT THIS IS. "Fully simulatable" is the gate that must be passed before any content
port to Godot, because the Python sim is the ORACLE the port validates against and you
cannot validate against a gap (CLAUDE.md §7; ED-1050's port-never-corrects-its-oracle
rule is vacuous where the oracle does not cover the behaviour). Left as a phrase,
"fully simulatable" is unbounded and becomes the scope problem it was meant to end.
This file makes it three falsifiable rows.

WHAT CHANGED (S2, workplans/return_to_game_queue.yaml, ED-IN-0112). The "headless season run
that does not exist" this file used to name as the blocker for the determinism row DID exist —
the old campaign driver's run_campaign (since deleted, 28-iii) ran 50-season campaigns in ~2.5s with a
deterministic KeyLog hash. The determinism row was blocked only because nothing pointed this oracle at it; it
is now MEASURED from a real headless 1-season probe run (`_run_probe_season` below). The invariant row is
MEASURED since 2026-09-14: engine/season/harness/invariants.py sweeps eight run-time
invariants over 24 headless seeds x 4 seasons. Its narrower forerunner,
tests/valoria/test_dice_engine_properties.py, stands unchanged at the individual-engine
level. ⚠ Two of that sweep's predicates over-fired before it was right — one invented 136
violations, one criminalised the probe world's only motive — and the invariant row's docstring carries
that history, because a clean row with no account of how it got clean is the thing this
file exists not to produce.
A gate that reports readiness it has not measured is worse than no gate — it is the
confounded-measurement failure of ED-MB-0042 rebuilt as infrastructure, so every MEASURED
row below reports its real value, pass or fail, never a guess (CLAUDE.md §0.1 point 4).

  row                     measurable today?  unblocked by
  ----------------------  -----------------  ---------------------------------------
  determinism             YES (S2)           a headless season run (2 seeds)
  nine requirements       DOC-DERIVED        the requirements register's `status:` strings
  invariant_violations    YES                a season-run invariant sweep
                                              (engine/season/harness/invariants.py, 8 predicates)

USAGE
  python3 tools/m1_acceptance.py --summary
  python3 tools/m1_acceptance.py --json      (no consumer since dashboard_data.py was retired,
                                             culling wave 1, ED-IN-0194 — the flag is for humans now)
  python3 tools/m1_acceptance.py --check     exit 1 only on a MEASURED failure
"""

import argparse
import collections
import json
import os
import sys

try:
    import yaml
except ImportError:  # pragma: no cover
    print("m1_acceptance: PyYAML required", file=sys.stderr)
    sys.exit(2)

# Primitives (repo root, lane roster, token estimate, ids, Status reader) are
# owned by tools/ci_common.py — plan G7, ED-IN-0159 §8.3. See its module docstring;
# the two lines below are the bootstrap, anchored on THIS file's directory.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ci_common  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = ci_common.REPO   # ONE OWNER (plan G7, ED-IN-0159 §8.3)

# ⚠⚠ **ROWS 1-2 PROBED THE OLD CAMPAIGN DRIVER UNTIL 2026-09-13, AND THAT WAS A SUPERSEDED TREE** (deleted 28-iii).
# Jordan ruled 2026-09-07 that **`engine/season/` IS THE HEAD** (`HANDOFF_IN.md`: *"#371 EXISTS.
# `engine/season/` IS THE HEAD. THE DECOMPOSITION WAS DONE ON THE PROTOTYPE"*), and `ED-IN-0204`
# adopted the season loop in full. This file went on measuring the prototype for six days, which
# means the MILESTONE GATE was certifying a model the repository had already replaced — and the old row 1's
# two failing stubs were stubs in code nobody is going to ship.
#
# That is worse than a stale pointer. `CLAUDE.md` §0.2 makes `m1_acceptance` the one reading it
# accepts for "does the milestone run", so a gate aimed at the wrong tree does not merely report
# nothing useful: it answers the question it was built to answer, incorrectly, in the direction
# that looks like progress. Caught by Jordan, 2026-09-13, on being told what row 1 was blocked on.
#
# Imported defensively — never fatally — so a broken import degrades the determination row back to `blocked`
# with the real exception named, rather than crashing every other row's output.
sys.path.insert(0, REPO_ROOT)
try:
    from engine.season.harness import headless as _headless
    from engine.season.harness import invariants as _invariants
    from engine.season.harness import populated as _populated
    from engine.season.boot.realm import build_realm
    _ENGINE_IMPORT_ERROR = None
except Exception as _exc:  # pragma: no cover - defensive; surfaced via row detail, not raised
    _headless = None
    _invariants = None
    _populated = None
    _ENGINE_IMPORT_ERROR = _exc

#: The N of the invariant row's "N seeds". 24 headless seasons is ~3s measured (0.13s/season),
#: which keeps a gate humans run interactively honest without making it a chore.
M1_SWEEP_SEEDS = 24
M1_SWEEP_SEASONS = 4
#: The populated world costs ~0.6s to build + ~2.6s/season against headless's 0.13s,
#: so it is swept narrow and deep rather than wide. It is NOT optional — it is the only
#: world that exercises Offices and stance rows at all.
M1_POP_SEEDS = 2
M1_POP_SEASONS = 1

REQUIREMENTS = os.path.join('engine', 'season', 'requirements.yaml')
CONTRACTS = os.path.join('references', 'module_contracts.yaml')

# Fixed probe seed for the determination row (S2). FIXED, not time-derived: CLAUDE.md §0.1 point 4 — "a
# number without a control is not a measurement" — and the control here is that the row reads
# the SAME seed's probe run, so a --summary invocation an hour from now reproduces the same
# content_hash a reader can independently re-derive. Value
# is arbitrary (the queue step's authoring date, S2/ED-IN-0112); only its fixedness matters.
M1_PROBE_SEED = 20260819


def _repo(p):
    return os.path.join(REPO_ROOT, p)


# A NAMED record, not a bare tuple. The rows and `tests/valoria/test_m1_acceptance_probe.py`
# both read these by name, and a positional pair would make the determinism test's
# `(hash, events) != (hash, events)` comparison silently order-dependent.
# ⚠ `events` IS HERE FOR THE FALSIFIER AND `acts` WAS HERE FOR NOTHING. The determinism row's
# test asserts that two seeds differ in `(hash, events)` *or* that the season was a no-op, and
# `events == 0` is how it tells those apart -- a field with a named reader. `acts` had none, in
# this file or in the test, so it was a third number the probe computed and carried for a reader
# that does not exist.
_Probe = collections.namedtuple('_Probe', 'content_hash events')


def _run_probe_season(seed):
    """Run ONE headless season of **`engine/season/`** under `seed`. Single owner for the determinism row.

    Returns a `_Probe`: `(content_hash, events)`.

    ⚠ `headless`, NOT `populated`. The 46-person world (`ED-IN-0223`) is the better world and the
    wrong probe for THIS ROW: same-seed determinism depends on cast
    size, and the populated world costs ~10s per season against this one's fraction of a second on
    a gate that runs on every push. The cast matters to the invariant row and to `R-01`..`R-09`, not here.
    Stated because "use the better world" is the obvious objection and the answer is a measurement,
    not a preference.
    """
    out = _headless.run(seasons=1, seed=seed)
    return _Probe(content_hash=out["hash"], events=out["events"])


def _blocked(key, label, unblocked_by, detail=''):
    return {
        'row': key, 'label': label, 'state': 'blocked',
        'value': None, 'passes': None,
        'unblocked_by': unblocked_by, 'detail': detail,
    }


def row_determinism():
    """Same seed -> same content hash.

    MEASURED: the same seed run twice, independently, through the head's headless season, and
    their `World.content_hash()` values compared.

    ⚠ **THE QUANTITY CHANGED WITH THE TREE AND IT CHANGED FOR THE BETTER — SAID OUT LOUD BECAUSE A
    RE-POINTED ROW THAT QUIETLY MEASURES SOMETHING ELSE IS A WORSE DEFECT THAN A STALE ONE.** This
    row used to compare `engine.substrate.keys.KeyLog.content_hash()` via
    `CampaignResult.key_log_hash`. It now compares `engine/season`'s `World.content_hash()`, which
    is a DIFFERENT hash over a DIFFERENT object. The label said "KeyLog" and now says what it does.

    Why the new one is stronger, from its own docstring and the finding behind it: `H-118` records
    that `World.content_hash` once hashed the log ALONE, and that deleting a person from one of two
    identical worlds left the hashes matching. It now folds every state collection — persons,
    sites, rungs, tenures, docket — in sorted-key order, ahead of the log. So a state divergence
    that never reaches the log is visible to this row and was not visible to the old one.

    ⚠ AND IT IS ALREADY TRUSTED FOR EXACTLY THIS: `corpus_run.py:446` computes its own `R4`
    determinism check as `w2.content_hash() == w.content_hash()`. This row is not inventing a
    comparison; it is reusing the one the season loop already grades itself by.
    """
    if _headless is None:
        return _blocked(
            'determinism',
            'Same seed -> same World.content_hash()',
            'a working engine.season import',
            f'engine import failed: {type(_ENGINE_IMPORT_ERROR).__name__}: {_ENGINE_IMPORT_ERROR}',
        )
    h1 = _run_probe_season(M1_PROBE_SEED).content_hash
    h2 = _run_probe_season(M1_PROBE_SEED).content_hash
    match = bool(h1) and h1 == h2
    return {
        'row': 'determinism',
        'label': 'Same seed -> same World.content_hash()',
        'state': 'measured',
        'value': f'{h1[:12]}…' if h1 else '(empty)',
        'passes': match,
        'unblocked_by': None,
        'detail': (
            f'two independent 1-season headless runs of engine/season, seed={M1_PROBE_SEED}: '
            + ('hashes match' if match else 'HASHES DIVERGE OR EMPTY')
            + f' ({h1[:12] if h1 else "<empty>"}… vs {h2[:12] if h2 else "<empty>"}…). '
              'Was KeyLog.content_hash() over an old-driver campaign until 2026-09-13; '
              'World.content_hash folds all state, not only the log (H-118).'
        ),
    }


# ── row_key_log_closure RETIRED 2026-09-16 (ED-IN-0232) ──────────────────────────────────
# It asked "does every emitted Key have a registered consumer or a declared terminal", and it read
# `references/module_contracts.yaml`'s `emits:`/`consumes:` blocks to answer. Jordan retired the Key
# substrate; those blocks went with it, so the row would have computed `sorted(set() - set() -
# set())` and published **0** — the clean value, derived from nothing.
#
# THAT IS THE EXACT FAILURE THIS FILE'S OWN DOCSTRING NAMES, quoting ED-IN-0226: *"a gate aimed at
# the wrong tree does not report nothing — it answers the question it was built to answer,
# INCORRECTLY, in the direction that looks like progress."* The row is DELETED rather than left to
# report a vacuous zero, and rather than re-pointed: there is no Key log to close.
#
# Caught by an adversarial pass on the retirement itself, not by the retirement.



def row_nine_requirements():
    """THE NINE met. Re-pointed 2026-10-01 from the retired `workplans/workplan_v6_progress.yaml`
    board (every plan under `workplans/` was retired that day, `FORK:0671283`), to the nine rows
    master workplan v7 §1 named M1's companion instrument.

    ⚠ STILL DOC-DERIVED, AND SAYS SO. It counts `status:` strings in `requirements.yaml`, and the
    conjuncts at `holds: yes` beside them (`conjuncts held <h> of <m>`). That is stronger than the
    board it replaces -- `register --requirements` refuses a `met` row any conjunct of which is
    not `yes`, and resolves each read conjunct's `argv` statically -- but nothing here executes the
    game. The determinism and invariant rows do; this one must not read like them.
    """
    path = _repo(REQUIREMENTS)
    try:
        rows = ci_common.load_yaml(path)['rows']
    except Exception as exc:
        return _blocked('nine_requirements', 'The nine requirements met',
                        'a readable engine/season/requirements.yaml', f'{type(exc).__name__}')
    states = {}
    for r in rows:
        states[r.get('status', '?')] = states.get(r.get('status', '?'), 0) + 1
    met = states.get('met', 0)
    conjuncts = [c for r in rows for c in (r.get('conjuncts') or [])]
    held = sum(1 for c in conjuncts if c.get('holds') == 'yes')
    return {
        'row': 'nine_requirements',
        'label': 'The nine requirements met',
        'state': 'measured',
        'derived_from': 'document',
        'value': met,
        'total': len(rows),
        'passes': met == len(rows),
        'unblocked_by': None,
        'detail': (' · '.join(f'{k}: {v}' for k, v in sorted(states.items()))
                   + f' · conjuncts held {held} of {len(conjuncts)}'
                   + '  ⚠ DOC-DERIVED: counts `status:` in engine/season/requirements.yaml, each'
                     ' validated by `register --requirements`; not execution.'),
    }

def row_invariant_violations():
    """N seeds, zero invariant violations — over a season run. **MEASURED since 2026-09-14.**

    `engine/season/harness/invariants.py` is the battery, single-owned so this row and
    `tests/valoria/test_season_invariant_sweep.py` run the same predicates (§8). Eight of them,
    each mutation-verified in that file: break a world exactly one way and that predicate must
    fire and must attribute the message to itself.

    ⚠ **THE SELECTION RULE, BECAUSE IT IS WHY THERE ARE ONLY EIGHT.** A predicate earns a row
    only if NOTHING enforces it on write. `World.add_tenure` already refuses an off-roster `kind`
    and a non-ascending `contain`, so asserting either here would be `pytest.approx` on an
    exactness claim — §0.1 pt 2's *"not a weak test but an absent one"*.

    ⚠⚠ **THIS ROW'S `unblocked_by` USED TO NAME HYPOTHESIS AND THAT WAS NEVER SATISFIABLE HERE.**
    CI's `unit-tests` and `season-tests` jobs install `pyyaml pytest numpy pytest-xdist` and nothing
    else, so a new third-party import in a blocking-gate test file collect-errors the whole job
    that runs it.
    `tests/valoria/test_dice_engine_properties.py` hit this first and set the precedent: the
    property-testing METHOD — many seeds, one invariant, reproducible — without the dependency.
    The library was how the technique got spelled, never the requirement.

    ⚠⚠ **AND THE SWEEP'S FIRST TWO WRITINGS BOTH OVER-FIRED, WHICH IS THE REAL LESSON AND IS
    RECORDED SO THIS ROW IS NOT READ AS A CLEAN FIRST TRY.** `_entities` omitted `w.records` and
    the sweep reported **176 violations across 24 seeds, 136 of them invented** — a legitimate
    `hold` on a deed read as a dangling reference. Then a ninth predicate,
    `ought_names_an_entity`, flagged `headless.py`'s `prop_einhir` and everything minted from it;
    patching Q4 to satisfy it took **acts to 0 on every seed**, because Carin's `commit` to an
    OUGHT about a THING is the probe world's only motive. Both were caught by measuring what the
    fix would COST, never by re-reading the predicate. A mutation proves a predicate CAN fire;
    only an experiment on the real loop proves it SHOULD.
    """
    if _invariants is None or _headless is None:
        return _blocked(
            'invariant_violations',
            'N seeds, zero invariant violations',
            'a working engine import',
            f'engine import failed: {type(_ENGINE_IMPORT_ERROR).__name__}: '
            f'{_ENGINE_IMPORT_ERROR}',
        )
    r = _invariants.sweep(
        lambda s: _headless.run(seasons=M1_SWEEP_SEASONS, seed=s)['world'],
        range(M1_SWEEP_SEEDS))

    # ⚠⚠ BOTH WORLDS, AND THE SECOND ONE IS WHY THIS ROW WAS PARTLY VACUOUS UNTIL 2026-09-15.
    # `headless` seats three people and builds NO Office and NO stance row, so
    # `office_singly_held` and `stance_row_shape` quantified over collections empty by
    # construction and reported clean forever. The populated world is the only one that carries
    # either, so it is swept too — narrow (2 seeds x 1 season) because it costs ~3.2s a seed
    # against headless's 0.13s, but swept.
    def _pop(seed):
        w = build_realm(seed)
        _populated.run(M1_POP_SEASONS, seed, None, w=w)
        return w
    p = _invariants.sweep(_pop, range(M1_POP_SEEDS))

    examined = {k: r['examined'].get(k, 0) + p['examined'].get(k, 0)
                for k in set(r['examined']) | set(p['examined'])}
    unexercised = sorted(k for k, n in examined.items() if n == 0)
    value = len(r['violations']) + len(p['violations'])
    declared = r['declared'] + p['declared']
    return {
        'row': 'invariant_violations',
        'label': 'N seeds, zero invariant violations',
        'state': 'measured',
        'value': value,
        # ⚠ A CARRIER WITH ZERO ROWS IS AN UNASKED QUESTION, NOT A PASS. The row fails while any
        # predicate had nothing to look at, because "0 violations over 0 offices" is not evidence
        # about offices — it is the absence of evidence wearing a green tick.
        'passes': value == 0 and not unexercised,
        'unblocked_by': None,
        'detail': (
            f"{r['seeds']} headless seeds x {M1_SWEEP_SEASONS} seasons + {p['seeds']} populated "
            f"x {M1_POP_SEASONS}, {len(_invariants.INVARIANTS)} invariants: {value} violation(s) "
            f"over {examined} rows"
            + (f"; UNEXERCISED carriers: {unexercised} — those predicates had nothing to inspect"
               if unexercised else "; every carrier exercised")
            + (f"; plus {len(declared)} declared (see invariants.DECLARED)" if declared else '')
        ),
    }


ROWS = [
    row_determinism,
    row_nine_requirements,
    row_invariant_violations,
]


def collect():
    rows = [fn() for fn in ROWS]
    measured = [r for r in rows if r['state'] == 'measured']
    failed = [r for r in measured if r['passes'] is False]
    blocked = [r for r in rows if r['state'] in ('blocked', 'partial')]

    if failed:
        verdict = 'NOT MET'
    elif blocked:
        verdict = 'NOT YET MEASURABLE'
    else:
        verdict = 'MET'

    return {
        'available': True,
        'gate': 'fully simulatable season',
        'verdict': verdict,
        'rows': rows,
        'measured': len(measured),
        'blocked': len(blocked),
        'failed': len(failed),
        'note': ('The determinism and invariant rows are measured from real headless seasons. The nine-requirements row is DOC-DERIVED '
                 '(the nine requirements) and says so in its own detail. The key_log_closure row was RETIRED with '
                 'the Key substrate on 2026-09-16 (ED-IN-0232) rather than left to report a '
                 'vacuous 0 over an emptied registry. This gate reports what it measured and '
                 'never guesses the rest.'),
    }


def _fmt(result):
    lines = [f"M1 acceptance gate — {result['gate']}", '']
    glyph = {'measured': '●', 'partial': '◐', 'blocked': '○'}
    for r in result['rows']:
        g = glyph.get(r['state'], '?')
        if r['state'] == 'measured':
            val = f"{r['value']}/{r.get('total')}" if 'total' in r else str(r['value'])
            mark = 'PASS' if r['passes'] else 'FAIL'
            lines.append(f"  {g} {r['label']:<48} {val:>8}  {mark}")
        else:
            lines.append(f"  {g} {r['label']:<48} {'—':>8}  {r['state'].upper()}")
        if r.get('detail'):
            lines.append(f"      {r['detail']}")
        if r.get('unblocked_by'):
            lines.append(f"      unblocked by: {r['unblocked_by']}")
    # Machine-readable failure count. `failed` was already computed and only ever reached the
    # --json path, so no gate could read this tool's verdict — which is why the game's acceptance
    # state was absent from every Stop-hook and CI signal (T2, CLAUDE.md §0.3). review_core.py's
    # `m1.acceptance` row parses this line. Printing an existing number, not measuring a new one.
    lines += ['', f"  verdict: {result['verdict']}",
              f"  {result['failed']} row(s) failing",
              '', '  ' + result['note']]
    return '\n'.join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--json', action='store_true')
    ap.add_argument('--summary', action='store_true')
    ap.add_argument('--check', action='store_true',
                    help='exit 1 only on a MEASURED failure; blocked rows never fail the gate')
    args = ap.parse_args(argv)

    result = collect()
    print(json.dumps(result, indent=2) if args.json else _fmt(result))

    if args.check and result['failed']:
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())

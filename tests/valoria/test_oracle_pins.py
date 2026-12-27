"""The oracle pins (GO-08, B41.06): `tools/export_oracle_pins.py` writes `engine/engine_params/oracle_pins.json`, the values a
port's parity reader compares against, behind a `--check` round trip (report-only in `valoria_local.py`; its CI line is held for Jordan). Only the slice-1 pin of seed 0 is recomputed from the game here; the other tests hand `check` the artifact's own blocks or a stub runner, and the full seeded re-derivation is `export_oracle_pins.py --check` itself.

Each test here can observe the failure it excludes (CLAUDE.md section 0.1 pt 2, 3):

* the check reds when one pinned value is edited by hand (a primitive vector, a draw vector, a slice's hash);
* it reds when a registry row changes and the pins are not rebuilt;
* CONTROL: the same check over the untouched artifact reports nothing, so the red was the edit;
* the `surface` block's `content_hash` is slice 2's, and a rebuilt block whose hash is not slice 2's reds the check (B41.07);
* the slice-1 pin of seed 0 is what the game computes now, and the surface seats are the declared rule (the two tests that run a realm).

`check` takes the seed runner as an argument: the seeded realms cost minutes, so the check-reds tests hand it the
artifact's own blocks (the comparison is what they observe). The whole round trip under two hash seeds is run once by the
close and reported, not kept here.
"""
import copy
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
sys.path.insert(0, str(ROOT))

import export_oracle_pins as eop  # noqa: E402


def _pins():
    return json.loads(Path(eop.OUT).read_text(encoding='utf-8'))


def _current():
    """The committed pins with the cheap half (the registries' digests, the primitives) read off the tree as it stands. `check` stops at the first half that differs, so a tree whose pins are owed a
    rebuild would answer every question about the seeded half with the registries; whether the committed cheap half is current is `test_the_committed_pins_check_current`'s alone."""
    return {**_pins(), **eop.static_blocks(ROOT, eop.registry_paths(ROOT))}


def _echo(pins):
    """A seed runner that hands back the artifact's own block for (block name, seed): only the comparison is under test."""
    return lambda name, seed: copy.deepcopy(pins[name]['seeds'][str(seed)])


def _check(pins, runner=None, registries=None):
    return eop.check(pins, ROOT, runner or _echo(pins), registries or eop.registry_paths(ROOT))


def test_the_committed_pins_check_current():
    pins = _pins()
    assert _check(pins) == []


def test_check_reds_on_a_hand_edited_pin():
    pins = _current()
    edited = copy.deepcopy(pins)
    row = edited['primitives']['h'][0]
    row[-1] = ('0' if row[-1][0] != '0' else '1') + row[-1][1:]
    problems = _check(edited, _echo(pins))
    assert problems and any(p.startswith('primitives.h') for p in problems), problems


def test_check_reds_on_an_edited_draw_vector():
    pins = _current()
    edited = copy.deepcopy(pins)
    u = edited['primitives']['draw']['u'][0]
    u[2] = '3ff0000000000000'
    problems = _check(edited, _echo(pins))
    assert problems and any(p.startswith('primitives.draw.u') for p in problems), problems
    edited = copy.deepcopy(pins)
    edited['primitives']['fmath']['vectors'][0][2] = '3ff0000000000000'
    assert any(p.startswith('primitives.fmath') for p in _check(edited, _echo(pins)))


def test_check_reds_on_an_edited_slice_pin():
    pins = _current()
    edited = copy.deepcopy(pins)
    edited['slice2']['seeds']['0']['hash'] = '0' * 32
    problems = _check(edited, _echo(pins))
    assert problems and any(p.startswith('slice2.seeds.0.hash') for p in problems), problems
    edited = copy.deepcopy(pins)
    edited['slice1']['seeds']['1']['noact']['events'] += 1
    assert any(p.startswith('slice1.seeds.1.noact.events') for p in _check(edited, _echo(pins)))


def test_check_reds_when_the_game_moves_and_the_pins_do_not():
    """The runner stands for the game: one seed's no-act hash moved, the stored pin did not."""
    pins = _current()
    moved = _echo(pins)

    def runner(name, seed):
        block = moved(name, seed)
        if (name, seed) == ('slice1', 2):
            block['noact']['hash'] = '1' * 32
        return block

    problems = _check(pins, runner)
    assert problems and any(p.startswith('slice1.seeds.2.noact.hash') for p in problems), problems


def test_check_reds_on_a_registry_row_changed_without_a_rebuild(tmp_path):
    pins = _current()
    paths = eop.registry_paths(ROOT)
    name = next(n for n in paths if n.endswith('composition.json'))
    doc = json.loads(Path(paths[name]).read_text(encoding='utf-8'))
    changed = tmp_path / 'composition.json'
    # one row of the registry edited, as an author changing a role's provider would, and no `--build` after it
    key = next(k for k, v in doc.items() if isinstance(v, dict) and v)
    inner = doc[key]
    first = next(iter(inner))
    inner[first] = ['edited'] if not isinstance(inner[first], list) else inner[first] + ['edited']
    changed.write_text(json.dumps(doc), encoding='utf-8')
    problems = _check(pins, registries={**paths, name: changed})
    assert problems and any(p.startswith('registries.') for p in problems), problems
    # control: the registries as they stand check clean
    assert _check(pins, registries=paths) == []


def test_the_surface_block_content_hash_equals_slice_two():
    pins = _current()
    checked = 0
    for seed in ('0', '1', '2'):
        assert pins['surface']['seeds'][seed]['content_hash'] == pins['slice2']['seeds'][seed]['hash']
        assert pins['surface']['seeds'][seed]['rows'], 'no deliberation row is pinned: the block observes nothing'
        checked += 1
    assert checked == 3
    # the falsifier: the trace moved the run. The runner hands back a surface block whose hash is not slice 2's, and the pin is
    # edited to match it, so the only thing left to red is the block's own claim.
    moved = copy.deepcopy(pins)
    moved['surface']['seeds']['1']['content_hash'] = '2' * 32
    problems = _check(moved, _echo(moved))
    assert problems and any('surface.seeds.1.content_hash' in p for p in problems), problems


def test_the_surface_seats_are_the_declared_rule():
    from engine.season.boot.realm import COHORT_PREFIX, build_realm
    from engine.season.harness import port_oracle
    w = build_realm(0)
    ids = sorted(w.persons)
    named = [p for p in ids if not p.startswith(COHORT_PREFIX)][:6]
    cohorts = [p for p in ids if p.startswith(COHORT_PREFIX)][:2]
    assert len(named) == 6 and len(cohorts) == 2
    assert port_oracle.surface_seats(w) == tuple(named + cohorts) == tuple(_pins()['surface']['seeds']['0']['seats'])
    # control: the prefix is the world's own reading of a cohort
    assert all(w.persons[p].is_cohort for p in cohorts) and not any(w.persons[p].is_cohort for p in named)


def test_the_integer_contract_vectors_reach_past_2_63():
    """The pin is empty of meaning unless it holds an `H` at or above 2**63 (GDScript's signed integer wraps there) and a floor division of a negative."""
    pins = _pins()
    ints = pins['primitives']['integer']
    big = [r for r in ints['h_values'] if int(r[1]) >= 2 ** 63]
    assert len(big) >= 3, 'no H value at or above 2**63 is pinned'
    assert any(int(a) < 0 and int(r) == int(a) % int(b) for a, b, _, r in ints['floor'] if int(b) > 0)
    assert any(int(a) // int(b) != int(int(a) / int(b)) for a, b, _, _ in ints['floor'] if int(b) != 0 and int(a) < 0)
    # the pin is the module's: every H row is recomputed here from `state/ids.py::H`
    from engine.season.state.ids import H
    checked = 0
    for seed, tick, subject, purpose, hexed in pins['primitives']['h']:
        assert H(seed, tick, subject, purpose) == hexed
        checked += 1
    assert checked >= 6


def test_the_slice_one_pin_of_seed_zero_is_what_the_game_computes():
    """Game state: `build_realm(0)`, its snapshot, and two seasons with no act, against the artifact (the function list is the one
    part not re-run here; the close's `--check` and `port_oracle --slice 1` run it)."""
    from engine.season.harness import port_oracle
    got = port_oracle.slice1(0, trace_functions=False)
    want = _pins()['slice1']['seeds']['0']
    for key in ('build_hash', 'initial', 'noact'):
        assert got[key] == want[key], key
    assert want['noact']['seasons'] == 2 and want['noact']['events'] > 0 and want['noact']['steps']

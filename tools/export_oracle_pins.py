#!/usr/bin/env python3
"""Export the ORACLE PINS: the values a port's parity reader compares against (GO-08).

    python tools/export_oracle_pins.py            # --build: write engine/engine_params/oracle_pins.json
    python tools/export_oracle_pins.py --check    # re-derive and compare (exit 1 on any difference)

"Oracle pins" is this tool's own word (CLAUDE.md section 4): the Python model is the oracle a port is validated against
(section 7), and a *pin* is a value held in place. Two kinds, and the difference is the rule for who moves them:

  * THE CONTRACT -- what a port is BUILT against and what rarely moves: the GO-07 encoding, `H`, the integer contract, the
    draw type and its samplers, the float contract (`fmath`), the registries' digests. A change to one of these writes an
    `ED-GO-` row.
  * THE BEHAVIOUR PINS -- what a port is CHECKED against and what moves with the game: the per-seed slice 1 (the build, the
    initial world's size by store, two seasons with no act, the trace and the function list), slice 2 (two seasons played
    by the shipped chooser, per lap) and the `surface` block (what the declared seats were offered on a run that is slice 2's). A mover re-runs `--build` in its own commit and says so there; no ledger row.

`--check` does the cheap half first (the registries and the `primitives` block, seconds) and stops there if it reds; only a
current cheap half pays for the seeded realms (one fresh process per (slice, seed), run in parallel, in the caller's
`PYTHONHASHSEED`: the check passing under two hash seeds is the control that nothing in a pin depends on a set's order).

WHAT IS READ AND WHAT IS NOT. The draw and `fmath` vectors take their INPUTS from the tables in `engine/tests/test_draw.py`
(`U_VECTORS`, `SAMPLER_VECTORS`) and `engine/tests/test_fmath.py` (`VECTORS`, `ULP_BOUND`, `EXACT`), read as literals by `ast`
(no import: that file needs pytest, this tool needs pyyaml at most), and recompute every OUTPUT from the module, so the pin follows
the module and the tests stay an independent witness of it. The `oracle.sha` is the HEAD the build ran on (the parent of the
commit that carries the pins); `--check` holds its shape and not its value, which no later tree could reproduce.
"""
from __future__ import annotations

import ast
import hashlib
import json
import struct
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
sys.path.insert(0, str(REPO))

OUT = REPO / 'engine' / 'engine_params' / 'oracle_pins.json'
REGISTRIES = ('engine/engine_params/composition.json', 'engine/engine_params/season_registries.json')
SEEDS = (0, 1, 2)
BLOCKS = ('slice1', 'slice2', 'surface')
SCHEMA_VERSION = 1


def _fail(msg):
    raise SystemExit(f'[oracle-pins] {msg}')


def _bits(x: float) -> str:
    return struct.pack('>d', x).hex()


def _from_bits(h: str) -> float:
    return struct.unpack('>d', bytes.fromhex(h))[0]


def _digest(b: bytes) -> str:
    return hashlib.blake2b(b, digest_size=16).hexdigest()    # [JUSTIFIED: the 128-bit digest `World.content_hash` compares as]


def _table(path: Path, name: str):
    """The literal assigned to module-level `name` in the file at `path`, read without importing it."""
    for node in ast.parse(path.read_text(encoding='utf-8')).body:
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == name for t in node.targets):
            return ast.literal_eval(node.value)
    _fail(f'{path.relative_to(REPO)} holds no literal `{name}`')


# ---------------------------------------------------------------------------------------------------------------
# THE CHEAP HALF: registries and primitives
# ---------------------------------------------------------------------------------------------------------------

def registry_paths(repo: Path) -> dict:
    """`{repo-relative name: path}` of the registry JSON a port reads (the module registry and the season's data registries)."""
    return {name: repo / name for name in REGISTRIES}


def registry_digests(paths: dict) -> dict:
    return {name: _digest(Path(p).read_bytes()) for name, p in sorted(paths.items())}


def _h_rows() -> list:
    from engine.season.state.ids import H
    cases = ((0, 0, '', ''), (0, 0, 'p_a', 'act:x'), (1, 3, 'p_rené', 'told:e1'), (2, 7, 'set_town', 'axis:n'),
             (2 ** 63, 5, 'cohort_r', 'draw'), (-1, 0, 'neg', 'seed'), (12345678901234567890, 2, 'id', 'mint'),
             (0, 41, 'p_b', 'act:issue:p_a'))
    return [[s, t, subj, purpose, H(s, t, subj, purpose)] for s, t, subj, purpose in cases]


def _digest128_rows() -> list:
    return [[text, _digest(text.encode())] for text in ('', 'abc', 'valoria', 'p_rené', 'v1|0|0|ROOT|')]


def _encoder_rows() -> list:
    """`[label, canonical hex, ordered hex]` over values the GO-07 table covers; a dataclass is encoded field by field in declaration order."""
    from engine.season.state.carriers import Rung, Term
    from engine.season.state.world import canonical
    values = (('str', 'abc'), ('str non-ascii', 'p_rené'), ('none', None), ('true', True), ('false', False), ('int 0', 0),
              ('int negative', -2), ('int 2**63', 2 ** 63), ('int 2**64+5', 2 ** 64 + 5), ('float 0.1', 0.1), ('float -0.0', -0.0),
              ('list', [1, 'x']), ('tuple', (1, 'x', None)), ('mapping', {'b': 1, 'a': [2.5]}), ('term', Term(7, 'act:x')),
              ('rung', Rung('r_fix', 'settlement', stores={'grain': 3})))
    return [[label, canonical(v).hex(), canonical(v, ordered=True).hex()] for label, v in values]


def _yield_rows() -> list:
    """The settlement yield `int(base * (max(0, condition) / scale) * f * h)`, operand for operand, through `modules/settlements/produce.py`:
    `[base, condition, scale, f, h]` as float bits, and the units produced. Includes inputs whose product sits just under an integer."""
    from engine.season.queries.inputs import ProduceInput
    from modules.settlements.produce import produce
    cases = ((3, 7.0, 10, 1.0, 1.0), (3, 7.0, 10, 0.5, 1.0), (10, 10.0, 10, 1.0, 1.0), (7, 3.0, 10, 1.1, 0.9), (1, 0.7, 0.1, 1.0, 1.0),
             (100, 9.9, 10, 0.97, 0.5), (5, -4.0, 10, 1.0, 1.0), (12, 8.0, 7, 1.3, 1.0), (9, 0.29, 0.1, 3.0, 1.0), (4, 6.0, 9, 0.75, 0.6))
    rows = []
    for base, cond, scale, f, h in cases:
        inp = ProduceInput(table=(('farm', (('grain', base),)),), scale=scale, factor=(('r', f),), sites=(('s', 'farm', 'r', cond),),
                           stores=(('r', ()),), larder_after=(), grown=frozenset({'grain'}), labour=(('r', h),))
        units = sum(v for row in produce(inp).rows for _, v in row.produced)
        rows.append([_bits(float(base)), _bits(float(cond)), _bits(float(scale)), _bits(float(f)), _bits(float(h)), units])
    return rows


def _integer_contract() -> dict:
    """The integer contract. `H` is 64-bit unsigned and read as `int(h, 16)`, then used with `%` and `//` (`loop/witness.py::_told_value`'s
    `sel % len(candidates)`, `boot/realm.py`'s `% 3` and `% len(pursuits)`): FLOOR semantics, values at and above 2**63 included, where
    GDScript's integer is signed and truncating. Python's `round` is half-to-even (`data/cast.py`'s loyalty and stance-weight sites).
    Integers are decimal strings: a JSON number is a float in some readers."""
    from engine.season.state.ids import H
    moduli = (1, 2, 3, 7, 10, 97)
    h_values = []
    for i, purpose in enumerate(('told:e1', 'told:e2', 'axis:p:n', 'axis:q:n', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h')):
        hexed = H(0, i, 'p_a', purpose)
        v = int(hexed, 16)
        h_values.append([hexed, str(v), {str(m): [v % m, v // m] for m in moduli}])
    floor_cases = ((-7, 2), (7, -2), (-7, -2), (0, 5), (-1, 3), (2 ** 63, 10), (-(2 ** 63) - 1, 7), (2 ** 64 - 1, 3), (-5, 5))
    floor = [[str(a), str(b), str(a // b), str(a % b)] for a, b in floor_cases]
    halves = (0.5, 1.5, 2.5, 3.5, -0.5, -1.5, -2.5, 0.49999999999999994, 2.675, 1e16 + 2.0)
    return {'h_values': h_values, 'floor': floor, 'round_half_even': [[_bits(x), str(round(x))] for x in halves],
            'order': ['a mapping iterates in insertion order and a set in hash order: a port sorts wherever the oracle iterates a set',
                      'the id hash and the log fold carry integers as decimal `i<dec>;` (GO-07)']}


def _draw_block(repo: Path) -> dict:
    from engine.dice_engine.draw import Draw
    path = repo / 'engine' / 'tests' / 'test_draw.py'
    u = [[key, n, _bits(Draw(key, n).u())] for key, n, _ in _table(path, 'U_VECTORS')]
    samplers = []
    for key, n0, method, args, _consumed, _out in _table(path, 'SAMPLER_VECTORS'):
        d = Draw(key, n0)
        got = getattr(d, method)(*args)
        samplers.append([key, n0, method, list(args), d.n - n0, _bits(got) if isinstance(got, float) else got])
    return {'u': u, 'samplers': samplers}


def _fmath_block(repo: Path) -> dict:
    from engine.dice_engine import fmath
    path = repo / 'engine' / 'tests' / 'test_fmath.py'
    rows = []
    for name, ins, _out in _table(path, 'VECTORS'):
        xs = [_from_bits(h) for h in ins]
        got = getattr(fmath, name)(xs) if name == 'ltr_sum' else getattr(fmath, name)(*xs)
        rows.append([name, list(ins), _bits(got)])
    return {'ulp_bound': _table(path, 'ULP_BOUND'), 'exact': list(_table(path, 'EXACT')), 'vectors': rows}


def primitives(repo: Path) -> dict:
    return {'h': _h_rows(), 'digest128': _digest128_rows(), 'encoder': _encoder_rows(), 'yield': _yield_rows(),
            'integer': _integer_contract(), 'draw': _draw_block(repo), 'fmath': _fmath_block(repo)}


def static_blocks(repo: Path, registries: dict) -> dict:
    return {'registries': registry_digests(registries), 'primitives': primitives(repo)}


# ---------------------------------------------------------------------------------------------------------------
# THE SEEDED HALF: one fresh process per (slice, seed)
# ---------------------------------------------------------------------------------------------------------------

def subprocess_runner(repo: Path):
    """The default seed runner: `python -m engine.season.harness.port_oracle --slice S --seed N --json` in a fresh process (a warm one
    would leave a function out of the slice-1 list, a cache already filled), under the caller's environment and hash seed."""
    def run(name: str, seed: int) -> dict:
        flags = {'slice1': ['--slice', '1'], 'slice2': ['--slice', '2', '--part', 'run'], 'surface': ['--slice', '2', '--part', 'surface']}[name]
        r = subprocess.run([sys.executable, '-m', 'engine.season.harness.port_oracle', *flags, '--seed', str(seed), '--json'],
                           cwd=repo, capture_output=True, text=True)
        if r.returncode != 0:
            _fail(f'port_oracle {" ".join(flags)} --seed {seed} exited {r.returncode}:\n{r.stderr[-2000:]}')
        return json.loads(r.stdout.strip().splitlines()[-1])
    return run


def seeded_blocks(run_seed, names=BLOCKS, seeds=SEEDS, workers: int = 4) -> dict:
    """`{'slice1': {'seeds': {'0': block, ...}}, ...}`; the jobs run in parallel (the slowest first) and are assembled in a fixed order."""
    jobs = [(n, seed) for n in names for seed in seeds]
    with ThreadPoolExecutor(max_workers=workers) as pool:
        results = list(pool.map(lambda j: run_seed(*j), sorted(jobs, key=lambda j: j[0] == 'slice1')))
    done = dict(zip(sorted(jobs, key=lambda j: j[0] == 'slice1'), results))
    out = {n: {'seeds': {}} for n in names}
    for n, seed in jobs:
        out[n]['seeds'][str(seed)] = done[(n, seed)]
    return out


def consistency(blocks: dict) -> list:
    """Claims the blocks make about each other: a seed's `surface.content_hash` is its slice 2's hash (the trace did not move the run)."""
    return [f'surface.seeds.{seed}.content_hash' for seed, s in blocks['surface']['seeds'].items()
            if s['content_hash'] != blocks['slice2']['seeds'][seed]['hash']]


# ---------------------------------------------------------------------------------------------------------------
# BUILD AND CHECK
# ---------------------------------------------------------------------------------------------------------------

def build(repo: Path, run_seed, sha: str, registries: dict) -> dict:
    doc = {'_generated': 'GENERATED by tools/export_oracle_pins.py --build; never hand-edited: a mover re-runs --build in its own commit.',
           'schema_version': SCHEMA_VERSION, 'oracle': {'sha': sha}}
    doc.update(static_blocks(repo, registries))
    doc.update(seeded_blocks(run_seed))
    if consistency(doc):
        _fail(f'refusing to write: {", ".join(consistency(doc))} is not its slice 2 hash (the trace moved the run)')
    return doc


def diff(want, got, path: str = '') -> list:
    """The dotted paths at which `want` and `got` differ (a missing key and a changed value alike), in document order."""
    if isinstance(want, dict) and isinstance(got, dict):
        out = []
        for k in list(want) + [k for k in got if k not in want]:
            out += diff(want.get(k, '<missing>'), got.get(k, '<missing>'), f'{path}.{k}' if path else str(k))
        return out
    if isinstance(want, list) and isinstance(got, list) and len(want) == len(got):
        out = []
        for i, (a, b) in enumerate(zip(want, got)):
            out += diff(a, b, f'{path}.{i}')
        return out
    return [] if want == got else [path]


def _sha_ok(sha) -> bool:
    return isinstance(sha, str) and len(sha) == 40 and all(c in '0123456789abcdef' for c in sha)


def check(pins: dict, repo: Path, run_seed, registries: dict) -> list:
    """The problems found, as dotted paths into the artifact (empty: current). The registries and `primitives` first; the seeded
    realms are run only when those agree."""
    problems = []
    if pins.get('schema_version') != SCHEMA_VERSION:
        problems.append('schema_version')
    if not _sha_ok((pins.get('oracle') or {}).get('sha')):
        problems.append('oracle.sha')
    static = static_blocks(repo, registries)
    for key in ('registries', 'primitives'):
        problems += diff(pins.get(key, '<missing>'), static[key], key)
    if problems:
        return problems
    seeded = seeded_blocks(run_seed)
    for key in seeded:
        problems += diff(pins.get(key, '<missing>'), seeded[key], key)
    return problems + consistency(seeded)


def _dumps(v, depth: int = 0) -> str:
    """Two levels of the document one entry a line; everything under that compact (a vector row is one line)."""
    if depth < 3 and isinstance(v, dict):
        pad = '  ' * (depth + 1)
        body = ',\n'.join(f'{pad}{json.dumps(k)}: {_dumps(x, depth + 1)}' for k, x in v.items())
        return '{\n' + body + '\n' + '  ' * depth + '}'
    if depth < 4 and isinstance(v, list) and v and isinstance(v[0], list):
        pad = '  ' * (depth + 1)
        return '[\n' + ',\n'.join(pad + json.dumps(x, separators=(', ', ': ')) for x in v) + '\n' + '  ' * depth + ']'
    return json.dumps(v, separators=(', ', ': '), ensure_ascii=False)


def _head_sha(repo: Path) -> str:
    r = subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=repo, capture_output=True, text=True)
    if r.returncode != 0 or not _sha_ok(r.stdout.strip()):
        _fail('cannot read the oracle commit: `git rev-parse HEAD` failed')
    return r.stdout.strip()


def main(argv) -> int:
    registries = registry_paths(REPO)
    run_seed = subprocess_runner(REPO)
    if '--check' in argv:
        if not OUT.exists():
            print(f'[oracle-pins] MISSING {OUT.relative_to(REPO)} -- run without --check.')
            return 1
        problems = check(json.loads(OUT.read_text(encoding='utf-8')), REPO, run_seed, registries)
        if problems:
            print(f'[oracle-pins] DRIFT -- {len(problems)} pinned value(s) differ from the oracle; first: {", ".join(problems[:8])}. '
                  f'Run: python tools/export_oracle_pins.py   (a mover re-runs --build in its own commit)')
            return 1
        print('[oracle-pins] OK -- the registries, the primitives, slices 1 and 2 and the surface block at seeds 0 to 2 equal the pins.')
        return 0
    doc = build(REPO, run_seed, _head_sha(REPO), registries)
    OUT.write_text(_dumps(doc) + '\n', encoding='utf-8')
    print(f'[oracle-pins] wrote {OUT.relative_to(REPO)}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

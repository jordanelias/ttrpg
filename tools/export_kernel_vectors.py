#!/usr/bin/env python3
"""Export the draw kernel's test vectors as data, and refuse a stale or hand-edited copy (GO.03, R09.engine).

WHY THIS EXISTS. The keyed draw (`engine/dice_engine/draw.py`) and the float rules (`engine/dice_engine/fmath.py`) are the
one kernel the Godot port reimplements bit for bit (`godot_decision.md` §7 step 3). Their vectors lived as literals inside two
test files, where a port could not read them. They are now one artifact, `engine/engine_params/kernel_vectors.json`, which
`engine/tests/test_draw.py` and `engine/tests/test_fmath.py` read and the port reads.

WHAT IT HOLDS. This file owns the INPUTS (a key and an index; a sampler call; the operand bits of an fmath call). The OUTPUTS
are derived from the oracle (`Draw`, `fmath`) when the artifact is written, so a change to the mix, a sampler or a libm
result turns `--check` red instead of drifting. Floats are IEEE-754 binary64 as 16 hex digits; a sampler that returns an int
records the int; `consumed` is the number of uniforms the call took. The second implementation in `test_draw.py` (`ref_*`,
which never imports `draw`) is what says the oracle's own output is right; this file only fixes what it is.

PLATFORM NOTE. The transcendental outputs are `math`'s on the oracle's interpreter and libm (cpython 3.11 and 3.13 read the same
here); a port is held to `ulp_bound` ulp for them and to 0 ulp for `exact` functions and the draw.

Usage:
    python3 tools/export_kernel_vectors.py           # write engine/engine_params/kernel_vectors.json; refuses to change a recorded output of a kept input
    python3 tools/export_kernel_vectors.py --rerecord  # write it even where a recorded output moves (a deliberate kernel change)
    python3 tools/export_kernel_vectors.py --check   # re-derive and diff vs committed (exit 1 on drift)
"""
from __future__ import annotations

import json
import os
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ci_common  # noqa: E402

REPO = ci_common.REPO
if REPO not in sys.path:
    sys.path.insert(0, REPO)

from engine.dice_engine import fmath  # noqa: E402
from engine.dice_engine.draw import Draw  # noqa: E402

OUT = os.path.join(REPO, 'engine', 'engine_params', 'kernel_vectors.json')
SCHEMA_VERSION = 1
ULP_BOUND = 1              # the stated bound for a transcendental on a port's libm; `exact` functions are held to 0
EXACT = ('ltr_sum',)

# (key, n): the n-th uniform of a key. n = 0 is the key itself, n = 1 one re-mix, and keys at or above 2**63 are present.
U_INPUTS = [
    ('0000000000000000', 0),
    ('0000000000000001', 0),
    ('0123456789abcdef', 0),
    ('8000000000000000', 0),
    ('ffffffffffffffff', 0),
    ('9e3779b97f4a7c15', 0),
    ('0000000000000000', 1),
    ('0123456789abcdef', 1),
    ('8000000000000000', 1),
    ('ffffffffffffffff', 1),
    ('9e3779b97f4a7c15', 2),
    ('c2b2ae3d27d4eb4f', 1000000),
]

# (key, n0, method, args): a sampler call starting at uniform n0.
SAMPLER_INPUTS = [
    ('0123456789abcdef', 0, 'below', (10,)),
    ('0123456789abcdef', 3, 'die', (-3, 3)),
    ('0123456789abcdef', 0, 'beta', (2.5, 1.5)),
    ('0123456789abcdef', 3, 'beta', (0.5, 0.5)),
    ('0123456789abcdef', 0, 'beta', (3.0, 4.0)),
    ('0123456789abcdef', 0, 'beta', (8.0, 0.3)),
    ('fedcba9876543210', 3, 'die', (1, 10)),
    ('fedcba9876543210', 0, 'normal', (50.0, 12.5)),
    ('fedcba9876543210', 0, 'beta', (0.5, 0.5)),
    ('9e3779b97f4a7c15', 3, 'below', (1099511627783,)),
    ('9e3779b97f4a7c15', 0, 'normal', (0.0, 1.0)),
    ('9e3779b97f4a7c15', 3, 'beta', (1.0, 1.0)),
    ('c2b2ae3d27d4eb4f', 3, 'below', (10,)),
    ('c2b2ae3d27d4eb4f', 0, 'die', (-3, 3)),
    ('c2b2ae3d27d4eb4f', 3, 'beta', (2.5, 1.5)),
    ('8000000000000000', 0, 'die', (1, 10)),
    ('8000000000000000', 3, 'normal', (50.0, 12.5)),
    ('8000000000000000', 3, 'beta', (1.0, 1.0)),
    ('243f6a8885a308d3', 0, 'below', (1099511627783,)),
    ('243f6a8885a308d3', 3, 'normal', (0.0, 1.0)),
    ('243f6a8885a308d3', 3, 'beta', (3.0, 4.0)),
    ('a4093822299f31d0', 0, 'normal', (50.0, 12.5)),
    ('a4093822299f31d0', 0, 'beta', (0.5, 0.5)),
    ('a4093822299f31d0', 3, 'beta', (8.0, 0.3)),
]

# (function, operand bits): `ltr_sum` takes the whole list.
FMATH_INPUTS = [
    ('log', ('3fe0000000000000',)),
    ('log', ('3e112e0be826d695',)),
    ('log', ('3fefffffca501acb',)),
    ('log', ('3fbf9add3739635f',)),
    ('log', ('3ff0000000000000',)),
    ('log', ('4005bf0a8b145769',)),
    ('log', ('4042c00000000000',)),
    ('log', ('01a56e1fc2f8f359',)),
    ('exp', ('0000000000000000',)),
    ('exp', ('bf8930be0ded288d',)),
    ('exp', ('bfe8000000000000',)),
    ('exp', ('c00c000000000000',)),
    ('exp', ('c028800000000000',)),
    ('exp', ('bfd5555555555555',)),
    ('exp', ('3ff8000000000000',)),
    ('exp', ('3fe999999999999a',)),
    ('tanh', ('0000000000000000',)),
    ('tanh', ('3fa999999999999a',)),
    ('tanh', ('3fd3333333333333',)),
    ('tanh', ('3feccccccccccccd',)),
    ('tanh', ('3ffb333333333333',)),
    ('tanh', ('bfe3333333333333',)),
    ('tanh', ('4010000000000000',)),
    ('tanh', ('4023000000000000',)),
    ('erf', ('0000000000000000',)),
    ('erf', ('3fb999999999999a',)),
    ('erf', ('3fe0000000000000',)),
    ('erf', ('3ff3333333333333',)),
    ('erf', ('bfe6a09e667f3bcd',)),
    ('erf', ('4002666666666666',)),
    ('erf', ('c00f333333333333',)),
    ('erf', ('4016000000000000',)),
    ('sin', ('0000000000000000',)),
    ('sin', ('3fb999999999999a',)),
    ('sin', ('3fe921fb54442d18',)),
    ('sin', ('3ff921fb54442d18',)),
    ('sin', ('c003333333333333',)),
    ('sin', ('400921fb54442d18',)),
    ('sin', ('bf3a36e2eb1c432d',)),
    ('cos', ('0000000000000000',)),
    ('cos', ('3fb999999999999a',)),
    ('cos', ('3fe921fb54442d18',)),
    ('cos', ('3ff921fb54442d18',)),
    ('cos', ('c003333333333333',)),
    ('cos', ('400921fb54442d18',)),
    ('cos', ('bf3a36e2eb1c432d',)),
    ('atan2', ('0000000000000000', '3ff0000000000000')),
    ('atan2', ('3ff0000000000000', '3ff0000000000000')),
    ('atan2', ('bff0000000000000', '3ff0000000000000')),
    ('atan2', ('4004000000000000', 'bfe8000000000000')),
    ('atan2', ('c008000000000000', 'c010000000000000')),
    ('atan2', ('3e112e0be826d695', '3ff0000000000000')),
    ('atan2', ('0000000000000000', 'bff0000000000000')),
    ('atan2', ('bfd3333333333333', '0000000000000000')),
    ('hypot', ('4008000000000000', '4010000000000000')),
    ('hypot', ('3ff0000000000000', '3ff0000000000000')),
    ('hypot', ('0000000000000000', '0000000000000000')),
    ('hypot', ('c004000000000000', '3fe8000000000000')),
    ('hypot', ('3e45798ee2308c3a', '3ff0000000000000')),
    ('hypot', ('4028000000000000', 'c014000000000000')),
    ('hypot', ('3fb999999999999a', '3fc999999999999a')),
    ('hypot', ('4197d78400000000', '3e45798ee2308c3a')),
    ('powf', ('3fe0000000000000', '3fd3333333333333')),
    ('powf', ('4000000000000000', '3fd3333333333333')),
    ('powf', ('3f847ae147ae147b', '3fd3333333333333')),
    ('powf', ('400d99999999999a', '3fd3333333333333')),
    ('powf', ('3eb0c6f7a0b5ed8d', '3fd3333333333333')),
    ('powf', ('3fe999999999999a', '3ff8000000000000')),
    ('powf', ('4000000000000000', 'bfe0000000000000')),
    ('powf', ('4022000000000000', '3fe0000000000000')),
    ('ltr_sum', ('3fcb020c49ba5e35', '3fc1eb851eb851ec', '3f6040bfe3b03e21', '3fcccccccccccccd', '3ffb7ced916872b0', '3f6244a6223e186a')),
    ('ltr_sum', ('3f6244a6223e186a', '3ffb7ced916872b0', '3fcccccccccccccd', '3f6040bfe3b03e21', '3fc1eb851eb851ec', '3fcb020c49ba5e35')),
    ('ltr_sum', ('3f6040bfe3b03e21', '3f6244a6223e186a', '3fc1eb851eb851ec', '3fcb020c49ba5e35', '3fcccccccccccccd', '3ffb7ced916872b0')),
]


def _bits(x: float) -> str:
    return '%016x' % struct.unpack('>Q', struct.pack('>d', x))[0]


def _from_bits(h: str) -> float:
    return struct.unpack('>d', struct.pack('>Q', int(h, 16)))[0]


def build() -> dict:
    u = [{'key': k, 'n': n, 'bits': _bits(Draw(k, n).u())} for k, n in U_INPUTS]
    samplers = []
    for key, n0, method, args in SAMPLER_INPUTS:
        d = Draw(key, n0)
        out = getattr(d, method)(*args)
        samplers.append({'key': key, 'n0': n0, 'method': method, 'args': list(args), 'consumed': d.n - n0,
                         'out': _bits(out) if isinstance(out, float) else out})
    vectors = []
    for name, ins in FMATH_INPUTS:
        xs = [_from_bits(h) for h in ins]
        out = fmath.ltr_sum(xs) if name == 'ltr_sum' else getattr(fmath, name)(*xs)
        vectors.append({'fn': name, 'in': list(ins), 'out': _bits(out)})
    return {'_generated': 'GENERATED by tools/export_kernel_vectors.py from engine/dice_engine/draw.py and fmath.py; '
                          'do not edit by hand (run the tool, --check refuses a hand edit)',
            'schema_version': SCHEMA_VERSION,
            'u': u, 'samplers': samplers,
            'fmath': {'ulp_bound': ULP_BOUND, 'exact': list(EXACT), 'vectors': vectors}}


def render(doc: dict) -> str:
    return json.dumps(doc, indent=1, sort_keys=False) + '\n'


def _changed_outputs(old: dict, new: dict) -> list[str]:
    """The vectors whose recorded output differs from the oracle's now, for an input present in both (a new input is not a change)."""
    def rows(d):
        for v in d.get('u', []):
            yield ('u', v['key'], v['n']), v['bits']
        for v in d.get('samplers', []):
            yield ('sampler', v['key'], v['n0'], v['method'], tuple(v['args'])), (v['consumed'], v['out'])
        for v in d.get('fmath', {}).get('vectors', []):
            yield ('fmath', v['fn'], tuple(v['in'])), v['out']
    was = dict(rows(old))
    return [str(k) for k, out in rows(new) if k in was and was[k] != out]


def main(argv: list[str]) -> int:
    want = render(build())
    if '--check' in argv:
        try:
            have = open(OUT, encoding='utf-8').read()
        except FileNotFoundError:
            print(f'FAIL: {OUT} is missing. Run: python3 tools/export_kernel_vectors.py')
            return 1
        if have != want:
            print('FAIL: engine/engine_params/kernel_vectors.json differs from what the oracle derives '
                  '(a changed mix, sampler or libm result, or a hand edit). Run: python3 tools/export_kernel_vectors.py '
                  '(add --rerecord if the change to the kernel is intended)')
            return 1
        print('OK: kernel_vectors.json matches the oracle')
        return 0
    if '--rerecord' not in argv and os.path.exists(OUT):
        with open(OUT, encoding='utf-8') as fh:
            changed = _changed_outputs(json.load(fh), json.loads(want))
        if changed:
            print(f'REFUSED: {len(changed)} recorded output(s) would change ({"; ".join(changed[:3])}{"; ..." if len(changed) > 3 else ""}). A moved vector '
                  'is a kernel change, not a refresh: confirm it is intended, then rerun with --rerecord.')
            return 1
    with open(OUT, 'w', encoding='utf-8') as fh:
        fh.write(want)
    print(f'wrote {os.path.relpath(OUT, REPO)}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
